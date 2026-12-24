"""Giro 9 (g9-mod, 21-12-2026): domanda QC7 della Classe C e limiti del modello della Classe F per l'Umidita'.

QC7 (modello_c._qc7, modello_scelte.SCELTE['QC7'] = C): un tasto della finestra Telecomando e una scelta dall'App senza
nessuna lettura di Home Assistant fra i due (meno di 5 s, nessuna lettura certa o cambio letto in mezzo, App letta dopo
l'invio del tasto): Home Assistant sa quando ha mandato il tasto ma non quando e' stata fatta la scelta dall'App, quindi
l'ordine vero non e' visibile. A = conta l'ultimo tasto premuto davvero, B = l'ordine in cui Home Assistant li vede,
C = valgono i due ordini (proposta, A27 N.B. ammette i limiti della lettura come per il punto 6). Con una lettura in
mezzo resta la QC4 (A).

Classe F, Umidita' (rapporto g8-mod2 par. 3): QF3 B con l'avvio che cadrebbe dopo il rientro del sensore (l'allerta non
parte), QF5 B con l'allerta che stava finendo al taglio (A23 «SE IL BLACK-OUT ARRIVA MENTRE UN'ALLERTA STA FINENDO, TORNA
ALLA VELOCITA' DI FINE ALLERTA»: ferma fino al ripristino, poi la velocita' di fine allerta), taglio nello stesso istante
del rientro (le due fasi). I grezzi sono quelli veri del simulatore (codice f89cd5b per la Classe C, 8f13875 per la F:
stesso codice del Black-Out), alcuni cambiati a mano dove e' scritto.
"""
from __future__ import annotations

import copy
import os
import sys

import pytest

QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(QUI, '..', 'strumenti', 'verifica_completa'))
import dominio as D  # noqa: E402
import modello as M  # noqa: E402
import modello_c as MC  # noqa: E402
import modello_scelte as S  # noqa: E402


@pytest.fixture
def scelta(monkeypatch):
    """Cambia la lettera di una domanda solo per la prova."""
    def cambia(domanda, lettera):
        monkeypatch.setitem(S.SCELTE, domanda, dict(S.SCELTE[domanda], scelta=lettera))
    return cambia


def _v(g):
    return D.valuta(D.caso_da_id(g['id']), g)


# ------------------------------------------------------------------------------------------------------ QC7, Classe C
# App 3 a 73,0, tasto 1 a 73,2 (VMC lenta, latenza non ancora nota al codice), App letta a 73,95 col tasto in viaggio:
# il codice rimanda la scelta dall'App (vince l'App, lettura B). Prima del giro 9: «sbagliato» QC4.
APP_POI_TASTO = {
    'id': 'C|PDR|s0|a2|L3.7|press|3|73.0|card_u|1|73.2',
    'log': [[73.0, 'speed', 3, 'user', 0], [73.2, 'cmd', '0000001', 'user', 3], [76.9, 'speed', 1, 'cmd_user', 3],
            [81.95, 'cmd', '0000003', 'ha', 1], [85.65, 'speed', 3, 'cmd_ha', 1]],
    'raw': [[73.95, '00003'], [78.95, '00001'], [85.95, '00003']],
    'seen': [[0.0, 0], [73.95, 3], [78.95, 1], [85.95, 3]], 'snaps': {'final': [3, True]}}

# tasto 1 a 49,0, App 3 a 49,1 letta a 50,0 col tasto in viaggio (latenza nota): il codice prende la lettura per una
# scelta fatta prima del tasto (regola R2 della 10.3.14) e vince il tasto. Prima del giro 9: «sbagliato» FIN (G1a).
TASTO_POI_APP = {
    'id': 'C|CO2|s0|a2|L3.7|card_u|1|49.0|press|3|49.1',
    'log': [[18.0, 'cmd', '0000001', 'ha', 0], [21.7, 'speed', 1, 'cmd_ha', 0], [30.0, 'cmd', '0000001', 'ha', 1],
            [33.7, 'speed', 1, 'cmd_ha', 1], [49.0, 'cmd', '0000001', 'user', 1], [49.1, 'speed', 3, 'user', 1],
            [52.7, 'speed', 1, 'cmd_user', 3]],
    'raw': [[22.0, '00001'], [50.0, '00003'], [53.95, '00001']],
    'seen': [[0.0, 0], [22.0, 1], [50.0, 3], [53.95, 1]], 'snaps': {'final': [1, True]}}

