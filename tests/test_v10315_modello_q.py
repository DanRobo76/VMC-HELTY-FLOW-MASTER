"""Giro 20 (g20-q, 22-12-2026): Classe Q del controllo completo, due allerte e una scelta durante la seconda.

La situazione di S1 della simulazione completa (Umidita' partita da 0, Δ Temp. sopra, velocita' di avvio scelta dall'App
durante il Δ Temp.: a fine Umidita' la VMC deve tornare a 0, A21 «LA STESSA VELOCITA' DI AVVIO NON CAMBIA NULLA», A27
«FANNO ECCEZIONE CONGELAMENTO E Δ TEMP., CHE IMPONGONO COMUNQUE LA LORO VELOCITA'») non era nel controllo completo: la
Classe B ha due allerte senza scelte, le Classi A e C una sola allerta. Qui: il dominio (dominio_q.py: 6 coppie, s0,
VMC, fonte, velocita', 21 istanti intorno a ogni punto di A2 = 17.472 casi), il modello (modello_q.py, regole cella per
cella e domande QQ1-QQ4 in modello_scelte.SCELTE) e i grezzi veri del simulatore (codice ad45ef2), ridotti alle voci che
il modello legge:
- S1_UMID_DELTA: S1 con la VMC lenta, App Velocita' Notturna (velocita' di avvio) 6 s dopo il Δ Temp.: giusto; con la
  fine di S1 prima della correzione del giro 19 (Velocita' 1 del Δ Temp.) il modello dice «sbagliato»;
- DQ1_CO2_DELTA: difetto del codice trovato dalla classe (rapporto g20-q): Inquinanti partiti dalla Velocita' 3, Velocita'
  0 nella finestra Telecomando 0,2 s prima del comando d'avvio del Δ Temp.: a fine Δ Temp. la VMC torna a 0, 8 s dopo
  gli Inquinanti la riportano a 3 (non a 1, A27) e a fine Inquinanti resta 3 invece di 0 (decisione 1, E6);
- QQ2_CO2_CONG: Inquinanti partiti da 0, Velocita' 1 nella finestra Telecomando 1 s dopo il ripristino di fine
  Congelamento non ancora letto: QQ2 A (la Velocita' 1 resta a fine Inquinanti) giusto, con QQ2 B sbagliato;
- QQ1_UMID_CO2: Umidita' partita da 0, Inquinanti sopra, Velocita' 0 durante gli Inquinanti: riavvio a 1 dopo 8 s (QQ3
  A), a fine Inquinanti 0 e l'Umidita' riparte alla velocita' di avvio dopo 4 s (QQ1 A), a fine Umidita' 0;
- QQ4_UMID_CONG: Umidita' partita dalla Velocita' 3, Velocita' 0 nella finestra Telecomando durante il Congelamento, letta
  prima del suo comando: il codice applica C6 (a fine Umidita' la Velocita' 3), giusto con QQ4 A, sbagliato con QQ4 B;
- QQ4B_UMID_CONG: lo stesso con la VMC lenta e il comando del Congelamento in volo (difetto DQ3): il codice finisce a 0,
  come la lettura B (A21 N.B.), con la A sbagliato;
- DQ3_UMID_CONG: lo stesso 0,2 s dopo: la VMC va a 0 prima della fine dell'Umidita', sbagliato con le due letture.
"""
from __future__ import annotations

import copy
import json
import os
import sys

import pytest

QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(QUI, '..', 'strumenti', 'verifica_completa'))
import dominio as D  # noqa: E402
import dominio_q as DQ  # noqa: E402
import matrice  # noqa: E402
import modello_q as MQ  # noqa: E402
import modello_scelte as S  # noqa: E402

