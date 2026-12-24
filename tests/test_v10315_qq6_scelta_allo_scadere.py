"""Giro 26 (g26-d, 23-12-2026): domanda QQ6 della Classe Q (modello_q.prevedi, modello_scelte.SCELTE['QQ6']).

Velocita' 1 dall'App (o dal telecomando della VMC) nello stesso istante in cui scade l'attesa dell'avvio del Δ Temp.
sopra l'Umidita' (famiglia F1 di g25-d, suffisso «|delta44e»: comando dell'Umidita' a 38,0 s, oltre soglia del Δ Temp. a
40,0 s, attesa scaduta a 44,0 s): la rilettura allo scadere legge ancora la velocita' di prima, la lettura ravvicinata dopo
il comando dell'Umidita' (38,0 + 6 s) legge la Velocita' 1 nello stesso istante, prima che l'evento decida. Home
Assistant vede le stesse letture, lo stesso Registro e le stesse ore di una scelta fatta prima dello scadere e letta per
la prima volta dalla rilettura allo scadere (GEMELLO: Q|UMID|DELTA|s3|a6|L0.5|press|1|47.7, attesa scaduta a 48,0 s):
il codice fa in tutti e due la velocita' in uso (finale 1). QQ6 C: valgono tutte e due le letture (A: durante, decisioni
2 e 7; B: velocita' in uso). DOPO: la stessa scelta con gli Inquinanti sotto, letta 1 s dopo lo scadere: Home Assistant
la vede dopo, QQ6 non c'entra (durante: finale 3). Grezzi veri del simulatore sul codice 1561b0d, ridotti alle voci che il
modello legge.
"""
from __future__ import annotations

import json
import os
import sys

QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(QUI, '..', 'strumenti', 'verifica_completa'))
import dominio as D  # noqa: E402
import dominio_q as DQ  # noqa: E402
import modello as M  # noqa: E402
import modello_q as MQ  # noqa: E402
import modello_scelte as S  # noqa: E402

QQ6_UMID_S3 = json.loads(r"""{"id": "Q|UMID|DELTA|s3|a6|L0.5|press|1|44.0|delta44e", "log": [[38.0, "cmd", "0000003", "ha", 3], [38.5, "speed", 3, "cmd_ha", 3], [44.0, "speed", 1, "user", 3], [50.0, "cmd", "0000001", "ha", 1], [50.5, "speed", 1, "cmd_ha", 1], [54.05, "cmd", "0000001", "ha", 1], [54.55, "speed", 1, "cmd_ha", 1], [82.0, "cmd", "0000001", "ha", 1], [82.5, "speed", 1, "cmd_ha", 1], [86.05, "cmd", "0000001", "ha", 1], [86.55, "speed", 1, "cmd_ha", 1], [142.0, "cmd", "0000001", "ha", 1], [142.5, "speed", 1, "cmd_ha", 1]], "raw": [[44.0, "00001"]], "seen": [[0.0, 3], [44.0, 1]], "snaps": {"s2_on": [1, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "No", "delta": "Si", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento)", "ip": "ON-Line"}], "s1_on": [1, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "No", "delta": "Si", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento)", "ip": "ON-Line"}], "s2_off": [1, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento)", "ip": "ON-Line"}], "s1_off": [1, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento)", "ip": "ON-Line"}], "final": [1, true]}}""")

QQ6_UMID_S0 = json.loads(r"""{"id": "Q|UMID|DELTA|s0|a6|L3.7|press|1|44.0|delta44e", "log": [[38.0, "cmd", "0000006", "ha", 0], [41.7, "speed", 6, "cmd_ha", 0], [44.0, "speed", 1, "user", 6], [44.0, "cmd", "0000001", "ha", 1], [47.7, "speed", 1, "cmd_ha", 1], [48.05, "cmd", "0000001", "ha", 1], [51.75, "speed", 1, "cmd_ha", 1], [82.0, "cmd", "0000001", "ha", 1], [85.7, "speed", 1, "cmd_ha", 1], [86.05, "cmd", "0000001", "ha", 1], [89.75, "speed", 1, "cmd_ha", 1], [142.0, "cmd", "0000001", "ha", 1], [145.7, "speed", 1, "cmd_ha", 1]], "raw": [[42.0, "00006"], [44.0, "00001"]], "seen": [[0.0, 0], [42.0, 6], [44.0, 1]], "snaps": {"s2_on": [1, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "No", "delta": "Si", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento)", "ip": "ON-Line"}], "s1_on": [1, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "No", "delta": "Si", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento)", "ip": "ON-Line"}], "s2_off": [1, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento)", "ip": "ON-Line"}], "s1_off": [1, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento)", "ip": "ON-Line"}], "final": [1, true]}}""")