# Congelamento: tasto 0 a 25,0, App 1 a 25,1 (nessuna lettura in mezzo): in tutti e due gli ordini a fine allerta 1
# (ordine vero: l'App durante l'allerta va in memoria; App prima del tasto: la Velocita' 0 non cambia nulla, QC1 A). Il
# codice torna a 3 (perde la scelta dall'App): resta sbagliato anche con QC7 = C.
CONG_TASTO_0 = {
    'id': 'C|CONG|s3|a2|L3.7|card_u|0|25.0|press|1|25.1',
    'log': [[10.0, 'cmd', '0000000', 'ha', 3], [13.7, 'speed', 0, 'cmd_ha', 3], [25.0, 'cmd', '0000000', 'user', 0],
            [25.1, 'speed', 1, 'user', 0], [26.0, 'cmd', '0000003', 'ha', 1], [28.7, 'speed', 0, 'cmd_user', 1],
            [29.7, 'speed', 3, 'cmd_ha', 0]],
    'raw': [[13.95, '00000'], [27.0, '00001'], [28.95, '00000'], [30.0, '00003']],
    'seen': [[0.0, 3], [13.95, 0], [27.0, 1], [28.95, 0], [30.0, 3]], 'snaps': {'final': [3, True]}}


def _cambia_finale(g, v, coda):
    h = copy.deepcopy(g)
    h['log'] = [e for e in h['log'] if e[0] < coda[0][0]] + [list(e) for e in coda]
    h['snaps'] = {'final': [v, True]}
    return h


def test_qc7_nelle_scelte_e_nelle_domande():
    q = S.SCELTE['QC7']
    assert q['scelta'] == 'C' and q['principale'] == 'A' and set(q['opzioni']) == {'A', 'B', 'C'}
    assert 'A27 N.B.' in q['frase'] and 'HOME ASSISTANT' in q['frase'] and q['motivo'].startswith('giro 9')
    assert 'QC7' in MC.DOMANDE and 'RC_ordine' in MC.REGOLE_C
    # la QC4 dice che cosa le resta
    assert 'QC7' in MC.DOMANDE['QC4'][1]


def test_qc7_situazione():
    # App poi tasto e tasto poi App, nessuna lettura in mezzo: QC7 (indice dell'App, indice del tasto)
    for g, atteso in ((APP_POI_TASTO, (0, 1)), (TASTO_POI_APP, (1, 0))):
        c = D.caso_da_id(g['id'])
        F = M.Fatti(g, c['s0'])
        sc = [(c['t_c'], c['src'], c['c']), (c['t_c2'], c['src2'], c['c2'])]
        assert MC._qc7(c, F, sc) == atteso
    # App letta prima del tasto (lettura in mezzo): l'ordine si vede, niente QC7
    g = copy.deepcopy(APP_POI_TASTO)
    g['raw'] = [[73.1, '00003']] + g['raw'][1:]
    c = D.caso_da_id(g['id'])
    F = M.Fatti(g, c['s0'])
    assert MC._qc7(c, F, [(c['t_c'], c['src'], c['c']), (c['t_c2'], c['src2'], c['c2'])]) is None
    # due scelte dall'App: non e' la QC7
    c = D.caso_da_id('C|PDR|s0|a2|L3.7|press|3|73.0|press|1|73.2')
    assert MC._qc7(c, F, [(c['t_c'], c['src'], c['c']), (c['t_c2'], c['src2'], c['c2'])]) is None


