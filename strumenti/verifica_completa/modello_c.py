"""Modello del Foglio Logiche per la Classe C (una allerta, due scelte) - giro 6, 17-12-2026.

Scritto SOLO dal Foglio in vigore (Versione del 16-12-2026: celle C6, D6, E6, F6, G6, C7-G13, A21, A27, A28), dalle
decisioni 1-14 (REGOLE.md) e da decisioni.md; nessuna riga del codice dell'automazione e' stata letta. Riusa del
modello della Classe A solo le costanti del Foglio (TIMING), le letture delle celle (imposta, propria, _fine) e i
FATTI osservati del simulatore (modello.Fatti: comandi ricevuti dalla VMC finta, cambi di velocita', letture di Home
Assistant), senza cambiarli.

Cosa controlla (meno della Classe A, che confronta ogni istante; scritto nel rapporto g6-c):
  1. FIN: la velocita' finale (fine dello scenario, 37 s dopo l'ultimo comando o l'ultima scelta);
  2. DUR: la velocita' della VMC 0,05 s prima del rientro del sensore, quando l'ultima scelta fatta prima del rientro
     (o il comando d'avvio) e' abbastanza lontana da essere finita: TIMING della memorizzazione o del riavvio + tempo
     della VMC + giro di conferma (A27 N.B. «CIRCA 5 SECONDI») + 1,3 s, piu' 5,15 s se la scelta viene dall'App
     (Home Assistant legge la velocita' ogni 5 secondi). Qui si vede la velocita' che l'allerta impone (C6, D6, F6) e
     la regola di A21 «LA VELOCITA' 0 SCELTA DOPO VIENE MEMORIZZATA E LA VMC RESTA FERMA»;
  3. LET: una scelta dall'App che Home Assistant non legge mai, quando A27 N.B. non permette di perderla.

Le due scelte si leggono in ordine di tempo con una memoria (velocita' da rimettere a fine allerta), la velocita'
della VMC secondo il Foglio e la scelta in attesa di memorizzazione (D6/A21 4 s, E6 8 s, F6 16 s). Ogni scelta passa
per la sua fase (prima, attesa dell'avvio, durante, attesa della fine, dopo; un istante nello stesso decimo di un
comando o del rientro vale nelle due fasi: decisioni 2 e 7, conferma C1). Una scelta dall'App puo' andare persa solo
nei casi di A27 N.B. (meno di 1 s, la velocita' che la VMC ha ancora, la velocita' di un comando in viaggio, conferma
C3): allora si provano le due letture (presa e persa). Esito: giusto se il grezzo segue una lettura principale;
da_decidere se segue solo una lettura con un'etichetta QC (punti dove il Foglio permette piu' risposte: DOMANDE);
sbagliato altrimenti.

Scelte (giro 7, 17-12-2026, modello_scelte.SCELTE): QC1-QC6 = A (proposte consigliate del rapporto g6-c, Vuby non ha
ancora risposto); giro 9 (21-12-2026, g9-mod): QC7 = C (ordine di un tasto della finestra Telecomando e di una scelta
dall'App senza nessuna lettura di Home Assistant fra le due: valgono i due ordini); giro 10 (22-12-2026, g10-mod): QC8 = C
(qc8: scelta dall'App con in viaggio una copia di un comando dell'automazione che arriva dopo; Home Assistant non
distingue l'arrivo della copia da una scelta nuova: la scelta puo' essere rimandata o persa). L'etichetta QCn segna la lettura B, l'etichetta di lettura 'QCn=A' la lettura A nella situazione della
domanda: un'alternativa della lettera scelta vale come principale (giusto), una della lettera non scelta non e' piu'
accettata (sbagliato, con il motivo che nomina la scelta). Cambiare una scelta = una lettera in modello_scelte.SCELTE.
"""
from __future__ import annotations

import itertools
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import modello as M  # noqa: E402
import modello_scelte as S  # noqa: E402  (scelte QC1-QC9: modello_scelte.SCELTE; QC9 giro 12: _qc9)

T_MEM = {'CONG': 0.0, 'DELTA': 4.0, 'CO2': 8.0, 'PDR': 16.0, 'UMID': 4.0}
T_RIAV = {'CO2': 8.0, 'UMID': 4.0}      # A27 (Inquinanti: riavvio a Velocita' 1 dopo 8 s), A21 (Umidita' da 0: 4 s)
GIRO = 5.0                              # A27 N.B. «PUO' PARTIRE FINO A CIRCA 5 SECONDI DOPO IL SUO TIMING»
MARG = 1.3
EPS = 1e-6

REGOLE_C = {
    'RC_ultima': ('A27 «SE NEL FRATTEMPO SI SCEGLIE UN\'ALTRA VELOCITA\' ... LA SCELTA VIENE GESTITA DALLE REGOLE '
                  'SOPRA», A27 N.B. «CONTA L\'ULTIMO TASTO PREMUTO»', 'le due scelte si applicano in ordine: '
                  'la seconda e\' gestita dalle regole della sua fase a partire dallo stato lasciato dalla prima'),
    'RC_uso': ('A27 N.B. «UNA VELOCITA\' SCELTA NEGLI ULTIMI SECONDI DI UN\'ATTESA VALE ANCHE SE NON E\' ANCORA STATA '
               'LETTA», F6 «UNA VELOCITA\' SCELTA NELL\'ATTESA DELL\'AVVIO ... RIPRISTINATA A FINE ALLERTA», C6 «UN '
               'TASTO ... PREMUTO PRIMA DEL CONGELAMENTO E\' LA VELOCITA\' IN USO»', 'scelte prima dell\'avvio: '
               'l\'ultima e\' la velocita\' in uso all\'avvio'),
    'RC_cong': ('C6', 'durante il Congelamento una velocita\' diversa da 0 va in memoria (a fine allerta va alla '
                'velocita\' scelta) e la VMC resta a 0; la Velocita\' 0 non cambia nulla'),
    'RC_delta': ('D6', 'Δ Temp.: la velocita\' cambiata e\' memorizzata dopo 4 s e impostata a fine allerta (se '
                 'l\'allerta finisce prima, resta la velocita\' scelta); la VMC torna a 1; scegliere Velocita\' 1 non '
                 'cambia la memoria'),
    'RC_inq': ('E6, A27, decisione 1', 'Inquinanti: la velocita\' cambiata e\' memorizzata (8 s) e mantenuta; la '
               'Velocita\' 0 ferma la VMC, riavvio a 1 dopo 8 s e a fine allerta Velocita\' 0; Velocita\' 1 con la VMC '
               'gia\' a 1 non cambia nulla (E6, punto 6)'),
    'RC_pdr': ('F6', 'Lim. Δ PdR: la velocita\' cambiata e\' memorizzata (16 s) e ripristinata a fine allerta, la VMC '
               'torna a 0; la Velocita\' 0 non cambia nulla'),
    'RC_umid': ('A21, G7-G13', 'Umidita\' partita da 0: la velocita\' di avvio non cambia nulla; la Velocita\' 0 la '
                'ferma e la fa ripartire alla velocita\' di avvio dopo 4 s, salvo se prima si e\' tenuta almeno 4 s una '
                'velocita\' diversa da quella di avvio (Velocita\' 0 memorizzata, VMC ferma anche a fine Umidita\'); '
                'altra velocita\' memorizzata dopo 4 s e mantenuta. Gia\' in moto: ogni velocita\' memorizzata, anche 0'),
    'RC_attesa_fine': ('decisione 11, A27 N.B., A28 N.B.', 'nell\'attesa della fine la velocita\' dell\'allerta (Δ 1, '
                       'PdR 0, Umidita\' da 0 la velocita\' di avvio) non cambia nulla; un\'altra velocita\' resta '
                       '(Inquinanti: la ripresa non avviene)'),
    'RC_dopo': ('decisione 7, A27 N.B.', 'dal comando di fine in poi la scelta resta (tasto nello stesso istante del '
                'ripristino: vale il tasto; comando in viaggio: la scelta viene rimandata)'),
    'RC_persa': ('A27 N.B., decisioni 3 e 6, conferma C3', 'una scelta dall\'App o dal telecomando della VMC va persa '
                 'solo se dura meno di 1 s, se e\' la velocita\' che la VMC ha ancora o quella di un comando in '
                 'viaggio (anche partito dopo, prima della lettura)'),
    'RC_ordine': ('A27 N.B. «CONTA L\'ULTIMO TASTO PREMUTO», A27 «HOME ASSISTANT LEGGE LA VELOCITA\' OGNI 5 SECONDI», '
                  'domanda QC7', 'un tasto della finestra Telecomando e una scelta dall\'App senza nessuna lettura di '
                  'Home Assistant fra i due (meno di 5 s, nessuna lettura certa ne\' cambio letto in mezzo, App letta '
                  'dopo il tasto): l\'ordine vero non e\' visibile, la scelta dall\'App puo\' contare anche dall\'altra '
                  'parte del tasto (QC7 = C)'),
    'RC_latenza': ('A27 N.B. «QUANDO IL COMANDO E\' ARRIVATO LA SCELTA VIENE RIMANDATA», domanda QC8', 'scelta dall\'App '
                   'con in viaggio una copia di un comando dell\'automazione (VMC gia\' alla sua velocita\') che arriva '
                   'dopo: Home Assistant, con la latenza misurata da una lettura che puo\' essere una scelta dall\'App, '
                   'puo\' prendere l\'arrivo della copia per una scelta nuova (la scelta dall\'App si perde, QC8 = B/C)'),
    'RC_arrivo': ('A27 N.B. «QUANDO IL COMANDO E\' ARRIVATO LA SCELTA VIENE RIMANDATA», domanda QC11', 'scelta dall\'App '
                  'con la velocita\' di un comando dell\'automazione mandato prima di un\'altra scelta dall\'App e letta poco '
                  'dopo, senza tasti in mezzo: Home Assistant vede le letture dell\'arrivo del comando e puo\' prenderla '
                  'per quello (la scelta si perde e viene rimandata quella di prima, QC11 = B/C)'),
    'RC_tasto_viaggio': ('A27 N.B. «... O LA STESSA VELOCITA\' DI UN COMANDO DELL\'AUTOMAZIONE ANCORA IN VIAGGIO», domanda '
                         'QC13', 'scelta dall\'App uguale a un tasto della finestra Telecomando ancora in viaggio, letta '
                         'prima del suo arrivo: Home Assistant la prende per l\'arrivo del tasto e puo\' perderla (QC13 = B)'),
    'RC_arrivo_tasto': ('A27 N.B. «... O LA STESSA VELOCITA\' DI UN COMANDO DELL\'AUTOMAZIONE O DI UN TASTO DELLA '
                        'FINESTRA TELECOMANDO ANCORA IN VIAGGIO», domanda QC13 (estensione del giro Q2)', 'dopo la '
                        'scelta dall\'App presa per l\'arrivo del tasto (QC13 = B), il vero arrivo del tasto, letto dopo, '
                        'cambia la VMC senza un comando in viaggio per Home Assistant: puo\' valere come una scelta nuova '
                        'dall\'App all\'istante in cui la VMC lo esegue (le stesse letture di una scelta dall\'App fatta '
                        'allora)'),
    'RC_rilettura0': ('A27 N.B. «UNA VELOCITA\' SCELTA DALL\'APP AIR GUARD O DAL TELECOMANDO DELLA VMC CONTA DAL MOMENTO '
                      'IN CUI E\' SCELTA, ANCHE SE HOME ASSISTANT LA LEGGE DOPO», E6, F6, decisione D3 del giro Q2',
                      'Inquinanti: Velocita\' 0 dall\'App dopo un tasto di un\'altra velocita\' premuto dopo la lettura '
                      'della Velocita\' 0, eseguito e mai letto, con la VMC sempre letta a 0: Home Assistant non la vede '
                      'come un cambio e la conosce solo alla rilettura allo scadere dell\'attesa del riavvio (prima '
                      'Velocita\' 0 piu\' 8 s; con la scelta dopo lo scadere, alla prima rilettura dopo l\'esecuzione del '
                      'tasto per il tempo della VMC che conosce); il riavvio puo\' contare da quella rilettura (non '
                      'distingue: valgono le due)'),
    'RC_latenza_tasto': ('A27 N.B. «UNA VELOCITA\' SCELTA DALL\'APP AIR GUARD O DAL TELECOMANDO DELLA VMC UGUALE A '
                         'QUELLA DI UN COMANDO DELL\'AUTOMAZIONE ... PUO\' ESSERE PRESA PER L\'ARRIVO DI QUEL COMANDO», '
                         'regola del giro 12 (QC11 C: se Home Assistant non distingue, valgono le due letture), '
                         'decisione D1 del giro Q2 (estensione di QC13 = B)', 'scelta dall\'App letta con un tasto della '
                         'finestra Telecomando di un\'altra velocita\' ancora in viaggio, con il tempo di risposta della '
                         'VMC noto a Home Assistant piu\' corto di quello vero (misurato su una lettura che era una scelta '
                         'dall\'App): per Home Assistant il tasto e\' gia\' eseguito, e il vero arrivo, letto dopo, ha le '
                         'stesse letture di una scelta dall\'App fatta allora: puo\' valere come una scelta nuova (non '
                         'distingue: valgono le due)'),
    'RC_c1_memoria': ('A21 «LA SI TIENE ALMENO 4 SECONDI (CON UNA SCELTA DALL\'APP AIR GUARD O DAL TELECOMANDO DELLA '
                      'VMC I 4 SECONDI SI CONTANO DA QUANDO HOME ASSISTANT LA LEGGE: AL BORDO, ENTRO UN SECONDO, PUO\' '
                      'VALERE L\'UNA O L\'ALTRA COSA)», D6, E6, conferma C1 («stesso istante» = stesso decimo '
                      'dell\'orologio di Home Assistant, come R_C1_decimo), giro Q4', 'tasto della finestra Telecomando '
                      'di un\'altra velocita\' nello stesso decimo dello scadere della memoria della velocita\' in attesa '
                      '(contato dalla scelta vera e dalla lettura, nello stesso decimo: scelta dall\'App): puo\' essere '
                      'premuto prima dello scadere (la velocita\' di prima non e\' memorizzata) o nello stesso istante '
                      '(memorizzata): valgono le due'),
    'RC_dur': ('C6, D6, F6, E6, A21', 'velocita\' della VMC durante l\'allerta a scelte finite: Congelamento e Lim. Δ PdR '
               '0, Δ Temp. 1, Inquinanti e Umidita\' la velocita\' in uso o scelta (riavvio dopo la Velocita\' 0)'),
}

