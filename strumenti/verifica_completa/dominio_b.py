"""Classe B del controllo completo: due allerte sovrapposte, nessuna scelta (giro 3, agente g3-b, 16-12-2026).

Dominio (CLASSI['B'] di dominio.py): coppie ordinate (A1, A2) di allerte con sensori indipendenti nel simulatore
(gruppo della temperatura esterna {Congelamento, Δ Temp., Lim. Δ PdR}, CO₂, VOC, Umidità) = 24 coppie; A1 come nella
Classe A (oltre soglia a 10,0 s, durata della Classe A); A2 oltre soglia a ogni istante della griglia di 0,1 s di A1
(da 6 s prima di A1 a 12 s dopo il suo comando di fine), con la sua durata della Classe A; s0 in 0..6; VMC 0,5/3,7 s;
Umidità (A1 o A2) con le 4 velocità di avvio; nessuna scelta.

    blocchi (A1, A2, s0, avvio, L) in ordine fisso: coppie (_coppie_B), s0, avvio, L; in ogni blocco un caso per ogni
    istante della griglia di A1 (stessa griglia della Classe A, dominio._n_griglia(A1))
    id: B|A1|A2|s<s0>|a<avvio>|L<L>|<t2 al decimo>

Sensori (verifica nel grezzo, valuta): lo scenario chiede uno «snap» del simulatore (stato dei sensori delle allerte)
in mezzo a ogni allerta e dopo la fine di ognuna; modello_b.sensori controlla che il sensore di una allerta non faccia
partire o finire l'altra (es. Lim. Δ PdR con l'umidità interna dell'Umidità, Congelamento con la temperatura interna
3 °C). Il modello delle regole e' in modello_b.py.
"""
from __future__ import annotations

import bisect

import dominio as D
import modello as M

COPPIE = None        # riempito da _inizializza (D._coppie_B: ordine fisso delle 24 coppie)
_BLOCCHI = []
_INIZI = []
_TOT = 0


def _inizializza():
    global COPPIE, _BLOCCHI, _INIZI, _TOT
    if COPPIE is not None:
        return
    COPPIE = D._coppie_B()
    acc = 0
    for a1, a2 in COPPIE:
        avvii = D.AVVIO_UMID if 'UMID' in (a1, a2) else [D.AVVIO_ALTRE]
        for s0 in D.VEL:
            for av in avvii:
                for L in D.LAT:
                    n = D._n_griglia(a1)
                    _BLOCCHI.append((a1, a2, s0, av, L, n))
                    _INIZI.append(acc)
                    acc += n
    _TOT = acc


def conta():
    _inizializza()
    return _TOT


def blocchi():
    _inizializza()
    return list(_BLOCCHI)


def tempi2(a1, a2, t2):
    """Istanti delle due allerte: (t1_on, t1_off, t2_on, t2_off)."""
    t1_on = D.T_ON_EV
    return t1_on, t1_on + D.DURATA[a1], t2, round(t2 + D.DURATA[a2], 1)


def _fine_osservazione(a1, a2, t2):
    t1_on, t1_off, t2_on, t2_off = tempi2(a1, a2, t2)
    _, _, _, g1 = D._tempi(a1)
    e2 = t2_off + M.T_OFF[a2]
    return round(max(g1, e2 + D.DOPO) + D.CODA, 1)


def caso(i):
    _inizializza()
    if not 0 <= i < _TOT:
        raise IndexError(i)
    b = bisect.bisect_right(_INIZI, i) - 1
    a1, a2, s0, av, L, n = _BLOCCHI[b]
    k = i - _INIZI[b]
    _, _, g0, _ = D._tempi(a1)
    t2 = round(g0 + k * D.PASSO, 1)
    t1_on, t1_off, t2_on, t2_off = tempi2(a1, a2, t2)
    c = dict(classe='B', A=a1, A2=a2, s0=s0, avvio=av, L=L, t_on=t1_on, t_off=t1_off, t2_on=t2_on, t2_off=t2_off,
             src=None, c=None, t_c=None)
    c['id'] = f'B|{a1}|{a2}|s{s0}|a{av}|L{L}|{t2:.1f}'
    c['end'] = _fine_osservazione(a1, a2, t2)
    c['n'] = i
    return c


