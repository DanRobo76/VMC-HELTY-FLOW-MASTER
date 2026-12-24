"""Classe D del controllo completo: Free Cooling / Free Heating (giro 6, 17-12-2026).

Foglio Logiche del 16-12-2026: righe 14-19 (A14-G19), Note 2-3 (A29, A30), A21 («SALVO LA SOSPENSIONE FREE
COOL./HEAT.»), D6/E6/F6 (frasi della Free sospesa), decisioni del 24-25/11 (b40/b41: Free sospesa da un'allerta ->
Velocita' 1 [NOTA 3], ripresa in Free, avviso di 24 s con condizioni sfavorevoli, scelta mantenuta 20 s che annulla
la ripresa, mese non programmato).

Dominio (esaustivo e finito; ogni dimensione con il suo motivo):
- modo M in {H, C}: Free Heating (righe 16 e 19, interruttore «VMC ON/OFF in Funzione della Vel. Free Heating») e
  Free Cooling (righe 15 e 18, interruttore della Vel. Free Cooling): le condizioni favorevoli sono opposte
  (B16 «TEMPERATURA ESTERNA >= TEMPERATURA INTERNA», B18 «TEMPERATURA ESTERNA <= TEMPERATURA INTERNA»);
- mese: P (programmato: il giorno del simulatore e' il 15 gennaio, vclock.START_EPOCH; Free Heating novembre-febbraio,
  Free Cooling dicembre-febbraio) o N (non programmato: righe 14 e 17, «[MESE NON PROGRAMMATO]»; Heating marzo-maggio,
  Cooling giugno-agosto, come la famiglia FRT);
- profilo delle condizioni (temperatura esterna te contro l'interna ti; valori del simulatore alerts.FREE_FAV /
  FREE_UNFAV): FF favorevoli sempre (righe 16/18), SS sfavorevoli sempre (Free sospesa gia' nel setup: righe 15/19,
  B15/B19 «VELOCITA 0 [NOTA 2] - TIMING 24 SECONDI»), SF sfavorevoli e poi favorevoli al rientro del sensore
  dell'allerta (A29/A30 «AD ALLERTA TERMINATA RIPRESA AUTOMATICA DELLA VELOCITA'»: ripresa in Free), FS favorevoli e
  poi sfavorevoli con l'allerta in corso (B15/B19: avviso di 24 s, «CON ALLARME INQUINAMENTO: VELOCITA' 1 [NOTA 3] -
  TIMING 20 SECONDI», «CON ALLERTA UMIDITA': VELOCITA' 1 [NOTA 3] - TIMING 24 SECONDI»). Con il mese non programmato
  solo FF e SS (B14 = B17: la velocita' Free non dipende dalle condizioni);
- allerta A in {nessuna, Congelamento, Δ Temp., Inquinanti CO₂, Lim. Δ PdR, Umidita'} (colonne B-G; VOC = CO₂, stessa
  colonna E e gia' provato uguale nelle Classi A e B); Umidita' con [Set Velocita' Umidita' di Avvio] 0 (A21 «CON [Set
  Velocita' Umidita' di Avvio] SU VELOCITA' 0 LA VMC RESTA FERMA») o 2 (valore di base del simulatore);
- tempo di risposta della VMC 0,5 s e 3,7 s (come la Classe A);
- partenza: VMC in Free (velocita' 7 del simulatore, «Free Cooling», premuta dal telecomando della VMC nel setup
  come la famiglia FRT); con SS e SF la Free e' gia' sospesa (VMC a Velocita' 0) all'inizio della timeline;
- scelta: nessuna, oppure una velocita' in 0..7 (7 = Free: A29 «SCEGLIENDO FREE COOL./HEAT. CON CONDIZIONI ANCORA
  SFAVOREVOLI ...») dalla finestra Telecomando (card_u) o dall'App/telecomando della VMC (press), a ogni istante di
  0,1 s nelle finestre da 2 s prima a 4 s dopo ogni comando del Foglio della Free e dell'allerta (unione, senza
  doppioni): avvio (t_on + TIMING) e fine (t_off + TIMING) dell'allerta, avviso della Free (FS: 20 e 24 s dopo che le
  condizioni diventano sfavorevoli), ripresa (SF: 20 e 24 s dopo il ritorno delle condizioni favorevoli), Umidita'
  con la Free sospesa (24 e 28 s, G19 contro G6); senza allerta e senza comandi della Free: da 8,0 a 14,0 s.

Istanti: sensore dell'allerta oltre soglia a 10,0 s; durate (secondi fino al rientro): Congelamento 16, Δ Temp. 16
(meno dei 24 s dell'avviso: con la Free Heating la temperatura esterna dell'allerta e' sfavorevole, cosi' l'avviso
non scatta durante l'allerta con il profilo FF), Inquinanti 40 e Umidita' 64 (con FS l'avviso di 20/24 s cade
dentro l'allerta, almeno 6 s prima del rientro), Lim. Δ PdR 48 (come la Classe A). Sensori: Congelamento con la
temperatura interna 3 °C (come la Classe A, perche' il Δ Temp. non parta) e le temperature esterne della Free
adattate (H: favorevole 5, sfavorevole 0; C: favorevole 0, sfavorevole 10: con 22 °C esterni e 3 °C interni il
punto di rugiada esterno supera l'interno e parte il Lim. Δ PdR, visto nella sonda del 17-12); Lim. Δ PdR con la temperatura esterna
dalla parte della condizione del profilo (H: 22 favorevole / 19,5 sfavorevole; C: 19,5 favorevole / 22 sfavorevole;
punto di rugiada esterno ~19-22 °C contro ~9 °C interno).

Fuori dal dominio (motivo nel rapporto): cambio del mese durante la ripresa (A30 N.B.: serve un cambio di data),
due scelte, interruttori della Free spenti durante l'allerta (Classe G), Calendario (Classe E), Black-Out (Classe F),
VOC (= CO₂), la Free con due allerte.
"""
from __future__ import annotations

