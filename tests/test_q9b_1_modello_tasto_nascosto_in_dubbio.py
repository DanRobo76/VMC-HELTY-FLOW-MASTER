"""Quattro scelte Q9 (Q9B-1, giro Q9b, regola del giro 12): modello della Classe T (modello_c.letture_press, funzioni
_tasti_in_dubbio_in_viaggio e _altra_riletta_certa; estensione scritta in SCELTE['QC13']['motivo']).

Un tasto della finestra Telecomando mandato con la VMC a un'altra velocita' ed eseguito nello stesso decimo di una scelta
dall'App che lo nasconde, letta meno del tempo noto dopo l'invio, resta in viaggio per il Registro Comandi e Scelte (in
dubbio). Se la scelta che lo nasconde e' letta in una serie di letture ravvicinate e, con il tasto davvero in viaggio,
potrebbe essere durata almeno 1,15 s, Home Assistant non distingue i due casi e la scelta dall'App della velocita' del
tasto letta dopo puo' essere presa per il suo arrivo. Le due letture uguali (stesse letture, comandi e trigger fino alla
decisione):
``T4|UMID|s0|a6|L3.7|press|0|44.0|card_u|1|51.1|press|0|55.0|press|1|56.1`` (tasto 1 eseguito a 54,8, Velocita' 0
dall'App letta a 55,0, Velocita' 1 dall'App letta a 58,95: prima atteso solo 1, il codice finisce a 0) e
``X|UMID|s0|a6|L5.0|press|6|41.7|press|0|44.0|card_u|1|51.1|press|6|51.7|press|0|54.5`` (tasto 1 eseguito a 56,1 dopo la
Velocita' 0 dall'App delle 54,5: atteso 0): valgono le due. Senza una lettura ravvicinata
(``T4|UMID|s0|a6|L3.7|press|0|44.0|card_u|1|46.1|press|3|50.0|press|1|52.1``: Velocita' 3 letta una volta, fuori dai 7 s
del comando delle 38,0) i gemelli col tasto davvero in viaggio ammettono 1 e resta solo 1 (il Registro lo da', Q9B-2).

La prova «rilievo» fallisce sul modello di 5d70857 e passa dopo; le prove «controllo» passano su tutti e due.

Quattro scelte Q9 (Q9U-1, unione del giro Q9): nell'unione il modello ha anche Q9A-8 (modello_c._scelta_prima_del_tempo
in arrivi_tasto_latenza): nel gemello la Velocita' 0 dall'App e' letta nell'ultimo secondo prima del tempo noto e il vero
arrivo del tasto puo' valere come scelta nuova, cosi' il gemello ammette 0 e 1 come l'originale (le due letture uguali
valgono per tutti e due). PRIMA, sul ramo q9b, il gemello ammetteva solo 0.
"""

from __future__ import annotations

import copy
import json

import pytest

from .test_q1_modello_persa_dopo_la_scelta import D, _caso

