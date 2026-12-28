"""Quattro scelte Q5a (Q5A-4): fine degli Inquinanti, variabile «velocita_1_scelta_nell_attesa» con lo scambio
«uno_dopo_il_tasto» della sua copia «velocita_1_cambiata_non_memorizzata» (quattro scelte Q4, G1).

Caso: ``T4|CO2|s0|a2|L3.7|card_u|3|24.0|press|6|36.0|card_u|6|39.1|press|1|43.5``. Ultima scelta la Velocità 6
dall'App letta a 37,0, tasto 6 ripetuto a 39,2 ancora in viaggio (in dubbio), Velocità 1 dall'App letta a 44,0 (dopo
il rientro delle 42,0) annotata come scelta di prima (letta prima dell'arrivo del tasto, regola R2). Il tasto è arrivato
con la VMC già a 1 e non ha cambiato nulla: la Velocità 1 è l'ultima scelta, scelta nell'attesa della fine. Prima la
variabile guardava solo l'ultima scelta del Registro e a fine allerta la VMC si fermava (attesi 1 o 6). Foglio Logiche
A27 N.B. «HOME ASSISTANT NON PUO' SAPERE QUALE E' STATO SCELTO PER ULTIMO: PUO' RESTARE L'UNO O L'ALTRA».
"""

from __future__ import annotations

from datetime import datetime, timezone

from homeassistant.core import HomeAssistant

from .test_q3_c23_qc6_tasto_prima_della_lettura import (COMANDI, LETTURE, SCELTA, V0, VENTOLA, VIAGGIO, I, _comandi,
                                                        _letture)
from .test_t2_r2_scelta_di_prima import PRIMA, _stati, _variabile
from .test_v10312_rimando import _rendi, _ventola

CASO = {V0: ("on", I + 18.0), SCELTA: f"00006|{I + 37.0}|lettura", PRIMA: f"00001|{I + 44.0}|lettura",
        LETTURE: _letture(v0=-6.0, v1=44.0, v3=29.0, v6=37.0), COMANDI: _comandi(18.0),
        VIAGGIO: f"5.0|6@{I + 39.2}@", VENTOLA: (_ventola(1), I + 50.0),
        "sensor.vmc_master_alert_monitoraggio_co2": ("Nessuna Allerta", I + 42.0),
        "sensor.vmc_master_alert_monitoraggio_voc": ("Nessuna Allerta", I + 10.0)}


def _nell_attesa(hass: HomeAssistant, stati: dict) -> bool:
    _stati(hass, stati)
    return _rendi(hass, _variabile("velocita_1_scelta_nell_attesa"), {"qc6": "A"}).strip() == "True"


async def test_rilievo_velocita_1_dopo_il_tasto_ripetuto(hass: HomeAssistant, freezer) -> None:
    """La Velocità 1 è scelta nell'attesa (80543a3: False)."""
    freezer.move_to(datetime.fromtimestamp(I + 50.0, timezone.utc))
    assert _nell_attesa(hass, CASO)


async def test_controllo_senza_tasto_in_viaggio(hass: HomeAssistant, freezer) -> None:
    """Senza il tasto ripetuto in viaggio l'ultima scelta resta la Velocità 6 (come prima)."""
    freezer.move_to(datetime.fromtimestamp(I + 50.0, timezone.utc))
    assert not _nell_attesa(hass, {**CASO, VIAGGIO: "5.0"})