import bisect
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

MODI = ['H', 'C']
MESI = ['P', 'N']
PROFILI = {'P': ['FF', 'SS', 'SF', 'FS'], 'N': ['FF', 'SS']}
ALLERTE = ['NESSUNA', 'CONG', 'DELTA', 'CO2', 'PDR', 'UMID']
AVVIO_UMID = [0, 2]
AVVIO_ALTRE = 2
LAT = [0.5, 3.7]
FONTI = ['card_u', 'press']
SCELTE = [0, 1, 2, 3, 4, 5, 6, 7]
S0 = 7                                   # VMC in Free (velocita' 7 del simulatore, runner.SPEED_LABEL 'Free Cooling')
PASSO = 0.1
FIN = (-2.0, 4.0)                        # finestra delle scelte intorno a ogni comando
SETTLE = 45
CODA = 40.0
T_ON_EV = 10.0
DURATA = {'NESSUNA': 0.0, 'CONG': 16.0, 'DELTA': 16.0, 'CO2': 40.0, 'PDR': 48.0, 'UMID': 64.0}
T_ON = {'NESSUNA': 0.0, 'CONG': 0.0, 'DELTA': 4.0, 'CO2': 8.0, 'PDR': 16.0, 'UMID': 28.0}   # C6-G6, A21
T_OFF = dict(T_ON)
T_AVVISO = 24.0                          # B15/B19, A29/A30 «TIMING 24 SECONDI SENZA ALLARME INQUINAMENTO»
T_AVVISO_INQ = 20.0                      # B15/B19, A29/A30 «TIMING 20 SECONDI CON ALLARME INQUINAMENTO»
T_UMID_SOSP = 24.0                       # G19/B19 «VELOCITA' 1 [NOTA 3] - TIMING 24 SECONDI» (G6: 28)

MESI_SEL = dict(m1h='input_select.vmc_master_mese_1_fascia_freeheating',
                m2h='input_select.vmc_master_mese_2_fascia_freeheating',
                m1c='input_select.vmc_master_mese_1_fascia_freecooling',
                m2c='input_select.vmc_master_mese_2_fascia_freecooling')
