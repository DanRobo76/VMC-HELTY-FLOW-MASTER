"""Scelte sui punti da decidere delle Classi B, P (giro 5, g5-mod, 16-12-2026) e C-G (giro 7, g7-mod): UN posto.

Ogni domanda del controllo completo (DOMANDE di modello_b.py, modello_p.py, modello_c.py ... modello_g.py; esempi,
celle e opzioni in domande-per-vuby-2.md, proposte-2.md, domande-per-vuby-3.md e proposte-3.md) ha qui la sua
scelta: la lettera dell'opzione, lo stato («proposta consigliata, Vuby non ha ancora risposto» oppure «deciso: punto N
del 16-12») e la frase del Foglio che la scrive. Cambiare una scelta = cambiare la lettera in SCELTE (una riga): i
modelli non hanno altre copie della scelta.

Come i modelli usano le scelte (giudica):
- 'principale' e' la lettera della lettura che il modello da' senza etichetta (la «vecchia principale»);
- 'etichette' dice quale lettera rappresenta ogni etichetta delle alternative (es. QP2 e QP3 = B, QP5 = B1);
- un'alternativa con un'etichetta della lettera scelta vale come principale (esito giusto, nessuna etichetta);
- un'alternativa con un'etichetta di una lettera NON scelta non e' piu' accettata: se il codice segue solo lei
  l'esito e' «sbagliato» con il motivo che nomina la scelta (motivo);
- un'alternativa principale segnata con la domanda (Seq.pq in modello_b.py: e' la vecchia principale nella
  situazione della domanda) non e' piu' accettata se la scelta non e' la lettera principale, salvo le domande con
  'vecchia_accettata' (la scelta allarga quello che il Foglio ammette, non lo sostituisce: QB10, punto 3 «PUO'
  PARTIRE FINO A ...»);
- le domande che non sono in SCELTE (QB1, QB2, QB3, QB4, QB6, QB8, QD3) restano «da_decidere».

Classi C-G (giro 7, agente g7-mod, 17-12-2026): le domande QC1-QC6, QD1, QD2, QD6, QD7, QE2, QE3, QE4, QE6, QE7, QE8,
QF1-QF4, QG1-QG4 hanno qui la scelta consigliata dei rapporti del giro 6 (g6-c ... g6-g). Oltre alle etichette delle
alternative (una per lettera, in 'etichette'), i modelli C-G segnano anche la lettura principale nella situazione della
domanda con un'etichetta di lettura «<domanda>=<lettere>» (lettura(), es. 'QD1=A', 'QE4=A/C'): vale solo se la scelta
e' fra quelle lettere, cosi' cambiare la lettera in SCELTE basta anche quando la scelta non e' la vecchia principale.
Un'etichetta di lettura di una domanda senza scelta non conta (la principale vale come prima). 'scelta' puo' essere
anche una lettera «di sintesi» (QD2 = C, QE4 = C) scritta fra le opzioni.

Giro 8 (agente g8-mod2, 21-12-2026): il controllo completo di TUTTE le classi sul codice 8f13875 (run 49964071168)
mostra che dove nel campione le letture sembravano alla pari il codice segue quasi sempre una lettura sola: le proposte
diventano QE4 = A (8.564 casi), QE6 = A (1.320), QF1 = A (625), QF2 = A (4.964 + 748 con QF3), QF4 = A (9.731 + 50),
QF3 = B (16.193 + 798), QG2 = B (3.466); ogni voce cambiata ha 'motivo' (perche' e lettera del giro 7). Nuove: QF5 = B
(Black-Out: le allerte restano ferme fino al ripristino, modello_f._qf5) e QD4 = A (E6 «NON CAMBIA NULLA»).

Giro 9 (agente g9-mod, 21-12-2026): nuova QC7 = C (modello_c._qc7: tasto della finestra Telecomando e scelta dall'App
senza nessuna lettura di Home Assistant fra le due, l'ordine vero non e' visibile: valgono i due ordini). La QC4 resta
A per la fase (avvio, rientro, fine) e per l'ordine visibile da una lettura in mezzo.

Giro 10 (agente g10-mod, 22-12-2026): nuove QC8 = C (modello_c.qc8: scelta dall'App con in viaggio una copia di un
comando dell'automazione, VMC gia' alla sua velocita': Home Assistant non distingue l'arrivo della copia da una scelta
nuova), QD8 = B (modello_d.finali: Free rimandata dopo un comando in viaggio, i 24 s di A29 dal rimando) e QF6 = B
(modello_f._con_ripristino: comando eseguito e non letto prima di un'interruzione non rilevata, ripetuto al ritorno dopo
la lettura della ripartenza: vale il comando, nessun rimando).

Giro 11 (agente g11-mod, 22-12-2026): nessuna scelta cambiata. QF3 = B, QF4 = A e QF5 = B insieme (modello_f): con la
memoria del Black-Out accesa la lettura B di QF3 vale solo con QF5 = A (l'attesa ripartita dal ritorno ON-Line scade
prima del ripristino, quando per QF5 B le allerte sono ferme); con QF5 = B al ripristino decide QF4. Conti per domanda
(casi in cui la domanda decide, codice come la proposta o come l'altra lettura): conta_domande.py.

Giro 12 (agente g12-mod, 22-12-2026): domande nuove dove Home Assistant non distingue due situazioni che il Foglio
tratta in due modi, o dove due frasi del Foglio danno due risposte (regola: vince la lettura piu' letterale; alla pari
quella che il codice fa gia'): QF7 = C (modello_f._avvio_in_viaggio: comando d'avvio in viaggio al taglio), QF8 = A
(modello_f._finendo_al_taglio: interruzione non rilevata nell'attesa della fine), QF9 (modello_f.prevedi: principale
nella situazione di QF4 con QF5 B, A), QF10 = B (modello_f.prevedi: scelta dall'App subito dopo l'arrivo del ripristino),
QC9 = B (modello_c._qc9: Velocita' 0 dall'App al bordo dei 4 s di A21); QC8 C -> A (il codice dei giri 10-11 fa A in
tutti i casi della domanda). QF9 = A: nessun caso cambia sui grezzi dei giri 9-11. I conti per domanda di ogni caso del
controllo completo li fa esegui.py (conti.json «domande»).

Giro 20 (agente g20-q, 22-12-2026): Classe Q (modello_q.py, due allerte e una scelta durante la seconda), domande nuove
QQ1 = A (Umidita' partita da 0, Velocita' 0 scelta durante un'allerta sopra e riportata alla sua fine: riavvio alla
velocita' di avvio dopo 4 s, A21), QQ2 = A (Inquinanti partiti da 0, Velocita' 1 scelta durante il Congelamento o col
suo ripristino non ancora letto: resta a fine Inquinanti, C6 «VA ALLA VELOCITA' SCELTA ... LA LOGICA INQUINANTI RIPARTE
DALLA VELOCITA' SCELTA»), QQ3 = A (Umidita' da 0 e Inquinanti sopra, Velocita' 0 scelta: riavvio a Velocita' 1 dopo 8 s,
A27), QQ4 = A (Umidita' sotto Congelamento / Δ Temp. / Lim. Δ PdR, tasto con la velocita' dell'allerta sopra: non
cambia nulla nemmeno per l'Umidita', C6/D6/F6 contro A21 N.B.): proposte (la lettura piu' letterale; QQ4 alla pari:
quella che il codice fa con l'allerta da sola), Vuby non ha ancora risposto. Sul campione del giro 20 (3.156 casi, codice
ad45ef2) il codice segue la proposta in tutti i casi in cui la domanda decide (QQ1 144, QQ2 23, QQ3 28, QQ4 117); sui
756 casi mirati intorno all'avvio della seconda allerta QQ4 decide 56 casi, 52 come la proposta e 4 come la B (con la VMC
lenta e il comando del Congelamento in volo, difetto DQ3 del rapporto g20-q).

Giro 24 (agente g24-m, 23-12-2026): finestra continua della Classe Q, domanda nuova QQ5 = A (Inquinanti partiti da 0,
Velocita' 1 dalla finestra Telecomando nello stesso istante del comando del Congelamento con la VMC ancora a 1: velocita'
in uso, a fine Inquinanti 0; B: scelta durante il Congelamento, QQ2): proposta (il codice fa A in tutti i casi in cui la
domanda decide), Vuby non ha ancora risposto.

Giro 26 (agente g26-d, 23-12-2026): domanda nuova QQ6 = C (Classe Q: scelta dall'App o dal telecomando della VMC nello
stesso istante dello scadere dell'attesa dell'avvio dell'allerta sopra, letta per la prima volta da Home Assistant in
quello stesso istante: Home Assistant vede le stesse letture, lo stesso Registro e le stesse ore di una scelta fatta poco
prima dello scadere e letta dalla rilettura allo scadere; valgono tutte e due le letture, «durante» e «velocita' in
uso», come QC7 C, QC9 B, QF7 C, QF10 B): proposta.
"""
from __future__ import annotations

PROPOSTA = 'proposta consigliata, Vuby non ha ancora risposto'


GIRO8 = ('giro 8: nel controllo completo dell\'intera classe (codice 8f13875, run 49964071168) il codice segue questa '
         'lettura nei casi della domanda: {n}; le letture sono alla pari: vince quella che il codice fa gia\'')


def deciso(punto):
    return f'deciso: punto {punto} del 16-12 (secondo insieme)'


# Vuby ha approvato le proposte: il 22-12-2026 alle 07:19:36Z la scheda «6 punti nuovi» (QP, QB11, QB12, QB7, QB5,
# QB9) e il 23-12-2026 alle 13:59:42Z la scheda «Approvi tutte le proposte del documento sul Foglio?» (le 39 domande
# QC1 ... QQ5 di domande-finali-v5.md), in tutte e due «Sì, tutte le proposte».
DECISO_22_12 = 'deciso: Vuby ha approvato la proposta il 22-12-2026 (scheda dei 6 punti nuovi)'
DECISO_23_12 = 'deciso: Vuby ha approvato la proposta il 23-12-2026 (documento delle 39 domande)'
DECISO_QQ6 = 'deciso: Vuby ha approvato la proposta C il 23-12-2026 alle 17:14:55Z (scheda della domanda QQ6)'
# 24-12-2026 alle 17:54:48Z la scheda «Approvi le proposte per le 4 domande nuove sul Foglio?» (QC10 A, QC11 C, QC12 A, QC13 B
# del giro «tre scelte», documento https://claude.ai/artifact/NsM4wsoQ7ofdmUdoWV5WyJ): «Sì, tutte le proposte».
DECISO_24_12 = 'deciso: Vuby ha approvato la proposta il 24-12-2026 (documento delle 4 domande delle tre scelte)'


