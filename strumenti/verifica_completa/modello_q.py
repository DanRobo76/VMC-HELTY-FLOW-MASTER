"""Modello del Foglio Logiche per la Classe Q: due allerte e una scelta durante la seconda (giro 20, agente g20-q,
22-12-2026).

Scritto SOLO dal Foglio in vigore (Versione del 16-12-2026: tabella delle priorita', A3, A4, C6, D6, E6, F6, C7-G13,
A21, A27, A28), dalle decisioni 1-14 (REGOLE.md) e da decisioni.md; nessuna riga del codice dell'automazione. Riusa
del modello della Classe A le costanti del Foglio (TIMING), imposta/_fine (C7-G13) e i FATTI osservati del simulatore
(modello.Fatti), della Classe C le letture di una scelta dall'App (modello_c.letture_press: A27 N.B., presa o persa) e
l'istante in cui Home Assistant conosce la scelta (modello_c._noto), della Classe B il controllo dei sensori
(modello_b.sensori). Dominio in dominio_q.py.

Cosa controlla (come la Classe C, meno della Classe A che confronta ogni istante):
  1. FIN: la velocita' finale (37 s dopo il comando di fine di A1);
  2. V1: la velocita' della VMC 0,05 s prima del rientro di A1, quando la velocita' riportata da A2 (o la scelta, se e'
     dopo la fine di A2) e' ferma: velocita' che A1 tiene dopo la fine di A2 (A21, E6, A27);
  3. V2: la velocita' della VMC 0,05 s prima del rientro di A2, quando la scelta e' fatta prima della memorizzazione ed
     e' ferma: velocita' che A2 impone (C6 0, D6 1, F6 0) o tiene (E6);
  4. LET: una scelta dall'App che Home Assistant non legge mai quando A27 N.B. non permette di perderla.

Lettura del Foglio (REGOLE_Q, cella accanto). La scelta passa per la sua fase rispetto ad A2 (prima / attesa
dell'avvio, durante, attesa della fine, dopo; nello stesso decimo di un comando o del rientro valgono le due fasi:
decisioni 2 e 7, conferma C1). A2 tratta la scelta con la sua cella e alla sua fine riporta la velocita' r:
- prima / attesa dell'avvio di A2: la scelta e' la velocita' in uso all'avvio di A2 (A27 N.B. «UNA VELOCITA' SCELTA
  NEGLI ULTIMI SECONDI DI UN'ATTESA VALE ANCHE SE NON E' ANCORA STATA LETTA»; C6/D6 «A FINE ALLERTA: RIPRISTINO DELLA
  VELOCITA' IN USO»; F6 ripristino): r = scelta;
- durante A2: Congelamento C6 «SE DURANTE L'ALLERTA SI SCEGLIE UN'ALTRA VELOCITA', LA VMC VIENE RIPORTATA SUBITO A
  VELOCITA' 0 E A FINE ALLERTA VA ALLA VELOCITA' SCELTA; SE SI SCEGLIE VELOCITA' 0 NON CAMBIA NULLA (VMC GIA' FERMA) E A
  FINE ALLERTA TORNA LA VELOCITA' DI PRIMA»; Δ Temp. D6 «LA NUOVA VELOCITA' VIENE MEMORIZZATA - TIMING 4 SECONDI E
  IMPOSTATA A FINE ALLERTA (SE L'ALLERTA FINISCE PRIMA CHE SIA MEMORIZZATA, RESTA LA VELOCITA' SCELTA); INTANTO LA VMC
  TORNA A VELOCITA' 1 (SCEGLIERE VELOCITA' 1 NON CAMBIA LA MEMORIA)»; Lim. Δ PdR F6 «LA VMC VIENE RIPORTATA A VELOCITA'
  0 E LA NUOVA VELOCITA' VIENE MEMORIZZATA E RIPRISTINATA A FINE ALLERTA», «SE ... SI SCEGLIE VELOCITA' 0 NON CAMBIA
  NULLA»; Inquinanti E6 «LA NUOVA VELOCITA' VIENE MEMORIZZATA - TIMING 8 SECONDI E MANTENUTA ANCHE A FINE ALLERTA», A27
  «GLI INQUINANTI ANCORA PRESENTI, CHE RIAVVIANO A VELOCITA' 1 (TIMING 8 SECONDI) LA VMC FERMATA A VELOCITA' 0»,
  decisione 1 (a fine Inquinanti torna la Velocita' 0 scelta);
- attesa della fine di A2: decisione 11 e A27 N.B. «SALVO LA VELOCITA' DELL'ALLERTA SCELTA NELL'ATTESA DELLA FINE DI Δ
  TEMP., Lim. Δ PdR E UMIDITA'» (la velocita' dell'allerta non cambia nulla, un'altra resta), A28 N.B. «UNA VELOCITA'
  SCELTA DURANTE L'ATTESA DELLA RIPRESA (8 SECONDI) RESTA E LA RIPRESA NON AVVIENE»;
- dal comando di fine di A2: decisione 7, A27 N.B. «UN TASTO ... PREMUTO NELLO STESSO ISTANTE IN CUI PARTE IL
  RIPRISTINO DI FINE ALLERTA INVECE VALE, PER TUTTE LE ALLERTE E ANCHE CON LA VELOCITA' DELL'ALLERTA»: la scelta e'
  una scelta durante A1.
A1 tratta la velocita' riportata r come una scelta fatta durante A1 (l'allerta A1 e' in corso, sospesa da A2: «SE
DURANTE L'ALLERTA SI CAMBIA VELOCITA'» di A21 ed E6; C6/D6 «CON INQUINANTI IN CORSO, SE DURANTE L'ALLERTA SI SCEGLIE
UNA VELOCITA', A FINE ALLERTA LA LOGICA INQUINANTI RIPARTE DALLA VELOCITA' SCELTA»); se A2 non ha cambiato la sua
memoria (scelta che «NON CAMBIA NULLA», scelta persa) A1 continua come senza scelta:
- Umidita' partita da 0 (A21): r = velocita' di avvio «LA STESSA VELOCITA' DI AVVIO NON CAMBIA NULLA» (fine: 0);
  r = 0 «LA VMC RIPARTE ALLA [Set Velocità Umidità di Avvio] - TIMING 4 SECONDI ... E A FINE UMIDITA' TORNA A
  VELOCITA' 0» (domanda QQ1 quando lo 0 viene da A2); un'altra velocita' memorizzata dopo 4 s e mantenuta;
- Umidita' gia' in moto: ogni velocita' memorizzata e mantenuta, anche 0 (G7 «SE LA VMC ERA GIA' IN MOTO: VELOCITA' 0
  MEMORIZZATA», A21);
- Inquinanti: r = 0 riavvio a Velocita' 1 dopo 8 s e a fine Inquinanti Velocita' 0 (A27, E7 [NOTA 1], decisione 1);
  un'altra velocita' memorizzata e mantenuta (E6); partiti da 0, Velocita' 1 con la VMC gia' a 1: non cambia nulla
  (QC6); Velocita' 1 riportata dal Congelamento: domanda QQ2.
Giro 23 (finestra prima2 allargata fino al comando d'avvio di A1, dominio_q.py): la scelta puo' cadere con A1 appena
partita e si legge come nella Classe A con l'allerta da sola (modello.py): un tasto della finestra Telecomando nello
stesso istante del comando d'avvio di A1 con la velocita' di A1 vale come velocita' in uso (RQ_avvio1, punto 9; le altre
velocita' anche come velocita' in uso con l'etichetta Q11, salvo la Velocita' 0: punto 8); la Velocita' 1 scelta con il
comando d'avvio degli Inquinanti partiti da 0 ancora in viaggio non cambia nulla (RQ_inq_a1_viaggio, R_P6_vel1).

Giro 24 (finestra continua della scelta, dominio_q.py): nessuna regola nuova per gli istanti fra i punti di A2; una
domanda nuova, QQ5 (Inquinanti partiti da 0, Velocita' 1 della finestra Telecomando nello stesso istante del comando
del Congelamento, con la VMC ancora a 1: QQ2 o «non cambia nulla»).

Giro 26 (dominio_q.py: con i tempi di prima2 la scelta fino a 1 s dopo il comando di fine di A2; scelta nell'ultimo
secondo dell'attesa dell'avvio di A1): gli istanti nuovi dopo il comando d'avvio di A2 si leggono con le fasi di
sempre (nessuna regola nuova); la scelta prima del comando d'avvio di A1 e' la velocita' in uso all'avvio di A1, come
nella Classe A con l'allerta da sola (modello._con_uso: A27 N.B. «UNA VELOCITA' SCELTA NEGLI ULTIMI SECONDI DI
UN'ATTESA VALE ANCHE SE NON E' ANCORA STATA LETTA», «ALLO SCADERE DELL'ATTESA LA VELOCITA' VIENE RILETTA», proposta
del punto 5 per la Velocita' 0): regola RQ_attesa1 (_attesa1); A2 poi non trova nessuna scelta (ripristina la velocita'
in uso) e A1 finisce come un'allerta partita da quella velocita' (C7-G13, A21, E6, A28).

Giro 26 (g26-d): domanda nuova QQ6 (scelta dall'App o dal telecomando della VMC nello stesso istante dello scadere
dell'attesa dell'avvio di A2, letta per la prima volta da Home Assistant in quello stesso istante: Home Assistant vede le
stesse letture di una scelta fatta prima dello scadere e letta dalla rilettura allo scadere, quindi valgono la fase
«durante» (decisioni 2 e 7, conferma C1) e la fase «attesa dell'avvio» (velocita' in uso, RQ_uso): proposta C, valgono
tutte e due).

Domande nuove (DOMANDE, scelte in modello_scelte.SCELTE): QQ1, QQ2, QQ3, QQ4, QQ5, QQ6. L'etichetta QQn segna la lettura
B, 'QQn=A' la lettura A nella situazione della domanda (come i modelli C-G); per QQ6 l'etichetta 'QQ6=B/C' segna la
lettura B (attesa dell'avvio) e 'QQ6=A/C' la lettura A (durante), tutte e due ammesse con la scelta C.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import modello as M  # noqa: E402
import modello_c as MC  # noqa: E402
import modello_scelte as S  # noqa: E402

T_MEM = {'CONG': 0.0, 'DELTA': 4.0, 'CO2': 8.0, 'PDR': 16.0, 'UMID': 4.0}
T_RIAV = {'CO2': 8.0, 'UMID': 4.0}      # A27 (Inquinanti: riavvio a Velocita' 1 dopo 8 s), A21 (Umidita' da 0: 4 s)
GIRO = 5.0                              # A27 N.B. «PUO' PARTIRE FINO A CIRCA 5 SECONDI DOPO IL SUO TIMING»
MARG = 1.3
EPS = 1e-6
PROPRIA2 = {'CONG': 0, 'DELTA': 1, 'PDR': 0}    # velocita' che Congelamento, Δ Temp. e Lim. Δ PdR impongono (C7, D7, F7)

REGOLE_Q = {
    'RQ_pri': ('tabella delle priorita\', A3, A4, A21, C6 «UMIDITA\': QUALSIASI», D6, F6', 'A2 (sopra) governa la VMC '
               'e tratta la scelta con la sua cella; A1 (sotto) resta in corso, sospesa'),
    'RQ_uso': ('A27 N.B. «UNA VELOCITA\' SCELTA NEGLI ULTIMI SECONDI DI UN\'ATTESA VALE ANCHE SE NON E\' ANCORA STATA '
               'LETTA», C6/D6 «RIPRISTINO DELLA VELOCITA\' IN USO»', 'scelta prima o nell\'attesa dell\'avvio di A2: e\' '
               'la velocita\' in uso che A2 riporta alla sua fine'),
    'RQ_cong': ('C6', 'Congelamento: un\'altra velocita\' va in memoria (a fine allerta va alla velocita\' scelta), la '
                'VMC resta a 0; la Velocita\' 0 non cambia nulla'),
    'RQ_delta': ('D6', 'Δ Temp.: la velocita\' cambiata e\' memorizzata dopo 4 s (o resta se l\'allerta finisce prima) e '
                 'impostata a fine allerta; la VMC torna a 1; scegliere Velocita\' 1 non cambia la memoria'),
    'RQ_pdr': ('F6', 'Lim. Δ PdR: la VMC torna a 0, la velocita\' cambiata e\' memorizzata e ripristinata a fine '
               'allerta; la Velocita\' 0 non cambia nulla'),
    'RQ_inq': ('E6, A27, decisione 1', 'Inquinanti sopra: la velocita\' cambiata e\' memorizzata (8 s) e mantenuta anche '
               'a fine allerta; la Velocita\' 0 ferma la VMC, riavvio a 1 dopo 8 s e a fine allerta Velocita\' 0'),
    'RQ_attesa_fine': ('decisione 11, A27 N.B., A28 N.B.', 'nell\'attesa della fine di A2 la velocita\' dell\'allerta '
                       '(Δ 1, PdR 0) non cambia nulla; un\'altra velocita\' resta (Inquinanti: la ripresa non avviene)'),
    'RQ_dopo': ('decisione 7, A27 N.B.', 'dal comando di fine di A2 la scelta vale per A1 (tasto nello stesso istante '
                'del ripristino: vale il tasto, anche con la velocita\' dell\'allerta)'),
    'RQ_a1': ('A21, G7, E6, C6/D6 «LA LOGICA INQUINANTI RIPARTE DALLA VELOCITA\' SCELTA»', 'A1 tratta la velocita\' '
              'riportata da A2 come una scelta fatta durante A1; se A2 non ha cambiato la memoria A1 continua come '
              'senza scelta'),
    'RQ_umid0': ('A21 «LA STESSA VELOCITA\' DI AVVIO NON CAMBIA NULLA», «SI SCEGLIE VELOCITA\' 0, LA VMC RIPARTE ALLA '
                 '[Set Velocità Umidità di Avvio] - TIMING 4 SECONDI ... E A FINE UMIDITA\' TORNA A VELOCITA\' 0»',
                 'Umidita\' partita da 0: velocita\' di avvio -> fine 0; Velocita\' 0 -> riavvio, fine 0; un\'altra '
                 'velocita\' memorizzata e mantenuta'),
    'RQ_umid0_prima': ('A21 «SE L\'UMIDITA\' HA AVVIATO LA VMC DA VELOCITA\' 0 E SI SCEGLIE VELOCITA\' 0, LA VMC RIPARTE '
                       'ALLA [Set Velocità Umidità di Avvio] - TIMING 4 SECONDI ... E A FINE UMIDITA\' TORNA A VELOCITA\' '
                       '0», C6/D6 «A FINE ALLERTA: RIPRISTINO DELLA VELOCITA\' IN USO», F6, E6 (giro 22, punto prima2)',
                       'Umidita\' partita da 0, Velocita\' 0 scelta durante l\'Umidita\' e riavvio alla velocita\' di avvio '
                       'gia\' mandato prima del comando d\'avvio di A2: A2 trova e ripristina la velocita\' di avvio (non la '
                       'Velocita\' 0, QQ1 non si pone); a fine Umidita\' Velocita\' 0'),
    'RQ_avvio1': ('A27 N.B. «UNA VELOCITA\' SCELTA NEGLI ULTIMI SECONDI DI UN\'ATTESA VALE ANCHE SE NON E\' ANCORA STATA '
                  'LETTA», decisioni.md Q11 punto 9 (Classe A: R_P9_avvio) (giro 23, finestra prima2 allargata)',
                  'tasto della finestra Telecomando con la velocita\' di A1 (Inquinanti da 0: 1, Umidita\' da 0: la '
                  'velocita\' di avvio) premuto nello stesso istante in cui parte il comando d\'avvio di A1: vale come '
                  'velocita\' in uso, A1 parte da quella velocita\' (VMC in moto) e alla sua fine la VMC resta alla '
                  'velocita\' del tasto (la lettura «dopo l\'avvio» non e\' piu\' ammessa); le altre velocita\' (salvo la '
                  'Velocita\' 0, punto 8): anche velocita\' in uso, domanda Q11 non decisa'),
    'RQ_umid_moto': ('A21, G7 «SE LA VMC ERA GIA\' IN MOTO: VELOCITA\' 0 MEMORIZZATA»', 'Umidita\' gia\' in moto: ogni '
                     'velocita\' memorizzata e mantenuta, anche 0'),
    'RQ_inq_a1': ('E6, E7 [NOTA 1], A27, decisione 1, QC6', 'Inquinanti sotto: Velocita\' 0 -> riavvio a 1 dopo 8 s, '
                  'fine 0; un\'altra velocita\' memorizzata e mantenuta; partiti da 0, Velocita\' 1 con la VMC gia\' a 1 '
                  'non cambia nulla'),
    'RQ_inq_a1_viaggio': ('E6 «SE DURANTE L\'ALLERTA SI CAMBIA VELOCITA\'», decisioni.md Q4 punto 6 (b), A27 N.B. «UNA '
                          'VELOCITA\' SCELTA MENTRE UN COMANDO DELL\'AUTOMAZIONE E\' ANCORA IN VIAGGIO VERSO LA VMC NON '
                          'VIENE CANCELLATA: QUANDO IL COMANDO E\' ARRIVATO LA SCELTA VIENE RIMANDATA» (giro 23)',
                          'Inquinanti partiti da 0, Velocita\' 1 scelta prima di A2 con il loro comando d\'avvio '
                          '(Velocita\' 1) ancora in viaggio: e\' la velocita\' dell\'allerta, non cambia nulla (come la '
                          'Classe A, R_P6_vel1): a fine Inquinanti Velocita\' 0'),
    'RQ_qq5': ('A27 N.B. (Q5, punto 7) «UN TASTO DELLA FINESTRA TELECOMANDO PREMUTO PRIMA DEL CONGELAMENTO E\' LA '
               'VELOCITA\' IN USO ANCHE SE LA VMC LO ESEGUE DOPO L\'INIZIO DELL\'ALLERTA», conferma C1, decisioni.md Q4 '
               'punto 6, domanda QQ5 (giro 24)', 'lettura A di QQ5: la Velocita\' 1 della finestra Telecomando nello '
               'stesso istante del comando del Congelamento, con la VMC ancora a 1 (Inquinanti partiti da 0), e\' la '
               'velocita\' in uso: a fine Congelamento torna la Velocita\' 1 e a fine Inquinanti Velocita\' 0'),
    'RQ_qq6': ('A27 N.B. «UNA VELOCITA\' SCELTA NEGLI ULTIMI SECONDI DI UN\'ATTESA VALE ANCHE SE NON E\' ANCORA STATA '
               'LETTA», C6/D6 «RIPRISTINO DELLA VELOCITA\' IN USO», decisioni 2 e 7, conferma C1, domanda QQ6 (giro 26)',
               'scelta dall\'App o dal telecomando della VMC nello stesso istante dello scadere dell\'attesa dell\'avvio di A2 '
               '(TIMING > 0) e letta per la prima volta in quello stesso istante: Home Assistant la vede come una scelta '
               'fatta prima dello scadere e letta dalla rilettura allo scadere; vale come velocita\' in uso (attesa '
               'dell\'avvio) e come scelta durante A2'),
    'RQ_attesa1': ('A27 N.B. «UNA VELOCITA\' SCELTA NEGLI ULTIMI SECONDI DI UN\'ATTESA VALE ANCHE SE NON E\' ANCORA STATA '
                   'LETTA», «ALLO SCADERE DELL\'ATTESA LA VELOCITA\' VIENE RILETTA», E7-E13 [NOTA 1], G7-G13, A21, '
                   'proposta del punto 5 (Classe A: R_A27_attesa, R_P5_attesa) (giro 26)', 'scelta nell\'attesa '
                   'dell\'avvio di A1 (prima del suo comando d\'avvio): e\' la velocita\' in uso all\'avvio di A1 (anche '
                   'la Velocita\' 0, senza rimando ne\' riavvio): A1 parte da quella velocita\' (da 0 la avvia, in moto la '
                   'tiene), A2 la tiene o impone la sua e alla sua fine ripristina la velocita\' in uso, A1 finisce come '
                   'un\'allerta partita da quella velocita\'; una scelta dall\'App persa (A27 N.B.) non cambia nulla'),
    'RQ_attesa1_decimo': ('conferma C1, decisioni 2 e 7 (Classe A: R_C1_decimo) (giro 26)', 'tasto della finestra '
                          'Telecomando 0,1 s prima del comando d\'avvio di A1 (stesso decimo), con una velocita\' diversa '
                          'da quella di A1: vale anche come premuto nello stesso istante, cioe\' come scelta subito dopo '
                          'l\'avvio di A1 (le letture dei casi con la scelta al comando d\'avvio di A1)'),
    'RQ_qq4': ('A21 N.B., domanda QQ4', 'lettura B di QQ4: il tasto con la velocita\' dell\'allerta sopra vale come '
               'scelta dell\'Umidita\' sotto'),
    'RQ_persa': ('A27 N.B., decisioni 3 e 6, conferma C3', 'una scelta dall\'App va persa solo se dura meno di 1 s, se e\' '
                 'la velocita\' che la VMC ha ancora o quella di un comando in viaggio: A2 e A1 continuano come senza '
                 'scelta'),
}

DOMANDE = {
    'QQ1': ('A21 «SE L\'UMIDITA\' HA AVVIATO LA VMC DA VELOCITA\' 0 E SI SCEGLIE VELOCITA\' 0, LA VMC RIPARTE ALLA [Set '
            'Velocità Umidità di Avvio] - TIMING 4 SECONDI ... E A FINE UMIDITA\' TORNA A VELOCITA\' 0», C6/D6 «A FINE '
            'ALLERTA VA ALLA VELOCITA\' SCELTA» / «IMPOSTATA A FINE ALLERTA»',
            'Umidita\' partita da 0, Velocita\' 0 scelta durante (o subito prima di) un\'allerta sopra (Δ Temp., '
            'Inquinanti, attesa dell\'avvio di Lim. Δ PdR o Congelamento) e riportata alla sua fine: A) vale come la '
            'Velocita\' 0 scelta durante l\'Umidita\': la VMC riparte alla velocita\' di avvio dopo 4 s dal ripristino '
            'e a fine Umidita\' torna a 0 (proposta: A21 alla lettera, l\'Umidita\' e\' in corso); B) la VMC resta '
            'ferma fino a fine Umidita\' (la Velocita\' 0 e\' quella riportata dall\'altra allerta). La velocita\' '
            'finale e\' 0 con tutte e due'),
    'QQ2': ('C6 «A FINE ALLERTA VA ALLA VELOCITA\' SCELTA», C6/D6 «CON INQUINANTI IN CORSO, SE DURANTE L\'ALLERTA SI '
            'SCEGLIE UNA VELOCITA\', A FINE ALLERTA LA LOGICA INQUINANTI RIPARTE DALLA VELOCITA\' SCELTA», E7 [NOTA 1], '
            'A28, domanda QC6',
            'Inquinanti partiti da 0 (VMC a 1), Congelamento sopra, Velocita\' 1 scelta durante il Congelamento (VMC '
            'a 0): A) e\' una velocita\' scelta: a fine Congelamento la VMC va a 1 e la logica Inquinanti riparte da '
            'li\', a fine Inquinanti resta 1 (proposta: C6 alla lettera; la VMC non era a 1 quando e\' stata scelta, '
            'come QC6 A); B) e\' la velocita\' degli Inquinanti partiti da 0: a fine Inquinanti Velocita\' 0'),
    'QQ3': ('A27 «GLI INQUINANTI ANCORA PRESENTI, CHE RIAVVIANO A VELOCITA\' 1 (TIMING 8 SECONDI) LA VMC FERMATA A '
            'VELOCITA\' 0; L\'UMIDITA\' CHE HA AVVIATO LA VMC DA VELOCITA\' 0, CHE LA RIPORTA ALLA VELOCITA\' DI AVVIO», '
            'tabella delle priorita\'',
            'Umidita\' partita da 0 e Inquinanti sopra (VMC alla velocita\' di avvio), Velocita\' 0 scelta durante gli '
            'Inquinanti: A) la VMC riparte a Velocita\' 1 dopo 8 s (gli Inquinanti hanno la priorita\'; proposta); B) '
            'riparte alla velocita\' di avvio dell\'Umidita\' dopo 4 s (A21)'),
    'QQ4': ('C6/D6/F6 «SE SI SCEGLIE VELOCITA\' 0 NON CAMBIA NULLA» / «SCEGLIERE VELOCITA\' 1 NON CAMBIA LA MEMORIA», '
            'tabella delle priorita\', A21 N.B. «UN TASTO DELLA FINESTRA TELECOMANDO PREMUTO DURANTE L\'UMIDITA\' (PARTITA '
            'DA QUALSIASI VELOCITA\') VALE COME SCELTA ANCHE SE HOME ASSISTANT NON L\'HA LETTO ... A FINE UMIDITA\' LA VMC '
            'VA ALLA VELOCITA\' DEL TASTO»',
            'Umidita\' in corso sotto il Congelamento, il Δ Temp. o il Lim. Δ PdR: tasto della finestra Telecomando con '
            'la velocita\' dell\'allerta sopra (0, 1, 0) durante l\'allerta sopra o nella sua attesa della fine: A) non '
            'cambia nulla nemmeno per l\'Umidita\': a fine allerta torna la velocita\' di prima e a fine Umidita\' la '
            'sua velocita\' di fine (proposta: la cella dell\'allerta che governa la VMC, come fa il codice con '
            'l\'allerta da sola, Classe A); B) vale come scelta dell\'Umidita\' (A21 N.B.): a fine allerta torna la '
            'velocita\' di prima, a fine Umidita\' la velocita\' del tasto'),
    'QQ5': ('C6 «SE DURANTE L\'ALLERTA SI SCEGLIE UN\'ALTRA VELOCITA\' ... A FINE ALLERTA VA ALLA VELOCITA\' '
            'SCELTA», domanda QQ2, decisioni 2 e 7 (lo stesso istante conta come dopo) contro A27 N.B. / Q5 (punto 7) «UN '
            'TASTO DELLA FINESTRA TELECOMANDO PREMUTO PRIMA DEL CONGELAMENTO E\' LA VELOCITA\' IN USO», conferma C1 '
            '(stesso decimo: le due letture), decisioni.md Q4 punto 6 «SCEGLIERE VELOCITA\' 1 CON LA VMC GIA\' A '
            'VELOCITA\' 1 ... NON CAMBIA NULLA», Q11 (tasto nello stesso istante del comando d\'avvio, altre velocita\': '
            'non decisa)',
            'Inquinanti partiti da 0 (VMC a 1), Velocita\' 1 dalla finestra Telecomando nello stesso istante in cui '
            'parte il comando del Congelamento (VMC ancora a 1, il tasto arriva alla VMC prima del comando 0): A) e\' la '
            'velocita\' in uso, scelta prima del Congelamento: a fine Congelamento torna la Velocita\' 1 e a fine '
            'Inquinanti Velocita\' 0, come senza scelta (proposta: e\' la lettura del codice in tutti i casi; la '
            'VMC e\' a 1 quando si sceglie, fuori dalla premessa di QQ2 «VMC a 0»); B) e\' una scelta durante il '
            'Congelamento (lo stesso istante conta come dopo): vale QQ2 (con QQ2 A a fine Inquinanti resta la '
            'Velocita\' 1)'),
    'QQ6': ('decisioni 2 e 7 e conferma C1 (lo stesso istante conta come dopo: la scelta e\' durante l\'allerta; D6 '
            '«SCEGLIERE VELOCITA\' 1 NON CAMBIA LA MEMORIA», F6 «SE SI SCEGLIE VELOCITA\' 0 NON CAMBIA NULLA») contro A27 '
            'N.B. «UNA VELOCITA\' SCELTA NEGLI ULTIMI SECONDI DI UN\'ATTESA VALE ANCHE SE NON E\' ANCORA STATA LETTA», '
            'C6/D6 «A FINE ALLERTA: RIPRISTINO DELLA VELOCITA\' IN USO» (scelta fatta prima dello scadere e letta dalla '
            'rilettura allo scadere: velocita\' in uso), A27 N.B. «HOME ASSISTANT LEGGE LA VELOCITA\'» (limiti della '
            'lettura, punto 6 del 16-12)',
            'Scelta dall\'App o dal telecomando della VMC fatta nello stesso istante in cui scade l\'attesa dell\'avvio '
            'di un\'allerta con TIMING (Δ Temp., Lim. Δ PdR, Inquinanti) sopra un\'altra allerta in corso, e letta da Home '
            'Assistant per la prima volta in quello stesso istante (per esempio da una lettura ravvicinata dopo un comando '
            'dell\'allerta sotto, subito dopo la rilettura allo scadere): Home Assistant vede le stesse letture, lo stesso '
            'Registro e le stesse ore di una scelta fatta poco prima dello scadere e letta per la prima volta dalla '
            'rilettura allo scadere. A) e\' una scelta durante l\'allerta (decisioni 2 e 7: con la velocita\' '
            'dell\'allerta non cambia nulla); B) e\' la velocita\' in uso all\'avvio (come una scelta nell\'attesa); C) '
            'valgono tutte e due (proposta: Home Assistant non le distingue, come QC7 C, QC9 B, QF7 C, QF10 B)'),
}


# --------------------------------------------------------------------------------------------- tempi e fasi
def tempi(caso):
    """(t1a, t2a, t2_off, t2e, t1_off, t1e)."""
    A1, A2 = caso['A'], caso['A2']
    t1a = caso['t_on'] + M.T_ON[A1]
    t2a = caso['t2_on'] + M.T_ON[A2]
    t2e = caso['t2_off'] + M.T_OFF[A2]
    return t1a, t2a, caso['t2_off'], t2e, caso['t_off'], caso['t_off'] + M.T_OFF[A1]


def _fase1(caso, t):
    _, t2a, t2_off, t2e, _, _ = tempi(caso)
    if t < caso['t2_on'] - EPS:
        return 'prima'
    if t < t2a - EPS:
        return 'attesa_avvio'
    if t < t2_off - EPS:
        return 'durante'
    if t < t2e - EPS:
        return 'attesa_fine'
    return 'dopo'


def imposta2(caso):
    """Velocita' che A2 porta all'avvio (C7-F13) con la velocita' in uso di A1."""
    u1 = M.imposta(caso['A'], caso['s0'], caso['avvio'])
    return PROPRIA2[caso['A2']] if caso['A2'] in PROPRIA2 else M.imposta(caso['A2'], u1, caso['avvio'])


