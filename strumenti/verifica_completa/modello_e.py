"""Modello del Foglio Logiche per la Classe E (Calendario, giro 6, 17-12-2026).

Scritto SOLO dal Foglio Logiche del 16-12-2026 (A25 e i suoi N.B., C6, D6, E6-E7, F6-F7, G7, A21 N.B., A27, A27 N.B.,
A28) e dalle decisioni (punto 9: Fascia dei giorni prima dentro un'allerta a cavallo della mezzanotte -> a fine allerta
Velocita' 0); nessuna riga del codice dell'automazione. Le parti comuni (transizioni con finestre, confronto a passi di
0,1 s) sono quelle della Classe A (modello.py); con l'interruttore del Calendario su OFF il caso e' un caso della Classe
A (modello.prevedi) con l'allerta agli stessi istanti.

Simboli: fascia [f_on, f_off]; entrata E_in = f_on + 3 + 5 s (A25 «ENTRATA E USCITA DAL GIORNO - TIMING 3 SECONDI
(ALL'ENTRATA IL COMANDO ALLA VMC PARTE DOPO ULTERIORI 5 SECONDI)»), uscita E_out = f_off + 3 s; allerta: avvio t_a =
sensore + TIMING, fine t_e = rientro + TIMING (C6-G6, A21).

Regole (cella accanto):
- E_ENTRATA (A25): all'entrata nella fascia la VMC va alla velocita' della fascia (E_in).
- E_USCITA (A25 «ALL'USCITA DEL PERIODO PROGRAMMATO DEL CALENDARIO LA VMC SI ARRESTA»): Velocita' 0 a E_out.
- E_ATTESA_CD (A25 N.B. «L'ENTRATA E L'USCITA DALLA FASCIA ASPETTANO LA FINE DI UN'ALLERTA CONGELAMENTO O Δ TEMP.»;
  C6/D6 «SE DURANTE L'ALLERTA UNA FASCIA DEL CALENDARIO INIZIA O FINISCE, A FINE ALLERTA DECIDE IL CALENDARIO (VELOCITA'
  DELLA FASCIA, OPPURE VELOCITA' 0 SE LA FASCIA E' FINITA)»; punto 9): a fine Congelamento/Δ Temp. la velocita' della
  fascia (fascia iniziata durante l'allerta e in corso) o la Velocita' 0 (fascia finita durante l'allerta, anche a
  cavallo della mezzanotte), entro l'attesa dell'entrata (8 s) o dell'uscita (3 s) + il giro di conferma (A27 N.B.).
- E_ALLERTE_IN_FASCIA (A25: dentro il Calendario hanno effetto Congelamento, Δ Temp., Inquinanti, Lim. Δ PdR): con la
  VMC alla velocita' della fascia le allerte fanno quello che dicono C7-F13 con la velocita' in uso = velocita' della
  fascia, e a fine allerta la ripristinano.
- E_UMID_NO (A25 «L'UMIDITA' NON HA EFFETTO»; A21 N.B. «SE SI ENTRA PRIMA NEL CALENDARIO ... E POI SALE L'UMIDITA',
  L'ALLERTA UMIDITA' NON SCATTA»; A21 «L'AVVIO E L'ARRESTO NON HA EFFETTO NELLA PROGRAMMAZIONE DEL CALENDARIO»):
  l'Umidita' che sale dentro la fascia non fa nulla; un'Umidita' partita prima e finita dentro la fascia non cambia la
  velocita' della fascia.
- E_USCITA_INQ (A25 N.B. «ALL'USCITA DALLA FASCIA, CON INQUINANTI PRESENTI, LA LOGICA INQUINANTI RIPARTE DALLA VMC
  FERMA (VELOCITA' 1 FINO AL RIENTRO, POI VELOCITA' 0)»): uscita -> Velocita' 0, poi Velocita' 1 dopo 8 s (E7, + il
  giro di conferma, A27 N.B.), a fine Inquinanti Velocita' 0.
- E_USCITA_UMID (A25 N.B. «ALL'USCITA DALLA FASCIA, CON L'UMIDITA' ANCORA FUORI SOGLIA, LA VMC SI FERMA E L'ALLERTA
  UMIDITA' RIPARTE ALLA [Set Velocita' Umidita' di Avvio] - TIMING 28 SECONDI»): uscita -> 0, poi la velocita' di avvio
  28 s dopo (se l'umidita' e' ancora fuori soglia per tutti i 28 s: A21 TIMING 28), a fine Umidita' Velocita' 0.
- E_OFF (A27, A25 N.B. «LA FASCIA NON RIPARTE SE VMC ON/OFF in Funzione del Calendario E' SU OFF»): con l'interruttore
  su OFF la fascia programmata non fa nulla: Classe A.
- E_SCELTA (A25 «ALL'USCITA ... LA VMC SI ARRESTA»; B6-B13; C6, D6, E6, F6 per le scelte durante le allerte): per i
  casi con una scelta il modello controlla la velocita' a ogni istante PRIMA della scelta (come senza scelta) e la
  velocita' finale: scelta prima dell'uscita -> la velocita' finale senza scelta (l'uscita ferma la VMC); scelta dopo
  l'uscita -> la velocita' scelta (B6, e a fine allerta la velocita' scelta: C6, D6, E6, F6, A21; Velocita' 0 con
  Inquinanti/Umidita' ripartiti da 0: Velocita' 0, decisione 1 e A21); scelta nello stesso istante dell'uscita (entro
  la latenza della VMC): tutte e due.
- E_CICLO (A27 N.B. «UN COMANDO DOVUTO A UN NUOVO EVENTO ... ASPETTA LA FINE DEL GIRO DI CONFERMA DEL COMANDO GIA'
  PARTITO: PUO' PARTIRE FINO A CIRCA 5 SECONDI DOPO IL SUO TIMING»): seconda prova di ogni lettura con le finestre dei
  comandi allungate di 5 s (entrata, uscita, avvio e fine dell'allerta seguono sempre un altro evento).
- E_BORDO (tolleranza dichiarata, fatto dell'ambiente): un evento dell'allerta (avvio o fine) che cade nelle attese
  dell'entrata [f_on, E_in + 0,6 s] o dell'uscita [f_off, E_out + 0,6 s] puo' contare prima o dopo la fascia: tutte e
  due le letture sono ammesse (i TIMING del Foglio sono al secondo, i trigger del Calendario al minuto); dentro una
  lettura due comandi a meno di 0,6 s possono arrivare nell'ordine della lettura (Congelamento e Δ Temp. partiti
  nell'attesa dello script della fascia: QE7).

Punti da decidere (esito «da_decidere» se il codice segue solo una lettura non principale; etichette QE):
- QE2 Inquinanti partiti da Velocita' 0 prima della fascia e finiti dentro la fascia: A) la VMC resta alla velocita'
  della fascia (la fascia comanda: C6/D6 «DECIDE IL CALENDARIO», A21 «NON HA EFFETTO NELLA PROGRAMMAZIONE»); B) Velocita'
  0 (A28 «RITORNO AUTOMATICO DELLA VELOCITA' 0»). Principale: A.
- QE3 fascia che inizia durante il Lim. Δ PdR: A) la VMC resta a Velocita' 0 e a fine PdR va alla velocita' della
  fascia (F6: un cambio di velocita' durante l'allerta viene memorizzato e ripristinato a fine allerta, la VMC resta a
  0); B) la velocita' della fascia e poi di nuovo 0 entro 16 s (F6 «LA VMC VIENE RIPORTATA A VELOCITA' 0 (SUBITO O AL
  PIU' TARDI QUANDO LA NUOVA VELOCITA' E' MEMORIZZATA, 16 SECONDI)»); C) la velocita' della fascia (A25: la fascia
  comanda). Principale: A e B (F6, stessa regola); C da decidere.
- QE4 fascia che finisce durante il Lim. Δ PdR: A) a fine PdR resta la Velocita' 0 (A25 «ALL'USCITA ... LA VMC SI
  ARRESTA», come C6/D6); B) a fine PdR ripristino della velocita' memorizzata (F6 «A FINE ALLERTA RIPRISTINO DELLA
  VELOCITA'»). Principale: A.
- QE7 Congelamento/Δ Temp. che parte nell'attesa di 5 s dello script della fascia (dopo i 3 s dell'entrata, prima del
  comando): A) il comando della fascia aspetta la fine dell'allerta (A25 N.B. «L'ENTRATA E L'USCITA DALLA FASCIA
  ASPETTANO LA FINE DI UN'ALLERTA CONGELAMENTO O Δ TEMP.», C7 TIMING 0, A3 «BLOCCO»); B) il comando della fascia, gia'
  partito, arriva alla VMC e l'allerta impone la sua velocita' dopo il giro di conferma (A27 «FANNO ECCEZIONE
  CONGELAMENTO E Δ TEMP., CHE IMPONGONO COMUNQUE LA LORO VELOCITA'», A27 N.B.). Principale: A.
- QE6 scelta durante un Congelamento/Δ Temp. con la fascia finita (o iniziata) durante l'allerta: A) decide il
  Calendario (C6/D6, ultima frase); B) la velocita' scelta (C6/D6 «A FINE ALLERTA VA ALLA VELOCITA' SCELTA»).
  Il modello ammette tutte e due con l'etichetta QE6 sulla lettura B (principale: A, piu' specifica).
  Giro 7: la domanda e' divisa in due (_qe6): QE6 = la scelta dall'App che Home Assistant legge solo dopo la fine
  dell'allerta (la domanda posta nel rapporto g6-e: 8 casi nel campione, il codice fa B), QE8 = la scelta che Home
  Assistant conosce durante l'allerta (il codice fa A in tutti i casi del campione: 0 da decidere).

Scelte (giro 7, 17-12-2026, modello_scelte.SCELTE; proposte consigliate del rapporto g6-e, Vuby non ha ancora
risposto): QE2 = A, QE3 = A (con la B, stessa regola di F6), QE4 = C (A senza scelta, B con una velocita' scelta durante
il Lim. Δ PdR), QE6 = B, QE7 = A. Le letture hanno l'etichetta della loro lettera (QEn per l'alternativa, 'QEn=lettere'
per la principale nella situazione della domanda): vale la lettera scelta, le altre danno «sbagliato» con il motivo
della scelta. Cambiare una scelta = una lettera in modello_scelte.SCELTE.
Giro 8 (g8-mod2): QE4 = A, QE6 = A. Giro 14 (g14-e): il codice fa A in tutti i casi di QE4 e QE6 (variabile `qe4_qe6`).
Giro 15 (g15-mce, rapporto g14-e par. 6): (1) lettura della scelta dall'App nello stesso istante della fine di un
Congelamento/Δ Temp. (stesso istante nel grezzo): QE6 e QE8 tutte e due (_qe6, _finali_varianti); (2) nel ramo del
Lim. Δ PdR con la fascia finita durante l'allerta la tolleranza E_SCELTA «nello stesso istante dell'uscita (entro la
latenza della VMC)» resta sostituita dall'etichetta di QE4 (voluto, motivo in _finali_scelta), salvo la scelta
nello stesso decimo dell'uscita (decisioni 7 e 10): tutte e due.
"""
from __future__ import annotations

