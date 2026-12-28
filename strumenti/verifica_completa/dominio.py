"""Dominio del controllo completo (interfaccia con l'infrastruttura «griglia»).

    CLASSI                      nome -> descrizione del dominio esaustivo
    conta(classe) -> int        conto esatto (senza generare i casi)
    elenca(classe, da=0, a=None)  iteratore deterministico dei casi con indice in [da, a)
    scenario(caso) -> dict      scenario per il simulatore (formato di /home/user/w/fam/RZD.jsonl, banco lean)
    valuta(caso, grezzo) -> dict(esito='giusto'|'sbagliato'|'da_decidere', motivi=[...], istanti_diversi=n)
    sottoclasse(caso) -> str    per i conti per sottoclasse (es. 'A/DELTA/durante')

Classe A (una allerta e una scelta) - vedi CLASSI['A'] e il rapporto (mod-scratch/rapporto.md). Il modello delle
regole e' in modello.py (scritto solo dal Foglio Logiche, dalle 14 decisioni e dai testi per l'utente; dal giro 2 anche
le proposte raccomandate del 16-12-2026 sui punti da decidere, da confermare: decisioni.md).
Classe B (due allerte, nessuna scelta): dominio in dominio_b.py, modello in modello_b.py (giro 3); qui solo gli
agganci. Giro 6: Classe C (una allerta, due scelte: dominio_c.py, modello_c.py), Classe D (Free Cool./Heat.:
dominio_d.py, modello_d.py), Classe E (Calendario: dominio_e.py, modello_e.py, con l'orologio della classe, orologio()),
Classe F (Black-Out: dominio_f.py, modello_f.py), Classe G (interruttori: dominio_g.py, modello_g.py); Classe P (punto
10): dominio_p.py, modello_p.py; giro 20: Classe Q (due allerte e una scelta durante la seconda: dominio_q.py,
modello_q.py). Qui solo gli agganci.
Estensioni (10.3.15 tre scelte, 24-12-2026): classi CV e CS (tratti nuovi della Classe C in dominio_c.py: velocita'
delle scelte in 0..7, s0 in {1, 2, 4, 5, 6}) e QA (tratto nuovo della Classe Q in dominio_q.py: tutta l'attesa
dell'avvio di A1). Le classi CV, CS e QA elencano solo i casi nuovi (indici contati dall'inizio del tratto); le classi C
e Q intere li hanno in fondo, dopo i casi di prima (indici e id che non cambiano); caso['n'] e indice(id) sono l'indice
nella Classe C o Q, indice(id, classe) quello nella classe CV, CS o QA.
"""
from __future__ import annotations

import bisect
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import modello as M  # noqa: E402
import dominio_p as P  # noqa: E402  (Classe P, punto 10: dominio_p.py, modello_p.py)
import dominio_d as D  # noqa: E402  (Classe D, Free Cool./Heat.: dominio_d.py, modello_d.py)
import dominio_e as E  # noqa: E402  (Classe E, Calendario: dominio_e.py, modello_e.py)
import dominio_f as FB  # noqa: E402  (Classe F, Black-Out: dominio_f.py, modello_f.py)
import dominio_g as G  # noqa: E402  (Classe G, interruttori: dominio_g.py, modello_g.py)
import dominio_q as Q  # noqa: E402  (Classe Q, due allerte e una scelta durante la seconda: dominio_q.py, modello_q.py)