def test_qc7_app_poi_tasto(scelta):
    # C: vale anche l'App dopo il tasto (il codice) e l'ordine vero (il tasto, l'ultimo premuto)
    assert _v(APP_POI_TASTO)['esito'] == 'giusto'
    tasto = _cambia_finale(APP_POI_TASTO, 1, [[76.9, 'speed', 1, 'cmd_user', 3]])
    assert _v(tasto)['esito'] == 'giusto'
    # A: conta l'ultimo tasto premuto davvero -> il codice di oggi e' sbagliato e il motivo nomina la QC7
    scelta('QC7', 'A')
    r = _v(APP_POI_TASTO)
    assert r['esito'] == 'sbagliato' and r['motivi'][0].startswith('QC7 scelta A')
    assert _v(tasto)['esito'] == 'giusto'
    # B: l'ordine in cui Home Assistant li vede (App letta dopo il tasto) -> l'ordine vero non vale piu'
    scelta('QC7', 'B')
    assert _v(APP_POI_TASTO)['esito'] == 'giusto'
    r = _v(tasto)
    assert r['esito'] == 'sbagliato' and r['motivi'][0].startswith('QC7 scelta B')


def test_qc7_tasto_poi_app(scelta):
    # C: vale anche l'App prima del tasto (vince il tasto, il codice) e l'ordine vero (vince l'App)
    assert _v(TASTO_POI_APP)['esito'] == 'giusto'
    app = _cambia_finale(TASTO_POI_APP, 3, [[52.7, 'speed', 1, 'cmd_user', 3], [57.7, 'cmd', '0000003', 'ha', 1],
                                            [61.4, 'speed', 3, 'cmd_ha', 1]])
    assert _v(app)['esito'] == 'giusto'
    # A e B: l'ordine vero e quello che vede Home Assistant coincidono (vince l'App): il codice di oggi e' sbagliato
    for x in ('A', 'B'):
        scelta('QC7', x)
        r = _v(TASTO_POI_APP)
        assert r['esito'] == 'sbagliato' and r['motivi'][0].startswith(f'QC7 scelta {x}')
        assert _v(app)['esito'] == 'giusto'


def test_qc7_non_salva_la_scelta_persa():
    # Congelamento: in tutti e due gli ordini a fine allerta 1; il codice torna a 3 -> sbagliato (QC1: l'App prima del
    # tasto 0 con la lettura B della QC1, scelta A)
    r = _v(CONG_TASTO_0)
    assert r['esito'] == 'sbagliato' and r['motivi'][0].startswith('QC1 scelta A')
    giusto = _cambia_finale(CONG_TASTO_0, 1, [[26.0, 'cmd', '0000001', 'ha', 1], [28.7, 'speed', 0, 'cmd_user', 1],
                                              [29.7, 'speed', 1, 'cmd_ha', 0]])
    assert _v(giusto)['esito'] == 'giusto'


def test_qc7_scelte_lontane_restano_alla_qc4():
    # tasto e App a piu' di 5 s: Home Assistant legge in mezzo, l'ordine si vede (QC4/A27 N.B. «CONTA L'ULTIMO TASTO
    # PREMUTO»): nessuna QC7
    c = dict(D.caso_da_id(APP_POI_TASTO['id']), t_c=66.0)       # caso costruito (fuori dalla griglia del dominio)
    F = M.Fatti(APP_POI_TASTO, c['s0'])
    assert MC._qc7(c, F, [(c['t_c'], c['src'], c['c']), (c['t_c2'], c['src2'], c['c2'])]) is None


# ------------------------------------------------------------------------------------------------ Classe F, Umidita'
# Umidita' da 0, taglio 19,5-29,5 (non rilevato, VMC ferma tornata ferma), ON-Line a 39,05: con l'attesa ripartita da
# ON-Line (QF3 B) l'avvio sarebbe a 67,05, dopo il rientro del sensore (58,0): l'allerta non parte. Il codice non la
# fa partire. Prima del giro 9: «sbagliato» (il modello la faceva partire a 67,05 dopo il rientro).
F_MAI = {'id': 'F|S|UMID|s0|L0.5|D10|R|19.5',
         'log': [[19.5, 'power', 'off', 'power_off', 0], [29.5, 'speed', 0, 'power_on', 0]],
         'raw': [[23.95, 'unavailable'], [33.95, '00000']], 'ip': [[33.0, 'OFF-Line'], [39.05, 'ON-Line']],
         'seen': [[0.0, 0], [23.95, 0], [33.95, 0]], 'snaps': {'final': [0, True]}}

