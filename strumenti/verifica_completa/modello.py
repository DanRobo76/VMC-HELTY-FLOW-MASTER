"""Modello eseguibile del Foglio Logiche (25-11-2026) con le 14 decisioni del proprietario (16-12-2026) - Classe A.

Scritto SOLO dai riferimenti (incarico-mod, regola di indipendenza): Foglio Logiche (celle A3, A4, A21, A27, A28,
C6-G13), le 14 decisioni (REGOLE.md), voce 17 del Pannello Informazioni, README, descrizioni delle release 10.3.12-14.
Nessuna riga del codice dell'automazione (package o motore nativo) e' stata letta.

Cosa fa: dato un caso della Classe A (una allerta, una velocita' di partenza s0, al massimo una scelta) e i FATTI
osservati che non dipendono dalle logiche (istanti in cui la VMC finta riceve ed esegue i comandi, letture della
velocita' di Home Assistant nel campo raw), prevede la velocita' della VMC a ogni istante come una sequenza di
TRANSIZIONI con una finestra [lo, hi] (istanti in cui il cambio puo' avvenire) e la velocita' finale. Dove il Foglio
ammette piu' risposte (per esempio una scelta dall'App che dura meno di 1 s, A27 N.B.) il modello restituisce piu'
ALTERNATIVE; dove il Foglio non basta a dare una sola risposta l'alternativa porta un'etichetta di ambiguita' (amb):
il caso diventa «da_decidere» (vedi decisioni.md).

Giro 2 (16-12-2026): i punti da decidere Q1-Q13 sono chiusi con le PROPOSTE RACCOMANDATE del 16-12-2026 (punti
1-10, conferme C1 e C3), DA CONFERMARE DA VUBY: la storia delle decisioni e' in decisioni.md (stessa cartella). Dove
la proposta lascia il codice com'e' (punti 2, 3, 4 per il ritorno prima della memorizzazione, 6, 9, 10, C1, C3) la
sua lettura e' ammessa senza etichetta (giusto); dove la proposta cambia il codice (punti 1, 4 per il ritorno dopo
la memorizzazione o assente, 5, 7, 8) l'alternativa che il codice faceva non e' piu' nel modello (sbagliato finche'
il codice non e' corretto). Restano due etichette, per punti NON decisi e
senza casi nel controllo completo del 16-12-2026: Q2 e Q11 per le velocita' che non sono ne' la Velocita' 0 con
Inquinanti/Umidita' (punto 8) ne' la velocita' dell'allerta (punto 9).

Ogni regola porta accanto la cella o la decisione (R_* in REGOLE).
"""
from __future__ import annotations

import copy

# --------------------------------------------------------------------------------------------- costanti del Foglio
# TIMING delle celle (C6-G6, C7-G13, A21): avvio, fine, memorizzazione/ritorno dopo una scelta durante l'allerta
T_ON = {'CONG': 0.0, 'DELTA': 4.0, 'CO2': 8.0, 'VOC': 8.0, 'PDR': 16.0, 'UMID': 28.0, 'NESSUNA': 0.0}
T_OFF = {'CONG': 0.0, 'DELTA': 4.0, 'CO2': 8.0, 'VOC': 8.0, 'PDR': 16.0, 'UMID': 28.0, 'NESSUNA': 0.0}
T_RIT = {'CONG': 0.0, 'DELTA': 4.0, 'PDR': 16.0}       # C6/A31 subito; D7-D13 4 s; F7-F13 16 s (ritorno alla vel. allerta)
T_RIAVVIO = {'CO2': 8.0, 'VOC': 8.0, 'UMID': 4.0}        # A27 (Inquinanti 8 s), A21 (Umidita' partita da 0: 4 s)

# Tolleranze dichiarate (fatti dell'ambiente, non del codice)
TOL = 0.12      # comando dopo un TIMING: il registro della VMC finta e' al centesimo, gli istanti dello scenario al decimo
RL = 1.15       # A27 N.B.: dopo ogni comando dell'automazione la velocita' si legge ogni secondo (+0,15 s di scarto)
RS = 5.15       # A27 N.B.: Home Assistant legge la velocita' ogni 5 secondi (+0,15 s di scarto)
MAX_ATT = 12.0  # A27 N.B.: allo scadere di un'attesa si aspetta il comando ancora in viaggio, al massimo 12 secondi
EPS = 0.02      # arrotondamento degli istanti del registro (0,01 s)
DEC = 0.1       # decisioni 7 e 10: «stesso istante» = stesso decimo di secondo dell'orologio di Home Assistant (le ore
                # delle scelte e dei comandi sono al decimo); gli istanti della griglia cadono sul bordo fra due decimi
                # (lo scenario parte a ...,05 s dell'orologio), quindi una scelta 0,1 s prima di un comando puo' avere
                # il suo stesso decimo

