"""10.3.11: ORACOLO INDIPENDENTE dell'elenco delle lampadine, passeggiate a caso con 5 VMC (dalle
prove dell'audit della 10.3.9, agente a4: rilievi B1 e B3).

La regola (decisioni del proprietario della 10.3.9, release 10.3.9, voce 23): l'elenco
«Seleziona Lampadina Segnale Luminoso» della VMC v = «Aggiorna Elenco Lampadine» + in ordine le
luci a colori di Home Assistant (``supported_color_modes`` con hs/xy/rgb/rgbw/rgbww) la cui
COPERTURA non tocca la copertura della scelta di nessun'altra VMC presente (anche con Invio
spento), più sempre la scelta di v. Copertura di una luce = la luce + i membri configurati se è
un gruppo, ricorsivamente (gruppi annidati, cicli); una luce eliminata non contiene nulla (un
gruppo SCELTO eliminato libera i membri, e così un gruppo eliminato dentro un altro gruppo).
Una VMC tolta non conta.

L'oracolo qui sotto è scritto dalla descrizione della casa (classe ``Casa``) senza nessuna funzione
di ``segnale.py``: i membri «veri» di un gruppo sono quelli configurati (anche quando il gruppo è
non disponibile e Home Assistant non scrive l'attributo ``entity_id``). Il motore si guarda da fuori:
attributo ``options`` del select (quello che vede l'utente) e servizio ``select.select_option``
(quello che accetta).

Casa: 16 lampadine a colori, 2 luci senza colori, segmenti WLED (luce principale senza colori),
gruppi scritti negli stati come li scrive Home Assistant (``entity_id`` lista; non disponibile:
niente attributo), gruppo Hue (``entity_id`` insieme), gruppo ZHA/MQTT (``group_entities``, resta
anche non disponibile), gruppi annidati su 3 livelli, due gruppi che si contengono a vicenda, un
gruppo che contiene sé stesso, un gruppo a colori con dentro un gruppo senza colori. 5 VMC.

Come si lancia:

    timeout 600 /home/user/venv314/bin/python -m pytest tests/test_v10311_elenco_oracolo.py -q

Sulla 10.3.10 (36c3ba9) FALLISCONO (rilievi dell'audit):
- ``test_passeggiata_gruppo_non_disponibile_mai_visto`` (semi 19, 26, 27 dell'audit, 37 e 38
  nuovi; B1): un gruppo diventato non disponibile prima che il motore ne abbia letto le
  lampadine le lascia negli elenchi delle altre VMC;
- ``test_passeggiata_gruppi_annidati_eliminati`` (semi 11 e 13 dell'audit, 36, 41, 44 e 58
  nuovi; B3): le lampadine di un gruppo eliminato dentro un altro gruppo restano nascoste;
passano i controlli (gruppi sempre disponibili, gruppi che vanno e vengono, Invio e notifiche).
Dalla 10.3.11 passano tutte. 10.3.12 (audit della 10.3.11, A3-R1): con Invio acceso l'oracolo
aspetta la notifica anche subito dopo la scelta di «Aggiorna Elenco Lampadine» (voce 23); sulla
10.3.11 le 13 passeggiate con Invio (semi 12, 14, 19, 26, 27, 37, 38, 11, 13, 36, 41, 44, 58)
non passano più: «notifica di vN: c'è=False attesa=True» dopo quella scelta.
"""

from __future__ import annotations

import random
from collections.abc import Iterable
from typing import Any

import pytest
from homeassistant.components.persistent_notification.helpers import (
    _async_get_or_create_notifications,
)
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import ServiceValidationError

import custom_components.vmc_master  # noqa: F401
from tests.test_v103_segnale_luminoso import _ora, banco  # noqa: F401  (fixture)

# i testi delle notifiche, copiati dalla release/voce 23 (non importati da segnale.py)
DA_SCEGLIERE = "Aggiornare Manualmente l'Entità Lampadina Segnale Luminoso"
TUTTE_USATE_INIZIO = "Tutte le lampadine a colori di Home Assistant sono già scelte in altre VMC"
NESSUNA_INIZIO = "Nessuna lampadina a colori in Home Assistant"