SW = dict(H='input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_freeheating',
          C='input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_freecooling')
S_UMID = 'input_select.vmc_master_speed_umidita'
FERMA = ['ferma', 'aggiorna_aria_scambiata_e_gestisci_countdown']
OPT = {0: 'Velocità 0', 1: 'Velocità 1', 2: 'Velocità 2', 3: 'Velocità 3', 4: 'Velocità 4', 5: 'Iperventilazione',
       6: 'Notturna'}


def mesi(M, mese):
    """Mesi delle fasce (heating, cooling) come la famiglia FRT: il 15 gennaio e' dentro solo la fascia programmata."""
    if mese == 'P':
        return (('Novembre', 'Febbraio'), ('Giugno', 'Agosto')) if M == 'H' else \
            (('Marzo', 'Maggio'), ('Dicembre', 'Febbraio'))
    return ('Marzo', 'Maggio'), ('Giugno', 'Agosto')


def ti(A):
    return 3.0 if A == 'CONG' else 20.0


def te_cond(M, A, fav):
    """Temperatura esterna favorevole / sfavorevole alla Free (B16/B19 per H, B18/B15 per C) con l'interna ti(A)."""
    if A == 'CONG':
        return {('H', True): 5.0, ('H', False): 0.0, ('C', True): 0.0, ('C', False): 10.0}[(M, fav)]
    return {('H', True): 22.0, ('H', False): 10.0, ('C', True): 10.0, ('C', False): 25.0}[(M, fav)]


def favorevole(M, te, ti_):
    """B16 (H) «TEMPERATURA ESTERNA >= TEMPERATURA INTERNA», B18 (C) «TEMPERATURA ESTERNA <= TEMPERATURA INTERNA»."""
    return te >= ti_ if M == 'H' else te <= ti_


def sensori_on(M, A, fav):
    """Valori dei sensori dell'allerta oltre soglia (fav: condizione della Free in quel momento, per il PdR)."""
    if A == 'CONG':
        return {'te': -19.0}
    if A == 'DELTA':
        return {'te': -5.0}
    if A == 'CO2':
        return {'co2': 1500.0}
    if A == 'UMID':
        return {'ui': 80.0}
    if A == 'PDR':
        te = {('H', True): 22.0, ('H', False): 19.5, ('C', True): 19.5, ('C', False): 22.0}[(M, fav)]
        return {'ue': 99.0, 'te': te}
    return {}


def tempi(c):
    """Istanti del caso: t_on, t_a (avvio dell'allerta), t_off, t_e (fine), t_x (condizioni sfavorevoli, FS),
    t_f (condizioni favorevoli, SF)."""
    A, prof = c['A'], c['prof']
    t_on = T_ON_EV
    t_off = t_on + DURATA[A]
    t_a, t_e = t_on + T_ON[A], t_off + T_OFF[A]
    t_x = t_f = None
    if prof == 'FS':
        t_x = t_off if A in ('CONG', 'DELTA', 'PDR') else (t_on if A == 'NESSUNA' else t_a + 2.0)
    if prof == 'SF':
        t_f = t_off
    return dict(t_on=t_on, t_a=t_a, t_off=t_off, t_e=t_e, t_x=t_x, t_f=t_f)


def comandi(c):
    """Istanti dei comandi del Foglio intorno ai quali si scelgono gli istanti della scelta."""
    T = tempi(c)
    A = c['A']
    ks = []
    if A == 'NESSUNA':
        ks.append(T['t_on'] + 1.0)
    else:
        ks += [T['t_a'], T['t_e']]
        if A == 'UMID' and c['prof'] in ('SS', 'SF') and c['mese'] == 'P':
            ks += [T['t_on'] + T_UMID_SOSP]
    if T['t_x'] is not None:
        ks += [T['t_x'] + T_AVVISO_INQ, T['t_x'] + T_AVVISO]
    if T['t_f'] is not None:
        ks += [T['t_f'] + T_AVVISO_INQ, T['t_f'] + T_AVVISO]
    return sorted(set(round(k, 1) for k in ks))