S1_UMID_DELTA = json.loads(r"""{"id": "Q|UMID|DELTA|s0|a6|L3.7|press|6|54.0", "log": [[38.0, "cmd", "0000006", "ha", 0], [41.7, "speed", 6, "cmd_ha", 0], [48.0, "cmd", "0000001", "ha", 6], [51.7, "speed", 1, "cmd_ha", 6], [54.0, "speed", 6, "user", 1], [58.0, "cmd", "0000001", "ha", 6], [61.7, "speed", 1, "cmd_ha", 6], [66.0, "cmd", "0000001", "ha", 1], [69.7, "speed", 1, "cmd_ha", 1], [86.0, "cmd", "0000006", "ha", 1], [89.7, "speed", 6, "cmd_ha", 1], [146.0, "cmd", "0000000", "ha", 6], [149.7, "speed", 0, "cmd_ha", 6]], "raw": [[42.0, "00006"], [52.0, "00001"], [54.0, "00006"], [62.0, "00001"], [90.0, "00006"], [150.0, "00000"]], "seen": [[0.0, 0], [42.0, 6], [52.0, 1], [54.0, 6], [62.0, 1], [90.0, 6], [150.0, 0]], "snaps": {"s2_on": [1, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "No", "delta": "Si"}], "s1_on": [1, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "No", "delta": "Si"}], "s2_off": [1, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "No", "delta": "No"}], "s1_off": [6, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No"}], "final": [0, true]}}""")

DQ1_CO2_DELTA = json.loads(r"""{"id": "Q|CO2|DELTA|s3|a2|L0.5|card_u|0|27.8", "log": [[27.8, "cmd", "0000000", "user", 3], [28.3, "speed", 0, "cmd_user", 3], [30.0, "cmd", "0000001", "ha", 0], [30.5, "speed", 1, "cmd_ha", 0], [35.0, "cmd", "0000001", "ha", 1], [35.5, "speed", 1, "cmd_ha", 1], [66.0, "cmd", "0000000", "ha", 1], [66.5, "speed", 0, "cmd_ha", 1], [74.0, "cmd", "0000003", "ha", 0], [74.5, "speed", 3, "cmd_ha", 0], [106.0, "cmd", "0000003", "ha", 3], [106.5, "speed", 3, "cmd_ha", 3]], "raw": [[28.95, "00000"], [31.0, "00001"], [67.0, "00000"], [75.0, "00003"]], "seen": [[0.0, 3], [28.95, 0], [31.0, 1], [67.0, 0], [75.0, 3]], "snaps": {"s2_on": [1, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "Si"}], "s1_on": [1, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "Si"}], "s2_off": [1, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No"}], "s1_off": [3, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No"}], "final": [3, true]}}""")

QQ2_CO2_CONG = json.loads(r"""{"id": "Q|CO2|CONG|s0|a2|L0.5|card_u|1|55.0", "log": [[18.0, "cmd", "0000001", "ha", 0], [18.5, "speed", 1, "cmd_ha", 0], [24.0, "cmd", "0000000", "ha", 1], [24.5, "speed", 0, "cmd_ha", 1], [54.0, "cmd", "0000001", "ha", 0], [54.5, "speed", 1, "cmd_ha", 0], [55.0, "cmd", "0000001", "user", 1], [55.5, "speed", 1, "cmd_user", 1], [62.0, "cmd", "0000001", "ha", 1], [62.5, "speed", 1, "cmd_ha", 1], [66.05, "cmd", "0000001", "ha", 1], [66.55, "speed", 1, "cmd_ha", 1], [94.0, "cmd", "0000001", "ha", 1], [94.5, "speed", 1, "cmd_ha", 1]], "raw": [[18.95, "00001"], [25.0, "00000"], [55.0, "00001"]], "seen": [[0.0, 0], [18.95, 1], [25.0, 0], [55.0, 1]], "snaps": {"s2_on": [0, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "Si", "delta": "-"}], "s1_on": [0, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "Si", "delta": "-"}], "s2_off": [1, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No"}], "s1_off": [1, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No"}], "final": [1, true]}}""")