AGG = "Aggiorna Elenco Lampadine"
VMC = ("v1", "v2", "v3", "v4", "v5")
COLORE = ["hs", "color_temp"]
NO_COLORE = ["brightness"]
MODI_COLORE = {"hs", "xy", "rgb", "rgbw", "rgbww"}


def _select(nome: str) -> str:
    return f"select.vmc_{nome}_selected_light_entity"


class Casa:
    """La verità: per ogni luce i modi, il tipo di gruppo e i membri CONFIGURATI, se è disponibile."""

    def __init__(self) -> None:
        self.luci: dict[str, dict[str, Any]] = {}

    def aggiungi(self, eid: str, *, colore: bool = True, tipo: str | None = None,
                 membri: Iterable[str] = (), disponibile: bool = True) -> None:
        self.luci[eid] = {"modi": list(COLORE if colore else NO_COLORE), "tipo": tipo,
                          "membri": list(membri), "disponibile": disponibile}

    def scrivi(self, hass: HomeAssistant, eid: str, acceso: bool = True) -> None:
        """Lo stato come lo scrive Home Assistant: non disponibile = solo le capacità
        (``supported_color_modes``; ``group_entities`` dei gruppi delle integrazioni)."""
        if eid not in self.luci:
            hass.states.async_remove(eid)
            return
        luce = self.luci[eid]
        attr: dict[str, Any] = {"supported_color_modes": list(luce["modi"])}
        if luce["tipo"] == "zha":
            attr["group_entities"] = list(luce["membri"])
        if not luce["disponibile"]:
            hass.states.async_set(eid, "unavailable", attr)
            return
        if luce["tipo"] == "ha":
            attr["entity_id"] = list(luce["membri"])
        elif luce["tipo"] == "hue":
            attr["entity_id"] = set(luce["membri"])
        attr["brightness"] = 200 if acceso else None
        hass.states.async_set(eid, "on" if acceso else "off", attr)

    def copertura(self, eid: str) -> set[str]:
        viste: set[str] = set()
        da_vedere = [eid]
        while da_vedere:
            una = da_vedere.pop()
            if una in viste:
                continue
            viste.add(una)
            if una in self.luci:
                da_vedere.extend(m for m in self.luci[una]["membri"] if m != una)
        return viste

    def a_colori(self) -> list[str]:
        return sorted(e for e, l in self.luci.items() if MODI_COLORE & set(l["modi"]))

    def atteso(self, scelte: dict[str, str], v: str) -> list[str]:
        occupate: set[str] = set()
        for w, scelta in scelte.items():
            if w == v or scelta == AGG:
                continue
            occupate |= self.copertura(scelta) if scelta in self.luci else {scelta}
        libere = {e for e in self.a_colori() if self.copertura(e).isdisjoint(occupate)}
        if scelte[v] != AGG:
            libere.add(scelte[v])
        return [AGG, *sorted(libere)]


def casa_di_prova() -> Casa:
    c = Casa()
    for i in range(1, 17):
        c.aggiungi(f"light.b{i:02d}")
    c.aggiungi("light.nc1", colore=False)
    c.aggiungi("light.nc2", colore=False)
    c.aggiungi("light.wled", colore=False)                 # luce principale WLED: solo luminosità
    c.aggiungi("light.wled_segment_1")
    c.aggiungi("light.wled_segment_2")
    c.aggiungi("light.g1", tipo="ha", membri=["light.b01", "light.b02"])
    c.aggiungi("light.g2", tipo="ha", membri=["light.b02", "light.b03"])          # b02 in comune
    c.aggiungi("light.g3", tipo="ha", membri=["light.g1", "light.b04"])           # livello 2
    c.aggiungi("light.g4", tipo="ha", membri=["light.g3", "light.b05"])           # livello 3
    c.aggiungi("light.hue", tipo="hue", membri=["light.b06", "light.b07"])        # insieme
    c.aggiungi("light.zha", tipo="zha", membri=["light.b08", "light.b09"])        # group_entities
    c.aggiungi("light.m1", tipo="ha", membri=["light.m2", "light.b10"])           # a vicenda
    c.aggiungi("light.m2", tipo="ha", membri=["light.m1", "light.b11"])
    c.aggiungi("light.se", tipo="ha", membri=["light.se", "light.b12"])           # sé stesso
    c.aggiungi("light.ncg", tipo="ha", colore=False, membri=["light.nc1", "light.nc2"])
    c.aggiungi("light.mix", tipo="ha", membri=["light.ncg", "light.b13"])         # gruppo senza colori dentro
    c.aggiungi("light.hue2", tipo="hue", membri=["light.zha", "light.b14"])       # Hue con dentro ZHA
    return c


