"""Giro 13 (g13-mod, 22-12-2026): QF7 allo specchio (rapporto g12-f par. 4, «2 QF5 A»).

Taglio PRIMA del comando d'avvio di un'allerta che Home Assistant vede (VMC OFF-Line dal ping) solo DOPO il comando
d'avvio, con la memoria del Black-Out accesa: per Home Assistant l'allerta e' partita prima del Black-Out (situazione
di QF4), come il taglio con il comando d'avvio in viaggio (QF7). Il codice 6c7d9be fa partire il Congelamento e il
Δ Temp. (comando mandato e ripetuto, perso) e al ripristino manda la velocita' di fine allerta (QF4 A con l'allerta
ferma); il modello di 6c7d9be voleva solo QF5 B (allerta mai partita) e dava «QF5 scelta B: il codice segue la lettura
A» (220 casi su 617 della prova mirata `g13-mod-scratch/qf5`). Con la lettura C di QF7 (SCELTE) valgono tutte e due.
I grezzi sono quelli veri del simulatore (codice 6c7d9be), ridotti alle voci che il modello legge.
"""
from __future__ import annotations

import json
import os
import sys

import pytest

QUI = os.path.dirname(os.path.abspath(__file__))
VC = os.path.join(QUI, '..', 'strumenti', 'verifica_completa')
sys.path.insert(0, VC)
import conta_domande as CD  # noqa: E402
import dominio as D  # noqa: E402
import modello_f as MF  # noqa: E402
import modello_scelte as S  # noqa: E402


@pytest.fixture
def scelta(monkeypatch):
    """Cambia la lettera di una domanda solo per la prova."""
    def cambia(domanda, lettera):
        monkeypatch.setitem(S.SCELTE, domanda, dict(S.SCELTE[domanda], scelta=lettera))
    return cambia


def _v(g):
    return D.valuta(D.caso_da_id(g['id']), json.loads(json.dumps(g)))


def _per(g):
    return CD.conta_caso(D, D.caso_da_id(g['id']), json.loads(json.dumps(g)))[1]


# --------------------------------------------------------------------------------------------- grezzi ridotti
# Congelamento (avvio a 10,0, TIMING 0) con il taglio a 7,9 e la VMC OFF-Line vista a 13,0; VMC che riparte alla
# velocita' di prima (R): al ripristino (101,05) la velocita' di fine allerta (1).
CONG_R_7_9 = {"id": "F|S|CONG|s1|L3.7|D60|R|7.9",
 "ip": [[13.0, "OFF-Line"], [69.05, "ON-Line"]],
 "log": [[7.9, "power", "off", "power_off", 1], [10.0, "cmd", "0000000", "ha", 1], [14.05, "cmd", "0000000", "ha", 1], [18.1, "cmd", "0000000", "ha", 1], [22.15, "cmd", "0000000", "ha", 1], [26.2, "cmd", "0000000", "ha", 1], [30.25, "cmd", "0000000", "ha", 1], [34.3, "cmd", "0000000", "ha", 1], [38.35, "cmd", "0000000", "ha", 1], [42.4, "cmd", "0000000", "ha", 1], [67.9, "speed", 1, "power_on", 1], [101.05, "cmd", "0000001", "ha", 1], [104.75, "speed", 1, "cmd_ha", 1], [105.1, "cmd", "0000001", "ha", 1], [108.8, "speed", 1, "cmd_ha", 1]],
 "raw": [[8.95, "unavailable"], [68.95, "00001"]],
 "seen": [[0.0, 1], [8.95, 1], [68.95, 1]],
 "snaps": {"final": [1, True]}}

DELTA_V1_12_7 = {"id": "F|S|DELTA|s0|L3.7|D60|V1|12.7",
 "ip": [[23.0, "OFF-Line"], [79.05, "ON-Line"]],
 "log": [[12.7, "power", "off", "power_off", 0], [14.0, "cmd", "0000001", "ha", 0], [18.05, "cmd", "0000001", "ha", 0], [22.1, "cmd", "0000001", "ha", 0], [26.15, "cmd", "0000001", "ha", 0], [30.2, "cmd", "0000001", "ha", 0], [34.25, "cmd", "0000001", "ha", 0], [38.3, "cmd", "0000001", "ha", 0], [42.35, "cmd", "0000001", "ha", 0], [46.4, "cmd", "0000001", "ha", 0], [50.45, "cmd", "0000001", "ha", 0], [54.5, "cmd", "0000001", "ha", 0], [72.7, "speed", 0, "power_on", 0], [111.05, "cmd", "0000000", "ha", 0], [114.75, "speed", 0, "cmd_ha", 0]],
 "raw": [[13.95, "unavailable"], [73.95, "00000"]],
 "seen": [[0.0, 0], [13.95, 0], [73.95, 0]],
 "snaps": {"final": [0, True]}}

