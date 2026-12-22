"""Giro 11 (g11-mod, 22-12-2026): QF3 B contro QF4 A / QF5 B nel modello della Classe F e conti per domanda.

Classe F (rapporti g10-f par. 4 e g10-mod par. 7): con la memoria del Black-Out accesa (Black-Out rilevato, o ripartenza
a Velocita' 1 non rilevata) l'attesa ripartita dal ritorno ON-Line (QF3 B) scade sempre prima del ripristino (TIMING al
piu' 28 s, ripristino 32 s dopo, A23), cioe' quando per QF5 B le allerte sono ancora ferme (A23 «FINO AL RIPRISTINO LE
ALLERTE RESTANO FERME: NON PARTONO E NON FINISCONO»): la lettura B di QF3 vale solo con QF5 = A; con QF5 = B al ripristino
decide QF4 (A = la velocita' di fine allerta, A23 «LA VELOCITA' MEMORIZZATA TORNA A FINE ALLERTA»), anche per l'allerta
ferma dal taglio al ripristino (modello_f._qf4_ferma). Prima: 'sbagliato QF3' (il codice segue la lettura A) per il Δ
Temp. e l'Umidita' con la fine che scade con la VMC OFF-Line, 'sbagliato QF4' (il codice segue la B) per il Lim. Δ PdR
con l'avvio perso al taglio e il rimando che porta subito la velocita' di fine allerta.
conta_domande.py: per ogni domanda toccata, esiti con ogni lettera (decide / come la proposta / come l'altra lettura) e
conti dai motivi dei non giusti di un controllo completo (formato di leggi_registro.py).
I grezzi sono quelli veri del simulatore (codice della base a7df234, rami g10-f), ridotti alle voci che il modello legge.
"""
from __future__ import annotations

import json
import os
import sys

import pytest

QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(QUI, '..', 'strumenti', 'verifica_completa'))
import conta_domande as CD  # noqa: E402
import dominio as D  # noqa: E402
import modello as M  # noqa: E402
import modello_f as MF  # noqa: E402
import modello_scelte as S  # noqa: E402


@pytest.fixture
def scelta(monkeypatch):
    """Cambia la lettera di una domanda solo per la prova."""
    def cambia(domanda, lettera):
        monkeypatch.setitem(S.SCELTE, domanda, dict(S.SCELTE[domanda], scelta=lettera))
    return cambia


def _v(g):
    return D.valuta(D.caso_da_id(g['id']), g)


# Δ Temp. da 2: avvio a 14,0 (Velocita' 1), taglio a 20,0 (Black-Out rilevato: OFF-Line 33,0-89,05), rientro a 34,0,
# fine (4 s) a 38,0 con la VMC OFF-Line; ritorno a 80,0 (Velocita' 1), ripristino a 121,05: il codice va a 2 (fine
# allerta). QF3 B senza la memoria vorrebbe la fine a 89,05 + 4 = 93,05 (prima del ripristino).
DELTA_FINE_OFFLINE = {'id': 'F|S|DELTA|s2|L0.5|D60|V1|20.0',
 'ip': [[33.0, 'OFF-Line'], [89.05, 'ON-Line']],
 'log': [[14.0, 'cmd', '0000001', 'ha', 2], [14.5, 'speed', 1, 'cmd_ha', 2], [19.0, 'cmd', '0000001', 'ha', 1],
         [19.5, 'speed', 1, 'cmd_ha', 1], [20.0, 'power', 'off', 'power_off', 1], [23.05, 'cmd', '0000001', 'ha', 1],
         [27.1, 'cmd', '0000001', 'ha', 1], [31.15, 'cmd', '0000001', 'ha', 1], [35.2, 'cmd', '0000001', 'ha', 1],
         [39.25, 'cmd', '0000001', 'ha', 1], [43.3, 'cmd', '0000001', 'ha', 1], [47.35, 'cmd', '0000001', 'ha', 1],
         [51.4, 'cmd', '0000001', 'ha', 1], [55.45, 'cmd', '0000001', 'ha', 1], [59.5, 'cmd', '0000001', 'ha', 1],
         [63.55, 'cmd', '0000001', 'ha', 1], [80.0, 'speed', 1, 'power_on', 1], [121.05, 'cmd', '0000002', 'ha', 1],
         [121.55, 'speed', 2, 'cmd_ha', 1]],
 'raw': [[15.0, '00001'], [20.0, 'unavailable'], [83.95, '00001'], [122.05, '00002']],
 'seen': [[0.0, 2], [15.0, 1], [20.0, 1], [83.95, 1], [122.05, 2]],
 'snaps': {'final': [2, True]}}