def fasi2(caso, t, src=None, c=None):
    """Fasi possibili della scelta rispetto ad A2 (stesso decimo di un comando o del rientro: le due, conferma C1).
    Come la Classe C (modello_c.prevedi, A27 N.B.): un tasto della finestra Telecomando con la velocita' di A2 premuto
    nello stesso istante in cui parte il suo comando d'avvio (TIMING > 0) vale anche come velocita' in uso."""
    _, t2a, t2_off, t2e, _, _ = tempi(caso)
    out = {_fase1(caso, t)}
    for K in (t2a, t2_off, t2e):
        if K - M.DEC - 0.02 <= t < K - EPS:
            out.add(_fase1(caso, K))
    if src == 'card_u' and M.T_ON[caso['A2']] > 0 and abs(t - t2a) < 1e-6 and c == imposta2(caso):
        out.add('attesa_avvio')
    return sorted(out, key=['prima', 'attesa_avvio', 'durante', 'attesa_fine', 'dopo'].index)


def _pseudo1(caso):
    """A1 da sola, con i suoi tempi (letture certe allo scadere della sua attesa d'avvio): per la scelta nell'attesa
    dell'avvio di A1 (giro 26)."""
    return dict(A=caso['A'], L=caso['L'], end=caso['end'], t_on=caso['t_on'], t_off=caso['t_off'],
                avvio=caso['avvio'], s0=caso['s0'])


