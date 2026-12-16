"""Modello eseguibile del Foglio Logiche (Versione del 16-12-2026) per la Classe B: due allerte sovrapposte, nessuna
scelta (giro 3, agente g3-b, 16-12-2026).

Scritto SOLO dal Foglio (testo cella per cella: PRIORITA' 1-7, tabella delle priorita' in fondo, celle C6-G13, A21,
A27, A28), dalle decisioni 1-14 (REGOLE.md) e da decisioni.md (le proposte del 16-12-2026, approvate da Vuby alle
17:09 UTC: qui conta il punto 3, il giro di conferma di A27 N.B.); nessuna riga del codice dell'automazione. Riusa le
funzioni della Classe A (modello.py: Fatti, Alt, confronta, permessi, rilassa, tempi e TIMING) senza cambiarle.

Come per la Classe A il modello prevede la velocita' della VMC come sequenza di TRANSIZIONI (comandi
dell'automazione) con la loro finestra [istante del comando + latenza, + TOL] e la velocita' finale; dove il Foglio
permette piu' risposte da' piu' ALTERNATIVE e quelle non principali portano un'etichetta QB1, QB2... (esito
«da_decidere», elenco in DOMANDE). Tutti i comandi dopo il primo sono «dovuti a un nuovo evento» (l'altra allerta,
la fine di un'allerta: A27 N.B. «UN COMANDO DOVUTO A UN NUOVO EVENTO ... ASPETTA LA FINE DEL GIRO DI CONFERMA DEL
COMANDO GIA' PARTITO: PUO' PARTIRE FINO A CIRCA 4 SECONDI DOPO IL SUO TIMING»): modello.rilassa li ammette fino a
RIT_CICLO secondi dopo la finestra, giro_intero (QB12) fino a RIT_GIRO secondi.

Scelte (giro 5, 16-12-2026): le domande QB5, QB7, QB9, QB10, QB11, QB12 hanno una scelta in modello_scelte.SCELTE
(proposte consigliate QB12 B, QB7 B, QB5 B, QB11 A, QB9 A, Vuby non ha ancora risposto; QB10 = punto 3 deciso).
Un'alternativa con l'etichetta della lettura scelta vale come principale; un'alternativa della lettura non scelta (o
la vecchia principale, Seq.pq, quando la scelta e' l'altra lettura) non e' piu' accettata: se il codice segue solo
lei l'esito e' «sbagliato» e il primo motivo nomina la scelta. Conferma C1 (stesso istante = stesso decimo): CO₂/VOC
che supera la soglia nello stesso decimo del comando di fine degli Inquinanti e Inquinanti che partono nello stesso
decimo dell'avvio del Lim. Δ PdR (QB7) o dell'Umidita' (QB5) ammettono tutte e due le letture.

Regole (REGOLE_B, cella accanto):
- priorita': Congelamento (1) > Δ Temp. (2) > Inquinanti (3) > Lim. Δ PdR (4) > Free (5) > Umidita' (6) (tabella delle
  priorita' in fondo al Foglio, A3, A4, A21);
- Congelamento / Δ Temp. con Inquinanti o Umidita' (C6/D6 «LIVELLO INQUINANTI: QUALSIASI», «UMIDITA': QUALSIASI»):
  impongono la loro velocita'; a fine allerta «RIPRISTINO DELLA VELOCITA' IN USO»; «CON INQUINANTI IN CORSO ... A FINE
  ALLERTA LA LOGICA INQUINANTI RIPARTE»; decisione 14: «SE L'UMIDITA' O IL Lim. Δ PdR SONO FINITI DURANTE L'ALLERTA,
  PRIMA TORNA LA LORO VELOCITA' E POI FINISCONO CON LA LORO ATTESA»;
- Inquinanti: E6 «CO₂ > 800 ppm E/O VOC > 300 ppb» (CO₂ e VOC sono una sola allerta), E7 [NOTA 1], A28;
- Lim. Δ PdR con Inquinanti: F6 «LIVELLO INQUINANTI: NON SUPERATO (SE SUPERATO: MANTIENE LA VELOCITA' IN USO - TIMING
  12 SECONDI)», «A FINE ALLERTA RIPRISTINO DELLA VELOCITA' - TIMING 16 SECONDI (12 SECONDI CON INQUINANTI)», decisione
  12 «SE GLI INQUINANTI RIENTRANO DURANTE L'ALLERTA: RIPRESA DOPO 8 SECONDI, POI VELOCITA' 0 DOPO ALTRI 16 SECONDI»,
  A28 N.B. «SE UN'ALLERTA Lim. Δ PdR E' INIZIATA CON LA VMC A VELOCITA' 0, ALL'ARRIVO DEGLI INQUINANTI LA SUA MEMORIA
  DI VELOCITA' 0 SI AZZERA E LA VMC PARTE A VELOCITA' 1 - TIMING 8 SECONDI»;
- Umidita': A21 «NON SONO PRESENTI ALLERTE» (avvio e arresto), A21 N.B. «SE ... E' GIA' IN CORSO UN'ALTRA ALLERTA, E
  POI SALE L'UMIDITA', L'ALLERTA UMIDITA' NON SCATTA», F6 «A VELOCITA' 0 L'UMIDITA' NON AVVIA LA VMC», A21 «SE
  L'UMIDITA' HA AVVIATO LA VMC DA VELOCITA' 0, LA VMC E' ANCORA ALLA [Set Velocità Umidità di Avvio] E A FINE UMIDITA'
  SONO ANCORA PRESENTI GLI INQUINANTI, LA VMC SCENDE A VELOCITA' 1 - TIMING 28 SECONDI E TORNA A VELOCITA' 0 AL
  RIENTRO DEGLI INQUINANTI».
"""
from __future__ import annotations

import modello as M
import modello_scelte as S

T_ON, T_OFF, TOL = M.T_ON, M.T_OFF, M.TOL
INQ = ('CO2', 'VOC')
DOM = ('CONG', 'DELTA')
PRI = {'CONG': 1, 'DELTA': 2, 'CO2': 3, 'VOC': 3, 'PDR': 4, 'UMID': 6}
T_PDR_INQ = 12.0      # F6 «(12 SECONDI CON INQUINANTI)»
T_UMID_INQ = 28.0     # A21 «LA VMC SCENDE A VELOCITA' 1 - TIMING 28 SECONDI»
E = 1e-6
GIRO_MAX = 5.1        # A27 «OGNI COMANDO DELL'AUTOMAZIONE VIENE RIPETUTO OGNI 4-5 SECONDI»: un nuovo evento entro 5 s
                      # (+0,1) da un comando gia' partito cade nel suo giro di conferma; il ritardo ammesso e' quello
                      # di A27 N.B. (modello.RIT_CICLO, «CIRCA 4 SECONDI»; con la scelta B di QB12 RIT_GIRO, «CIRCA 5»)

