"""Quattro scelte Q7 (FZ-C): Automazione VMC Master, ramo delle memorie del Congelamento. Con l'ultima scelta del Registro
che è ancora il tasto della Velocità 0 premuto durante l'allerta, la velocità letta (che il Registro non ha annotato come
scelta: l'arrivo di un tasto della finestra Telecomando o di un comando mandato prima dello 0), senza un comando
dell'automazione con quella velocità mandato dopo lo 0, non è una velocità scelta: la memoria del Congelamento resta
l'ultima scelta fatta prima dello 0 (QC1 del Rimando della Scelta) e la VMC torna a Velocità 0, come per la Velocità 0
letta (variabile ``arrivo_tasto_prima_dello_zero``, nella condizione del ramo «Velocità 0»).

Foglio Logiche C6 «SE SI SCEGLIE VELOCITA' 0 NON CAMBIA NULLA ... E A FINE ALLERTA TORNA LA VELOCITA' DI PRIMA», A27 N.B.
«CONTA L'ULTIMO TASTO PREMUTO». Caso: ``X|CONG|s0|a2|L3.7|card_u|6|10.7|card_u|3|13.2|card_u|0|13.4|press|3|15.1``:
al tasto 0 la memoria diventa la Velocità 3 (tasto di prima), poi l'arrivo del tasto 6 letto a 15,0 la rendeva Notturna
e a fine allerta tornava la Notturna (atteso 3); lo stesso negli altri 5 casi CONG della famiglia FZ.

Le prove «rilievo» falliscono su c8edf66 (la variabile non c'è) e passano dopo.
"""

from __future__ import annotations

import time
from typing import Any

import pytest
from homeassistant.core import HomeAssistant

from tests.test_b35_allerte import _rami
from tests.test_v10312_rimando import _imposta as _imposta_una
from tests.test_v10312_rimando import _rendi
from tests.test_v10315_scelta_dopo_scelta import SPIA_GELO, _imposta

SCELTA = "input_text.vmc_master_ultima_scelta_utente"
SCELTA_DI_PRIMA = "input_text.vmc_master_scelta_di_prima"
COMANDI = "input_text.vmc_master_ultimi_comandi_automazione"


def _ramo_congelamento() -> dict[str, Any]:
    trovati = [r for r in _rami() if any("arrivo_comando_inquinanti" in (p.get("variables") or {})
                                         for p in r.get("sequence", []))]
    assert len(trovati) == 1
    return trovati[0]


def _variabile() -> str:
    trovati = [p["variables"]["arrivo_tasto_prima_dello_zero"] for p in _ramo_congelamento()["sequence"]
               if "arrivo_tasto_prima_dello_zero" in (p.get("variables") or {})]
    assert len(trovati) == 1, "manca la variabile arrivo_tasto_prima_dello_zero del ramo del Congelamento"
    return trovati[0]


def _arrivo(hass: HomeAssistant, tid: str, scelta: str, spia: str = "on", comando: float | None = None,
            prima: str = "scheda") -> str:
    """Congelamento iniziato 10 s fa (spia ``spia``); ``scelta`` = l'Ultima Scelta con l'ora in secondi dall'inizio
    («0|3.4|scheda»), dopo la scelta di prima (Velocità 3 a 3,2 s, fonte ``prima``); ``comando`` = secondi dall'inizio
    dell'ultimo comando dell'automazione della Velocità 6."""
    adesso = time.time()
    inizio = round(adesso - 10.0, 1)
    _imposta(hass, SPIA_GELO, spia, inizio)
    v, ora, fonte = scelta.split("|")
    _imposta_una(hass, SCELTA, f"0000{v}|{round(inizio + float(ora), 1)}|{fonte}")
    _imposta_una(hass, SCELTA_DI_PRIMA, f"00003|{round(inizio + 3.2, 1)}|{prima}")
    ore = [inizio, 0, 0, 0, 0, 0, round(inizio + comando, 1) if comando is not None else 0, 0]
    _imposta_una(hass, COMANDI, "|".join(str(t) for t in ore))
    return _rendi(hass, _variabile(), {"trigger": {"id": tid}}).strip()


@pytest.mark.parametrize(("tid", "scelta", "spia", "comando", "prima", "atteso"), [
    ("spia_velocita_notturna_congelamento", "0|3.4|scheda", "on", None, "scheda", "00006"),  # il caso: arrivo del tasto 6
    ("spia_velocita_3_congelamento", "0|3.4|scheda", "on", None, "scheda", "00003"),         # arrivo del tasto 3 di prima
    ("spia_velocita_notturna_congelamento", "0|3.4|scheda", "on", 1.0, "scheda", "00006"),   # comando 6 prima dello 0
    ("spia_velocita_notturna_congelamento", "0|3.4|scheda", "on", 4.0, "scheda", ""),        # comando 6 dopo lo 0
    ("spia_velocita_notturna_congelamento", "0|3.4|scheda", "on", None, "lettura", ""),      # scelta di prima dall'App
    ("spia_velocita_notturna_congelamento", "6|5.0|lettura", "on", None, "scheda", ""),      # la Notturna è una scelta
    ("spia_velocita_notturna_congelamento", "0|5.0|lettura", "on", None, "scheda", ""),      # Velocità 0 dall'App
    ("spia_velocita_notturna_congelamento", "0|-2.0|scheda", "on", None, "scheda", ""),      # tasto 0 prima dell'inizio
    ("spia_velocita_notturna_congelamento", "0|3.4|scheda", "off", None, "scheda", ""),      # inizio dell'allerta
    ("spia_velocita_0_congelamento", "0|3.4|scheda", "on", None, "scheda", ""),
    ("Congelamento ON", "0|3.4|scheda", "on", None, "scheda", ""),
])
async def test_rilievo_arrivo_dopo_lo_zero(hass: HomeAssistant, tid: str, scelta: str, spia: str,
                                           comando: float | None, prima: str, atteso: str) -> None:
    """Il codice della velocità letta se non è una velocità scelta, altrimenti vuoto (c8edf66: la variabile non c'è)."""
    assert _arrivo(hass, tid, scelta, spia, comando, prima) == atteso


async def test_rilievo_ramo_velocita_0() -> None:
    """La variabile porta al ramo «Velocità 0» (la memoria resta, la VMC torna a Velocità 0), come l'arrivo di un
    comando degli Inquinanti."""
    (scelta,) = [p for p in _ramo_congelamento()["sequence"] if "choose" in p]
    zero = scelta["choose"][0]
    testo = str(zero["conditions"])
    assert "spia_velocita_0_congelamento" in testo
    assert "{{ arrivo_tasto_prima_dello_zero != '' }}" in testo and "{{ arrivo_comando_inquinanti }}" in testo
    # il ciclo di conferma non si ferma per una scelta nuova della velocità letta (come nel suo ramo)
    ciclo = str(zero["sequence"])
    assert ciclo.count("not in ['00000', arrivo_tasto_prima_dello_zero or '00000']") == 2
