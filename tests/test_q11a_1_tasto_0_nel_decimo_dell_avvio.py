"""Quattro scelte Q11 (giro Q11a, Q11A-1): Inquinanti partiti da Velocità 0, tasto della Velocità 0 annotato nello stesso
decimo del comando d'avvio degli Inquinanti (scelta di prima), VMC letta a Velocità 1 (l'arrivo dell'avvio), poi la
Velocità 1 con un tasto (variabili «qc6_velocita_1_cambiata» e «velocita_1_cambiata_non_memorizzata»).

Foglio Logiche A27 N.B. «ANCHE LA VELOCITA' 0 SCELTA NELLO STESSO ISTANTE IN CUI PARTONO GLI INQUINANTI O L'UMIDITA'
(ANCHE CON LA VMC GIA' IN MOTO, SENZA COMANDO DI AVVIO) VALE COME SCELTA SUBITO DOPO L'AVVIO: ... CON GLI INQUINANTI LA
VMC SI FERMA E RIPARTE A VELOCITA' 1 (TIMING 8 SECONDI)» e «UNA VELOCITA' SCELTA MENTRE UN COMANDO DELL'AUTOMAZIONE E'
ANCORA IN VIAGGIO VERSO LA VMC NON VIENE CANCELLATA: QUANDO IL COMANDO E' ARRIVATO LA SCELTA VIENE RIMANDATA»; E6 «CON LA
VMC A UN'ALTRA VELOCITA' O FERMA LA VELOCITA' 1 E' UNA VELOCITA' CAMBIATA, MEMORIZZATA E MANTENUTA ANCHE A FINE ALLERTA»
(QC6 A, deciso il 23-12).

Casi (130 del controllo del giro Q10, sbagliati su 7b22f81), per esempio
``C01|CO2|s0|a2|L0.5|card_u|0|18.0|card_u|1|18.9``: avvio e tasto 0 annotati a 18,0, VMC letta a Velocità 1 a 19,0
(l'avvio è arrivato, la Velocità 0 aspetta il Rimando della Scelta), tasto 1 a 18,9. La regola Q6A-2 («il comando 1
dell'automazione nello stesso decimo del tasto non lo supera se la VMC non è letta a Velocità 1 fra il comando e la
scelta») faceva superare il tasto 0 dall'avvio: «VMC già a 1» (lettura B di QC6) e a fine allerta la VMC tornava a 0
(atteso 1). Ora il comando d'avvio non supera il tasto della Velocità 0 del suo stesso decimo neanche con la VMC letta a
Velocità 1. Le prove «rilievo» falliscono su 7b22f81 e passano dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

from datetime import datetime, timezone

import pytest
from homeassistant.core import HomeAssistant

from .test_q3_c23_qc6_tasto_prima_della_lettura import (COMANDI, LETTURE, SCELTA, V0, VENTOLA, VIAGGIO, I, _comandi,
                                                        _letture, _qc6)
from .test_t2_r2_scelta_di_prima import PRIMA
from .test_v10312_rimando import _ventola

# avvio degli Inquinanti a 18,0 (memoria della ripresa a Velocità 0 accesa e comando 1), tasto 0 annotato a 18,0, VMC
# letta a Velocità 1 a 19,0, tasto 1 a 19,0 (tempo della VMC 1,0)
CASO = {V0: ("on", I + 18.0), SCELTA: f"00001|{I + 19.0}|scheda", PRIMA: f"00000|{I + 18.0}|scheda",
        LETTURE: _letture(v0=5.0, v1=19.0), COMANDI: _comandi(18.0), VIAGGIO: f"1.0|1@{I + 19.0}",
        VENTOLA: (_ventola(1), I + 19.0)}
FINE = {"sensor.vmc_master_alert_monitoraggio_co2": ("Nessuna Allerta", I + 25.0),
        "sensor.vmc_master_alert_monitoraggio_voc": ("Nessuna Allerta", I + 10.0),
        "sensor.vmc_master_status_ventola_lettura_codice_interpretato": ("Velocità 1", I + 19.0),
        "input_number.vmc_master_attesa_inquinanti_memoria": "8"}


@pytest.mark.parametrize(("nome", "ora", "extra"), [("qc6_velocita_1_cambiata", 27.0, {}),
                                                    ("velocita_1_cambiata_non_memorizzata", 25.0, FINE)])
@pytest.mark.parametrize(("caso", "stati"), [
    ("tasto 1 nel decimo della lettura", {}),
    # tasto 1 più tardi (24,0), prima del rimando della Velocità 0
    ("tasto 1 dopo", {SCELTA: f"00001|{I + 24.0}|scheda", VIAGGIO: f"1.0|1@{I + 24.0}"}),
])
async def test_rilievo_tasto_0_nel_decimo_dell_avvio(hass: HomeAssistant, freezer, nome: str, ora: float,
                                                     extra: dict, caso: str, stati: dict) -> None:
    """La Velocità 1 è cambiata (7b22f81: «VMC già a 1»)."""
    freezer.move_to(datetime.fromtimestamp(I + ora, timezone.utc))
    assert _qc6(hass, {**CASO, **stati, **extra}, nome), (nome, caso)


@pytest.mark.parametrize(("caso", "stati"), [
    # il tasto della scelta di prima è di un'altra velocità (3): l'avvio nello stesso decimo lo supera con la VMC letta
    # a Velocità 1, come prima (Q6A-2)
    ("tasto 3 nel decimo dell'avvio", {PRIMA: f"00003|{I + 18.0}|scheda"}),
    # il comando 1 nello stesso decimo del tasto 0 non è l'avvio (riavvio a 30,0, avvio a 18,0): con la VMC letta a
    # Velocità 1 a 31,0 il comando supera il tasto, come prima
    ("comando 1 che non è l'avvio", {PRIMA: f"00000|{I + 30.0}|scheda", COMANDI: _comandi(30.0),
                                     LETTURE: _letture(v0=24.0, v1=31.0), SCELTA: f"00001|{I + 32.0}|scheda",
                                     VIAGGIO: f"1.0|1@{I + 32.0}", VENTOLA: (_ventola(1), I + 31.0)}),
    # il tasto 0 un decimo prima dell'avvio, letto a Velocità 0 dopo: niente velocità cambiata da lui (la VMC letta a 1
    # dopo l'avvio), come prima
    ("tasto 0 letto prima dell'avvio", {PRIMA: f"00000|{I + 17.0}|scheda", LETTURE: _letture(v0=17.5, v1=19.0)}),
])
async def test_controllo(hass: HomeAssistant, freezer, caso: str, stati: dict) -> None:
    freezer.move_to(datetime.fromtimestamp(I + 27.0, timezone.utc))
    assert not _qc6(hass, {**CASO, **stati}), caso