REGOLE = {
    'R_C7': ('C6, C7-C13, A3', 'Congelamento: Velocita\' 0 - TIMING 0; a fine allerta ripristino della velocita\' in uso'),
    'R_C6_scelta': ('C6, A31', 'Congelamento: scelta durante l\'allerta -> subito Velocita\' 0, a fine allerta la velocita\' '
                    'scelta; Velocita\' 0 non cambia nulla'),
    'R_D7': ('D6, D7-D13, A4', 'Δ Temp.: Velocita\' 1 - TIMING 4; a fine allerta (TIMING 4) ripristino'),
    'R_D6_scelta': ('D6, D7-D13', 'Δ Temp.: velocita\' cambiata memorizzata dopo 4 s e impostata a fine allerta, intanto '
                    'la VMC torna a Velocita\' 1; la Velocita\' 1 non cambia la memoria; se l\'allerta finisce prima '
                    'della memorizzazione resta la velocita\' scelta'),
    'R_E7': ('E6, E7-E13, A28', 'Inquinanti: TIMING 8; da Velocita\' 0 Velocita\' 1 [NOTA 1], altrimenti la velocita\' in '
             'uso; a fine allerta (TIMING 8) ritorno della Velocita\' 0 se partita da 0'),
    'R_E6_scelta': ('E6, A27, A28', 'Inquinanti: velocita\' cambiata memorizzata (8 s) e mantenuta a fine allerta; '
                    'Velocita\' 0 -> riavvio a Velocita\' 1 dopo 8 s e a fine allerta Velocita\' 0 (decisione 1)'),
    'R_F7': ('F6, F7-F13', 'Lim. Δ PdR: Velocita\' 0 - TIMING 16; a fine allerta ripristino - TIMING 16'),
    'R_F6_scelta': ('F6, F7-F13', 'Lim. Δ PdR: scelta durante l\'allerta -> la VMC torna a Velocita\' 0 (TIMING 16) e la '
                    'velocita\' scelta e\' ripristinata a fine allerta; Velocita\' 0 non cambia nulla'),
    'R_G7': ('G6, G7-G13, A21', 'Umidita\': TIMING 28; da Velocita\' 0 alla [Set Velocita\' Umidita\' di Avvio] (0: resta '
             'ferma); gia\' in moto: la velocita\' in uso; fine (TIMING 28): Velocita\' 0 se avviata da 0'),
    'R_A21_scelta': ('A21, G7-G13, voce 17', 'Umidita\': velocita\' cambiata memorizzata dopo 4 s e mantenuta; partita da '
                     '0: la velocita\' di avvio non cambia nulla, Velocita\' 0 -> di nuovo alla velocita\' di avvio dopo '
                     '4 s e a fine Umidita\' Velocita\' 0; gia\' in moto: Velocita\' 0 memorizzata'),
    'R_A27_attesa': ('A27 N.B.', 'velocita\' scelta negli ultimi secondi di un\'attesa: vale anche se non ancora letta; '
                     'allo scadere si aspetta il comando ancora in viaggio (max 12 s)'),
    'R_A27_viaggio': ('A27 N.B., decisione 2', 'velocita\' scelta con un comando dell\'automazione in viaggio: arrivato il '
                      'comando la scelta viene rimandata (salvo Congelamento, Δ Temp., Lim. Δ PdR: memorizzata)'),
    'R_A27_persa': ('A27 N.B., decisioni 3 e 6', 'scelta dall\'App/telecomando della VMC: persa solo se dura meno di 1 s, '
                    'se e\' la velocita\' che la VMC ha ancora o quella di un comando in viaggio'),
    'R_A28_attesa': ('A28 N.B.', 'Inquinanti: velocita\' scelta nell\'attesa della ripresa (8 s) resta, la ripresa non avviene'),
    'R_D11': ('decisione 11, A27 N.B.', 'nell\'attesa della fine: la velocita\' dell\'allerta (Δ 1, PdR 0, Umidita\' da 0 la '
              'velocita\' di avvio) non cambia nulla; un\'altra velocita\' resta'),
    'R_D7dec': ('decisione 7', 'tasto nello stesso istante del ripristino: vale il tasto (tutte le allerte)'),
    'R_nessuna': ('B6-B13', 'nessuna allerta: la VMC resta alla velocita\' scelta'),
    'R_A27_ripetizione': ('A27 (riga «OGNI COMANDO DELL\'AUTOMAZIONE VIENE RIPETUTO»)', 'la ripetizione di un comando '
                          'si interrompe quando si sceglie un\'altra velocita\': dopo la scelta nessun comando '
                          'ripetuto la sovrascrive (salvo le eccezioni scritte: Congelamento, Δ Temp., riavvio di '
                          'Inquinanti e Umidita\' da 0)'),
    'R_arrivo': ('A27, README «NESSUN EVENTO INTERROMPE UN COMANDO GIA\' AVVIATO»', 'un comando arrivato alla VMC '
                 'resta: dentro la sua finestra, dal cambio della VMC alla sua velocita\' in poi la VMC non torna '
                 'indietro senza un\'altra transizione del modello (confronta/arrivi)'),
    # proposte raccomandate del 16-12-2026 (giro 2, decisioni.md), da confermare da Vuby
    'R_P1_attesa': ('F6, F7-F13 (proposta del punto 1)', 'Lim. Δ PdR: una velocita\' scelta nell\'attesa dell\'avvio '
                    '(16 s) non fa ripartire l\'attesa: allo scadere la VMC va a Velocita\' 0 e la scelta torna a fine '
                    'allerta (come Δ Temp. e Inquinanti)'),
    'R_P23_ciclo': ('A27 N.B. (proposte dei punti 2 e 3)', 'un comando dovuto a un nuovo evento (una scelta durante il '
                    'Congelamento, la fine di un\'allerta, il riavvio degli Inquinanti, il rimando di una scelta '
                    'sovrascritta) aspetta la fine del giro di conferma del comando gia\' partito: puo\' partire fino a '
                    'circa 4 secondi dopo il suo TIMING'),
    'R_P4_ritorno': ('D6, F6 (proposta del punto 4)', 'Δ Temp. / Lim. Δ PdR: dopo una scelta la VMC torna alla '
                     'velocita\' dell\'allerta subito o al piu\' tardi quando la scelta e\' memorizzata (4 s / 16 s)'),
    'R_P5_attesa': ('A27 N.B., E7, G7 (proposta del punto 5)', 'Velocita\' 0 scelta nell\'attesa e letta all\'avvio di '
                    'Inquinanti o Umidita\': e\' la velocita\' in uso all\'avvio, niente rimando dello 0 ne\' riavvio'),
    'R_P6_vel1': ('E6 (proposta del punto 6)', 'Inquinanti partiti da Velocita\' 0: scegliere Velocita\' 1 con la VMC '
                  'gia\' a 1 non cambia nulla, a fine allerta Velocita\' 0'),
    'R_P7_cong': ('C6 (proposta del punto 7)', 'Congelamento: un tasto della finestra Telecomando premuto prima e\' la '
                  'velocita\' in uso anche se la VMC lo esegue durante (anche la Velocita\' 0: a fine allerta resta 0)'),
    'R_P8_zero': ('A27 N.B. (proposta del punto 8)', 'Velocita\' 0 nello stesso istante in cui partono Inquinanti o '
                  'Umidita\' (anche con la VMC gia\' in moto): vale come scelta subito dopo l\'avvio'),
    'R_P9_avvio': ('A27 N.B. (proposta del punto 9)', 'tasto della finestra Telecomando con la velocita\' dell\'allerta '
                   'nello stesso istante in cui l\'allerta parte: vale come velocita\' in uso, a fine allerta resta la '
                   'velocita\' del tasto (allerte con attesa d\'avvio: Δ Temp., Inquinanti, Lim. Δ PdR, Umidita\')'),
    'R_P10_riavvio': ('A27, A21 (proposta del punto 10)', 'riavvio dopo la Velocita\' 0 con il comando d\'avvio in '
                      'viaggio: contato dal tasto o dal comando d\'avvio (qualche decimo prima va bene)'),
    'R_C1_decimo': ('decisioni 2 e 7, conferma C1', '«stesso istante» = stesso decimo dell\'orologio di Home Assistant: '
                    'un tasto a meno di 0,1 s prima di un comando (avvio o fine) o del rientro del sensore vale anche '
                    'come premuto nello stesso istante'),
    'R_C3_persa': ('A27 N.B., conferma C3', 'scelta dall\'App con la stessa velocita\' di un comando dell\'automazione '
                   'ancora in viaggio quando Home Assistant la legge: puo\' andare persa'),
}


class Tr:
    """Transizione della VMC: tra lo e hi la VMC passa a v (lo == hi: istante esatto)."""
    __slots__ = ('lo', 'hi', 'v', 'ref', 'ha', 'ciclo')

    def __init__(self, lo, hi, v, ref):
        self.lo, self.hi, self.v, self.ref = float(lo), float(max(lo, hi)), int(v), ref
        self.ha = False
        self.ciclo = False  # punti 2 e 3: comando che puo' aspettare il giro di conferma del comando gia' partito

    def __repr__(self):
        return f'Tr({self.lo:.2f}..{self.hi:.2f} -> {self.v} {self.ref})'


class Alt:
    """Un'alternativa ammessa dal Foglio: transizioni, velocita' finale, regole usate, ambiguita', segnalazioni."""

    def __init__(self, nome='base'):
        self.nome = nome
        self.tr = []
        self.finale = None
        self.regole = []
        self.amb = []       # etichette di punti da decidere (decisioni.md)
        self.flag = []      # segnalazioni (es. scelta non letta che il Foglio non permette di perdere)

    def add(self, lo, hi, v, ref):
        self.tr.append(Tr(lo, hi, v, ref))
        return self

    def copia(self, nome):
        if hasattr(self, '_ord'):
            del self._ord
        a = copy.deepcopy(self)
        a.nome = nome
        return a

    def regola(self, r):
        if r not in self.regole:
            self.regole.append(r)


