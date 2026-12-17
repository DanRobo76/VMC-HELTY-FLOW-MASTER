"""Classe G del controllo completo: interruttori delle funzioni (giro 6, 17-12-2026).

Regole del Foglio (Versione del 16-12-2026) che la classe prova:
- A27 «NOTA SULL'USO DEGLI INTERRUTTORI - TIMING 0 SECONDI: LA DISATTIVAZIONE DI UN INTERRUTTORE PORTA LA VMC A
  VELOCITA' 0 SE IN QUEL MOMENTO LA SUA FUNZIONE STA COMANDANDO LA VMC (ALLERTA IN CORSO O VELOCITA' IMPOSTATA DA
  QUELL'ALLERTA) ...; SE LA FUNZIONE NON STA COMANDANDO LA VMC, LA VELOCITA' NON CAMBIA»;
- A21 «SE [VMC ON/OFF, in Funzione dell'Umidita' Interna] VIENE IMPOSTATO SU OFF DURANTE UN'ALLERTA UMIDITA', LA VMC
  SI ARRESTA» (N.B.: non si puo' spegnere con un'altra allerta o una fascia: fuori da questa classe, una sola allerta);
- voce 17 del Pannello Informazioni «se in quel momento la sua funzione sta comandando la VMC (allerta in corso, anche
  appena iniziata, o Velocita' impostata da quell'allerta), la VMC si ferma subito ... se invece la sua funzione non sta
  comandando la VMC, spegnendo l'interruttore la VMC non cambia Velocita': la funzione semplicemente non interverra'
  piu' finche' l'interruttore resta spento»;
- A21/E6/F6/NOTA 1 (A28): le condizioni d'avvio di un'allerta comprendono l'interruttore su ON («[VMC ON/OFF ...]
  RIMANE SU ON», «SE VMC ON/OFF ... E' ON, DIVERSAMENTE NON HA EFFETTO»): riacceso con il sensore ancora oltre soglia,
  l'allerta riparte con il suo TIMING d'avvio.

Dominio (esaustivo e finito):
- allerta A in {Inquinanti CO₂, Inquinanti VOC, Lim. Δ PdR, Umidita'}: le funzioni con un interruttore che il simulatore
  sa far partire da sole (A27 elenca CO₂/VOC, Lim. Δ PdR, Free, Umidita', Calendario; Free e Calendario: vedi sotto);
  stessi sensori, istanti e durate della Classe A (oltre soglia a 10,0 s, rientro dopo 32/32/48/48 s), cosi' le fasi
  dell'allerta (attesa d'avvio, avvio, memoria, attesa della fine, fine) sono quelle gia' provate dalla Classe A;
- s0 in 0..6 (5 = Iperventilazione, 6 = Notturna), come la Classe A;
- Umidita': [Set Velocita' Umidita' di Avvio] in {0, 1, 3, Notturna} (motivo in CLASSI['A']); altre allerte: 2;
- VMC 0,5 s (veloce) e 3,7 s (lenta, sotto la ripetizione dei 4,05 s: il comando di arresto dell'interruttore puo'
  restare in viaggio dietro al comando d'avvio o di fine);
- scelta prima: nessuna, oppure un tasto della finestra Telecomando (card_u: Home Assistant lo vede subito, voce 17)
  con la velocita' c in 0..6 a T_SCELTA = 6,0 s dopo il comando d'avvio (fase «memoria»: la scelta e' memorizzata
  prima del rientro del sensore con tutti i TIMING di memorizzazione, 8/16/4 s);
- interruttore della funzione dell'allerta spento a ogni istante t_sw della griglia di 0,1 s (senza scelta: da 6 s
  prima dell'allerta a 12 s dopo il comando di fine, come la Classe A; con la scelta: da 0,1 s dopo la scelta) e
  riacceso D_RIACCESO = 4,0 s dopo (quindi anche il riaccendere passa a passi di 0,1 s per tutte le fasi: con il
  sensore ancora oltre soglia l'allerta riparte, A21/E6/F6).

Sottoclasse «SALVO INQUINANTI» (A27 «SALVO INQUINANTI [NOTA 1]: SE SI DISATTIVA ... del Lim. Δ P. di Rugiada ...
MENTRE SONO PRESENTI INQUINANTI, LA VMC NON SI ARRESTA: PASSA A VELOCITA' 1 E SI ARRESTA QUANDO GLI INQUINANTI
RIENTRANO»): le due allerte della Classe P (SI_IP: Inquinanti CO₂ 10-80 s e Lim. Δ PdR 24-44 s; SI_PI: Lim. Δ PdR 10-54 s
e Inquinanti CO₂ 34-90 s, dominio_p.EVENTI), s0 in 0..6, VMC 0,5/3,7 s, nessuna scelta; interruttore del Lim. Δ PdR
spento a ogni istante di 0,1 s da 1 s prima del sensore del PdR a 6 s dopo il comando di fine del PdR (attesa d'avvio,
avvio, durante, attesa della fine, fine) e riacceso a max(t_sw + 4 s, rientro del PdR + 1 s): dopo il rientro del
sensore del PdR, cosi' il PdR non riparte (la ripartenza con gli Inquinanti e' gia' nella Classe P).

Fuori dalla classe (motivo nel rapporto /home/user/w/g6-g-scratch/rapporto.md): interruttori Free Cooling/Heating e
Calendario (servono i mesi programmati, le condizioni favorevoli e le fasce: classi D ed E), «SALVO INQUINANTI» con la
Free e il Calendario, l'interruttore che non si puo' spegnere (A27 N.B., A21 N.B.: Congelamento/Δ Temp. o una fascia),
la VMC OFF-Line (classe F), la Velocita' 0 nello stesso decimo di un comando della Free con gli Inquinanti (resto del
punto 10: serve la Free).

id: G|<A>|s<s0>|a<avvio>|L<L>|<scelta>|<t_sw>, scelta '-' oppure 'c<c>' (es. G|CO2|s3|a2|L0.5|-|24.3,
G|UMID|s0|a3|L3.7|c4|50.1). Sottoclasse: G/<A>/<senza|scelta>/<fase di t_sw> (fasi di modello.fase).
"""
from __future__ import annotations