async def _avvia(hass: HomeAssistant, banco, casa: Casa) -> None:
    for eid in casa.luci:
        casa.scrivi(hass, eid)
    await hass.async_block_till_done()
    for nome in VMC:
        await banco(nome)


def _opzioni_ui(hass: HomeAssistant, nome: str) -> list[str]:
    return list(hass.states.get(_select(nome)).attributes["options"])


async def _passeggiata(hass: HomeAssistant, banco, seme: int, passi: int, gruppi_vanno: bool,
                       cambi_al_buio: bool = False, freezer=None, annidati_eliminati: bool = False) -> list[str]:
    casa = casa_di_prova()
    if freezer is not None:  # con Invio: fuori fascia (22:00), la lampadina non mostra nulla
        freezer.move_to(_ora(22))
        for nome in VMC:
            hass.states.async_set(f"sensor.vmc_{nome}_status_ip_interfaccia", "ON-Line")
    await _avvia(hass, banco, casa)
    rng = random.Random(seme)
    scelte = dict.fromkeys(VMC, AGG)
    invio = dict.fromkeys(VMC, False)
    notifica = dict.fromkeys(VMC, False)  # la notifica per scegliere la lampadina c'è
    gruppi = [e for e, l in casa.luci.items() if l["tipo"]]
    storia: list[str] = []
    eliminate: dict[str, dict[str, Any]] = {}
    conti = {"accettate": 0, "rifiutate": 0, "confronti": 0, "notifiche": 0, "doppioni": 0, "due_gruppi": 0}

    def testo_atteso(v: str) -> str:
        if not casa.a_colori():
            return NESSUNA_INIZIO
        return TUTTE_USATE_INIZIO if casa.atteso(scelte, v) == [AGG] else DA_SCEGLIERE

    def controlla(dove: str) -> None:
        # conti dei controlli con scelte doppie (coperture che si toccano) e con una lampadina
        # dentro due GRUPPI scelti da due VMC diverse
        scelti = [x for x in scelte.values() if x != AGG]
        coperture = [casa.copertura(x) if x in casa.luci else {x} for x in scelti]
        if any(not a.isdisjoint(b) for i, a in enumerate(coperture) for b in coperture[i + 1:]):
            conti["doppioni"] += 1
        gruppi_scelti = [c - {x} for x, c in zip(scelti, coperture) if x in casa.luci and casa.luci[x]["tipo"]]
        if any(not a.isdisjoint(b) for i, a in enumerate(gruppi_scelti) for b in gruppi_scelti[i + 1:]):
            conti["due_gruppi"] += 1
        if freezer is not None:
            tutte = _async_get_or_create_notifications(hass)
            for v in VMC:
                conti["notifiche"] += 1
                n = tutte.get(f"vmc_{v}_aggiorna_entita_lampadina_segnale_luminoso")
                if (n is not None) != notifica[v] or (n is not None and not n["message"].startswith(testo_atteso(v))):
                    raise AssertionError(f"[seme {seme}] {dove}: notifica di {v}: c'è={n is not None} "
                                         f"attesa={notifica[v]} testo={None if n is None else n['message'][:60]} "
                                         f"atteso={testo_atteso(v)[:60]}; ultimi passi {storia[-8:]}")
        for v in VMC:
            conti["confronti"] += 1
            atteso = casa.atteso(scelte, v)
            visto = _opzioni_ui(hass, v)
            if visto != atteso:
                noti = hass.data.get("vmc_master_membri_gruppi", {})  # solo per la diagnosi
                diagnosi = {g: (l["disponibile"], sorted(l["membri"]), sorted(noti.get(g, ())))
                            for g, l in sorted(casa.luci.items()) if l["tipo"]
                            and (sorted(l["membri"]) != sorted(noti.get(g, ())) or g in set(visto) ^ set(atteso))}
                diagnosi["eliminate"] = sorted(eliminate)
                motore = next(m for m in hass.data["vmc_master_segnali_luminosi"] if m.nome == v)
                diagnosi["occupate secondo il motore"] = sorted(motore._scelte_altrove())
                raise AssertionError(
                    f"[seme {seme}] DIAGNOSI (disponibile, membri veri, membri visti dal motore): {diagnosi}\n"
                    f"[seme {seme}] {dove}: elenco di {v}\n  in più: {sorted(set(visto) - set(atteso))}"
                    f"\n  mancano: {sorted(set(atteso) - set(visto))}\n  scelte: {scelte}"
                    f"\n  ultimi passi: {storia[-8:]}"
                )

    controlla("avvio")
    for passo in range(passi):
        r = rng.random()
        if r < 0.45:  # una VMC sceglie una luce qualunque dal servizio
            v = rng.choice(VMC)
            x = rng.choice([AGG, *sorted(casa.luci), *sorted(eliminate)])
            atteso = x in casa.atteso(scelte, v)
            try:
                await hass.services.async_call("select", "select_option",
                                               {"entity_id": _select(v), "option": x}, blocking=True)
                accettata = True
            except ServiceValidationError:
                accettata = False
            await hass.async_block_till_done()
            storia.append(f"{passo}: {v} sceglie {x} -> {'ok' if accettata else 'rifiutata'}")
            if accettata != atteso:
                raise AssertionError(f"[seme {seme}] scelta di {x} in {v}: accettata={accettata}, atteso={atteso}; "
                                     f"scelte {scelte}; ultimi passi {storia[-8:]}")
            if accettata:
                scelte[v] = x
                # 10.3.12 (audit della 10.3.11, A3-R1): con «Aggiorna Elenco» e Invio acceso
                # la notifica compare subito (voce 23); fino alla 10.3.11 restava com'era
                notifica[v] = invio[v] if x == AGG else False
                conti["accettate"] += 1
            else:
                conti["rifiutate"] += 1
        elif freezer is not None and r < 0.50:  # Invio acceso/spento
            v = rng.choice(VMC)
            invio[v] = not invio[v]
            await hass.services.async_call("switch", "turn_on" if invio[v] else "turn_off",
                                           {"entity_id": f"switch.vmc_{v}_segnale_luminoso"}, blocking=True)
            notifica[v] = invio[v] and scelte[v] == AGG
            storia.append(f"{passo}: {v} Invio={invio[v]}")
        elif r < 0.57:  # un gruppo cambia membri (solo disponibile, se cambi_al_buio è False)
            possibili = [g for g in gruppi if g in casa.luci and (cambi_al_buio or casa.luci[g]["disponibile"])]
            if not possibili:
                continue
            g = rng.choice(possibili)
            membri = casa.luci[g]["membri"]
            if membri and rng.random() < 0.5:
                tolto = membri.pop(rng.randrange(len(membri)))
                storia.append(f"{passo}: {g} perde {tolto}")
            else:
                nuovo = rng.choice(sorted(casa.luci))
                if nuovo not in membri:
                    membri.append(nuovo)
                storia.append(f"{passo}: {g} prende {nuovo}")
            casa.scrivi(hass, g)
        elif r < 0.70:  # disponibile / non disponibile
            candidate = [e for e, l in casa.luci.items() if gruppi_vanno or not l["tipo"]]
            e = rng.choice(sorted(candidate))
            casa.luci[e]["disponibile"] = not casa.luci[e]["disponibile"]
            storia.append(f"{passo}: {e} disponibile={casa.luci[e]['disponibile']}")
            casa.scrivi(hass, e)
        elif r < 0.76:  # una lampadina diventa a colori o smette
            e = rng.choice([e for e, l in sorted(casa.luci.items()) if not l["tipo"]])
            casa.luci[e]["modi"] = list(NO_COLORE if MODI_COLORE & set(casa.luci[e]["modi"]) else COLORE)
            storia.append(f"{passo}: {e} modi={casa.luci[e]['modi']}")
            casa.scrivi(hass, e)
        elif r < 0.90:  # accesa/spenta (non deve cambiare niente)
            e = rng.choice(sorted(casa.luci))
            if casa.luci[e]["disponibile"]:
                casa.scrivi(hass, e, acceso=rng.random() < 0.5)
                storia.append(f"{passo}: {e} acceso/spento")
        elif r < 0.95 and len(eliminate) < 4:  # luce eliminata (fuori da ogni gruppo)
            libere = [e for e in sorted(casa.luci)
                      if not any(e in l["membri"] for l in casa.luci.values() if l["tipo"])]
            if libere:
                e = rng.choice(libere)
                eliminate[e] = casa.luci.pop(e)
                storia.append(f"{passo}: {e} eliminata")
                casa.scrivi(hass, e)
        elif eliminate:  # luce ricreata con lo stesso entity_id
            # senza annidati_eliminati non si ricrea un gruppo con dentro una luce eliminata
            # (gruppo annidato eliminato: test_passeggiata_gruppi_annidati_eliminati)
            possibili = [e for e in sorted(eliminate)
                         if annidati_eliminati or not set(eliminate[e]["membri"]) & set(eliminate)]
            if not possibili:
                continue
            e = rng.choice(possibili)
            casa.luci[e] = eliminate.pop(e)
            storia.append(f"{passo}: {e} ricreata")
            casa.scrivi(hass, e)
        await hass.async_block_till_done()
        controlla(f"passo {passo}")
    print("CONTI", seme, conti)
    return storia