import datetime as _dt
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import modello as M  # noqa: E402
import modello_scelte as S  # noqa: E402  (scelte QE2, QE3, QE4, QE6, QE7: modello_scelte.SCELTE)
import dominio_e as DE  # noqa: E402

REGOLE = {
    'E_ENTRATA': 'A25 (ENTRATA - TIMING 3 + 5 SECONDI)', 'E_USCITA': 'A25 (ALL\'USCITA ... LA VMC SI ARRESTA)',
    'E_ATTESA_CD': 'A25 N.B., C6, D6, punto 9', 'E_ALLERTE_IN_FASCIA': 'A25, C7-F13',
    'E_UMID_NO': 'A25, A21 N.B., A21 NOTE', 'E_USCITA_INQ': 'A25 N.B., E7, A27 N.B.',
    'E_USCITA_UMID': 'A25 N.B., A21', 'E_OFF': 'A27, A25 N.B.', 'E_SCELTA': 'A25, B6-B13, C6-F6, A21',
    'E_BORDO': 'tolleranza dei TIMING del Calendario', 'E_CICLO': 'A27 N.B. (giro di conferma, fino a circa 5 s)',
    'QE2': 'Inquinanti partiti da 0 prima della fascia e finiti dentro: velocita\' della fascia o Velocita\' 0',
    'QE3': 'fascia che inizia durante il Lim. Δ PdR: resta 0 / fascia e di nuovo 0 / velocita\' della fascia',
    'QE4': 'fascia che finisce durante il Lim. Δ PdR: a fine PdR Velocita\' 0 o ripristino',
    'QE7': 'Congelamento/Δ Temp. nell\'attesa di 5 s dello script della fascia: la fascia aspetta o il suo comando arriva',
    'QE6': 'scelta dall\'App negli ultimi istanti di un Congelamento/Δ Temp. con la fascia finita durante l\'allerta, '
           'letta dopo la fine: decide il Calendario o la scelta',
    'QE8': 'scelta conosciuta durante un Congelamento/Δ Temp. con la fascia finita durante l\'allerta: decide il '
           'Calendario o la scelta',
}