REGOLE_B = {
    'RB_pri': ('tabella delle priorita\', A3, A4, C6, D6', 'Congelamento e Δ Temp. impongono la loro velocita\' con '
               'Inquinanti e Umidita\' in corso; le logiche sotto restano sospese finche\' l\'allerta non e\' finita'),
    'RB_ripr': ('C6, D6', 'a fine Congelamento / Δ Temp. ripristino della velocita\' in uso (quella della logica sotto, '
                'se in corso)'),
    'RB_inq_riparte': ('C6, D6, E7', 'Inquinanti saliti durante Congelamento / Δ Temp.: a fine allerta la logica '
                       'Inquinanti riparte (dalla velocita\' in uso, TIMING 8 secondi)'),
    'RB_d14': ('C6, D6, decisione 14', 'Umidita\' finita durante Congelamento / Δ Temp.: prima torna la sua velocita\' e '
               'poi finisce con la sua attesa (28 s dal ripristino)'),
    'RB_inq_eo': ('E6', 'CO₂ e VOC: una sola allerta Inquinanti (CO₂ > 800 E/O VOC > 300): parte con il primo sensore '
                  'e finisce con l\'ultimo'),
    'RB_umid_no': ('A21, A21 N.B.', 'Umidita\' salita con un\'altra allerta in corso: non scatta; parte (TIMING 28) '
                   'quando non sono piu\' presenti allerte, se l\'umidita\' e\' ancora alta'),
    'RB_umid_inq': ('A21, E6', 'Inquinanti con l\'Umidita\' in corso: la logica Inquinanti parte dalla velocita\' in uso '
                    '(quella dell\'Umidita\'); fine Umidita\' partita da 0 con gli Inquinanti ancora presenti: Velocita\' 1 '
                    '(TIMING 28) e Velocita\' 0 al rientro degli Inquinanti (TIMING 8)'),
    'RB_umid_arr': ('A21 «ARRESTO ... NON SONO PRESENTI ALLERTE»', 'l\'arresto dell\'Umidita\' non avviene con '
                    'un\'altra allerta in corso'),
    'RB_pdr_inq': ('F6, A28 N.B.', 'Lim. Δ PdR con Inquinanti superati: mantiene la velocita\' in uso; Inquinanti '
                   'arrivati durante il Lim. Δ PdR: partito da 0 Velocita\' 1 (8 s), altrimenti la velocita\' in uso'),
    'RB_d12': ('F6, decisione 12', 'Inquinanti rientrati durante il Lim. Δ PdR: ripresa dopo 8 s, poi Velocita\' 0 '
               'dopo altri 16 s'),
    'RB_pdr_fine': ('F6', 'fine Lim. Δ PdR: ripristino della velocita\' memorizzata - TIMING 16 (12 con Inquinanti)'),
    'RB_pdr_umid': ('F6, A21', 'Lim. Δ PdR con l\'Umidita\' in corso: Velocita\' 0; a fine allerta torna la velocita\' '
                    'dell\'Umidita\' e, se l\'Umidita\' e\' finita, l\'arresto dell\'Umidita\' dopo la sua attesa'),
}

# Punti dove il Foglio permette piu' risposte (etichette delle alternative non principali; opzioni e proposta nel
# rapporto). Le domande con una scelta (QB5, QB7, QB9, QB10, QB11, QB12) la prendono da modello_scelte.SCELTE e non
# danno piu' «da_decidere»; le altre (QB1, QB2, QB3, QB4, QB6, QB8) restano da decidere.
DOMANDE = {
    'QB1': 'Inquinanti in corso prima di Congelamento/Δ Temp. (VMC partita da 0): a fine allerta il ripristino e\' la '
           'velocita\' degli Inquinanti (principale, C6/D6 «velocita\' in uso») o la Velocita\' 0 con il riavvio degli '
           'Inquinanti dopo 8 s?',
    'QB2': 'Inquinanti: CO₂/VOC che risale nell\'attesa della fine (8 s): la fine si annulla (principale) o la VMC '
           'torna a 0 e gli Inquinanti ripartono dopo 8 s?',
    'QB3': 'Umidita\' salita con un\'altra allerta in corso: l\'attesa dei 28 s parte dal comando di fine dell\'altra '
           'allerta (principale), dal rientro del suo sensore, o l\'Umidita\' non parte piu\'?',
    'QB4': 'Inquinanti finiti durante Congelamento/Δ Temp.: a fine allerta subito la velocita\' di fine Inquinanti '
           '(principale) o prima la loro velocita\' e poi la fine dopo 8 s (come la decisione 14)?',
    'QB5': 'Δ Temp. / Lim. Δ PdR / Inquinanti oltre soglia ma ancora nella loro attesa d\'avvio (4 s / 16 s / 8 s): '
           'le logiche sotto '
           '(Inquinanti, Umidita\') sono gia\' sospese e l\'Umidita\' non scatta / non si arresta (principale, E6/G6 '
           '«TEMPERATURA (INT-EST) ≤ 23», «SET LIM. Δ PUNTO DI RUGIADA: NON SUPERATO», A21 «NON SONO PRESENTI ALLERTE») '
           'o solo dal comando d\'avvio dell\'allerta?',
    'QB6': 'Inquinanti saliti con Congelamento/Δ Temp. gia\' oltre soglia: la ripartenza degli 8 s si conta dal comando '
           'di fine dell\'allerta (principale) o dal rientro del suo sensore / dall\'avvio degli Inquinanti?',
    'QB7': 'Lim. Δ PdR con gli Inquinanti oltre soglia ma ancora nella loro attesa d\'avvio (8 s): il PdR mantiene la '
           'velocita\' in uso e gli Inquinanti partono dopo i loro 8 s (principale, F6 «LIVELLO INQUINANTI ... SUPERATO»), '
           'il PdR porta la VMC a 0 finche\' gli Inquinanti non partono, o (VMC a 0) gli 8 s di A28 N.B. si contano '
           'dall\'avvio del PdR?',
    'QB8': 'Inquinanti arrivati durante il Lim. Δ PdR partito da una velocita\' diversa da 0: la VMC torna alla '
           'velocita\' memorizzata dopo 8 s (principale, E6), dopo 12 s (F6) o va a Velocita\' 1 (E7: la velocita\' '
           'in uso e\' lo 0 del PdR)?',
    'QB10': 'Umidita\' salita con un\'altra allerta in corso o entro un giro di conferma dalla sua fine: i 28 s si '
            'contano dal comando di fine dell\'altra allerta (principale) o dalla fine del suo giro di conferma (~4 s '
            'dopo, A27 N.B.)?',
    'QB11': 'Umidita\' con gli Inquinanti presenti nella sua attesa della fine (sensore dell\'umidita\' rientrato con '
            'gli Inquinanti in corso, o Inquinanti saliti nei 28 s): fine Umidita\' 28 s dopo il rientro del sensore e, '
            'partita da 0 con gli Inquinanti ancora presenti, Velocita\' 1 e Velocita\' 0 al rientro degli Inquinanti '
            '(principale, A21 NOTE «A FINE UMIDITA\' SONO ANCORA PRESENTI GLI INQUINANTI, LA VMC SCENDE A VELOCITA\' 1 '
            '- TIMING 28 SECONDI E TORNA A VELOCITA\' 0 AL RIENTRO DEGLI INQUINANTI») o, come la decisione 14, prima '
            'torna la velocita\' dell\'Umidita\' a fine Inquinanti e poi l\'arresto dopo altri 28 s (A21 «ARRESTO ... '
            'NON SONO PRESENTI ALLERTE»)?',
    'QB12': 'Comando dovuto a un nuovo evento che aspetta il giro di conferma: oltre i circa 4 s di A27 N.B. (RIT_CICLO '
            '4,2 s) fino a un giro intero di A27 «RIPETUTO OGNI 4-5 SECONDI» (5,2 s), quando il nuovo evento cade poco '
            'prima di una ripetizione (che ne apre un altro)?',
    'QB9': 'Umidita\' finita durante il Lim. Δ PdR: a fine PdR prima la velocita\' dell\'Umidita\' e poi l\'arresto '
           'dopo 28 s (principale, F6 + A21) o subito la velocita\' di fine Umidita\'?',
}