# --------------------------------------------------------------------------------------------- Classe A
ALLERTE = ['NESSUNA', 'CONG', 'DELTA', 'CO2', 'VOC', 'PDR', 'UMID']
VEL = [0, 1, 2, 3, 4, 5, 6]          # 5 = Iperventilazione, 6 = Notturna (codici della VMC: runner.SPEED_LABEL)
AVVIO_UMID = [0, 1, 3, 6]            # [Set Velocita' Umidita' di Avvio] (motivo in CLASSI['A'])
AVVIO_ALTRE = 2                      # valore di base del simulatore (scen.base_setup), ininfluente fuori dall'Umidita'
LAT = [0.5, 3.7]                     # tempo di risposta della VMC finta: veloce e lenta (motivo in CLASSI['A'])
FONTI = ['card_u', 'press']          # finestra Telecomando (tasto di HA) / App Air Guard o telecomando della VMC
T_ON_EV = 10.0                       # istante in cui il sensore va oltre soglia (secondi dall'inizio della timeline)
DURATA = {'CONG': 16.0, 'DELTA': 24.0, 'CO2': 32.0, 'VOC': 32.0, 'PDR': 48.0, 'UMID': 48.0, 'NESSUNA': 0.0}
PRIMA = 6.0                          # la griglia delle scelte parte 6 s prima dell'allerta
DOPO = 12.0                          # e finisce 12 s dopo il comando di fine (t_off + TIMING)
CODA = 25.0                          # secondi osservati dopo l'ultimo istante della griglia
PASSO = 0.1

OPT = {0: 'Velocità 0', 1: 'Velocità 1', 2: 'Velocità 2', 3: 'Velocità 3', 4: 'Velocità 4', 5: 'Iperventilazione',
       6: 'Notturna'}
FERMA = ['ferma', 'aggiorna_aria_scambiata_e_gestisci_countdown']
S_UMID = 'input_select.vmc_master_speed_umidita'
# sensori (simulatore: scen.env e azione 'voc'); Congelamento con la temperatura interna a 3 °C: Δ = 3-(-19) = 22 <= 23,
# cosi' il Δ Temp. non parte (una sola allerta). Lim. Δ PdR: punto di rugiada esterno ~19 °C contro ~9 °C interno.
ON = {'CONG': {'te': -19.0}, 'DELTA': {'te': -5.0}, 'PDR': {'ue': 99.0, 'te': 19.5}, 'CO2': {'co2': 1500.0},
      'VOC': {'voc': 500}, 'UMID': {'ui': 80.0}}
OFF = {'CONG': {'te': 10.0}, 'DELTA': {'te': 10.0}, 'PDR': {'ue': 30.0, 'te': 10.0}, 'CO2': {'co2': 500.0},
       'VOC': {'voc': 50}, 'UMID': {'ui': 50.0}}
PREP = {'CONG': [['env', {'ti': 3.0}]]}


def _tempi(A):
    t_on = T_ON_EV
    t_off = t_on + DURATA[A]
    t_e = t_off + M.T_OFF[A]
    if A == 'NESSUNA':
        return t_on, t_off, t_on - PRIMA, t_on + 4.0
    return t_on, t_off, t_on - PRIMA, t_e + DOPO


def _n_griglia(A):
    _, _, g0, g1 = _tempi(A)
    return int(round((g1 - g0) / PASSO)) + 1


def _blocchi_A():
    """Blocchi (A, s0, avvio, L) in ordine fisso, ognuno con 1 caso senza scelta + 2 fonti x 7 velocita' x griglia."""
    out = []
    for A in ALLERTE:
        avvii = AVVIO_UMID if A == 'UMID' else [AVVIO_ALTRE]
        for s0 in VEL:
            for av in avvii:
                for L in LAT:
                    out.append((A, s0, av, L, 1 + len(FONTI) * len(VEL) * _n_griglia(A)))
    return out


_BLOCCHI = {'A': _blocchi_A()}
_INIZI = {}
for _k, _b in _BLOCCHI.items():
    acc, ini = 0, []
    for x in _b:
        ini.append(acc)
        acc += x[4]
    _INIZI[_k] = (ini, acc)

