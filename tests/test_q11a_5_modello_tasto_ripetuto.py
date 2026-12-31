"""Quattro scelte Q11 (Q11A-5, giro Q11a, regola del giro 12): modello della Classe T (modello_c.arrivi_tasto_latenza,
funzione nuova _latenza_tasto_ripetuto; estensione scritta in SCELTE['QC13']['motivo']).

Il tempo di risposta della VMC misurato sull'arrivo di un tasto della finestra Telecomando seguito da un tasto ripetuto
della sua velocita' (l'ultima scelta) e' noto per il Registro Comandi e Scelte senza la «t» (variabile «tasto_scelto»: il
tasto letto non e' l'ultima scelta). Con la scelta dall'App di un'altra velocita' letta nell'ultimo secondo prima di quel
tempo dall'invio del tasto ripetuto il Registro (parte A della regola Q9U-1) prende il suo vero arrivo, letto dopo, per
una scelta nuova, come la regola Q9A-8 del modello (_scelta_prima_del_tempo) con il tempo noto. Le due letture uguali
(letture 28.0:1 28.95:2 30.0:1 e comandi 23.0:1 24.9:1 tasti, 28.0:0 fino a dopo la decisione):
``X|PDR|s0|a2|L5.0|card_u|1|23.0|card_u|1|24.9|press|2|28.3`` (tasto 1 eseguito a 29,9 dopo la Velocita' 2 dall'App
letta a 28,95: prima atteso solo 2, il codice finisce a 1) e
``X|PDR|s0|a2|L4.0|card_u|1|23.0|card_u|1|24.9|press|2|28.9|press|1|29.5`` (tasto 1 eseguito a 28,9 e nascosto dalla
Velocita' 2 dall'App, Velocita' 1 dall'App vera: atteso 1): valgono le due. Il modello esegue il tasto ripetuto al cambio
dopo la lettura della scelta (il primo cambio dopo l'invio, 28,0, e' l'arrivo del tasto di prima). Con il tasto ripetuto
mandato prima (``X|PDR|s0|a2|L5.0|card_u|1|23.0|card_u|1|26.0|press|2|28.3``: Velocita' 2 letta 3 s dopo l'invio) la
VMC non puo' averlo nascosto e resta solo 2 (il Registro lo da').

La prova «rilievo» fallisce sul modello di 7b22f81 e passa dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

import copy
import json

import pytest

from .test_q1_modello_persa_dopo_la_scelta import D, _caso

ORIGINALE = json.loads(r"""{"id": "X|PDR|s0|a2|L5.0|card_u|1|23.0|card_u|1|24.9|press|2|28.3", "t0": 311.05, "snaps": {"final": [1, true]}, "log": [[23.0, "cmd", "0000001", "user", 0], [24.9, "cmd", "0000001", "user", 0], [28.0, "speed", 1, "cmd_user", 0], [28.0, "cmd", "0000000", "ha", 1], [28.3, "speed", 2, "user", 1], [29.9, "speed", 1, "cmd_user", 2], [32.05, "cmd", "0000000", "ha", 1], [33.0, "speed", 0, "cmd_ha", 1], [37.05, "speed", 0, "cmd_ha", 0], [74.0, "cmd", "0000001", "ha", 0], [78.05, "cmd", "0000001", "ha", 0], [79.0, "speed", 1, "cmd_ha", 0], [83.05, "speed", 1, "cmd_ha", 1]], "seen": [[0.0, 0], [28.0, 1], [28.95, 2], [30.0, 1], [33.0, 0], [79.0, 1]], "events": [[23.0, "press", 1], [24.9, "press", 1], [28.3, "press", 2]], "trig": [[23.0, "Black-Out Scelta Vel. 1"], [24.9, "Black-Out Scelta Vel. 1"], [26.0, "PdR Avvio -> Imposta Velocità 0"], [28.0, "Black-Out Scelta Vel. 1"], [28.0, "Black-Out Scelta Vel. 0"], [28.95, "Black-Out Scelta Vel. 1"], [28.95, "Black-Out Scelta Lettura"], [30.0, "Black-Out Scelta Vel. 1"], [32.05, "Black-Out Scelta Vel. 0"], [33.0, "Black-Out Scelta Vel. 1"], [33.0, "Black-Out Scelta Lettura"], [74.0, "Rip. Vel. 1 No PdR"], [74.0, "Black-Out Scelta Vel. 1"], [78.05, "Black-Out Scelta Vel. 1"], [79.0, "Black-Out Scelta Vel. 1"]], "raw": [[28.0, "00001"], [28.95, "00002"], [30.0, "00001"], [33.0, "00000"], [79.0, "00001"]], "ip": []}""")  # noqa: E501
STESSO_DECIMO = json.loads(r"""{"id": "X|PDR|s0|a2|L5.0|card_u|1|23.0|card_u|1|24.9|press|2|28.3|press|1|29.9", "t0": 311.05, "snaps": {"final": [1, true]}, "log": [[23.0, "cmd", "0000001", "user", 0], [24.9, "cmd", "0000001", "user", 0], [28.0, "speed", 1, "cmd_user", 0], [28.0, "cmd", "0000000", "ha", 1], [28.3, "speed", 2, "user", 1], [29.9, "speed", 1, "cmd_user", 2], [29.9, "speed", 1, "user", 1], [32.05, "cmd", "0000000", "ha", 1], [33.0, "speed", 0, "cmd_ha", 1], [37.05, "speed", 0, "cmd_ha", 0], [74.0, "cmd", "0000001", "ha", 0], [78.05, "cmd", "0000001", "ha", 0], [79.0, "speed", 1, "cmd_ha", 0], [83.05, "speed", 1, "cmd_ha", 1]], "seen": [[0.0, 0], [28.0, 1], [28.95, 2], [30.0, 1], [33.0, 0], [79.0, 1]], "events": [[23.0, "press", 1], [24.9, "press", 1], [28.3, "press", 2], [29.9, "press", 1]], "trig": [[23.0, "Black-Out Scelta Vel. 1"], [24.9, "Black-Out Scelta Vel. 1"], [26.0, "PdR Avvio -> Imposta Velocità 0"], [28.0, "Black-Out Scelta Vel. 1"], [28.0, "Black-Out Scelta Vel. 0"], [28.95, "Black-Out Scelta Vel. 1"], [28.95, "Black-Out Scelta Lettura"], [30.0, "Black-Out Scelta Vel. 1"], [32.05, "Black-Out Scelta Vel. 0"], [33.0, "Black-Out Scelta Vel. 1"], [33.0, "Black-Out Scelta Lettura"], [74.0, "Rip. Vel. 1 No PdR"], [74.0, "Black-Out Scelta Vel. 1"], [78.05, "Black-Out Scelta Vel. 1"], [79.0, "Black-Out Scelta Vel. 1"]], "raw": [[28.0, "00001"], [28.95, "00002"], [30.0, "00001"], [33.0, "00000"], [79.0, "00001"]], "ip": []}""")  # noqa: E501
GEMELLO = json.loads(r"""{"id": "X|PDR|s0|a2|L4.0|card_u|1|23.0|card_u|1|24.9|press|2|28.9|press|1|29.5", "t0": 311.05, "snaps": {"final": [1, true]}, "log": [[23.0, "cmd", "0000001", "user", 0], [24.9, "cmd", "0000001", "user", 0], [27.0, "speed", 1, "cmd_user", 0], [28.0, "cmd", "0000000", "ha", 1], [28.9, "speed", 1, "cmd_user", 1], [28.9, "speed", 2, "user", 1], [29.5, "speed", 1, "user", 2], [32.0, "speed", 0, "cmd_ha", 1], [74.0, "cmd", "0000001", "ha", 0], [78.0, "speed", 1, "cmd_ha", 0]], "seen": [[0.0, 0], [28.0, 1], [28.95, 2], [30.0, 1], [32.0, 0], [78.0, 1]], "events": [[23.0, "press", 1], [24.9, "press", 1], [28.9, "press", 2], [29.5, "press", 1]], "trig": [[23.0, "Black-Out Scelta Vel. 1"], [24.9, "Black-Out Scelta Vel. 1"], [26.0, "PdR Avvio -> Imposta Velocità 0"], [28.0, "Black-Out Scelta Vel. 1"], [28.0, "Black-Out Scelta Vel. 0"], [28.95, "Black-Out Scelta Vel. 1"], [28.95, "Black-Out Scelta Lettura"], [30.0, "Black-Out Scelta Vel. 1"], [32.0, "Black-Out Scelta Vel. 1"], [32.0, "Black-Out Scelta Lettura"], [74.0, "Rip. Vel. 1 No PdR"], [74.0, "Black-Out Scelta Vel. 1"], [78.0, "Black-Out Scelta Vel. 1"]], "raw": [[28.0, "00001"], [28.95, "00002"], [30.0, "00001"], [32.0, "00000"], [78.0, "00001"]], "ip": []}""")  # noqa: E501
APP_VERA = json.loads(r"""{"id": "X|PDR|s0|a2|L5.0|card_u|1|23.0|card_u|1|24.9|press|2|28.3|press|1|29.5", "t0": 311.05, "snaps": {"final": [1, true]}, "log": [[23.0, "cmd", "0000001", "user", 0], [24.9, "cmd", "0000001", "user", 0], [28.0, "speed", 1, "cmd_user", 0], [28.0, "cmd", "0000000", "ha", 1], [28.3, "speed", 2, "user", 1], [29.5, "speed", 1, "user", 2], [29.9, "speed", 1, "cmd_user", 1], [32.05, "cmd", "0000000", "ha", 1], [33.0, "speed", 0, "cmd_ha", 1], [37.05, "speed", 0, "cmd_ha", 0], [74.0, "cmd", "0000001", "ha", 0], [78.05, "cmd", "0000001", "ha", 0], [79.0, "speed", 1, "cmd_ha", 0], [83.05, "speed", 1, "cmd_ha", 1]], "seen": [[0.0, 0], [28.0, 1], [28.95, 2], [30.0, 1], [33.0, 0], [79.0, 1]], "events": [[23.0, "press", 1], [24.9, "press", 1], [28.3, "press", 2], [29.5, "press", 1]], "trig": [[23.0, "Black-Out Scelta Vel. 1"], [24.9, "Black-Out Scelta Vel. 1"], [26.0, "PdR Avvio -> Imposta Velocità 0"], [28.0, "Black-Out Scelta Vel. 1"], [28.0, "Black-Out Scelta Vel. 0"], [28.95, "Black-Out Scelta Vel. 1"], [28.95, "Black-Out Scelta Lettura"], [30.0, "Black-Out Scelta Vel. 1"], [32.05, "Black-Out Scelta Vel. 0"], [33.0, "Black-Out Scelta Vel. 1"], [33.0, "Black-Out Scelta Lettura"], [74.0, "Rip. Vel. 1 No PdR"], [74.0, "Black-Out Scelta Vel. 1"], [78.05, "Black-Out Scelta Vel. 1"], [79.0, "Black-Out Scelta Vel. 1"]], "raw": [[28.0, "00001"], [28.95, "00002"], [30.0, "00001"], [33.0, "00000"], [79.0, "00001"]], "ip": []}""")  # noqa: E501
RIPETUTO_PRESTO = json.loads(r"""{"id": "X|PDR|s0|a2|L5.0|card_u|1|23.0|card_u|1|26.0|press|2|28.3", "t0": 311.05, "snaps": {"final": [2, true]}, "log": [[23.0, "cmd", "0000001", "user", 0], [26.0, "cmd", "0000001", "user", 0], [28.0, "speed", 1, "cmd_user", 0], [28.0, "cmd", "0000000", "ha", 1], [28.3, "speed", 2, "user", 1], [31.0, "speed", 1, "cmd_user", 2], [33.0, "speed", 0, "cmd_ha", 1], [51.95, "cmd", "0000000", "ha", 0], [56.95, "speed", 0, "cmd_ha", 0], [74.0, "cmd", "0000002", "ha", 0], [78.05, "cmd", "0000002", "ha", 0], [79.0, "speed", 2, "cmd_ha", 0], [83.05, "speed", 2, "cmd_ha", 2]], "seen": [[0.0, 0], [28.0, 1], [28.95, 2], [31.0, 1], [33.0, 0], [79.0, 2]], "events": [[23.0, "press", 1], [26.0, "press", 1], [28.3, "press", 2]], "trig": [[23.0, "Black-Out Scelta Vel. 1"], [26.0, "PdR Avvio -> Imposta Velocità 0"], [26.0, "Black-Out Scelta Vel. 1"], [28.0, "Black-Out Scelta Vel. 1"], [28.0, "Black-Out Scelta Vel. 0"], [28.95, "Black-Out Scelta Vel. 1"], [28.95, "Black-Out Scelta Lettura"], [31.0, "Black-Out Scelta Vel. 1"], [33.0, "Black-Out Scelta Vel. 1"], [33.0, "Black-Out Scelta Lettura"], [51.95, "PdR Vel. 2-> Imposta Velocità 0"], [51.95, "Black-Out Scelta Vel. 0"], [74.0, "Rip. Vel. 2 No PdR"], [74.0, "Black-Out Scelta Vel. 2"], [78.05, "Black-Out Scelta Vel. 2"], [79.0, "Black-Out Scelta Vel. 1"], [79.0, "Black-Out Scelta Lettura"]], "raw": [[28.0, "00001"], [28.95, "00002"], [31.0, "00001"], [33.0, "00000"], [79.0, "00002"]], "ip": []}""")  # noqa: E501


def _esito(g: dict, finale: int | None = None) -> str:
    g = copy.deepcopy(g)
    if finale is not None:
        g['snaps'] = {'final': [finale, True]}
    return D.valuta(_caso(g['id']), g)['esito']


@pytest.mark.parametrize(("nome", "g"), [
    ("tasto ripetuto arrivato dopo la Velocita' 2 dall'App", ORIGINALE),
    ("con la Velocita' 1 dall'App nello stesso decimo dell'arrivo", STESSO_DECIMO),
])
def test_rilievo_arrivo_del_tasto_ripetuto(nome: str, g: dict) -> None:
    """Il finale 1 del codice (arrivo del tasto ripetuto preso per una scelta nuova) e' ammesso (7b22f81: sbagliato,
    atteso solo 2)."""
    assert _esito(g) == 'giusto', nome


@pytest.mark.parametrize(("nome", "g", "finale", "esito"), [
    ("tasto ripetuto, finale 2 (la Velocita' 2 dall'App rimandata)", ORIGINALE, 2, 'giusto'),
    ("tasto ripetuto, finale 0 (mai scelta)", ORIGINALE, 0, 'sbagliato'),
    ("gemello col tempo vero piu' corto, finale 1", GEMELLO, None, 'giusto'),
    ("gemello col tempo vero piu' corto, finale 2", GEMELLO, 2, 'sbagliato'),
    ("Velocita' 1 dall'App vera prima dell'arrivo, finale 1", APP_VERA, None, 'giusto'),
    ("Velocita' 1 dall'App vera prima dell'arrivo, finale 2", APP_VERA, 2, 'giusto'),
    ("tasto ripetuto mandato prima, finale 2", RIPETUTO_PRESTO, None, 'giusto'),
    ("tasto ripetuto mandato prima, finale 1", RIPETUTO_PRESTO, 1, 'sbagliato'),
])
def test_controllo(nome: str, g: dict, finale: int | None, esito: str) -> None:
    assert _esito(g, finale) == esito, nome