DOMANDE = {
    'QC1': ('C6, F6 «SE SI SCEGLIE VELOCITA\' 0 NON CAMBIA NULLA (VMC GIA\' FERMA) E A FINE ALLERTA TORNA LA VELOCITA\' DI '
            'PRIMA»', 'Congelamento / Lim. Δ PdR: Velocita\' 0 scelta durante l\'allerta DOPO un\'altra scelta: A) non '
            'cambia nulla, a fine allerta la velocita\' scelta prima (proposta: «NON CAMBIA NULLA» e\' la lettura piu\' '
            'letterale); B) «TORNA LA VELOCITA\' DI PRIMA» = quella di prima dell\'allerta (la prima scelta si annulla)'),
    'QC2': ('D6 «SCEGLIERE VELOCITA\' 1 NON CAMBIA LA MEMORIA», A21 «LA STESSA VELOCITA\' DI AVVIO NON CAMBIA NULLA»',
            'Δ Temp. / Umidita\' partita da 0: velocita\' dell\'allerta scelta durante l\'allerta meno di 4 s dopo '
            'un\'altra scelta (non ancora memorizzata): A) la prima scelta viene memorizzata lo stesso (a fine allerta '
            'la prima scelta; proposta, lettura letterale di «NON CAMBIA»); B) la memorizzazione si annulla (a fine '
            'allerta la velocita\' di prima dell\'allerta)'),
    'QC3': ('A21 «LA STESSA VELOCITA\' DI AVVIO NON CAMBIA NULLA»', 'Umidita\' partita da 0: velocita\' di avvio scelta '
            'DOPO che un\'altra scelta e\' stata memorizzata (4 s): A) non cambia nulla, a fine Umidita\' la velocita\' '
            'memorizzata (proposta, come D6 per il Δ Temp.); B) e\' una velocita\' cambiata: memorizzata, a fine '
            'Umidita\' la velocita\' di avvio'),
    'QC4': ('A27 N.B. «UNA VELOCITA\' SCELTA DALL\'APP AIR GUARD O DAL TELECOMANDO DELLA VMC, CHE HOME ASSISTANT NON '
            'VEDE, VIENE LETTA E RIMANDATA», C6 «UN TASTO ... PREMUTO PRIMA DEL CONGELAMENTO E\' LA VELOCITA\' IN USO»',
            'scelta dall\'App letta da Home Assistant in una fase successiva (dopo l\'avvio, il rientro o il comando di '
            'fine) o dopo l\'altra scelta: A) conta dall\'istante in cui e\' fatta (ordine delle scelte; proposta, '
            'come la Classe A); B) conta dall\'istante in cui Home Assistant la legge. Giro 9: l\'ordine fra la scelta '
            'dall\'App e un tasto della finestra Telecomando senza nessuna lettura in mezzo e\' della QC7; alla QC4 '
            'restano la fase (avvio, rientro, fine: istanti in cui Home Assistant rilegge la velocita\') e l\'ordine '
            'quando una lettura in mezzo lo rende visibile'),
    'QC5': ('A27 N.B. «ALLO SCADERE DELL\'ATTESA LA VELOCITA\' VIENE RILETTA E, SE L\'ULTIMO COMANDO MANDATO ALLA VMC NON '
            'E\' ANCORA STATO ESEGUITO, SI ASPETTA CHE LA VMC LO ESEGUA (MAX 12 SECONDI)»', 'scelta fatta dopo lo '
            'scadere di un\'attesa (avvio o fine) mentre l\'automazione aspetta ancora che la VMC esegua un tasto della '
            'finestra Telecomando premuto prima: A) conta dalla fase in cui e\' fatta (dopo l\'avvio / dopo la fine; '
            'proposta, i TIMING del Foglio sono fissi, A27 N.B.); B) conta ancora nell\'attesa (velocita\' in uso '
            'all\'avvio; velocita\' dell\'allerta nell\'attesa della fine: non cambia nulla)'),
    'QC6': ('E6 «SCEGLIERE VELOCITA\' 1 CON LA VMC GIA\' A VELOCITA\' 1 (ALLERTA PARTITA DA VELOCITA\' 0) NON CAMBIA '
            'NULLA»', 'Inquinanti partiti da 0: Velocita\' 1 scelta con la VMC a un\'altra velocita\' (scelta prima e '
            'non ancora memorizzata, o VMC ferma dalla Velocita\' 0 prima del riavvio): A) velocita\' cambiata, '
            'memorizzata e mantenuta (a fine allerta 1; proposta: l\'eccezione di E6 vale solo con la VMC gia\' a 1); '
            'B) ritorno alla velocita\' dell\'allerta: non cambia nulla, a fine allerta 0'),
    'QC7': ('A27 N.B. «CONTA L\'ULTIMO TASTO PREMUTO», «UNA VELOCITA\' SCELTA DALL\'APP AIR GUARD O DAL TELECOMANDO '
            'DELLA VMC, CHE HOME ASSISTANT NON VEDE, VIENE LETTA E RIMANDATA», A27 «HOME ASSISTANT LEGGE LA VELOCITA\' '
            'OGNI 5 SECONDI»', 'tasto della finestra Telecomando e scelta dall\'App (in un ordine o nell\'altro, meno '
            'di 5 s l\'uno dall\'altra) senza nessuna lettura di Home Assistant fra i due, scelta dall\'App letta dopo '
            'il tasto: Home Assistant non vede l\'ordine vero (sa quando ha mandato il tasto, non quando e\' stata '
            'fatta la scelta dall\'App). A) conta l\'ultimo tasto premuto davvero (ordine vero); B) conta l\'ordine in '
            'cui Home Assistant li vede (il tasto quando lo manda, l\'App quando la legge); C) valgono i due ordini '
            '(proposta: e\' quanto il codice puo\' fare, A27 N.B. ammette i limiti della lettura come per il punto 6)'),
    'QC8': ('A27 N.B. «UNA VELOCITA\' SCELTA MENTRE UN COMANDO DELL\'AUTOMAZIONE E\' ANCORA IN VIAGGIO VERSO LA VMC NON '
            'VIENE CANCELLATA: QUANDO IL COMANDO E\' ARRIVATO LA SCELTA VIENE RIMANDATA», A27 «HOME ASSISTANT LEGGE LA '
            'VELOCITA\' OGNI 5 SECONDI»', 'scelta dall\'App mentre e\' in viaggio una copia di un comando '
            'dell\'automazione con la velocita\' che la VMC ha gia\' (VMC lenta), copia che arriva dopo la scelta: '
            'Home Assistant conosce il tempo di risposta della VMC solo da una lettura, che puo\' essere una scelta '
            'dall\'App, e con le stesse letture non distingue l\'arrivo della copia da una scelta nuova. A) la scelta '
            'viene sempre rimandata (A27 N.B.); B) l\'arrivo della copia vale come una scelta nuova: la scelta dall\'App '
            'si perde; C) valgono tutte e due (proposta: come QC7 e il punto 6, A27 N.B. ammette i limiti della lettura)'),
    # giro «tre scelte» (Classe T, 24-12-2026): domande nuove del primo campione T (rapporti g1-inq e g1-umid)
    'QC10': ('F6, A21, A27 «RIAVVIO A VELOCITA\' 1 DOPO 8 SECONDI» (Inquinanti), A21 (Umidita\' partita da 0: 4 s)',
             'tasto della Velocita\' 0 di nuovo con la VMC gia\' ferma che aspetta il riavvio. A) non cambia nulla: il '
             'riavvio si conta dalla prima Velocita\' 0 (proposta: e\' quello che fa il codice, come la Velocita\' 0 '
             'con la VMC gia\' ferma di C6 e F6); B) il riavvio riparte dall\'ultima Velocita\' 0'),
    'QC11': ('A27 N.B. «QUANDO IL COMANDO E\' ARRIVATO LA SCELTA VIENE RIMANDATA», A27 «HOME ASSISTANT LEGGE LA VELOCITA\' '
             'OGNI 5 SECONDI»', 'scelta dall\'App con la velocita\' di un comando dell\'automazione mandato prima di '
             'un\'altra scelta dall\'App, letta poco dopo, senza tasti in mezzo: le letture sono quelle dell\'arrivo del '
             'comando (VMC lenta, o copia con la VMC gia\' alla sua velocita\'). A) la scelta conta; B) e\' presa per '
             'l\'arrivo del comando: si perde e viene rimandata la scelta di prima; C) valgono tutte e due (proposta: '
             'Home Assistant non le distingue, come QC8 prima del giro 12)'),
    'QC12': ('E6 «Velocita\' 1 con la VMC gia\' a 1 non cambia nulla», punto 6, QC6', 'Inquinanti partiti da 0: tasto '
             'della Velocita\' 1 con la VMC gia\' a 1 per una Velocita\' 1 cambiata (QC6 A) non ancora memorizzata. A) non '
             'cambia nulla: la Velocita\' 1 cambiata viene memorizzata lo stesso e resta a fine allerta (proposta, come '
             'QC2 per Δ Temp. e Umidita\'); B) vale come «VMC gia\' a Velocita\' 1»: la Velocita\' 1 cambiata si perde e '
             'a fine allerta la VMC torna a 0'),
    'QC13': ('A27 N.B. «VA PERSA SOLO SE ... O LA STESSA VELOCITA\' DI UN COMANDO DELL\'AUTOMAZIONE ANCORA IN VIAGGIO»',
             'scelta dall\'App uguale a un tasto della finestra Telecomando ancora in viaggio, letta prima del suo arrivo '
             'con il tempo di risposta della VMC non ancora noto: Home Assistant la prende per l\'arrivo del tasto. A) la '
             'scelta dall\'App conta sempre; B) puo\' andare persa, come con un comando dell\'automazione in viaggio '
             '(proposta: e\' quello che fa il codice; Home Assistant non le distingue)'),
}


# --------------------------------------------------------------------------------------------- fasi e letture
def _tempi(caso):
    return M.tempi(caso)


def fasi(caso, t):
    """Fasi possibili di una scelta all'istante t (stesso decimo di un comando o del rientro: le due, conferma C1)."""
    t_on, t_a, t_off, t_e = _tempi(caso)
    A = caso['A']
    bordi = [(t_a, 'avvio'), (t_off, 'rientro'), (t_e, 'fine')]
    out = {_fase1(A, t_on, t_a, t_off, t_e, t)}
    for K, _ in bordi:
        if K - M.DEC - 0.02 <= t < K - EPS:
            out.add(_fase1(A, t_on, t_a, t_off, t_e, K))
    return sorted(out, key=['prima', 'attesa_avvio', 'durante', 'attesa_fine', 'dopo'].index)


def _fase1(A, t_on, t_a, t_off, t_e, t):
    if A != 'CONG' and t < t_on - EPS:
        return 'prima'
    if t < t_a - EPS:
        return 'prima' if A == 'CONG' else 'attesa_avvio'
    if t < t_off - EPS:
        return 'durante'
    if t < t_e - EPS:
        return 'attesa_fine'
    return 'dopo'


def _vista_ha(F, t):
    v = F.v0
    for tt, x in F.raw:
        if tt < t - 1e-9:
            v = x
    return v


def letture_press(caso, F, t_c, c):
    """Letture ammesse di una scelta dall'App/telecomando della VMC (A27 N.B.): lista di (presa, regola, flag)."""
    L = caso['L']
    prima = F.prima_della_scelta(t_c, c)
    if prima == c:
        return [(False, 'RC_persa', None, t_c)]     # la velocita' che la VMC ha ancora: nessun effetto
    pc = F.cambio_dopo_scelta(t_c, c)
    t_fine = pc[0] if pc else caso['end']
    dur = t_fine - t_c
    t_vis = F.lettura(t_c, c, fino=t_fine)
    in_viaggio = F.comando_in_viaggio(t_c, L)
    in_viaggio_let = F.comando_in_viaggio(t_vis, L) if t_vis is not None else set()
    tasti_viaggio = _tasti_in_viaggio(F, t_c, L) | (_tasti_in_viaggio(F, t_vis, L) if t_vis is not None else set())
    if t_vis is not None and _tasti_non_letti(F, t_vis, c):
        # Quattro scelte Q6 (D1 del giro Q5a, variante C): un tasto della sua velocita' eseguito e mai letto e' ancora in
        # viaggio per Home Assistant, che puo' prendere la lettura per il suo arrivo. PRIMA solo con il tempo di risposta
        # della VMC non noto (_tasti_in_viaggio)
        tasti_viaggio = tasti_viaggio | {c}
    if t_vis is not None and _tasto_ripetuto_in_viaggio(F, t_vis, c):
        # Quattro scelte Q12 (Q12A-2, regola del giro 12): il tasto ripetuto della sua velocita', con il tempo misurato
        # sul tasto di prima che il Registro conosce senza la «t», e' ancora in viaggio per il Registro anche se la VMC
        # l'ha gia' eseguito senza cambiare nulla: Home Assistant puo' prendere la lettura per il suo arrivo. PRIMA no
        tasti_viaggio = tasti_viaggio | {c}
    if t_vis is not None and _tasti_in_dubbio_in_viaggio(F, t_vis, c):
        # Quattro scelte Q7 (Q8A-1, regola del giro 12): un tasto della sua velocita' mandato con la VMC gia' a quella
        # velocita' (in dubbio) e mai letto e' ancora in viaggio per il Registro anche con il tempo di risposta noto, che
        # puo' essere troppo corto: Home Assistant puo' prendere la lettura per il suo arrivo. PRIMA solo con la VMC a
        # un'altra velocita' all'esecuzione (D1, _tasti_non_letti)
        tasti_viaggio = tasti_viaggio | {c}
    _, t_a, _, t_e = _tempi(caso)
    certe = [x for x in F.letture_veloci() if t_c + 0.1 < x < t_fine - 0.1]
    for x, T in ((t_a, M.T_ON[caso['A']]), (t_e, M.T_OFF[caso['A']])):
        if T > 0 and t_c + 0.05 < x < t_fine - 0.05:
            certe.append(x)
    persa_ok = (dur < M.RL or c in in_viaggio or c in in_viaggio_let or c == _vista_ha(F, t_c)
                or (dur < M.RS and not certe) or c in _non_confermati(F, t_c, L))
    out = [(True, 'RC_ultima', None, t_c)]
    if persa_ok:
        out.append((False, 'RC_persa', None, t_c))
    elif t_vis is None:
        out[0] = (True, 'RC_ultima', f'LET: scelta {c} dall\'App a {t_c:.1f} (VMC a {c} per {dur:.2f} s) mai letta', t_c)
    elif c in tasti_viaggio:
        # QC13 (giro T1): la stessa velocita' di un tasto della finestra Telecomando ancora in viaggio, letta prima del
        # suo arrivo: Home Assistant la prende per l'arrivo del tasto (come con un comando dell'automazione in viaggio)
        out.append((False, 'RC_tasto_viaggio', None, t_c))
    if t_vis is not None and t_vis > t_c + 1e-6:
        # QC4: scelta dall'App letta in un momento successivo: puo' contare dall'istante della lettura
        out.append((True, 'RC_lettura', None, t_vis))
    te0 = rilettura_zero(caso, F, t_c, c, t_vis)
    if te0 is not None:
        # Quattro scelte Q2 (D3): la Velocita' 0 mai vista come cambio dopo un tasto eseguito e mai letto conta anche
        # dalla rilettura allo scadere dell'attesa del riavvio (il primo istante che Home Assistant conosce)
        out.append((True, 'RC_rilettura0', None, te0))
    if qc11(caso, F, t_c, c) is not None:
        # QC11 (giro T1): scelta presa per l'arrivo di un comando dell'automazione mandato prima della scelta di prima
        out.append((False, 'RC_arrivo', None, t_c))
    if not persa_ok and qc8(F, t_c, c, L):
        # QC8 (giro 10): copia di un comando dell'automazione (VMC gia' alla sua velocita') in viaggio alla scelta e
        # arrivata dopo: con la latenza misurata da una lettura che puo' essere una scelta dall'App Home Assistant puo'
        # prendere l'arrivo della copia per una scelta nuova e la scelta dall'App si perde
        out.append((False, 'RC_latenza', None, t_c))
    return out


def rilettura_zero(caso, F, t_c, c, t_vis):
    """Quattro scelte Q2 (D3, decisione del rapporto Q1, opzione A): Inquinanti, Velocita' 0 dall'App (o dal telecomando
    della VMC) a t_c mai letta come cambio (t_vis None), con la VMC a X diversa da 0 per un tasto della finestra
    Telecomando premuto dopo la lettura della Velocita' 0 (r0, ultima lettura che cambia, a 0; Q4B-1: o premuto prima
    ed eseguito dopo), eseguito e mai letto,
    e nessun'altra lettura che cambia fino allo scadere dell'attesa del riavvio (r0 + 8 s): Home Assistant rilegge la
    VMC a 0 allo scadere e la Velocita' 0 scelta dopo il tasto conta da li' [Foglio 25-12 A27 N.B. «UNA VELOCITA'
    SCELTA DALL'APP AIR GUARD O DAL TELECOMANDO DELLA VMC CONTA DAL MOMENTO IN CUI E' SCELTA, ANCHE SE HOME ASSISTANT
    LA LEGGE DOPO»]. Il momento vero (t_c) resta ammesso: Home Assistant non distingue, valgono le due. Istante della
    rilettura (r0 + 8 s) o None. Esempio: X|CO2|s0|a2|L0.5|press|0|24.3|card_u|3|28.6|press|0|32.0|card_u|1|37.8
    (rilettura a 33,0, riavvio a 41,0: il tasto 1 di 37,8 trova la VMC ferma, QC6 A).
    Quattro scelte Q6 (D2 del giro Q5a, famiglia F12, proposta A decisa dal coordinatore il 28-12-2026 come la D3 del
    giro Q2): lo stesso con la Velocita' 0 letta (t_vis) mentre per Home Assistant e' l'arrivo di un tasto della
    Velocita' 0 mandato prima, eseguito e mai letto (_tasti_non_letti), seguito da un tasto di un'altra velocita'
    mandato prima della lettura ma, per il tempo della VMC che Home Assistant conosce alla lettura meno 1 secondo
    (come la variabile «attesa_nuova_velocita_0» dell'automazione), eseguito dopo: Home Assistant non vede la
    Velocita' 0 dall'App come un cambio e il primo istante che conosce e' la rilettura allo scadere (t_vis + 8 s). Es.
    T4|CO2|s0|a2|L0.5|card_u|1|24.0|card_u|0|24.6|card_u|3|25.7|press|0|26.3 (lettura 26,7:0 presa per il tasto 0,
    tempo 2,1 s, tasto 3 eseguito per Home Assistant a 26,8; rilettura a 34,7, riavvio a 42,7 dopo il rientro). PRIMA
    la Velocita' 0 letta contava solo dal suo istante vero."""
    if caso['A'] != 'CO2' or c != 0:
        return None
    dopo_let = 0.0          # Quattro scelte Q6 (D2): tempo dopo l'invio da cui il tasto e' eseguito dopo la lettura
    if t_vis is None:
        if _vista_ha(F, t_c) != 0:
            return None
        zeri = [tt for tt, x in F.raw if tt < t_c - 1e-9 and x == 0]
        if not zeri:
            return None
        r0 = zeri[-1]
    else:
        k0 = [tt for tt in _tasti_non_letti(F, t_vis, 0) if tt < t_c - EPS and t_vis - tt < 8.0 - EPS]
        if not k0:
            return None
        r0 = t_vis
        lam = _latenza_ha(F, t_vis + 0.01)
        dopo_let = max((lam if lam is not None else 0.0) - 1.0, 0.0)
    te = r0 + T_RIAV['CO2']
    dopo = t_c >= te - EPS
    if dopo and t_c > te + 12.0 + EPS or any(r0 + 1e-9 < tt <= te + EPS for tt, _ in F.raw):
        return None
    prima = F.prima_della_scelta(t_c, c)
    # Quattro scelte Q2 (Q4B-1): anche un tasto premuto prima della lettura della Velocita' 0 ed eseguito dopo (VMC
    # lenta: la lettura e' l'arrivo del tasto di prima); prima solo un tasto premuto dopo la lettura
    # Quattro scelte Q6 (D2): con la lettura presa per l'arrivo del tasto della Velocita' 0 (t_vis), anche un tasto mandato
    # dopo quello e prima della lettura, eseguito dopo la lettura per il tempo che Home Assistant conosce meno 1 secondo
    # (la VMC esegue in ordine); PRIMA solo con la Velocita' 0 dall'App mai letta
    tasti = [(tt, v) for tt, v, src in F.cmd if src == 'user' and tt < t_c
             and (tt > r0 or (F.esecuzione_tasto(tt, v) or 0) > r0 + 1e-9
                  or t_vis is not None and tt > k0[0] + EPS and tt + dopo_let > r0 + EPS)]
    if not tasti or prima == 0 or tasti[-1][1] != prima:
        return None
    e = F.esecuzione_tasto(tasti[-1][0], prima)
    if e is None or e > t_c + EPS:
        return None
    if not dopo:
        return te
    # Quattro scelte Q2 (D3, tasto dopo lo scadere): Velocita' 0 dopo lo scadere, con la rilettura che aspetta il tasto
    # (ogni 2 s dallo scadere, fino a 12 s): Home Assistant la conosce alla prima rilettura dopo l'esecuzione del tasto per
    # il tempo della VMC che conosce (5 s se non e' noto o e' misurato su un tasto, al massimo 5 s), se nessuna lettura
    # cambia fino a li'. Prima valeva solo la Velocita' 0 scelta prima dello scadere
    lam = _latenza_ha(F, t_c)
    risp = 5.0 if lam is None else min(lam, 5.0)
    ese = tasti[-1][0] + risp
    inst = te if ese <= te + EPS else te + 2.0 * math.ceil(round((ese - te) / 2.0, 2) - 1e-9)
    if t_c > inst + EPS or inst > te + 12.0 + EPS or any(r0 + 1e-9 < tt <= inst + EPS for tt, _ in F.raw):
        return None
    return inst


