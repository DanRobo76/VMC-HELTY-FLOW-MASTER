"""Classe F del controllo completo: Black-Out (Foglio A23 «PRIORITA' 7 - ALLERTA IN CASO DI MANCATA ALIMENTAZIONE DELLA
VMC», A27). Modello in modello_f.py; agganci in dominio.py.

Il Black-Out nel simulatore: azione ('online', False) all'istante t_bo (la VMC finta smette di rispondere: niente
comandi, niente letture), ('online', True) a t_ret = t_bo + D. Al ritorno la VMC finta riparte da sola a Velocita' 1
se non era ferma (modello «V1», quello di base del simulatore, fakevmc.power) oppure alla velocita' di prima (modello
«R», azione ('resume', True), come nelle famiglie Black-Out b36: bo_a.py, b36bo.py). I sensori delle allerte del
dominio (temperatura esterna e interna, umidita' esterna e interna, CO₂) sono entita' di Home Assistant indipendenti
dalla VMC (scen.env): le allerte partono e finiscono anche con la VMC OFF-Line. Il VOC si legge dalla VMC (VMGI): con la
VMC OFF-Line non si legge, quindi il VOC non e' nel dominio (la logica degli Inquinanti e' la stessa del CO₂, E6-E13).

Sottoclasse S (senza scelta): allerta in {nessuna, Congelamento, Δ Temp., Inquinanti CO₂, Lim. Δ PdR, Umidita'} con i
tempi della Classe A (oltre soglia a 10,0 s, rientro dopo 16/24/32/48/48 s); Black-Out che inizia a ogni istante di
0,1 s della griglia della Classe A (da 6 s prima dell'allerta a 12 s dopo il comando di fine: prima, nell'attesa
dell'avvio, durante, nella memorizzazione, nell'attesa della fine, dopo; senza allerta da 4,0 a 14,0 s, due letture
della velocita'); durata D in {10, 30, 60} s (A23 «PER RILEVAMENTO E RIPRISTINO - TIMING 32 SECONDI» e «VMC OFF-LINE
MENO DI 32 SECONDI»: 10 s = interruzione breve, la velocita' non si legge per una o due letture e Home Assistant puo'
non vedere la VMC OFF-Line; 30 s = la piu' lunga sicuramente non rilevata, sotto i 32 s; 60 s = rilevata qualunque sia
la fase del ping: Home Assistant vede la VMC OFF-Line da 4 a 13 s dopo il taglio, misurato, e il rilevamento arriva 32 s
dopo. Il bordo dei 32 s dipende dal ping di Home Assistant, non dal Foglio: resta fuori); s0 in 0..6; VMC 0,5/3,7 s
(come la Classe A); ritorno della VMC: «V1» (riparte da sola a Velocita' 1, A23 ultimo capoverso) o «R» (riparte alla
velocita' di prima). Umidita' con [Set Velocita' Umidita' di Avvio] = Velocita' 3 (velocita' numerica diversa dalla
Velocita' 1 della ripartenza, cosi' il ripristino si vede).
Conto: (101 + 341 + 461 + 581 + 821 + 941) istanti x 7 x 2 x 3 x 2 = 3.246 x 84 = 272.664.

Sottoclasse C (con una scelta prima del ripristino, A23 «UNA VELOCITA' SCELTA PRIMA DEL RIPRISTINO RESTA E IL RIPRISTINO
NON AVVIENE»; A23 ultimo capoverso «UNA VELOCITA' 1 SCELTA DALL'APP O DAL TELECOMANDO DELLA VMC MENTRE LA VELOCITA' NON SI
LEGGEVA NON SI DISTINGUE DALLA RIPARTENZA»): stesse allerte, oltre soglia a 10,0 s e rientro a 190,0 s (l'allerta e'
ancora in corso al ripristino: A23 «CON UN'ALLERTA ANCORA IN CORSO RESTA ALLA VELOCITA' DELL'ALLERTA E LA VELOCITA'
MEMORIZZATA TORNA A FINE ALLERTA»), Black-Out da 60,0 s (dopo l'avvio e la memorizzazione di ogni allerta) per D in
{10, 60} s (non rilevato / rilevato), ritorno «V1» (la ripartenza a Velocita' 1 e' quella che il ripristino corregge);
s0 in 0..6; VMC 0,5/3,7 s; un caso senza scelta e la scelta (finestra Telecomando card_u, App o telecomando della VMC
press; velocita' 0..6) a t_ret + {0,5; 2; 5; 10; 20} s (le prime tre mentre Home Assistant vede ancora la VMC
OFF-Line, prima che la velocita' si legga; tutte prima del ripristino) e a ogni istante di 0,1 s da t_ret + 35,0 a
t_ret + 46,0 s (intorno al ripristino: 32 s da quando la VMC e' di nuovo ON-Line con la velocita' leggibile; il ping
dello stato ON/OFF-Line si legge ogni 10 s, misurato: con il ritorno a 70,0 e 120,0 s Home Assistant vede la VMC
ON-Line a 79,05 e 129,05 s, quindi il ripristino e' a t_ret + 41,05 s e la finestra lo copre da 6 s prima, la lettura
dall'App ogni 5 s e il viaggio del comando, a 5 s dopo).
Conto: 6 allerte x 7 x 2 x 2 x (1 + 2 x 7 x 116) = 168 x 1.625 = 273.000.

Totale Classe F: 545.664 casi.
"""
from __future__ import annotations

