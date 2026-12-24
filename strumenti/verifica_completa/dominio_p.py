"""Classe P del controllo completo: punto 10 delle decisioni di Vuby (16-12-2026).

Decisione 10: «Velocita' 0 nello stesso decimo di secondo di un comando del Lim. Δ PdR o della Free con gli Inquinanti
in corso: decide il controllo completo; se trova un caso sbagliato, si estende la regola dello stesso decimo».

Dominio (esaustivo, piccolo):
- ordine delle allerte: 'IP' (Inquinanti CO₂ prima, poi Lim. Δ PdR dentro gli Inquinanti) e 'PI' (Lim. Δ PdR prima,
  poi Inquinanti CO₂ dentro il PdR); in tutti e due il PdR finisce con gli Inquinanti ancora in corso;
- velocita' di partenza s0 in 0..6 (5 = Iperventilazione, 6 = Notturna);
- tempo di risposta della VMC finta L in {0,5; 3,7; 4,5} s (4,5 s: piu' lenta della ripetizione del comando, A27
  «OGNI COMANDO DELL'AUTOMAZIONE VIENE RIPETUTO OGNI 4-5 SECONDI FINCHE' LA VMC NON LO ESEGUE»);
- un caso senza scelta per ogni (ordine, s0, L), poi la Velocita' 0 scelta dalla finestra Telecomando (card_u) o
  dall'App/telecomando della VMC (press) a ogni istante di 0,1 s nelle finestre intorno ai comandi dell'automazione
  dell'allerta con gli Inquinanti in corso (istanti del Foglio):
    IP: 'PA' = Lim. Δ PdR che parte con gli Inquinanti (F6 «SE SUPERATO: MANTIENE LA VELOCITA' IN USO - TIMING 12
        SECONDI»), 'PF' = fine del Lim. Δ PdR con gli Inquinanti (F6 «RIPRISTINO DELLA VELOCITA' - TIMING 16 SECONDI
        (12 SECONDI CON INQUINANTI)»);
    PI: 'IA' = Inquinanti che arrivano durante il Lim. Δ PdR (A28 N.B. «LA SUA MEMORIA DI VELOCITA' 0 SI AZZERA E LA
        VMC PARTE A VELOCITA' 1 - TIMING 8 SECONDI»), 'PF' = fine del Lim. Δ PdR con gli Inquinanti (F6, 12 s);
  finestra: da 1,0 s prima a 1,0 s dopo il comando (21 istanti: comprende lo stesso decimo, K-0,1 e K); con la VMC
  da 4,5 s anche da 3,0 a 6,0 s dopo il comando (31 istanti: la ripetizione a circa 4-5 s, A27).

Conto: per (ordine, s0, L) 1 + 2 fonti x 2 comandi x (21 [+ 31 con L = 4,5]) casi; 2 x 7 x (85 + 85 + 209) = 5.306.

La Free Cool./Heat. con gli Inquinanti (righe 14-19, Note 2-3) non e' in questa classe (rapporto g3-p10).
"""
from __future__ import annotations

import bisect
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ORDINI = ['IP', 'PI']
VEL = [0, 1, 2, 3, 4, 5, 6]
LAT = [0.5, 3.7, 4.5]
FONTI = ['card_u', 'press']
SCELTE = [0]                       # velocita' scelta: solo la Velocita' 0 (punto 10)
PASSO = 0.1
FIN = (-1.0, 1.0)                  # finestra intorno al comando
RIP = (3.0, 6.0)                   # finestra della ripetizione (solo L > 4,05 s)
L_RIP = 4.05                       # oltre questo tempo di risposta il comando si ripete prima di essere eseguito
CODA = 30.0

