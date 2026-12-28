"""Classe C01 del controllo completo: una allerta e DUE scelte, la PRIMA a ogni 0,1 s (28-12-2026, prima della 10.3.17).

Perche'. La Classe C (dominio_c.py) prova la prima scelta in 6 punti intorno ai comandi dell'automazione (1 s prima e
0,5 s dopo l'avvio, 6 s dopo l'avvio, 1 s prima del rientro, 1 s prima e 0,5 s dopo il comando di fine) e la seconda a
ogni 0,1 s dopo la prima. Vuby (28-12-2026 14:03Z, «ok») ha chiesto di provare prima della 10.3.17 anche la prima scelta a
ogni 0,1 s: questa classe ne aggiunge tutti gli altri istanti.

Dominio: come la Classe C (stesse allerte Congelamento, Δ Temp., Inquinanti CO₂, Lim. Δ PdR, Umidita' con avvio Notturna;
s0 in {0, 3}; VMC 0,5 / 3,7 s; fonti (f1, f2) in {card_u, press}²; velocita' (c1, c2) in {0, 1, 3, Notturna}²; stessi
sensori, tempi, scenario e modello modello_c.py) con:
- prima scelta t1 a ogni 0,1 s da t_a - 1,0 (ultimo secondo dell'attesa d'avvio, come il punto «avvio-») a t_e + 0,5
  (comando di fine in viaggio, come il punto «fine+»), SENZA gli istanti che sono gia' punti della Classe C (quei casi
  sono gia' nel controllo completo, con le stesse seconde scelte o con piu' seconde scelte nel punto «durante»);
- seconda scelta t2 = t1 + d, d a passo 0,1 s: 0,1..8,0 s (80 istanti), come i punti della Classe C fuori da «durante».

Conto esatto (senza generare i casi): per ogni istante t1 2 s0 x 2 L x 4 coppie di fonti x 16 coppie di velocita' x
80 seconde scelte = 20.480 casi. Istanti t1 della griglia (estremi compresi): Congelamento 176, Δ Temp. 256,
Inquinanti 336, Lim. Δ PdR 496, Umidita' 496 = 1.760 (griglia intera 36.044.800 casi), di cui 29 punti della Classe C
(5 per il Congelamento, senza rientro, e 6 per le altre: 593.920 casi gia' provati); 1.731 istanti nuovi:
1.731 x 20.480 = 35.450.880 casi.

id: C01|<allerta>|s<s0>|a<avvio>|L<L>|<f1>|<c1>|<t1>|<f2>|<c2>|<t2>; i casi hanno classe 'C' (classe madre: scenario,
valuta del modello modello_c.py) e sottoclasse C01/<allerta>/<fase della prima scelta> con fase in {attesa_avvio,
durante, attesa_fine, dopo_la_fine}.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dominio_c as DC  # noqa: E402

PASSO = DC.PASSO
D = DC._ds(1, 80)                       # seconde scelte: 0,1..8,0 s dopo la prima
COPPIE_VEL = DC.COPPIE_VEL
COPPIE_FONTI = DC.COPPIE_FONTI
NOME = 'C01'
DESCRIZIONE = (
    "Due scelte con la prima a ogni 0,1 s (dominio_c01.py, modello_c.py): come la Classe C (allerte Congelamento, "
    "Δ Temp., Inquinanti CO₂, Lim. Δ PdR, Umidità con avvio Notturna; s0 in {0, 3}; VMC 0,5/3,7 s; fonti finestra "
    "Telecomando / App o telecomando della VMC; velocità in {0, 1, 3, Notturna}) con la prima scelta a ogni 0,1 s da "
    "1 s prima del comando d'avvio a 0,5 s dopo il comando di fine, senza i 6 punti già nella Classe C, e la seconda "
    "0,1-8,0 s dopo la prima a passo 0,1 s: 35.450.880 casi (griglia intera 36.044.800, di cui 593.920 già nella "
    "Classe C).")


def istanti(A, nuovi=True):
    """Istanti t1 della griglia dell'allerta (nuovi=True: senza i punti della Classe C)."""
    t_on, t_a, t_off, t_e = DC.tempi(A)
    lo, hi = round(t_a - 1.0, 1), round(t_e + 0.5, 1)
    n = int(round((hi - lo) / PASSO))
    tutti = [round(lo + k * PASSO, 1) for k in range(n + 1)]
    if not nuovi:
        return tutti
    punti = {t for _, t, _ in DC.punti(A)}
    return [t for t in tutti if t not in punti]


