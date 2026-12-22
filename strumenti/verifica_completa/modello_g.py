"""Modello del Foglio Logiche per la Classe G (interruttori delle funzioni, giro 6, 17-12-2026).

Scritto SOLO dal Foglio Logiche del 16-12-2026 (A21 e il suo N.B., A27 «NOTA SULL'USO DEGLI INTERRUTTORI», A27 N.B.,
A28 NOTA 1, E6, F6), dalla voce 17 del Pannello Informazioni («COSA SUCCEDE SE SI SPEGNE UN INTERRUTTORE»), dalle
decisioni (REGOLE.md, decisioni.md: conferma C1, punti 2 e 3) e dal modello della Classe A (modello.py) per l'allerta
senza interruttore; nessuna riga del codice dell'automazione.

Dominio: dominio_g.py (una allerta tra CO₂, VOC, Lim. Δ PdR, Umidita'; scelta prima facoltativa; interruttore della
funzione spento a t_sw e riacceso a t_r = t_sw + 4 s).

Regole (cella accanto):
- G_COMANDA (A27 «LA DISATTIVAZIONE DI UN INTERRUTTORE PORTA LA VMC A VELOCITA' 0 SE IN QUEL MOMENTO LA SUA FUNZIONE
  STA COMANDANDO LA VMC (ALLERTA IN CORSO O VELOCITA' IMPOSTATA DA QUELL'ALLERTA) - TIMING 0 SECONDI», A21 «SE [VMC
  ON/OFF, in Funzione dell'Umidita' Interna] VIENE IMPOSTATO SU OFF DURANTE UN'ALLERTA UMIDITA', LA VMC SI ARRESTA»,
  voce 17 «allerta in corso, anche appena iniziata ... la VMC si ferma subito (Velocita' 0, in 0 Secondi)»):
  interruttore spento dal comando d'avvio (A27 N.B. «UN'ALLERTA CONTA ... DAL SUO AVVIO (ALLO SCADERE DEL SUO
  TIMING)») fino al comando di fine (attesa della fine compresa: l'allerta e' ancora in corso): comando Velocita' 0 a
  t_sw; i comandi dell'allerta partiti prima arrivano comunque (in viaggio), quelli dopo non partono piu'; le memorie
  dell'allerta si azzerano (nessun ripristino a fine allerta): velocita' finale 0.
- G_NON_COMANDA (A27 «SE LA FUNZIONE NON STA COMANDANDO LA VMC, LA VELOCITA' NON CAMBIA», voce 17 «la funzione
  semplicemente non interverra' piu' finche' l'interruttore resta spento»): spento prima del comando d'avvio (sensore
  non ancora oltre soglia o attesa d'avvio) o dopo il comando di fine: nessun comando; un'attesa d'avvio in corso si
  annulla.
- G_RIACCESO (A21 «[VMC ON/OFF, in Funzione dell'Umidita' Interna] RIMANE SU ON» fra le condizioni d'avvio, NOTA 1
  «SE VMC ON/OFF ... E' ON, DIVERSAMENTE NON HA EFFETTO», F6 e NOTA 2 dello stesso tipo, voce 17 «finche'
  l'interruttore resta spento»): riacceso con il sensore ancora oltre soglia, l'allerta riparte dalla velocita' in uso
  con il suo TIMING d'avvio contato dal riaccendere (8/16/28 s); se il sensore rientra prima della fine dell'attesa,
  l'allerta non parte. Dopo G_COMANDA la velocita' in uso e' 0 (Inquinanti: Velocita' 1, E7; Umidita': velocita' di
  avvio, G7; Lim. Δ PdR: resta 0) e a fine allerta torna 0 (A28, A21, F6).
- G_CICLO (A27 N.B. «UN COMANDO DOVUTO A UN NUOVO EVENTO ... ASPETTA LA FINE DEL GIRO DI CONFERMA DEL COMANDO GIA'
  PARTITO», proposta dei punti 2 e 3, modello.rilassa): il comando di arresto dell'interruttore e' un nuovo evento.
- G_DECIMO (conferma C1, decisioni 2 e 7): l'interruttore spento 0,1 s prima del comando d'avvio o di fine puo' essere
  nel suo stesso decimo: valgono le due letture (prima e dopo il comando); spento nello stesso istante del comando vale
  come spento subito dopo (decisioni 2 e 7: lo stesso istante conta dopo il comando); l'altra lettura e' QG1.
  Lo stesso per il riaccendere nello stesso decimo del rientro del sensore o della fine dell'attesa d'avvio rifatta
  (le due letture: allerta ripartita o no).

- G_SALVO_INQ (A27 «SALVO INQUINANTI [NOTA 1]: SE SI DISATTIVA ... del Lim. Δ P. di Rugiada ... MENTRE SONO PRESENTI
  INQUINANTI, LA VMC NON SI ARRESTA: PASSA A VELOCITA' 1 E SI ARRESTA QUANDO GLI INQUINANTI RIENTRANO», voce 17 «se
  pero' sono presenti Inquinanti e l'interruttore degli Inquinanti e' acceso, la VMC non si ferma: passa a Velocita' 1
  e si ferma quando gli Inquinanti rientrano»): interruttore del Lim. Δ PdR spento mentre il PdR comanda la VMC (dal suo
  comando d'avvio al comando di fine, G_COMANDA) con gli Inquinanti partiti (F6 «SE ALL'AVVIO GLI INQUINANTI SONO OLTRE
  SOGLIA MA NON ANCORA PARTITI (8 SECONDI) ...»: contano gli Inquinanti partiti, come la scelta QB7 = B): comando
  Velocita' 1 a t_sw, Velocita' 0 al comando di fine degli Inquinanti; velocita' finale 0. Con gli Inquinanti non ancora
  partiti (SI_PI prima di 42 s): G_COMANDA (Velocita' 0, memorie azzerate), poi gli Inquinanti partono dalla VMC ferma
  (E7: Velocita' 1, A28: fine a 0). Spento prima del comando d'avvio del PdR: il PdR non parte (riacceso dopo il suo
  rientro): restano gli Inquinanti da soli (E7-E13, A28). Senza interruttore la VMC segue la base della Classe P
  (modello_p.base_alt).

Punti da decidere (esito «da_decidere»):
- QG1: interruttore spento nello stesso istante (stesso decimo, griglia su K) del comando d'avvio o di fine: A) vale
  come spento subito dopo il comando (decisioni 2 e 7, lettura principale); B) vale come spento subito prima.
- QG2: interruttore spento mentre la funzione comanda la VMC e riacceso prima della fine del giro di conferma del
  comando dell'automazione gia' partito (A27 N.B. «UN COMANDO DOVUTO A UN NUOVO EVENTO ... ASPETTA LA FINE DEL GIRO DI
  CONFERMA DEL COMANDO GIA' PARTITO: PUO' PARTIRE FINO A CIRCA 5 SECONDI DOPO IL SUO TIMING»): A) l'arresto vale
  comunque (A27 «LA DISATTIVAZIONE ... PORTA LA VMC A VELOCITA' 0», lettura principale: G_COMANDA, poi G_RIACCESO);
  B) l'arresto che aspettava non parte piu' perche' l'interruttore e' di nuovo acceso: l'allerta continua come se
  l'interruttore non fosse mai stato spento. Giro 14 (g14-g, applicato da g14-fs): la situazione c'e' solo se l'arresto
  e' ancora in attesa al riaccendere (_qg2_situazione); un arresto partito prima del riaccendere vale (G_COMANDA, poi
  G_RIACCESO) senza domanda.
- QG4: interruttore spento mentre il tasto della finestra Telecomando premuto prima (scelta c) e' ancora in viaggio
  verso la VMC (piu' di 0,1 s dopo il tasto: nello stesso decimo vale G_DECIMO, decisioni 2 e 7, e la scelta conta come
  fatta dopo lo spegnimento): A) l'arresto vale (A27 «LA DISATTIVAZIONE ... PORTA LA VMC A VELOCITA' 0», le memorie
  dell'allerta, compresa la scelta, si azzerano: lettura principale); B) l'arresto sovrascrive la scelta in viaggio, che
  viene rimandata (A27 N.B. «UNA VELOCITA' SCELTA MENTRE UN COMANDO DELL'AUTOMAZIONE E' ANCORA IN VIAGGIO ... NON VIENE
  CANCELLATA: ... LA SCELTA VIENE RIMANDATA», letta anche per la scelta partita prima del comando): la VMC torna a c e,
  riacceso l'interruttore con il sensore oltre soglia, l'allerta riparte dalla velocita' c.
- QG3 («SALVO INQUINANTI» con gli Inquinanti oltre soglia ma non ancora partiti, SI_PI fra 34 e 42 s): A) contano gli
  Inquinanti partiti (F6, come QB7 = B): arresto, poi l'avvio degli Inquinanti dalla VMC ferma (lettura principale);
  B) conta il sensore (A27 «MENTRE SONO PRESENTI INQUINANTI»): Velocita' 1 subito, 0 alla fine degli Inquinanti.

Scelte (giro 7, 17-12-2026, modello_scelte.SCELTE; proposte consigliate del rapporto g6-g, Vuby non ha ancora
risposto): QG1 = B, QG2 = A, QG3 = A, QG4 = A (giro 8: QG2 = B, il codice la segue nell'intera classe). L'etichetta QGn segna la lettura B, l'etichetta di lettura 'QGn=A' la
lettura A nella situazione della domanda: vale la lettera scelta, l'altra da' «sbagliato» con il motivo della scelta.
Cambiare una scelta = una lettera in modello_scelte.SCELTE.
"""
from __future__ import annotations