SCELTE = {
    # ------------------------------------------------------------------ Classe B (modello_b.py)
    'QB12': dict(
        scelta='B', stato=DECISO_22_12, principale='A', etichette={'QB12': 'B'},
        opzioni={'A': 'il comando dovuto a un nuovo evento parte entro circa 4 s dopo il suo TIMING (RIT_CICLO 4,2 s)',
                 'B': 'il comando dovuto a un nuovo evento puo\' partire fino a circa 5 s dopo il suo TIMING: un giro di '
                      'conferma intero (RIT_GIRO 5,2 s)'},
        frase='A27 N.B. «UN COMANDO DOVUTO A UN NUOVO EVENTO ... ASPETTA LA FINE DEL GIRO DI CONFERMA DEL COMANDO GIA\' '
              'PARTITO: PUO\' PARTIRE FINO A CIRCA 5 SECONDI DOPO IL SUO TIMING» (A27 «RIPETUTO OGNI 4-5 SECONDI»)'),
    'QB7': dict(
        scelta='B', stato=DECISO_22_12, principale='A', etichette={'QB7': 'B'},
        opzioni={'A': 'conta il sensore: il Lim. Δ PdR con gli Inquinanti oltre soglia mantiene la velocita\' in uso '
                      '(da ferma Velocita\' 1 8 s dopo il sensore)',
                 'B': 'conta l\'allerta partita: il Lim. Δ PdR porta la VMC a 0 finche\' gli Inquinanti non partono; da '
                      'VMC ferma Velocita\' 1 8 s dopo l\'avvio del Lim. Δ PdR (A28 N.B.)'},
        frase='F6 «SE ALL\'AVVIO GLI INQUINANTI SONO OLTRE SOGLIA MA NON ANCORA PARTITI (8 SECONDI), LA VMC VA A '
              'VELOCITA\' 0 E, QUANDO PARTONO, TORNA ALLA VELOCITA\' IN USO (DA VELOCITA\' 0: VELOCITA\' 1 8 SECONDI DOPO '
              'L\'AVVIO DEL Lim. Δ PdR)»'),
    'QB5': dict(
        scelta='B', stato=DECISO_22_12, principale='A', etichette={'QB5': 'B'},
        opzioni={'A': 'un\'allerta conta per le altre logiche da quando il sensore supera la soglia',
                 'B': 'un\'allerta conta per le altre logiche dal suo avvio (allo scadere del suo TIMING)'},
        frase='A21 N.B. «UN\'ALLERTA CONTA PER LE ALTRE LOGICHE DAL SUO AVVIO (ALLO SCADERE DEL SUO TIMING), NON DA '
              'QUANDO IL SENSORE SUPERA LA SOGLIA»'),
    'QB10': dict(
        scelta='B', stato=deciso(3), principale='A', etichette={'QB10': 'B'}, vecchia_accettata=True,
        opzioni={'A': 'i 28 s dell\'Umidita\' si contano dal comando di fine dell\'altra allerta',
                 'B': 'i 28 s dell\'Umidita\' si contano dalla fine del giro di conferma del comando di fine dell\'altra '
                      'allerta'},
        frase='A27 N.B. «UN COMANDO DOVUTO A UN NUOVO EVENTO ... ASPETTA LA FINE DEL GIRO DI CONFERMA DEL COMANDO GIA\' '
              'PARTITO» (punto 3)'),
    'QB11': dict(
        scelta='A', stato=DECISO_22_12, principale='A', etichette={'QB11': 'B'},
        opzioni={'A': 'fine Umidita\' 28 s dopo il rientro dell\'umidita\'; con gli Inquinanti ancora presenti la NOTE di '
                      'A21 (Velocita\' 1, poi 0 al loro rientro)',
                 'B': 'come la decisione 14: a fine Inquinanti torna la velocita\' dell\'Umidita\' e l\'arresto dopo '
                      'altri 28 s'},
        frase='A21 NOTE «A FINE UMIDITA\' (28 SECONDI DOPO IL RIENTRO, ANCHE SE GLI INQUINANTI SONO ARRIVATI NEL '
              'FRATTEMPO) SONO ANCORA PRESENTI GLI INQUINANTI, LA VMC SCENDE A VELOCITA\' 1 - TIMING 28 SECONDI E TORNA A '
              'VELOCITA\' 0 AL RIENTRO DEGLI INQUINANTI»'),
    'QB9': dict(
        scelta='A', stato=DECISO_22_12, principale='A', etichette={'QB9': 'B'},
        opzioni={'A': 'come il punto 14: a fine Lim. Δ PdR torna la velocita\' dell\'Umidita\' e dopo 28 s l\'arresto',
                 'B': 'a fine Lim. Δ PdR subito la velocita\' di fine Umidita\''},
        frase='F6 «SE L\'UMIDITA\' E\' FINITA DURANTE L\'ALLERTA, A FINE ALLERTA PRIMA TORNA LA SUA VELOCITA\' E POI '
              'FINISCE CON LA SUA ATTESA (28 SECONDI)»'),
    # ------------------------------------------------------------------ Classe P (modello_p.py)
    'QP': dict(
        scelta='A', stato=DECISO_22_12, principale='A', etichette={'QP2': 'B', 'QP3': 'B', 'QP5': 'B1'},
        opzioni={'A': 'la Velocita\' 0 vale per gli Inquinanti: la VMC si ferma, riparte a Velocita\' 1 dopo 8 s, a fine '
                      'Inquinanti Velocita\' 0',
                 'B': 'non cambia nulla per il Lim. Δ PdR: VMC ferma fino alla fine del PdR, poi la velocita\' di prima',
                 'B1': 'come B, ma gli Inquinanti riavviano a Velocita\' 1 la VMC fermata; a fine PdR la velocita\' di '
                       'prima'},
        frase='F6 «CON GLI INQUINANTI IN CORSO LA VELOCITA\' 0 SCELTA DURANTE L\'ALLERTA O NELL\'ATTESA DELLA FINE VALE '
              'PER GLI INQUINANTI: LA VMC SI FERMA, GLI INQUINANTI LA RIAVVIANO A VELOCITA\' 1 DOPO 8 SECONDI E A FINE '
              'INQUINANTI TORNA LA VELOCITA\' 0»'),
    'QP4': dict(
        scelta='B', stato=deciso(2), principale='A', etichette={'QP4': 'B'},
        opzioni={'A': 'gli 8 s del rimando della decisione 2 contati dal comando',
                 'B': 'gli 8 s del rimando della decisione 2 contati dalla conferma del comando arrivato'},
        frase='decisione 2 e A27 N.B. (la scelta sovrascritta si rimanda alla fine del giro di conferma del comando '
              'arrivato)'),
    # ------------------------------------------------------------------ Classe C (modello_c.py; rapporto g6-c, par. 4)
    'QC1': dict(
        scelta='A', stato=DECISO_23_12, principale='A', etichette={'QC1': 'B'},
        opzioni={'A': 'Congelamento / Lim. Δ PdR: la Velocita\' 0 scelta durante l\'allerta dopo un\'altra scelta non cambia '
                      'nulla: a fine allerta torna la velocita\' scelta prima',
                 'B': '«TORNA LA VELOCITA\' DI PRIMA» = quella di prima dell\'allerta: la prima scelta si annulla'},
        frase='C6 e F6 «SE SI SCEGLIE VELOCITA\' 0 NON CAMBIA NULLA (VMC GIA\' FERMA) E A FINE ALLERTA TORNA LA VELOCITA\' '
              'DI PRIMA, CIOE\' L\'ULTIMA SCELTA FATTA PRIMA DELLO 0, ANCHE DURANTE L\'ALLERTA»'),
    'QC2': dict(
        scelta='A', stato=DECISO_23_12, principale='A', etichette={'QC2': 'B'},
        opzioni={'A': 'Δ Temp. / Umidita\' da 0: la velocita\' dell\'allerta scelta meno di 4 s dopo un\'altra scelta non '
                      'cambia nulla: la prima scelta viene memorizzata lo stesso',
                 'B': 'la memorizzazione della prima scelta si annulla: a fine allerta la velocita\' di prima'},
        frase='D6 «SCEGLIERE VELOCITA\' 1 NON CAMBIA LA MEMORIA, ANCHE SUBITO DOPO UN\'ALTRA SCELTA: QUELLA VIENE '
              'MEMORIZZATA LO STESSO» e A21 «LA STESSA VELOCITA\' DI AVVIO NON CAMBIA NULLA, ANCHE SUBITO DOPO UN\'ALTRA '
              'SCELTA: QUELLA VIENE MEMORIZZATA LO STESSO»'),
    'QC3': dict(
        scelta='A', stato=DECISO_23_12, principale='A', etichette={'QC3': 'B'},
        opzioni={'A': 'Umidita\' da 0: la velocita\' di avvio scelta dopo che un\'altra scelta e\' memorizzata non cambia '
                      'nulla: a fine Umidita\' la velocita\' memorizzata (come D6 per il Δ Temp.)',
                 'B': 'e\' una velocita\' cambiata: memorizzata, a fine Umidita\' la velocita\' di avvio'},
        frase='A21 «LA STESSA VELOCITA\' DI AVVIO NON CAMBIA NULLA, ANCHE DOPO CHE UN\'ALTRA VELOCITA\' E\' STATA '
              'MEMORIZZATA: A FINE UMIDITA\' RESTA LA VELOCITA\' MEMORIZZATA»'),
    'QC4': dict(
        scelta='A', stato=DECISO_23_12, principale='A', etichette={'QC4': 'B'},
        opzioni={'A': 'una scelta dall\'App conta dall\'istante in cui e\' fatta (ordine delle scelte, come la Classe A)',
                 'B': 'una scelta dall\'App conta dall\'istante in cui Home Assistant la legge'},
        frase='A27 N.B. «UNA VELOCITA\' SCELTA DALL\'APP AIR GUARD O DAL TELECOMANDO DELLA VMC CONTA DAL MOMENTO IN CUI '
              'E\' SCELTA, ANCHE SE HOME ASSISTANT LA LEGGE DOPO»'),
    'QC5': dict(
        scelta='A', stato=DECISO_23_12, principale='A', etichette={'QC5': 'B'},
        opzioni={'A': 'una scelta fatta dopo lo scadere di un\'attesa conta nella fase in cui e\' fatta (i TIMING sono '
                      'fissi)',
                 'B': 'conta ancora nell\'attesa finche\' l\'automazione aspetta che la VMC esegua il tasto premuto prima'},
        frase='A27 N.B. «UNA VELOCITA\' SCELTA DOPO LO SCADERE DI UN\'ATTESA CONTA PER LA FASE IN CUI E\' SCELTA, ANCHE '
              'SE L\'AUTOMAZIONE ASPETTA ANCORA CHE LA VMC ESEGUA UN TASTO PREMUTO PRIMA»'),
    'QC6': dict(
        scelta='A', stato=DECISO_23_12, principale='A', etichette={'QC6': 'B'},
        opzioni={'A': 'Inquinanti da 0: la Velocita\' 1 con la VMC a un\'altra velocita\' (o ferma) e\' una velocita\' '
                      'cambiata, memorizzata e mantenuta: a fine allerta 1',
                 'B': 'ritorno alla velocita\' dell\'allerta: non cambia nulla, a fine allerta 0'},
        frase='E6 «SCEGLIERE VELOCITA\' 1 CON LA VMC GIA\' A VELOCITA\' 1 (ALLERTA PARTITA DA VELOCITA\' 0) NON CAMBIA '
              'NULLA; CON LA VMC A UN\'ALTRA VELOCITA\' O FERMA LA VELOCITA\' 1 E\' UNA VELOCITA\' CAMBIATA, MEMORIZZATA E '
              'MANTENUTA ANCHE A FINE ALLERTA»'),
    'QC7': dict(
        scelta='C', stato=DECISO_23_12, principale='A', etichette={'QC7': 'C'},
        motivo='giro 9 (domanda nuova, rapporto g8-c1 par. 4.1 e 4.2): con un tasto della finestra Telecomando e una '
               'scelta dall\'App senza nessuna lettura in mezzo Home Assistant sa quando ha mandato il tasto ma non '
               'quando e\' stata fatta la scelta dall\'App: A chiede al codice un dato che non ha, B (l\'ordine in cui '
               'Home Assistant li vede) da\' torto all\'ultimo tasto premuto quando l\'App e\' prima; C e\' la lettura '
               'piu\' vicina al Foglio che il codice puo\' fare (come il punto 6 del 16-12: A27 N.B. ammette i limiti '
               'della lettura). Con una lettura in mezzo l\'ordine si vede e vale A (QC4)',
        opzioni={'A': 'conta sempre l\'ultimo tasto premuto davvero (ordine vero delle due scelte)',
                 'B': 'conta l\'ordine in cui Home Assistant le vede (il tasto quando lo manda, l\'App quando la legge)',
                 'C': 'senza una lettura di Home Assistant fra le due (meno di 5 secondi l\'una dall\'altra) valgono '
                      'tutti e due gli ordini; con una lettura in mezzo conta l\'ultimo tasto premuto (A)'},
        frase='A27 N.B. «SE UN TASTO DELLA FINESTRA TELECOMANDO E UNA VELOCITA\' SCELTA DALL\'APP AIR GUARD O DAL '
              'TELECOMANDO DELLA VMC ARRIVANO A MENO DI 5 SECONDI L\'UNO DALL\'ALTRA, SENZA CHE HOME ASSISTANT LEGGA LA '
              'VELOCITA\' FRA I DUE, HOME ASSISTANT NON PUO\' SAPERE QUALE E\' STATO SCELTO PER ULTIMO: PUO\' RESTARE '
              'L\'UNO O L\'ALTRA»'),
    'QC8': dict(
        scelta='A', stato=DECISO_23_12, principale='A', etichette={'QC8': 'C'},
        motivo='giro 12 (g12-mod, rapporto g11-mod par. 3): C -> A. Sui grezzi del codice dei giri 10 e 11 (300 grezzi, '
               'i 100 casi della domanda in g11-c-scratch/base_g1b, mio_g1b e g11-mod-scratch/sim_qc8) il codice fa A in '
               'tutti (giusti con A e con C, sbagliati con B): con A non cambia nessun caso del codice di oggi; A e\' il '
               'Foglio alla lettera (A27 N.B. «UNA VELOCITA\' SCELTA MENTRE UN COMANDO DELL\'AUTOMAZIONE E\' ANCORA IN '
               'VIAGGIO VERSO LA VMC NON VIENE CANCELLATA: QUANDO IL COMANDO E\' ARRIVATO LA SCELTA VIENE RIMANDATA»). '
               'Diventano sbagliati solo i 101 grezzi del codice del giro 9 (g9-c1-scratch/dopo1_g1b, tr2), che faceva B. '
               'Giro 10 (domanda nuova, rapporto g9-c1 par. 4.1): 100 casi del Δ Temp. con la VMC lenta (es. scelta '
               'dall\'App 1 alle 14,5 s tenuta, il Δ Temp. la ripete alle 19,0 s, scelta dall\'App 3 alle 19,1 s, la '
               'copia arriva alle 22,7 s): Home Assistant vede le stesse letture di un caso in cui la Velocita\' 1 e\' '
               'davvero una scelta (famiglia XAT, caso 1174): il codice non le puo\' distinguere senza il tempo di '
               'risposta vero della VMC. C e\' la lettura piu\' vicina al Foglio che il codice puo\' fare (come QC7 e il '
               'punto 6 del 16-12)',
        opzioni={'A': 'la scelta dall\'App fatta con una copia di un comando dell\'automazione in viaggio viene sempre '
                      'rimandata quando la copia arriva (A27 N.B.)',
                 'B': 'l\'arrivo della copia, letto da Home Assistant, vale come una scelta nuova della stessa velocita\': '
                      'la scelta dall\'App si perde',
                 'C': 'valgono tutte e due: con le stesse letture Home Assistant non le distingue (il tempo di risposta '
                      'della VMC e\' misurato da una lettura che puo\' essere una scelta dall\'App)'},
        frase='A27 N.B. «UNA VELOCITA\' SCELTA MENTRE UN COMANDO DELL\'AUTOMAZIONE E\' ANCORA IN VIAGGIO VERSO LA VMC NON '
              'VIENE CANCELLATA: QUANDO IL COMANDO E\' ARRIVATO LA SCELTA VIENE RIMANDATA» (gia\' nel Foglio: con A non serve '
              'la frase della lettura C «... LA VELOCITA\' SCELTA PUO\' ANDARE PERSA»)'),
    'QC9': dict(
        scelta='B', stato=DECISO_23_12, principale='A', etichette={'QC9': 'B'},
        motivo='giro 12 (domanda nuova, rapporto g11-c par. 5): 8 casi dell\'Umidita\' partita da 0 con la Velocita\' 0 '
               'dall\'App letta 4,0-4,05 s dopo la lettura della velocita\' scelta prima (es. C|UMID|s0|a6|L0.5|press|1|'
               '38.5|press|0|43.0): Home Assistant conosce solo le letture, non le scelte vere; le stesse letture vengono '
               'da una tenuta vera di 3,8 s (riavvio) o di 4,5 s (Velocita\' 0 memorizzata). B e\' la lettura piu\' '
               'vicina al Foglio che il codice puo\' fare (come QC7 e il punto 6 del 16-12: Home Assistant non distingue '
               'le due situazioni). Giro 15 (g15-mce): sui grezzi C dei giri 11-14 (29.037 grezzi unici) QC9 decide 19 '
               'casi, tutti giusti con B e sbagliati con A. Fino al giro 14 qui era scritto «come QC7 e QC8»: QC8 e\' A '
               'dal giro 12 (il codice fa A in tutti i suoi casi: sugli stessi grezzi decide 100 casi, tutti giusti con A '
               'e con C), quindi non e\' piu\' un esempio di lettura larga. Estensione del giro «quattro scelte» Q4 '
               '(27-12-2026, rapporto Q4b gruppo G3, conseguenza di QC9 B, della stessa frase di A21 e della regola del giro '
               '12 «se Home Assistant non distingue, valgono le due»; non e\' una domanda nuova): lo stesso quando la tenuta '
               'della velocita\' di prima finisce con un\'altra velocita\' (non quella di avvio, QC2 A) scelta dall\'App e '
               'letta da 4 a 5 s dopo, prima della Velocita\' 0: T|UMID|s0|a6|L0.5|press|1|44.0|press|3|48.0|card_u|0|48.1 '
               '(1 tenuta 4,0 s: memorizzata, VMC ferma) e X|UMID|s0|a6|L0.5|press|1|44.0|press|3|47.9|card_u|0|48.1 (1 '
               'tenuta 3,9 s: riavvio) hanno le stesse letture (1 a 44,0, 3 a 48,0, 0 a 48,95)',
        opzioni={'A': 'i 4 s di A21 si contano dalle scelte vere (anche dall\'App)',
                 'B': 'con la Velocita\' 0 dall\'App letta da 4 a 5 s dopo la lettura della velocita\' di prima valgono '
                      'tutte e due le risposte (memorizzata o riavvio alla velocita\' di avvio)'},
        frase='A21 «... LA SI TIENE ALMENO 4 SECONDI (CON UNA SCELTA DALL\'APP AIR GUARD O DAL TELECOMANDO DELLA VMC I 4 '
              'SECONDI SI CONTANO DA QUANDO HOME ASSISTANT LA LEGGE: AL BORDO, ENTRO UN SECONDO, PUO\' VALERE L\'UNA O '
              'L\'ALTRA COSA)»'),
    # ------------------------------------------------------------------ Classe D (modello_d.py; rapporto g6-d, par. 5)
    'QD1': dict(
        scelta='B', stato=DECISO_23_12, principale='A', etichette={'QD1': 'B'},
        opzioni={'A': 'Umidita\' con la Free sospesa: Velocita\' 1 [NOTA 3] 24 s dopo il sensore (TIMING di G19/B19)',
                 'B': 'Umidita\' con la Free sospesa: Velocita\' 1 [NOTA 3] 28 s dopo il sensore (TIMING dell\'Umidita\', '
                      'G6, A21)'},
        frase='G19 «VELOCITA\' 1 [NOTA 3] - TIMING 28 SECONDI, QUELLO DELL\'UMIDITA\'»'),
    'QD2': dict(
        scelta='C', stato=DECISO_23_12, principale='A', etichette={'QD2': 'B', 'QD2C': 'C'},
        opzioni={'A': 'avviso e ripresa della Free con un\'allerta piu\' alta in corso: 24 s (20 con gli Inquinanti) dal '
                      'cambio delle condizioni',
                 'B': 'avviso e ripresa: 24 s (20) dalla fine dell\'allerta, ripristino eseguito',
                 'C': 'come B (dalla fine dell\'allerta) per l\'avviso con Congelamento, Δ Temp. e Lim. Δ PdR e per la '
                      'ripresa dopo Congelamento, Δ Temp. e Inquinanti; come A (dal cambio delle condizioni) per la ripresa '
                      'dopo il Lim. Δ PdR (quello che fa il codice)'},
        frase='A29/A30 «CON UN\'ALLERTA CONGELAMENTO, Δ TEMP. O Lim. Δ PdR IN CORSO L\'AVVISO (24 SECONDI) SI CONTA DALLA '
              'FINE DELL\'ALLERTA; LA RIPRESA AUTOMATICA DOPO CONGELAMENTO, Δ TEMP. E INQUINANTI SI CONTA DALLA FINE '
              'DELL\'ALLERTA, QUELLA DOPO IL Lim. Δ PdR DAL RITORNO DELLE CONDIZIONI FAVOREVOLI»'),
    'QD4': dict(
        scelta='A', stato=DECISO_23_12, principale='A', etichette={'QD4': 'B'},
        motivo='giro 8: A e\' la cella scritta per questo caso (E6 «SCEGLIERE VELOCITA\' 1 CON LA VMC GIA\' A VELOCITA\' 1 '
               '(ALLERTA PARTITA DA VELOCITA\' 0) NON CAMBIA NULLA»); A29 parla di «UN\'ALTRA VELOCITA\'», qui la '
               'velocita\' e\' la stessa. I 16 casi del controllo completo (run 49964071168) sono il tasto Velocita\' 1 nello stesso istante dell\'avvio: li decide il punto 9 (velocita\' in uso, resta 1), non QD4 (g8-d2)',
        opzioni={'A': 'Velocita\' 1 scelta con la Free sospesa durante gli Inquinanti o l\'Umidita\' e la VMC gia\' a '
                      'Velocita\' 1 [NOTA 3]: non cambia nulla (E6, A21): a fine allerta torna la Free sospesa (VMC '
                      'ferma) o la ripresa',
                 'B': 'e\' una velocita\' scelta (A29 «UN\'ALTRA VELOCITA\' ... ANNULLA LA RIPRESA»): a fine allerta '
                      'resta la Velocita\' 1'},
        frase='E6 «SCEGLIERE VELOCITA\' 1 CON LA VMC GIA\' A VELOCITA\' 1 (ALLERTA PARTITA DA VELOCITA\' 0) NON CAMBIA '
              'NULLA, ANCHE CON LA FREE SOSPESA: A FINE ALLERTA TORNA LA FREE SOSPESA O LA SUA RIPRESA»'),
    'QD6': dict(
        scelta='B', stato=DECISO_23_12, principale='A', etichette={'QD6': 'B'},
        opzioni={'A': 'avviso della Free con l\'Umidita\' in corso e avvio su Velocita\' 0: Velocita\' 1 [NOTA 3] (B19)',
                 'B': 'Velocita\' 0: la VMC resta ferma (A21 «CON [Set Velocita\' Umidita\' di Avvio] SU VELOCITA\' 0 LA '
                      'VMC RESTA FERMA»)'},
        frase='B19 «CON ALLERTA UMIDITA\': VELOCITA\' 1 [NOTA 3], SALVO CON [Set Velocita\' Umidita\' di Avvio] SU '
              'VELOCITA\' 0: LA VMC RESTA FERMA (A21)»'),
    'QD7': dict(
        scelta='A', stato=DECISO_23_12, principale='A', etichette={'QD7': 'B'},
        opzioni={'A': 'Velocita\' 1 scelta con la Free sospesa nell\'attesa dell\'avvio di Inquinanti o Umidita\': resta 1 '
                      'a fine allerta (A29 «ANNULLA LA RIPRESA»)',
                 'B': 'non cambia nulla (1 e\' la velocita\' dell\'allerta [NOTA 3], E6)'},
        frase='A29 «UNA VELOCITA\' 1 SCELTA CON LA FREE SOSPESA NELL\'ATTESA DELL\'AVVIO DEGLI INQUINANTI O DELL\'UMIDITA\' '
              'E\' UN\'ALTRA VELOCITA\': ANNULLA LA RIPRESA E RESTA ANCHE A FINE ALLERTA»'),
    'QD8': dict(
        scelta='B', stato=DECISO_23_12, principale='A', etichette={'QD8': 'B'},
        motivo='giro 10 (domanda nuova, rapporto g9-d par. 5.1): 2 casi (Congelamento finito, Free scelta con la '
               'finestra Telecomando 0,1 s prima del comando Velocita\' 0 dell\'avviso, VMC lenta): la Free arriva prima '
               'dello 0, viene rimandata dopo e la VMC torna a Velocita\' 0 24 s dopo la lettura della Free rimandata; '
               'B e\' quello che fa il codice e il Foglio non lo esclude (la Free e\' nella VMC solo dal rimando)',
        opzioni={'A': 'Free scelta con condizioni sfavorevoli e rimandata dopo un comando in viaggio: i 24 s (20 con gli '
                      'Inquinanti) contano dalla scelta',
                 'B': 'i 24 s (20) contano da quando Home Assistant legge la Free rimandata nella VMC'},
        frase='A29 «SCEGLIENDO FREE COOL./HEAT. CON CONDIZIONI ANCORA SFAVOREVOLI LA VMC TORNA A VELOCITA\' 0 - TIMING 24 '
              'SECONDI DA QUANDO LA FREE E\' NELLA VMC (SE E\' RIMANDATA PERCHE\' SCELTA CON UN COMANDO IN VIAGGIO, DAL '
              'RIMANDO)»'),
    # ------------------------------------------------------------------ Classe E (modello_e.py; rapporto g6-e, par. 3)
    'QE2': dict(
        scelta='A', stato=DECISO_23_12, principale='A', etichette={'QE2': 'B'},
        opzioni={'A': 'Inquinanti partiti da 0 prima della fascia e finiti dentro: resta la velocita\' della fascia',
                 'B': 'Velocita\' 0 (A28 «RITORNO AUTOMATICO DELLA VELOCITA\' 0»)'},
        frase='A25 N.B. «GLI INQUINANTI PARTITI DA VELOCITA\' 0 PRIMA DELLA FASCIA E FINITI DENTRO LA FASCIA LASCIANO LA '
              'VMC ALLA VELOCITA\' DELLA FASCIA»'),
    'QE3': dict(
        scelta='A', stato=DECISO_23_12, principale='A', etichette={'QE3': 'C'},
        opzioni={'A': 'fascia che inizia durante il Lim. Δ PdR: la VMC resta a 0 e a fine PdR va alla velocita\' della '
                      'fascia (F6; la lettura B, fascia e di nuovo 0 entro 16 s, e\' la stessa regola di F6 «SUBITO O AL '
                      'PIU\' TARDI ... 16 SECONDI» e vale con A)',
                 'B': 'la velocita\' della fascia e poi di nuovo 0 entro 16 s (F6; vale con A)',
                 'C': 'la velocita\' della fascia (A25: la fascia comanda)'},
        frase='F6 «ANCHE UNA FASCIA DEL CALENDARIO CHE INIZIA DURANTE L\'ALLERTA E\' UN CAMBIO DI VELOCITA\': LA VMC RESTA '
              'O TORNA A VELOCITA\' 0 E A FINE ALLERTA VA ALLA VELOCITA\' DELLA FASCIA»'),
    'QE4': dict(
        scelta='A', stato=DECISO_23_12, principale='A', etichette={'QE4': 'B'},
        motivo=GIRO8.format(n='8.564 (tutti con la scelta prima dell\'uscita dalla fascia o nello stesso istante: '
                              'l\'uscita, A25 «LA VMC SI ARRESTA», e\' l\'ultimo evento)') + '; giro 7: C. Giro 14 '
               '(g14-e): il codice di prima faceva B in altri 1.804 casi (Lim. Δ PdR F/M/T con la scelta dall\'App '
               'nell\'ultimo secondo prima dell\'uscita, 1.584, e F AA con la VMC lenta, 220), giusti nel giro 7 con C '
               'e non contati nel giro 8; dal giro 14 (variabile qe4_qe6 = A, passo nei 14 rami dell\'uscita dalla '
               'fascia) il codice fa A in tutti i casi. Giro 15 (g15-mce, grezzi E dei giri 11-14): sui 3.863 grezzi del '
               'codice corretto QE4 decide 1.097 casi, tutti A; sui 2.330 del codice di prima 555 (549 B/C, 6 A). La '
               'scelta nello stesso decimo dell\'uscita vale con tutte e due le letture (modello_e._finali_scelta: 43 '
               'grezzi B del codice di prima, scelta a f_off + 3 s, sono giusti dal giro 15)',
        opzioni={'A': 'fascia che finisce durante il Lim. Δ PdR: a fine PdR resta la Velocita\' 0 (anche con una velocita\' '
                      'scelta durante il PdR)',
                 'B': 'a fine PdR il ripristino (la velocita\' della fascia o quella scelta)',
                 'C': 'A senza scelta (a fine PdR Velocita\' 0), B con una velocita\' scelta durante il PdR (a fine PdR '
                      'la velocita\' scelta, F6)'},
        frase='F6 «SE UNA FASCIA DEL CALENDARIO FINISCE DURANTE L\'ALLERTA, A FINE ALLERTA LA VMC RESTA A VELOCITA\' 0, '
              'ANCHE SE PRIMA DELL\'USCITA DALLA FASCIA SI E\' SCELTA UN\'ALTRA VELOCITA\'»'),
    'QE6': dict(
        scelta='A', stato=DECISO_23_12, principale='A', etichette={'QE6': 'B'},
        motivo=GIRO8.format(n='1.320 (tutti Δ Temp.); come QE8 = A') + '; giro 7: B. Giro 14 (g14-e): il codice '
               'di prima faceva B in altri 1.584 casi del Congelamento F/T/M (scelta dall\'App letta nello stesso istante '
               'della fine o dopo, rimandata dal Rimando della Scelta dopo l\'uscita dalla fascia), giusti nel giro 7 con '
               'B e non contati nel giro 8; dal giro 14 (variabile qe4_qe6 = A) il codice fa A in tutti i casi. Giro 15 '
               '(g15-mce, grezzi E dei giri 11-14): sui 3.863 grezzi del codice corretto QE6 decide 87 casi, tutti A; sui '
               '2.330 del codice di prima 1.584, tutti B. La lettura nello stesso istante della fine (1.440 di quei '
               '1.584) vale per QE6 e per QE8 (modello_e._qe6)',
        opzioni={'A': 'scelta dall\'App negli ultimi istanti di un Congelamento / Δ Temp. con la fascia finita durante '
                      'l\'allerta, che Home Assistant legge dopo la fine: decide il Calendario (Velocita\' 0)',
                 'B': 'la velocita\' scelta (C6/D6 «A FINE ALLERTA VA ALLA VELOCITA\' SCELTA», A27 N.B.)'},
        frase='C6 e D6 «SE DURANTE L\'ALLERTA UNA FASCIA DEL CALENDARIO FINISCE, A FINE ALLERTA DECIDE IL CALENDARIO, '
              'ANCHE CON UNA VELOCITA\' SCELTA DALL\'APP NEGLI ULTIMI SECONDI DELL\'ALLERTA E LETTA DOPO LA FINE»'),
    'QE8': dict(
        scelta='A', stato=DECISO_23_12,
        principale='A', etichette={'QE8': 'B'},
        motivo='giro 7 (g7-mod): parte di QE6 che Home Assistant conosce durante l\'allerta, il codice fa A. Giro 15 '
               '(g15-mce, grezzi E dei giri 11-14): sui 3.863 grezzi del codice del giro 14 QE8 decide 348 casi, tutti A; '
               'sui 2.330 del codice di prima 1.461 (21 A, 1.440 B: la scelta dall\'App letta nello stesso istante della '
               'fine del Congelamento, che dal giro 15 vale per QE6 e per QE8, modello_e._qe6)',
        opzioni={'A': 'scelta conosciuta durante un Congelamento / Δ Temp. con la fascia finita durante l\'allerta (finestra '
                      'Telecomando, o App letta prima della fine): decide il Calendario (Velocita\' 0)',
                 'B': 'la velocita\' scelta (C6/D6 «A FINE ALLERTA VA ALLA VELOCITA\' SCELTA»)'},
        frase='C6 e D6 «SE DURANTE L\'ALLERTA UNA FASCIA DEL CALENDARIO FINISCE, A FINE ALLERTA DECIDE IL CALENDARIO, '
              'ANCHE SE DURANTE L\'ALLERTA SI E\' SCELTA UN\'ALTRA VELOCITA\'»'),
    'QE7': dict(
        scelta='A', stato=DECISO_23_12, principale='A', etichette={'QE7': 'B'},
        opzioni={'A': 'Congelamento / Δ Temp. partito nei 5 s fra l\'entrata e il comando della fascia: il comando della '
                      'fascia aspetta la fine dell\'allerta',
                 'B': 'il comando della fascia arriva alla VMC e l\'allerta impone la sua velocita\' dopo il giro di '
                      'conferma'},
        frase='A25 N.B. «L\'ENTRATA E L\'USCITA DALLA FASCIA ASPETTANO LA FINE DI UN\'ALLERTA CONGELAMENTO O Δ TEMP., ANCHE '
              'SE L\'ALLERTA PARTE NEI 5 SECONDI FRA L\'ENTRATA E IL COMANDO DELLA FASCIA»'),
    # ------------------------------------------------------------------ Classe F (modello_f.py; rapporto g6-f, par. 5)
    'QF1': dict(
        scelta='A', stato=DECISO_23_12, principale='A', etichette={'QF1': 'B'},
        motivo=GIRO8.format(n='625') + ' (ed e\' anche la lettura letterale di A23, ultimo capoverso); giro 7: B. '
               'Giro 15 (g15-mf): il comando di fine ancora in viaggio al taglio (14 F|S|UMID|s0|L3.7|D10/D30|V1|'
               '86.0-89.6 del giro 14, il codice fa B) passa a QF8 (lettura C); sui 19.038 grezzi F dei giri 11-14 QF1 '
               'decide 333 grezzi e sui 216 rifatti sul codice 027095c decide 216: tutti A',
        opzioni={'A': 'interruzione non rilevata con un\'allerta che ha cambiato la velocita\': si rimanda l\'ultima '
                      'velocita\' letta prima dell\'interruzione',
                 'B': 'come il ripristino del Black-Out: la velocita\' dell\'allerta in corso (o di fine allerta)'},
        frase='A23 «... SI RIMANDA L\'ULTIMA VELOCITA\' LETTA PRIMA DELL\'INTERRUZIONE, ANCHE CON UN\'ALLERTA IN '
              'CORSO»'),
    'QF2': dict(
        scelta='A', stato=DECISO_23_12, principale='A', etichette={'QF2': 'B'},
        motivo=GIRO8.format(n='4.964 (+748 insieme a QF3)') + ' (e con il Congelamento la VMC si ferma subito, A31); '
                              'giro 7: B',
        opzioni={'A': 'velocita\' scelta durante un\'allerta nei 32 s di attesa del ripristino: l\'allerta reagisce con il '
                      'suo TIMING dalla scelta',
                 'B': 'la scelta resta fino allo scadere dei 32 s, poi l\'allerta la tratta come scelta in quell\'istante'},
        frase='A23 «UNA VELOCITA\' SCELTA PRIMA DEL RIPRISTINO RESTA E IL RIPRISTINO NON AVVIENE; CON UN\'ALLERTA IN CORSO '
              'LA SCELTA E\' GESTITA SUBITO DALL\'ALLERTA, CON IL SUO TIMING DALLA SCELTA»'),
    'QF3': dict(
        scelta='B', stato=DECISO_23_12, principale='A', etichette={'QF3': 'B'},
        motivo=GIRO8.format(n='16.193 (+798 con QF2 o QF4)') + ' (come A25 N.B. e A27 N.B., che fanno aspettare il '
                              'ritorno ON-Line della VMC); giro 7: A',
        opzioni={'A': 'attesa d\'avvio o di fine che scade con la VMC OFF-Line: conta dal sensore, il comando ripetuto '
                      'arriva al ritorno',
                 'B': 'l\'attesa riparte da quando la VMC e\' di nuovo ON-Line'},
        frase='A23 «SE UN\'ATTESA D\'AVVIO O DI FINE DI UN\'ALLERTA SCADE CON LA VMC OFF-LINE, L\'ATTESA RIPARTE DA '
              'QUANDO LA VMC E\' DI NUOVO ON-LINE»'),
    'QF4': dict(
        scelta='A', stato=DECISO_23_12, principale='A', etichette={'QF4': 'B'},
        motivo=GIRO8.format(n='9.731 (+50 con QF3)') + ' (A23 «LA VELOCITA\' MEMORIZZATA TORNA A FINE ALLERTA»); '
                              'giro 7: B',
        opzioni={'A': 'Black-Out arrivato durante un\'allerta che finisce prima del ripristino: al ripristino la velocita\' '
                      'di fine allerta',
                 'B': 'al ripristino la velocita\' in uso prima del Black-Out (dell\'allerta), poi la fine con la sua '
                      'attesa dal ripristino'},
        frase='A23 «... SE L\'ALLERTA E\' FINITA DURANTE IL BLACK-OUT, AL RIPRISTINO LA VMC VA ALLA VELOCITA\' DI FINE '
              'ALLERTA»'),
    'QF5': dict(
        scelta='B', stato=DECISO_23_12, principale='A', etichette={'QF5': 'B'},
        motivo='giro 8 (domanda nuova, difetti D-F1, D-F5, D-F6, D-F7 del giro 6): A23 non dice nulla delle allerte '
               'durante il Black-Out; B e\' quello che fa il codice (descrizione del package: «Fino al ripristino le '
               'allerte restano ferme»)',
        opzioni={'A': 'avvio e fine delle allerte col loro TIMING dal sensore anche con la VMC OFF-Line o con la memoria '
                      'del Black-Out accesa: il comando, ripetuto, arriva al ritorno',
                 'B': 'fino al ripristino (32 s dopo il ritorno ON-Line, o il rimando dell\'interruzione non rilevata) le '
                      'allerte restano ferme: non partono e non finiscono; dopo il ripristino partono o finiscono con la '
                      'loro attesa dal ripristino (un sensore rientrato prima non le fa partire); un\'allerta che stava '
                      'finendo quando e\' arrivato il Black-Out non finisce prima del ripristino e al ripristino la VMC va '
                      'alla velocita\' di fine allerta (A23, giro 9)'},
        frase='A23 «FINO AL RIPRISTINO LE ALLERTE RESTANO FERME: NON PARTONO E NON FINISCONO; DOPO IL RIPRISTINO PARTONO '
              'O FINISCONO CON IL LORO TIMING CONTATO DAL RIPRISTINO, SALVO UN\'ALLERTA CHE STAVA FINENDO QUANDO E\' '
              'ARRIVATO IL BLACK-OUT: AL RIPRISTINO LA VMC VA SUBITO ALLA VELOCITA\' DI FINE ALLERTA (UNA VELOCITA\' '
              'SCELTA PRIMA DEL RIPRISTINO VALE COME IL RIPRISTINO)»'),
    'QF6': dict(
        scelta='B', stato=DECISO_23_12, principale='A', etichette={'QF6': 'B'},
        motivo='giro 10 (domanda nuova, rapporti g9-f par. 4 e g9-mod par. 6): 11 casi (fine del Congelamento eseguita '
               '0,2-0,3 s prima del taglio con la VMC lenta, non ancora letta): il codice ripete il comando al ritorno '
               '(A27) e non rimanda la Velocita\' 0 del Congelamento gia\' finito. A alla lettera rimetterebbe la '
               'velocita\' di un\'allerta finita; B e\' quello che fa il codice e che A27 chiede per ogni comando non '
               'confermato',
        opzioni={'A': 'comando eseguito e non letto prima di un\'interruzione non rilevata, ripetuto dopo che Home '
                      'Assistant ha letto la Velocita\' 1: si rimanda l\'ultima velocita\' letta prima dell\'interruzione',
                 'B': 'vale il comando ripetuto (A27): nessun rimando, la VMC resta alla velocita\' del comando'},
        frase='A23 ultimo capoverso «... SI RIMANDA L\'ULTIMA VELOCITA\' LETTA PRIMA DELL\'INTERRUZIONE, SALVO UN COMANDO '
              'DELL\'AUTOMAZIONE MANDATO PRIMA DELL\'INTERRUZIONE E NON ANCORA LETTO: VIENE RIPETUTO (A27) E VALE LUI»'),
    'QF7': dict(
        scelta='C', stato=DECISO_23_12, principale='A', etichette={'QF7': 'B'},
        motivo='giro 12 (domanda nuova, rapporto g11-f par. 2b): taglio con il comando d\'avvio dell\'allerta ancora in '
               'viaggio (la VMC non l\'ha eseguito). Home Assistant vede le stesse cose del taglio subito prima dell\'avvio '
               '(QF5): negli 84 Inquinanti F|S|CO2|s0|...|18.0-21.6 il codice fa B (con A sono sbagliati e non si '
               'possono correggere senza rompere i 73 F|S|CO2|s0|L0.5|D60|V1|9.1-16.3, taglio prima dell\'avvio, QF5 B); '
               'nelle 9 Umidita\' F|S|UMID|s0|L3.7|D60|V1|40.0-41.6 fa A (sbagliate con B); i 55 Lim. Δ PdR '
               'F|S|PDR|s2-s6|L3.7|D10/D30|V1|28.5-29.6 sono giusti con ogni lettera. A e\' la lettura letterale (Black-Out arrivato dopo il comando d\'avvio) che il codice non puo\' fare; C e\' la piu\' vicina '
               'al Foglio che il codice puo\' fare (come QC7 = C; giro 15: QC8, citata qui nel giro 12, e\' A dal giro 12 '
               'perche\' li\' il codice fa A in tutti i casi). Giro 13 (g13-mod, QF7 allo specchio, rapporto '
               'g12-f par. 4 «2 QF5 A»): anche il taglio PRIMA del comando d\'avvio che Home Assistant vede (VMC '
               'OFF-Line dal ping) solo DOPO il comando: per Home Assistant l\'allerta e\' partita prima del Black-Out '
               '(A = situazione di QF4), alla lettera durante il Black-Out (B = QF5). Il codice fa A con il Congelamento e il '
               'Δ Temp. (es. F|S|CONG|s1|L3.7|D60|R|7.9, F|S|DELTA|s0|L3.7|D60|V1|12.7: 220 casi su 617 della prova '
               'mirata, tutti sbagliati con B) e B con gli Inquinanti (i 73 sopra): con C valgono tutte e due',
        opzioni={'A': 'comando d\'avvio in viaggio al taglio (o mandato dopo il taglio prima che Home Assistant veda '
                      'la VMC OFF-Line, giro 13): l\'allerta e\' partita prima del Black-Out (situazione di QF4: '
                      'al ripristino la velocita\' di fine allerta se e\' finita)',
                 'B': 'l\'avvio mai eseguito vale come avvio durante il Black-Out (QF5: al ripristino la velocita\' '
                      'dell\'allerta, poi la fine con la sua attesa dal ripristino)',
                 'C': 'valgono tutte e due: Home Assistant non distingue il taglio subito dopo il comando d\'avvio da '
                      'quello subito prima'},
        frase='A23 «SE LA CORRENTE MANCA MENTRE IL COMANDO D\'AVVIO DI UN\'ALLERTA E\' ANCORA IN VIAGGIO VERSO LA VMC (O '
              'POCO PRIMA DEL COMANDO, QUANDO HOME ASSISTANT NON VEDE ANCORA LA VMC OFF-LINE), AL '
              'RIPRISTINO LA VMC PUO\' ANDARE ALLA VELOCITA\' DI FINE ALLERTA O ALLA VELOCITA\' DELL\'ALLERTA, CHE POI '
              'FINISCE CON LA SUA ATTESA»'),
    'QF8': dict(
        scelta='C', stato=DECISO_23_12, principale='A', etichette={'QF8': 'B'},
        motivo='giro 12 (domanda nuova, rapporto g11-f par. 1): interruzione non rilevata arrivata nell\'attesa della '
               'fine dell\'allerta (sensore rientrato, comando di fine mandato e perso con la VMC senza corrente). A e\' '
               'la frase di A23 per l\'interruzione non rilevata («SI RIMANDA L\'ULTIMA VELOCITA\' LETTA PRIMA '
               'DELL\'INTERRUZIONE»); B usa la frase del Black-Out «SE IL BLACK-OUT ARRIVA MENTRE UN\'ALLERTA STA '
               'FINENDO» attraverso «VALE COME UN BLACK-OUT». Giro 15 (g15-mf, rapporto g14-fs par. 3c e 6): anche '
               'con il comando di fine ancora in viaggio al taglio (modello_f._finendo_al_taglio; prima QF1). Il codice '
               'fa B quando una ripetizione del comando di fine (A27) arriva alla VMC dopo il ritorno (Home Assistant legge '
               'la fine prima del rimando: 62 F|S|UMID|s0|L3.7|D10/D30|V1|79.1-85.9 e 14 ...|86.0-89.6, grezzi del giro '
               '14 rifatti sul codice 027095c, g15-mf-scratch/sim_b76) e A quando tutte le ripetizioni vanno perse (216 '
               'F|S|UMID|s0|L0.5/L3.7|D10/D30|V1|79.1-89.6 rifatti sul codice 027095c, g15-mf-scratch/sim_vecchi_A; '
               'gli stessi id nei grezzi dei giri 11-13). Con A sono '
               'sbagliati i primi 76, con B i secondi 216: C (B se la fine ripetuta arriva, A se va persa, '
               'modello_f._fine_confermata) e\' la sola lettura che non peggiora nessun caso. Giro 12: A',
        opzioni={'A': 'si rimanda l\'ultima velocita\' letta prima dell\'interruzione (decide QF1, come per l\'allerta in '
                      'corso)',
                 'B': 'come il Black-Out con l\'allerta che sta finendo: si rimanda la velocita\' di fine allerta',
                 'C': 'B se il comando di fine, ripetuto (A27), arriva alla VMC dopo il ritorno (Home Assistant ne legge '
                      'la velocita\' prima del rimando); A se tutte le ripetizioni vanno perse (la VMC resta alla '
                      'Velocita\' 1 della ripartenza)'},
        frase='A23 «... VALE COME UN BLACK-OUT: SI RIMANDA L\'ULTIMA VELOCITA\' LETTA PRIMA DELL\'INTERRUZIONE; SE '
              'L\'INTERRUZIONE ARRIVA MENTRE UN\'ALLERTA STA FINENDO E IL SUO COMANDO DI FINE, RIPETUTO, ARRIVA ALLA VMC '
              'DOPO IL RITORNO, VALE LA VELOCITA\' DI FINE ALLERTA»'),
    'QF9': dict(
        scelta='A', stato=DECISO_23_12, principale='B', etichette={'QF9': 'B'},
        motivo='giro 12 (domanda nuova, rapporto g11-mod par. 5): situazione di QF4 con la memoria del Black-Out accesa e '
               'QF5 = B. B e\' il modello del giro 11 (la principale, con la fine dell\'allerta prima del ripristino e i '
               'comandi ripetuti dopo il ritorno, resta accettata), A e\' QF5 B alla lettera: vince la piu\' letterale. '
               'Giro 15 (g15-mf, conti esatti; il giro 12 diceva «non decide nessun caso» sui grezzi dei giri 9-11): col '
               'modello di 027095c, sui 19.038 grezzi F unici dei giri 11-14 QF9 e\' toccata in 3.629 e decide 1 '
               '(F|S|CO2|s6|L3.7|D30|V1|39.2, il codice fa B) e sui 500 F|S|CO2|s2-s6|L0.5/L3.7|D30|V1|37.0-41.9 rifatti '
               'sul codice 027095c decide 60 (s2-s6, L3.7, 39.1-40.2, tutti B). Erano tutti una fine mandata prima che '
               'Home Assistant veda la VMC OFF-Line (fuori dalla lettura B di QF5, _qf5_tempi): ora fuori da QF9 '
               '(modello_f._fine_dopo_offline), giusti con ogni lettera. Col modello del giro 15 QF9 e\' toccata in '
               '3.615 + 210 di quei grezzi e non decide nessun caso',
        opzioni={'A': 'stretta: con QF5 = B l\'allerta finita durante il Black-Out non manda la fine prima del ripristino '
                      '(solo la velocita\' di fine allerta al ripristino, QF4 A)',
                 'B': 'larga: e\' accettata anche la fine col suo TIMING prima del ripristino (comandi ripetuti dopo il '
                      'ritorno ON-Line), poi al ripristino la velocita\' di fine allerta'},
        frase='A23 «FINO AL RIPRISTINO LE ALLERTE RESTANO FERME: NON PARTONO E NON FINISCONO» (QF5 B)'),
    'QF10': dict(
        scelta='B', stato=DECISO_23_12, principale='A', etichette={'QF10': 'B'},
        motivo='giro 12 (domanda nuova, rapporto g11-f par. 3): 60 casi F|C|NESSUNA|s2-s6|L0.5|D10/D60|V1|press|1|'
               '111.7/161.7: Velocita\' 1 dall\'App 0,15 s dopo l\'arrivo del ripristino (VMC lenta 0,5 s), prima che Home '
               'Assistant legga la velocita\' del ripristino; Home Assistant legge 1 come prima del ripristino e non '
               'distingue la scelta dal ripristino non ancora eseguito: il codice ripete il ripristino (A23) e la scelta '
               'si perde. A alla lettera (A27 N.B. «VA PERSA SOLO SE DURA MENO DI UN SECONDO») il codice non la puo\' '
               'fare; B e\' la lettura piu\' vicina al Foglio che il codice puo\' fare (come QC7 = C e QF7 = C: Home '
               'Assistant non distingue le due situazioni; giro 15: il giro 12 diceva «come QC8», ma QC8 e\' A dal giro 12). '
               'Giro 15 (g15-mf, grezzi dei giri 11-14): QF10 toccata in 86 grezzi, decide in 60 (i 60 sopra, tutti '
               'giusti con B e sbagliati con A, anche sul codice a430692 e sui rami del giro 14)',
        opzioni={'A': 'la scelta dall\'App fatta dopo l\'arrivo del ripristino resta (e\' rimandata se il ripristino la '
                      'copre)',
                 'B': 'valgono tutte e due: la scelta della velocita\' che Home Assistant leggeva prima del ripristino, fatta '
                      'prima che la velocita\' del ripristino sia letta, puo\' andare persa (il ripristino non confermato '
                      'viene ripetuto)'},
        frase='A23 «IL COMANDO DI RIPRISTINO VIENE RIPETUTO FINCHE\' LA VMC NON LO CONFERMA (UNA VELOCITA\' SCELTA DALL\'APP '
              'O DAL TELECOMANDO DELLA VMC SUBITO DOPO IL RIPRISTINO, UGUALE A QUELLA DI PRIMA, PUO\' ANDARE PERSA)»'),
    # ------------------------------------------------------------------ Classe G (modello_g.py; rapporto g6-g)
    'QG1': dict(
        scelta='B', stato=DECISO_23_12, principale='A', etichette={'QG1': 'B'},
        opzioni={'A': 'interruttore spento nello stesso istante del comando d\'avvio o di fine: vale come spento subito '
                      'dopo il comando',
                 'B': 'vale come spento subito prima del comando (all\'avvio l\'allerta non parte, alla fine la VMC va a '
                      'Velocita\' 0)'},
        frase='A27 «UN INTERRUTTORE SPENTO NELLO STESSO ISTANTE DEL COMANDO D\'AVVIO O DI FINE DELLA SUA FUNZIONE CONTA '
              'COME SPENTO PRIMA DEL COMANDO: ALL\'AVVIO L\'ALLERTA NON PARTE, ALLA FINE LA VMC VA A VELOCITA\' 0»'),
    'QG2': dict(
        scelta='B', stato=DECISO_23_12, principale='A', etichette={'QG2': 'B'},
        motivo=GIRO8.format(n='3.466 (i non giusti del giro 7 con la domanda)') + ' (A27 parla dell\'interruttore '
                              'spento: riacceso prima che l\'arresto parta, l\'arresto non serve piu\'); giro 7: A. Giro 14 '
                              '(g14-g, g14-fs): la situazione c\'e\' solo con l\'arresto ancora in attesa al riaccendere '
                              '(modello_g._qg2_situazione); i 4.900 «QG2 A» del run a7df234 erano arresti gia\' partiti',
        opzioni={'A': 'spento e riacceso entro il giro di conferma: l\'arresto vale comunque, poi l\'allerta riparte dal '
                      'riaccendere',
                 'B': 'l\'arresto che aspettava il giro di conferma non parte piu\': l\'allerta continua'},
        frase='A27 «SE L\'INTERRUTTORE VIENE RIACCESO MENTRE IL COMANDO DI ARRESTO ASPETTA ANCORA LA FINE DEL GIRO DI '
              'CONFERMA DEL COMANDO GIA\' PARTITO, L\'ARRESTO NON PARTE PIU\' E L\'ALLERTA CONTINUA; SE L\'ARRESTO E\' '
              'GIA\' PARTITO LA VMC SI FERMA E, CON IL SENSORE ANCORA OLTRE SOGLIA, L\'ALLERTA RIPARTE DAL RIACCENDERE CON '
              'IL SUO TIMING»'),
    'QG3': dict(
        scelta='A', stato=DECISO_23_12, principale='A', etichette={'QG3': 'B'},
        opzioni={'A': '«SALVO INQUINANTI» con gli Inquinanti oltre soglia non ancora partiti: contano gli Inquinanti '
                      'partiti (arresto, poi l\'avvio degli Inquinanti dalla VMC ferma)',
                 'B': 'conta il sensore: Velocita\' 1 subito'},
        frase='A27 «SALVO INQUINANTI (GIA\' PARTITI: CON GLI INQUINANTI OLTRE SOGLIA MA NON ANCORA PARTITI LA VMC SI '
              'ARRESTA E GLI INQUINANTI LA AVVIANO DALLA VMC FERMA)»'),
    'QG4': dict(
        scelta='A', stato=DECISO_23_12, principale='A', etichette={'QG4': 'B'},
        opzioni={'A': 'interruttore spento con il tasto della finestra Telecomando ancora in viaggio: vale l\'arresto, '
                      'la scelta non viene rimandata',
                 'B': 'la scelta in viaggio sovrascritta dall\'arresto viene rimandata (A27 N.B.)'},
        frase='A27 «LO SPEGNIMENTO VALE ANCHE PER UNA VELOCITA\' SCELTA POCO PRIMA E ANCORA IN VIAGGIO VERSO LA VMC: NON '
              'VIENE RIMANDATA»'),
    # ------------------------------------------------------------------ Classe Q (modello_q.py; giro 20, g20-q)
    'QQ1': dict(
        scelta='A', stato=DECISO_23_12, principale='A', etichette={'QQ1': 'B'},
        opzioni={'A': 'Umidita\' partita da 0, Velocita\' 0 scelta durante (o subito prima di) un\'allerta sopra e '
                      'riportata alla sua fine: vale come la Velocita\' 0 scelta durante l\'Umidita\': la VMC riparte '
                      'alla velocita\' di avvio dopo 4 s e a fine Umidita\' torna a 0',
                 'B': 'la VMC resta ferma fino a fine Umidita\' (la Velocita\' 0 e\' quella riportata dall\'altra '
                      'allerta)'},
        frase='A21 «SE L\'UMIDITA\' HA AVVIATO LA VMC DA VELOCITA\' 0 E SI SCEGLIE VELOCITA\' 0 (ANCHE DURANTE UN\'ALTRA '
              'ALLERTA CHE LA RIPORTA ALLA SUA FINE), LA VMC RIPARTE ALLA [Set Velocità Umidità di Avvio] - TIMING 4 '
              'SECONDI»'),
    'QQ2': dict(
        scelta='A', stato=DECISO_23_12, principale='A', etichette={'QQ2': 'B'},
        opzioni={'A': 'Inquinanti partiti da 0, Velocita\' 1 scelta durante il Congelamento: a fine Congelamento la VMC '
                      'va a 1 e la logica Inquinanti riparte da li\': a fine Inquinanti resta la Velocita\' 1',
                 'B': 'e\' la velocita\' degli Inquinanti partiti da 0: a fine Inquinanti Velocita\' 0'},
        frase='C6 «CON INQUINANTI IN CORSO, SE DURANTE L\'ALLERTA SI SCEGLIE UNA VELOCITA\' (ANCHE LA VELOCITA\' 1), A '
              'FINE ALLERTA LA LOGICA INQUINANTI RIPARTE DALLA VELOCITA\' SCELTA, CHE RESTA ANCHE A FINE INQUINANTI»'),
    'QQ3': dict(
        scelta='A', stato=DECISO_23_12, principale='A', etichette={'QQ3': 'B'},
        opzioni={'A': 'Umidita\' partita da 0 e Inquinanti sopra, Velocita\' 0 scelta durante gli Inquinanti: la VMC '
                      'riparte a Velocita\' 1 dopo 8 s (gli Inquinanti hanno la priorita\')',
                 'B': 'la VMC riparte alla velocita\' di avvio dell\'Umidita\' dopo 4 s (A21)'},
        frase='A27 «GLI INQUINANTI ANCORA PRESENTI, CHE RIAVVIANO A VELOCITA\' 1 (TIMING 8 SECONDI) LA VMC FERMATA A '
              'VELOCITA\' 0, ANCHE CON UN\'ALLERTA UMIDITA\' IN CORSO»'),
    'QQ4': dict(
        scelta='A', stato=DECISO_23_12, principale='A', etichette={'QQ4': 'B'},
        opzioni={'A': 'Umidita\' sotto il Congelamento / Δ Temp. / Lim. Δ PdR: il tasto della finestra Telecomando con la '
                      'velocita\' dell\'allerta sopra (0, 1, 0) non cambia nulla nemmeno per l\'Umidita\'',
                 'B': 'il tasto vale come scelta dell\'Umidita\' (A21 N.B.): a fine Umidita\' la velocita\' del tasto'},
        frase='C6 «SE SI SCEGLIE VELOCITA\' 0 NON CAMBIA NULLA (VMC GIA\' FERMA), NEMMENO PER UN\'ALLERTA UMIDITA\' IN '
              'CORSO (ANCHE CON IL COMANDO DEL CONGELAMENTO ANCORA IN VIAGGIO)», e lo stesso in D6 per la Velocita\' 1 e in '
              'F6 per la Velocita\' 0'),
    # giro 24 (g24-m): finestra continua della Classe Q
    'QQ5': dict(
        scelta='A', stato=DECISO_23_12, principale='A', etichette={'QQ5': 'B'},
        opzioni={'A': 'Inquinanti partiti da 0, Velocita\' 1 dalla finestra Telecomando nello stesso istante del comando '
                      'del Congelamento, con la VMC ancora a 1: e\' la velocita\' in uso (scelta prima), a fine '
                      'Congelamento torna la Velocita\' 1 e a fine Inquinanti Velocita\' 0',
                 'B': 'e\' una scelta durante il Congelamento (lo stesso istante conta come dopo): vale QQ2'},
        frase='C6 «UN TASTO DELLA FINESTRA TELECOMANDO PREMUTO NELLO STESSO ISTANTE IN CUI PARTE IL CONGELAMENTO, CON LA '
              'VMC ANCORA ALLA VELOCITA\' DEL TASTO, NON CAMBIA NULLA: A FINE ALLERTA TORNA LA VELOCITA\' DI PRIMA»'),
    # giro 26 (g26-d): scelta dall'App letta per la prima volta nello stesso istante dello scadere dell'attesa
    'QQ6': dict(
        scelta='C', stato=DECISO_QQ6, principale='A', etichette={'QQ6': 'B'},
        motivo='giro 26 (domanda nuova, rapporto g26-d par. 1): Q|UMID|DELTA|s{0,3}|a6|L{0.5,3.7}|press|1|44.0|delta44e '
               '(Velocita\' 1 dall\'App nello stesso istante dello scadere dell\'attesa dell\'avvio del Δ Temp., letta '
               'dalla lettura ravvicinata dopo il comando dell\'Umidita\' nello stesso istante, subito dopo la '
               'rilettura allo scadere): stato, last_changed, last_updated, last_reported della velocita\' letta, '
               'Registro (ultima scelta «00001|<ora dello scadere>|lettura», ultime letture) e variabili del punto QC5 '
               'uguali a quelli di Q|UMID|DELTA|s{0,3}|a6|L0.5|press|1|47.7 e …|L3.7|press|1|47.1/47.3/47.4 (scelta '
               'fatta prima dello scadere e letta per la prima volta dalla rilettura allo scadere): solo l\'ordine di due '
               'letture nello stesso istante e\' diverso e non lascia traccia. Il codice fa B (finale 1) in tutti; A '
               'chiede al codice un dato che non ha. C e\' la lettura piu\' vicina al Foglio che il codice puo\' fare',
        opzioni={'A': 'la scelta nello stesso istante dello scadere e\' una scelta durante l\'allerta (decisioni 2 e 7): '
                      'con la velocita\' dell\'allerta non cambia nulla, a fine allerta torna la velocita\' di prima',
                 'B': 'e\' la velocita\' in uso all\'avvio (come una scelta fatta nell\'attesa e letta dalla rilettura '
                      'allo scadere): a fine allerta la VMC ci torna',
                 'C': 'valgono tutte e due: Home Assistant la legge per la prima volta nello stesso istante dello '
                      'scadere e non sa se e\' stata fatta prima o nello stesso istante'},
        frase='A27 N.B. «UNA VELOCITA\' SCELTA DALL\'APP AIR GUARD O DAL TELECOMANDO DELLA VMC NELLO STESSO ISTANTE IN CUI '
              'SCADE L\'ATTESA DELL\'AVVIO DI UN\'ALLERTA, E LETTA DA HOME ASSISTANT PER LA PRIMA VOLTA IN QUELLO STESSO '
              'ISTANTE, PUO\' VALERE COME VELOCITA\' IN USO (SCELTA NELL\'ATTESA) O COME VELOCITA\' SCELTA DURANTE '
              'L\'ALLERTA: HOME ASSISTANT NON PUO\' SAPERE SE E\' STATA SCELTA PRIMA O DOPO LO SCADERE»'),
    # ------------------------------------------------------------------ giro «tre scelte» (Classe T, 24-12-2026)
    'QC10': dict(
        scelta='A', stato=DECISO_24_12, principale='B', etichette={'QC10': 'B'},
        motivo='giro T1 (rapporti g1-inq gruppo A e g1-umid Q3): tasto della Velocita\' 0 con la VMC gia\' ferma che '
               'aspetta il riavvio (Inquinanti 8 s, Umidita\' partita da 0 4 s), es. T|CO2|s0|a2|L0.5|card_u|0|24.0|'
               'card_u|0|28.4|card_u|1|35.7: il codice conta il riavvio dalla prima Velocita\' 0 (la lettura resta '
               '«Velocita\' 0»); 17 casi Inquinanti del primo campione T cambiano esito, Umidita\' nessuno'
               '. Estensione del giro «quattro scelte» Q6 (28-12-2026, rapporto Q5a domanda D2, famiglia F12, proposta '
               'A decisa dal coordinatore come la D3 del giro Q2; non e\' una domanda nuova): con la Velocita\' 0 '
               'dall\'App letta e presa da Home Assistant per l\'arrivo di un tasto della Velocita\' 0 mai letto '
               '(mandato meno di 8 s prima), il riavvio puo\' contare anche dalla rilettura (il primo istante che Home '
               'Assistant conosce), con il tempo della VMC meno 1 secondo per i tasti mandati dopo (modello_c.'
               'rilettura_zero, regola RC_rilettura0). Prima solo con la Velocita\' 0 mai vista come cambio: 23 casi '
               'e gemelli della famiglia F12 sbagliati',
        opzioni={'A': 'non cambia nulla (VMC gia\' ferma): il riavvio resta 8 s (Inquinanti) o 4 s (Umidita\') dopo la '
                      'prima Velocita\' 0',
                 'B': 'il riavvio riparte dall\'ultima Velocita\' 0 scelta'},
        frase='F6 / A21 / A27 «UNA VELOCITA\' 0 SCELTA DI NUOVO CON LA VMC GIA\' FERMA, PRIMA DEL RIAVVIO, NON CAMBIA '
              'NULLA: IL RIAVVIO SI CONTA DALLA PRIMA VELOCITA\' 0»'),
    'QC11': dict(
        scelta='C', stato=DECISO_24_12, principale='A', etichette={'QC11': 'C'},
        motivo='giro T1 (rapporto g1-inq gruppo E2): scelta dall\'App con la stessa velocita\' di un comando '
               'dell\'automazione mandato prima di un\'altra scelta dall\'App, letta poco dopo, senza tasti in mezzo '
               '(es. T|CO2|s0|a2|L0.5|press|0|24.0|press|6|36.0|press|1|37.5): Home Assistant vede le stesse letture '
               'dell\'arrivo tardi del comando (VMC lenta, o copia con la VMC gia\' alla sua velocita\'), che il Foglio '
               'vuole rimandare (QC8 A); regola del giro 12: se Home Assistant non distingue, valgono le due',
        opzioni={'A': 'la scelta dall\'App conta sempre',
                 'B': 'e\' presa per l\'arrivo del comando: si perde e la scelta di prima viene rimandata',
                 'C': 'valgono tutte e due: Home Assistant non distingue la scelta dall\'arrivo del comando'},
        frase='A27 N.B. «UNA VELOCITA\' SCELTA DALL\'APP ... UGUALE A QUELLA DI UN COMANDO DELL\'AUTOMAZIONE MANDATO '
              'PRIMA DI UN\'ALTRA SCELTA DALL\'APP PUO\' ESSERE PRESA PER L\'ARRIVO DI QUEL COMANDO: PUO\' RESTARE LA '
              'SCELTA O ESSERE RIMANDATA LA SCELTA DI PRIMA»'),
    'QC12': dict(
        scelta='A', stato=DECISO_24_12, principale='A', etichette={'QC12': 'B'},
        motivo='giro T1 (rapporto g1-inq gruppo B): Inquinanti partiti da 0, Velocita\' 1 cambiata (QC6 A) e poi un '
               'tasto della Velocita\' 1 con la VMC gia\' a 1 (es. T|CO2|s0|a2|L0.5|card_u|3|24.0|card_u|1|28.7|'
               'card_u|1|34.9): il codice guarda solo l\'ultima scelta e finisce a 0; con la seconda Velocita\' 1 '
               'dall\'App finisce a 1. 36 casi del primo campione T',
        opzioni={'A': 'non cambia nulla: la Velocita\' 1 scelta prima viene memorizzata lo stesso e resta a fine '
                      'allerta (come QC2 per Δ Temp. e Umidita\')',
                 'B': 'vale come «VMC gia\' a Velocita\' 1»: a fine allerta la VMC torna a Velocita\' 0'},
        frase='E6 «SCEGLIERE VELOCITA\' 1 CON LA VMC GIA\' A VELOCITA\' 1 PER UNA VELOCITA\' 1 CAMBIATA SCELTA POCO PRIMA '
              'NON CAMBIA NULLA: QUELLA VIENE MEMORIZZATA LO STESSO E MANTENUTA ANCHE A FINE ALLERTA»'),
    'QC13': dict(
        scelta='B', stato=DECISO_24_12, principale='A', etichette={'QC13': 'B'},
        motivo='giro T1 (rapporto g1-umid gruppo C3): scelta dall\'App uguale a un tasto della finestra Telecomando '
               'ancora in viaggio, letta prima che il tasto arrivi, con il tempo di risposta della VMC non ancora noto: '
               'Home Assistant vede le stesse letture dell\'arrivo del tasto. Il codice la perde (resta il tasto '
               'premuto dopo). 1 caso del primo campione T. Estensione del giro «quattro scelte» Q2 (26-12-2026, '
               'rapporto Q1 domanda D1, decisa dal coordinatore come conseguenza di QC13 B e della regola del giro 12 '
               '«se Home Assistant non distingue, valgono le due», QC11 C; non e\' una domanda nuova): dopo la scelta '
               'dall\'App presa per l\'arrivo del tasto, il vero arrivo del tasto, eseguito dopo la lettura e letto '
               'come un cambio senza comandi in viaggio, puo\' valere come scelta nuova dall\'App all\'istante in cui la '
               'VMC lo esegue (modello_c.arrivi_tasto, regola RC_arrivo_tasto, etichetta di lettura QC13=B). Es. '
               'X|UMID|s3|a6|L3.7|press|0|44.0|card_u|3|53.4|press|3|54.0|press|1|54.5 (tasto 3 eseguito a 57,1, '
               'letto a 58,0: finale 3) ha le letture di X|UMID|s3|a6|L0.5|press|0|44.0|card_u|3|53.5|press|1|54.5|'
               'press|3|57.1 (App 3 vera a 57,1: finale 3); nessun codice puo\' dare 1 nel primo e 3 nel secondo. '
               'Foglio 25-12 A27 N.B. sulle letture uguali: «UNA VELOCITA\' SCELTA DALL\'APP AIR GUARD O DAL '
               'TELECOMANDO DELLA VMC UGUALE A QUELLA DI UN COMANDO DELL\'AUTOMAZIONE MANDATO PRIMA DI UN\'ALTRA SCELTA '
               'DALL\'APP PUO\' ESSERE PRESA PER L\'ARRIVO DI QUEL COMANDO: PUO\' RESTARE LA SCELTA O ESSERE RIMANDATA LA '
               'SCELTA DI PRIMA» (le stesse letture, qui con il tasto della frase di QC13 «... O DI UN TASTO DELLA '
               'FINESTRA TELECOMANDO ANCORA IN VIAGGIO»: l\'arrivo vero del tasto mandato prima della scelta dall\'App 1 '
               'ha le letture di una scelta dall\'App 3). Prima il tasto contava solo al suo istante (5 gemelli del giro '
               'Q1 sbagliati)'
               ' Estensione del giro «quattro scelte» Q6 (28-12-2026, rapporto Q5a domanda D1, famiglia F2, proposta C '
               'decisa dal coordinatore come conseguenza di QC13 B e della regola del giro 12; non e\' una domanda '
               'nuova): un tasto della finestra Telecomando della stessa velocita\' eseguito e mai letto (nessuna lettura '
               'della sua velocita\' dopo l\'invio, nessuna lettura di un\'altra velocita\' dopo la sua esecuzione, VMC '
               'non gia\' a quella velocita\') e\' ancora in viaggio per Home Assistant, anche con il tempo di risposta '
               'della VMC noto, e la scelta dall\'App letta dopo puo\' essere presa per il suo arrivo (modello_c.'
               '_tasti_non_letti, regola RC_tasto_viaggio). Le due letture uguali: '
               'T4|CO2|s0|a2|L3.7|card_u|1|24.0|press|6|24.6|press|3|27.7|press|1|28.3 (atteso prima [1]) e '
               'X|CO2|s0|a2|L3.7|card_u|1|23.9|press|6|24.5 (atteso [6]) hanno le stesse letture (22.0:1 25.0:6 '
               '28.95:1) e gli stessi comandi fino alla decisione: valgono le due (A27 N.B. «... ANCORA IN VIAGGIO '
               '(ANCHE PARTITO DOPO LA SCELTA, MA PRIMA CHE HOME ASSISTANT LA LEGGA)»). Prima solo con il tempo non '
               'noto (modello_c._tasti_in_viaggio): 220 casi e gemelli della famiglia F2 e 8 del Rimando della '
               'Velocita\' 6 sbagliati.'
               ' Estensione del giro «quattro scelte» Q6 (28-12-2026, rapporto Q6a domanda G12-S3, opzione A decisa '
               'dal coordinatore come conseguenza di QC13 B e della regola del giro 12; non e\' una domanda nuova): con '
               'il tempo di risposta noto a Home Assistant misurato su una scelta dall\'App uguale al riavvio (quindi '
               'troppo corto), il vero arrivo del tasto, letto dopo che la velocita\' della scelta dall\'App e\' stata '
               'riletta almeno quel tempo piu\' 1 secondo dopo l\'invio del tasto, puo\' valere come scelta nuova '
               '(per il Registro il tasto era gia\' eseguito, regola S4-2 come Q5A-9; modello_c.arrivi_tasto_latenza, '
               'funzione _riletta_dopo_il_tasto). Le due letture uguali: '
               'T4|CO2|s3|a2|L3.7|press|0|24.0|press|1|35.5|card_u|1|36.6|press|0|37.9 (atteso prima [0]) e '
               'X|CO2|s3|a2|L1.2|press|0|24.0|card_u|1|36.6|press|0|37.9|press|1|40.3 (atteso [1]) hanno le stesse '
               'letture (26.0:0 36.0:1 38.0:0 41.0:1) e gli stessi comandi (34.0:1 riavvio, 36.6:1 tasto): valgono le '
               'due. Prima solo con il tasto mandato almeno quel tempo prima della lettura della scelta dall\'App: 9 '
               'casi s3lat sbagliati.'
               ' Estensione del giro «quattro scelte» Q8a (29-12-2026, Q8A-1, conseguenza di QC13 B e della regola del '
               'giro 12; non e\' una domanda nuova): un tasto della finestra Telecomando mandato con la VMC gia\' alla '
               'sua velocita\' (in dubbio: la VMC lo esegue senza cambiare nulla) e mai letto resta in viaggio per il '
               'Registro anche con il tempo di risposta noto, che puo\' essere troppo corto (misurato su una scelta '
               'dall\'App uguale al riavvio): fino al tempo piu\' 10 s dall\'invio, salvo un\'altra velocita\' letta '
               'almeno quel tempo dopo l\'invio (regola R3) o una rilettura certa almeno quel tempo piu\' 1 s dopo '
               '(regola S4-2). La scelta dall\'App della sua velocita\' letta dopo puo\' essere presa per il suo arrivo '
               '(modello_c._tasti_in_dubbio_in_viaggio, regola RC_tasto_viaggio). Le due letture uguali: '
               'X|CO2|s3|a2|L1.2|press|0|23.8|card_u|1|36.6|press|0|37.9|press|1|40.3 (atteso prima [1]) e '
               'X|CO2|s3|a2|L3.7|press|0|23.8|press|1|33.5|card_u|1|36.6|press|0|37.9 (atteso [0]) hanno le stesse '
               'letture (23.95:0 33.95:1 37.95:0 43.95:1) e gli stessi comandi (31.95:1 riavvio, 36.6:1 tasto) fino alla '
               'decisione: valgono le due. Prima un tasto eseguito senza cambiare la VMC non era in viaggio con il tempo '
               'noto: 8 sonde L1.2 sbagliate (il Foglio vale anche con i tempi della VMC intermedi).'
               ' Estensione del giro «quattro scelte» Q8a (29-12-2026, Q8A-3, lo specchio di Q8A-1; non e\' una domanda '
               'nuova): il Registro conta i secondi dall\'invio del tasto con la sua ora annotata al decimo (regole R3, '
               'S4-2 e W-5), e un tasto a un decimo esatto del banco puo\' sembrare mandato 0,05 s prima: con un\'altra '
               'velocita\' letta il tempo noto meno 0,05 s dopo l\'ora vera il tasto puo\' essere gia\' eseguito e il suo '
               'vero arrivo, letto dopo, puo\' valere come scelta nuova (modello_c._da_invio_ha in '
               'arrivi_tasto_latenza e _riletta_dopo_il_tasto, regola RC_latenza_tasto). Le due letture uguali: '
               'X|CO2|s3|a2|L3.7|press|0|23.4|press|1|33.2|card_u|1|36.0|press|0|37.3 (atteso prima [0]) e '
               'X|CO2|s3|a2|L1.2|press|0|23.4|card_u|1|36.0|press|0|37.3|press|1|39.7 (atteso [1], e [0] per Q8A-1) '
               'hanno le stesse letture (23.95:0 33.95:1 37.95:0 43.95:1) e gli stessi comandi (31.95:1 riavvio, 36.0:1 '
               'tasto): valgono le due. Prima i secondi con l\'ora vera: 1 gemello L3.7 sbagliato.'
               ' Estensione del giro «quattro scelte» Q9b (30-12-2026, Q9B-1, conseguenza di QC13 B e della regola '
               'del giro 12 come Q8A-1; non e\' una domanda nuova): in dubbio per il Registro e\' anche il tasto mandato '
               'con la VMC a un\'altra velocita\' quando dopo l\'invio e\' letta (con il tempo noto) un\'altra '
               'velocita\' c\', annotata come scelta (variabile dopo_lettura_valida: la VMC puo\' averlo eseguito prima '
               'di c\', nascosto, o eseguirlo dopo). Se c\' e\' letta in una serie di letture ravvicinate e, con il '
               'tasto davvero in viaggio, puo\' essere durata almeno 1,15 s (dopo l\'ultima lettura ravvicinata prima '
               'di lei e dopo l\'arrivo dell\'ultimo comando dell\'automazione mandato prima del tasto, con l\'ora del '
               'tasto annotata al decimo come Q8A-3), c\' non va persa (A27 N.B. «VA PERSA SOLO SE DURA MENO DI UN '
               'SECONDO») e la scelta dall\'App della velocita\' del tasto letta dopo puo\' essere presa per il suo '
               'arrivo (modello_c._altra_riletta_certa in _tasti_in_dubbio_in_viaggio, regola RC_tasto_viaggio). Le '
               'due letture uguali: T4|UMID|s0|a6|L3.7|press|0|44.0|card_u|1|51.1|press|0|55.0|press|1|56.1 (tasto 1 '
               'eseguito a 54,8 e nascosto dalla Velocita\' 0 dall\'App delle 55,0; atteso prima [1]) e '
               'X|UMID|s0|a6|L5.0|press|6|41.7|press|0|44.0|card_u|1|51.1|press|6|51.7|press|0|54.5 (tasto 1 eseguito '
               'a 56,1 dopo la Velocita\' 0 dall\'App: atteso [0]) hanno le stesse letture (42.0:6 44.0:0 52.0:6 '
               '55.0:0 58.95:1), gli stessi comandi (38.0:6 48.0:6 51.1:1 tasto) e trigger fino alla decisione: '
               'valgono le due (23 casi Umidita\' del giro Q9b, piu\' 4 della stessa classe con il tasto annotato al '
               'decimo dopo, come il tasto del gemello disgiunto). Senza (c\' letta fuori dalle letture ravvicinate, o '
               'meno di 1,15 s fra la lettura ravvicinata di prima e la lettura del tasto, o il tasto meno di 1,15 s '
               'dopo l\'ultimo comando) i gemelli col tasto davvero in viaggio ammettono anche la velocita\' del '
               'tasto (c\' persa): vale quella, e il Registro la da\' (Q9B-2). Prima il tasto mandato con la VMC a '
               'un\'altra velocita\' non restava in viaggio: 27 casi Umidita\' sbagliati.'
               ' Estensione del giro «quattro scelte» Q9a (30-12-2026, Q9A-8, lo specchio di Q9B-1 come Q8A-3 di '
               'Q8A-1, conseguenza di QC13 B e della regola del giro 12; non e\' una domanda nuova; scritta qui '
               'nell\'unione Q9U): il vero arrivo del tasto della finestra Telecomando, letto dopo, puo\' valere come '
               'scelta nuova anche con la scelta dall\'App che lo nasconde letta nell\'ultimo secondo prima del tempo '
               'noto (per il Registro, regola Q9U-1 parte A, gia\' Q9A-6, la VMC puo\' aver gia\' eseguito il tasto) e '
               'con il cambio alla velocita\' del tasto fatto dal riavvio della stessa velocita\' mandato prima di lui '
               '(modello_c._scelta_prima_del_tempo e _comando_prima_del_tasto in arrivi_tasto_latenza). Le due letture '
               'uguali: T4|CO2|s3|a2|L3.7|press|0|24.0|card_u|1|35.2|press|3|38.9|press|1|40.8 (atteso [1]) e '
               'X|CO2|s3|a2|L6.2|press|0|24.0|card_u|1|35.2|press|1|37.7|press|3|38.9 (atteso prima solo [3]), uguali '
               'fino a dopo la decisione; X|CO2|s3|a2|L3.7|press|0|24.0|card_u|1|35.1|press|3|38.9|press|1|41.2 '
               '(atteso [1]) e X|CO2|s3|a2|L7.1|press|0|24.0|card_u|1|35.1|press|1|37.7|press|3|38.9 (atteso prima '
               'solo [3]), uguali per tutto il caso: valgono le due. Prima 72 gemelli s3 del giro Q9a sbagliati. Dove '
               'valgono insieme Q9B-1 (c\' durata 1,15 s con una lettura ravvicinata) e Q9A-8 (c\' letta nell\'ultimo '
               'secondo prima del tempo noto) il modello ammette le due velocita\' e il Registro da\' la scelta (Q9U-1).'
               ' Estensione del giro «quattro scelte» Q10a (30-12-2026, Q10A-8, conseguenza di QC13 B e della regola '
               'del giro 12 come Q8A-1 e Q9B-1; non e\' una domanda nuova): dopo la scelta dall\'App letta mentre un '
               'tasto della finestra Telecomando di un\'altra velocita\' e\' ancora in viaggio, Home Assistant legge un '
               'cambio a una terza velocita\' piu\' del tempo noto meno 1,05 s dopo l\'invio (il tempo misurato con le '
               'letture ogni secondo e\' al piu\' 1 s piu\' lungo del vero): una VMC con il tempo vero piu\' corto puo\' '
               'aver eseguito il tasto subito prima di quel cambio, nascosto, e il vero arrivo del tasto, letto dopo, '
               'puo\' valere come scelta nuova (modello_c._altra_letta_dopo_la_scelta in arrivi_tasto_latenza, regola '
               'RC_latenza_tasto). Le due letture uguali: X|UMID|s0|a6|L6.0|press|6|41.7|press|0|44.0|card_u|1|50.5|'
               'press|6|51.7|press|0|52.5 (atteso prima [0]) e X|UMID|s0|a6|L3.46|press|0|44.0|card_u|1|50.5|press|0|'
               '52.5|press|6|53.98|press|1|56.8 (atteso [1]) hanno le stesse letture (42.0:6 44.0:0 52.0:6 53.0:0 '
               '54.0:6 57.05:1), gli stessi comandi (38.0:6 48.0:6 50.5:1 tasto 53.05:6) e trigger fino alla '
               'decisione: valgono le due (8 gemelli Umidita\' L6.0 del giro Q10a, sbagliati anche sulla base).'
               ' Nell\'unione del giro Q10 (Q10U) le estensioni Q9A-8 e Q10A-8 valgono insieme in '
               'arrivi_tasto_latenza, come nei due rami.'
               ' Estensione del giro «quattro scelte» Q11a (31-12-2026, Q11A-5, conseguenza di QC13 B e della regola '
               'del giro 12 come Q9A-8; non e\' una domanda nuova): la regola Q9A-8 (_scelta_prima_del_tempo) vale anche '
               'con il tempo misurato sull\'arrivo di un tasto della finestra Telecomando seguito da un tasto ripetuto '
               'della sua velocita\', che il Registro Comandi e Scelte conosce senza la «t» (il tasto letto non e\' '
               'l\'ultima scelta: modello_c._latenza_tasto_ripetuto), e la VMC esegue il tasto ripetuto al cambio dopo '
               'la lettura della scelta dall\'App (il primo cambio dopo l\'invio e\' l\'arrivo del tasto di prima). Le '
               'due letture uguali: X|PDR|s0|a2|L5.0|card_u|1|23.0|card_u|1|24.9|press|2|28.3 (atteso prima solo [2]) '
               'e X|PDR|s0|a2|L4.0|card_u|1|23.0|card_u|1|24.9|press|2|28.9|press|1|29.5 (tasto 1 eseguito a 28,9 e '
               'nascosto dalla Velocita\' 2 dall\'App, Velocita\' 1 dall\'App vera: atteso [1]) hanno le letture '
               '28.0:1 28.95:2 30.0:1 e i comandi 23.0:1 24.9:1 (tasti) 28.0:0 fino a dopo la decisione (30,0): '
               'valgono le due (12 gemelli PDR L5.0 del giro Q11a, sbagliati anche sulla base)'
               ' Estensione del giro «quattro scelte» Q11b (31-12-2026, Q11B-5, conseguenza di QC13 B e della regola '
               'del giro 12 come Q8A-1 e Q10A-8; non e\' una domanda nuova): la scelta dall\'App della stessa velocita\' '
               'di un comando dell\'automazione ancora in viaggio puo\' andare persa, presa per l\'arrivo di quel '
               'comando (A27 N.B. «... PUO\' ESSERE PRESA PER L\'ARRIVO DI QUEL COMANDO»); allora per Home Assistant '
               'i tasti della finestra Telecomando di un\'altra velocita\' mandati prima di quel comando sono gia\' '
               'arrivati, e il loro vero arrivo, letto dopo, puo\' valere come scelta nuova, come il tasto di D1 '
               '(modello_c.arrivi_tasto_comando e _preso_per_arrivato, regola RC_arrivo_tasto). Le due letture '
               'uguali: X|CONG|s3|a2|L3.7|card_u|1|8.5|card_u|3|9.5|press|0|12.0 (Velocita\' 0 dall\'App presa per '
               'l\'arrivo dello 0 del Congelamento, tasto 1 letto alle 13,0; atteso prima [3]) e '
               'X|CONG|s3|a2|L1.5|card_u|1|8.5|card_u|3|9.5|press|1|12.1|press|0|13.5 (tasti gia\' eseguiti, '
               'Velocita\' 1 e 0 dall\'App; atteso [1]) hanno le stesse letture (0.0:3 12.0:0 13.0:1 13.95:0), gli '
               'stessi comandi (8.5:1 e 9.5:3 tasti, 10.0:0, 18.0:0, 26.0:1) e trigger fino alla decisione (la fine '
               'del Congelamento alle 26,0): valgono le due (anche L1.2 e la Velocita\' 1 alle 12,2 con lo 0 alle '
               '13,6). Solo con il tempo di risposta non noto o con la scelta letta piu\' di quel tempo meno 1 secondo '
               'dopo l\'invio del comando (Q11B-1 del Registro); non per la regola Q9A-12 del Registro (copia di '
               'un\'altra velocita\' letta prima di quel tempo meno 1 secondo): li\' i gemelli con le stesse letture '
               'hanno una velocita\' in comune (Q11B-6).'
               ' Estensione del giro «quattro scelte» Q12a (31-12-2026, Q12A-2, conseguenza di QC13 B e della regola '
               'del giro 12 come Q11A-5 e Q8A-1; non e\' una domanda nuova): con il tempo misurato sull\'arrivo di un '
               'tasto della finestra Telecomando seguito da un tasto ripetuto della sua velocita\' (il Registro lo '
               'conosce senza la «t», modello_c._latenza_tasto_ripetuto) e senza le letture ogni secondo prima della '
               'lettura che lo misura, il tasto ripetuto e\' ancora in viaggio per il Registro anche se la VMC l\'ha '
               'gia\' eseguito senza cambiare nulla, e la scelta dall\'App della sua velocita\' letta piu\' di quel '
               'tempo meno 1 secondo dopo il suo invio puo\' andare persa, presa per il suo arrivo '
               '(modello_c._tasto_ripetuto_in_viaggio in letture_press, regola RC_tasto_viaggio). Le due letture '
               'uguali: X|PDR|s0|a2|L3.5|card_u|1|23.0|card_u|1|25.1|press|2|28.9|press|1|29.5 (tasto ripetuto '
               'eseguito alle 28,6 con la VMC gia\' a 1, Velocita\' 2 e 1 dall\'App vere: atteso prima [1]) e '
               'X|PDR|s0|a2|L4.8|card_u|1|23.0|card_u|1|25.1|press|2|28.7 (tasto ripetuto eseguito alle 29,9 e letto '
               'alle 30,0: atteso [2]) hanno le letture 28.0:1 28.95:2 30.0:1, i comandi 23.0:1 25.1:1 (tasti) 28.0:0 '
               'e i trigger uguali fino a dopo la decisione (30,0): valgono le due (24 gemelli PDR e Lim. Δ Temp. L3.5 '
               'del giro Q12a, sbagliati anche sulla base e sui due rami Q11). Non con la scelta dall\'App di un\'altra '
               'velocita\' letta nell\'ultimo secondo prima di quel tempo dall\'invio del tasto ripetuto, anche '
               'proprio a quel tempo meno 1 secondo (parte A della regola Q9U-1 con Q12A-1 del Registro: la lettura '
               'e\' una scelta, come vuole X|PDR|s0|a2|L4.0|card_u|1|23.0|card_u|1|24.9|press|2|28.9|press|1|29.5, '
               'che con la coppia di Q11A-5 ha la velocita\' 1 in comune), ne\' con le letture ogni secondo prima '
               'della lettura che misura il tempo (il tempo vero e\' al piu\' 1 secondo piu\' corto: '
               'X|CONG|s3|a2|L3.5|card_u|1|7.0|card_u|1|9.1|press|2|12.9|press|1|13.5 resta con il solo 1)',
        opzioni={'A': 'la scelta dall\'App conta sempre (A27 N.B. «CONTA DAL MOMENTO IN CUI E\' SCELTA»)',
                 'B': 'puo\' andare persa, come la stessa velocita\' di un comando dell\'automazione ancora in viaggio '
                      '(Home Assistant la prende per l\'arrivo del tasto); allora il vero arrivo del tasto, letto dopo, '
                      'puo\' valere come scelta nuova (estensione Q2)'},
        frase='A27 N.B. «... O LA STESSA VELOCITA\' DI UN COMANDO DELL\'AUTOMAZIONE O DI UN TASTO DELLA FINESTRA '
              'TELECOMANDO ANCORA IN VIAGGIO (ANCHE PARTITO DOPO LA SCELTA, MA PRIMA CHE HOME ASSISTANT LA LEGGA)»'),
}

