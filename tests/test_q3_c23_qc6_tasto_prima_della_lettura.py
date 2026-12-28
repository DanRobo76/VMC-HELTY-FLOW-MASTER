"""Quattro scelte Q3 (C2, C3, QC6 = A): Inquinanti partiti da Velocità 0, la Velocità 1 scelta dopo un tasto della
finestra Telecomando di un'altra velocità che la VMC esegue dopo la lettura della Velocità 1 dall'App (la lettura è
arrivata prima del tasto, regola R2 del Registro Comandi e Scelte) è una velocità cambiata.

Foglio Logiche E6 «CON LA VMC A UN'ALTRA VELOCITA' O FERMA LA VELOCITA' 1 E' UNA VELOCITA' CAMBIATA, MEMORIZZATA E
MANTENUTA ANCHE A FINE ALLERTA»; E6 «UN TASTO DELLA FINESTRA TELECOMANDO PREMUTO DURANTE L'ALLERTA (PARTITA DA QUALSIASI
VELOCITA') VALE COME SCELTA ANCHE SE HOME ASSISTANT NON L'HA LETTO»; A27 N.B. «CONTA L'ULTIMO TASTO PREMUTO».

Casi del terzo campione a quattro scelte (codice e2b5fa7, Inquinanti CO₂ da 0, avvio a 18,0 s letto a 22,0 s, tempo
della VMC 4 s; tasto 6 a 24,0 s letto a 29,0 s):
- C2 ``X|CO2|s0|a2|L3.7|card_u|6|24.0|card_u|6|30.4|press|1|32.6|card_u|1|35.0``: tasto 6 ripetuto a 30,4 s, App 1 a
  32,6 s letta a 34,0 s (prima dell'arrivo del tasto: scelta di prima), tasto 1 a 35,0 s. Alla fine dell'allerta la
  variabile ``qc6_velocita_1_cambiata`` vedeva la lettura della Velocità 1 come ultimo passaggio («VMC già a 1») e
  guardava solo i tasti mandati dopo di lei: a fine allerta la VMC si fermava (atteso 1).
- C3 ``X|CO2|s0|a2|L3.7|card_u|6|24.0|card_u|6|35.3|press|1|36.3|press|1|39.8``: tasto 6 ripetuto a 35,3 s, App 1 a
  36,3 s letta a 37,0 s (scelta di prima), VMC riletta a Velocità 1 a 42,0 s (il tasto è arrivato e la Velocità 1 è
  scelta di nuovo). Alla memoria della Velocità 1 (44,95 s) l'ultima scelta era il tasto 6: non la Velocità 1, nessuna
  velocità cambiata, e a fine allerta la VMC si fermava (atteso 1 o 6).
Correzioni nella variabile e nella sua copia gemella ``velocita_1_cambiata_non_memorizzata`` (fine allerta prima della
memoria): anche un tasto di un'altra velocità mandato meno del tempo della VMC prima della lettura della Velocità 1 che è
l'ultimo passaggio, mai letto e senza un comando dell'automazione della Velocità 1 dopo di lui; e, con l'ultima scelta un
tasto di un'altra velocità mai letto e la Velocità 1 dall'App letta dopo il suo invio come scelta di prima, la VMC riletta
a Velocità 1 almeno il tempo della VMC dopo l'invio del tasto: si guarda la scelta di prima come ultima scelta.

Modelli resi da Home Assistant e dal codice tradotto della modalità nativa (``_rendi``: stesso risultato). Le prove
«rilievo» falliscono sul codice e2b5fa7 e passano dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

from datetime import datetime, timezone

import pytest
from homeassistant.core import HomeAssistant
from homeassistant.helpers.template import result_as_boolean

from .test_t2_r2_scelta_di_prima import PRIMA, _variabile
from .test_v10312_rimando import _rendi, _ventola
from .test_v10313_registro import INIZIO

I = INIZIO
V0 = "input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0"
SCELTA = "input_text.vmc_master_ultima_scelta_utente"
LETTURE = "input_text.vmc_master_ultime_letture_velocita"
COMANDI = "input_text.vmc_master_ultimi_comandi_automazione"
VIAGGIO = "input_text.vmc_master_comandi_in_viaggio"
VENTOLA = "sensor.vmc_master_status_ventola"


def _letture(**v: float) -> str:
    r = ["0.0"] * 8
    for k, t in v.items():
        r[int(k[1:])] = str(I + t)
    return "|".join(r)


def _comandi(c1: float) -> str:
    c = ["0.0"] * 16
    c[1] = c[9] = str(I + c1)
    return "|".join(c)


# C2 alla fine dell'allerta (42,0 s): ultima scelta il tasto 1, scelta di prima il tasto 6 delle 24,0, Velocità 1 letta a
# 34,0, tasto 6 ripetuto ancora in viaggio
CASO_2 = {V0: ("on", I + 18.0), SCELTA: f"00001|{I + 35.0}|scheda", PRIMA: f"00006|{I + 24.0}|scheda",
          LETTURE: _letture(v0=5.0, v1=34.0, v6=29.0), COMANDI: _comandi(18.0),
          VIAGGIO: f"4.0|6@{I + 30.4}|1@{I + 35.0}", VENTOLA: (_ventola(1), I + 42.0)}
# C3 alla memoria della Velocità 1 (44,95 s): ultima scelta il tasto 6 delle 24,0 (il tasto 6 ripetuto a 35,3 non l'ha
# cambiata), scelta di prima la Velocità 1 dall'App letta a 37,0, VMC riletta a Velocità 1 a 42,0
CASO_3 = {V0: ("on", I + 18.0), SCELTA: f"00006|{I + 24.0}|scheda", PRIMA: f"00001|{I + 37.0}|lettura",
          LETTURE: _letture(v0=5.0, v1=37.0, v6=29.0), COMANDI: _comandi(18.0),
          VIAGGIO: f"4.0|6@{I + 35.3}", VENTOLA: (_ventola(1), I + 42.0)}


def _stati(hass: HomeAssistant, stati: dict[str, tuple[str, float] | str]) -> None:
    """Stati di Home Assistant (con l'ora del cambio); le spie anche come binary_sensor, come le legge la modalità
    nativa."""
    for entita, valore in stati.items():
        stato, ora = valore if isinstance(valore, tuple) else (valore, None)
        hass.states.async_set(entita, stato, timestamp=ora)
        if entita.startswith("input_boolean."):
            hass.states.async_set(entita.replace("input_boolean.", "binary_sensor."), stato, timestamp=ora)


def _qc6(hass: HomeAssistant, stati: dict, nome: str = "qc6_velocita_1_cambiata") -> bool:
    _stati(hass, stati)
    return result_as_boolean(_rendi(hass, _variabile(nome), {"qc6": "A"}))


@pytest.mark.parametrize(("nome", "stati"), [("C2: tasto 6 mandato prima della lettura della Velocità 1", CASO_2),
                                             ("C3: Velocità 1 riletta dopo l'arrivo del tasto 6", CASO_3)])
async def test_rilievo_velocita_1_cambiata(hass: HomeAssistant, nome: str, stati: dict) -> None:
    """La Velocità 1 è una velocità cambiata (su e2b5fa7 «VMC già a 1» o ultima scelta non a Velocità 1)."""
    assert _qc6(hass, stati), nome


@pytest.mark.parametrize(("nome", "stati"), [
    # C2: un comando dell'automazione della Velocità 1 dopo il tasto 6 (riavvio a 31,0): la VMC torna a 1 prima della
    # scelta
    ("comando della Velocità 1 dopo il tasto", {**CASO_2, COMANDI: _comandi(31.0)}),
    # C3: VMC riletta a Velocità 1 prima che il tasto possa essere arrivato (38,0: 2,7 s dopo l'invio)
    ("rilettura prima dell'arrivo", {**CASO_3, VENTOLA: (_ventola(1), I + 38.0)}),
    # C3: comando dell'automazione della Velocità 1 dopo il tasto 6 (40,0)
    ("comando della Velocità 1 dopo il tasto (C3)", {**CASO_3, COMANDI: _comandi(40.0)}),
    # C3: la scelta di prima è un tasto della Velocità 1 (non una lettura): il Registro ne sa l'ordine
    ("scelta di prima un tasto", {**CASO_3, PRIMA: f"00001|{I + 37.0}|scheda"}),
    # C3: la VMC letta a un'altra velocità (6) dopo la Velocità 1: il tasto è stato letto
    ("tasto letto", {**CASO_3, LETTURE: _letture(v0=5.0, v1=37.0, v6=40.0), VENTOLA: (_ventola(6), I + 42.0)}),
])
async def test_controllo_memoria(hass: HomeAssistant, nome: str, stati: dict) -> None:
    assert not _qc6(hass, stati), nome


@pytest.mark.parametrize(("nome", "stati"), [
    # C2: il tasto 6 mandato almeno il tempo della VMC prima della lettura (29,5: 4,5 s): la VMC lo aveva già eseguito e
    # la regola C2 non vale
    ("tasto eseguito prima della lettura", {**CASO_2, VIAGGIO: f"4.0|6@{I + 29.5}|1@{I + 35.0}"}),
    # C2: tempo della VMC non noto: la regola C2 non vale
    ("tempo non noto", {**CASO_2, VIAGGIO: f"6@{I + 30.4}|1@{I + 35.0}"}),
])
async def test_controllo_q5a_12(hass: HomeAssistant, nome: str, stati: dict) -> None:
    """Quattro scelte Q5 (Q5A-12, Foglio E6 «CON LA VMC A UN'ALTRA VELOCITA' O FERMA LA VELOCITA' 1 E' UNA VELOCITA'
    CAMBIATA»): senza la regola C2 la Velocità 1 è cambiata lo stesso, perché la sua lettura (34,0) viene dopo la
    lettura della Velocità 6 (29,0) e 16 s dopo l'ultimo comando 1 dell'automazione (18,0): nessun comando la porta, e il
    tasto 1 dopo di lei (35,0) non cambia nulla. Prima del giro Q5 questi controlli davano False («come prima») solo
    perché il ciclo delle letture dopo il comando 1 valeva entro 13 s."""
    assert _qc6(hass, stati), nome


async def test_rilievo_fine_allerta_prima_della_memoria(hass: HomeAssistant, freezer) -> None:
    """Copia gemella ``velocita_1_cambiata_non_memorizzata``: fine allerta (rientro a 42,0) con la Velocità 1 letta da
    8 s, caso C2 (su e2b5fa7 False: la VMC si fermava)."""
    stati = {**CASO_2,
             "sensor.vmc_master_alert_monitoraggio_co2": ("Nessuna Allerta", I + 42.0),
             "sensor.vmc_master_alert_monitoraggio_voc": ("Nessuna Allerta", I + 10.0),
             "sensor.vmc_master_status_ventola_lettura_codice_interpretato": ("Velocità 1", I + 34.0),
             "input_number.vmc_master_attesa_inquinanti_memoria": "8"}
    freezer.move_to(datetime.fromtimestamp(I + 42.0, timezone.utc))
    assert _qc6(hass, stati, "velocita_1_cambiata_non_memorizzata")
    # quattro scelte Q5 (Q5A-12): con il tasto 6 eseguito prima della lettura la Velocità 1 è cambiata lo stesso (letta
    # dopo la Velocità 6, 16 s dopo l'ultimo comando 1); non lo è con il comando 1 dell'automazione dopo il tasto (31,0)
    assert _qc6(hass, {VIAGGIO: f"4.0|6@{I + 29.5}|1@{I + 35.0}"}, "velocita_1_cambiata_non_memorizzata")
    assert not _qc6(hass, {COMANDI: _comandi(31.0)}, "velocita_1_cambiata_non_memorizzata")