import itertools
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import modello as M  # noqa: E402
import modello_scelte as S  # noqa: E402  (scelte QG1-QG4: modello_scelte.SCELTE)
import modello_p as MP  # noqa: E402  (base della Classe P per «SALVO INQUINANTI»)

REGOLE = {
    'G_COMANDA': 'A27 «INTERRUTTORI», A21, voce 17, A27 N.B. «UN\'ALLERTA CONTA ... DAL SUO AVVIO»',
    'G_NON_COMANDA': 'A27 «SE LA FUNZIONE NON STA COMANDANDO LA VMC, LA VELOCITA\' NON CAMBIA», voce 17',
    'G_RIACCESO': 'A21 «RIMANE SU ON», NOTA 1 (A28), F6, voce 17 «finche\' l\'interruttore resta spento»',
    'G_CICLO': 'A27 N.B. «UN COMANDO DOVUTO A UN NUOVO EVENTO ...», punti 2 e 3',
    'G_DECIMO': 'conferma C1, decisioni 2 e 7',
    'QG1': 'interruttore spento nello stesso istante del comando d\'avvio o di fine: dopo (A) o prima (B) del comando',
    'QG2': 'interruttore spento e riacceso entro il giro di conferma del comando gia\' partito: arresto (A) o niente (B)',
    'G_SALVO_INQ': 'A27 «SALVO INQUINANTI», voce 17, F6 (Inquinanti partiti)',
    'QG4': 'interruttore spento con il tasto della finestra Telecomando ancora in viaggio: arresto (A) o rimando (B)',
    'QG3': '«SALVO INQUINANTI» con gli Inquinanti oltre soglia non ancora partiti: partiti (A) o sensore (B)',
}
DOMANDE = {'QG1': REGOLE['QG1'], 'QG2': REGOLE['QG2'], 'QG3': REGOLE['QG3'], 'QG4': REGOLE['QG4']}
SI = ('SI_IP', 'SI_PI')
T_GIRO = 5.2    # A27 N.B. «PUO' PARTIRE FINO A CIRCA 5 SECONDI DOPO IL SUO TIMING» (+0,15 s di scarto, come RL e RS)