CLASSI = {
    'A': (
        "Una allerta e una scelta. allerta in {nessuna, Congelamento, Δ Temp., Inquinanti CO₂, Inquinanti VOC, "
        "Lim. Δ PdR, Umidità} (interruttori di CO₂/VOC, PdR e Umidità su ON come nel simulatore, Calendario e Free "
        "spenti; Congelamento con temperatura interna 3 °C perché il Δ Temp. non parta); sensore oltre soglia a 10,0 s, "
        "rientro dopo 16/24/32/32/48/48 s (tempo per avvio + memorizzazione + ritorno con la VMC lenta); velocità di "
        "partenza s0 in {0,1,2,3,4,Iperventilazione,Notturna}; Umidità: [Set Velocità Umidità di Avvio] in {0,1,3,"
        "Notturna} (0: la VMC resta ferma, A21; 1: la velocità delle altre allerte; 3: velocità numerica; Notturna: "
        "velocità speciale, esempio della voce 17; con s0 e la scelta in 0..6 si coprono le righe G7-G13 e i casi "
        "s0 = avvio e scelta = avvio); tempo di risposta della VMC 0,5 s (veloce) e 3,7 s (lenta: sotto i 4,05 s della "
        "ripetizione, la finestra «in viaggio» più larga senza ripetizioni; le VMC lente hanno dato i difetti degli "
        "ultimi audit); scelta: nessuna, oppure velocità in 0..6 dalla finestra Telecomando (card_u) o dall'App/"
        "telecomando della VMC (press) a ogni istante della griglia di 0,1 s da 6 s prima dell'allerta a 12 s dopo il "
        "comando di fine (rientro + TIMING)."),
    'B': ("Due allerte (dominio_b.py, modello_b.py): coppie ordinate (A1, A2) di allerte con sensori "
          "indipendenti nel simulatore (gruppo della temperatura esterna {Congelamento, Δ Temp., Lim. Δ PdR}, CO₂, "
          "VOC, Umidità): 24 coppie; A1 come nella Classe A (oltre soglia a 10,0 s, stessa durata); A2 oltre soglia a "
          "ogni istante della griglia di 0,1 s di A1 (da 6 s prima di A1 a 12 s dopo il suo comando di fine), con la "
          "sua durata della Classe A; s0 in 0..6; VMC 0,5/3,7 s; Umidità con le 4 velocità di avvio; nessuna scelta. "
          "Copre i punti 1 (Inquinanti con Δ Temp./Congelamento), 12 (Inquinanti che rientrano durante il Lim. Δ PdR) "
          "e 14 (allerta finita durante Congelamento/Δ Temp.); la Velocità 0 del punto 1 va nella Classe C."),
    'C': None,      # Classe C: dominio_c.DESCRIZIONE (sotto)
    'D': D.DESCRIZIONE,
    'E': E.DESCRIZIONE,
    'F': FB.DESCRIZIONE,
    'G': G.DESCRIZIONE,
    'P': P.DESCRIZIONE,
    'Q': Q.DESCRIZIONE,
}


def _C():
    import dominio_c
    return dominio_c


CLASSI['C'] = _C().DESCRIZIONE
CLASSI['CV'] = _C().DESCRIZIONE_CV      # estensioni (24-12-2026): tratti nuovi della Classe C (dominio_c.TRATTI)
CLASSI['CS'] = _C().DESCRIZIONE_CS
CLASSI['QA'] = Q.DESCRIZIONE_QA         # estensione (24-12-2026): tratto nuovo della Classe Q (dominio_q.TRATTI)
ESTENSIONI = {'CV': 'C', 'CS': 'C', 'QA': 'Q'}


def _T():
    import dominio_t
    return dominio_t


CLASSI['T'] = _T().DESCRIZIONE          # tre scelte di fila (24-12-2026): dominio_t.py, modello_c.py con N scelte


def _T4():
    import dominio_t4
    return dominio_t4


CLASSI.update(_T4().CLASSI)             # quattro scelte di fila a campioni (26-12-2026): dominio_t4.py, casi di classe 'T'      # classe nuova -> classe madre (i casi hanno classe = la madre)


def _C01():
    import dominio_c01
    return dominio_c01


