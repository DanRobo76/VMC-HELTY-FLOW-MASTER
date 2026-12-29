"""Quattro scelte Q6 (FP): per il Lim. Δ PdR il tasto della finestra Telecomando che è la scelta di prima della
Velocità 0 è dopo l'ultima memorizzazione dell'allerta se la sua ora vera (``last_changed`` dello stato precedente
dell'Ultima Scelta, scritto nell'istante del tasto) è dopo l'accensione della memoria; come FB nel Registro, l'ora del
tasto arrotondata al decimo non si confronta con un'ora vera arrotondata.

Foglio Logiche F6 «SE DURANTE L'ALLERTA SI SCEGLIE VELOCITA' 0 NON CAMBIA NULLA (VMC GIA' FERMA) ... E A FINE ALLERTA
TORNA LA VELOCITA' DI PRIMA, CIOE' L'ULTIMA SCELTA FATTA PRIMA DELLO 0, ANCHE DURANTE L'ALLERTA», «LA NUOVA VELOCITA'
VIENE MEMORIZZATA E RIPRISTINATA A FINE ALLERTA»; QC1 A. Caso (gemello del giro):
``X|PDR|s3|a2|L0.5|card_u|1|28.4|card_u|3|45.0|card_u|0|45.2|press|0|46.7``: memoria della Velocità 1 accesa a 955,95
(956,0 al decimo), tasto 3 a 956,0 preso per già memorizzato, il tasto 0 lo cancellava e a fine allerta tornava la
Velocità 1 (atteso 3).

Modelli resi da Home Assistant e dal codice tradotto della modalità nativa (``_rendi``). Le prove «rilievo» falliscono
sul codice fa35a8f e passano dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

import time
from datetime import datetime, timezone

from homeassistant.core import HomeAssistant, State

from .test_v10312_rimando import _rendi, _Stato
from .test_v10315_pdr_zero_dopo_scelta import PDR, SCONSIGLIA, _memoria_pdr
from .test_v10315_scelta_dopo_scelta import CHIAVI, _imposta, _modello_qc1

SCELTA = "input_text.vmc_master_ultima_scelta_utente"


def _qc1(hass: HomeAssistant, vero: float, memoria: float, fonte: str = "scheda") -> str:
    """Tasto 0 adesso durante il Lim. Δ PdR (iniziato 40 s fa, memoria della Velocità 3 all'inizio); memoria della
    Velocità 1 accesa a ``tv + memoria`` s e scelta di prima la Velocità 3 con l'ora ``tv`` (al decimo, 3 s fa) e l'ora
    vera ``tv + vero`` (``last_changed``)."""
    adesso = time.time()
    inizio = adesso - 40
    tv = round(adesso - 3.0, 1)
    for k in range(8):
        _imposta(hass, _memoria_pdr(k), "on" if k == 3 else "off", inizio)
        _imposta(hass, f"input_boolean.vmc_master_spia_velocita_{CHIAVI[k]}_congelamento", "off", inizio - 100)
    _imposta(hass, _memoria_pdr(3), "off", tv + memoria)
    _imposta(hass, _memoria_pdr(1), "on", tv + memoria)
    _imposta(hass, "input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia", "off", inizio - 100)
    for spia in ("input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr",
                 "input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0"):
        _imposta(hass, spia, "off", inizio - 100)
    hass.states.async_set(PDR, SCONSIGLIA, timestamp=inizio)
    hass.states.async_set("input_number.vmc_master_attesa_pdr_ripristino", "16.0")
    da = State(SCELTA, f"00003|{tv}|{fonte}", last_changed=datetime.fromtimestamp(tv + vero, timezone.utc))
    variabili = {"trigger": {"from_state": da, "to_state": _Stato(f"00000|{round(adesso, 1)}|scheda")},
                 "codice": "00000", "ts_scelta": round(adesso, 1), "allerta_scelta": "pdr",
                 "repeat": {"first": True, "index": 1}}   # quattro scelte Q7 (FZ): il primo giro del ciclo della regola QC1
    return _rendi(hass, _modello_qc1(), variabili).strip()


async def test_rilievo_tasto_dopo_la_memoria_nello_stesso_decimo(hass: HomeAssistant) -> None:
    """Tasto 3 vero 0,05 s dopo l'accensione della memoria della Velocità 1, tutti e due nello stesso decimo: il tasto
    3 non è ancora memorizzato e diventa la memoria (base: preso per già memorizzato, '')."""
    assert _qc1(hass, 0.02, -0.03) == "3"


async def test_controllo_tasto_prima_della_memoria(hass: HomeAssistant) -> None:
    """Tasto 3 vero 0,03 s prima dell'accensione della memoria (stesso decimo): già memorizzato, '' (come prima)."""
    assert _qc1(hass, -0.04, -0.01) == ""


async def test_controllo_tasto_nel_decimo_dopo(hass: HomeAssistant) -> None:
    """Memoria accesa nel decimo prima del tasto: il tasto è dopo, '3' (come prima)."""
    assert _qc1(hass, 0.0, -0.12) == "3"


async def test_controllo_scelta_dall_app(hass: HomeAssistant) -> None:
    """Scelta di prima dall'App (una lettura, senza ora vera): la regola di prima, al decimo, '' (come prima)."""
    assert _qc1(hass, 0.02, -0.03, "lettura") == ""