def _caso_a(d, t_on=None):
    """Il caso della Classe A con la stessa allerta, s0, avvio, VMC e scelta (t_on spostato per G_RIACCESO)."""
    c = dict(classe='A', A=d['A'], s0=d['s0'], avvio=d['avvio'], L=d['L'], t_on=d['t_on'] if t_on is None else t_on,
             t_off=d['t_off'], end=d['end'], src=d.get('src'), c=d.get('c'), t_c=d.get('t_c'))
    return c


def letture(d):
    """Letture dell'istante dello spegnimento: lista di (comanda, t_cut, etichetta). comanda: la funzione sta
    comandando la VMC (G_COMANDA); t_cut: i comandi dell'allerta partiti fino a t_cut sono partiti (in viaggio)."""
    A, t_sw = d['A'], d['t_sw']
    if A in SI:
        t_a, t_e = d['K']['PA'], d['K']['PF']
    else:
        t_on, t_a, t_off, t_e = M.tempi(_caso_a(d))
    e = 1e-6
    out = []
    for K, prima_comanda in ((t_a, False), (t_e, True)):
        if abs(t_sw - (K - M.DEC)) <= e:            # G_DECIMO, conferma C1: le due letture
            return [(prima_comanda, t_sw, None), (not prima_comanda, K, None)]
        if abs(t_sw - K) <= e:                      # stesso istante: dopo il comando (A), prima (B, QG1)
            return [(not prima_comanda, K, S.lettura('QG1', 'A')), (prima_comanda, t_sw - 0.05, 'QG1')]
    if t_a - e < t_sw < t_e - e:
        out.append((True, t_sw, None))
    else:
        out.append((False, t_sw, None))
    return out


