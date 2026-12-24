# Decisioni: i punti dove il Foglio Logiche e le 14 decisioni non davano UNA sola risposta (Classe A)

**Stato al 16-12-2026: proposte raccomandate, da confermare da Vuby.** Il modello (`modello.py`) usa da oggi la
proposta raccomandata di ogni punto (scheda «Approvi le proposte?», risposta raccomandata «Sì, tutte»). Se Vuby sceglie
diversamente su un punto, si cambia solo la parte del modello di quel punto (indicata sotto) e si rilancia.

Storia: il modello della 10.3.15 (agente «mod») segnava «da_decidere» con un'etichetta Qn i casi in cui il Foglio
permetteva più risposte (domande Q1-Q13; Q3, Q7, Q8 mai usate: punti chiusi durante la scrittura del modello). Il
primo controllo completo (run 49803082765, codice 3b925dd, 1.303.540 casi) ha dato 61.014 casi da decidere in 9
etichette; l'agente «dom» li ha divisi in 10 punti e 4 conferme con una proposta ciascuno (16-12-2026). Qui sotto, per
ogni domanda: il caso, le celle, le risposte possibili (testo della domanda come scritto dall'agente «mod»), poi la
**decisione** (proposta raccomandata del 16-12-2026, da confermare) e cosa fa il modello.

Regola del modello dopo le proposte:
- punto che lascia il codice com'è (**solo modello**): la lettura della proposta è ammessa, il caso è «giusto»;
- punto che cambia il codice (**codice**): l'alternativa che il codice faceva non è più ammessa, il caso è
  «sbagliato» finché il codice non è corretto;
- restano da decidere solo **Q2** e **Q11 per le velocità che non sono né la Velocità 0 con Inquinanti/Umidità né la
  velocità dell'allerta**: punti non decisi, senza casi nel controllo completo del 16-12-2026.

## Riepilogo

| domanda | punto | casi nel run 49803082765 | decisione (16-12-2026, da confermare) | tipo | nel modello |
|---|---|---:|---|---|---|
| Q1 Umidità con velocità in uso = velocità di avvio | — (3 casi = punto 8) | 3 | (a) «già in moto» | — | tolta l'alternativa (b) |
| Q2 «finisce prima che sia memorizzata» | — | 0 | **non decisa** | — | resta l'etichetta Q2 |
| Q4 Velocità 1 con la VMC già a 1 (Inquinanti da 0) | 6 | 964 | B: non cambia nulla, fine a 0 | solo modello | R_P6_vel1 |
| Q5 Congelamento, tasto 0 prima, eseguito durante | 7 | 252 | A: velocità in uso, fine a 0 | codice | R_P7_cong (tolta la lettura «durante») |
| Q6 ritorno alla velocità dell'allerta (Δ Temp., Lim. Δ PdR) | 4 | 5.484 | A: subito o al più tardi alla memorizzazione | codice (Δ Temp. dopo/senza ritorno) + solo modello (prima) | R_P4_ritorno |
| Q9 comando che aspetta il giro di conferma | 3 | 9.696 | B: fino a circa 4 s dopo il TIMING | solo modello | R_P23_ciclo |
| Q10 scelta nell'attesa d'avvio, Lim. Δ PdR | 1 | 25.992 | A: l'allerta parte al suo TIMING | codice | R_P1_attesa (tolta) |
| Q10 Velocità 0 nell'attesa letta all'avvio (Inquinanti, Umidità) | 5 | 2.410 | A: lo 0 è la velocità in uso | codice | R_P5_attesa (tolta) |
| Q11 Velocità 0 all'avvio di Inquinanti/Umidità, VMC in moto | 8 | 57 (+3 Q1) | A: scelta subito dopo l'avvio | codice | R_P8_zero (tolta la lettura «prima») |
| Q11 velocità dell'allerta all'avvio | 9 | 30 (+4 Q4) | B: velocità in uso | solo modello | R_P9_avvio |
| Q11 altre velocità all'avvio | — | 0 | **non decisa** | — | resta l'etichetta Q11 |
| Q12 rimando della scelta sovrascritta | 2 | 16.100 | B: alla fine del giro di conferma | solo modello | R_P23_ciclo |
| Q13 riavvio con il comando d'avvio in viaggio | 10 | 26 | B: dal comando d'avvio, qualche decimo prima va bene | solo modello | R_P10_riavvio |
| conferma C1 «stesso istante» = stesso decimo | C1 | (12 sbagliati CONG a 25,9 s) | le due letture a meno di 0,1 s da un comando | solo modello | R_C1_decimo |
| conferma C2 tasto prima del Congelamento: max 12 s, mai letto | C2 | — | già nel codice | — | nessun cambio (Classe A: tasto al più 6 s prima) |
| conferma C3 0 dall'App col comando 0 in viaggio | C3 | (60 sbagliati CONG) | la scelta può andare persa | solo modello | R_C3_persa |
| conferma C4 frasi del Foglio | C4 | — | testi | — | nessun cambio |

---

## Q1 - Umidita' con la velocita' in uso uguale alla velocita' di avvio
- Caso: VMC a 3, [Set Velocita' Umidita' di Avvio] = 3; sale l'umidita' (es. A|UMID|s3|a3|L0.5|-).
- Celle: A21 «LA LOGICA UMIDITA' MEMORIZZA SUBITO LA VELOCITA' IN USO»; G7-G13 (gia' in moto: la velocita' in uso;
  da 0: la velocita' di avvio e a fine Umidita' Velocita' 0); riga 406 «LA STESSA VELOCITA' DI AVVIO NON CAMBIA NULLA»
  (scritta per l'Umidita' partita da 0).
- Risposte: (a) gia' in moto: a fine Umidita' resta 3; (b) conta come avviata dall'Umidita': a fine Umidita'
  Velocita' 0 (e la scelta della velocita' di avvio «non cambia nulla»).
- Oggi: il codice fa sempre (a).
- **Decisione (16-12-2026, da confermare): (a) «già in moto»** (il codice la fa già). I 3 casi del run con
  l'etichetta Q1 (`A|UMID|s1|a1|L3.7|card_u|0|38.0`, `s3|a3`, `s6|a6`) sono il punto 8 (Velocità 0 nello stesso
  istante dell'avvio). Modello: tolte le alternative (b) in `_base`, `_durante`, `_attesa_fine`.

## Q2 - «SE L'ALLERTA FINISCE PRIMA CHE SIA MEMORIZZATA»: quando finisce?
- Caso: Δ Temp. o Lim. Δ PdR, scelta negli ultimi secondi dell'allerta, memorizzazione (4 s / 16 s) che scade fra il
  rientro del sensore e il comando di fine (es. RZD|1569, RZD|3059).
- Celle: D6 riga 60, F6 riga 77 («SE L'ALLERTA FINISCE PRIMA CHE SIA MEMORIZZATA, RESTA LA VELOCITA' SCELTA»),
  D6 riga 59 / F6 riga 78 (fine con TIMING 4 / 16).
- Risposte: (a) finisce al comando di fine (rientro + TIMING); (b) finisce al rientro del sensore.
- **Non decisa**: nessun caso nel controllo completo del 16-12-2026 (il codice fa la lettura principale). L'etichetta
  Q2 resta nel modello (`_ritorno`): è raggiungibile solo se il codice riportasse la VMC alla velocità dell'allerta
  nell'attesa della fine.

## Q4 - Tasto della Velocita' 1 con gli Inquinanti partiti da 0 (VMC gia' a 1) — punto 6
- Caso: VMC a 0, CO₂ alto: l'allerta porta la VMC a 1; durante l'allerta si preme Velocita' 1 nella finestra
  Telecomando (A|CO2|s0|a2|L0.5|card_u|1|39.1, A|VOC|s0|a2|L0.5|card_u|1|38.0).
- Celle: E6 riga 69 «SE DURANTE L'ALLERTA SI CAMBIA VELOCITA'» (la velocita' non cambia); A28 N.B. (Velocita' 1
  scelta nell'attesa della fine resta).
- Risposte: (a) e' una scelta: a fine allerta resta 1; (b) non e' un cambio: a fine allerta Velocita' 0.
- Oggi: il codice fa (b) (960 casi del run; gli altri 4, tasto a 18,0 s nello stesso istante dell'avvio, sono il
  punto 9).
- **Decisione (16-12-2026, da confermare): (b)**, solo modello. Frase per E6: «SCEGLIERE VELOCITA' 1 CON LA VMC GIA' A
  VELOCITA' 1 (ALLERTA PARTITA DA VELOCITA' 0) NON CAMBIA NULLA: A FINE ALLERTA LA VMC TORNA A VELOCITA' 0». Modello:
  `_durante` (Inquinanti, scelta = velocità dell'allerta, partiti da 0) ha solo la lettura (b); (a) non è più ammessa.
  Nell'attesa della fine resta A28 N.B. (la Velocità 1 scelta resta); il tasto 0,1 s prima del rientro (41,9 s) può
  essere nel suo stesso decimo e vale anche come scelto nell'attesa (conferma C1).

## Q5 - Congelamento: tasto premuto prima, eseguito dalla VMC durante — punto 7
- Caso: tasto della finestra Telecomando prima del Congelamento, VMC lenta che lo esegue dopo il comando del
  Congelamento (A|CONG|s2|a2|L0.5|card_u|0|9.9, A|CONG|s2|a2|L3.7|card_u|0|8.7, A|CONG|s3|a2|L3.7|card_u|0|6.3).
- Celle: C6 riga 49 «A FINE ALLERTA: RIPRISTINO DELLA VELOCITA' IN USO» (scelta prima = velocita' in uso) contro
  C6 riga 50 «SE SI SCEGLIE VELOCITA' 0 NON CAMBIA NULLA ... E A FINE ALLERTA TORNA LA VELOCITA' DI PRIMA».
- Risposte (contano solo per la Velocita' 0): (a) scelta prima: a fine Congelamento Velocita' 0; (b) scelta durante:
  a fine Congelamento la velocita' di prima.
- Oggi: il codice fa (b) per la Velocita' 0.
- **Decisione (16-12-2026, da confermare): (a)**, codice (variante `variante_q5a` dell'agente g1-cong, applicata
  dall'agente g2-cong). Frase per C6: «UN TASTO DELLA FINESTRA TELECOMANDO PREMUTO PRIMA DEL CONGELAMENTO E' LA
  VELOCITA' IN USO ANCHE SE LA VMC LO ESEGUE DOPO L'INIZIO DELL'ALLERTA (ANCHE LA VELOCITA' 0: A FINE ALLERTA LA VMC
  RESTA FERMA)». Modello: tolta la lettura «durante» (ex Q5); il tasto 0,1 s prima del comando del Congelamento
  (9,9 s) vale anche come premuto nello stesso istante (conferma C1: «non cambia nulla», a fine allerta la velocità di
  prima).

## Q6 - Δ Temp. / Lim. Δ PdR: quando la VMC torna alla velocita' dell'allerta dopo una scelta — punto 4
- Caso: scelta durante il Δ Temp. (es. A|DELTA|s1|a2|L0.5|press|2|24.0) o il Lim. Δ PdR.
- Celle: D6 riga 60 «MEMORIZZATA - TIMING 4 SECONDI ... INTANTO LA VMC TORNA A VELOCITA' 1»; F6 riga 77 «LA VMC VIENE
  RIPORTATA A VELOCITA' 0»; nessun TIMING per il ritorno.
- Risposte: (a) alla memorizzazione (4 s / 16 s dalla scelta: lettura principale del modello); (b) in un istante
  qualunque dell'allerta; (c) nessun ritorno (la VMC resta alla scelta fino alla fine).
- Oggi: Δ Temp. torna 6-10 s dopo la scelta, a volte non torna (Q6senza: RZD|3549, RZD|4159).
- **Decisione (16-12-2026, da confermare): subito o al più tardi quando la scelta è memorizzata** (proposta A del
  punto 4). Codice per il Δ Temp. con il ritorno dopo la memorizzazione (3.504 casi del run) o senza ritorno (1.224);
  solo modello per il ritorno prima della memorizzazione (756: Δ Temp. 384, Lim. Δ PdR 372). Frasi per D6 e F6:
  «INTANTO LA VMC TORNA A VELOCITA' 1 (SUBITO O AL PIU' TARDI QUANDO LA NUOVA VELOCITA' E' MEMORIZZATA)», «LA VMC VIENE
  RIPORTATA A VELOCITA' 0 (SUBITO O AL PIU' TARDI QUANDO LA NUOVA VELOCITA' E' MEMORIZZATA, 16 SECONDI)». Modello
  (`_ritorno`): finestra del ritorno da quando Home Assistant conosce la scelta alla memorizzazione; se la
  memorizzazione cade dopo il rientro, la VMC può restare alla scelta o tornare subito (prima del rientro); tolte le
  alternative Q6 (ritorno in un istante qualunque) e Q6senza. Il ritorno del Δ Temp. / Lim. Δ PdR NON è uno dei
  comandi che possono aspettare il giro di conferma (punto 3).