TOL_CAL = 0.6          # comandi del Calendario: trigger al minuto + script (fatto dell'ambiente, dichiarato)
CICLO = 5.0            # A27 N.B.: «PUO' PARTIRE FINO A CIRCA 5 SECONDI DOPO IL SUO TIMING»
BORDO = 0.6


def _tempi(c):
    A = c['A']
    if A == 'NESSUNA':
        return None, None, None, None
    t_on, t_off = c['t_on'], c['t_off']
    return t_on, t_on + DE.T_ON[A], t_off, t_off + DE.T_OFF[A]


class _Sim:
    """Una lettura del Foglio: sequenza di comandi (transizioni con finestre) e velocita' finale."""

    def __init__(self, nome):
        self.a = M.Alt(nome)
        self.v = None
        self.ultimo = -1.0

    def cmd(self, lo, hi, v, L, ref, ciclo=True):
        # E_CICLO (A27 N.B.): ogni comando di questa classe segue un altro evento (entrata, uscita, allerta) e puo'
        # aspettare il giro di conferma del comando gia' partito (_rilassa)
        if v != self.v:
            # i comandi di una lettura sono in sequenza: nessuno prima del precedente (con le letture dei bordi un
            # evento dell'allerta dopo l'uscita o l'entrata puo' cadere qualche decimo dopo il loro TIMING)
            if self.ultimo > lo and self.ultimo - lo <= BORDO + 1e-9:
                hi = max(hi, self.ultimo + (hi - lo))
                lo = self.ultimo
            hi = max(hi, lo)
            M._ha(self.a, lo + L, hi + L, v, ref, ciclo=ciclo)
            self.v = v
            self.ultimo = lo


def _rilassa(alt):
    """E_CICLO (A27 N.B. «UN COMANDO DOVUTO A UN NUOVO EVENTO ... ASPETTA LA FINE DEL GIRO DI CONFERMA DEL COMANDO GIA'
    PARTITO: PUO' PARTIRE FINO A CIRCA 5 SECONDI DOPO IL SUO TIMING»): le finestre dei comandi allungate di 5 s."""
    if not any(getattr(x, 'ciclo', False) for x in alt.tr):
        return None
    b = alt.copia(alt.nome + '+ciclo')
    for x in b.tr:
        if getattr(x, 'ciclo', False):
            x.hi = x.hi + CICLO
    if hasattr(b, '_ord'):
        del b._ord
    b.regola('E_CICLO')
    return b


