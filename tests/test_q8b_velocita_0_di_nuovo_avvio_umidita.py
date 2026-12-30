"""Quattro scelte Q8 (giro Q8b, Q8B-2): Velocità 0 premuta di nuovo dopo lo scadere dell'attesa dell'avvio dell'Umidità
[Foglio A21, A27 N.B.].

Caso (trovato nei gemelli del giro Q7b): X|UMID|s3|a6|L3.7|card_u|0|35.0|card_u|0|38.5. VMC a Velocità 3, tasto della
Velocità 0 a 35,0 s (nell'attesa dell'avvio; la VMC lenta lo esegue a 38,7 s), scadere dell'attesa dell'avvio a 38,0 s:
la rilettura aspetta il tasto ancora in viaggio (VMC letta a 0 a 38,95 s) e l'Umidità decide a 40,0 s, partita da
Velocità 0, con il comando d'avvio della Notturna. Il secondo tasto della Velocità 0, a 38,5 s (dopo lo scadere, prima
della decisione), era l'evento generico del QC5 (``qc5_dopo_lo_scadere`` = 'evento'): il Rimando della Scelta aspettava
il comando d'avvio e rimandava la Velocità 0 a 48,5 s; la VMC si fermava e il riavvio dell'Umidità la riportava alla
Notturna solo a 60,2 s, dopo il rientro (VMC a 0 prima del rientro, attesa 6). Per il Foglio la Velocità 0 di nuovo
con la VMC già ferma non cambia nulla (A21 «UNA VELOCITA' 0 SCELTA DI NUOVO CON LA VMC GIA' FERMA, PRIMA DEL RIAVVIO, NON
CAMBIA NULLA: IL RIAVVIO SI CONTA DALLA PRIMA VELOCITA' 0»): il comando d'avvio è la ripartenza alla velocità di avvio
e la Velocità 0 non si rimanda più (A27 N.B. «DOPO LA RIPARTENZA LA VELOCITA' 0 NON VIENE PIU' RIMANDATA»), come già
dopo lo scadere dell'avvio degli Inquinanti. Dalla Q8 l'evento generico non vale per la Velocità 0 premuta dopo lo
scadere dell'avvio dell'Umidità quando la scelta di prima è una Velocità 0 fatta prima dello scadere.

Modelli resi da Home Assistant e dal codice tradotto della modalità nativa (``_rendi``). Le prove con «rilievo» nel nome
falliscono sulla 8ab3937 (codice prima della Q8, con questo file copiato nella sua cartella tests) e passano dopo;
quelle con «regola» passano prima e dopo.
"""

from __future__ import annotations

import time

import pytest
from homeassistant.core import HomeAssistant

from .test_v10312_rimando import _rendi, _rimando, _Stato
from .test_v10314_rimando_avvio import ALLERTA_UMIDITA, SPIA_UMIDITA
from .test_v10315_qc2_qc5 import _metti

EVENTO = "input_text.vmc_master_evento_allo_scadere"
OPZIONE_UMIDITA = "input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita"


def _qc5(hass: HomeAssistant, *, codice: str = "00000", evento: str = "spia_umidita_on", dopo: float = 0.5,
         prima: str = "00000", prima_da: float = -3.0, fonte_prima: str = "scheda") -> str:
    """``qc5_dopo_lo_scadere`` del Rimando per il tasto ``codice`` premuto ``dopo`` secondi dopo lo scadere di
    ``evento`` (decisione non ancora presa), con la scelta di prima ``prima`` fatta ``prima_da`` secondi dallo scadere
    (negativo: prima dello scadere). Umidità oltre soglia, Spia Umidità ancora spenta (avvio non ancora deciso)."""
    ts = round(time.time(), 1)
    scadere = round(ts - dopo, 1)
    _metti(hass, EVENTO, f"{scadere}|0|{evento}")
    hass.states.async_set(SPIA_UMIDITA, "off", timestamp=ts - 200)
    hass.states.async_set(ALLERTA_UMIDITA, "Allerta", timestamp=scadere - 28)
    hass.states.async_set(OPZIONE_UMIDITA, "on", timestamp=ts - 1000)
    variabili = {"trigger": {"to_state": _Stato(f"{codice}|{ts}|scheda"),
                             "from_state": _Stato(f"{prima}|{round(scadere + prima_da, 1)}|{fonte_prima}")},
                 "codice": codice, "indice": int(codice), "ts_scelta": ts, "allerta_scelta": ""}
    return _rendi(hass, _rimando()["variables"]["qc5_dopo_lo_scadere"], variabili).strip()


@pytest.mark.parametrize("dopo", [0.1, 0.5, 1.0, 2.0])
@pytest.mark.parametrize(("prima_da", "fonte_prima"), [(-3.0, "scheda"), (-1.0, "scheda"), (-0.1, "scheda"),
                                                       (-2.5, "lettura"), (-100.0, "lettura")])
async def test_rilievo_q8b2_velocita_0_di_nuovo_dopo_lo_scadere_dell_avvio(hass: HomeAssistant, dopo: float,
                                                                         prima_da: float, fonte_prima: str) -> None:
    """Velocità 0 di nuovo, la prima prima dello scadere (tasto ancora in viaggio, o letta): niente evento generico
    (sulla base: 'evento', e la Velocità 0 si rimandava dopo il comando d'avvio)."""
    assert _qc5(hass, dopo=dopo, prima_da=prima_da, fonte_prima=fonte_prima) == ""


@pytest.mark.parametrize(("nome", "argomenti", "atteso"), [
    # la prima Velocità 0 dopo lo scadere (o nello stesso decimo): conta anche lei dopo lo scadere, come prima
    ("prima_dopo_lo_scadere", {"prima_da": 0.2, "dopo": 0.5}, "evento"),
    ("prima_nello_stesso_decimo", {"prima_da": 0.0, "dopo": 0.5}, "evento"),
    # un'altra velocità dopo la Velocità 0: la ripartenza non c'entra, come prima
    ("tasto_tre", {"codice": "00003"}, "evento"),
    # un altro evento dell'Umidità (memoria della Velocità 0): come prima
    ("memoria_umidita", {"evento": "umidita_velocita_0"}, "evento"),
    # avvio degli Inquinanti: la Velocità 0 non si rimanda (come prima, anche con la scelta di prima 0)
    ("avvio_inquinanti", {"evento": "inquinanti_co2_voc_on"}, ""),
    # nello stesso decimo dello scadere: non è dopo lo scadere (come prima)
    ("stesso_decimo_dello_scadere", {"dopo": 0.0}, ""),
])
async def test_regola_q8b2_altri_tasti_dopo_lo_scadere(hass: HomeAssistant, nome: str, argomenti: dict,
                                                       atteso: str) -> None:
    assert _qc5(hass, **argomenti) == atteso, nome


def test_rilievo_q8b2_testi() -> None:
    """La regola nella descrizione del Rimando della Scelta."""
    descrizione = " ".join(_rimando()["description"].split())
    assert ("né la Velocità 0 premuta di nuovo dopo lo scadere dell'attesa dell'avvio dell'Umidità, dopo una Velocità 0 "
            "scelta prima dello scadere") in descrizione
    assert "e[2] == 'spia_umidita_on' and prima[0] == '00000'" in _rimando()["variables"]["qc5_dopo_lo_scadere"]