def _tasti_in_viaggio(F, t, L):
    """QC13 (giro T1, rapporto g1-umid gruppo C3): velocita' dei tasti della finestra Telecomando mandati prima di t e
    non ancora eseguiti a t (latenza L). Una scelta dall'App della stessa velocita' di un tasto in viaggio, letta prima del
    suo arrivo, Home Assistant la prende per l'arrivo del tasto. Con il tempo di risposta della VMC non ancora noto a
    Home Assistant (nessuna lettura di un comando o di un tasto prima di t) vale anche un tasto gia' eseguito ma mai letto,
    mandato da meno di 8 s (giro T2, rapporto r2 D1): per Home Assistant e' ancora in viaggio e la lettura della sua
    velocita' e' il suo arrivo (le stesse letture). Giro T3 (S1-TASTO): anche mandato da meno di 13 s, se nessuna altra
    velocita' e' letta almeno 8 s dopo l'invio, come la variabile «spiegata» del Registro Comandi e Scelte: dopo un tasto
    Home Assistant legge ogni 5 s (non ogni secondo come dopo un comando dell'automazione), cosi' il tasto arrivato entro
    8 s (come il Rimando della Scelta) e' letto fino a 13 s dall'invio, e un'altra velocita' letta prima degli 8 s puo'
    essere una scelta dall'App fatta prima del suo arrivo: le stesse letture (Foglio 25-12 A27 N.B. «... O LA STESSA
    VELOCITA' DI UN COMANDO DELL'AUTOMAZIONE O DI UN TASTO DELLA FINESTRA TELECOMANDO ANCORA IN VIAGGIO», QC13 = B).
    Prima era solo fino a 8 s. Giro T3 (S4-F2): il tempo di risposta misurato solo su tasti della finestra Telecomando
    (la «t» del Registro, regola F3-E del giro T1: «PUO' ESSERE TROPPO CORTA») vale come non noto anche qui, come in
    _latenza_ha: un tasto eseguito prima di una scelta dall'App della sua velocita', con Home Assistant che lo sa solo da
    quel tempo, per Home Assistant e' ancora in viaggio (QC13 = B). Prima bastava una lettura qualsiasi (_latenza_nota)."""
    out = {v for tt, v, src in F.cmd if src == 'user' and tt <= t + 1e-9 and tt + L > t + 1e-9}
    if _latenza_ha(F, t) is None:
        out |= {v for tt, v, src in F.cmd if src == 'user' and tt <= t + 1e-9
                and (t - tt < 8.0 - EPS
                     or (t - tt < 13.0 - EPS and not any(tt + 8.0 - EPS <= tr < t - 1e-9 and x != v for tr, x in F.raw)))
                and not any(tt < tr < t - 1e-9 and x == v for tr, x in F.raw)}
    return out


def _tasti_non_letti(F, t_vis, c):
    """Quattro scelte Q6 (D1 del giro Q5a, famiglia F2, variante C decisa dal coordinatore il 28-12-2026 come
    conseguenza di QC13 B e della regola del giro 12): istanti dei tasti della finestra Telecomando della velocita' c
    mandati prima della lettura t_vis, eseguiti dalla VMC prima di t_vis con la VMC a un'altra velocita' e mai letti:
    nessuna lettura della velocita' c fra l'invio e t_vis e nessuna lettura di un'altra velocita' fra l'esecuzione e
    t_vis. Home Assistant ha le letture di una VMC che ha eseguito il tasto e lo legge per la prima volta a t_vis: per
    lui il tasto e' ancora in viaggio, e una scelta dall'App della stessa velocita' letta a t_vis puo' essere presa per
    il suo arrivo (si perde, e il Rimando della Scelta rimanda la scelta di prima). Foglio 25-12 A27 N.B. «... O LA
    STESSA VELOCITA' DI UN COMANDO DELL'AUTOMAZIONE O DI UN TASTO DELLA FINESTRA TELECOMANDO ANCORA IN VIAGGIO (ANCHE
    PARTITO DOPO LA SCELTA, MA PRIMA CHE HOME ASSISTANT LA LEGGA)» (QC13 = B). Le stesse letture:
    T4|CO2|s0|a2|L3.7|card_u|1|24.0|press|6|24.6|press|3|27.7|press|1|28.3 (tasto 1 eseguito a 27,7 e cambiato subito
    dalle Velocita' 3 e 1 dall'App, attesi 1 e 6) e X|CO2|s0|a2|L3.7|card_u|1|23.9|press|6|24.5 (tasto 1 eseguito a 27,6
    e letto a 28,95, atteso 6): letture 22,0:1 25,0:6 28,95:1, tasto annotato a 24,0 in tutti e due. Prima un tasto
    eseguito era in viaggio solo con il tempo di risposta della VMC non noto (_tasti_in_viaggio)."""
    out = []
    for tt, v, src in F.cmd:
        if src != 'user' or v != c or tt > t_vis + 1e-9:
            continue
        e = F.esecuzione_tasto(tt, c)
        if e is None or e > t_vis + EPS or F.vel_a(e, prima=True) == c:
            continue
        if any(tt < tr < t_vis - 1e-9 and x == c for tr, x in F.raw):
            continue
        if any(e - 1e-9 <= tr < t_vis - 1e-9 and x != c for tr, x in F.raw):
            continue
        out.append(tt)
    return out


def _tasti_in_dubbio_in_viaggio(F, t_vis, c):
    """Quattro scelte Q7 (Q8A-1, giro Q8a, regola del giro 12 con i due id, estensione di QC13 B come D1 e G12-S3):
    istanti dei tasti della finestra Telecomando della velocita' c mandati prima della lettura t_vis con la VMC gia' a
    quella velocita' per Home Assistant (in dubbio: la VMC li esegue senza cambiare nulla) e mai letti dopo l'invio, che
    con il tempo di risposta noto a Home Assistant (lam, _latenza_ha) il Registro Comandi e Scelte tiene ancora in viaggio
    a t_vis (variabili «in_viaggio» e «spiegata»):
    - mandati da meno di lam + 10 s (e di 20 s): un comando o tasto in dubbio resta in viaggio fino a quel tempo;
    - con la lettura almeno lam + 1 s dopo l'invio, nessuna lettura di un'altra velocita' arrivata almeno lam dopo
      l'invio (regola R3 forma b e copia in testa: la VMC lo aveva gia' eseguito) e nessuna rilettura certa (ogni
      secondo dopo un comando dell'automazione) almeno lam + 1 s dopo l'invio (regola S4-2, come _riletta_dopo_il_tasto).
    Il tempo noto puo' essere troppo corto, misurato su una scelta dall'App uguale a un comando in viaggio (Foglio 25-12
    A27 N.B. «... PUO' ESSERE PRESA PER L'ARRIVO DI QUEL COMANDO»): per Home Assistant il tasto puo' arrivare ora, e una
    scelta dall'App della velocita' c letta a t_vis puo' essere presa per il suo arrivo (si perde, e il Rimando della
    Scelta rimanda la scelta di prima). Le due letture uguali: X|CO2|s3|a2|L1.2|press|0|23.8|card_u|1|36.6|press|0|37.9|
    press|1|40.3 (tasto 1 eseguito a 37,8 con la VMC gia' a 1, Velocita' 1 dall'App vera letta a 43,95: prima atteso solo
    1) e X|CO2|s3|a2|L3.7|press|0|23.8|press|1|33.5|card_u|1|36.6|press|0|37.9 (Velocita' 1 dall'App letta a 33,95 per
    l'arrivo del riavvio: tempo 2,0, vero 3,7; tasto 1 eseguito a 40,3 e letto a 43,95: atteso 0) hanno le stesse letture
    (23.95:0 33.95:1 37.95:0 43.95:1) e gli stessi comandi (31.95:1 riavvio, 36.6:1 tasto) fino alla decisione: valgono
    le due. Prima un tasto eseguito senza cambiare la VMC non era in viaggio con il tempo noto.

    Quattro scelte Q9 (Q9B-1, giro Q9b, regola del giro 12 con i due id, estensione di QC13 B come Q8A-1): in dubbio e'
    anche il tasto della velocita' c mandato con la VMC a un'altra velocita', quando dopo l'invio Home Assistant legge
    un'altra velocita' c' (con il tempo noto a quella lettura: per il Registro, variabile «dopo_lettura_valida», la VMC puo'
    averlo eseguito prima di quella scelta dall'App, nascosto, o eseguirlo dopo) in una serie di letture ravvicinate (A27
    N.B. «DOPO OGNI COMANDO DELL'AUTOMAZIONE LA VELOCITA' SI LEGGE OGNI SECONDO PER 7 SECONDI») e, con il tasto davvero in
    viaggio, c' puo' essere durata almeno 1,15 s (_altra_riletta_certa): allora c' non va persa («VA PERSA SOLO SE DURA
    MENO DI UN SECONDO»), Home Assistant non distingue il tasto nascosto dal tasto arrivato tardi, e la scelta dall'App
    della velocita' c letta dopo puo' essere presa per il suo arrivo (resta c'). Le due letture uguali (stesse letture,
    comandi e trigger fino alla decisione, strumenti/gruppi_ha.py del giro Q9b):
    T4|UMID|s0|a6|L3.7|press|0|44.0|card_u|1|51.1|press|0|55.0|press|1|56.1 (tasto 1 eseguito a 54,8 e nascosto dalla
    Velocita' 0 dall'App, letta a 55,0, ultima lettura ravvicinata del comando delle 48,0; Velocita' 1 dall'App vera letta a
    58,95: prima atteso solo 1) e X|UMID|s0|a6|L5.0|press|6|41.7|press|0|44.0|card_u|1|51.1|press|6|51.7|press|0|54.5
    (tasto 1 eseguito a 56,1 dopo la Velocita' 0 dall'App delle 54,5, letta a 55,0: atteso 0) hanno le letture 42.0:6
    44.0:0 52.0:6 55.0:0 58.95:1 e i comandi 38.0:6 48.0:6 51.1:1 (tasto) fino alla decisione (59,0: 0): valgono le due;
    cosi' anche T4|UMID|s0|a6|L3.7|press|0|44.0|card_u|1|50.2|press|0|53.9|press|1|55.5 (Velocita' 0 riletta a 54,0 e
    55,0) con X|UMID|s0|a6|L5.3|press|6|41.7|press|0|44.0|card_u|1|50.2|press|6|51.7|press|0|53.6 (atteso 0), e
    T4|UMID|s0|a6|L3.7|press|0|44.0|card_u|1|49.3|press|0|53.0|press|1|53.3 (tasto 1,3 s dopo il comando delle 48,0) con
    X|UMID|s0|a6|L4.2|press|6|41.7|press|0|44.0|card_u|1|49.3|press|6|51.7|press|0|52.3 (atteso 0). Senza (c' letta fuori
    dalle letture ravvicinate, o meno di 1,15 s fra la lettura ravvicinata prima di c' e la lettura di c, o il tasto
    mandato meno di 1,15 s dopo l'ultimo comando dell'automazione: la VMC li esegue in ordine) i gemelli col tasto davvero
    in viaggio ammettono c (c' persa): li' vale c e la Q9B-2 del Registro (parte B della regola Q9U-1) la da'. PRIMA solo il tasto mandato con la VMC
    gia' alla sua velocita'."""
    lam = _latenza_ha(F, t_vis)
    if lam is None:
        return []
    out = []
    for tt, v, src in F.cmd:
        if src != 'user' or v != c or tt > t_vis + 1e-9:
            continue
        # Q9B-1: anche in dubbio con la VMC a un'altra velocita', se dopo l'invio un'altra velocita' e' letta e riletta per
        # l'ultima volta con una lettura ravvicinata almeno 1,15 s prima (PRIMA solo _vista_ha(F, tt) == c)
        if _vista_ha(F, tt) != c and not _altra_riletta_certa(F, tt, t_vis, c):
            continue
        eta = t_vis - tt
        if eta >= min(lam + 10.0, 20.0) - EPS:
            continue
        if any(tt < tr < t_vis - 1e-9 and x == c for tr, x in F.raw):
            continue
        if eta >= lam + 1.0 - EPS and (any(tt < tr < t_vis - 1e-9 and tr - tt >= lam - EPS for tr, x in F.raw)
                                       or any(tt + lam + 1.0 - EPS <= x < t_vis - EPS for x in F.letture_veloci())):
            continue
        out.append(tt)
    return out


def _tasto_ripetuto_in_viaggio(F, t_vis, c):
    """Quattro scelte Q12 (Q12A-2, giro Q12a, regola del giro 12 con i due id, estensione di QC13 B come Q11A-5 e
    Q8A-1): istanti dei tasti della finestra Telecomando della velocita' c mandati dopo un altro tasto della stessa
    velocita' e prima della lettura del suo arrivo (tasti ripetuti), con il tempo di risposta misurato su quella lettura
    che il Registro Comandi e Scelte conosce senza la «t» (_latenza_tasto_ripetuto: l'ultima scelta e' il tasto
    ripetuto), che il Registro tiene ancora in viaggio alla lettura t_vis (variabili «in_viaggio» e «spiegata»): la
    velocita' c non e' piu' letta dopo quella lettura, t_vis e' piu' di quel tempo meno 1 secondo dopo l'invio (non
    troppo presto, Q11B-1 del Registro) e meno di quel tempo piu' 1 secondo, e nessun'altra velocita' e' letta almeno
    quel tempo dopo l'invio (regola R3). Prima della lettura che misura il tempo non ci sono le letture ogni secondo
    (nessun comando dell'automazione nei 7 secondi prima, fino alla lettura nell'istante del comando): il tempo misurato
    puo' essere piu' lungo del vero di piu' di 1 secondo, e la VMC puo' aver gia' eseguito il tasto ripetuto con la
    VMC gia' alla sua velocita' (senza cambiare nulla, non letto). Una scelta dall'App della velocita' c letta a t_vis
    puo' allora essere presa per il suo arrivo (si perde, resta la scelta di prima; Foglio 25-12 A27 N.B. «... O LA
    STESSA VELOCITA' DI UN COMANDO DELL'AUTOMAZIONE O DI UN TASTO DELLA FINESTRA TELECOMANDO ANCORA IN VIAGGIO»,
    QC13 = B). Le due letture uguali (stesse letture 28.0:1 28.95:2 30.0:1, stessi comandi 23.0:1 25.1:1 tasti e
    28.0:0, stessi trigger fino a dopo la decisione, 30,0; poi 32.0:0 contro 33.0:0):
    X|PDR|s0|a2|L3.5|card_u|1|23.0|card_u|1|25.1|press|2|28.9|press|1|29.5 (tasto 1 ripetuto eseguito a 28,6 con la VMC
    gia' a 1, Velocita' 2 e 1 dall'App vere: atteso prima solo [1]) e
    X|PDR|s0|a2|L4.8|card_u|1|23.0|card_u|1|25.1|press|2|28.7 (tasto 1 ripetuto eseguito a 29,9 dopo la Velocita' 2
    dall'App e letto a 30,0: atteso [2]): valgono le due. Con le letture ogni secondo prima della lettura che misura il
    tempo il tempo vero e' al piu' 1 secondo piu' corto e il gemello che esegue il tasto ripetuto dopo la scelta non ha
    le stesse letture (X|CONG|s3|a2|L3.5|card_u|1|7.0|card_u|1|9.1|press|2|12.9|press|1|13.5 resta con il solo 1). Non
    con la scelta dall'App di un'altra velocita' letta nell'ultimo secondo prima di quel tempo dall'invio del tasto
    ripetuto, anche proprio a quel tempo meno 1 secondo: per il Registro (parte A della regola Q9U-1 con Q12A-1) la VMC
    puo' averlo gia' eseguito e nascosto, e la lettura e' una scelta, come vuole il gemello con la scelta vera
    (X|PDR|s0|a2|L4.0|card_u|1|23.0|card_u|1|24.9|press|2|28.9|press|1|29.5 resta con il solo 1: con la coppia di
    Q11A-5 la velocita' 1 e' in comune, e la da' il codice)."""
    lam = _latenza_tasto_ripetuto(F, t_vis)
    if lam is None:
        return []
    ks = [k for k, _v, s in F.cmd if s == 'ha']
    out = []
    for tt, v, src in F.cmd:
        if src != 'user' or v != c or tt > t_vis - EPS:
            continue
        tr = F.lettura(tt + 1e-3, c, fino=t_vis - 1e-3)
        if tr is None or any(tr + 1e-9 < x < t_vis - 1e-9 and y == c for x, y in F.raw):
            continue
        if not any(s0 == 'user' and v0 == c and t0 < tt - EPS and abs(tr - t0 - lam) <= EPS for t0, v0, s0 in F.cmd):
            continue
        if any(0.0 <= tr - 1.0 - k <= 6.0 + 0.06 for k in ks):
            continue
        if not (lam - 1.0 + 0.1 - EPS <= t_vis - tt < lam + 1.0 - EPS):
            continue
        if any(tt + lam - EPS <= x < t_vis - 1e-9 and y != c for x, y in F.raw):
            continue
        if any(tt < x < t_vis - 1e-9 and y != c and x - tt - 0.05 >= lam - 1.0 - EPS and x - tt + 0.05 < lam - EPS
               and any(abs(t_y - x) < 1.15 and t_y <= x + EPS and F.lettura(t_y, y) == x for t_y, y, _old in F.tasti)
               for x, y in F.raw):
            # la scelta dall'App di un'altra velocita' letta nell'ultimo secondo prima di quel tempo dall'invio, anche
            # proprio a quel tempo meno 1 secondo (parte A della regola Q9U-1 con Q12A-1 del Registro): per il Registro
            # la VMC ha gia' eseguito il tasto ripetuto, nascosto da quella scelta, e la lettura e' una scelta
            continue
        out.append(tt)
    return out