def vel_inq(u):
    """E7-E13: Velocita' 1 [NOTA 1] da Velocita' 0, altrimenti la velocita' in uso."""
    return 1 if u == 0 else u


def vel_umid(u, av):
    """G7-G13, A21: da Velocita' 0 la [Set Velocita' Umidita' di Avvio] (0: resta ferma), gia' in moto la velocita' in uso."""
    return av if u == 0 else u


class Seq:
    """Sequenza dei comandi di un'alternativa: (istante del comando, velocita', riferimento)."""

    def __init__(self, nome, s0):
        self.nome = nome
        self.s0 = s0
        self.cmd = []
        self.amb = []
        self.regole = []
        self.cicli = set()   # comandi che possono aspettare il giro di conferma anche senza un comando prima
        self.pot = []        # istanti di altri comandi dell'automazione possibili (anche con la stessa velocita')
        self.pq = []         # domande di cui questa e' la vecchia lettura principale nella situazione della domanda
                             # (modello_scelte.giudica: non piu' accettata se la scelta e' l'altra lettura)

    def c(self, t, v, ref, ciclo=False):
        self.cmd.append((round(t, 3), int(v), ref))
        if ciclo:
            self.cicli.add((round(t, 3), int(v)))
        return self

    def q(self, label):
        if label not in self.amb:
            self.amb.append(label)
        return self

    def p(self, dom):
        if dom not in self.pq:
            self.pq.append(dom)
        return self

    def r(self, x):
        if x not in self.regole:
            self.regole.append(x)
        return self

    def alt(self, L):
        a = M.Alt(self.nome)
        a.amb = list(self.amb)
        a.pq = list(self.pq)
        a.regole = list(self.regole)
        v = self.s0
        tutti = sorted(self.cmd, key=lambda z: z[0])
        for i, (t, x, ref) in enumerate(tutti):
            if x == v:
                continue
            # A27 N.B. «UN COMANDO DOVUTO A UN NUOVO EVENTO ... ASPETTA LA FINE DEL GIRO DI CONFERMA DEL COMANDO GIA'
            # PARTITO»: un comando entro un giro di conferma da un altro comando dell'automazione (anche con la stessa
            # velocita', es. la ripresa di fine Inquinanti) puo' partire fino a RIT_CICLO secondi dopo la finestra
            ciclo = ((t, x) in self.cicli or any(0 <= t - tt <= GIRO_MAX for tt, _, _ in tutti[:i])
                     or any(0 < t - tt <= GIRO_MAX for tt in self.pot))
            M._ha(a, t + L, t + TOL + L, x, ref, ciclo=ciclo)
            v = x
        a.finale = v
        return a


def _copia(s, nome):
    import copy
    b = copy.deepcopy(s)
    b.nome = nome
    return b


def _chiave(x):
    return tuple(sorted(x.cmd))


def _pq(principali, alternative, dom):
    """Segna con la domanda dom le alternative principali che nella situazione della domanda non coincidono con
    nessuna alternativa dell'altra lettura (vecchia principale: modello_scelte.giudica)."""
    chiavi = {_chiave(x) for x in alternative}
    for x in principali:
        if _chiave(x) not in chiavi:
            x.p(dom)


# --------------------------------------------------------------------------------------------- categorie
def _inq_union(on1, off1, on2, off2):
    """E6 «E/O»: episodi dell'allerta Inquinanti (sensore oltre soglia) con due sensori."""
    iv = sorted([(on1, off1), (on2, off2)])
    out = [list(iv[0])]
    for a, b in iv[1:]:
        if a <= out[-1][1] + E:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return [tuple(x) for x in out]


def _solo_inq(seq, episodi, s0):
    """Inquinanti da soli (E7-E13, A28): avvio TIMING 8, fine TIMING 8 con ritorno a 0 se partiti da 0."""
    for on, off in episodi:
        seq.c(on + 8.0, vel_inq(s0), 'avvio Inquinanti')
        seq.c(off + 8.0, s0, 'fine Inquinanti')
    return seq


def _cat_inq_inq(caso):
    s0 = caso['s0']
    on1, off1, on2, off2 = caso['t_on'], caso['t_off'], caso['t2_on'], caso['t2_off']
    ep = _inq_union(on1, off1, on2, off2)
    out = []
    if len(ep) == 2 and abs(ep[1][0] - (ep[0][1] + 8.0)) < 0.05:
        # conferma C1 («stesso istante» = stesso decimo dell'orologio di Home Assistant): il secondo sensore supera la
        # soglia nello stesso decimo del comando di fine del primo episodio: valgono tutte e due le letture, prima
        # (una sola allerta, E6 «E/O»: la fine si annulla) o dopo il comando di fine (due episodi)
        a = Seq('inq_unica_stesso_decimo', s0).r('RB_inq_eo')
        _solo_inq(a, [(ep[0][0], ep[1][1])], s0)
        out += [a, _solo_inq(Seq('inq_due_stesso_decimo', s0).r('RB_inq_eo'), ep, s0)]
    elif len(ep) == 2 and ep[1][0] < ep[0][1] + 8.0 - E:
        # QB2: il secondo sensore risale nell'attesa della fine del primo episodio
        a = Seq('inq_unica', s0).r('RB_inq_eo')
        _solo_inq(a, [(ep[0][0], ep[1][1])], s0)
        b = Seq('inq_due+QB2', s0).r('RB_inq_eo').q('QB2')
        _solo_inq(b, ep, s0)
        out += [a, b]
    else:
        out.append(_solo_inq(Seq('inq', s0).r('RB_inq_eo'), ep, s0))
    return out


