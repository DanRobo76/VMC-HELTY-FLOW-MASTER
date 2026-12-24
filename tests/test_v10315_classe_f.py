"""10.3.15 - Classe F del controllo completo (Black-Out): dominio_f.py e modello_f.py.

Conto esatto della classe, id avanti e indietro, scenari, agganci in dominio.py e regole del modello su casi costruiti
a mano dal Foglio (A23 «PRIORITA' 7 - ALLERTA IN CASO DI MANCATA ALIMENTAZIONE DELLA VMC», A27), con i fatti che il
simulatore registra (registro della VMC finta, letture della velocita' 'raw', stato ON/OFF-Line 'ip').
"""
import os
import sys

import pytest

QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(QUI, '..', 'strumenti', 'verifica_completa'))

import dominio as D  # noqa: E402
import dominio_f as DF  # noqa: E402
import modello_f as MF  # noqa: E402


def test_conto_esatto():
    assert DF.conta() == D.conta('F') == 545_664
    s = sum(b[6] for b in DF.BLOCCHI if b[0] == 'S')
    c = sum(b[6] for b in DF.BLOCCHI if b[0] == 'C')
    # S: (101 + 341 + 461 + 581 + 821 + 941) istanti x 7 s0 x 2 L x 3 durate x 2 ritorni
    assert s == 3_246 * 7 * 2 * 3 * 2 == 272_664
    # C: 6 allerte x 7 s0 x 2 L x 2 durate x (1 + 2 fonti x 7 velocita' x 116 istanti)
    assert len(DF.istanti_C(10.0)) == len(DF.istanti_C(60.0)) == 116
    assert c == 6 * 7 * 2 * 2 * (1 + 2 * 7 * 116) == 273_000
    assert [len(DF.griglia_S(A)) for A in DF.ALLERTE] == [101, 341, 461, 581, 821, 941]
    # le altre classi non cambiano
    assert D.conta('A') == 1_303_540
    assert D.conta('B') == 529_956
    assert D.conta('P') == 5_306
    assert 'F' in D.CLASSI and D.CLASSI['F'] == DF.DESCRIZIONE
    # le altre classi del giro 6 (unite insieme): conti esatti
    assert (D.conta('C'), D.conta('D'), D.conta('E'), D.conta('G')) == (4_060_160, 400_040, 276_768, 433_846)  # C: + CV, CS


def test_id_avanti_e_indietro():
    n = D.conta('F')
    for i in (0, 1, 100, 101, 272_663, 272_664, 272_665, 300_000, n - 2, n - 1):
        c = next(D.elenca('F', i, i + 1))
        assert c['n'] == i and c['classe'] == 'F'
        assert D.indice(c['id']) == i
        assert D.caso_da_id(c['id'])['id'] == c['id']
    assert next(D.elenca('F', 0, 1))['id'] == 'F|S|NESSUNA|s0|L0.5|D10|V1|4.0'
    assert next(D.elenca('F', 272_664, 272_665))['id'] == 'F|C|NESSUNA|s0|L0.5|D10|V1|-'
    assert next(D.elenca('F', n - 1, n))['id'] == 'F|C|UMID|s6|L3.7|D60|V1|press|6|166.0'
    for cattivo in ('F|S|CO2|s0|L0.5|D10|V1|99.9', 'F|S|VOC|s0|L0.5|D10|V1|10.0', 'F|C|CO2|s0|L0.5|D30|V1|-',
                    'F|C|CO2|s0|L0.5|D10|R|-', 'F|C|CO2|s0|L0.5|D10|V1|card_u|0|76.0'):
        with pytest.raises(KeyError):
            D.indice(cattivo)


def test_scenario_e_sottoclasse():
    c = D.caso_da_id('F|S|CO2|s3|L3.7|D60|R|20.0')
    sc = D.scenario(c)
    assert ['resume', True] in sc['setup'] and ['press', 3] in sc['setup'] and ['latency', 3.7] in sc['setup']
    assert [20.0, ['online', False]] in sc['timeline'] and [80.0, ['online', True]] in sc['timeline']
    assert [10.0, ['env', {'co2': 1500.0}]] in sc['timeline'] and [42.0, ['env', {'co2': 500.0}]] in sc['timeline']
    assert sc['end'] == 180.0 and D.sottoclasse(c) == 'F/S/CO2/D60/durante'
    c = D.caso_da_id('F|C|UMID|s0|L0.5|D10|V1|card_u|4|111.0')
    sc = D.scenario(c)
    assert ['select', DF.S_UMID, 'Velocità 3'] in sc['setup'] and [111.0, ['card_u', 4]] in sc['timeline']
    assert D.sottoclasse(c) == 'F/C/UMID/D10/ripristino'
    assert D.sottoclasse(D.caso_da_id('F|C|UMID|s0|L0.5|D10|V1|card_u|4|72.0')) == 'F/C/UMID/D10/presto'