def _altra_riletta_certa(F, tt, t_vis, c):
    """Quattro scelte Q9 (Q9B-1): l'ultima velocita' letta prima di t_vis e' un'altra velocita' c', letta (a tr) dopo
    l'invio del tasto (a tt) con il tempo della VMC noto, in una serie di letture ravvicinate (entro 7 s da un comando
    dell'automazione, o riletta da una lettura ravvicinata: A27 N.B. «DOPO OGNI COMANDO DELL'AUTOMAZIONE LA VELOCITA' SI
    LEGGE OGNI SECONDO PER 7 SECONDI»), e con il tasto davvero in viaggio c' puo' essere durata almeno 1,15 s
    (modello.RL): scelta dopo l'ultima lettura ravvicinata prima di tr e dopo l'arrivo dell'ultimo comando
    dell'automazione mandato prima del tasto (la VMC li esegue in ordine), finita prima di t_vis. Allora c' non va persa
    («VA PERSA SOLO SE DURA MENO DI UN SECONDO») e Home Assistant non distingue i due casi. Come il Registro (Q9B-2, parte B della regola Q9U-1)."""
    prima = [(tr, x) for tr, x in F.raw if tr < t_vis - 1e-9]
    if not prima:
        return False
    tr, x = prima[-1]
    if x == c or tr <= tt + 1e-9 or _latenza_ha(F, tr) is None:
        return False
    ks = [t0 for t0, _v, s in F.cmd if s == 'ha']
    certa = (any(0 < tr - k <= 7.05 for k in ks)
             or any(tr - EPS <= y < t_vis - EPS for y in F.letture_veloci()))
    if not certa:
        return False
    k = max([k for k in ks if k < tr - 1e-9], default=None)
    n = int(tr - k - 0.01) if k is not None else 0
    t_prima = k + n if 1 <= n <= 7 else tr - M.RS
    k_tasto = max([k for k in ks if k < tt - 1e-9], default=None)
    dk = tt - k_tasto if k_tasto is not None else 1000.0
    # l'ora del tasto nel Registro e' annotata al decimo e puo' essere fino a 0,1 s dopo l'invio (come Q8A-3)
    return t_vis - t_prima >= M.RL - EPS and dk >= M.RL - 0.1 - EPS


def arrivi_tasto(caso, F, scelte, i):
    """Quattro scelte Q2 (D1, estensione di QC13 = B): per la scelta dall'App i persa (RC_tasto_viaggio, o RC_persa se
    dura meno di 1 s) che Home Assistant legge mentre un tasto della finestra Telecomando della stessa velocita' e'
    ancora in viaggio (prende la lettura per l'arrivo del tasto), i tasti k
    di quella velocita' mandati prima della lettura della scelta e eseguiti dalla VMC DOPO quella lettura, con la VMC a
    un'altra velocita' quando li esegue: lista di (k, istante dell'esecuzione). Per Home Assistant il tasto e' gia'
    arrivato (la lettura della scelta dall'App), cosi' il vero arrivo, che cambia la VMC senza nessun comando in viaggio,
    ha le stesse letture di una scelta dall'App fatta in quell'istante: puo' valere come scelta nuova (es.
    X|UMID|s3|a6|L3.7|press|0|44.0|card_u|3|53.4|press|3|54.0|press|1|54.5, tasto 3 eseguito a 57,1 e letto a 58,0: le
    letture di X|UMID|s3|a6|L0.5|press|0|44.0|card_u|3|53.5|press|1|54.5|press|3|57.1). Foglio 25-12 A27 N.B. «... O LA
    STESSA VELOCITA' DI UN COMANDO DELL'AUTOMAZIONE O DI UN TASTO DELLA FINESTRA TELECOMANDO ANCORA IN VIAGGIO (ANCHE
    PARTITO DOPO LA SCELTA, MA PRIMA CHE HOME ASSISTANT LA LEGGA)» (QC13 = B, deciso il 24-12-2026) e regola del giro 12
    (QC11 C: se Home Assistant non distingue, valgono le due letture). Prima il tasto contava solo al suo istante."""
    t_c, _, c = scelte[i]
    t_vis = F.lettura(t_c, c)
    if t_vis is None:
        return []
    out = []
    for k, (t_k, src_k, c_k) in enumerate(scelte):
        if src_k != 'card_u' or c_k != c or t_k > t_vis + EPS:
            continue
        e = F.esecuzione_tasto(t_k, c)
        if e is None or e <= t_vis + EPS or F.vel_a(e, prima=True) == c:
            continue
        out.append((k, e))
    return out


def arrivi_tasto_comando(caso, F, scelte, i):
    """Quattro scelte Q11 (Q11B-5, giro Q11b, regola del giro 12 con i due id, estensione di QC13 B come D1): per la
    scelta dall'App i persa, letta a t_vis come l'arrivo di un comando dell'automazione della stessa velocita' c ancora in
    viaggio (il primo della sua velocita' non ancora letto, mandato da al piu' 8 s, con il tempo di risposta della VMC
    non noto a Home Assistant o con la lettura piu' di quel tempo meno 1 secondo dopo l'invio, _preso_per_arrivato:
    Foglio 25-12 A27 N.B. «UNA VELOCITA' SCELTA DALL'APP AIR GUARD O DAL TELECOMANDO DELLA VMC
    ... PUO' ESSERE PRESA PER L'ARRIVO DI QUEL COMANDO»), i tasti k della finestra Telecomando di un'altra velocita'
    mandati prima di quel comando, mai letti, eseguiti dalla VMC dopo la lettura con la VMC a un'altra velocita' e con
    la loro velocita' letta come primo cambio dopo l'esecuzione: lista di (k, istante dell'esecuzione). Per il Registro
    Comandi e Scelte (variabile «spiegata») la VMC ha eseguito il comando e, perche' li esegue in ordine, anche i tasti
    mandati prima di lui, che escono dal viaggio: il vero arrivo del tasto, letto dopo senza nessun comando in viaggio
    della sua velocita', ha le letture di una scelta dall'App fatta in quell'istante e puo' valere come scelta nuova
    (come D1, arrivi_tasto, che lo fa per i tasti della stessa velocita' della scelta). Le due letture uguali (stesse
    letture, comandi e trigger fino alla fine del Congelamento, strumenti/vista.py del giro Q11b):
    X|CONG|s3|a2|L3.7|card_u|1|8.5|card_u|3|9.5|press|0|12.0 (Velocita' 0 dall'App letta a 12,0 per l'arrivo del comando
    0 delle 10,0; tasto 1 eseguito a 12,2 e letto a 13,0; atteso prima [3]) e
    X|CONG|s3|a2|L1.5|card_u|1|8.5|card_u|3|9.5|press|1|12.1|press|0|13.5 (tasti eseguiti a 10,0 e 11,0, comando a 11,5,
    Velocita' 1 dall'App vera a 12,1: atteso [1]) hanno le letture 12.0:0 13.0:1 13.95:0 e i comandi 8.5:1 9.5:3 (tasti)
    10.0:0 18.0:0 26.0:1: valgono le due."""
    t_c, src, c = scelte[i]
    if src != 'press':
        return []
    t_vis = F.lettura(t_c, c)
    if t_vis is None:
        return []
    cmd = [tt for tt, v, s in F.cmd if s == 'ha' and v == c and tt < t_vis - EPS and t_vis - tt <= 8.0 + EPS
           and F.lettura(tt + 0.05, c, fino=t_vis - 0.05) is None]
    if not cmd or not _preso_per_arrivato(F, min(cmd), c, t_vis):
        return []
    t_cmd = min(cmd)
    if any(s == 'user' and v == c and tt < t_cmd + EPS and t_vis - tt < 13.0 - EPS
           and F.lettura(tt + 0.05, c, fino=t_vis - 0.05) is None for tt, v, s in F.cmd):
        # il Registro prende la lettura per l'arrivo del tasto della sua velocita' mandato prima (D1, arrivi_tasto)
        return []
    out = []
    for k, (t_k, src_k, c_k) in enumerate(scelte):
        if src_k != 'card_u' or c_k == c or t_k > t_cmd - EPS:
            continue
        if F.lettura(t_k + 0.05, c_k, fino=t_vis - 0.05) is not None:
            continue
        e = F.esecuzione_tasto(t_k, c_k)
        if e is None or e <= t_vis + EPS or F.vel_a(e, prima=True) == c_k:
            continue
        dopo = [x for tr, x in F.raw if tr > e - EPS]
        if not dopo or dopo[0] != c_k:
            continue
        out.append((k, e))
    return out


def _preso_per_arrivato(F, t_cmd, c, t_vis):
    """Quattro scelte Q11 (Q11B-5): la lettura t_vis della velocita' c puo' essere presa per l'arrivo del comando
    dell'automazione mandato a t_cmd: con il tempo di risposta della VMC non noto (_latenza_ha) o con la lettura piu' di
    quel tempo meno 1 secondo dopo l'invio (Q11B-1 del Registro: a quel tempo meno 1 secondo la VMC non puo' ancora
    averlo eseguito). Non con la regola Q9A-12 del Registro (una copia di un'altra velocita' letta prima del tempo noto
    meno 1 secondo): i gemelli con le stesse letture (X|CONG|s3|a2|L4.5|card_u|0|25.0|press|3|26.5, atteso [3], e
    X|CONG|s3|a2|L4.5|card_u|0|25.0|press|3|26.5|press|0|29.4 o X|CONG|s3|a2|L0.5|press|3|10.9|card_u|0|25.0|press|0|
    29.5|press|3|30.7, atteso [0, 3]) hanno la velocita' 3 in comune: niente regola del giro 12, il Registro la da'
    (Q11B-6)."""
    lam = _latenza_ha(F, t_vis)
    return lam is None or t_vis - t_cmd > lam - 1.0 + 0.05 + EPS


def arrivi_tasto_latenza(caso, F, scelte, i):
    """Quattro scelte Q2 (Q4B-3, come D1): per la scelta dall'App i, letta a t_vis mentre un tasto k della finestra
    Telecomando di un'altra velocita', premuto prima della scelta, e' ancora in viaggio, con il tempo di risposta della
    VMC che Home Assistant conosce (_latenza_ha) piu' corto di quello vero: il tasto e' mandato da almeno quel tempo
    alla lettura della scelta (per il Registro Comandi e Scelte, regola R3 di «spiegata», il tasto era gia' eseguito) ed
    e' eseguito dopo, con la sua velocita' letta almeno quel tempo piu' 1 secondo dopo l'invio. Home Assistant vede le
    letture di una VMC con quel tempo di risposta che ha eseguito il tasto senza una lettura e di una scelta dall'App
    della velocita' del tasto fatta all'istante del vero arrivo: puo' valere come scelta nuova (regola del giro 12, QC11
    C: se Home Assistant non distingue, valgono le due letture; come D1, estensione di QC13 = B). Il tempo piu' corto
    viene da una scelta dall'App uguale a un comando dell'automazione in viaggio, letta al suo posto (Foglio 25-12 A27
    N.B. «... PUO' ESSERE PRESA PER L'ARRIVO DI QUEL COMANDO»). Esempio: X|CO2|s3|a2|L3.7|press|0|24.0|press|1|34.4|
    card_u|0|38.8|press|6|40.1 (Velocita' 1 dall'App letta a 35,0 per l'arrivo del riavvio delle 34,0: tempo 1,0 s;
    tasto 0 eseguito a 42,5 e letto a 43,95 dopo la Notturna letta a 41,0; le stesse letture di una VMC con 1 s che
    esegue il tasto a 39,8, cambiato dall'App a 1 prima della lettura delle 40,0, e di una Velocita' 0 dall'App a 43,5).
    Lista di (k, istante dell'esecuzione)."""
    t_c, src, c = scelte[i]
    if src != 'press':
        return []
    t_vis = F.lettura(t_c, c)
    if t_vis is None:
        return []
    lam = _latenza_ha(F, t_vis)
    if lam is None:
        # Quattro scelte Q11 (Q11A-5, regola del giro 12): anche con il tempo misurato su un tasto seguito da un tasto
        # ripetuto della sua velocita', che il Registro conosce senza la «t» (_latenza_tasto_ripetuto); PRIMA no
        lam = _latenza_tasto_ripetuto(F, t_vis)
        rip = lam is not None
    else:
        rip = False
    if lam is None:
        return []
    out = []
    for k, (t_k, src_k, c_k) in enumerate(scelte):
        if src_k != 'card_u' or c_k == c or t_k > t_c + EPS:
            continue
        e = F.esecuzione_tasto(t_k, c_k)
        if rip and e is not None and e <= t_vis + EPS and any(
                x[1] == 'card_u' and x[2] == c_k and x[0] < t_k - EPS and F.esecuzione_tasto(x[0], c_k) == e
                for x in scelte):
            # Quattro scelte Q11 (Q11A-5): il primo cambio alla sua velocita' dopo l'invio del tasto ripetuto e'
            # l'arrivo del tasto di prima, letto prima della scelta (il tempo e' misurato su di lui): la VMC esegue il
            # tasto ripetuto al cambio dopo la lettura della scelta; PRIMA valeva il primo cambio
            e = F.esecuzione_tasto(t_vis + EPS, c_k)
        if e is None or e <= t_vis + EPS:
            continue
        if F.vel_a(e, prima=True) == c_k:
            # Quattro scelte Q9 (Q9A-8, regola del giro 12): il cambio alla velocita' del tasto puo' farlo, prima del
            # tasto, il comando dell'automazione della stessa velocita' mandato prima di lui ed eseguito dopo la lettura
            # (la VMC li esegue in ordine: Home Assistant vede un cambio solo, il vero arrivo). PRIMA solo il tasto
            e = _comando_prima_del_tasto(caso, F, t_k, c_k, t_vis, e)
            if e is None:
                continue
        # Quattro scelte Q7 (Q8A-3): i secondi dall'invio come il Registro li conta (_da_invio_ha: l'ora del tasto
        # annotata al decimo puo' farlo sembrare mandato 0,05 s prima); PRIMA t_vis - t_k, con l'ora vera
        nascosto = _scelta_prima_del_tempo(F, t_k, t_vis, c, lam)
        if (_da_invio_ha(t_vis, t_k) < lam - EPS and not _riletta_dopo_il_tasto(F, t_k, t_vis, e, lam) and not nascosto
                and not _altra_letta_dopo_la_scelta(F, t_k, t_vis, e, c_k, lam,
                                                    [x[0] for x in scelte if x[1] == 'press' and x[0] > t_c + EPS])):
            # Quattro scelte Q6 (G12-S3, decisa dal coordinatore: opzione A, regola del giro 12): anche con la scelta
            # dall'App letta meno di quel tempo dopo l'invio del tasto, se la sua velocita' e' riletta almeno quel tempo
            # piu' 1 secondo dopo l'invio, prima del vero arrivo (regola S4-2 del Registro: per Home Assistant il tasto
            # era gia' eseguito). PRIMA solo con il tasto mandato da almeno quel tempo alla lettura della scelta.
            # Quattro scelte Q9 (Q9A-8): anche con la scelta dall'App letta nell'ultimo secondo prima di quel tempo
            # (_scelta_prima_del_tempo, regola Q9A-6 del Registro, parte A della regola Q9U-1).
            # Quattro scelte Q10 (Q10A-8, regola del giro 12): anche con un'altra velocita' letta dopo la scelta, prima
            # del vero arrivo, piu' del tempo noto meno 1,05 s dopo l'invio (_altra_letta_dopo_la_scelta); PRIMA no.
            # Quattro scelte Q10 (unione del giro Q10): le due estensioni insieme, come i due rami (Q9A-8 del ramo
            # Q9a, Q10A-8 del ramo Q10a); PRIMA una sola per ramo
            continue
        r = F.lettura(e, c_k)
        # Q9A-8: con la sola regola Q9A-6 la lettura vale da quel tempo dopo l'invio (come nel Registro), non da quel
        # tempo piu' 1 secondo (W-5)
        if r is None or _da_invio_ha(r, t_k) < lam + (0.0 if nascosto and _da_invio_ha(t_vis, t_k) < lam - EPS
                                                     else 1.0) - EPS:   # Q8A-3; PRIMA r - t_k
            continue
        out.append((k, e))
    return out


