"""Quattro scelte Q5a (Q5A-3): il Registro Comandi e Scelte, variabile «arrivo_comando_gia_letto», con un tasto della
finestra Telecomando ripetuto in mezzo.

Caso: ``T4|CO2|s3|a2|L0.5|card_u|0|24.0|press|6|35.4|card_u|6|38.5|press|1|39.9``. Riavvio a Velocità 1 a 34,0 s
(letto a 35,0), Velocità 6 dall'App letta a 36,0, tasto 6 ripetuto a 38,5 (con la velocità dell'ultima scelta: il
Registro non lo annota come scelta), Velocità 1 dall'App letta a 40,0, 6 s dopo il comando del riavvio. Prima era presa
per un secondo arrivo del comando già letto e il Rimando rimandava la Velocità 6 (finale 6, atteso 1). QC11 C: solo
senza tasti in mezzo (Foglio Logiche A27 N.B. «UNA VELOCITA' SCELTA DALL'APP ... UGUALE A QUELLA DI UN COMANDO
DELL'AUTOMAZIONE MANDATO PRIMA DI UN'ALTRA SCELTA DALL'APP PUO' ESSERE PRESA PER L'ARRIVO DI QUEL COMANDO»).
"""

from __future__ import annotations

from homeassistant.core import HomeAssistant

from .test_q3_c23_qc6_tasto_prima_della_lettura import _stati
from .test_v10313_registro import INIZIO, SCELTA, _sequenza

I = INIZIO
# allerta Inquinanti in corso: il tasto con la velocità dell'ultima scelta già letta non è una scelta nuova
# (tasto_gia_scelto) e resta in viaggio come tasto ripetuto
INQUINANTI = {"input_boolean.vmc_master_spia_co2_o_voc": "on", "sensor.vmc_master_alert_monitoraggio_co2": "Allerta"}
PRIMA = [("lettura", 0.0, 3), ("tasto", 24.0, 0), ("lettura", 26.0, 0), ("comando", 34.0, 1), ("lettura", 35.0, 1),
         ("lettura", 36.0, 6)]


async def test_rilievo_tasto_ripetuto_in_mezzo(hass: HomeAssistant, freezer) -> None:
    """La Velocità 1 letta 6 s dopo il riavvio, con il tasto 6 ripetuto in mezzo, è una scelta (80543a3: «00006»)."""
    _stati(hass, INQUINANTI)
    dopo = _sequenza(hass, freezer, [*PRIMA, ("tasto", 38.5, 6), ("lettura", 40.0, 1)])
    assert dopo[-1][SCELTA] == f"00001|{I + 40.0}|lettura"


async def test_controllo_senza_tasti_in_mezzo(hass: HomeAssistant, freezer) -> None:
    """Senza il tasto ripetuto la lettura può essere l'arrivo del comando già letto (QC11 C, come prima)."""
    _stati(hass, INQUINANTI)
    dopo = _sequenza(hass, freezer, [*PRIMA, ("lettura", 40.0, 1)])
    assert dopo[-1][SCELTA] == f"00006|{I + 36.0}|lettura"