NASCOSTO = json.loads(r"""{"id": "T4|UMID|s0|a6|L3.7|press|0|44.0|card_u|1|51.1|press|0|55.0|press|1|56.1", "t0": 311.05, "snaps": {"final": [0, true]}, "log": [[38.0, "cmd", "0000006", "ha", 0], [41.7, "speed", 6, "cmd_ha", 0], [44.0, "speed", 0, "user", 6], [48.0, "cmd", "0000006", "ha", 0], [51.1, "cmd", "0000001", "user", 0], [51.7, "speed", 6, "cmd_ha", 0], [54.8, "speed", 1, "cmd_user", 6], [55.0, "speed", 0, "user", 1], [56.1, "speed", 1, "user", 0], [59.0, "cmd", "0000000", "ha", 1], [62.7, "speed", 0, "cmd_ha", 1], [86.0, "cmd", "0000000", "ha", 0], [89.7, "speed", 0, "cmd_ha", 0]], "seen": [[0.0, 0], [42.0, 6], [44.0, 0], [52.0, 6], [55.0, 0], [58.95, 1], [62.95, 0]], "events": [[44.0, "press", 0], [51.1, "press", 1], [55.0, "press", 0], [56.1, "press", 1]], "trig": [[38.0, "spia_umidita_on"], [38.0, "Black-Out Scelta Notturna"], [42.0, "umidita_velocita_0"], [42.0, "Black-Out Scelta Vel. 1"], [42.0, "Black-Out Scelta Lettura"], [44.0, "Black-Out Scelta Vel. 1"], [44.0, "Black-Out Scelta Lettura"], [48.0, "umidita_velocita_0"], [48.0, "Black-Out Scelta Notturna"], [51.1, "Black-Out Scelta Vel. 1"], [52.0, "Black-Out Scelta Vel. 1"], [52.0, "Black-Out Scelta Lettura"], [55.0, "Black-Out Scelta Vel. 1"], [55.0, "Black-Out Scelta Lettura"], [58.95, "Black-Out Scelta Vel. 1"], [59.0, "Black-Out Scelta Vel. 0"], [62.95, "umidita_velocita_1"], [62.95, "Black-Out Scelta Vel. 1"], [62.95, "Black-Out Scelta Lettura"], [86.0, "spia_umidita_off"], [86.0, "umidita_off_con_inquinanti_partenza_velocita_0"], [86.0, "Black-Out Scelta Vel. 0"]], "raw": [[42.0, "00006"], [44.0, "00000"], [52.0, "00006"], [55.0, "00000"], [58.95, "00001"], [62.95, "00000"]], "ip": []}""")
GEMELLO = json.loads(r"""{"id": "X|UMID|s0|a6|L5.0|press|6|41.7|press|0|44.0|card_u|1|51.1|press|6|51.7|press|0|54.5", "t0": 311.05, "snaps": {"final": [0, true]}, "log": [[38.0, "cmd", "0000006", "ha", 0], [41.7, "speed", 6, "user", 0], [43.0, "speed", 6, "cmd_ha", 6], [44.0, "speed", 0, "user", 6], [48.0, "cmd", "0000006", "ha", 0], [51.1, "cmd", "0000001", "user", 0], [51.7, "speed", 6, "user", 0], [53.0, "speed", 6, "cmd_ha", 6], [54.5, "speed", 0, "user", 6], [56.1, "speed", 1, "cmd_user", 0], [59.0, "cmd", "0000000", "ha", 1], [63.05, "cmd", "0000000", "ha", 1], [64.0, "speed", 0, "cmd_ha", 1], [68.05, "speed", 0, "cmd_ha", 0], [86.0, "cmd", "0000000", "ha", 0], [91.0, "speed", 0, "cmd_ha", 0]], "seen": [[0.0, 0], [42.0, 6], [44.0, 0], [52.0, 6], [55.0, 0], [58.95, 1], [64.05, 0]], "events": [[41.7, "press", 6], [44.0, "press", 0], [51.1, "press", 1], [51.7, "press", 6], [54.5, "press", 0]], "trig": [[38.0, "spia_umidita_on"], [38.0, "Black-Out Scelta Notturna"], [42.0, "umidita_velocita_0"], [42.0, "Black-Out Scelta Vel. 1"], [42.0, "Black-Out Scelta Lettura"], [44.0, "Black-Out Scelta Vel. 1"], [44.0, "Black-Out Scelta Lettura"], [48.0, "umidita_velocita_0"], [48.0, "Black-Out Scelta Notturna"], [51.1, "Black-Out Scelta Vel. 1"], [52.0, "Black-Out Scelta Vel. 1"], [52.0, "Black-Out Scelta Lettura"], [55.0, "Black-Out Scelta Vel. 1"], [55.0, "Black-Out Scelta Lettura"], [58.95, "Black-Out Scelta Vel. 1"], [59.0, "Black-Out Scelta Vel. 0"], [62.95, "umidita_velocita_1"], [63.05, "Black-Out Scelta Vel. 0"], [64.05, "Black-Out Scelta Vel. 1"], [64.05, "Black-Out Scelta Lettura"], [86.0, "spia_umidita_off"], [86.0, "umidita_off_con_inquinanti_partenza_velocita_0"], [86.0, "Black-Out Scelta Vel. 0"]], "raw": [[42.0, "00006"], [44.0, "00000"], [52.0, "00006"], [55.0, "00000"], [58.95, "00001"], [64.05, "00000"]], "ip": []}""")
SENZA_RAVVICINATE = json.loads(r"""{"id": "T4|UMID|s0|a6|L3.7|press|0|44.0|card_u|1|46.1|press|3|50.0|press|1|52.1", "t0": 311.05, "snaps": {"final": [3, true]}, "log": [[38.0, "cmd", "0000006", "ha", 0], [41.7, "speed", 6, "cmd_ha", 0], [44.0, "speed", 0, "user", 6], [46.1, "cmd", "0000001", "user", 0], [49.8, "speed", 1, "cmd_user", 0], [50.0, "speed", 3, "user", 1], [52.1, "speed", 1, "user", 3], [54.0, "cmd", "0000003", "ha", 1], [57.7, "speed", 3, "cmd_ha", 1], [61.95, "cmd", "0000003", "ha", 3], [65.65, "speed", 3, "cmd_ha", 3], [86.0, "cmd", "0000003", "ha", 3], [89.7, "speed", 3, "cmd_ha", 3]], "seen": [[0.0, 0], [42.0, 6], [44.0, 0], [50.0, 3], [53.95, 1], [57.95, 3]], "events": [[44.0, "press", 0], [46.1, "press", 1], [50.0, "press", 3], [52.1, "press", 1]], "trig": [[38.0, "spia_umidita_on"], [38.0, "Black-Out Scelta Notturna"], [42.0, "umidita_velocita_0"], [42.0, "Black-Out Scelta Vel. 1"], [42.0, "Black-Out Scelta Lettura"], [44.0, "Black-Out Scelta Vel. 1"], [44.0, "Black-Out Scelta Lettura"], [46.1, "Black-Out Scelta Vel. 1"], [48.0, "umidita_velocita_0"], [50.0, "Black-Out Scelta Vel. 1"], [50.0, "Black-Out Scelta Lettura"], [53.95, "Black-Out Scelta Vel. 1"], [54.0, "Black-Out Scelta Vel. 3"], [57.95, "umidita_velocita_1"], [57.95, "Black-Out Scelta Vel. 1"], [57.95, "Black-Out Scelta Lettura"], [61.95, "umidita_velocita_3"], [61.95, "Black-Out Scelta Vel. 3"], [86.0, "spia_umidita_off"], [86.0, "Black-Out Scelta Vel. 3"]], "raw": [[42.0, "00006"], [44.0, "00000"], [50.0, "00003"], [53.95, "00001"], [57.95, "00003"]], "ip": []}""")