def _comando_prima_del_tasto(caso, F, t_k, c_k, t_vis, e):
    """Quattro scelte Q9 (Q9A-8, regola del giro 12 con i due id): istante in cui la VMC esegue, dopo la lettura t_vis e
    non dopo il tasto della finestra Telecomando mandato a t_k (eseguito a e), un comando dell'automazione della
    velocita' c_k del tasto mandato prima del tasto (il riavvio), cambiando la VMC da un'altra velocita'; None se non
    c'e'. Il tempo di risposta noto a Home Assistant e' misurato sulla scelta dall'App uguale al riavvio, letta prima del
    suo arrivo (troppo corto, A27 N.B. «... PUO' ESSERE PRESA PER L'ARRIVO DI QUEL COMANDO»): per Home Assistant il
    riavvio e' gia' arrivato, e il suo vero arrivo, con il tasto ancora dietro di lui, ha le letture dell'arrivo del
    tasto (arrivi_tasto_latenza). Le due letture uguali (stesse letture e stessi comandi, strumenti/coppie.py del giro
    Q9a): X|CO2|s3|a2|L3.7|press|0|24.0|card_u|1|35.1|press|3|38.9|press|1|41.2 (Velocita' 1 dall'App vera letta a
    43,95: atteso 1) e X|CO2|s3|a2|L7.1|press|0|24.0|card_u|1|35.1|press|1|37.7|press|3|38.9 (Velocita' 1 dall'App letta
    a 38,0 per l'arrivo del riavvio delle 34,0: tempo 4,0, vero 7,1; riavvio eseguito a 41,1 e tasto a 42,2, letti a
    43,95: atteso prima solo 3): valgono le due."""
    for t_x, x, src in F.vel:
        if src == 'cmd_ha' and x == c_k and t_vis + EPS < t_x <= e + EPS and F.vel_a(t_x, prima=True) != c_k \
                and any(s == 'ha' and v == c_k and tt < t_k - EPS and abs(tt + caso['L'] - t_x) <= M.TOL + EPS
                        for tt, v, s in F.cmd):
            return t_x
    return None


def _scelta_prima_del_tempo(F, t_k, t_vis, c, lam):
    """Quattro scelte Q9 (Q9A-8, regola del giro 12 con i due id): la scelta dall'App c, letta a t_vis dopo l'invio del
    tasto della finestra Telecomando mandato a t_k nell'ultimo secondo prima del tempo di risposta noto a Home Assistant
    (lam, contato come il Registro: _da_invio_ha) e senza un comando o un tasto della velocita' c in viaggio (il Registro
    la annota come scelta): per il Registro (variabile «spiegata», regola Q9A-6, parte A della regola Q9U-1) la VMC puo' aver gia' eseguito il tasto
    e averlo nascosto con quella scelta, e la lettura della velocita' del tasto da quel tempo dopo l'invio e' una scelta
    nuova. Le due letture uguali (stesse letture e stessi comandi fino a dopo la decisione, strumenti/coppie.py del giro
    Q9a): T4|CO2|s3|a2|L3.7|press|0|24.0|card_u|1|35.2|press|3|38.9|press|1|40.8 (tasto 1 eseguito a 38,9 e nascosto
    dalla Velocita' 3 dall'App letta a 38,95, Velocita' 1 dall'App vera letta a 41,0: atteso 1) e
    X|CO2|s3|a2|L6.2|press|0|24.0|card_u|1|35.2|press|1|37.7|press|3|38.9 (Velocita' 1 dall'App letta a 38,0 per
    l'arrivo del riavvio delle 34,0: tempo 4,0, vero 6,2; riavvio eseguito a 40,2 e letto a 41,0, tasto ancora in
    viaggio: atteso prima solo 3): valgono le due."""
    d = _da_invio_ha(t_vis, t_k)
    if not (lam - 1.0 - EPS <= d < lam - EPS):
        return False
    return not any(v == c and tt < t_vis - EPS and t_vis - tt < 20.0 for tt, v, _s in F.cmd)


def _altra_letta_dopo_la_scelta(F, t_k, t_vis, e, c_k, lam, app_dopo):
    """Quattro scelte Q10 (Q10A-8, giro Q10a, regola del giro 12 con i due id, estensione di QC13 B come Q8A-1 e Q9B-1):
    dopo la scelta dall'App letta a t_vis, prima del vero arrivo del tasto della finestra Telecomando (mandato a t_k,
    eseguito a e, velocita' c_k), Home Assistant legge un cambio a un'altra velocita' piu' del tempo noto (lam) meno
    1,05 s dopo l'invio. Con le letture ogni secondo dopo un comando dell'automazione il tempo misurato e' al piu' 1 s
    (piu' 0,05 di arrotondamento) piu' lungo di quello vero: una VMC con un tempo vero piu' corto puo' aver eseguito il
    tasto subito prima di quel cambio, nascosto da una scelta dall'App della velocita' letta (Foglio 25-12 A27 N.B. «VA
    PERSA SOLO SE DURA MENO DI UN SECONDO»), e una scelta dall'App della velocita' del tasto letta dopo e' una scelta
    nuova. Il Registro Comandi e Scelte (regole R3, S4-2 e dell'ordine di esecuzione di «spiegata», Q10A-5) prende per
    eseguito il tasto e il suo vero arrivo, letto dopo, per una scelta nuova: Home Assistant non distingue i due casi.
    Le due letture uguali (stesse letture, comandi e trigger fino alla decisione, strumenti/vista_g12_v4.py del giro
    Q10a): X|UMID|s0|a6|L6.0|press|6|41.7|press|0|44.0|card_u|1|50.5|press|6|51.7|press|0|52.5 (arrivo del tasto 1
    delle 50,5 letto alle 57,05 dopo la Velocita' 6 letta alle 54,0, arrivo del comando delle 48,0; atteso prima [0]) e
    X|UMID|s0|a6|L3.46|press|0|44.0|card_u|1|50.5|press|0|52.5|press|6|53.98|press|1|56.8 (tasto 1 eseguito a 53,96 e
    nascosto dalla Velocita' 6 dall'App, Velocita' 1 dall'App vera alle 56,8: atteso [1]) hanno le letture 42.0:6
    44.0:0 52.0:6 53.0:0 54.0:6 57.05:1 e i comandi 38.0:6 48.0:6 50.5:1 (tasto) 53.05:6: valgono le due (8 gemelli
    Umidita' del giro Q10a, elenchi/gemelli_g12_v5.txt). Senza (il cambio letto non piu' di quel tempo dopo l'invio)
    una VMC con il tempo misurato esegue il tasto dopo il cambio: la lettura e' il suo arrivo e il Registro la da'. Non
    con un'altra scelta dall'App (istanti app_dopo) fra la scelta e il cambio: il cambio e' quella scelta, e il tasto
    nascosto da lei e' gia' coperto da Q9B-1 nell'altro verso (il gemello X|UMID|s0|a6|L5.0|press|6|41.7|press|0|44.0|
    card_u|1|51.1|press|6|51.7|press|0|54.5 resta con il solo 0, tests/test_q9b_1_modello_tasto_nascosto_in_dubbio.py)."""
    return any(t_vis + EPS < tr < e - EPS and x != c_k and tr - t_k > lam - 1.05 + EPS
               and not any(t < tr + EPS for t in app_dopo) for tr, x in F.raw)


def _da_invio_ha(t, t_k):
    """Quattro scelte Q7 (Q8A-3, regola del giro 12): secondi dall'invio del tasto della finestra Telecomando mandato a
    t_k alla lettura t (a x,95 del banco: un secondo intero di Home Assistant) come il Registro Comandi e Scelte li conta
    nelle regole R3, S4-2 e W-5 di «spiegata» («(t - e[1]) | round(1) >= latenza | round(1)»): l'ora del tasto e'
    annotata al decimo, e un tasto a un decimo esatto del banco (x,x5 di Home Assistant) puo' essere annotato 0,05 s
    prima (966,35 annotato 966,3, come nella regola FT; in virgola mobile capita in tutti e due i versi). Qui il verso
    con 0,05 s in piu': con 0,05 s in meno vale l'ora vera, gia' coperta (con un'altra velocita' letta meno del tempo
    noto dopo l'ora vera il tasto resta in viaggio, _tasti_in_dubbio_in_viaggio, Q8A-1). Le due letture uguali:
    X|CO2|s3|a2|L3.7|press|0|23.4|press|1|33.2|card_u|1|36.0|press|0|37.3 (tempo 2,0 misurato sulla Velocita' 1
    dall'App uguale al riavvio, vero 3,7; tasto 1 in dubbio delle 36,0, annotato 947,0, con la Velocita' 0
    letta a 38,0 di Home Assistant, 1,95 s veri: per il Registro era gia' eseguito e il suo vero arrivo, letto a 43,95,
    e' una scelta; atteso prima solo 0) e X|CO2|s3|a2|L1.2|press|0|23.4|card_u|1|36.0|press|0|37.3|press|1|39.7
    (Velocita' 1 dall'App vera, atteso 1): stesse letture e stessi comandi, valgono le due."""
    return round(t - t_k + (0.05 if abs(t_k * 10.0 - round(t_k * 10.0)) < 1e-6 else 0.0), 2)


def _riletta_dopo_il_tasto(F, t_k, t_vis, e, lam):
    """Quattro scelte Q6 (G12-S3, opzione A decisa dal coordinatore il 28-12-2026, regola del giro 12): la velocita'
    letta a t_vis (la scelta dall'App) e' riletta da una lettura certa (ogni secondo dopo un comando dell'automazione)
    almeno il tempo di risposta noto a Home Assistant (lam) piu' 1 secondo dopo l'invio del tasto mandato a t_k, prima
    della sua esecuzione e (e senza cambi letti in mezzo). Per il Registro Comandi e Scelte (variabile «spiegata», regola
    S4-2 con la rilettura almeno il tempo piu' 1 secondo dopo l'invio, Q5A-9) il tasto era gia' eseguito: il suo vero
    arrivo, letto dopo, e' una scelta nuova. Le due letture uguali: T4|CO2|s3|a2|L3.7|press|0|24.0|press|1|35.5|card_u|
    1|36.6|press|0|37.9 (tempo 2,0 misurato sulla Velocita' 1 dall'App uguale al riavvio, vero 3,7; arrivo del tasto 1
    letto a 41,0) e X|CO2|s3|a2|L1.2|press|0|24.0|card_u|1|36.6|press|0|37.9|press|1|40.3 (Velocita' 1 dall'App vera):
    stesse letture e stessi comandi, valgono le due."""
    return any(_da_invio_ha(x, t_k) >= lam + 1.0 - EPS and t_vis - EPS <= x < e - EPS   # Q8A-3; PRIMA x - t_k
               and not any(t_vis + EPS < tr <= x + EPS for tr, _ in F.raw)
               for x in F.letture_veloci())


def qc11(caso, F, t_c, c):
    """QC11 (giro T1, rapporto g1-inq gruppo E2): scelta dall'App c letta, dopo un comando dell'automazione con la stessa
    velocita' mandato prima della scelta dall'App precedente (che e' diversa da c), mentre per Home Assistant quel comando
    puo' essere ancora in viaggio (_finestra_arrivo), senza tasti della finestra Telecomando in mezzo: Home Assistant non
    distingue l'arrivo del comando (VMC lenta, o copia con la VMC gia' alla sua velocita') da una scelta nuova. Istante
    del comando, o None. Foglio 25-12 A27 N.B. «UNA VELOCITA' SCELTA DALL'APP AIR GUARD O DAL TELECOMANDO DELLA VMC
    UGUALE A QUELLA DI UN COMANDO DELL'AUTOMAZIONE MANDATO PRIMA DI UN'ALTRA SCELTA DALL'APP PUO' ESSERE PRESA PER
    L'ARRIVO DI QUEL COMANDO: PUO' RESTARE LA SCELTA O ESSERE RIMANDATA LA SCELTA DI PRIMA» (QC11 = C, deciso il
    24-12-2026). Giro T3 (S1-QC11): prima la finestra era 6 s dall'invio per ogni comando; ora e' quella del Registro."""
    t_vis = F.lettura(t_c, c)
    if t_vis is None:
        return None
    sc = scelte_caso(caso)
    prima = [x for x in sc if x[0] < t_c - EPS]
    if not prima or prima[-1][1] != 'press' or prima[-1][2] == c:
        return None
    t_p, c_p = prima[-1][0], prima[-1][2]
    t_x = F.lettura(t_p, c_p, fino=t_vis)
    t_x = t_p if t_x is None else t_x
    for tt, v, src in F.cmd:
        if src == 'ha' and v == c and tt < t_p - EPS and 0 < t_vis - tt and _finestra_arrivo(F, tt, c, t_x, t_vis):
            if not any(x[1] == 'card_u' and tt < x[0] < t_c for x in sc):
                return tt
    return None


def _latenza_ha(F, t):
    """Giro T3 (S1-QC11): tempo di risposta della VMC che Home Assistant conosce prima di t, come il Registro Comandi e
    Scelte lo misura (lettura della velocita' dell'ultimo comando o tasto arrivato meno il suo invio, la lettura piu'
    recente; arrivo entro 8 s). None se non e' noto, o se e' misurato solo su tasti della finestra Telecomando (la «t» del
    Registro: puo' essere troppo corto, vale come non noto). Giro T3 (S4-F2): una lettura e' l'arrivo del primo comando o
    tasto in viaggio con la sua velocita' (Registro: «IL PRIMO COMANDO O TASTO IN VIAGGIO CON QUELLA VELOCITA' E QUELLI
    MANDATI PRIMA SONO ESEGUITI»): un comando mandato dopo un tasto della stessa velocita' e letto per la prima volta
    nella stessa lettura non misura il tempo (prima lo misurava, e il tempo del tasto valeva come noto)."""
    arrivi = {}
    for tt, v, src in F.cmd:
        tr = F.lettura(tt + 1e-3, v)
        if tr is None or tr >= t - EPS or tr - tt > 8.0 + EPS or F.vel_a(tt, prima=True) == v:
            continue
        if (tr, v) not in arrivi or tt < arrivi[(tr, v)][0]:
            arrivi[(tr, v)] = (tt, src)
    ult, su_comando = None, False
    for (tr, v), (tt, src) in arrivi.items():
        if src == 'ha':
            su_comando = True
        if ult is None or tr > ult[0]:
            ult = (tr, tr - tt)
    return ult[1] if ult is not None and su_comando else None


