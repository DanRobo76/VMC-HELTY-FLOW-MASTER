"""10.3.12, audit della 10.3.12 (rilievo A2-D1): «velocità raggiunta letta dopo il comando».

La correzione di A2-R2 (10.3.12) faceva confermare un comando con la velocità uguale a quella di prima solo se la
velocità era leggibile ADESSO, al controllo del ciclo (circa 4 s dopo il comando). Se la VMC rispondeva alle letture
subito dopo il comando con la velocità giusta e poi smetteva di rispondere prima del controllo, il comando risultava non
eseguito: comando ripetuto 5 volte e falsa Spia Comando non eseguito del Calendario all'entrata in una Fascia con la
velocità uguale a quella in uso (simulatore: Spia accesa a 166,31 s e comandi a 127,26 / 131,31 / 138,31 / 145,31 /
152,31 / 159,31 s; sulla 10.3.11 un solo comando e nessuna Spia).

Ora vale «letta dopo il comando»: l'ora dell'ultima lettura riuscita della velocità è dopo l'ora del comando
(``ora_prima_del_comando``). Con la velocità leggibile è il ``last_reported`` della lettura (sensore tcp «status
ventola»); con la velocità non leggibile è l'ora che l'«Ultima Lettura Valida Stato Ventola» annota quando una lettura
fallisce dopo una lettura valida (attributo nuovo ``ora_ultima_lettura_riuscita``: il ``last_reported`` della lettura
valida di prima; stato e «lettura_prima_dell_interruzione» restano). Stessa espressione nei 705 controlli della classe
(360 negli script delle Fasce, 345 nell'automazione: 210 «until» + 135 controlli dopo il ciclo) e nei 47 modelli nativi
che li traducono (generato_fase4, rigenerato); attributo uguale nell'integrazione nativa (``nativa/vmc.py``,
``nativa/memoria.py``).

Ogni prova qui sotto fallisce su 544baef (10.3.12 prima di questa correzione) e passa dopo.
"""

from __future__ import annotations

import re
from collections.abc import Iterator
from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import Any

import pytest
from homeassistant.core import CoreState, HomeAssistant, State
from homeassistant.helpers.template import Template, result_as_boolean
from homeassistant.setup import async_setup_component
from homeassistant.util import yaml as hay

from custom_components.vmc_master import trasforma

from .nativa.test_vmc_nativa import _porta_chiusa, _prepara, _ricorda, _vmgh, vmc_finta  # noqa: F401

PKG = Path(__file__).resolve().parents[1] / "custom_components" / "vmc_master" / "package"
LETTURA = "sensor.vmc_master_status_ventola_lettura_codice_interpretato"
STATUS = "sensor.vmc_master_status_ventola"
MEMORIZZATA = "sensor.vmc_master_status_ventola_memorizzata"
SCELTE = "input_text.vmc_master_ultima_scelta_utente"
ORA_LETTURA = "ora_ultima_lettura_riuscita"
PRIMA = f"(states('{LETTURA}') != vel_prima_del_comando or not is_state('{STATUS}', 'unavailable'))"
DOPO = (f"(states('{LETTURA}') != vel_prima_del_comando or (as_timestamp(states.{STATUS}.last_reported, 0) | round(1) "
        f"if not is_state('{STATUS}', 'unavailable') else state_attr('{MEMORIZZATA}', '{ORA_LETTURA}') | float(0)) > "
        f"ora_prima_del_comando | float(0))")
# i 705 controlli della classe: 360 negli script delle Fasce, 345 nell'automazione (210 until + 135 dopo il ciclo);
# 10.3.13 (audit B1-X4): 707, +2 nell'automazione (until e controllo dopo il ciclo della velocità tenuta alla fine delle
# allerte con un'attesa)
# 10.3.14 (C1-N2, seconda Velocità 0): +20 nell'automazione, la stessa espressione dentro i 20 passi d'attesa dei cicli
# del riavvio degli Inquinanti (ruolo «attesa»: 0 s con il comando confermato, letto dopo il comando)
# 10.3.15 giro 10 (QF4 = A, D-F6): +8, l'until del ciclo della velocità di fine allerta negli 8 rami del ripristino dopo il Black-Out
# 10.3.15 giro 13 (g13-f1, A23): automazione 375 -> 405, le 30 attese della conferma dei cicli del ripristino dopo il
# Black-Out (``wait_template`` con l'until del loro ciclo: ruolo «until»)
ATTESI = {"vmc_master.yaml": 360, "vmc_master_automazione.txt": 405}
ETICHETTE = ("Velocità 0", "Velocità 1", "Velocità 2", "Velocità 3", "Velocità 4", "Iperventilazione", "Notturna",
             "Free Cooling")
