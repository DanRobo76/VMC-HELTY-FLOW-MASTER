"""Giro 15 (g15-mce, 22-12-2026): modello della Classe E (punti del rapporto g14-e par. 6) e i 68 casi «scelta in
viaggio» dell'Umidita' dopo il Black-Out (rapporto g14-fc par. 5.2 e 6).

1. QE6/QE8 nello stesso istante (modello_e._qe6): scelta dall'App letta nello stesso istante (nel grezzo) della fine di
   un Congelamento con la fascia finita durante l'allerta (E|CONG|ON|F|s0|f1|L0.5|press|3|278.0: fine a 279,0 s, lettura
   a 279,0 s; nella traccia del simulatore la lettura e' a 278,999999 s): Home Assistant puo' averla letta prima o dopo
   la fine, valgono QE6 e QE8. Sul modello della base 027095c era solo QE6: con QE8 = B il caso restava sbagliato.
   La lettura dopo la fine (E|CONG|ON|F|s0|f1|L0.5|press|1|279.0, letta a 282,0 s) resta solo QE6.
2. Lim. Δ PdR con la fascia finita durante l'allerta (modello_e._finali_scelta): la scelta nello stesso decimo
   dell'uscita (E|PDR|ON|F|s0|f1|L0.5|press|5|242.0, uscita a 242,0 s, codice di prima del giro 14 con la lettura B)
   vale con tutte e due le letture (decisioni 7 e 10); sulla base era sbagliata per QE4. Una scelta prima (0,1 s o piu')
   resta «PRIMA DELL'USCITA» (QE4): la tolleranza E_SCELTA «entro la latenza della VMC» qui non vale.
3. I 68 F|C|UMID «scelta in viaggio» (es. F|C|UMID|s2|L0.5|D10|V1|press|3|112.1, grezzo vero del codice 027095c): il
   modello ammette gia' il ripristino seguito dalla scelta (A27 N.B.) e vuole a fine Umidita' la velocita' scelta (A21
   «LA NUOVA VELOCITA' VIENE MEMORIZZATA DOPO 4 SECONDI E MANTENUTA A FINE UMIDITA'»): il grezzo del codice (a fine
   Umidita' torna la velocita' di prima) e' sbagliato, lo stesso grezzo senza quel comando di fine e' giusto. E' un
   difetto del codice, non un limite del modello (stessa cosa con il tasto della finestra Telecomando).
4. Motivi di SCELTE: QC9 non dice piu' «come QC7 e QC8» (QC8 e' A dal giro 12); QE4, QE6 e QE8 hanno i conti del giro 14.
I grezzi sono quelli veri del simulatore, ridotti alle voci che il modello legge.
"""
from __future__ import annotations

import copy
import os
import sys

import pytest

QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(QUI, '..', 'strumenti', 'verifica_completa'))
import dominio as D  # noqa: E402
import modello_scelte as S  # noqa: E402

CONG_LETTA_ALLA_FINE = {"id": "E|CONG|ON|F|s0|f1|L0.5|press|3|278.0",
 "t0": 361.000001,
 "ip": [],
 "log": [[127.26, "cmd", "0000001", "ha", 0], [127.76, "speed", 1, "cmd_ha", 0], [229.0, "cmd", "0000000", "ha", 1], [229.5, "speed", 0, "cmd_ha", 1], [278.0, "speed", 3, "user", 0], [279.0, "cmd", "0000000", "ha", 3], [279.5, "speed", 0, "cmd_ha", 3], [286.05, "cmd", "0000000", "ha", 0], [286.55, "speed", 0, "cmd_ha", 0], [287.0, "cmd", "0000003", "ha", 0], [287.5, "speed", 3, "cmd_ha", 0]],
 "raw": [[128.26, "00001"], [230.0, "00000"], [279.0, "00003"], [280.0, "00000"], [288.0, "00003"]],
 "seen": [[0.0, 0], [128.26, 1], [230.0, 0], [279.0, 3], [280.0, 0], [288.0, 3]],
 "snaps": {"final": [3, True]}}