def _grezzo(s0, log, raw, ip, finale):
    return dict(log=log, raw=[[0.0, f'{s0:05d}']] + raw, ip=ip, seen=[[0.0, s0]], snaps={'final': [finale, True]})


# Black-Out rilevato senza allerta: VMC OFF-Line da 10,0 a 70,0 s (la VMC finta riparte a Velocita' 1), Home Assistant
# la vede OFF-Line a 23,0 s e di nuovo ON-Line a 74,05 s, prima lettura dopo il ritorno a 73,95 s: ripristino a
# 74,05 + 32 = 106,05 s (A23 «TIMING 32 SECONDI DA QUANDO LA SUA VELOCITA' TORNA LEGGIBILE»)
ID_RIL = 'F|S|NESSUNA|s3|L0.5|D60|V1|10.0'
LOG_BO = [[10.0, 'power', 'off', 'power_off', 3], [70.0, 'speed', 1, 'power_on', 3]]
RAW_BO = [[13.95, 'unavailable'], [73.95, '00001']]
IP_RIL = [[23.0, 'OFF-Line'], [74.05, 'ON-Line']]


def test_ripristino_rilevato_A23():
    c = D.caso_da_id(ID_RIL)
    g = _grezzo(3, LOG_BO + [[106.05, 'cmd', '0000003', 'ha', 1], [106.55, 'speed', 3, 'cmd_ha', 1]],
                RAW_BO + [[107.05, '00003']], IP_RIL, 3)
    v = D.valuta(c, g)
    assert v['esito'] == 'giusto', v
    # senza ripristino la VMC resta alla Velocita' 1 della ripartenza: sbagliato (A23 «AL RIPRISTINO LA VMC TORNA ALLA
    # VELOCITA' IN USO PRIMA DEL BLACK-OUT»)
    v = D.valuta(c, _grezzo(3, LOG_BO, RAW_BO, IP_RIL, 1))
    assert v['esito'] == 'sbagliato' and v['motivi'][0].startswith('FIN')
    # ripristino troppo presto (20 s dopo il ritorno invece di 32): sbagliato
    g = _grezzo(3, LOG_BO + [[94.05, 'cmd', '0000003', 'ha', 1], [94.55, 'speed', 3, 'cmd_ha', 1]],
                RAW_BO + [[95.05, '00003']], IP_RIL, 3)
    v = D.valuta(c, g)
    assert v['esito'] == 'sbagliato' and any(m.startswith('IST') for m in v['motivi'])


def test_ripartenza_non_rilevata_A23_ultimo_capoverso():
    # VMC OFF-Line 10 s (10,0-20,0), Home Assistant la vede OFF-Line da 23,0 a 29,05 s: interruzione non rilevata; la
    # VMC e' ripartita a Velocita' 1: si rimanda l'ultima velocita' letta (3) a 29,05 + 32 = 61,05 s
    c = D.caso_da_id('F|S|NESSUNA|s3|L0.5|D10|V1|10.0')
    log = [[10.0, 'power', 'off', 'power_off', 3], [20.0, 'speed', 1, 'power_on', 3]]
    raw = [[13.95, 'unavailable'], [23.95, '00001']]
    ip = [[23.0, 'OFF-Line'], [29.05, 'ON-Line']]
    g = _grezzo(3, log + [[61.05, 'cmd', '0000003', 'ha', 1], [61.55, 'speed', 3, 'cmd_ha', 1]],
                raw + [[62.05, '00003']], ip, 3)
    assert D.valuta(c, g)['esito'] == 'giusto'
    assert D.valuta(c, _grezzo(3, log, raw, ip, 1))['esito'] == 'sbagliato'
    # VMC tornata alla velocita' di prima (modello «R»): nessun comando
    c = D.caso_da_id('F|S|NESSUNA|s3|L0.5|D10|R|10.0')
    log_r = [[10.0, 'power', 'off', 'power_off', 3], [20.0, 'speed', 3, 'power_on', 3]]
    assert D.valuta(c, _grezzo(3, log_r, [[13.95, 'unavailable'], [23.95, '00003']], ip, 3))['esito'] == 'giusto'