T0 = datetime(2026, 12, 10, 10, 0, 0, tzinfo=UTC)
_CACHE: dict[str, Any] = {}


def _carica(nome: str) -> Any:
    """File del package come arriva nell'HA dell'utente (vmc_master.yaml senza le sezioni CLONA e INSTALLA)."""
    if nome not in _CACHE:
        testo = (PKG / nome).read_text(encoding="utf-8").replace("\r\n", "\n")
        if nome == "vmc_master.yaml":
            testo = trasforma.rimuovi_sezioni_solo_master(testo)
        _CACHE[nome] = hay.parse_yaml(testo)
    return _CACHE[nome]


def _visita(nodo: Any, percorso: tuple = ()) -> Iterator[tuple[tuple, Any]]:
    yield percorso, nodo
    if isinstance(nodo, dict):
        for k, v in nodo.items():
            yield from _visita(v, (*percorso, k))
    elif isinstance(nodo, list):
        for i, v in enumerate(nodo):
            yield from _visita(v, (*percorso, i))


_BOOLEANI = re.compile(r"\b(?:input_boolean|binary_sensor)\.vmc_master_\w+")


def _controlli() -> list[tuple[str, str, str]]:
    """(file, ruolo, template) dei controlli della classe: «velocità raggiunta» seguita dal controllo della lettura
    dopo il comando (forma nuova o forma di 544baef). Ruolo «until» (il ciclo si ferma se vero) o «dopo» (controllo
    «not (...)» dopo il ciclo: il comando è eseguito se falso); 10.3.14 (C1-N2): ruolo «attesa» (``seconds`` del passo
    d'attesa dopo una seconda Velocità 0: 0 s se il comando è confermato)."""
    uscita = []
    for nome in ATTESI:
        for percorso, n in _visita(_carica(nome)):
            if isinstance(n, str) and (DOPO in n or PRIMA in n):
                ruolo = "attesa" if percorso[-1:] == ("seconds",) else "dopo" if n.startswith("{{ not (") else "until"
                uscita.append((nome, ruolo, n))
    return uscita


def _stati_base(hass: HomeAssistant) -> None:
    for e, v in {"input_number.vmc_master_attesa_blackout_rilevazione": "32",
                 "binary_sensor.vmc_master_black_out_rilevato": "off",
                 "sensor.vmc_master_status_ip_interfaccia": "ON-Line",
                 "input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario": "off",
                 SCELTE: ""}.items():
        hass.states.async_set(e, v)


def _variabili(x: str, ora: float) -> dict[str, Any]:
    """Variabili del ciclo: velocità di prima del comando = velocità del comando (caso di A2-R2 e A2-D1)."""
    # 10.3.15 giro 10 (QF4 = A, D-F6): ``nome_fine_allerta``, la velocità del ciclo della velocità di fine allerta al
    # ripristino dopo il Black-Out
    return {"vel_prima_del_comando": x, "ora_prima_del_comando": ora, "velocita_finale": x, "velocita_del_comando": x,
            "velocita_tenuta": x, "nome_fine_allerta": x}


def _confermato(hass: HomeAssistant, ruolo: str, testo: str, variabili: dict[str, Any]) -> bool:
    if ruolo == "attesa":
        # 10.3.14 (C1-N2): passo d'attesa con la Velocità 0 scelta di nuovo 1 s dopo il comando: confermato = 0 s
        hass.states.async_set(SCELTE, f"00000|{variabili['ora_prima_del_comando'] + 1.0}|scheda")
        secondi = float(Template(testo, hass).async_render(variabili))
        hass.states.async_set(SCELTE, "")
        return secondi == 0
    v = result_as_boolean(Template(testo, hass).async_render(variabili))
    return v if ruolo == "until" else not v


