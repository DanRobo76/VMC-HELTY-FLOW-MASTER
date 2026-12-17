"""Classe E del controllo completo: Calendario (giro 6, 17-12-2026).

Foglio Logiche del 16-12-2026: A25 (Calendario e i suoi N.B.), C6/D6 «SE DURANTE L'ALLERTA UNA FASCIA DEL CALENDARIO
INIZIA O FINISCE, A FINE ALLERTA DECIDE IL CALENDARIO (VELOCITA' DELLA FASCIA, OPPURE VELOCITA' 0 SE LA FASCIA E'
FINITA)», A21 N.B. (Umidita' e Calendario), A27 (interruttore «VMC ON/OFF in Funzione del Calendario»); punto 9 deciso
(Fascia dei giorni prima dentro un'allerta a cavallo della mezzanotte: a fine allerta Velocita' 0).

Orologio (fatto del simulatore): l'orologio virtuale parte da ``ORA_INIZIO`` (ora locale Europe/Rome, giovedi'
15-01-2026, come vclock.START_EPOCH ma la sera) cosi' che l'inizio della timeline (t0, dopo avvio, riscaldamento di
300 s, settle e allineamento al minuto + 1 s: runner.run_scenario) cada alle 23:53:01; la mezzanotte e' a
t = ``MEZZANOTTE`` (419 s). Ogni caso parte dallo stesso stato riscaldato (un processo figlio per caso), quindi t0 e'
lo stesso per tutti i casi: ``esegui.py`` e il banco della classe impostano l'orologio con ``inizio_orologio()``.

Fasce (A25 N.B.: «LE FASCE NON POSSONO ATTRAVERSARE LA MEZZANOTTE», «LA 1° FASCIA DEVE PRECEDERE LA 2° (ALMENO 1
MINUTO ...) E TUTTI GLI ORARI DEVONO ESSERE DIVERSI»): 1° Fascia di giovedi' 08:00-09:00 (gia' finita, solo per avere
il giorno valido), 2° Fascia di giovedi' (quella provata) 23:55-23:57 (t = 119-239 s) oppure, a cavallo della
mezzanotte (posizione M), 23:58-23:59 (t = 299-359 s) dentro un'allerta che finisce alle 00:00:30 di venerdi' (t = 449
s); gli altri giorni senza fasce (tutti gli orari 00:00 = giorno disabilitato). Gli orari si scrivono con l'azione
('datetime_min', entita', minuti dopo t0) del runner (setup_t0) e l'allineamento al minuto (align_minute).

Dimensioni (ognuna con il motivo):
- allerta A in {NESSUNA, Congelamento, Δ Temp., Inquinanti CO₂, Lim. Δ PdR, Umidita'}: le priorita' di A25 dentro e
  fuori dal Calendario (VOC: stessa colonna E del CO₂, coperta dalla Classe A; Free: Classe D; Black-Out: Classe F);
  sensori e durate come la Classe A (dominio.ON/OFF/PREP);
- interruttore «VMC ON/OFF in Funzione del Calendario» in {ON, OFF} (A27, A25 N.B. «LA FASCIA NON RIPARTE SE VMC ON/OFF
  in Funzione del Calendario E' SU OFF»): con OFF la fascia programmata non deve fare nulla (solo casi senza scelta:
  una allerta e una scelta senza Calendario sono la Classe A);
- velocita' di partenza s0 in {0, 2} (VMC ferma: la fascia la avvia; VMC in moto: la fascia la cambia; A25);
- velocita' della fascia vf in {1, 3} (1 = la velocita' di Δ Temp. e Inquinanti; 3 = diversa da tutte le velocita'
  delle allerte e da s0);
- VMC 0,5 / 3,7 s (come la Classe A);
- posizione della fascia rispetto all'allerta (istanti del comando d'avvio t_a = sensore + TIMING, A27 N.B. «UN'ALLERTA
  CONTA PER LE ALTRE LOGICHE DAL SUO AVVIO»):
    I = la fascia inizia durante l'allerta (t_a = inizio fascia - 10 s, durata della Classe A),
    F = la fascia finisce durante l'allerta (t_a = fine fascia - 10 s, rientro 40 s dopo la fine della fascia: con
        l'Umidita' ancora fuori soglia la ripartenza di A25 N.B. avviene prima del rientro),
    D = l'allerta e' tutta dentro la fascia (t_a = inizio fascia + 30 s, durata della Classe A),
    T = la fascia inizia e finisce durante l'allerta (t_a = inizio fascia - 30 s, rientro 40 s dopo la fine),
    M = come T a cavallo della mezzanotte (punto 9: Fascia di ieri tutta dentro l'allerta; rientro alle 00:00:30);
  per ogni posizione un caso senza scelta e una scelta (finestra Telecomando card_u o App press, velocita' 0..6) a
  ogni istante di 0,1 s da 1 s prima a 1 s dopo ogni comando del Foglio: entrata nella fascia (inizio + 3 + 5 s, A25
  «ENTRATA E USCITA DAL GIORNO - TIMING 3 SECONDI (ALL'ENTRATA IL COMANDO ALLA VMC PARTE DOPO ULTERIORI 5 SECONDI)»),
  uscita (fine + 3 s), avvio dell'allerta (t_a) e sua fine (rientro + TIMING); istanti uguali di due finestre contano
  una volta;
- spazzata senza scelta (S, solo ON): comando d'avvio dell'allerta (durata della Classe A) a ogni istante di 0,1 s da
  quando l'allerta finisce 3 s prima dell'inizio della fascia a 12 s dopo l'inizio (SI) e da quando finisce 3 s prima
  della fine della fascia a 6 s dopo la fine (SF): la fascia che inizia o finisce prima, durante, dopo l'allerta.
NESSUNA: solo la posizione N (fascia 23:55-23:57, scelta intorno all'entrata e all'uscita).

Conto: vedi ``conta()`` (somma dei blocchi, ``BLOCCHI``): 276.768 casi = 240.000 con l'interruttore su ON nelle
posizioni (208 blocchi: 1 senza scelta + 2 fonti x 7 velocita' x istanti delle finestre) + 208 con OFF + 36.560 della
spazzata (80 blocchi).
"""
from __future__ import annotations