# Umidita' da 0 (avvio 3), taglio a 58,0 = stesso istante del rientro, ripartenza non rilevata a Velocita' 1: rimando
# della Velocita' 3 a 101,05 e fine a 133,1 (28 s dopo il giro di conferma): QF5 B con l'allerta in corso al taglio.
F_STESSO_ISTANTE = {
    'id': 'F|S|UMID|s0|L0.5|D10|V1|58.0',
    'log': [[38.0, 'cmd', '0000003', 'ha', 0], [38.5, 'speed', 3, 'cmd_ha', 0], [58.0, 'power', 'off', 'power_off', 3],
            [68.0, 'speed', 1, 'power_on', 3], [101.05, 'cmd', '0000003', 'ha', 1], [101.55, 'speed', 3, 'cmd_ha', 1],
            [133.1, 'cmd', '0000000', 'ha', 3], [133.6, 'speed', 0, 'cmd_ha', 3]],
    'raw': [[38.95, '00003'], [58.95, 'unavailable'], [68.95, '00001'], [102.05, '00003'], [133.95, '00000']],
    'ip': [[63.0, 'OFF-Line'], [69.05, 'ON-Line']],
    'seen': [[0.0, 0], [38.95, 3], [58.95, 3], [68.95, 1], [102.05, 3], [133.95, 0]], 'snaps': {'final': [0, True]}}

# Umidita' da 0 finita al taglio (rientro a 58,0, taglio a 58,9, Black-Out rilevato): il codice al ripristino rimette la
# Velocita' 3 e fa finire l'Umidita' 32 s dopo (D-F6, difetto del codice); A23 «TORNA ALLA VELOCITA' DI FINE ALLERTA».
F_FINENDO = {
    'id': 'F|S|UMID|s0|L0.5|D60|R|58.9',
    'log': [[38.0, 'cmd', '0000003', 'ha', 0], [38.5, 'speed', 3, 'cmd_ha', 0], [58.9, 'power', 'off', 'power_off', 3],
            [118.9, 'speed', 3, 'power_on', 3], [151.05, 'cmd', '0000003', 'ha', 3], [151.55, 'speed', 3, 'cmd_ha', 3],
            [183.1, 'cmd', '0000000', 'ha', 3], [183.6, 'speed', 0, 'cmd_ha', 3]],
    'raw': [[38.95, '00003'], [58.95, 'unavailable'], [118.95, '00003'], [183.95, '00000']],
    'ip': [[63.0, 'OFF-Line'], [119.05, 'ON-Line']],
    'seen': [[0.0, 0], [38.95, 3], [58.95, 3], [118.95, 3], [183.95, 0]], 'snaps': {'final': [0, True]}}

# stessa cosa con l'interruzione non rilevata e la ripartenza a Velocita' 1 (rimando a 101,05)
F_FINENDO_NR = {
    'id': 'F|S|UMID|s0|L0.5|D10|V1|58.4',
    'log': [[38.0, 'cmd', '0000003', 'ha', 0], [38.5, 'speed', 3, 'cmd_ha', 0], [58.4, 'power', 'off', 'power_off', 3],
            [68.4, 'speed', 1, 'power_on', 3], [101.05, 'cmd', '0000003', 'ha', 1], [101.55, 'speed', 3, 'cmd_ha', 1],
            [133.1, 'cmd', '0000000', 'ha', 3], [133.6, 'speed', 0, 'cmd_ha', 3]],
    'raw': [[38.95, '00003'], [58.95, 'unavailable'], [68.95, '00001'], [102.05, '00003'], [133.95, '00000']],
    'ip': [[63.0, 'OFF-Line'], [69.05, 'ON-Line']],
    'seen': [[0.0, 0], [38.95, 3], [58.95, 3], [68.95, 1], [102.05, 3], [133.95, 0]], 'snaps': {'final': [0, True]}}


def _f(g, coda, raw):
    """Grezzo corretto a mano: comandi e letture da coda[0] in poi sostituiti."""
    h = copy.deepcopy(g)
    t0 = coda[0][0]
    h['log'] = [e for e in h['log'] if e[0] < t0] + [list(e) for e in coda]
    h['raw'] = [e for e in h['raw'] if e[0] < t0] + [list(e) for e in raw]
    h['seen'] = [e for e in h['seen'] if e[0] < t0] + [list(e) for e in raw]
    return h