def _cat_dom_inq(caso, D, on_d, off_d, on_y, off_y, sosp=None):
    """Congelamento / Δ Temp. (D) con gli Inquinanti (Y). sosp: istante da cui l'allerta sospende la logica sotto
    (principale: il sensore oltre soglia, E6 «TEMPERATURA (INT-EST) ≤ 23»; QB5: il comando d'avvio del Δ Temp.)."""
    s0 = caso['s0']
    sosp = on_d if sosp is None else sosp
    vD = 0 if D == 'CONG' else 1
    d_a, d_e = on_d + T_ON[D], off_d + T_OFF[D]
    y_a, y_e = on_y + 8.0, off_y + 8.0
    vY = vel_inq(s0)
    out = []
    if on_y >= d_e - E:
        # Inquinanti dopo la fine dell'allerta: indipendenti
        a = Seq('dom_poi_inq', s0).r('RB_pri')
        a.c(d_a, vD, f'avvio {D}').c(d_e, s0, f'fine {D}')
        _solo_inq(a, [(on_y, off_y)], s0)
        return [a]
    if y_e <= sosp + E:
        # Inquinanti finiti prima che l'allerta sia oltre soglia
        a = Seq('inq_poi_dom', s0).r('RB_pri')
        _solo_inq(a, [(on_y, off_y)], s0)
        a.c(d_a, vD, f'avvio {D}').c(d_e, s0, f'fine {D}')
        return [a]

    def iniziati_prima(nome):
        # logica Inquinanti gia' partita (comando a y_a) quando l'allerta sale
        a = Seq(nome, s0).r('RB_pri').r('RB_ripr')
        a.c(y_a, vY, 'avvio Inquinanti')
        a.c(d_a, vD, f'avvio {D}')
        res = []
        if y_e > d_e + E:
            a.c(d_e, vY, f'fine {D}: velocita\' in uso (Inquinanti)')
            a.c(y_e, s0, 'fine Inquinanti')
            res.append(a)
            if vY != s0:
                b = _copia(a, nome + '+QB1').q('QB1')
                b.cmd = [x for x in b.cmd if not x[2].startswith(f'fine {D}')]
                b.c(d_e, s0, f'fine {D}: Velocita\' 0').c(d_e + 8.0, vY, 'Inquinanti ripartono (8 s)')
                res.append(b)
        else:
            a.c(d_e, s0, f'fine {D}: Inquinanti finiti durante l\'allerta')
            res.append(a)
            if vY != s0:
                b = _copia(a, nome + '+QB4').q('QB4')
                b.cmd = [x for x in b.cmd if not x[2].startswith(f'fine {D}')]
                b.c(d_e, vY, f'fine {D}: velocita\' degli Inquinanti').c(d_e + 8.0, s0, 'fine Inquinanti (8 s)')
                res.append(b)
        return res

    def sospesi(nome, t_rip, lab=None):
        # Inquinanti saliti con l'allerta in corso: logica sospesa; a fine allerta ripristino di s0, poi la logica
        # Inquinanti riparte (C6/D6) con TIMING 8 da t_rip, se il sensore e' ancora oltre soglia
        a = Seq(nome, s0).r('RB_pri').r('RB_inq_riparte')
        if lab:
            a.q(lab)
        a.c(d_a, vD, f'avvio {D}').c(d_e, s0, f'fine {D}')
        t_s = max(max(t_rip, on_y) + 8.0, d_e)
        if off_y > t_s + E:
            a.c(t_s, vY, 'Inquinanti ripartono (8 s)')
            a.c(y_e, s0, 'fine Inquinanti')
        return a

    if y_a <= sosp + E:
        out += iniziati_prima('inq_prima')
    else:
        out.append(sospesi('inq_sospesi', d_e))
        if vY != s0:
            # QB6: ripartenza contata dal rientro del sensore dell'allerta o dall'avvio degli Inquinanti
            for t_rip, nm in ((off_d, 'rientro'), (on_y, 'avvio_inq')):
                if abs(t_rip - d_e) > E:
                    out.append(sospesi(f'inq_sospesi_{nm}+QB6', t_rip, 'QB6'))
    return out


GIRO = 4.05    # A27 «RIPETUTO OGNI 4-5 SECONDI»: giro di conferma di un comando (ripetizione dopo 4,05 s)


def _umid_dopo(seq, s0, av, on_u, off_u, t_free, lab=None):
    """A21: Umidita' che parte (TIMING 28) quando non sono piu' presenti allerte (da t_free), se ancora alta."""
    t_s = max(on_u, t_free) + 28.0
    if off_u > t_s + E:
        # comando dovuto alla fine dell'altra allerta (A27 N.B., giro di conferma del suo comando di fine)
        seq.c(t_s, vel_umid(s0, av), 'avvio Umidita\' (dopo l\'altra allerta)', ciclo=True)
        seq.c(off_u + 28.0, s0 if s0 != 0 else 0, 'fine Umidita\'')
    if lab:
        seq.q(lab)
    return seq


def _cat_dom_umid(caso, D, on_d, off_d, on_u, off_u, sosp=None):
    s0, av = caso['s0'], caso['avvio']
    sosp = on_d if sosp is None else sosp
    vD = 0 if D == 'CONG' else 1
    d_a, d_e = on_d + T_ON[D], off_d + T_OFF[D]
    u_a, u_e = on_u + 28.0, off_u + 28.0
    vU = vel_umid(s0, av)
    fU = M._fine('UMID', s0, av)
    if on_u >= d_e - E:
        a = Seq('dom_poi_umid', s0).r('RB_pri')
        a.c(d_a, vD, f'avvio {D}').c(d_e, s0, f'fine {D}')
        out = [a]
        if on_u < d_e + GIRO - E and vU != s0:
            b = Seq('dom_poi_umid_conferma+QB10', s0).r('RB_pri')
            b.c(d_a, vD, f'avvio {D}').c(d_e, s0, f'fine {D}')
            out.append(_umid_dopo(b, s0, av, on_u, off_u, d_e + GIRO, 'QB10'))
        a.c(u_a, vU, 'avvio Umidita\'').c(u_e, fU, 'fine Umidita\'')
        _pq([a], out[1:], 'QB10')
        return out
    if u_e <= sosp + E:
        a = Seq('umid_poi_dom', s0).r('RB_pri')
        a.c(u_a, vU, 'avvio Umidita\'').c(u_e, fU, 'fine Umidita\'')
        a.c(d_a, vD, f'avvio {D}').c(d_e, s0, f'fine {D}')
        return [a]
    out = []
    if u_a <= sosp + E:
        # Umidita' in corso quando l'allerta sale
        a = Seq('umid_prima', s0).r('RB_pri').r('RB_ripr')
        a.c(u_a, vU, 'avvio Umidita\'').c(d_a, vD, f'avvio {D}')
        if u_e > d_e + E and off_u >= d_e - E:
            a.c(d_e, vU, f'fine {D}: velocita\' dell\'Umidita\'').c(u_e, fU, 'fine Umidita\'')
        elif u_e > d_e + E:
            # sensore rientrato durante l'allerta, attesa della fine oltre il ripristino
            a.r('RB_d14')
            a.c(d_e, vU, f'fine {D}: velocita\' dell\'Umidita\'').c(max(u_e, d_e + 28.0), fU,
                                                                    'fine Umidita\' (decisione 14)')
        else:
            # decisione 14: finita durante l'allerta: prima la sua velocita', poi la fine con la sua attesa (28 s)
            a.r('RB_d14')
            a.c(d_e, vU, f'fine {D}: velocita\' dell\'Umidita\' (decisione 14)').c(d_e + 28.0, fU,
                                                                                  'fine Umidita\' (decisione 14)')
        out.append(a)
        return out
    # Umidita' salita (o non ancora partita) con l'allerta in corso: non scatta (A21 N.B.); parte dopo
    a = Seq('umid_no', s0).r('RB_pri').r('RB_umid_no')
    a.c(d_a, vD, f'avvio {D}').c(d_e, s0, f'fine {D}')
    out.append(_umid_dopo(a, s0, av, on_u, off_u, d_e))
    if vU != s0:
        b = Seq('umid_no_conferma+QB10', s0).r('RB_pri').r('RB_umid_no')
        b.c(d_a, vD, f'avvio {D}').c(d_e, s0, f'fine {D}')
        out.append(_umid_dopo(b, s0, av, on_u, off_u, d_e + GIRO, 'QB10'))
        _pq([a], [b], 'QB10')
        for t_free, nm in ((off_d, 'rientro'),):
            if abs(t_free - d_e) > E:
                b = Seq(f'umid_no_{nm}+QB3', s0).r('RB_pri').r('RB_umid_no')
                b.c(d_a, vD, f'avvio {D}').c(d_e, s0, f'fine {D}')
                out.append(_umid_dopo(b, s0, av, on_u, off_u, t_free, 'QB3'))
        b = Seq('umid_mai+QB3', s0).r('RB_pri').q('QB3')
        b.c(d_a, vD, f'avvio {D}').c(d_e, s0, f'fine {D}')
        out.append(b)
    return out


