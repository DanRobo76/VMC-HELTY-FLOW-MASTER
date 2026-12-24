"""Classe T del controllo completo: una allerta e TRE scelte di fila (giro «tre scelte», 24-12-2026).

Proposta approvata da Vuby il 24-12-2026 («esegui il consiglio»): dopo i 4.314.032 casi giusti della 10.3.15 (fino a due
scelte di fila, Classe C) si provano tre scelte di fila con la prima a meta' allerta, nelle due allerte in cui la VMC
segue le scelte e le memorizza con un TIMING (Inquinanti E6/A27/A28, Umidita' A21/G6-G13), dove una scelta puo' cadere
mentre la precedente aspetta ancora di essere memorizzata o mentre la VMC riparte dopo una Velocita' 0.

Il Foglio non ha regole proprie per la terza scelta: ogni scelta e' gestita dalle regole della sua fase partendo dallo
stato lasciato dalle scelte prima (A27 «SE NEL FRATTEMPO SI SCEGLIE UN'ALTRA VELOCITA' ... LA SCELTA VIENE GESTITA DALLE
REGOLE SOPRA», A27 N.B. «CONTA L'ULTIMO TASTO PREMUTO»). Il modello e' quello della Classe C (modello_c.py), che dal
giro «tre scelte» legge N scelte (modello_c.scelte_caso): la Classe C e' il caso N = 2.

Dominio (esaustivo sulle dimensioni scelte, sulla forma della Classe C):
- allerta in {Inquinanti CO₂, Umidita'} con i sensori, i tempi e le durate della Classe C (oltre soglia a 10,0 s;
  Inquinanti: comando d'avvio 18,0, rientro 42,0, comando di fine 50,0; Umidita': 38,0, 58,0, 86,0);
- velocita' di partenza s0 in {0, 3}; Umidita' con [Set Velocita' Umidita' di Avvio] = Notturna (6); VMC 0,5/3,7 s;
- fonti (f1, f2, f3) in {card_u, press}³ (finestra Telecomando / App Air Guard o telecomando della VMC);
- velocita' (c1, c2, c3) in {0, 1, 3, 6}³ (come la Classe C);
- prima scelta t1 = t_a + 6,0 (punto «durante» della Classe C: dopo il giro di conferma del comando d'avvio);
- seconda scelta t2 = t1 + d1 con i d del punto «durante» della Classe C: Inquinanti 0,1..12,0 s (120 istanti, fino
  alla memorizzazione della prima scelta + 4 s), Umidita' 0,1..8,0 s (80);
- terza scelta t3 = t2 + d2, d2 = 0,1..8,0 s a passo 0,1 s (80 istanti): cade prima o dopo la memorizzazione e il
  riavvio della seconda scelta, e fino al rientro e all'attesa della fine (Inquinanti fino a 44,0 s; Umidita' fino a
  60,0 s).

Conto (senza generare i casi): per allerta 2 s0 x 2 L x 8 fonti x 64 terne di velocita' x n(d1) x 80;
Inquinanti 2.048 x 120 x 80 = 19.660.800, Umidita' 2.048 x 80 x 80 = 13.107.200; totale **32.768.000**.

id: T|<allerta>|s<s0>|a<avvio>|L<L>|<f1>|<c1>|<t1>|<f2>|<c2>|<t2>|<f3>|<c3>|<t3>
(es. T|CO2|s0|a2|L3.7|card_u|3|24.0|press|0|30.5|card_u|6|33.0); sottoclasse T/<allerta>/<fase di t2>-<fase di t3>
(fasi di modello_c: durante, attesa_fine, dopo).
"""
from __future__ import annotations

import bisect
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dominio_c as DC  # noqa: E402
import modello as M  # noqa: E402

ALLERTE = ['CO2', 'UMID']
S0 = [0, 3]
LAT = [0.5, 3.7]
FONTI = ['card_u', 'press']
TERNE_FONTI = [(a, b, c) for a in FONTI for b in FONTI for c in FONTI]
VEL = [0, 1, 3, 6]
TERNE_VEL = [(a, b, c) for a in VEL for b in VEL for c in VEL]
PASSO = 0.1
D2 = [round(i * PASSO, 1) for i in range(1, 81)]          # 0,1..8,0 s dopo la seconda scelta
DOPO = DC.DOPO
CODA = DC.CODA

DESCRIZIONE = (
    "Una allerta e tre scelte di fila (dominio_t.py, modello_c.py con N scelte): allerta in {Inquinanti CO₂, Umidità} "
    "come nella Classe C; s0 in {0, 3}; Umidità con avvio Notturna; VMC 0,5/3,7 s; tre scelte (finestra Telecomando "
    "card_u / App o telecomando della VMC press) con velocità in {0, 1, 3, Notturna}; prima scelta 6 s dopo il comando "
    "d'avvio (punto «durante» della Classe C), seconda a 0,1-12 s (Inquinanti) o 0,1-8 s (Umidità) dalla prima, terza a "
    "0,1-8 s dalla seconda, a passo 0,1 s. 32.768.000 casi.")


def _t1_d1(A):
    for p, t1, ds in DC.punti(A):
        if p == 'durante':
            return t1, ds
    raise KeyError(A)


T1D1 = {A: _t1_d1(A) for A in ALLERTE}


def _blocchi():
    """Blocchi (A, s0, L, f1, f2, f3) in ordine fisso; ognuno ha 64 x n(d1) x 80 casi."""
    return [(A, s0, L) + f for A in ALLERTE for s0 in S0 for L in LAT for f in TERNE_FONTI]


