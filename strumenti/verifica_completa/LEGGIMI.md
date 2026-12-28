# Controllo completo

Il controllo completo prova **ogni caso** di un dominio esaustivo (ogni allerta, ogni velocità, ogni istante della
scelta a passi di 0,1 s, VMC veloce e lenta...) con il simulatore del repository (Home Assistant vero, integrazione
nativa) e confronta ogni caso con il **modello eseguibile del Foglio Logiche** (`modello.py`, con le decisioni del
proprietario sui punti ambigui). Il risultato non è «non ho trovato errori» ma un conto esatto: quanti casi del
dominio sono giusti, quanti no e perché.

**Regola: zero casi non giusti.** Il controllo è superato solo se tutti i casi di tutte le classi richieste sono
«giusti»: nessuno sbagliato, nessuno da decidere, nessun errore, nessuno mancante, nessuna anomalia nei conti. Un
solo caso diverso fa fallire il controllo (in locale `raccogli.py` esce con 1, su GitHub il job «Somma dei lotti e
riepilogo» è rosso).

| esito | cosa vuol dire | cosa si fa |
|---|---|---|
| giusto | il codice fa quello che il modello prevede, a ogni istante (tolleranze dichiarate nel modello) | niente |
| sbagliato | il codice è diverso dal modello | si corregge il codice (o il modello, se il modello sbaglia, con la cella del Foglio che lo dice) e si rilancia |
| da decidere | il Foglio e le decisioni non danno una sola risposta (il punto è in `decisioni.md`) | decide il proprietario; il modello si aggiorna e si rilancia |
| errore | lo scenario, la valutazione o il processo del caso è andato in errore o oltre il tempo massimo | si guarda il motivo (è un guasto della prova, non un esito) e si rilancia |
| mancante | il caso non è stato eseguito (lotto interrotto, scaduto o senza risultati) | si rilancia il lotto |

## File