def _letture(c):
    """Letture ammesse senza scelta (Alt), con le loro etichette."""
    A, s0, vf, L, av = c['A'], c['s0'], c['vf'], c['L'], c['avvio']
    f_on, f_off = c['f_on'], c['f_off']
    E_in, E_out = f_on + DE.T_ENTRATA, f_off + DE.T_USCITA
    t_on, t_a, t_off, t_e = _tempi(c)
    out = []
    if A == 'NESSUNA':
        s = _Sim('fascia')
        s.v = s0
        s.a.regola('E_ENTRATA')
        s.cmd(E_in, E_in + TOL_CAL, vf, L, 'entrata')
        s.a.regola('E_USCITA')
        s.cmd(E_out, E_out + TOL_CAL, 0, L, 'uscita')
        s.a.finale = s.v
        return [s.a]

    # letture dei bordi (E_BORDO): ogni evento dell'allerta vicino a un'attesa del Calendario prima o dopo
    def vicino(t):
        return (f_on - 1e-9 <= t <= E_in + BORDO) or (f_off - 1e-9 <= t <= E_out + BORDO)
    sposta = [x for x in ('a', 'e') if vicino(t_a if x == 'a' else t_e)]
    if A in ('CONG', 'DELTA') and f_on + 3.0 - BORDO <= t_a <= E_in + BORDO and 'a' not in sposta:
        sposta.append('a')      # QE7 lettura A: l'entrata (con il suo comando) aspetta la fine dell'allerta
    combinazioni = [{}]
    for x in sposta:
        combinazioni = [dict(d, **{x: s}) for d in combinazioni for s in ('prima', 'dopo')]
    for comb in combinazioni:
        for q2 in ('A', 'B'):
            for q3 in ('A', 'B', 'C'):
                for q4 in ('A', 'B'):
                    a = _una(c, comb, q2, q3, q4)
                    if a is not None:
                        out.append(a)
    if A in ('CONG', 'DELTA') and f_on + 3.0 - BORDO <= t_a <= E_in + BORDO and t_e > E_in:
        for a in out:
            a.amb.append(S.lettura('QE7', 'A'))     # lettura A di QE7 (modello_scelte.SCELTE['QE7'])
        out.append(_qe7(c))
    # togli i doppioni (stesse transizioni e finale), tenendo quello accettato dalle scelte con meno domande aperte
    uniche = {}
    for a in sorted(out, key=lambda a: tuple(len(x) for x in reversed(S.giudica(a.amb)))):
        k = (tuple((round(x.lo, 2), round(x.hi, 2), x.v) for x in a.tr), a.finale)
        uniche.setdefault(k, a)
    return list(uniche.values())


def _qe7(c):
    """QE7 lettura B: Congelamento/Δ Temp. che parte nell'attesa di 5 s dello script della fascia (entrata gia' avvenuta,
    TIMING 3 s): il comando della fascia, gia' partito, arriva alla VMC; l'allerta impone la sua velocita' dopo il giro
    di conferma (A27 «FANNO ECCEZIONE CONGELAMENTO E Δ TEMP., CHE IMPONGONO COMUNQUE LA LORO VELOCITA'», A27 N.B.); a fine
    allerta la velocita' della fascia o, se e' finita, la Velocita' 0."""
    A, s0, vf, L = c['A'], c['s0'], c['vf'], c['L']
    f_on, f_off = c['f_on'], c['f_off']
    E_in, E_out = f_on + DE.T_ENTRATA, f_off + DE.T_USCITA
    t_on, t_a, t_off, t_e = _tempi(c)
    v_all = 0 if A == 'CONG' else 1
    s = _Sim(f'{A}:QE7B')
    s.v = s0
    s.a.amb.append('QE7')
    s.a.regola('E_ATTESA_CD')
    s.cmd(E_in, E_in + TOL_CAL, vf, L, 'entrata (comando gia\' partito)')
    s.cmd(E_in, E_in + 4.2 + CICLO, v_all, L, 'allerta dopo il giro di conferma')
    if t_e < f_off:
        s.cmd(t_e, t_e + DE.T_ENTRATA + CICLO, vf, L, 'fine allerta: velocita\' della fascia')
        s.cmd(E_out, E_out + TOL_CAL, 0, L, 'uscita')
    else:
        s.cmd(t_e, t_e + DE.T_USCITA + CICLO, 0, L, 'fine allerta: fascia finita')
    s.a.finale = s.v
    return s.a


def _uscita_inq(s, c, q):
    """E_USCITA_INQ: uscita dalla fascia con gli Inquinanti in corso. La ripartenza dalla VMC ferma (Velocita' 1 dopo 8 s,
    E7) c'e' se gli Inquinanti sono ancora PRESENTI (sensore oltre soglia, A25 N.B. «CON INQUINANTI PRESENTI», A28
    «RITORNO AUTOMATICO DELLA VELOCITA' 0 NON APPENA IL LIVELLO INQUINANTI RIENTRA») quando scade la sua attesa; con il
    rientro vicino allo scadere (entro il giro di conferma) valgono tutte e due (q: 'A' ripartenza, 'B' no). Ritorna True
    se la lettura dipende da q."""
    L = c['L']
    E_out = c['f_off'] + DE.T_USCITA
    t_on, t_a, t_off, t_e = _tempi(c)
    t_rip = E_out + 8.0
    s.a.regola('E_USCITA_INQ')
    s.cmd(E_out, E_out + TOL_CAL, 0, L, 'uscita')
    dubbio = t_rip - BORDO <= t_off <= t_rip + CICLO + 1.0
    if t_off > t_rip + CICLO + 1.0 or (dubbio and q == 'A'):
        s.cmd(t_rip, t_rip + TOL_CAL + CICLO, 1, L, 'Inquinanti dalla VMC ferma (A25 N.B.)')
        s.cmd(t_e, t_e + M.TOL, 0, L, 'fine Inquinanti', ciclo=True)
    return dubbio