import bisect
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import modello as M  # noqa: E402
import dominio_p as DP  # noqa: E402  (istanti e comandi delle due allerte della Classe P, per «SALVO INQUINANTI»)

ALLERTE = ['CO2', 'VOC', 'PDR', 'UMID', 'SI_IP', 'SI_PI']
SI = {'SI_IP': 'IP', 'SI_PI': 'PI'}     # «SALVO INQUINANTI»: ordine delle allerte della Classe P
SI_PRIMA, SI_DOPO = 1.0, 6.0          # griglia: da 1 s prima del sensore del PdR a 6 s dopo il comando di fine del PdR
SI_LAT = [0.5, 3.7]
VEL = [0, 1, 2, 3, 4, 5, 6]
AVVIO_UMID = [0, 1, 3, 6]
AVVIO_ALTRE = 2
LAT = [0.5, 3.7]
SCELTE = [None] + VEL                # None = nessuna scelta prima; altrimenti tasto card_u con la velocita' c
T_ON_EV = 10.0
DURATA = {'CO2': 32.0, 'VOC': 32.0, 'PDR': 48.0, 'UMID': 48.0}
PRIMA = 6.0
DOPO = 12.0
CODA = 25.0
PASSO = 0.1
T_SCELTA = 6.0                       # scelta prima: 6 s dopo il comando d'avvio (memorizzata prima del rientro)
D_RIACCESO = 4.0                     # interruttore riacceso 4 s dopo lo spegnimento

SW = {'CO2': 'input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_co2_e_voc',
      'VOC': 'input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_co2_e_voc',
      'PDR': 'input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr',
      'UMID': 'input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita',
      'SI_IP': 'input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr',
      'SI_PI': 'input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr'}
OPT = {0: 'Velocità 0', 1: 'Velocità 1', 2: 'Velocità 2', 3: 'Velocità 3', 4: 'Velocità 4', 5: 'Iperventilazione',
       6: 'Notturna'}
FERMA = ['ferma', 'aggiorna_aria_scambiata_e_gestisci_countdown']
S_UMID = 'input_select.vmc_master_speed_umidita'
ON = {'PDR': {'ue': 99.0, 'te': 19.5}, 'CO2': {'co2': 1500.0}, 'VOC': {'voc': 500}, 'UMID': {'ui': 80.0}}
OFF = {'PDR': {'ue': 30.0, 'te': 10.0}, 'CO2': {'co2': 500.0}, 'VOC': {'voc': 50}, 'UMID': {'ui': 50.0}}


