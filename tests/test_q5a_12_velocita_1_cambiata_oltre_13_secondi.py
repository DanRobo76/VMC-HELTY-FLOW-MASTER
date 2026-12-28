"""Quattro scelte Q5a (Q5A-12): memoria della Velocità 1 degli Inquinanti partiti da 0, variabile
«qc6_velocita_1_cambiata» (e la copia gemella «velocita_1_cambiata_non_memorizzata» della fine).

Caso: ``T4|CO2|s0|a2|L3.7|press|0|24.0|card_u|1|30.3|press|3|32.4|card_u|1|38.7``. Tasto 1 a 30,3 con la VMC ferma,
Velocità 3 dall'App a 32,4, arrivo del tasto 1 a 34,0 (letture 3 e 1 nello stesso decimo, 34,0), tasto 1 di nuovo a
38,8 con la VMC già a 1. L'ultimo tasto non cambia nulla, ma la Velocità 1 è cambiata (dalla 3, senza un comando 1
dell'automazione: l'ultimo a 18,0, 16 s prima della lettura). Prima la lettura di un'altra velocità prima della
Velocità 1 contava solo entro 13 s dall'ultimo comando 1 dell'automazione e la VMC si fermava a fine allerta (atteso 1).
Foglio Logiche E6 «CON LA VMC A UN'ALTRA VELOCITA' O FERMA LA VELOCITA' 1 E' UNA VELOCITA' CAMBIATA, MEMORIZZATA E
MANTENUTA ANCHE A FINE ALLERTA».
"""

from __future__ import annotations

from datetime import datetime, timezone

from homeassistant.core import HomeAssistant

from .test_q3_c23_qc6_tasto_prima_della_lettura import (COMANDI, LETTURE, SCELTA, V0, VENTOLA, VIAGGIO, I, _comandi,
                                                        _letture, _qc6)
from .test_t2_r2_scelta_di_prima import PRIMA
from .test_v10312_rimando import _ventola

CASO = {V0: ("on", I + 18.0), SCELTA: f"00001|{I + 38.8}|scheda", PRIMA: f"00003|{I + 34.0}|lettura",
        LETTURE: _letture(v0=24.0, v1=34.0, v3=34.0), COMANDI: _comandi(18.0),
        VIAGGIO: f"3.7|1@{I + 38.8}", VENTOLA: (_ventola(1), I + 42.0)}


async def test_rilievo_velocita_1_cambiata_dopo_16_secondi(hass: HomeAssistant, freezer) -> None:
    """La Velocità 1 è cambiata (80543a3: «VMC già a 1»)."""
    freezer.move_to(datetime.fromtimestamp(I + 42.0, timezone.utc))
    assert _qc6(hass, CASO)


async def test_controllo_velocita_1_dal_comando(hass: HomeAssistant, freezer) -> None:
    """La Velocità 1 portata da un comando 1 dell'automazione dopo la lettura dell'altra velocità (riavvio a 34,5,
    letto a 38,0): non è cambiata dall'utente (come prima)."""
    freezer.move_to(datetime.fromtimestamp(I + 42.0, timezone.utc))
    assert not _qc6(hass, {**CASO, COMANDI: _comandi(34.5), LETTURE: _letture(v0=24.0, v1=38.0, v3=34.0)})