CONG_LETTA_DOPO_LA_FINE = {"id": "E|CONG|ON|F|s0|f1|L0.5|press|1|279.0",
 "t0": 361.000001,
 "ip": [],
 "log": [[127.26, "cmd", "0000001", "ha", 0], [127.76, "speed", 1, "cmd_ha", 0], [229.0, "cmd", "0000000", "ha", 1], [229.5, "speed", 0, "cmd_ha", 1], [279.0, "speed", 1, "user", 0], [282.0, "cmd", "0000000", "ha", 1], [282.5, "speed", 0, "cmd_ha", 1], [290.0, "cmd", "0000001", "ha", 0], [290.5, "speed", 1, "cmd_ha", 0]],
 "raw": [[128.26, "00001"], [230.0, "00000"], [282.0, "00001"], [283.0, "00000"], [291.0, "00001"]],
 "seen": [[0.0, 0], [128.26, 1], [230.0, 0], [282.0, 1], [283.0, 0], [291.0, 1]],
 "snaps": {"final": [1, True]}}

PDR_STESSO_DECIMO = {"id": "E|PDR|ON|F|s0|f1|L0.5|press|5|242.0",
 "t0": 361.000001,
 "ip": [],
 "log": [[127.26, "cmd", "0000001", "ha", 0], [127.76, "speed", 1, "cmd_ha", 0], [229.0, "cmd", "0000000", "ha", 1], [229.5, "speed", 0, "cmd_ha", 1], [242.0, "speed", 5, "user", 0], [242.26, "cmd", "0000000", "ha", 5], [242.76, "speed", 0, "cmd_ha", 5], [278.31, "cmd", "0000000", "ha", 0], [278.81, "speed", 0, "cmd_ha", 0], [295.0, "cmd", "0000005", "ha", 0], [295.5, "speed", 5, "cmd_ha", 0]],
 "raw": [[128.26, "00001"], [230.0, "00000"], [242.26, "00005"], [243.26, "00000"], [296.0, "00005"]],
 "seen": [[0.0, 0], [128.26, 1], [230.0, 0], [242.26, 5], [243.26, 0], [296.0, 5]],
 "snaps": {"final": [5, True]}}

UMID_APP_3 = {"id": "F|C|UMID|s2|L0.5|D10|V1|press|3|112.1",
 "t0": 311.05,
 "ip": [[73.0, "OFF-Line"], [79.05, "ON-Line"]],
 "log": [[38.0, "cmd", "0000002", "ha", 2], [38.5, "speed", 2, "cmd_ha", 2], [60.0, "power", "off", "power_off", 2], [70.0, "speed", 1, "power_on", 2], [111.05, "cmd", "0000002", "ha", 1], [111.55, "speed", 2, "cmd_ha", 1], [112.1, "speed", 3, "user", 2], [218.0, "cmd", "0000002", "ha", 3], [218.5, "speed", 2, "cmd_ha", 3]],
 "raw": [[63.95, "unavailable"], [73.95, "00001"], [112.05, "00002"], [112.1, "00003"], [218.95, "00002"]],
 "seen": [[0.0, 2], [63.95, 2], [73.95, 1], [112.05, 2], [112.1, 3], [218.95, 2]],
 "snaps": {"final": [2, True]}}

UMID_TASTO_3 = {"id": "F|C|UMID|s5|L3.7|D60|V1|card_u|3|161.4",
 "t0": 311.05,
 "ip": [[73.0, "OFF-Line"], [129.05, "ON-Line"]],
 "log": [[38.0, "cmd", "0000005", "ha", 5], [41.7, "speed", 5, "cmd_ha", 5], [60.0, "power", "off", "power_off", 5], [120.0, "speed", 1, "power_on", 5], [161.05, "cmd", "0000005", "ha", 1], [161.4, "cmd", "0000003", "user", 1], [164.75, "speed", 5, "cmd_ha", 1], [165.1, "speed", 3, "cmd_user", 5], [218.0, "cmd", "0000005", "ha", 3], [221.7, "speed", 5, "cmd_ha", 3]],
 "raw": [[63.95, "unavailable"], [123.95, "00001"], [165.05, "00005"], [166.05, "00003"], [222.0, "00005"]],
 "seen": [[0.0, 5], [63.95, 5], [123.95, 1], [165.05, 5], [166.05, 3], [222.0, 5]],
 "snaps": {"final": [5, True]}}


def _v(g):
    return D.valuta(D.caso_da_id(g['id']), copy.deepcopy(g))