def _attesa1(caso, F):
    """Scelta nell'attesa dell'avvio di A1 (t_c < t1a; giro 26, RQ_attesa1): come la Classe A (modello._con_uso), la
    scelta e' la velocita' in uso all'avvio di A1; poi A2 come senza scelta (ripristino della velocita' in uso) e A1
    finisce come un'allerta partita da quella velocita'. Scelta dall'App: letture di A27 N.B. (presa / persa) con i
    tempi di A1."""
    src, c, t_c = caso['src'], caso['c'], caso['t_c']
    p1 = _pseudo1(caso)
    if src == 'press':
        let = [x for x in MC.letture_press(p1, F, t_c, c) if x[3] == t_c and x[1] != 'RC_latenza']
    else:
        let = [(True, 'RC_ultima', None, t_c)]
    # Quattro scelte Q2 (D3): la lettura del tasto come prima (fino_al_cambio=False: V1 / V2 tarate su quella)
    th = MC._noto(p1, F, t_c, src, c, fino_al_cambio=False)
    out = []
    for presa, reg, flag, _ in let:
        u = c if presa else caso['s0']
        a = _uso_a1(caso, u, th, [], f"attesa1:{'presa' if presa else 'persa'}:u{u}")
        a['flag'] = [flag] if flag else []
        a['regole'] = ['RQ_pri', reg, 'RQ_attesa1' if presa else 'RQ_persa', 'RQ_a1']
        out.append(a)
    return out


