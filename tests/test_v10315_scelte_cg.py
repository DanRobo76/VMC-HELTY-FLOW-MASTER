"""10.3.15, giro 7 (lettere aggiornate nel giro 8, vedi SCELTE_CG): le scelte sui punti da decidere delle classi C-G (modello_scelte.SCELTE) nei modelli C-G.

Proposte consigliate dei rapporti del giro 6 (Vuby non ha ancora risposto): QC1-QC6 = A; QD1 = B, QD2 = C (quello che fa
il codice), QD6 = B, QD7 = A (QD3, QD4 da decidere); QE2 = A, QE3 = A, QE4 = C (A senza scelta, B con la scelta),
QE6 = B, QE7 = A, QE8 = A (parte di QE6 che Home Assistant conosce durante l'allerta); QF1 = B, QF2 = B, QF3 = A,
QF4 = B; QG1 = B, QG2 = A, QG3 = A, QG4 = A. Un'alternativa della lettera scelta vale come principale (giusto), una
della lettera non scelta da' «sbagliato» con il motivo che nomina la scelta; cambiare una scelta e' una riga (la
lettera in SCELTE). Casi costruiti a mano con i registri dei test delle classi (nessun simulatore).
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest

_TESTS = Path(__file__).resolve().parent
_CARTELLA = _TESTS.parent / "strumenti" / "verifica_completa"


def _carica_test(nome):
    """I registri costruiti a mano dei test delle classi (stessi aiutanti, nessuna copia)."""
    spec = importlib.util.spec_from_file_location(f"scelte_{nome}", _TESTS / f"{nome}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


TC = _carica_test("test_v10315_classe_c")
TD = _carica_test("test_v10315_classe_d")
TE = _carica_test("test_v10315_classe_e")
TF = _carica_test("test_v10315_classe_f")
TG = _carica_test("test_v10315_classe_g")
S = sys.modules["modello_scelte"]
assert Path(S.__file__).resolve().parent == _CARTELLA

DOMANDE_CG = {
    'C': ['QC1', 'QC2', 'QC3', 'QC4', 'QC5', 'QC6', 'QC7', 'QC8', 'QC10', 'QC11', 'QC12', 'QC13'],
    'D': ['QD1', 'QD2', 'QD4', 'QD6', 'QD7', 'QD8'],
    'E': ['QE2', 'QE3', 'QE4', 'QE6', 'QE7', 'QE8'],
    'F': ['QF1', 'QF2', 'QF3', 'QF4', 'QF5', 'QF6'],
    'G': ['QG1', 'QG2', 'QG3', 'QG4'],
}
# giro 8 (g8-mod2): QE4 C->A, QE6 B->A, QF1 B->A, QF2 B->A, QF3 A->B, QF4 B->A, QG2 A->B (il codice segue quella
# lettura nell'intera classe, run 49964071168); nuove QD4 = A e QF5 = B; giro 9 (g9-mod): nuova QC7 = C; giro 10
# (g10-mod): nuove QC8 = C, QD8 = B, QF6 = B; giro 12 (g12-mod): QC8 C -> A
SCELTE_CG = {'QC1': 'A', 'QC2': 'A', 'QC3': 'A', 'QC4': 'A', 'QC5': 'A', 'QC6': 'A', 'QC7': 'C', 'QC8': 'A', 'QD1': 'B',
             'QD2': 'C', 'QD4': 'A', 'QD6': 'B', 'QD7': 'A', 'QD8': 'B', 'QE2': 'A', 'QE3': 'A', 'QE4': 'A', 'QE6': 'A',
             'QE7': 'A', 'QE8': 'A', 'QF1': 'A', 'QF2': 'A', 'QF3': 'B', 'QF4': 'A', 'QF5': 'B', 'QF6': 'B', 'QG1': 'B',
             'QG2': 'B', 'QG3': 'A', 'QG4': 'A'}
CAMBIATE_G8 = {'QE4': 'C', 'QE6': 'B', 'QF1': 'B', 'QF2': 'B', 'QF3': 'A', 'QF4': 'B', 'QG2': 'A'}


def test_scelte_delle_classi_c_g():
    for q, x in SCELTE_CG.items():
        s = S.SCELTE[q]
        assert s['scelta'] == x, q
        assert x in s['opzioni'] and s['principale'] in s['opzioni'], q
        assert s['stato'] == S.DECISO_23_12, q  # Vuby ha approvato tutte le proposte il 23-12-2026
        assert s['frase'] and '«' in s['frase'], q
        for e, lettere in s['etichette'].items():
            assert all(y in s['opzioni'] for y in lettere.split('/')), (q, e)
    # QD3: nessun caso e nessuna proposta, resta da decidere; QD4 (16 casi nell'intera classe) ha la proposta A
    assert 'QD3' not in S.SCELTE and 'QD4' in S.SCELTE
    assert S.giudica(['QD3']) == (['QD3'], []) and S.giudica([S.lettura('QD3', 'A')]) == ([], [])
    assert S.giudica([S.lettura('QD4', 'A')]) == ([], []) and S.giudica(['QD4']) == ([], [('QD4', 'B')])


def test_lettere_cambiate_nel_giro_8_hanno_il_motivo():
    # ogni lettera cambiata dice perche' (conto dell'intera classe) e qual era la lettera del giro 7
    for q, vecchia in CAMBIATE_G8.items():
        s = S.SCELTE[q]
        assert s['scelta'] != vecchia and s['scelta'] == SCELTE_CG[q], q
        assert 'intera classe' in s['motivo'] and f'giro 7: {vecchia}' in s['motivo'], q
    assert 'Fino al ripristino le allerte restano ferme' in S.SCELTE['QF5']['motivo']
    assert S.SCELTE['QF5']['etichette'] == {'QF5': 'B'} and S.SCELTE['QF5']['principale'] == 'A'


@pytest.mark.parametrize('classe', sorted(DOMANDE_CG))
def test_ogni_domanda_del_modello_ha_la_scelta(classe):
    nome = f'modello_{classe.lower()}'
    spec = importlib.util.spec_from_file_location(f'scelte_{nome}', _CARTELLA / f'{nome}.py')
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    domande = set(getattr(mod, 'DOMANDE', None) or {k for k in mod.REGOLE if k.startswith('Q')})
    assert set(DOMANDE_CG[classe]) <= domande | {'QE8'}
    assert domande - set(DOMANDE_CG[classe]) <= {'QD3'}


def test_etichette_di_lettura():
    # 'Q=lettere': vale solo con la scelta fra le lettere; senza scelta non conta (ne' rimasta ne' respinta)
    assert S.giudica([S.lettura('QE4', 'A', 'C')]) == ([], [])
    assert S.giudica([S.lettura('QE4', 'B', 'C')]) == ([], [('QE4', 'B/C')])
    assert S.giudica([S.lettura('QE4', 'A')]) == ([], [])
    assert S.giudica([S.lettura('QD1', 'A'), 'QD2C', 'QD6']) == ([], [('QD1', 'A')])
    assert S.giudica(['QC1', S.lettura('QC1', 'A')]) == ([], [('QC1', 'B')])
    assert S.accettata(['QG1']) == (True, True) and S.accettata(['QG2']) == (True, True)
    assert S.accettata([S.lettura('QG2', 'A')]) == (False, False)
    assert S.motivo('QE4', 'B/C', 'x').startswith('QE4 scelta A (deciso: Vuby ha approvato la proposta il 23-12-2026')
    # le etichette di B e P sono quelle di prima (una lettera)
    assert S.ETICHETTE['QP5'] == ('QP', ('B1',)) and S.giudica(['QP5']) == ([], [('QP', 'B1')])


# ---------------------------------------------------------------------------------------------- casi costruiti
def _c(i, args):
    return TC._v(i, TC._grezzo(*args))


def _d(i, v0, azioni):
    k = TD.caso(i)
    return TD.D.valuta(k, TD.grezzo(v0, k['L'], azioni, k['end']))


def _e(i, azioni):
    k = TE.D.caso_da_id(i)
    return TE.D.valuta(k, TE.grezzo(k['s0'], k['L'], azioni))


def _g(i, azioni):
    k = TG.D.caso_da_id(i)
    return TG.D.valuta(k, TG.grezzo(k['s0'], k['L'], azioni, k['end']))


_QC1 = 'C|CONG|s0|a2|L0.5|card_u|3|16.0|card_u|0|20.0'
_QC1_CMD = [(10.0, 0, 'ha'), (16.0, 3, 'user'), (17.0, 0, 'ha'), (20.0, 0, 'user'), (26.0, 3, 'ha')]
_QC1_VEL = [(16.5, 3, 'cmd_user'), (17.5, 0, 'cmd_ha'), (26.5, 3, 'cmd_ha')]
_FQF2 = 'F|C|CONG|s1|L0.5|D60|V1|press|6|140.0'

# (domanda, lettera della lettura, valuta) -> la lettura costruita e' giusta solo con quella scelta
CASI = [
    ('QC1', 'A', lambda: _c(_QC1, (0, 3, _QC1_CMD, _QC1_VEL, [(17.0, 3), (18.0, 0), (27.0, 3)]))),
    ('QC1', 'B', lambda: _c(_QC1, (0, 0, _QC1_CMD[:-1], _QC1_VEL[:-1], [(17.0, 3), (18.0, 0)]))),
    ('QD1', 'A', lambda: _d('D|HP|SS|UMID|a2|L0.5|-', 0, [('ha', 34.0, 1), ('ha', 102.0, 0)])),
    ('QD1', 'B', lambda: _d('D|HP|SS|UMID|a2|L0.5|-', 0, [('ha', 38.0, 1), ('ha', 102.0, 0)])),
    ('QD6', 'A', lambda: _d('D|HP|FS|UMID|a0|L0.5|-', 7, [('ha', 64.0, 1), ('ha', 102.0, 0)])),
    ('QD6', 'B', lambda: _d('D|HP|FS|UMID|a0|L0.5|-', 7, [('ha', 64.0, 0)])),
    ('QD7', 'A', lambda: _d('D|HP|SS|CO2|a2|L0.5|card_u|1|16.0', 0, [('card', 16.0, 1)])),
    ('QD7', 'B', lambda: _d('D|HP|SS|CO2|a2|L0.5|card_u|1|16.0', 0, [('card', 16.0, 1), ('ha', 58.0, 0)])),
    ('QE2', 'A', lambda: _e('E|CO2|ON|I|s0|f3|L0.5|-', [('ha', 109.0, 1), ('ha', 127.26, 3), ('ha', 242.26, 0)])),
    ('QE2', 'B', lambda: _e('E|CO2|ON|I|s0|f3|L0.5|-', [('ha', 109.0, 1), ('ha', 127.26, 3), ('ha', 141.0, 0),
                                                         ('ha', 242.26, 0)])),
    ('QE6', 'A', lambda: _e('E|CONG|ON|T|s2|f3|L0.5|press|4|278.8', [('ha', 89.0, 0), ('press', 278.8, 4),
                                                                      ('ha', 280.0, 0)])),
    ('QE6', 'B', lambda: _e('E|CONG|ON|T|s2|f3|L0.5|press|4|278.8', [('ha', 89.0, 0), ('press', 278.8, 4)])),
    ('QE8', 'A', lambda: _e('E|CONG|ON|T|s2|f3|L0.5|press|4|127.5', [('ha', 89.0, 0), ('press', 127.5, 4),
                                                                      ('ha', 129.0, 0)])),
    ('QE8', 'B', lambda: _e('E|CONG|ON|T|s2|f3|L0.5|press|4|127.5', [('ha', 89.0, 0), ('press', 127.5, 4)])),
    ('QE7', 'A', lambda: _e('E|CONG|ON|SI|s2|f3|L0.5|126.0', [('ha', 126.0, 0), ('ha', 142.0, 3), ('ha', 242.26, 0)])),
    ('QE7', 'B', lambda: _e('E|CONG|ON|SI|s2|f3|L0.5|126.0', [('ha', 127.26, 3), ('ha', 131.31, 0), ('ha', 142.0, 3),
                                                               ('ha', 242.26, 0)])),
    ('QG1', 'A', lambda: _g('G|CO2|s3|a2|L0.5|-|18.0', [('ha', 18.0, 0), ('ha', 30.0, 1), ('ha', 50.0, 0)])),
    ('QG1', 'B', lambda: _g('G|CO2|s3|a2|L0.5|-|18.0', [])),
    ('QG2', 'A', lambda: _g('G|UMID|s3|a6|L0.5|-|38.3', [('ha', 38.0, 3), ('ha', 42.4, 0)])),
    ('QG2', 'B', lambda: _g('G|UMID|s3|a6|L0.5|-|38.3', [('ha', 38.0, 3), ('ha', 86.0, 3)])),
    ('QG4', 'A', lambda: _g('G|PDR|s1|a2|L0.5|c4|32.5', [('ha', 26.0, 0), ('card', 32.0, 4), ('ha', 32.5, 0)])),
    ('QG4', 'B', lambda: _g('G|PDR|s1|a2|L0.5|c4|32.5', [('ha', 26.0, 0), ('card', 32.0, 4), ('ha', 32.5, 0),
                                                          ('ha', 34.4, 4), ('ha', 52.5, 0), ('ha', 74.0, 4)])),
]


def _altra(q, x):
    return next(y for y in sorted(S.SCELTE[q]['opzioni']) if y != x)


@pytest.mark.parametrize('q,x,valuta', CASI, ids=[f'{c[0]}-{c[1]}' for c in CASI])
def test_scelta_e_una_riga(q, x, valuta, monkeypatch):
    """Con la scelta di oggi: giusto se la lettura e' quella scelta, altrimenti sbagliato col motivo della scelta;
    cambiando SOLO la lettera in SCELTE l'esito si rovescia."""
    v = valuta()
    if x == SCELTE_CG[q]:
        assert v['esito'] == 'giusto', v
    else:
        assert v['esito'] == 'sbagliato' and v['motivi'][0].startswith(f'{q} scelta {SCELTE_CG[q]}'), v
    monkeypatch.setitem(S.SCELTE[q], 'scelta', x)
    assert valuta()['esito'] == 'giusto'
    monkeypatch.setitem(S.SCELTE[q], 'scelta', _altra(q, x))
    v = valuta()
    assert v['esito'] == 'sbagliato' and v['motivi'][0].startswith(f'{q} scelta '), v


