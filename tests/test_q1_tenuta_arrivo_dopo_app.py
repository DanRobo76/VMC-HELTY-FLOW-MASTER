"""Quattro scelte Q1 (F6): a fine allerta la velocità tenuta (Umidità, Lim. Δ PdR: ``velocita_tenuta``; Δ Temp.:
``scelta_prima_della_velocita_1``) non è la lettura dell'arrivo di un comando dell'automazione, anche del Rimando
della Scelta, mandato prima della velocità scelta dall'App o dal telecomando della VMC che il Registro ha annotato come
scelta di prima, letta dopo il tasto della velocità dell'allerta e prima che la VMC lo eseguisse, entro il tempo di
risposta della VMC più 1 secondo (8 secondi se non è noto).

Foglio Logiche A27 N.B. «UNA VELOCITA' SCELTA MENTRE UN COMANDO DELL'AUTOMAZIONE E' ANCORA IN VIAGGIO VERSO LA VMC NON
VIENE CANCELLATA»; A21 «LA STESSA VELOCITA' DI AVVIO NON CAMBIA NULLA, ANCHE SUBITO DOPO UN'ALTRA SCELTA: QUELLA VIENE
MEMORIZZATA LO STESSO» e «SE L'UMIDITA' HA AVVIATO LA VMC DA VELOCITA' 0 E SI SCEGLIE VELOCITA' 0 ... A FINE UMIDITA'
TORNA A VELOCITA' 0»; D6 «SCEGLIERE VELOCITA' 1 NON CAMBIA LA MEMORIA».

Caso del primo campione a quattro scelte (codice 97403c4):
``X|UMID|s0|a6|L3.7|press|0|44.0|press|1|49.6|card_u|6|56.7|press|0|56.9``: Umidità partita da 0 (avvio Notturna),
Velocità 1 dall'App cancellata dal riavvio e rimandata dal Rimando della Scelta a 56,0 s; tasto 6 a 56,7 s, Velocità
0 dall'App letta a 57,0 s (scelta di prima: il tasto non era ancora eseguito), arrivo del Rimando letto a 60,0 s, tasto
6 letto a 61,0 s. A fine Umidità la velocità tenuta era la Velocità 1 dell'arrivo del Rimando (finale 1, atteso 0).

Qui con la velocità di avvio Velocità 2 (``_scenario``) e il Δ Temp. di ``_fine_delta``. Modelli resi da Home
Assistant e dal codice tradotto della modalità nativa. Le prove «rilievo» falliscono sul codice 97403c4 e passano
dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

import time

import pytest
from homeassistant.core import HomeAssistant

from .test_t1_f2_scelta_prima_dell_avvio import _scenario, _tenuta
from .test_v10312_rimando import _rendi
from .test_v10313_osservazioni import _automazione, _comuni, _letture
from .test_v10315_qc2_velocita_imposta import (COMANDI, IN_VIAGGIO, LETTURE, SCELTA, SENSORE_DELTA, SPIA_DELTA,
                                               _metti)

PRIMA = "input_text.vmc_master_scelta_di_prima"

CASI_UMIDITA = {
    # rilievo: il caso (Velocità 0 dall'App in mezzo): niente da tenere, a fine Umidità torna la Velocità 0 (base
    # «Velocità 1»)
    "rilievo_velocita_0_dall_app": ("00000|57.0|lettura", {"v0": 57.0, "v1": 60.0, "v2": 61.0}, 56.0, "4.2", ""),
    # rilievo: lo stesso con la Velocità 3 dall'App: resta la 3 (base «Velocità 1»)
    "rilievo_velocita_3_dall_app": ("00003|57.0|lettura", {"v0": 44.0, "v1": 60.0, "v2": 61.0, "v3": 57.0}, 56.0,
                                    "4.2", "Velocità 3"),
    # controllo: senza la scelta di prima l'arrivo del Rimando letto dopo il tasto è la velocità in viaggio, come prima
    "controllo_senza_scelta_di_prima": ("", {"v0": 44.0, "v1": 60.0, "v2": 61.0}, 56.0, "4.2", "Velocità 1"),
    # controllo: il comando mandato dopo la lettura della scelta dall'App non è un comando di prima
    "controllo_comando_dopo_la_scelta": ("00003|57.0|lettura", {"v0": 44.0, "v1": 60.0, "v2": 61.0, "v3": 57.0},
                                         57.5, "1.0", "Velocità 1"),
    # controllo: letto oltre il tempo della VMC più 1 secondo (1 + 1 s) dall'invio: non è il suo arrivo
    "controllo_oltre_il_tempo": ("00003|57.0|lettura", {"v0": 44.0, "v1": 60.0, "v2": 61.0, "v3": 57.0}, 56.0, "1.0",
                                 "Velocità 1"),
}


@pytest.mark.parametrize("caso", list(CASI_UMIDITA))
async def test_fine_dell_umidita(hass: HomeAssistant, caso: str) -> None:
    """Fine dell'Umidità partita da 0 a 86,0 s (condizione finita a 58,0 s), VMC alla velocità di avvio (2), tasto 2
    a 56,8 s, comando 1 del Rimando (decisione 0) e riavvio 2 a 48,0 s."""
    prima, letture, rimando, tempo, atteso = CASI_UMIDITA[caso]
    t0 = _scenario(hass, 86.0, 2, "00002|56.8|scheda", letture, {"v1": rimando, "v2": 48.0}, {"v1": 0, "v2": 48.0},
                   None, tempo, fine=58.0)
    if prima:
        c, s, f = prima.split("|")
        prima = f"{c}|{round(t0 + float(s), 2)}|{f}"
    _metti(hass, PRIMA, prima)
    assert _tenuta(hass) == atteso, caso


def _fine_delta(hass: HomeAssistant, prima: str, letture: dict[str, float], comando: float, tempo: str) -> str:
    """Fine del Δ Temp. (evento a 38 s, condizione finita a 34 s, partito a 14 s con la VMC a Velocità 1): tasto 1 a
    36,8 s, scelta di prima ``prima``, comando della Velocità 6 a ``comando`` s (come ``_fine_delta`` di
    test_t2_r1_registro_vuoto, con il comando e la scelta di prima)."""
    t0 = round(time.time() - 38.0, 1)
    m1 = "input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore"
    for entita, stato in _comuni("Velocità 1").items():
        if entita not in (SPIA_DELTA, SENSORE_DELTA, m1):
            _metti(hass, entita, stato, t0)
    _metti(hass, SPIA_DELTA, "on", t0 + 14.0)
    _metti(hass, m1, "on", t0 + 14.0)
    _metti(hass, SENSORE_DELTA, "No", t0 + 34.0)
    _metti(hass, SCELTA, f"00001|{round(t0 + 36.8, 2)}|scheda")
    c, s, f = prima.split("|")
    _metti(hass, PRIMA, f"{c}|{round(t0 + float(s), 2)}|{f}")
    _metti(hass, LETTURE, _letture(**{k: round(t0 + v, 2) for k, v in letture.items()}))
    _metti(hass, COMANDI, _letture(v1=round(t0 + 14.0, 2), v6=round(t0 + comando, 2)))
    _metti(hass, IN_VIAGGIO, tempo)
    (passo,) = [b for b in _automazione()["actions"]
                if str(b.get("alias", "")).startswith("Fine dell'allerta Δ Temp. con la Velocità 1")]
    testo = passo["then"][0]["variables"]["scelta_prima_della_velocita_1"]
    return _rendi(hass, testo, {"trigger": {"id": "delta_temp_OFF", "platform": "template"}, "qc2": "A",
                                "lettura_ripartenza_black_out": 0}).strip()


CASI_DELTA = {
    # rilievo: Velocità 3 dall'App letta a 37,0 dopo il tasto 1, arrivo del comando 6 (mandato a 36,0) letto a 37,5,
    # tasto 1 letto a 37,9: la velocità scelta prima è la 3 (base «6»)
    "rilievo_arrivo_dopo_l_app": ("00003|37.0|lettura", {"v1": 37.9, "v3": 37.0, "v6": 37.5}, 36.0, "1.0", "3"),
    # controllo: comando mandato a 34,0, letto oltre il tempo della VMC più 1 secondo: la 6 è una scelta (come prima)
    "controllo_comando_letto_oltre_il_tempo": ("00003|37.0|lettura", {"v1": 37.9, "v3": 37.0, "v6": 37.5}, 34.0, "1.0",
                                               "6"),
    # controllo: tempo della VMC non noto, comando letto oltre gli 8 secondi: la 6 (come prima)
    "controllo_tempo_non_noto_oltre_8_secondi": ("00003|37.0|lettura", {"v1": 37.9, "v3": 37.0, "v6": 37.5}, 29.0, "",
                                                 "6"),
    # controllo: scelta di prima un tasto (la regola nuova è solo per una scelta dall'App letta dopo il tasto 1): il
    # tasto 3, che è l'ultima velocità scelta prima del tasto 1 (come prima)
    "controllo_scelta_di_prima_tasto": ("00003|36.5|scheda", {"v1": 37.9, "v3": 37.0, "v6": 37.5}, 36.0, "1.0", "3"),
}


@pytest.mark.parametrize("caso", list(CASI_DELTA))
async def test_fine_del_delta_temp(hass: HomeAssistant, caso: str) -> None:
    prima, letture, comando, tempo, atteso = CASI_DELTA[caso]
    assert _fine_delta(hass, prima, letture, comando, tempo) == atteso, caso