CONG_V1_4_5 = {"id": "F|S|CONG|s3|L0.5|D60|V1|4.5",
 "ip": [[13.0, "OFF-Line"], [69.05, "ON-Line"]],
 "log": [[4.5, "power", "off", "power_off", 3], [10.0, "cmd", "0000000", "ha", 3], [14.05, "cmd", "0000000", "ha", 3], [18.1, "cmd", "0000000", "ha", 3], [22.15, "cmd", "0000000", "ha", 3], [26.2, "cmd", "0000000", "ha", 3], [30.25, "cmd", "0000000", "ha", 3], [34.3, "cmd", "0000000", "ha", 3], [38.35, "cmd", "0000000", "ha", 3], [42.4, "cmd", "0000000", "ha", 3], [64.5, "speed", 1, "power_on", 3], [101.05, "cmd", "0000003", "ha", 1], [101.55, "speed", 3, "cmd_ha", 1], [105.1, "cmd", "0000003", "ha", 3], [105.6, "speed", 3, "cmd_ha", 3]],
 "raw": [[8.95, "unavailable"], [68.95, "00001"], [102.05, "00003"]],
 "seen": [[0.0, 3], [8.95, 3], [68.95, 1], [102.05, 3]],
 "snaps": {"final": [3, True]}}

DELTA_V1_9_0 = {"id": "F|S|DELTA|s0|L3.7|D60|V1|9.0",
 "ip": [[13.0, "OFF-Line"], [69.05, "ON-Line"]],
 "log": [[9.0, "power", "off", "power_off", 0], [69.0, "speed", 0, "power_on", 0]],
 "raw": [[13.95, "unavailable"], [73.95, "00000"]],
 "seen": [[0.0, 0], [13.95, 0], [73.95, 0]],
 "snaps": {"final": [0, True]}}


SPECCHIO = [CONG_R_7_9, DELTA_V1_12_7, CONG_V1_4_5]


def test_qf7_nelle_scelte_con_lettera_c():
    assert S.SCELTE['QF7']['scelta'] == 'C'
    assert 'specchio' in S.SCELTE['QF7']['motivo']


@pytest.mark.parametrize('g', SPECCHIO, ids=lambda g: g['id'])
def test_specchio_giusto_con_la_scelta(g):
    assert _v(g)['esito'] == 'giusto'


@pytest.mark.parametrize('g', SPECCHIO, ids=lambda g: g['id'])
def test_specchio_qf7_decide(g, scelta):
    per = _per(g)
    assert per['QF7'][0] == 'proposta'
    assert per['QF7'][1] == {'A': 'giusto', 'B': 'sbagliato', 'C': 'giusto'}
    scelta('QF7', 'B')
    v = _v(g)
    assert v['esito'] == 'sbagliato'
    assert v['motivi'][0].startswith('QF5 scelta B')     # come nel modello di 6c7d9be
    scelta('QF7', 'A')
    assert _v(g)['esito'] == 'giusto'


def test_congelamento_v1_era_sbagliato_con_tutte_e_due_le_letture_di_qf5():
    # VMC ripartita a Velocita' 1: prima del giro 13 nessuna lettura di QF5 dava «giusto» (VMC a 1 dal ritorno al
    # ripristino, poi la velocita' di fine allerta 3)
    assert _per(CONG_V1_4_5)['QF5'] == ('proposta', {'A': 'sbagliato', 'B': 'giusto'})


def test_offline_visto_prima_dell_avvio_non_e_toccato():
    # taglio a 9,0: Home Assistant vede la VMC OFF-Line a 13,0, prima dell'avvio del Δ Temp. (14,0): avvio durante il
    # Black-Out (QF5), nessuna QF7
    assert _v(DELTA_V1_9_0)['esito'] == 'giusto'
    assert 'QF7' not in _per(DELTA_V1_9_0)


def _fatti_bo(g):
    c = D.caso_da_id(g['id'])
    g = json.loads(json.dumps(g))
    return c, MF.FattiBO(c, g, MF.M.Fatti(g, c['s0']))


def test_condizione_del_taglio_visto_dopo_l_avvio():
    for g, t_a, t_off in ((CONG_R_7_9, 10.0, 13.0), (DELTA_V1_12_7, 14.0, 23.0), (CONG_V1_4_5, 10.0, 13.0)):
        c, B = _fatti_bo(g)
        assert B.t_ipoff == t_off and B.memoria
        Bv = MF._taglio_visto_dopo_l_avvio(c, B)
        assert Bv is not None and Bv.t_bo == t_a and B.t_bo == c['t_bo'] < t_a
    c, B = _fatti_bo(DELTA_V1_9_0)
    assert B.t_ipoff == 13.0 and MF._taglio_visto_dopo_l_avvio(c, B) is None