def _parti(alt, L, t_cut, t_sw):
    """Transizioni dell'alternativa di base divise in: partite prima dello spegnimento (certe), forse partite (la
    finestra del comando scavalca t_cut), non partite."""
    certe, forse = [], []
    for x in alt.tr:
        if x.ha:
            if x.hi - L <= t_cut + M.EPS:
                certe.append(x)
            elif x.lo - L <= t_cut + M.EPS:
                forse.append(x)
        elif x.lo - L <= t_sw + M.EPS:
            # tasto della finestra Telecomando (unica scelta del dominio): partito verso la VMC al tasto, arriva dopo L
            certe.append(x)
    return certe, forse


def _riavvio_letture(d):
    """G_RIACCESO dopo G_COMANDA: [(riparte?, regola)] con le due letture nello stesso decimo (G_DECIMO)."""
    A, t_r, t_off = d['A'], d['t_r'], d['t_off']
    t_a2 = t_r + M.T_ON[A]
    if t_r > t_off + M.DEC + 1e-6 or t_a2 > t_off + M.DEC + 1e-6:
        return [False]
    if t_r < t_off - M.DEC - 1e-6 and t_a2 < t_off - M.DEC - 1e-6:
        return [True]
    return [True, False]


def _comanda(d, F, alts_base, t_cut):
    """Alternative di G_COMANDA (+ G_RIACCESO) costruite dalle alternative dell'allerta senza interruttore."""
    A, L, av, t_sw, t_r = d['A'], d['L'], d['avvio'], d['t_sw'], d['t_r']
    _, _, t_off, t_e = M.tempi(_caso_a(d))
    out = []
    for a in alts_base:
        certe, forse = _parti(a, L, t_cut, t_sw)
        forse = forse[:3]
        for scelta in itertools.product([True, False], repeat=len(forse)):
            for riparte in _riavvio_letture(d):
                b = a.copia(a.nome + '|spento' + ''.join('1' if s else '0' for s in scelta) + ('|riparte' if riparte else ''))
                b.tr = [x for x in a.tr if x in certe or any(x is f for f, s in zip(forse, scelta) if s)]
                b.tr = [M.copy.deepcopy(x) for x in b.tr]
                if hasattr(b, '_ord'):
                    del b._ord
                b.regola('G_COMANDA')
                M._ha(b, t_sw + L, t_sw + M.TOL + L, 0, 'interruttore spento (A27)', ciclo=True)
                if riparte:
                    b.regola('G_RIACCESO')
                    imp = M.imposta(A, 0, av)
                    t_a2 = t_r + M.T_ON[A]
                    if imp != 0:
                        M._ha(b, t_a2 + L, t_a2 + M.TOL + L, imp, f'avvio {A} dopo il riaccendere (G_RIACCESO)')
                        M._ha(b, t_e + L, t_e + M.TOL + L, M._fine(A, 0, av), f'fine {A} (A28, A21)', ciclo=True)
                b.finale = 0
                out.append(b)
    sd = _scelta_dopo(d, F)
    if any('QG4' in b.amb for b in sd):
        for b in out:
            b.amb = list(b.amb) + [S.lettura('QG4', 'A')]     # arresto senza rimando (lettura A di QG4)
    out += sd
    # QG2 lettura B: riacceso prima della fine del giro di conferma di un comando dell'automazione partito fino a t_sw
    # (non il comando dell'interruttore stesso: Velocita' 0 da t_sw in poi, o Velocita' 1 con «SALVO INQUINANTI», A27;
    # giro 8: con QG2 = B quel comando faceva respingere la lettura giusta)
    if _qg2_situazione(d, F):
        for b in out:
            b.amb = list(b.amb) + [S.lettura('QG2', 'A')]     # l'arresto vale (lettura A di QG2)
        for a in alts_base:
            b = a.copia(a.nome + '|spento_perso')
            b.amb = list(b.amb) + ['QG2']
            out.append(b)
    return out