QQ1_UMID_CO2 = json.loads(r"""{"id": "Q|UMID|CO2|s0|a6|L0.5|card_u|0|52.1", "log": [[38.0, "cmd", "0000006", "ha", 0], [38.5, "speed", 6, "cmd_ha", 0], [52.1, "cmd", "0000000", "user", 6], [52.6, "speed", 0, "cmd_user", 6], [61.95, "cmd", "0000001", "ha", 0], [62.45, "speed", 1, "cmd_ha", 0], [70.95, "cmd", "0000001", "ha", 1], [71.45, "speed", 1, "cmd_ha", 1], [98.0, "cmd", "0000000", "ha", 1], [98.5, "speed", 0, "cmd_ha", 1], [102.95, "cmd", "0000006", "ha", 0], [103.45, "speed", 6, "cmd_ha", 0], [158.0, "cmd", "0000000", "ha", 6], [158.5, "speed", 0, "cmd_ha", 6]], "raw": [[38.95, "00006"], [53.95, "00000"], [62.95, "00001"], [98.95, "00000"], [103.95, "00006"], [158.95, "00000"]], "seen": [[0.0, 0], [38.95, 6], [53.95, 0], [62.95, 1], [98.95, 0], [103.95, 6], [158.95, 0]], "snaps": {"s2_on": [1, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "No", "delta": "No"}], "s1_on": [1, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "No", "delta": "No"}], "s2_off": [1, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "No", "delta": "No"}], "s1_off": [6, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No"}], "final": [0, true]}}""")

QQ4_UMID_CONG = json.loads(r"""{"id": "Q|UMID|CONG|s3|a6|L0.5|card_u|0|44.0", "log": [[38.0, "cmd", "0000003", "ha", 3], [38.5, "speed", 3, "cmd_ha", 3], [44.0, "cmd", "0000000", "user", 3], [44.0, "cmd", "0000000", "ha", 3], [44.5, "speed", 0, "cmd_user", 3], [44.5, "speed", 0, "cmd_ha", 0], [74.0, "cmd", "0000003", "ha", 0], [74.5, "speed", 3, "cmd_ha", 0], [134.0, "cmd", "0000003", "ha", 3], [134.5, "speed", 3, "cmd_ha", 3]], "raw": [[45.0, "00000"], [75.0, "00003"]], "seen": [[0.0, 3], [45.0, 0], [75.0, 3]], "snaps": {"s1_on": [0, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "Si", "delta": "-"}], "s2_on": [0, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "Si", "delta": "-"}], "s2_off": [3, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "No", "delta": "No"}], "s1_off": [3, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No"}], "final": [3, true]}}""")

QQ4B_UMID_CONG = json.loads(r"""{"id": "Q|UMID|CONG|s3|a6|L3.7|card_u|0|44.5", "log": [[38.0, "cmd", "0000003", "ha", 3], [41.7, "speed", 3, "cmd_ha", 3], [44.0, "cmd", "0000000", "ha", 3], [44.5, "cmd", "0000000", "user", 3], [47.7, "speed", 0, "cmd_ha", 3], [48.2, "speed", 0, "cmd_user", 0], [74.0, "cmd", "0000003", "ha", 0], [74.5, "cmd", "0000000", "ha", 0], [77.7, "speed", 3, "cmd_ha", 0], [78.05, "cmd", "0000003", "ha", 3], [78.2, "speed", 0, "cmd_ha", 3], [81.75, "speed", 3, "cmd_ha", 0], [89.55, "cmd", "0000000", "ha", 3], [93.25, "speed", 0, "cmd_ha", 3], [97.55, "cmd", "0000000", "ha", 0], [101.25, "speed", 0, "cmd_ha", 0], [134.0, "cmd", "0000000", "ha", 0], [137.7, "speed", 0, "cmd_ha", 0]], "raw": [[48.0, "00000"], [82.05, "00003"], [93.55, "00000"]], "seen": [[0.0, 3], [48.0, 0], [82.05, 3], [93.55, 0]], "snaps": {"s1_on": [0, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "Si", "delta": "-"}], "s2_on": [0, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "Si", "delta": "-"}], "s2_off": [0, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "No", "delta": "No"}], "s1_off": [0, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No"}], "final": [0, true]}}""")

