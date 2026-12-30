"""Quattro scelte Q10 (Q10A-8, giro Q10a, regola del giro 12): modello della Classe T (modello_c.arrivi_tasto_latenza,
funzione nuova _altra_letta_dopo_la_scelta; estensione scritta in SCELTE['QC13']['motivo']).

Dopo la scelta dall'App letta mentre un tasto della finestra Telecomando di un'altra velocita' e' ancora in viaggio, Home
Assistant legge un cambio a una terza velocita' piu' del tempo noto meno 1,05 s dopo l'invio: una VMC con il tempo vero
piu' corto (il tempo misurato con le letture ogni secondo e' al piu' 1 s piu' lungo) puo' aver eseguito il tasto subito
prima di quel cambio, nascosto, e il vero arrivo del tasto, letto dopo, puo' valere come scelta nuova. Le due letture
uguali (stesse letture, comandi e trigger fino alla decisione):
``X|UMID|s0|a6|L6.0|press|6|41.7|press|0|44.0|card_u|1|50.5|press|6|51.7|press|0|52.5`` (arrivo del tasto 1 letto alle
57,05 dopo la Velocita' 6 letta alle 54,0, arrivo del comando delle 48,0: prima atteso solo 0, il codice finisce a 1) e
``X|UMID|s0|a6|L3.46|press|0|44.0|card_u|1|50.5|press|0|52.5|press|6|53.98|press|1|56.8`` (tasto 1 eseguito a 53,96 e
nascosto dalla Velocita' 6 dall'App: atteso 1): valgono le due. Con il cambio letto prima
(``X|UMID|s0|a6|L6.0|press|6|41.7|press|0|44.0|card_u|1|51.1|press|6|51.7|press|0|52.5``: Velocita' 6 letta 2,9 s dopo
l'invio) non c'e' un gemello col tempo vero piu' corto e resta solo 0 (il Registro lo da', Q10A-5).

La prova «rilievo» fallisce sul modello di 5df06b4 e passa dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

import copy
import json

import pytest

from .test_q1_modello_persa_dopo_la_scelta import D, _caso

TARDI = json.loads(r"""{"id": "X|UMID|s0|a6|L6.0|press|6|41.7|press|0|44.0|card_u|1|50.5|press|6|51.7|press|0|52.5", "t0": 311.05, "snaps": {"final": [1, true]}, "log": [[38.0, "cmd", "0000006", "ha", 0], [41.7, "speed", 6, "user", 0], [44.0, "speed", 6, "cmd_ha", 6], [44.0, "speed", 0, "user", 6], [48.0, "cmd", "0000006", "ha", 0], [50.5, "cmd", "0000001", "user", 0], [51.7, "speed", 6, "user", 0], [52.5, "speed", 0, "user", 6], [53.05, "cmd", "0000006", "ha", 0], [54.0, "speed", 6, "cmd_ha", 0], [56.5, "speed", 1, "cmd_user", 6], [59.05, "speed", 6, "cmd_ha", 1], [61.05, "cmd", "0000001", "ha", 6], [65.1, "cmd", "0000001", "ha", 6], [67.05, "speed", 1, "cmd_ha", 6], [71.05, "cmd", "0000001", "ha", 1], [71.1, "speed", 1, "cmd_ha", 1], [77.05, "speed", 1, "cmd_ha", 1], [86.0, "cmd", "0000001", "ha", 1], [92.0, "speed", 1, "cmd_ha", 1]], "seen": [[0.0, 0], [42.0, 6], [44.0, 0], [52.0, 6], [53.0, 0], [54.0, 6], [57.05, 1], [59.05, 6], [67.05, 1]], "events": [[41.7, "press", 6], [44.0, "press", 0], [50.5, "press", 1], [51.7, "press", 6], [52.5, "press", 0]], "trig": [[38.0, "spia_umidita_on"], [38.0, "Black-Out Scelta Notturna"], [42.0, "umidita_velocita_0"], [42.0, "Black-Out Scelta Vel. 1"], [42.0, "Black-Out Scelta Lettura"], [44.0, "Black-Out Scelta Vel. 1"], [44.0, "Black-Out Scelta Lettura"], [48.0, "umidita_velocita_0"], [48.0, "Black-Out Scelta Notturna"], [50.5, "Black-Out Scelta Vel. 1"], [52.0, "Black-Out Scelta Vel. 1"], [52.0, "Black-Out Scelta Lettura"], [53.0, "Black-Out Scelta Vel. 1"], [53.0, "Black-Out Scelta Lettura"], [53.05, "Black-Out Scelta Notturna"], [54.0, "Black-Out Scelta Vel. 1"], [54.0, "Black-Out Scelta Lettura"], [57.05, "Black-Out Scelta Vel. 1"], [59.05, "Black-Out Scelta Vel. 1"], [59.05, "Black-Out Scelta Lettura"], [61.05, "umidita_velocita_notturna"], [61.05, "Black-Out Scelta Vel. 1"], [65.1, "Black-Out Scelta Vel. 1"], [67.05, "Black-Out Scelta Vel. 1"], [71.05, "umidita_velocita_1"], [71.05, "Black-Out Scelta Vel. 1"], [86.0, "spia_umidita_off"], [86.0, "Black-Out Scelta Vel. 1"]], "raw": [[42.0, "00006"], [44.0, "00000"], [52.0, "00006"], [53.0, "00000"], [54.0, "00006"], [57.05, "00001"], [59.05, "00006"], [67.05, "00001"]], "ip": []}""")
GEMELLO = json.loads(r"""{"id": "X|UMID|s0|a6|L3.46|press|0|44.0|card_u|1|50.5|press|0|52.5|press|6|53.98|press|1|56.8", "t0": 311.05, "snaps": {"final": [1, true]}, "log": [[38.0, "cmd", "0000006", "ha", 0], [41.46, "speed", 6, "cmd_ha", 0], [44.0, "speed", 0, "user", 6], [48.0, "cmd", "0000006", "ha", 0], [50.5, "cmd", "0000001", "user", 0], [51.46, "speed", 6, "cmd_ha", 0], [52.5, "speed", 0, "user", 6], [53.05, "cmd", "0000006", "ha", 0], [53.96, "speed", 1, "cmd_user", 0], [54.0, "speed", 6, "user", 1], [56.51, "speed", 6, "cmd_ha", 6], [56.8, "speed", 1, "user", 6], [61.05, "cmd", "0000001", "ha", 1], [64.51, "speed", 1, "cmd_ha", 1], [86.0, "cmd", "0000001", "ha", 1], [89.46, "speed", 1, "cmd_ha", 1]], "seen": [[0.0, 0], [42.0, 6], [44.0, 0], [52.0, 6], [53.0, 0], [54.0, 6], [57.05, 1]], "events": [[44.0, "press", 0], [50.5, "press", 1], [52.5, "press", 0], [54.0, "press", 6], [56.8, "press", 1]], "trig": [[38.0, "spia_umidita_on"], [38.0, "Black-Out Scelta Notturna"], [42.0, "umidita_velocita_0"], [42.0, "Black-Out Scelta Vel. 1"], [42.0, "Black-Out Scelta Lettura"], [44.0, "Black-Out Scelta Vel. 1"], [44.0, "Black-Out Scelta Lettura"], [48.0, "umidita_velocita_0"], [48.0, "Black-Out Scelta Notturna"], [50.5, "Black-Out Scelta Vel. 1"], [52.0, "Black-Out Scelta Vel. 1"], [52.0, "Black-Out Scelta Lettura"], [53.0, "Black-Out Scelta Vel. 1"], [53.0, "Black-Out Scelta Lettura"], [53.05, "Black-Out Scelta Notturna"], [54.0, "Black-Out Scelta Vel. 1"], [54.0, "Black-Out Scelta Lettura"], [57.05, "Black-Out Scelta Vel. 1"], [61.05, "umidita_velocita_1"], [61.05, "Black-Out Scelta Vel. 1"], [86.0, "spia_umidita_off"], [86.0, "Black-Out Scelta Vel. 1"]], "raw": [[42.0, "00006"], [44.0, "00000"], [52.0, "00006"], [53.0, "00000"], [54.0, "00006"], [57.05, "00001"]], "ip": []}""")
PRESTO = json.loads(r"""{"id": "X|UMID|s0|a6|L6.0|press|6|41.7|press|0|44.0|card_u|1|51.1|press|6|51.7|press|0|52.5", "t0": 311.05, "snaps": {"final": [1, true]}, "log": [[38.0, "cmd", "0000006", "ha", 0], [41.7, "speed", 6, "user", 0], [44.0, "speed", 6, "cmd_ha", 6], [44.0, "speed", 0, "user", 6], [48.0, "cmd", "0000006", "ha", 0], [51.1, "cmd", "0000001", "user", 0], [51.7, "speed", 6, "user", 0], [52.5, "speed", 0, "user", 6], [53.05, "cmd", "0000006", "ha", 0], [54.0, "speed", 6, "cmd_ha", 0], [57.1, "speed", 1, "cmd_user", 6], [59.05, "speed", 6, "cmd_ha", 1], [61.05, "cmd", "0000001", "ha", 6], [65.1, "cmd", "0000001", "ha", 6], [67.05, "speed", 1, "cmd_ha", 6], [71.05, "cmd", "0000001", "ha", 1], [71.1, "speed", 1, "cmd_ha", 1], [77.05, "speed", 1, "cmd_ha", 1], [86.0, "cmd", "0000001", "ha", 1], [92.0, "speed", 1, "cmd_ha", 1]], "seen": [[0.0, 0], [42.0, 6], [44.0, 0], [52.0, 6], [53.0, 0], [54.0, 6], [58.05, 1], [59.05, 6], [67.05, 1]], "events": [[41.7, "press", 6], [44.0, "press", 0], [51.1, "press", 1], [51.7, "press", 6], [52.5, "press", 0]], "trig": [[38.0, "spia_umidita_on"], [38.0, "Black-Out Scelta Notturna"], [42.0, "umidita_velocita_0"], [42.0, "Black-Out Scelta Vel. 1"], [42.0, "Black-Out Scelta Lettura"], [44.0, "Black-Out Scelta Vel. 1"], [44.0, "Black-Out Scelta Lettura"], [48.0, "umidita_velocita_0"], [48.0, "Black-Out Scelta Notturna"], [51.1, "Black-Out Scelta Vel. 1"], [52.0, "Black-Out Scelta Vel. 1"], [52.0, "Black-Out Scelta Lettura"], [53.0, "Black-Out Scelta Vel. 1"], [53.0, "Black-Out Scelta Lettura"], [53.05, "Black-Out Scelta Notturna"], [54.0, "Black-Out Scelta Vel. 1"], [54.0, "Black-Out Scelta Lettura"], [58.0, "umidita_velocita_notturna"], [58.05, "Black-Out Scelta Vel. 1"], [59.05, "Black-Out Scelta Vel. 1"], [59.05, "Black-Out Scelta Lettura"], [61.05, "Black-Out Scelta Vel. 1"], [62.05, "umidita_velocita_notturna"], [65.1, "Black-Out Scelta Vel. 1"], [67.05, "Black-Out Scelta Vel. 1"], [71.05, "umidita_velocita_1"], [71.05, "Black-Out Scelta Vel. 1"], [86.0, "spia_umidita_off"], [86.0, "Black-Out Scelta Vel. 1"]], "raw": [[42.0, "00006"], [44.0, "00000"], [52.0, "00006"], [53.0, "00000"], [54.0, "00006"], [58.05, "00001"], [59.05, "00006"], [67.05, "00001"]], "ip": []}""")


def _esito(g: dict, finale: int | None = None) -> str:
    g = copy.deepcopy(g)
    if finale is not None:
        g['snaps'] = {'final': [finale, True]}
    return D.valuta(_caso(g['id']), g)['esito']


def test_rilievo_arrivo_del_tasto_dopo_il_cambio_letto_tardi() -> None:
    """Il finale 1 del codice (arrivo del tasto 1 preso per una scelta nuova) e' ammesso (5df06b4: sbagliato, atteso
    solo 0)."""
    assert _esito(TARDI) == 'giusto'


@pytest.mark.parametrize(("nome", "g", "finale", "esito"), [
    ("cambio letto tardi, finale 0 (la Velocita' 0 dall'App, l'ultima scelta)", TARDI, 0, 'giusto'),
    ("cambio letto tardi, finale 6 (mai scelta dopo)", TARDI, 6, 'sbagliato'),
    ("gemello col tempo vero piu' corto, finale 1", GEMELLO, None, 'giusto'),
    ("gemello col tempo vero piu' corto, finale 0", GEMELLO, 0, 'sbagliato'),
    ("cambio letto presto, finale 0", PRESTO, 0, 'giusto'),
    ("cambio letto presto, finale 1 della prima stesura", PRESTO, None, 'sbagliato'),
])
def test_controllo(nome: str, g: dict, finale: int | None, esito: str) -> None:
    assert _esito(g, finale) == esito, nome