def _cat_inq_umid(caso, on_y, off_y, on_u, off_u):
    out = _cat_inq_umid0(caso, on_y, off_y, on_u, off_u)
    s0, av = caso['s0'], caso['avvio']
    u_e = off_u + 28.0
    if on_y < u_e - E <= on_y + 8.0:
        # QB5: Inquinanti oltre soglia nell'attesa della fine dell'Umidita' ma ancora nella loro attesa d'avvio (8 s)
        # alla fine dell'Umidita': non sono ancora un'allerta presente (A21 NOTE «A FINE UMIDITA' SONO ANCORA PRESENTI
        # GLI INQUINANTI»): l'Umidita' finisce come da sola e poi partono gli Inquinanti
        a = Seq('umid_poi_inq_avvio+QB5', s0).q('QB5')
        a.c(on_u + 28.0, vel_umid(s0, av), 'avvio Umidita\'').c(u_e, M._fine('UMID', s0, av), 'fine Umidita\'')
        _solo_inq(a, [(on_y, off_y)], s0)
        if abs(u_e - (on_y + 8.0)) >= 0.05:
            # lettura A (gli Inquinanti oltre soglia sono gia' presenti alla fine dell'Umidita'): tutte le alternative
            # di _cat_inq_umid0; nello stesso decimo dell'avvio degli Inquinanti (conferma C1) valgono tutte e due
            _pq(out, [a], 'QB5')
        out.append(a)
    return out


def _cat_inq_umid0(caso, on_y, off_y, on_u, off_u):
    s0, av = caso['s0'], caso['avvio']
    y_a, y_e = on_y + 8.0, off_y + 8.0
    u_a, u_e = on_u + 28.0, off_u + 28.0
    vU = vel_umid(s0, av)
    fU = M._fine('UMID', s0, av)
    if on_y >= u_e - E:
        a = Seq('umid_poi_inq', s0)
        a.c(u_a, vU, 'avvio Umidita\'').c(u_e, fU, 'fine Umidita\'')
        return [_solo_inq(a, [(on_y, off_y)], s0)]
    if on_u >= y_e - E:
        a = _solo_inq(Seq('inq_poi_umid', s0), [(on_y, off_y)], s0)
        out = [a]
        if on_u < y_e + GIRO - E and vU != s0:
            b = _solo_inq(Seq('inq_poi_umid_conferma+QB10', s0), [(on_y, off_y)], s0)
            out.append(_umid_dopo(b, s0, av, on_u, off_u, y_e + GIRO, 'QB10'))
        a.c(u_a, vU, 'avvio Umidita\'').c(u_e, fU, 'fine Umidita\'')
        _pq([a], out[1:], 'QB10')
        return out

    def umid_prima(nome):
        a = Seq(nome, s0).r('RB_umid_inq')
        a.c(u_a, vU, 'avvio Umidita\'')
        vy = vel_inq(vU)                   # E7-E13 dalla velocita' in uso (quella dell'Umidita')
        a.c(y_a, vy, 'avvio Inquinanti (velocita\' in uso)')
        da_zero = (vU == 0)
        if y_e > u_e + E:
            # Umidita' finita con gli Inquinanti ancora presenti
            if s0 == 0 and av != 0:
                a.c(u_e, 1, 'fine Umidita\' con Inquinanti: Velocita\' 1 (A21)')
                a.c(y_e, 0, 'rientro Inquinanti: Velocita\' 0 (A21)')
            else:
                a.r('RB_umid_arr')
                a.c(y_e, s0 if da_zero else vy, 'fine Inquinanti')
        else:
            a.c(y_e, 0 if da_zero else vy, 'fine Inquinanti')
            a.c(u_e, fU, 'fine Umidita\'')
        return a

    def umid_prima_tutte(nome, lab=None):
        res = [umid_prima(nome)]
        if y_e > off_u + E:
            # QB11: Inquinanti presenti quando il sensore dell'umidita' rientra (o saliti nella sua attesa della fine):
            # come la decisione 14, a fine Inquinanti torna la velocita' dell'Umidita' e poi l'arresto dopo 28 s senza
            # allerte (A21 «ARRESTO ... NON SONO PRESENTI ALLERTE»)
            b = Seq(nome + '_arresto+QB11', s0).r('RB_umid_inq').r('RB_umid_arr').q('QB11')
            b.c(u_a, vU, 'avvio Umidita\'').c(y_a, vel_inq(vU), 'avvio Inquinanti (velocita\' in uso)')
            b.c(y_e, vU, 'fine Inquinanti: velocita\' dell\'Umidita\'')
            b.c(max(off_u, y_e) + 28.0, fU, 'arresto Umidita\' (28 s senza allerte)')
            res.append(b)
            _pq(res[:1], [b], 'QB11')
        if lab:
            for x in res:
                x.nome += '+' + lab
                x.q(lab)
        return res

    out = []
    if u_a <= on_y + E:
        out += umid_prima_tutte('umid_prima')
        if abs(u_a - on_y) < 0.05:
            # lettura A di QB5 (conta il sensore): Inquinanti oltre soglia nello stesso decimo dell'avvio dell'Umidita';
            # con la lettura B gli Inquinanti contano solo dal loro avvio (8 s dopo): l'Umidita' parte prima
            st = _inq_prima(caso, s0, av, on_y, off_y, on_u, off_u, 'stesso_istante')
            _pq([st], out, 'QB5')
            out.append(st)
        return out
    a = _inq_prima(caso, s0, av, on_y, off_y, on_u, off_u, 'inq_prima')
    out.append(a)
    prin = [a]          # lettura A di QB5: gli Inquinanti oltre soglia sono gia' un'allerta presente all'avvio dell'Umidita'
    alt_b = []
    if u_a <= y_a + E:
        # QB5: gli Inquinanti oltre soglia ma ancora nella loro attesa d'avvio (8 s) non sono ancora un'allerta presente
        # per l'Umidita' (A21 «NON SONO PRESENTI ALLERTE»): l'Umidita' parte e gli Inquinanti partono dalla sua velocita'
        alt_b = umid_prima_tutte('umid_prima_avvio_inq', 'QB5')
        out += alt_b
    if vU != s0:
        b = _solo_inq(Seq('inq_prima_conferma+QB10', s0).r('RB_umid_no'), [(on_y, off_y)], s0)
        out.append(_umid_dopo(b, s0, av, on_u, off_u, y_e + GIRO, 'QB10'))
        _pq([a], [b], 'QB10')
        prin.append(b)
        b = _solo_inq(Seq('inq_prima_rientro+QB3', s0).r('RB_umid_no'), [(on_y, off_y)], s0)
        out.append(_umid_dopo(b, s0, av, on_u, off_u, off_y, 'QB3'))
        prin.append(b)
        prin.append(_solo_inq(Seq('inq_prima_umid_mai+QB3', s0).q('QB3'), [(on_y, off_y)], s0))
        out.append(prin[-1])
    if alt_b and abs(u_a - y_a) >= 0.05:
        # Inquinanti che partono nello stesso decimo dell'avvio dell'Umidita' (conferma C1): tutte e due le letture
        _pq(prin, alt_b, 'QB5')
    return out