DQ3_UMID_CONG = json.loads(r"""{"id": "Q|UMID|CONG|s3|a6|L3.7|card_u|0|44.7", "log": [[38.0, "cmd", "0000003", "ha", 3], [41.7, "speed", 3, "cmd_ha", 3], [44.0, "cmd", "0000000", "ha", 3], [44.7, "cmd", "0000000", "user", 3], [47.7, "speed", 0, "cmd_ha", 3], [48.4, "speed", 0, "cmd_user", 0], [74.0, "cmd", "0000003", "ha", 0], [74.7, "cmd", "0000000", "ha", 0], [77.7, "speed", 3, "cmd_ha", 0], [78.4, "speed", 0, "cmd_ha", 3], [82.7, "cmd", "0000000", "ha", 0], [86.4, "speed", 0, "cmd_ha", 0], [134.0, "cmd", "0000000", "ha", 0], [137.7, "speed", 0, "cmd_ha", 0]], "raw": [[48.0, "00000"], [77.7, "00003"], [78.7, "00000"]], "seen": [[0.0, 3], [48.0, 0], [77.7, 3], [78.7, 0]], "snaps": {"s1_on": [0, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "Si", "delta": "-"}], "s2_on": [0, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "Si", "delta": "-"}], "s2_off": [0, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "No", "delta": "No"}], "s1_off": [0, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No"}], "final": [0, true]}}""")


def _valuta(g):
    return D.valuta(D.caso_da_id(g['id']), g)


def test_dominio_conti_e_indici():
    assert 'Q' in D.CLASSI and D.CLASSI['Q'] == DQ.DESCRIZIONE
    assert D.conta('Q') == DQ.conta() == 17472
    per_coppia = {k: len(DQ._istanti(*k)) for k in DQ.COPPIE}
    assert per_coppia == {('UMID', 'CONG'): 63, ('UMID', 'DELTA'): 105, ('UMID', 'CO2'): 105, ('UMID', 'PDR'): 105,
                          ('CO2', 'CONG'): 63, ('CO2', 'DELTA'): 105}
    assert sum(per_coppia.values()) * 2 * 2 * 2 * 4 == 17472
    visti, sotto = set(), set()
    for i in list(range(0, DQ.conta(), 97)) + [DQ.conta() - 1]:
        c = DQ.caso(i)
        assert D.indice(c['id']) == i and D.caso_da_id(c['id']) == c and c['n'] == i
        visti.add(c['id'])
        sotto.add(D.sottoclasse(c))
    assert len(visti) == len(range(0, DQ.conta(), 97)) + 1
    assert len({DQ.sottoclasse(c) for c in DQ.elenca()}) == 26
    assert [c['id'] for c in D.elenca('Q', 100, 103)] == [DQ.caso(i)['id'] for i in range(100, 103)]
    with pytest.raises(KeyError):
        D.caso_da_id('Q|UMID|DELTA|s0|a6|L3.7|press|6|70.0')     # fuori dalle finestre


def test_tempi_e_scenario():
    assert DQ.tempi('UMID', 'DELTA') == (10.0, 38.0, 44.0, 48.0, 82.0, 86.0, 118.0, 146.0)
    assert DQ.punti('UMID', 'DELTA') == [('avvio2', 48.0), ('durante2', 54.0), ('memoria2', 78.0), ('rientro2', 82.0),
                                         ('fine2', 86.0)]
    assert DQ.punti('CO2', 'CONG') == [('avvio2', 24.0), ('durante2', 30.0), ('fine2', 54.0)]
    c = D.caso_da_id('Q|UMID|DELTA|s0|a6|L3.7|press|6|54.0')
    sc = D.scenario(c)
    assert sc['setup'][-2:] == [['select', DQ.S_UMID, 'Notturna'], ['press', 0]]
    assert sc['timeline'] == [[10.0, ['env', {'ui': 80.0}]], [44.0, ['env', {'te': -5.0}]], [54.0, ['press', 6]],
                              [82.0, ['env', {'te': 10.0}]], [118.0, ['env', {'ui': 50.0}]]]
    assert [x[1] for x in sc['checks']] == ['s2_on', 's1_on', 's2_off', 's1_off'] and sc['end'] == 183.0
    assert D.sottoclasse(c) == 'Q/UMID+DELTA/durante2'