# --------------------------------------------------------------------------------------------- fatti dal grezzo
class Fatti:
    """Fatti osservati che non dipendono dalle logiche: comandi ricevuti dalla VMC finta (istante, velocita',
    origine), cambi di velocita' della VMC finta, letture della velocita' di Home Assistant (raw, solo i cambi)."""

    def __init__(self, grezzo, s0):
        log = grezzo.get('log', [])
        self.cmd = [(e[0], int(str(e[2])[-1]), e[3]) for e in log if e[1] == 'cmd']
        self.vel = [(e[0], int(e[2]), e[3]) for e in log if e[1] == 'speed']
        # scelte dall'App/telecomando della VMC: (istante, velocita' scelta, velocita' che la VMC aveva al tasto, nell'ordine
        # del registro della VMC finta, anche dopo un comando eseguito nello stesso istante)
        self.tasti = [(e[0], int(e[2]), int(e[4])) for e in log
                      if e[1] == 'speed' and e[3] == 'user' and len(e) > 4 and e[4] is not None]
        self.raw = []
        for t, x in grezzo.get('raw', []):
            try:
                self.raw.append((t, int(x)))
            except (TypeError, ValueError):
                pass
        seen = grezzo.get('seen') or []
        self.v0 = int(seen[0][1]) if seen else s0
        fin = (grezzo.get('snaps') or {}).get('final')
        self.finale = int(fin[0]) if fin else None
        self.t_vel = [x[0] for x in self.vel]

    def vel_a(self, t, prima=False):
        """Velocita' della VMC all'istante t (prima=True: subito prima dei cambi a t)."""
        v = self.v0
        for tt, x, _ in self.vel:
            if tt < t - 1e-9 or (not prima and abs(tt - t) <= 1e-9):
                v = x
            elif tt > t:
                break
        return v

    def prima_della_scelta(self, t_c, c):
        """Velocita' della VMC al momento della scelta c dall'App/telecomando della VMC a t_c, nell'ordine del registro
        della VMC finta: un comando dell'automazione eseguito nello stesso istante, prima del tasto, conta (la VMC aveva
        gia' la velocita' del comando). Senza la voce del tasto nel registro: la velocita' subito prima di t_c."""
        for tt, v, old in self.tasti:
            if abs(tt - t_c) <= 1e-6 and v == c:
                return old
        return self.vel_a(t_c, prima=True)

    def prossimo_cambio(self, t):
        """Primo cambio di velocita' della VMC dopo t (istante, velocita') o None."""
        for tt, x, _ in self.vel:
            if tt > t + 1e-9:
                return tt, x
        return None

    def cambio_dopo_scelta(self, t_c, c):
        """Primo cambio di velocita' dopo la scelta c dall'App/telecomando a t_c, nell'ordine del registro della VMC
        finta (anche nello stesso istante: comando dell'automazione eseguito subito dopo il tasto). Una scelta dall'App
        dopo, con la velocita' che la VMC ha gia', non e' un cambio (A27 N.B. «LA VELOCITA' CHE LA VMC HA ANCORA»: nessun
        effetto; giro «tre scelte», rapporto g2-s1: App 6, tasto 0 in viaggio, App 6 di nuovo, lettura 6 dopo il tasto)."""
        for i, (tt, x, src) in enumerate(self.vel):
            if abs(tt - t_c) <= 1e-6 and src == 'user' and x == c:
                j = i + 1
                while j < len(self.vel) and self.vel[j][2] == 'user' and self.vel[j][1] == c:
                    j += 1
                return (self.vel[j][0], self.vel[j][1]) if j < len(self.vel) else None
        return self.prossimo_cambio(t_c)

    def esecuzione_tasto(self, t_c, c):
        """Istante in cui la VMC finta esegue il tasto della finestra Telecomando premuto a t_c (comando 'user')."""
        for tt, x, src in self.vel:
            if src == 'cmd_user' and tt >= t_c - EPS and x == c:
                return tt
        return None

    def ricevuto_prima(self, t_c, t_k):
        """True se il comando del tasto (user) premuto a t_c e' arrivato alla VMC prima del comando
        dell'automazione inviato a t_k (stesso istante: ordine del registro della VMC finta)."""
        iu = ih = None
        for i, (tt, v, src) in enumerate(self.cmd):
            if iu is None and src == 'user' and abs(tt - t_c) <= 0.06:
                iu = i
            if ih is None and src == 'ha' and abs(tt - t_k) <= 0.06:
                ih = i
        return iu is not None and ih is not None and iu < ih

    def lettura(self, da, v, fino=None):
        """Prima lettura raw >= da con valore v (e <= fino), o None."""
        for t, x in self.raw:
            if t >= da - EPS and (fino is None or t <= fino + EPS):
                if x == v:
                    return t
        return None

    def comando_in_viaggio(self, t, L):
        """Velocita' dei comandi dell'automazione inviati prima di t e non ancora eseguiti a t."""
        return {v for tt, v, src in self.cmd if src == 'ha' and tt <= t + 1e-9 and tt + L > t + 1e-9}

    def letture_veloci(self):
        """Istanti delle letture ogni secondo per 7 secondi dopo ogni comando dell'automazione (A27 N.B.)."""
        out = []
        for tt, v, src in self.cmd:
            if src == 'ha':
                out.extend(tt + j for j in range(1, 8))
        return sorted(out)


# --------------------------------------------------------------------------------------------- tempi del caso
def tempi(caso):
    """Istanti dell'allerta: t_on (sensore oltre soglia), t_a (comando d'avvio = t_on + TIMING), t_off (sensore
    rientrato), t_e (comando di fine = t_off + TIMING)."""
    A = caso['A']
    t_on = caso['t_on']
    t_off = caso['t_off']
    return t_on, t_on + T_ON[A], t_off, t_off + T_OFF[A]


def fase(caso, t):
    """Fase della scelta all'istante t (stesso istante di un comando dell'automazione = dopo, decisioni 2 e 7)."""
    if caso['A'] == 'NESSUNA':
        return 'nessuna'
    t_on, t_a, t_off, t_e = tempi(caso)
    if t < t_on - 1e-9:
        return 'prima'
    if t < t_a - 1e-9:
        return 'attesa_avvio'
    if t < t_off - 1e-9:
        return 'durante'
    if t < t_e - 1e-9:
        return 'attesa_fine'
    return 'dopo'


def imposta(A, u, avvio):
    """Velocita' che l'allerta porta, con la velocita' in uso u all'avvio (C7-G13)."""
    if A in ('CONG', 'PDR'):
        return 0
    if A == 'DELTA':
        return 1
    if A in ('CO2', 'VOC'):
        return 1 if u == 0 else u        # E7 [NOTA 1], E8-E13
    if A == 'UMID':
        return avvio if u == 0 else u    # G7 (avvio, anche 0: resta ferma), G8-G13 / A21 «MEMORIZZA SUBITO»
    return u


def propria(A, u, avvio):
    """Velocita' dell'allerta che, scelta durante l'allerta o nell'attesa della fine, non cambia nulla (C6/F6 0,
    D6 1, A21 velocita' di avvio con l'Umidita' partita da 0; decisione 11)."""
    if A in ('CONG', 'PDR'):
        return 0
    if A == 'DELTA':
        return 1
    if A == 'UMID' and u == 0:
        return avvio
    return None


REF_AVVIO = {'CONG': 'R_C7', 'DELTA': 'R_D7', 'CO2': 'R_E7', 'VOC': 'R_E7', 'PDR': 'R_F7', 'UMID': 'R_G7'}
REF_SCELTA = {'CONG': 'R_C6_scelta', 'DELTA': 'R_D6_scelta', 'CO2': 'R_E6_scelta', 'VOC': 'R_E6_scelta',
              'PDR': 'R_F6_scelta', 'UMID': 'R_A21_scelta'}