_BLOCCHI = _blocchi()
_INI = []
_acc = 0
for _b in _BLOCCHI:
    _INI.append(_acc)
    _acc += len(TERNE_VEL) * len(T1D1[_b[0]][1]) * len(D2)
_TOT = _acc
_PER_CHIAVE = {b: i for i, b in enumerate(_BLOCCHI)}

CLASSI = {'T': DESCRIZIONE}


def conta(classe='T'):
    if classe != 'T':
        raise KeyError(classe)
    return _TOT


def _id(A, s0, L, sc):
    parti = '|'.join(f'{f}|{c}|{t:.1f}' for t, f, c in sc)
    return f'T|{A}|s{s0}|a{DC._avvio(A)}|L{L}|{parti}'


def caso(i):
    if not 0 <= i < _TOT:
        raise IndexError(i)
    b = bisect.bisect_right(_INI, i) - 1
    A, s0, L, f1, f2, f3 = _BLOCCHI[b]
    t1, d1s = T1D1[A]
    j = i - _INI[b]
    ci, r = divmod(j, len(d1s) * len(D2))
    k1, k2 = divmod(r, len(D2))
    c1, c2, c3 = TERNE_VEL[ci]
    t2 = round(t1 + d1s[k1], 1)
    t3 = round(t2 + D2[k2], 1)
    t_on, t_a, t_off, t_e = DC.tempi(A)
    sc = [(t1, f1, c1), (t2, f2, c2), (t3, f3, c3)]
    x = dict(classe='T', A=A, s0=s0, avvio=DC._avvio(A), L=L, punto='durante', t_on=t_on, t_off=t_off,
             src=f1, c=c1, t_c=t1, src2=f2, c2=c2, t_c2=t2, src3=f3, c3=c3, t_c3=t3, d=d1s[k1], d2=D2[k2],
             scelte=[[t, f, c] for t, f, c in sc])
    x['id'] = _id(A, s0, L, sc)
    x['end'] = round(max(t_e, t3) + DOPO + CODA, 1)
    x['n'] = i
    return x


def indice(id_caso):
    p = id_caso.split('|')
    if len(p) != 14 or p[0] != 'T':
        raise KeyError(id_caso)
    A, s0, L = p[1], int(p[2][1:]), float(p[4][1:])
    sc = [(p[5 + 3 * k], int(p[6 + 3 * k]), round(float(p[7 + 3 * k]), 1)) for k in range(3)]
    b = _PER_CHIAVE.get((A, s0, L, sc[0][0], sc[1][0], sc[2][0]))
    if b is None or int(p[3][1:]) != DC._avvio(A):
        raise KeyError(id_caso)
    t1, d1s = T1D1[A]
    terna = (sc[0][1], sc[1][1], sc[2][1])
    if terna not in TERNE_VEL or abs(sc[0][2] - t1) > 1e-6:
        raise KeyError(id_caso)
    try:
        k1 = d1s.index(round(sc[1][2] - sc[0][2], 1))
        k2 = D2.index(round(sc[2][2] - sc[1][2], 1))
    except ValueError:
        raise KeyError(id_caso) from None
    return _INI[b] + TERNE_VEL.index(terna) * len(d1s) * len(D2) + k1 * len(D2) + k2


def caso_da_id(id_caso):
    x = caso(indice(id_caso))
    if x['id'] != id_caso:
        raise KeyError(id_caso)
    return x


def elenca(classe='T', da=0, a=None):
    a = _TOT if a is None else min(a, _TOT)
    for i in range(max(0, da), a):
        yield caso(i)


def _fase(x, t):
    import modello_c
    return modello_c.fasi(x, t)[0]


def sottoclasse(x):
    return f"T/{x['A']}/{_fase(x, x['t_c2'])}-{_fase(x, x['t_c3'])}"


def scenario(x):
    """Scenario per il banco lean: setup e sensori della Classe C, le tre scelte nella timeline."""
    A, s0, L = x['A'], x['s0'], x['L']
    setup = [list(DC.FERMA), ['latency', L]]
    setup += [list(y) for y in DC.PREP.get(A, [])]
    if A == 'UMID':
        setup.append(['select', DC.S_UMID, DC.OPT[x['avvio']]])
    setup.append(['press', s0])
    tl = []

    def env(t, kv):
        kv = dict(kv)
        if 'voc' in kv:
            tl.append([t, ['voc', kv.pop('voc')]])
        if kv:
            tl.append([t, ['env', kv]])
    env(x['t_on'], DC.ON[A])
    env(x['t_off'], DC.OFF[A])
    for t, f, c in x['scelte']:
        tl.append([t, [f, c]])
    tl.sort(key=lambda y: y[0])     # ordinamento stabile: a parita' di istante l'allerta prima della scelta
    meta = {k: x[k] for k in ('classe', 'A', 's0', 'avvio', 'L', 'punto', 'src', 'c', 't_c', 'src2', 'c2', 't_c2',
                              'src3', 'c3', 't_c3', 't_on', 't_off', 'n')}
    meta['fam'] = 'VC-T'
    return dict(id=x['id'], setup=setup, settle=10, timeline=tl, checks=[], end=x['end'], meta=meta)


def valuta(x, grezzo):
    import modello_c
    return modello_c.valuta(x, grezzo)


assert _TOT == 32_768_000, _TOT
assert M.T_ON['CO2'] == 8.0 and M.T_ON['UMID'] == 28.0