# Umidita' da 0 (avvio Velocita' 3 a 38,0), taglio a 39,0, VMC ripartita alla velocita' di prima (3) a 99,0, ON-Line a
# 99,05, ripristino a 135,95: il codice va a 0 (fine allerta); QF3 B senza la memoria: fine a 99,05 + 28 = 127,05.
UMID_FINE_OFFLINE = {'id': 'F|S|UMID|s0|L0.5|D60|R|39.0',
 'ip': [[43.0, 'OFF-Line'], [99.05, 'ON-Line']],
 'log': [[38.0, 'cmd', '0000003', 'ha', 0], [38.5, 'speed', 3, 'cmd_ha', 0], [39.0, 'power', 'off', 'power_off', 3],
         [99.0, 'speed', 3, 'power_on', 3], [135.95, 'cmd', '0000000', 'ha', 3], [136.45, 'speed', 0, 'cmd_ha', 3],
         [168.0, 'cmd', '0000000', 'ha', 0], [168.5, 'speed', 0, 'cmd_ha', 0]],
 'raw': [[38.95, '00003'], [39.0, 'unavailable'], [103.95, '00003'], [136.95, '00000']],
 'seen': [[0.0, 0], [38.95, 3], [39.0, 3], [103.95, 3], [136.95, 0]],
 'snaps': {'final': [0, True]}}

# Lim. Δ PdR da 2 con la VMC lenta: avvio (Velocita' 0) a 26,0, taglio a 29,1 prima dell'esecuzione (29,7: comando perso),
# interruzione non rilevata, VMC ripartita a 1 a 39,1; l'allerta resta ferma (nessun comando dopo il ritorno), rientro
# a 58,0, rimando a 81,05: subito la velocita' di fine allerta (2, arrivata a 84,75).
PDR_AVVIO_PERSO = {'id': 'F|S|PDR|s2|L3.7|D10|V1|29.1',
 'ip': [[43.0, 'OFF-Line'], [49.05, 'ON-Line']],
 'log': [[26.0, 'cmd', '0000000', 'ha', 2], [29.1, 'power', 'off', 'power_off', 2], [30.05, 'cmd', '0000000', 'ha', 2],
         [34.1, 'cmd', '0000000', 'ha', 2], [38.15, 'cmd', '0000000', 'ha', 2], [39.1, 'speed', 1, 'power_on', 2],
         [81.05, 'cmd', '0000002', 'ha', 1], [84.75, 'speed', 2, 'cmd_ha', 1], [101.1, 'cmd', '0000002', 'ha', 2],
         [104.8, 'speed', 2, 'cmd_ha', 2]],
 'raw': [[30.0, 'unavailable'], [39.15, '00001'], [85.05, '00002']],
 'seen': [[0.0, 2], [30.0, 2], [39.15, 1], [85.05, 2]],
 'snaps': {'final': [2, True]}}

TUTTI = (DELTA_FINE_OFFLINE, UMID_FINE_OFFLINE, PDR_AVVIO_PERSO)


def _copia(g):
    return json.loads(json.dumps(g))


def test_scelte_della_tensione():
    assert (S.SCELTE['QF3']['scelta'], S.SCELTE['QF4']['scelta'], S.SCELTE['QF5']['scelta']) == ('B', 'A', 'B')


@pytest.mark.parametrize('g', TUTTI, ids=[g['id'] for g in TUTTI])
def test_memoria_accesa_fine_al_ripristino_giusto(g):
    v = _v(_copia(g))
    assert v['esito'] == 'giusto', v['motivi']


@pytest.mark.parametrize('g', (DELTA_FINE_OFFLINE, UMID_FINE_OFFLINE), ids=lambda g: g['id'])
def test_qf3_b_con_la_memoria_vale_solo_con_qf5_a(g):
    c = D.caso_da_id(g['id'])
    F = M.Fatti(g, c['s0'])
    B = MF.FattiBO(c, g, F)
    assert B.memoria and B.rilevato
    # l'attesa ripartita dal ritorno ON-Line scade prima del ripristino
    assert B.t_ipon + M.T_OFF[c['A']] < B.t_R
    alts = MF.prevedi(c, F, B)
    q3 = [a for a in alts if 'QF3' in a.amb]
    assert q3 and all(S.lettura('QF5', 'A') in a.amb for a in q3)
    # la principale vale con QF3 = A oppure con QF5 = B
    assert any(S.lettura('QF5', 'B') in a.amb and 'QF3=A' not in a.amb for a in alts)
    assert any('QF4_A_ferma' in a.nome and 'QF5' in a.amb and 'QF4=A' in a.amb for a in alts)