CLASSI.update(_C01().CLASSI)            # due scelte con la prima a ogni 0,1 s (28-12-2026): dominio_c01.py, casi di classe 'C'

GRUPPI_B = [['CONG', 'DELTA', 'PDR'], ['CO2'], ['VOC'], ['UMID']]   # sensori indipendenti nel simulatore


def _coppie_B():
    out = []
    for g1 in GRUPPI_B:
        for g2 in GRUPPI_B:
            if g1 is g2:
                continue
            out += [(a1, a2) for a1 in g1 for a2 in g2]
    return out


def _conta_B():
    tot = 0
    for a1, a2 in _coppie_B():
        av = len(AVVIO_UMID) if 'UMID' in (a1, a2) else 1
        tot += len(VEL) * len(LAT) * av * _n_griglia(a1)
    return tot


# conti delle classi proposte (formule dichiarate nel rapporto; None = non ancora fissata)
_CONTI_PROPOSTI = {'B': _conta_B, 'C': lambda: _C().conta(), 'D': D.conta, 'E': E.conta, 'F': FB.conta, 'G': G.conta,
                   'Q': Q.conta, 'CV': lambda: _C().conta('CV'), 'CS': lambda: _C().conta('CS'),
                   'QA': lambda: Q.conta('QA'), 'T': lambda: _T().conta()}


def conta(classe):
    """Conto esatto dei casi della classe."""
    if classe in _INIZI:
        return _INIZI[classe][1]
    if classe == 'B':
        return _B().conta()
    if classe == 'P':
        return P.conta()
    if classe == 'C':
        return _C().conta()
    if classe == 'D':
        return D.conta()
    if classe == 'E':
        return E.conta()
    if classe == 'F':
        return FB.conta()
    if classe == 'G':
        return G.conta()
    if classe == 'Q':
        return Q.conta()
    if classe in ('CV', 'CS'):
        return _C().conta(classe)
    if classe == 'QA':
        return Q.conta('QA')
    if classe == 'T':
        return _T().conta()
    if classe in _T4().CLASSI:
        return _T4().conta(classe)
    if classe in _C01().CLASSI:
        return _C01().conta(classe)
    if classe in _CONTI_PROPOSTI:
        if _CONTI_PROPOSTI[classe] is not None:
            return _CONTI_PROPOSTI[classe]()
        raise NotImplementedError(f'classe {classe} proposta, non ancora fissata')
    raise KeyError(classe)


def _caso_A(i):
    ini, tot = _INIZI['A']
    if not 0 <= i < tot:
        raise IndexError(i)
    b = bisect.bisect_right(ini, i) - 1
    A, s0, av, L, n = _BLOCCHI['A'][b]
    j = i - ini[b]
    t_on, t_off, g0, g1 = _tempi(A)
    caso = dict(classe='A', A=A, s0=s0, avvio=av, L=L, t_on=t_on, t_off=t_off)
    if j == 0:
        caso.update(src=None, c=None, t_c=None)
        caso['id'] = f'A|{A}|s{s0}|a{av}|L{L}|-'
    else:
        j -= 1
        ng = _n_griglia(A)
        fi, r = divmod(j, len(VEL) * ng)
        ci, k = divmod(r, ng)
        src, c = FONTI[fi], VEL[ci]
        t_c = round(g0 + k * PASSO, 1)
        caso.update(src=src, c=c, t_c=t_c)
        caso['id'] = f'A|{A}|s{s0}|a{av}|L{L}|{src}|{c}|{t_c:.1f}'
    caso['end'] = round(g1 + CODA, 1)
    caso['n'] = i
    return caso


def _B():
    import dominio_b
    return dominio_b


def _tratto(classe):
    """Intervallo [da, a) della classe nuova CV, CS o QA negli indici della sua classe madre."""
    return (_C().TRATTI if ESTENSIONI[classe] == 'C' else Q.TRATTI)[classe]