def test_qf3_avvio_dopo_il_rientro_non_parte(scelta):
    assert _v(F_MAI)['esito'] == 'giusto'
    scelta('QF3', 'A')          # con la lettura A (TIMING dal sensore) l'Umidita' doveva partire
    assert _v(F_MAI)['esito'] == 'sbagliato'


def test_qf5_taglio_nello_stesso_istante_del_rientro():
    assert _v(F_STESSO_ISTANTE)['esito'] == 'giusto'


@pytest.mark.parametrize('g, t_r, a_diversa', [(F_FINENDO, 151.05, False), (F_FINENDO_NR, 101.05, True)])
def test_qf5_allerta_che_stava_finendo(g, t_r, a_diversa, scelta):
    # il codice di oggi (velocita' dell'allerta al ripristino, fine 32 s dopo): difetto D-F6
    assert _v(g)['esito'] == 'sbagliato'
    # corretto: nessun comando di fine prima del ripristino, al ripristino la velocita' di fine allerta (0), anche con
    # l'interruzione non rilevata (senza la domanda QF1, che riguarda un'allerta in corso)
    ok = _f(g, [[t_r, 'cmd', '0000000', 'ha', g['log'][3][2]], [t_r + 0.5, 'speed', 0, 'cmd_ha', g['log'][3][2]]],
            [[t_r + 1.0, '00000']])
    assert _v(ok)['esito'] == 'giusto'
    # con QF5 = A (allerte col loro TIMING anche con la memoria del Black-Out) la fine ferma vale solo se coincide con
    # la lettura A: Black-Out rilevato, fine caduta con la VMC OFF-Line e comando ripetuto che arriva al piu' tardi col
    # ripristino (R_A27_RIP); interruzione non rilevata, fine a 86,0 dopo il ritorno ON-Line (69,05): diversa
    scelta('QF5', 'A')
    assert _v(ok)['esito'] == ('sbagliato' if a_diversa else 'giusto')


# Umidita' da 0, VMC lenta, taglio 29,5-39,5 (non rilevato, VMC ferma tornata ferma): il comando d'avvio parte a 38,0 s,
# a VMC senza corrente ma prima che Home Assistant la veda OFF-Line (43,0 s); la VMC non lo riceve e il codice lo ripete
# (43,05 s, eseguito a 46,75 s). Per Home Assistant l'attesa non e' scaduta con la VMC OFF-Line: non e' la QF3, vale A27
# «RIPETUTO FINCHE' LA VMC NON LO ESEGUE». Prima del giro 9: il modello voleva la Velocita' 3 a 41,7 s (comando perso).
F_COMANDO_NEL_TAGLIO = {
    'id': 'F|S|UMID|s0|L3.7|D10|R|29.5',
    'log': [[29.5, 'power', 'off', 'power_off', 0], [38.0, 'cmd', '0000003', 'ha', 0], [39.5, 'speed', 0, 'power_on', 0],
            [43.05, 'cmd', '0000003', 'ha', 0], [46.75, 'speed', 3, 'cmd_ha', 0], [86.0, 'cmd', '0000000', 'ha', 3],
            [89.7, 'speed', 0, 'cmd_ha', 3]],
    'raw': [[33.95, 'unavailable'], [40.0, '00000'], [47.05, '00003'], [90.0, '00000']],
    'ip': [[43.0, 'OFF-Line'], [49.05, 'ON-Line']],
    'seen': [[0.0, 0], [33.95, 0], [40.0, 0], [47.05, 3], [90.0, 0]], 'snaps': {'final': [0, True]}}


def test_comando_mandato_nel_taglio_prima_dell_off_line(scelta):
    assert _v(F_COMANDO_NEL_TAGLIO)['esito'] == 'giusto'
    # la QF3 non si pone (nessuna lettura B): il risultato non dipende dalla sua lettera
    scelta('QF3', 'A')
    assert _v(F_COMANDO_NEL_TAGLIO)['esito'] == 'giusto'