# --------------------------------------------------------------------------------------------- previsione
def prevedi(caso, F):
    """Alternative ammesse (lista di Alt) per il caso, con i fatti F (Fatti)."""
    A = caso['A']
    L = caso['L']
    src, c, t_c = caso.get('src'), caso.get('c'), caso.get('t_c')
    if A == 'NESSUNA':
        return _nessuna(caso, F)
    if src is None:
        return _base(caso, F)
    if src == 'press':
        return _press(caso, F, c, t_c)
    # tasto della finestra Telecomando: Home Assistant lo conosce subito (voce 17 «CHE HOME ASSISTANT VEDE SUBITO»)
    x_c = F.esecuzione_tasto(t_c, c)
    if x_c is None:
        x_c = t_c + L
    t_seen = F.lettura(x_c, c)
    k_hi = t_seen if t_seen is not None else x_c + RS
    ov = None
    # stesso istante di un comando dell'automazione, tasto arrivato prima: il comando lo sovrascrive (decisioni 2, 7)
    for tt, v, s in F.cmd:
        if s == 'ha' and abs(tt - t_c) < 0.06 and F.ricevuto_prima(t_c, tt) and v != c:
            ov = (tt + L, v)
            break
    alts = _scelta(caso, F, 'card_u', c, t_c, x_c, t_c, k_hi, ov)
    t_on, t_a, t_off, t_e = tempi(caso)
    v_all = imposta(A, caso['s0'], caso.get('avvio', 2))
    if T_ON[A] > 0 and abs(t_c - t_a) < 1e-6:
        # tasto nello stesso istante del comando d'avvio (allerte con attesa d'avvio)
        if c == v_all and c != caso['s0']:
            # punto 9 (proposta B): la velocita' dell'allerta premuta nello stesso istante in cui l'allerta parte vale
            # come velocita' in uso: a fine allerta resta la velocita' del tasto (lettura «dopo» non piu' ammessa)
            alts = []
            for b in _con_uso(caso, F, c, x_c, 'card_u'):
                b.regola('R_P9_avvio')
                b.nome += '+punto9'
                alts.append(b)
        elif not (c == 0 and A in ('CO2', 'VOC', 'UMID')):
            # Q11 (NON deciso, nessun caso nel controllo completo del 16-12-2026): le altre velocita'. Le decisioni 2
            # e 7 dicono «vale il tasto» (dopo l'avvio, lettura principale); lettura alternativa: scelta prima
            # dell'avvio (velocita' in uso, partenza calcolata da c)
            for b in _con_uso(caso, F, c, x_c, 'card_u'):
                b.amb.append('Q11')
                b.nome += '+Q11'
                alts.append(b)
        # Velocita' 0 con Inquinanti/Umidita' (decisione 2, punto 8 proposta A, anche con la VMC gia' in moto): vale
        # come scelta subito dopo l'avvio, solo la lettura principale
    if t_a - DEC - EPS <= t_c < t_a - EPS and not (T_ON[A] > 0 and c == v_all):
        # conferma C1 (decisioni 2 e 7: «stesso istante» = stesso decimo dell'orologio di Home Assistant): un tasto
        # 0,1 s prima del comando d'avvio (Congelamento: del suo comando a 0) puo' essere nel suo stesso decimo e
        # valere anche come premuto nello stesso istante, cioe' subito dopo l'avvio (lettura principale delle
        # decisioni 2 e 7 e del punto 8). Non per la velocita' dell'allerta con attesa d'avvio: nello stesso istante
        # vale come velocita' in uso (punto 9), che e' gia' la lettura principale qui. Congelamento: anche la
        # Velocita' 0 (il punto 9 vale per le allerte con attesa d'avvio; il codice tratta lo 0 nello stesso istante
        # del Congelamento come premuto durante: «non cambia nulla»)
        ov_a = None
        for tt, v, s in F.cmd:
            if s == 'ha' and abs(tt - t_a) < 0.06 and F.ricevuto_prima(t_c, tt) and v != c:
                ov_a = (tt + L, v)
                break
        for b in _durante(caso, F, 'card_u', c, t_c, x_c, t_c, k_hi, ov_a):
            b.nome += '+stesso_decimo_avvio'
            b.regola('R_C1_decimo')
            alts.append(b)
    if t_off - DEC - EPS <= t_c < t_off - EPS < t_e - DEC - EPS:
        # conferma C1 anche per il rientro del sensore (giro 1, g1-pic: nel codice il tasto nello stesso decimo del
        # rientro e' scelto nell'attesa della fine, A28 N.B.): il tasto 0,1 s prima del rientro vale anche come premuto
        # nell'attesa della fine (es. Velocita' 1 con gli Inquinanti partiti da 0: resta, A28 N.B.)
        for b in _attesa_fine(caso, F, 'card_u', c, t_c, x_c, t_c, k_hi, ov):
            b.nome += '+stesso_decimo_rientro'
            b.regola('R_C1_decimo')
            alts.append(b)
    if t_e - DEC - EPS <= t_c < t_e - EPS:
        # decisione 7, A27 N.B. «UN TASTO DELLA FINESTRA TELECOMANDO PREMUTO NELLO STESSO ISTANTE IN CUI PARTE IL
        # RIPRISTINO DI FINE ALLERTA INVECE VALE, PER TUTTE LE ALLERTE E ANCHE CON LA VELOCITA' DELL'ALLERTA»: lo stesso
        # istante e' lo stesso decimo dell'orologio di Home Assistant (DEC); il tasto 0,1 s prima del comando di fine
        # puo' essere nel suo stesso decimo: oltre alla scelta nell'attesa della fine (decisione 11) vale anche la
        # lettura «nello stesso istante» (giro 1, g1-pic); conferma C1 anche per il Congelamento (fine senza attesa:
        # tasto 0,1 s prima del ripristino, giro 2)
        ov2 = None
        for tt, v, s in F.cmd:
            if s == 'ha' and abs(tt - t_e) < 0.06 and v != c:
                ov2 = (tt + L, v)
                break
        for b in _dopo(caso, F, 'card_u', c, t_c, x_c, t_c, k_hi, ov2):
            b.nome += '+stesso_decimo'
            b.regola('R_C1_decimo')
            alts.append(b)
    # punto 7 (proposta A, C6): un tasto premuto prima del Congelamento ed eseguito durante e' la velocita' in uso
    # (anche la Velocita' 0: a fine allerta resta 0); la lettura «scelta durante» (ex Q5) non e' piu' ammessa, salvo
    # nello stesso decimo del comando del Congelamento (conferma C1, sopra)
    if A == 'CONG' and t_c < caso['t_on'] - 1e-9 and x_c >= caso['t_on'] - EPS:
        for b in alts:
            b.regola('R_P7_cong')
    return alts