# ------------------------------------------------------------------------------------------------ forma (classe intera)
def test_d1_ogni_controllo_ha_la_lettura_dopo_il_comando() -> None:
    """I 705 controlli «velocità raggiunta letta dopo il comando» hanno tutti la stessa espressione nuova (ora
    dell'ultima lettura riuscita dopo l'ora del comando) e nessuno quella di 544baef («leggibile adesso»); l'ora del
    comando c'è in ogni ciclo (stessi 705 nell'albero YAML)."""
    for nome, attesi in ATTESI.items():
        testo = (PKG / nome).read_text(encoding="utf-8")
        assert testo.count(DOPO) == attesi, (nome, testo.count(DOPO))
        assert testo.count(PRIMA) == 0, nome
        assert testo.count("not is_state('sensor.vmc_master_status_ventola', 'unavailable'))") == 0, nome
    controlli = _controlli()
    assert {n: sum(1 for f, _r, _t in controlli if f == n) for n in ATTESI} == ATTESI
    assert sum(r == "dopo" for _f, r, _t in controlli) == 136
    # 10.3.14 (C1-N2): i 20 passi d'attesa dopo una seconda Velocità 0 dei cicli del riavvio degli Inquinanti
    assert sum(r == "attesa" for _f, r, _t in controlli) == 20


# ------------------------------------------------------------------------------------------------ resa (Home Assistant)
async def test_d1_letta_dopo_il_comando_e_poi_muta_conferma(hass: HomeAssistant, freezer) -> None:
    """Ogni controllo dei 705, reso con il motore dei template di Home Assistant, con la VMC già alla velocità del
    comando prima del comando (Status Ventilazione = velocità di prima), senza scelte dell'utente, per ognuna delle 8
    velocità (anche i controlli con la velocità del comando calcolata da altre entità):
    - A2-D1: velocità letta 1 s dopo l'ora del comando e poi non più leggibile (ultima lettura riuscita annotata
      dall'Ultima Lettura Valida): stesso esito della velocità leggibile e letta dopo il comando, cioè CONFERMATO
      quando la velocità è quella del comando (su 544baef no: il ciclo ripeteva il comando);
    - A2-R2 (resta): ultima lettura riuscita 1 s prima del comando, velocità non leggibile: mai confermato;
    - velocità leggibile ma letta l'ultima volta prima del comando (nessuna lettura dopo l'invio): mai confermato
      (su 544baef confermato: bastava «leggibile adesso»)."""
    freezer.move_to(T0)
    _stati_base(hass)
    adesso = T0.timestamp()
    controlli = _controlli()
    # 10.3.14 (C1-N2): +20 passi d'attesa (ruolo «attesa») dei cicli del riavvio degli Inquinanti
    # 10.3.15 giro 10 (QF4 = A, D-F6): +8, l'until del ciclo della velocità di fine allerta negli 8 rami del ripristino dopo il Black-Out
    # 10.3.15 giro 13 (g13-f1, A23): +30, le attese della conferma dei cicli del ripristino dopo il Black-Out
    assert len(controlli) == 765
    for b in {b for _n, _r, testo in controlli for b in _BOOLEANI.findall(testo)}:
        hass.states.async_set(b, "off")
    sbagliati: list[tuple[str, ...]] = []
    mai: list[str] = []
    for nome, ruolo, testo in controlli:
        esiti = []
        for x in ETICHETTE:
            hass.states.async_set(LETTURA, x)
            # velocità leggibile: ultima lettura adesso (last_reported), dopo l'ora del comando
            hass.states.async_set(STATUS, "VMGO,00003,00000")
            letta = _confermato(hass, ruolo, testo, _variabili(x, round(adesso - 3.0, 1)))
            if _confermato(hass, ruolo, testo, _variabili(x, round(adesso + 3.0, 1))):
                sbagliati.append(("leggibile ma non letta dopo il comando: confermato", nome, x, testo[:90]))
            # velocità non leggibile adesso (da 0 s: le uscite dei 32 s non c'entrano)
            hass.states.async_set(STATUS, "unavailable")
            hass.states.async_set(MEMORIZZATA, _vmgh(3).decode(), {ORA_LETTURA: round(adesso - 2.0, 1)})
            if _confermato(hass, ruolo, testo, _variabili(x, round(adesso - 3.0, 1))) != letta:
                sbagliati.append(("letta dopo il comando e poi muta: esito diverso", nome, x, testo[:90]))
            if _confermato(hass, ruolo, testo, _variabili(x, round(adesso - 1.0, 1))):
                sbagliati.append(("ultima lettura prima del comando: confermato", nome, x, testo[:90]))
            esiti.append(letta)
        if not any(esiti):
            mai.append(testo[:300])
    assert sbagliati == [], (len(sbagliati), sbagliati[:5])
    # ogni controllo conferma la velocità del suo comando (1 delle 8) tranne i 2 della fine Inquinanti che con le spie
    # spente non hanno una velocità da confermare (la loro uscita è un'altra)
    assert len(mai) == 2, mai