def _qg2_situazione(d, F):
    """Situazione di QG2: riacceso prima della fine del giro di conferma di un comando dell'automazione partito fino a
    t_sw (non il comando dell'interruttore stesso: Velocita' 0 da t_sw in poi, o Velocita' 1 con «SALVO INQUINANTI»,
    A27; giro 8) E il comando d'arresto ancora in attesa al riaccendere (giro 14, g14-g): se l'arresto (primo comando
    dell'automazione dopo lo spegnimento con la velocita' dell'arresto) e' partito prima del riaccendere, l'interruttore
    era ancora spento quando e' partito: vale G_COMANDA (+ G_RIACCESO), senza domanda (A27 «LA DISATTIVAZIONE ... PORTA
    LA VMC A VELOCITA' 0»; la lettura B di QG2 parla dell'arresto «che aspettava» e non parte piu')."""
    t_sw, t_r = d['t_sw'], d['t_r']
    proprio = (0, 1) if d['A'].startswith('SI_') else (0,)
    if not any(s == 'ha' and tt <= t_sw + M.EPS and not (v in proprio and tt >= t_sw - M.EPS) and t_r <= tt + T_GIRO + M.EPS
               for tt, v, s in F.cmd):
        return False
    arr = [tt for tt, v, s in F.cmd if s == 'ha' and tt >= t_sw - M.EPS and v in proprio]
    return not (arr and arr[0] < t_r - M.EPS)


def _scelta_dopo(d, F):
    """G_DECIMO (tasto 0,1 s prima dello spegnimento: conta come fatto dopo, decisioni 2 e 7) e QG4 lettura B (tasto
    ancora in viaggio): arresto, poi la scelta c rimandata (A27 N.B.), poi la ripartenza dalla velocita' c."""
    if d.get('src') is None:
        return []
    A, L, av, t_sw, t_r, c, t_c = d['A'], d['L'], d['avvio'], d['t_sw'], d['t_r'], d['c'], d['t_c']
    x_c = F.esecuzione_tasto(t_c, c) or t_c + L
    if not (t_c - M.EPS <= t_sw <= x_c + M.EPS):
        return []
    eti = None if t_sw - t_c <= M.DEC + 1e-6 else 'QG4'
    _, _, t_off, t_e = M.tempi(_caso_a(d))
    senza = dict(_caso_a(d), src=None, c=None, t_c=None)
    out = []
    for a in M.prevedi(senza, F):
        for riparte in _riavvio_letture(d):
            b = a.copia(a.nome + '|scelta_rimandata' + ('|riparte' if riparte else ''))
            certe, _ = _parti(a, L, t_c, t_c)
            b.tr = [M.copy.deepcopy(x) for x in a.tr if x in certe]
            if hasattr(b, '_ord'):
                del b._ord
            b.regola('G_DECIMO' if eti is None else 'QG4')
            b.add(x_c, x_c, c, 'tasto (finestra Telecomando)')
            M._ha(b, t_sw + L, t_sw + M.TOL + L, 0, 'interruttore spento (A27)', ciclo=True)
            M._ha(b, t_sw + L, t_sw + L + M.RL + M.TOL, c, 'rimando della scelta (A27 N.B.)', ciclo=True)
            fin = c
            if riparte:
                imp = M.imposta(A, c, av)
                t_a2 = t_r + M.T_ON[A]
                if imp != c:
                    M._ha(b, t_a2 + L, t_a2 + M.TOL + L, imp, f'avvio {A} dopo il riaccendere (G_RIACCESO)')
                fin = M._fine(A, c, av)
                if fin != imp:
                    M._ha(b, t_e + L, t_e + M.TOL + L, fin, f'fine {A}', ciclo=True)
            b.finale = fin
            if eti:
                b.amb = list(b.amb) + [eti]
            out.append(b)
    return out