def test_qf5_a_rimette_la_tensione_qf3(scelta):
    # con le allerte non ferme durante il Black-Out (QF5 = A) e QF3 = B la fine andava a 93,05 s: il codice e' sbagliato
    scelta('QF5', 'A')
    v = _v(_copia(DELTA_FINE_OFFLINE))
    assert v['esito'] == 'sbagliato'
    assert any(m.startswith(('QF3 scelta', 'QF5 scelta')) for m in v['motivi'])


def test_qf3_a_con_qf5_a_giusto(scelta):
    scelta('QF5', 'A')
    scelta('QF3', 'A')
    assert _v(_copia(DELTA_FINE_OFFLINE))['esito'] == 'giusto'


@pytest.mark.parametrize('g', (DELTA_FINE_OFFLINE, UMID_FINE_OFFLINE), ids=lambda g: g['id'])
def test_qf4_b_sbagliato(scelta, g):
    # QF4 B vorrebbe al ripristino la velocita' dell'allerta e poi la fine con la sua attesa
    scelta('QF4', 'B')
    v = _v(_copia(g))
    assert v['esito'] == 'sbagliato' and v['motivi'][0].startswith('QF4 scelta B'), v['motivi']


def test_pdr_avvio_perso_allerta_ferma(scelta):
    g = _copia(PDR_AVVIO_PERSO)
    c = D.caso_da_id(g['id'])
    F = M.Fatti(g, c['s0'])
    B = MF.FattiBO(c, g, F)
    assert B.memoria and not B.rilevato and B.v_pon == 1
    nomi = [a.nome for a in MF.prevedi(c, F, B) if 'QF4_A_ferma' in a.nome]
    assert nomi and all('rimando2' in n for n in nomi)
    assert _v(g)['esito'] == 'giusto'
    scelta('QF5', 'A')      # allerta non ferma: la Velocita' 0 dell'avvio ripetuta dopo il ritorno, mai arrivata
    assert _v(_copia(PDR_AVVIO_PERSO))['esito'] == 'sbagliato'


def test_senza_situazione_qf4_nessuna_alternativa_ferma():
    g = _copia(DELTA_FINE_OFFLINE)
    c = dict(D.caso_da_id(g['id']), t_bo=40.0)     # taglio dopo la fine: non e' la situazione di QF4
    F = M.Fatti(g, c['s0'])
    B = MF.FattiBO(c, g, F)
    assert MF._qf4_ferma(M.prevedi(MF.M_caso(c), F), c, F, B) == []


# ------------------------------------------------------------------ conta_domande.py
def test_conta_caso_domande_che_decidono():
    e0, per = CD.conta_caso(D, D.caso_da_id(DELTA_FINE_OFFLINE['id']), _copia(DELTA_FINE_OFFLINE))
    assert e0 == 'giusto'
    assert per['QF4'] == ('proposta', {'A': 'giusto', 'B': 'sbagliato'})
    assert per['QF5'] == ('proposta', {'B': 'giusto', 'A': 'sbagliato'})
    assert per['QF3'][0] == 'vista'     # con QF5 = B la QF3 non si pone
    # la scelta di SCELTE resta quella di prima
    assert S.SCELTE['QF5']['scelta'] == 'B' and S.giudica.__qualname__ == 'giudica'


def test_conta_caso_altra_lettura(scelta):
    scelta('QF4', 'B')
    e0, per = CD.conta_caso(D, D.caso_da_id(UMID_FINE_OFFLINE['id']), _copia(UMID_FINE_OFFLINE))
    assert e0 == 'sbagliato'
    assert per['QF4'] == ('altra', {'B': 'sbagliato', 'A': 'giusto'})
    c = CD.Conti()
    c.aggiungi(UMID_FINE_OFFLINE['id'], 'F', e0, per)
    r = {x['domanda']: x for x in c.tabella()}
    assert (r['QF4']['decide'], r['QF4']['proposta'], r['QF4']['altra']) == (1, 0, 1)
    assert 'altra:A 1' in r['QF4']['dettagli']


