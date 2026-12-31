"""Quattro scelte Q11 (giro Q11a, Q11A-3): fine degli Inquinanti partiti da Velocità 0 (variabile
«tasto_mai_letto_inquinanti», blocco q6 della Velocità 1 scelta subito dopo il tasto di un'altra velocità): il tasto della
scelta di prima è superato anche dalla VMC letta a Velocità 1 almeno il tempo di risposta già noto più 1 secondo dopo il
tasto (8 secondi se il tempo non è noto) e prima della Velocità 1, per esempio il riavvio degli Inquinanti, anche se il
Registro ha annotato dopo un altro comando della Velocità 1 (la memoria degli 8 secondi, che non è una decisione).

Foglio Logiche E6 «SCEGLIERE VELOCITA' 1 CON LA VMC GIA' A VELOCITA' 1 (ALLERTA PARTITA DA VELOCITA' 0) NON CAMBIA NULLA:
A FINE ALLERTA LA VMC TORNA A VELOCITA' 0»; F6 «GLI INQUINANTI LA RIAVVIANO A VELOCITA' 1 DOPO 8 SECONDI».

Gemelli del giro Q11a (sbagliati su 7b22f81), per esempio ``X|CO2|s0|a2|L0.5|card_u|0|18.1|card_u|1|33.0``: tasto 0 a
18,1 mai letto (la VMC era già letta a 0), riavvio alle 26,0 letto a Velocità 1 alle 27,0, tasto 1 alle 33,0 (la VMC è
già a 1: alla memoria degli 8 secondi, 35,0, «VMC già a 1»), ma la memoria riscrive il comando 1 del Registro (35,0) e a
fine allerta il blocco q6 vedeva il tasto 0 non superato da nessun comando: Velocità 1 cambiata, finale 1 (atteso 0).
Le prove «rilievo» falliscono su 7b22f81 e passano dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

from datetime import datetime, timezone

import pytest
from homeassistant.core import HomeAssistant

from .test_q3_c23_qc6_tasto_prima_della_lettura import _stati
from .test_t2_r2_scelta_di_prima import PRIMA, _variabile
from .test_v10312_rimando import _rendi
from .test_v10313_registro import INIZIO

pytestmark = pytest.mark.usefixtures("ora_ferma")

I = INIZIO
SCELTA = "input_text.vmc_master_ultima_scelta_utente"
LETTURE = "input_text.vmc_master_ultime_letture_velocita"
COMANDI = "input_text.vmc_master_ultimi_comandi_automazione"
VIAGGIO = "input_text.vmc_master_comandi_in_viaggio"


def _comandi(c1: float, decisione: float = 0.0) -> str:
    c = ["0.0"] * 16
    c[1], c[9] = str(I + c1), (str(I + decisione) if decisione else "0")
    return "|".join(c)


# fine allerta (42,0, rientro): tasto 0 a 18,1, riavvio a 26,0 letto a 27,0, tasto 1 a 33,0, memoria degli 8 secondi
# a 35,0 (comando 1 riscritto, non una decisione); tempo della VMC 1,0
CASO = {
    SCELTA: f"00001|{I + 33.0}|scheda", PRIMA: f"00000|{I + 18.1}|scheda",
    "input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0": ("on", I + 18.0),
    "input_boolean.vmc_master_spia_velocita_0_co2_o_voc": ("off", I + 18.0),
    "input_boolean.vmc_master_spia_velocita_1_co2_o_voc": ("on", I + 35.0),
    "input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia": "off",
    "input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia": "off",
    "sensor.vmc_master_status_ventola_lettura_codice_interpretato": ("Velocità 1", I + 27.0),
    "sensor.vmc_master_alert_monitoraggio_co2": ("Nessuna Allerta", I + 42.0),
    "sensor.vmc_master_alert_monitoraggio_voc": ("Nessuna Allerta", I + 10.0),
    LETTURE: f"{I + 1.0}|{I + 27.0}|0.0|0.0|0.0|0.0|0.0|0.0",
    COMANDI: _comandi(35.0),
    VIAGGIO: f"1.0|1@{I + 33.0}|1@{I + 35.0}",
}


def _tasto(hass: HomeAssistant, freezer, modifica: dict | None = None) -> str:
    freezer.move_to(datetime.fromtimestamp(I + 50.0, timezone.utc))
    _stati(hass, {**CASO, **(modifica or {})})
    return _rendi(hass, _variabile("tasto_mai_letto_inquinanti"), {"qc6": "A"}).strip()


@pytest.mark.parametrize(("nome", "modifica"), [
    ("riavvio letto, comando riscritto dalla memoria", {}),
    # tempo della VMC non noto (misurato su un tasto): 8 secondi (27,0 - 18,1 = 8,9)
    ("tempo non noto", {VIAGGIO: f"1.0t|1@{I + 33.0}|1@{I + 35.0}"}),
])
async def test_rilievo_tasto_superato_dal_riavvio_letto(hass: HomeAssistant, freezer, nome: str,
                                                        modifica: dict) -> None:
    """Nessun tasto da tenere: a fine allerta la VMC torna a 0 (7b22f81: «1»)."""
    assert _tasto(hass, freezer, modifica) == "", nome


@pytest.mark.parametrize(("nome", "modifica"), [
    # la Velocità 1 letta meno del tempo della VMC più 1 secondo dopo il tasto 0 (19,0: l'arrivo dell'avvio): il tasto
    # 0 non è superato e la Velocità 1 scelta dopo (20,0) è cambiata, come prima
    ("lettura dell'avvio", {LETTURE: f"{I + 1.0}|{I + 19.0}|0.0|0.0|0.0|0.0|0.0|0.0",
                            SCELTA: f"00001|{I + 20.0}|scheda", COMANDI: _comandi(18.0, 18.0),
                            VIAGGIO: f"1.0|1@{I + 20.0}",
                            "sensor.vmc_master_status_ventola_lettura_codice_interpretato": ("Velocità 1", I + 19.0)}),
    # tempo non noto e la Velocità 1 letta meno di 8 secondi dopo il tasto (25,0): come prima
    ("tempo non noto, lettura dopo 6,9 s", {VIAGGIO: f"1.0t|1@{I + 33.0}|1@{I + 35.0}",
                                            LETTURE: f"{I + 1.0}|{I + 25.0}|0.0|0.0|0.0|0.0|0.0|0.0"}),
])
async def test_controllo_tasto_tenuto(hass: HomeAssistant, freezer, nome: str, modifica: dict) -> None:
    assert _tasto(hass, freezer, modifica) == "1", nome


async def test_controllo_riavvio_nel_registro(hass: HomeAssistant, freezer) -> None:
    """Il riavvio ancora nel Registro (comando e decisione a 26,0, senza la memoria dopo): superato, come prima."""
    assert _tasto(hass, freezer, {COMANDI: _comandi(26.0, 26.0)}) == ""
