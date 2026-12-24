"""Modello del Foglio Logiche per la Classe D (Free Cooling / Free Heating, giro 6, 17-12-2026).

Scritto SOLO dal Foglio Logiche del 16-12-2026 (righe 14-19: A14-G19; Note 2-3: A29, A30; A21; D6, E6, F6; A27 N.B.;
A28), dalle decisioni del proprietario (REGOLE.md 1-14; decisioni del 24-25/11 gia' scritte nel Foglio: A29, D6, E6,
A21 «CON LA FREE COOL./HEAT. SOSPESA ...») e dalle parti comuni della Classe A (modello.py: fatti dal grezzo,
transizioni con finestre, confronto a passi di 0,1 s). Nessuna riga del codice dell'automazione.

Regole (cella accanto; R_* in REGOLE):
- D_MESE_N (A14/A17, B14-G14, B17-G17): mese non programmato: la velocita' Free e' una velocita' come le altre
  (B14 = B17: le condizioni non contano); Congelamento Velocita' 0 e poi ripristino, Δ Temp. Velocita' 1 (4 s) e
  ripristino (4 s), Inquinanti e Umidita' mantengono la Free (E14/G14), Lim. Δ PdR Velocita' 0 (16 s) e ripristino.
- D_FAV (righe 16/18, B16 «TEMPERATURA ESTERNA >= TEMPERATURA INTERNA» per la Free Heating, B18 «<=» per la Free
  Cooling): condizioni favorevoli: come D_MESE_N (C16-G16, C18-G18).
- D_AVVISO (B15/B19 «VELOCITA 0 [NOTA 2] - TIMING 24 SECONDI; CON ALLARME INQUINAMENTO: VELOCITA' 1 [NOTA 3] - TIMING 20
  SECONDI; CON ALLERTA UMIDITA': VELOCITA' 1 [NOTA 3] - TIMING 24 SECONDI», A29/A30 TIMING 20/24): condizioni
  sfavorevoli per 24 s (20 s con gli Inquinanti in corso) -> Free sospesa: Velocita' 0, o Velocita' 1 [NOTA 3] con
  Inquinanti o Umidita' in corso.
- D_RIPRESA (A29/A30 «AD ALLERTA TERMINATA RIPRESA AUTOMATICA DELLA VELOCITA'» - TIMING 20/24 SECONDI): condizioni di
  nuovo favorevoli per 24 s (20 s con gli Inquinanti in corso) -> la VMC riprende la Free.
- D_SOSPESA (righe 15/19, colonne C-G): con la Free sospesa Congelamento 0, Δ Temp. 1 (4 s), Inquinanti Velocita' 1
  [NOTA 3] (E15/E19, 8 s), Lim. Δ PdR 0 (16 s), Umidita' Velocita' 1 [NOTA 3] (G19 «VELOCITA' 1 [NOTA 3] - TIMING 24
  SECONDI», A21 «L'UMIDITA' PARTE COMUNQUE A VELOCITA' 1 [NOTA 3] (CON [Set Velocita' Umidita' di Avvio] SU VELOCITA' 0
  LA VMC RESTA FERMA)»); a fine allerta torna la velocita' della Free sospesa (0; A28 «RITORNO AUTOMATICO DELLA
  VELOCITA' 0»).
- D_PRIORITA (A3-A21, A25 «PRIORITA' 1-7»): Congelamento > Δ Temp. > Inquinanti > Lim. Δ PdR > Free > Umidita'.
- D_SCELTA_FREE (A29 «SCEGLIENDO FREE COOL./HEAT. CON CONDIZIONI ANCORA SFAVOREVOLI LA VMC TORNA A VELOCITA' 0 - TIMING
  24 SECONDI»): la Free scelta torna a decidere con le condizioni: velocita' finale come senza scelta. Giro 10
  (g10-mod, QD8): Free rimandata dopo un comando in viaggio (A27 N.B.): con la lettura B i 24 s (20) contano dalla
  lettura della Free rimandata e, se il ritorno a Velocita' 0 cade dopo la fine dello scenario, la Free resta finale.
- D_SCELTA_ZERO (A29 «SE SI SCEGLIE VELOCITA' 0 NON CAMBIA NULLA (VMC GIA' FERMA) E QUANDO LE CONDIZIONI TORNANO
  FAVOREVOLI LA VMC RIPRENDE»; A29/A21 Umidita' «RESTA A VELOCITA' 0 FINO ALLA RIPRESA»; A29/D6/E6 «CON UN'ALLERTA Δ
  TEMP. O INQUINANTI IN CORSO ... LA VELOCITA' 0 SCELTA (ANCHE NELL'ATTESA DELLA FINE ...) ANNULLA LA RIPRESA E A FINE
  ALLERTA RESTA LA VELOCITA' 0»; C6/F6 «SE SI SCEGLIE VELOCITA' 0 NON CAMBIA NULLA (VMC GIA' FERMA) E A FINE ALLERTA
  TORNA LA VELOCITA' DI PRIMA»; F6 attesa dell'avvio; decisione 11): Velocita' 0 scelta.
- D_SCELTA_ALTRA (A29 «UN'ALTRA VELOCITA' SCELTA DURANTE L'ATTESA DELLA RIPRESA, ANCHE CON CONDIZIONI GIA' FAVOREVOLI,
  ANNULLA LA RIPRESA IN FREE COOL./HEAT. (ANNULLAMENTO - TIMING 20 SECONDI ...)»; B6-B13 velocita' selezionata;
  C6/D6/E6/F6/A21 «A FINE ALLERTA LA VELOCITA' SCELTA»; D6 «SCEGLIERE VELOCITA' 1 NON CAMBIA LA MEMORIA»; E6
  «SCEGLIERE VELOCITA' 1 CON LA VMC GIA' A VELOCITA' 1 ... NON CAMBIA NULLA»): un'altra velocita' resta a fine allerta
  (la Free non e' piu' la velocita' scelta: la ripresa e l'avviso non valgono piu').
- D_PERSA (A27 N.B., conferma C3): la scelta dall'App della velocita' che la VMC ha gia' non cambia nulla; puo' andare
  persa se dura meno di 1 s o e' la velocita' di un comando ancora in viaggio.
- D_DECIMO (decisioni 2 e 7, conferma C1): un tasto 0,1 s prima di un comando dell'allerta vale anche come premuto
  dopo il comando; il tasto nello stesso decimo del ripristino di fine allerta vale.

Cosa controlla: senza scelta la velocita' della VMC a ogni istante (transizioni con le finestre dei comandi; i comandi
della Free con 1,2 s di margine e il giro di conferma, R_P23_ciclo) e la velocita' finale; con una scelta la
velocita' a ogni istante PRIMA della scelta e la velocita' finale (dopo la scelta le finestre di rimando, ritorno e
memorizzazione sono quelle della Classe A: qui non sono ripetute).

Punti da decidere (esito «da_decidere», rapporto g6-d):
- QD1 Umidita' che parte con la Free sospesa: Velocita' 1 [NOTA 3] dopo 24 s (G19/B19, lettura principale) o dopo
  i 28 s dell'Umidita' (G6, A21 «AVVIO VMC ... TIMING 28 SECONDI»).
- QD2 avviso e ripresa con un'allerta di priorita' piu' alta in corso (Congelamento, Δ Temp., Lim. Δ PdR, e per la
  ripresa gli Inquinanti) quando le condizioni cambiano: A) i 24 s (20 s) contano dal cambio delle condizioni (B15/B19
  «TEMPERATURA ESTERNA ... VELOCITA' 0 [NOTA 2] - TIMING 24 SECONDI», lettura principale); B) contano dalla fine di
  quell'allerta, cioe' da quando la VMC ha eseguito il suo ripristino (A29/A30 «AD ALLERTA TERMINATA ...», C6-F6:
  durante l'allerta la VMC la comanda l'allerta).
- QD3 Velocita' 0 nell'attesa dell'avvio del Lim. Δ PdR con la Free sospesa: A29 «NON CAMBIA NULLA» (principale) o F6
  «LA VELOCITA' SCELTA VIENE RIPRISTINATA A FINE ALLERTA» (resta 0, la ripresa e' annullata).
- QD4 Velocita' 1 con la Free sospesa e la VMC gia' a Velocita' 1 [NOTA 3] (Inquinanti o Umidita'): E6 «NON CAMBIA
  NULLA» (principale) o A29 «UN'ALTRA VELOCITA' ... ANNULLA LA RIPRESA» (resta 1).
- QD7 Velocita' 1 scelta con la Free sospesa nell'attesa dell'avvio degli Inquinanti o dell'Umidita' (avvio diverso
  da 0; VMC ferma): A) A29 «UN'ALTRA
  VELOCITA' SCELTA DURANTE L'ATTESA DELLA RIPRESA ... ANNULLA LA RIPRESA ... CON INQUINANTI LA VELOCITA' SCELTA VIENE
  MEMORIZZATA DALL'ALLERTA INQUINANTI» (resta 1, principale); B) e' la velocita' che gli Inquinanti danno con la Free
  sospesa (E15/E19 «VELOCITA 1 [NOTA 3]», E6 «SCEGLIERE VELOCITA' 1 ... NON CAMBIA NULLA»): a fine Inquinanti torna la
  Free sospesa (0) o la ripresa.
- QD6 avviso della Free con l'Umidita' gia' in corso e [Set Velocita' Umidita' di Avvio] su Velocita' 0: B19 «CON
  ALLERTA UMIDITA': VELOCITA' 1 [NOTA 3]» (principale) o A21 «CON [Set Velocita' Umidita' di Avvio] SU VELOCITA' 0 LA
  VMC RESTA FERMA» (Velocita' 0).

Scelte (giro 7, 17-12-2026, modello_scelte.SCELTE; proposte consigliate del rapporto g6-d, Vuby non ha ancora
risposto): QD1 = B (28 s), QD2 = C (quello che fa il codice: dalla fine dell'allerta, salvo la ripresa dopo il Lim. Δ
PdR che conta dal cambio delle condizioni; lettura 'C' di LETTURE, _qd2), QD6 = B (Velocita' 0), QD7 = A (resta 1).
Giro 8 (g8-mod2): QD4 = A (E6 «NON CAMBIA NULLA», la cella scritta per la VMC gia' a Velocita' 1; nell'intera classe il
codice fa B in 16 casi), con l'etichetta di lettura 'QD4=A' sulla lettura principale. QD3 resta da decidere (nessun
caso, nessuna proposta). Ogni lettura di LETTURE ha le etichette
delle sue lettere (etichette()); vale la lettura con le lettere scelte, le altre danno «sbagliato» con il motivo della
scelta. Cambiare una scelta = una lettera in modello_scelte.SCELTE.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import modello as M  # noqa: E402
import modello_scelte as S  # noqa: E402  (scelte QD1, QD2, QD6, QD7: modello_scelte.SCELTE)
import dominio_d as D  # noqa: E402

REGOLE = {
    'D_MESE_N': 'A14/A17, B14-G14, B17-G17', 'D_FAV': 'righe 16/18 (B16 >=, B18 <=)',
    'D_AVVISO': 'B15/B19, A29/A30 (TIMING 24 s, 20 s con allarme inquinamento)',
    'D_RIPRESA': 'A29/A30 «AD ALLERTA TERMINATA RIPRESA AUTOMATICA DELLA VELOCITA\'» TIMING 20/24 s',
    'D_SOSPESA': 'righe 15/19 C-G, A21, A28', 'D_PRIORITA': 'A3-A21, A25',
    'D_SCELTA_FREE': 'A29', 'D_SCELTA_ZERO': 'A29, A21, D6, E6, C6, F6, decisione 11',
    'D_SCELTA_ALTRA': 'A29, B6-B13, C6-F6, A21', 'D_PERSA': 'A27 N.B., conferma C3', 'D_DECIMO': 'decisioni 2 e 7, C1',
}
DOMANDE = {
    'QD1': 'Umidita\' con la Free sospesa: Velocita\' 1 [NOTA 3] dopo 24 s (G19/B19) o dopo 28 s (G6, A21)',
    'QD2': 'avviso/ripresa con un\'allerta piu\' alta in corso: 24 s dal cambio delle condizioni (B15/B19) o dalla '
           'fine dell\'allerta (A29/A30 «AD ALLERTA TERMINATA», C6-F6)',
    'QD3': 'Velocita\' 0 nell\'attesa dell\'avvio del Lim. Δ PdR con la Free sospesa: A29 «NON CAMBIA NULLA» o F6 '
           '(resta 0)',
    'QD4': 'Velocita\' 1 con la Free sospesa e la VMC gia\' a 1 [NOTA 3]: E6 «NON CAMBIA NULLA» o A29 «UN\'ALTRA '
           'VELOCITA\' ... ANNULLA LA RIPRESA»',
    'QD7': 'Velocita\' 1 nell\'attesa dell\'avvio degli Inquinanti con la Free sospesa: A29 «ANNULLA LA RIPRESA» '
           '(resta 1) o E15/E19/E6 velocita\' degli Inquinanti (non cambia nulla)',
    'QD6': 'avviso della Free con l\'Umidita\' in corso e avvio su Velocita\' 0: B19 Velocita\' 1 [NOTA 3] o A21 '
           '«LA VMC RESTA FERMA»',
    'QD8': 'Free scelta con condizioni sfavorevoli e rimandata dopo l\'arrivo di un comando dell\'automazione (A27 N.B. '
           '«QUANDO IL COMANDO E\' ARRIVATO LA SCELTA VIENE RIMANDATA»): il TIMING di 24 s di A29 conta dalla scelta '
           '(A) o da quando Home Assistant legge la Free rimandata nella VMC (B; giro 10, rapporto g9-d par. 5.1)',
}
TOL = M.TOL             # comando dell'allerta al TIMING esatto (registro al centesimo)
TOLF = 1.2              # comando della Free (avviso, ripresa): la Free controlla le condizioni al secondo (+0,2 s)
LETTURE = [dict(qd2=q, umid=u, a0=a) for q in ('A', 'B', 'C') for u in (24.0, 28.0) for a in ('V1', 'V0')]


def etichette(rd):
    """Etichette della lettura rd: QD2 (lettura B), QD2C (lettura C), QD1 (28 s, B), QD6 (Velocita' 0, B); la lettura A
    di ogni domanda ha l'etichetta di lettura 'QDn=A' (modello_scelte.lettura): con le scelte di modello_scelte.SCELTE
    vale solo la lettura con le lettere scelte (nei casi in cui la domanda non si pone le letture coincidono)."""
    out = []
    out.append({'A': S.lettura('QD2', 'A'), 'B': 'QD2', 'C': 'QD2C'}[rd['qd2']])
    out.append('QD1' if rd['umid'] != 24.0 else S.lettura('QD1', 'A'))
    out.append('QD6' if rd['a0'] != 'V1' else S.lettura('QD6', 'A'))
    return out


def lettura_scelta():
    """La lettura delle scelte di modello_scelte.SCELTE (per i motivi di un caso sbagliato)."""
    for rd in LETTURE:
        if not S.giudica(etichette(rd))[1]:
            return rd
    return LETTURE[0]


def _qd2(c, rd, sosp):
    """Lettera di QD2 per il cambio della Free (sosp: la Free e' sospesa, quindi il cambio e' una ripresa): la lettura
    C e' la B salvo la ripresa dopo il Lim. Δ PdR, che conta dal cambio delle condizioni (A)."""
    if rd['qd2'] == 'C':
        return 'A' if (sosp and c['A'] == 'PDR') else 'B'
    return rd['qd2']


# --------------------------------------------------------------------------------------------- condizioni e Free
def condizioni(c):
    """Cambi delle condizioni della Free [(istante, favorevole)] dal profilo e dai sensori dell'allerta."""
    A, prof, Mo = c['A'], c['prof'], c['M']
    fav0 = prof in ('FF', 'FS')
    out = [(0.0, fav0)]
    if A in ('CONG', 'DELTA'):
        out.append((c['t_on'], Mo == 'C'))      # temperatura esterna dell'allerta sotto l'interna
    if A in ('CONG', 'DELTA', 'PDR'):
        out.append((c['t_off'], prof in ('FF', 'SF')))
    if c.get('t_x') is not None and A in ('NESSUNA', 'CO2', 'UMID'):
        out.append((c['t_x'], False))
    if c.get('t_f') is not None and A in ('NESSUNA', 'CO2', 'UMID'):
        out.append((c['t_f'], True))
    out.sort(key=lambda x: x[0])
    # togli i cambi che non cambiano nulla
    res = [out[0]]
    for t, f in out[1:]:
        if f != res[-1][1]:
            res.append((t, f))
    return res


def _attiva(c, t):
    """Allerta (sensore oltre soglia o allerta in corso) all'istante t: [t_on, t_e)."""
    return c['A'] != 'NESSUNA' and c['t_on'] - 1e-9 <= t < c['t_e'] - 1e-9


def cambi_free(c, rd):
    """Cambi dello stato «Free sospesa»: [(lo, hi, sospesa)] (D_AVVISO, D_RIPRESA; QD2)."""
    if c['mese'] != 'P':
        return []
    cond = condizioni(c)
    sosp = c['prof'] in ('SS', 'SF')
    out = []
    for i, (tc, fav) in enumerate(cond[1:], 1):
        if fav == sosp:
            # cambio verso lo stato opposto: parte il timer
            start = tc
            if _qd2(c, rd, sosp) == 'B' and c['A'] != 'NESSUNA' and c['t_on'] - 1e-9 <= tc <= c['t_e'] + 1e-9:
                blocca = ('CONG', 'DELTA', 'PDR') if not sosp else ('CONG', 'DELTA', 'PDR', 'CO2')
                if c['A'] in blocca:
                    # allerta terminata: ripristino eseguito dalla VMC (subito se la VMC ha gia' quella velocita')
                    v_all = {'CONG': 0, 'DELTA': 1, 'PDR': 0, 'CO2': 1 if sosp else 7}[c['A']]
                    start = c['t_e'] + (c['L'] if v_all != (0 if sosp else 7) else 0.0)
            inq = c['A'] == 'CO2' and (_attiva(c, start) or _attiva(c, start + D.T_AVVISO_INQ))
            lo = start + (D.T_AVVISO_INQ if inq else D.T_AVVISO)
            hi = start + D.T_AVVISO
            nxt = cond[i + 1][0] if i + 1 < len(cond) else None
            if nxt is not None and nxt < hi:
                continue            # le condizioni tornano prima dello scadere: niente cambio
            out.append((lo, hi, not sosp))
            sosp = not sosp
    return out


def sospesa(c, rd, t, cf=None):
    """Free sospesa all'istante t (dopo la finestra del cambio)."""
    if c['mese'] != 'P':
        return False
    s = c['prof'] in ('SS', 'SF')
    for lo, hi, v in (cf if cf is not None else cambi_free(c, rd)):
        if t >= hi - 1e-9:
            s = v
    return s


def umid_attiva(c, rd, t, cf):
    """Umidita' che comanda la VMC all'istante t: (attiva, partita con la Free sospesa)."""
    if c['A'] != 'UMID':
        return False, False
    in_sosp = sospesa(c, rd, c['t_on'], cf)
    inizio = c['t_on'] + (rd['umid'] if in_sosp else D.T_ON['UMID'])
    return inizio - 1e-9 <= t < c['t_e'] - 1e-9, in_sosp


def bersaglio(c, rd, t, cf):
    """Velocita' che il Foglio vuole all'istante t (D_PRIORITA)."""
    A = c['A']
    s = sospesa(c, rd, t, cf)
    if A == 'CONG' and c['t_on'] - 1e-9 <= t < c['t_e'] - 1e-9:
        return 0
    if A == 'DELTA' and c['t_a'] - 1e-9 <= t < c['t_e'] - 1e-9:
        return 1
    if A == 'CO2' and c['t_a'] - 1e-9 <= t < c['t_e'] - 1e-9:
        return 1 if s else 7
    if A == 'PDR' and c['t_a'] - 1e-9 <= t < c['t_e'] - 1e-9:
        return 0
    if not s:
        return 7
    att, in_sosp = umid_attiva(c, rd, t, cf)
    if att:
        if c['avvio'] == 0 and (in_sosp or rd['a0'] == 'V0'):
            return 0
        return 1
    return 0


def punti(c, rd, cf):
    """Istanti dei comandi del Foglio: (lo, hi, tolleranza, ciclo, nome)."""
    A = c['A']
    out = []
    if A != 'NESSUNA':
        out.append((c['t_a'], c['t_a'], TOL, False, f'avvio {A}'))
        out.append((c['t_e'], c['t_e'], TOL, True, f'fine {A}'))
    if A == 'UMID':
        in_sosp = sospesa(c, rd, c['t_on'], cf)
        if in_sosp:
            out.append((c['t_on'] + rd['umid'], c['t_on'] + rd['umid'], TOL, False, 'Umidita\' [NOTA 3]'))
    for lo, hi, v in cf:
        out.append((lo, hi, TOLF, False, 'avviso Free' if v else 'ripresa Free'))
    out.sort(key=lambda x: x[0])
    return out


def base(c, rd):
    """Alternativa senza scelta della lettura rd (Alt di modello.py) e velocita' iniziale attesa."""
    cf = cambi_free(c, rd)
    L = c['L']
    a = M.Alt('base ' + rd['qd2'] + (' umid28' if rd['umid'] != 24.0 else '') + (' a0=V0' if rd['a0'] != 'V1' else ''))
    a.amb = etichette(rd)
    v0 = bersaglio(c, rd, 0.0, cf)
    v = v0
    for lo, hi, tol, ciclo, nome in punti(c, rd, cf):
        nv = bersaglio(c, rd, hi + 1e-6, cf)
        if nv != v:
            M._ha(a, lo + L - 0.05, hi + tol + L, nv, nome, ciclo=ciclo)
            v = nv
    a.finale = bersaglio(c, rd, c['end'], cf)
    a._v0 = v0
    a._cf = cf
    return a


# --------------------------------------------------------------------------------------------- scelta
def _finali(c, rd, cf, t, F):
    """Velocita' finali ammesse con la scelta all'istante t (lettura rd): [(velocita', etichetta o None, regola)]."""
    A, cc, src = c['A'], c['c'], c['src']
    fin0 = bersaglio(c, rd, c['end'], cf)       # senza scelta (D_SCELTA_FREE, «NON CAMBIA NULLA»)
    fase = D.fase(c, t)
    s = sospesa(c, rd, t, cf)
    if cc == 7:
        return [(fin0, None, 'D_SCELTA_FREE')]
    if A == 'UMID' and fase == 'attesa_fine' and sospesa(c, rd, c['t_on'], cf) and sospesa(c, rd, t, cf) and cc == (0 if c['avvio'] == 0 else 1):
        # decisione 11, A27 N.B. «SALVO LA VELOCITA' DELL'ALLERTA SCELTA NELL'ATTESA DELLA FINE DI ... UMIDITA'»: con
        # l'Umidita' partita con la Free sospesa la sua velocita' e' 1 [NOTA 3] (0 con l'avvio su Velocita' 0, A21)
        return [(fin0, None, 'decisione 11')]
    if cc == 0:
        if A == 'CONG' and fase in ('durante', 'attesa_fine'):
            return [(fin0, None, 'C6')]
        if A == 'PDR' and fase in ('durante', 'attesa_fine'):
            return [(fin0, None, 'F6, decisione 11')]
        if A == 'PDR' and fase == 'attesa_avvio':
            return [(fin0, None, 'A29'), (0, 'QD3', 'F6')] if s else [(0, None, 'F6')]
        if s:
            if A in ('DELTA', 'CO2') and fase in ('durante', 'attesa_fine'):
                return [(0, None, 'A29/D6/E6')]
            return [(fin0, None, 'A29/A21')]
        return [(0, None, 'B6-B13, D6, E6, A21')]
    if cc == 1:
        if A == 'DELTA' and fase in ('durante', 'attesa_fine'):
            return [(fin0, None, 'D6')]
        if s and fase == 'attesa_avvio' and (A == 'CO2' or (A == 'UMID' and c['avvio'] != 0)):
            return [(1, S.lettura('QD7', 'A'), 'A29, A28'), (fin0, 'QD7', 'E6/E15/E19/G19')]
        if s and A == 'CO2' and fase in ('durante', 'attesa_fine'):
            return [(fin0, S.lettura('QD4', 'A'), 'E6'), (1, 'QD4', 'A29')]
        if s and A == 'UMID' and umid_attiva(c, rd, t, cf)[0] and c['avvio'] != 0:
            return [(fin0, S.lettura('QD4', 'A'), 'E6/A21'), (1, 'QD4', 'A29')]
    return [(cc, None, 'D_SCELTA_ALTRA')]


def finali(c, rd, cf, F):
    t, src = c['t_c'], c['src']
    out = list(_finali(c, rd, cf, t, F))
    if c['c'] == 7:
        # QD8 (giro 10, g10-mod; rapporto g9-d par. 5.1): Free scelta e rimandata dall'automazione dopo l'arrivo di un
        # comando in viaggio (A27 N.B.); con la lettura B i 24 s di A29 (20 con gli Inquinanti) contano da quando Home
        # Assistant legge la Free rimandata: se il ritorno a Velocita' 0 arriva dopo la fine dello scenario la Free resta
        # la velocita' finale osservata (lettura B, etichetta 'QD8'; la lettura A e' la principale)
        t_r = next((tt for tt, v, o in F.cmd if o == 'ha' and v == 7 and tt > t + M.EPS), None)
        t_rl = F.lettura(t_r, 7) if t_r is not None else None
        if t_rl is not None and t_rl + D.T_AVVISO_INQ + c['L'] - TOLF < c['end'] < t_rl + D.T_AVVISO + c['L'] + TOLF:
            out.append((7, 'QD8', 'A29 dal rimando (QD8 B)'))
    # D_DECIMO: un tasto 0,1 s prima di un comando dell'allerta o della Free vale anche come premuto dopo
    ks = [c['t_a'], c['t_e']] if c['A'] != 'NESSUNA' else []
    ks += [hi for lo, hi, v in cf] + [lo for lo, hi, v in cf]
    for K in ks:
        if K - M.DEC - M.EPS <= t < K + M.EPS:
            out += _finali(c, rd, cf, K + 1e-6, F)
    # comandi della Free con il loro margine (TOLF): la scelta nella finestra del comando vale prima e dopo
    for lo, hi, v in cf:
        if lo - M.EPS <= t <= hi + TOLF + c['L']:
            out += _finali(c, rd, cf, lo - 1e-3, F) + _finali(c, rd, cf, hi + TOLF + c['L'] + 1e-3, F)
    # punto 9 del 16-12 (secondo insieme, deciso; R_P9_avvio di modello.py), giro 8 (g8-d2): tasto della finestra
    # Telecomando con la velocita' dell'allerta nello stesso istante in cui parte l'allerta con attesa d'avvio: vale come
    # velocita' in uso, a fine allerta resta (anche con la Free sospesa: i 16 casi del controllo completo di QD4)
    if c['A'] in ('DELTA', 'CO2', 'PDR', 'UMID') and src == 'card_u' and abs(t - c['t_a']) < 1e-6:
        v_prima = bersaglio(c, rd, c['t_a'] - 1e-3, cf)
        v_all = bersaglio(c, rd, c['t_a'] + 1e-6, cf)
        if c['c'] == v_all and c['c'] != v_prima:
            out.append((c['c'], None, 'punto 9'))
    # decisione 7: tasto della finestra Telecomando nello stesso decimo del ripristino di fine allerta: vale il tasto
    if c['A'] != 'NESSUNA' and src == 'card_u' and c['t_e'] - M.DEC - M.EPS <= t < c['t_e'] + M.EPS:
        out.append((c['c'], None, 'decisione 7'))
    if src == 'press':
        # D_PERSA, come modello._press (A27 N.B., decisioni 3 e 6, conferma C3): la velocita' che la VMC ha gia' non
        # cambia nulla; la scelta puo' andare persa se dura meno di 1 s, se e' la velocita' di un comando ancora in
        # viaggio (anche quando Home Assistant la legge), se e' quella che Home Assistant vede gia', o se dura meno di
        # una lettura (5 s) senza letture certe in mezzo
        cc, L = c['c'], c['L']
        fin0 = bersaglio(c, rd, c['end'], cf)
        if F.prima_della_scelta(t, cc) == cc:
            return [(fin0, None, 'D_PERSA (stessa velocita\')')]
        pc = F.cambio_dopo_scelta(t, cc)
        t_fine = pc[0] if pc else c['end']
        dur = t_fine - t
        t_vis = F.lettura(t, cc, fino=t_fine)
        vista_ha = F.v0
        for tt, x in F.raw:
            if tt < t - 1e-9:
                vista_ha = x
        in_viaggio = F.comando_in_viaggio(t, L)
        in_viaggio_let = F.comando_in_viaggio(t_vis, L) if t_vis is not None else set()
        certe = [x for x in F.letture_veloci() if t + 0.1 < x < t_fine - 0.1]
        if c['A'] != 'NESSUNA':
            for x, T in ((c['t_a'], D.T_ON[c['A']]), (c['t_e'], D.T_OFF[c['A']])):
                if T > 0 and t + 0.05 < x < t_fine - 0.05:
                    certe.append(x)
        if dur < M.RL or cc in in_viaggio or cc in in_viaggio_let or cc == vista_ha or (dur < M.RS and not certe):
            out.append((fin0, None, 'D_PERSA'))
    return out


# --------------------------------------------------------------------------------------------- valutazione
def _prova(c, F, rd):
    a = base(c, rd)
    motivi = []
    if F.v0 != a._v0:
        motivi.append(f'PREP: VMC a {F.v0} all\'inizio invece di {a._v0}')
    fine_conf = c['end'] if c.get('src') is None else c['t_c'] - 0.1
    diff = M.confronta(a, F, fine_conf)
    if not diff:
        diff_r = None
    else:
        r = M.rilassa(a)
        diff_r = M.confronta(r, F, fine_conf) if r is not None else diff
        if not diff_r:
            a = r
            diff = []
    if c.get('src') is None:
        fins = [(a.finale, None, 'senza scelta')]
    else:
        fins = finali(c, rd, a._cf, F)
    ok_fin = [x for x in fins if x[0] == F.finale]
    return a, motivi, diff, fins, ok_fin


def valuta(c, grezzo):
    if grezzo.get('error'):
        return dict(esito='sbagliato', motivi=['ERR: errore dello scenario: ' + str(grezzo['error'])[-300:]],
                    istanti_diversi=-1)
    F = M.Fatti(grezzo, c['s0'])
    prove = []
    for rd in LETTURE:
        a, motivi, diff, fins, ok_fin = _prova(c, F, rd)
        if not motivi and not diff and ok_fin:
            for best in ok_fin:
                lab = list(a.amb) + ([best[1]] if best[1] is not None else [])
                # etichette -> scelte (modello_scelte.giudica): rimaste (domande senza scelta), respinte
                rim, resp = S.giudica(lab)
                prove.append((len(resp), len(rim), rim, resp, a, rd, best))
    if prove:
        prove.sort(key=lambda x: (x[0], x[1]))
        n_resp, n_rim, rim, resp, a, rd, best = prove[0]
        tr = 'transizioni: ' + '; '.join(f'{x.lo:.2f}-{x.hi:.2f}->{x.v}' for x in a.tr)
        if not n_resp and not n_rim:
            return dict(esito='giusto', motivi=[], istanti_diversi=0)
        if not n_resp:
            return dict(esito='da_decidere', motivi=[f'{q}: {DOMANDE[q]}' for q in sorted(set(rim))] + [tr],
                        istanti_diversi=0)
        # il codice segue solo letture non scelte (modello_scelte.SCELTE)
        return dict(esito='sbagliato', motivi=[S.motivo(d, x, f'{a.nome}, {best[2]}') for d, x in resp] + [tr],
                    istanti_diversi=0)
    # sbagliato: motivi della lettura delle scelte
    rd = lettura_scelta()
    a, motivi, diff, fins, ok_fin = _prova(c, F, rd)
    if not ok_fin:
        motivi.append(f'FIN: velocita\' finale {F.finale}, ammesse {sorted(set(x[0] for x in fins))} '
                      f'({"; ".join(sorted(set(x[2] for x in fins)))})')
    if diff:
        motivi.append(f'IST: {len(diff)} istanti diversi, primo a {diff[0][0]:.1f} s (VMC a {diff[0][1]}, ammesse '
                      f'{sorted(M.permessi(a, F.v0, diff[0][0], getattr(a, "_arr", None)))})')
    motivi.append('modello: ' + '; '.join(f'{x.lo:.2f}-{x.hi:.2f}->{x.v}' for x in a.tr))
    return dict(esito='sbagliato', motivi=motivi, istanti_diversi=len(diff))