# istanti dei sensori (secondi dall'inizio della timeline) e comandi dell'automazione con i TIMING del Foglio
EVENTI = {
    'IP': dict(co2_on=10.0, pdr_on=24.0, pdr_off=44.0, co2_off=80.0),
    'PI': dict(pdr_on=10.0, co2_on=34.0, pdr_off=54.0, co2_off=90.0),
}
T_CO2, T_PDR, T_PDR_CO2 = 8.0, 16.0, 12.0      # E6/A28 8 s; F7 16 s; F6 12 s con gli Inquinanti


def comandi(ordine):
    """Comandi dell'automazione dell'allerta (nome -> istante del Foglio), in ordine di tempo."""
    e = EVENTI[ordine]
    if ordine == 'IP':
        return dict(IA=e['co2_on'] + T_CO2, PA=e['pdr_on'] + T_PDR_CO2, PF=e['pdr_off'] + T_PDR_CO2,
                    IF=e['co2_off'] + T_CO2)
    return dict(PA=e['pdr_on'] + T_PDR, IA=e['co2_on'] + T_CO2, PF=e['pdr_off'] + T_PDR_CO2,
                IF=e['co2_off'] + T_CO2)


FINESTRE = {'IP': ['PA', 'PF'], 'PI': ['IA', 'PF']}   # comandi con gli Inquinanti in corso (punto 10)

ON = {'co2': {'co2': 1500.0}, 'pdr': {'ue': 99.0, 'te': 19.5}}
OFF = {'co2': {'co2': 500.0}, 'pdr': {'ue': 30.0, 'te': 10.0}}
FERMA = ['ferma', 'aggiorna_aria_scambiata_e_gestisci_countdown']


def _istanti(ordine, k, L):
    """Istanti della scelta intorno al comando k (finestra e, con L > 4,05 s, ripetizione)."""
    K = comandi(ordine)[k]
    out = [round(K + FIN[0] + i * PASSO, 1) for i in range(int(round((FIN[1] - FIN[0]) / PASSO)) + 1)]
    if L > L_RIP:
        out += [round(K + RIP[0] + i * PASSO, 1) for i in range(int(round((RIP[1] - RIP[0]) / PASSO)) + 1)]
    return out


def _griglia(ordine, L):
    """(comando, istante) della griglia di un blocco, in ordine fisso."""
    return [(k, t) for k in FINESTRE[ordine] for t in _istanti(ordine, k, L)]


def _blocchi():
    out = []
    for o in ORDINI:
        for s0 in VEL:
            for L in LAT:
                out.append((o, s0, L, 1 + len(FONTI) * len(SCELTE) * len(_griglia(o, L))))
    return out


BLOCCHI = _blocchi()
INIZI = []
_acc = 0
for _b in BLOCCHI:
    INIZI.append(_acc)
    _acc += _b[3]
TOTALE = _acc

DESCRIZIONE = (
    "Punto 10 (decisione 10): Inquinanti CO₂ in corso + Lim. Δ PdR, nei due ordini (IP: Inquinanti a 10,0 s, PdR "
    "24,0-44,0 s, rientro del CO₂ a 80,0 s; PI: PdR 10,0-54,0 s, Inquinanti 34,0-90,0 s); s0 in 0..6; VMC 0,5 / 3,7 / "
    "4,5 s; Velocita' 0 dalla finestra Telecomando (card_u) o dall'App (press) a ogni istante di 0,1 s da 1 s prima a "
    "1 s dopo ogni comando dell'automazione con gli Inquinanti in corso (IP: avvio del PdR 36,0 s e sua fine 56,0 s; "
    "PI: avvio degli Inquinanti nel PdR 42,0 s e fine del PdR 66,0 s) e, con la VMC da 4,5 s, da 3 a 6 s dopo (la "
    "ripetizione); piu' un caso senza scelta per ogni (ordine, s0, L). 5.306 casi.")


def conta():
    return TOTALE