def _blocco_memorizzata() -> dict[str, Any]:
    for blocco in _carica("vmc_master.yaml")["template"]:
        if any(s.get("default_entity_id") == MEMORIZZATA for s in blocco.get("sensor", []) or []):
            return blocco
    raise AssertionError("blocco dell'Ultima Lettura Valida Stato Ventola non trovato")


async def test_d1_ultima_lettura_valida_annota_l_ora_della_lettura_riuscita(hass: HomeAssistant, freezer) -> None:
    """Il sensore a trigger «Ultima Lettura Valida Stato Ventola» del package, vero, in Home Assistant: quando la
    lettura fallisce dopo letture valide (anche uguali, che cambiano solo il last_reported) annota l'ora dell'ultima
    lettura riuscita con un decimale; stato, last_changed e «lettura_prima_dell_interruzione» restano. Al ritorno della
    lettura l'ora resta (con la velocità leggibile vale il last_reported della lettura); un'altra lettura fallita la
    riscrive. Su 544baef l'attributo non c'è."""
    freezer.move_to(T0)
    hass.states.async_set(STATUS, "unknown")
    assert await async_setup_component(hass, "template", {"template": [_blocco_memorizzata()]})
    await hass.async_block_till_done()
    v3 = _vmgh(3).decode()

    async def lettura(secondi: float, valore: str) -> State:
        freezer.tick(timedelta(seconds=secondi))
        hass.states.async_set(STATUS, valore)
        await hass.async_block_till_done()
        stato = hass.states.get(MEMORIZZATA)
        assert stato is not None
        return stato

    m = await lettura(1, v3)
    assert m.state == v3 and m.attributes[ORA_LETTURA] == 0
    prima_cambio = m.last_changed
    await lettura(5, v3)  # letture uguali: cambia solo il last_reported della lettura
    await lettura(1.04, v3)
    ultima = hass.states.get(STATUS).last_reported
    assert ultima.timestamp() == pytest.approx(T0.timestamp() + 7.04)
    m = await lettura(1.5, "unavailable")
    assert m.state == v3 and m.last_changed == prima_cambio
    assert m.attributes[ORA_LETTURA] == round(T0.timestamp() + 7.04, 1) == round(ultima.timestamp(), 1)
    assert m.attributes["lettura_prima_dell_interruzione"] == ""
    # ritorno della lettura dopo l'interruzione: lettura di prima annotata, ora dell'ultima lettura riuscita invariata
    m = await lettura(10, v3)
    assert m.attributes["lettura_prima_dell_interruzione"] == f"00003|{round(prima_cambio.timestamp(), 1)}"
    assert m.attributes[ORA_LETTURA] == round(T0.timestamp() + 7.04, 1)
    # nuova lettura fallita: ora della lettura appena tornata, «lettura_prima_dell_interruzione» resta
    m = await lettura(2, "unavailable")
    assert m.attributes[ORA_LETTURA] == round(T0.timestamp() + 18.54, 1)
    assert m.attributes["lettura_prima_dell_interruzione"] == f"00003|{round(prima_cambio.timestamp(), 1)}"
    assert m.state == v3 and m.last_changed == prima_cambio
    # una lettura «unknown» non è una lettura fallita dopo una lettura valida: nulla cambia
    await lettura(1, v3)
    m = await lettura(1, "unknown")
    assert m.attributes[ORA_LETTURA] == round(T0.timestamp() + 18.54, 1)