import bisect
import functools
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import modello as M  # noqa: E402

ALLERTE = ['NESSUNA', 'CONG', 'DELTA', 'CO2', 'PDR', 'UMID']
VEL = [0, 1, 2, 3, 4, 5, 6]
LAT = [0.5, 3.7]
FONTI = ['card_u', 'press']
AVVIO_UMID = 3
AVVIO_ALTRE = 2
D_S = [10.0, 30.0, 60.0]
D_C = [10.0, 60.0]
RIPARTENZE = ['V1', 'R']
PASSO = 0.1
T_ON_EV = 10.0
DURATA = {'CONG': 16.0, 'DELTA': 24.0, 'CO2': 32.0, 'PDR': 48.0, 'UMID': 48.0, 'NESSUNA': 0.0}   # come la Classe A
PRIMA, DOPO, CODA = 6.0, 12.0, 25.0
T_BO_C = 60.0
T_OFF_C = 190.0
PRESTO = [0.5, 2.0, 5.0, 10.0, 20.0]
RIP_C = (35.0, 46.0)
OSSERVA = 100.0         # secondi osservati dopo il ritorno della corrente: ripristino entro ~44 s, poi una fine
                        # d'allerta contata dal ripristino (Umidita' 28 s + attesa massima 12 s, A27 N.B.), piu' la coda

OPT = {0: 'Velocità 0', 1: 'Velocità 1', 2: 'Velocità 2', 3: 'Velocità 3', 4: 'Velocità 4', 5: 'Iperventilazione',
       6: 'Notturna'}
FERMA = ['ferma', 'aggiorna_aria_scambiata_e_gestisci_countdown']
S_UMID = 'input_select.vmc_master_speed_umidita'
ON = {'CONG': {'te': -19.0}, 'DELTA': {'te': -5.0}, 'PDR': {'ue': 99.0, 'te': 19.5}, 'CO2': {'co2': 1500.0},
      'UMID': {'ui': 80.0}}
OFF = {'CONG': {'te': 10.0}, 'DELTA': {'te': 10.0}, 'PDR': {'ue': 30.0, 'te': 10.0}, 'CO2': {'co2': 500.0},
       'UMID': {'ui': 50.0}}
PREP = {'CONG': [['env', {'ti': 3.0}]]}

DESCRIZIONE = (
    "Black-Out (dominio_f.py, modello_f.py; A23, A27): VMC OFF-Line per D secondi. S (senza scelta): allerta in "
    "{nessuna, Congelamento, Δ Temp., Inquinanti CO₂, Lim. Δ PdR, Umidità con avvio Velocità 3} con i tempi della "
    "Classe A, Black-Out che inizia a ogni istante di 0,1 s della griglia della Classe A (prima, attesa dell'avvio, "
    "durante, memorizzazione, attesa della fine, dopo), D in {10, 30, 60} s, s0 in 0..6, VMC 0,5/3,7 s, VMC finta che al "
    "ritorno della corrente si riaccende alla Velocità 1 (modello di base del simulatore, A23 ultimo capoverso) o alla "
    "velocità di prima (272.664 casi). C (scelta prima del ripristino): allerta in corso dal "
    "10,0 al 190,0 s, Black-Out da 60,0 s per 10 o 60 s, VMC finta riaccesa alla Velocità 1, s0 in 0..6, VMC 0,5/3,7 s, nessuna "
    "scelta oppure velocità 0..6 dalla finestra Telecomando o dall'App a t_ret + {0,5; 2; 5; 10; 20} s e a ogni "
    "istante di 0,1 s da t_ret + 35 a t_ret + 46 s (273.000 casi). 545.664 casi.")