def test_qd2_c_e_il_codice_di_oggi():
    # QD2 = C: ripresa dopo il Congelamento dalla fine dell'allerta (B), dopo il Lim. Δ PdR dal cambio delle condizioni
    # (A: rientro a 58 s + 24 s); le altre due combinazioni sono sbagliate col motivo di QD2
    cong = 'D|CP|SF|CONG|a2|L0.5|-'
    assert _d(cong, 0, [('ha', 10.0, 0), ('ha', 26.0, 0), ('ha', 50.5, 7)])['esito'] == 'giusto'
    assert _d(cong, 0, [('ha', 10.0, 0), ('ha', 26.0, 0), ('ha', 34.0, 7)])['motivi'][0].startswith('QD2 scelta C')
    assert _d('D|HP|SF|PDR|a2|L0.5|-', 0, [('ha', 82.0, 7)])['esito'] == 'giusto'
    assert _d('D|HP|SF|PDR|a2|L0.5|-', 0, [('ha', 98.0, 7)])['motivi'][0].startswith('QD2 scelta C')


def test_qe4_a_senza_e_con_la_scelta():
    # QE4 = A (giro 8): a fine PdR resta 0 senza e con una velocita' scelta durante il PdR prima dell'uscita dalla
    # fascia; il ripristino della scelta (B, e C con la scelta) e' sbagliato col motivo di QE4
    senza = 'E|PDR|ON|F|s2|f3|L0.5|-'
    assert _e(senza, [('ha', 127.26, 3), ('ha', 229.0, 0), ('ha', 242.26, 0)])['esito'] == 'giusto'
    v = _e(senza, [('ha', 127.26, 3), ('ha', 229.0, 0), ('ha', 242.26, 0), ('ha', 295.0, 3)])
    assert v['esito'] == 'sbagliato' and v['motivi'][0].startswith('QE4 scelta A'), v
    con = 'E|PDR|ON|F|s2|f3|L0.5|card_u|5|229.4'
    az = [('ha', 127.26, 3), ('ha', 229.0, 0), ('card', 229.4, 5), ('ha', 242.26, 0)]
    assert _e(con, az)['esito'] == 'giusto'
    v = _e(con, az + [('ha', 295.0, 5)])
    assert v['esito'] == 'sbagliato' and v['motivi'][0].startswith('QE4 scelta A'), v