GEMELLO = json.loads(r"""{"id": "Q|UMID|DELTA|s3|a6|L0.5|press|1|47.7", "log": [[38.0, "cmd", "0000003", "ha", 3], [38.5, "speed", 3, "cmd_ha", 3], [47.7, "speed", 1, "user", 3], [50.0, "cmd", "0000001", "ha", 1], [50.5, "speed", 1, "cmd_ha", 1], [54.05, "cmd", "0000001", "ha", 1], [54.55, "speed", 1, "cmd_ha", 1], [86.0, "cmd", "0000001", "ha", 1], [86.5, "speed", 1, "cmd_ha", 1], [90.05, "cmd", "0000001", "ha", 1], [90.55, "speed", 1, "cmd_ha", 1], [146.0, "cmd", "0000001", "ha", 1], [146.5, "speed", 1, "cmd_ha", 1]], "raw": [[48.0, "00001"]], "seen": [[0.0, 3], [48.0, 1]], "snaps": {"s2_on": [1, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "No", "delta": "Si", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento)", "ip": "ON-Line"}], "s1_on": [1, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "No", "delta": "Si", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento)", "ip": "ON-Line"}], "s2_off": [1, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento)", "ip": "ON-Line"}], "s1_off": [1, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento)", "ip": "ON-Line"}], "final": [1, true]}}""")

DOPO = json.loads(r"""{"id": "Q|CO2|DELTA|s3|a2|L0.5|press|1|24.0|delta24e", "log": [[24.0, "speed", 1, "user", 3], [24.0, "cmd", "0000001", "ha", 1], [24.5, "speed", 1, "cmd_ha", 1], [29.0, "cmd", "0000001", "ha", 1], [29.5, "speed", 1, "cmd_ha", 1], [62.0, "cmd", "0000003", "ha", 1], [62.5, "speed", 3, "cmd_ha", 1], [70.0, "cmd", "0000003", "ha", 3], [70.5, "speed", 3, "cmd_ha", 3], [102.0, "cmd", "0000003", "ha", 3], [102.5, "speed", 3, "cmd_ha", 3]], "raw": [[25.0, "00001"], [63.0, "00003"]], "seen": [[0.0, 3], [25.0, 1], [63.0, 3]], "snaps": {"s2_on": [1, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "Si", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s1_on": [1, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "Si", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s2_off": [1, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s1_off": [3, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento)", "ip": "ON-Line"}], "final": [3, true]}}""")


def _caso_f1(id_caso):
    """Caso della famiglia F1 di g25-d (g25-d-scratch/strumenti/g25d_fam.py): Δ Temp. oltre soglia 2 s dopo il comando
    d'avvio della prima allerta, suffisso «|delta44e» (Umidita') o «|delta24e» (Inquinanti CO2)."""
    p = id_caso.split('|')
    A1, A2, s0, L, f, c, t_c = p[1], p[2], int(p[3][1:]), float(p[5][1:]), p[6], int(p[7]), float(p[8])
    t1_on, t1a = DQ.tempi(A1, A2)[:2]
    t2_on = round(t1a + 2.0, 1)
    t2a = t2_on + M.T_ON[A2]
    t2_off = round(t2a + DQ.DOPO_A2 + DQ.T_MEM[A2], 1)
    t2e = t2_off + M.T_OFF[A2]
    t1_off = round(t2e + DQ.DOPO_FINE2, 1)
    x = dict(classe='Q', A=A1, A2=A2, s0=s0, avvio=DQ._avvio(A1, A2), L=L, punto=p[9], t_on=t1_on, t_off=t1_off,
             t2_on=t2_on, t2_off=t2_off, src=f, c=c, t_c=t_c, n=-1, id=id_caso)
    x['end'] = round(t1_off + M.T_OFF[A1] + DQ.DOPO + DQ.CODA, 1)
    return x


