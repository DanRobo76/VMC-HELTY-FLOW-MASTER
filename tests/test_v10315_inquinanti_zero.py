"""10.3.15 (punto 1 dei punti ambigui della 10.3.14, decisione del proprietario): Velocità 0 scelta con gli Inquinanti
partiti da VMC ferma, poi il Congelamento prima che arrivi il comando di avvio (o di riavvio) degli Inquinanti ancora in
viaggio: a fine Inquinanti torna la Velocità 0 scelta [Foglio Logiche C6 «CON INQUINANTI ATTIVI, SE SI SCEGLIE UNA
VELOCITA' LA LOGICA INQUINANTI RIPARTE DALLA VELOCITA' SCELTA; SE SI SCEGLIE VELOCITA' 0 NON CAMBIA NULLA», E7, A27 N.B.
«LA SCELTA FATTA CON UN COMANDO IN VIAGGIO NON SI CANCELLA», A28].

Causa (simulatore, Home Assistant 2026.11.2, prove ``p1-scratch``): il Congelamento legge la velocità con TIMING 0, così
la Velocità 1 dell'avvio degli Inquinanti mandata prima della scelta (o nello stesso decimo, o la sua ripetizione) che
arriva alla VMC durante il Congelamento faceva scattare il trigger della Velocità 1 del Congelamento come una velocità
scelta: la regola «velocità scelta durante il Congelamento con Inquinanti in corso» spegneva tutte le memorie degli
Inquinanti (anche la Partenza e Ritorno a Velocità 0) e il ramo Velocità 1 accendeva la memoria Velocità 1 del
Congelamento e degli Inquinanti. A fine Congelamento la VMC tornava a Velocità 1, gli Inquinanti ripartivano da lì e a
fine Inquinanti la VMC restava a Velocità 1 invece di tornare alla Velocità 0 scelta.

Dalla 10.3.15 la Velocità 1 letta durante il Congelamento (Spia Congelamento già accesa) con gli Inquinanti in corso,
quando l'ultima scelta del Registro Comandi e Scelte è un'altra velocità, è l'arrivo di un comando degli Inquinanti: le memorie restano e la VMC
torna a Velocità 0 come per la Velocità 0 letta. La Velocità 1 scelta davvero (Registro: ultima scelta Velocità 1) e le
altre velocità restano scelte come prima. Prove con i passi veri dell'Automazione VMC Master eseguiti da Home Assistant
(comandi di velocità finti) e con il modello nuovo reso anche dal motore della modalità nativa.

Sulla 35a8213 (10.3.14, con questo file copiato nella sua cartella tests) falliscono le prove con «punto1» nel nome e
passano quelle con «come_prima».
"""

from __future__ import annotations

import time
from typing import Any

import pytest
from homeassistant.core import HomeAssistant

from tests.test_b35_allerte import IP, LETTURA, MEMORIE_CO2, PARTENZA, SPIA_CO2, V1_PDR, _automazione
from tests.test_b36_allerte import MEMORIE_GELO, SPIA_GELO, _stato
from tests.test_v10312_rimando import SCELTA, _rendi
from tests.test_v10313_osservazioni import _comuni, _esegui_trigger, _letture

GELO_0 = "input_boolean.vmc_master_spia_velocita_0_congelamento"
GELO_1 = "input_boolean.vmc_master_spia_velocita_1_congelamento"
LETTURE = "input_text.vmc_master_ultime_letture_velocita"
# gli stessi aiutanti nella modalità nativa (il codice tradotto legge quelli)
NATIVE = {SPIA_CO2: "binary_sensor.vmc_master_spia_co2_o_voc",
          PARTENZA: "binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0",
          SPIA_GELO: "binary_sensor.vmc_master_congelamento_verifica_soglia_valore_spia"}
MEMORIE_INQUINANTI = [SPIA_CO2, PARTENZA, V1_PDR, *MEMORIE_CO2]


