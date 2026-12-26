"""Classe T4 del controllo completo (giro «quattro scelte», 26-12-2026): i casi della Classe T con una 4a scelta, a giri.

Conto esatto di ogni giro (9 da 3.276.800 e T4_R9 da 3.272.704: i 4.096 casi T con la 3a scelta al limite della griglia
hanno indice = 9 mod 10), 4a scelta dentro la griglia della 3a scelta della Classe T, id avanti e indietro, agganci in
dominio.py (classe madre 'T': scenario, valuta e sottoclasse della Classe T con quattro scelte).
"""
from __future__ import annotations

import os
import random
import sys

QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(QUI, '..', 'strumenti', 'verifica_completa'))
import dominio as D  # noqa: E402
import dominio_t as T  # noqa: E402
import dominio_t4 as T4  # noqa: E402
import modello_c as MC  # noqa: E402


def test_conto_esatto_dei_giri():
    conti = [D.conta(f'T4_R{r}') for r in range(10)]
    assert conti == [3_276_800] * 9 + [3_272_704]
    assert sum(conti) == T.conta() - 4096 == 32_763_904
    assert all(i % 10 == 9 for i in T4._LIMITE_I)
    for i in T4._LIMITE_I[:50]:
        x = T.caso(i)
        assert x['t_c3'] == T4.LIMITE[x['A']]
        assert T4.caso_t4(i) is None


def test_quarta_scelta_nella_griglia_e_id():
    rnd = random.Random(26122026)
    for _ in range(400):
        r = rnd.randrange(10)
        n = D.conta(f'T4_R{r}')
        k = rnd.randrange(n)
        (x,) = list(D.elenca(f'T4_R{r}', k, k + 1))
        assert x['classe'] == 'T' and x['id'].startswith('T4|')
        t3, t4 = x['t_c3'], x['t_c4']
        assert 0.1 - 1e-9 <= round(t4 - t3, 1) <= 8.0 + 1e-9
        assert t4 <= T4.LIMITE[x['A']] + 1e-9
        assert x['src4'] in T.FONTI and x['c4'] in T.VEL
        assert len(MC.scelte_caso(x)) == 4
        assert D.caso_da_id(x['id'])['id'] == x['id']
        assert x['end'] >= t4
        s = D.scenario(x)
        assert [t4, [x['src4'], x['c4']]] in s['timeline']
        assert D.sottoclasse(x).startswith('T/')


def test_elenca_salta_i_casi_al_limite():
    xs = list(D.elenca('T4_R9', 0, 2000))
    assert len(xs) == 2000 and len({x['id'] for x in xs}) == 2000
    assert 'T4_R0' in D.CLASSI and 'T4_R9' in D.CLASSI