| file | cosa fa |
|---|---|
| `dominio.py` | il dominio (lo scrive l'agente «mod»): `CLASSI`, `conta(classe)`, `elenca(classe, da, a)`, `scenario(caso)`, `valuta(caso, grezzo)`; facoltativa `sottoclasse(caso)` |
| `modello.py` | il modello eseguibile del Foglio Logiche, usato da `valuta` |
| `dominio_b.py`, `modello_b.py` | Classe B (due allerte sovrapposte, nessuna scelta, 529.956 casi): dominio e modello del Foglio (punti da decidere QB1-QB12 in `modello_b.DOMANDE`); `dominio.py` passa a loro i casi con id `B|...` |
| `dominio_p.py`, `modello_p.py` | Classe P (punto 10, decisione 10: Velocità 0 nello stesso decimo di un comando del Lim. Δ PdR con gli Inquinanti in corso, 5.306 casi); agganci in `dominio.py` |
| `dominio_c.py`, `modello_c.py` | Classe C (una allerta e due scelte, 624.640 casi del giro 6, più 1.873.920 del tratto CV (velocità delle scelte in 0..7) e 1.561.600 del tratto CS (s0 in {1, 2, 4, Iperventilazione, Notturna}) delle estensioni del 24-12-2026 = 4.060.160): dominio e modello del Foglio (punti da decidere QC1-QC8 in `modello_c.DOMANDE`); agganci in `dominio.py`, dove le classi CV e CS elencano solo i casi nuovi |
| `dominio_d.py`, `modello_d.py` | Classe D (Free Cooling / Free Heating, righe 14-19 e Note 2-3, 400.040 casi): dominio e modello del Foglio (punti da decidere QD1-QD8 in `modello_d.DOMANDE`); agganci in `dominio.py` |
| `dominio_e.py`, `modello_e.py` | Classe E (Calendario, giro 6: 2° Fascia di giovedì 23:55-23:57 o 23:58-23:59 a cavallo della mezzanotte, una allerta che la fascia attraversa all'inizio, alla fine, tutta o per niente, interruttore del Calendario ON/OFF, una scelta intorno ai comandi, spazzata dell'avvio dell'allerta a 0,1 s; 276.768 casi; punti da decidere QE2, QE3, QE4, QE6, QE7 in `modello_e`); agganci in `dominio.py`, orologio della classe con `dominio.orologio` |
| `dominio_f.py`, `modello_f.py` | Classe F (Black-Out, Foglio A23 e A27: VMC OFF-Line per 10/30/60 s a ogni istante di 0,1 s di una allerta, oppure scelta prima del ripristino, 545.664 casi; punti da decidere QF1-QF6 in `modello_f.DOMANDE`); agganci in `dominio.py` |
| `dominio_g.py`, `modello_g.py` | Classe G (interruttori delle funzioni, 433.846 casi: A27 «INTERRUTTORI», A21 N.B., voce 17, «SALVO INQUINANTI»; punti da decidere QG1-QG4 in `modello_g.DOMANDE`); agganci in `dominio.py` |
| `dominio_q.py`, `modello_q.py` | Classe Q (giro 20: due allerte e una scelta durante la seconda, 17.472 casi, più 7.872 del punto prima2 del giro 22, 11.520 della sua finestra allargata nel giro 23, 95.648 della finestra continua del giro 24 e 61.760 del giro 26 (prima2 fino alla fine di A2, attesa dell'avvio di A1) = 194.272, più 72.960 del tratto QA (tutta l'attesa dell'avvio di A1, estensioni del 24-12-2026) = 267.232: la situazione di S1 della simulazione completa; regole cella per cella in `modello_q.REGOLE_Q`, punti da decidere QQ1-QQ6 in `modello_q.DOMANDE`); agganci in `dominio.py`, dove la classe QA elenca solo i casi nuovi |
| `dominio_t4.py` | Classe T4 (26-12-2026, giro «quattro scelte»): i casi della Classe T con una 4ª scelta deterministica (fonte card_u/press, velocità 0/1/3/Notturna, 0,1-8,0 s dopo la 3ª, entro 44,0 s Inquinanti / 60,0 s Umidità), a giri `T4_R0`…`T4_R9` (indice T ≡ r mod 10): 9 giri da 3.276.800 casi e `T4_R9` da 3.272.704, 32.763.904 in tutto; i casi hanno classe `T` (stesso modello con N scelte). Non è esaustiva: la prova di chiusura (tre scelte contro due, quattro contro tre) è falsa, si fanno giri a campione fino a zero casi sbagliati |
| `dominio_c01.py` | Classe C01 (28-12-2026, richiesta di Vuby prima della 10.3.17): come la Classe C (due scelte, stesse allerte, velocità, fonti, VMC 0,5/3,7 s e modello `modello_c.py`) con la prima scelta a ogni 0,1 s da 1 s prima del comando d'avvio a 0,5 s dopo il comando di fine, senza i 29 istanti che sono già punti della Classe C, e la seconda 0,1-8,0 s dopo: 1.731 istanti x 20.480 = 35.450.880 casi (griglia intera 36.044.800); id `C01|...`, casi di classe `C`, sottoclasse `C01/<allerta>/<fase>` |
| `modello_scelte.py` | le scelte sui punti da decidere delle classi B, P (`SCELTE`: QB12, QB7, QB5, QB10, QB11, QB9, QP, QP4) e C-G (QC1-QC8, QD1, QD2, QD4, QD6, QD7, QD8, QE2, QE3, QE4, QE6, QE7, QE8, QF1-QF6, QG1-QG4), in UN posto: lettera scelta, stato («proposta consigliata, Vuby non ha ancora risposto» o «deciso: punto N»), frase del Foglio, opzioni. Cambiare una scelta = cambiare la lettera (vedi `decisioni.md`, giri 5 e 7) |
| `decisioni.md` | storia dei punti da decidere del modello (Q1-Q13) e delle decisioni prese, con la data |
| `dominio_prova.py` | dominio di prova con la stessa interfaccia (classi `PROVA`, `ERRORI`, `RZD`): serve a provare l'infrastruttura |
| `esegui.py` | esegue un lotto di una classe e scrive i risultati del lotto |
| `lancia_locale.py` | in locale, come il workflow: tutti i lotti uno dopo l'altro, poi la somma |
| `raccogli.py` | somma i lotti (cartella locale o artifact di un run di GitHub) e scrive il riepilogo |
| `conta_domande.py` | conti per domanda di `modello_scelte.SCELTE` (giro 11): per ogni caso rivaluta con ogni lettera delle domande che il caso tocca e conta i casi in cui la domanda decide, quanti il codice li fa come la proposta e quanti come l'altra lettura; da grezzi (`--grezzi`) o dai risultati di un controllo completo (`--controllo`, formato di `leggi_registro.py`: solo i non giusti, dai motivi «Qxx scelta ...») |
| `matrice.py` | divide le classi in lotti (job «prepara» del workflow) |
| `comune.py` | formato dei file e conti, comune agli altri |
| `richiesta.json` | cosa lancia il workflow quando cambia (vedi sotto) |
| `../../.github/workflows/verifica_completa.yml` | il workflow di GitHub Actions |

### Interfaccia del dominio

- `CLASSI`: dizionario nome della classe → descrizione;
- `conta(classe)`: numero esatto dei casi della classe, senza generarli tutti;
- `elenca(classe, da=0, a=None)`: iteratore **deterministico** dei casi con indice in `[da, a)`; un caso è un
  dizionario JSON con un `id` unico;
- `scenario(caso)`: lo scenario del simulatore (id, setup, settle, timeline, end; azioni del runner più
  `('ferma', id)` e `('mem', chiave)` del banco degli scenari);
- `valuta(caso, grezzo)`: `dict(esito='giusto'|'sbagliato'|'da_decidere', motivi=[...], istanti_diversi=n)`. Il grezzo
  è quello del banco in modalità lean (campi `snaps`, `log`, `seen`, `events`, `trig`, `raw`, `ip`, `t0`), riletto
  da JSON (liste, non tuple): identico a quello di `/home/user/w/lib/banco.py` per lo stesso scenario;
- sottoclasse di un caso (per i conti): `caso['sottoclasse']`, altrimenti `sottoclasse(caso)` del dominio,
  altrimenti il secondo campo dell'id (`classe|sottoclasse|...`).

### Classe B (due allerte)

Coppie ordinate (A1, A2) di allerte con sensori indipendenti nel simulatore (24), s0 in 0..6, VMC 0,5/3,7 s, Umidità
con le 4 velocità di avvio, A2 oltre soglia a ogni istante della griglia di 0,1 s di A1; id
`B|A1|A2|s<s0>|a<avvio>|L<L>|<istante di A2>` (es. `B|UMID|DELTA|s0|a3|L0.5|45.0`), sottoclasse
`B/<A1>+<A2>/<fase di A2 rispetto ad A1>`. Ogni scenario chiede anche quattro «snap» dei sensori delle allerte (in
mezzo a ogni allerta e 2 s dopo la sua fine): `modello_b.sensori` controlla che il sensore di una allerta non faccia
partire o finire l'altra (motivo `SENS:`). Su GitHub: input `classi` = `B:16` (16 lotti di circa 33.100 casi, circa 26 minuti
ciascuno con 4 processi, misurato sul campione del giro 3) oppure `B:auto` (4 lotti di 132.489 casi).

### Classe C (due scelte)

Una allerta (Congelamento, Δ Temp., Inquinanti CO₂, Lim. Δ PdR, Umidità con avvio Notturna; sensori e durate della
Classe A), s0 in {0, 3}, VMC 0,5/3,7 s, due scelte (card_u/press) con velocità in {0, 1, 3, Notturna}: la prima in 6
punti intorno ai comandi dell'automazione (`dominio_c.punti`: 1 s prima e 0,5 s dopo l'avvio, 6 s dopo l'avvio, 1 s
prima del rientro, 1 s prima e 0,5 s dopo il comando di fine), la seconda a 0,1-8 s dalla prima a passo 0,1 s (nel
punto «durante» fino alla memorizzazione + 4 s: Inquinanti 12 s, Lim. Δ PdR 8 s e 12,1-20 s). id
`C|<allerta>|s<s0>|a<avvio>|L<L>|<f1>|<c1>|<t1>|<f2>|<c2>|<t2>` (es. `C|DELTA|s0|a2|L3.7|card_u|3|14.5|press|0|18.0`),
sottoclasse `C/<allerta>/<punto>`. Il modello (`modello_c.py`) controlla la velocità finale, la velocità 0,05 s prima
del rientro quando le scelte sono finite e le scelte dall'App mai lette (meno della Classe A, che confronta ogni
istante). Fino al 23-12-2026 su GitHub: input `classi` = `C:20` (20 lotti di 31.232 casi) oppure `C:auto` (5 lotti di
circa 125.000).

Estensioni (10.3.15 tre scelte, 24-12-2026): dopo i 624.640 casi del giro 6 (indici e id che non cambiano: `dominio_c._TOT1`)
vengono due tratti nuovi con gli stessi punti, le stesse seconde scelte, gli stessi tempi e lo stesso formato dell'id
(`dominio_c.TRATTI`):

- **CV** (tutte le velocità delle scelte): velocità (c1, c2) in 0..7 (0-4, 5 Iperventilazione, 6 Notturna, 7 Free
  Cool./Heat. della VMC, scelta con le funzioni Free spente come in tutta la Classe C), solo le 48 coppie con almeno
  una velocità fuori da {0, 1, 3, Notturna} (`dominio_c.COPPIE_CV`), s0 in {0, 3}: 2.440 x 2 x 2 x 4 x 48 =
  **1.873.920** casi, indici della Classe C da 624.640 a 2.498.559, sottoclasse `CV/<allerta>/<punto>` (es.
  `C|PDR|s3|a2|L0.5|press|7|32.0|card_u|5|48.1`, `CV/PDR/durante`);
- **CS** (tutte le velocità di partenza): s0 in {1, 2, 4, Iperventilazione, Notturna} (`dominio_c.S0_CS`), velocità
  delle scelte in {0, 1, 3, Notturna}: 2.440 x 5 x 2 x 4 x 16 = **1.561.600** casi, indici da 2.498.560 a 4.060.159,
  sottoclasse `CS/<allerta>/<punto>` (es. `C|DELTA|s4|a2|L3.7|card_u|3|14.5|press|0|18.0`, `CS/DELTA/avvio+`).

La Classe C intera ha **4.060.160** casi (`conta('C')`); le classi `CV` e `CS` del dominio elencano solo i casi nuovi
(indici contati dall'inizio del tratto; `caso['n']` e `indice(id)` restano l'indice nella Classe C, `indice(id,
'CV')` quello nella classe CV). Il modello è lo stesso: le celle C7-G13 hanno lo stesso testo per le velocità 1, 2, 3,
4, Notturna e Iperventilazione (C 0, D 1, E e G la velocità in uso, F 0) e la velocità Free Cool./Heat. con le
funzioni Free spente è la riga 14/17 «[MESE NON PROGRAMMATO]» (Note 2 e 3 «DIVERSAMENTE NON HA EFFETTO»: C14 0, D14 1,
E14 e G14 la velocità Free, F14 0), una velocità come le altre.

### Classe D (Free Cool./Heat.)

VMC in Free (velocità 7 del simulatore) con Free Heating o Free Cooling, mese programmato (P) o no (N), profilo delle
condizioni FF / SS / SF / FS (favorevoli o sfavorevoli prima e dopo l'allerta; con il mese non programmato solo FF e
SS), allerta in {nessuna, Congelamento, Δ Temp., Inquinanti CO₂, Lim. Δ PdR, Umidità con avvio 0 o 2}, VMC 0,5/3,7 s,
nessuna scelta oppure una velocità 0..7 dalla finestra Telecomando o dall'App a ogni istante di 0,1 s da 2 s prima a
4 s dopo ogni comando del Foglio (allerta e Free); id `D|<modo><mese>|<profilo>|<allerta>|a<avvio>|L<L>|<fonte>|<velocità>|<istante>`
(es. `D|HP|SF|CO2|a2|L0.5|card_u|0|57.9`), sottoclasse `D/<modo><mese>/<profilo>/<allerta>/<fase della scelta>`. Il
modello controlla senza scelta la velocità a ogni istante, con una scelta la velocità prima della scelta e la velocità
finale. Su GitHub: `classi` = `D:auto` (3 lotti) oppure `D:14` (14 lotti di circa 28.600 casi).

### Classe E (Calendario)

L'orologio virtuale della Classe E parte alle 23:47 di giovedì 15-01-2026 (`dominio_e.ORA_INIZIO`): ogni caso parte
alle 23:53:01 (avvio, riscaldamento di 300 s, settle, allineamento al minuto) e la mezzanotte è a t = 419 s.
`esegui.py` chiede l'ora d'avvio al dominio (`dominio.orologio(classe)`, None = quella del simulatore) prima di avviare
Home Assistant; `modello_e.valuta` controlla l'ora di t0 (motivo `OROLOGIO`). Fasce programmate con le azioni
`datetime` e `datetime_min` del runner (`setup_t0`, `align_minute`). Id `E|A|ON/OFF|posizione|s<s0>|f<velocità della
fascia>|L<L>|-` o `...|<fonte>|<velocità>|<istante>` (posizioni I, F, D, T, M, N) e `E|A|ON|SI/SF|s<s0>|f<vf>|L<L>|<istante
dell'avvio dell'allerta>` (spazzata); sottoclasse `E/<A>/<ON|OFF>/<posizione>/<finestra della scelta>` o `E/<A>/<SI|SF>`.
Per i casi con una scelta il modello controlla ogni istante prima della scelta e la velocità finale (regola E_SCELTA).
Su GitHub: input `classi` = `E:10` (10 lotti di circa 27.700 casi) oppure `E:auto` (2 lotti).

### Classe F (Black-Out)

Sottoclasse S (272.664 casi): allerta in {nessuna, Congelamento, Δ Temp., Inquinanti CO₂, Lim. Δ PdR, Umidità} con i tempi della Classe A, VMC OFF-Line da ogni istante di 0,1 s della griglia della Classe A per D in {10, 30, 60} s, s0 in 0..6, VMC 0,5/3,7 s, VMC finta che al ritorno si riaccende alla Velocità 1 o alla velocità di prima; id `F|S|<allerta>|s<s0>|L<L>|D<D>|<V1 o R>|<inizio del Black-Out>`. Sottoclasse C (273.000 casi): allerta in corso, Black-Out da 60,0 s per 10 o 60 s, nessuna scelta o velocità 0..6 dalla finestra Telecomando o dall'App a t_ret + {0,5; 2; 5; 10; 20} s e a ogni istante di 0,1 s da t_ret + 35 a t_ret + 46 s (il ripristino misurato è a t_ret + 41,05 s); id `F|C|<allerta>|s<s0>|L<L>|D<D>|V1|<card_u o press>|<velocità>|<istante>` (o `|-`). Sottoclasse per i conti: `F/S/<allerta>/D<D>/<fase del Black-Out>` e `F/C/<allerta>/D<D>/<presto o ripristino>`. Su GitHub: input `classi` = `F:20` (20 lotti di circa 27.300 casi; 0,25 s di CPU per caso misurati in locale, circa 30 minuti per lotto con 4 CPU) oppure `F:auto` (4 lotti).

### Classe G (interruttori)

Interruttore della funzione di una allerta spento a ogni istante di 0,1 s e riacceso 4 s dopo (dominio_g.py,
modello_g.py; giro 6). Allerte con un interruttore che il simulatore fa partire da sole: Inquinanti CO₂, Inquinanti VOC,
Lim. Δ PdR, Umidità (sensori, istanti e durate della Classe A); s0 in 0..6; Umidità con le 4 velocità di avvio; VMC
0,5/3,7 s; nessuna scelta prima, oppure un tasto della finestra Telecomando con la velocità 0..6 6 s dopo il comando
d'avvio (griglia da 0,1 s dopo il tasto). Sottoclasse «SALVO INQUINANTI» (A27): le due allerte della Classe P (SI_IP,
SI_PI), interruttore del Lim. Δ PdR spento a ogni istante da 1 s prima del sensore del PdR a 6 s dopo il suo comando di
fine e riacceso dopo il rientro del PdR. id `G|<A>|s<s0>|a<avvio>|L<L>|<-|c<c>>|<istante>` (es. `G|CO2|s3|a2|L0.5|-|24.3`,
`G|UMID|s0|a3|L3.7|c4|50.1`, `G|SI_PI|s3|a2|L3.7|-|42.0`), sottoclasse `G/<A>/<senza|scelta>/<fase dell'istante>`.
Free Cool./Heat. e Calendario (interruttori e resto del punto 10) restano fuori: servono le classi D ed E. Su GitHub:
input `classi` = `G:15` (15 lotti di circa 28.900 casi; 0,18 s reali per caso con 1 processo misurati sul campione del
giro 6, circa 25 minuti per lotto con 4 processi) oppure `G:auto` (3 lotti di circa 144.600 casi).