def indice(id_caso, classe=None):
    """Indice (caso['n']) di un caso della Classe A (o B, C, ...) dal suo id, senza elencare i precedenti. Con classe
    CV, CS o QA: l'indice nella classe nuova (KeyError se il caso non e' suo)."""
    if classe in ESTENSIONI:
        if id_caso.split('|', 1)[0] != ESTENSIONI[classe]:
            raise KeyError(id_caso)
        n = indice(id_caso)
        da, a = _tratto(classe)
        if not da <= n < a:
            raise KeyError(id_caso)
        return n - da
    if id_caso.startswith('B|'):
        return _B().indice(id_caso)
    if id_caso.startswith('T|'):
        return _T().indice(id_caso)
    if id_caso.startswith('C|'):
        return _C().indice(id_caso)
    if id_caso.startswith('C01|'):
        return _C01().indice(id_caso)
    p = id_caso.split('|')
    if p[0] == 'P':
        return P.indice(id_caso)
    if p[0] == 'D':
        return D.indice(id_caso)
    if p[0] == 'E':
        return E.indice(id_caso)
    if p[0] == 'F':
        return FB.indice(id_caso)
    if p[0] == 'G':
        return G.indice(id_caso)
    if p[0] == 'Q':
        return Q.indice(id_caso)
    if p[0] != 'A' or len(p) not in (6, 8):
        raise KeyError(id_caso)
    A, s0, av, L = p[1], int(p[2][1:]), int(p[3][1:]), float(p[4][1:])
    ini, _ = _INIZI['A']
    for b, (A_, s0_, av_, L_, _n) in enumerate(_BLOCCHI['A']):
        if (A_, s0_, av_, L_) == (A, s0, av, L):
            break
    else:
        raise KeyError(id_caso)
    if p[5] == '-':
        return ini[b]
    ng = _n_griglia(A)
    _, _, g0, _ = _tempi(A)
    k = int(round((float(p[7]) - g0) / PASSO))
    if not 0 <= k < ng:
        raise KeyError(id_caso)
    return ini[b] + 1 + FONTI.index(p[5]) * len(VEL) * ng + VEL.index(int(p[6])) * ng + k


def caso_da_id(id_caso, classe=None):
    """Il caso della Classe A (o B, P, ...) con questo id. Con classe CV, CS o QA: KeyError se il caso non e' suo."""
    if classe in ESTENSIONI:
        indice(id_caso, classe)
    if id_caso.startswith('B|'):
        return _B().caso_da_id(id_caso)
    if id_caso.startswith('T|'):
        return _T().caso_da_id(id_caso)
    if id_caso.startswith('T4|'):
        return _T4().caso_da_id(id_caso)
    if id_caso.startswith('C01|'):
        return _C01().caso_da_id(id_caso)
    if id_caso.startswith('P|'):
        return P.caso_da_id(id_caso)
    if id_caso.startswith('C|'):
        return _C().caso_da_id(id_caso)
    if id_caso.startswith('D|'):
        return D.caso_da_id(id_caso)
    if id_caso.startswith('E|'):
        return E.caso_da_id(id_caso)
    if id_caso.startswith('F|'):
        return FB.caso_da_id(id_caso)
    if id_caso.startswith('G|'):
        return G.caso_da_id(id_caso)
    if id_caso.startswith('Q|'):
        return Q.caso_da_id(id_caso)
    c = _caso_A(indice(id_caso))
    if c['id'] != id_caso:
        raise KeyError(id_caso)
    return c


