"""Tre scelte T3 (s1, QC6 = A): la Velocità 1 scelta poco dopo un tasto di un'altra velocità è una velocità cambiata
anche quando quel tasto resta solo come scelta di prima del Registro Comandi e Scelte.

Foglio Logiche E6 «CON LA VMC A UN'ALTRA VELOCITA' O FERMA LA VELOCITA' 1 E' UNA VELOCITA' CAMBIATA, MEMORIZZATA E
MANTENUTA ANCHE A FINE ALLERTA»; E6 «UN TASTO DELLA FINESTRA TELECOMANDO PREMUTO DURANTE L'ALLERTA (PARTITA DA QUALSIASI
VELOCITA') VALE COME SCELTA ANCHE SE HOME ASSISTANT NON L'HA LETTO»; A27 N.B. «CONTA L'ULTIMO TASTO PREMUTO».

Casi (Inquinanti CO₂ partiti da 0, riavvio a Velocità 1 dopo la Velocità 0 scelta, poi un tasto di un'altra velocità e il
tasto 1 poco dopo; la VMC esegue i due tasti in ordine fra due letture):
- T|CO2|s0|a2|L3.7|press|0|24.0|card_u|0|35.9|card_u|1|38.6: il tasto 0 annotato a 36,0, nello stesso decimo della
  lettura della Velocità 1 (arrivo del riavvio);
- T|CO2|s0|a2|L3.7|press|0|24.0|card_u|3|35.7|card_u|1|39.9: il tasto 3 a 35,8, 0,2 s prima della lettura della
  Velocità 1, con la VMC lenta;
- T|CO2|s0|a2|L0.5|card_u|0|24.0|card_u|0|33.2|card_u|1|39.5: il tasto 0 a 33,15 dopo il riavvio, eseguito senza essere
  letto e già tolto dal viaggio dalla lettura della Velocità 1 (resta solo la scelta di prima).
Alla memoria della Velocità 1 (8 s dopo la sua lettura) la variabile ``qc6_velocita_1_cambiata`` guardava solo le
letture, i comandi e i tasti in viaggio dopo l'ultima lettura: «VMC già a Velocità 1», e a fine allerta la VMC si fermava
(atteso 1). Correzione: anche la scelta di prima del Registro (un tasto di un'altra velocità premuto dopo l'avvio e prima
della Velocità 1, mai letto dopo il suo invio, senza un comando dell'automazione della Velocità 1 mandato dopo di lui)
rende la Velocità 1 una velocità cambiata; lo stesso nelle copie gemelle ``velocita_1_cambiata_non_memorizzata`` (fine
allerta prima della memoria) e ``tasto_mai_letto_inquinanti`` (Velocità 1 subito dopo il tasto di un'altra velocità).

Sul codice di 91fcca6 falliscono le prove «rilievo»; passano le prove «controllo».
"""

from __future__ import annotations

from datetime import datetime, timezone

import pytest
from homeassistant.core import HomeAssistant
from homeassistant.helpers.template import Template

from .test_t2_r2_scelta_di_prima import PRIMA, _stati, _variabile
from .test_v10313_registro import INIZIO

I = INIZIO
V0 = "input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0"


def _inquinanti(scelta: str, prima: str, letture: str, comando_1: float, viaggio: str) -> dict:
    """Inquinanti partiti da 0 a 18,0 (ritorno a Velocità 0 acceso), riavvio a Velocità 1 a ``comando_1``."""
    c = ["0.0"] * 16
    c[1] = c[9] = str(I + comando_1)
    return {
        V0: ("on", I + 18.0),
        "input_text.vmc_master_ultima_scelta_utente": scelta,
        PRIMA: prima,
        "input_text.vmc_master_ultime_letture_velocita": letture,
        "input_text.vmc_master_ultimi_comandi_automazione": "|".join(c),
        "input_text.vmc_master_comandi_in_viaggio": viaggio,
    }


def _l(v0: float, v1: float) -> str:
    return f"{I + v0}|{I + v1}|0.0|0.0|0.0|0.0|0.0|0.0"


CASO_1 = _inquinanti(f"00001|{I + 38.7}|scheda", f"00000|{I + 36.0}|scheda", _l(24.0, 36.0), 32.0,
                     f"4.0|0@{I + 36.0}|1@{I + 38.7}")
CASO_5 = _inquinanti(f"00001|{I + 40.0}|scheda", f"00003|{I + 35.8}|scheda", _l(24.0, 36.0), 32.0,
                     f"4.0|3@{I + 35.8}|1@{I + 40.0}")
CASO_4 = _inquinanti(f"00001|{I + 39.45}|scheda", f"00000|{I + 33.15}|scheda", _l(24.95, 39.95), 32.95, "0.5")