def _pseudo2(caso):
    """La Classe C vede una allerta sola: A2, con i suoi tempi (letture certe ogni secondo dopo i suoi comandi)."""
    return dict(A=caso['A2'], L=caso['L'], end=caso['end'], t_on=caso['t2_on'], t_off=caso['t2_off'],
                avvio=caso['avvio'], s0=caso['s0'])


# --------------------------------------------------------------------------------------------- regole
def reazione2(caso, fase, c):
    """A2 tratta la scelta c nella fase data: lista di (r, scelta, v2, etichette, regola). r = velocita' riportata a fine
    A2; scelta = True se r viene dalla scelta (A2 ha cambiato la memoria); v2 = velocita' che A2 tiene a scelta ferma
    (None: non controllata)."""
    A1, A2, s0, av = caso['A'], caso['A2'], caso['s0'], caso['avvio']
    u1 = M.imposta(A1, s0, av)
    if fase in ('prima', 'attesa_avvio'):
        if A2 in PROPRIA2:
            v2 = PROPRIA2[A2]
        else:
            v2 = None if c == 0 else c
        return [(c, True, v2, [], 'RQ_uso')]
    if fase == 'durante':
        if A2 in PROPRIA2:
            reg = {'CONG': 'RQ_cong', 'DELTA': 'RQ_delta', 'PDR': 'RQ_pdr'}[A2]
            if c == PROPRIA2[A2]:
                return [(u1, False, PROPRIA2[A2], [], reg)]
            return [(c, True, PROPRIA2[A2], [], reg)]
        # Inquinanti sopra (E6, A27)
        if c == u1:
            return [(u1, False, u1, [], 'RQ_inq')]
        if c == 0:
            out = [(0, True, 1, [], 'RQ_inq')]
            if A1 == 'UMID' and s0 == 0:
                out = [(0, True, 1, [S.lettura('QQ3', 'A')], 'RQ_inq'), (0, True, av, ['QQ3'], 'RQ_inq')]
            return out
        return [(c, True, c, [], 'RQ_inq')]
    if fase == 'attesa_fine':
        propria = PROPRIA2.get(A2, u1)
        if c == propria:
            return [(u1, False, None, [], 'RQ_attesa_fine')]
        return [(c, True, None, [], 'RQ_attesa_fine')]
    return [(c, True, None, [], 'RQ_dopo')]


