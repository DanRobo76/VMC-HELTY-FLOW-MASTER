"""Quattro scelte Q6a (Q6A-2): memoria della Velocità 1 degli Inquinanti partiti da 0 (variabili
«qc6_velocita_1_cambiata» e «velocita_1_cambiata_non_memorizzata», e il blocco q6 di «tasto_mai_letto_inquinanti»), con il
comando 1 dell'automazione annotato nello stesso decimo di un tasto di un'altra velocità.

Caso: ``T4|CO2|s0|a2|L3.7|card_u|0|24.0|card_u|0|34.9|card_u|0|37.0|card_u|1|38.9``. Riavvio a Velocità 1 a 36,95 e tasto 0
a 37,0, annotati tutti e due a 948,0 (lo stesso decimo); tasto 1 a 38,9, letto a 42,95. La VMC esegue il riavvio, poi il
tasto 0, poi il tasto 1: la Velocità 1 è cambiata (E6, QC6 A). Il confronto «<=» metteva il comando dopo il tasto 0
(scelta di prima) e a fine allerta la Velocità 1 restava «VMC già a 1» (finale 0, atteso 1). Ora il comando nello stesso
decimo non supera il tasto se la VMC non è letta a Velocità 1 fra il comando e la scelta. Le prove «rilievo» falliscono
su fa35a8f e passano dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

from datetime import datetime, timezone

import pytest
from homeassistant.core import HomeAssistant

from .test_q3_c23_qc6_tasto_prima_della_lettura import (COMANDI, LETTURE, SCELTA, V0, VENTOLA, VIAGGIO, I, _comandi,
                                                        _letture, _qc6)
from .test_t2_r2_scelta_di_prima import PRIMA
from .test_v10312_rimando import _ventola

CASO = {V0: ("on", I + 18.0), SCELTA: f"00001|{I + 38.9}|scheda", PRIMA: f"00000|{I + 37.0}|scheda",
        LETTURE: _letture(v0=29.0, v1=43.0), COMANDI: _comandi(37.0), VIAGGIO: "4.0",
        VENTOLA: (_ventola(1), I + 43.0)}
FINE = {"sensor.vmc_master_alert_monitoraggio_co2": ("Nessuna Allerta", I + 50.0),
        "sensor.vmc_master_alert_monitoraggio_voc": ("Nessuna Allerta", I + 10.0),
        "sensor.vmc_master_status_ventola_lettura_codice_interpretato": ("Velocità 1", I + 43.0),
        "input_number.vmc_master_attesa_inquinanti_memoria": "8"}


@pytest.mark.parametrize(("nome", "ora", "extra"), [("qc6_velocita_1_cambiata", 51.0, {}),
                                                    ("velocita_1_cambiata_non_memorizzata", 50.0, FINE)])
async def test_rilievo_comando_nello_stesso_decimo(hass: HomeAssistant, freezer, nome: str, ora: float,
                                                   extra: dict) -> None:
    """La Velocità 1 è cambiata (fa35a8f: «VMC già a 1»)."""
    freezer.move_to(datetime.fromtimestamp(I + ora, timezone.utc))
    assert _qc6(hass, {**CASO, **extra}, nome), nome


@pytest.mark.parametrize(("caso", "stati"), [
    # la VMC letta a Velocità 1 fra il comando e il tasto 1 (38,0): il riavvio è arrivato, la scelta del tasto 1 non
    # cambia nulla
    ("riavvio letto", {LETTURE: _letture(v0=29.0, v1=38.0), VENTOLA: (_ventola(1), I + 38.0)}),
    # il comando un decimo dopo il tasto 0 (37,1): è dopo di lui
    ("comando dopo il tasto", {COMANDI: _comandi(37.1)}),
])
async def test_controllo(hass: HomeAssistant, freezer, caso: str, stati: dict) -> None:
    freezer.move_to(datetime.fromtimestamp(I + 51.0, timezone.utc))
    assert not _qc6(hass, {**CASO, **stati}), caso