def caso(i):
    if not 0 <= i < TOTALE:
        raise IndexError(i)
    b = bisect.bisect_right(INIZI, i) - 1
    o, s0, L, n = BLOCCHI[b]
    j = i - INIZI[b]
    e = EVENTI[o]
    c = dict(classe='P', ordine=o, s0=s0, L=L, ev=dict(e), K=comandi(o))
    if j == 0:
        c.update(src=None, c=None, t_c=None, k=None)
        c['id'] = f'P|{o}|s{s0}|L{L}|-'
    else:
        j -= 1
        g = _griglia(o, L)
        fi, r = divmod(j, len(SCELTE) * len(g))
        ci, gi = divmod(r, len(g))
        k, t = g[gi]
        c.update(src=FONTI[fi], c=SCELTE[ci], t_c=t, k=k)
        c['id'] = f'P|{o}|s{s0}|L{L}|{FONTI[fi]}|{SCELTE[ci]}|{t:.1f}'
    c['end'] = round(max(c['K'].values()) + CODA, 1)
    c['n'] = i
    return c


def indice(id_caso):
    p = id_caso.split('|')
    if p[0] != 'P' or len(p) not in (5, 7):
        raise KeyError(id_caso)
    o, s0, L = p[1], int(p[2][1:]), float(p[3][1:])
    for b, (o_, s0_, L_, _n) in enumerate(BLOCCHI):
        if (o_, s0_, L_) == (o, s0, L):
            break
    else:
        raise KeyError(id_caso)
    if p[4] == '-':
        return INIZI[b]
    g = _griglia(o, L)
    t = round(float(p[6]), 1)
    ts = [x[1] for x in g]
    gi = ts.index(t) if t in ts else None
    if gi is None or p[4] not in FONTI or int(p[5]) not in SCELTE:
        raise KeyError(id_caso)
    return INIZI[b] + 1 + (FONTI.index(p[4]) * len(SCELTE) + SCELTE.index(int(p[5]))) * len(g) + gi


def caso_da_id(id_caso):
    c = caso(indice(id_caso))
    if c['id'] != id_caso:
        raise KeyError(id_caso)
    return c


def elenca(da=0, a=None):
    a = TOTALE if a is None else min(a, TOTALE)
    for i in range(max(0, da), a):
        yield caso(i)


def zona(c):
    """Posizione della scelta rispetto al suo comando: prima / stesso_decimo (K-0,1 e K) / dopo / ripetizione."""
    if c.get('src') is None:
        return 'senza_scelta'
    d = round(c['t_c'] - c['K'][c['k']], 1)
    if d >= RIP[0] - 1e-9:
        return 'ripetizione'
    if -0.1 - 1e-9 <= d <= 1e-9:
        return 'stesso_decimo'
    return 'prima' if d < 0 else 'dopo'


def sottoclasse(c):
    if c.get('src') is None:
        return f"P/{c['ordine']}/senza_scelta"
    return f"P/{c['ordine']}/{c['k']}/{zona(c)}"


def scenario(c):
    """Scenario per il simulatore (banco lean, /home/user/w/lib/banco.py)."""
    setup = [list(FERMA), ['latency', c['L']], ['press', c['s0']]]
    e = c['ev']
    tl = []
    for nome in ('co2', 'pdr'):
        for t, kv in ((e[nome + '_on'], ON[nome]), (e[nome + '_off'], OFF[nome])):
            tl.append([t, ['env', dict(kv)]])
    if c.get('src') is not None:
        tl.append([c['t_c'], [c['src'], c['c']]])
    tl.sort(key=lambda x: x[0])     # stabile: a parita' di istante il sensore prima della scelta
    meta = {k: c[k] for k in ('classe', 'ordine', 's0', 'L', 'src', 'c', 't_c', 'k', 'n')}
    meta['fam'] = 'VC-P'
    return dict(id=c['id'], setup=setup, settle=10, timeline=tl, checks=[], end=c['end'], meta=meta)


def valuta(c, grezzo):
    import modello_p
    return modello_p.valuta(c, grezzo)