import bisect
import datetime as _dt
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ALLERTE = ['NESSUNA', 'CONG', 'DELTA', 'CO2', 'PDR', 'UMID']
CAL = ['ON', 'OFF']
S0 = [0, 2]
VF = [1, 3]
LAT = [0.5, 3.7]
POS = ['I', 'F', 'D', 'T', 'M']
SWEEP = ['SI', 'SF']
FONTI = ['card_u', 'press']
VEL = [0, 1, 2, 3, 4, 5, 6]
PASSO = 0.1
FIN = (-1.0, 1.0)
CODA = 25.0

ORA_INIZIO = '2026-01-15 23:47'        # ora locale dell'avvio dell'orologio virtuale (t0 = 23:53:01, misurato)
T0_ORA = (23, 53, 1)                   # ora locale di t0 (controllata da modello_e.valuta con il campo t0 del grezzo)
MEZZANOTTE = 419.0                     # t della mezzanotte (00:00:00 di venerdi')
FASCIA = (2, 4)                        # 2° Fascia di giovedi': minuti dopo t0 (23:55-23:57)
FASCIA_M = (5, 6)                      # posizione M: 23:58-23:59
T_ENTRATA = 3.0 + 5.0                  # A25: TIMING 3 s + 5 s dello script della fascia
T_USCITA = 3.0                         # A25: TIMING 3 s
AVVIO_UMID = 2                         # [Set Velocita' Umidita' di Avvio] di base del simulatore (scen.base_setup)