### Classe Q (due allerte e una scelta durante la seconda)

Giro 20 (proposta del rapporto g19-s1 par. 5, situazione di S1 della simulazione completa). Una allerta A1 (sotto) e'
in corso, una allerta A2 piu' importante (sopra) parte 6 s dopo il comando d'avvio di A1, impone o tiene la sua
velocita', memorizza la scelta e alla sua fine riporta la velocita' ad A1, che la tratta con le sue regole fino alla
sua fine (A1 rientra 32 s dopo la fine di A2). Coppie (A1, A2) con sensori indipendenti nel simulatore: Umidita' +
{Congelamento, Δ Temp., Inquinanti CO₂, Lim. Δ PdR} e Inquinanti CO₂ + {Congelamento, Δ Temp.} (fuori: Lim. Δ PdR sotto
Congelamento/Δ Temp., stesso sensore; Lim. Δ PdR con gli Inquinanti sopra, QB8 aperta); s0 in {0, 3}; Umidita' con avvio
Notturna; VMC 0,5/3,7 s; una scelta (card_u / press) con velocita' in {0, 1, 3, Notturna} a ogni istante di 0,1 s nelle
finestre di ±1 s intorno ai punti di A2 (`dominio_q.punti`: comando d'avvio, 6 s dopo, rientro - memorizzazione,
rientro, comando di fine; Congelamento: avvio, 6 s dopo, fine). id `Q|<A1>|<A2>|s<s0>|a<avvio>|L<L>|<fonte>|<velocita'>|<istante>`
(es. `Q|UMID|DELTA|s0|a6|L3.7|press|6|54.0`), sottoclasse `Q/<A1>+<A2>/<punto>` (26 dei punti di A2; dal giro 24 anche
i tratti fra i punti, sotto). Il modello (`modello_q.py`)
controlla la velocita' finale, la velocita' 0,05 s prima del rientro di A1 (V1) e di A2 (V2) quando la scelta e' ferma
e le scelte dall'App mai lette (come la Classe C); controlla anche i sensori come la Classe B.

