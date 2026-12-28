"""Classe C del controllo completo: una allerta e DUE scelte (giro 6, 17-12-2026).

Copre i punti 3, 4, 5, 6 delle decisioni 1-14 e i punti 2, 3 e C3 del secondo insieme (decisioni.md: scelta
sovrascritta rimandata alla fine del giro di conferma; comando di un nuovo evento che aspetta il giro; Velocita' 0
persa con un comando della stessa velocita' in viaggio), la regola di A27 N.B. «CONTA L'ULTIMO TASTO PREMUTO» e la
memorizzazione dopo 4 s / 8 s / 16 s (D6, A21, E6, F6) con la seconda scelta prima o dopo.

Dominio (esaustivo sulle dimensioni scelte; motivi nel rapporto g6-c e in CLASSI['C'] di dominio.py):
- allerta in {Congelamento, Δ Temp., Inquinanti CO₂, Lim. Δ PdR, Umidita'} con i sensori, i tempi e le durate della
  Classe A (dominio.ON/OFF/DURATA, oltre soglia a 10,0 s). Fuori: Inquinanti VOC (stessa cella E6 «CO₂ > 800 ppm E/O
  VOC > 300 ppb», stessi TIMING e regole: la differenza e' solo il sensore, gia' provata dalla Classe A) e «nessuna
  allerta» (B6-B13: nessun comando dell'automazione, la VMC resta all'ultima velocita' scelta; la Classe A lo prova);
- velocita' di partenza s0 in {0, 3}: 0 = VMC ferma (Inquinanti e Umidita' la avviano, E7 [NOTA 1] e G7; per
  Congelamento e Lim. Δ PdR e' la velocita' dell'allerta, C7/F7), 3 = VMC gia' in moto (righe 8-13 delle celle C-G:
  stesso testo per le velocita' 1, 2, 3, 4, Iperventilazione, Notturna);
- Umidita' con [Set Velocita' Umidita' di Avvio] = Notturna (6): velocita' speciale, diversa da s0, cosi' con la VMC
  ferma la velocita' dell'allerta (6) e' diversa da 0, 1 e 3 (A21: «LA STESSA VELOCITA' DI AVVIO NON CAMBIA NULLA»,
  «SE INVECE PRIMA SI SCEGLIE UNA VELOCITA' DIVERSA DA QUELLA DI AVVIO E LA SI TIENE ALMENO 4 SECONDI...»);
- tempo di risposta della VMC finta L in {0,5; 3,7} s (come la Classe A: la 3,7 s e' la finestra «in viaggio» piu'
  larga senza ripetizioni);
- fonti (f1, f2) delle due scelte in {card_u, press}²: finestra Telecomando (Home Assistant la vede subito) e App Air
  Guard / telecomando della VMC (Home Assistant la legge ogni 5 s o ogni secondo dopo un comando, A27 N.B.);
- velocita' (c1, c2) in {0, 1, 3, 6}²: 0 (regole proprie in ogni cella), 1 (Δ Temp. D7, Inquinanti da 0 E7), una
  numerica (3, anche la velocita' in uso con s0 = 3), una speciale (6 Notturna, anche la velocita' di avvio
  dell'Umidita'); cosi' la velocita' dell'allerta e quella in uso sono sempre fra le scelte;
- prima scelta t1 in PUNTI intorno ai comandi dell'automazione (K = istante del Foglio):
    avvio-  : t_a - 1,0 (ultimo secondo dell'attesa d'avvio; Congelamento: 1 s prima, punto 7)
    avvio+  : t_a + 0,5 (comando d'avvio in viaggio con la VMC lenta: rimando della scelta sovrascritta)
    durante : t_a + 6,0 (dopo il giro di conferma; la memorizzazione della prima scelta cade a t1 + 4/8/16 s)
    rientro : t_off - 1,0 (seconda scelta nell'attesa della fine; non per il Congelamento, senza attesa)
    fine-   : t_e - 1,0 (seconda scelta sul comando di fine: decisione 7, «CONTA L'ULTIMO TASTO PREMUTO»)
    fine+   : t_e + 0,5 (comando di fine in viaggio: rimando, giro di conferma)
- seconda scelta t2 = t1 + d, d a passo 0,1 s: 0,1..8,0 s (80 istanti); nel punto «durante» fino alla memorizzazione
  della prima scelta + 4 s: Inquinanti 0,1..12,0 (120), Lim. Δ PdR 0,1..8,0 e 12,1..20,0 (160, la memorizzazione e' a
  16 s; fra 8 e 12 s nessun comando dell'automazione e nessun TIMING: stessi casi degli istanti vicini).

Conto (senza generare i casi): per (allerta, s0, L) 4 fonti x 16 coppie di velocita' x somma dei d dei punti;
somma dei d: Congelamento 400, Δ Temp. 480, Inquinanti 520, Lim. Δ PdR 560, Umidita' 480 = 2.440;
totale 2.440 x 2 x 2 x 4 x 16 = 624.640.

id: C|<allerta>|s<s0>|a<avvio>|L<L>|<f1>|<c1>|<t1>|<f2>|<c2>|<t2> (es. C|DELTA|s0|a2|L3.7|card_u|3|14.5|press|0|18.0);
sottoclasse: C/<allerta>/<punto>.

Estensioni (10.3.15 tre scelte, giro «estensioni», 24-12-2026): due tratti nuovi DOPO i 624.640 casi del giro 6 (i loro
indici e i loro id non cambiano), stessi punti, stesse seconde scelte, stessi tempi e stesso id:
- CV (tutte le velocita' delle scelte): velocita' (c1, c2) in 0..7 (0-4, 5 Iperventilazione, 6 Notturna, 7 Free
  Cool./Heat. della VMC, codice del simulatore runner.SPEED_LABEL, scelta con le funzioni Free spente come in tutta la
  Classe C; dominio_d.py la usa gia'), solo le 48 coppie con almeno una velocita' fuori da {0, 1, 3, 6} (COPPIE_CV: le
  16 di prima sono gia' nel tratto del giro 6); s0 in {0, 3}: 2.440 x 2 x 2 x 4 x 48 = 1.873.920 casi, indici da
  624.640 (_TOT1) a 2.498.559, sottoclasse CV/<allerta>/<punto>;
- CS (tutte le velocita' di partenza): s0 in {1, 2, 4, 5, 6} (S0_CS: 0 e 3 sono gia' nel tratto del giro 6), velocita'
  delle scelte in {0, 1, 3, 6}: 2.440 x 5 x 2 x 4 x 16 = 1.561.600 casi, indici da 2.498.560 (_TOT2) a 4.060.159,
  sottoclasse CS/<allerta>/<punto>.
Righe del Foglio: le celle C7-G13 hanno lo stesso testo per le velocita' 1, 2, 3, 4, Notturna e Iperventilazione (C 0,
D 1, E e G la velocita' in uso, F 0); la velocita' Free Cool./Heat. con le funzioni Free spente e' la riga 14/17 [MESE
NON PROGRAMMATO] (le Note 2 e 3 «DIVERSAMENTE NON HA EFFETTO»: C14 0, D14 1, E14 e G14 la velocita' Free, F14 0), cioe'
una velocita' come le altre: il modello (modello_c.py) resta lo stesso. Totale della Classe C: 4.060.160 casi;
classi CV e CS del dominio (dominio.py) = solo i casi nuovi (TRATTI, conta(tratto), elenca(da, a, tratto)).
"""
from __future__ import annotations