# ------------------------------------------------------------------------------------------------ integrazione nativa
@pytest.mark.usefixtures("socket_enabled")
@pytest.mark.parametrize("expected_lingering_timers", [True])
async def test_d1_nativa_annota_l_ora_come_il_package(
    hass: HomeAssistant, vmc_finta, aioclient_mock, freezer  # noqa: F811
) -> None:
    """La VMC nativa (letture vere da una VMC finta): stesso attributo del sensore a trigger del package. Letture
    valide (anche uguali), poi la VMC non risponde: l'Ultima Lettura Valida annota l'ora dell'ultima lettura riuscita;
    una lettura fallita dei sensori (non dello stato ventola) non la tocca; al ritorno resta."""
    freezer.move_to(T0)
    vmc = await _prepara(hass, vmc_finta, aioclient_mock)
    await vmc.avvia()  # Home Assistant già avviato (ricarica): i trigger sono attivi subito
    await hass.async_block_till_done()
    s = hass.states.get
    freezer.tick(timedelta(seconds=5))
    vmc_finta.risposte["VMGH?"] = _vmgh(4)
    await vmc.letture["sensor.status_ventola"].async_refresh()
    await hass.async_block_till_done()
    assert s(MEMORIZZATA).attributes[ORA_LETTURA] == 0
    cambio = s(MEMORIZZATA).last_changed
    freezer.tick(timedelta(seconds=5))
    await vmc.letture["sensor.status_ventola"].async_refresh()  # stessa lettura: solo last_reported
    await hass.async_block_till_done()
    assert s(STATUS).last_reported.timestamp() == pytest.approx(T0.timestamp() + 10)
    assert s(MEMORIZZATA).last_changed == cambio
    porta = vmc.client.porta
    vmc.client.porta = await _porta_chiusa()
    freezer.tick(timedelta(seconds=3))
    await vmc.letture["sensor.sensori"].async_refresh()  # lettura fallita di un'altra lettura memorizzata
    await hass.async_block_till_done()
    assert s(MEMORIZZATA).attributes[ORA_LETTURA] == 0
    # ultima lettura riuscita (anche quella periodica ogni 5 s, se nel frattempo è scattata)
    riuscita = s(STATUS).last_reported
    assert s(STATUS).state == _vmgh(4).decode() and riuscita.timestamp() >= T0.timestamp() + 10
    await vmc.letture["sensor.status_ventola"].async_refresh()
    await hass.async_block_till_done()
    assert s(STATUS).state == "unavailable"
    memoria = s(MEMORIZZATA)
    assert memoria.state == _vmgh(4).decode() and memoria.last_changed == cambio
    assert memoria.attributes[ORA_LETTURA] == round(riuscita.timestamp(), 1)
    assert memoria.attributes["lettura_prima_dell_interruzione"] == ""
    freezer.tick(timedelta(seconds=5))
    vmc.client.porta = porta
    await vmc.letture["sensor.status_ventola"].async_refresh()
    await hass.async_block_till_done()
    memoria = s(MEMORIZZATA)
    assert memoria.attributes[ORA_LETTURA] == round(riuscita.timestamp(), 1)
    assert memoria.attributes["lettura_prima_dell_interruzione"] == f"00004|{round(cambio.timestamp(), 1)}"
    vmc.ferma()


@pytest.mark.usefixtures("socket_enabled")
@pytest.mark.parametrize("expected_lingering_timers", [True])
async def test_d1_nativa_ripristina_l_ora_al_riavvio(
    hass: HomeAssistant, vmc_finta, aioclient_mock, freezer  # noqa: F811
) -> None:
    """Al riavvio l'ora dell'ultima lettura riuscita torna con l'Ultima Lettura Valida (come il sensore a trigger del
    package, che ripristina i suoi attributi) e la regola di avvio la lascia."""
    freezer.move_to(T0)
    _ricorda(hass, [State(MEMORIZZATA, _vmgh(3).decode(),
                          {"lettura_prima_dell_interruzione": "", ORA_LETTURA: 1765360000.4})])
    hass.set_state(CoreState.not_running)
    vmc = await _prepara(hass, vmc_finta, aioclient_mock)
    await vmc.avvia()
    await hass.async_block_till_done()
    assert hass.states.get(MEMORIZZATA).attributes[ORA_LETTURA] == 1765360000.4
    await vmc._avviato(None)  # regola di avvio (trigger «homeassistant: start»)
    await hass.async_block_till_done()
    assert hass.states.get(MEMORIZZATA).attributes[ORA_LETTURA] == 1765360000.4
    vmc.ferma()


# ------------------------------------------------------------------------------------------------ motore nativo
_ENTITA = re.compile(r"\b(?:input_boolean|input_number|input_text|input_select|binary_sensor|sensor)\.vmc_master_\w+")