def _press(caso, F, c, t_c):
    """Scelta dall'App Air Guard o dal telecomando della VMC: la VMC cambia subito; Home Assistant la vede alla prima
    lettura che la mostra (campo raw); se un comando dell'automazione in viaggio la sovrascrive prima della lettura
    puo' andare persa solo nei casi di A27 N.B. (meno di 1 s; la velocita' che la VMC ha ancora; decisione 3: la
    velocita' di un comando in viaggio)."""
    A, L = caso['A'], caso['L']
    # velocita' che la VMC ha al tasto nell'ordine del registro (giro 1, g1-pic): un comando dell'automazione eseguito
    # nello stesso istante e prima del tasto ha gia' cambiato la VMC, e il tasto la riporta alla velocita' di prima;
    # non e' «la velocita' che la VMC ha ancora» senza effetto, ma una scelta che la VMC esegue (e che puo' andare
    # persa se Home Assistant non la legge: A27 N.B., ramo 'persa' qui sotto)
    prima = F.prima_della_scelta(t_c, c)
    if prima == c:
        alts = _base(caso, F)          # A27 N.B.: «SE SI SCEGLIE LA VELOCITA' CHE LA VMC HA ANCORA» -> nessun effetto
        for a in alts:
            a.regola('R_A27_persa')
            a.nome = 'scelta_uguale'
        return alts
    pc = F.cambio_dopo_scelta(t_c, c)
    t_fine = pc[0] if pc else caso['end']
    nv = pc[1] if pc else None
    dur = t_fine - t_c
    t_vis = F.lettura(t_c, c, fino=t_fine)
    # sovrascritta da un comando dell'automazione gia' partito (in viaggio a t_c)?
    ov = None
    if pc is not None:
        for tt, v, s in F.cmd:
            if s == 'ha' and tt <= t_c + 1e-9 and abs(tt + L - t_fine) <= EPS and v == nv:
                ov = (t_fine, nv)
    vista_ha = F.v0
    for t, x in F.raw:
        if t < t_c - 1e-9:
            vista_ha = x
    in_viaggio = F.comando_in_viaggio(t_c, L)
    _, t_a, _, t_e = tempi(caso)
    certe = [x for x in F.letture_veloci() if t_c + 0.1 < x < t_fine - 0.1]
    for x, T in ((t_a, T_ON[A]), (t_e, T_OFF[A])):
        if T > 0 and t_c + 0.05 < x < t_fine - 0.05:
            certe.append(x)
    # conferma C3 (A27 N.B. «O LA STESSA VELOCITA' DI UN COMANDO DELL'AUTOMAZIONE ANCORA IN VIAGGIO»): anche un comando
    # partito dopo la scelta e ancora in viaggio quando Home Assistant legge la velocita' (es. il comando 0 del
    # Congelamento con la VMC lenta): Home Assistant non distingue la scelta dal suo comando, la scelta puo' andare persa
    in_viaggio_let = F.comando_in_viaggio(t_vis, L) if t_vis is not None else set()
    persa_ok = (dur < RL or c in in_viaggio or c in in_viaggio_let or c == vista_ha or (dur < RS and not certe))
    alts = []
    if t_vis is not None:
        alts += _scelta(caso, F, 'press', c, t_c, t_c, t_vis, t_vis, ov)
    if t_vis is None or persa_ok:
        for a in _base(caso, F):
            a.nome = 'persa'
            a.regola('R_A27_persa')
            if c in in_viaggio_let and not (dur < RL or c in in_viaggio or c == vista_ha or (dur < RS and not certe)):
                a.regola('R_C3_persa')
            a.add(t_c, t_c, c, 'scelta App persa')
            if ov is not None:
                a.add(ov[0], ov[0], ov[1], 'comando in viaggio (sovrascrive)')
            elif pc is not None and _da_comando(F, pc[0]) and nv in permessi(a, F.v0, t_c - 0.01):
                # la ripetizione del comando non ancora confermato (A27 «RIPETUTO OGNI 4-5 SECONDI FINCHE' LA VMC
                # NON LO ESEGUE») riporta la VMC alla velocita' attesa: la scelta non vista e' persa
                a.add(pc[0], pc[0], nv, 'ripetizione del comando (sovrascrive)')
            if hasattr(a, '_ord'):
                del a._ord
            if not persa_ok:
                a.flag.append(f'LET: scelta {c} dall\'App a {t_c:.2f} (VMC a {c} per {dur:.2f} s) mai letta')
            alts.append(a)
    return alts


def _da_comando(F, t):
    """True se il cambio di velocita' della VMC all'istante t e' l'esecuzione di un comando dell'automazione."""
    return any(abs(tt - t) <= EPS and src == 'cmd_ha' for tt, _, src in F.vel)


def _nessuna(caso, F):
    a = Alt('nessuna')
    a.regola('R_nessuna')
    s0, c = caso['s0'], caso.get('c')
    if caso.get('src') is None:
        a.finale = s0
        return [a]
    t_c = caso['t_c']
    if caso['src'] == 'press':
        if F.prima_della_scelta(t_c, c) != c:
            a.add(t_c, t_c, c, 'scelta App')
        a.finale = c
    else:
        x_c = F.esecuzione_tasto(t_c, c) or t_c + caso['L']
        a.add(x_c, x_c, c, 'tasto')
        a.finale = c
    return [a]


def _fine(A, u, avvio):
    """Velocita' di fine allerta senza scelte: Inquinanti/Umidita' partiti da 0 tornano a 0 (A28, A21); le altre
    ripristinano la velocita' in uso (C6, D6, F6; Inquinanti e Umidita' gia' in moto: la velocita' in uso)."""
    if A in ('CO2', 'VOC', 'UMID') and u == 0:
        return 0
    return u


def _ha(a, lo, hi, v, ref, ciclo=False):
    """Transizione dovuta a un comando dell'automazione (finestra del comando + tempo della VMC). ciclo=True: comando
    dovuto a un nuovo evento che puo' aspettare la fine del giro di conferma del comando gia' partito (proposte dei
    punti 2 e 3, R_P23_ciclo: scelta durante il Congelamento, fine di un'allerta, riavvio degli Inquinanti, rimando di
    una scelta sovrascritta)."""
    a.add(lo, hi, v, ref)
    a.tr[-1].ha = True
    a.tr[-1].ciclo = ciclo
    return a


def _base(caso, F, u=None, nome='base', hi_avvio=None):
    """Allerta senza scelte, con la velocita' in uso u (s0 se None)."""
    A, s0, L, av = caso['A'], caso['s0'], caso['L'], caso.get('avvio', 2)
    t_on, t_a, t_off, t_e = tempi(caso)
    u = s0 if u is None else u
    a = Alt(nome)
    a.regola(REF_AVVIO[A])
    imp = imposta(A, u, av)
    if imp != u:
        _ha(a, t_a + L, (hi_avvio or t_a + TOL) + L, imp, f'avvio {A}')
    r = _fine(A, u, av)
    if r != imp:
        _ha(a, t_e + L, t_e + TOL + L, r, f'fine {A}', ciclo=True)
    a.finale = r
    # ex Q1 (Umidita' con la velocita' in uso uguale alla velocita' di avvio): resta la lettura «gia' in moto» (G8-G13,
    # A21 «MEMORIZZA SUBITO LA VELOCITA' IN USO»), proposta del giro 2: a fine Umidita' la velocita' in uso
    return [a]


def _scelta(caso, F, src, c, t_c, x_c, k_lo, k_hi, ov):
    """Scelta efficace: src, velocita' c, istante del tasto t_c, istante in cui la VMC passa a c (x_c), finestra in
    cui Home Assistant la conosce [k_lo, k_hi], ov = (istante, velocita') del comando in viaggio che la sovrascrive."""
    ph = fase(caso, t_c)
    if ph in ('prima', 'attesa_avvio'):
        return _con_uso(caso, F, c, x_c, src)
    if ph == 'durante':
        return _durante(caso, F, src, c, t_c, x_c, k_lo, k_hi, ov)
    if ph == 'attesa_fine':
        return _attesa_fine(caso, F, src, c, t_c, x_c, k_lo, k_hi, ov)
    return _dopo(caso, F, src, c, t_c, x_c, k_lo, k_hi, ov)


# ex Q10 (scelta nell'attesa d'avvio): la scelta e' la velocita' in uso all'avvio (A27 N.B. «ALLO SCADERE DELL'ATTESA LA
# VELOCITA' VIENE RILETTA», _con_uso). Le letture alternative (Lim. Δ PdR / Δ Temp.: l'attesa riparte dalla scelta;
# Inquinanti / Umidita': la Velocita' 0 letta all'avvio vale anche come scelta durante l'allerta, con rimando e
# riavvio) non sono piu' ammesse: proposte A dei punti 1 e 5 (R_P1_attesa, R_P5_attesa).


def _hi_attesa(t, x_c, src):
    """Fine della finestra di un comando allo scadere di un'attesa: se il tasto della finestra Telecomando e' ancora
    in viaggio si aspetta che la VMC lo esegua e lo si rilegge (A27 N.B., max 12 s)."""
    if src == 'card_u' and x_c > t:
        return min(t + MAX_ATT, x_c + RS) + TOL
    return t + TOL