def _stati_congelamento(adesso: float, scelta: str, letta: str = "Velocità 1", inquinanti: bool = True,
                        **altri: str) -> dict[str, str]:
    """Inquinanti partiti da VMC ferma 9 s fa (Spia, Partenza e Ritorno a Velocità 0 e memoria Velocità 1 PdR accese,
    comando di avvio a Velocità 1 mandato allora), ``scelta`` registrata 5 s fa («codice|fonte»), Congelamento iniziato 4
    s fa a Velocità 0 (memoria Velocità 0 del Congelamento accesa); ora la VMC legge ``letta``."""
    codice, fonte = scelta.split("|")
    stati = {**_comuni(letta), SPIA_GELO: "on", **{m: "off" for m in MEMORIE_GELO}, GELO_0: "on",
             SCELTA: f"{codice}|{round(adesso - 5, 1)}|{fonte}",
             "input_text.vmc_master_ultimi_comandi_automazione": _letture(v0=adesso - 4, v1=adesso - 9),
             LETTURE: _letture(v0=adesso - 5)}
    if inquinanti:
        stati.update({SPIA_CO2: "on", PARTENZA: "on", V1_PDR: "on"})
    stati.update(altri)
    return stati


def _accese(hass: HomeAssistant, entita: list[str]) -> set[str]:
    return {e for e in entita if _stato(hass, e) == "on"}


# ------------------------------------------------------------------------------------------------ punto 1
@pytest.mark.parametrize("fonte", ["scheda", "lettura"], ids=["tasto_della_finestra_telecomando", "app_o_telecomando"])
async def test_punto1_arrivo_dell_avvio_inquinanti_non_e_una_scelta(hass: HomeAssistant, fonte: str) -> None:
    """G2|343 (tasto Velocità 0 della finestra Telecomando 4 s dopo l'avvio, latenza 4,5 s) e G2|483 (Velocità 0
    dall'App 7 s dopo l'avvio, arriva la ripetizione dell'avvio): la Velocità 1 dell'avvio degli Inquinanti arriva
    durante il Congelamento. Le memorie degli Inquinanti restano, la memoria del Congelamento resta la Velocità 0 e la
    VMC torna a Velocità 0 (35a8213: memorie Inquinanti spente, memoria Velocità 1 del Congelamento, nessun comando; a
    fine Inquinanti la VMC restava a Velocità 1)."""
    adesso = time.time()
    comandi = await _esegui_trigger(hass, "spia_velocita_1_congelamento",
                                    _stati_congelamento(adesso, f"00000|{fonte}"))
    assert comandi[:1] == ["vmc_master_velocita_0"]
    assert _accese(hass, MEMORIE_INQUINANTI) == {SPIA_CO2, PARTENZA, V1_PDR}
    assert _accese(hass, MEMORIE_GELO) == {GELO_0}


async def test_punto1_riavvio_dopo_la_memoria_velocita_0_degli_inquinanti(hass: HomeAssistant) -> None:
    """Velocità 0 scelta e memorizzata dagli Inquinanti (memoria Velocità 0 accesa, ritorno a Velocità 0 spento), poi
    il comando Velocità 1 di un riavvio degli Inquinanti mandato prima della scelta che arriva durante il Congelamento:
    resta la memoria Velocità 0 degli Inquinanti (35a8213: spenta, la Velocità 1 diventava la memoria)."""
    adesso = time.time()
    m0 = "input_boolean.vmc_master_spia_velocita_0_co2_o_voc"
    stati = _stati_congelamento(adesso, "00000|scheda", inquinanti=False, **{SPIA_CO2: "on", m0: "on"})
    comandi = await _esegui_trigger(hass, "spia_velocita_1_congelamento", stati)
    assert comandi[:1] == ["vmc_master_velocita_0"]
    assert _accese(hass, MEMORIE_INQUINANTI) == {SPIA_CO2, m0}
    assert _accese(hass, MEMORIE_GELO) == {GELO_0}