def _latenza_tasto_ripetuto(F, t):
    """Quattro scelte Q11 (Q11A-5, giro Q11a, regola del giro 12 con i due id, estensione di QC13 B come Q9A-8): tempo
    di risposta della VMC che il Registro Comandi e Scelte conosce prima di t senza la «t» anche se misurato solo su
    tasti della finestra Telecomando (per _latenza_ha non e' noto): la lettura della velocita' v e' l'arrivo del primo
    tasto in viaggio di v, e l'ultima scelta e' un tasto ripetuto di v mandato dopo di lui, almeno 1,15 s prima della
    lettura e senza una scelta dall'App in mezzo (vmc_master.yaml, Registro Comandi e Scelte, variabile «tasto_scelto»:
    il tasto letto non e' l'ultima scelta, e la latenza non ha la «t»). Con quel tempo il Registro usa le regole del
    tempo noto (R3, S4-2, parte A della regola Q9U-1) e una scelta dall'App di un'altra velocita' letta nell'ultimo
    secondo prima di quel tempo dall'invio del tasto ripetuto puo' averlo nascosto (_scelta_prima_del_tempo): il vero
    arrivo del tasto, letto dopo, ha le letture di una scelta dall'App della sua velocita' fatta subito prima e puo'
    valere come scelta nuova. Le due letture uguali (stesse letture 28.0:1 28.95:2 30.0:1 33.0:0 79.0:1 e stessi
    comandi 23.0:1 24.9:1 tasti, 28.0:0 32.05:0 74.0:1 78.05:1 per tutto il caso):
    X|PDR|s0|a2|L5.0|card_u|1|23.0|card_u|1|24.9|press|2|28.3 (tasto 1 delle 24,9 eseguito a 29,9 dopo la Velocita' 2
    dall'App letta a 28,95: atteso prima solo 2, il codice finisce a 1) e
    X|PDR|s0|a2|L5.0|card_u|1|23.0|card_u|1|24.9|press|2|28.3|press|1|29.5 (Velocita' 1 dall'App vera prima
    dell'arrivo: attesi 1 e 2): valgono le due. None se non c'e'."""
    arrivi = {}
    for tt, v, src in F.cmd:
        tr = F.lettura(tt + 1e-3, v)
        if tr is None or tr >= t - EPS or tr - tt > 8.0 + EPS or F.vel_a(tt, prima=True) == v:
            continue
        if (tr, v) not in arrivi or tt < arrivi[(tr, v)][0]:
            arrivi[(tr, v)] = (tt, src)
    ult, noto = None, False
    for (tr, v), (tt, src) in arrivi.items():
        if src != 'ha':
            sc = [x for x in F.cmd if x[2] == 'user' and x[0] < tr - EPS]
            app = [x[0] for x in F.tasti if sc and sc[-1][0] - EPS < x[0] <= tr + EPS]
            if sc and sc[-1][1] == v and sc[-1][0] > tt + EPS and tr - sc[-1][0] >= 1.15 - EPS and not app:
                noto = True
        if ult is None or tr > ult[0]:
            ult = (tr, tr - tt)
    return ult[1] if ult is not None and noto else None


def _finestra_arrivo(F, tt, c, t_x, t_vis):
    """Giro T3 (S1-QC11): Home Assistant puo' prendere la lettura t_vis della velocita' c per l'arrivo del comando
    dell'automazione mandato a tt (stessa velocita'), con la scelta dall'App di prima letta a t_x, finche' per il Registro
    il comando e' ancora in viaggio (vmc_master.yaml, Registro Comandi e Scelte, variabili «in_viaggio», «spiegata» e
    «arrivo_comando_gia_letto»):
    - comando gia' letto dopo l'invio, prima della lettura della scelta di prima (arrivo gia' visto): la lettura di nuovo
      e' presa per il suo arrivo entro 6 s dall'invio («arrivo del comando gia' letto»);
    - altrimenti il comando resta in viaggio: con il tempo di risposta della VMC non noto (o misurato su un tasto) fino a
      8 s dall'invio, dopo la lettura di un'altra velocita' («come il Rimando della Scelta, che dopo 8 secondi lo considera
      arrivato»); con il tempo noto T fino a T + 10 s («restano in viaggio solo fino a quel tempo piu' 10 secondi»), ma
      solo fino a T + 1 s se la scelta di prima e' letta almeno T dopo l'invio (la VMC aveva gia' eseguito il comando);
      mai oltre 20 s. Prima (giro T1) la finestra era sempre 6 s."""
    eta = t_vis - tt
    if any(tt < tr <= t_x + EPS and x == c for tr, x in F.raw):
        return eta <= 6.0 + EPS
    lam = _latenza_ha(F, t_vis)
    if lam is None:
        return eta < 8.0 - EPS
    if t_x - tt >= lam - EPS:
        return eta < lam + 1.0 - EPS
    return eta < min(lam + 10.0, 20.0) - EPS


def _in_viaggio_per_ha(F, t, c):
    """Giro T3 (S1-COMB): istante del comando dell'automazione di un'altra velocita' che alla lettura della scelta
    dall'App c (fatta o spostata a t) e' ancora in viaggio per Home Assistant, anche se la VMC l'ha gia' eseguito: mandato
    da meno di 8 s, la sua velocita' non ancora letta dopo l'invio e il tempo di risposta della VMC non noto (o misurato
    solo su un tasto: _latenza_ha). Il Rimando della Scelta lo considera arrivato 8 s dopo l'invio e solo allora rimanda
    la scelta (Foglio 25-12 A27 N.B. «UNA VELOCITA' SCELTA MENTRE UN COMANDO DELL'AUTOMAZIONE E' ANCORA IN VIAGGIO VERSO
    LA VMC NON VIENE CANCELLATA: QUANDO IL COMANDO E' ARRIVATO LA SCELTA VIENE RIMANDATA»; le stesse letture di una VMC
    che lo esegue dopo la scelta). None se non ce n'e'."""
    r = F.lettura(t, c)
    if r is None or _latenza_ha(F, r) is not None:
        return None
    out = None
    for tt, v, src in F.cmd:
        if src == 'ha' and v != c and tt <= t + 1e-9 and r - tt < 8.0 - EPS \
                and not any(tt < tr < r - 1e-9 and x == v for tr, x in F.raw):
            out = tt if out is None else max(out, tt)
    return out


def qc8(F, t_c, c, L):
    """QC8: la scelta dall'App c a t_c cambia la VMC mentre e' in viaggio una copia di un comando dell'automazione con
    la velocita' che la VMC aveva gia' (es. il Δ Temp. che ripete la Velocita' 1 memorizzandola), e la copia arriva dopo
    la scelta (la VMC torna alla velocita' del comando). A27 N.B. «QUANDO IL COMANDO E' ARRIVATO LA SCELTA VIENE
    RIMANDATA» (A); Home Assistant, con la latenza della VMC misurata da una lettura che puo' essere una scelta dall'App,
    non distingue l'arrivo della copia da una scelta nuova della stessa velocita' (B, rapporto g9-c1 par. 4.1)."""
    pc = F.cambio_dopo_scelta(t_c, c)
    if pc is None or pc[1] == c or c == F.prima_della_scelta(t_c, c):
        return False
    v = pc[1]
    if F.prima_della_scelta(t_c, c) != v or pc[0] - t_c > L + EPS:
        return False
    # copia: la VMC aveva gia' la velocita' del comando quando e' partito (un comando che la cambia, con una scelta
    # dall'App uguale letta prima del suo arrivo, e' il caso del Registro «arrivo del comando gia' letto», non QC8)
    if not any(src == 'ha' and x == v and tt <= t_c + 1e-9 and abs(tt + L - pc[0]) <= M.TOL + EPS
               and F.vel_a(tt) == v for tt, x, src in F.cmd):
        return False
    # latenza misurata male: prima, una scelta dall'App con la velocita' di un comando dell'automazione ancora in viaggio
    # e' stata letta prima dell'arrivo del comando (Home Assistant la prende per l'esecuzione: tempo di risposta piu'
    # corto di quello vero). Senza questa lettura Home Assistant non ha un tempo sbagliato: la scelta va rimandata (A)
    for t0, v0, src in F.cmd:
        if src != 'ha' or t0 >= t_c:
            continue
        for ta, va, _ in F.tasti:
            if va == v0 and t0 < ta < min(t0 + L, t_c) - EPS:
                tr = F.lettura(ta, v0)
                if tr is not None and tr < t0 + L - EPS and tr < t_c:
                    return True
    return False


def _non_confermati(F, t, L):
    """Velocita' dei comandi dell'automazione partiti prima di t e non ancora confermati da una lettura di Home
    Assistant a t (per Home Assistant ancora «in viaggio»: conferma C3, A27 N.B. «PRIMA CHE HOME ASSISTANT LA
    LEGGA»)."""
    out = set()
    for tt, v, src in F.cmd:
        if src != 'ha' or tt > t + 1e-9:
            continue
        conf = F.lettura(tt + L, v)
        if conf is None or conf >= t - M.EPS:
            out.add(v)
    return out


# --------------------------------------------------------------------------------------------- stato del Foglio
class Stato:
    """Memoria (velocita' di fine allerta), velocita' della VMC secondo il Foglio, scelta in attesa di memorizzazione,
    etichette delle letture alternative usate."""

    def __init__(self, caso, u):
        A, av = caso['A'], caso['avvio']
        self.A, self.av, self.u = A, av, u
        self.da0 = (u == 0)
        self.v = M.imposta(A, u, av)
        self.mem = M._fine(A, u, av)
        self.mem_scelta = False         # la memoria viene da una scelta (non dalla velocita' in uso)
        self.pend = None                # (velocita', primo istante, ultimo istante) della scelta da memorizzare
        self.riav = None                # (istante del riavvio, velocita') dopo la Velocita' 0 (E6/A27, A21)
        self.amb = []
        self.regole = ['RC_ultima']
        self.t_ult = None               # istante (noto a Home Assistant) dell'ultima scelta che cambia qualcosa
        self.marg = 0.0
        self.t_vera = None              # Quattro scelte Q1 (F4): istante vero dell'ultima scelta che ha fissato t_ult
        self.v_rientro = None

    def copia(self):
        s = Stato.__new__(Stato)
        s.__dict__ = {k: (list(v) if isinstance(v, list) else v) for k, v in self.__dict__.items()}
        return s

    def v_a(self, t):
        if self.riav is not None and t >= self.riav[0] - EPS:
            return self.riav[1]
        return self.v


def _mem_stati(s, t):
    """Memorizzazione della scelta in attesa all'istante t (D6/A21 4 s, E6 8 s, F6 16 s). Il TIMING si conta dalla
    scelta; il Foglio non dice se dal tasto, dall'esecuzione o dalla lettura: fra i due istanti valgono le due letture."""
    if s.pend is None:
        return [s]
    c, lo, hi = s.pend
    T = T_MEM[s.A]
    if t - lo < T - EPS:
        return [s]
    a = s.copia()
    a.mem, a.mem_scelta, a.pend = c, True, None
    if t - hi >= T - EPS:
        return [a]
    return [a, s]


def _durante(s, c, t, th, src, L):
    """Scelta c durante l'allerta (stato s, th = istante in cui Home Assistant la conosce); lista di stati."""
    out = []
    for x in _mem_stati(s, t) + _qc9(s, c, th, src) + _c1_memoria(s, c, t, src):
        out += _durante1(x, c, t, th, src, L)
    return out


def _c1_memoria(s, c, t, src):
    """Quattro scelte Q4 (G3, conferma C1 «stesso istante» = stesso decimo dell'orologio di Home Assistant, come
    R_C1_decimo per i comandi di avvio e di fine e per il rientro; A21 «CON UNA SCELTA DALL'APP ... I 4 SECONDI SI CONTANO
    DA QUANDO HOME ASSISTANT LA LEGGE: AL BORDO, ENTRO UN SECONDO, PUO' VALERE L'UNA O L'ALTRA COSA»): tasto della finestra Telecomando di un'altra velocita'
    nello stesso decimo dello scadere della memoria della velocita' in attesa (TIMING dalla lettura che Home Assistant
    conosce): puo' essere premuto prima dello scadere (la velocita' di prima non e' memorizzata) o nello stesso istante
    (memorizzata, _mem_stati). Es. T|UMID|s0|a6|L0.5|press|1|44.0|card_u|3|48.0|card_u|0|48.9: l'Umidita' rilegge allo
    scadere (48,0) e aspetta il tasto 3 dello stesso decimo, la VMC cambia e la memoria della Velocita' 1 cade (riavvio a
    6); prima solo la Velocita' 1 memorizzata e la VMC ferma. Stato in piu' (velocita' di prima non memorizzata).
    Solo con il tasto nello stesso decimo anche dei 4 s contati dalla scelta vera (la velocita' di prima conosciuta da
    Home Assistant nel decimo della scelta: lettura della scelta dall'App): con un tasto di prima letto dopo (TIMING dal
    tasto o dalla lettura, _mem_stati) la velocita' tenuta piu' dei 4 s e' memorizzata (test_v10315_classe_c,
    C|UMID|s0|a6|L0.5|card_u|3|44.0|card_u|0|49.0: tasto 3 letto a 45,0, tasto 0 a 49,0 tenuto 5 s: riavvio sbagliato)."""
    if src != 'card_u' or s.pend is None:
        return []
    c0, lo, hi = s.pend
    T = T_MEM[s.A]
    if (T <= 0 or c == c0 or t - lo < T - EPS or not -EPS <= t - (hi + T) < 0.05 - EPS
            or t - (lo + T) >= 0.05 - EPS):
        return []
    x = s.copia()
    x.regole.append('RC_c1_memoria')
    return [x]


def _qc9(s, c, th, src):
    """(giro 12, rapporto g11-c par. 5) QC9: Umidita' partita da 0, velocita' X diversa da quella di avvio in attesa di
    essere memorizzata, poi Velocita' 0 scelta dall'App letta da 4 a 5 s dopo la lettura di X. A21 «LA SI TIENE ALMENO
    4 SECONDI» si conta dalle scelte vere (lettura A, quella del modello), ma Home Assistant conosce solo le letture
    (fino a circa 1 s dopo la scelta dall'App): con la lettura B valgono le due risposte (Velocita' 0 memorizzata o
    riavvio alla velocita' di avvio). Stati in piu' con l'etichetta di lettura 'QC9=B'.
    Quattro scelte Q4 (G3, estensione di QC9 B con la stessa frase di A21 e la regola del giro 12): lo stesso con
    un'altra velocita' (non X, non quella di avvio, che non cambia nulla: QC2 A) scelta dall'App e letta da 4 a 5 s dopo
    la lettura di X, che chiude la tenuta di X prima della Velocita' 0 «SCELTA DOPO»: Home Assistant non conosce l'istante
    vero della scelta dall'App, solo la sua lettura (T|UMID|s0|a6|L0.5|press|1|44.0|press|3|48.0|card_u|0|48.1, X
    memorizzata, e X|UMID|s0|a6|L0.5|press|1|44.0|press|3|47.9|card_u|0|48.1, X non memorizzata, hanno le stesse letture:
    1 a 44,0, 3 a 48,0, 0 a 48,95). Prima solo con la Velocita' 0 e il codice che non memorizzava X era sbagliato."""
    if s.A != 'UMID' or not s.da0 or src != 'press' or s.pend is None or s.pend[0] in (0, s.av) or c in (s.pend[0], s.av):
        return []
    if not 4.0 - EPS <= th - s.pend[2] < 5.0 - EPS:
        return []
    si, no = s.copia(), s.copia()
    si.mem, si.mem_scelta, si.pend = si.pend[0], True, None        # X memorizzata: la Velocita' 0 e' memorizzata
    no.pend = (no.pend[0], 1e6, 1e6)                                # X non memorizzata: riavvio dopo 4 s
    for x in (si, no):
        x.amb.append(S.lettura('QC9', 'B'))
    return [si, no]


def _durante1(s, c, t, th, src, L):
    """QC10 (giro T1, rapporti g1-inq gruppo A e g1-umid Q3): tasto della Velocita' 0 di nuovo con la VMC gia' ferma che
    aspetta il riavvio (Inquinanti 8 s, Umidita' partita da 0 4 s), prima del comando di riavvio: A = non cambia nulla (il
    riavvio si conta dalla prima Velocita' 0), B = il riavvio riparte dal tasto (_durante1_base). Tasto nello stesso
    decimo del comando di riavvio (decisione C1: un tasto premuto meno di 0,1 s prima di un comando puo' avere il suo
    stesso decimo): puo' essere prima del riavvio (lettura A, VMC gia' ferma) o dopo (letture del riavvio appena
    comandato, senza etichetta: la VMC e' gia' ripartita)."""
    if s.A in T_RIAV and c == 0 and src == 'card_u' and s.riav is not None and t < s.riav[0] + 0.05:
        a = s.copia()
        a.amb.append(S.lettura('QC10', 'A'))
        a.regole.append('RC_inq' if s.A == 'CO2' else 'RC_umid')
        out = _durante1_base(s, c, t, th, src, L)
        if t < a.riav[0] - EPS:
            for b in out:
                b.amb.append('QC10')
        return [a] + out
    return _durante1_base(s, c, t, th, src, L)