def _inq_prima(caso, s0, av, on_y, off_y, on_u, off_u, nome):
    a = _solo_inq(Seq(nome, s0).r('RB_umid_no'), [(on_y, off_y)], s0)
    return _umid_dopo(a, s0, av, on_u, off_u, off_y + 8.0)


def _cat_pdr_inq(caso, on_p, off_p, on_y, off_y):
    s0 = caso['s0']
    p_a = on_p + 16.0
    y_a, y_e = on_y + 8.0, off_y + 8.0
    vY = vel_inq(s0)
    if on_y >= off_p + 16.0 - E:
        a = Seq('pdr_poi_inq', s0)
        a.c(p_a, 0, 'avvio PdR').c(off_p + 16.0, s0, 'fine PdR')
        return [_solo_inq(a, [(on_y, off_y)], s0)]
    if on_p >= y_e - E:
        a = _solo_inq(Seq('inq_poi_pdr', s0), [(on_y, off_y)], s0)
        a.c(p_a, 0, 'avvio PdR').c(off_p + 16.0, s0, 'fine PdR')
        return [a]
    out = []

    def coda(a, v_mem):
        """Dopo che gli Inquinanti governano la VMC: rientro degli Inquinanti e fine del PdR."""
        if off_y < off_p - E:
            # decisione 12: ripresa dopo 8 s (fine Inquinanti), poi Velocita' 0 dopo altri 16 s, se il PdR e' ancora
            # oltre soglia; a fine PdR (16 s) ripristino della velocita' memorizzata
            a.r('RB_d12')
            a.c(y_e, s0, 'ripresa: fine Inquinanti (8 s)')
            if off_p > y_e + 16.0 + E:
                # contati dalla ripresa, che puo' aspettare il giro di conferma (A27 N.B.)
                a.c(y_e + 16.0, 0, 'PdR: Velocita\' 0 dopo altri 16 s', ciclo=True)
                a.c(off_p + 16.0, v_mem, 'fine PdR')
            else:
                a.c(off_p + 16.0, v_mem, 'fine PdR')
        else:
            a.r('RB_pdr_fine')
            t_f = off_p + (T_PDR_INQ if on_y <= off_p + E else 16.0)
            if y_e <= t_f + E:
                # Inquinanti finiti (E7-E13, TIMING 8) prima della fine del PdR: ritorno alla velocita' memorizzata
                a.c(y_e, s0, 'fine Inquinanti').c(t_f, v_mem, 'fine PdR: velocita\' memorizzata')
            else:
                # F6 «A FINE ALLERTA RIPRISTINO DELLA VELOCITA'»: la velocita' in uso degli Inquinanti se sono gia'
                # partiti (TIMING 8 dal sensore), altrimenti la velocita' memorizzata (poi gli Inquinanti al loro avvio)
                a.c(t_f, vY if y_a <= t_f + E else v_mem, 'fine PdR con Inquinanti: velocita\' in uso')
                a.c(y_e, s0, 'fine Inquinanti')
        return a

    if on_y < p_a - E:
        # Inquinanti oltre soglia prima che il PdR porti la VMC a 0: lettura A di QB7 (conta il sensore): il PdR
        # mantiene la velocita' in uso (F6 «SE SUPERATO: MANTIENE LA VELOCITA' IN USO»)
        a = Seq('inq_prima', s0).r('RB_pdr_inq')
        a.c(y_a, vY, 'avvio Inquinanti')
        out.append(coda(a, s0))
        if y_a > p_a - 0.05:
            # QB7: Inquinanti oltre soglia ma non ancora partiti (8 s) all'avvio del PdR; lettura B (conta l'allerta
            # partita, scelta in modello_scelte.SCELTE['QB7']): il PdR porta la VMC a 0 finche' gli Inquinanti non
            # partono, poi la velocita' in uso; da VMC ferma (A28 N.B. «SE UN'ALLERTA Lim. Δ PdR E' INIZIATA CON LA VMC A
            # VELOCITA' 0, ALL'ARRIVO DEGLI INQUINANTI ... LA VMC PARTE A VELOCITA' 1 - TIMING 8 SECONDI») Velocita' 1 8 s
            # dopo l'avvio del PdR. Inquinanti che partono nello stesso decimo dell'avvio del PdR (conferma C1): valgono
            # tutte e due le letture, nessuna etichetta
            stesso = abs(y_a - p_a) < 0.05
            if s0 != 0:
                b = Seq('inq_prima_pdr0', s0).r('RB_pdr_inq')
                b.c(p_a, 0, 'avvio PdR')
                b.c(y_a, vY, 'avvio Inquinanti: velocita\' in uso (F6)')
            else:
                b = Seq('inq_prima_pdr_8', s0).r('RB_pdr_inq')
                b.c(p_a + 8.0, vY, 'Velocita\' 1 8 s dopo l\'avvio del PdR (A28 N.B.)')
            if not stesso:
                b.nome += '+QB7'
                b.q('QB7')
                a.p('QB7')
            out.append(coda(b, s0))
        return out
    # PdR gia' a Velocita' 0 quando arrivano gli Inquinanti
    a = Seq('pdr_prima', s0).r('RB_pdr_inq')
    a.c(p_a, 0, 'avvio PdR')
    a.c(y_a, vY, 'arrivo Inquinanti: velocita\' in uso (A28 N.B., E7-E13)')
    out.append(coda(a, s0))
    if s0 != 0:
        b = Seq('pdr_prima_12+QB8', s0).r('RB_pdr_inq').q('QB8')
        b.c(p_a, 0, 'avvio PdR')
        b.c(on_y + T_PDR_INQ, vY, 'arrivo Inquinanti (12 s, F6)')
        out.append(coda(b, s0))
        if s0 != 1:
            # QB8: la velocita' in uso all'arrivo degli Inquinanti e' la Velocita' 0 del PdR: E7 Velocita' 1
            b = Seq('pdr_prima_vel1+QB8', s0).r('RB_pdr_inq').q('QB8')
            b.c(p_a, 0, 'avvio PdR')
            b.c(y_a, 1, 'arrivo Inquinanti: Velocita\' 1 (E7)')
            out.append(coda(b, s0))
    return out