## Q9 - Un comando dovuto a un evento aspetta il ciclo di conferma del comando gia' avviato? — punto 3
- Caso: Congelamento, scelta durante l'allerta (A|CONG|s0|a2|L0.5|press|2|10.9): C6/A31 «SUBITO» (TIMING 0), il
  codice manda lo 0 al giro successivo della conferma (0,93-2,93 s dopo); fine del Δ Temp. 0,14-4,03 s dopo il TIMING.
- Celle: C6 riga 50 «SUBITO», A3 riga 13 «RIPETE IL COMANDO ... (CIRCA OGNI 4 SECONDI)», A27 riga 456 «OGNI 4-5
  SECONDI»; README «NESSUN EVENTO INTERROMPE UN COMANDO GIA' AVVIATO».
- Risposte: (a) al TIMING della cella; (b) fino alla fine del ciclo in corso (il modello accettava fino a 5,2 s: ciclo
  di 4,05 s + lettura 1,15 s).
- **Decisione (16-12-2026, da confermare): (b)**, solo modello. Frase per A27 (dopo «OGNI COMANDO DELL'AUTOMAZIONE
  VIENE RIPETUTO ...»): «N.B. UN COMANDO DOVUTO A UN NUOVO EVENTO (UNA SCELTA DURANTE IL CONGELAMENTO, LA FINE DI
  UN'ALLERTA, IL RIAVVIO DEGLI INQUINANTI, IL RIMANDO DI UNA SCELTA SOVRASCRITTA) ASPETTA LA FINE DEL GIRO DI CONFERMA
  DEL COMANDO GIA' PARTITO: PUO' PARTIRE FINO A CIRCA 4 SECONDI DOPO IL SUO TIMING». Modello: la finestra larga vale
  solo per i comandi della frase (`Tr.ciclo`: ritorno a 0 del Congelamento dopo una scelta, comandi di fine allerta,
  riavvio a Velocità 1 degli Inquinanti, rimandi di una scelta sovrascritta compreso il rimando dello 0 della
  decisione 2), non più per tutti i comandi; «circa 4 secondi» = `RIT_CICLO` 4,2 s (era 5,2 s) oltre la finestra
  stretta. Ritardi misurati: al massimo 3,93 s (rimando), 3,88 s (riavvio degli Inquinanti).

## Q10 - Scelta nell'attesa d'avvio (fra sensore oltre soglia e comando d'avvio) — punti 1 e 5
- Caso: Lim. Δ PdR, tasto 2 a 17,4 s con il sensore oltre soglia da 10 s (avvio a 26 s): A|PDR|s0|a2|L0.5|card_u|2|17.4;
  Inquinanti/Umidita' con la Velocita' 0 nell'attesa (A|CO2|s3|a2|L3.7|press|0|14.7).
- Celle: A27 N.B. riga 458 «UNA VELOCITA' SCELTA NEGLI ULTIMI SECONDI DI UN'ATTESA VALE ANCHE SE NON E' ANCORA
  STATA LETTA» (la scelta e' la velocita' in uso all'avvio); E6/F6/A21 (TIMING contati dalla scelta).
- Risposte: (a) e' la velocita' in uso: l'allerta parte al suo TIMING e a fine allerta torna la scelta; (b) conta
  come scelta durante l'allerta (TIMING del ritorno/riavvio contato dalla scelta o dalla lettura).
- Oggi: Lim. Δ PdR manda lo 0 alla lettura + 16 s; Inquinanti/Umidita' rimandano lo 0 a t_avvio + 8 s e poi
  riavviano.
- **Decisione (16-12-2026, da confermare): (a)** per tutte e due le situazioni, codice:
  - punto 1, Lim. Δ PdR (25.992 casi): l'allerta parte comunque al suo TIMING (16 s dal superamento della soglia);
    frase per F6: «UNA VELOCITA' SCELTA NELL'ATTESA DELL'AVVIO (16 SECONDI) NON FA RIPARTIRE L'ATTESA: ALLO SCADERE LA
    VMC VA A VELOCITA' 0 E LA VELOCITA' SCELTA VIENE RIPRISTINATA A FINE ALLERTA»;
  - punto 5, Inquinanti e Umidità (2.410 casi): lo 0 scelto nell'attesa e letto all'avvio è la velocità in uso, niente
    rimando dello 0 né riavvio (nessuna frase nuova). I 10 casi con il tasto 0 della finestra Telecomando 0,1 s prima
    dell'avvio e la VMC ferma (`A|CO2|s0|a2|L*|card_u|0|17.9`, VOC, Umidità a 37,9 s) sono anche nello stesso decimo
    del comando d'avvio: con la conferma C1 vale anche la decisione 2 (lo 0 nello stesso istante dell'avvio vale come
    scelta subito dopo), quindi il modello accetta sia la velocità in uso sia rimando e riavvio.
  Modello: tolte le letture (b) (`_q10`), anche per il Δ Temp. (stessa regola, nessun caso).

## Q11 - Tasto nello stesso istante del comando d'avvio — punti 8 e 9
- Caso: VMC a Iperventilazione, avvio Notturna, Velocita' 0 nella finestra Telecomando all'istante del comando
  d'avvio (A|UMID|s5|a6|L0.5|card_u|0|38.0).
- Celle: decisioni 2 e 7 («vale il tasto», lo stesso istante conta come dopo); A21 (gia' in moto: la Velocita' 0 e'
  memorizzata; da 0: avvio).
- Risposte: (a) dopo l'avvio: Umidita' gia' in moto, la VMC resta a 0; (b) prima: l'Umidita' parte da 0 e porta la VMC
  alla velocita' di avvio (Notturna), a fine Umidita' 0.
- Oggi: (b) per tutte le velocità.
- **Decisione (16-12-2026, da confermare)**:
  - punto 8, Velocità 0 con Inquinanti o Umidità (anche con la VMC già in moto): **(a) scelta subito dopo l'avvio**,
    codice (57 casi Q11 + 3 Q1). Frase di A27 N.B. completata: «ANCHE LA VELOCITA' 0 SCELTA NELLO STESSO ISTANTE IN CUI
    PARTONO GLI INQUINANTI O L'UMIDITA' (ANCHE CON LA VMC GIA' IN MOTO, SENZA COMANDO DI AVVIO) VALE COME SCELTA SUBITO
    DOPO L'AVVIO ...». Modello: solo la lettura principale (dopo l'avvio);
  - punto 9, la velocità dell'allerta (Δ Temp. 1, Lim. Δ PdR 0, Umidità da 0 la velocità di avvio, Inquinanti da 0
    la Velocità 1): **(b) vale come velocità in uso**, a fine allerta resta la velocità del tasto, solo modello (30
    casi Q11 + 4 Q4). Frase per A27 N.B.: «UN TASTO DELLA FINESTRA TELECOMANDO CON LA VELOCITA' DELL'ALLERTA, PREMUTO
    NELLO STESSO ISTANTE IN CUI L'ALLERTA PARTE, VALE COME VELOCITA' IN USO: A FINE ALLERTA LA VMC RESTA ALLA VELOCITA'
    DEL TASTO». Modello: solo la lettura (b) (la lettura «dopo l'avvio» non è più ammessa), per le allerte con attesa
    d'avvio; nel Congelamento (nessuna attesa, nessun caso Q11) resta la lettura «dopo» («Velocità 0 non cambia
    nulla»), che è quello che fa il codice: la frase va scritta senza il Congelamento (vedi il rapporto del giro 2);
  - **altre velocità: non decisa** (nessun caso nel run: il codice le tratta come velocità in uso e la lettura
    principale «dopo l'avvio» dà lo stesso risultato). L'etichetta Q11 resta nel modello solo per loro.

## Q12 - Tempo del rimando della scelta sovrascritta da un comando in viaggio — punto 2
- Caso: scelta dall'App mentre un comando dell'automazione e' in viaggio (es. RZD|1424, RZD|1305): il comando arriva e
  la sovrascrive, la scelta e' gia' stata letta.
- Celle: A27 N.B. riga 458 «QUANDO IL COMANDO E' ARRIVATO LA SCELTA VIENE RIMANDATA» (nessun TIMING); stessa riga
  «SI ASPETTA CHE LA VMC LO ESEGUA (MAX 12 SECONDI)».
- Risposte: (a) alla prima lettura dopo l'arrivo (lettura principale del modello: entro 1,15 s + tempo della VMC);
  (b) entro 12 s dalla lettura della scelta (unico limite scritto per l'attesa di un comando in viaggio).
- Oggi: il codice rimanda circa 4 s dopo che Home Assistant sa che il comando è arrivato (2,98-3,93 s oltre la
  lettura (a)).
- **Decisione (16-12-2026, da confermare): alla fine del giro di conferma del comando arrivato** (proposta B del
  punto 2, circa 4 s dopo), solo modello; stessa frase di A27 del punto 3 (Q9). Modello: il rimando è uno dei comandi
  che possono aspettare il giro di conferma (`RIT_CICLO`); tolta la finestra larga di 12 s.

## Q13 - TIMING del riavvio dopo la Velocita' 0 scelta con il comando d'avvio non ancora confermato — punto 10
- Caso: Velocita' 0 dalla finestra Telecomando mentre il comando d'avvio degli Inquinanti (o dell'Umidita' da 0) e'
  ancora in viaggio o non ancora letto (RZD|312, RZD|1892, RZD|333, RZD|1233).
- Celle: A27 riga 456 (eccezione alla ripetizione: «GLI INQUINANTI ANCORA PRESENTI, CHE RIAVVIANO A VELOCITA' 1
  (TIMING 8 SECONDI) LA VMC FERMATA A VELOCITA' 0; L'UMIDITA' CHE HA AVVIATO LA VMC DA VELOCITA' 0, CHE LA RIPORTA
  ALLA VELOCITA' DI AVVIO»), A21 riga 406 (TIMING 4).
- Risposte: (a) TIMING dalla scelta (VMC fermata); (b) TIMING dal comando d'avvio che si stava ripetendo.
- Oggi: (b) (riavvio fino a 0,4 s prima di (a)).
- **Decisione (16-12-2026, da confermare): (b), qualche decimo prima va bene**, solo modello, nessuna frase nuova.
  Modello: (a) e (b) ammesse tutte e due, senza etichetta.

## Conferme
- **C1 «stesso istante» = stesso decimo dell'orologio di Home Assistant** (solo modello): un tasto della finestra
  Telecomando a meno di 0,1 s prima di un comando può essere nel suo stesso decimo; il modello accetta le due letture
  (premuto prima, o nello stesso istante con la regola dello stesso istante: decisioni 2 e 7, punti 8 e 9). Fatto dal
  giro 1 (g1-pic) per il comando di fine delle allerte con attesa; dal giro 2 anche per la fine del Congelamento
  (12 casi `A|CONG|s1..s6|a2|L*|card_u|0|25.9`), per l'inizio del Congelamento (tasto a 9,9 s), per il comando
  d'avvio delle altre allerte (tasto 0,1 s prima) e per il rientro del sensore (nel codice, dal giro 1, il tasto nello
  stesso decimo del rientro è scelto nell'attesa della fine: 4 casi `A|CO2|s0|a2|L*|card_u|1|41.9` e VOC). Regola
  R_C1_decimo.
- **C2 Congelamento, tasto premuto prima: conta se al massimo 12 s prima dell'inizio e mai letto**: già nel codice
  (g1-cong). Nella Classe A il tasto è al più 6 s prima: nessun cambio del modello.
- **C3 Velocità 0 dall'App mentre è in viaggio un comando 0 dell'automazione** (es. il Congelamento, VMC lenta): la
  scelta può andare persa (solo modello, 60 casi `A|CONG|s1..s6|a2|L3.7|press|0|9.0-9.9`). Modello: oltre ai comandi
  in viaggio all'istante della scelta, anche quelli ancora in viaggio quando Home Assistant legge la velocità (R_C3_persa).
  Frase per A27 N.B., dove dice che la scelta va persa: «O LA STESSA VELOCITA' DI UN COMANDO DELL'AUTOMAZIONE ANCORA IN
  VIAGGIO».
- **C4 frasi del Foglio del 16-12** (agente txt): solo testi, nessun cambio del modello.

## Giro 5 (16-12-2026): scelte della Classe B e della Classe P (`modello_scelte.py`)

Domande della Classe B (`modello_b.DOMANDE`) e della Classe P (`modello_p.REGOLE`) dal controllo B+P del run
49872793905 (codice 5101b2e); esempi, celle e opzioni in `domande-per-vuby-2.md` / `proposte-2.md` (agente g4-dom).
**Vuby non ha ancora risposto** alla scheda: il modello usa le proposte consigliate, tutte in UN posto
(`modello_scelte.SCELTE`: lettera scelta, stato, frase del Foglio, opzioni). Se Vuby sceglie un'altra opzione si
cambia la lettera in `SCELTE` (una riga) e si rilancia il controllo.

| domanda | casi nel run | scelta | stato | frase del Foglio | nel modello |
|---|---:|---|---|---|---|
| QB12 comando che aspetta un giro di conferma intero | 3.036 (+568 di G1) | B: fino a circa 5 s dopo il TIMING | proposta consigliata | A27 N.B. «PUO' PARTIRE FINO A CIRCA 5 SECONDI DOPO IL SUO TIMING» | l'alternativa `giro_intero` (RIT_GIRO 5,2 s) vale come principale |
| QB7 Lim. Δ PdR con gli Inquinanti oltre soglia ma non partiti | 2.148 (+24 sbagliati nello stesso decimo) | B: conta l'allerta partita | proposta consigliata | F6 «SE ALL'AVVIO GLI INQUINANTI SONO OLTRE SOGLIA MA NON ANCORA PARTITI (8 SECONDI), LA VMC VA A VELOCITA' 0 E, QUANDO PARTONO, TORNA ALLA VELOCITA' IN USO (DA VELOCITA' 0: VELOCITA' 1 8 SECONDI DOPO L'AVVIO DEL Lim. Δ PdR)» | B e' la regola, la vecchia principale A («mantiene la velocita' in uso») non e' piu' accettata; Inquinanti che partono nello stesso decimo dell'avvio del PdR: tutte e due (conferma C1) |
| QB5 allerta oltre soglia non ancora partita | 4.830 | B: conta dal suo avvio | proposta consigliata | A21 N.B. «UN'ALLERTA CONTA PER LE ALTRE LOGICHE DAL SUO AVVIO (ALLO SCADERE DEL SUO TIMING), NON DA QUANDO IL SENSORE SUPERA LA SOGLIA» | B e' la regola, la vecchia principale A (dal sensore) non e' piu' accettata; Inquinanti che partono nello stesso decimo dell'avvio o della fine dell'Umidita': tutte e due |
| QB10 28 s dell'Umidita' dopo il giro di conferma | 474 | B | deciso: punto 3 | A27 N.B. «... ASPETTA LA FINE DEL GIRO DI CONFERMA DEL COMANDO GIA' PARTITO» | l'alternativa e' giusta; resta ammesso il conto dal comando di fine (il punto 3 dice «PUO' PARTIRE FINO A»: `vecchia_accettata`) |
| QB11 Umidita' che finisce con gli Inquinanti | 5.760 | A: la NOTE di A21 | proposta consigliata | A21 NOTE «A FINE UMIDITA' (28 SECONDI DOPO IL RIENTRO, ANCHE SE GLI INQUINANTI SONO ARRIVATI NEL FRATTEMPO) ...» | la lettura B non e' piu' accettata: «sbagliato» (motivo `QB11 scelta A ...`) finche' il codice non e' corretto (g5-qb11) |
| QB9 Umidita' finita durante il Lim. Δ PdR | 2.886 | A: come il punto 14 | proposta consigliata | F6 «SE L'UMIDITA' E' FINITA DURANTE L'ALLERTA, A FINE ALLERTA PRIMA TORNA LA SUA VELOCITA' E POI FINISCE CON LA SUA ATTESA (28 SECONDI)» | la lettura B non e' piu' accettata: «sbagliato» (motivo `QB9 scelta A ...`) finche' il codice non e' corretto (g5-qb9) |
| QP Velocita' 0 col Lim. Δ PdR e gli Inquinanti | 779 | A: vale per gli Inquinanti | proposta consigliata | F6 «CON GLI INQUINANTI IN CORSO LA VELOCITA' 0 SCELTA DURANTE L'ALLERTA O NELL'ATTESA DELLA FINE VALE PER GLI INQUINANTI ...» | le letture B (QP2, QP3) e B1 (QP5) non sono piu' accettate: «sbagliato» (motivo `QP scelta A ...`) finche' il codice non e' corretto (g5-qp) |
| QP4 rimando dello 0 con la VMC piu' lenta della ripetizione | 2 | B: 8 s dalla conferma del comando arrivato | deciso: punto 2 | decisione 2, A27 N.B. | l'alternativa e' giusta |
| CO₂/VOC nello stesso decimo della fine degli Inquinanti | 4 sbagliati | — | conferma C1 | E6 «E/O» | errore del modello corretto: una sola allerta o due episodi, tutte e due |

Regola del modello con le scelte (`modello_scelte.giudica`): un'alternativa con l'etichetta della lettura scelta vale
come la principale; un'alternativa con l'etichetta di una lettura non scelta, o la vecchia principale (segnata
`Seq.pq` in `modello_b.py`, o `pq` in `modello_p.prevedi_finali`) quando la scelta e' l'altra lettura e la domanda
non ha `vecchia_accettata`, non e' piu' accettata. Restano da decidere QB1, QB2, QB3, QB4, QB6, QB8 (nessun caso nel
run 49872793905).

## Giro 7 (17-12-2026): scelte delle classi C-G (`modello_scelte.py`)

Domande dei modelli C-G (rapporti del giro 6 `g6-c` ... `g6-g`, par. «punti da decidere»); esempi, celle e opzioni in
`domande-per-vuby-3.md` / `proposte-3.md` (agente g7-mod). **Vuby non ha ancora risposto**: il modello usa le proposte
consigliate dei rapporti del giro 6, tutte in `modello_scelte.SCELTE` (lettera, stato, frase del Foglio proposta,
opzioni). Cambiare una scelta = cambiare la lettera (una riga) e rilanciare il controllo. Oltre all'etichetta della
lettura alternativa (QCn, QDn, ...), la lettura principale nella situazione della domanda ha un'etichetta di lettura
`'<domanda>=<lettere>'` (`modello_scelte.lettura`), cosi' una scelta diversa dalla vecchia principale (QD1, QD2, QD6,
QE4, QE6, QF1, QF2, QF4, QG1) respinge la vecchia principale; un'etichetta di lettura di una domanda senza scelta non
conta.

Conti: casi «da decidere» col modello della base (529411f) nei grezzi del giro 6 (campioni e finestre mirate, codice
bff459f = codice della base), rivalutati senza simulare col modello di questo giro; «giusti -> sbagliati» = casi
giusti con la vecchia principale che la scelta respinge (il codice fa l'altra lettura).

| domanda | scelta | da decidere -> giusti | da decidere -> sbagliati | giusti -> sbagliati | nel modello |
|---|---|---:|---:|---:|---|
| QC1 Velocita' 0 dopo un'altra scelta (Congelamento, Lim. Δ PdR) | A | 0 | 67 | 0 | QC1 = B respinta |
| QC2 velocita' dell'allerta prima della memorizzazione | A | 0 | 55 | 0 | QC2 = B respinta |
| QC3 velocita' di avvio dopo la memorizzazione (Umidita') | A | 0 | 4 | 0 | QC3 = B respinta |
| QC4 scelta dall'App letta dopo | A | 0 | 30 | 0 | lettura dalla lettura (RC_lettura) respinta |
| QC5 scelta dopo lo scadere di un'attesa | A | 0 | 23 | 0 | QC5 = B respinta |
| QC6 Velocita' 1 con gli Inquinanti da 0 | A | 0 | 227 | 0 | QC6 = B respinta |
| QD1 Umidita' con la Free sospesa: 24 o 28 s | B | 167 | 1 (con QD7) | 0 | lettura `umid` 28 s; 24 s respinta |
| QD2 avviso/ripresa con un'allerta piu' alta | C | 150 | 0 | 0 | lettura `qd2` = C (`_qd2`: B, salvo la ripresa dopo il Lim. Δ PdR = A) |
| QD6 avviso con l'Umidita' e avvio su 0 | B | 46 | 0 | 0 | lettura `a0` = V0 |
| QD7 Velocita' 1 nell'attesa dell'avvio con la Free sospesa | A | 0 | 15 | 0 | QD7 = B respinta |
| QD3, QD4 | — | — | — | — | nessun caso, nessuna proposta: restano da decidere |
| QE2, QE3 | A | 0 | 0 | 0 | QE2 = B, QE3 = C respinte (QE3: A e B sono la stessa regola di F6) |
| QE4 fascia finita durante il Lim. Δ PdR | C | 2 | 0 | 47 | senza scelta A, con una velocita' scelta durante il PdR B |
| QE6 App negli ultimi istanti, letta dopo la fine | B | 8 | 0 | 9 | divisa da QE8 (`modello_e._qe6`) |
| QE8 scelta conosciuta durante l'allerta (parte di QE6) | A | 0 | 0 | 0 | nuova (prima era dentro QE6: il codice fa A) |
| QE7 Congelamento/Δ Temp. nell'attesa dello script della fascia | A | 0 | 521 | 0 | QE7 = B respinta |
| QF1 interruzione non rilevata con l'allerta | B | 4 | 0 | 0 | rimando dell'ultima letta = A |
| QF2 scelta nell'attesa del ripristino | B | 59 | 0 | 25 | lettura A (`_segna`) respinta |
| QF3 attese con la VMC OFF-Line | A | 0 | 86 | 0 | QF3 = B respinta |
| QF4 allerta finita durante il Black-Out | B | 17 | 0 | 39 | lettura A (`_segna`) respinta |
| QG1 interruttore nello stesso istante del comando | B | 337 | 0 | 0 | lettura A segnata in `letture` |
| QG2 spento e riacceso nel giro di conferma | A | 0 | 178 | 0 | QG2 = B respinta |
| QG3 «SALVO INQUINANTI» non ancora partiti | A | 0 | 0 | 0 | QG3 = B respinta |
| QG4 interruttore con il tasto in viaggio | A | 0 | 57 | 0 | QG4 = B respinta |

Classi A, B, P: nessun cambio (5.116 grezzi di controllo rivalutati: stessi esiti e stessi motivi).

Totale: 2.050 da decidere -> 790 giusti e 1.260 sbagliati; 120 giusti -> sbagliati (QE4 47, QE6 9, QF2 25, QF4 39).
Con l'altra lettera i casi da correggere nel codice sarebbero: QE4 = A 2, QE6 = A 8, QF2 = A 59, QF4 = A 17 (Classe F
rivalutata con la scelta rovesciata: QF2 = A 235 sbagliati invece di 201, QF4 = A 179). Per queste quattro domande le
proposte del giro 6 «uguali al codice» valevano solo per i casi da decidere: nelle prove il codice fa tutte e due le
letture.

## Giro 9 (g9-mod, 21-12-2026): QC7 nuova, limiti del modello F per l'Umidità

**QC7** (Classe C, `modello_c._qc7`, regola `RC_ordine`, `modello_scelte.SCELTE['QC7']` = C, proposta): un tasto della
finestra Telecomando e una scelta dall'App, in un ordine o nell'altro, senza nessuna lettura di Home Assistant fra i due
(meno di 5 s = RS, nessuna lettura certa in mezzo: ogni secondo dopo un comando dell'automazione, rilettura allo scadere
di un'attesa con TIMING; nessun cambio letto in mezzo; scelta dall'App letta dopo l'invio del tasto). Home Assistant sa
quando ha mandato il tasto, della scelta dall'App sa solo che è dopo l'ultima lettura: l'ordine vero non è visibile.
A = ordine vero (A27 N.B. «CONTA L'ULTIMO TASTO PREMUTO»), B = ordine in cui Home Assistant li vede (il tasto all'invio,
l'App alla lettura), C = valgono i due ordini (come il punto 6: A27 N.B. ammette i limiti della lettura). Nel modello:
alternativa con la scelta dall'App dall'altra parte del tasto, nella fase del tasto (App poi tasto: subito dopo, 'QC7=B/C';
tasto poi App: subito prima, 'QC7=C'); la lettura con l'ordine vero ha 'QC7=A/C' (App poi tasto) o 'QC7=A/B/C'. La QC4
resta per la fase (avvio, rientro, fine) e per l'ordine visibile da una lettura in mezzo.

Conti (codice f89cd5b rifatto col simulatore, `rifai.py`; prima = modello di f89cd5b, dopo = modello del giro 9):

| lista | casi | prima | dopo |
|---|---:|---|---|
| `C_QC4` | 1.302 | 40 giusti, 1.262 sbagliati QC4 | **1.302 giusti** |
| `C_DIFETTOFIN_` | 4.217 | 3.190 giusti, 1.027 sbagliati FIN | **3.814 giusti**, 363 FIN, 40 QC1 |
| di cui G1a/G1b «fine±» (tasto poi App) | 553 | 553 sbagliati FIN | **531 giusti**, 22 QC1 |
| gli 8 peggiorati di g8-c1 | 8 | 8 sbagliati (4 QC4, 3 FIN, 1 QC5) | **7 giusti**, 1 QC5 |

I 40 QC1 (Congelamento, tasto 0 poi App diversa da 0 a meno di 5 s): in tutti e due gli ordini a fine allerta la velocità
dell'App (C6, QC1 A); il codice la perde (regola R2 della 10.3.14): difetto del codice. Controlli (grezzi esistenti
rivalutati): Classe C e A di g8-c1 (2.378) nessun giusto peggiorato, 7 sbagliati diventano giusti.

**Classe F, Umidità** (campione di g8-mod2, 473 casi `F|S|UMID` non giusti): limiti del modello corretti in
`modello_f.py`: (1) QF3 B con l'avvio dopo il rientro del sensore: l'allerta non parte (`_qf3`, 'mai'); (2) QF3 solo se
l'attesa scade dopo che Home Assistant vede la VMC OFF-Line (prima, per Home Assistant la VMC è ON-Line: comando
ripetuto, R_A27_RIP); (3) comando d'avvio o di fine mandato durante il taglio: non arriva anche se il tempo della VMC
finisce dopo il ritorno (`_sposta`); (4) QF5 B con l'allerta che stava finendo al taglio (`_qf5_finendo`): nessuna fine
prima del ripristino, al ripristino la velocità di fine allerta (A23 «SE IL BLACK-OUT ARRIVA MENTRE UN'ALLERTA STA
FINENDO, TORNA ALLA VELOCITA' DI FINE ALLERTA»), senza la domanda QF1; (5) taglio nello stesso istante del rientro: le due
fasi; esclusione della situazione di QF4 con la stessa condizione di `_qf4`.

Conti (i 474 `F|S|UMID` del campione rifatti sul codice f89cd5b; prima = modello di f89cd5b, dopo = modello del giro 9):
giusti 1 -> **169**. I 168 in più: 156 per (1), 9 per (2) e (3) con l'avvio, 2 per (5), 1 per (3) con la fine. Restano
305: **304 difetti del codice** (265 D-F6: Umidità che stava finendo al taglio, il codice al ripristino rimette la sua
velocità e la fa finire 28 s dopo; 33 comando di fine mandato alla VMC già senza corrente prima dell'OFF-Line, non
ripetuto; 3 interruzione non rilevata presa per una scelta; 2 QF4; 1 ripristino dal ritorno ON-Line) e 1 limite del
modello (comando d'avvio eseguito subito prima del taglio ma non letto: il codice lo ripete, il modello no). Controllo
sui 3.101 grezzi F del giro 7: nessun giusto peggiorato, 156 sbagliati diventano giusti. Elenco degli id per classe nel
rapporto di g9-mod.

## Giro 10 (g10-mod, 22-12-2026): limiti del modello del giro 9, QF6, QC8, QD8

**Classe F** (rapporti g9-f par. 4-5, g9-mod par. 6), in `modello_f.py`:
- R_A27_RIP con il comando mandato a VMC spenta e perso (finestra K + n·4,05 + latenza): gia' coperto dal modello del
  giro 9 (comando mandato durante il taglio: finestra dal ritorno al ripristino); nessun caso rimasto.
- Comando eseguito dalla VMC prima del taglio ma non confermato da una lettura (l'ultima velocita' letta non e' la sua,
  o il taglio arriva prima della lettura che segue l'esecuzione, RL = 1,15 s): per Home Assistant non e' eseguito e lo
  ripete (A27 «RIPETUTO OGNI 4-5 SECONDI FINCHE' LA VMC NON LO ESEGUE»): finestra dal ritorno al ripristino. Se la
  prima lettura dopo il ritorno non e' la Velocita' 1 la ripartenza non si vede: nessun rimando (limite del modello,
  corretto). Se Home Assistant legge prima la Velocita' 1: domanda nuova **QF6** (A = rimando dell'ultima velocita'
  letta, che e' quella di prima del comando; B = vale il comando ripetuto; proposta B, il codice).
- `_ripristino`: se il ripristino o il rimando e' l'ultimo comando la velocita' finale e' la sua (prima restava quella
  del modello senza Black-Out).
- Avvio dell'Umidita' con la VMC OFF-Line (QF3 B, dal ritorno ON-Line o dalla velocita' leggibile): nessun caso dipende
  dalla differenza (velocita' leggibile dopo l'ON-Line in 147 casi su 11.281 grezzi F; i non giusti fra questi sono
  difetti noti); il modello non cambia, proposta di frase come il ripristino.

**Classe C** (rapporto g9-c1 par. 4.1): domanda nuova **QC8** (`modello_c.qc8`, regola `RC_latenza`): scelta dall'App
con in viaggio una copia di un comando dell'automazione (VMC gia' alla sua velocita') che arriva dopo, e prima una scelta
dall'App uguale a un comando in viaggio letta prima del suo arrivo (Home Assistant misura un tempo di risposta piu'
corto di quello vero). A = la scelta viene rimandata (A27 N.B.), B = l'arrivo della copia vale come scelta nuova (la
scelta si perde), C = tutte e due (proposta; come QC7 e il punto 6).

**Classe D** (rapporto g9-d par. 5.1): domanda nuova **QD8** (`modello_d.finali`): Free rimandata dopo un comando in
viaggio: i 24 s (20) di A29 dalla scelta (A) o dalla lettura della Free rimandata (B, proposta: il codice; se lo 0 cade
dopo la fine dello scenario la Free resta la velocita' finale osservata).

Conti (grezzi esistenti dei giri 8 e 9, 121 file, piu' i 3.101 F del giro 7: 106.288 grezzi rivalutati, nessuna
simulazione; prima = modello di e5f13d9, dopo = questo): **nessun giusto peggiorato** (88.556 giusti restano giusti);
945 sbagliati diventano giusti = 276 id distinti: QC8 100 (569 grezzi), QD8 2 (15), QF6 10 (21), limiti del modello F
164 (340: 156 comando non letto, 8 velocita' finale del ripristino).

## Giro 11 (g11-mod, 22-12-2026): QF3 B contro QF4 A / QF5 B, conti per domanda

**Classe F** (rapporti g10-f par. 4 e g10-mod par. 7), in `modello_f.py`. Con la memoria del Black-Out accesa
(Black-Out rilevato, o ripartenza a Velocita' 1 non rilevata) l'attesa ripartita dal ritorno ON-Line (QF3 B) scade
sempre prima del ripristino: TIMING al piu' 28 s, ripristino 32 s dopo il ritorno ON-Line con la velocita' leggibile
(A23 «TIMING 32 SECONDI DA QUANDO LA SUA VELOCITA' TORNA LEGGIBILE»). In quel momento per QF5 B (A23 «FINO AL
RIPRISTINO LE ALLERTE RESTANO FERME: NON PARTONO E NON FINISCONO») l'allerta e' ancora ferma, e al ripristino decide
QF4 (A = «AL RIPRISTINO LA VMC VA ALLA VELOCITA' DI FINE ALLERTA»). Prima il modello voleva la fine a «ritorno ON-Line +
attesa», cioe' prima del ripristino: con QF3 = B, QF4 = A e QF5 = B le tre scelte si contraddicevano.
- `_qf3`: con la memoria accesa le alternative QF3 B hanno anche l'etichetta di lettura 'QF5=A' (valgono solo con le
  allerte non ferme); anche quelle dell'avvio che non parte (`prevedi`, 'mai').
- `prevedi`: con la memoria accesa la principale vale con QF3 = A oppure con QF5 = B (due copie, una per lettura).
- `_qf4_ferma` (nuova): nella situazione di QF4 (stessa condizione di `_qf4`) l'allerta ferma dal taglio al ripristino
  (nessun comando di fine, la ripetizione facoltativa del solo comando d'avvio in viaggio o non letto al taglio) e al
  ripristino, o al rimando della ripartenza non rilevata, la velocita' di fine allerta; etichette 'QF5' e 'QF4=A'. Prima
  la lettura A di QF4 c'era solo con l'allerta non ferma (comandi dell'allerta ripetuti dopo il ritorno).
Nessuna scelta cambiata in `modello_scelte.SCELTE`.

Conti (grezzi F esistenti dei giri 9 e 10, 15 file, 31.770 grezzi; prima = modello di a7df234, dopo = questo; nessuna
simulazione): giusti 27.376 -> 27.496; **121 grezzi da sbagliato a giusto = 64 id** (55 Lim. Δ PdR «QF4 B»:
`F|S|PDR|s2..s6|L3.7|D10|V1|29.1..29.6` e `...|D30|V1|28.5..28.9`, avvio perso al taglio e allerta ferma; 9 «QF3 A»:
`F|S|UMID|s0|L0.5|D60|R|39.0`, `...|R|49.0`, `...|V1|39.0`, `...|V1|49.0`, `F|S|UMID|s0|L3.7|D60|R|49.0`, `...|V1|49.0`,
`F|S|CONG|s2|L0.5|D60|V1|15.0`, `F|S|DELTA|s2|L0.5|D60|V1|20.0`, `F|S|PDR|s2|L0.5|D60|V1|40.0`); **1 grezzo da giusto a
sbagliato** (`F|S|UMID|s0|L3.7|D30|V1|41.9` sul codice
f89cd5b del giro 8, `g9-mod-scratch/f5base`: la fine dell'Umidita' arriva 28 s dopo il ritorno ON-Line, 4 s prima del
rimando, con la memoria accesa: lo vieta QF5 B, A23 «FINO AL RIPRISTINO LE ALLERTE ... NON FINISCONO»; sul codice di
e5f13d9 e a7df234 lo stesso id e' sbagliato QF4 prima e dopo).

**Conti per domanda** (`conta_domande.py`): per ogni caso, per ogni domanda che il caso tocca (etichette passate a
`modello_scelte.giudica`), esiti con ogni lettera della domanda: decide / come la proposta / come l'altra lettura; dai
grezzi (`--grezzi`) o dai motivi dei non giusti di un controllo completo (`--controllo`, formato di `leggi_registro.py`:
i casi giusti non hanno grezzo e non si possono contare). Sul controllo completo del giro 7 (`giro7/run_tutte`) ridà i
conti del giro 8 (QE4 8.564, QE6 1.320, QF1 625, QF2 5.712, QF3 16.991, QF4 9.781, QG2 3.466).

## Giro 12 (g12-mod, 22-12-2026): conti per domanda in ogni caso, domande nuove QF7-QF10 e QC9, QC8 = A, QF9 = A

**Conti per domanda nel controllo completo**: `esegui.py` rivaluta OGNI caso (giusto o no) nel processo figlio con ogni
lettera delle domande toccate (`conta_domande.altre_lettere`), `domande.tsv` e `conti.json` («domande»), sommati da
`raccogli.py`, `leggi_registro.py` e `conta_domande.py --controllo` (LEGGIMI, «Come si leggono i risultati»).
`modello_f.valuta` calcola le alternative e il loro confronto una volta per oggetto grezzo (non dipendono dalle
lettere): la rivalutazione con le altre lettere costa circa 1-2 ms per caso (497 + 290 grezzi: esiti, motivi e conti
uguali con e senza la memoria).

Regola delle domande nuove: vince la lettura piu' letterale; alla pari quella che il codice fa gia'; se Home Assistant
non distingue due situazioni che il Foglio tratta in due modi, valgono le due (come QC7 e QC8 del giro 10).
Conti sui grezzi dei giri 9-11 (72 file, 80.510 grezzi; prima = modello di cfce72d, dopo = questo, con QF9 = B e QC8 =
C: le due lettere nuove non cambiano nessun esito, vedi sotto): giusti 73.038 -> 73.697, **659 grezzi = 163 id da
sbagliato a giusto, 0 da giusto a sbagliato**. Non rivalutati (tempo): `g9-f-scratch/dopo`, `g9-f-scratch/prima`,
`g11-f-scratch/prima_proxy`.
- **QF7 = C** (A23; rapporto g11-f par. 2b): taglio con il comando d'avvio ancora in viaggio. A = situazione di QF4
  (come prima), B = avvio durante il Black-Out (QF5), C = tutte e due. Decide 694 grezzi (93 id): 84 Inquinanti
  `F|S|CO2|s0|...|18.0-21.6` in cui il codice fa B (sbagliati con A; con A non si correggono senza rompere i 73
  `F|S|CO2|s0|L0.5|D60|V1|9.1-16.3`, QF5 B) e 9 Umidita' `F|S|UMID|s0|L3.7|D60|V1|40.0-41.6` in cui fa A (sbagliati
  con B). Il codice segue tutte e due: solo C li tiene giusti tutti.
- **QF8 = A** (giro 12; dal giro 15 la proposta e' **C**, vedi `SCELTE['QF8']` e il rapporto di g15-mf: il codice fa B
  quando una ripetizione della fine arriva alla VMC dopo il ritorno, A quando vanno perse tutte; testo del giro 12 qui
  sotto) (A23 ultimo capoverso; g11-f par. 1): interruzione non rilevata nell'attesa della fine. Decide 612 grezzi
  (152 id `F|S|UMID|s0|L0.5/L3.7|D10/D30|V1|79.1-83.9`), tutti come A (il codice rimanda l'ultima velocita' letta): con B
  sarebbero 612 grezzi sbagliati. A e' la frase dell'interruzione non rilevata («SI RIMANDA L'ULTIMA VELOCITA' LETTA»),
  B passa da «VALE COME UN BLACK-OUT» a «STA FINENDO»: alla pari vince il codice. I «54 QF1 scelta A» di g11-f par.
  4a-bis sono gia' giusti dal giro 11 (QF4 A con l'allerta ferma).
- **QF9 = A** (g11-mod par. 5): nella situazione di QF4 con la memoria accesa la principale (fine prima del ripristino)
  vale solo con QF5 = A. Toccata in 2.561 grezzi, non ne decide nessuno: la lettura letterale di QF5 B non costa nulla.
- **QF10 = B** (A23 «IL COMANDO DI RIPRISTINO VIENE RIPETUTO FINCHE' LA VMC NON LO CONFERMA»; g11-f par. 3): Velocita' 1
  dall'App dopo l'arrivo del ripristino e prima della sua lettura. Decide 240 grezzi (60 id `F|C|NESSUNA|s2-s6|...|
  press|1|111.7-112.0, 114.9-115.0, 161.7-162.0, 164.9-165.0`), tutti come B (sbagliati con A).
- **QC9 = B** (A21; g11-c par. 5): Velocita' 0 dall'App letta 4-5 s dopo la lettura della velocita' di prima. Decide
  79 grezzi (19 id `C|UMID|s0|a6|...|press|0|...`, VMC 0,5 e 3,7 s), tutti come B (sbagliati con A).
- **QC8 C -> A** (A27 N.B. «... NON VIENE CANCELLATA: QUANDO IL COMANDO E' ARRIVATO LA SCELTA VIENE RIMANDATA»;
  g11-mod par. 3): decide 300 grezzi del codice dei giri 10-11 (100 id), tutti giusti con A e con C: con A nessun caso
  del codice di oggi cambia. Diventano sbagliati i 101 grezzi del codice del giro 9 (`g9-c1-scratch/dopo1_g1b`, `tr2`),
  che perdeva la scelta (B).

## Giro 13 (22-12-2026, g13-mod): QF7 allo specchio

- **QF7 allargata, lettera C invariata** (A23; rapporto g12-f par. 4, i «2 QF5 A» `F|S|CONG|s1|L3.7|D60|R|7.9` e
  `F|S|DELTA|s0|L3.7|D60|V1|12.7`): non sono 2 casi ma tutti i tagli PRIMA del comando d'avvio che Home Assistant vede
  (VMC OFF-Line dal ping, ogni 10 s) solo DOPO il comando, con la memoria del Black-Out accesa. Per Home Assistant
  l'allerta e' partita prima del Black-Out (A = situazione di QF4), alla lettera durante il Black-Out (B = QF5): non
  distingue questo taglio da quello subito dopo il comando d'avvio, come QF7. Il codice 6c7d9be fa A con Congelamento e
  Δ Temp. (avvio mandato e ripetuto, perso; al ripristino la velocita' di fine allerta, QF4 A con l'allerta ferma) e B
  con gli Inquinanti (i 73 `F|S|CO2|s0|L0.5|D60|V1|9.1-16.3` del giro 12). Prova mirata (617 casi `F|S|CONG` e
  `F|S|DELTA` D60, taglio 4,0-16,0 s, codice 6c7d9be, `g13-mod-scratch/qf5`): **220 da sbagliato a giusto, 0 da giusto
  a sbagliato**: 178 erano «QF5 scelta B: il codice segue la lettura A», 42 (Congelamento e Δ Temp. con la VMC che riparte a
  Velocita' 1, s3) sbagliati con tutte e due
  le letture di QF5 (VMC a 1 dal ritorno al ripristino). Modello: `modello_f._taglio_visto_dopo_l_avvio` (taglio
  all'istante del comando d'avvio, alternative di `_qf4` e `_qf4_ferma` con la lettura A di QF7, quelle di prima con la
  B). Frase di A23 allargata in `SCELTE['QF7']`.

## Giro 14 (22-12-2026, g14-fs): interruzione non rilevata, comando eseguito al taglio, QF3 B con l'avvio ripetuto, pareggio di _sposta

Nessuna lettera di `SCELTE` cambia: sono letture del Foglio che il modello faceva male (rapporti g13-mod par. 1.7
«Limiti del modello» e g13-f2 par. 3; prova sui 609 grezzi del codice a430692 dei gruppi F|QF1_B «dopo»/«attesa_fine»
e F|QF3_A S/CONG/D30/prima: **533 da sbagliato a giusto, 0 da giusto a sbagliato**, 76 Umidita' L3,7 restano).
- **Ripartenza a Velocita' 1 vista da Home Assistant** (A23 ultimo capoverso «SE LA VMC RIPARTE DA SOLA A VELOCITA' 1
  DOPO UN'INTERRUZIONE NON RILEVATA»): solo se la prima velocita' letta dopo il ritorno e' la 1 e non e' la conferma
  dell'ultimo comando dell'automazione ancora da confermare (ripetuto, A27). Senza: niente memoria del Black-Out (QF5)
  e niente rimando (prima bastava la velocita' della VMC al ritorno). Es. `F|S|CONG|s2|L0.5|D10|V1|4.1` (prima lettura
  0, il comando ripetuto arriva prima), `F|S|CONG|s1|L0.5|D30|R|26.5` e `F|S|CONG|s1|L3.7|D30|V1|29.7` (fine del
  Congelamento ripetuta: la lettura 1 e' la sua conferma).
- **Comando eseguito nel TOL prima del taglio** (ordine del registro della VMC): e' il comando eseguito e non letto
  (QF6 = B: vale il comando ripetuto), non un comando in viaggio con QF1 (`F|S|CONG|s2-s6|L3.7|D30|V1|29.7-29.8`).
- **QF3 B con l'avvio perso e ripetuto** (A27 N.B. «ASPETTA LA FINE DEL GIRO DI CONFERMA DEL COMANDO GIA' PARTITO»):
  senza memoria del Black-Out la fine ripartita dal ritorno ON-Line aspetta la conferma dell'avvio ripetuto (al piu'
  fino al ripristino); la lettura B voleva la fine entro il TOL da «ON-Line + attesa» e non si distingueva dalla A solo
  per il ritardo della ripetizione (383 `F|S|CONG|...|D30|...|4.4-9.0`).
- **_sposta, chiave arrotondata al millesimo**: 155,1 + 3,7 = 158,79999999999998 e la scelta a 158,8 sono pari (24
  `F|C|CONG|s0|L3.7|D60|V1|card_u|1|155.1-160.7` di g13-f2).
- **Classe G, situazione di QG2 solo con l'arresto ancora in attesa al riaccendere** (proposta di g14-g,
  `g14-g-scratch/proposta_modello_g.diff`, applicata qui: `modello_g._qg2_situazione`): se il comando d'arresto
  (Velocita' 0, o 0/1 con «SALVO INQUINANTI») e' partito prima del riaccendere, l'interruttore era ancora spento quando
  e' partito: vale G_COMANDA, senza domanda (A27; la lettura B di QG2 parla dell'arresto «che aspettava»). Grezzi
  rivalutati: 199 del campione g13-mod (codice 6c7d9be) e 2.854 del campione di g14-g (codice a430692) da sbagliato a
  giusto (tutti «QG2 scelta B»), 150 di g11-mod giusti e giusti, nessun giusto peggiorato.

## Giro 15 (22-12-2026, g15-mce): Classe E (QE6/QE8 nello stesso istante, Lim. Δ PdR nello stesso decimo dell'uscita), motivi C-E

Nessuna lettera di `SCELTE` cambia (rapporto g14-e par. 6; grezzi E dei giri 11-14: 6.193 grezzi unici, modello della
base 027095c contro questo: **43 da sbagliato a giusto, 0 da giusto a sbagliato**).
- **Scelta dall'App letta nello stesso istante della fine di un Congelamento/Δ Temp.** con la fascia finita durante
  l'allerta (`modello_e._qe6`): nel grezzo la lettura e la fine sono allo stesso centesimo (es. 279,0 s; nella traccia
  del simulatore la lettura e' a 278,999999 s e l'allerta la vede): Home Assistant puo' averla letta prima o dopo la
  fine (decisioni 7 e 10, «stesso istante»), valgono tutte e due le domande (QE6 e QE8, `_finali_varianti`). Prima era
  solo QE6. Con QE6 = QE8 = A nessun esito cambia (1.440 grezzi del codice di prima del giro 14 sono in questa
  situazione).
- **Lim. Δ PdR con la fascia finita durante l'allerta** (`modello_e._finali_scelta`): la tolleranza E_SCELTA «nello
  stesso istante dell'uscita (entro la latenza della VMC)» resta sostituita dall'etichetta di QE4 (l'uscita non aspetta
  la fine del Lim. Δ PdR, A25 N.B.; una scelta dall'App fatta prima dell'uscita e' «PRIMA DELL'USCITA», F6, QC4 A): con
  la tolleranza intera 501 grezzi B del codice di prima del giro 14 diventerebbero giusti. Vale solo lo stesso decimo
  dell'uscita (scelta a f_off + 3 s, decisioni 7 e 10): tutte e due le letture (43 grezzi B da sbagliato a giusto).
- Motivi aggiornati coi conti: QC9 (non piu' «come QC7 e QC8»: QC8 e' A dal giro 12), QE4, QE6, QE8 (codice A in tutti
  i casi dal giro 14).
- I 68 `F|C|UMID|s{1,2,4}|...|press|3|t` «scelta in viaggio» di g14-fc non sono un limite del modello: le alternative
  del modello ammettono il ripristino seguito dalla scelta (A27 N.B.) e chiedono a fine Umidita' la velocita' scelta
  (A21 «LA NUOVA VELOCITA' VIENE MEMORIZZATA DOPO 4 SECONDI E MANTENUTA A FINE UMIDITA'»); il codice a fine Umidita'
  rimette la velocita' di prima (difetto del codice, rapporto g15-mce par. 1).

## Giro 18 (22-12-2026, g18-f): Velocita' 1 dal telecomando della VMC non distinta dalla ripartenza, con la VMC ferma al ritorno

Nessuna lettera di `SCELTE` cambia: e' una lettura del Foglio che il modello faceva male dal giro 14. A23 ultimo
capoverso «UNA VELOCITA' 1 SCELTA DALL'APP O DAL TELECOMANDO DELLA VMC MENTRE LA VELOCITA' NON SI LEGGEVA NON SI
DISTINGUE DALLA RIPARTENZA» (e «VELOCITA' DI NUOVO LEGGIBILE A VELOCITA' 1 SENZA UN COMANDO MANDATO [...] SI RIMANDA
L'ULTIMA VELOCITA' LETTA PRIMA DELL'INTERRUZIONE»).
- `modello_f.prevedi` fa la copia dei fatti B1 con `v_pon = 1` (la scelta vale come la ripartenza), ma il giro 14
  (d4a2378) ha aggiunto in `_con_ripristino` il ramo «ripartenza non letta» che guarda `FattiBO.ripartenza_letta`,
  calcolata una volta sola con la velocita' vera della VMC al ritorno: con la VMC ferma al taglio (Congelamento, Lim.
  Δ PdR, nessuna allerta con la Velocita' 0) la copia restava «ripartenza non letta» e il modello non metteva il
  rimando. Ora la copia ricalcola `ripartenza_letta` (prima lettura dopo il ritorno = 1 e non conferma di un comando,
  `FattiBO.comandata`) e `memoria`.
- Conti: i 60 `F|C|CONG/PDR/NESSUNA|...|D10|V1|press|1|70.5` e `72.0` (giusti col modello di a430692, sbagliati da
  d4a2378) da sbagliato a giusto, sui grezzi del codice a7df234 e dc0c389. Classe intera (Velocita' 1 «press» a
  t_ret + 0,5/2/5/10/20 s, 6 allerte, s0-6, L0,5/3,7, D10/60 = 840 id, rifatti su dc0c389): modello della base 780
  giusti / 60 sbagliati, questo 840 giusti. Altre scelte negli stessi istanti (1.160 id): 1.160 giusti con tutti e due.
  Grezzi F|C dei giri 9-17 (54.375): 60 da sbagliato a giusto (gli stessi 60), 0 da giusto a sbagliato; grezzi F di
  g14-fs (2.800, quelli che d4a2378 aveva corretto): nessun esito cambia.

## Giro 20 (22-12-2026, g20-q): Classe Q (due allerte e una scelta durante la seconda), domande QQ1-QQ4

Classe nuova (`dominio_q.py`, `modello_q.py`, proposta di g19-s1 par. 5): la situazione di S1 della simulazione
completa (Umidita' partita da 0, Δ Temp. sopra, velocita' di avvio scelta durante il Δ Temp.) non era nel controllo
completo. 6 coppie (Umidita' sotto Congelamento, Δ Temp., Inquinanti CO₂, Lim. Δ PdR; Inquinanti CO₂ sotto Congelamento
e Δ Temp.), s0 0/3, VMC 0,5/3,7 s, App o finestra Telecomando, Velocita' 0/1/3/6, 21 istanti di 0,1 s intorno a ogni
punto della seconda allerta (avvio, durante, memorizzazione, rientro, fine): 17.472 casi. Nessuna lettera di decisioni
gia' prese cambia; quattro domande nuove in `SCELTE`, tutte «proposta consigliata, Vuby non ha ancora risposto»:
- **QQ1 = A**: Umidita' partita da 0, Velocita' 0 scelta durante (o subito prima di) un'allerta sopra e riportata alla
  sua fine: vale come la Velocita' 0 scelta durante l'Umidita' (A21: riavvio alla velocita' di avvio dopo 4 s, a fine
  Umidita' 0). B: la VMC resta ferma fino a fine Umidita'. A e' la lettura letterale di A21 (la scelta e' una scelta
  dell'utente anche se la riporta l'altra allerta).
- **QQ2 = A**: Inquinanti partiti da 0, Velocita' 1 scelta durante il Congelamento (o col suo ripristino non ancora
  letto): C6 «VA ALLA VELOCITA' SCELTA» e la logica Inquinanti riparte da li': a fine Inquinanti resta 1. B: Q4 / punto
  6 («NON CAMBIA NULLA»), a fine Inquinanti 0.
- **QQ3 = A**: Umidita' da 0 e Inquinanti sopra, Velocita' 0 scelta durante gli Inquinanti: A27 «RIAVVIANO A VELOCITA'
  1 (TIMING 8 SECONDI) LA VMC FERMATA A VELOCITA' 0». B: riavvio alla velocita' di avvio dell'Umidita' (A21).
- **QQ4 = A**: Umidita' sotto Congelamento / Δ Temp. / Lim. Δ PdR, tasto con la velocita' dell'allerta sopra (0, 1,
  0): non cambia nulla nemmeno per l'Umidita' (C6, D6, F6). B: vale come scelta dell'Umidita' (A21 N.B.), a fine
  Umidita' la velocita' del tasto. Alla pari: A e' quello che il codice fa con l'allerta da sola (Classe A).
Limiti del modello corretti durante la costruzione (nessun effetto su altre classi): dopo una scelta durante il Δ
Temp. o il Lim. Δ PdR la VMC torna alla velocita' dell'allerta alla memorizzazione (Q6, punto 4: `M.T_RIT`), non
subito (77 casi UMID+PDR del campione da sbagliato a giusto); un tasto con la velocita' dell'allerta nello stesso
istante del suo avvio vale anche come velocita' in uso (punto 9, come nella Classe C).
Conti sul codice ad45ef2 (campione stratificato, seme 2020, 120 casi per sottoclasse x 26 + 36: 3.156 casi): 3.142
giusti, 14 sbagliati, 0 da decidere; i 14 sono difetti del codice (rapporto g20-q: DQ1 11, DQ2 1, DQ3 2). Per domanda
(`conta_domande.py`): QQ1 decide 144 casi, QQ2 23, QQ3 28, QQ4 117, tutti come la proposta. Casi mirati intorno
all'avvio della seconda allerta (756): 689 giusti, 67 sbagliati (DQ1 49, DQ2 6, DQ3 11, DQ4 1); QQ4 decide 56 casi, 52
come la proposta, 4 come la B (DQ3: con la B giusti perche' la velocita' prima del rientro non si controlla).
Prova prima/dopo di S1 (Umidita' da 0 sotto Δ Temp. e Congelamento, Velocita' Notturna = velocita' di avvio scelta in
tutte le finestre, 672 casi): sul codice 2f1c081 (prima del giro 19) 320 giusti e 352 sbagliati (tutti Umidita' + Δ
Temp., velocita' finale 1 invece di 0), su ad45ef2 672 giusti.

## Giro 22 (23-12-2026, g22-d): punto prima2 della Classe Q (DQ5), nessuna domanda nuova

Punto nuovo `prima2` (`dominio_q.py`, proposta di g21-q, rapporto par. 6 punto 1): scelta durante A1 da 12 a 8 s prima
del comando d'avvio di A2 (41 istanti a passo 0,1 s), con A2 che parte almeno 18 s dopo il comando d'avvio di A1
(`T2A_PRIMA2`): la Velocita' 0 scelta durante gli Inquinanti fa ripartire la VMC a Velocita' 1 dopo 8 s (A27) prima
dell'avvio di A2, che parte prima della memoria degli 8 s. 7.872 casi (6 coppie x 32 x 41), 25.344 in tutto; i 17.472
casi di prima e i loro scenari non cambiano. Nessuna lettera di decisioni gia' prese cambia e nessuna scelta nuova del
Foglio: i casi prima2 si giudicano con le regole e le domande che c'erano (fase «prima» rispetto ad A2).
Limite del modello corretto (regola `RQ_umid0_prima`, nessun effetto sui casi di prima: campione di g21-q 4.066 casi e
756 casi mirati di g20-q con gli stessi esiti): Umidita' partita da 0 e Velocita' 0 scelta prima dell'allerta sopra, con
il riavvio dell'Umidita' (A21, 4 s dalla lettura) gia' eseguito prima del comando d'avvio dell'allerta sopra: la
Velocita' 0 non e' riportata dall'allerta sopra e la fine di A1 e' quella della sola Umidita' (A21 «RIAVVIO ALLA
VELOCITA' DI AVVIO», a fine Umidita' la velocita' in uso prima, C6/D6 «RIPRISTINO DELLA VELOCITA' IN USO», F6, E6);
QQ1 decide solo se il riavvio cade a ridosso dell'avvio dell'allerta sopra (sui 7.872 casi prima2 QQ1 decide 78 casi
invece di 644, tutti come la proposta; 274 casi la toccano senza decidere).
Conti sul codice b0b7e38 (tutti i 7.872 casi prima2): 7.805 giusti, 67 sbagliati, 0 da decidere; i 67 sono il difetto
DQ5 (Inquinanti CO₂ partiti dalla Velocita' 3, Velocita' 0 dalla finestra Telecomando o dall'App, Δ Temp. sopra: a fine
Inquinanti 1 invece di 0, A27 e decisione 1): VMC 0,5 s finestra Telecomando 21 (24,0-26,0 s), App 21 (24,0-26,0 s);
VMC 3,7 s finestra Telecomando 4 (24,0-24,3 s), App 21 (24,0-26,0 s). Sul ramo v10315/g22-d (correzione di DQ5): 7.872 giusti; i grezzi cambiano solo nei 67 casi.
La classe del difetto va oltre la finestra di prima2: famiglia costruita per DQ5 (g22-d-scratch/fam/dq5e, fuori dal
dominio: CO₂ + Δ Temp., tempi di prima2, scelta da 18,1 a 23,9 s, Velocita' 0 a passo 0,1 s e 1/3/6 a passo 0,5 s,
736 casi valutati con questo modello): sulla base 512 giusti e 224 sbagliati (223 DQ5, Inquinanti dalla Velocita' 3),
sul ramo 735 giusti; resta 1 caso di un difetto diverso (DQ6: Inquinanti partiti da 0, Velocita' 1 dalla finestra
Telecomando subito dopo il comando d'avvio, Δ Temp. sopra: a fine Inquinanti 1 invece di 0; rapporto di g22-d, punto
aperto 1). Per contare la classe intera nel controllo completo la finestra di prima2 andrebbe allargata a 18,0-28,0 s.

## Giro 23 (23-12-2026, g23-m): finestra prima2 allargata (la classe DQ5 intera), due letture della Classe A per A1 appena partita, nessuna domanda nuova

Dominio (`dominio_q.py`, rapporto g22-d par. 11 punto 2): con i tempi di prima2 la Velocita' 0 scelta da 17,9 a 10 s
prima del comando d'avvio di A2 da' DQ5 (Inquinanti CO₂ + Δ Temp.: scelta da 18,1 a 26,0 s), la finestra del giro 22
(±2,0 s intorno a 10 s prima: 24,0-28,0 s) ne contava una parte (67 casi su b0b7e38) e la famiglia dq5e di g22-d il
resto (223 casi, fuori dal dominio). La finestra prima2 va ora da 18,0 a 8,0 s prima del comando d'avvio di A2 (101
istanti, `INI_PRIMA2 = 80`) in tutte e 6 le coppie: comincia al comando d'avvio di A1 nelle 5 coppie con A2 a 18 s da A1
(Inquinanti sotto: 18,0-28,0 s; Umidita' sotto Congelamento, Δ Temp., Inquinanti: 38,0-48,0 s) e 4 s dopo con
Umidita' + Lim. Δ PdR (42,0-52,0 s; il Lim. Δ PdR parte gia' 22 s dopo l'Umidita'). Scelta: una finestra sola invece di
un punto «prima3» (a 16 s, ±2 s: 18,0-22,0 s, con un buco fra 22,1 e 23,9 s o una sottoclasse in piu' sovrapposta):
stessa sottoclasse, stessi tempi del caso, stesso id `|prima2`; gli indici dei 25.344 casi di prima non cambiano (gli
istanti nuovi vengono dopo, `_TOT2`). +11.520 casi (60 x 6 x 32), 19.392 prima2, 36.864 in tutto; GitHub `Q:3`.
Nessuna lettera di `SCELTE` cambia e nessuna domanda nuova (nessun caso «da decidere»). Due limiti del modello corretti
per la parte nuova della finestra, dove la scelta cade con A1 appena partita e A2 non ancora partita (A1 da sola: vale
la lettura del modello della Classe A, `modello.py`):
- **Tasto nello stesso istante del comando d'avvio di A1** (`RQ_avvio1`; A27 N.B. «UNA VELOCITA' SCELTA NEGLI ULTIMI
  SECONDI DI UN'ATTESA VALE ANCHE SE NON E' ANCORA STATA LETTA», Q11 punto 9 di questo file, `R_P9_avvio` della Classe A):
  la velocita' di A1 (Umidita' da 0: la velocita' di avvio; Inquinanti da 0: 1) vale come velocita' in uso, A1 parte con
  la VMC in moto e alla sua fine resta la velocita' del tasto (sola lettura); un'altra velocita' (non la Velocita' 0,
  punto 8) anche come velocita' in uso con l'etichetta Q11 (non decisa). Prima il modello leggeva solo «subito dopo
  l'avvio»: 6 casi `Q|UMID|{CONG,DELTA,CO2}|s0|a6|L{0.5,3.7}|card_u|6|38.0|prima2` (il codice finisce a Notturna)
  erano «sbagliati». Q11 tocca 40 casi e non ne decide nessuno (stessa velocita' finale con le due letture).
- **Velocita' 1 con il comando d'avvio degli Inquinanti partiti da 0 ancora in viaggio** (`RQ_inq_a1_viaggio`; E6 «SE
  DURANTE L'ALLERTA SI CAMBIA VELOCITA'», Q4 punto 6 (b) di questo file, A27 N.B. «UNA VELOCITA' SCELTA MENTRE UN COMANDO
  DELL'AUTOMAZIONE E' ANCORA IN VIAGGIO VERSO LA VMC NON VIENE CANCELLATA: QUANDO IL COMANDO E' ARRIVATO LA SCELTA VIENE
  RIMANDATA»): e' la velocita' dell'allerta, non cambia nulla, a fine Inquinanti 0, come `R_P6_vel1` della Classe A,
  che per gli stessi istanti senza A2 ha solo questa lettura (es. `A|CO2|s0|a2|L3.7|card_u|1|20.0`, giusto sul codice
  0d9aa0f con finale 0). Prima il modello guardava la velocita' della VMC (ancora ferma) e applicava QC6 A (velocita'
  cambiata, a fine Inquinanti 1): QC6 resta per la VMC portata a un'altra velocita' da A2 (ripristino in viaggio dopo
  la fine di A2). Tocca 164 casi (finestra Telecomando 84, App 80).
Nessun effetto sui casi di prima (grezzi rivalutati col modello della base e con questo, esiti uguali caso per caso):
campione di g21-q (4.066, grezzi di g22-r e di g22-d), prima2 di g22-d (7.872 su b0b7e38 e sul ramo g22-d), campione
(3.156), mirati (756) e S1 dopo (672) di g20-q.
Conti sul codice 0d9aa0f, 11.520 casi nuovi: **11.470 giusti, 50 sbagliati, 0 da decidere** (col modello della base
11.464 giusti e 56 sbagliati: 48 da sbagliato a giusto, i 6 di `RQ_avvio1` e i 42 Inquinanti + Congelamento di
`RQ_inq_a1_viaggio`; 42 da giusto a sbagliato, Inquinanti + Δ Temp. di `RQ_inq_a1_viaggio`). I 50 sono tutti DQ6
(Inquinanti CO₂ partiti da 0, Velocita' 1 dalla finestra Telecomando prima che Home Assistant legga la Velocita' 1 del
loro comando d'avvio, Δ Temp. sopra: a fine Inquinanti 1 invece di 0; con il Congelamento sopra e senza allerta sopra
il codice finisce a 0): VMC 0,5 s 10 casi (18,1-19,0 s), VMC 3,7 s 40 casi (18,1-22,0 s). Per domanda
(`conta_domande.py`): QQ1 decide 7 casi, tutti come la proposta (143 la toccano senza decidere); QC6 la toccano 4 casi
senza decidere.
I 7.872 casi prima2 del giro 22 rifatti sul codice 0d9aa0f: **7.872 giusti** (grezzi uguali caso per caso a quelli del
ramo g22-d; 67 diversi da b0b7e38, i 67 DQ5 corretti); QQ1 decide 78 casi, tutti come la proposta (274 senza decidere).
Casi prima2 in tutto (19.392) sul codice 0d9aa0f: 19.342 giusti, 50 sbagliati (DQ6), 0 da decidere. Nei casi di prima
nessuna scelta cade a meno di 5,0 s dal comando d'avvio di A1 (le due regole nuove non vi si applicano).

## Giro 24 (23-12-2026, g24-m): finestra continua della scelta nella Classe Q, domanda QQ5

Dominio (`dominio_q.py`, rapporto g23-c par. 6 e 9: i 13 casi sbagliati di Umidita' + Congelamento con la scelta fra il
comando d'avvio dell'Umidita' e 1,1 s prima del comando del Congelamento erano fuori dal dominio): con i tempi dei punti
di A2 la scelta cade ora a ogni istante di 0,1 s dal comando d'avvio di A1 a 1,0 s dopo il comando di fine di A2 (prima:
solo le finestre di ±1 s intorno ai punti di A2). Gli istanti fra le finestre hanno l'id senza suffisso come i casi dei
punti, gli stessi tempi e le sottoclassi `Q/<A1>+<A2>/tra_<punto>_<punto>` (26); con Umidita' + Lim. Δ PdR, dove i tempi
di prima2 sono quelli dei punti, i 101 istanti prima2 (42,0-52,0 s) restano i casi `|prima2` (nessun doppione). Con i
tempi di prima2 (A2 18 s dopo A1, le altre 5 coppie) la finestra prima2 continua da 7,9 s prima a 1,0 s dopo il comando
d'avvio di A2 (90 istanti, sottoclasse `Q/<A1>+<A2>/prima2_avvio2`, id `|prima2`): il riavvio dopo una Velocita' 0
(Inquinanti 8 s, Umidita' 4 s) e la sua memoria cadono dopo il comando d'avvio di A2 con A1 ferma alla sua velocita'
da almeno 10 s. Dopo il comando d'avvio di A2 la scelta e' di A2 (C6, D6, E6, F6) e gli stessi istanti rispetto ad A2
sono nella finestra continua dei tempi dei punti: non si ripetono con i tempi di prima2 (sarebbero 1.820 istanti, 58.240
casi in piu'). +81.248 casi (2.539 istanti x 32) e +14.400 (450 x 32), 132.512 in tutto; i 36.864 casi di prima (id,
indici e scenari) non cambiano (36.864/36.864 uguali alla base); GitHub `Q:11`.
Nessuna regola nuova per gli istanti fra i punti (si giudicano con le fasi di prima: prima / attesa dell'avvio /
durante / attesa della fine / dopo rispetto ad A2). Una domanda nuova, in `SCELTE` come «proposta consigliata, Vuby non
ha ancora risposto»:
- **QQ5 = A**: Inquinanti partiti da 0 (VMC a 1), Velocita' 1 dalla finestra Telecomando nello stesso istante in cui
  parte il comando del Congelamento (VMC ancora a 1: il tasto arriva alla VMC prima del comando 0). A: e' la velocita'
  in uso, scelta prima del Congelamento: a fine Congelamento torna la Velocita' 1 e a fine Inquinanti Velocita' 0, come
  senza scelta (Q5, punto 7: «UN TASTO DELLA FINESTRA TELECOMANDO PREMUTO PRIMA DEL CONGELAMENTO E' LA VELOCITA' IN USO
  ANCHE SE LA VMC LO ESEGUE DOPO L'INIZIO DELL'ALLERTA»; conferma C1, stesso decimo; Q4 punto 6 «SCEGLIERE VELOCITA' 1
  CON LA VMC GIA' A VELOCITA' 1 ... NON CAMBIA NULLA»; la premessa di QQ2 e' «VMC a 0»). B: e' una scelta durante il
  Congelamento (decisioni 2 e 7: lo stesso istante conta come dopo; C6 «A FINE ALLERTA VA ALLA VELOCITA' SCELTA»): vale
  QQ2 (con QQ2 A a fine Inquinanti resta la Velocita' 1). E' la domanda Q11 (tasto nello stesso istante del comando
  d'avvio, altre velocita': non decisa) per l'allerta sopra con TIMING 0; con le altre velocita' e le altre coppie le due
  letture danno la stessa fine. Proposta A: il codice fa A in tutti i casi in cui la domanda decide.
  Conti: QQ5 tocca e decide 4 casi in tutto il dominio (`Q|CO2|CONG|s0|a2|L0.5/L3.7|card_u|1|24.0`, gia' nei 17.472, e
  `…|36.0|prima2`, nuovi): sul codice 9252a04 tutti e 4 finiscono a 0, come la A (col modello della base erano
  «sbagliati» per QQ2; sullo stesso codice 0,1 s dopo il comando, `…|36.1|prima2`, il codice segue QQ2 A, finale 1).
Conti sul codice 9252a04, 41.952 dei 95.648 casi nuovi rifatti (campione stratificato di 5.952: 6 istanti per
blocco in ognuna delle 31 sottoclassi nuove; poi interi i tratti tra_avvio1_avvio2, prima2_avvio2 e tra_avvio2_durante2
e 768 casi di Inquinanti + Congelamento tra_durante2_fine2): **41.934 giusti, 18 sbagliati, 0 da decidere** (col
modello della base 41.932 e 20: i 2 casi nuovi di QQ5 da sbagliato a giusto). I 18 sono tutti il difetto di g24-u
(rapporto g23-c par. 9: Umidita' partita dalla Velocita' 3, Velocita' 0 con il comando d'avvio dell'Umidita' appena
mandato o in viaggio, Congelamento sopra: a fine Umidita' 3 invece di 0, A21/G7): finestra Telecomando a 38,0 s (VMC 0,5
e 3,7 s) e App da 39,0 a 40,5 s con la VMC 3,7 s (16; i 13 di g23-c arrivavano a 40,0). Gli altri 53.696 casi nuovi
(i tratti durante, memoria, rientro e fine di A2) si vedono nel controllo completo.

## Giro 25 (23-12-2026, g25-q): i 53.696 casi della finestra continua che il giro 24 non aveva rifatto

Rifatti in locale sul codice b169b1d (giri 1-24, simulatore della base) con il dominio e il modello di questa cartella (non
cambiati) i pezzi `resto_12` ... `resto_29` delle liste di g24-m: 53.696 casi dei tratti durante, memoria,
rientro e fine di A2 (tra_durante2_fine2 12.864, tra_durante2_memoria2 27.264, tra_memoria2_rientro2 6.784, tra_rientro2_fine2 6.784). Esiti: **53.696 giusti, 0 sbagliati,
0 da decidere, 0 errori**. Per domanda (conta_domande.py): QQ1 decide 2.203 (come la proposta 2.203, come l'altra lettura 0); QQ2 decide 639 (come la proposta 639, come l'altra lettura 0); QQ3 decide 441 (come la proposta 441, come l'altra lettura 0); QQ4 decide 2.340 (come la proposta 2.340, come l'altra lettura 0); viste senza decidere: QQ1 29, QQ3 623, QQ4 1.384.
Nessuna regola nuova e nessuna domanda nuova: con i 41.952 casi del giro 24 (codice 9252a04) tutti i 95.648 casi nuovi
della finestra continua sono stati rifatti in locale.

## Giro 26 (23-12-2026, g26-d): scelta dall'App nello stesso istante dello scadere dell'attesa dell'avvio, domanda QQ6

Rapporto `g26-d-scratch/rapporto.md` par. 1 (casi aperti di g25-d par. 2:
`Q|UMID|DELTA|s{0,3}|a6|L{0.5,3.7}|press|1|44.0|delta44e`, codice 1, modello 3 o 0).

Sonda con i tempi pieni del simulatore. A 44,0 s l'ordine è:
1. la «Rilettura immediata» allo scadere (passo s0097) legge ancora la velocità vecchia;
2. arriva la Velocità 1 dall'App;
3. la lettura ravvicinata dopo il comando dell'Umidità delle 38,0 s (passo s0086) legge 1.

Il punto QC5 vede le stesse cose della scelta fatta poco prima dello scadere e letta per la prima volta dalla rilettura
(`…|press|1|47.x`, scadere 48,0 s):
- lo stato 1 con le ore 0,0;
- `ultima_scelta_utente` `00001|−0.05|lettura`;
- le stesse `ultime_letture_velocita`;
- la stessa `qc5_velocita_allo_scadere` / `qc5_letta_allo_scadere`;
- l'ora dello scadere a −0,05.

L'ordine delle due letture dello stesso istante non lascia traccia, quindi il codice non può distinguere (anche le tre
correzioni di g25-d avevano regressioni proprio nei gemelli).

- **QQ6 = C** (proposta, valgono tutte e due, come QC7 C, QC9 B, QF7 C, QF10 B). La classe: scelta `press` fatta
  esattamente allo scadere dell'attesa dell'avvio di A2 con TIMING > 0, letta per la prima volta nello stesso istante
  (`F.lettura < t_c + 0,05`), VMC non già a quella velocità. Le due letture:
  - fase «durante», `QQ6=A/C` (decisioni 2 e 7);
  - fase «attesa dell'avvio», `QQ6=B/C` (A27 N.B. «UNA VELOCITA' SCELTA NEGLI ULTIMI SECONDI DI UN'ATTESA VALE ANCHE SE
    NON E' ANCORA STATA LETTA», C6/D6 velocità in uso).

  Il codice fa B e non cambia: diff del package vuoto.

Conti, su grezzi del codice 1561b0d:
- Dominio Q (132.512): QQ6 può toccare solo i 112 casi con la scelta `press` allo scadere di A2 con TIMING > 0. Sono
  rifatti: 112 giusti col modello della base e del ramo; QQ6 ne tocca 3 e ne decide 0
  (`Q|CO2|DELTA|s0|a2|L3.7|press|{0,3,6}|36.0|prima2`, stessa fine).
- Campione della finestra continua (5.952): 5.952 giusti con tutti e due i modelli; QQ6 0.
- I 18 casi di g24-u: 18 giusti.
- F1 di g25-d (5.184): 5.100 giusti e 84 sbagliati col modello della base, 5.104 giusti e 80 sbagliati col modello del ramo. Cambiano solo i 4 casi a 44,0 s, da sbagliato a giusto, e nessuno passa da giusto a sbagliato. QQ6 tocca 18 casi e ne decide 4, tutti come la proposta: il codice fa B. Gli 80 sbagliati sono quelli di g25-d, con la scelta prima del comando dell'Umidità (37,x s), fuori dal dominio Q.
- F1V (VOC + DELTA, 2.592, nuova): 2.592 giusti con tutti e due i modelli; QQ6 tocca 6 e decide 0.
- La PDR + DELTA non si può costruire: il Δ Temp. vuole l'esterna ≤ −2 °C, e il Lim. Δ PdR vuole allora un'umidità
  interna così bassa (~10 %) che il PdR parte già nella preparazione. È la stessa ragione per cui il dominio Q e la Classe B
  escludono la coppia (`dominio.GRUPPI_B`).

## Giro 26 (23-12-2026, g26-m): prima2 fino alla fine di A2 e scelta nell'attesa dell'avvio di A1

Dominio (rapporto g24-m par. 9 punto 3, rapporto g25-d par. 7 punto 4): con i tempi di prima2 la finestra continua da
t2a + 1,1 s a t2e + 1,0 s (1.820 istanti nelle 5 coppie con i tempi di prima2 diversi: 58.240 casi, id `|prima2`,
sottoclassi `prima2_<punto>` e `prima2_tra_<punto>_<punto>`): la scelta durante A2 con la memoria dell'avvio di A1 gia'
fatta; e la scelta nell'ultimo secondo dell'attesa dell'avvio di A1 (t1a - 1,0 .. t1a - 0,1 s): `attesa1` (tempi
normali, 6 coppie, 1.920 casi) e `prima2_attesa1` (tempi di prima2, 5 coppie, 1.600 casi). 194.272 casi, 106
sottoclassi; i 132.512 di prima invariati (indici, id, scenari).
Modello: regola `RQ_attesa1` (A27 N.B. «UNA VELOCITA' SCELTA NEGLI ULTIMI SECONDI DI UN'ATTESA VALE ANCHE SE NON E'
ANCORA STATA LETTA», «ALLO SCADERE DELL'ATTESA LA VELOCITA' VIENE RILETTA», C7-G13, punto 5): la scelta prima del comando
d'avvio di A1 e' la velocita' in uso all'avvio di A1 (come la Classe A, `modello._con_uso`); una scelta dall'App persa non
cambia nulla; `RQ_attesa1_decimo` (conferma C1, come `R_C1_decimo` della Classe A): un tasto della finestra Telecomando
0,1 s prima del comando d'avvio di A1, con una velocita' diversa da quella di A1, vale anche come scelta subito dopo
l'avvio (132 casi). Nessuna regola nuova dopo il comando d'avvio di A2, nessuna domanda nuova.
Conti sul codice 1561b0d, 45.664 dei 61.760 casi nuovi rifatti (attesa1 e prima2_attesa1 interi; campione stratificato
di 6.144 = 32 sottoclassi x 32 blocchi x 6 istanti; poi interi Inquinanti + Congelamento, Inquinanti + Δ Temp.,
Umidita' + Congelamento, Umidita' + Δ Temp. con la VMC lenta e 2.400 casi di Umidita' + Inquinanti con la VMC lenta):
**45.664 giusti, 0 sbagliati, 0 da decidere, 0 errori**. Col modello della base (senza RQ_attesa1) 45.104 giusti e 560
sbagliati, tutti nell'attesa dell'avvio dell'Umidita' (partita da 0 con la Notturna, da 3 con la Velocita' 0: il codice fa
la velocita' in uso, come la Classe A). Per domanda: QQ1 decide 1.789, QQ2 1.108, QQ3 335, QQ4 1.402, tutti come la
proposta (0 come l'altra lettura); viste senza decidere QQ1 41, QQ2 60, QQ3 469, QQ4 581. Non rifatti 16.096 casi
(Umidita' + Inquinanti 10.784, Umidita' + Δ Temp. con la VMC 0,5 s 5.312): si vedono col controllo completo `Q:16`.

## Decisioni di Vuby del 22-12 e del 23-12-2026 (unione del giro 26)

- 22-12-2026 07:19:36Z, scheda «Approvi le proposte per i 6 punti nuovi del Foglio?»: «Sì, tutte le proposte» = QP A,
  QB11 A, QB12 B, QB7 B, QB5 B, QB9 A.
- 23-12-2026 13:59:42Z, scheda «Approvi tutte le proposte del documento sul Foglio?» (documento delle 39 domande,
  `domande-finali-v5.md`): «Sì, tutte le proposte» = QC1 A, QC2 A, QC3 A, QC4 A, QC5 A, QC6 A, QC7 C, QC8 A, QC9 B;
  QD1 B, QD2 C, QD4 A, QD6 B, QD7 A, QD8 B; QE2 A, QE3 A, QE4 A, QE6 A, QE7 A, QE8 A; QF1 A, QF2 A, QF3 B, QF4 A,
  QF5 B, QF6 B, QF7 C, QF8 C, QF9 A, QF10 B; QG1 B, QG2 B, QG3 A, QG4 A; QQ1-QQ5 A, con le frasi del Foglio del
  documento. In `modello_scelte.SCELTE` lo stato di queste domande e' ora `DECISO_22_12` o `DECISO_23_12` (lettere
  invariate). Resta da decidere solo QD3 (nessun caso, nessuna proposta).
- 23-12-2026 17:14:55Z, scheda «Approvi che nella domanda nuova QQ6 valgano tutte e due le letture?»: «Sì, valgono
  tutte e due» = QQ6 C, con la frase di A27 N.B. di `g26-d-scratch/domanda_QQ6.md` (stato `DECISO_QQ6`).
