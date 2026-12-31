"""Quattro scelte Q11 (Q11B-5, giro Q11b, regola del giro 12): modello della Classe T (modello_c.arrivi_tasto_comando
e _preso_per_arrivato; estensione scritta in SCELTE['QC13']['motivo']).

La scelta dall'App della stessa velocita' di un comando dell'automazione ancora in viaggio puo' andare persa, presa per
l'arrivo di quel comando (Foglio 25-12 A27 N.B. «... PUO' ESSERE PRESA PER L'ARRIVO DI QUEL COMANDO»); allora per Home
Assistant i tasti della finestra Telecomando di un'altra velocita' mandati prima di quel comando sono gia' arrivati, e il
loro vero arrivo, letto dopo, puo' valere come scelta nuova (come il tasto di D1, estensione di QC13 B). Le due letture
uguali (stesse letture, comandi e trigger fino alla fine del Congelamento alle 26,0, sim/g12_c del giro):
``X|CONG|s3|a2|L3.7|card_u|1|8.5|card_u|3|9.5|press|0|12.0`` (Velocita' 0 dall'App letta alle 12,0 per l'arrivo dello 0
del Congelamento delle 10,0, tasto 1 eseguito alle 12,2 e letto alle 13,0: prima atteso solo 3, il codice finisce a 1)
e ``X|CONG|s3|a2|L1.5|card_u|1|8.5|card_u|3|9.5|press|1|12.1|press|0|13.5`` (tasti gia' eseguiti, Velocita' 1 e 0
dall'App: atteso 1): valgono le due. Non con la regola Q9A-12 del Registro (copia di un'altra velocita' letta prima del
tempo noto meno 1 secondo): ``X|CONG|s3|a2|L4.5|card_u|0|25.0|press|3|26.5`` resta atteso 3 (i gemelli con le stesse
letture ammettono 0 e 3: lo da' il Registro, Q11B-6).

La prova «rilievo» fallisce sul modello di 7b22f81 e passa dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

import copy
import json

import pytest

from .test_q1_modello_persa_dopo_la_scelta import D, _caso

PRESA = json.loads(r"""{"id": "X|CONG|s3|a2|L3.7|card_u|1|8.5|card_u|3|9.5|press|0|12.0", "t0": 311.05, "snaps": {"final": [1, true]}, "log": [[8.5, "cmd", "0000001", "user", 3], [9.5, "cmd", "0000003", "user", 3], [10.0, "cmd", "0000000", "ha", 3], [12.0, "speed", 0, "user", 3], [12.2, "speed", 1, "cmd_user", 0], [13.2, "speed", 3, "cmd_user", 1], [13.7, "speed", 0, "cmd_ha", 3], [18.0, "cmd", "0000000", "ha", 0], [21.7, "speed", 0, "cmd_ha", 0], [26.0, "cmd", "0000001", "ha", 0], [29.7, "speed", 1, "cmd_ha", 0]], "seen": [[0.0, 3], [12.0, 0], [13.0, 1], [13.95, 0], [30.0, 1]], "events": [[8.5, "press", 1], [9.5, "press", 3], [12.0, "press", 0]], "trig": [[8.5, "Black-Out Scelta Vel. 1"], [9.5, "Black-Out Scelta Vel. 3"], [10.0, "spia_velocita_3_congelamento"], [10.0, "Black-Out Scelta Vel. 0"], [12.0, "Black-Out Scelta Vel. 1"], [12.0, "Black-Out Scelta Lettura"], [13.0, "Black-Out Scelta Vel. 1"], [13.0, "spia_velocita_1_congelamento"], [13.95, "Black-Out Scelta Vel. 1"], [13.95, "Black-Out Scelta Lettura"], [18.0, "spia_velocita_1_congelamento"], [18.0, "Black-Out Scelta Vel. 0"], [26.0, "Congelamento OFF"], [26.0, "Black-Out Scelta Vel. 1"], [30.0, "Black-Out Scelta Vel. 1"]], "raw": [[12.0, "00000"], [13.0, "00001"], [13.95, "00000"], [30.0, "00001"]], "ip": []}""")  # noqa: E501
GEMELLO = json.loads(r"""{"id": "X|CONG|s3|a2|L1.5|card_u|1|8.5|card_u|3|9.5|press|1|12.1|press|0|13.5", "t0": 311.05, "snaps": {"final": [1, true]}, "log": [[8.5, "cmd", "0000001", "user", 3], [9.5, "cmd", "0000003", "user", 3], [10.0, "speed", 1, "cmd_user", 3], [10.0, "cmd", "0000000", "ha", 1], [11.0, "speed", 3, "cmd_user", 1], [11.5, "speed", 0, "cmd_ha", 3], [12.1, "speed", 1, "user", 0], [13.5, "speed", 0, "user", 1], [18.0, "cmd", "0000000", "ha", 0], [19.5, "speed", 0, "cmd_ha", 0], [26.0, "cmd", "0000001", "ha", 0], [27.5, "speed", 1, "cmd_ha", 0]], "seen": [[0.0, 3], [12.0, 0], [13.0, 1], [13.95, 0], [28.0, 1]], "events": [[8.5, "press", 1], [9.5, "press", 3], [12.1, "press", 1], [13.5, "press", 0]], "trig": [[8.5, "Black-Out Scelta Vel. 1"], [9.5, "Black-Out Scelta Vel. 3"], [10.0, "spia_velocita_3_congelamento"], [10.0, "Black-Out Scelta Vel. 0"], [12.0, "Black-Out Scelta Vel. 1"], [12.0, "Black-Out Scelta Lettura"], [13.0, "Black-Out Scelta Vel. 1"], [13.0, "spia_velocita_1_congelamento"], [13.95, "Black-Out Scelta Vel. 1"], [13.95, "Black-Out Scelta Lettura"], [18.0, "spia_velocita_1_congelamento"], [18.0, "Black-Out Scelta Vel. 0"], [26.0, "Congelamento OFF"], [26.0, "Black-Out Scelta Vel. 1"], [28.0, "Black-Out Scelta Vel. 1"]], "raw": [[12.0, "00000"], [13.0, "00001"], [13.95, "00000"], [28.0, "00001"]], "ip": []}""")  # noqa: E501
COPIA = json.loads(r"""{"id": "X|CONG|s3|a2|L4.5|card_u|0|25.0|press|3|26.5", "t0": 311.05, "snaps": {"final": [0, true]}, "log": [[10.0, "cmd", "0000000", "ha", 3], [14.05, "cmd", "0000000", "ha", 3], [14.5, "speed", 0, "cmd_ha", 3], [18.55, "speed", 0, "cmd_ha", 0], [25.0, "cmd", "0000000", "user", 0], [26.0, "cmd", "0000003", "ha", 0], [26.5, "speed", 3, "user", 0], [29.5, "speed", 0, "cmd_user", 3], [30.5, "speed", 3, "cmd_ha", 0], [34.0, "cmd", "0000000", "ha", 3], [38.05, "cmd", "0000000", "ha", 3], [38.5, "speed", 0, "cmd_ha", 3], [42.55, "speed", 0, "cmd_ha", 0]], "seen": [[0.0, 3], [15.0, 0], [27.0, 3], [30.0, 0], [31.0, 3], [38.95, 0]], "events": [[25.0, "press", 0], [26.5, "press", 3]], "trig": [[10.0, "spia_velocita_3_congelamento"], [10.0, "Black-Out Scelta Vel. 0"], [14.05, "Black-Out Scelta Vel. 0"], [15.0, "Black-Out Scelta Vel. 1"], [15.0, "Black-Out Scelta Lettura"], [25.0, "Black-Out Scelta Vel. 0"], [26.0, "Congelamento OFF"], [26.0, "Black-Out Scelta Vel. 3"], [27.0, "Black-Out Scelta Vel. 1"], [27.0, "Black-Out Scelta Lettura"], [30.0, "Black-Out Scelta Vel. 1"], [30.0, "Black-Out Scelta Lettura"], [31.0, "Black-Out Scelta Vel. 1"], [31.0, "Black-Out Scelta Lettura"], [34.0, "Black-Out Scelta Vel. 0"], [38.05, "Black-Out Scelta Vel. 0"], [38.95, "Black-Out Scelta Vel. 1"], [38.95, "Black-Out Scelta Lettura"]], "raw": [[15.0, "00000"], [27.0, "00003"], [30.0, "00000"], [31.0, "00003"], [38.95, "00000"]], "ip": []}""")  # noqa: E501


def _esito(nome: str, g: dict, finale: int | None = None) -> str:
    g = copy.deepcopy(g)
    if finale is not None:
        g['snaps'] = {'final': [finale, True]}
    return D.valuta(_caso(nome), g)['esito']


def test_rilievo_arrivo_del_tasto_dopo_la_scelta_presa_per_il_comando() -> None:
    """Il finale 1 del codice (arrivo del tasto 1 letto alle 13,0 preso per una scelta nuova durante il Congelamento) e'
    ammesso (7b22f81: sbagliato, atteso solo 3)."""
    assert _esito('X|CONG|s3|a2|L3.7|card_u|1|8.5|card_u|3|9.5|press|0|12.0', PRESA) == 'giusto'


@pytest.mark.parametrize(("nome", "g", "finale", "esito"), [
    ("X|CONG|s3|a2|L3.7|card_u|1|8.5|card_u|3|9.5|press|0|12.0", PRESA, 3, 'giusto'),
    ("X|CONG|s3|a2|L3.7|card_u|1|8.5|card_u|3|9.5|press|0|12.0", PRESA, 0, 'sbagliato'),
    ("X|CONG|s3|a2|L1.5|card_u|1|8.5|card_u|3|9.5|press|1|12.1|press|0|13.5", GEMELLO, None, 'giusto'),
    ("X|CONG|s3|a2|L1.5|card_u|1|8.5|card_u|3|9.5|press|1|12.1|press|0|13.5", GEMELLO, 3, 'sbagliato'),
    ("X|CONG|s3|a2|L4.5|card_u|0|25.0|press|3|26.5", COPIA, None, 'sbagliato'),
    ("X|CONG|s3|a2|L4.5|card_u|0|25.0|press|3|26.5", COPIA, 3, 'giusto'),
])
def test_controllo(nome: str, g: dict, finale: int | None, esito: str) -> None:
    assert _esito(nome, g, finale) == esito, (nome, finale)