def _rimando(a, ov, k_hi, c, L, ref='rimando della scelta (A27 N.B.)'):
    """La scelta sovrascritta da un comando in viaggio viene rimandata quando il comando e' arrivato (A27 N.B.):
    Home Assistant lo sa alla lettura veloce dopo l'esecuzione (RL). Punto 2 (proposta B, ex Q12): il rimando puo'
    anche aspettare la fine del giro di conferma del comando arrivato (ciclo, R_P23_ciclo)."""
    a.add(ov[0], ov[0], ov[1], 'comando in viaggio (sovrascrive)')
    t0 = max(ov[0], k_hi)
    _ha(a, ov[0], t0 + RL + TOL + L, c, ref, ciclo=True)
    a.regola('R_A27_viaggio')


def _rimando_d2(a, ov, k_hi, L, t_a):
    """Decisione 2 (Velocita' 0 nello stesso istante dell'avvio di Inquinanti/Umidita'): lo 0 vale e viene rimandato.
    Tempi approvati con la decisione (esempio del punto 2: comando d'avvio a 11,95 s, rimando a 19,95 s): il rimando
    puo' partire da quando il comando e' arrivato (A27 N.B.) fino a 8 s dopo il comando d'avvio. Restituisce la
    finestra in cui Home Assistant vede la VMC di nuovo a 0."""
    a.add(ov[0], ov[0], ov[1], 'comando d\'avvio in viaggio (sovrascrive)')
    hi = max(t_a + 8.0, max(ov[0], k_hi) + RL) + TOL
    _ha(a, ov[0], hi + L, 0, 'rimando dello 0 (decisione 2)', ciclo=True)
    a.regola('R_A27_viaggio')
    return ov[0], hi + L + RL


def _con_uso(caso, F, u, x_c, src, hi_avvio=None):
    """Scelta u prima dell'avvio (anche negli ultimi secondi dell'attesa d'avvio, A27 N.B.): e' la velocita' in uso."""
    A, L = caso['A'], caso['L']
    t_on, t_a, t_off, t_e = tempi(caso)
    out = []
    hi = _hi_attesa(t_a, x_c, src)
    if hi_avvio is not None:
        hi = max(hi, hi_avvio)
    for a in _base(caso, F, u=u, nome='prima', hi_avvio=hi):
        a.regola('R_A27_attesa')
        if A == 'PDR':
            a.regola('R_P1_attesa')       # punto 1: l'attesa d'avvio non riparte con la scelta
        elif A in ('CO2', 'VOC', 'UMID') and u == 0:
            a.regola('R_P5_attesa')       # punto 5: lo 0 dell'attesa e' la velocita' in uso, senza rimando
        a.tr.insert(0, Tr(x_c, x_c, u, 'scelta prima dell\'avvio'))   # ordine causale: la scelta viene prima
        out.append(a)
    return out


def _ritorno(alts_in, caso, lo_r, hi_r, own, c, x_c, src, A):
    """Δ Temp. / Lim. Δ PdR / Congelamento: ritorno alla velocita' dell'allerta dopo la scelta e a fine allerta la
    velocita' scelta; se l'allerta finisce prima della memorizzazione resta la velocita' scelta (D6, F6).
    [lo_r, hi_r] = memorizzazione (C6/A31 subito, D7-D13 4 s, F7-F13 16 s dal momento in cui Home Assistant conosce la
    scelta). Punto 4 (proposta A, ex Q6, R_P4_ritorno): la VMC torna alla velocita' dell'allerta SUBITO O AL PIU' TARDI
    QUANDO LA SCELTA E' MEMORIZZATA: finestra del ritorno da quando Home Assistant conosce la scelta (lo_r - TIMING)
    alla memorizzazione (hi_r); un ritorno dopo la memorizzazione o nessun ritorno non sono piu' ammessi. Se la
    memorizzazione cade dopo il rientro del sensore la VMC puo' restare alla scelta o tornare subito (prima del rientro).
    Q2 (NON deciso, nessun caso nel controllo completo del 16-12-2026): «FINISCE» = rientro del sensore (t_off) o fine
    dell'attesa (t_e)? Il ritorno del Δ Temp. / Lim. Δ PdR non e' un comando che aspetta il giro di conferma (punto 3)."""
    L = caso['L']
    t_on, t_a, t_off, t_e = tempi(caso)
    lo_sub = lo_r - T_RIT[A]
    out = []
    for a in alts_in:
        def con_(hi, nome='+ritorno'):
            con = a.copia(a.nome + nome)
            _ha(con, lo_sub + L, hi + L, own, f'ritorno {A}', ciclo=(A == 'CONG'))
            _ha(con, t_e + L, _hi_attesa(t_e, x_c, src) + L, c, f'fine {A} (velocita\' scelta)', ciclo=True)
            con.finale = c
            if A in ('DELTA', 'PDR'):
                con.regola('R_P4_ritorno')
            return con
        senza = a.copia(a.nome)
        senza.finale = c
        if A == 'CONG':
            lim = t_off + 1e-9
        else:
            lim = t_off - 1e-9
        if hi_r < lim:
            out.append(con_(hi_r))
        elif lo_r >= t_off - 1e-9:
            out.append(senza)
            if lo_sub < t_off - 1e-9:
                out.append(con_(t_off, '+ritorno_subito'))
            if lo_r < t_e - 1e-9:
                q2 = a.copia(a.nome + '+Q2')
                q2.amb.append('Q2')
                _ha(q2, lo_r + L, min(hi_r, t_e) + L, own, f'ritorno {A} nell\'attesa della fine')
                _ha(q2, t_e + L, _hi_attesa(t_e, x_c, src) + L, c, f'fine {A}', ciclo=True)
                q2.finale = c
                out.append(q2)
        else:
            out += [con_(hi_r), senza]
    return out


