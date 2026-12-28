"""Quattro scelte Q6a (G12-S3, opzione A decisa dal coordinatore, regola del giro 12): modello della Classe T
(modello_c.arrivi_tasto_latenza, funzione _riletta_dopo_il_tasto; estensione scritta in SCELTE['QC13']['motivo']).

Con il tempo di risposta noto a Home Assistant misurato su una scelta dall'App uguale al riavvio (quindi troppo corto),
il vero arrivo del tasto, letto dopo che la velocita' della scelta dall'App e' stata riletta almeno quel tempo piu' 1
secondo dopo l'invio del tasto, puo' valere come scelta nuova (per il Registro il tasto era gia' eseguito: regola S4-2,
come Q5A-9). Le due letture uguali: ``T4|CO2|s3|a2|L3.7|press|0|24.0|press|1|35.5|card_u|1|36.6|press|0|37.9`` (prima
atteso solo 0, il codice finisce a 1) e ``X|CO2|s3|a2|L1.2|press|0|24.0|card_u|1|36.6|press|0|37.9|press|1|40.3``
(atteso 1) hanno le stesse letture (26.0:0 36.0:1 38.0:0 41.0:1) e gli stessi comandi (34.0:1, 36.6:1): valgono le due.
Senza la rilettura (``X|CO2|s3|a2|L3.7|press|0|23.8|press|1|35.5|card_u|1|36.6|press|0|37.9``: tempo noto 4,0, nessuna
lettura certa dopo 39,6) resta solo 0.

La prova «rilievo» fallisce sul modello di fa35a8f e passa dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

import copy
import json

import pytest

from .test_q1_modello_persa_dopo_la_scelta import D, _caso

S3LAT = json.loads(r"""{"id": "T4|CO2|s3|a2|L3.7|press|0|24.0|press|1|35.5|card_u|1|36.6|press|0|37.9", "t0": 311.05, "snaps": {"final": [1, true]}, "log": [[24.0, "speed", 0, "user", 3], [34.0, "cmd", "0000001", "ha", 0], [35.5, "speed", 1, "user", 0], [36.6, "cmd", "0000001", "user", 1], [37.7, "speed", 1, "cmd_ha", 1], [37.9, "speed", 0, "user", 1], [40.3, "speed", 1, "cmd_user", 0], [49.0, "cmd", "0000001", "ha", 1], [50.0, "cmd", "0000001", "ha", 1], [52.7, "speed", 1, "cmd_ha", 1], [53.7, "speed", 1, "cmd_ha", 1]], "seen": [[0.0, 3], [26.0, 0], [36.0, 1], [38.0, 0], [41.0, 1]], "events": [[24.0, "press", 0], [35.5, "press", 1], [36.6, "press", 1], [37.9, "press", 0]], "trig": [[18.0, "inquinanti_co2_voc_on"], [26.0, "spia_velocita_3_inquinanti_co2_voc"], [26.0, "Black-Out Scelta Vel. 1"], [26.0, "Black-Out Scelta Lettura"], [34.0, "spia_velocita_0_inquinanti_co2_voc"], [34.0, "Black-Out Scelta Vel. 1"], [36.0, "Black-Out Scelta Vel. 1"], [36.6, "Black-Out Scelta Vel. 1"], [38.0, "Black-Out Scelta Vel. 1"], [38.0, "Black-Out Scelta Lettura"], [41.0, "Black-Out Scelta Vel. 1"], [49.0, "spia_velocita_1_inquinanti_co2_voc"], [49.0, "Black-Out Scelta Vel. 1"], [50.0, "inquinanti_co2_voc_off"], [50.0, "Black-Out Scelta Vel. 1"]], "raw": [[26.0, "00000"], [36.0, "00001"], [38.0, "00000"], [41.0, "00001"]], "ip": []}""")
GEMELLO_L12 = json.loads(r"""{"id": "X|CO2|s3|a2|L1.2|press|0|24.0|card_u|1|36.6|press|0|37.9|press|1|40.3", "t0": 311.05, "snaps": {"final": [1, true]}, "log": [[24.0, "speed", 0, "user", 3], [34.0, "cmd", "0000001", "ha", 0], [35.2, "speed", 1, "cmd_ha", 0], [36.6, "cmd", "0000001", "user", 1], [37.8, "speed", 1, "cmd_user", 1], [37.9, "speed", 0, "user", 1], [40.3, "speed", 1, "user", 0], [49.0, "cmd", "0000001", "ha", 1], [50.0, "cmd", "0000001", "ha", 1], [50.2, "speed", 1, "cmd_ha", 1], [51.2, "speed", 1, "cmd_ha", 1]], "seen": [[0.0, 3], [26.0, 0], [36.0, 1], [38.0, 0], [41.0, 1]], "events": [[24.0, "press", 0], [36.6, "press", 1], [37.9, "press", 0], [40.3, "press", 1]], "trig": [[18.0, "inquinanti_co2_voc_on"], [26.0, "spia_velocita_3_inquinanti_co2_voc"], [26.0, "Black-Out Scelta Vel. 1"], [26.0, "Black-Out Scelta Lettura"], [34.0, "spia_velocita_0_inquinanti_co2_voc"], [34.0, "Black-Out Scelta Vel. 1"], [36.0, "Black-Out Scelta Vel. 1"], [36.6, "Black-Out Scelta Vel. 1"], [38.0, "Black-Out Scelta Vel. 1"], [38.0, "Black-Out Scelta Lettura"], [41.0, "Black-Out Scelta Vel. 1"], [49.0, "spia_velocita_1_inquinanti_co2_voc"], [49.0, "Black-Out Scelta Vel. 1"], [50.0, "inquinanti_co2_voc_off"], [50.0, "Black-Out Scelta Vel. 1"]], "raw": [[26.0, "00000"], [36.0, "00001"], [38.0, "00000"], [41.0, "00001"]], "ip": []}""")
SENZA_RILETTURA = json.loads(r"""{"id": "X|CO2|s3|a2|L3.7|press|0|23.8|press|1|35.5|card_u|1|36.6|press|0|37.9", "t0": 311.05, "snaps": {"final": [0, true]}, "log": [[23.8, "speed", 0, "user", 3], [31.95, "cmd", "0000001", "ha", 0], [35.5, "speed", 1, "user", 0], [35.65, "speed", 1, "cmd_ha", 1], [36.6, "cmd", "0000001", "user", 1], [37.9, "speed", 0, "user", 1], [40.3, "speed", 1, "cmd_user", 0], [43.95, "cmd", "0000000", "ha", 1], [47.65, "speed", 0, "cmd_ha", 1], [50.0, "cmd", "0000000", "ha", 0], [53.7, "speed", 0, "cmd_ha", 0]], "seen": [[0.0, 3], [23.95, 0], [35.95, 1], [37.95, 0], [43.95, 1], [47.95, 0]], "events": [[23.8, "press", 0], [35.5, "press", 1], [36.6, "press", 1], [37.9, "press", 0]], "trig": [[18.0, "inquinanti_co2_voc_on"], [23.95, "Black-Out Scelta Vel. 1"], [23.95, "Black-Out Scelta Lettura"], [31.95, "spia_velocita_0_inquinanti_co2_voc"], [31.95, "Black-Out Scelta Vel. 1"], [35.95, "Black-Out Scelta Vel. 1"], [36.6, "Black-Out Scelta Vel. 1"], [37.95, "Black-Out Scelta Vel. 1"], [37.95, "Black-Out Scelta Lettura"], [43.95, "Black-Out Scelta Vel. 1"], [43.95, "Black-Out Scelta Vel. 0"], [47.95, "Black-Out Scelta Vel. 1"], [47.95, "Black-Out Scelta Lettura"], [50.0, "inquinanti_co2_voc_off"], [50.0, "Black-Out Scelta Vel. 0"]], "raw": [[23.95, "00000"], [35.95, "00001"], [37.95, "00000"], [43.95, "00001"], [47.95, "00000"]], "ip": []}""")


def _esito(g: dict, finale: int | None = None) -> str:
    g = copy.deepcopy(g)
    if finale is not None:
        g['snaps'] = {'final': [finale, True]}
    return D.valuta(_caso(g['id']), g)['esito']


def test_rilievo_arrivo_del_tasto_dopo_la_rilettura() -> None:
    """Il finale 1 del codice (arrivo del tasto 1 letto a 41,0 dopo la rilettura della Velocita' 0 a 40,0, scelta nuova
    per il Registro) e' ammesso (fa35a8f: sbagliato, atteso solo 0)."""
    assert _esito(S3LAT) == 'giusto'


@pytest.mark.parametrize(("nome", "g", "finale", "esito"), [
    ("s3lat, finale 0 (Velocita' 0 dall'App, l'ultima scelta)", S3LAT, 0, 'giusto'),
    ("s3lat, finale 3 (mai scelta)", S3LAT, 3, 'sbagliato'),
    ("gemello L1.2, finale 1", GEMELLO_L12, None, 'giusto'),
    ("gemello L1.2, finale 0 (la Velocita' 1 dall'App e' l'ultima scelta)", GEMELLO_L12, 0, 'sbagliato'),
    ("senza rilettura, finale 0", SENZA_RILETTURA, None, 'giusto'),
    ("senza rilettura, finale 1", SENZA_RILETTURA, 1, 'sbagliato'),
])
def test_controllo(nome: str, g: dict, finale: int | None, esito: str) -> None:
    assert _esito(g, finale) == esito, nome