import bisect
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import modello as M  # noqa: E402

ALLERTE = ['CONG', 'DELTA', 'CO2', 'PDR', 'UMID']
S0 = [0, 3]
AVVIO_UMID = 6
AVVIO_ALTRE = 2
LAT = [0.5, 3.7]
FONTI = ['card_u', 'press']
COPPIE_FONTI = [(a, b) for a in FONTI for b in FONTI]
VEL = [0, 1, 3, 6]
COPPIE_VEL = [(a, b) for a in VEL for b in VEL]
# estensioni (24-12-2026): CV = tutte le velocita' delle scelte (7 = Free Cool./Heat. della VMC con le funzioni Free
# spente), solo le coppie che non sono gia' in COPPIE_VEL; CS = tutte le velocita' di partenza che non sono gia' in S0
VEL_CV = [0, 1, 2, 3, 4, 5, 6, 7]
COPPIE_CV = [(a, b) for a in VEL_CV for b in VEL_CV if a not in VEL or b not in VEL]
S0_CS = [1, 2, 4, 5, 6]
T_ON_EV = 10.0
DURATA = {'CONG': 16.0, 'DELTA': 24.0, 'CO2': 32.0, 'VOC': 32.0, 'PDR': 48.0, 'UMID': 48.0}
T_MEM = {'CONG': 0.0, 'DELTA': 4.0, 'CO2': 8.0, 'PDR': 16.0, 'UMID': 4.0}   # D6, E6, F6, A21 (Congelamento: C6 subito)
DOPO = 12.0
CODA = 25.0
PASSO = 0.1
PUNTI = ['avvio-', 'avvio+', 'durante', 'rientro', 'fine-', 'fine+']