def _durante(caso, F, src, c, t_c, x_c, k_lo, k_hi, ov):
    A, s0, L, av = caso['A'], caso['s0'], caso['L'], caso.get('avvio', 2)
    t_on, t_a, t_off, t_e = tempi(caso)
    imp = imposta(A, s0, av)
    own = propria(A, s0, av)
    a = Alt('durante')
    a.regola(REF_AVVIO[A])
    a.regola(REF_SCELTA[A])
    if imp != s0:
        _ha(a, t_a + L, t_a + TOL + L, imp, f'avvio {A}')
    a.add(x_c, x_c, c, 'scelta')
    if A in ('CONG', 'DELTA', 'PDR'):
        if c == own:
            # C6/F6 «SE SI SCEGLIE VELOCITA' 0 NON CAMBIA NULLA», D6 «SCEGLIERE VELOCITA' 1 NON CAMBIA LA MEMORIA»
            if ov is not None:
                a.add(ov[0], ov[0], ov[1], 'comando in viaggio')
            r = _fine(A, s0, av)
            if r != own:
                _ha(a, t_e + L, _hi_attesa(t_e, x_c, src) + L, r, f'fine {A}', ciclo=True)
            a.finale = r
            return [a]
        if ov is not None:
            # scelta sovrascritta dal comando dell'allerta in viaggio: memorizzata, non rimandata (README, voce 17)
            a.add(ov[0], ov[0], ov[1], 'comando dell\'allerta in viaggio')
            a.regola('R_A27_viaggio')
            if ov[1] != c:
                _ha(a, t_e + L, _hi_attesa(t_e, x_c, src) + L, c, f'fine {A} (scelta memorizzata)', ciclo=True)
            a.finale = c
            return [a]
        T = T_RIT[A]
        alts = _ritorno([a], caso, k_lo + T, k_hi + T + TOL, own, c, x_c, src, A)
        if A == 'CONG':
            # Congelamento senza attesa: scelta dall'App non ancora letta alla fine del Congelamento (README «ANCHE
            # NEGLI ULTIMI SECONDI DI UN CONGELAMENTO ... LA VMC VA ALLA VELOCITA' SCELTA»): o la rilettura la vede,
            # o il ripristino della velocita' in uso arriva e la scelta viene rimandata (A27 N.B.)
            r = _fine(A, s0, av)
            if src == 'press' and k_lo >= t_off - 1e-9 and r != c:
                b = a.copia('durante+ripristino_e_rimando')
                _ha(b, t_e + L, t_e + TOL + L, r, 'fine CONG (velocita\' in uso)', ciclo=True)
                _ha(b, t_e + L, max(t_e + L, k_hi) + RL + TOL + L, c, 'rimando della scelta (A27 N.B.)', ciclo=True)
                b.finale = c
                alts.append(b)
        return alts
    if A in ('CO2', 'VOC'):
        T = T_RIAVVIO[A]
        if c == 0:
            k_lo2, k_hi2 = k_lo, k_hi
            if ov is not None:
                # decisione 2: lo 0 premuto nello stesso istante dell'avvio vale: rimandato, poi riavvio a 1
                k_lo2, k_hi2 = _rimando_d2(a, ov, k_hi, L, t_a)
            q13 = (_q13(a, caso, F, t_c, k_hi, T, imp, 1, x_c, src, 'riavvio a Velocita\' 1 (punto 10)')
                   if ov is None else [])
            return _riavvio(a, caso, k_lo2 + T, k_hi2 + T + TOL, 1, x_c, src, 'riavvio a Velocita\' 1 (A27)') + q13
        if c == imp:
            if ov is not None:
                a.add(ov[0], ov[0], ov[1], 'comando in viaggio')
            if s0 == 0:
                # punto 6 (proposta B, ex Q4, E6 «SE DURANTE L'ALLERTA SI CAMBIA VELOCITA'»): la Velocita' 1 con la VMC
                # gia' a 1 (Inquinanti partiti da 0) non cambia nulla: a fine allerta Velocita' 0
                a.regola('R_P6_vel1')
                _ha(a, t_e + L, _hi_attesa(t_e, x_c, src) + L, 0, f'fine {A}: Velocita\' 0', ciclo=True)
                a.finale = 0
                return [a]
            a.finale = c
            return [a]
        if ov is not None:
            _rimando(a, ov, k_hi, c, L)
        a.finale = c                                   # E6 «MANTENUTA ANCHE A FINE ALLERTA»
        return [a]
    if A == 'UMID':
        T = T_RIAVVIO['UMID']
        if s0 == 0 and av != 0:
            if c == av:
                if ov is not None:
                    a.add(ov[0], ov[0], ov[1], 'comando in viaggio')
                _ha(a, t_e + L, _hi_attesa(t_e, x_c, src) + L, 0, 'fine UMID: Velocita\' 0', ciclo=True)
                a.finale = 0
                return [a]
            if c == 0:
                k_lo2, k_hi2 = k_lo, k_hi
                if ov is not None:
                    k_lo2, k_hi2 = _rimando_d2(a, ov, k_hi, L, t_a)
                q13 = _q13(a, caso, F, t_c, k_hi, T, imp, av, x_c, src,
                           'di nuovo alla velocita\' di avvio (punto 10)') if ov is None else []
                return _riavvio(a, caso, k_lo2 + T, k_hi2 + T + TOL, av, x_c, src,
                                'di nuovo alla velocita\' di avvio (A21)') + q13
            if ov is not None:
                _rimando(a, ov, k_hi, c, L)
            a.finale = c
            return [a]
        if ov is not None:
            _rimando(a, ov, k_hi, c, L)
        a.finale = c        # A21/voce 17: memorizzata dopo 4 s e mantenuta (gia' in moto: anche 0); avvio 0: resta
        return [a]          # ex Q1: con la velocita' in uso = velocita' di avvio l'Umidita' e' «gia' in moto»
    raise ValueError(A)


def _q13(a, caso, F, t_c, k_hi, T, imp, v, x_c, src, ref):
    """Punto 10 (proposta B, ex Q13, R_P10_riavvio: «contato dal comando d'avvio, qualche decimo prima va bene»): la
    lettura qui sotto e' ammessa insieme a quella principale (TIMING dalla scelta). Velocita' 0 scelta mentre il
    comando d'avvio (Inquinanti/Umidita' da 0) e' ancora in viaggio. A27: «GLI
    INQUINANTI ANCORA PRESENTI, CHE RIAVVIANO A VELOCITA' 1 (TIMING 8 SECONDI) LA VMC FERMATA A VELOCITA' 0» e
    l'Umidita' avviata da 0 «CHE LA RIPORTA ALLA VELOCITA' DI AVVIO» (A21: 4 s) sono le eccezioni alla ripetizione
    del comando: il TIMING si conta dalla scelta (VMC fermata) o dal comando d'avvio che viene ripetuto?
    Vale per la scelta fatta «NEL FRATTEMPO», cioe' prima che Home Assistant legga il comando d'avvio eseguito
    (comando ancora in ripetizione). Alternativa: dal comando d'avvio, non prima che Home Assistant sappia dello 0."""
    t_on, t_a, t_off, t_e = tempi(caso)
    conf = F.lettura(t_a, imp)
    if not (t_c >= t_a - EPS and (conf is None or t_c < conf - EPS)):
        return []
    out = []
    b = a.copia(a.nome + '+punto10')
    b.regola('R_P10_riavvio')
    for x in _riavvio(b, caso, t_a + T, max(t_a + T, k_hi) + TOL, v, x_c, src, ref):
        out.append(x)
    return out


def _riavvio(a, caso, lo_r, hi_r, v, x_c, src, ref):
    """Inquinanti (A27: riavvio a Velocita' 1 dopo 8 s) / Umidita' partita da 0 (A21: di nuovo alla velocita' di
    avvio dopo 4 s) con la Velocita' 0 scelta; a fine allerta Velocita' 0 (A28, decisione 1; A21). Se l'allerta
    finisce prima del riavvio la VMC resta a 0."""
    L = caso['L']
    A = caso['A']
    t_on, t_a, t_off, t_e = tempi(caso)
    con = a.copia(a.nome + '+riavvio')
    # punto 3: il riavvio degli Inquinanti puo' aspettare il giro di conferma (l'Umidita' no: non e' nella frase)
    _ha(con, lo_r + L, hi_r + L, v, ref, ciclo=(A in ('CO2', 'VOC')))
    _ha(con, t_e + L, _hi_attesa(t_e, x_c, src) + L, 0, f'fine {A}: Velocita\' 0', ciclo=True)
    con.finale = 0
    a.finale = 0
    if hi_r < t_off - 1e-9:
        return [con]
    if lo_r >= t_off - 1e-9:
        return [a]
    return [con, a]


def _attesa_fine(caso, F, src, c, t_c, x_c, k_lo, k_hi, ov):
    """Scelta nell'attesa della fine [t_off, t_e): la velocita' dell'allerta non cambia nulla (decisione 11), un'altra
    resta (A27 N.B.); Inquinanti: qualunque velocita' resta e la ripresa non avviene (A28 N.B.)."""
    A, s0, L, av = caso['A'], caso['s0'], caso['L'], caso.get('avvio', 2)
    t_on, t_a, t_off, t_e = tempi(caso)
    imp = imposta(A, s0, av)
    own = propria(A, s0, av)
    a = Alt('attesa_fine')
    a.regola(REF_AVVIO[A])
    a.regola('R_D11')
    if imp != s0:
        _ha(a, t_a + L, t_a + TOL + L, imp, f'avvio {A}')
    a.add(x_c, x_c, c, 'scelta')
    if ov is not None and ov[1] != c:
        _rimando(a, ov, k_hi, c, L)
    if A in ('CO2', 'VOC'):
        a.regola('R_A28_attesa')
        a.finale = c
        return [a]
    if own is not None and c == own:
        r = _fine(A, s0, av)
        if r != c:
            _ha(a, t_e + L, _hi_attesa(t_e, x_c, src) + L, r, f'fine {A} (decisione 11)', ciclo=True)
        a.finale = r
        return [a]
    a.finale = c
    return [a]          # ex Q1: Umidita' con la velocita' in uso = velocita' di avvio «gia' in moto»