T_ON = {'CONG': 0.0, 'DELTA': 4.0, 'CO2': 8.0, 'PDR': 16.0, 'UMID': 28.0, 'NESSUNA': 0.0}   # C6-G6, A21
T_OFF = dict(T_ON)
DURATA = {'CONG': 16.0, 'DELTA': 24.0, 'CO2': 32.0, 'PDR': 48.0, 'UMID': 48.0, 'NESSUNA': 0.0}  # Classe A

CAL_SW = 'input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'
FERMA = ['ferma', 'aggiorna_aria_scambiata_e_gestisci_countdown']
OPT = {0: 'Velocità 0', 1: 'Velocità 1', 2: 'Velocità 2', 3: 'Velocità 3', 4: 'Velocità 4', 5: 'Iperventilazione',
       6: 'Notturna'}


def inizio_orologio():
    """Epoch dell'avvio dell'orologio virtuale (vclock.START_EPOCH) per la Classe E."""
    import zoneinfo
    d = _dt.datetime.strptime(ORA_INIZIO, '%Y-%m-%d %H:%M').replace(tzinfo=zoneinfo.ZoneInfo('Europe/Rome'))
    return d.timestamp()


def fascia(pos):
    """(inizio, fine) della 2° Fascia di giovedi' in secondi dalla timeline (t0 = minuto + 1 s: runner)."""
    k1, k2 = FASCIA_M if pos == 'M' else FASCIA
    return 60.0 * k1 - 1.0, 60.0 * k2 - 1.0


def tempi_pos(A, pos):
    """(t_on, t_off) del sensore dell'allerta nella posizione pos."""
    f_on, f_off = fascia(pos)
    if pos == 'N':
        return None, None
    if pos == 'I':
        t_a = f_on - 10.0
        return t_a - T_ON[A], t_a - T_ON[A] + DURATA[A]
    if pos == 'F':
        t_a = f_off - 10.0
        return t_a - T_ON[A], f_off + 40.0
    if pos == 'D':
        t_a = f_on + 30.0
        return t_a - T_ON[A], t_a - T_ON[A] + DURATA[A]
    if pos == 'T':
        t_a = f_on - 30.0
        return t_a - T_ON[A], f_off + 40.0
    if pos == 'M':
        t_a = f_on - 30.0
        return t_a - T_ON[A], MEZZANOTTE + 30.0
    raise KeyError(pos)


def comandi(A, pos, t_on, t_off):
    """Istanti dei comandi del Foglio intorno ai quali c'e' la griglia delle scelte."""
    f_on, f_off = fascia(pos)
    k = {'FI': f_on + T_ENTRATA, 'FU': f_off + T_USCITA}
    if A != 'NESSUNA':
        k['AA'] = t_on + T_ON[A]
        k['AF'] = t_off + T_OFF[A]
    return k


def _istanti(K):
    out = set()
    for x in K.values():
        for i in range(int(round((FIN[1] - FIN[0]) / PASSO)) + 1):
            out.add(round(x + FIN[0] + i * PASSO, 1))
    return sorted(out)


def _sweep_ta(A, w):
    """Istanti del comando d'avvio dell'allerta nella spazzata SI / SF."""
    f_on, f_off = fascia('I')
    lung = DURATA[A] + T_OFF[A] - T_ON[A]          # t_e - t_a
    if w == 'SI':
        lo, hi = f_on - 3.0 - lung, f_on + 12.0
    else:
        lo, hi = f_off - 3.0 - lung, f_off + 6.0
    n = int(round((hi - lo) / PASSO)) + 1
    return [round(lo + i * PASSO, 1) for i in range(n)]


def _blocchi():
    out = []
    for A in ALLERTE:
        poss = ['N'] if A == 'NESSUNA' else POS
        for cal in CAL:
            for pos in poss:
                for s0 in S0:
                    for vf in VF:
                        for L in LAT:
                            if cal == 'OFF':
                                n = 1
                            else:
                                t_on, t_off = tempi_pos(A, pos)
                                n = 1 + len(FONTI) * len(VEL) * len(_istanti(comandi(A, pos, t_on, t_off)))
                            out.append(('P', A, cal, pos, s0, vf, L, n))
        if A == 'NESSUNA':
            continue
        for w in SWEEP:
            for s0 in S0:
                for vf in VF:
                    for L in LAT:
                        out.append(('S', A, 'ON', w, s0, vf, L, len(_sweep_ta(A, w))))
    return out