def _fermo(d):
    """Nessun comando: la VMC resta a s0 (allerta mai partita)."""
    a = M.Alt('mai_partita')
    a.regola('G_NON_COMANDA')
    a.finale = d['s0']
    return [a]


def _non_comanda(d, F):
    """G_NON_COMANDA (+ G_RIACCESO): spento prima del comando d'avvio o dopo il comando di fine."""
    t_sw, t_r, A = d['t_sw'], d['t_r'], d['A']
    t_on, t_a, t_off, t_e = M.tempi(_caso_a(d))
    if t_sw >= t_e - M.DEC - 1e-6:
        alts = M.prevedi(_caso_a(d), F)                 # allerta gia' finita: nessun cambio
        for a in alts:
            a.regola('G_NON_COMANDA')
        return alts
    if t_r < t_on - 1e-6:
        return M.prevedi(_caso_a(d), F)                 # spento e riacceso prima del sensore: nessun effetto
    t_on2 = max(t_on, t_r)
    out = []
    t_a2 = t_on2 + M.T_ON[A]
    if t_on2 < t_off - M.DEC - 1e-6 and t_a2 < t_off + M.DEC + 1e-6:
        for a in M.prevedi(_caso_a(d, t_on=t_on2), F):
            a.nome += '|riacceso'
            a.regola('G_RIACCESO')
            out.append(a)
    if not (t_on2 < t_off - M.DEC - 1e-6 and t_a2 < t_off - M.DEC - 1e-6):
        out += _fermo(d)
    return out


def _solo_inq(d):
    """Inquinanti da soli (Lim. Δ PdR mai partito): E7 da 0 Velocita' 1, altrimenti la velocita' in uso; A28 fine a 0."""
    s0, L, K = d['s0'], d['L'], d['K']
    a = M.Alt('solo_inquinanti')
    a.regola('G_NON_COMANDA')
    if s0 == 0:
        M._ha(a, K['IA'] + L, K['IA'] + M.TOL + L, 1, 'avvio Inquinanti (E7)')
        M._ha(a, K['IF'] + L, K['IF'] + M.TOL + L, 0, 'fine Inquinanti (A28)', ciclo=True)
    a.finale = s0
    return [a]


def _qg2(d, F, alts_base):
    """QG2 lettura B (vedi _comanda)."""
    out = []
    if _qg2_situazione(d, F):
        for a in alts_base:
            b = a.copia(a.nome + '|spento_perso')
            b.amb = list(b.amb) + ['QG2']
            out.append(b)
    return out


