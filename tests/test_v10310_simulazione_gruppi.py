"""10.3.10: simulazione mirata, con un oracolo indipendente, dei gruppi di lampadine che cambiano
mentre tre VMC mostrano il Segnale Luminoso.

Che cosa si simula, in un Home Assistant vero (fixture del plugin delle prove):

- 7 lampadine a colori vere (``LampadinaVera``), ognuna accesa con un colore e una luminosità
  a caso o spenta;
- 4 gruppi di un'integrazione (``GruppoIntegrazione``: ``group_entities``, i membri cambiano
  senza ricaricare l'entità): ``light.g_nord``, ``light.g_centro``, ``light.g_sud`` e
  ``light.g_sotto``, che sta dentro ``light.g_sud`` (un gruppo dentro un gruppo); i gruppi non
  restano mai vuoti (un gruppo di Home Assistant ha sempre almeno una lampadina);
- tre VMC («nord», «centro», «sud»), ognuna con il suo motore e le sue 10 entità; ognuna ha
  scelto il suo gruppo.

A ogni passo una mossa a caso (seme fisso, 40 semi da 80 passi): una lampadina disponibile
esce dal suo gruppo o una lampadina libera entra in un gruppo; una lampadina va senza
corrente o torna (com'era: le lampadine vere tengono il loro stato); Invio Segnale Luminoso di
una VMC si accende o si spegne; la situazione di una VMC cambia fra verde fisso (in funzione)
e giallo lampeggiante (ferma, allerta). Dopo ogni mossa passano 2 s e si controlla.

L'ORACOLO (scritto qui, senza nessuna funzione di ``segnale.py``) tiene i gruppi, le scelte, gli
Invio, le situazioni, com'era ogni lampadina prima dei segnali e quali lampadine ogni segnale ha
toccato, con le regole dette all'utente (voce 23 e README):

- una lampadina disponibile dentro il gruppo di una VMC con Invio acceso mostra il colore di
  quella VMC (verde fisso al 60 %, o giallo per il lampeggio);
- una lampadina disponibile fuori da ogni gruppo con il segnale in corso è com'era prima dei
  segnali (10.3.10: anche appena tolta dal gruppo, mentre il segnale continua);
- Invio su OFF spegne le lampadine del suo segnale (da allora «com'erano» è spenta; quella
  senza corrente si spegne appena torna);
- l'elenco delle lampadine di ogni VMC (10.3.9): le luci a colori che non hanno niente in comune
  con il gruppo scelto da un'altra VMC (gruppi dentro gruppi compresi), più la propria scelta;
  10.3.10: una lampadina appena tolta da un gruppo ci torna subito;
- il sensore «Segnale Luminoso in Corso»: la situazione con Invio acceso, «Spento» con Invio
  spento.

Con la 10.3.9 la simulazione non passa: la lampadina tolta dal gruppo resta del colore del
segnale e fuori dagli elenchi delle altre VMC fino alla fine del segnale.
"""

from __future__ import annotations

import random
from collections import Counter
from datetime import timedelta
from typing import Any

import pytest
from homeassistant.const import STATE_OFF, STATE_ON
from homeassistant.core import HomeAssistant

import custom_components.vmc_master  # noqa: F401  # prima delle fixture (vedi conftest)
from custom_components.vmc_master.nativa.assemblaggio import aggiungi_con_piattaforme
from custom_components.vmc_master.nativa.segnale import (
    AGGIORNA_ELENCO,
    OGGETTO_IN_CORSO,
    OGGETTO_INVIO,
    OGGETTO_LAMPADINA,
    SPENTO,
    entity_id,
)
from tests.test_v103_segnale_luminoso import (  # noqa: F401  (banco: fixture)
    _avanza,
    _ora,
    _scegli,
    _servizio,
    banco,
)
from tests.test_v1032_segnale import LampadinaVera
from tests.test_v1037_segnale_gruppi import GruppoIntegrazione, _vmc_di

NOMI = ("nord", "centro", "sud")
LAMPADINE = tuple(f"light.l{i}" for i in range(1, 8))
GRUPPI = ("light.g_nord", "light.g_centro", "light.g_sud", "light.g_sotto")
SCELTE = {"nord": "light.g_nord", "centro": "light.g_centro", "sud": "light.g_sud"}
VERDE = ("bianco", "Velocità 1", "Verde fisso", 110.588, 153)
GIALLO = ("giallo", "Velocità 0", "Giallo, lampeggio veloce", 51.765, None)
SEMI = range(40)
PASSI = 80