Punto prima2 (giro 22, agente g22-d; DQ5 del giro 21): la scelta cade durante A1, da 12 a 8 s prima del comando d'avvio
di A2 (41 istanti a passo 0,1 s intorno a 10 s prima), e A2 parte piu' tardi, con il comando d'avvio almeno 18 s dopo
quello di A1 (`dominio_q.T2A_PRIMA2`; Lim. Δ PdR gia' 22 s dopo): cosi' una Velocita' 0 scelta durante gli Inquinanti
fa ripartire la VMC a Velocita' 1 (A27; con l'Umidita' partita da 0 alla velocita' di avvio, A21) prima dell'avvio di
A2 e A2 parte prima che la memoria degli 8 s registri la Velocita' 1 del riavvio; con i tempi dei punti di A2 la
finestra cadrebbe prima del comando d'avvio di A1 (Congelamento, Δ Temp.). 7.872 casi (41 x 6 coppie x 32), id con
`|prima2` in fondo (es. `Q|CO2|DELTA|s3|a2|L0.5|press|0|26.0|prima2`), indici dopo i 17.472 dei punti di A2, 6
sottoclassi `Q/<A1>+<A2>/prima2` (32 in tutto); il modello e' lo stesso (fase «prima» rispetto ad A2).

Finestra prima2 allargata (giro 23, agente g23-m; rapporto g22-d par. 11 punto 2): con i tempi di prima2 la Velocita' 0
scelta da 17,9 a 10 s prima del comando d'avvio di A2 da' DQ5 (Inquinanti CO₂ + Δ Temp.: scelta da 18,1 a 26,0 s) e la
finestra di ±2,0 s (24,0-28,0 s) ne contava solo una parte. Ora la finestra va da 18,0 a 8,0 s prima del comando
d'avvio di A2 (101 istanti; `dominio_q.INI_PRIMA2`, `dominio_q.istanti_prima2`): comincia al comando d'avvio di A1 in
5 coppie (Inquinanti CO₂ sotto: 18,0-28,0 s; Umidita' sotto Congelamento, Δ Temp., Inquinanti CO₂: 38,0-48,0 s) e 4 s
dopo con Umidita' + Lim. Δ PdR (42,0-52,0 s). Gli istanti nuovi (60 per blocco) hanno lo stesso id con `|prima2`, la
stessa sottoclasse e gli stessi tempi del caso; i loro indici vengono dopo i 25.344 del giro 22 (gli indici di prima non
cambiano). 11.520 casi in piu' (60 x 6 coppie x 32), 19.392 casi prima2. Un tasto della finestra Telecomando nello
stesso istante del comando d'avvio di A1 si legge come nella Classe A (regola `RQ_avvio1`: punto 9 e Q11 di
`decisioni.md`), e cosi' la Velocita' 1 scelta con il comando d'avvio degli Inquinanti partiti da 0 ancora in viaggio
(regola `RQ_inq_a1_viaggio`: non cambia nulla, come `R_P6_vel1` della Classe A; non QC6). 36.864 casi fino al giro 23.