def _durante1_base(s, c, t, th, src, L):
    A = s.A
    if s.riav is not None and t >= s.riav[0] - EPS:
        if t <= s.riav[0] + L + GIRO + EPS:
            # riavvio appena comandato: la VMC puo' essere ancora ferma (le due letture)
            b = s.copia()
            b.riav = (b.riav[0] + 1e6, b.riav[1])
            s.v, s.riav = s.riav[1], None
            return _durante1_base(s, c, t, th, src, L) + _durante1_base(b, c, t, th, src, L)
        s.v, s.riav = s.riav[1], None
    marg = T_MEM[A] + L + GIRO + MARG
    base = L + GIRO + MARG
    if A == 'CONG':
        s.regole.append('RC_cong')
        if c == 0:
            if s.mem_scelta:
                b = s.copia()
                b.mem, b.mem_scelta = b.u, False
                b.amb.append('QC1')
                s.amb.append(S.lettura('QC1', 'A'))
                return [s, b]
            return [s]
        s.mem, s.mem_scelta = c, True
        s.v = 0
        s.t_ult, s.marg = th, base
        return [s]
    if A == 'PDR':
        s.regole.append('RC_pdr')
        if c == 0:
            if s.mem_scelta or s.pend is not None:
                b = s.copia()
                b.mem, b.mem_scelta, b.pend = b.u, False, None
                b.amb.append('QC1')
                s.amb.append(S.lettura('QC1', 'A'))
                return [s, b]
            return [s]
        s.pend = (c, t, th)
        s.v = 0
        s.t_ult, s.marg = th, marg
        return [s]
    if A == 'DELTA':
        s.regole.append('RC_delta')
        if c == 1:
            if s.pend is not None:
                b = s.copia()
                b.pend = None
                b.amb.append('QC2')
                s.amb.append(S.lettura('QC2', 'A'))
                return [s, b]
            return [s]
        s.pend = (c, t, th)
        s.v = 1
        s.t_ult, s.marg = th, marg
        return [s]
    if A == 'CO2':
        s.regole.append('RC_inq')
        if c == s.v and s.riav is None:
            if s.da0 and c == 1 and s.pend is not None:
                # QC12 (giro T1, rapporto g1-inq gruppo B): Velocita' 1 di nuovo con la VMC gia' a 1 per una Velocita' 1
                # cambiata non ancora memorizzata: A = non cambia nulla (memorizzata lo stesso), B = la cambiata si perde
                b = s.copia()
                b.pend = None
                b.amb.append('QC12')
                s.amb.append(S.lettura('QC12', 'A'))
                return [s, b]
            return [s]                  # E6: Velocita' 1 con la VMC gia' a 1 (punto 6), o la velocita' che ha
        if c == 0:
            s.mem, s.mem_scelta, s.pend = 0, True, None
            s.v = 0
            s.riav = (th + T_RIAV['CO2'], 1)
            s.t_ult, s.marg = th, T_RIAV['CO2'] + base
            return [s]
        out = [s]
        if s.da0 and c == 1 and (s.pend is not None or s.riav is not None or s.mem == 0):
            # QC6: Velocita' 1 (velocita' degli Inquinanti partiti da 0) con la VMC a un'altra velocita' (scelta non
            # ancora memorizzata, o VMC ferma dalla Velocita' 0 prima del riavvio)
            b = s.copia()
            b.pend, b.riav = None, None
            b.mem, b.mem_scelta, b.v = 0, False, 1
            b.amb.append('QC6')
            b.t_ult, b.marg = th, base
            out.append(b)
            s.amb.append(S.lettura('QC6', 'A'))
        s.pend = (c, t, th)
        s.v, s.riav = c, None
        s.t_ult, s.marg = th, base
        return out
    # UMID
    s.regole.append('RC_umid')
    if s.da0:
        if c == s.av:
            if s.pend is not None:
                b = s.copia()
                b.pend = None
                b.amb.append('QC2')
                s.amb.append(S.lettura('QC2', 'A'))
                out = [s, b]
            elif s.mem_scelta and s.mem != 0:
                b = s.copia()
                b.mem = b.av
                b.amb.append('QC3')
                s.amb.append(S.lettura('QC3', 'A'))
                out = [s, b]
            else:
                out = [s]
            for x in out:
                x.v, x.riav = x.av, None
                x.t_ult, x.marg = th, base
            return out
        if c == 0:
            if s.mem_scelta and s.mem != 0:
                # A21: una velocita' diversa da quella di avvio tenuta almeno 4 s -> la Velocita' 0 e' memorizzata
                s.mem, s.v, s.riav, s.pend = 0, 0, None, None
                s.t_ult, s.marg = th, base
                return [s]
            s.pend = None
            s.mem, s.mem_scelta = 0, False
            s.v = 0
            s.riav = (th + T_RIAV['UMID'], s.av)
            s.t_ult, s.marg = th, T_RIAV['UMID'] + base
            return [s]
        s.pend = (c, t, th)
        s.v, s.riav = c, None
        s.t_ult, s.marg = th, marg
        return [s]
    if c == s.v and s.riav is None:
        return [s]
    s.pend = (c, t, th)
    s.v = c
    s.t_ult, s.marg = th, marg
    return [s]


def _fine_durante(s):
    """Rientro del sensore: la scelta non ancora memorizzata resta (D6, F6, A21 «SE L'ALLERTA FINISCE PRIMA CHE SIA
    MEMORIZZATA, RESTA LA VELOCITA' SCELTA»; E6 «MEMORIZZATA ... E MANTENUTA ANCHE A FINE ALLERTA»)."""
    if s.pend is not None:
        s.mem, s.mem_scelta, s.pend = s.pend[0], True, None


def _attesa_fine(s, c):
    s.regole.append('RC_attesa_fine')
    own = M.propria(s.A, s.u, s.av)
    if c == own:
        return [s]
    s.mem, s.mem_scelta = c, True
    return [s]


def _dopo(s, c):
    s.regole.append('RC_dopo')
    s.mem, s.mem_scelta = c, True
    return [s]


def _noto(caso, F, t, src, c, fino_al_cambio=True):
    """Istante in cui Home Assistant conosce la scelta (lettura o esecuzione del tasto) e in cui arriva il comando
    dell'automazione eventualmente in viaggio; mai prima di t. ``fino_al_cambio`` (Quattro scelte Q2, D3): la lettura
    di un tasto solo fino al cambio di velocita' dopo la sua esecuzione; con False la prima lettura della sua velocita'
    anche dopo, come prima (prevedi prova tutti e due: non distingue, valgono le due; la Classe Q, modello_q, chiede solo
    False: le sue finestre V1 / V2 sono tarate su quella lettura)."""
    L = caso['L']
    if src == 'card_u':
        x = F.esecuzione_tasto(t, c)
        x = t + L if x is None else x
        # Quattro scelte Q2 (D3): la lettura del tasto e' solo quella prima che la VMC cambi di nuovo velocita'; un tasto
        # della velocita' che Home Assistant legge gia' (Velocita' 0 di nuovo dopo un tasto mai letto) non ha una lettura
        # sua e Home Assistant puo' conoscerlo da quando la VMC lo esegue. Prima valeva solo la prima lettura della sua
        # velocita' anche molto dopo (per esempio la fine dell'allerta) e il riavvio degli Inquinanti si contava da li'
        nx = F.prossimo_cambio(x) if fino_al_cambio else None
        r = F.lettura(x, c, fino=nx[0] if nx else None)
        th = max(x, r if r is not None else x)
    else:
        r = F.lettura(t, c)
        th = r if r is not None else t
    for tt, v, s in F.cmd:
        if s == 'ha' and tt <= t + 1e-9 and tt + L > t + 1e-9:
            th = max(th, tt + L)
    for tt, v, s in F.cmd:
        # A27 N.B. «QUANDO IL COMANDO E' ARRIVATO LA SCELTA VIENE RIMANDATA» (dopo il giro di conferma, R_P23): la
        # scelta rimandata vale dall'arrivo del rimando
        if s == 'ha' and v == c and th - EPS <= tt <= th + GIRO + MARG and tt > t + EPS:
            th = max(th, tt + L)
            break
    return max(t, th)


def _qc5(caso, F, t, src_prec, c_prec, t_prec):
    """QC5: scelta fatta dopo lo scadere di un'attesa (avvio o fine) mentre l'automazione aspetta ancora che la VMC
    esegua un tasto premuto prima (A27 N.B. «SI ASPETTA CHE LA VMC LO ESEGUA (MAX 12 SECONDI)»): fase dell'attesa."""
    if src_prec != 'card_u':
        return None
    _, t_a, t_off, t_e = _tempi(caso)
    x = F.esecuzione_tasto(t_prec, c_prec)
    x = t_prec + caso['L'] if x is None else x
    for K, prima in ((t_a, 'attesa_avvio'), (t_e, 'attesa_fine')):
        if M.T_ON[caso['A']] == 0 and K == t_a:
            continue
        if t_prec < K - EPS and x > K + EPS and K - EPS <= t <= K + M.MAX_ATT + EPS:
            return prima
    return None


def _qc7(caso, F, scelte):
    """Giro «tre scelte» (24-12-2026): la coppia (App, tasto) di due scelte sole (Classe C), o None. Per N scelte:
    _qc7_coppie."""
    srcs = [x[1] for x in scelte]
    if sorted(srcs) != ['card_u', 'press']:
        return None
    return _qc7_coppia(caso, F, scelte, srcs.index('press'), srcs.index('card_u'))


def _qc7_coppie(caso, F, scelte):
    """Giro «tre scelte» (24-12-2026): ogni coppia (scelta dall'App, tasto della finestra Telecomando) di QC7 fra le N
    scelte (A27 N.B. «SE UN TASTO DELLA FINESTRA TELECOMANDO E UNA VELOCITA' SCELTA DALL'APP ... ARRIVANO A MENO DI 5
    SECONDI L'UNO DALL'ALTRA, SENZA CHE HOME ASSISTANT LEGGA LA VELOCITA' FRA I DUE ... PUO' RESTARE L'UNO O L'ALTRA»:
    la regola vale per ogni tasto vicino a una scelta dall'App). Con due scelte e' la sola coppia di _qc7."""
    out = []
    for ia, a in enumerate(scelte):
        if a[1] != 'press':
            continue
        for it, k in enumerate(scelte):
            if k[1] == 'card_u':
                q = _qc7_coppia(caso, F, scelte, ia, it)
                if q is not None:
                    out.append(q)
    return out


def _qc7_coppia(caso, F, scelte, ia, it):
    """QC7: un tasto della finestra Telecomando e una scelta dall'App (in un ordine o nell'altro) senza nessuna lettura
    di Home Assistant fra i due: l'ordine vero non e' visibile. Home Assistant sa quando ha mandato il tasto; della
    scelta dall'App sa solo che e' stata fatta dopo l'ultima lettura con la velocita' di prima e non dopo la lettura che
    la mostra. Nessuna lettura fra i due vuol dire: meno di 5 s (A27 «HOME ASSISTANT LEGGE LA VELOCITA' OGNI 5
    SECONDI», RS), nessuna lettura certa in mezzo (ogni secondo dopo un comando dell'automazione, rilettura allo
    scadere di un'attesa con TIMING) e nessun cambio letto in mezzo; la scelta dall'App letta dopo l'invio del tasto
    (letta prima, l'ordine si vede). Ritorna (indice dell'App, indice del tasto) o None."""
    t_app, _, c_app = scelte[ia]
    t_k = scelte[it][0]
    lo, hi = min(t_app, t_k), max(t_app, t_k)
    if hi - lo < EPS or hi - lo >= M.RS:
        return None
    _, t_a, _, t_e = _tempi(caso)
    certe = F.letture_veloci() + [x for x, T in ((t_a, M.T_ON[caso['A']]), (t_e, M.T_OFF[caso['A']])) if T > 0]
    # Quattro scelte Q3 (C5): la lettura certa e' «in mezzo» solo se cade piu' di 0,05 s dopo la prima scelta e piu' di
    # 0,05 s prima della seconda, con i conti arrotondati al centesimo (gli istanti del caso hanno un decimale, le
    # letture ogni secondo cadono a x,x5: una lettura a 0,05 s esatti da una scelta ha la stessa ora al decimo nel
    # Registro e non separa i due). PRIMA: `lo + 0.05 < x < hi - 0.05` in virgola mobile, con 54.9 + 0.05 =
    # 54.949999999999996 < 54.95 la lettura delle 54,95 contava in mezzo a un tasto alle 54,9 e QC7 C non valeva.
    if any(round(x - lo, 2) > 0.05 and round(hi - x, 2) > 0.05 for x in certe):
        return None
    # Quattro scelte Q3 (C5): lo stesso per un cambio letto in mezzo (gemello
    # X|UMID|s0|a6|L3.7|card_u|1|44.0|press|0|48.8|card_u|1|56.9|press|3|57.2: l'arrivo del riavvio letto alle 56,95 ha
    # la stessa ora al decimo del tasto delle 56,9 nel Registro, '…68.0', e Home Assistant non sa se e' prima o dopo il
    # tasto). PRIMA: `lo + EPS < x < hi - EPS`, ogni cambio letto fra i due separava.
    if any(round(x - lo, 2) > 0.05 and round(hi - x, 2) > 0.05 for x, _ in F.raw):
        return None
    if F.prima_della_scelta(t_app, c_app) == c_app:
        return None                     # la velocita' che la VMC ha ancora: nessun effetto (RC_persa)
    pc = F.cambio_dopo_scelta(t_app, c_app)
    t_vis = F.lettura(t_app, c_app, fino=pc[0] if pc else None)
    if t_vis is None or t_vis < t_k - EPS:
        return None                     # mai letta (A27 N.B.: LET/persa) o letta prima del tasto (ordine visibile)
    return ia, it


def scelte_caso(caso):
    """Le scelte del caso in ordine di tempo: lista di (istante, fonte, velocita'). Classe C: le due scelte (t_c, src, c)
    e (t_c2, src2, c2); giro «tre scelte» (24-12-2026, Classe T): caso['scelte'] = [[t, fonte, velocita'], ...] con N
    scelte. Ogni scelta e' gestita dalle regole della sua fase partendo dallo stato lasciato dalle scelte prima
    (RC_ultima: A27 «SE NEL FRATTEMPO SI SCEGLIE UN'ALTRA VELOCITA' ... LA SCELTA VIENE GESTITA DALLE REGOLE SOPRA»,
    A27 N.B. «CONTA L'ULTIMO TASTO PREMUTO»): il Foglio non ha regole proprie per la terza scelta."""
    if caso.get('scelte'):
        return [(round(float(t), 1), src, int(c)) for t, src, c in caso['scelte']]
    # (le letture della Classe Q usano letture_press con una scelta sola, senza t_c/t_c2)
    return [(caso[t], caso[f], caso[v]) for t, f, v in (('t_c', 'src', 'c'), ('t_c2', 'src2', 'c2')) if t in caso]


_ETICHETTA_LETTURA = {'RC_latenza': S.lettura('QC8', 'B', 'C'), 'RC_arrivo': S.lettura('QC11', 'B', 'C'),
                      'RC_tasto_viaggio': S.lettura('QC13', 'B')}


def prevedi(caso, F):
    """Letture ammesse: lista di dict(finale, dur, amb, flag, regole, nome).

    Quattro scelte Q2 (D3): l'istante in cui Home Assistant conosce un tasto della finestra Telecomando eseguito e
    superato da un altro cambio prima di una lettura della sua velocita' (_noto) non si distingue: la prima lettura della
    sua velocita' anche molto dopo (come prima: il tasto resta in viaggio per Home Assistant) o l'esecuzione (D3: la
    lettura solo prima del cambio dopo). Valgono le due (regola del giro 12, QC11 C: se Home Assistant non distingue,
    valgono le due letture; Foglio 25-12 A27 N.B. «SE UN TASTO DELLA FINESTRA TELECOMANDO E UNA VELOCITA' SCELTA DALL'APP
    AIR GUARD O DAL TELECOMANDO DELLA VMC ARRIVANO A MENO DI 5 SECONDI L'UNO DALL'ALTRA, SENZA CHE HOME ASSISTANT LEGGA LA
    VELOCITA' FRA I DUE, HOME ASSISTANT NON PUO' SAPERE QUALE E' STATO SCELTO PER ULTIMO: PUO' RESTARE L'UNO O
    L'ALTRA»): le letture ammesse sono quelle di tutti e due, la seconda calcolata solo se un tasto ha i
    due istanti diversi. Prima solo la prima lettura della sua velocita'; con il solo istante di D3, 7 dei 90.173 grezzi
    della non regressione del giro Q1, giusti, diventavano sbagliati (per esempio
    X|CO2|s0|a2|L0.5|card_u|3|24.0|press|1|25.0|press|1|25.9|press|1|26.1)."""
    out = _prevedi(caso, F, True)
    if any(src == 'card_u' and _noto(caso, F, t, src, c) != _noto(caso, F, t, src, c, fino_al_cambio=False)
           for t, src, c in scelte_caso(caso)):
        out += [a for a in _prevedi(caso, F, False) if a not in out]
    return out


