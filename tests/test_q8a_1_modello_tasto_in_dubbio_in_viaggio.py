"""Quattro scelte Q7 (Q8A-1, giro Q8a, regola del giro 12): modello della Classe T (modello_c.letture_press, funzione
_tasti_in_dubbio_in_viaggio; estensione scritta in SCELTE['QC13']['motivo']).

Un tasto della finestra Telecomando mandato con la VMC gia' alla sua velocita' (in dubbio) e mai letto resta in viaggio
per il Registro Comandi e Scelte anche con il tempo di risposta noto, che puo' essere troppo corto: la scelta dall'App
della sua velocita' letta dopo puo' essere presa per il suo arrivo. Le due letture uguali:
``X|CO2|s3|a2|L1.2|press|0|23.8|card_u|1|36.6|press|0|37.9|press|1|40.3`` (tasto 1 eseguito a 37,8 con la VMC gia' a 1,
Velocita' 1 dall'App letta a 43,95: prima atteso solo 1, il codice finisce a 0) e
``X|CO2|s3|a2|L3.7|press|0|23.8|press|1|33.5|card_u|1|36.6|press|0|37.9`` (Velocita' 1 dall'App letta a 33,95 per
l'arrivo del riavvio: tempo 2,0, vero 3,7; tasto 1 eseguito a 40,3 e letto a 43,95: atteso 0) hanno le stesse letture e
gli stessi comandi fino alla decisione: valgono le due. Con la rilettura certa almeno il tempo piu' 1 s dopo il tasto
(``X|CO2|s3|a2|L1.2|press|0|24.0|card_u|1|36.6|press|0|37.9|press|1|40.3``, regola S4-2, G12-S3) resta solo 1.

La prova «rilievo» fallisce sul modello di 8ab3937 e passa dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

import copy
import json

import pytest

from .test_q1_modello_persa_dopo_la_scelta import D, _caso

SONDA_L12 = json.loads(r"""{"id": "X|CO2|s3|a2|L1.2|press|0|23.8|card_u|1|36.6|press|0|37.9|press|1|40.3", "t0": 311.05, "snaps": {"final": [0, true]}, "log": [[23.8, "speed", 0, "user", 3], [31.95, "cmd", "0000001", "ha", 0], [33.15, "speed", 1, "cmd_ha", 0], [36.6, "cmd", "0000001", "user", 1], [37.8, "speed", 1, "cmd_user", 1], [37.9, "speed", 0, "user", 1], [40.3, "speed", 1, "user", 0], [43.95, "cmd", "0000000", "ha", 1], [45.15, "speed", 0, "cmd_ha", 1], [50.0, "cmd", "0000000", "ha", 0], [51.2, "speed", 0, "cmd_ha", 0]], "seen": [[0.0, 3], [23.95, 0], [33.95, 1], [37.95, 0], [43.95, 1], [45.95, 0]], "events": [[23.8, "press", 0], [36.6, "press", 1], [37.9, "press", 0], [40.3, "press", 1]], "trig": [[18.0, "inquinanti_co2_voc_on"], [23.95, "Black-Out Scelta Vel. 1"], [23.95, "Black-Out Scelta Lettura"], [31.95, "spia_velocita_0_inquinanti_co2_voc"], [31.95, "Black-Out Scelta Vel. 1"], [33.95, "Black-Out Scelta Vel. 1"], [36.6, "Black-Out Scelta Vel. 1"], [37.95, "Black-Out Scelta Vel. 1"], [37.95, "Black-Out Scelta Lettura"], [43.95, "Black-Out Scelta Vel. 1"], [43.95, "Black-Out Scelta Vel. 0"], [45.95, "Black-Out Scelta Vel. 1"], [45.95, "Black-Out Scelta Lettura"], [50.0, "inquinanti_co2_voc_off"], [50.0, "Black-Out Scelta Vel. 0"]], "raw": [[23.95, "00000"], [33.95, "00001"], [37.95, "00000"], [43.95, "00001"], [45.95, "00000"]], "ip": []}""")
COMPAGNO_L37 = json.loads(r"""{"id": "X|CO2|s3|a2|L3.7|press|0|23.8|press|1|33.5|card_u|1|36.6|press|0|37.9", "t0": 311.05, "snaps": {"final": [0, true]}, "log": [[23.8, "speed", 0, "user", 3], [31.95, "cmd", "0000001", "ha", 0], [33.5, "speed", 1, "user", 0], [35.65, "speed", 1, "cmd_ha", 1], [36.6, "cmd", "0000001", "user", 1], [37.9, "speed", 0, "user", 1], [40.3, "speed", 1, "cmd_user", 0], [43.95, "cmd", "0000000", "ha", 1], [47.65, "speed", 0, "cmd_ha", 1], [50.0, "cmd", "0000000", "ha", 0], [53.7, "speed", 0, "cmd_ha", 0]], "seen": [[0.0, 3], [23.95, 0], [33.95, 1], [37.95, 0], [43.95, 1], [47.95, 0]], "events": [[23.8, "press", 0], [33.5, "press", 1], [36.6, "press", 1], [37.9, "press", 0]], "trig": [[18.0, "inquinanti_co2_voc_on"], [23.95, "Black-Out Scelta Vel. 1"], [23.95, "Black-Out Scelta Lettura"], [31.95, "spia_velocita_0_inquinanti_co2_voc"], [31.95, "Black-Out Scelta Vel. 1"], [33.95, "Black-Out Scelta Vel. 1"], [36.6, "Black-Out Scelta Vel. 1"], [37.95, "Black-Out Scelta Vel. 1"], [37.95, "Black-Out Scelta Lettura"], [43.95, "Black-Out Scelta Vel. 1"], [43.95, "Black-Out Scelta Vel. 0"], [47.95, "Black-Out Scelta Vel. 1"], [47.95, "Black-Out Scelta Lettura"], [50.0, "inquinanti_co2_voc_off"], [50.0, "Black-Out Scelta Vel. 0"]], "raw": [[23.95, "00000"], [33.95, "00001"], [37.95, "00000"], [43.95, "00001"], [47.95, "00000"]], "ip": []}""")
CON_RILETTURA = json.loads(r"""{"id": "X|CO2|s3|a2|L1.2|press|0|24.0|card_u|1|36.6|press|0|37.9|press|1|40.3", "t0": 311.05, "snaps": {"final": [1, true]}, "log": [[24.0, "speed", 0, "user", 3], [34.0, "cmd", "0000001", "ha", 0], [35.2, "speed", 1, "cmd_ha", 0], [36.6, "cmd", "0000001", "user", 1], [37.8, "speed", 1, "cmd_user", 1], [37.9, "speed", 0, "user", 1], [40.3, "speed", 1, "user", 0], [49.0, "cmd", "0000001", "ha", 1], [50.0, "cmd", "0000001", "ha", 1], [50.2, "speed", 1, "cmd_ha", 1], [51.2, "speed", 1, "cmd_ha", 1]], "seen": [[0.0, 3], [26.0, 0], [36.0, 1], [38.0, 0], [41.0, 1]], "events": [[24.0, "press", 0], [36.6, "press", 1], [37.9, "press", 0], [40.3, "press", 1]], "trig": [[18.0, "inquinanti_co2_voc_on"], [26.0, "spia_velocita_3_inquinanti_co2_voc"], [26.0, "Black-Out Scelta Vel. 1"], [26.0, "Black-Out Scelta Lettura"], [34.0, "spia_velocita_0_inquinanti_co2_voc"], [34.0, "Black-Out Scelta Vel. 1"], [36.0, "Black-Out Scelta Vel. 1"], [36.6, "Black-Out Scelta Vel. 1"], [38.0, "Black-Out Scelta Vel. 1"], [38.0, "Black-Out Scelta Lettura"], [41.0, "Black-Out Scelta Vel. 1"], [49.0, "spia_velocita_1_inquinanti_co2_voc"], [49.0, "Black-Out Scelta Vel. 1"], [50.0, "inquinanti_co2_voc_off"], [50.0, "Black-Out Scelta Vel. 1"]], "raw": [[26.0, "00000"], [36.0, "00001"], [38.0, "00000"], [41.0, "00001"]], "ip": []}""")


def _esito(g: dict, finale: int | None = None) -> str:
    g = copy.deepcopy(g)
    if finale is not None:
        g['snaps'] = {'final': [finale, True]}
    return D.valuta(_caso(g['id']), g)['esito']


def test_rilievo_velocita_presa_per_l_arrivo_del_tasto() -> None:
    """Il finale 0 del codice (Velocita' 1 dall'App presa per l'arrivo del tasto 1, rimandata la Velocita' 0) e'
    ammesso (8ab3937: sbagliato, atteso solo 1)."""
    assert _esito(SONDA_L12) == 'giusto'


@pytest.mark.parametrize(("nome", "g", "finale", "esito"), [
    ("sonda L1.2, finale 1 (Velocita' 1 dall'App, l'ultima scelta)", SONDA_L12, 1, 'giusto'),
    ("sonda L1.2, finale 3 (mai scelta)", SONDA_L12, 3, 'sbagliato'),
    ("compagno L3.7, finale 0", COMPAGNO_L37, None, 'giusto'),
    # Quattro scelte Q9 (Q9A-8, _scelta_prima_del_tempo, regola del giro 12 con la sonda L1.2): la Velocita' 0 dall'App
    # letta a 37,95, 1,35 s dopo il tasto (nell'ultimo secondo prima del tempo 2,0), per il Registro (Q9A-6) puo' aver
    # nascosto il tasto gia' eseguito e la lettura dell'1 delle 43,95 e' una scelta: vale anche 1 (il codice del giro
    # Q9a finisce a 1); prima 'sbagliato'
    ("compagno L3.7, finale 1", COMPAGNO_L37, 1, 'giusto'),
    ("con la rilettura certa, finale 1", CON_RILETTURA, None, 'giusto'),
    ("con la rilettura certa, finale 0", CON_RILETTURA, 0, 'sbagliato'),
])
def test_controllo(nome: str, g: dict, finale: int | None, esito: str) -> None:
    assert _esito(g, finale) == esito, nome