def _qc6(hass: HomeAssistant, stati: dict) -> bool:
    _stati(hass, stati)
    testo = Template(_variabile("qc6_velocita_1_cambiata"), hass).async_render({"qc6": "A"}, parse_result=False)
    return testo.strip() == "True"


@pytest.mark.parametrize(("nome", "stati"), [("tasto 0 nello stesso decimo della lettura", CASO_1),
                                             ("tasto 3 poco prima della lettura", CASO_5),
                                             ("tasto 0 tolto dal viaggio", CASO_4)])
async def test_rilievo_memoria_velocita_1_cambiata(hass: HomeAssistant, nome: str, stati: dict) -> None:
    """Alla memoria della Velocità 1 la Velocità 1 è una velocità cambiata (su 91fcca6 «VMC già a 1»)."""
    assert _qc6(hass, stati), nome


@pytest.mark.parametrize(("nome", "modifica"), [
    # senza la scelta di prima: come prima
    ("senza scelta di prima", {PRIMA: ""}),
    # la scelta di prima è una lettura (la VMC era letta a quella velocità): conta già l'ultimo passaggio letto
    ("scelta di prima letta", {PRIMA: f"00000|{I + 33.15}|lettura"}),
    # quattro scelte Q5 (Q5A-12): il controllo «tasto letto» (tasto 0 letto a 34,0, Velocità 1 letta a 36,0, riavvio a
    # 20,0) ora dà True ed è in test_controllo_q5a_12: le letture bastano e dicono velocità cambiata
    # tasto prima dell'avvio degli Inquinanti: non conta
    ("prima dell'avvio", {PRIMA: f"00000|{I + 17.0}|scheda"}),
    # comando dell'automazione della Velocità 1 (riavvio) mandato dopo il tasto: la VMC è tornata a 1 prima della scelta
    ("riavvio dopo il tasto", {PRIMA: f"00000|{I + 30.0}|scheda",
                               "input_text.vmc_master_ultime_letture_velocita": _l(24.95, 33.95)}),
])
async def test_controllo_memoria(hass: HomeAssistant, nome: str, modifica: dict) -> None:
    assert not _qc6(hass, {**CASO_4, **modifica}), nome


async def test_controllo_q5a_12(hass: HomeAssistant) -> None:
    """Quattro scelte Q5 (Q5A-12, Foglio E6 «CON LA VMC A UN'ALTRA VELOCITA' O FERMA LA VELOCITA' 1 E' UNA VELOCITA'
    CAMBIATA»): tasto 0 letto a 34,0, Velocità 1 letta a 36,0, 16 s dopo il riavvio (20,0): nessun comando la porta, è
    una scelta con la VMC ferma e il tasto 1 dopo di lei non cambia nulla (prima del giro Q5 False solo perché il ciclo
    delle letture dopo il comando 1 valeva entro 13 s)."""
    assert _qc6(hass, {**CASO_4, "input_text.vmc_master_ultime_letture_velocita": _l(34.0, 36.0),
                       "input_text.vmc_master_ultimi_comandi_automazione": "|".join(
                           ["0.0", str(I + 20.0)] + ["0.0"] * 7 + [str(I + 20.0)] + ["0.0"] * 6)})


async def test_rilievo_fine_allerta_prima_della_memoria(hass: HomeAssistant, freezer) -> None:
    """Copia gemella ``velocita_1_cambiata_non_memorizzata``: fine allerta (rientro a 42,0) 3 s dopo la lettura della
    Velocità 1 del caso 1 (su 91fcca6 False: la VMC si fermava)."""
    stati = {**CASO_1,
             "sensor.vmc_master_alert_monitoraggio_co2": ("Nessuna Allerta", I + 42.0),
             "sensor.vmc_master_alert_monitoraggio_voc": ("Nessuna Allerta", I + 10.0),
             "sensor.vmc_master_status_ventola_lettura_codice_interpretato": ("Velocità 1", I + 39.0),
             "input_number.vmc_master_attesa_inquinanti_memoria": "8"}
    _stati(hass, stati)
    freezer.move_to(datetime.fromtimestamp(I + 42.0, timezone.utc))
    testo = Template(_variabile("velocita_1_cambiata_non_memorizzata"), hass).async_render({"qc6": "A"},
                                                                                            parse_result=False)
    assert testo.strip() == "True"
    # quattro scelte Q3 (c2): il tasto 0 ancora in viaggio, mandato nello stesso decimo della lettura della Velocità 1
    # (meno del tempo della VMC prima di lei), rende da solo la Velocità 1 cambiata; senza la scelta di prima e senza
    # quel tasto in viaggio «VMC già a Velocità 1», come prima
    _stati(hass, {PRIMA: "", "input_text.vmc_master_comandi_in_viaggio": f"4.0|1@{I + 38.7}"})
    testo = Template(_variabile("velocita_1_cambiata_non_memorizzata"), hass).async_render({"qc6": "A"},
                                                                                            parse_result=False)
    assert testo.strip() == "False"