def _esito(g: dict, finale: int | None = None) -> str:
    g = copy.deepcopy(g)
    if finale is not None:
        g['snaps'] = {'final': [finale, True]}
    return D.valuta(_caso(g['id']), g)['esito']


def test_rilievo_velocita_presa_per_l_arrivo_del_tasto_nascosto() -> None:
    """Il finale 0 del codice (Velocita' 1 dall'App presa per l'arrivo del tasto 1 nascosto, rimandata la Velocita' 0)
    e' ammesso (5d70857: sbagliato, atteso solo 1)."""
    assert _esito(NASCOSTO) == 'giusto'


@pytest.mark.parametrize(("nome", "g", "finale", "esito"), [
    ("tasto nascosto, finale 1 (Velocita' 1 dall'App, l'ultima scelta)", NASCOSTO, 1, 'giusto'),
    ("tasto nascosto, finale 3 (mai scelta)", NASCOSTO, 3, 'sbagliato'),
    ("gemello col tasto davvero in viaggio, finale 0", GEMELLO, None, 'giusto'),
    # Quattro scelte Q9 (Q9U-1, unione del giro Q9): con Q9A-8 del modello anche il finale 1 del gemello e' ammesso (la
    # Velocita' 0 dall'App e' letta 3,9 s dopo il tasto, nell'ultimo secondo prima del tempo noto: il vero arrivo del
    # tasto, letto a 58,95, puo' valere come scelta nuova, regola Q9U-1 parte A del Registro); PRIMA 'sbagliato'
    ("gemello col tasto davvero in viaggio, finale 1 (Q9A-8)", GEMELLO, 1, 'giusto'),
    ("gemello col tasto davvero in viaggio, finale 3 (mai scelta)", GEMELLO, 3, 'sbagliato'),
    ("senza letture ravvicinate, finale 1", SENZA_RAVVICINATE, 1, 'giusto'),
    ("senza letture ravvicinate, finale 3 del codice di prima", SENZA_RAVVICINATE, None, 'sbagliato'),
])
def test_controllo(nome: str, g: dict, finale: int | None, esito: str) -> None:
    assert _esito(g, finale) == esito, nome