BLOCCHI = _blocchi()
INIZI = []
_acc = 0
for _b in BLOCCHI:
    INIZI.append(_acc)
    _acc += _b[7]
TOTALE = _acc

DESCRIZIONE = (
    "Calendario (dominio_e.py, modello_e.py): 2° Fascia di giovedi' 23:55-23:57 (o 23:58-23:59 a cavallo della "
    "mezzanotte), allerta in {nessuna, Congelamento, Δ Temp., CO₂, Lim. Δ PdR, Umidita'} con la fascia che inizia (I) o "
    "finisce (F) durante l'allerta, l'allerta dentro la fascia (D), la fascia tutta dentro l'allerta (T) e a cavallo "
    "della mezzanotte (M, punto 9); interruttore del Calendario ON/OFF; s0 in {0,2}; velocita' della fascia in {1,3}; "
    "VMC 0,5/3,7 s; nessuna scelta o una scelta 0..6 (card_u/press) a ogni 0,1 s da 1 s prima a 1 s dopo l'entrata, "
    "l'uscita, l'avvio e la fine dell'allerta; spazzata senza scelta del comando d'avvio dell'allerta a ogni 0,1 s "
    "intorno all'inizio e alla fine della fascia. " + f"{TOTALE:,}".replace(',', '.') + " casi")


def conta():
    return TOTALE


def _base_caso(kind, A, cal, pos, s0, vf, L):
    c = dict(classe='E', A=A, cal=cal, pos=pos, s0=s0, vf=vf, L=L, avvio=AVVIO_UMID)
    c['f_on'], c['f_off'] = fascia('M' if pos == 'M' else 'I')
    return c


def caso(i):
    if not 0 <= i < TOTALE:
        raise IndexError(i)
    b = bisect.bisect_right(INIZI, i) - 1
    kind, A, cal, pos, s0, vf, L, n = BLOCCHI[b]
    j = i - INIZI[b]
    c = _base_caso(kind, A, cal, pos, s0, vf, L)
    pref = f'E|{A}|{cal}|{pos}|s{s0}|f{vf}|L{L}'
    if kind == 'S':
        t_a = _sweep_ta(A, pos)[j]
        c['t_on'] = round(t_a - T_ON[A], 1)
        c['t_off'] = round(c['t_on'] + DURATA[A], 1)
        c.update(src=None, c=None, t_c=None, k=None)
        c['id'] = f'{pref}|{t_a:.1f}'
    else:
        t_on, t_off = tempi_pos(A, pos)
        c['t_on'], c['t_off'] = t_on, t_off
        if j == 0:
            c.update(src=None, c=None, t_c=None, k=None)
            c['id'] = f'{pref}|-'
        else:
            j -= 1
            ist = _istanti(comandi(A, pos, t_on, t_off))
            fi, r = divmod(j, len(VEL) * len(ist))
            ci, k = divmod(r, len(ist))
            c.update(src=FONTI[fi], c=VEL[ci], t_c=ist[k])
            c['id'] = f'{pref}|{FONTI[fi]}|{VEL[ci]}|{ist[k]:.1f}'
    c['K'] = comandi(A, pos if pos in POS or pos == 'N' else 'I', c.get('t_on'), c.get('t_off'))
    ultimo = max([c['f_off'] + T_USCITA] + ([c['t_off'] + T_OFF[A]] if A != 'NESSUNA' else []) + [c.get('t_c') or 0])
    if A == 'UMID':
        ultimo = max(ultimo, c['f_off'] + T_USCITA + 28.0)
    c['end'] = round(ultimo + 12.0 + CODA, 1)
    c['n'] = i
    return c