Finestra continua (giro 24, agente g24-m; rapporto g23-c par. 6 e 9: i 13 casi sbagliati di Umidita' + Congelamento con
la scelta poco dopo il comando d'avvio dell'Umidita' erano fuori dal dominio): con i tempi dei punti di A2 la scelta cade
ora a ogni istante di 0,1 s dal comando d'avvio di A1 fino a 1,0 s dopo il comando di fine di A2 (`dominio_q.FINE_CONT`,
`dominio_q.istanti_continui`). Gli istanti fra le finestre dei punti (2.539 per blocco di 32, `dominio_q._istanti_continui`)
hanno l'id senza suffisso come i casi dei punti e i tempi del caso; sottoclassi `Q/<A1>+<A2>/tra_<punto>_<punto>`
(`tra_avvio1_avvio2` dal comando d'avvio di A1 alla finestra di avvio2, `tra_avvio2_durante2`, `tra_durante2_memoria2`
o `tra_durante2_fine2` per il Congelamento, `tra_memoria2_rientro2`, `tra_rientro2_fine2`: 26). Con Umidita' + Lim. Δ
PdR i tempi di prima2 sono quelli dei punti: i 101 istanti prima2 (42,0-52,0 s) restano i casi con `|prima2` e non si
ripetono. Con i tempi di prima2 (le altre 5 coppie) la finestra prima2 continua da 7,9 s prima a 1,0 s dopo il comando
d'avvio di A2 (90 istanti, `dominio_q.FIN_PRIMA2_AVVIO2`, `dominio_q._istanti_prima2_avvio2`; id con `|prima2`,
sottoclasse `Q/<A1>+<A2>/prima2_avvio2`): il riavvio dopo una Velocita' 0 (Inquinanti 8 s, Umidita' 4 s) e la sua
memoria cadono dopo il comando d'avvio di A2 con A1 ferma alla sua velocita' da almeno 10 s; dopo il comando d'avvio di
A2 la scelta e' di A2 e gli stessi istanti rispetto ad A2 sono nella finestra continua dei tempi dei punti. Gli indici
dei 36.864 casi di prima non cambiano (`_TOT3`); dopo vengono gli 81.248 della finestra continua (`_TOT4` = 118.112) e
i 14.400 di prima2_avvio2. Totale **132.512** casi, 63 sottoclassi. Su GitHub: input `classi` = `Q:11` (undici lotti
di 12.046-12.047 casi, circa 21-24 minuti ciascuno con 4 processi come i lotti di 12.288 del giro 23; `Q:1` = un lotto di
132.512 casi, circa 4 ore: troppo vicino alla scadenza del lotto); controllo completo di tutte le classi:
`A:40,B:16,C:20,D:14,E:10,F:20,G:15,P:1,Q:11` (147 lotti). Giro 23: `Q:3` (tre lotti di 12.288 casi; 0,41-0,43 s di CPU
per caso misurati in locale con 1 processo su due pezzi di 60 casi, Umidita' + Lim. Δ PdR e Inquinanti CO₂ + Δ Temp.,
giro 20).

Giro 26 (agente g26-m; rapporto g24-m par. 9 punto 3, rapporto g25-d par. 7 punto 4): con i tempi di prima2 la finestra
continua anche dopo il comando d'avvio di A2, da t2a + 1,1 s a t2e + 1,0 s (`dominio_q._istanti_prima2_fine2`: 1.820
istanti nelle 5 coppie con i tempi di prima2 diversi, 58.240 casi, id con `|prima2`, sottoclassi
`Q/<A1>+<A2>/prima2_<punto>` nelle finestre di ±1 s dei punti di A2 e `Q/<A1>+<A2>/prima2_tra_<punto>_<punto>` fra le
finestre): la scelta durante A2 con la memoria dell'avvio di A1 gia' fatta all'avvio di A2. E la scelta nell'ultimo
secondo dell'attesa dell'avvio di A1 (t1a - 1,0 .. t1a - 0,1 s, `dominio_q.ATTESA1`, `dominio_q._istanti_attesa1`), con i
tempi normali (`Q/<A1>+<A2>/attesa1`, 6 coppie, 1.920 casi) e con quelli di prima2 (`Q/<A1>+<A2>/prima2_attesa1`, 5
coppie, 1.600 casi): il modello la legge come la Classe A, velocita' in uso all'avvio di A1 (regola `RQ_attesa1`). Gli
indici dei 132.512 casi di prima non cambiano (`_TOT5`); totale **194.272** casi, 106 sottoclassi. Su GitHub: input
`classi` = `Q:16` (sedici lotti di 12.142 casi, come i lotti di 12.046-12.047 del giro 24); controllo completo di
tutte le classi: `A:40,B:16,C:20,D:14,E:10,F:20,G:15,P:1,Q:16` (152 lotti).

