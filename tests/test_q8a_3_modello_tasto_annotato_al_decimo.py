"""Quattro scelte Q7 (Q8A-3, giro Q8a, regola del giro 12): modello della Classe T (modello_c.arrivi_tasto_latenza e
_riletta_dopo_il_tasto, funzione _da_invio_ha; estensione scritta in SCELTE['QC13']['motivo']).

Il Registro Comandi e Scelte conta i secondi dall'invio di un tasto della finestra Telecomando con l'ora del tasto
annotata al decimo (regole R3, S4-2 e W-5 di «spiegata»): un tasto a un decimo esatto del banco puo' sembrare mandato
0,05 s prima. Le due letture uguali:
``X|CO2|s3|a2|L3.7|press|0|23.4|press|1|33.2|card_u|1|36.0|press|0|37.3`` (tempo 2,0 misurato sulla Velocita' 1
dall'App uguale al riavvio, vero 3,7; tasto 1 in dubbio delle 36,0 annotato 947,0 e Velocita' 0 letta a
38,0: per il Registro e' gia' eseguito, il suo vero arrivo letto a 43,95 e' una scelta e il codice finisce a 1; prima
atteso solo 0) e ``X|CO2|s3|a2|L1.2|press|0|23.4|card_u|1|36.0|press|0|37.3|press|1|39.7`` (Velocita' 1
dall'App vera: atteso 1, e 0 per Q8A-1) hanno le stesse letture e gli stessi comandi: valgono le due. Un
decimo prima del bordo (``X|CO2|s3|a2|L3.7|press|0|23.7|press|1|33.5|card_u|1|36.1|press|0|37.6``, 1,85 s veri) il
tasto resta in viaggio anche per il Registro: resta solo 0.

La prova «rilievo» fallisce sul modello di 8ab3937 e passa dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

import copy
import json

import pytest

from .test_q1_modello_persa_dopo_la_scelta import D, _caso

GEMELLO_L37 = json.loads(r"""{"id": "X|CO2|s3|a2|L3.7|press|0|23.4|press|1|33.2|card_u|1|36.0|press|0|37.3", "t0": 311.05, "snaps": {"final": [1, true]}, "log": [[23.4, "speed", 0, "user", 3], [31.95, "cmd", "0000001", "ha", 0], [33.2, "speed", 1, "user", 0], [35.65, "speed", 1, "cmd_ha", 1], [36.0, "cmd", "0000001", "user", 1], [37.3, "speed", 0, "user", 1], [39.7, "speed", 1, "cmd_user", 0]], "seen": [[0.0, 3], [23.95, 0], [33.95, 1], [37.95, 0], [43.95, 1]], "events": [[23.4, "press", 0], [33.2, "press", 1], [36.0, "press", 1], [37.3, "press", 0]], "trig": [[18.0, "inquinanti_co2_voc_on"], [23.95, "Black-Out Scelta Vel. 1"], [23.95, "Black-Out Scelta Lettura"], [31.95, "spia_velocita_0_inquinanti_co2_voc"], [31.95, "Black-Out Scelta Vel. 1"], [33.95, "Black-Out Scelta Vel. 1"], [36.0, "Black-Out Scelta Vel. 1"], [37.95, "Black-Out Scelta Vel. 1"], [37.95, "Black-Out Scelta Lettura"], [43.95, "Black-Out Scelta Vel. 1"], [50.0, "inquinanti_co2_voc_off"]], "raw": [[23.95, "00000"], [33.95, "00001"], [37.95, "00000"], [43.95, "00001"]], "ip": []}""")
GEMELLO_L12 = json.loads(r"""{"id": "X|CO2|s3|a2|L1.2|press|0|23.4|card_u|1|36.0|press|0|37.3|press|1|39.7", "t0": 311.05, "snaps": {"final": [1, true]}, "log": [[23.4, "speed", 0, "user", 3], [31.95, "cmd", "0000001", "ha", 0], [33.15, "speed", 1, "cmd_ha", 0], [36.0, "cmd", "0000001", "user", 1], [37.2, "speed", 1, "cmd_user", 1], [37.3, "speed", 0, "user", 1], [39.7, "speed", 1, "user", 0]], "seen": [[0.0, 3], [23.95, 0], [33.95, 1], [37.95, 0], [43.95, 1]], "events": [[23.4, "press", 0], [36.0, "press", 1], [37.3, "press", 0], [39.7, "press", 1]], "trig": [[18.0, "inquinanti_co2_voc_on"], [23.95, "Black-Out Scelta Vel. 1"], [23.95, "Black-Out Scelta Lettura"], [31.95, "spia_velocita_0_inquinanti_co2_voc"], [31.95, "Black-Out Scelta Vel. 1"], [33.95, "Black-Out Scelta Vel. 1"], [36.0, "Black-Out Scelta Vel. 1"], [37.95, "Black-Out Scelta Vel. 1"], [37.95, "Black-Out Scelta Lettura"], [43.95, "Black-Out Scelta Vel. 1"], [50.0, "inquinanti_co2_voc_off"]], "raw": [[23.95, "00000"], [33.95, "00001"], [37.95, "00000"], [43.95, "00001"]], "ip": []}""")
PRIMA_DEL_BORDO = json.loads(r"""{"id": "X|CO2|s3|a2|L3.7|press|0|23.7|press|1|33.5|card_u|1|36.1|press|0|37.6", "t0": 311.05, "snaps": {"final": [0, true]}, "log": [[23.7, "speed", 0, "user", 3], [31.95, "cmd", "0000001", "ha", 0], [33.5, "speed", 1, "user", 0], [35.65, "speed", 1, "cmd_ha", 1], [36.1, "cmd", "0000001", "user", 1], [37.6, "speed", 0, "user", 1], [39.8, "speed", 1, "cmd_user", 0], [43.95, "cmd", "0000000", "ha", 1], [47.65, "speed", 0, "cmd_ha", 1], [50.0, "cmd", "0000000", "ha", 0], [53.7, "speed", 0, "cmd_ha", 0]], "seen": [[0.0, 3], [23.95, 0], [33.95, 1], [37.95, 0], [43.95, 1], [47.95, 0]], "events": [[23.7, "press", 0], [33.5, "press", 1], [36.1, "press", 1], [37.6, "press", 0]], "trig": [[18.0, "inquinanti_co2_voc_on"], [23.95, "Black-Out Scelta Vel. 1"], [23.95, "Black-Out Scelta Lettura"], [31.95, "spia_velocita_0_inquinanti_co2_voc"], [31.95, "Black-Out Scelta Vel. 1"], [33.95, "Black-Out Scelta Vel. 1"], [36.1, "Black-Out Scelta Vel. 1"], [37.95, "Black-Out Scelta Vel. 1"], [37.95, "Black-Out Scelta Lettura"], [43.95, "Black-Out Scelta Vel. 1"], [43.95, "Black-Out Scelta Vel. 0"], [47.95, "Black-Out Scelta Vel. 1"], [47.95, "Black-Out Scelta Lettura"], [50.0, "inquinanti_co2_voc_off"], [50.0, "Black-Out Scelta Vel. 0"]], "raw": [[23.95, "00000"], [33.95, "00001"], [37.95, "00000"], [43.95, "00001"], [47.95, "00000"]], "ip": []}""")


def _esito(g: dict, finale: int | None = None) -> str:
    g = copy.deepcopy(g)
    if finale is not None:
        g['snaps'] = {'final': [finale, True]}
    return D.valuta(_caso(g['id']), g)['esito']


def test_rilievo_arrivo_del_tasto_preso_per_una_scelta() -> None:
    """Il finale 1 del codice (tasto 1 gia' eseguito per il Registro, il suo vero arrivo e' una scelta) e' ammesso
    (8ab3937: sbagliato, atteso solo 0)."""
    assert _esito(GEMELLO_L37) == 'giusto'


@pytest.mark.parametrize(("nome", "g", "finale", "esito"), [
    ("gemello L3.7, finale 0 (Velocita' 0 dall'App, l'ultima scelta)", GEMELLO_L37, 0, 'giusto'),
    ("gemello L3.7, finale 3 (mai scelta)", GEMELLO_L37, 3, 'sbagliato'),
    ("gemello L1.2, finale 1", GEMELLO_L12, None, 'giusto'),
    ("gemello L1.2, finale 3", GEMELLO_L12, 3, 'sbagliato'),
    ("un decimo prima del bordo, finale 0", PRIMA_DEL_BORDO, None, 'giusto'),
    # Quattro scelte Q9 (Q9A-8, _scelta_prima_del_tempo): la Velocita' 0 dall'App letta 1,85 s dopo il tasto, nell'ultimo
    # secondo prima del tempo 2,0: per il Registro (Q9A-6) il tasto puo' essere gia' eseguito e nascosto, vale anche 1
    # (il codice del giro Q9a finisce a 1); prima 'sbagliato'
    ("un decimo prima del bordo, finale 1", PRIMA_DEL_BORDO, 1, 'giusto'),
])
def test_controllo(nome: str, g: dict, finale: int | None, esito: str) -> None:
    assert _esito(g, finale) == esito, nome
