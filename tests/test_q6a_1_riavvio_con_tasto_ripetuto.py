"""Quattro scelte Q6a (Q6A-1): riavvio degli Inquinanti dalla Velocità 0, variabile «attesa_nuova_velocita_0», con il
tasto ripetuto dopo lo scadere.

Caso: ``T4|CO2|s0|a2|L0.5|card_u|0|24.0|card_u|1|30.4|press|0|32.5|card_u|1|38.9``. Tasto 0 a 24,0 (letto a 25,0),
tasto 1 a 30,4 mai letto (la Velocità 0 dall'App delle 32,5 lo cambia prima di una lettura), scadere dell'attesa della
Velocità 0 a 33,0 con la rilettura ogni 2 secondi, tasto 1 di nuovo a 38,9: il Registro Comandi e Scelte riscrive l'ora
dell'ultima scelta (il tasto ripetuto) e la scelta di prima resta il tasto 0. Prima la scelta da guardare (k) era la
scelta di prima: nessuna attesa, riavvio nello stesso decimo del tasto 1 e a fine allerta «VMC già a 1» (finale 0,
atteso 1). Ora k è il tasto 1 ancora in viaggio mandato prima della rilettura (QC10 A, E6): il riavvio aspetta gli
8 secondi dalla rilettura e la VMC è letta a Velocità 1 prima. Le prove «rilievo» falliscono su fa35a8f e passano dopo;
le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

from datetime import datetime, timezone

from homeassistant.core import HomeAssistant

from .test_q3_c23_qc6_tasto_prima_della_lettura import COMANDI, LETTURE, SCELTA, VIAGGIO, I, _comandi, _letture
from .test_t2_r2_scelta_di_prima import PRIMA, _stati, _variabile
from .test_v10312_rimando import _rendi

CASO = {"input_number.vmc_master_attesa_inquinanti_memoria": "8", COMANDI: _comandi(18.0),
        SCELTA: f"00001|{I + 38.9}|scheda", PRIMA: f"00000|{I + 24.0}|scheda", LETTURE: _letture(v0=25.0, v1=19.0),
        VIAGGIO: f"1.0|1@{I + 30.4}|1@{I + 38.9}",
        "sensor.vmc_master_status_ventola_lettura_codice_interpretato": ("Velocità 0", I + 25.0)}


def _attesa(hass: HomeAssistant, stati: dict, **variabili) -> float:
    _stati(hass, stati)
    return float(_rendi(hass, _variabile("attesa_nuova_velocita_0"), variabili))


async def test_rilievo_tasto_ripetuto_dopo_lo_scadere(hass: HomeAssistant, freezer) -> None:
    """Attesa dalla rilettura delle 33,0: 33,0 + 0,05 + 8 - 39,0 = 2,05 s (fa35a8f: 0, riavvio subito)."""
    freezer.move_to(datetime.fromtimestamp(I + 39.0, timezone.utc))
    assert _attesa(hass, CASO, qc5_ora_dello_scadere=I + 33.0) == 2.05


async def test_controllo_comando_con_l_ora_del_tasto(hass: HomeAssistant, freezer) -> None:
    """Il «tasto» in viaggio è un comando 1 dell'automazione con quell'ora: non è una scelta, come prima (0)."""
    freezer.move_to(datetime.fromtimestamp(I + 39.0, timezone.utc))
    assert _attesa(hass, {**CASO, COMANDI: _comandi(30.4)}, qc5_ora_dello_scadere=I + 33.0) == 0


async def test_controllo_tasto_dopo_la_rilettura(hass: HomeAssistant, freezer) -> None:
    """Il tasto 1 in viaggio mandato dopo la rilettura (34,0): non è una scelta fatta prima, come prima (0)."""
    freezer.move_to(datetime.fromtimestamp(I + 39.0, timezone.utc))
    stati = {**CASO, VIAGGIO: f"1.0|1@{I + 34.0}|1@{I + 38.9}"}
    assert _attesa(hass, stati, qc5_ora_dello_scadere=I + 33.0) == 0
