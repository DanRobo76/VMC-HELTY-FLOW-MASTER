"""Quattro scelte Q9 (Q9A-8, giro Q9a, regola del giro 12 con i due id): modello della Classe T
(modello_c.arrivi_tasto_latenza, _comando_prima_del_tasto, _scelta_prima_del_tempo).

Con il tempo di risposta noto a Home Assistant misurato sulla Velocita' 1 dall'App uguale al riavvio delle 34,0, letta
prima del suo arrivo (troppo corto, A27 N.B. «... PUO' ESSERE PRESA PER L'ARRIVO DI QUEL COMANDO»), il vero arrivo del
riavvio, con il tasto 1 ancora dietro di lui (la VMC li esegue in ordine), ha le letture dell'arrivo del tasto: puo'
valere come una scelta nuova (RC_latenza_tasto). Le due letture uguali (strumenti/coppie.py del giro Q9a):
- T4|CO2|s3|a2|L3.7|press|0|24.0|card_u|1|35.2|press|3|38.9|press|1|40.8 (atteso 1) e
  X|CO2|s3|a2|L6.2|press|0|24.0|card_u|1|35.2|press|1|37.7|press|3|38.9 (atteso prima solo 3), con la Velocita' 3 dall'App
  letta nell'ultimo secondo prima del tempo noto dopo l'invio del tasto (regola Q9A-6 del Registro);
- X|CO2|s3|a2|L3.7|press|0|24.0|card_u|1|35.1|press|3|38.9|press|1|41.2 (atteso 1) e
  X|CO2|s3|a2|L7.1|press|0|24.0|card_u|1|35.1|press|1|37.7|press|3|38.9 (atteso prima solo 3), con la Velocita' 3 riletta
  almeno quel tempo piu' 1 secondo dopo l'invio del tasto (regola S4-2, G12-S3).
Valgono le due (regola del giro 12, QC11 C; estensione di QC13 B come G12-S3). Le prove «rilievo» falliscono sul modello
di 5d70857 e passano dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

import copy
import json

import pytest

from .test_q1_modello_persa_dopo_la_scelta import D, _caso

RIAVVIO_LENTO = json.loads(r"""{"id": "X|CO2|s3|a2|L6.2|press|0|24.0|card_u|1|35.2|press|1|37.7|press|3|38.9", "t0": 311.05, "snaps": {"final": [1, true]}, "log": [[24.0, "speed", 0, "user", 3], [34.0, "cmd", "0000001", "ha", 0], [35.2, "cmd", "0000001", "user", 0], [37.7, "speed", 1, "user", 0], [38.9, "speed", 3, "user", 1], [40.2, "speed", 1, "cmd_ha", 3], [41.4, "speed", 1, "cmd_user", 1], [49.0, "cmd", "0000001", "ha", 1], [50.0, "cmd", "0000001", "ha", 1], [55.2, "speed", 1, "cmd_ha", 1], [56.2, "speed", 1, "cmd_ha", 1]], "seen": [[0.0, 3], [26.0, 0], [38.0, 1], [38.95, 3], [41.0, 1]], "events": [[24.0, "press", 0], [35.2, "press", 1], [37.7, "press", 1], [38.9, "press", 3]], "trig": [[18.0, "inquinanti_co2_voc_on"], [26.0, "spia_velocita_3_inquinanti_co2_voc"], [26.0, "Black-Out Scelta Vel. 1"], [26.0, "Black-Out Scelta Lettura"], [34.0, "spia_velocita_0_inquinanti_co2_voc"], [34.0, "Black-Out Scelta Vel. 1"], [35.2, "Black-Out Scelta Vel. 1"], [38.0, "Black-Out Scelta Vel. 1"], [38.95, "Black-Out Scelta Vel. 1"], [38.95, "Black-Out Scelta Lettura"], [41.0, "Black-Out Scelta Vel. 1"], [49.0, "spia_velocita_1_inquinanti_co2_voc"], [49.0, "Black-Out Scelta Vel. 1"], [50.0, "inquinanti_co2_voc_off"], [50.0, "Black-Out Scelta Vel. 1"]], "raw": [[26.0, "00000"], [38.0, "00001"], [38.95, "00003"], [41.0, "00001"]], "ip": []}""")

RIAVVIO_PIU_LENTO = json.loads(r"""{"id": "X|CO2|s3|a2|L7.1|press|0|24.0|card_u|1|35.1|press|1|37.7|press|3|38.9", "t0": 311.05, "snaps": {"final": [1, true]}, "log": [[24.0, "speed", 0, "user", 3], [34.0, "cmd", "0000001", "ha", 0], [35.1, "cmd", "0000001", "user", 0], [37.7, "speed", 1, "user", 0], [38.9, "speed", 3, "user", 1], [41.1, "speed", 1, "cmd_ha", 3], [42.2, "speed", 1, "cmd_user", 1]], "seen": [[0.0, 3], [26.0, 0], [38.0, 1], [38.95, 3], [43.95, 1]], "events": [[24.0, "press", 0], [35.1, "press", 1], [37.7, "press", 1], [38.9, "press", 3]], "trig": [[18.0, "inquinanti_co2_voc_on"], [26.0, "spia_velocita_3_inquinanti_co2_voc"], [26.0, "Black-Out Scelta Vel. 1"], [26.0, "Black-Out Scelta Lettura"], [34.0, "spia_velocita_0_inquinanti_co2_voc"], [34.0, "Black-Out Scelta Vel. 1"], [35.1, "Black-Out Scelta Vel. 1"], [38.0, "Black-Out Scelta Vel. 1"], [38.95, "Black-Out Scelta Vel. 1"], [38.95, "Black-Out Scelta Lettura"], [43.95, "Black-Out Scelta Vel. 1"], [50.0, "inquinanti_co2_voc_off"]], "raw": [[26.0, "00000"], [38.0, "00001"], [38.95, "00003"], [43.95, "00001"]], "ip": []}""")


def _esito(g: dict, finale: int | None = None) -> str:
    g = copy.deepcopy(g)
    if finale is not None:
        g['snaps'] = {'final': [finale, True]}
    return D.valuta(_caso(g['id']), g)['esito']


@pytest.mark.parametrize('grezzo', [RIAVVIO_LENTO, RIAVVIO_PIU_LENTO])
def test_rilievo_arrivo_del_riavvio_come_scelta(grezzo: dict) -> None:
    """Finale 1 (l'arrivo del riavvio preso per una scelta, come nel gemello con la Velocita' 1 dall'App vera): giusto
    (5d70857: sbagliato, atteso solo 3)."""
    assert grezzo['snaps']['final'][0] == 1
    assert _esito(grezzo) == 'giusto'


@pytest.mark.parametrize('grezzo', [RIAVVIO_LENTO, RIAVVIO_PIU_LENTO])
@pytest.mark.parametrize(('finale', 'esito'), [(3, 'giusto'), (0, 'sbagliato'), (6, 'sbagliato')])
def test_controllo_altri_finali(grezzo: dict, finale: int, esito: str) -> None:
    """La Velocita' 3 dall'App resta giusta; le altre velocita' restano sbagliate."""
    assert _esito(grezzo, finale) == esito