def _blocchi():
    out = []
    for A in DC.ALLERTE:
        for s0 in DC.S0:
            for L in DC.LAT:
                for t1 in istanti(A):
                    for f1, f2 in COPPIE_FONTI:
                        out.append((A, s0, L, t1, f1, f2))
    return out


_BLOCCHI = _blocchi()
_PER_BLOCCO = len(COPPIE_VEL) * len(D)
_TOT = len(_BLOCCHI) * _PER_BLOCCO
_PER_CHIAVE = {b: i for i, b in enumerate(_BLOCCHI)}
CLASSI = {NOME: DESCRIZIONE}


def conta(classe=NOME):
    if classe != NOME:
        raise KeyError(classe)
    return _TOT


def fase(A, t1):
    t_on, t_a, t_off, t_e = DC.tempi(A)
    if t1 < t_a:
        return 'attesa_avvio'
    if t1 < t_off:
        return 'durante'
    if t1 < t_e:
        return 'attesa_fine'
    return 'dopo_la_fine'


def _id(A, s0, L, f1, c1, t1, f2, c2, t2):
    return f'{NOME}|{A}|s{s0}|a{DC._avvio(A)}|L{L}|{f1}|{c1}|{t1:.1f}|{f2}|{c2}|{t2:.1f}'


def caso(i):
    if not 0 <= i < _TOT:
        raise IndexError(i)
    b, j = divmod(i, _PER_BLOCCO)
    A, s0, L, t1, f1, f2 = _BLOCCHI[b]
    ci, k = divmod(j, len(D))
    c1, c2 = COPPIE_VEL[ci]
    t2 = round(t1 + D[k], 1)
    t_on, t_a, t_off, t_e = DC.tempi(A)
    c = dict(classe='C', A=A, s0=s0, avvio=DC._avvio(A), L=L, punto=fase(A, t1), t_on=t_on, t_off=t_off,
             src=f1, c=c1, t_c=t1, src2=f2, c2=c2, t_c2=t2, d=D[k], tratto=NOME)
    c['id'] = _id(A, s0, L, f1, c1, t1, f2, c2, t2)
    c['end'] = round(max(t_e, t2) + DC.DOPO + DC.CODA, 1)
    c['n'] = i
    return c


def indice(id_caso):
    p = id_caso.split('|')
    if len(p) != 11 or p[0] != NOME:
        raise KeyError(id_caso)
    A, s0, L = p[1], int(p[2][1:]), float(p[4][1:])
    f1, c1, t1, f2, c2, t2 = p[5], int(p[6]), round(float(p[7]), 1), p[8], int(p[9]), float(p[10])
    b = _PER_CHIAVE.get((A, s0, L, t1, f1, f2))
    if b is None or int(p[3][1:]) != DC._avvio(A) or (c1, c2) not in COPPIE_VEL:
        raise KeyError(id_caso)
    d = round(t2 - t1, 1)
    if d not in D:
        raise KeyError(id_caso)
    return b * _PER_BLOCCO + COPPIE_VEL.index((c1, c2)) * len(D) + D.index(d)


def caso_da_id(id_caso):
    c = caso(indice(id_caso))
    if c['id'] != id_caso:
        raise KeyError(id_caso)
    return c


def elenca(classe=NOME, da=0, a=None):
    tot = conta(classe)
    a = tot if a is None else min(a, tot)
    for i in range(max(0, da), a):
        yield caso(i)