def _una(c, comb, q2, q3, q4):
    A, s0, vf, L, av = c['A'], c['s0'], c['vf'], c['L'], c['avvio']
    f_on, f_off = c['f_on'], c['f_off']
    E_in, E_out = f_on + DE.T_ENTRATA, f_off + DE.T_USCITA
    t_on, t_a, t_off, t_e = _tempi(c)

    # posizione degli eventi dell'allerta rispetto agli eventi del Calendario (con le letture dei bordi)
    def dopo(t, rif, chi):
        if chi in comb:
            return comb[chi] == 'dopo'
        return t > rif
    # C6/D6 «SE DURANTE L'ALLERTA UNA FASCIA ... INIZIA O FINISCE»: fuori dalle attese del Calendario conta l'orario
    # programmato; dentro le attese (E_BORDO) valgono tutte e due le letture
    a_dopo_in = dopo(t_a, f_on + DE.T_ENTRATA / 2, 'a') if abs(t_a - f_on) < 20 else t_a > f_on
    a_dopo_out = dopo(t_a, f_off + 1.5, 'a') if abs(t_a - f_off) < 20 else t_a > f_off
    e_dopo_in = dopo(t_e, f_on + DE.T_ENTRATA / 2, 'e') if abs(t_e - f_on) < 20 else t_e > f_on
    e_dopo_out = dopo(t_e, f_off + 1.5, 'e') if abs(t_e - f_off) < 20 else t_e > f_off
    # fasi: 0 prima della fascia, 1 dentro, 2 dopo
    fa = 0 if not a_dopo_in else (1 if not a_dopo_out else 2)
    fe = 0 if not e_dopo_in else (1 if not e_dopo_out else 2)
    if fe < fa:
        fe = fa
    nome = f'{A}:{fa}{fe}' + ''.join(f'/{k}{v[0]}' for k, v in sorted(comb.items()))
    s = _Sim(nome)
    s.v = s0
    usa_q2 = usa_q3 = usa_q4 = False

    # ---------------------------------------------------------------- Congelamento e Δ Temp.
    if A in ('CONG', 'DELTA'):
        v_all = 0 if A == 'CONG' else 1
        s.a.regola('E_ATTESA_CD')
        if fa == 0:
            if fe == 0:          # tutta prima della fascia: Classe A, poi la fascia
                s.cmd(t_a, t_a + M.TOL, v_all, L, 'avvio allerta')
                s.cmd(t_e, t_e + M.TOL, s0, L, 'fine allerta', ciclo=True)
                s.cmd(E_in, E_in + TOL_CAL, vf, L, 'entrata')
                s.cmd(E_out, E_out + TOL_CAL, 0, L, 'uscita')
            elif fe == 1:        # la fascia inizia durante l'allerta: a fine allerta la velocita' della fascia
                s.cmd(t_a, t_a + M.TOL, v_all, L, 'avvio allerta')
                s.cmd(t_e, max(t_e, E_in) + DE.T_ENTRATA + CICLO, vf, L, 'fine allerta: velocita\' della fascia')
                s.cmd(E_out, E_out + TOL_CAL, 0, L, 'uscita')
            else:                # la fascia inizia e finisce durante l'allerta (anche ieri: punto 9): Velocita' 0
                s.cmd(t_a, t_a + M.TOL, v_all, L, 'avvio allerta')
                s.cmd(t_e, t_e + DE.T_USCITA + CICLO, 0, L, 'fine allerta: fascia finita (Velocita\' 0)')
        elif fa == 1:
            s.cmd(E_in, E_in + TOL_CAL, vf, L, 'entrata')
            s.cmd(t_a, t_a + M.TOL, v_all, L, 'avvio allerta')
            if fe == 1:          # tutta dentro: ripristino della velocita' della fascia, poi l'uscita
                s.cmd(t_e, t_e + M.TOL, vf, L, 'fine allerta', ciclo=True)
                s.cmd(E_out, E_out + TOL_CAL, 0, L, 'uscita')
            else:                # la fascia finisce durante l'allerta: Velocita' 0
                s.cmd(t_e, t_e + DE.T_USCITA + CICLO, 0, L, 'fine allerta: fascia finita (Velocita\' 0)')
        else:                    # dopo la fascia: Classe A da Velocita' 0
            s.cmd(E_in, E_in + TOL_CAL, vf, L, 'entrata')
            s.cmd(E_out, E_out + TOL_CAL, 0, L, 'uscita')
            s.cmd(t_a, t_a + M.TOL, v_all, L, 'avvio allerta')
            s.cmd(t_e, t_e + M.TOL, 0, L, 'fine allerta', ciclo=True)
        s.a.finale = s.v
        return s.a

    # ---------------------------------------------------------------- Inquinanti
    if A == 'CO2':
        s.a.regola('E_ALLERTE_IN_FASCIA')
        if fa == 0:
            mem = s0
            s.cmd(t_a, t_a + M.TOL, 1 if s0 == 0 else s0, L, 'avvio Inquinanti (E7)')
            if fe == 0:
                s.cmd(t_e, t_e + M.TOL, 0 if mem == 0 else s.v, L, 'fine Inquinanti (A28)', ciclo=True)
                s.cmd(E_in, E_in + TOL_CAL, vf, L, 'entrata')
                s.cmd(E_out, E_out + TOL_CAL, 0, L, 'uscita')
            elif fe == 1:
                s.cmd(E_in, E_in + TOL_CAL, vf, L, 'entrata')
                if mem == 0:
                    usa_q2 = True
                    if q2 == 'B':
                        s.a.amb.append('QE2')
                        s.cmd(t_e, t_e + M.TOL, 0, L, 'fine Inquinanti (A28, QE2 B)', ciclo=True)
                    else:
                        s.a.amb.append(S.lettura('QE2', 'A'))
                s.cmd(E_out, E_out + TOL_CAL, 0, L, 'uscita')
            else:
                s.cmd(E_in, E_in + TOL_CAL, vf, L, 'entrata')
                usa_q4 = _uscita_inq(s, c, q4)
        elif fa == 1:
            s.cmd(E_in, E_in + TOL_CAL, vf, L, 'entrata')
            if fe == 1:
                s.cmd(E_out, E_out + TOL_CAL, 0, L, 'uscita')
            else:
                usa_q4 = _uscita_inq(s, c, q4)
        else:
            s.cmd(E_in, E_in + TOL_CAL, vf, L, 'entrata')
            s.cmd(E_out, E_out + TOL_CAL, 0, L, 'uscita')
            s.cmd(t_a, t_a + M.TOL, 1, L, 'avvio Inquinanti da 0 (E7)')
            s.cmd(t_e, t_e + M.TOL, 0, L, 'fine Inquinanti (A28)', ciclo=True)
        if (q2 == 'B') and not usa_q2:
            return None
        s.a.finale = s.v
        return s.a if q3 == 'A' and (q4 == 'A' or usa_q4) else None

    # ---------------------------------------------------------------- Lim. Δ PdR
    if A == 'PDR':
        s.a.regola('E_ALLERTE_IN_FASCIA')
        if fa == 0:
            mem = s0
            s.cmd(t_a, t_a + M.TOL, 0, L, 'avvio Lim. Δ PdR (F7)')
            if fe == 0:
                s.cmd(t_e, t_e + M.TOL, mem, L, 'fine Lim. Δ PdR', ciclo=True)
                s.cmd(E_in, E_in + TOL_CAL, vf, L, 'entrata')
                s.cmd(E_out, E_out + TOL_CAL, 0, L, 'uscita')
            else:
                usa_q3 = True
                if q3 in ('A', 'B'):
                    s.a.amb.append(S.lettura('QE3', 'A', 'B'))     # F6: A e B sono la stessa regola
                if q3 == 'B':
                    s.cmd(E_in, E_in + TOL_CAL, vf, L, 'entrata (QE3 B)')
                    s.cmd(E_in, E_in + 16.0 + TOL_CAL + CICLO, 0, L, 'ritorno a Velocita\' 0 (F6)')
                elif q3 == 'C':
                    s.a.amb.append('QE3')
                    s.cmd(E_in, E_in + TOL_CAL, vf, L, 'entrata (QE3 C)')
                if fe == 1:
                    s.cmd(t_e, t_e + M.TOL, vf, L, 'fine Lim. Δ PdR: velocita\' della fascia', ciclo=True)
                    s.cmd(E_out, E_out + TOL_CAL, 0, L, 'uscita')
                else:
                    s.cmd(E_out, E_out + TOL_CAL, 0, L, 'uscita')
                    usa_q4 = True
                    if q4 == 'B':
                        s.a.amb.append('QE4')
                        s.cmd(t_e, t_e + M.TOL, vf if q3 != 'A' else mem, L, 'fine Lim. Δ PdR (QE4 B)', ciclo=True)
                    else:
                        s.a.amb.append(S.lettura('QE4', 'A', 'C'))       # senza scelta: A (e C)
        elif fa == 1:
            s.cmd(E_in, E_in + TOL_CAL, vf, L, 'entrata')
            s.cmd(t_a, t_a + M.TOL, 0, L, 'avvio Lim. Δ PdR (F7)')
            if fe == 1:
                s.cmd(t_e, t_e + M.TOL, vf, L, 'fine Lim. Δ PdR', ciclo=True)
                s.cmd(E_out, E_out + TOL_CAL, 0, L, 'uscita')
            else:
                s.cmd(E_out, E_out + TOL_CAL, 0, L, 'uscita')
                usa_q4 = True
                if q4 == 'B':
                    s.a.amb.append('QE4')
                    s.cmd(t_e, t_e + M.TOL, vf, L, 'fine Lim. Δ PdR (QE4 B)', ciclo=True)
                else:
                    s.a.amb.append(S.lettura('QE4', 'A', 'C'))           # senza scelta: A (e C)
        else:
            s.cmd(E_in, E_in + TOL_CAL, vf, L, 'entrata')
            s.cmd(E_out, E_out + TOL_CAL, 0, L, 'uscita')
        if (q3 != 'A' and not usa_q3) or (q4 != 'A' and not usa_q4) or q2 != 'A':
            return None
        s.a.finale = s.v
        return s.a

    # ---------------------------------------------------------------- Umidita'
    if A == 'UMID':
        s.a.regola('E_UMID_NO')
        if fa == 2 and f_on < t_on < E_out:
            fa = 1      # A21 N.B. «... E POI SALE L'UMIDITA', L'ALLERTA UMIDITA' NON SCATTA»: conta quando il sensore sale
        sopra_uscita = t_off > E_out + BORDO and (fa <= 1)
        riparte = t_off > E_out + 28.0 + BORDO
        dubbio = sopra_uscita and abs(t_off - (E_out + 28.0)) <= 2.0
        if fa == 0:
            mem = s0
            s.cmd(t_a, t_a + M.TOL, av if s0 == 0 else s0, L, 'avvio Umidita\' (G7)')
            if fe == 0:
                s.cmd(t_e, t_e + M.TOL, 0 if mem == 0 else s.v, L, 'fine Umidita\'', ciclo=True)
            s.cmd(E_in, E_in + TOL_CAL, vf, L, 'entrata')
        elif fa == 1:
            s.cmd(E_in, E_in + TOL_CAL, vf, L, 'entrata')
        else:
            s.cmd(E_in, E_in + TOL_CAL, vf, L, 'entrata')
            s.cmd(E_out, E_out + TOL_CAL, 0, L, 'uscita')
            s.cmd(t_a, t_a + M.TOL, av, L, 'avvio Umidita\' da 0 (G7)')
            s.cmd(t_e, t_e + M.TOL, 0, L, 'fine Umidita\'', ciclo=True)
            s.a.finale = s.v
            return s.a if (q2, q3, q4) == ('A', 'A', 'A') else None
        s.cmd(E_out, E_out + TOL_CAL, 0, L, 'uscita')
        if sopra_uscita and (riparte or (dubbio and q2 == 'B')):
            s.a.regola('E_USCITA_UMID')
            s.cmd(E_out + 28.0, E_out + 28.0 + TOL_CAL + CICLO, av, L, 'Umidita\' dalla VMC ferma (A25 N.B.)')
            s.cmd(t_e, t_e + M.TOL, 0, L, 'fine Umidita\'', ciclo=True)
        if q3 != 'A' or q4 != 'A' or (q2 == 'B' and not dubbio):
            return None
        s.a.finale = s.v
        return s.a
    raise KeyError(A)


