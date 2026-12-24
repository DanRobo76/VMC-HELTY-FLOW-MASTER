"""Classe T del controllo completo (giro «tre scelte», 24-12-2026): una allerta e tre scelte di fila.

Conto esatto (32.768.000), id avanti e indietro, sottoclassi, agganci in dominio.py; il modello della Classe C con N scelte
(modello_c.scelte_caso) da' per i casi C le stesse due scelte di prima; le domande nuove del primo campione T (QC10,
QC11, QC12, QC13) sono in modello_c.DOMANDE e in modello_scelte.SCELTE con la proposta e la frase del Foglio.
"""
from __future__ import annotations

import os
import random
import sys

QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(QUI, '..', 'strumenti', 'verifica_completa'))
import dominio as D  # noqa: E402
import dominio_t as T  # noqa: E402
import modello_c as MC  # noqa: E402
import modello_scelte as S  # noqa: E402


def test_conto_esatto():
    assert T.conta() == D.conta('T') == 32_768_000
    for A, n in (('CO2', 120), ('UMID', 80)):
        t1, d1 = T._t1_d1(A)
        assert len(d1) == n
    assert len(T.TERNE_FONTI) == 8 and len(T.TERNE_VEL) == 64 and len(T.D2) == 80
    assert 2 * 2 * 8 * 64 * (120 + 80) * 80 == 32_768_000


def test_id_avanti_e_indietro():
    rnd = random.Random(24122026)
    visti = {}
    for i in [0, 1, 79, 80, T.conta() - 1] + [rnd.randrange(T.conta()) for _ in range(3000)]:
        x = T.caso(i)
        assert x['id'].startswith('T|') and visti.setdefault(x['id'], i) == i
        assert T.indice(x['id']) == i == D.indice(x['id'])
        y = D.caso_da_id(x['id'])
        assert y['id'] == x['id'] and len(y['scelte']) == 3
        t = [s[0] for s in y['scelte']]
        assert t[0] < t[1] < t[2]
        assert D.sottoclasse(y).startswith(f"T/{y['A']}/")


def test_scelte_caso_classe_c_invariata():
    x = D.caso_da_id('C|CO2|s0|a2|L0.5|card_u|3|24.0|press|0|30.5')
    assert MC.scelte_caso(x) == [(24.0, 'card_u', 3), (30.5, 'press', 0)]
    y = D.caso_da_id('T|CO2|s0|a2|L3.7|card_u|3|24.0|press|0|30.5|card_u|6|33.0')
    assert MC.scelte_caso(y) == [(24.0, 'card_u', 3), (30.5, 'press', 0), (33.0, 'card_u', 6)]


def test_domande_nuove_del_giro_t1():
    proposte = {'QC10': 'A', 'QC11': 'C', 'QC12': 'A', 'QC13': 'B'}
    for q, x in proposte.items():
        s = S.SCELTE[q]
        assert q in MC.DOMANDE and s['scelta'] == x and s['stato'] == S.DECISO_24_12, q
        assert x in s['opzioni'] and s['principale'] in s['opzioni'] and '«' in s['frase'], q
    # etichette: la lettura respinta dalla proposta nomina la domanda
    assert S.giudica(['QC10']) == ([], [('QC10', 'B')]) and S.giudica([S.lettura('QC10', 'A')]) == ([], [])
    assert S.giudica(['QC12']) == ([], [('QC12', 'B')]) and S.giudica([S.lettura('QC12', 'A')]) == ([], [])
    assert S.giudica([S.lettura('QC11', 'B', 'C')]) == ([], []) and S.giudica([S.lettura('QC13', 'B')]) == ([], [])
    for r in ('RC_arrivo', 'RC_tasto_viaggio'):
        assert r in MC.REGOLE_C