def test_conta_grezzi_e_controllo(tmp_path, capsys):
    gz = tmp_path / 'grezzi.jsonl'
    gz.write_text(''.join(json.dumps(g) + '\n' for g in TUTTI) + json.dumps({'id': '__avvio__'}) + '\n')
    usc = tmp_path / 'conti.json'
    assert CD.main(['--grezzi', str(gz), '--uscita', str(usc)]) == 0
    d = json.loads(usc.read_text())
    assert d['casi'] == {'F': 3} and d['esiti'] == {'F': {'giusto': 3}}
    r = {x['domanda']: x for x in d['domande']}
    assert r['QF5']['decide'] == 3 and r['QF5']['proposta'] == 3
    assert r['QF4']['decide'] == 2 and r['QF4']['vista'] == 1
    # due parti della lista (una con @lista.txt) e la somma: stessi conti
    p1, p2 = tmp_path / 'p1.jsonl', tmp_path / 'p2.jsonl'
    p1.write_text(json.dumps(TUTTI[0]) + '\n')
    p2.write_text(''.join(json.dumps(g) + '\n' for g in TUTTI[1:]))
    (tmp_path / 'lista.txt').write_text(str(p2) + '\n')
    assert CD.main(['--grezzi', str(p1), '--uscita', str(tmp_path / 'u1.json')]) == 0
    assert CD.main(['--grezzi', '@' + str(tmp_path / 'lista.txt'), '--uscita', str(tmp_path / 'u2.json')]) == 0
    assert CD.main(['--somma', str(tmp_path / 'u1.json'), str(tmp_path / 'u2.json'),
                    '--uscita', str(tmp_path / 'us.json')]) == 0
    ds = json.loads((tmp_path / 'us.json').read_text())
    assert ds['casi'] == d['casi'] and ds['voci'] == d['voci']
    assert [{k: x[k] for k in ('domanda', 'decide', 'proposta', 'altra', 'vista')} for x in ds['domande']] == \
        [{k: x[k] for k in ('domanda', 'decide', 'proposta', 'altra', 'vista')} for x in d['domande']]
    # controllo completo (formato di leggi_registro.py): conti dai motivi dei non giusti
    lotto = tmp_path / 'run' / 'risultati' / 'lotto-F-0'
    lotto.mkdir(parents=True)
    (lotto / 'conti.json').write_text(json.dumps({'classe': 'F', 'conti': {'giusti': 10, 'sbagliati': 2}}))
    motivo = S.motivo('QF4', 'B', 'base+QF4_B+BO+ripristino2')
    (lotto / 'esiti.jsonl').write_text(
        json.dumps({'id': 'F|S|PDR|s2|L3.7|D10|V1|29.1', 'esito': 'sbagliato', 'motivi': [motivo, 'BO ...']}) + '\n'
        + json.dumps({'id': 'F|S|UMID|s0|L0.5|D10|V1|79.9', 'esito': 'sbagliato', 'motivi': ['FIN: ...']}) + '\n')
    usc2 = tmp_path / 'conti2.json'
    assert CD.main(['--controllo', str(tmp_path / 'run'), '--uscita', str(usc2)]) == 0
    d2 = json.loads(usc2.read_text())
    assert d2['giusti'] == {'F': 10} and d2['non_giusti'] == {'F': 2}
    assert d2['altra'] == {'QF4': {'F': 1}} and d2['lettere'] == {'QF4': {'A->B': 1}}
    assert d2['come_oggi'] == {}
    # motivo di un run con un'altra scelta (es. QF3 = A nel giro 7): la lettura seguita e' la scelta di oggi
    vecchio = S.motivo('QF3', 'B', 'base+QF3_B_fine+BO').replace('QF3 scelta B', 'QF3 scelta A')
    (lotto / 'esiti.jsonl').write_text(
        json.dumps({'id': 'F|S|DELTA|s0|L0.5|D10|V1|4.0', 'esito': 'sbagliato', 'motivi': [vecchio]}) + '\n')
    assert CD.main(['--controllo', str(tmp_path / 'run'), '--uscita', str(usc2)]) == 0
    d3 = json.loads(usc2.read_text())
    assert d3['altra'] == {} and d3['come_oggi'] == {'QF3': {'F': 1}} and d3['lettere'] == {'QF3': {'A->B': 1}}
    assert 'NON contabili' in capsys.readouterr().out