def _qe6(c, F, t_e):
    """Domanda della scelta durante un Congelamento/Δ Temp. con la fascia finita durante l'allerta: QE6 se Home Assistant
    conosce la scelta solo dopo la fine dell'allerta (scelta dall'App negli ultimi istanti, letta dopo: la domanda del
    rapporto g6-e), QE8 se la conosce durante l'allerta (finestra Telecomando, o App letta prima della fine).
    Giro 15 (g15-mce, rapporto g14-e par. 6.3): lettura nello stesso istante della fine (stesso istante nel registro del
    grezzo, al centesimo: es. Congelamento finito a 279,0 s e scelta letta a 279,0 s; nella traccia del simulatore la
    lettura e' a 278,999999 s e l'allerta la vede) -> ('QE6', 'QE8'): dal grezzo non si sa se Home Assistant l'ha letta
    prima o dopo la fine (decisioni 7 e 10: «stesso istante»), valgono tutte e due le domande (_finali_varianti: il caso
    e' giusto se lo e' con una delle due). Prima del giro 15 lo stesso istante era solo QE6. Con QE6 = QE8 non cambia
    nulla."""
    if c['src'] != 'press' or F is None:
        return 'QE8'
    r = F.lettura(c['t_c'], c['c'])
    if r is None or r < t_e - 1e-6:
        return 'QE8'
    if r <= t_e + 1e-6:
        return ('QE6', 'QE8')
    return 'QE6'