# etichetta -> (domanda, lettere accettate)
ETICHETTE = {e: (d, tuple(x.split('/'))) for d, s in SCELTE.items() for e, x in s['etichette'].items()}


def lettura(domanda, *lettere):
    """Etichetta di lettura dei modelli C-G: l'alternativa segue le lettere date della domanda (es. 'QE4=A/C')."""
    return f'{domanda}={"/".join(lettere)}'


def _lettere(e):
    """Etichetta -> (domanda, lettere) oppure None (etichetta di una domanda senza scelta: resta da decidere)."""
    if '=' in e:
        d, x = e.split('=', 1)
        return d, tuple(x.split('/'))
    return ETICHETTE.get(e)


def accetta_principale(domanda):
    """True se la vecchia lettura principale del modello e' ancora accettata per la domanda."""
    s = SCELTE.get(domanda)
    return s is None or s['scelta'] == s['principale'] or bool(s.get('vecchia_accettata'))


def giudica(amb, pq=()):
    """Etichette di un'alternativa (amb: letture non principali, ed etichette di lettura «Q=lettere» dei modelli C-G; pq:
    domande di cui e' la vecchia principale nella situazione della domanda) -> (rimaste, respinte): rimaste = etichette
    di domande senza scelta (esito da_decidere), respinte = [(domanda, lettere)] delle letture non scelte (alternativa
    non piu' accettata)."""
    rimaste, respinte = [], []
    for e in amb:
        dx = _lettere(e)
        if dx is None or dx[0] not in SCELTE:
            if '=' not in e:
                rimaste.append(e)
            continue
        d, x = dx
        if SCELTE[d]['scelta'] not in x and (d, '/'.join(x)) not in respinte:
            respinte.append((d, '/'.join(x)))
    for d in pq:
        if not accetta_principale(d):
            x = SCELTE[d]['principale']
            if (d, x) not in respinte:
                respinte.append((d, x))
    return rimaste, respinte


def accettata(amb, pq=()):
    """(accettata senza domande aperte, accettata) per un'alternativa: comodo per i modelli C-G."""
    rim, resp = giudica(amb, pq)
    return (not rim and not resp), not resp


def domande(amb):
    """Domande toccate da un insieme di etichette (anche quelle di lettura)."""
    out = []
    for e in amb:
        dx = _lettere(e)
        d = dx[0] if dx is not None else e
        if d not in out:
            out.append(d)
    return out


def motivo(domanda, lettera, nome):
    """Motivo di un caso «sbagliato» perche' il codice segue una lettura non scelta (il primo motivo del caso)."""
    s = SCELTE[domanda]
    descr = ' / '.join(s['opzioni'][x] for x in lettera.split('/'))
    return (f'{domanda} scelta {s["scelta"]} ({s["stato"]}): il codice segue la lettura {lettera} ({nome}: '
            f'{descr}), non la {s["scelta"]} ({s["opzioni"][s["scelta"]]})')