ON = {'CONG': {'te': -19.0}, 'DELTA': {'te': -5.0}, 'PDR': {'ue': 99.0, 'te': 19.5}, 'CO2': {'co2': 1500.0},
      'VOC': {'voc': 500}, 'UMID': {'ui': 80.0}}
OFF = {'CONG': {'te': 10.0}, 'DELTA': {'te': 10.0}, 'PDR': {'ue': 30.0, 'te': 10.0}, 'CO2': {'co2': 500.0},
       'VOC': {'voc': 50}, 'UMID': {'ui': 50.0}}
PREP = {'CONG': [['env', {'ti': 3.0}]]}
OPT = {0: 'Velocità 0', 1: 'Velocità 1', 2: 'Velocità 2', 3: 'Velocità 3', 4: 'Velocità 4', 5: 'Iperventilazione',
       6: 'Notturna'}
FERMA = ['ferma', 'aggiorna_aria_scambiata_e_gestisci_countdown']
S_UMID = 'input_select.vmc_master_speed_umidita'

DESCRIZIONE = (
    "Una allerta e due scelte (dominio_c.py, modello_c.py): allerta in {Congelamento, Δ Temp., Inquinanti CO₂, "
    "Lim. Δ PdR, Umidità} come nella Classe A (VOC = stessa cella E6 di CO₂; nessuna allerta = B6, ultima scelta); "
    "s0 in {0, 3}; Umidità con avvio Notturna; VMC 0,5/3,7 s; due scelte (finestra Telecomando card_u / App o "
    "telecomando della VMC press) con velocità in {0, 1, 3, Notturna}; prima scelta in 6 punti intorno ai comandi "
    "dell'automazione (1 s prima e 0,5 s dopo l'avvio, 6 s dopo l'avvio, 1 s prima del rientro, 1 s prima e 0,5 s "
    "dopo il comando di fine), seconda a 0,1-8 s dalla prima a passo 0,1 s (fino alla memorizzazione + 4 s nel punto "
    "«durante»). Copre i punti 3, 4, 5, 6, i punti 2, 3, C3 del secondo insieme, «CONTA L'ULTIMO TASTO PREMUTO» (A27 "
    "N.B.) e la memorizzazione dopo 4/8/16 s con la seconda scelta prima o dopo. 624.640 casi. Estensioni (24-12-2026), "
    "dopo: CV (velocità delle scelte in 0..7, 7 = Free Cool./Heat. con le funzioni Free spente, le 48 coppie con almeno "
    "una velocità fuori da {0, 1, 3, Notturna}: 1.873.920 casi) e CS (s0 in {1, 2, 4, Iperventilazione, Notturna}: "
    "1.561.600 casi). 4.060.160 casi.")
DESCRIZIONE_CV = (
    "Classe C con tutte le velocità delle scelte (dominio_c.py, tratto CV, modello_c.py): come la Classe C (stesse "
    "allerte, s0 in {0, 3}, Umidità con avvio Notturna, VMC 0,5/3,7 s, stesse fonti, stessi punti della prima scelta e "
    "stesse seconde scelte) con le velocità delle due scelte in 0..7 (0-4, 5 Iperventilazione, 6 Notturna, 7 Free "
    "Cool./Heat. della VMC con le funzioni Free spente: righe 14/17 del Foglio, [MESE NON PROGRAMMATO]), solo le 48 "
    "coppie con almeno una velocità fuori da {0, 1, 3, Notturna} (le 16 sono già nella Classe C): 2.440 x 2 x 2 x 4 x "
    "48 = 1.873.920 casi, indici della Classe C da 624.640 a 2.498.559.")
DESCRIZIONE_CS = (
    "Classe C con tutte le velocità di partenza (dominio_c.py, tratto CS, modello_c.py): come la Classe C (velocità "
    "delle scelte in {0, 1, 3, Notturna}) con s0 in {1, 2, 4, Iperventilazione, Notturna} (righe 8-13 delle celle "
    "C-G; 0 e 3 sono già nella Classe C): 2.440 x 5 x 2 x 4 x 16 = 1.561.600 casi, indici della Classe C da "
    "2.498.560 a 4.060.159.")


def tempi(A):
    """t_on (sensore oltre soglia), t_a (comando d'avvio), t_off (rientro), t_e (comando di fine)."""
    t_on = T_ON_EV
    t_off = t_on + DURATA[A]
    return t_on, t_on + M.T_ON[A], t_off, t_off + M.T_OFF[A]