@pytest.mark.parametrize("seme", [1, 2])
async def test_passeggiata_gruppi_disponibili(hass: HomeAssistant, banco, seme: int) -> None:
    """Controllo (passa anche sulla 10.3.10): gruppi sempre disponibili, 600 passi."""
    await _passeggiata(hass, banco, seme, 600, gruppi_vanno=False)


@pytest.mark.parametrize("seme", [1, 2])
async def test_passeggiata_gruppi_che_vanno_e_vengono(hass: HomeAssistant, banco, seme: int) -> None:
    """Controllo (passa anche sulla 10.3.10): anche i gruppi diventano non disponibili; i membri
    cambiano solo con il gruppo disponibile."""
    await _passeggiata(hass, banco, seme, 600, gruppi_vanno=True)


@pytest.mark.parametrize("seme", [12, 14])
async def test_passeggiata_con_invio_e_notifiche(hass: HomeAssistant, banco, freezer, seme: int) -> None:
    """Controllo (passa anche sulla 10.3.10): come sopra, più Invio acceso/spento (fuori fascia:
    nessun segnale), VMC ON-Line, e la notifica per scegliere la lampadina: c'è quando deve e
    con il testo dell'oracolo (nessuna lampadina a colori / tutte scelte in altre VMC / da
    scegliere). Dalla 10.3.12 l'oracolo la aspetta anche scegliendo «Aggiorna Elenco
    Lampadine» con Invio acceso (audit della 10.3.11, A3-R1: sulla 10.3.11 non passa più)."""
    await _passeggiata(hass, banco, seme, 1000, gruppi_vanno=True, freezer=freezer)


