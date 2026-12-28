"""Quattro scelte Q5a (Q5A-10): modello della Classe T (modello_c), il vero arrivo del tasto della finestra Telecomando
che vale come scelta dall'App (D1, RC_arrivo_tasto) vale anche per QC7.

Caso: ``T4|CO2|s3|a2|L3.7|press|0|24.0|card_u|0|25.3|press|6|27.4|card_u|1|32.7``: Velocità 0 dall'App letta a 26,0
(presa per l'arrivo del tasto 0, mandato a 25,3), Velocità 6 dall'App letta a 28,95, vero arrivo del tasto 0 a 29,0
(letto a 33,95, dopo il tasto 1 delle 32,7). D1: il vero arrivo ha le stesse letture di una Velocità 0 dall'App fatta in
quell'istante (gemello ``X|CO2|s3|a2|L3.7|press|0|24.0|press|6|27.4|press|0|29.0|card_u|1|32.7``, stesse letture e
stessi comandi, attesi 0 e 1): con il tasto 1 a meno di 5 s, senza letture in mezzo e letta dopo il tasto, l'ordine non
si vede (QC7 C) e anche la Velocità 0 dopo il tasto 1 vale. Prima il modello ammetteva solo 1 e il codice (0) era
sbagliato. Foglio Logiche A27 N.B. «SE UN TASTO DELLA FINESTRA TELECOMANDO E UNA VELOCITA' SCELTA DALL'APP AIR GUARD O
DAL TELECOMANDO DELLA VMC ARRIVANO A MENO DI 5 SECONDI L'UNO DALL'ALTRA, SENZA CHE HOME ASSISTANT LEGGA LA VELOCITA' FRA
I DUE, HOME ASSISTANT NON PUO' SAPERE QUALE E' STATO SCELTO PER ULTIMO: PUO' RESTARE L'UNO O L'ALTRA».
Le prove «rilievo» falliscono sul modello di 80543a3 e passano dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

import copy
import json

import pytest

from .test_q1_modello_persa_dopo_la_scelta import D, _caso

CASO = json.loads(r"""{"id": "T4|CO2|s3|a2|L3.7|press|0|24.0|card_u|0|25.3|press|6|27.4|card_u|1|32.7", "t0": 311.05, "snaps": {"final": [0, true]}, "log": [[24.0, "speed", 0, "user", 3], [25.3, "cmd", "0000000", "user", 0], [27.4, "speed", 6, "user", 0], [29.0, "speed", 0, "cmd_user", 6], [32.7, "cmd", "0000001", "user", 0], [36.4, "speed", 1, "cmd_user", 0], [38.95, "cmd", "0000000", "ha", 1], [42.65, "speed", 0, "cmd_ha", 1]], "seen": [[0.0, 3], [26.0, 0], [28.95, 6], [33.95, 0], [38.95, 1], [42.95, 0]], "events": [[24.0, "press", 0], [25.3, "press", 0], [27.4, "press", 6], [32.7, "press", 1]], "trig": [[18.0, "inquinanti_co2_voc_on"], [25.3, "Black-Out Scelta Vel. 0"], [26.0, "spia_velocita_3_inquinanti_co2_voc"], [26.0, "Black-Out Scelta Vel. 1"], [26.0, "Black-Out Scelta Lettura"], [28.95, "Black-Out Scelta Vel. 1"], [28.95, "Black-Out Scelta Lettura"], [32.7, "Black-Out Scelta Vel. 1"], [33.95, "Black-Out Scelta Vel. 1"], [33.95, "Black-Out Scelta Lettura"], [38.95, "Black-Out Scelta Vel. 1"], [38.95, "Black-Out Scelta Vel. 0"], [42.95, "Black-Out Scelta Vel. 1"], [42.95, "Black-Out Scelta Lettura"], [50.0, "inquinanti_co2_voc_off"]], "raw": [[26.0, "00000"], [28.95, "00006"], [33.95, "00000"], [38.95, "00001"], [42.95, "00000"]], "ip": []}""")
GEMELLO = json.loads(r"""{"id": "X|CO2|s3|a2|L3.7|press|0|24.0|press|6|27.4|press|0|29.0|card_u|1|32.7", "t0": 311.05, "snaps": {"final": [0, true]}, "log": [[24.0, "speed", 0, "user", 3], [27.4, "speed", 6, "user", 0], [29.0, "speed", 0, "user", 6], [32.7, "cmd", "0000001", "user", 0], [36.4, "speed", 1, "cmd_user", 0], [38.95, "cmd", "0000000", "ha", 1], [42.65, "speed", 0, "cmd_ha", 1]], "seen": [[0.0, 3], [26.0, 0], [28.95, 6], [33.95, 0], [38.95, 1], [42.95, 0]], "events": [[24.0, "press", 0], [27.4, "press", 6], [29.0, "press", 0], [32.7, "press", 1]], "trig": [[18.0, "inquinanti_co2_voc_on"], [26.0, "spia_velocita_3_inquinanti_co2_voc"], [26.0, "Black-Out Scelta Vel. 1"], [26.0, "Black-Out Scelta Lettura"], [28.95, "Black-Out Scelta Vel. 1"], [28.95, "Black-Out Scelta Lettura"], [32.7, "Black-Out Scelta Vel. 1"], [33.95, "Black-Out Scelta Vel. 1"], [33.95, "Black-Out Scelta Lettura"], [38.95, "Black-Out Scelta Vel. 1"], [38.95, "Black-Out Scelta Vel. 0"], [42.95, "Black-Out Scelta Vel. 1"], [42.95, "Black-Out Scelta Lettura"], [50.0, "inquinanti_co2_voc_off"]], "raw": [[26.0, "00000"], [28.95, "00006"], [33.95, "00000"], [38.95, "00001"], [42.95, "00000"]], "ip": []}""")


def _esito(g: dict, finale: int | None = None) -> str:
    g = copy.deepcopy(g)
    if finale is not None:
        g['snaps'] = {'final': [finale, True]}
    return D.valuta(_caso(g['id']), g)['esito']


def test_rilievo_arrivo_del_tasto_dopo_il_tasto_1() -> None:
    """Il finale del codice (0) è ammesso (80543a3: sbagliato, atteso solo 1)."""
    assert _esito(CASO) == 'giusto'


@pytest.mark.parametrize(("nome", "g", "finale", "esito"), [
    ("caso, finale 1", CASO, 1, 'giusto'),
    ("caso, finale 6", CASO, 6, 'sbagliato'),
    ("gemello, finale 0", GEMELLO, None, 'giusto'),
    ("gemello, finale 1", GEMELLO, 1, 'giusto'),
])
def test_controllo(nome: str, g: dict, finale: int | None, esito: str) -> None:
    assert _esito(g, finale) == esito, nome
