"""Quattro scelte Q4 (G1, QC6 = A): Inquinanti partiti da Velocità 0, la Velocità 1 dall'App scelta subito dopo il
tasto della finestra Telecomando premuto di nuovo con la velocità dell'ultima scelta letta (tasto ripetuto: il Registro
non lo annota come scelta nuova, resta in viaggio con la sua ora) è una velocità cambiata.

Foglio Logiche E6 «CON LA VMC A UN'ALTRA VELOCITA' O FERMA LA VELOCITA' 1 E' UNA VELOCITA' CAMBIATA, MEMORIZZATA E
MANTENUTA ANCHE A FINE ALLERTA»; A27 N.B. «CONTA L'ULTIMO TASTO PREMUTO» e «UNA VELOCITA' SCELTA DALL'APP ... CONTA DAL
MOMENTO IN CUI E' SCELTA».

Caso della Classe T (codice 079dff6, 40 casi del gruppo G1 del giro Q4b):
``T|CO2|s0|a2|L0.5|press|3|24.0|card_u|3|28.1|press|1|28.6``: avvio a Velocità 1 a 18,0 s, App 3 letta a 24,0 (ultima
scelta, «lettura»), tasto 3 a 28,1 (annotato in viaggio a 28,2), App 1 a 28,6 letta a 28,95 (scelta di prima: letta
prima dell'arrivo del tasto, regola R2), VMC riletta a Velocità 1 fino alla memoria (36,95). La variabile
``qc6_velocita_1_cambiata`` guardava la scelta di prima come ultima scelta solo con l'ultima scelta un tasto («scheda»):
la Velocità 1 restava «VMC già a 1» e a fine allerta la VMC si fermava (atteso 1). Correzione nella variabile e nella
sua copia gemella ``velocita_1_cambiata_non_memorizzata`` (fine allerta prima della memoria): anche con l'ultima scelta
letta e il tasto della sua stessa velocità ancora in viaggio dopo di lei, che non sia un comando dell'automazione.

Modelli resi da Home Assistant e dal codice tradotto della modalità nativa (``_rendi``: stesso risultato). Le prove
«rilievo» falliscono sul codice 079dff6 e passano dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

from datetime import datetime, timezone

import pytest
from homeassistant.core import HomeAssistant

from .test_q3_c23_qc6_tasto_prima_della_lettura import (COMANDI, LETTURE, SCELTA, V0, VENTOLA, VIAGGIO, I, _comandi,
                                                        _letture, _qc6)
from .test_t2_r2_scelta_di_prima import PRIMA
from .test_v10312_rimando import _ventola

# alla memoria della Velocità 1 (36,95 s): ultima scelta l'App 3 letta a 24,0, scelta di prima l'App 1 letta a 29,0,
# tasto 3 ripetuto in viaggio (in dubbio) dalle 28,2, tempo della VMC 1 s
CASO = {V0: ("on", I + 18.0), SCELTA: f"00003|{I + 24.0}|lettura", PRIMA: f"00001|{I + 29.0}|lettura",
        LETTURE: _letture(v0=5.0, v1=29.0, v3=24.0), COMANDI: _comandi(18.0),
        VIAGGIO: f"1.0|3@{I + 28.2}@", VENTOLA: (_ventola(1), I + 36.95)}


async def test_rilievo_velocita_1_cambiata(hass: HomeAssistant, freezer) -> None:
    """La Velocità 1 è una velocità cambiata (su 079dff6 «VMC già a 1»)."""
    freezer.move_to(datetime.fromtimestamp(I + 36.95, timezone.utc))
    assert _qc6(hass, CASO)


def _comandi_con(**v: float) -> str:
    c = _comandi(18.0).split("|")
    for k, t in v.items():
        c[int(k[1:])] = c[8 + int(k[1:])] = str(I + t)
    return "|".join(c)


@pytest.mark.parametrize(("nome", "stati"), [
    # nessun tasto in viaggio dopo l'ultima scelta letta: come prima
    ("senza tasto in viaggio", {**CASO, VIAGGIO: "1.0"}),
    # il viaggio della velocità 3 è un comando dell'automazione (stessa ora nel Registro dei comandi), non un tasto
    ("comando dell'automazione", {**CASO, COMANDI: _comandi_con(c3=28.2)}),
    # VMC riletta a Velocità 1 prima che il tasto possa essere arrivato (28,95: 0,75 s dopo l'invio, tempo 1 s)
    ("rilettura prima dell'arrivo", {**CASO, VENTOLA: (_ventola(1), I + 28.95)}),
    # la scelta di prima è un tasto (non una lettura): il Registro ne sa l'ordine
    ("scelta di prima un tasto", {**CASO, PRIMA: f"00001|{I + 29.0}|scheda"}),
])
async def test_controllo_memoria(hass: HomeAssistant, freezer, nome: str, stati: dict) -> None:
    freezer.move_to(datetime.fromtimestamp(I + 36.95, timezone.utc))
    assert not _qc6(hass, stati), nome


async def test_rilievo_fine_allerta_prima_della_memoria(hass: HomeAssistant, freezer) -> None:
    """Copia gemella ``velocita_1_cambiata_non_memorizzata``: fine allerta (rientro a 34,0) con la Velocità 1 letta da
    5 s (su 079dff6 False: la VMC si fermava)."""
    stati = {**CASO, VENTOLA: (_ventola(1), I + 34.0),
             "sensor.vmc_master_alert_monitoraggio_co2": ("Nessuna Allerta", I + 34.0),
             "sensor.vmc_master_alert_monitoraggio_voc": ("Nessuna Allerta", I + 10.0),
             "sensor.vmc_master_status_ventola_lettura_codice_interpretato": ("Velocità 1", I + 29.0),
             "input_number.vmc_master_attesa_inquinanti_memoria": "8"}
    freezer.move_to(datetime.fromtimestamp(I + 34.0, timezone.utc))
    assert _qc6(hass, stati, "velocita_1_cambiata_non_memorizzata")
    assert not _qc6(hass, {VIAGGIO: "1.0"}, "velocita_1_cambiata_non_memorizzata")