def fine_a1(caso, F, r, scelta, fase, t_c, da_a2):
    """A1 dopo la fine di A2 con la velocita' riportata r: lista di (v1, finale, etichette, regola). da_a2: r viene dalla
    memoria di A2 (scelta fatta durante A2), non da una scelta fatta durante A1."""
    A1, s0, av = caso['A'], caso['s0'], caso['avvio']
    u1 = M.imposta(A1, s0, av)
    if not scelta:
        return [(u1, M._fine(A1, s0, av), [], 'RQ_a1')]
    if A1 == 'UMID':
        if s0 != 0:
            return [(r, r, [], 'RQ_umid_moto')]
        if r == av:
            return [(av, 0, [], 'RQ_umid0')]
        if r == 0:
            if fase == 'dopo':
                return [(av, 0, [], 'RQ_umid0')]
            return [(av, 0, [S.lettura('QQ1', 'A')], 'RQ_umid0'), (0, 0, ['QQ1'], 'RQ_umid0')]
        return [(r, r, [], 'RQ_umid0')]
    # Inquinanti sotto
    if r == 0:
        return [(1, 0, [], 'RQ_inq_a1')]
    if s0 == 0 and r == 1:
        if da_a2:
            qq2 = [(1, 1, [S.lettura('QQ2', 'A')], 'RQ_inq_a1'), (1, 0, ['QQ2'], 'RQ_inq_a1')]
            if (caso['A2'] == 'CONG' and caso['src'] == 'card_u' and abs(t_c - tempi(caso)[1]) < 1e-6
                    and F.vel_a(t_c, prima=True) == 1):
                # QQ5 (giro 24): tasto nello stesso istante del comando del Congelamento, VMC ancora a 1: A) velocita'
                # in uso (Q5, C1, punto 6: non cambia nulla, fine 0); B) scelta durante il Congelamento (QQ2)
                return [(1, 0, [S.lettura('QQ5', 'A')], 'RQ_qq5')] + [(v1, fin, amb + ['QQ5'], reg)
                                                                      for v1, fin, amb, reg in qq2]
            # QQ2: Velocita' 1 scelta durante il Congelamento (VMC a 0), riportata alla sua fine
            return qq2
        if fase == 'dopo' and caso['A2'] == 'CONG' and (F.vel_a(t_c, prima=True) != 1 or
                                                        1 in MC._non_confermati(F, t_c, caso['L'])):
            # QQ2 anche dopo la fine del Congelamento, finche' il ripristino a Velocita' 1 e' in viaggio o non ancora
            # letto da Home Assistant (conferma C3: per Home Assistant la VMC e' ancora ferma dal Congelamento)
            return [(1, 1, [S.lettura('QQ2', 'A')], 'RQ_inq_a1'), (1, 0, ['QQ2'], 'RQ_inq_a1')]
        if F.vel_a(t_c, prima=True) == 1:
            return [(1, 0, [], 'RQ_inq_a1')]          # VMC gia' a 1: non cambia nulla (decisioni.md Q4, punto 6)
        if fase in ('prima', 'attesa_avvio') and t_c > tempi(caso)[0] + EPS:
            # giro 23 (finestra prima2 allargata fino al comando d'avvio di A1): Velocita' 1 scelta prima di A2 con il
            # comando d'avvio degli Inquinanti (Velocita' 1) ancora in viaggio: la VMC e' gia' alla velocita'
            # dell'allerta, non cambia nulla, come la Classe A con l'allerta da sola (modello.py, R_P6_vel1: E6 «SE
            # DURANTE L'ALLERTA SI CAMBIA VELOCITA'», decisioni.md Q4 punto 6 (b); A27 N.B. «UNA VELOCITA' SCELTA MENTRE
            # UN COMANDO DELL'AUTOMAZIONE E' ANCORA IN VIAGGIO VERSO LA VMC NON VIENE CANCELLATA: QUANDO IL COMANDO E'
            # ARRIVATO LA SCELTA VIENE RIMANDATA», cioe' la stessa Velocita' 1). QC6 resta per la VMC portata a un'altra
            # velocita' da A2 (ripristino in viaggio dopo la fine di A2, sotto)
            return [(1, 0, [], 'RQ_inq_a1_viaggio')]
        # QC6: Velocita' 1 con gli Inquinanti partiti da 0 e la VMC a un'altra velocita' (ripristino in viaggio)
        return [(1, 1, [S.lettura('QC6', 'A')], 'RQ_inq_a1'), (1, 0, ['QC6'], 'RQ_inq_a1')]
    return [(r, r, [], 'RQ_inq_a1')]