def _valuta(g):
    x = _caso_f1(g['id']) if g['id'].endswith(('delta44e', 'delta24e')) else D.caso_da_id(g['id'])
    return MQ.valuta(x, g)


def test_qq6_nelle_scelte_e_nelle_domande():
    assert 'QQ6' in MQ.DOMANDE and 'RQ_qq6' in MQ.REGOLE_Q
    s = S.SCELTE['QQ6']
    assert s['scelta'] == 'C' and s['principale'] == 'A' and s['etichette'] == {'QQ6': 'B'}
    assert set(s['opzioni']) == {'A', 'B', 'C'} and s['stato'] == S.DECISO_QQ6


def test_qq6_scelta_letta_nello_stesso_istante_dello_scadere(monkeypatch):
    for g, fine in ((QQ6_UMID_S3, 3), (QQ6_UMID_S0, 0)):
        x = _caso_f1(g['id'])
        assert MQ.tempi(x)[1] == x['t_c'] == 44.0 and g['snaps']['final'][0] == 1
        F = M.Fatti(g, x['s0'])
        assert F.lettura(x['t_c'], 1) == 44.0                  # letta per la prima volta nello stesso istante
        alts = MQ.prevedi(x, F)
        fasi = {a['nome'].split(':')[0]: a for a in alts if ':presa:' in a['nome']}
        assert set(fasi) == {'attesa_avvio', 'durante'}
        assert all(not e.startswith('QQ6') for a in alts if ':persa:' in a['nome'] for e in a['amb'])
        assert fasi['attesa_avvio']['finale'] == 1 and 'QQ6=B/C' in fasi['attesa_avvio']['amb']
        assert fasi['durante']['finale'] == fine and 'QQ6=A/C' in fasi['durante']['amb']
        assert _valuta(g) == dict(esito='giusto', motivi=[], istanti_diversi=0)
    monkeypatch.setitem(S.SCELTE['QQ6'], 'scelta', 'A')
    for g in (QQ6_UMID_S3, QQ6_UMID_S0):
        v = _valuta(g)
        assert v['esito'] == 'sbagliato' and v['motivi'][0].startswith('QQ6 scelta A')
    monkeypatch.setitem(S.SCELTE['QQ6'], 'scelta', 'B')
    for g in (QQ6_UMID_S3, QQ6_UMID_S0):
        assert _valuta(g)['esito'] == 'giusto'


def test_qq6_gemello_e_scelta_letta_dopo():
    # la scelta fatta prima dello scadere e letta dalla rilettura allo scadere: velocita' in uso, senza QQ6
    x = D.caso_da_id(GEMELLO['id'])
    assert MQ.tempi(x)[1] == 48.0 and x['t_c'] == 47.7 and GEMELLO['snaps']['final'][0] == 1
    assert M.Fatti(GEMELLO, 3).lettura(47.7, 1) == 48.0
    assert all(not e.startswith('QQ6') for a in MQ.prevedi(x, M.Fatti(GEMELLO, 3)) for e in a['amb'])
    assert _valuta(GEMELLO) == dict(esito='giusto', motivi=[], istanti_diversi=0)
    # la stessa scelta nello stesso istante dello scadere, letta 1 s dopo: durante, senza QQ6
    x = _caso_f1(DOPO['id'])
    F = M.Fatti(DOPO, 3)
    assert MQ.tempi(x)[1] == x['t_c'] == 24.0 and F.lettura(24.0, 1) == 25.0 and DOPO['snaps']['final'][0] == 3
    alts = MQ.prevedi(x, F)
    assert all(not e.startswith('QQ6') for a in alts for e in a['amb'])
    assert {a['nome'].split(':')[0] for a in alts} == {'durante'}
    assert _valuta(DOPO) == dict(esito='giusto', motivi=[], istanti_diversi=0)