def istanti(c):
    out = set()
    n = int(round((FIN[1] - FIN[0]) / PASSO)) + 1
    for K in comandi(c):
        for i in range(n):
            out.add(round(K + FIN[0] + i * PASSO, 1))
    return sorted(out)


def _blocchi():
    out = []
    for M in MODI:
        for mese in MESI:
            for prof in PROFILI[mese]:
                for A in ALLERTE:
                    for av in (AVVIO_UMID if A == 'UMID' else [AVVIO_ALTRE]):
                        for L in LAT:
                            b = dict(M=M, mese=mese, prof=prof, A=A, avvio=av, L=L)
                            g = istanti(b)
                            out.append((M, mese, prof, A, av, L, g, 1 + len(FONTI) * len(SCELTE) * len(g)))
    return out


BLOCCHI = _blocchi()
INIZI = []
_acc = 0
for _b in BLOCCHI:
    INIZI.append(_acc)
    _acc += _b[7]
TOTALE = _acc

DESCRIZIONE = (
    "Free Cool./Heat. (dominio_d.py, modello_d.py): VMC in Free (velocita' 7) con Free Heating o Free Cooling, mese "
    "programmato (righe 15/16/18/19) o no (righe 14/17), condizioni favorevoli sempre (FF), sfavorevoli sempre (SS, "
    "Free sospesa), sfavorevoli poi favorevoli al rientro del sensore (SF, ripresa) o favorevoli poi sfavorevoli con "
    "l'allerta in corso (FS, avviso di 24/20 s) (mese non programmato: FF e SS); allerta in {nessuna, Congelamento, "
    "Δ Temp., Inquinanti CO₂, Lim. Δ PdR, Umidita' (avvio 0 o 2)} con il sensore oltre soglia a 10,0 s; VMC 0,5/3,7 s; "
    "nessuna scelta oppure una velocita' 0..7 (7 = Free) dalla finestra Telecomando o dall'App a ogni istante di 0,1 s "
    "da 2 s prima a 4 s dopo ogni comando del Foglio della Free e dell'allerta. %d casi." % TOTALE)


def conta():
    return TOTALE


def _id(c):
    base = f"D|{c['M']}{c['mese']}|{c['prof']}|{c['A']}|a{c['avvio']}|L{c['L']}"
    if c.get('src') is None:
        return base + '|-'
    return base + f"|{c['src']}|{c['c']}|{c['t_c']:.1f}"


def caso(i):
    if not 0 <= i < TOTALE:
        raise IndexError(i)
    b = bisect.bisect_right(INIZI, i) - 1
    M, mese, prof, A, av, L, g, n = BLOCCHI[b]
    j = i - INIZI[b]
    c = dict(classe='D', M=M, mese=mese, prof=prof, A=A, avvio=av, L=L, s0=S0)
    c.update(tempi(c))
    if j == 0:
        c.update(src=None, c=None, t_c=None)
    else:
        j -= 1
        fi, r = divmod(j, len(SCELTE) * len(g))
        ci, k = divmod(r, len(g))
        c.update(src=FONTI[fi], c=SCELTE[ci], t_c=g[k])
    c['id'] = _id(c)
    c['end'] = round(max(comandi(c)) + FIN[1] + CODA, 1)
    c['n'] = i
    return c


def indice(id_caso):
    p = id_caso.split('|')
    if p[0] != 'D' or len(p) not in (7, 9):
        raise KeyError(id_caso)
    M, mese, prof, A, av, L = p[1][0], p[1][1:], p[2], p[3], int(p[4][1:]), float(p[5][1:])
    for b, x in enumerate(BLOCCHI):
        if x[:6] == (M, mese, prof, A, av, L):
            break
    else:
        raise KeyError(id_caso)
    if p[6] == '-':
        return INIZI[b]
    g = BLOCCHI[b][6]
    t = round(float(p[8]), 1)
    if t not in g or p[6] not in FONTI or int(p[7]) not in SCELTE:
        raise KeyError(id_caso)
    return INIZI[b] + 1 + (FONTI.index(p[6]) * len(SCELTE) + SCELTE.index(int(p[7]))) * len(g) + g.index(t)