def indice(id_caso):
    _inizializza()
    p = id_caso.split('|')
    if p[0] != 'B' or len(p) != 7:
        raise KeyError(id_caso)
    a1, a2, s0, av, L = p[1], p[2], int(p[3][1:]), int(p[4][1:]), float(p[5][1:])
    for b, (a1_, a2_, s0_, av_, L_, n) in enumerate(_BLOCCHI):
        if (a1_, a2_, s0_, av_, L_) == (a1, a2, s0, av, L):
            break
    else:
        raise KeyError(id_caso)
    _, _, g0, _ = D._tempi(a1)
    k = int(round((float(p[6]) - g0) / D.PASSO))
    if not 0 <= k < n:
        raise KeyError(id_caso)
    return _INIZI[b] + k


def caso_da_id(id_caso):
    c = caso(indice(id_caso))
    if c['id'] != id_caso:
        raise KeyError(id_caso)
    return c


def elenca(da=0, a=None):
    tot = conta()
    a = tot if a is None else min(a, tot)
    for i in range(max(0, da), a):
        yield caso(i)


def fase2(c):
    """Fase dell'istante di A2 rispetto ad A1 (come la fase della scelta della Classe A): prima, attesa_avvio,
    durante, attesa_fine, dopo."""
    return M.fase(dict(A=c['A'], t_on=c['t_on'], t_off=c['t_off']), c['t2_on'])


def sottoclasse(c):
    return f"B/{c['A']}+{c['A2']}/{fase2(c)}"


# istanti degli snap dei sensori (nome -> istante): in mezzo a ogni allerta e 2 s dopo la fine di ognuna
def istanti_snap(c):
    t1_on, t1_off, t2_on, t2_off = c['t_on'], c['t_off'], c['t2_on'], c['t2_off']
    return {'s1_on': round((t1_on + t1_off) / 2, 2), 's1_off': round(t1_off + 2.0, 2),
            's2_on': round((t2_on + t2_off) / 2, 2), 's2_off': round(t2_off + 2.0, 2)}


def scenario(c):
    a1, a2, s0, av, L = c['A'], c['A2'], c['s0'], c['avvio'], c['L']
    setup = [list(D.FERMA), ['latency', L]]
    for A in (a1, a2):
        setup += [list(x) for x in D.PREP.get(A, [])]
    if 'UMID' in (a1, a2):
        setup.append(['select', D.S_UMID, D.OPT[av]])
    setup.append(['press', s0])
    tl = []

    def env(t, kv):
        kv = dict(kv)
        if 'voc' in kv:
            tl.append([t, ['voc', kv.pop('voc')]])
        if kv:
            tl.append([t, ['env', kv]])
    env(c['t_on'], D.ON[a1])
    env(c['t_off'], D.OFF[a1])
    env(c['t2_on'], D.ON[a2])
    env(c['t2_off'], D.OFF[a2])
    tl.sort(key=lambda x: x[0])     # ordinamento stabile: a parita' di istante A1 prima di A2
    checks = sorted(([t, n] for n, t in istanti_snap(c).items()), key=lambda x: x[0])
    meta = {k: c[k] for k in ('classe', 'A', 'A2', 's0', 'avvio', 'L', 't_on', 't_off', 't2_on', 't2_off', 'n')}
    meta['fam'] = 'VC-B'
    return dict(id=c['id'], setup=setup, settle=10, timeline=tl, checks=checks, end=c['end'], meta=meta)


def valuta(c, grezzo):
    import modello_b as MB
    return MB.valuta(c, grezzo)