# --------------------------------------------------------------------------------------------- previsione
def prevedi(caso, F):
    """Letture ammesse: lista di dict(finale, v1, v2, amb, flag, regole, nome)."""
    A2, L, src, c, t_c = caso['A2'], caso['L'], caso['src'], caso['c'], caso['t_c']
    _, t2a, t2_off, t2e, t1_off, _ = tempi(caso)
    t1a = tempi(caso)[0]
    if t_c < t1a - EPS:
        out = _attesa1(caso, F)    # giro 26: scelta nell'attesa dell'avvio di A1 (RQ_attesa1)
        if (src == 'card_u' and t1a - M.DEC - EPS <= t_c
                and c != M.imposta(caso['A'], caso['s0'], caso['avvio'])):
            # conferma C1 (decisioni 2 e 7, come la Classe A: modello.R_C1_decimo): un tasto 0,1 s prima del comando
            # d'avvio di A1 puo' essere nel suo stesso decimo e valere anche come premuto subito dopo l'avvio di A1
            # (letture di una scelta durante A1, prima di A2); non per la velocita' di A1, che nello stesso istante
            # vale come velocita' in uso (punto 9), gia' la lettura di RQ_attesa1
            out += [dict(a, nome=a['nome'] + '+stesso_decimo_avvio1', regole=a['regole'] + ['RQ_attesa1_decimo'])
                    for a in _prevedi_scelta(caso, F)]
        return out
    return _prevedi_scelta(caso, F)