def indice(id_caso):
    p = id_caso.split('|')
    if p[0] != 'E' or len(p) not in (8, 10):
        raise KeyError(id_caso)
    A, cal, pos, s0, vf, L = p[1], p[2], p[3], int(p[4][1:]), int(p[5][1:]), float(p[6][1:])
    kind = 'S' if pos in SWEEP else 'P'
    for b, x in enumerate(BLOCCHI):
        if x[:7] == (kind, A, cal, pos, s0, vf, L):
            break
    else:
        raise KeyError(id_caso)
    if kind == 'S':
        ts = _sweep_ta(A, pos)
        t = round(float(p[7]), 1)
        if t not in ts:
            raise KeyError(id_caso)
        return INIZI[b] + ts.index(t)
    if p[7] == '-':
        return INIZI[b]
    if cal == 'OFF' or len(p) != 10:
        raise KeyError(id_caso)
    t_on, t_off = tempi_pos(A, pos)
    ist = _istanti(comandi(A, pos, t_on, t_off))
    t = round(float(p[9]), 1)
    if t not in ist or p[7] not in FONTI or int(p[8]) not in VEL:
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


def zona(c):
    """Finestra della scelta: il comando piu' vicino (FI entrata, FU uscita, AA avvio, AF fine dell'allerta)."""
    if c.get('src') is None:
        return 'senza_scelta'
    return min(c['K'], key=lambda k: (abs(c['t_c'] - c['K'][k]), k))


def sottoclasse(c):
    if c['pos'] in SWEEP:
        return f"E/{c['A']}/{c['pos']}"
    return f"E/{c['A']}/{c['cal']}/{c['pos']}/{zona(c)}"


def scenario(c):
    """Scenario per il simulatore (banco lean con l'orologio della classe: inizio_orologio())."""
    import dominio as D
    A, L = c['A'], c['L']
    setup = [list(FERMA), ['latency', L]]
    setup += [list(x) for x in D.PREP.get(A, [])]
    setup += [['select', 'input_select.vmc_master_speed_2_fascia_calendario', OPT[c['vf']]],
              ['select', 'input_select.vmc_master_speed_1_fascia_calendario', OPT[c['vf']]],
              ['datetime', 'input_datetime.vmc_master_accensione_giovedi', '08:00:00'],
              ['datetime', 'input_datetime.vmc_master_spegnimento_giovedi', '09:00:00']]
    setup.append(['press', c['s0']])
    k1, k2 = FASCIA_M if c['pos'] == 'M' else FASCIA
    t0a = [['datetime_min', 'input_datetime.vmc_master_accensione_giovedi_2', k1],
           ['datetime_min', 'input_datetime.vmc_master_spegnimento_giovedi_2', k2]]
    if c['cal'] == 'ON':
        t0a.append(['switch', CAL_SW, True])
    tl = []

    def env(t, kv):
        kv = dict(kv)
        if 'voc' in kv:
            tl.append([t, ['voc', kv.pop('voc')]])
        if kv:
            tl.append([t, ['env', kv]])
    if A != 'NESSUNA':
        env(c['t_on'], D.ON[A])
        env(c['t_off'], D.OFF[A])
    if c.get('src') is not None:
        tl.append([c['t_c'], [c['src'], c['c']]])
    tl.sort(key=lambda x: x[0])     # stabile: a parita' di istante l'allerta prima della scelta
    meta = {k: c.get(k) for k in ('classe', 'A', 'cal', 'pos', 's0', 'vf', 'L', 'src', 'c', 't_c', 't_on', 't_off', 'n')}
    meta['fam'] = 'VC-E'
    return dict(id=c['id'], setup=setup, settle=10, align_minute=True, setup_t0=t0a, timeline=tl, checks=[],
                end=c['end'], meta=meta)


def valuta(c, grezzo):
    import modello_e
    return modello_e.valuta(c, grezzo)