def _cat_pdr_umid(caso, on_p, off_p, on_u, off_u, sosp=None):
    """sosp: istante da cui il Lim. Δ PdR e' un'allerta presente per l'Umidita' (A21 «NON SONO PRESENTI ALLERTE»):
    principale il sensore oltre soglia; QB5: il comando d'avvio (16 s)."""
    s0, av = caso['s0'], caso['avvio']
    sosp = on_p if sosp is None else sosp
    p_a, p_e = on_p + 16.0, off_p + 16.0
    u_a, u_e = on_u + 28.0, off_u + 28.0
    vU = vel_umid(s0, av)
    fU = M._fine('UMID', s0, av)
    if on_u >= p_e - E:
        a = Seq('pdr_poi_umid', s0)
        a.c(p_a, 0, 'avvio PdR').c(p_e, s0, 'fine PdR')
        out = [a]
        if on_u < p_e + GIRO - E and vU != s0:
            b = Seq('pdr_poi_umid_conferma+QB10', s0)
            b.c(p_a, 0, 'avvio PdR').c(p_e, s0, 'fine PdR')
            out.append(_umid_dopo(b, s0, av, on_u, off_u, p_e + GIRO, 'QB10'))
        a.c(u_a, vU, 'avvio Umidita\'').c(u_e, fU, 'fine Umidita\'')
        _pq([a], out[1:], 'QB10')
        return out
    if sosp >= u_e - E:
        a = Seq('umid_poi_pdr', s0)
        a.c(u_a, vU, 'avvio Umidita\'').c(u_e, fU, 'fine Umidita\'')
        a.c(p_a, 0, 'avvio PdR').c(p_e, s0, 'fine PdR')
        return [a]
    out = []
    if u_a <= sosp + E:
        a = Seq('umid_prima', s0).r('RB_pdr_umid')
        a.c(u_a, vU, 'avvio Umidita\'').c(p_a, 0, 'avvio PdR')
        if u_e > p_e + E and off_u >= p_e - E:
            a.c(p_e, vU, 'fine PdR: velocita\' dell\'Umidita\'').c(u_e, fU, 'fine Umidita\'')
            out.append(a)
        else:
            b = _copia(a, 'umid_prima_diretta+QB9').q('QB9')
            a.c(p_e, vU, 'fine PdR: velocita\' dell\'Umidita\'').c(max(u_e, p_e + 28.0), fU,
                                                                   'arresto Umidita\' (28 s)')
            b.c(p_e, fU, 'fine PdR: velocita\' di fine Umidita\'')
            _pq([a], [b], 'QB9')
            out += [a, b]
        return out
    a = Seq('umid_no', s0).r('RB_umid_no')
    a.c(p_a, 0, 'avvio PdR').c(p_e, s0, 'fine PdR')
    out.append(_umid_dopo(a, s0, av, on_u, off_u, p_e))
    if vU != s0:
        b = Seq('umid_no_conferma+QB10', s0).r('RB_umid_no')
        b.c(p_a, 0, 'avvio PdR').c(p_e, s0, 'fine PdR')
        out.append(_umid_dopo(b, s0, av, on_u, off_u, p_e + GIRO, 'QB10'))
        _pq([a], [b], 'QB10')
        b = Seq('umid_no_rientro+QB3', s0).r('RB_umid_no')
        b.c(p_a, 0, 'avvio PdR').c(p_e, s0, 'fine PdR')
        out.append(_umid_dopo(b, s0, av, on_u, off_u, off_p, 'QB3'))
        b = Seq('umid_mai+QB3', s0).q('QB3')
        b.c(p_a, 0, 'avvio PdR').c(p_e, s0, 'fine PdR')
        out.append(b)
    return out


def _qb5(out_a, out_b):
    """QB5: alternative della lettura A (l'allerta conta dal sensore oltre soglia) e della lettura B (dal suo avvio):
    le alternative B diverse da tutte le A portano l'etichetta QB5, le A diverse da tutte le B sono la vecchia principale
    (Seq.pq, modello_scelte.giudica)."""
    vist = {_chiave(x) for x in out_a}
    nuove = []
    for x in out_b:
        if _chiave(x) not in vist:
            x.nome += '+QB5'
            nuove.append(x.q('QB5'))
    _pq(out_a, out_b, 'QB5')
    return out_a + nuove


def sequenze(caso):
    """Alternative (Seq) del Foglio per il caso della Classe B."""
    a1, a2 = caso['A'], caso['A2']
    iv = {a1: (caso['t_on'], caso['t_off']), a2: (caso['t2_on'], caso['t2_off'])}
    s = {a1, a2}
    if s <= set(INQ):
        return _cat_inq_inq(caso)
    D = next((x for x in (a1, a2) if x in DOM), None)
    if D is not None:
        Y = a2 if D == a1 else a1
        f = _cat_dom_inq if Y in INQ else _cat_dom_umid
        out = f(caso, D, *iv[D], *iv[Y])
        if D == 'DELTA':
            # QB5: il Δ Temp. nella sua attesa d'avvio (4 s) sospende gia' la logica sotto (lettura A, il sensore) o solo
            # dal suo comando (lettura B)?
            out = _qb5(out, f(caso, D, *iv[D], *iv[Y], sosp=iv[D][0] + T_ON[D]))
        return out
    if 'PDR' in s:
        Y = a2 if a1 == 'PDR' else a1
        if Y in INQ:
            return _cat_pdr_inq(caso, *iv['PDR'], *iv[Y])
        return _qb5(_cat_pdr_umid(caso, *iv['PDR'], *iv[Y]),
                    _cat_pdr_umid(caso, *iv['PDR'], *iv[Y], sosp=iv['PDR'][0] + T_ON['PDR']))
    Y = a1 if a1 in INQ else a2
    return _cat_inq_umid(caso, *iv[Y], *iv['UMID'])


def _potenziali(caso):
    """Istanti in cui l'automazione puo' mandare un comando anche con la stessa velocita' o sospeso da un'allerta
    piu' importante: avvio e fine di ognuna delle due allerte con il proprio TIMING, il Lim. Δ PdR che con gli
    Inquinanti mantiene la velocita' in uso (F6, TIMING 12)."""
    out = []
    for A, on, off in ((caso['A'], caso['t_on'], caso['t_off']), (caso['A2'], caso['t2_on'], caso['t2_off'])):
        out += [on + T_ON[A], off + T_OFF[A]]
        if A == 'PDR':
            out += [on + T_PDR_INQ, off + T_PDR_INQ]
    return out


def prevedi(caso, F=None):
    out = []
    pot = _potenziali(caso)
    if F is not None:
        # comandi dell'automazione gia' partiti (fatto osservato nel registro della VMC finta, anche le ripetizioni
        # di A27 «RIPETUTO OGNI 4-5 SECONDI»): un nuovo evento nel loro giro di conferma puo' aspettare (A27 N.B.)
        pot = pot + [t for t, _, src in F.cmd if src == 'ha']
    for s in sequenze(caso):
        s.pot = pot
        out.append(s.alt(caso['L']))
    return out