def test_matrice_con_la_classe_q():
    m, p, tot = matrice.costruisci(dict(matrice.PREDEFINITI, dominio='dominio', classi={'Q': 1}))
    assert tot == {'Q': 17472} and len(m) == 1 and m[0]['classe'] == 'Q'


def test_domande_qq_nelle_scelte():
    for q in ('QQ1', 'QQ2', 'QQ3', 'QQ4'):
        assert q in MQ.DOMANDE
        s = S.SCELTE[q]
        assert s['scelta'] == 'A' and s['principale'] == 'A' and s['etichette'] == {q: 'B'}
        assert set(s['opzioni']) == {'A', 'B'} and s['stato'] == S.PROPOSTA


def test_s1_giusto_e_la_fine_di_s1_sbagliata():
    assert _valuta(S1_UMID_DELTA) == dict(esito='giusto', motivi=[], istanti_diversi=0)
    g = copy.deepcopy(S1_UMID_DELTA)
    g['snaps']['final'] = [1, True]          # la fine di S1 prima del giro 19: la Velocita' 1 del Δ Temp.
    v = _valuta(g)
    assert v['esito'] == 'sbagliato' and v['motivi'][0].startswith("FIN: velocita' finale 1, attesa 0")


def test_dq1_difetto_del_codice():
    v = _valuta(DQ1_CO2_DELTA)
    assert v['esito'] == 'sbagliato'
    assert v['motivi'][0].startswith("FIN: velocita' finale 3, attesa 0")
    assert v['motivi'][1].startswith('V1: VMC a 3 prima del rientro di A1, attesa 1')


def test_qq2_lettura_a_giusta_b_sbagliata(monkeypatch):
    assert _valuta(QQ2_CO2_CONG)['esito'] == 'giusto'
    monkeypatch.setitem(S.SCELTE['QQ2'], 'scelta', 'B')
    v = _valuta(QQ2_CO2_CONG)
    assert v['esito'] == 'sbagliato' and v['motivi'][0].startswith('QQ2 scelta B')


def test_qq1_qq3_lettura_a(monkeypatch):
    assert _valuta(QQ1_UMID_CO2)['esito'] == 'giusto'
    for q in ('QQ1', 'QQ3'):
        monkeypatch.setitem(S.SCELTE[q], 'scelta', 'B')
        v = _valuta(QQ1_UMID_CO2)
        assert v['esito'] == 'sbagliato' and v['motivi'][0].startswith(f'{q} scelta B')
        monkeypatch.setitem(S.SCELTE[q], 'scelta', 'A')


def test_qq4_e_dq3(monkeypatch):
    assert _valuta(QQ4_UMID_CONG)['esito'] == 'giusto'
    v = _valuta(QQ4B_UMID_CONG)
    assert v['esito'] == 'sbagliato' and v['motivi'][0].startswith('QQ4 scelta A')
    v = _valuta(DQ3_UMID_CONG)
    assert v['esito'] == 'sbagliato' and v['motivi'][0].startswith("FIN: velocita' finale 0, attesa 3")
    monkeypatch.setitem(S.SCELTE['QQ4'], 'scelta', 'B')
    v = _valuta(QQ4_UMID_CONG)
    assert v['esito'] == 'sbagliato' and v['motivi'][0].startswith('QQ4 scelta B')
    assert _valuta(QQ4B_UMID_CONG)['esito'] == 'giusto'
    assert _valuta(DQ3_UMID_CONG)['esito'] == 'sbagliato'