def _come_il_foglio(g):
    """Lo stesso grezzo senza il comando di fine Umidita' che rimette la velocita' di prima (e la sua lettura): la VMC
    resta alla velocita' scelta, memorizzata e mantenuta a fine Umidita' (A21)."""
    g = copy.deepcopy(g)
    t = max(e[0] for e in g['log'] if e[1] == 'cmd' and e[3] == 'ha')
    g['log'] = [e for e in g['log'] if e[0] < t - 1e-6]
    g['raw'] = [x for x in g['raw'] if x[0] < t - 1e-6]
    g['seen'] = [x for x in g['seen'] if x[0] < t - 1e-6]
    g['snaps'] = {'final': [int(g['id'].split('|')[8]), True]}
    return g


def test_regola_lettere_di_oggi():
    # la prova vale con le lettere di oggi: QE4 = QE6 = QE8 = A, QC9 = B
    assert [S.SCELTE[q]['scelta'] for q in ('QE4', 'QE6', 'QE8', 'QC9')] == ['A', 'A', 'A', 'B']


def test_regola_letta_alla_fine_sbagliata_con_a():
    v = _v(CONG_LETTA_ALLA_FINE)
    assert v['esito'] == 'sbagliato' and v['motivi'][0].startswith('QE6 scelta A'), v['motivi']


@pytest.mark.parametrize('q', ['QE6', 'QE8'])
def test_rilievo_letta_alla_fine_vale_per_qe6_e_qe8(q, monkeypatch):
    # stesso istante della fine: con una qualsiasi delle due domande a B la velocita' scelta e' giusta
    monkeypatch.setitem(S.SCELTE[q], 'scelta', 'B')
    assert _v(CONG_LETTA_ALLA_FINE)['esito'] == 'giusto'


def test_regola_letta_dopo_la_fine_solo_qe6(monkeypatch):
    monkeypatch.setitem(S.SCELTE['QE8'], 'scelta', 'B')
    v = _v(CONG_LETTA_DOPO_LA_FINE)
    assert v['esito'] == 'sbagliato' and v['motivi'][0].startswith('QE6 scelta A'), v['motivi']
    monkeypatch.setitem(S.SCELTE['QE6'], 'scelta', 'B')
    assert _v(CONG_LETTA_DOPO_LA_FINE)['esito'] == 'giusto'


def test_rilievo_pdr_scelta_nello_stesso_decimo_dell_uscita():
    assert _v(PDR_STESSO_DECIMO)['esito'] == 'giusto'


@pytest.mark.parametrize('dt', [0.1, 0.5, 1.0])
def test_regola_pdr_scelta_prima_dell_uscita(dt):
    # lo stesso grezzo con la scelta 0,1-1 s prima dell'uscita (tolleranza E_SCELTA intera: L + 1 s): resta QE4
    g = copy.deepcopy(PDR_STESSO_DECIMO)
    t = round(242.0 - dt, 1)
    g['id'] = g['id'].rsplit('|', 1)[0] + f'|{t}'
    g['log'] = [[t if e[0] == 242.0 and e[1] == 'speed' else e[0]] + e[1:] for e in g['log']]
    v = _v(g)
    assert v['esito'] == 'sbagliato' and v['motivi'][0].startswith('QE4 scelta A'), v['motivi']


@pytest.mark.parametrize('g', [UMID_APP_3, UMID_TASTO_3], ids=['app', 'tasto'])
def test_regola_umidita_in_moto_scelta_di_avvio_dopo_il_ripristino(g):
    # il codice: a fine Umidita' torna la velocita' di prima (difetto del codice); il Foglio: resta la scelta
    v = _v(g)
    assert v['esito'] == 'sbagliato', v
    assert g['snaps']['final'][0] == int(g['id'].split('|')[3][1])
    assert _v(_come_il_foglio(g))['esito'] == 'giusto'


def test_rilievo_motivi_aggiornati():
    assert 'come QC7 e QC8)' not in S.SCELTE['QC9']['motivo']
    assert 'QC8 e\' A dal giro 12' in S.SCELTE['QC9']['motivo']
    for q in ('QE4', 'QE6'):
        m = S.SCELTE[q]['motivo']
        assert 'Giro 14 (g14-e)' in m and 'Giro 15 (g15-mce' in m and 'qe4_qe6' in m, q
    assert 'Giro 15 (g15-mce' in S.SCELTE['QE8'].get('motivo', '')