# --------------------------------------------------------------------------------------------- sensori
SENS = {'CO2': 'co2', 'VOC': 'voc', 'PDR': 'pdr', 'UMID': 'umid', 'CONG': 'cong', 'DELTA': 'delta'}
SI = {'co2': {'Allerta'}, 'voc': {'Allerta'}, 'umid': {'Allerta'}, 'pdr': {"Se ne sconsiglia l'impiego"},
      'cong': {'Si'}, 'delta': {'Si'}}
NO = {'co2': {'Nessuna Allerta'}, 'voc': {'Nessuna Allerta'}, 'umid': {'Nessuna Allerta'}, 'pdr': {'Si può impiegare'},
      'cong': {'No'}, 'delta': {'No', '-'}}


def sensori(caso, grezzo):
    """Controllo dei sensori negli snap: il sensore di ogni allerta e' oltre soglia solo nel suo intervallo (a piu'
    di 1 s dai bordi) e quelli delle allerte fuori dalla coppia restano sotto soglia (es. il Δ Temp. con il
    Congelamento a 3 °C interni, il Lim. Δ PdR con l'umidita' interna dell'Umidita')."""
    import dominio_b as DB
    snaps = grezzo.get('snaps') or {}
    iv = {caso['A']: (caso['t_on'], caso['t_off']), caso['A2']: (caso['t2_on'], caso['t2_off'])}
    out = []
    for nome, t in DB.istanti_snap(caso).items():
        sn = snaps.get(nome)
        if not sn or len(sn) < 3:
            out.append(f'SENS: snap {nome} mancante')
            continue
        st = sn[2]
        for X, k in SENS.items():
            if X in iv:
                on, off = iv[X]
                if abs(t - on) < 1.0 or abs(t - off) < 1.0:
                    continue
                atteso = SI[k] if on <= t < off else NO[k]
            else:
                atteso = NO[k]
            if k == 'delta' and 'CONG' in iv and iv['CONG'][0] <= t < iv['CONG'][1] + 1.0:
                atteso = atteso | {'-'}
            if st.get(k) not in atteso:
                out.append(f'SENS: {k} = {st.get(k)!r} a {t:.1f} s ({nome})')
    return out


# --------------------------------------------------------------------------------------------- valutazione
RIT_GIRO = 5.2   # QB12: un giro intero di A27 «RIPETUTO OGNI 4-5 SECONDI» (ripetizione misurata a 5,05 s) + 0,15 s


def giro_intero(alt):
    """QB12: come modello.rilassa, ma i comandi dovuti a un nuovo evento possono aspettare fino a RIT_GIRO secondi
    dopo la loro finestra (un giro di conferma intero invece dei «CIRCA 4 SECONDI» di A27 N.B.). Etichetta QB12: con
    la scelta B (modello_scelte.SCELTE['QB12'], A27 N.B. «PUO' PARTIRE FINO A CIRCA 5 SECONDI DOPO IL SUO TIMING»)
    vale come principale, con la scelta A non e' accettata."""
    r = M.rilassa(alt)
    if r is None:
        return None
    for x in r.tr:
        if getattr(x, 'ciclo', False):
            x.hi = x.hi - M.RIT_CICLO + RIT_GIRO
    if hasattr(r, '_ord'):
        del r._ord
    r.nome = alt.nome + '+QB12'
    if 'QB12' not in r.amb:
        r.amb.append('QB12')
    return r


def valuta(caso, grezzo):
    """Come dominio.valuta per la Classe A: alternative strette, poi il giro di conferma (modello.rilassa), poi il giro
    intero (QB12); le etichette passano dalle scelte (modello_scelte.giudica): esito giusto (un'alternativa accettata
    senza domande aperte) / da_decidere (solo alternative con domande senza scelta) / sbagliato (nessuna alternativa,
    o solo letture non scelte: il primo motivo nomina la scelta); in piu' il controllo dei sensori."""
    if grezzo.get('error'):
        return dict(esito='sbagliato', motivi=['ERR: errore dello scenario: ' + str(grezzo['error'])[-300:]],
                    istanti_diversi=-1)
    F = M.Fatti(grezzo, caso['s0'])
    motivi = []
    if F.v0 != caso['s0']:
        motivi.append(f'PREP: VMC a {F.v0} all\'inizio invece di {caso["s0"]}')
    motivi += sensori(caso, grezzo)
    alts = prevedi(caso, F)
    prove = []
    ok = []

    def prova(alt):
        diff = M.confronta(alt, F, caso['end'])
        fin_ok = F.finale == alt.finale
        punti = len(diff) + (0 if fin_ok else 1000)
        rim, resp = S.giudica(alt.amb, getattr(alt, 'pq', ()))
        prove.append((punti, len(rim) + 10 * len(resp), alt, diff, fin_ok))
        if punti == 0:
            ok.append((len(resp), len(rim), alt, rim, resp))

    def buona():
        return any(not x[0] and not x[1] for x in ok)
    for a in alts:
        prova(a)
    if not buona():
        for a in alts:
            r = M.rilassa(a)
            if r is not None:
                prova(r)
    if not buona():
        for a in alts:
            r = giro_intero(a)
            if r is not None:
                prova(r)
    if ok and not motivi:
        ok.sort(key=lambda x: (x[0], x[1]))
        n_resp, n_rim, alt, rim, resp = ok[0]
        if not n_resp and not n_rim:
            return dict(esito='giusto', motivi=[], istanti_diversi=0)
        tr = ('transizioni: ' + '; '.join(f'{x.lo:.2f}-{x.hi:.2f}->{x.v}' for x in sorted(alt.tr, key=lambda x: x.lo)))
        if not n_resp:
            return dict(esito='da_decidere', motivi=[f'{q}: alternativa {alt.nome}' for q in rim] + [tr],
                        istanti_diversi=0)
        # il codice segue solo letture non scelte (modello_scelte.SCELTE)
        return dict(esito='sbagliato', motivi=[S.motivo(d, x, alt.nome) for d, x in resp] + [tr], istanti_diversi=0)
    if ok:
        return dict(esito='sbagliato', motivi=motivi, istanti_diversi=0)
    prove.sort(key=lambda x: (x[0], x[1]))
    punti, _, alt, diff, fin_ok = prove[0]
    if not fin_ok:
        motivi.append(f'FIN: velocita\' finale {F.finale}, attesa {alt.finale} ({alt.nome})')
    if diff:
        motivi.append(f'IST: {len(diff)} istanti diversi da {alt.nome}, primo a {diff[0][0]:.1f} s (VMC a '
                      f'{diff[0][1]}, ammesse {sorted(M.permessi(alt, F.v0, diff[0][0], getattr(alt, "_arr", None)))})')
    motivi.append('modello: ' + '; '.join(f'{x.lo:.2f}-{x.hi:.2f}->{x.v}' for x in sorted(alt.tr, key=lambda x: x.lo)))
    return dict(esito='sbagliato', motivi=motivi, istanti_diversi=len(diff))