def tempi_allerta(A, sub):
    """(t_on, t_off) del sensore dell'allerta."""
    if A == 'NESSUNA':
        return None, None
    if sub == 'S':
        return T_ON_EV, T_ON_EV + DURATA[A]
    return T_ON_EV, T_OFF_C


@functools.lru_cache(maxsize=None)
def griglia_S(A):
    """Istanti di inizio del Black-Out della sottoclasse S (griglia della Classe A)."""
    if A == 'NESSUNA':
        g0, g1 = 4.0, 14.0
    else:
        t_on, t_off = tempi_allerta(A, 'S')
        g0, g1 = t_on - PRIMA, t_off + M.T_OFF[A] + DOPO
    return [round(g0 + k * PASSO, 1) for k in range(int(round((g1 - g0) / PASSO)) + 1)]


@functools.lru_cache(maxsize=None)
def istanti_C(D):
    t_ret = T_BO_C + D
    out = [round(t_ret + x, 1) for x in PRESTO]
    out += [round(t_ret + RIP_C[0] + k * PASSO, 1) for k in range(int(round((RIP_C[1] - RIP_C[0]) / PASSO)) + 1)]
    return out


def _blocchi():
    out = []
    for A in ALLERTE:
        n = len(griglia_S(A))
        for s0 in VEL:
            for L in LAT:
                for D in D_S:
                    for R in RIPARTENZE:
                        out.append(('S', A, s0, L, D, R, n))
    for A in ALLERTE:
        for s0 in VEL:
            for L in LAT:
                for D in D_C:
                    out.append(('C', A, s0, L, D, 'V1', 1 + len(FONTI) * len(VEL) * len(istanti_C(D))))
    return out


BLOCCHI = _blocchi()
INIZI = []
_acc = 0
for _b in BLOCCHI:
    INIZI.append(_acc)
    _acc += _b[6]
TOTALE = _acc
_IDX = {b[:6]: i for i, b in enumerate(BLOCCHI)}


def conta():
    return TOTALE


def _fine_osservata(c):
    A = c['A']
    t_ret = c['t_bo'] + c['D']
    fine = t_ret + OSSERVA
    if A != 'NESSUNA':
        fine = max(fine, c['t_off'] + M.T_OFF[A] + DOPO + CODA)
    if c.get('t_c') is not None:
        fine = max(fine, c['t_c'] + 30.0)
    return round(fine, 1)


def caso(i):
    if not 0 <= i < TOTALE:
        raise IndexError(i)
    b = bisect.bisect_right(INIZI, i) - 1
    sub, A, s0, L, D, R, n = BLOCCHI[b]
    j = i - INIZI[b]
    t_on, t_off = tempi_allerta(A, sub)
    av = AVVIO_UMID if A == 'UMID' else AVVIO_ALTRE
    c = dict(classe='F', sub=sub, A=A, s0=s0, avvio=av, L=L, D=D, rip=R, t_on=t_on, t_off=t_off)
    base = f'F|{sub}|{A}|s{s0}|L{L}|D{int(D)}|{R}'
    if sub == 'S':
        t_bo = griglia_S(A)[j]
        c.update(t_bo=t_bo, src=None, c=None, t_c=None)
        c['id'] = f'{base}|{t_bo:.1f}'
    else:
        c['t_bo'] = T_BO_C
        if j == 0:
            c.update(src=None, c=None, t_c=None)
            c['id'] = f'{base}|-'
        else:
            j -= 1
            ist = istanti_C(D)
            fi, r = divmod(j, len(VEL) * len(ist))
            ci, k = divmod(r, len(ist))
            c.update(src=FONTI[fi], c=VEL[ci], t_c=ist[k])
            c['id'] = f'{base}|{FONTI[fi]}|{VEL[ci]}|{ist[k]:.1f}'
    c['t_ret'] = round(c['t_bo'] + D, 1)
    c['end'] = _fine_osservata(c)
    c['n'] = i
    return c