def test_scelta_prima_del_ripristino_A23():
    # Black-Out 60,0-120,0 s, Home Assistant di nuovo ON-Line a 129,05 s, ripristino a 161,05 s; Velocita' 4 dalla
    # finestra Telecomando a 140,0 s: «UNA VELOCITA' SCELTA PRIMA DEL RIPRISTINO RESTA E IL RIPRISTINO NON AVVIENE»
    c = D.caso_da_id('F|C|NESSUNA|s2|L0.5|D60|V1|card_u|4|140.0')
    log = [[60.0, 'power', 'off', 'power_off', 2], [120.0, 'speed', 1, 'power_on', 2],
           [140.0, 'cmd', '0000004', 'user', 1], [140.5, 'speed', 4, 'cmd_user', 1]]
    raw = [[63.95, 'unavailable'], [123.95, '00001'], [141.0, '00004']]
    ip = [[73.0, 'OFF-Line'], [129.05, 'ON-Line']]
    assert D.valuta(c, _grezzo(2, log, raw, ip, 4))['esito'] == 'giusto'
    # il ripristino che riporta la VMC alla Velocita' 2 dopo la scelta: sbagliato
    log2 = log + [[161.05, 'cmd', '0000002', 'ha', 4], [161.55, 'speed', 2, 'cmd_ha', 4]]
    v = D.valuta(c, _grezzo(2, log2, raw + [[162.05, '00002']], ip, 2))
    assert v['esito'] == 'sbagliato'


def test_qf2_scelta_durante_congelamento_nell_attesa_del_ripristino():
    # come il caso del campione F|C|CONG|s1|L0.5|D60|V1|press|6|153.7 (codice bff459f, dominio di prova): Congelamento
    # in corso, Black-Out 60-120 s, Notturna dall'App a 140,0 s (letta a 143,95 s); il codice tiene la Notturna fino al
    # ripristino (161,05 s) e solo allora il Congelamento impone la Velocita' 0 (lettura B di QF2); la lettura A (C6/A31:
    # subito Velocita' 0) non lo ammette. Giro 7: QF2 = B (modello_scelte.SCELTE): la lettura B e' giusta, la A sbagliata
    # con il motivo della scelta
    c = D.caso_da_id('F|C|CONG|s1|L0.5|D60|V1|press|6|140.0')
    log = [[10.0, 'cmd', '0000000', 'ha', 1], [10.5, 'speed', 0, 'cmd_ha', 1], [60.0, 'power', 'off', 'power_off', 0],
           [120.0, 'speed', 0, 'power_on', 0], [140.0, 'speed', 6, 'user', 0], [161.05, 'cmd', '0000000', 'ha', 6],
           [161.55, 'speed', 0, 'cmd_ha', 6], [190.0, 'cmd', '0000006', 'ha', 0], [190.5, 'speed', 6, 'cmd_ha', 0]]
    raw = [[10.95, '00000'], [63.95, 'unavailable'], [123.95, '00000'], [143.95, '00006'], [162.05, '00000'],
           [191.0, '00006']]
    ip = [[73.0, 'OFF-Line'], [129.05, 'ON-Line']]
    # giro 8: QF2 = A (il codice segue A nell'intera classe): la lettura B e' sbagliata col motivo di QF2
    v = D.valuta(c, dict(log=log, raw=[[0.0, '00001']] + raw, ip=ip, seen=[[0.0, 1]], snaps={'final': [6, True]}))
    assert v['esito'] == 'sbagliato' and v['motivi'][0].startswith('QF2 scelta A'), v
    # lettura A (Velocita' 0 subito dopo la lettura della scelta, A31 TIMING 0): scelta (giro 8)
    log_a = log[:5] + [[143.95, 'cmd', '0000000', 'ha', 6], [144.45, 'speed', 0, 'cmd_ha', 6]] + log[7:]
    raw_a = raw[:3] + [[143.95, '00006'], [144.95, '00000'], [191.0, '00006']]
    v = D.valuta(c, dict(log=log_a, raw=[[0.0, '00001']] + raw_a, ip=ip, seen=[[0.0, 1]], snaps={'final': [6, True]}))
    assert v['esito'] == 'giusto', v


def test_regole_e_domande_con_la_cella():
    for nome, (cella, testo) in MF.REGOLE_F.items():
        assert cella and testo, nome
    assert set(MF.DOMANDE) == {'QF1', 'QF2', 'QF3', 'QF4', 'QF5', 'QF6'}
    for q, (celle, testo) in MF.DOMANDE.items():
        assert celle and 'A)' in testo and 'B)' in testo, q
    # regola del proprietario: nei testi della classe mai «la VMC riparte a Velocita' 1»
    for testo in (DF.DESCRIZIONE, D.CLASSI['F']):
        assert 'riparte a Velocità 1' not in testo and "riparte a Velocita' 1" not in testo
