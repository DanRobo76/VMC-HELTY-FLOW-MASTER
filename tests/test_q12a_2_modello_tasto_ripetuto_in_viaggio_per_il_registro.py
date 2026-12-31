"""Quattro scelte Q12 (Q12A-2, giro Q12a, regola del giro 12): modello della Classe T (modello_c.letture_press e
_tasto_ripetuto_in_viaggio; estensione scritta in SCELTE['QC13']['motivo']).

Con il tempo di risposta misurato sull'arrivo di un tasto della finestra Telecomando seguito da un tasto ripetuto della
sua velocita' (il Registro lo conosce senza la «t», modello_c._latenza_tasto_ripetuto) e senza le letture ogni secondo
prima della lettura che lo misura, il tempo vero puo' essere piu' corto di piu' di 1 secondo: la VMC puo' aver gia'
eseguito il tasto ripetuto senza cambiare nulla, mentre per il Registro e' ancora in viaggio, e una scelta dall'App
della sua velocita' letta piu' di quel tempo meno 1 secondo dopo il suo invio puo' essere presa per il suo arrivo (si
perde; Foglio 25-12 A27 N.B. «... O DI UN TASTO DELLA FINESTRA TELECOMANDO ANCORA IN VIAGGIO», QC13 B). Le due letture
uguali (stesse letture 28.0:1 28.95:2 30.0:1, comandi 23.0:1 25.1:1 tasti e 28.0:0, trigger fino a dopo la decisione):
``X|PDR|s0|a2|L3.5|card_u|1|23.0|card_u|1|25.1|press|2|28.9|press|1|29.5`` (prima atteso solo 1, il codice finisce a 2)
e ``X|PDR|s0|a2|L4.8|card_u|1|23.0|card_u|1|25.1|press|2|28.7`` (atteso 2): valgono le due. Non con la scelta di
un'altra velocita' letta proprio al tempo noto meno 1 secondo dopo il tasto ripetuto (parte A della regola Q9U-1 con
Q12A-1 del Registro: la lettura e' una scelta, ``X|PDR|s0|a2|L4.0|card_u|1|23.0|card_u|1|24.9|press|2|28.9|press|1|29.5``
resta atteso 1), ne' con le letture ogni secondo prima della lettura che misura il tempo
(``X|CONG|s3|a2|L3.5|card_u|1|7.0|card_u|1|9.1|press|2|12.9|press|1|13.5`` resta atteso 1).

La prova «rilievo» fallisce sul modello di bc1925f e passa dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

import copy
import json

import pytest

from .test_q1_modello_persa_dopo_la_scelta import D, _caso

RIPETUTO = json.loads(r"""{"id": "X|PDR|s0|a2|L3.5|card_u|1|23.0|card_u|1|25.1|press|2|28.9|press|1|29.5", "t0": 311.05, "snaps": {"final": [2, true]}, "log": [[23.0, "cmd", "0000001", "user", 0], [25.1, "cmd", "0000001", "user", 0], [26.5, "speed", 1, "cmd_user", 0], [28.0, "cmd", "0000000", "ha", 1], [28.6, "speed", 1, "cmd_user", 1], [28.9, "speed", 2, "user", 1], [29.5, "speed", 1, "user", 2], [31.5, "speed", 0, "cmd_ha", 1], [51.95, "cmd", "0000000", "ha", 0], [55.45, "speed", 0, "cmd_ha", 0], [74.0, "cmd", "0000002", "ha", 0], [77.5, "speed", 2, "cmd_ha", 0]], "seen": [[0.0, 0], [28.0, 1], [28.95, 2], [30.0, 1], [32.0, 0], [78.0, 2]], "raw": [[28.0, "00001"], [28.95, "00002"], [30.0, "00001"], [32.0, "00000"], [78.0, "00002"]]}""")
GEMELLO = json.loads(r"""{"id": "X|PDR|s0|a2|L4.8|card_u|1|23.0|card_u|1|25.1|press|2|28.7", "t0": 311.05, "snaps": {"final": [2, true]}, "log": [[23.0, "cmd", "0000001", "user", 0], [25.1, "cmd", "0000001", "user", 0], [27.8, "speed", 1, "cmd_user", 0], [28.0, "cmd", "0000000", "ha", 1], [28.7, "speed", 2, "user", 1], [29.9, "speed", 1, "cmd_user", 2], [32.8, "speed", 0, "cmd_ha", 1], [51.95, "cmd", "0000000", "ha", 0], [56.75, "speed", 0, "cmd_ha", 0], [74.0, "cmd", "0000002", "ha", 0], [78.05, "cmd", "0000002", "ha", 0], [78.8, "speed", 2, "cmd_ha", 0], [82.85, "speed", 2, "cmd_ha", 2]], "seen": [[0.0, 0], [28.0, 1], [28.95, 2], [30.0, 1], [33.0, 0], [78.95, 2]], "raw": [[28.0, "00001"], [28.95, "00002"], [30.0, "00001"], [33.0, "00000"], [78.95, "00002"]]}""")
BORDO = json.loads(r"""{"id": "X|PDR|s0|a2|L4.0|card_u|1|23.0|card_u|1|24.9|press|2|28.9|press|1|29.5", "t0": 311.05, "snaps": {"final": [2, true]}, "log": [[23.0, "cmd", "0000001", "user", 0], [24.9, "cmd", "0000001", "user", 0], [27.0, "speed", 1, "cmd_user", 0], [28.0, "cmd", "0000000", "ha", 1], [28.9, "speed", 1, "cmd_user", 1], [28.9, "speed", 2, "user", 1], [29.5, "speed", 1, "user", 2], [32.0, "speed", 0, "cmd_ha", 1], [51.95, "cmd", "0000000", "ha", 0], [55.95, "speed", 0, "cmd_ha", 0], [74.0, "cmd", "0000002", "ha", 0], [78.0, "speed", 2, "cmd_ha", 0]], "seen": [[0.0, 0], [28.0, 1], [28.95, 2], [30.0, 1], [32.0, 0], [78.0, 2]], "raw": [[28.0, "00001"], [28.95, "00002"], [30.0, "00001"], [32.0, "00000"], [78.0, "00002"]]}""")
LETTURE_OGNI_SECONDO = json.loads(r"""{"id": "X|CONG|s3|a2|L3.5|card_u|1|7.0|card_u|1|9.1|press|2|12.9|press|1|13.5", "t0": 311.05, "snaps": {"final": [2, true]}, "log": [[7.0, "cmd", "0000001", "user", 3], [9.1, "cmd", "0000001", "user", 3], [10.0, "cmd", "0000000", "ha", 3], [10.5, "speed", 1, "cmd_user", 3], [12.6, "speed", 1, "cmd_user", 1], [12.9, "speed", 2, "user", 1], [13.5, "speed", 0, "cmd_ha", 2], [13.5, "speed", 1, "user", 0], [14.05, "cmd", "0000000", "ha", 1], [17.55, "speed", 0, "cmd_ha", 1], [23.0, "cmd", "0000000", "ha", 0], [26.5, "speed", 0, "cmd_ha", 0], [27.05, "cmd", "0000002", "ha", 0], [30.55, "speed", 2, "cmd_ha", 0]], "seen": [[0.0, 3], [11.0, 1], [13.0, 2], [13.95, 1], [18.05, 0], [31.05, 2]], "raw": [[11.0, "00001"], [13.0, "00002"], [13.95, "00001"], [18.05, "00000"], [31.05, "00002"]]}""")


def _esito(g: dict, finale: int | None = None) -> str:
    g = copy.deepcopy(g)
    if finale is not None:
        g['snaps'] = {'final': [finale, True]}
    return D.valuta(_caso(g['id']), g)['esito']


def test_rilievo_scelta_presa_per_il_tasto_ripetuto_in_viaggio_per_il_registro() -> None:
    """Il finale 2 del codice (Velocita' 1 dall'App delle 29,5 presa per l'arrivo del tasto ripetuto delle 25,1) e'
    ammesso (bc1925f: sbagliato, atteso solo 1)."""
    assert _esito(RIPETUTO) == 'giusto'


@pytest.mark.parametrize(("nome", "finale", "esito"), [
    ("RIPETUTO", 1, 'giusto'),
    ("RIPETUTO", 0, 'sbagliato'),
    ("GEMELLO", None, 'giusto'),
    ("GEMELLO", 1, 'sbagliato'),
    ("BORDO", None, 'sbagliato'),
    ("BORDO", 1, 'giusto'),
    ("LETTURE_OGNI_SECONDO", None, 'sbagliato'),
    ("LETTURE_OGNI_SECONDO", 1, 'giusto'),
])
def test_controllo(nome: str, finale: int | None, esito: str) -> None:
    assert _esito(globals()[nome], finale) == esito, (nome, finale)