def _dopo(caso, F, src, c, t_c, x_c, k_lo, k_hi, ov):
    """Scelta dallo stesso istante del comando di fine in poi: vale la scelta (decisione 7, A27 N.B.); se il comando
    di fine in viaggio la sovrascrive, viene rimandata quando e' arrivato (README: anche per Congelamento, Δ Temp. e
    Lim. Δ PdR «SE L'ALLERTA FINISCE PRIMA DI MEMORIZZARLA, VIENE RIMANDATA DOPO IL RIPRISTINO DI FINE ALLERTA»)."""
    L = caso['L']
    out = []
    for b in _base(caso, F, nome='dopo'):
        b.regola('R_D7dec')
        b.add(x_c, x_c, c, 'scelta')
        if ov is not None and ov[1] != c:
            _rimando(b, ov, k_hi, c, L, 'rimando della scelta (A27 N.B., decisione 7)')
        b.finale = c
        out.append(b)
    _, _, _, t_e = tempi(caso)
    if abs(t_c - t_e) <= EPS:
        # decisione 7 «VALE IL TASTO»: nello stesso istante del comando di fine l'automazione puo' anche non mandarlo
        # (la scelta arriva prima): la VMC resta alla velocita' scelta
        for b in _base(caso, F, nome='dopo_senza_fine'):
            b.tr = [x for x in b.tr if not x.ref.startswith('fine ')]
            if hasattr(b, '_ord'):
                del b._ord
            b.regola('R_D7dec')
            b.add(x_c, x_c, c, 'scelta')
            b.finale = c
            out.append(b)
    return out


# --------------------------------------------------------------------------------------------- confronto
RIT_CICLO = 4.2    # punti 2 e 3 (proposte B, ex Q9 e Q12, R_P23_ciclo): un comando dovuto a un nuovo evento puo' aspettare
                   # la fine del giro di conferma del comando gia' partito, «FINO A CIRCA 4 SECONDI DOPO IL SUO TIMING»:
                   # un giro di conferma (ripetizione ogni 4,05 s) + 0,15 s di scarto (come RL e RS). Fino al giro 1 era
                   # 5,2 s (ciclo + lettura 1,15 s) per tutti i comandi; ritardi misurati oltre la finestra stretta: al
                   # massimo 3,93 s (rimando), 3,88 s (riavvio degli Inquinanti), 2,93 s (ritorno del Congelamento)


def rilassa(alt):
    """Lettura dei punti 2 e 3 (ammessa): i comandi dovuti a un nuovo evento (Tr.ciclo: scelta durante il
    Congelamento, fine di un'allerta, riavvio degli Inquinanti, rimando di una scelta sovrascritta) possono arrivare
    fino a RIT_CICLO secondi dopo la loro finestra. None se l'alternativa non ha comandi di questo tipo."""
    if not any(getattr(x, 'ciclo', False) for x in alt.tr):
        return None
    b = alt.copia(alt.nome + '+ciclo')
    for x in b.tr:
        if getattr(x, 'ciclo', False):
            x.hi = x.hi + RIT_CICLO
    if hasattr(b, '_ord'):
        del b._ord
    b.regola('R_P23_ciclo')
    return b


def ritardi(alt, F):
    """Comandi dell'automazione dell'alternativa arrivati dopo la loro finestra (analisi del ritardo dei punti 2 e 3): per ogni
    transizione 'ha' il primo cambio della VMC alla sua velocita' dopo lo, se oltre hi."""
    out = []
    for x in alt.tr:
        if not getattr(x, 'ha', False):
            continue
        for tt, v, src in F.vel:
            if tt >= x.lo - EPS and v == x.v:
                if tt > x.hi + EPS:
                    out.append((x.ref, round(tt - x.hi, 2)))
                break
    return out


def _ordina(alt):
    trs = getattr(alt, '_ord', None)
    if trs is None:
        # ordine della sequenza: istante d'inizio al millesimo, a parita' l'ordine causale in cui il modello le crea
        trs = [x for _, x in sorted(enumerate(alt.tr), key=lambda p: (round(p[1].lo, 3), p[0]))]
        alt._ord = trs
    return trs


def arrivi(alt, F):
    """Per ogni transizione (nell'ordine della sequenza) l'istante in cui e' avvenuta: per una finestra, il cambio
    della VMC alla sua velocita' dentro la finestra (o la VMC gia' li' all'inizio); da li' la VMC non puo' piu'
    tornare indietro (un comando arrivato non si annulla da solo). Ogni cambio della VMC (registro della VMC finta,
    anche piu' cambi nello stesso istante) realizza una sola transizione: quelle esatte (scelta, comando in viaggio)
    prendono il loro, le finestre il primo cambio libero."""
    usati = set()
    out = []
    prec = -1.0          # le transizioni avvengono in sequenza: nessuna prima della precedente
    ultimo = -1          # ultimo cambio della VMC gia' assegnato (ordine del registro, anche nello stesso istante)
    for x in _ordina(alt):
        if x.lo == x.hi:
            for i, (tt, v, _) in enumerate(F.vel):
                if i not in usati and abs(tt - x.lo) <= EPS and v == x.v:
                    usati.add(i)
                    ultimo = max(ultimo, i)
                    break
            out.append(x.hi)
            prec = max(prec, x.hi)
            continue
        got = None
        da = max(x.lo, prec)
        if da < x.hi:
            if F.vel_a(da) == x.v:
                got = da
            else:
                for i, (tt, v, _) in enumerate(F.vel):
                    if i > ultimo and i not in usati and tt >= da - EPS and v == x.v:
                        if tt < x.hi:
                            usati.add(i)
                            ultimo = i
                            got = tt
                        break
        fatto = got if got is not None else x.hi
        out.append(fatto)
        prec = max(prec, fatto)
    return out


def permessi(alt, v0, t, arr=None):
    """Velocita' ammesse all'istante t dall'alternativa (sequenza di transizioni con finestre); arr: istanti di
    arrivo delle transizioni (arrivi), se noti."""
    trs = _ordina(alt)
    i_done = -1
    i_start = -1
    for i, x in enumerate(trs):
        if x.lo <= t + EPS:
            i_start = i
        fatto = x.hi if arr is None else arr[i]
        if fatto <= t - EPS or (arr is not None and x.lo < x.hi and fatto <= t + 1e-9 and fatto < x.hi):
            i_done = max(i_done, i)
    vals = set()
    for j in range(i_done, i_start + 1):
        vals.add(v0 if j < 0 else trs[j].v)
    return vals


def confronta(alt, F, end, passo=0.1):
    """Istanti della griglia (passo 0,1 s) in cui la velocita' della VMC finta non e' tra quelle ammesse."""
    diversi = []
    n = int(round(end / passo))
    vel = F.vel
    arr = arrivi(alt, F)
    alt._arr = arr
    j = 0
    v = F.v0
    for k in range(n + 1):
        t = k * passo
        while j < len(vel) and vel[j][0] <= t + 1e-9:
            v = vel[j][1]
            j += 1
        if v not in permessi(alt, F.v0, t, arr):
            diversi.append((round(t, 1), v))
    return diversi
