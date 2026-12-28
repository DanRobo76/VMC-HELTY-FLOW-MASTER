"""Quattro scelte Q6a (D1 e D2 del giro Q5a, decise dal coordinatore): modello della Classe T (modello_c).

D1 (famiglia F2, proposta C, estensione di QC13 B): un tasto della finestra Telecomando della stessa velocità eseguito e
mai letto è ancora in viaggio per Home Assistant anche con il tempo della VMC noto, e la scelta dall'App letta dopo può
essere presa per il suo arrivo (modello_c._tasti_non_letti). Le due letture uguali della regola del giro 12:
``T4|CO2|s0|a2|L3.7|card_u|1|24.0|press|6|24.6|press|3|27.7|press|1|28.3`` (prima atteso solo 1, il codice finisce a 6) e ``X|CO2|s0|a2|L3.7|card_u|1|23.9|press|6|24.5`` (atteso 6). Lo stesso vale per il Rimando della
Velocità 6 ``T4|CO2|s0|a2|L3.7|press|0|24.0|card_u|0|31.4|press|6|32.5|press|0|35.9`` (tasto 0 delle 31,4 eseguito a 35,1 e mai letto, Velocità 0 dall'App letta a 36,0: finale 6).

D2 (famiglia F12, proposta A, come la D3 del giro Q2): il riavvio può contare anche dalla rilettura (modello_c.
rilettura_zero), es. ``T4|CO2|s0|a2|L0.5|card_u|1|24.0|card_u|0|24.6|card_u|3|25.7|press|0|26.3``.

Le prove «rilievo» falliscono sul modello di fa35a8f e passano dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

import copy
import json

import pytest

from .test_q1_modello_persa_dopo_la_scelta import D, _caso

F2 = json.loads(r"""{"id": "T4|CO2|s0|a2|L3.7|card_u|1|24.0|press|6|24.6|press|3|27.7|press|1|28.3", "t0": 311.05, "snaps": {"final": [6, true]}, "log": [[18.0, "cmd", "0000001", "ha", 0], [21.7, "speed", 1, "cmd_ha", 0], [24.0, "cmd", "0000001", "user", 1], [24.6, "speed", 6, "user", 1], [27.7, "speed", 1, "cmd_user", 6], [27.7, "speed", 3, "user", 1], [28.3, "speed", 1, "user", 3], [29.0, "cmd", "0000006", "ha", 1], [32.7, "speed", 6, "cmd_ha", 1], [50.0, "cmd", "0000006", "ha", 6], [53.7, "speed", 6, "cmd_ha", 6]], "seen": [[0.0, 0], [22.0, 1], [25.0, 6], [28.95, 1], [33.0, 6]], "events": [[24.0, "press", 1], [24.6, "press", 6], [27.7, "press", 3], [28.3, "press", 1]], "trig": [[18.0, "inquinanti_co2_voc_on"], [18.0, "Black-Out Scelta Vel. 1"], [22.0, "Black-Out Scelta Vel. 1"], [24.0, "Black-Out Scelta Vel. 1"], [25.0, "Black-Out Scelta Vel. 1"], [25.0, "Black-Out Scelta Lettura"], [28.95, "Black-Out Scelta Vel. 1"], [29.0, "Black-Out Scelta Notturna"], [33.0, "Black-Out Scelta Vel. 1"], [33.0, "Black-Out Scelta Lettura"], [41.0, "spia_velocita_notturna_inquinanti_co2_voc"], [50.0, "inquinanti_co2_voc_off"], [50.0, "Black-Out Scelta Notturna"]], "raw": [[22.0, "00001"], [25.0, "00006"], [28.95, "00001"], [33.0, "00006"]], "ip": []}""")
GEMELLO = json.loads(r"""{"id": "X|CO2|s0|a2|L3.7|card_u|1|23.9|press|6|24.5", "t0": 311.05, "snaps": {"final": [6, true]}, "log": [[18.0, "cmd", "0000001", "ha", 0], [21.7, "speed", 1, "cmd_ha", 0], [23.9, "cmd", "0000001", "user", 1], [24.5, "speed", 6, "user", 1], [27.6, "speed", 1, "cmd_user", 6], [29.0, "cmd", "0000006", "ha", 1], [32.7, "speed", 6, "cmd_ha", 1], [50.0, "cmd", "0000006", "ha", 6], [53.7, "speed", 6, "cmd_ha", 6]], "seen": [[0.0, 0], [22.0, 1], [25.0, 6], [28.95, 1], [33.0, 6]], "events": [[23.9, "press", 1], [24.5, "press", 6]], "trig": [[18.0, "inquinanti_co2_voc_on"], [18.0, "Black-Out Scelta Vel. 1"], [22.0, "Black-Out Scelta Vel. 1"], [23.9, "Black-Out Scelta Vel. 1"], [25.0, "Black-Out Scelta Vel. 1"], [25.0, "Black-Out Scelta Lettura"], [28.95, "Black-Out Scelta Vel. 1"], [29.0, "Black-Out Scelta Notturna"], [33.0, "Black-Out Scelta Vel. 1"], [33.0, "Black-Out Scelta Lettura"], [41.0, "spia_velocita_notturna_inquinanti_co2_voc"], [50.0, "inquinanti_co2_voc_off"], [50.0, "Black-Out Scelta Notturna"]], "raw": [[22.0, "00001"], [25.0, "00006"], [28.95, "00001"], [33.0, "00006"]], "ip": []}""")
RIMANDO_6 = json.loads(r"""{"id": "T4|CO2|s0|a2|L3.7|press|0|24.0|card_u|0|31.4|press|6|32.5|press|0|35.9", "t0": 311.05, "snaps": {"final": [6, true]}, "log": [[18.0, "cmd", "0000001", "ha", 0], [21.7, "speed", 1, "cmd_ha", 0], [24.0, "speed", 0, "user", 1], [31.4, "cmd", "0000000", "user", 0], [32.0, "cmd", "0000001", "ha", 0], [32.5, "speed", 6, "user", 0], [35.1, "speed", 0, "cmd_user", 6], [35.7, "speed", 1, "cmd_ha", 0], [35.9, "speed", 0, "user", 1], [40.0, "cmd", "0000006", "ha", 0], [43.7, "speed", 6, "cmd_ha", 0]], "seen": [[0.0, 0], [22.0, 1], [24.0, 0], [33.0, 6], [36.0, 0], [43.95, 6]], "events": [[24.0, "press", 0], [31.4, "press", 0], [32.5, "press", 6], [35.9, "press", 0]], "trig": [[18.0, "inquinanti_co2_voc_on"], [18.0, "Black-Out Scelta Vel. 1"], [22.0, "Black-Out Scelta Vel. 1"], [24.0, "Black-Out Scelta Vel. 1"], [24.0, "Black-Out Scelta Lettura"], [31.4, "Black-Out Scelta Vel. 0"], [32.0, "spia_velocita_0_inquinanti_co2_voc"], [32.0, "Black-Out Scelta Vel. 1"], [33.0, "Black-Out Scelta Vel. 1"], [33.0, "Black-Out Scelta Lettura"], [36.0, "Black-Out Scelta Vel. 1"], [36.0, "Black-Out Scelta Lettura"], [40.0, "Black-Out Scelta Notturna"], [43.95, "Black-Out Scelta Vel. 1"], [43.95, "Black-Out Scelta Lettura"], [50.0, "inquinanti_co2_voc_off"]], "raw": [[22.0, "00001"], [24.0, "00000"], [33.0, "00006"], [36.0, "00000"], [43.95, "00006"]], "ip": []}""")
F12 = json.loads(r"""{"id": "T4|CO2|s0|a2|L0.5|card_u|1|24.0|card_u|0|24.6|card_u|3|25.7|press|0|26.3", "t0": 311.05, "snaps": {"final": [0, true]}, "log": [[18.0, "cmd", "0000001", "ha", 0], [18.5, "speed", 1, "cmd_ha", 0], [24.0, "cmd", "0000001", "user", 1], [24.5, "speed", 1, "cmd_user", 1], [24.6, "cmd", "0000000", "user", 1], [25.1, "speed", 0, "cmd_user", 1], [25.7, "cmd", "0000003", "user", 0], [26.2, "speed", 3, "cmd_user", 0], [26.3, "speed", 0, "user", 3], [50.0, "cmd", "0000000", "ha", 0], [50.5, "speed", 0, "cmd_ha", 0]], "seen": [[0.0, 0], [18.95, 1], [26.7, 0]], "events": [[24.0, "press", 1], [24.6, "press", 0], [25.7, "press", 3], [26.3, "press", 0]], "trig": [[18.0, "inquinanti_co2_voc_on"], [18.0, "Black-Out Scelta Vel. 1"], [18.95, "Black-Out Scelta Vel. 1"], [24.0, "Black-Out Scelta Vel. 1"], [24.6, "Black-Out Scelta Vel. 0"], [25.7, "Black-Out Scelta Vel. 3"], [26.7, "Black-Out Scelta Vel. 1"], [26.7, "Black-Out Scelta Lettura"], [34.7, "spia_velocita_0_inquinanti_co2_voc"], [50.0, "inquinanti_co2_voc_off"], [50.0, "Black-Out Scelta Vel. 0"]], "raw": [[18.95, "00001"], [26.7, "00000"]], "ip": []}""")


def _esito(g: dict, finale: int | None = None) -> str:
    g = copy.deepcopy(g)
    if finale is not None:
        g['snaps'] = {'final': [finale, True]}
    return D.valuta(_caso(g['id']), g)['esito']


@pytest.mark.parametrize(("nome", "g"), [("D1, F2: finale 6", F2), ("D1, Rimando della Velocità 6: finale 6", RIMANDO_6),
                                         ("D2, F12: riavvio dalla rilettura", F12)])
def test_rilievo(nome: str, g: dict) -> None:
    """Il finale del codice è ammesso (fa35a8f: sbagliato)."""
    assert _esito(g) == 'giusto', nome


@pytest.mark.parametrize(("nome", "g", "finale", "esito"), [
    ("F2, finale 1", F2, 1, 'giusto'),
    ("F2, finale 2 (mai scelta)", F2, 2, 'sbagliato'),
    ("gemello, finale 6", GEMELLO, None, 'giusto'),
    ("Rimando della Velocità 6, finale 0", RIMANDO_6, 0, 'giusto'),
    ("Rimando della Velocità 6, finale 3", RIMANDO_6, 3, 'sbagliato'),
])
def test_controllo(nome: str, g: dict, finale: int | None, esito: str) -> None:
    assert _esito(g, finale) == esito, nome