def _finali_varianti(c, base_finali, F=None):
    """Velocita' finali ammesse con una scelta (_finali_scelta): una variante, due con la lettura nello stesso istante
    della fine di un Congelamento/Δ Temp. con la fascia finita durante l'allerta (QE6 e QE8, _qe6)."""
    t_e = _tempi(c)[3]
    doppia = (c['A'] in ('CONG', 'DELTA') and t_e is not None and c.get('src') == 'press'
              and isinstance(_qe6(c, F, t_e), tuple))
    return [_finali_scelta(c, base_finali, F, 0)] + ([_finali_scelta(c, base_finali, F, 1)] if doppia else [])


def _finali_scelta(c, base_finali, F=None, bordo=0):
    """Velocita' finali ammesse con una scelta (E_SCELTA), con le etichette (bordo: quale domanda di _qe6 nello stesso
    istante della fine, 0 = QE6, 1 = QE8)."""
    A, L, cc, t_c = c['A'], c['L'], c['c'], c['t_c']
    E_out = c['f_off'] + DE.T_USCITA
    t_on, t_a, t_off, t_e = _tempi(c)
    ok = {f: [] for f in base_finali}
    durante = A != 'NESSUNA' and t_a - 1e-9 <= t_c <= t_e + 1e-9
    cd_uscita = A in ('CONG', 'DELTA') and t_a < c['f_off'] < t_e     # uscita rimandata a fine allerta
    pdr_uscita = A == 'PDR' and t_a < c['f_off'] < t_e
    if abs(t_c - E_out) <= L + 1.0:
        ok.setdefault(cc, [])
    if t_c > E_out + 1e-9:
        if A == 'NESSUNA' or t_e < t_c - 1e-9:
            ok.setdefault(cc, [])            # B6: la VMC resta alla velocita' scelta
        elif cd_uscita and durante:
            q = _qe6(c, F, t_e)
            q = q[bordo] if isinstance(q, tuple) else q
            ok.setdefault(0, [])
            if cc != 0:
                ok[0] = ok[0] + [S.lettura(q, 'A')]         # decide il Calendario: lettura A di QE6/QE8
            ok.setdefault(cc, [q])
        elif A in ('CO2', 'UMID'):
            ok.setdefault(cc, [])
            ok.setdefault(0, [])             # Velocita' 0 / velocita' di avvio: decisione 1, A21
        else:
            ok.setdefault(cc, [])
            ok.setdefault(0, [])             # C6/F6: Velocita' 0 «NON CAMBIA NULLA» (VMC ferma dopo l'uscita)
    elif cd_uscita and durante and not (c['src'] == 'card_u' and t_e - M.DEC - 1e-9 <= t_c):
        q = _qe6(c, F, t_e)
        q = q[bordo] if isinstance(q, tuple) else q
        for f in ok:
            if f != cc:
                ok[f] = ok[f] + [S.lettura(q, 'A')]         # decide il Calendario: lettura A di QE6/QE8
        ok.setdefault(cc, [q])
    elif cd_uscita and durante:
        ok[cc] = []                          # decisione 7, conferma C1: tasto nello stesso decimo del ripristino
    elif pdr_uscita and durante and cc != 0:
        # QE4 con una velocita' scelta durante il Lim. Δ PdR: a fine PdR la velocita' scelta (letture B e C) o la
        # Velocita' 0 della fascia finita (lettura A). Giro 15 (g15-mce, rapporto g14-e par. 6.2): qui la tolleranza
        # E_SCELTA «entro la latenza della VMC» non vale (l'etichetta di QE4 la sostituisce, voluto): l'uscita non aspetta
        # la fine del Lim. Δ PdR (A25 N.B.: solo Congelamento e Δ Temp.) e una scelta dall'App conta da quando e' fatta
        # (QC4 A): fatta prima dell'uscita e' «PRIMA DELL'USCITA» (F6, QE4). Con la tolleranza intera i 501 grezzi del
        # codice di prima del giro 14 con la lettura B (scelta nell'ultimo secondo prima dell'uscita, difetto corretto
        # da g14-e) diventerebbero giusti. Vale solo lo stesso istante dell'uscita (stesso decimo, decisioni 7 e 10,
        # conferma C1: ne' prima ne' dopo l'uscita): tutte e due le letture (43 di quei 501, scelta a f_off + 3 s)
        if abs(t_c - E_out) >= M.DEC - 1e-9:
            ok[cc] = [S.lettura('QE4', 'B', 'C')]
        if 0 in ok:
            ok[0] = ok[0] + [S.lettura('QE4', 'A')]
    if t_e is not None and abs(t_c - t_e) <= L + 1.0 and t_c > E_out - 1.0:
        ok.setdefault(cc, [])                # decisione 7: tasto nello stesso istante del ripristino
    return ok