def _prevedi_scelta(caso, F):
    """Letture della scelta dal comando d'avvio di A1 in poi (prima / attesa dell'avvio / durante / attesa della fine /
    dopo rispetto ad A2)."""
    A2, L, src, c, t_c = caso['A2'], caso['L'], caso['src'], caso['c'], caso['t_c']
    _, t2a, t2_off, t2e, t1_off, _ = tempi(caso)
    p2 = _pseudo2(caso)
    if src == 'press':
        let = [x for x in MC.letture_press(p2, F, t_c, c) if x[3] == t_c and x[1] != 'RC_latenza']
    else:
        let = [(True, 'RC_ultima', None, t_c)]
    # Quattro scelte Q2 (D3): la lettura del tasto come prima (fino_al_cambio=False: V1 / V2 tarate su quella)
    th = MC._noto(p2, F, t_c, src, c, fino_al_cambio=False)
    out = []
    # giro 23 (finestra prima2 allargata fino al comando d'avvio di A1): tasto nello stesso istante in cui parte il
    # comando d'avvio di A1 (TIMING > 0: Inquinanti, Umidita'), come la Classe A con l'allerta da sola (modello.py,
    # punto 9 e Q11): la velocita' di A1 vale come velocita' in uso (sola lettura); un'altra velocita' (non la Velocita'
    # 0: punto 8, scelta subito dopo l'avvio) anche come velocita' in uso, con l'etichetta Q11
    A1, s0, av = caso['A'], caso['s0'], caso['avvio']
    uso1 = None
    if (src == 'card_u' and M.T_ON[A1] > 0 and abs(t_c - tempi(caso)[0]) < 1e-6 and c != s0
            and not (c == 0 and A1 in ('CO2', 'VOC', 'UMID'))):
        uso1 = 'punto9' if c == M.imposta(A1, s0, av) else 'Q11'
    # giro 26 (g26-d, QQ6): scelta dall'App o dal telecomando della VMC nello stesso istante dello scadere dell'attesa
    # dell'avvio di A2 (TIMING > 0) e letta per la prima volta da Home Assistant in quello stesso istante (stesso decimo,
    # prima che l'evento decida): le stesse letture, lo stesso Registro e le stesse ore di una scelta fatta prima dello
    # scadere e letta dalla rilettura allo scadere (rapporto g26-d par. 1): valgono la fase «durante» (lettura A,
    # decisioni 2 e 7) e la fase «attesa dell'avvio» (lettura B, velocita' in uso)
    t_let = F.lettura(t_c, c) if src == 'press' else None
    qq6 = (src == 'press' and M.T_ON[A2] > 0 and abs(t_c - t2a) < 1e-6 and t_let is not None
           and t_let < t_c + M.DEC / 2 - EPS and F.vel_a(t_c, prima=True) != c)
    for presa, reg, flag, _ in let:
        fasi = fasi2(caso, t_c, src, c)
        if qq6 and presa and 'attesa_avvio' not in fasi:
            fasi = ['attesa_avvio'] + fasi
        for ph in fasi:
            et6 = []
            if qq6 and presa:
                et6 = [S.lettura('QQ6', 'B', 'C')] if ph == 'attesa_avvio' else [S.lettura('QQ6', 'A', 'C')]
            if presa:
                reazioni = reazione2(caso, ph, c)
            else:
                u1 = M.imposta(caso['A'], caso['s0'], caso['avvio'])
                reazioni = [(u1, False, PROPRIA2.get(A2, u1), [], 'RQ_persa')]
            if (presa and src == 'card_u' and caso['A'] == 'UMID' and A2 in PROPRIA2 and c == PROPRIA2[A2]
                    and ph in ('durante', 'attesa_fine')):
                # QQ4: per la cella di A2 il tasto «NON CAMBIA NULLA» (lettura A, principale); A21 N.B. «UN TASTO DELLA
                # FINESTRA TELECOMANDO PREMUTO DURANTE L'UMIDITA' ... VALE COME SCELTA ANCHE SE HOME ASSISTANT NON L'HA
                # LETTO ... A FINE UMIDITA' LA VMC VA ALLA VELOCITA' DEL TASTO» (lettura B): a fine A2 torna la
                # velocita' di prima, a fine Umidita' la velocita' del tasto
                reazioni = [(r, sc, v2, amb + [S.lettura('QQ4', 'A')], rg) for r, sc, v2, amb, rg in reazioni]
                reazioni.append(('QQ4B', True, PROPRIA2[A2], ['QQ4'], 'RQ_qq4'))
            for r, scelta, v2, amb2, reg2 in reazioni:
                # V2: scelta ferma prima del rientro di A2; dopo una scelta durante il Δ Temp. / Lim. Δ PdR la VMC torna
                # alla velocita' dell'allerta alla memorizzazione (decisioni.md Q6, punto 4: D6 «MEMORIZZATA - TIMING 4
                # SECONDI ... INTANTO LA VMC TORNA A VELOCITA' 1», F6; modello.T_RIT 4 / 16 s, Congelamento subito)
                t_v2 = (max(th, t2a) + M.T_RIT.get(A2, 0.0) + L + GIRO + MARG
                        + (T_RIAV['CO2'] if (A2 == 'CO2' and c == 0) else 0.0))
                if ph not in ('prima', 'attesa_avvio', 'durante') or t_v2 >= t2_off - 0.05:
                    v2 = None
                da_a2 = ph in ('durante', 'attesa_fine')
                if r == 'QQ4B':
                    u1 = M.imposta(caso['A'], caso['s0'], caso['avvio'])
                    fa1 = [(x_v1, x_fin, x_amb, x_reg) for _, x_fin, x_amb, x_reg in
                           fine_a1(caso, F, c, True, 'dopo', t_c, False) for x_v1 in (u1,)]
                    r = u1
                else:
                    fa1 = fine_a1(caso, F, r, scelta, ph, t_c, da_a2)
                    if (presa and caso['A'] == 'UMID' and caso['s0'] == 0 and c == 0 and ph in ('prima', 'attesa_avvio')):
                        # giro 22 (punto prima2): riavvio dell'Umidita' (A21, 4 s dalla lettura della Velocita' 0) gia'
                        # mandato e arrivato prima del comando d'avvio di A2: A2 ripristina la velocita' di avvio in uso
                        # (C6/D6 «RIPRISTINO DELLA VELOCITA' IN USO»), QQ1 non si pone; riavvio dopo il comando di A2:
                        # come prima (Velocita' 0 riportata da A2, QQ1); in mezzo valgono le due
                        t_riav = th + T_RIAV['UMID']
                        fatto = [(caso['avvio'], 0, [], 'RQ_umid0_prima')]
                        if t_riav + L + MARG + 1.0 < t2a - EPS:
                            fa1 = fatto
                        elif t_riav <= t2a + EPS:
                            fa1 = fatto + fa1
                for v1, fin, amb1, reg1 in fa1:
                    t_v1 = max(th, t2e) + L + GIRO + MARG + max(T_RIAV.get(caso['A'], 0.0), 4.0) + 4.0
                    if t_v1 >= t1_off - 0.05:
                        v1 = None
                    out.append(dict(finale=fin, v1=v1, v2=v2, amb=sorted(set(amb2 + amb1 + et6)),
                                    flag=[flag] if flag else [],
                                    regole=list(dict.fromkeys(['RQ_pri', reg, reg2, reg1] + (['RQ_qq6'] if et6 else []))),
                                    nome=f"{ph}:{'presa' if presa else 'persa'}:r{r}"))
    if uso1 is not None:
        uso = _uso_a1(caso, c, th, [] if uso1 == 'punto9' else ['Q11'], f'avvio1:uso:{uso1}')
        out = [uso] if uso1 == 'punto9' else out + [uso]
    return out