# ------------------------------------------------------------------------------------------------ controlli
async def test_come_prima_velocita_1_scelta_durante_il_congelamento(hass: HomeAssistant) -> None:
    """Controllo (G9): Velocità 1 scelta davvero dall'App durante il Congelamento (Registro: ultima scelta Velocità 1):
    la logica Inquinanti riparte dalla velocità scelta (C6): memorie Inquinanti spente, memoria Velocità 1 del
    Congelamento e la VMC torna a Velocità 0 per il Congelamento."""
    adesso = time.time()
    comandi = await _esegui_trigger(hass, "spia_velocita_1_congelamento",
                                    _stati_congelamento(adesso, "00001|lettura"))
    assert comandi[:1] == ["vmc_master_velocita_0"]   # la VMC resta ferma durante il Congelamento
    assert _accese(hass, [SPIA_CO2, PARTENZA, V1_PDR]) == set()
    assert _accese(hass, MEMORIE_GELO) == {GELO_1}


async def test_come_prima_altra_velocita_durante_il_congelamento(hass: HomeAssistant) -> None:
    """Controllo: Velocità 2 letta durante il Congelamento con gli Inquinanti in corso (non è la velocità dei comandi
    degli Inquinanti): è una velocità scelta come prima."""
    adesso = time.time()
    comandi = await _esegui_trigger(hass, "spia_velocita_2_congelamento",
                                    _stati_congelamento(adesso, "00000|scheda", letta="Velocità 2"))
    assert comandi[:1] == ["vmc_master_velocita_0"]   # la VMC resta ferma durante il Congelamento
    assert _accese(hass, [SPIA_CO2, PARTENZA, V1_PDR]) == set()
    assert _accese(hass, MEMORIE_GELO) == {"input_boolean.vmc_master_spia_velocita_2_congelamento"}


async def test_come_prima_velocita_1_letta_all_inizio_del_congelamento(hass: HomeAssistant) -> None:
    """Controllo: all'inizio del Congelamento (Spia Congelamento ancora spenta, trigger della Velocità 1 del
    Congelamento con la VMC a Velocità 1 degli Inquinanti partiti da VMC ferma) la Velocità 1 è la velocità in uso: diventa
    la memoria del Congelamento e degli Inquinanti come prima (C6: a fine allerta ripristino della velocità in uso)."""
    adesso = time.time()
    stati = _stati_congelamento(adesso, "00000|scheda", **{SPIA_GELO: "off", GELO_0: "off"})
    comandi = await _esegui_trigger(hass, "spia_velocita_1_congelamento", stati)
    assert comandi[:1] == ["vmc_master_velocita_0"]
    assert _accese(hass, MEMORIE_GELO) == {GELO_1}
    assert _accese(hass, MEMORIE_INQUINANTI) == {SPIA_CO2, PARTENZA, V1_PDR,
                                                 "input_boolean.vmc_master_spia_velocita_1_co2_o_voc"}


async def test_come_prima_velocita_1_senza_inquinanti(hass: HomeAssistant) -> None:
    """Controllo: senza Inquinanti in corso la Velocità 1 letta durante il Congelamento diventa la memoria del
    Congelamento come prima (nessun comando degli Inquinanti può essere in viaggio)."""
    adesso = time.time()
    comandi = await _esegui_trigger(hass, "spia_velocita_1_congelamento",
                                    _stati_congelamento(adesso, "00000|scheda", inquinanti=False))
    assert comandi[:1] == ["vmc_master_velocita_0"]   # la VMC resta ferma durante il Congelamento
    assert _accese(hass, MEMORIE_GELO) == {GELO_1}


# ------------------------------------------------------------------------------------------------ modello nativo
def _modello_arrivo() -> str:
    trovati: list[str] = []

    def visita(nodo: Any) -> None:
        if isinstance(nodo, dict):
            if "arrivo_comando_inquinanti" in nodo.get("variables", {}):
                trovati.append(nodo["variables"]["arrivo_comando_inquinanti"])
            for v in nodo.values():
                visita(v)
        elif isinstance(nodo, list):
            for v in nodo:
                visita(v)

    visita(_automazione()["actions"])
    assert len(trovati) == 1
    return trovati[0]