def test_qf2_a():
    c = TF.D.caso_da_id(_FQF2)
    log = [[10.0, 'cmd', '0000000', 'ha', 1], [10.5, 'speed', 0, 'cmd_ha', 1], [60.0, 'power', 'off', 'power_off', 0],
           [120.0, 'speed', 0, 'power_on', 0], [140.0, 'speed', 6, 'user', 0], [161.05, 'cmd', '0000000', 'ha', 6],
           [161.55, 'speed', 0, 'cmd_ha', 6], [190.0, 'cmd', '0000006', 'ha', 0], [190.5, 'speed', 6, 'cmd_ha', 0]]
    raw = [[0.0, '00001'], [10.95, '00000'], [63.95, 'unavailable'], [123.95, '00000'], [143.95, '00006'],
           [162.05, '00000'], [191.0, '00006']]
    ip = [[73.0, 'OFF-Line'], [129.05, 'ON-Line']]
    g = dict(log=log, raw=raw, ip=ip, seen=[[0.0, 1]], snaps={'final': [6, True]})
    # la scelta 6 resta fino allo scadere dei 32 s (B): con QF2 = A (giro 8) e' sbagliato col motivo di QF2
    v = TF.D.valuta(c, g)
    assert v['esito'] == 'sbagliato' and v['motivi'][0].startswith('QF2 scelta A'), v


def test_classi_a_b_p_non_cambiano():
    # le etichette delle classi B e P passano da giudica come prima (una lettera, nessuna etichetta di lettura)
    for q in ('QB12', 'QB7', 'QB5', 'QB10', 'QB11', 'QB9', 'QP', 'QP4'):
        assert q in S.SCELTE
    assert S.giudica(['QB12']) == ([], [])
    assert S.giudica(['QB11']) == ([], [('QB11', 'B')])
    assert S.giudica([], ('QB7',)) == ([], [('QB7', 'A')])
    assert S.giudica([], ('QB10',)) == ([], [])