def indice(id_caso):
    p = id_caso.split('|')
    if p[0] != 'F' or len(p) not in (8, 10):
        raise KeyError(id_caso)
    sub, A, R = p[1], p[2], p[6]
    try:
        s0, L, D = int(p[3][1:]), float(p[4][1:]), float(p[5][1:])
    except ValueError:
        raise KeyError(id_caso)
    b = _IDX.get((sub, A, s0, L, D, R))
    if b is None:
        raise KeyError(id_caso)
    if sub == 'S':
        if len(p) != 8:
            raise KeyError(id_caso)
        g = griglia_S(A)
        k = int(round((float(p[7]) - g[0]) / PASSO))
        if not 0 <= k < len(g):
            raise KeyError(id_caso)
        return INIZI[b] + k
    if len(p) == 8:
        if p[7] != '-':
            raise KeyError(id_caso)
        return INIZI[b]
    ist = istanti_C(D)
    t = round(float(p[9]), 1)
    if p[7] not in FONTI or int(p[8]) not in VEL or t not in ist:
        raise KeyError(id_caso)
    return INIZI[b] + 1 + (FONTI.index(p[7]) * len(VEL) + VEL.index(int(p[8]))) * len(ist) + ist.index(t)


def caso_da_id(id_caso):
    c = caso(indice(id_caso))
    if c['id'] != id_caso:
        raise KeyError(id_caso)
    return c


def elenca(da=0, a=None):
    a = TOTALE if a is None else min(a, TOTALE)
    for i in range(max(0, da), a):
        yield caso(i)


def caso_A(c):
    """Il caso della Classe A con la stessa allerta e la stessa scelta (senza Black-Out): base del modello."""
    return dict(classe='A', A=c['A'], s0=c['s0'], avvio=c['avvio'], L=c['L'], t_on=c['t_on'] or T_ON_EV,
                t_off=c['t_off'] or T_ON_EV, src=c.get('src'), c=c.get('c'), t_c=c.get('t_c'), end=c['end'])


def fase_bo(c):
    """Posizione dell'inizio del Black-Out rispetto all'allerta (fasi della Classe A, modello.fase)."""
    if c['A'] == 'NESSUNA':
        return 'nessuna'
    return M.fase(caso_A(c), c['t_bo'])


def zona(c):
    if c.get('src') is None:
        return 'senza_scelta'
    return 'presto' if c['t_c'] < c['t_ret'] + RIP_C[0] - 1e-9 else 'ripristino'


def sottoclasse(c):
    if c['sub'] == 'S':
        return f"F/S/{c['A']}/D{int(c['D'])}/{fase_bo(c)}"
    return f"F/C/{c['A']}/D{int(c['D'])}/{zona(c)}"


def scenario(c):
    """Scenario per il simulatore (banco lean, /home/user/w/lib/banco.py)."""
    A = c['A']
    setup = [list(FERMA), ['latency', c['L']]]
    if c['rip'] == 'R':
        setup.append(['resume', True])
    setup += [list(x) for x in PREP.get(A, [])]
    if A == 'UMID':
        setup.append(['select', S_UMID, OPT[c['avvio']]])
    setup.append(['press', c['s0']])
    tl = []
    if A != 'NESSUNA':
        tl.append([c['t_on'], ['env', dict(ON[A])]])
        tl.append([c['t_off'], ['env', dict(OFF[A])]])
    tl.append([c['t_bo'], ['online', False]])
    tl.append([c['t_ret'], ['online', True]])
    if c.get('src') is not None:
        tl.append([c['t_c'], [c['src'], c['c']]])
    tl.sort(key=lambda x: x[0])     # stabile: a parita' di istante il sensore, poi la corrente, poi la scelta
    meta = {k: c[k] for k in ('classe', 'sub', 'A', 's0', 'avvio', 'L', 'D', 'rip', 't_on', 't_off', 't_bo', 't_ret',
                              'src', 'c', 't_c', 'n')}
    meta['fam'] = 'VC-F'
    return dict(id=c['id'], setup=setup, settle=10, timeline=tl, checks=[], end=c['end'], meta=meta)


def valuta(c, grezzo):
    import modello_f
    return modello_f.valuta(c, grezzo)
