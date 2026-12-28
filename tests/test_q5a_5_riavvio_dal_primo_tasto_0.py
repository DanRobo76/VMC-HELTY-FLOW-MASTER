"""Quattro scelte Q5a (Q5A-5 e Q5A-11): riavvio degli Inquinanti dalla Velocità 0, variabile «attesa_nuova_velocita_0».

Q5A-5, caso ``T4|CO2|s3|a2|L0.5|card_u|0|24.0|card_u|3|26.4|card_u|0|26.5|card_u|0|28.9``: Velocità 0 nuova con il
tasto 0 delle 26,5 dopo il tasto 3 mai letto, tasto 0 ripetuto a 28,9 (il Registro annota l'ultima scelta con la sua
ora). Il riavvio si conta dal primo tasto 0 in viaggio (QC10 A; E6 «UNA VELOCITA' 0 SCELTA DI NUOVO CON LA VMC GIA'
FERMA, PRIMA DEL RIAVVIO, NON CAMBIA NULLA»); prima dal tasto ripetuto, e il riavvio cadeva dopo il rientro.

Q5A-11, caso ``T4|CO2|s0|a2|L3.7|press|0|24.0|card_u|1|27.6|press|0|31.7|card_u|3|35.3``: riavvio contato dalla
rilettura allo scadere (32,0: Velocità 0 dall'App dopo il tasto 1, non vista), tasto 3 a 35,3 prima degli 8 secondi da
quella rilettura: è una scelta nell'attesa della Velocità 0 nuova e il riavvio non parte (-1). Prima partiva a 40,0 e
cancellava il tasto 3 (finale 0, atteso 3).
"""

from __future__ import annotations

from datetime import datetime, timezone

from homeassistant.core import HomeAssistant

from .test_q3_c23_qc6_tasto_prima_della_lettura import COMANDI, LETTURE, SCELTA, VIAGGIO, I, _letture
from .test_t2_r2_scelta_di_prima import PRIMA, _stati, _variabile
from .test_v10312_rimando import _rendi

ATTESA = {"input_number.vmc_master_attesa_inquinanti_memoria": "8", COMANDI: "|".join(["0.0"] * 16)}
CASO_5 = {**ATTESA, SCELTA: f"00000|{I + 29.0}|scheda", PRIMA: f"00003|{I + 26.5}|scheda",
          LETTURE: _letture(v0=26.0, v3=-6.0), VIAGGIO: f"2.0t|3@{I + 26.5}|0@{I + 26.5}|0@{I + 29.0}"}
CASO_11 = {**ATTESA, SCELTA: f"00003|{I + 35.3}|scheda", PRIMA: f"00001|{I + 27.7}|scheda",
           LETTURE: _letture(v0=24.0, v1=22.0), VIAGGIO: f"4.0|1@{I + 27.7}|3@{I + 35.3}",
           "sensor.vmc_master_status_ventola_lettura_codice_interpretato": ("Velocità 0", I + 24.0)}


def _attesa(hass: HomeAssistant, stati: dict, **variabili) -> float:
    _stati(hass, stati)
    return float(_rendi(hass, _variabile("attesa_nuova_velocita_0"), variabili))


async def test_rilievo_riavvio_dal_primo_tasto_0(hass: HomeAssistant, freezer) -> None:
    """Attesa contata dal tasto 0 delle 26,5: 26,5 + 0,05 + 8 + 5 - 34,0 = 5,55 s (80543a3: 8,05, dal tasto ripetuto)."""
    freezer.move_to(datetime.fromtimestamp(I + 34.0, timezone.utc))
    assert _attesa(hass, CASO_5, qc5_ora_dello_scadere=0) == 5.55


async def test_controllo_senza_tasto_ripetuto(hass: HomeAssistant, freezer) -> None:
    """Senza il tasto ripetuto (tasti 3 e 0 nello stesso decimo nel Registro): come prima, riavvio subito."""
    freezer.move_to(datetime.fromtimestamp(I + 34.0, timezone.utc))
    stati = {**CASO_5, SCELTA: f"00000|{I + 26.5}|scheda", VIAGGIO: f"2.0t|3@{I + 26.5}|0@{I + 26.5}"}
    assert _attesa(hass, stati, qc5_ora_dello_scadere=0) == 0


async def test_rilievo_tasto_nell_attesa_nuova(hass: HomeAssistant, freezer) -> None:
    """Il tasto 3 delle 35,3, prima degli 8 s dalla rilettura delle 32,0: nessun riavvio (80543a3: 4,55 s)."""
    freezer.move_to(datetime.fromtimestamp(I + 35.5, timezone.utc))
    assert _attesa(hass, CASO_11, qc5_ora_dello_scadere=I + 32.0) == -1


async def test_controllo_tasto_dopo_l_attesa_nuova(hass: HomeAssistant, freezer) -> None:
    """Il tasto 3 delle 40,5, dopo gli 8 s dalla rilettura: conta dopo il riavvio (D2, come prima: subito)."""
    freezer.move_to(datetime.fromtimestamp(I + 40.6, timezone.utc))
    stati = {**CASO_11, SCELTA: f"00003|{I + 40.5}|scheda", VIAGGIO: f"4.0|1@{I + 27.7}|3@{I + 40.5}"}
    assert _attesa(hass, stati, qc5_ora_dello_scadere=I + 32.0) == 0
