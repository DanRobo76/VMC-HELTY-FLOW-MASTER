"""Classe T4 del controllo completo: una allerta e QUATTRO scelte di fila, a campioni (giro «quattro scelte», 26-12-2026).

Perche'. La prova di chiusura del passo 4 (tre scelte -> solo stati gia' visti con due, poi quattro contro tre) e' falsa:
il Registro ricorda anche la prima scelta, quindi ogni scelta in piu' porta stati nuovi e la Classe T non copre da sola
quattro scelte. Un primo campione locale a quattro scelte ha trovato casi sbagliati negli Inquinanti. Scelta del
26-12-2026 (coordinatore, per l'obiettivo di Vuby «il sistema deve essere 1:1 con il foglio logiche»): «Campioni fino a
zero», giri a campione ripetuti dopo ogni correzione finche' un giro non ha casi sbagliati. Non e' una prova esaustiva.

Dominio. Ogni caso della Classe T (dominio_t.py, indice i in [0, 32.768.000)) piu' una 4a scelta scelta in modo
deterministico dall'indice:
- giro r (classe T4_R<r>, r = 0..9): i casi T con i = r (mod 10);
- con k = i // 10: fonte f4 = FONTI[k % 2] (card_u, press), velocita' c4 = VEL[(k // 2) % 4] (0, 1, 3, Notturna),
  istante t4 = t3 + d4 con d4 = 0,1 x (1 + (k // 8) % n), dove n = min(80, numero dei passi di 0,1 s fra t3 e il limite
  della griglia della 3a scelta della Classe T: 44,0 s per gli Inquinanti, 60,0 s per l'Umidita');
- i casi T con t3 gia' al limite (d1 e d2 massimi: 64 terne di velocita' per ognuno dei 64 blocchi, 4.096 in tutto) non
  hanno 4a scelta e sono fuori dalla classe.
Conto esatto di ogni giro: 3.276.800 meno i casi al limite con i = r (mod 10) (calcolati sotto, senza generare i casi).

id: T4|<allerta>|s<s0>|a<avvio>|L<L>|<f1>|<c1>|<t1>|<f2>|<c2>|<t2>|<f3>|<c3>|<t3>|<f4>|<c4>|<t4>; il caso ha classe
'T' (classe madre: scenario, valuta e sottoclasse di dominio_t, il modello legge N scelte).
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dominio_t as DT  # noqa: E402

GIRI = 10
LIMITE = {'CO2': 44.0, 'UMID': 60.0}
CLASSI = {f'T4_R{r}': (f'Quattro scelte di fila, giro {r} di {GIRI}: i casi della Classe T con indice = {r} (mod {GIRI}) '
                       'e una 4a scelta deterministica (fonte card_u/press, velocita\' 0/1/3/Notturna, 0,1-8,0 s dopo '
                       'la 3a, fino a 44,0 s Inquinanti / 60,0 s Umidita\')') for r in range(GIRI)}


def _passi(A, t3):
    return min(80, int(round((LIMITE[A] - t3) / DT.PASSO)))


def _al_limite():
    """Indici T senza 4a scelta (t3 al limite: ultimo d1 e ultimo d2 di ogni terna di ogni blocco)."""
    out = []
    for b, blocco in enumerate(DT._BLOCCHI):
        A = blocco[0]
        n1 = len(DT.T1D1[A][1])
        for ci in range(len(DT.TERNE_VEL)):
            i = DT._INI[b] + ci * n1 * len(DT.D2) + (n1 - 1) * len(DT.D2) + len(DT.D2) - 1
            out.append(i)
    return out


_LIMITE_I = _al_limite()
_SALTA = set(_LIMITE_I)


def _giro(classe):
    if classe not in CLASSI:
        raise KeyError(classe)
    return int(classe[len('T4_R'):])


def conta(classe):
    r = _giro(classe)
    tutti = len(range(r, DT._TOT, GIRI))
    return tutti - sum(1 for i in _LIMITE_I if i % GIRI == r)


def caso_t4(i):
    """Il caso T4 dell'indice T i (None se t3 e' al limite)."""
    x = DT.caso(i)
    A, t3 = x['A'], x['t_c3']
    n = _passi(A, t3)
    if n <= 0:
        return None
    k = i // GIRI
    f4, c4 = DT.FONTI[k % 2], DT.VEL[(k // 2) % 4]
    t4 = round(t3 + DT.PASSO * (1 + (k // 8) % n), 1)
    x['scelte'] = x['scelte'] + [[t4, f4, c4]]
    x['src4'], x['c4'], x['t_c4'] = f4, c4, t4
    x['id'] = 'T4' + x['id'][1:] + f'|{f4}|{c4}|{t4:.1f}'
    t_e = DT.DC.tempi(A)[3]
    x['end'] = round(max(t_e, t4) + DT.DOPO + DT.CODA, 1)
    return x


def elenca(classe, da=0, a=None):
    """Casi del giro in ordine di indice T; [da, a) conta solo i casi del giro (quelli al limite non contano)."""
    r = _giro(classe)
    tot = conta(classe)
    a = tot if a is None else min(a, tot)
    pos = 0
    for i in range(r, DT._TOT, GIRI):
        if i in _SALTA:
            continue
        if pos >= a:
            return
        if pos >= da:
            yield caso_t4(i)
        pos += 1


def caso_da_id(id_caso):
    p = id_caso.split('|')
    if len(p) != 17 or p[0] != 'T4':
        raise KeyError(id_caso)
    i = DT.indice('T' + '|'.join(p[:14])[2:])
    x = caso_t4(i)
    if x is None or x['id'] != id_caso:
        raise KeyError(id_caso)
    return x


assert len(_LIMITE_I) == len(DT._BLOCCHI) * len(DT.TERNE_VEL) == 4096
