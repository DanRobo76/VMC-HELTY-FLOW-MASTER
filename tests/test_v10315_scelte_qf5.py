"""10.3.15, giro 8 (g8-mod2): domanda nuova QF5 del Black-Out (modello_f._qf5) e scelta QF5 = B.

QF5: avvio o fine di un'allerta mentre Home Assistant vede la VMC OFF-Line e la memoria del Black-Out resta accesa fino
al ripristino. A) le allerte partono e finiscono col loro TIMING dal sensore, il comando ripetuto arriva al ritorno; B)
(il codice, «Fino al ripristino le allerte restano ferme») non partono e non finiscono fino al ripristino, poi partono o
finiscono con la loro attesa dal ripristino; un sensore rientrato prima non le fa partire. Proposta B.

Registri: due casi del campione del giro 8 (codice 8f13875, simulatore), copiati qui (nessun simulatore nel test).
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest

_TESTS = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("qf5_classe_f", _TESTS / "test_v10315_classe_f.py")
TF = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(TF)
S = sys.modules["modello_scelte"]
MF = sys.modules["modello_f"]

# Inquinanti 10-42 s (avvio a 18 s, prima che Home Assistant veda la VMC OFF-Line a 23 s), Black-Out rilevato
# 10,1-70,1 s: la fine (42 + 8 s) resta ferma; al ripristino (111,05 s) la VMC va alla velocita' in uso (1) e la fine
# arriva con la sua attesa dal ripristino (123,1 s)
_FINE = ('F|S|CO2|s0|L0.5|D60|R|10.1', dict(
    ip=[[23.0, 'OFF-Line'], [79.05, 'ON-Line']],
    raw=[[13.95, 'unavailable'], [73.95, '00000'], [112.05, '00001'], [123.95, '00000']],
    seen=[[0.0, 0], [13.95, 0], [73.95, 0], [112.05, 1], [123.95, 0]], snaps={'final': [0, True]},
    log=[[10.1, 'power', 'off', 'power_off', 0]] + [[18.0 + 4.05 * i, 'cmd', '0000001', 'ha', 0] for i in range(10)]
    + [[70.1, 'speed', 0, 'power_on', 0], [111.05, 'cmd', '0000001', 'ha', 0], [111.55, 'speed', 1, 'cmd_ha', 0],
       [123.1, 'cmd', '0000000', 'ha', 1], [123.6, 'speed', 0, 'cmd_ha', 1]]))

# Lim. Δ PdR oltre soglia 10-58 s, Black-Out 10,1-70,1 s, ritorno a Velocita' 1: il PdR non parte mai (sensore
# rientrato prima del ripristino), al rimando (111,05 s) torna la Velocita' 2
_MAI = ('F|S|PDR|s2|L0.5|D60|V1|10.1', dict(
    ip=[[23.0, 'OFF-Line'], [79.05, 'ON-Line']],
    raw=[[13.95, 'unavailable'], [73.95, '00001'], [112.05, '00002']],
    seen=[[0.0, 2], [13.95, 2], [73.95, 1], [112.05, 2]], snaps={'final': [2, True]},
    log=[[10.1, 'power', 'off', 'power_off', 2], [70.1, 'speed', 1, 'power_on', 2], [111.05, 'cmd', '0000002', 'ha', 1],
         [111.55, 'speed', 2, 'cmd_ha', 1]]))


def _valuta(caso):
    i, g = caso
    return TF.D.valuta(TF.D.caso_da_id(i), g)


def test_qf5_scelta_b_nelle_scelte():
    s = S.SCELTE['QF5']
    assert s['scelta'] == 'B' and s['principale'] == 'A' and s['etichette'] == {'QF5': 'B'}
    assert 'QF5' in MF.DOMANDE and '«' in s['frase']


@pytest.mark.parametrize('caso', [_FINE, _MAI], ids=['fine_ferma', 'avvio_mai'])
def test_qf5_b_giusto_a_sbagliato(caso, monkeypatch):
    # con QF5 = B il codice (allerte ferme fino al ripristino) e' giusto; con A e' sbagliato col motivo di QF5
    assert _valuta(caso)['esito'] == 'giusto'
    if caso is _MAI:
        # giro 9 (g9-mod): con QF3 = B l'attesa d'avvio riparte dal ritorno ON-Line (79,05 + 16 s), dopo il rientro del
        # sensore (58 s): il PdR non parte nemmeno con QF5 = A (modello_f._qf3, 'mai'). Le due letture di QF5 si
        # separano solo con QF3 = A (TIMING dal sensore: avvio a 26 s, comando ripetuto fino al ritorno)
        monkeypatch.setitem(S.SCELTE['QF5'], 'scelta', 'A')
        assert _valuta(caso)['esito'] == 'giusto'
        monkeypatch.setitem(S.SCELTE['QF3'], 'scelta', 'A')
    monkeypatch.setitem(S.SCELTE['QF5'], 'scelta', 'A')
    v = _valuta(caso)
    # _MAI: il codice segue QF5 B o QF3 B ('mai'): il motivo nomina l'una o l'altra
    assert v['esito'] == 'sbagliato' and v['motivi'][0][:12] in ('QF5 scelta A', 'QF3 scelta A'), v
    assert caso is _MAI or v['motivi'][0].startswith('QF5 scelta A'), v


def test_qf5_lettura_a_resta_possibile():
    # la lettura A (TIMING dal sensore) e' ancora nel modello: il PdR che parte a 26 s col comando ripetuto, arrivato al
    # ritorno, e' giusto con QF5 = A e sbagliato con QF5 = B (motivo di QF5)
    i, g = _MAI
    k = TF.D.caso_da_id(i)
    F = MF.M.Fatti(g, k['s0'])
    B = MF.FattiBO(k, g, F)
    assert B.memoria and abs(B.t_cf - 23.0) < 1e-6 and abs(B.t_R - 111.05) < 1e-6
    assert MF._qf5_tempi(k, B, B.t_R + MF.GIRO) == 'mai'
    nomi = [a.nome for a in MF.prevedi(k, F, B)]
    assert any('QF5_B' in n for n in nomi) and any('QF5_B' not in n for n in nomi)


def test_qf5_non_tocca_la_fine_che_stava_gia_finendo():
    # A23 «SE IL BLACK-OUT ARRIVA MENTRE UN'ALLERTA STA FINENDO, TORNA ALLA VELOCITA' DI FINE ALLERTA»: la fine non
    # riparte con la sua attesa dal ripristino. Giro 9 (g9-mod): con la lettura B (allerte ferme fino al ripristino) la
    # fine non parte prima del ripristino e al ripristino la VMC va alla velocita' di fine allerta ('finendo')
    i, g = _MAI
    k = dict(TF.D.caso_da_id(i), t_on=0.5, t_off=9.0)       # avvio a 16,5 s, rientro a 9 s (prima del taglio a 10,1 s)
    F = MF.M.Fatti(g, 2)
    B = MF.FattiBO(k, g, F)
    t_gf = B.t_R + MF.GIRO
    assert MF._qf5_tempi(k, B, t_gf) == ['finendo']
    # rientro a 11 s, dopo il taglio: la fine (27 s, dopo l'OFF-Line delle 23 s) resta ferma fino al ripristino
    k = dict(k, t_off=11.0)
    assert MF._qf5_tempi(k, B, t_gf) == (0.5, t_gf)