def tempi(A):
    """t_on, t_a (comando d'avvio), t_off, t_e (comando di fine), g0, g1 (griglia senza scelta), t_c (scelta prima).
    «SALVO INQUINANTI»: gli istanti del Lim. Δ PdR (dominio_p), piu' ev e K (sensori e comandi della Classe P)."""
    if A in SI:
        o = SI[A]
        e, K = DP.EVENTI[o], DP.comandi(o)
        return dict(t_on=e['pdr_on'], t_a=K['PA'], t_off=e['pdr_off'], t_e=K['PF'], g0=e['pdr_on'] - SI_PRIMA,
                    g1=K['PF'] + SI_DOPO, t_c=None, ev=dict(e), K=dict(K), ordine=o)
    t_on = T_ON_EV
    t_off = t_on + DURATA[A]
    t_a, t_e = t_on + M.T_ON[A], t_off + M.T_OFF[A]
    return dict(t_on=t_on, t_a=t_a, t_off=t_off, t_e=t_e, g0=t_on - PRIMA, g1=t_e + DOPO, t_c=t_a + T_SCELTA)


def griglia(A, c):
    """Istanti di spegnimento dell'interruttore (c None: tutta la griglia; altrimenti da 0,1 s dopo la scelta)."""
    T = tempi(A)
    da = T['g0'] if c is None else round(T['t_c'] + PASSO, 1)
    n = int(round((T['g1'] - da) / PASSO)) + 1
    return [round(da + k * PASSO, 1) for k in range(n)]


def _blocchi():
    out = []
    for A in ALLERTE:
        avvii = AVVIO_UMID if A == 'UMID' else [AVVIO_ALTRE]
        for s0 in VEL:
            for av in avvii:
                for L in (SI_LAT if A in SI else LAT):
                    for c in ([None] if A in SI else SCELTE):
                        out.append((A, s0, av, L, c, len(griglia(A, c))))
    return out


BLOCCHI = _blocchi()
INIZI = []
_acc = 0
for _b in BLOCCHI:
    INIZI.append(_acc)
    _acc += _b[5]
TOTALE = _acc

DESCRIZIONE = (
    "Interruttori (A27 «INTERRUTTORI», A21 N.B., voce 17): una allerta tra Inquinanti CO₂, Inquinanti VOC, Lim. Δ PdR, "
    "Umidita' (sensori e durate della Classe A: oltre soglia a 10,0 s, rientro dopo 32/32/48/48 s); s0 in 0..6; "
    "Umidita' con [Set Velocita' Umidita' di Avvio] in {0,1,3,Notturna}; VMC 0,5/3,7 s; nessuna scelta prima, oppure "
    "un tasto della finestra Telecomando con la velocita' 0..6 6 s dopo il comando d'avvio; l'interruttore della funzione "
    "dell'allerta spento a ogni istante della griglia di 0,1 s (da 6 s prima dell'allerta a 12 s dopo il comando di "
    "fine; con la scelta da 0,1 s dopo la scelta) e riacceso 4 s dopo. "
    f"{TOTALE} casi. Free Cool./Heat., Calendario, «SALVO INQUINANTI» e il resto del punto 10 (Free con gli Inquinanti) "
    "restano fuori (classi D/E, due allerte).")


def conta():
    return TOTALE


def caso(i):
    if not 0 <= i < TOTALE:
        raise IndexError(i)
    b = bisect.bisect_right(INIZI, i) - 1
    A, s0, av, L, c, n = BLOCCHI[b]
    j = i - INIZI[b]
    T = tempi(A)
    t_sw = griglia(A, c)[j]
    d = dict(classe='G', A=A, s0=s0, avvio=av, L=L, t_on=T['t_on'], t_off=T['t_off'], t_sw=t_sw,
             t_r=round(t_sw + D_RIACCESO, 1))
    if A in SI:
        d.update(ordine=T['ordine'], ev=T['ev'], K=T['K'], t_r=round(max(t_sw + D_RIACCESO, T['t_off'] + 1.0), 1))
    if c is None:
        d.update(src=None, c=None, t_c=None)
        sc = '-'
    else:
        d.update(src='card_u', c=c, t_c=T['t_c'])
        sc = f'c{c}'
    d['id'] = f'G|{A}|s{s0}|a{av}|L{L}|{sc}|{t_sw:.1f}'
    d['end'] = round((max(T['K'].values()) + DP.CODA) if A in SI else (T['g1'] + CODA), 1)
    d['n'] = i
    return d