@pytest.mark.parametrize(("tid", "gelo", "codice", "inquinanti", "partenza", "atteso"), [
    ("spia_velocita_1_congelamento", "on", "00000", "on", "on", True),
    ("spia_velocita_1_congelamento", "on", "00004", "on", "off", True),
    ("spia_velocita_1_congelamento", "on", "00000", "off", "on", True),
    ("spia_velocita_1_congelamento", "off", "00000", "on", "on", False),   # inizio del Congelamento: velocità in uso
    ("spia_velocita_1_congelamento", "on", "00001", "on", "on", False),
    ("spia_velocita_1_congelamento", "on", "00000", "off", "off", False),
    ("spia_velocita_2_congelamento", "on", "00000", "on", "on", False),
    ("Congelamento ON", "off", "00000", "on", "on", False),
])
async def test_punto1_modello_uguale_nel_motore_nativo(hass: HomeAssistant, tid: str, gelo: str, codice: str,
                                                       inquinanti: str, partenza: str, atteso: bool) -> None:
    """Il modello nuovo reso da Home Assistant e dal codice tradotto della modalità nativa dà lo stesso risultato."""
    adesso = time.time()
    hass.states.async_set(SCELTA, f"{codice}|{round(adesso - 5, 1)}|scheda")
    for entita, stato in ((SPIA_CO2, inquinanti), (PARTENZA, partenza), (SPIA_GELO, gelo)):
        hass.states.async_set(entita, stato)
        hass.states.async_set(NATIVE[entita], stato)
    hass.states.async_set(IP, "ON-Line")
    hass.states.async_set(LETTURA, "Velocità 1")
    reso = _rendi(hass, _modello_arrivo(), {"trigger": {"id": tid, "platform": "template"}})
    assert reso.strip() == str(atteso)


# ------------------------------------------------------------------------------------------------ struttura
def _scelta_della_velocita_del_congelamento() -> list[dict[str, Any]]:
    """Le opzioni del choose «Attivazione Velocità Spia Congelamento in Funzione della Tipologia di Velocità»."""
    trovati: list[list[dict[str, Any]]] = []

    def visita(nodo: Any) -> None:
        if isinstance(nodo, dict):
            if str(nodo.get("alias", "")).startswith("Attivazione Velocità Spia Congelamento") and "choose" in nodo:
                trovati.append(nodo["choose"])
            for v in nodo.values():
                visita(v)
        elif isinstance(nodo, list):
            for v in nodo:
                visita(v)

    visita(_automazione()["actions"])
    assert len(trovati) == 1
    return trovati[0]


def test_punto1_struttura_dell_opzione_velocita_0() -> None:
    """L'opzione Velocità 0 del Congelamento ha tre condizioni in più delle sue gemelle (l'arrivo di un comando
    degli Inquinanti, dal giro 7 la ripartenza della VMC dopo un'interruzione e dal giro Q7a l'arrivo letto di un tasto
    mandato prima del tasto 0): per questo esce dalla famiglia di test_controlli_gemelli, qui si controllano le sue condizioni.
    Le altre 7 opzioni hanno le 2 condizioni di sempre (trigger della velocità, inizio del Congelamento a quella
    velocità)."""
    opzioni = _scelta_della_velocita_del_congelamento()
    assert len(opzioni) == 8
    condizioni = [o["conditions"][0]["conditions"] for o in opzioni]
    assert condizioni[0][0]["id"] == ["spia_velocita_0_congelamento"]
    assert "== 'Velocità 0'" in condizioni[0][1]["value_template"]
    assert condizioni[0][2]["value_template"] == "{{ arrivo_comando_inquinanti }}"
    # quattro scelte Q7 (FZ-C): anche l'arrivo letto di un tasto mandato prima del tasto 0 (prima 4 condizioni)
    assert condizioni[0][3]["value_template"] == "{{ arrivo_tasto_prima_dello_zero != '' }}"
    # 10.3.15 giro 7 (D-F4): anche la ripartenza della VMC dopo un'interruzione della corrente (vale come un Black-Out)
    assert condizioni[0][4]["value_template"] == "{{ ripartenza_vmc }}"
    assert len(condizioni[0]) == 5
    assert all(len(c) == 2 for c in condizioni[1:])
    assert condizioni[1][0]["id"] == ["spia_velocita_1_congelamento"]