class Oracolo:
    """Il mondo come lo descrivono le regole, senza il codice provato."""

    def __init__(self, membri: dict[str, list[str]], com_erano: dict[str, tuple]) -> None:
        self.membri = membri  # gruppo -> membri diretti (lampadine e gruppi)
        self.com_erano = com_erano  # lampadina -> (on/off, hs, luminosità)
        self.disponibili = set(LAMPADINE)
        self.invio = dict.fromkeys(NOMI, False)
        self.situazione = dict.fromkeys(NOMI, VERDE)
        self.toccate: dict[str, set[str]] = {nome: set() for nome in NOMI}

    def copertura(self, luce: str) -> set[str]:
        viste, da_vedere = set(), [luce]
        while da_vedere:
            if (una := da_vedere.pop()) not in viste:
                viste.add(una)
                da_vedere.extend(self.membri.get(una, ()))
        return viste

    def lampadine_di(self, nome: str) -> set[str]:
        return self.copertura(SCELTE[nome]) & set(LAMPADINE)

    def di_chi(self, lampadina: str) -> str | None:
        return next((n for n in NOMI if lampadina in self.lampadine_di(n)), None)

    def tocca(self) -> None:
        """Le lampadine disponibili dentro un segnale in corso sono nella sua fotografia."""
        for nome in NOMI:
            if self.invio[nome]:
                self.toccate[nome] |= self.lampadine_di(nome) & self.disponibili

    def tolta(self, nome: str | None, lampadina: str) -> None:
        if nome is not None:
            self.toccate[nome].discard(lampadina)

    def spento(self, nome: str) -> None:
        for lampadina in self.toccate[nome]:
            self.com_erano[lampadina] = (STATE_OFF, None, None)
        self.toccate[nome] = set()

    def elenco(self, nome: str) -> list[str]:
        altrove: set[str] = set()
        for altro in NOMI:
            if altro != nome:
                altrove |= self.copertura(SCELTE[altro])
        luci = [luce for luce in (*LAMPADINE, *GRUPPI) if self.copertura(luce).isdisjoint(altrove)]
        return [AGGIORNA_ELENCO, *sorted({*luci, SCELTE[nome]})]


def _com_e(hass: HomeAssistant, lampadina: str) -> tuple[Any, ...]:
    stato = hass.states.get(lampadina)
    if stato.state != STATE_ON:
        return (stato.state, None, None)
    hs = stato.attributes.get("hs_color")
    return (STATE_ON, tuple(round(v, 3) for v in hs) if hs else None,
            stato.attributes.get("brightness"))


def _tinta_vicina(hs: tuple | None, tinta: float) -> bool:
    """La tinta entro 2° e (10.3.12, audit della 10.3.11, A3-R3) il colore pieno: un bianco ha
    la tinta 0 del rosso, un arancio tenue la tinta vicina al giallo."""
    return (
        hs is not None
        and min(abs(hs[0] - tinta), 360 - abs(hs[0] - tinta)) <= 2
        and hs[1] >= 98
    )