def _prevedi(caso, F, fino_al_cambio):
    """prevedi con l'istante del tasto di _noto(fino_al_cambio)."""
    A, L = caso['A'], caso['L']
    t_on, t_a, t_off, t_e = _tempi(caso)
    scelte = scelte_caso(caso)
    istanti = [x[0] for x in scelte]
    opz = []
    situa = []          # per scelta: (QC4 si pone: lettura dall'istante della lettura; QC5 si pone)
    viaggio = []        # Quattro scelte Q2 (D1): scelte dall'App che possono essere prese per l'arrivo di un tasto
    q7s = _qc7_coppie(caso, F, scelte)
    for i, (t, src, c) in enumerate(scelte):
        let = letture_press(caso, F, t, c) if src == 'press' else [(True, 'RC_ultima', None, t)]
        alt = []
        for (presa, reg, flag, te) in let:
            fte = fasi(caso, te) if te == t else sorted(set(fasi(caso, te)) | set(fasi(caso, te - 0.05)))
            for ph in fte:
                if te == t or reg == 'RC_rilettura0' or ph not in fasi(caso, t) or any(t < o <= te + EPS for o in istanti):
                    alt.append((te, src, c, presa, reg, flag, ph, _ETICHETTA_LETTURA.get(reg)))
        if src == 'card_u' and M.T_ON[A] > 0 and abs(t - t_a) < 1e-6 and \
                c in {M.imposta(A, x, caso['avvio']) for x in [caso['s0']] + [y[2] for y in scelte[:max(i, 1)]]}:
            # A27 N.B. (decisione 9): tasto con la velocita' dell'allerta nello stesso istante in cui parte: velocita'
            # in uso
            alt += [(t, src, c, True, 'RC_uso', None, 'attesa_avvio', None)]
        # QC5: rispetto all'ultimo tasto della finestra Telecomando premuto prima (con due scelte: la prima)
        prec = [y for y in scelte[:i] if y[1] == 'card_u'][-1:] if i >= 1 else []
        if prec:
            q = _qc5(caso, F, t, *prec[0][1:], prec[0][0])
            if q is not None:
                alt += [(t, src, c, presa, reg, flag, q, 'QC5') for (presa, reg, flag, te) in let if te == t]
        for q7 in [x for x in q7s if x[0] == i]:
            # QC7: la scelta dall'App dall'altra parte del tasto (stessa fase del tasto, subito prima o subito dopo):
            # App poi tasto -> anche dopo il tasto (ordine in cui Home Assistant li vede, B/C); tasto poi App -> anche
            # prima del tasto (C). La lettura con l'ordine vero e' segnata 'QC7=A/C' o 'QC7=A/B/C' (sotto)
            t_k = scelte[q7[1]][0]
            dopo = t < t_k
            te7 = t_k + (1e-3 if dopo else -1e-3)
            alt += [(te7, src, c, True, 'RC_ordine', flag, ph, S.lettura('QC7', 'B', 'C') if dopo else
                     S.lettura('QC7', 'C')) for (presa, reg, flag, te) in let if te == t and presa
                    for ph in fasi(caso, t_k)]
        situa.append((any(x[1] == 'RC_lettura' for x in let), any(x[7] == 'QC5' for x in alt),
                      any(x[1] == 'RC_latenza' for x in let)))
        opz.append(alt)
        if src == 'press' and any(not x[0] for x in let):
            viaggio.append(i)
    # Quattro scelte Q2 (D1, estensione di QC13 = B): con la scelta dall'App i persa, letta mentre il tasto k della sua
    # velocita' e' ancora in viaggio (Home Assistant prende la lettura per l'arrivo del tasto), il vero arrivo del tasto,
    # eseguito dopo la lettura, puo' valere come una scelta nuova dall'App all'istante dell'esecuzione (arrivi_tasto).
    # Prima il tasto contava solo al suo istante
    dip = {}
    for i in viaggio:
        for k, e in arrivi_tasto(caso, F, scelte, i):
            if k in dip:
                dip[k].add(i)
                continue
            dip[k] = {i}
            opz[k] = opz[k] + [(e, 'press', scelte[k][2], True, 'RC_arrivo_tasto', None, ph, S.lettura('QC13', 'B'))
                               for ph in fasi(caso, e)]
            # Quattro scelte Q5 (Q5A-10): il vero arrivo del tasto vale come una scelta dall'App fatta in quell'istante
            # (D1) anche per QC7: con un altro tasto j premuto a meno di 5 s, senza letture in mezzo e con l'arrivo letto
            # dopo il tasto j (_qc7_coppia, come per una scelta dall'App vera), l'ordine non si vede e vale anche
            # dall'altra parte del tasto j (Foglio 25-12 A27 N.B. «SE UN TASTO DELLA FINESTRA TELECOMANDO E UNA
            # VELOCITA' SCELTA DALL'APP ... ARRIVANO A MENO DI 5 SECONDI L'UNO DALL'ALTRA, SENZA CHE HOME ASSISTANT LEGGA
            # LA VELOCITA' FRA I DUE, ... PUO' RESTARE L'UNO O L'ALTRA», QC7 = C). Gemello con le stesse letture:
            # X|CO2|s3|a2|L3.7|press|0|24.0|press|6|27.4|press|0|29.0|card_u|1|32.7 (Velocita' 0 dall'App vera alle
            # 29,0, attesi 0 e 1). PRIMA l'arrivo valeva solo al suo istante e
            # T4|CO2|s3|a2|L3.7|press|0|24.0|card_u|0|25.3|press|6|27.4|card_u|1|32.7 ammetteva solo 1.
            s2 = list(scelte)
            s2[k] = (e, 'press', scelte[k][2])
            for j, (t_j, src_j, _c) in enumerate(scelte):
                if j == k or src_j != 'card_u' or _qc7_coppia(caso, F, s2, k, j) is None:
                    continue
                dopo = e < t_j
                te7 = t_j + (1e-3 if dopo else -1e-3)
                opz[k] = opz[k] + [(te7, 'press', scelte[k][2], True, 'RC_arrivo_tasto', None, ph,
                                    S.lettura('QC7', 'B', 'C') if dopo else S.lettura('QC7', 'C'))
                                   for ph in fasi(caso, t_j)]
    # Quattro scelte Q11 (Q11B-5, regola del giro 12, come D1): con la scelta dall'App i persa, letta come l'arrivo di un
    # comando dell'automazione della sua velocita' (tempo non noto o lettura piu' di quel tempo meno 1 secondo dopo
    # l'invio, _preso_per_arrivato), il vero arrivo del tasto k di un'altra velocita',
    # mandato prima del comando ed eseguito dopo la lettura, puo' valere come una scelta nuova dall'App all'istante
    # dell'esecuzione (arrivi_tasto_comando). PRIMA il tasto contava solo al suo istante
    for i in viaggio:
        for k, e in arrivi_tasto_comando(caso, F, scelte, i):
            if k in dip:
                dip[k].add(i)
                continue
            dip[k] = {i}
            opz[k] = opz[k] + [(e, 'press', scelte[k][2], True, 'RC_arrivo_tasto', None, ph, S.lettura('QC13', 'B'))
                               for ph in fasi(caso, e)]
    # Quattro scelte Q2 (Q4B-3): con il tempo di risposta della VMC noto a Home Assistant piu' corto di quello vero, il
    # vero arrivo del tasto k in viaggio alla lettura della scelta dall'App i puo' valere come una scelta nuova dall'App
    # (arrivi_tasto_latenza; non distingue: valgono le due). Prima il tasto contava solo al suo istante
    lat_dip = set()
    for i in range(len(scelte)):
        for k, e in arrivi_tasto_latenza(caso, F, scelte, i):
            if k in lat_dip:
                continue
            lat_dip.add(k)
            opz[k] = opz[k] + [(e, 'press', scelte[k][2], True, 'RC_latenza_tasto', None, ph, None)
                               for ph in fasi(caso, e)]
    out = []
    for combo in itertools.product(*opz):
        if any(x[4] == 'RC_arrivo_tasto' and not any(not combo[i][3] for i in dip[k])
               for k, x in enumerate(combo)):
            continue
        flags = [x[5] for x in combo if x[5]]
        prese = sorted([x for x in combo if x[3]], key=lambda x: (x[0], x[4] == 'RC_lettura'))
        extra = sorted({x[7] for x in combo if x[7]} | ({'QC4'} if any(x[4] == 'RC_lettura' for x in combo) else set()))
        # lettura A (principale) nella situazione di QC4 / QC5: etichetta di lettura (modello_scelte.lettura)
        for (q4, q5, q8), x in zip(situa, combo):
            if q4 and x[3] and x[4] != 'RC_lettura':
                extra.append(S.lettura('QC4', 'A'))
            if q5 and x[7] != 'QC5':
                extra.append(S.lettura('QC5', 'A'))
            if q8 and x[3]:
                extra.append(S.lettura('QC8', 'A', 'C'))       # QC8: la scelta presa e rimandata (A27 N.B.)
        for q7 in [x for x in q7s if combo[x[0]][3] and combo[x[0]][4] != 'RC_ordine']:
            # QC7: ordine vero (A, anche C; tasto poi App: anche B) o, App poi tasto, App letta dopo il tasto (B/C)
            app_prima = scelte[q7[0]][0] < scelte[q7[1]][0]
            if combo[q7[0]][4] == 'RC_lettura' and app_prima:
                extra.append(S.lettura('QC7', 'B', 'C'))
            else:
                extra.append(S.lettura('QC7', 'A', 'C') if app_prima else S.lettura('QC7', 'A', 'B', 'C'))
        pre = [x for x in prese if x[6] in ('prima', 'attesa_avvio')]
        u = pre[-1][2] if pre else caso['s0']
        s0_ = Stato(caso, u)
        if pre:
            s0_.regole.append('RC_uso')
        if any(not x[3] for x in combo):
            s0_.regole.append('RC_persa')
        if any(x[4] == 'RC_rilettura0' for x in combo):
            s0_.regole.append('RC_rilettura0')
        if any(x[4] == 'RC_latenza_tasto' for x in combo):
            s0_.regole.append('RC_latenza_tasto')
        th_pre = max([_noto(caso, F, x[0], x[1], x[2], fino_al_cambio) for x in pre] + [t_a])
        s0_.t_ult, s0_.marg = th_pre, L + GIRO + MARG
        perse = [x[0] for x in combo if not x[3] and x[0] < t_off]
        # QC7: la scelta dall'App spostata dopo il tasto oltre il rientro ha cambiato la VMC al suo istante vero (prima
        # del rientro): per il controllo prima del rientro vale come una scelta persa
        perse += [sc[0] for sc, x in zip(scelte, combo) if x[4] == 'RC_ordine' and sc[0] < t_off <= x[0]]
        if perse and max(perse) + M.RS > s0_.t_ult + s0_.marg:
            # una scelta dall'App persa cambia la VMC finche' Home Assistant non la rilegge: niente controllo prima
            # del rientro se e' l'ultima
            s0_.t_ult, s0_.marg = max(perse), M.RS + L + GIRO + MARG
        # Quattro scelte Q9 (Q9A-2): un tasto della finestra Telecomando eseguito dalla VMC dopo una scelta presa piu'
        # tarda (premuta dopo il tasto e prima del suo arrivo) cambia la VMC alla sua velocita' finche' Home Assistant non
        # legge il suo arrivo (ogni 5 secondi) e il Rimando della Scelta rimanda l'ultima scelta: niente controllo prima
        # del rientro fino al suo arrivo (Foglio 25-12 A27 N.B. «CONTA L'ULTIMO TASTO PREMUTO», «HOME ASSISTANT LEGGE LA
        # VELOCITA' DELLA VMC OGNI 5 SECONDI», «QUANDO IL COMANDO E' ARRIVATO LA SCELTA VIENE RIMANDATA»). Es.
        # T4|CO2|s0|a2|L3.7|card_u|1|24.0|card_u|0|24.9|card_u|0|30.3|press|3|31.2 (tasto 0 delle 30,3 eseguito a 34,0
        # dopo la Velocita' 3 dall'App delle 31,2, letto a 38,9 e rimandata la 3 alle 38,9: VMC a 0 al rientro delle 42,0).
        # PRIMA il controllo contava solo dall'ultima scelta
        tardi = [e for (t_k, src_k, c_k), x in zip(scelte, combo) if src_k == 'card_u' and abs(x[0] - t_k) < EPS
                 for e in [F.esecuzione_tasto(t_k, c_k)] if e is not None and e < t_off - 0.05 - EPS
                 and F.vel_a(e, prima=True) != c_k and any(y[3] and t_k + EPS < y[0] < e - EPS for y in combo)]
        if tardi and max(tardi) + M.RS + L + GIRO + MARG > s0_.t_ult + s0_.marg:
            s0_.t_ult, s0_.marg = max(tardi), M.RS + L + GIRO + MARG
        # QC11: la scelta presa per l'arrivo del comando lascia la VMC alla sua velocita' fino al Rimando della scelta di
        # prima (8 s dall'invio del comando): niente controllo prima del rientro fino al suo arrivo
        arr = [qc11(caso, F, sc[0], sc[2]) for sc, x in zip(scelte, combo) if x[4] == 'RC_arrivo']
        # Giro T3 (S1-COMB): la scelta dall'App presa e letta con un comando dell'automazione di un'altra velocita' ancora
        # in viaggio per Home Assistant (_in_viaggio_per_ha) aspetta il Rimando della Scelta, 8 s dall'invio del comando:
        # niente controllo prima del rientro fino al suo arrivo
        arr += [tt for sc, x in zip(scelte, combo) if x[3] and sc[1] == 'press'
                for tt in [_in_viaggio_per_ha(F, x[0], sc[2])] if tt is not None]
        stati = [s0_]
        for ph in ('durante', 'attesa_fine', 'dopo'):
            for (t, src, c, presa, reg, flag, f, q) in prese:
                if f != ph:
                    continue
                # Quattro scelte Q2 (D3): la Velocita' 0 che conta dalla rilettura e' nota a Home Assistant da li'
                th = t if reg == 'RC_rilettura0' else _noto(caso, F, t, src, c, fino_al_cambio)
                nuovi = []
                for s in stati:
                    if ph == 'durante':
                        prima = (s.t_ult, s.marg)
                        for x in _durante(s, c, t, th, src, L):
                            if (x.t_ult, x.marg) != prima:
                                x.t_vera = t
                            nuovi.append(x)
                    elif ph == 'attesa_fine':
                        nuovi += _attesa_fine(s, c)
                    else:
                        nuovi += _dopo(s, c)
                stati = nuovi
            if ph == 'durante':
                nuovi = []
                for s in stati:
                    nuovi += _mem_stati(s, t_off)
                stati = nuovi
                for s in stati:
                    if perse and (s.t_vera is None or max(perse) > s.t_vera + EPS) and \
                            max(perse) + M.RS + L + GIRO + MARG > s.t_ult + s.marg:
                        # Quattro scelte Q1 (F4): la scelta dall'App persa dopo l'ultima scelta che cambia qualcosa
                        # resta l'ultima anche se quella scelta e' trattata dopo (tasto prima della persa nell'ordine
                        # vero): la VMC e' alla velocita' persa finche' Home Assistant non la rilegge [Foglio Logiche
                        # A27 N.B. «VA PERSA SOLO SE DURA MENO DI UN SECONDO»]. Prima la protezione messa sullo stato
                        # iniziale era sostituita da una scelta precedente trattata dopo
                        s.t_ult, s.marg = max(perse), M.RS + L + GIRO + MARG
                    if arr and max(arr) + 8 + L + GIRO + MARG > s.t_ult + s.marg:
                        s.t_ult, s.marg = max(arr) + 8, L + GIRO + MARG
                    if tardi and max(tardi) + M.RS + L + GIRO + MARG > s.t_ult + s.marg:
                        s.t_ult, s.marg = max(tardi), M.RS + L + GIRO + MARG       # Quattro scelte Q9 (Q9A-2)
                    s.v_rientro = s.v_a(t_off - 0.05) if s.t_ult + s.marg < t_off - 0.05 else None
                    _fine_durante(s)
        for s in stati:
            out.append(dict(finale=s.mem, dur=s.v_rientro, amb=sorted(set(s.amb) | set(extra)), flag=flags,
                            regole=list(dict.fromkeys(s.regole)),
                            nome='+'.join(f"{x[6]}:{'presa' if x[3] else 'persa'}" for x in combo)))
    return out


def valuta(caso, grezzo):
    if grezzo.get('error'):
        return dict(esito='sbagliato', motivi=['ERR: errore dello scenario: ' + str(grezzo['error'])[-300:]],
                    istanti_diversi=-1)
    F = M.Fatti(grezzo, caso['s0'])
    motivi = []
    if F.v0 != caso['s0']:
        motivi.append(f'PREP: VMC a {F.v0} all\'inizio invece di {caso["s0"]}')
    t_off = caso['t_off']
    v_r = F.vel_a(t_off - 0.05)
    alts = prevedi(caso, F)
    ok = []
    for a in alts:
        if a['flag']:
            continue
        if F.finale != a['finale']:
            continue
        if a['dur'] is not None and v_r != a['dur']:
            continue
        rim, resp = S.giudica(a['amb'])
        ok.append((len(resp), len(rim), a, rim, resp))
    if ok and not motivi:
        # etichette -> scelte (modello_scelte.giudica): giusto / da_decidere (domande senza scelta) / sbagliato (il
        # codice segue solo letture non scelte: il motivo nomina la scelta)
        ok.sort(key=lambda x: (x[0], x[1]))
        n_resp, n_rim, a, rim, resp = ok[0]
        if not n_resp and not n_rim:
            return dict(esito='giusto', motivi=[], istanti_diversi=0)
        if not n_resp:
            return dict(esito='da_decidere', motivi=[f"{q}: lettura {a['nome']}" for q in rim], istanti_diversi=0)
        return dict(esito='sbagliato', motivi=[S.motivo(d, x, a['nome']) for d, x in resp], istanti_diversi=0)
    princ = [a for a in alts if not S.giudica(a['amb'])[1]] or alts
    a = princ[0]
    fin = sorted({x['finale'] for x in princ})
    if F.finale not in fin:
        motivi.append(f"FIN: velocita' finale {F.finale}, attesa {'/'.join(map(str, fin))} ({a['nome']})")
    durs = sorted({x['dur'] for x in princ if x['dur'] is not None})
    if durs and v_r not in durs and all(x['dur'] is not None for x in princ):
        motivi.append(f"DUR: VMC a {v_r} prima del rientro, attesa {'/'.join(map(str, durs))}")
    for x in princ:
        motivi += [f for f in x['flag'] if f not in motivi]
    if len(motivi) == 0:
        motivi.append('COMB: nessuna lettura con finale e velocita\' prima del rientro insieme '
                      f"(finale {F.finale}, prima del rientro {v_r})")
    motivi.append('regole: ' + ', '.join(a['regole']))
    return dict(esito='sbagliato', motivi=motivi, istanti_diversi=0)
