"""Classe C01 del controllo completo (28-12-2026): due scelte con la prima a ogni 0,1 s.

Conto esatto, istanti della prima scelta (griglia da 1 s prima del comando d'avvio a 0,5 s dopo il comando di fine, senza
i punti della Classe C), seconda scelta 0,1-8,0 s dopo, id avanti e indietro e agganci in dominio.py (classe madre 'C').
"""
from __future__ import annotations

import os
import random
import sys

QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(QUI, '..', 'strumenti', 'verifica_completa'))
import dominio as D  # noqa: E402
import dominio_c as DC  # noqa: E402
import dominio_c01 as C01  # noqa: E402


def test_conto_esatto():
    per_istante = len(DC.S0) * len(DC.LAT) * len(DC.COPPIE_FONTI) * len(DC.COPPIE_VEL) * 80
    assert per_istante == 20_480
    griglia = {A: len(C01.istanti(A, nuovi=False)) for A in DC.ALLERTE}
    assert griglia == {'CONG': 176, 'DELTA': 256, 'CO2': 336, 'PDR': 496, 'UMID': 496}
    assert sum(griglia.values()) * per_istante == 36_044_800
    nuovi = sum(len(C01.istanti(A)) for A in DC.ALLERTE)
    assert nuovi == 1_731 and D.conta('C01') == nuovi * per_istante == 35_450_880


def test_istanti_senza_i_punti_della_classe_c():
    for A in DC.ALLERTE:
        t_on, t_a, t_off, t_e = DC.tempi(A)
        tutti, nuovi = C01.istanti(A, nuovi=False), C01.istanti(A)
        assert tutti[0] == round(t_a - 1.0, 1) and tutti[-1] == round(t_e + 0.5, 1)
        punti = {t for _, t, _ in DC.punti(A)}
        assert punti <= set(tutti) and not punti & set(nuovi)
        assert len(tutti) - len(nuovi) == len(punti)


def test_casi_id_e_agganci():
    rnd = random.Random(28122026)
    n = D.conta('C01')
    for _ in range(500):
        k = rnd.randrange(n)
        (x,) = list(D.elenca('C01', k, k + 1))
        assert x['classe'] == 'C' and x['id'].startswith('C01|') and x['n'] == k
        assert 0.1 <= round(x['t_c2'] - x['t_c'], 1) <= 8.0
        assert D.indice(x['id']) == k and D.caso_da_id(x['id'])['id'] == x['id']
        assert D.sottoclasse(x).startswith(f"C01/{x['A']}/")
        s = D.scenario(x)
        assert [e[1] for e in s['timeline'] if e[1][0] in ('card_u', 'press')] == [[x['src'], x['c']], [x['src2'], x['c2']]]