def _ds(n_lo, n_hi):
    return [round(i * PASSO, 1) for i in range(n_lo, n_hi + 1)]


def punti(A):
    """Punti della prima scelta dell'allerta: lista di (nome, t1, lista dei d)."""
    t_on, t_a, t_off, t_e = tempi(A)
    base = _ds(1, 80)
    out = [('avvio-', t_a - 1.0, base), ('avvio+', t_a + 0.5, base)]
    if A == 'CO2':
        dur = _ds(1, 120)
    elif A == 'PDR':
        dur = _ds(1, 80) + _ds(121, 200)
    else:
        dur = base
    out.append(('durante', t_a + 6.0, dur))
    if M.T_OFF[A] > 0:
        out.append(('rientro', t_off - 1.0, base))
    out += [('fine-', t_e - 1.0, base), ('fine+', t_e + 0.5, base)]
    return [(p, round(t, 1), d) for p, t, d in out]


def _avvio(A):
    return AVVIO_UMID if A == 'UMID' else AVVIO_ALTRE


def _blocchi(s0s=S0):
    """Blocchi (A, s0, L, punto, t1, ds, f1, f2) in ordine fisso; ognuno ha (coppie di velocita') x len(ds) casi."""
    out = []
    for A in ALLERTE:
        for s0 in s0s:
            for L in LAT:
                for p, t1, ds in punti(A):
                    for f1, f2 in COPPIE_FONTI:
                        out.append((A, s0, L, p, t1, ds, f1, f2))
    return out


def _inizi(blocchi, coppie, acc):
    ini = []
    for b in blocchi:
        ini.append(acc)
        acc += len(coppie) * len(b[5])
    return ini, acc


_BLOCCHI = _blocchi()                   # giro 6: s0 in {0, 3}
_BLOCCHI_CS = _blocchi(S0_CS)           # estensione CS: s0 in {1, 2, 4, 5, 6}
_INI, _TOT1 = _inizi(_BLOCCHI, COPPIE_VEL, 0)            # giro 6: 624.640 casi (indici che non cambiano)
_INI_CV, _TOT2 = _inizi(_BLOCCHI, COPPIE_CV, _TOT1)      # CV: + 1.873.920
_INI_CS, _TOT = _inizi(_BLOCCHI_CS, COPPIE_VEL, _TOT2)   # CS: + 1.561.600
# tratti degli indici in ordine: (nome, primo indice, blocchi, inizi dei blocchi, coppie di velocita')
_TRATTI = [('C', 0, _BLOCCHI, _INI, COPPIE_VEL), ('CV', _TOT1, _BLOCCHI, _INI_CV, COPPIE_CV),
           ('CS', _TOT2, _BLOCCHI_CS, _INI_CS, COPPIE_VEL)]
TRATTI = {'C': (0, _TOT1), 'CV': (_TOT1, _TOT2), 'CS': (_TOT2, _TOT)}   # intervalli [da, a) degli indici della Classe C
_PER_CHIAVE = {(b[0], b[1], b[2], b[4], b[6], b[7]): i for i, b in enumerate(_BLOCCHI)}
_PER_CHIAVE_CS = {(b[0], b[1], b[2], b[4], b[6], b[7]): i for i, b in enumerate(_BLOCCHI_CS)}


def conta(tratto=None):
    """Casi della Classe C (tratto None: tutti, 4.060.160) o di un tratto ('C' = giro 6, 'CV', 'CS')."""
    if tratto is None:
        return _TOT
    da, a = TRATTI[tratto]
    return a - da


def _id(A, s0, L, f1, c1, t1, f2, c2, t2):
    return f'C|{A}|s{s0}|a{_avvio(A)}|L{L}|{f1}|{c1}|{t1:.1f}|{f2}|{c2}|{t2:.1f}'


def tratto_di(caso_):
    """Tratto del caso: 'C' (giro 6), 'CV' (una velocita' delle scelte fuori da VEL) o 'CS' (s0 fuori da S0); i casi
    di dominio_c01.py (prima scelta a ogni 0,1 s) portano il loro tratto 'C01'."""
    if caso_.get('tratto'):
        return caso_['tratto']
    if caso_['s0'] not in S0:
        return 'CS'
    if caso_['c'] not in VEL or caso_['c2'] not in VEL:
        return 'CV'
    return 'C'


