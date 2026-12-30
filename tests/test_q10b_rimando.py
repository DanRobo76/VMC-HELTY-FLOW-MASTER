"""Quattro scelte Q10 (Q10B-3): la Velocità 1 scelta durante il Δ Temp. in corso non si rimanda dopo il ripristino di
fine allerta.

Caso (gemello largo dei casi X|PDR del giro Q9b, QC2): X|DELTA|s1|a2|L3.7|card_u|1|20.2|card_u|0|23.9|press|3|26.9|
card_u|1|32.9. Il Δ Temp. memorizza la Velocità 3 scelta dall'App; il tasto 1 alle 32,9, durante il Δ Temp. in corso
con la VMC alla Velocità 3 (il rimando di prima in viaggio), è l'ultima scelta: la Velocità 1 è quella del Δ Temp. e
non cambia la memoria (Foglio Logiche D6 «SCEGLIERE VELOCITA' 1 NON CAMBIA LA MEMORIA»), il Rimando non la segna per
il Δ (la VMC non era alla Velocità 1) e la rimandava alle 46,9, dopo il ripristino della Velocità 3 memorizzata a fine
allerta (38,0): il ripristino sembrava la velocità nuova di un'allerta finita senza la memoria. La VMC finiva alla
Velocità 1; atteso 3 (la velocità memorizzata, Foglio F6 «A FINE ALLERTA TORNA LA VELOCITA' DI PRIMA») o 0. Adesso la
variabile «velocita_1_durante_il_delta» del Rimando della Scelta (Velocità 1, scelta segnata del Δ Temp., sensore «Si»
e spia del Δ Temp. accesa alla scelta) ferma il rimando senza un'allerta in corso alla VMC (``allerta`` vuota).

Su 0ddd7f6 (con questo file copiato nella sua cartella tests) non passano 8 prove su 9: le 2 prove «rilievo» (la
variabile non c'è e la condizione finale rimanda), i 5 casi della variabile falsa per le altre scelte (la variabile non
c'è) e la descrizione; passa la prova «controllo» (rimando come prima senza la Velocità 1 scelta durante il Δ Temp.).
"""

from __future__ import annotations

import pytest
from homeassistant.core import HomeAssistant

from tests.test_v10312_rimando import (DELTA, MEMORIE, SPIA_DELTA, _imposta, _rendi, _rimando, _Stato, _vero)

V1 = "velocita_1_durante_il_delta"


def _variabile() -> str:
    return _rimando()["variables"][V1]


def _condizione_finale() -> str:
    (passo,) = [p for p in _rimando()["actions"]
                if str(p.get("alias", "")).startswith("Nessuna di queste allerte in corso")]
    return passo["value_template"]


def _delta(hass: HomeAssistant, sensore: str, spia: str, memoria: int | None) -> None:
    """Sensore del Δ Temp., la sua spia e la memoria accesa (``None``: nessuna)."""
    _imposta(hass, DELTA, sensore)
    _imposta(hass, SPIA_DELTA, spia)
    for k in ["0", "1", "2", "3", "4", "iperventilazione", "notturna", "freecooling"]:
        for nome in MEMORIE.values():
            _imposta(hass, nome.format(k), "off")
    if memoria is not None:
        _imposta(hass, MEMORIE["delta"].format(memoria), "on")


async def test_rilievo_q10b3_velocita_1_durante_il_delta(hass: HomeAssistant) -> None:
    """Velocità 1 scelta con il Δ Temp. in corso (memoria della Velocità 3 accesa): la variabile è vera."""
    _delta(hass, "Si", "on", 3)
    assert _vero(hass, _variabile(), {"codice": "00001", "allerta_scelta": "delta"}) is True


@pytest.mark.parametrize(("codice", "allerta_scelta", "sensore", "spia"), [
    ("00003", "delta", "Si", "on"),         # un'altra velocità: la memoria del Δ Temp. cambia
    ("00001", "", "Si", "on"),              # nessuna memoria del Δ Temp. accesa alla scelta
    ("00001", "pdr", "Si", "on"),           # memoria del Lim. Δ PdR, non del Δ Temp.
    ("00001", "delta", "No", "on"),         # Δ Temp. già finito alla scelta: regola di prima (scelta da rimandare)
    ("00001", "delta", "Si", "off"),        # Δ Temp. non ancora avviato (spia spenta)
])
async def test_variabile_q10b3_falsa_per_le_altre_scelte(hass: HomeAssistant, codice: str, allerta_scelta: str,
                                                         sensore: str, spia: str) -> None:
    """Le altre scelte: la variabile è falsa e il rimando resta come prima."""
    _delta(hass, sensore, spia, 3)
    assert _vero(hass, _variabile(), {"codice": codice, "allerta_scelta": allerta_scelta}) is False


def _variabili(**altre: object) -> dict:
    return {"allerta": "", "memoria": "", "interruttore_spento_dopo_la_scelta": False,
            "trigger": {"to_state": _Stato("00001|1768517860.0|scheda")}, **altre}


async def test_rilievo_q10b3_nessun_rimando_dopo_il_ripristino(hass: HomeAssistant) -> None:
    """Δ Temp. finito (ripristino della Velocità 3 fatto): con la Velocità 1 scelta durante il Δ non si rimanda."""
    _delta(hass, "No", "off", None)
    assert _vero(hass, _condizione_finale(), _variabili(**{V1: True})) is False


async def test_controllo_q10b3_rimando_come_prima(hass: HomeAssistant) -> None:
    """Senza la Velocità 1 scelta durante il Δ Temp. la scelta si rimanda come prima (nessuna allerta in corso)."""
    _delta(hass, "No", "off", None)
    assert _vero(hass, _condizione_finale(), _variabili(**{V1: False})) is True
    # allerta in corso alla VMC con la memoria spenta: niente da rimandare come prima, con o senza la variabile
    _delta(hass, "Si", "on", None)
    for valore in (False, True):
        variabili = _variabili(allerta="delta", memoria=MEMORIE["delta"].format("1"), **{V1: valore})
        assert _vero(hass, _condizione_finale(), variabili) is False


def test_descrizione_q10b3_dice_la_regola() -> None:
    descrizione = " ".join(_rimando()["description"].split())
    assert ("Non rimanda dopo il ripristino di fine allerta la Velocità 1 scelta durante il Δ Temp. in corso, anche "
            "con la VMC a un'altra velocità alla scelta: non cambia la memoria e a fine allerta torna la velocità "
            "memorizzata.") in descrizione