def _uso_a1(caso, c, th, amb, nome):
    """Tasto con la velocita' c nello stesso istante del comando d'avvio di A1, letto come velocita' in uso (RQ_avvio1):
    A1 parte dalla VMC a c (in moto, C7-G13), A2 la tiene o impone la sua velocita' e alla sua fine ripristina la
    velocita' in uso, A1 finisce alla velocita' in uso (A21, E6, A28: allerta partita con la VMC in moto)."""
    A1, A2, L, av = caso['A'], caso['A2'], caso['L'], caso['avvio']
    _, t2a, t2_off, t2e, t1_off, _ = tempi(caso)
    u1 = M.imposta(A1, c, av)
    v2 = PROPRIA2[A2] if A2 in PROPRIA2 else M.imposta(A2, u1, av)
    if max(th, t2a) + M.T_RIT.get(A2, 0.0) + L + GIRO + MARG >= t2_off - 0.05:
        v2 = None
    v1 = u1
    if max(th, t2e) + L + GIRO + MARG + max(T_RIAV.get(A1, 0.0), 4.0) + 4.0 >= t1_off - 0.05:
        v1 = None
    return dict(finale=M._fine(A1, c, av), v1=v1, v2=v2, amb=sorted(amb), flag=[],
                regole=['RQ_pri', 'RQ_avvio1', 'RQ_a1'], nome=nome)


def valuta(caso, grezzo):
    import modello_b as MB
    if grezzo.get('error'):
        return dict(esito='sbagliato', motivi=['ERR: errore dello scenario: ' + str(grezzo['error'])[-300:]],
                    istanti_diversi=-1)
    F = M.Fatti(grezzo, caso['s0'])
    motivi = []
    if F.v0 != caso['s0']:
        motivi.append(f'PREP: VMC a {F.v0} all\'inizio invece di {caso["s0"]}')
    motivi += MB.sensori(caso, grezzo)
    t_v1 = caso['t_off'] - 0.05
    t_v2 = caso['t2_off'] - 0.05
    v1, v2 = F.vel_a(t_v1), F.vel_a(t_v2)
    alts = prevedi(caso, F)
    ok = []
    for a in alts:
        if a['flag'] or F.finale != a['finale']:
            continue
        if a['v1'] is not None and v1 != a['v1']:
            continue
        if a['v2'] is not None and v2 != a['v2']:
            continue
        rim, resp = S.giudica(a['amb'])
        ok.append((len(resp), len(rim), a, rim, resp))
    if ok and not motivi:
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
    for nome, v, k in (('V1', v1, 'v1'), ('V2', v2, 'v2')):
        att = sorted({x[k] for x in princ if x[k] is not None})
        if att and v not in att and all(x[k] is not None for x in princ):
            motivi.append(f"{nome}: VMC a {v} prima del rientro di {'A1' if k == 'v1' else 'A2'}, attesa "
                          f"{'/'.join(map(str, att))}")
    for x in princ:
        motivi += [f for f in x['flag'] if f not in motivi]
    if not motivi:
        motivi.append(f"COMB: nessuna lettura con finale, V1 e V2 insieme (finale {F.finale}, V1 {v1}, V2 {v2})")
    motivi.append('regole: ' + ', '.join(a['regole']) + f" ({a['nome']})")
    return dict(esito='sbagliato', motivi=motivi, istanti_diversi=0)