def _orologio(grezzo):
    t0 = grezzo.get('t0')
    if t0 is None:
        return None
    import zoneinfo
    d = _dt.datetime.fromtimestamp(DE.inizio_orologio() + t0, zoneinfo.ZoneInfo('Europe/Rome'))
    if (d.hour, d.minute, d.second) != DE.T0_ORA:
        return f'OROLOGIO: t0 alle {d:%H:%M:%S} invece delle {DE.T0_ORA[0]:02d}:{DE.T0_ORA[1]:02d}:{DE.T0_ORA[2]:02d}'
    return None


def valuta(c, grezzo):
    if grezzo.get('error'):
        return dict(esito='sbagliato', motivi=['ERR: errore dello scenario: ' + str(grezzo['error'])[-300:]],
                    istanti_diversi=-1)
    F = M.Fatti(grezzo, c['s0'])
    motivi = []
    m = _orologio(grezzo)
    if m:
        motivi.append(m)
    if F.v0 != c['s0']:
        motivi.append(f'PREP: VMC a {F.v0} all\'inizio invece di {c["s0"]}')
    if c['cal'] == 'OFF':
        if c['A'] == 'NESSUNA':
            a = M.Alt('calendario spento')
            a.finale = c['s0']
            alts = [a]
        else:
            ca = dict(classe='A', A=c['A'], s0=c['s0'], avvio=c['avvio'], L=c['L'], t_on=c['t_on'], t_off=c['t_off'],
                      src=None, c=None, t_c=None, end=c['end'])
            alts = M.prevedi(ca, F)
        for a in alts:
            a.regola('E_OFF')
    else:
        alts = _letture(c)
        alts += [r for r in (_rilassa(a) for a in alts) if r is not None]
    fino = c['end'] if c.get('src') is None else c['t_c'] - 0.15
    prove = []
    varianti = None if c.get('src') is None else _finali_varianti(c, {x.finale for x in alts}, F)
    for a in alts:
        diff = M.confronta(a, F, fino)
        for fin in (varianti or [None]):
            if fin is None:
                fin_ok = F.finale == a.finale
                amb = list(a.amb)
            else:
                fin_ok = F.finale in fin
                amb = list(a.amb) + (fin.get(F.finale) or [])
            # etichette -> scelte (modello_scelte.giudica): rimaste (domande senza scelta), respinte (letture non scelte)
            rim, resp = S.giudica(amb)
            prove.append((len(diff) + (0 if fin_ok else 1000), len(resp), len(rim), a, diff, fin_ok, rim, resp))
            if not diff and fin_ok and not rim and not resp and not motivi:
                return dict(esito='giusto', motivi=[], istanti_diversi=0)
    if c['cal'] == 'OFF' and not motivi:
        for a in alts:
            r = M.rilassa(a)
            if r is not None and not M.confronta(r, F, fino) and F.finale == r.finale and S.accettata(r.amb)[0]:
                return dict(esito='giusto', motivi=[], istanti_diversi=0)
    prove.sort(key=lambda x: (x[0], x[1], x[2]))
    punti, n_resp, _, a, diff, fin_ok, rim, resp = prove[0]
    tr = 'modello: ' + '; '.join(f'{x.lo:.2f}-{x.hi:.2f}->{x.v}' for x in sorted(a.tr, key=lambda x: x.lo))
    if punti == 0 and not motivi:
        if not n_resp:
            return dict(esito='da_decidere', motivi=[f'{q}: lettura {a.nome}' for q in rim] + [tr], istanti_diversi=0)
        # il codice segue solo letture non scelte (modello_scelte.SCELTE)
        return dict(esito='sbagliato', motivi=[S.motivo(d, x, a.nome) for d, x in resp] + [tr], istanti_diversi=0)
    if not fin_ok:
        att = sorted({x[3].finale for x in prove}) if c.get('src') is None else sorted(_finali_scelta(c, {x.finale for x in alts}, F))
        motivi.append(f'FIN: velocita\' finale {F.finale}, ammesse {att} ({a.nome})')
    if diff:
        motivi.append(f'IST: {len(diff)} istanti diversi da {a.nome}, primo a {diff[0][0]:.1f} s (VMC a {diff[0][1]}, '
                      f'ammesse {sorted(M.permessi(a, F.v0, diff[0][0], getattr(a, "_arr", None)))})')
    motivi.append('modello: ' + '; '.join(f'{x.lo:.2f}-{x.hi:.2f}->{x.v}' for x in sorted(a.tr, key=lambda x: x.lo)))
    return dict(esito='sbagliato', motivi=motivi, istanti_diversi=len(diff))