def elenca(classe, da=0, a=None):
    """Casi della classe con indice in [da, a), in ordine deterministico."""
    if classe == 'B':
        yield from _B().elenca(da, a)
        return
    if classe == 'P':
        yield from P.elenca(da, a)
        return
    if classe == 'C':
        yield from _C().elenca(da, a)
        return
    if classe == 'D':
        yield from D.elenca(da, a)
        return
    if classe == 'E':
        yield from E.elenca(da, a)
        return
    if classe == 'F':
        yield from FB.elenca(da, a)
        return
    if classe == 'G':
        yield from G.elenca(da, a)
        return
    if classe == 'Q':
        yield from Q.elenca(da, a)
        return
    if classe in ('CV', 'CS'):
        yield from _C().elenca(da, a, tratto=classe)
        return
    if classe == 'QA':
        yield from Q.elenca(da, a, tratto='QA')
        return
    if classe == 'T':
        yield from _T().elenca('T', da, a)
        return
    if classe in _T4().CLASSI:
        yield from _T4().elenca(classe, da, a)
        return
    if classe in _C01().CLASSI:
        yield from _C01().elenca(classe, da, a)
        return
    if classe != 'A':
        raise NotImplementedError(f'classe {classe} non ancora elencabile')
    tot = conta(classe)
    a = tot if a is None else min(a, tot)
    for i in range(max(0, da), a):
        yield _caso_A(i)


def sottoclasse(caso):
    if caso['classe'] == 'A':
        if caso.get('src') is None:
            return f"A/{caso['A']}/senza_scelta"
        return f"A/{caso['A']}/{M.fase(caso, caso['t_c'])}"
    if caso['classe'] == 'B':
        return _B().sottoclasse(caso)
    if caso['classe'] == 'P':
        return P.sottoclasse(caso)
    if caso['classe'] == 'C':
        return _C().sottoclasse(caso)
    if caso['classe'] == 'D':
        return D.sottoclasse(caso)
    if caso['classe'] == 'E':
        return E.sottoclasse(caso)
    if caso['classe'] == 'F':
        return FB.sottoclasse(caso)
    if caso['classe'] == 'G':
        return G.sottoclasse(caso)
    if caso['classe'] == 'Q':
        return Q.sottoclasse(caso)
    if caso['classe'] == 'T':
        return _T().sottoclasse(caso)
    return caso['classe']


def orologio(classe):
    """Epoch dell'avvio dell'orologio virtuale per la classe (None: quello del simulatore). Classe E: la sera."""
    if classe == 'E':
        return E.inizio_orologio()
    return None


def scenario(caso):
    """Scenario per il simulatore (banco lean: /home/user/w/lib/banco.py; azioni del runner, do_action)."""
    if caso['classe'] == 'B':
        return _B().scenario(caso)
    if caso['classe'] == 'P':
        return P.scenario(caso)
    if caso['classe'] == 'C':
        return _C().scenario(caso)
    if caso['classe'] == 'D':
        return D.scenario(caso)
    if caso['classe'] == 'E':
        return E.scenario(caso)
    if caso['classe'] == 'F':
        return FB.scenario(caso)
    if caso['classe'] == 'G':
        return G.scenario(caso)
    if caso['classe'] == 'Q':
        return Q.scenario(caso)
    if caso['classe'] == 'T':
        return _T().scenario(caso)
    if caso['classe'] != 'A':
        raise NotImplementedError(caso['classe'])
    A, s0, av, L = caso['A'], caso['s0'], caso['avvio'], caso['L']
    setup = [list(FERMA), ['latency', L]]
    setup += [list(x) for x in PREP.get(A, [])]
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
    if A != 'NESSUNA':
        env(caso['t_on'], ON[A])
        env(caso['t_off'], OFF[A])
    if caso.get('src') is not None:
        tl.append([caso['t_c'], [caso['src'], caso['c']]])
    tl.sort(key=lambda x: x[0])     # ordinamento stabile: a parita' di istante l'allerta prima della scelta
    meta = {k: caso[k] for k in ('classe', 'A', 's0', 'avvio', 'L', 'src', 'c', 't_c', 't_on', 't_off', 'n')}
    meta['fam'] = 'VC-A'
    return dict(id=caso['id'], setup=setup, settle=10, timeline=tl, checks=[], end=caso['end'], meta=meta)