def _prevedi_si(d, F):
    """«SALVO INQUINANTI» (G_SALVO_INQ, G_COMANDA, G_NON_COMANDA) con la base della Classe P."""
    L, t_sw, K = d['L'], d['t_sw'], d['K']
    pc = dict(ordine=d['ordine'], s0=d['s0'], L=L, ev=d['ev'], K=K)
    base = MP.base_alt(pc)
    out = []
    for comanda, t_cut, eti in letture(d):
        if not comanda:
            alts = [base.copia('base_P')] if t_sw >= K['PF'] - M.DEC - 1e-6 else _solo_inq(d)
        else:
            certe, forse = _parti(base, L, t_cut, t_sw)
            alts = []
            letture_inq = []
            if t_sw >= K['IA'] - M.DEC - 1e-6:
                letture_inq.append(('salvo', None))
            if t_sw <= K['IA'] + 1e-6:
                letture_inq.append(('ferma', None))
                if t_sw >= d['ev']['co2_on'] - 1e-6:
                    letture_inq.append(('salvo', 'QG3'))
                    # lettura A di QG3: contano gli Inquinanti partiti (arresto)
                    letture_inq = [(m, S.lettura('QG3', 'A') if (m, e) == ('ferma', None) else e)
                                   for m, e in letture_inq]
            for scelta in itertools.product([True, False], repeat=len(forse[:3])):
                for modo, e3 in letture_inq:
                    b = base.copia(f'P|spento|{modo}')
                    b.tr = [M.copy.deepcopy(x) for x in base.tr
                            if x in certe or any(x is f for f, s in zip(forse, scelta) if s)]
                    if hasattr(b, '_ord'):
                        del b._ord
                    b.regola('G_COMANDA')
                    if modo == 'salvo':
                        b.regola('G_SALVO_INQ')
                        M._ha(b, t_sw + L, t_sw + M.TOL + L, 1, 'interruttore spento con gli Inquinanti (A27)', ciclo=True)
                    else:
                        M._ha(b, t_sw + L, t_sw + M.TOL + L, 0, 'interruttore spento (A27)', ciclo=True)
                        # E7 da Velocita' 0; A27 N.B. «IL RIAVVIO DEGLI INQUINANTI» aspetta il giro di conferma dell'arresto
                        M._ha(b, K['IA'] + L, K['IA'] + M.TOL + L, 1, 'avvio Inquinanti dalla VMC ferma (E7)', ciclo=True)
                    M._ha(b, K['IF'] + L, K['IF'] + M.TOL + L, 0, 'fine Inquinanti (A27, A28)', ciclo=True)
                    b.finale = 0
                    if e3:
                        b.amb = list(b.amb) + [e3]
                    alts.append(b)
            q2 = _qg2(d, F, [base])
            if q2:
                for b in alts:
                    b.amb = list(b.amb) + [S.lettura('QG2', 'A')]     # l'arresto vale (lettura A di QG2)
            alts += q2
        for a in alts:
            if eti:
                a.amb = list(a.amb) + [eti]
            out.append(a)
    return out


def prevedi(d, F):
    """Alternative (Alt di modello.py) con l'etichetta della lettura (None o 'QG1')."""
    if d['A'] in SI:
        return _prevedi_si(d, F)
    out = []
    for comanda, t_cut, eti in letture(d):
        if comanda:
            alts = _comanda(d, F, M.prevedi(_caso_a(d), F), t_cut)
        else:
            alts = _non_comanda(d, F)
        for a in alts:
            if eti:
                a.amb = list(a.amb) + [eti]
            out.append(a)
    return out


def valuta(d, grezzo):
    if grezzo.get('error'):
        return dict(esito='sbagliato', motivi=['ERR: errore dello scenario: ' + str(grezzo['error'])[-300:]],
                    istanti_diversi=-1)
    F = M.Fatti(grezzo, d['s0'])
    motivi = []
    if F.v0 != d['s0']:
        motivi.append(f'PREP: VMC a {F.v0} all\'inizio invece di {d["s0"]}')
    alts = prevedi(d, F)
    prove = []

    def prova(alt):
        diff = M.confronta(alt, F, d['end'])
        fin_ok = F.finale == alt.finale
        punti = len(diff) + (0 if fin_ok else 1000) + (500 if alt.flag else 0)
        rim, resp = S.giudica(alt.amb)
        prove.append((punti, len(rim) + 10 * len(resp), alt, diff, fin_ok))
        return punti == 0
    ok = [a for a in alts if prova(a)]
    if not any(S.accettata(a.amb)[0] for a in ok):
        for a in alts:
            r = M.rilassa(a)
            if r is not None and prova(r):
                ok.append(r)
    if ok and not motivi:
        # etichette -> scelte (modello_scelte.giudica): giusto / da_decidere / sbagliato col motivo della scelta
        gi = sorted(((S.giudica(a.amb), a) for a in ok), key=lambda x: (len(x[0][1]), len(x[0][0])))
        (rim, resp), alt = gi[0]
        tr = 'transizioni: ' + '; '.join(f'{x.lo:.2f}-{x.hi:.2f}->{x.v}' for x in sorted(alt.tr, key=lambda x: x.lo))
        if not rim and not resp:
            return dict(esito='giusto', motivi=[], istanti_diversi=0)
        if not resp:
            return dict(esito='da_decidere', motivi=[f'{q}: alternativa {alt.nome}' for q in rim] + [tr],
                        istanti_diversi=0)
        return dict(esito='sbagliato', motivi=[S.motivo(dd, x, alt.nome) for dd, x in resp] + [tr], istanti_diversi=0)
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
