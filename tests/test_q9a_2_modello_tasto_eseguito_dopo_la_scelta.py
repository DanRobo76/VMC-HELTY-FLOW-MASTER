"""Quattro scelte Q9 (Q9A-2, giro Q9a): modello della Classe T (modello_c._prevedi, margine del controllo prima del
rientro, «DUR»).

Un tasto della finestra Telecomando eseguito dalla VMC dopo una scelta presa piu' tarda (premuta dopo il tasto e prima
del suo arrivo) cambia la VMC alla sua velocita' finche' Home Assistant non legge il suo arrivo (ogni 5 secondi) e il
Rimando della Scelta rimanda l'ultima scelta: il controllo della velocita' prima del rientro parte dal suo arrivo, non
dall'ultima scelta (Foglio 25-12 A27 N.B. «CONTA L'ULTIMO TASTO PREMUTO», «HOME ASSISTANT LEGGE LA VELOCITA' DELLA VMC
OGNI 5 SECONDI», «QUANDO IL COMANDO E' ARRIVATO LA SCELTA VIENE RIMANDATA»).

Caso T4|CO2|s0|a2|L3.7|card_u|1|24.0|card_u|0|24.9|card_u|0|30.3|press|3|31.2: tasto 0 delle 30,3 eseguito a 34,0
dopo la Velocita' 3 dall'App delle 31,2, letto a 38,9; il Rimando rimanda la 3 alle 38,9 e la VMC e' a 3 solo da 42,6.
Prima il modello voleva la VMC a 3 gia' prima del rientro (DUR) e il caso era sbagliato con il finale giusto 3.
La prova «rilievo» fallisce sul modello di 5d70857 e passa dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

import copy
import json

import pytest

from .test_q1_modello_persa_dopo_la_scelta import D, _caso

TASTO_DOPO_LA_SCELTA = json.loads(r"""{"id": "T4|CO2|s0|a2|L3.7|card_u|1|24.0|card_u|0|24.9|card_u|0|30.3|press|3|31.2", "t0": 311.05, "snaps": {"final": [3, true]}, "log": [[18.0, "cmd", "0000001", "ha", 0], [21.7, "speed", 1, "cmd_ha", 0], [24.0, "cmd", "0000001", "user", 1], [24.9, "cmd", "0000000", "user", 1], [26.9, "cmd", "0000000", "ha", 1], [27.7, "speed", 1, "cmd_user", 1], [28.6, "speed", 0, "cmd_user", 1], [30.3, "cmd", "0000000", "user", 0], [30.6, "speed", 0, "cmd_ha", 0], [31.2, "speed", 3, "user", 0], [34.0, "speed", 0, "cmd_user", 3], [38.9, "cmd", "0000003", "ha", 0], [42.6, "speed", 3, "cmd_ha", 0]], "seen": [[0.0, 0], [22.0, 1], [28.9, 0], [31.9, 3], [38.9, 0], [42.9, 3]], "events": [[24.0, "press", 1], [24.9, "press", 0], [30.3, "press", 0], [31.2, "press", 3]], "trig": [[18.0, "inquinanti_co2_voc_on"], [18.0, "Black-Out Scelta Vel. 1"], [22.0, "Black-Out Scelta Vel. 1"], [24.0, "Black-Out Scelta Vel. 1"], [24.9, "Black-Out Scelta Vel. 0"], [26.9, "Black-Out Scelta Vel. 0"], [28.9, "Black-Out Scelta Vel. 1"], [28.9, "Black-Out Scelta Lettura"], [30.3, "Black-Out Scelta Vel. 0"], [31.9, "Black-Out Scelta Vel. 1"], [31.9, "Black-Out Scelta Lettura"], [38.9, "Black-Out Scelta Vel. 1"], [38.9, "Black-Out Scelta Lettura"], [38.9, "Black-Out Scelta Vel. 3"], [42.9, "Black-Out Scelta Vel. 1"], [42.9, "Black-Out Scelta Lettura"], [50.0, "inquinanti_co2_voc_off"]], "raw": [[22.0, "00001"], [28.9, "00000"], [31.9, "00003"], [38.9, "00000"], [42.9, "00003"]], "ip": []}""")


def _esito(g: dict, finale: int | None = None) -> str:
    g = copy.deepcopy(g)
    if finale is not None:
        g['snaps'] = {'final': [finale, True]}
    return D.valuta(_caso(g['id']), g)['esito']


def test_rilievo_controllo_dal_arrivo_del_tasto() -> None:
    """Finale 3 con la VMC a 0 fino a 42,6 per il tasto eseguito dopo la scelta: giusto (5d70857: sbagliato, DUR)."""
    assert _esito(TASTO_DOPO_LA_SCELTA) == 'giusto'


@pytest.mark.parametrize(("finale", "esito"), [(0, 'sbagliato'), (1, 'sbagliato')])
def test_controllo_altri_finali(finale: int, esito: str) -> None:
    """Il finale 0 (il tasto) e il finale 1 restano sbagliati."""
    assert _esito(TASTO_DOPO_LA_SCELTA, finale) == esito