async def test_d1_motore_nativo_letta_dopo_il_comando(hass: HomeAssistant, freezer) -> None:
    """I 91 modelli (10.3.12: 79; 10.3.13, audit B1-N1: +12) del motore nativo (generato_fase4) con il controllo
    della classe, resi con il motore nativo e con Home Assistant (stesso testo Jinja, nomi della fase 4): testi uguali e
    - A2-D1: velocità letta dopo il comando e poi non leggibile: confermato (su 544baef no);
    - ultima lettura riuscita prima del comando: non confermato (A2-R2)."""
    from custom_components.vmc_master.nativa.motore.contesto import Contesto
    from custom_components.vmc_master.nativa.motore.generato_fase4 import modelli as M4
    from tests.nativa.motore.traduci_fase4 import mappa_fase4

    freezer.move_to(T0)
    mappa = mappa_fase4().entita
    c = Contesto(hass)
    funzioni = [getattr(M4, n) for n in dir(M4) if n[:1] == "m" and n[1:].isdigit()]
    modelli = [f for f in funzioni if DOPO in getattr(f, "sorgente", "") or PRIMA in getattr(f, "sorgente", "")]
    # 10.3.13 (audit B1-N1): +12 dei cicli del riavvio degli Inquinanti; audit B1-X4: +2 del ciclo della velocità
    # tenuta alla fine delle allerte con un'attesa; 10.3.14: +7 (C1-N2) i passi d'attesa dopo una seconda Velocità 0
    # dei cicli del riavvio degli Inquinanti (uno per velocità), +22 (R2, Velocità 0 nello stesso decimo del comando)
    # i testi diventati distinti dei cicli di avvio degli Inquinanti e dell'Umidità (15 until e 7 condizioni negate);
    # 10.3.15 giro 7 (D-G2, Foglio D6 e A29): +2, l'until e la condizione negata del ciclo dell'avvio del Δ Temp. dalla
    # Velocità 0, diventati distinti con l'uscita della Velocità 0 scelta con la Free Cool./Heat. sospesa
    # 10.3.15 giro 10 (QF4 = A, D-F6): +1, l'until del ciclo della velocità di fine allerta, uguale negli 8 rami del ripristino dopo il Black-Out (un modello solo)
    # 10.3.15 giro 13 (g13-c): +2, l'until e la condizione negata dei 2 cicli «PdR Vel. 0 con Spia Free» (testo nuovo)
    assert len(modelli) == 127, len(modelli)
    assert sum(f.sorgente.startswith("{{ ([0, ") for f in modelli) == 7
    adesso = T0.timestamp()

    def imposta(stati: dict[str, Any]) -> None:
        for e, v in stati.items():
            valore, attributi = (v, None) if isinstance(v, str) else v
            hass.states.async_set(mappa.get(e, e), valore, attributi)

    def ferma(f: Any, variabili: dict[str, Any]) -> bool:
        attesa = f.sorgente.startswith("{{ ([0, ")
        if attesa:  # 10.3.14 (C1-N2): passo d'attesa, Velocità 0 scelta di nuovo 1 s dopo il comando
            imposta({SCELTE: f"00000|{variabili['ora_prima_del_comando'] + 1.0}|scheda"})
        nativa = c.testo(f, variabili)
        testo = _ENTITA.sub(lambda m: mappa.get(m.group(0), m.group(0)), f.sorgente)
        assert nativa == Template(testo, hass).async_render(variabili, parse_result=False), f.__name__
        if attesa:
            imposta({SCELTE: ""})
            return float(nativa) == 0
        return nativa == ("False" if f.sorgente.startswith("{{ not (") else "True")

    for f in modelli:
        for e in set(_ENTITA.findall(f.sorgente)):
            if e.startswith(("input_boolean.", "binary_sensor.")):
                imposta({e: "off"})
    imposta({"input_number.vmc_master_attesa_blackout_rilevazione": "32",
             "sensor.vmc_master_status_ip_interfaccia": "ON-Line", SCELTE: ""})
    sbagliati = []
    mai = []
    for f in modelli:
        esiti = []
        for x in ETICHETTE:
            imposta({LETTURA: x, STATUS: "VMGO,00003,00000"})
            letta = ferma(f, _variabili(x, round(adesso - 3.0, 1)))
            imposta({STATUS: "unavailable", MEMORIZZATA: (_vmgh(3).decode(), {ORA_LETTURA: round(adesso - 2.0, 1)})})
            if ferma(f, _variabili(x, round(adesso - 3.0, 1))) != letta:
                sbagliati.append(("letta dopo il comando e poi muta: esito diverso", f.__name__, x))
            if ferma(f, _variabili(x, round(adesso - 1.0, 1))):
                sbagliati.append(("ultima lettura prima del comando: confermato", f.__name__, x))
            esiti.append(letta)
        if not any(esiti):
            mai.append(f.sorgente[:300])
    assert sbagliati == [], (len(sbagliati), sbagliati[:5])
    # i 2 controlli della Velocità 1 della Free Cool./Heat. «un solo avvio» confermano solo con la sua spia accesa
    assert len(mai) == 2, mai