def caso(i):
    if not 0 <= i < _TOT:
        raise IndexError(i)
    _, _, blocchi, ini, coppie = [x for x in _TRATTI if x[1] <= i][-1]
    b = bisect.bisect_right(ini, i) - 1
    A, s0, L, p, t1, ds, f1, f2 = blocchi[b]
    j = i - ini[b]
    ci, k = divmod(j, len(ds))
    c1, c2 = coppie[ci]
    t2 = round(t1 + ds[k], 1)
    t_on, t_a, t_off, t_e = tempi(A)
    c = dict(classe='C', A=A, s0=s0, avvio=_avvio(A), L=L, punto=p, t_on=t_on, t_off=t_off,
             src=f1, c=c1, t_c=t1, src2=f2, c2=c2, t_c2=t2, d=ds[k])
    c['id'] = _id(A, s0, L, f1, c1, t1, f2, c2, t2)
    c['end'] = round(max(t_e, t2) + DOPO + CODA, 1)
    c['n'] = i
    return c


def indice(id_caso):
    """Indice del caso nella Classe C (caso['n']; i tratti CV e CS vengono dopo i 624.640 del giro 6)."""
    p = id_caso.split('|')
    if len(p) != 11 or p[0] != 'C':
        raise KeyError(id_caso)
    A, s0, L = p[1], int(p[2][1:]), float(p[4][1:])
    f1, c1, t1, f2, c2, t2 = p[5], int(p[6]), float(p[7]), p[8], int(p[9]), float(p[10])
    if s0 in S0:
        blocchi, per, coppie = _BLOCCHI, _PER_CHIAVE, (COPPIE_VEL if (c1, c2) in COPPIE_VEL else COPPIE_CV)
        ini = _INI if (c1, c2) in COPPIE_VEL else _INI_CV
    else:
        blocchi, per, coppie, ini = _BLOCCHI_CS, _PER_CHIAVE_CS, COPPIE_VEL, _INI_CS
    b = per.get((A, s0, L, round(t1, 1), f1, f2))
    if b is None or int(p[3][1:]) != _avvio(A) or (c1, c2) not in coppie:
        raise KeyError(id_caso)
    ds = blocchi[b][5]
    d = round(t2 - t1, 1)
    try:
        k = ds.index(d)
    except ValueError:
        raise KeyError(id_caso) from None
    return ini[b] + coppie.index((c1, c2)) * len(ds) + k


def caso_da_id(id_caso):
    c = caso(indice(id_caso))
    if c['id'] != id_caso:
        raise KeyError(id_caso)
    return c


def elenca(da=0, a=None, tratto=None):
    """Casi con indice in [da, a): della Classe C intera (tratto None) o di un tratto ('CV', 'CS': indici contati
    dall'inizio del tratto; caso['n'] resta l'indice nella Classe C)."""
    t0, t1 = (0, _TOT) if tratto is None else TRATTI[tratto]
    a = t1 - t0 if a is None else min(a, t1 - t0)
    for i in range(max(0, da), a):
        yield caso(t0 + i)


def sottoclasse(caso_):
    """C/<allerta>/<punto> (giro 6), CV/<allerta>/<punto> e CS/<allerta>/<punto> (estensioni)."""
    return f"{tratto_di(caso_)}/{caso_['A']}/{caso_['punto']}"


def scenario(caso_):
    """Scenario per il banco lean: setup e sensori della Classe A, le due scelte nella timeline."""
    A, s0, L = caso_['A'], caso_['s0'], caso_['L']
    setup = [list(FERMA), ['latency', L]]
    setup += [list(x) for x in PREP.get(A, [])]
    if A == 'UMID':
        setup.append(['select', S_UMID, OPT[caso_['avvio']]])
    setup.append(['press', s0])
    tl = []

    def env(t, kv):
        kv = dict(kv)
        if 'voc' in kv:
            tl.append([t, ['voc', kv.pop('voc')]])
        if kv:
            tl.append([t, ['env', kv]])
    env(caso_['t_on'], ON[A])
    env(caso_['t_off'], OFF[A])
    tl.append([caso_['t_c'], [caso_['src'], caso_['c']]])
    tl.append([caso_['t_c2'], [caso_['src2'], caso_['c2']]])
    tl.sort(key=lambda x: x[0])     # ordinamento stabile: a parita' di istante l'allerta prima della scelta
    meta = {k: caso_[k] for k in ('classe', 'A', 's0', 'avvio', 'L', 'punto', 'src', 'c', 't_c', 'src2', 'c2',
                                  't_c2', 't_on', 't_off', 'n')}
    meta['fam'] = 'VC-C'
    return dict(id=caso_['id'], setup=setup, settle=10, timeline=tl, checks=[], end=caso_['end'], meta=meta)


def valuta(caso_, grezzo):
    import modello_c
    return modello_c.valuta(caso_, grezzo)