def caso_da_id(id_caso):
    c = caso(indice(id_caso))
    if c['id'] != id_caso:
        raise KeyError(id_caso)
    return c


def elenca(da=0, a=None):
    a = TOTALE if a is None else min(a, TOTALE)
    for i in range(max(0, da), a):
        yield caso(i)


def fase(c, t):
    """Fase di un istante rispetto all'allerta (stesso istante di un comando = dopo)."""
    if c['A'] == 'NESSUNA':
        return 'nessuna'
    if t < c['t_on'] - 1e-9:
        return 'prima'
    if t < c['t_a'] - 1e-9:
        return 'attesa_avvio'
    if t < c['t_off'] - 1e-9:
        return 'durante'
    if t < c['t_e'] - 1e-9:
        return 'attesa_fine'
    return 'dopo'


def sottoclasse(c):
    base = f"D/{c['M']}{c['mese']}/{c['prof']}/{c['A']}"
    if c.get('src') is None:
        return base + '/senza_scelta'
    return base + '/' + fase(c, c['t_c'])


def scenario(c):
    """Scenario per il simulatore (banco lean, /home/user/w/lib/banco.py)."""
    M, mese, prof, A, L = c['M'], c['mese'], c['prof'], c['A'], c['L']
    mh, mc = mesi(M, mese)
    fav0 = prof in ('FF', 'FS')
    setup = [list(FERMA), ['latency', L]]
    if A == 'CONG':
        setup.append(['env', {'ti': ti(A)}])
    setup += [['select', MESI_SEL['m1h'], mh[0]], ['select', MESI_SEL['m2h'], mh[1]],
              ['select', MESI_SEL['m1c'], mc[0]], ['select', MESI_SEL['m2c'], mc[1]],
              ['switch', SW[M], True], ['env', {'te': te_cond(M, A, fav0)}]]
    if A == 'UMID':
        setup.append(['select', S_UMID, OPT[c['avvio']]])
    setup.append(['press', S0])
    tl = []

    def env(t, kv):
        tl.append([t, ['env', dict(kv)]])
    T = tempi(c)
    if A != 'NESSUNA':
        env(T['t_on'], sensori_on(M, A, fav0))
        off = {'CONG': {'te': None}, 'DELTA': {'te': None}, 'CO2': {'co2': 500.0}, 'PDR': {'ue': 30.0, 'te': None},
               'UMID': {'ui': 50.0}}[A]
        fav_fine = {'FF': True, 'SS': False, 'SF': True, 'FS': False}[prof]
        if 'te' in off:
            off['te'] = te_cond(M, A, fav_fine)
        env(T['t_off'], off)
    if T['t_x'] is not None and A in ('NESSUNA', 'CO2', 'UMID'):
        env(T['t_x'], {'te': te_cond(M, A, False)})
    if T['t_f'] is not None and A in ('NESSUNA', 'CO2', 'UMID'):
        env(T['t_f'], {'te': te_cond(M, A, True)})
    if c.get('src') is not None:
        tl.append([c['t_c'], [c['src'], c['c']]])
    tl.sort(key=lambda x: x[0])     # stabile: a parita' di istante i sensori prima della scelta
    meta = {k: c[k] for k in ('classe', 'M', 'mese', 'prof', 'A', 'avvio', 'L', 's0', 'src', 'c', 't_c', 'n')}
    meta['fam'] = 'VC-D'
    return dict(id=c['id'], setup=setup, settle=SETTLE, timeline=tl, checks=[], end=c['end'], meta=meta)


def valuta(c, grezzo):
    import modello_d
    return modello_d.valuta(c, grezzo)