Estensione QA (10.3.15 tre scelte, 24-12-2026): tutta l'attesa dell'avvio di A1. La scelta a ogni istante di 0,1 s da
t1_on - 1,0 s (1 s prima che il sensore di A1 vada oltre soglia) a t1a - 1,1 s (`dominio_q._istanti_qa`; gli ultimi 10
istanti, t1a - 1,0 .. t1a - 0,1 s, sono già i punti attesa1 / prima2_attesa1 del giro 26): Umidità sotto 280 istanti
(9,0-36,9 s), Inquinanti CO₂ sotto 80 (9,0-16,9 s); con i tempi normali (6 coppie, id senza suffisso) e con quelli di
prima2 (le 5 coppie di `_istanti_attesa1(tardi=True)`, id con `|prima2`); 32 combinazioni per coppia (s0, VMC, fonte,
velocità). Conto: (4 x 280 + 2 x 80 + 3 x 280 + 2 x 80) x 32 = 2.280 x 32 = **72.960** casi, indici della Classe Q da
194.272 (`_TOT8`: gli indici e gli id dei casi di prima non cambiano) a 267.231 (prima i 40.960 con i tempi normali,
`_TOT9` = 235.232, poi i 32.000 con quelli di prima2). Sottoclassi `QA/<A1>+<A2>/prima1` (prima del sensore di A1),
`QA/<A1>+<A2>/attesa1_resto` (dal sensore a t1a - 1,1 s) e, con i tempi di prima2, `QA/<A1>+<A2>/prima2_prima1` e
`QA/<A1>+<A2>/prima2_attesa1_resto` (22 in tutto, es. `Q|UMID|DELTA|s3|a6|L0.5|press|0|20.0` in
`QA/UMID+DELTA/attesa1_resto`). Il modello è lo stesso del punto attesa1 (regola `RQ_attesa1`: la scelta è la
velocità in uso all'avvio di A1, A27 N.B., A21, E7-E13, G7-G13). La Classe Q intera ha **267.232** casi
(`conta('Q')`, 128 sottoclassi); la classe `QA` del dominio elenca solo i casi nuovi (indici dall'inizio del tratto,
`indice(id, 'QA')`).

Su GitHub dopo le estensioni (il workflow accetta al massimo 256 lotti in una matrice, `matrice.MAX_LOTTI`):

- Classe C intera: `C:65` (65 lotti di 62.464 casi: i lotti 0-9 sono i 624.640 casi del giro 6, 10-39 il tratto CV,
  40-64 il tratto CS) oppure `C:130` (130 lotti di 31.232 casi, gli stessi intervalli di `C:20` nei lotti 0-19);
- solo i casi nuovi: `CV:30,CS:25,QA:6` (61 lotti: CV e CS 62.464 casi per lotto, gli stessi casi dei lotti 10-64 di
  `C:65`; QA 12.160) oppure `CV:60,CS:50` (31.232 casi per lotto, gli stessi casi dei lotti 20-129 di `C:130`);
- Classe Q intera: `Q:22` (12.146-12.147 casi per lotto, come i lotti di `Q:16` del giro 26);
- controllo completo di tutte le classi: `A:40,B:16,C:65,D:14,E:10,F:20,G:15,P:1,Q:22` = 203 lotti, **7.822.512** casi
  (4.314.032 di prima + 3.508.480 delle estensioni; con `C:130` sarebbero 268 lotti, troppi per una matrice).

### Scelte sui punti da decidere (giro 5)

Le domande della Classe B e della Classe P con una scelta (`modello_scelte.SCELTE`) non danno più «da decidere»:
un'alternativa della lettura scelta vale come la lettura principale (giusto); un'alternativa della lettura non scelta,
o la vecchia lettura principale quando la scelta è l'altra (QB7, QB5), non è più accettata: se il codice segue solo
lei il caso è «sbagliato» e il primo motivo nomina la scelta (`QB11 scelta A (proposta consigliata, Vuby non ha ancora
risposto): il codice segue la lettura B (...)`), così il riepilogo li raggruppa per domanda. QB10 e QP4 (decisi,
punti 3 e 2) allargano quello che il modello accetta: la vecchia lettura resta ammessa. Le domande senza scelta (QB1,
QB2, QB3, QB4, QB6, QB8) restano «da decidere». Se Vuby sceglie un'altra opzione si cambia la lettera in `SCELTE` e si
rilancia il controllo.

### Scelte sui punti da decidere delle classi C-G (giro 7)

Anche i modelli C-G passano le etichette da `modello_scelte.giudica` (proposte consigliate dei rapporti del giro 6,
Vuby non ha ancora risposto; tabella e conti in `decisioni.md`, giro 7): un'alternativa della lettera scelta è
giusta, una della lettera non scelta dà «sbagliato» con il motivo della scelta (`QE7 scelta A (...): il codice segue
la lettura B (...)`). La lettura principale nella situazione della domanda porta un'etichetta di lettura
`'<domanda>=<lettere>'` (es. `QD1=A`, `QE4=A/C`): così anche le scelte diverse dalla vecchia principale (QD1 = B,
QD2 = C, QD6 = B, QE4 = C, QE6 = B, QF1 = B, QF2 = B, QF4 = B, QG1 = B) sono una riga. Restano «da decidere» QD3 e QD4
(nessun caso, nessuna proposta). QE6 è divisa in QE6 (scelta dall'App letta da Home Assistant solo dopo la fine
dell'allerta) e QE8 (scelta conosciuta durante l'allerta).

## Come si lancia in locale

Serve il Python di Home Assistant dei test (Python 3.14, `homeassistant==2026.11.2` e il suo frontend, come in
`requirements_test.txt`; qui `/home/user/venv/bin/python`) e Linux (un processo figlio per caso, `os.fork`).

Un lotto (lotto `i` di `N`, da 0 a N-1: gli indici `[n*i//N, n*(i+1)//N)` della classe):

    python strumenti/verifica_completa/esegui.py --classe A --lotto 0 --lotti 40 --uscita risultati/lotto-A-0 \
        [--processi 1] [--dominio dominio] [--cfg <configurazione nativa4 già pronta>] [--limite K]

- la configurazione di Home Assistant si costruisce dal repository in una cartella temporanea (circa 3 s;
  `build_config.py` e `varianti.nativa4.prepara_configurazione`), poi Home Assistant si avvia e si scalda una volta
  (circa 5 s) e ogni caso gira in un processo figlio; con `--cfg` si usa una copia di una configurazione già pronta
  (attenzione: contiene una copia dell'integrazione, va rifatta dopo ogni modifica del codice);
- **ripresa**: rilanciato con gli stessi argomenti salta i casi già fatti (`fatti.tsv`); se nella cartella c'è un
  altro lotto o il dominio è cambiato (impronta dei casi diversa) si ferma: altra cartella o `--ricomincia`;
- **interruzione**: Ctrl-C o SIGTERM fermano i casi in corso e scrivono i conti (i casi non fatti restano
  mancanti); un `kill -9` perde al massimo i casi in corso (una riga scritta a metà si toglie alla ripresa);
- **guasti**: uno scenario o una valutazione che va in errore, un processo figlio che muore o che supera
  `--timeout-caso` (180 s reali) è un «errore» e il lotto continua;
- `--scadenza S`: dopo S secondi reali nessun caso nuovo (su GitHub tiene il lotto sotto le 6 ore);
- codice di uscita: 0 lotto completo (ogni caso ha un esito, giusto o no), 3 incompleto, 2 argomenti o dominio
  sbagliati, 1 simulatore non avviato.

Tutti i lotti, come il workflow (ognuno riprendibile), e la somma:

    python strumenti/verifica_completa/lancia_locale.py --uscita risultati --classi A:40 --processi 1

Solo la somma di lotti già fatti (anche parziali: i casi non fatti contano come mancanti):

    python strumenti/verifica_completa/raccogli.py --cartella risultati [--matrice risultati/matrice/matrice.json]

Sulla macchina condivisa degli agenti: `nice -n 5` e `--processi 1` (al massimo 2 per pochi minuti).

## Come si lancia su GitHub

Il workflow «Controllo completo» (`.github/workflows/verifica_completa.yml`) parte in due modi, mai sugli altri push:

1. **a mano**: Actions → Controllo completo → Run workflow, con gli input `classi` (es. `A:40` o `A:auto,B:10`),
   `dominio`, `processi`, `limite`; gli input vuoti prendono i valori di `richiesta.json`. Il pulsante c'è solo
   quando il workflow è nel ramo principale;
2. **con un push che cambia `strumenti/verifica_completa/richiesta.json`**, su qualsiasi ramo (così si lancia anche
   da un ramo non ancora unito): si cambia il file, si fa il commit e il push. Con `"classi": {}` il workflow non
   lancia niente.

`richiesta.json`: `dominio` (modulo), `classi` (`{"A": 40}` o `{"A": "auto"}`: con `auto` i lotti sono
`ceil(conta / casi_per_lotto)`), `casi_per_lotto` (150.000: circa 2-3 ore per lotto, vedi le velocità sotto),
`processi` (0 = tutte le CPU del runner), `timeout_caso_s` (180), `scadenza_s` (18.900 = 5 ore e 15 minuti, sotto il
limite del job di 345 minuti), `limite` (solo i primi K casi di ogni lotto, per provare il workflow: gli altri
restano mancanti, quindi i lotti sono rossi e il verdetto è «NON SUPERATO»). Per provare il
workflow senza il dominio vero: `"dominio": "dominio_prova", "classi": {"PROVA": 2, "ERRORI": 1}, "timeout_caso_s": 20`
(il lotto ERRORI ha apposta 8 casi non giusti: il verdetto finale deve essere rosso con 1 giusto, 1 sbagliato,
1 da decidere e 6 errori).

Cosa fa:

1. **Matrice dei lotti** (`matrice.py`): legge `richiesta.json` e gli input, controlla i nomi, chiede `conta` al
   dominio (se si importa senza Home Assistant), scrive la matrice (al massimo 256 lotti) e l'artifact `matrice`;
2. **Lotto X i di N**: un job per lotto, al massimo 20 insieme (`max-parallel`), ognuno con Python 3.14,
   `homeassistant==2026.11.2` e il frontend come i test (cache di pip), `esegui.py` con tutte le CPU del runner;
   l'artifact `lotto-<classe>-<i>` arriva anche se il lotto si ferma (scadenza o errore). Il job è rosso solo se il
   lotto non è completo (codice 3) o il simulatore non parte;
3. **Somma dei lotti e riepilogo** (`raccogli.py`): scarica gli artifact dei lotti, somma i conti per classe e
   sottoclasse con i controlli di esattezza (intervalli dei lotti che coprono la classe, stesso totale, conti
   ricontati da `fatti.tsv`), scrive il riepilogo nella pagina del run (Summary) e l'artifact `riepilogo`, e
   **fallisce se c'è anche un solo caso non giusto o mancante** o un'anomalia nei conti.

Gli artifact restano 30 giorni (il riepilogo 90). Permessi del workflow: solo `contents: read`.

## Come si leggono i risultati

- Pagina del run (Summary): esito («TUTTI I CASI GIUSTI» o «NON SUPERATO»), conti per classe, anomalie, casi non
  giusti raggruppati per motivo (numeri del motivo sostituiti da `#`) con un esempio per gruppo, sottoclassi con casi
  non giusti;
- artifact `riepilogo`: `riepilogo.md` (completo, anche i conti di tutte le sottoclassi e i tempi di ogni lotto),
  `riepilogo.json`, `non_giusti.jsonl` (tutti i casi non giusti con classe, lotto, indice, id, motivi);
- se la rete non raggiunge lo storage degli artifact (download rifiutato): il job «Somma dei lotti e riepilogo»
  stampa anche un archivio dei risultati (esiti dei non giusti, conti dei lotti, riepilogo) nel suo registro, e per
  un run già finito c'è il workflow «Stampa i risultati di un controllo completo» (`stampa_risultati.yml`, input
  `run_id`, oppure un push che cambia `stampa_run.txt` con l'id del run); si rilegge con `python strumenti/verifica_completa/leggi_registro.py --run <id del run> --uscita <cartella>`;
- da qui, dopo un run: `python strumenti/verifica_completa/raccogli.py --run <id del run>` scarica con `gh api` gli
  artifact (`lotto-*` e `matrice`; quelli già scaricati si saltano) in `run-<id>/` e scrive lo stesso riepilogo;
- un lotto (`lotto-<classe>-<i>/`): `conti.json` (conti del lotto, per sottoclasse, tempi, commit), `esiti.jsonl`
  (solo i non giusti), `grezzi_non_giusti.jsonl.gz` (il grezzo del simulatore dei non giusti: al massimo 2.000 per
  lotto e 50 per gruppo di motivo; `grezzi_omessi` in `conti.json`), `fatti.tsv` (un esito per caso),
  `stato.json`. Per rivedere un caso: `scenario(caso)` del dominio col banco degli scenari, o il suo grezzo.
- conti per domanda (giro 12): nel processo figlio, dopo la valutazione, `esegui.py` rivaluta OGNI caso (giusto o no)
  con ogni lettera delle domande di `modello_scelte.SCELTE` che il modello ha toccato (`conta_domande.altre_lettere`) e
  scrive la riga compatta in `domande.tsv` (`indice<TAB>QC4=p QC5=a:B QB5=v`: `p` come la proposta, `p:X` giusto
  anche con X, `a:X` come l'altra lettura X, `n` nessuna lettera giusta, `v` vista, stesso esito con ogni lettera) e le
  somme in `conti.json` (`domande`, `domande_casi`, `domande_scelte`, `domande_esempi`), che è nell'archivio stampato
  nel registro del job; a fine lotto una riga `domande: QC4 56/56/0/0/19, ...` (decide/proposta/altra/nessuna/vista)
  nel registro del lotto. `raccogli.py` le somma per classe (`riepilogo.json`, tabella «Conti per domanda» del
  riepilogo), `leggi_registro.py` stampa la somma dopo aver estratto l'archivio e
  `python strumenti/verifica_completa/conta_domande.py --controllo <cartella>` dà la tabella intera (per classe, con
  gli esempi). `--senza-domande` li toglie.

## Velocità e dimensionamento

Misure del 16-12-2026 sulla macchina degli agenti (4 CPU Xeon 2,3 GHz condivise con altri giri, carico medio
7-15): il tempo reale dipende dal carico, i secondi di CPU per caso molto meno.

| casi | durata virtuale | CPU per caso | casi/s misurati |
|---|---|---:|---|
| `dominio_prova` PROVA (1.960, nessuna allerta) | 50 s | 0,056-0,059 s | 6,0-7,0 con 1 processo |
| `dominio_prova` RZD (6.000, una allerta e una scelta) | 93 s in media | 0,155-0,165 s | 3,2-3,8 con 1 processo, 2,7 con 2 (carico 11-13) |
| Classe A del dominio (400 casi in 8 punti della classe) | 49-133 s | 0,132 s in media (0,05-0,19) | 2,5 con 1 processo (carico 12-15) |

Conti per domanda (giro 12, misure del 22-12-2026, 60 casi per lotto con 1 processo, carico 9-14): `domande_media_s`
in `conti.json` = tempo della rivalutazione con le altre lettere per caso: Classe F 0,0014 s (con la memoria delle
alternative di `modello_f.valuta`; senza era 0,072 s, +12-15 % del lotto), Classe D 0,025 s (circa +5 %), Classe C
0,00003 s; la CPU per caso con e senza i conti resta nel rumore del carico (F 0,360 s con, 0,398 s senza).

Estensioni (misure del 24-12-2026, campioni sparsi con il dominio di campione del giro «estensioni», un caso ogni K su
tutta la classe, `nice -n 5`, 2 processi, carico 1-2): CV 3.057 casi (un caso ogni 613) in 393 s, 7,77 casi/s, 0,256 s
di CPU per caso; CS 2.021 casi (uno ogni 773) in 230 s, 8,77 casi/s, 0,227 s; QA 18.240 casi (uno ogni 4) in 2.896 s,
6,09-6,64 casi/s, 0,30-0,33 s. Tutti giusti.

Più l'avvio di ogni lotto: configurazione 2-4 s, avvio e riscaldamento di Home Assistant 5-9 s (su GitHub anche
l'installazione dei pacchetti, 1-3 minuti con la cache di pip).

Stima (da confermare con il primo run: `conti.json` di ogni lotto scrive casi/s e CPU per caso): con 4 CPU libere
un lotto fa circa 4 / (CPU per caso) casi al secondo, cioè 25-30 casi/s con la Classe A; su GitHub (4 CPU per
runner nei repository pubblici, 2 nei privati) 20 lotti insieme fanno 500-600 casi/s, cioè 1.000.000 di casi in
30-40 minuti più l'installazione. In locale, sulla macchina condivisa con 1 processo (2,5-3,8 casi/s), 1.000.000
di casi sono 3-4,5 giorni; con 4 CPU libere circa 10 ore.

Lotti: la Classe A (1.303.540 casi) con `"A": 20` sono 20 lotti di 65.177 casi (circa 35-55 minuti ciascuno, tutti
insieme); con `"auto"` e `casi_per_lotto` 150.000 sono 9 lotti di circa 145.000 casi (1,3-2 ore ciascuno). Oltre 20
lotti i job aspettano il loro turno; ogni lotto deve stare sotto `scadenza_s` (5 ore e 15 minuti).