def indice(id_caso):
    p = id_caso.split('|')
    if p[0] != 'G' or len(p) != 7:
        raise KeyError(id_caso)
    try:
        A, s0, av, L = p[1], int(p[2][1:]), int(p[3][1:]), float(p[4][1:])
        c = None if p[5] == '-' else int(p[5][1:])
        t = round(float(p[6]), 1)
    except ValueError:
        raise KeyError(id_caso)
    for b, (A_, s0_, av_, L_, c_, _n) in enumerate(BLOCCHI):
        if (A_, s0_, av_, L_, c_) == (A, s0, av, L, c):
            break
    else:
        raise KeyError(id_caso)
    g = griglia(A, c)
    k = int(round((t - g[0]) / PASSO))
    if not 0 <= k < len(g) or abs(g[k] - t) > 1e-6:
        raise KeyError(id_caso)
    return INIZI[b] + k


def caso_da_id(id_caso):
    d = caso(indice(id_caso))
    if d['id'] != id_caso:
        raise KeyError(id_caso)
    return d


def elenca(da=0, a=None):
    a = TOTALE if a is None else min(a, TOTALE)
    for i in range(max(0, da), a):
        yield caso(i)


def fase(d, t):
    """Fase dell'allerta dell'interruttore all'istante t (modello.fase; «SALVO INQUINANTI»: fasi del Lim. Δ PdR)."""
    if d['A'] not in SI:
        return M.fase(d, t)
    T = tempi(d['A'])
    for lim, nome in ((T['t_on'], 'prima'), (T['t_a'], 'attesa_avvio'), (T['t_off'], 'durante'), (T['t_e'], 'attesa_fine')):
        if t < lim - 1e-9:
            return nome
    return 'dopo'


def sottoclasse(d):
    return f"G/{d['A']}/{'senza' if d.get('src') is None else 'scelta'}/{fase(d, d['t_sw'])}"


def scenario(d):
    """Scenario per il simulatore (banco lean, /home/user/w/lib/banco.py; azione del runner 'switch')."""
    A, s0, av, L = d['A'], d['s0'], d['avvio'], d['L']
    setup = [list(FERMA), ['latency', L]]
    if A == 'UMID':
        setup.append(['select', S_UMID, OPT[av]])
    setup.append(['press', s0])
    tl = []

    def env(t, kv):
        kv = dict(kv)
        if 'voc' in kv:
            tl.append([t, ['voc', kv.pop('voc')]])
        if kv:
            tl.append([t, ['env', kv]])
    if A in SI:
        e = d['ev']
        for nome in ('co2', 'pdr'):
            for t, kv in ((e[nome + '_on'], DP.ON[nome]), (e[nome + '_off'], DP.OFF[nome])):
                tl.append([t, ['env', dict(kv)]])
    else:
        env(d['t_on'], ON[A])
        env(d['t_off'], OFF[A])
    if d.get('src') is not None:
        tl.append([d['t_c'], [d['src'], d['c']]])
    tl.append([d['t_sw'], ['switch', SW[A], False]])
    tl.append([d['t_r'], ['switch', SW[A], True]])
    tl.sort(key=lambda x: x[0])     # stabile: a parita' di istante il sensore, poi la scelta, poi l'interruttore
    meta = {k: d[k] for k in ('classe', 'A', 's0', 'avvio', 'L', 'src', 'c', 't_c', 't_on', 't_off', 't_sw', 't_r', 'n')}
    meta['fam'] = 'VC-G'
    return dict(id=d['id'], setup=setup, settle=10, timeline=tl, checks=[], end=d['end'], meta=meta)


def valuta(d, grezzo):
    import modello_g
    return modello_g.valuta(d, grezzo)