@pytest.mark.parametrize("seme", SEMI)
async def test_simulazione_gruppi_che_cambiano(
    hass: HomeAssistant, banco, freezer, seme: int
) -> None:
    caso = random.Random(seme)
    conti: Counter[str] = Counter()
    freezer.move_to(_ora(10) + timedelta(seconds=20))
    vere: dict[str, LampadinaVera] = {}
    for lampadina in LAMPADINE:
        vera = LampadinaVera(lampadina.removeprefix("light."), caso.random() < 0.7)
        vera._attr_hs_color = (float(caso.randrange(0, 360, 7)), float(caso.randrange(20, 100, 5)))  # noqa: SLF001
        vera._attr_brightness = caso.randrange(20, 255, 9)  # noqa: SLF001
        vere[lampadina] = vera
    await (await aggiungi_con_piattaforme(hass))("light", list(vere.values()))
    await hass.async_block_till_done()
    # gruppi di partenza: due lampadine ciascuno, g_sotto dentro g_sud, una lampadina libera
    membri = {
        "light.g_nord": ["light.l1", "light.l2"],
        "light.g_centro": ["light.l3", "light.l4"],
        "light.g_sotto": ["light.l6"],
        "light.g_sud": ["light.l5", "light.g_sotto"],
    }
    oggetti: dict[str, Any] = dict(vere)
    gruppi: dict[str, GruppoIntegrazione] = {}
    for gruppo in ("light.g_nord", "light.g_centro", "light.g_sotto", "light.g_sud"):
        nome = gruppo.removeprefix("light.")
        oggetto = GruppoIntegrazione([oggetti[m] for m in membri[gruppo]])
        oggetto.entity_id, oggetto._attr_unique_id, oggetto._attr_name = gruppo, nome, nome  # noqa: SLF001
        await (await aggiungi_con_piattaforme(hass))("light", [oggetto])
        await hass.async_block_till_done()
        oggetti[gruppo] = gruppi[gruppo] = oggetto
    oracolo = Oracolo({g: list(m) for g, m in membri.items()},
                      {lampadina: _com_e(hass, lampadina) for lampadina in LAMPADINE})
    for nome in NOMI:
        _vmc_di(hass, nome, *VERDE[:2])
        await banco(nome)
    for nome in NOMI:
        await _scegli(hass, entity_id("select", OGGETTO_LAMPADINA, nome), SCELTE[nome])
    await hass.async_block_till_done()

    async def interruttore(nome: str, acceso: bool) -> None:
        if not acceso and oracolo.invio[nome]:
            oracolo.spento(nome)
        oracolo.invio[nome] = acceso
        await _servizio(hass, "switch", "turn_on" if acceso else "turn_off",
                        entity_id("switch", OGGETTO_INVIO, nome))

    def controlla(passo: int, mossa: str) -> None:
        dove = f"seme {seme}, passo {passo} ({mossa})"
        conti["controlli"] += 1
        for nome in NOMI:
            testo = hass.states.get(entity_id("sensor", OGGETTO_IN_CORSO, nome)).state
            atteso = oracolo.situazione[nome][2] if oracolo.invio[nome] else SPENTO
            assert testo == atteso, f"{dove}: {nome} scrive {testo!r}, atteso {atteso!r}"
            elenco = hass.states.get(entity_id("select", OGGETTO_LAMPADINA, nome)).attributes[
                "options"]
            assert elenco == oracolo.elenco(nome), f"{dove}: elenco di {nome}"
        for lampadina in sorted(oracolo.disponibili):
            com_e = _com_e(hass, lampadina)
            nome = oracolo.di_chi(lampadina)
            if nome is not None and oracolo.invio[nome]:
                _, _, _, tinta, luce = oracolo.situazione[nome]
                assert com_e[0] == STATE_ON and _tinta_vicina(com_e[1], tinta), (
                    f"{dove}: {lampadina} di {nome} è {com_e}, attesa tinta {tinta}")
                if luce is not None:
                    assert com_e[2] == luce, f"{dove}: {lampadina} luminosità {com_e[2]}"
            else:
                assert com_e == oracolo.com_erano[lampadina], (
                    f"{dove}: {lampadina} (libera o di una VMC con Invio spento) è {com_e},"
                    f" com'era {oracolo.com_erano[lampadina]}")

    for nome in NOMI:
        await interruttore(nome, True)
    await _avanza(hass, freezer, 2)
    oracolo.tocca()
    controlla(0, "Invio acceso nelle tre VMC")
    for passo in range(1, PASSI + 1):
        tipo = caso.choices(("gruppo", "corrente", "invio", "situazione"), (45, 20, 15, 20))[0]
        if tipo == "gruppo":
            lampadina = caso.choice(sorted(oracolo.disponibili))
            dentro = next((g for g, m in oracolo.membri.items() if lampadina in m), None)
            if dentro is not None:
                if len(oracolo.membri[dentro]) < 2:
                    continue
                vecchio = oracolo.di_chi(lampadina)
                conti["uscite con il segnale" if vecchio and oracolo.invio[vecchio]
                      else "uscite senza segnale"] += 1
                oracolo.membri[dentro].remove(lampadina)
                oracolo.tolta(vecchio, lampadina)
                mossa = f"{lampadina} esce da {dentro}"
            else:
                dentro = caso.choice(GRUPPI)
                oracolo.membri[dentro].append(lampadina)
                nuovo = oracolo.di_chi(lampadina)
                conti["entrate con il segnale" if nuovo and oracolo.invio[nuovo]
                      else "entrate senza segnale"] += 1
                mossa = f"{lampadina} entra in {dentro}"
            gruppi[dentro].cambia_membri([oggetti[m] for m in oracolo.membri[dentro]])
            await hass.async_block_till_done()
        elif tipo == "corrente":
            lampadina = caso.choice(LAMPADINE)
            torna = lampadina not in oracolo.disponibili
            (oracolo.disponibili.add if torna else oracolo.disponibili.discard)(lampadina)
            vere[lampadina].disponibile(torna)
            await hass.async_block_till_done()
            mossa = f"{lampadina} {'torna' if torna else 'senza corrente'}"
            conti[mossa.split(" ", 1)[1]] += 1
        elif tipo == "invio":
            nome = caso.choice(NOMI)
            await interruttore(nome, not oracolo.invio[nome])
            mossa = f"Invio {nome} {'acceso' if oracolo.invio[nome] else 'spento'}"
            conti["invio"] += 1
        else:
            nome = caso.choice(NOMI)
            oracolo.situazione[nome] = GIALLO if oracolo.situazione[nome] is VERDE else VERDE
            _vmc_di(hass, nome, *oracolo.situazione[nome][:2])
            await hass.async_block_till_done()
            mossa = f"{nome} {oracolo.situazione[nome][2]}"
            conti["situazione"] += 1
        await _avanza(hass, freezer, 2)
        oracolo.tocca()
        controlla(passo, mossa)
    for nome in NOMI:
        await interruttore(nome, False)
    await _avanza(hass, freezer, 2)
    controlla(PASSI + 1, "Invio spento nelle tre VMC")
    print(f"CONTI seme {seme}: {dict(sorted(conti.items()))}")  # noqa: T201