@pytest.mark.parametrize("seme", [19, 26, 27, 37, 38])
async def test_passeggiata_gruppo_non_disponibile_mai_visto(hass: HomeAssistant, banco, freezer, seme: int) -> None:
    """B1: come la precedente; sulla 10.3.10 FALLISCE: seme 19 passo 3 (g1 non disponibile prima
    di ogni scelta, poi scelto g4 che contiene g3 che contiene g1: b01, b02 e g2 restavano
    nell'elenco), seme 26 passo 15 (mix con dentro ncg non disponibile), seme 27 passo 7 (g2
    non disponibile), seme 37 passo 7 (g3), seme 38 passo 56 (ncg)."""
    await _passeggiata(hass, banco, seme, 1000, gruppi_vanno=True, freezer=freezer)


@pytest.mark.parametrize("seme", [11, 13, 36, 41, 44, 58])
async def test_passeggiata_gruppi_annidati_eliminati(hass: HomeAssistant, banco, freezer, seme: int) -> None:
    """B3: come la precedente, ma un gruppo si può ricreare anche con dentro una luce eliminata
    (un gruppo annidato eliminato); sulla 10.3.10 FALLISCE (il motore usava ancora le lampadine
    viste l'ultima volta del gruppo eliminato: seme 11 hue2 con dentro zha eliminato, seme 13 g4
    con dentro g3, semi 36 e 41 g3 con dentro g1, seme 44 g4 con dentro g3, seme 58 g2 con
    dentro hue)."""
    await _passeggiata(hass, banco, seme, 1000, gruppi_vanno=True, freezer=freezer, annidati_eliminati=True)
