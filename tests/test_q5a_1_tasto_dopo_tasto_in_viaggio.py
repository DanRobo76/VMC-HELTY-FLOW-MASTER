"""Quattro scelte Q5a (Q5A-1, 108 dei 229 casi): fine degli Inquinanti, variabile «tasto_mai_letto_inquinanti» (e le
copie gemelle «scelta_prima_della_velocita_1» del Δ Temp. e «velocita_tenuta» dell'Umidità).

Caso: ``T4|CO2|s0|a2|L0.5|card_u|3|24.0|card_u|1|25.4|card_u|3|28.5|press|1|29.9``. Tasto 3 letto a 25,0, tasto 1 a
25,4 letto solo a 28,95, tasto 3 a 28,5 (mai letto: la Velocità 1 dall'App a 29,9 l'ha cambiato prima della lettura).
Il tasto 3 delle 28,5 era scartato come tasto della velocità già in uso (la Velocità 3 era l'ultima letta prima di lui),
ma la scelta di prima è il tasto 1 ancora in viaggio, mai letto fra il suo invio e il tasto 3: la VMC non era più a 3 e
il tasto la cambia. Prima a fine allerta la VMC tornava a 0 (attesi 1 o 3). Foglio Logiche E6 «UN TASTO DELLA FINESTRA
TELECOMANDO PREMUTO DURANTE L'ALLERTA ... VALE COME SCELTA ANCHE SE HOME ASSISTANT NON L'HA LETTO ... A FINE ALLERTA LA
VMC VA ALLA VELOCITA' DEL TASTO».
"""

from __future__ import annotations

from datetime import datetime, timezone

import pytest
from homeassistant.core import HomeAssistant

from .test_q3_c23_qc6_tasto_prima_della_lettura import COMANDI, LETTURE, SCELTA, V0, VIAGGIO, I, _comandi, _letture
from .test_t2_r2_scelta_di_prima import PRIMA, _stati, _variabile
from .test_v10312_rimando import _rendi

CASO = {V0: ("on", I + 18.0), SCELTA: f"00003|{I + 28.5}|scheda", PRIMA: f"00001|{I + 25.5}|scheda",
        LETTURE: _letture(v0=-6.0, v1=29.0, v3=25.0), COMANDI: _comandi(18.0), VIAGGIO: f"3.5|1@{I + 37.0}",
        "sensor.vmc_master_status_ventola_lettura_codice_interpretato": ("Velocità 1", I + 37.5),
        "input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia": "off",
        "input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia": "off"}


def _tasto(hass: HomeAssistant, stati: dict) -> str:
    _stati(hass, stati)
    return _rendi(hass, _variabile("tasto_mai_letto_inquinanti"), {"qc6": "A"}).strip()


async def test_rilievo_tasto_dopo_un_tasto_in_viaggio(hass: HomeAssistant, freezer) -> None:
    """Il tasto 3 vale (80543a3: vuoto, tasto della velocità già in uso)."""
    freezer.move_to(datetime.fromtimestamp(I + 50.0, timezone.utc))
    assert _tasto(hass, CASO) == "3"


@pytest.mark.parametrize(("nome", "stati"), [
    # il tasto 1 letto fra il suo invio e il tasto 3: la VMC era tornata a 3 e il tasto 3 non cambia nulla
    ("tasto di prima letto prima del tasto", {**CASO, LETTURE: _letture(v0=-6.0, v1=27.0, v3=28.0)}),
    # la scelta di prima è una lettura (non un tasto): come prima
    ("scelta di prima letta", {**CASO, PRIMA: f"00001|{I + 25.5}|lettura"}),
    # il tasto 1 mandato più di 8 s prima della lettura della Velocità 3: per Home Assistant era già arrivato
    ("tasto di prima più vecchio", {**CASO, PRIMA: f"00001|{I + 16.5}|scheda"}),
])
async def test_controllo_tasto_della_velocita_in_uso(hass: HomeAssistant, freezer, nome: str, stati: dict) -> None:
    freezer.move_to(datetime.fromtimestamp(I + 50.0, timezone.utc))
    assert _tasto(hass, stati) == "", nome