def valuta(caso, grezzo):
    """Confronto del grezzo con il modello del Foglio: velocita' finale, velocita' a ogni istante della griglia di
    0,1 s (transizioni del modello con le loro finestre), segnalazioni (scelta mai letta che il Foglio non ammette
    di perdere). esito: giusto / sbagliato / da_decidere (vale solo un'alternativa con un punto da decidere ancora
    aperto, decisioni.md: oggi Q2 e Q11 per le altre velocita', senza casi nel controllo completo del 16-12-2026).
    Le alternative si provano prima con le finestre strette e poi, se nessuna va, con il giro di conferma dei punti
    2 e 3 (modello.rilassa, lettura ammessa). Classe B: modello_b.valuta; Classe P: modello_p."""
    if caso.get('classe') == 'B':
        return _B().valuta(caso, grezzo)
    if caso.get('classe') == 'P':
        return P.valuta(caso, grezzo)
    if caso.get('classe') == 'C':
        return _C().valuta(caso, grezzo)
    if caso.get('classe') == 'D':
        return D.valuta(caso, grezzo)
    if caso.get('classe') == 'E':
        return E.valuta(caso, grezzo)
    if caso.get('classe') == 'F':
        return FB.valuta(caso, grezzo)
    if caso.get('classe') == 'G':
        return G.valuta(caso, grezzo)
    if caso.get('classe') == 'Q':
        return Q.valuta(caso, grezzo)
    if caso.get('classe') == 'T':
        return _T().valuta(caso, grezzo)
    if grezzo.get('error'):
        return dict(esito='sbagliato', motivi=['ERR: errore dello scenario: ' + str(grezzo['error'])[-300:]],
                    istanti_diversi=-1)
    F = M.Fatti(grezzo, caso['s0'])
    motivi = []
    if F.v0 != caso['s0']:
        motivi.append(f'PREP: VMC a {F.v0} all\'inizio invece di {caso["s0"]}')
    alts = M.prevedi(caso, F)
    prove = []

    def prova(alt):
        diff = M.confronta(alt, F, caso['end'])
        fin_ok = F.finale == alt.finale
        punti = len(diff) + (0 if fin_ok else 1000) + (500 if alt.flag else 0)
        prove.append((punti, len(alt.amb), alt, diff, fin_ok))
        return punti == 0
    ok = [a for a in alts if prova(a)]
    if not any(not a.amb for a in ok):
        for a in alts:
            r = M.rilassa(a)
            if r is not None and prova(r):
                ok.append(r)
    if ok and not motivi:
        ok.sort(key=lambda a: len(a.amb))
        alt = ok[0]
        if not alt.amb:
            return dict(esito='giusto', motivi=[], istanti_diversi=0)
        return dict(esito='da_decidere', motivi=[f'{q}: alternativa {alt.nome}' for q in alt.amb] +
                    [f'transizioni: ' + '; '.join(f'{x.lo:.2f}-{x.hi:.2f}->{x.v}' for x in sorted(alt.tr, key=lambda x: x.lo))],
                    istanti_diversi=0)
    prove.sort(key=lambda x: (x[0], x[1]))
    punti, _, alt, diff, fin_ok = prove[0]
    if not fin_ok:
        motivi.append(f'FIN: velocita\' finale {F.finale}, attesa {alt.finale} ({alt.nome})')
    if diff:
        motivi.append(f'IST: {len(diff)} istanti diversi da {alt.nome}, primo a {diff[0][0]:.1f} s (VMC a {diff[0][1]}, '
                      f'ammesse {sorted(M.permessi(alt, F.v0, diff[0][0], getattr(alt, "_arr", None)))})')
    motivi += alt.flag
    motivi.append('modello: ' + '; '.join(f'{x.lo:.2f}-{x.hi:.2f}->{x.v}' for x in sorted(alt.tr, key=lambda x: x.lo)))
    return dict(esito='sbagliato', motivi=motivi, istanti_diversi=len(diff))
