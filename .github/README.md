<p align="center">
  <a href="https://github.com/DanRobo76/VMC-HELTY-FLOW-MASTER/raw/main/Video/VMC_MASTER_promo_IT.mp4">
    <img src="https://raw.githubusercontent.com/DanRobo76/VMC-HELTY-FLOW-MASTER/main/Video/anteprima_scene_IT.webp?v=20261208" alt="Video di presentazione di VMC MASTER (2 minuti e 1 secondo)" width="100%">
  </a>
  <br>
  <sub>Video di presentazione · 2 minuti e 1 secondo · clicca per scaricarlo</sub>
</p>

---

<p align="center">
  <strong>Scegli la lingua / Choose your language:</strong>
</p>

<details>
  <summary>🇮🇹 <strong>ITALIANO (Clicca per espandere)</strong></summary>

<h1 align="center">
  VMC MASTER
  <a href="https://www.home-assistant.io/" target="_blank">
    <img src="https://user-images.githubusercontent.com/102819027/233830183-9c55677d-b6a1-4153-8d3c-219394ec8720.png" alt="Home Assistant" width="80">
  </a>
  <a href="https://www.heltyair.com/prodotti/vmc-a-parete/flow-plus/" target="_blank">
    <img src="https://user-images.githubusercontent.com/102819027/233830311-1a5e8923-b991-46b1-84b0-f72198d5055d.png" alt="Helty Flow" width="60">
  </a>
</h1>

<p align="center">
  <strong>La tua ventilazione meccanica controllata in Home Assistant.</strong><br>
  Integrazione per VMC Helty Flow Plus / Elite.
</p>

<p align="center">
  Hai già provato <strong><a href="https://github.com/DanRobo76/Aspiratore">ASPIRATORE MASTER</a></strong>?
</p>

---
<details>
<summary><strong>Perché VMC MASTER</strong></summary>

<sub>**VMC MASTER** è un'integrazione per Home Assistant progettata per la gestione delle VMC **Helty Flow Plus / Elite** (le stesse che si comandano con l'App Air Guard). L'App funziona solo con il telefono collegato al Wi-Fi di casa; con Home Assistant la VMC si comanda in casa e anche da fuori casa.</sub>
<br>
<sub>Non è un semplice telecomando, ma una logica evoluta che confronta in continuo le condizioni interne ed esterne (temperatura, umidità, punto di rugiada, inquinanti) e decide se e a quale velocità far funzionare la VMC, con priorità precise tra le allerte e la ripresa automatica della velocità impostata.</sub>
</details>

<details>
<summary><strong>Cosa lo rende diverso</strong></summary>

| <sub>Funzione</sub> | <sub>Vantaggio</sub> |
|---|---|
| <sub>**Installazione dal Marketplace**</sub> | <sub>Nessun file da copiare e nessuna riga da aggiungere a `configuration.yaml`; gli aggiornamenti arrivano dal Marketplace</sub> |
| <sub>**Logiche con priorità**</sub> | <sub>Congelamento, Δ temperatura, inquinanti, punto di rugiada, Free Cooling / Free Heating, umidità e black-out gestiti in un ordine preciso, con ripresa automatica</sub> |
| <sub>**Controllo del punto di rugiada**</sub> | <sub>La VMC si arresta quando porterebbe in casa umidità dall'esterno</sub> |
| <sub>**Free Cooling / Free Heating**</sub> | <sub>Nessun raffrescamento o riscaldamento indesiderato nei mesi programmati; aria calda o fresca gratuita quando conviene</sub> |
| <sub>**Qualità dell'aria**</sub> | <sub>Avvio e arresto in funzione di CO₂ e VOC (sensori della VMC Flow Elite; CO₂ anche da un'entità di Home Assistant)</sub> |
| <sub>**Controllo dell'umidità interna**</sub> | <sub>Avvio automatico alla velocità programmata, anche con aria secca (≤ 35%), e ritorno alla velocità memorizzata</sub> |
| <sub>**Calendario**</sub> | <sub>2 fasce orarie per ogni giorno della settimana e 2 fasce mensili</sub> |
| <sub>**Selezione dinamica delle entità**</sub> | <sub>Sensori di Home Assistant e servizi meteo al posto dei sensori della VMC, con offset</sub> |
| <sub>**Intestazione animata**</sub> | <sub>Il flusso d'aria scorre in funzione della portata e il colore del LED indica lo stato: verde normale, giallo allerta (che respira a VMC ferma con Avvisi presenti), azzurro umidità, rosso inquinanti, viola OFF-Line, ripristino dopo un Black-Out o Comando non eseguito nel Calendario; le scritte «Alert», «Alert Δ Temp.» e «Alert Free» sotto i tasti spenti avvisano, prima di avviare la VMC, che un'allerta la bloccherebbe o la ridurrebbe [Pannello Informazioni → voce 22]</sub> |
| <sub>**Avvisi e notifiche**</sub> | <sub>Su dispositivo mobile e tramite Media Player</sub> |
| <sub>**Più VMC**</sub> | <sub>Ogni VMC si aggiunge da *Dispositivi e servizi*: per una VMC già in rete basta l'IP</sub> |
| <sub>**Prima installazione**</sub> | <sub>Collegamento della VMC nuova al Wi-Fi di casa direttamente da Home Assistant, senza l'App Air Guard, che poi resta comunque utilizzabile</sub> |
</details>

<details>
<summary><strong>Funzionalità complete</strong></summary>

- <sub>Indicatore Andamento Rischio Muffa, dalle medie di temperatura e umidità interne di 4, 8 e 12 Settimane: nei primi giorni sono calcolate sui soli giorni disponibili (il riquadro «Rischio Muffa: Status Medie» mostra a che punto sono e sparisce quando sono complete tutte e tre), poi diventano mobili e usano sempre gli ultimi 28, 56 e 84 giorni.</sub>
- <sub>Indicatore che converte il punto di rugiada (TPdR) in una classificazione qualitativa del comfort igrometrico all'interno dell'ambiente.</sub>
- <sub>Visualizza in tempo reale: il numero totale di ricambi d'aria effettuati nella giornata, il volume totale di aria scambiata (m³) e il tempo rimanente prima del prossimo ricambio completo; il grafico dei due totali mostra anche i giorni passati, ora per ora [Cliccare su Telecomando].</sub>
- <sub>Mostra in tempo reale il «Tempo Mancante» di ogni attesa dell'integrazione (es. «Annullamento Memoria Free Heating», «Cambio Velocità per Lim. Δ PdR», «Ripristino dopo Black-Out») e la «Velocità Registrata» che verrà ripristinata a fine allerta o dopo un Black-Out, in un riquadro compatto sotto il pannello VMC.</sub>
- <sub>I tempi di attesa sono fissi e non si possono modificare: non compaiono nella scheda.</sub>
- <sub>L'integrazione esegue gli eventi uno alla volta, nell'ordine in cui arrivano: nessun evento interrompe un comando già avviato (zero collisioni: un comando dovuto a un nuovo evento aspetta la fine del giro di conferma del comando già partito e può partire fino a circa 5 secondi dopo il suo tempo); un evento si esegue solo se la sua condizione è ancora vera quando arriva il suo turno (l'apertura di una finestra della scheda solo se è ancora aperta, chiudendo solo le finestre aperte prima, così resta aperta l'ultima toccata; la chiusura solo se è ancora chiusa; lo spegnimento dell'interruttore dell'Umidità solo se è ancora spento); durante un Black-Out i cicli di conferma della velocità si fermano come prima e, se il Black-Out arriva mentre un'allerta sta finendo, o l'allerta finisce durante il Black-Out, al ripristino la VMC torna alla velocità di fine allerta (fino al ripristino le allerte restano ferme); una velocità scelta prima del ripristino resta (tranne una Velocità scelta dall'App o dal telecomando della VMC uguale a quella che la VMC ha già); ogni ciclo di conferma si ferma se l'utente sceglie un'altra velocità (con un'allerta Congelamento, Δ Temp. o Lim. Δ Punto di Rugiada in corso la VMC torna comunque alla velocità dell'allerta; con la Velocità 0 scelta, anche nello stesso istante in cui parte l'allerta (anche con la VMC già in moto), gli Inquinanti ancora presenti riavviano comunque la VMC (anche durante un'allerta Lim. Δ Punto di Rugiada o nell'attesa della sua fine, e anche con un'allerta Umidità in corso) e l'Umidità che l'ha avviata da Velocità 0 la riporta alla velocità di avvio; una Velocità 0 scelta di nuovo con la VMC già ferma, prima del riavvio, non cambia nulla: il riavvio si conta dalla prima Velocità 0); una velocità scelta negli ultimi secondi di un'attesa, prima che Home Assistant la legga, vale come scelta dell'utente (anche negli ultimi secondi di un Congelamento o dopo la sua fine, prima del ripristino: la VMC va alla velocità scelta; anche un tasto della finestra Telecomando premuto durante un'allerta Δ Temp., Lim. Δ Punto di Rugiada, Umidità o CO₂/VOC, partita da qualsiasi velocità (e non ancora memorizzato), o nell'attesa della sua fine che nessuna lettura mostra, perché il telecomando della VMC ha riportato la VMC alla velocità dell'allerta prima della lettura, anche se dall'avvio di Home Assistant la VMC non ha mai cambiato velocità: a fine allerta la VMC va alla velocità del tasto), salvo la velocità dell'allerta scelta nell'attesa della fine di Δ Temp., Lim. Δ Punto di Rugiada e Umidità; una velocità scelta dall'App o dal telecomando della VMC conta da quando è scelta, anche se Home Assistant la legge dopo (a meno di 5 secondi da un tasto della finestra Telecomando, o nello stesso istante in cui scade l'attesa dell'avvio di un'allerta, Home Assistant non può sapere quale scelta è venuta prima e può valere l'una o l'altra; uguale a quella di un comando dell'integrazione mandato prima di un'altra scelta dall'App, può essere presa per l'arrivo di quel comando: può restare la scelta o essere rimandata la scelta di prima); un tasto della finestra Telecomando premuto nello stesso istante in cui parte il ripristino di fine allerta vale invece per tutte le allerte, anche con la velocità dell'allerta; una velocità scelta mentre un comando dell'integrazione è ancora in viaggio verso una VMC lenta viene rimandata quando quel comando è arrivato (con un'allerta Congelamento, Δ Temp. o Lim. Δ Punto di Rugiada in corso, anche se inizia mentre il comando è in viaggio, non viene rimandata: resta memorizzata e la VMC ci va alla fine dell'allerta; se l'allerta finisce prima di memorizzarla, viene rimandata dopo il ripristino di fine allerta); durante una fascia del Calendario si ferma anche se la velocità della VMC non si legge per 32 secondi e riparte appena torna leggibile (vale per i comandi del Calendario e delle allerte); fuori dalle fasce, il ripristino dopo il Black-Out e i comandi dell'Umidità smettono di ripetersi quando arriva l'ora di una fascia con la velocità della VMC non leggibile, così al ritorno della VMC parte la fascia senza il comando vecchio.</sub>
  > <sub>**Nota:** Home Assistant non vede l'App Air Guard né il telecomando della VMC: scopre la loro scelta leggendo la VMC, ogni 5 secondi e, dopo ogni comando dell'integrazione, ogni secondo per 7 secondi. Una velocità scelta da lì mentre un comando è in viaggio verso la VMC va persa solo se dura meno di un secondo o se è la velocità che la VMC ha ancora (es. 0 con la VMC ancora a 0 in attesa del comando) o la stessa velocità di un comando dell'integrazione o di un tasto della finestra Telecomando ancora in viaggio (anche partito dopo la scelta, ma prima che Home Assistant la legga). In quei momenti usare la finestra Telecomando, che Home Assistant vede subito. Non c'è un limite alle velocità scelte di seguito dalla finestra Telecomando, dall'App Air Guard o dal telecomando della VMC: vale sempre l'ultima scelta, con le regole sopra.</sub>
- <sub>Mostra il tempo che manca alla prossima lettura della VMC da parte di Home Assistant: Ping (ogni 10 s), Sensori Ventilazione (ogni 5 s), Sensori Ambientali (ogni 1227 s), Sensori Lan (ogni 57641 s) e Sensore Nome (ogni 43227 s) [Sensori - Selezionati → Timer Lettura Dati VMC]. Sensori Ventilazione legge velocità, LED del pannello, sensori accesi o spenti e portata; Sensori Ambientali legge temperature, umidità, CO₂ e VOC delle sonde della VMC. Il tempo si legge come un timer: «13:38» sono 13 minuti e 38 secondi. Sotto ogni voce c'è da quanto tempo quel conto è ripartito: per Ping e Sensori Ventilazione è l'ultima lettura (appena aperta la finestra, l'apertura), per le altre può essere anche un riallineamento del conto o l'apertura della finestra. Ogni controllo Ping invia 3 ping uno dopo l'altro: per ognuno aspetta la risposta al massimo 1 secondo, poi fa 1 secondo di pausa. Basta una risposta perché la VMC risulti ON-Line, e il controllo dura circa 2 secondi; se nessun ping riceve risposta, OFF-Line compare circa 5 secondi dopo l'inizio del controllo. Il conto alla rovescia del Ping parte dalla fine del controllo precedente: il controllo successivo comincia di solito quando il conto segna circa 2-3 secondi. Se Home Assistant resta fermo (per esempio con la memoria del computer piena) fino alla fine dell'attesa della risposta, o così a lungo da non lasciar finire i 3 ping, si ripete subito solo la lettura o il controllo non riuscito, fino a 3 volte: così un blocco di Home Assistant da solo non rende la VMC OFF-Line e non scrive errori nel registro; con la VMC davvero spenta, OFF-Line e l'errore arrivano dopo la ripetizione.</sub>
- <sub>Nella finestra Telecomando il tasto della velocità attiva è illuminato e quello della velocità da ripristinare è illuminato con l'icona ↺, anche durante un'allerta (le scritte «Alert» compaiono solo sotto i tasti spenti). I tasti Sensori e Led Pannello illuminano lo stato attuale (On oppure Off); con «Verificare Filtro» il tasto «Led Pannello On» mostra l'icona del filtro.</sub>
- <sub>Elenca tutte le VMC installate in una tabella, una colonna per VMC [Pannello Informazioni → voce 21].</sub>
- <sub>Toccando un sensore delle schede «Sensori - Selezionati», «Sensori - Extra» e «Sensori VMC Interni» si apre il grafico della sua cronologia; quando il dato non è disponibile il grafico mostra un buco e non 0. Brevi picchi verso il valore della sonda della VMC a ogni avvio di Home Assistant e dopo un aggiornamento sono normali: l'entità scelta non è ancora pronta e per pochi secondi si usa la sonda della VMC [Pannello Informazioni → voce 15, Nota Entità Scelte non Disponibili].</sub>
- <sub>Avvisa l'utente tramite notifica sul Dispositivo Mobile in caso di Avvio, Arresto, Errori o cambio filtro della VMC.</sub>
- <sub>Segnale Luminoso (facoltativo): una lampadina smart a colori o un gruppo di luci, a tua scelta, mostra lo stato della VMC con il colore e il ritmo del LED della gif di intestazione (verde: nessuna allerta; azzurro: Umidità; rosso: CO₂/VOC; giallo: Congelamento, Δ Temp., P. di Rugiada o Free arrestato; viola lampeggiante: VMC OFF-Line, anche nel ripristino della velocità dopo un Black-Out, o Comando non eseguito nel Calendario). A fine fascia oraria la lampadina torna come era; spegnendo **Invio Segnale Luminoso** mentre mostra il segnale o la Prova si spegne [Pannello Informazioni → voce 23].</sub>
- <sub>Permette lo spegnimento automatico in funzione della Temperatura Esterna ≤ -18 °C e successiva ripresa in funzione degli offset impostati.</sub>
  > <sub>**Nota:** per impostazione firmware, la priorità è assegnata al sensore interno della VMC rispetto al valore rilevato dal sensore esterno dell'entità selezionata.</sub>
- <sub>Permette l'avvio automatico a Velocità 1 in funzione della Differenza Temperatura Interna - Temperatura Esterna se > 23 °C e successiva ripresa.</sub>
  > <sub>**Nota:** per impostazione firmware, la priorità è assegnata ai sensori interni della VMC rispetto ai valori rilevati dal sensore esterno dell'entità selezionata.</sub>
- <sub>Ripristina la velocità in caso di Black-Out (se la VMC ha linea dedicata al quadro elettrico e/o è installato un relè domotico), anche dopo un taglio della corrente troppo breve per essere rilevato come Black-Out o avvenuto con Home Assistant spento; durante una fascia del Calendario, al ritorno della corrente, la VMC riparte con la velocità della fascia in corso (se nel frattempo la fascia è finita, si arresta; una velocità scelta prima resta), poi ripartono le allerte in corso (con un'allerta Congelamento o Δ Temp. in corso la fascia riparte alla fine dell'allerta).</sub>
- <sub>Calcola il tempo di ricambio d'aria in funzione della velocità.</sub>
- <sub>Calcola la portata d'aria (m³/h) in funzione della velocità.</sub>
- <sub>Calcola l'umidità assoluta esterna e interna (g/m³).</sub>
- <sub>Pulisce la cronologia delle entità della VMC (compresi i valori orari dei totali di aria scambiata e ricambi) mostrando prima, in un riquadro di conferma, il numero e l'elenco delle entità coinvolte.</sub>
- <sub>Mostra avvisi in funzione di:</sub>
  - <sub>sensori CO₂ e/o VOC;</sub>
  - <sub>sensore umidità;</sub>
  - <sub>congelamento;</sub>
  - <sub>differenza tra temperatura interna ed esterna;</sub>
  - <sub>superamento del Set Lim. Δ Punto di Rugiada;</sub>
  - <sub>riscaldamento o raffrescamento indesiderato (Free Heating / Free Cooling).</sub>
- <sub>Mostra sulla scheda se c'è un aggiornamento disponibile, anche per le versioni beta. L'avviso arriva dalle release di GitHub, controllate all'avvio di Home Assistant, ogni 24 ore, con «Agg. Sensori» e all'apertura del pannello «Informazioni» (in questo caso al massimo una volta al minuto). Se GitHub non risponde, la scheda scrive «Controllo aggiornamenti non riuscito (nessuna connessione a GitHub)».</sub>
- <sub>Permette di selezionare la «Condizione Climatica Esterna» da introdurre tramite il «Set Lim. Δ Punto di Rugiada».</sub>

<br>

<sub>**Pulsanti da usare nelle proprie automazioni e script.** Ogni pulsante invia un comando alla VMC. Qui la VMC si chiama `master`: per un'altra VMC sostituire `master` con il suo nome.</sub>

| <sub>Pulsante</sub> | <sub>Cosa fa</sub> |
|---|---|
| <sub>`button.vmc_master_velocita_0`</sub> | <sub>Ferma la VMC (Velocità 0)</sub> |
| <sub>`button.vmc_master_velocita_1`</sub> | <sub>Velocità 1</sub> |
| <sub>`button.vmc_master_velocita_2`</sub> | <sub>Velocità 2</sub> |
| <sub>`button.vmc_master_velocita_3`</sub> | <sub>Velocità 3</sub> |
| <sub>`button.vmc_master_velocita_4`</sub> | <sub>Velocità 4</sub> |
| <sub>`button.vmc_master_notturna`</sub> | <sub>Velocità Notturna</sub> |
| <sub>`button.vmc_master_iperventilazione`</sub> | <sub>Iperventilazione</sub> |
| <sub>`button.vmc_master_freecooling`</sub> | <sub>Free Cooling / Free Heating</sub> |
| <sub>`button.vmc_master_sensori_on`</sub> | <sub>Accende i sensori della VMC</sub> |
| <sub>`button.vmc_master_sensori_off`</sub> | <sub>Spegne i sensori della VMC</sub> |
| <sub>`button.vmc_master_pannello_led_on`</sub> | <sub>Accende i LED del pannello</sub> |
| <sub>`button.vmc_master_pannello_led_off`</sub> | <sub>Spegne i LED del pannello</sub> |
| <sub>`button.vmc_master_reset_filtro_vmc`</sub> | <sub>Azzera il contatore del filtro</sub> |

<sub>Esempio: ogni sera alle 22:00 la VMC passa alla Velocità 1.</sub>

```yaml
alias: VMC a Velocità 1 alle 22
triggers:
  - trigger: time
    at: "22:00:00"
actions:
  - action: button.press
    target:
      entity_id: button.vmc_master_velocita_1
```

<sub>Per usarlo:</sub>
1. <sub>*Impostazioni → Automazioni e scenari → Crea automazione → Crea nuova automazione*;</sub>
2. <sub>menu **⋮** in alto a destra → **Modifica in YAML**;</sub>
3. <sub>incollare il testo;</sub>
4. <sub>premere **Salva**.</sub>
</details>

<details>
<summary><strong>Scenario tipico</strong></summary>

<sub>Un classico caso d'uso è un'abitazione con:</sub>
- <sub>VMC Helty Flow Plus o Flow Elite collegata alla rete di casa (con l'App Air Guard oppure dall'integrazione, quando si aggiunge la VMC)</sub>
- <sub>Home Assistant 2026.11 o successivo</sub>
- <sub>sensori di temperatura e umidità, interni ed esterni, oppure un servizio meteo</sub>
- <sub>un dispositivo mobile per le notifiche</sub>

<sub>**Risultato:** la VMC ventila quando serve, si ferma quando l'aria esterna porterebbe umidità, freddo o caldo indesiderati e riparte da sola alla velocità impostata.</sub>
</details>

<details>
  <summary><strong>Requisiti</strong></summary>

- <sub>**[Home Assistant](https://www.home-assistant.io/installation/) 2026.11** o successivo, con il Marketplace integrato. La versione si legge in *Impostazioni → Informazioni*.</sub>
- <sub>VMC **Helty Flow Plus** oppure **Flow Elite**, quelle dell'App **[Air Guard](https://play.google.com/store/apps/details?id=com.helty.heltyair&hl=it&gl=US&pli=1)**</sub>
- <sub>Indirizzo IP della VMC statico (impostato nel router); la VMC risponde sulla porta 5001</sub>
- <sub>**Solo per collegare al Wi-Fi di casa una VMC nuova senza l'App Air Guard:** Home Assistant OS con il Supervisor, installato su un computer dotato di scheda Wi-Fi integrata oppure con una chiavetta USB Wi-Fi compatibile collegata; la scheda deve risultare tra le interfacce di rete di Home Assistant (Impostazioni → Sistema → Rete).</sub>
<br>

> <sub>⚠️ **ATTENZIONE!** Se la VMC utilizza un'app diversa da **Air Guard**, il codice molto probabilmente non sarà compatibile 🧰.</sub>
</details>

<details>
<summary><strong>Installazione</strong></summary>

1. **Installare**: cercare **VMC Master** nel Marketplace e premere **Installa**.
2. **Aggiungere la VMC**: *Impostazioni → Dispositivi e servizi → pulsante «Aggiungi integrazione» in basso a destra → VMC Master*.
   - VMC nuova, mai collegata: vedere **VMC nuova** qui sotto.
   - VMC già collegata al Wi-Fi di casa:
     1. scegliere **«Sì, è già collegata: scrivo solo l'IP»**;
     2. scrivere l'IP: si legge nell'elenco dei dispositivi del router (l'App Air Guard non lo mostra);
     3. premere **Invia**;
     4. se la VMC è spenta compare «VMC non raggiungibile»: scegliere **Aggiungi comunque**;
     5. dalla seconda VMC compare «Nome della VMC nell'integrazione»:
        1. confermare il nome proposto o scriverlo (con la VMC spenta va scritto);
        2. premere **Invia**;
     6. premere **Finito**.

     Suggerimento: usare lo stesso nome della VMC per conservare la cronologia.

     L'integrazione controlla:
     - che l'IP non sia già usato da un'altra VMC;
     - che a quell'IP la VMC risponda sulla porta 5001.
3. **Aggiungere la scheda**:
   - premere **Ctrl+F5**;
   - nella plancia (va bene anche **Panoramica**) premere **matita → Aggiungi scheda → Sfoglia tutte le schede**;
   - nel campo **Cerca schede** digitare `vmc`;
   - cliccare su **VMC Master**;
   - scegliere la VMC nel campo **VMC\***;
   - premere **Salva**, poi **Fatto**.
4. **Una volta per ogni VMC**, nel pannello **Opzioni** della scheda:
   - premere **Sensori Opzionati** (icona chip di memoria);
   - scegliere i sensori.

**Altre VMC**: ripetere il punto 2.

**VMC nuova** (senza l'App Air Guard, vedere *Requisiti*):

> ⚠️ Durante il collegamento il Wi-Fi del server passa per circa un minuto alla rete della VMC: se Home Assistant raggiunge la rete di casa solo via Wi-Fi, in quel minuto non è raggiungibile. Da fuori casa si perde il collegamento finché il server non torna sulla rete di casa.

1. accendere la VMC: crea la rete `VMC_xxxxxxxx`;
2. al punto 2 dell'Installazione scegliere **«No, va installata da zero (senza l'App Air Guard)»**;
3. scegliere la rete `VMC_xxxxxxxx` (password `12345678`);
4. scegliere la **Rete Wi-Fi di casa**;
5. scrivere la **Password del Wi-Fi di casa**;
6. premere **Invia**;
7. solo se il server di Home Assistant è collegato a una rete Wi-Fi diversa dalla «Rete Wi-Fi di casa», compare «Password del Wi-Fi attuale del server»:
   1. scrivere la password di quella rete;
   2. premere **Invia**;
8. attendere da 1 a 3 minuti;
9. se la finestra si chiude:
   1. ripetere il punto 2 dell'Installazione;
   2. scegliere **«Continua con la VMC appena collegata (VMC_xxxxxxxx, IP …)»**;
   3. se invece arriva la notifica **«VMC Master: Collegamento non riuscito»**: leggere il motivo e ripetere dal punto 2;
10. prenotare sul router un IP fisso per la VMC;
11. se l'IP prenotato è uguale a quello mostrato, premere **Invia**;
12. se è diverso:
    1. spegnere e riaccendere la VMC dal suo interruttore, perché prenda l'IP prenotato;
    2. scrivere l'IP prenotato;
    3. premere **Invia**;
13. premere **Invia** nelle finestre successive;
14. premere **Finito**;
15. continuare dal punto 3 dell'Installazione.

Al punto 12 qui sopra l'integrazione controlla:
- che l'IP non sia già usato da un'altra VMC;
- che a quell'IP risponda la stessa VMC.

Se il collegamento non riesce, la finestra mostra il motivo e permette di riprovare.

**Aggiornare**:
1. quando il Marketplace segnala una nuova versione, premere **Aggiorna**;
2. riavviare Home Assistant.

Per controllare subito se c'è una nuova versione: pagina di VMC Master **⋮ → Aggiorna le informazioni**.

Se subito dopo un riavvio di Home Assistant la scheda mostra «Custom element doesn't exist», ricaricare la pagina.

</details>

<details>
<summary><strong>Configurazione</strong></summary>

Dopo l'installazione tutto si regola dall'interfaccia, senza modificare lo YAML.

**Dalla scheda «VMC Master»:**
- nome della VMC («Cambia Nome VMC»);
- selezione delle entità: Temperatura (interna ed esterna), Umidità (interna ed esterna), CO₂ interna, Dispositivo Mobile e Media Player;
- offset dei sensori;
- `Set Lim. Δ Punto di Rugiada` e Condizione Climatica Esterna;
- calendario (2 fasce orarie per ogni giorno) e mesi di Free Heating / Free Cooling;
- interruttori ON/OFF di ogni funzione: inquinanti, punto di rugiada, Free Cooling, Free Heating, umidità, calendario;
- Notifiche Audio: Media Player, voce, volume, orari e categorie di allerta.

**Voce delle Notifiche Audio**: nel riquadro **Opzioni - Audio** della scheda, **Seleziona Voce Notifiche Audio** mostra le voci installate in Home Assistant (per esempio Google Translate o Home Assistant Cloud) e **Seleziona Nome Voce** i nomi italiani della voce scelta (per esempio Elsa o Diego di Home Assistant Cloud; «Predefinita» è il nome che la voce usa da sola). Il pulsante **Profilo Audio** rimette Google Translate (se è installato) con il nome «Predefinita». Se l'elenco è vuoto, aggiungerne una da *Impostazioni → Dispositivi e servizi → Aggiungi integrazione* (per esempio «Google Translate text-to-speech»). Le righe `tts:` già presenti in `configuration.yaml` possono restare.

**Segnale Luminoso** (facoltativo; in una VMC nuova il Profilo Inizializzazione automatico accende **Invio Segnale Luminoso**: chi non lo usa lo spegne), nel pannello **Opzioni** della scheda:
1. premere **Finestra Segnale Luminoso** (icona lampadina, accanto a quella dell'audio): si apre **Opzioni - Segnale Luminoso**;
2. in **Seleziona Lampadina Segnale Luminoso** scegliere la lampadina;
3. impostare **Segnale Luminoso - Ora Inizio**;
4. impostare **Segnale Luminoso - Ora Fine**;
5. in **Segnale Luminoso - Stati Segnalati** scegliere «Tutti gli Stati» o «Solo Allerte»;
6. regolare **Luminosità Lampadina**;
7. accendere **Invio Segnale Luminoso**.

L'elenco delle lampadine mostra solo quelle a colori già presenti in Home Assistant. Il pulsante **Prova Segnale Luminoso** mostra tutti i segnali, 3 secondi ciascuno, poi la lampadina torna come era; intanto **Segnale Luminoso in Corso** scrive il segnale del momento, per esempio «Prova in corso · Verde fisso». Spegnendo **Invio Segnale Luminoso** mentre la lampadina mostra il segnale o la Prova, la lampadina si spegne. Per 15 secondi dopo la fine del segnale o della Prova (o dopo lo spegnimento) la VMC controlla ancora la lampadina: se torna a un colore del segnale (un comando arrivato in ritardo, per esempio da un bridge Hue occupato), la rimette come era (al massimo 3 volte). Se altri (un'app, una scena) cambiano il colore della lampadina o la rendono bianca, la VMC rimette il colore del segnale (al massimo 3 volte per colore); un colore vicino resta. Una Hue «gamut B» (le prime Hue, fino al 2015) mostra i bianchi mandati come colore fino a 1293 K come il rosso e da 11296 K in su come l'azzurro: quei bianchi restano. Lì un azzurro vicino che tende al verde appare biancastro: resta fino a 5 gradi di tinta con saturazione da 80 in su (con saturazione 60 fino a 2 gradi); da 6 gradi la VMC rimette il colore del segnale. Se entro 5 secondi da un comando del segnale l'app di una lampadina che mostra i colori pieni mette proprio il colore che mostra una «gamut B» (verde-lime al posto del verde, lavanda al posto dell'azzurro, rosso-arancio al posto del rosso, fino a 2 punti di distanza nel cerchio dei colori con la saturazione da 0 a 100), quel colore resta e la lampadina vale come una «gamut B» fino al prossimo colore del segnale: così risponde una «gamut B» con ZHA o MQTT. Ogni VMC ha la sua lampadina: una lampadina o un gruppo scelto in una VMC sparisce dagli elenchi delle altre VMC, anche con **Invio Segnale Luminoso** spento. Un gruppo e una lampadina che c'è dentro, o due gruppi con una lampadina in comune, contano come la stessa lampadina: scelto un gruppo, le sue lampadine spariscono dagli altri elenchi; scelta una lampadina, spariscono i gruppi che la contengono. Per liberare una lampadina, nella VMC che la usa scegliere un'altra lampadina o «Aggiorna Elenco Lampadine». Se due VMC hanno già la stessa lampadina (per esempio scelta prima della versione 10.3.9, o aggiunta dopo a un gruppo già scelto), la lampadina resta a quella che la sta usando e passa all'altra 1 secondo dopo che quella la lascia. Succede anche riattivando una VMC disattivata, se intanto un'altra VMC ha scelto la sua lampadina (disattivando una VMC, la sua lampadina torna libera), e con un gruppo non disponibile di un'altra integrazione (non un gruppo di Home Assistant) mai visto disponibile con la versione 10.3.9 o successive: le sue lampadine restano negli elenchi delle altre VMC finché il gruppo non torna disponibile. Con un gruppo di Home Assistant il colore e il ritmo vanno a ogni sua lampadina (una lampadina lenta o che non risponde non ferma le altre); a un gruppo di Hue, ZHA, MQTT o di un'altra integrazione va un solo comando, che arriva anche alle lampadine disattivate in Home Assistant (lampadina per lampadina se una è spenta a mano). Alla fine ogni lampadina del gruppo torna come era; una lampadina aggiunta al gruppo durante il segnale prende subito il segnale, una lampadina tolta dal gruppo torna subito come era (se è senza corrente, appena torna) e subito negli elenchi delle altre VMC; una lampadina del gruppo spenta a mano resta spenta fino alla fine del segnale e poi resta come l'ha lasciata l'utente, mentre le altre continuano; spegnendo tutte le lampadine del gruppo (o il gruppo) il segnale va in pausa. Con la spia «Comando non eseguito all'interno del Calendario» accesa la lampadina lampeggia viola anche con la VMC ON-Line: la VMC risponde in rete ma la sua velocità non si legge; la fascia riparte da sola appena la velocità torna leggibile, non serve fare nulla. Eliminando la VMC mentre la lampadina è senza corrente o non risponde, la lampadina torna come era appena torna (se prima Home Assistant si riavvia, resta com'è). Il pulsante **Profilo Segnale Luminoso** accende **Invio Segnale Luminoso** e rimette i valori di partenza: 08:00-21:00, «Tutti gli Stati» e luminosità 60%.

Ogni pulsante chiede conferma con il popup «Vuoi Procedere?». Per i dettagli aprire il **Pannello Informazioni** della scheda, con 23 voci illustrate.

**Da *Impostazioni → Dispositivi e servizi → VMC Master*:**
- **nome della VMC**: la riga mostra il nome che la VMC ha nell'App Air Guard;
  - per mostrare un altro nome: **tre puntini → Rinomina**;
  - cambia solo la scritta della riga: entità e scheda restano come sono;
- **cambiare l'IP**:
  1. icona ingranaggio sulla riga della VMC → **«Cambia l'IP della VMC»**;
  2. scrivere il nuovo IP;
  3. premere **Invia**.

  L'integrazione controlla:
  - che l'IP non sia già usato da un'altra VMC;
  - che a quell'IP, sulla porta 5001, risponda una VMC e non un altro dispositivo;
  - che risponda la stessa VMC (stesso nome).

  Se risponde una VMC con un altro nome, oppure non risponde nessuno (per esempio la VMC è spenta), compare un avviso: un secondo **Invia** salva l'IP lo stesso;
- **eliminare una VMC**:
  1. icona ingranaggio → **«Elimina la VMC»**;
  2. scegliere una delle due voci:
     - **«Solo da Home Assistant (resta sulla rete di casa)»**: per riaggiungerla basta scrivere l'IP;
     - **«Anche dalla rete (torna in Access Point)»**: la VMC mostra di nuovo la sua rete VMC_…; per ricollegarla scegliere **«No, va installata da zero (senza l'App Air Guard)»**, oppure usare l'App Air Guard.

  In tutti e due i casi:
  - le entità della VMC spariscono subito;
  - una VMC aggiunta entro 7 giorni con lo stesso nome (la prima VMC si chiama sempre «master») riprende i valori di quella eliminata, senza il Profilo Inizializzazione automatico;
  - togliere la sua scheda dalla plancia;
  - per riaggiungere la VMC: *Impostazioni → Dispositivi e servizi → pulsante «Aggiungi integrazione» in basso a destra → VMC Master*.

  Anche **tre puntini → Elimina** funziona, ma elimina la VMC solo da Home Assistant.
</details>

<details>
<summary><strong>Logiche di funzionamento</strong></summary>

<sub>La tabella riassume priorità, comportamento della VMC e tempi di intervento di ogni allerta. Il dettaglio completo è nel Pannello Informazioni, voce 17.</sub>

<img src="https://raw.githubusercontent.com/DanRobo76/VMC-HELTY-FLOW-MASTER/main/immagini/README/logiche_it.png" alt="Logiche di funzionamento" width="100%">
</details>

<details>
<summary><strong>Schermate</strong></summary>

<sub>Le schermate possono variare in funzione dell'ultima versione rilasciata.</sub>

<img src="https://raw.githubusercontent.com/DanRobo76/VMC-HELTY-FLOW-MASTER/main/immagini/README/schermate_it.png?v=20261203" alt="Schermate VMC MASTER" width="100%">
</details>

<details>
<summary><strong>Licenza</strong></summary>

<sub>**[GNU General Public License v3.0](https://github.com/DanRobo76/VMC-HELTY-FLOW-MASTER/blob/main/LICENSE)**. Copyright © 2023-2026 Ing. Danilo Robotti. È consentito usare, copiare, modificare e distribuire il software, anche per scopi commerciali; chi lo distribuisce, anche modificato, deve renderne disponibile il codice sorgente con la stessa licenza e mantenere la nota di copyright. Il software è fornito senza alcuna garanzia. Alcune parti del motore sono riprese da Home Assistant e restano sotto licenza [Apache-2.0](https://github.com/DanRobo76/VMC-HELTY-FLOW-MASTER/blob/main/custom_components/vmc_master/LICENSE-Apache-2.0.txt).</sub>

<sub>**Impiego dell'Intelligenza Artificiale:** nello sviluppo del software l'autore si è avvalso anche di strumenti di intelligenza artificiale.</sub>
</details>

<details>
<summary><strong>Esonero di responsabilità</strong></summary>

<sub>Il software è fornito «così com'è», senza garanzie di alcun tipo. In nessun caso lo sviluppatore sarà responsabile di danneggiamenti diretti, indiretti o conseguenti, correlati a difetti del presente software. L'utente ha l'onere e la responsabilità della scelta, dell'installazione, dell'uso e della gestione del software al fine del raggiungimento del risultato prefissatosi.</sub>
</details>

---
<p align="center">
  Se il progetto ti è stato utile, puoi
  <a href="https://www.paypal.com/ncp/payment/8LT4JJW7MHW6U">
    offrirmi un ginseng ☕ e supportarne lo sviluppo
  </a>.
  <br><br>
  Clicca sul link oppure scansiona il QR code qui sotto.
  <br><br>
  <a href="https://www.paypal.com/ncp/payment/8LT4JJW7MHW6U">
    <img src="https://raw.githubusercontent.com/DanRobo76/VMC-HELTY-FLOW-MASTER/main/immagini/Informazioni/VMC-HELTY-FLOW-qrcode.png"
         alt="QR code PayPal per sostenere VMC MASTER"
         width="200">
  </a>
  <br><br>
  Grazie per il tuo supporto!
</p>

</details>

<details>
  <summary>🇺🇸 <strong>ENGLISH (Click to expand)</strong></summary>

<h1 align="center">
  VMC MASTER
  <a href="https://www.home-assistant.io/" target="_blank">
    <img src="https://user-images.githubusercontent.com/102819027/233830183-9c55677d-b6a1-4153-8d3c-219394ec8720.png" alt="Home Assistant" width="80">
  </a>
  <a href="https://www.heltyair.com/prodotti/vmc-a-parete/flow-plus/" target="_blank">
    <img src="https://user-images.githubusercontent.com/102819027/233830311-1a5e8923-b991-46b1-84b0-f72198d5055d.png" alt="Helty Flow" width="60">
  </a>
</h1>

<p align="center">
  <strong>Your mechanical ventilation, controlled in Home Assistant.</strong><br>
  Integration for Helty Flow Plus / Elite MVHR units.
</p>

<p align="center">
  <a href="https://github.com/DanRobo76/VMC-HELTY-FLOW-MASTER/raw/main/Video/VMC_MASTER_promo_EN.mp4">
    <img src="https://raw.githubusercontent.com/DanRobo76/VMC-HELTY-FLOW-MASTER/main/Video/anteprima_scene_EN.webp?v=20261208" alt="VMC MASTER presentation video (2 minutes 1 second)" width="100%">
  </a>
  <br>
  <sub>Presentation video · 2 minutes 1 second · click to download</sub>
</p>

<p align="center">
  Have you tried <strong><a href="https://github.com/DanRobo76/Aspiratore">ASPIRATORE MASTER</a></strong>?
</p>

---
<details>
<summary><strong>Why VMC MASTER</strong></summary>

<sub>**VMC MASTER** is a Home Assistant integration designed to manage **Helty Flow Plus / Elite** ventilation units (the same ones controlled with the Air Guard app). The app only works with the phone on the home Wi-Fi; with Home Assistant the unit can be controlled at home and away from home.</sub>
<br>
<sub>It is not just a remote control, but an evolved logic that continuously compares indoor and outdoor conditions (temperature, humidity, dew point, pollutants) and decides whether and at which speed the unit should run, with precise priorities between alerts and automatic return to the set speed.</sub>
</details>

<details>
<summary><strong>What makes it different</strong></summary>

| <sub>Function</sub> | <sub>Advantage</sub> |
|---|---|
| <sub>**Marketplace install**</sub> | <sub>No files to copy and no lines to add to `configuration.yaml`; updates come from the Marketplace</sub> |
| <sub>**Prioritized logic**</sub> | <sub>Freezing, temperature Δ, pollutants, dew point, Free Cooling / Free Heating, humidity and power failure handled in a precise order, with automatic recovery</sub> |
| <sub>**Dew point control**</sub> | <sub>The unit stops when it would bring outdoor humidity indoors</sub> |
| <sub>**Free Cooling / Free Heating**</sub> | <sub>No unwanted cooling or heating in the scheduled months; free warm or cool air when it pays off</sub> |
| <sub>**Air quality**</sub> | <sub>Start and stop based on CO₂ and VOC (Flow Elite sensors; CO₂ also from a Home Assistant entity)</sub> |
| <sub>**Indoor humidity control**</sub> | <sub>Automatic start at the scheduled speed, also with dry air (≤ 35%), and return to the stored speed</sub> |
| <sub>**Calendar**</sub> | <sub>2 time slots for each day of the week and 2 monthly periods</sub> |
| <sub>**Dynamic entity selection**</sub> | <sub>Home Assistant sensors and weather services instead of the unit's own sensors, with offsets</sub> |
| <sub>**Animated header**</sub> | <sub>The airflow moves according to the flow rate and the LED colour shows the state: green normal, yellow alert (breathing when the unit is stopped with warnings present), light blue humidity, red pollutants, purple OFF-Line, speed restore after a power failure or «Comando non eseguito» in the Calendar; the «Alert», «Alert Δ Temp.» and «Alert Free» labels under the unlit buttons warn, before you start the unit, that an alert would stop it or slow it down [Pannello Informazioni → item 22]</sub> |
| <sub>**Alerts and notifications**</sub> | <sub>On mobile devices and through Media Players</sub> |
| <sub>**Multiple units**</sub> | <sub>Each unit is added from *Devices & services*: for a unit already on the network the IP is enough</sub> |
| <sub>**First installation**</sub> | <sub>Connect a new unit to the home Wi-Fi directly from Home Assistant, without the Air Guard app; afterwards the unit can still be used from the Air Guard app</sub> |
</details>

<details>
<summary><strong>Full feature list</strong></summary>

- <sub>Mould risk trend indicator, from the indoor temperature and humidity averages over 4, 8 and 12 weeks: in the first days they use only the days available (the «Rischio Muffa: Status Medie» box shows how far they are and disappears once all three are complete), then they become rolling and always use the last 28, 56 and 84 days.</sub>
- <sub>Indicator that turns the dew point (TPdR) into a qualitative rating of indoor hygrometric comfort.</sub>
- <sub>Shows in real time: the total number of air changes made during the day, the total volume of air exchanged (m³) and the time left before the next full air change; the graph of the two totals also shows past days, hour by hour [click on Telecomando].</sub>
- <sub>Shows in real time the «Tempo Mancante» (time left) of each integration wait (e.g. «Annullamento Memoria Free Heating», «Cambio Velocità per Lim. Δ PdR», «Ripristino dopo Black-Out») and the «Velocità Registrata» (stored speed) that is restored when the alert ends or after a power failure, in a compact box below the VMC panel.</sub>
- <sub>The wait times are fixed and cannot be changed: they do not appear on the card.</sub>
- <sub>The integration runs events one at a time, in the order they arrive: no event interrupts a command already started (zero collisions: a command due to a new event waits for the end of the confirmation round of the command already sent and may leave up to about 5 seconds after its time); an event runs only if its condition is still true when its turn comes (opening a card window only if it is still open, and it closes only the windows opened before it, so the last one tapped stays open; closing a window only if it is still closed; turning off the Humidity switch only if it is still off); during a power failure the speed confirmation cycles stop as before and, if the power failure arrives while an alert is ending, or the alert ends during the power failure, on recovery the unit goes back to the end-of-alert speed (until the recovery the alerts stay on hold); a speed picked before the recovery is kept (except a speed picked from the App or the unit's own remote equal to the one the unit already has); each confirmation cycle stops if the user picks another speed (with a freezing, Δ Temp. or dew point Δ limit alert in progress the unit still goes back to the alert speed; with Speed 0 picked, also at the same instant the alert starts (even with the unit already running), CO₂/VOC still present restart the unit anyway (also during a dew point Δ limit alert or while waiting for its end, and also with a humidity alert in progress) and a humidity alert that started the unit from Speed 0 brings it back to its start speed; Speed 0 picked again with the unit already stopped, before the restart, changes nothing: the restart counts from the first Speed 0); a speed picked in the last seconds of a wait, before Home Assistant reads it, still counts as the user's choice (also in the last seconds of a freezing alert or after it ends, before the restore: the unit goes to the chosen speed; also a Remote window button pressed during a Δ Temp., dew point Δ limit, humidity or CO₂/VOC alert, started from any speed (and not yet stored), or while waiting for its end, when no reading shows it because the unit's remote put the unit back to the alert speed before the reading, even if the unit has not changed speed since Home Assistant started: at the end of the alert the unit goes to the button's speed), except the alert's own speed picked while waiting for the end of a Δ Temp., dew point Δ limit or humidity alert; a speed picked from the App or the unit's own remote counts from when it is picked, even if Home Assistant reads it later (within 5 seconds of a Remote window button, or at the same instant the wait before an alert starts runs out, Home Assistant cannot know which choice came first and either may count; one equal to the speed of an integration command sent before another App choice may be taken for that command arriving: the choice may stay or the earlier choice may be sent again); a Remote window button pressed at the same instant the end-of-alert restore starts counts instead for every alert, also with the alert's own speed; a speed picked while an integration command is still on its way to a slow unit is sent again once that command has arrived (with a freezing, Δ Temp. or dew point Δ limit alert in progress, even one starting while the command is on its way, it is not sent again: it stays stored and the unit goes to it when the alert ends; if the alert ends before storing it, it is sent again after the end-of-alert restore); during a Calendar slot it also stops if the unit's speed cannot be read for 32 seconds, and restarts as soon as it can be read again (for both Calendar and alert commands); outside Calendar slots, the power-failure recovery and Humidity commands stop repeating when a slot's start time arrives while the unit's speed cannot be read, so when the unit comes back the slot starts without the old command.</sub>
  > <sub>**Note:** Home Assistant cannot see the Air Guard App or the unit's own remote: it finds out about their choice by reading the unit, every 5 seconds and, after each integration command, every second for 7 seconds. A speed picked from there while a command is on its way to the unit is lost only if it lasts less than one second or if it is the speed the unit still has (e.g. 0 with the unit still at 0 waiting for the command) or the same speed as an integration command or a Telecomando window button still on its way (even one sent after the choice, but before Home Assistant reads it). At those moments use the Telecomando window, which Home Assistant sees at once. There is no limit to the number of speeds chosen in a row from the Telecomando window, the Air Guard App or the unit's own remote: the last choice always counts, following the rules above.</sub>
- <sub>Shows the time left until Home Assistant next reads the unit: Ping (every 10 s), Sensori Ventilazione (every 5 s), Sensori Ambientali (every 1227 s), Sensori Lan (every 57641 s) and Sensore Nome (every 43227 s) [Sensori - Selezionati → Timer Lettura Dati VMC]. Sensori Ventilazione reads speed, panel LEDs, sensors on or off and airflow; Sensori Ambientali reads temperatures, humidity, CO₂ and VOC from the unit's probes. The time reads like a timer: «13:38» is 13 minutes and 38 seconds. Under each item is how long ago that countdown restarted: for Ping and Sensori Ventilazione it is the last read (right after the window opens, the opening), for the others it can also be a realignment of the countdown or the opening of the window. Each Ping check sends 3 pings one after the other: for each it waits at most 1 second for the reply, then pauses 1 second. One reply is enough for the unit to be ON-Line, and the check takes about 2 seconds; if no ping gets a reply, OFF-Line appears about 5 seconds after the check starts. The Ping countdown starts from the end of the previous check: the next check usually begins when the countdown shows about 2-3 seconds. If Home Assistant stays stopped (for example with the computer's memory full) until the end of the wait for the reply, or long enough not to let the 3 pings finish, only the failed read or check is repeated at once, up to 3 times: so a Home Assistant freeze alone does not make the unit OFF-Line or write errors to the log; with the unit really off, OFF-Line and the error come after the repeat.</sub>
- <sub>In the Telecomando window the button of the active speed is lit and the button of the speed to restore is lit with the ↺ icon, also during an alert (the «Alert» labels appear only under the unlit buttons). The Sensori and Led Pannello buttons light up the current state (On or Off); with «Verificare Filtro» the «Led Pannello On» button shows the filter icon.</sub>
- <sub>Lists all installed units in a table, one column per unit [Pannello Informazioni → item 21].</sub>
- <sub>Tapping a sensor on the «Sensori - Selezionati», «Sensori - Extra» and «Sensori VMC Interni» cards opens its history graph; when the value is not available the graph shows a gap, not 0. Short spikes towards the value of the unit's probe at every Home Assistant start and after an update are normal: the chosen entity is not ready yet and for a few seconds the unit's probe is used [Pannello Informazioni → item 15, Nota Entità Scelte non Disponibili].</sub>
- <sub>Sends a notification to the Mobile Device when the unit starts, stops, has errors or needs a filter change.</sub>
- <sub>Light signal («Segnale Luminoso», optional): a colour smart bulb or a light group of your choice shows the unit's state with the colour and rhythm of the LED in the header gif (green: no alert; light blue: humidity; red: CO₂/VOC; yellow: freezing, Δ Temp., dew point or Free stopped; purple blinking: unit OFF-Line, also while the speed is restored after a power failure, or «Comando non eseguito» in the Calendar). At the end of the time window the bulb goes back to how it was; turning off **Invio Segnale Luminoso** while it shows the signal or the test turns it off [Pannello Informazioni → item 23].</sub>
- <sub>Automatic stop when the outdoor temperature is ≤ -18 °C and later restart based on the set offsets.</sub>
  > <sub>**Note:** by firmware design, priority goes to the unit's internal sensor over the value read by the selected outdoor entity.</sub>
- <sub>Automatic start at Speed 1 when indoor temperature minus outdoor temperature is > 23 °C, and later recovery.</sub>
  > <sub>**Note:** by firmware design, priority goes to the unit's internal sensors over the values read by the selected outdoor entity.</sub>
- <sub>Restores the speed after a power failure (if the unit has a dedicated line in the electrical panel and/or a home automation relay is installed), also after a power cut too short to be detected as a power failure or that happened while Home Assistant was off; during a Calendar slot, when the power comes back, the unit restarts at the speed of the current slot (if the slot has ended in the meantime, it stops; a speed picked before is kept), then the alerts in progress resume (with a freezing or Δ Temp. alert in progress the slot restarts when the alert ends).</sub>
- <sub>Calculates the air change time based on the speed.</sub>
- <sub>Calculates the airflow (m³/h) based on the speed.</sub>
- <sub>Calculates outdoor and indoor absolute humidity (g/m³).</sub>
- <sub>Clears the history of the unit's entities (including the hourly values of the air exchanged and air change totals), first showing in a confirmation box the number and list of the entities involved.</sub>
- <sub>Shows warnings based on:</sub>
  - <sub>CO₂ and/or VOC sensors;</sub>
  - <sub>humidity sensor;</sub>
  - <sub>freezing;</sub>
  - <sub>difference between indoor and outdoor temperature;</sub>
  - <sub>exceeding the Set Lim. Δ Punto di Rugiada (dew point Δ limit);</sub>
  - <sub>unwanted heating or cooling (Free Heating / Free Cooling).</sub>
- <sub>Shows on the card whether an update is available, beta versions included. The notice comes from the GitHub releases, checked when Home Assistant starts, every 24 hours, when «Agg. Sensori» is pressed and when the «Informazioni» panel is opened (in this case at most once a minute). If GitHub cannot be reached, the card says «Controllo aggiornamenti non riuscito (nessuna connessione a GitHub)» (update check failed, no connection to GitHub).</sub>
- <sub>Lets you select the «Condizione Climatica Esterna» (outdoor climate condition) applied through the «Set Lim. Δ Punto di Rugiada».</sub>

<br>

<sub>**Buttons to use in your own automations and scripts.** Each button sends a command to the unit. Here the unit is called `master`: for another unit replace `master` with its name.</sub>

| <sub>Button</sub> | <sub>What it does</sub> |
|---|---|
| <sub>`button.vmc_master_velocita_0`</sub> | <sub>Stops the unit (Speed 0)</sub> |
| <sub>`button.vmc_master_velocita_1`</sub> | <sub>Speed 1</sub> |
| <sub>`button.vmc_master_velocita_2`</sub> | <sub>Speed 2</sub> |
| <sub>`button.vmc_master_velocita_3`</sub> | <sub>Speed 3</sub> |
| <sub>`button.vmc_master_velocita_4`</sub> | <sub>Speed 4</sub> |
| <sub>`button.vmc_master_notturna`</sub> | <sub>Night speed</sub> |
| <sub>`button.vmc_master_iperventilazione`</sub> | <sub>Hyperventilation (boost)</sub> |
| <sub>`button.vmc_master_freecooling`</sub> | <sub>Free Cooling / Free Heating</sub> |
| <sub>`button.vmc_master_sensori_on`</sub> | <sub>Turns the unit's sensors on</sub> |
| <sub>`button.vmc_master_sensori_off`</sub> | <sub>Turns the unit's sensors off</sub> |
| <sub>`button.vmc_master_pannello_led_on`</sub> | <sub>Turns the panel LEDs on</sub> |
| <sub>`button.vmc_master_pannello_led_off`</sub> | <sub>Turns the panel LEDs off</sub> |
| <sub>`button.vmc_master_reset_filtro_vmc`</sub> | <sub>Resets the filter counter</sub> |

<sub>Example: every evening at 22:00 the unit switches to Speed 1.</sub>

```yaml
alias: Unit at Speed 1 at 22
triggers:
  - trigger: time
    at: "22:00:00"
actions:
  - action: button.press
    target:
      entity_id: button.vmc_master_velocita_1
```

<sub>To use it:</sub>
1. <sub>*Settings → Automations & scenes → Create automation → Create new automation*;</sub>
2. <sub>menu **⋮** at the top right → **Edit in YAML**;</sub>
3. <sub>paste the text;</sub>
4. <sub>press **Save**.</sub>
</details>

<details>
<summary><strong>Typical scenario</strong></summary>

<sub>A typical use case is a home with:</sub>
- <sub>a Helty Flow Plus or Flow Elite unit connected to the home network (with the Air Guard app or from the integration, when the unit is added)</sub>
- <sub>Home Assistant 2026.11 or later</sub>
- <sub>indoor and outdoor temperature and humidity sensors, or a weather service</sub>
- <sub>a mobile device for notifications</sub>

<sub>**Result:** the unit ventilates when needed, stops when the outdoor air would bring in unwanted humidity, cold or heat, and restarts by itself at the set speed.</sub>
</details>

<details>
<summary><strong>Requirements</strong></summary>

- <sub>**[Home Assistant](https://www.home-assistant.io/installation/) 2026.11** or later, with the built-in Marketplace. The version is shown in *Settings → About*.</sub>
- <sub>**Helty Flow Plus** or **Flow Elite** unit, the ones of the **[Air Guard](https://play.google.com/store/apps/details?id=com.helty.heltyair&hl=it&gl=US&pli=1)** app</sub>
- <sub>Static IP address for the unit (set in the router); the unit answers on port 5001</sub>
- <sub>**Only to connect a new unit to the home Wi-Fi without the Air Guard app:** Home Assistant OS with the Supervisor, on a computer with a built-in Wi-Fi card or a compatible USB Wi-Fi dongle, listed among the network interfaces (*Settings → System → Network*).</sub>

> <sub>⚠️ **WARNING!** If the unit uses an app other than **Air Guard**, the code will most likely not be compatible 🧰.</sub>
</details>

<details>
<summary><strong>Installation</strong></summary>

1. **Install**: search for **VMC Master** in the Marketplace and press **Install**.
2. **Add the unit**: *Settings → Devices & services → «Add integration» button at the bottom right → VMC Master*.
   - New unit, never connected: see **New unit** below.
   - Unit already on the home Wi-Fi:
     1. choose **«Yes, it is connected: I only enter the IP»**;
     2. type the IP: it is shown in the router's device list (the Air Guard app does not show it);
     3. press **Submit**;
     4. if the unit is off, «Unit not reachable» appears: choose **Add anyway**;
     5. from the second unit on, «Unit name in the integration» appears:
        1. confirm the proposed name or type it (with the unit off it must be typed);
        2. press **Submit**;
     6. press **Finish**.

     Tip: use the same VMC name to keep the history.

     The integration checks:
     - that no other unit uses the IP;
     - that the unit answers at that IP on port 5001.
3. **Add the card**:
   - press **Ctrl+F5**;
   - on the dashboard (**Overview** is fine too) press **pencil → Add card → Browse all cards**;
   - in the **Search cards** field type `vmc`;
   - click **VMC Master**;
   - pick the unit in the **VMC\*** field;
   - press **Save**, then **Done**.
4. **Once per unit**, in the card's **Opzioni** panel:
   - press **Sensori Opzionati** (memory chip icon);
   - pick the sensors.

**More units**: repeat step 2.

**New unit** (without the Air Guard app, see *Requirements*):

> ⚠️ During the connection the server's Wi-Fi switches to the unit network for about a minute: if Home Assistant reaches the home network only through Wi-Fi, it cannot be reached during that minute. If you are away from home, you lose the connection until the server is back on the home network.

1. power on the unit: it creates the `VMC_xxxxxxxx` network;
2. at step 2 of the Installation choose **«No, it must be set up from scratch (without the Air Guard app)»**;
3. pick the `VMC_xxxxxxxx` network (password `12345678`);
4. pick the **Home Wi-Fi network**;
5. enter the **Home Wi-Fi password**;
6. press **Submit**;
7. only if the Home Assistant server is connected to a Wi-Fi network other than the «Home Wi-Fi network», «Current server Wi-Fi password» appears:
   1. enter the password of that network;
   2. press **Submit**;
8. wait 1 to 3 minutes;
9. if the window closes:
   1. repeat step 2 of the Installation;
   2. choose **«Continue with the unit just connected (VMC_xxxxxxxx, IP …)»**;
   3. if the **«VMC Master: Connection failed»** notification arrives instead: read the reason and repeat from step 2;
10. reserve a fixed IP for the unit on the router;
11. if the reserved IP is the same as the one shown, press **Submit**;
12. if it is different:
    1. switch the unit off and on with its switch, so it takes the reserved IP;
    2. type the reserved IP;
    3. press **Submit**;
13. press **Submit** in the next windows;
14. press **Finish**;
15. continue from step 3 of the Installation.

At step 12 above the integration checks:
- that no other unit uses the IP;
- that the same unit answers at that IP.

If the connection fails, the window shows the reason and lets you retry.

**Update**:
1. when the Marketplace shows a new version, press **Update**;
2. restart Home Assistant.

To check at once for a new version: VMC Master page **⋮ → Refresh information**.

If the card shows «Custom element doesn't exist» right after a Home Assistant restart, reload the page.

</details>

<details>
<summary><strong>Configuration</strong></summary>

After installation everything is set from the interface, without editing YAML.

**From the «VMC Master» card:**
- unit name («Cambia Nome VMC»);
- entity selection: Temperature (indoor and outdoor), Humidity (indoor and outdoor), indoor CO₂, Mobile Device and Media Player;
- sensor offsets;
- `Set Lim. Δ Punto di Rugiada` (dew point Δ limit) and outdoor climate condition;
- calendar (2 time slots per day) and Free Heating / Free Cooling months;
- ON/OFF switches for each function: pollutants, dew point, Free Cooling, Free Heating, humidity, calendar;
- audio notifications («Notifiche Audio»): Media Player, voice, volume, time window and alert categories.

**Audio notification voice**: in the card's **Opzioni - Audio** panel, **Seleziona Voce Notifiche Audio** lists the voices installed in Home Assistant (for example Google Translate or Home Assistant Cloud) and **Seleziona Nome Voce** the Italian names of the chosen voice (for example Elsa or Diego of Home Assistant Cloud; «Predefinita» is the voice's own default name). The **Profilo Audio** button sets Google Translate back (if installed) with the name «Predefinita». If the list is empty, add one from *Settings → Devices & services → Add integration* (for example «Google Translate text-to-speech»). Existing `tts:` lines in `configuration.yaml` can stay.

**Light signal** («Segnale Luminoso», optional; on a new unit the automatic Profilo Inizializzazione turns on **Invio Segnale Luminoso**: if you do not use it, turn it off), in the card's **Opzioni** panel:
1. press **Finestra Segnale Luminoso** (bulb icon, next to the audio one): **Opzioni - Segnale Luminoso** opens;
2. in **Seleziona Lampadina Segnale Luminoso** pick the bulb;
3. set **Segnale Luminoso - Ora Inizio** (start time);
4. set **Segnale Luminoso - Ora Fine** (end time);
5. in **Segnale Luminoso - Stati Segnalati** pick «Tutti gli Stati» (all states) or «Solo Allerte» (alerts only);
6. set **Luminosità Lampadina** (bulb brightness);
7. turn on **Invio Segnale Luminoso**.

The bulb list shows only the colour bulbs already in Home Assistant. The **Prova Segnale Luminoso** button shows all the signals, 3 seconds each, then the bulb goes back to how it was; meanwhile **Segnale Luminoso in Corso** shows the current signal, for example «Prova in corso · Verde fisso». Turning off **Invio Segnale Luminoso** while the bulb shows the signal or the test turns the bulb off. For 15 seconds after the end of the signal or of the test (or after turning it off) the unit keeps checking the bulb: if it goes back to a signal colour (a late command, for example from a busy Hue bridge), the unit puts it back to how it was (at most 3 times). If something else (an app, a scene) changes the bulb colour or turns it white, the unit puts the signal colour back (at most 3 times per colour); a close colour stays. A Hue «gamut B» bulb (the first Hue bulbs, up to 2015) shows whites sent as a colour up to 1293 K like the red and from 11296 K up like the light blue: those whites stay. There a close light blue leaning towards green looks whitish: it stays up to 5 degrees of hue with saturation 80 or more (with saturation 60 up to 2 degrees); from 6 degrees the unit puts the signal colour back. If within 5 seconds of a signal command the app of a bulb that shows full colours sets exactly the colour a «gamut B» bulb shows (lime instead of the green, lavender instead of the light blue, orange-red instead of the red, up to 2 points away on the colour wheel with saturation 0-100), that colour stays and the bulb counts as a «gamut B» one until the next signal colour: this is how a «gamut B» bulb answers with ZHA or MQTT. Each unit has its own bulb: a bulb or group chosen in one unit disappears from the lists of the other units, even with **Invio Segnale Luminoso** off. A group and a bulb inside it, or two groups sharing a bulb, count as the same bulb: once a group is chosen, its bulbs disappear from the other lists; once a bulb is chosen, the groups that contain it disappear. To free a bulb, in the unit that uses it pick another bulb or «Aggiorna Elenco Lampadine». If two units already have the same bulb (for example chosen before version 10.3.9, or added later to a group already chosen), the bulb stays with the unit that is using it and passes to the other 1 second after that unit releases it. It also happens when a disabled unit is enabled again and another unit has chosen its bulb in the meantime (disabling a unit frees its bulb), and with an unavailable group of another integration (not a Home Assistant group) never seen available with version 10.3.9 or later: its bulbs stay in the lists of the other units until the group is available again. With a Home Assistant group, the colour and rhythm go to each of its bulbs (a slow or unresponsive bulb does not stop the others); a Hue, ZHA, MQTT or other integration group gets a single command, which also reaches the bulbs disabled in Home Assistant (bulb by bulb if one is turned off by hand). At the end each bulb of the group goes back to how it was; a bulb added to the group during the signal takes the signal at once, a bulb removed from the group goes back at once to how it was (if it has no power, as soon as it is back) and at once into the lists of the other units; a bulb of the group turned off by hand stays off until the end of the signal and then stays as the user left it, while the others carry on; turning off all the bulbs of the group (or the group) pauses the signal. With the «Comando non eseguito all'interno del Calendario» light on, the bulb blinks purple even with the unit ON-Line: the unit answers on the network but its speed cannot be read; the slot restarts by itself as soon as the speed can be read again, nothing to do. If the unit is removed while the bulb has no power or does not respond, the bulb goes back to how it was as soon as it comes back (if Home Assistant restarts before then, it stays as it is). The **Profilo Segnale Luminoso** button turns on **Invio Segnale Luminoso** and sets back the starting values: 08:00-21:00, «Tutti gli Stati» and brightness 60%.

Every button asks for confirmation with the «Vuoi Procedere?» popup. For details open the card's **Pannello Informazioni**, with 23 illustrated items.

**From *Settings → Devices & services → VMC Master*:**
- **unit name**: the row shows the unit's name from the Air Guard app;
  - to show another name: **three dots → Rename**;
  - only the row's label changes: entities and card stay as they are;
- **change the IP**:
  1. gear icon on the unit's row → **«Change the unit's IP»**;
  2. enter the new IP;
  3. press **Submit**.

  The integration checks:
  - that no other unit uses the IP;
  - that a unit, not another device, answers at that IP on port 5001;
  - that the same unit answers (same name).

  If a unit with another name answers, or nothing answers (for example the unit is off), a warning appears: a second **Submit** saves the IP anyway;
- **delete a unit**:
  1. gear icon → **«Delete the unit»**;
  2. pick one of the two items:
     - **«Only from Home Assistant (stays on the home network)»**: to add it again, entering the IP is enough;
     - **«From the network too (back to Access Point)»**: the unit shows its VMC_… network again; to connect it again choose **«No, it must be set up from scratch (without the Air Guard app)»**, or use the Air Guard app.

  In both cases:
  - the unit's entities disappear right away;
  - a unit added within 7 days with the same name (the first unit is always «master») takes back the values of the deleted one, without the automatic Profilo Inizializzazione;
  - remove its card from the dashboard;
  - to add the unit again: *Settings → Devices & services → «Add integration» button at the bottom right → VMC Master*.

  **Three dots → Delete** also works, but only removes the unit from Home Assistant.
</details>

<details>
<summary><strong>Operating Logic</strong></summary>

<sub>The table summarises priority, unit behaviour and reaction time of each alert. Full details are in the card's Pannello Informazioni, item 17.</sub>

<img src="https://raw.githubusercontent.com/DanRobo76/VMC-HELTY-FLOW-MASTER/main/immagini/README/logiche_en.png" alt="Operating logic" width="100%">
</details>

<details>
<summary><strong>Screenshots</strong></summary>

<sub>Screenshots may change with the latest release. The interface of the card is in Italian.</sub>

<img src="https://raw.githubusercontent.com/DanRobo76/VMC-HELTY-FLOW-MASTER/main/immagini/README/schermate_en.png?v=20261203" alt="VMC MASTER screenshots" width="100%">
</details>

<details>
<summary><strong>License</strong></summary>

<sub>**[GNU General Public License v3.0](https://github.com/DanRobo76/VMC-HELTY-FLOW-MASTER/blob/main/LICENSE)**. Copyright © 2023-2026 Ing. Danilo Robotti. You may use, copy, modify and distribute the software, also for commercial purposes; whoever distributes it, even modified, must make the source code available under the same licence and keep the copyright notice. The software comes with no warranty. Some parts of the engine come from Home Assistant and stay under the [Apache-2.0](https://github.com/DanRobo76/VMC-HELTY-FLOW-MASTER/blob/main/custom_components/vmc_master/LICENSE-Apache-2.0.txt) licence.</sub>

<sub>**Use of Artificial Intelligence:** in developing the software the author also used artificial intelligence tools.</sub>
</details>

<details>
<summary><strong>Disclaimer</strong></summary>

<sub>The software is provided "as is", without warranties of any kind. In no event shall the developer be liable for direct, indirect or consequential damages related to defects of this software. The user is solely responsible for choosing, installing, using and managing the software to achieve the intended result.</sub>
</details>

---
<p align="center">
  If this project was useful to you, you can
  <a href="https://www.paypal.com/ncp/payment/8LT4JJW7MHW6U">
    buy me a ginseng ☕ and support its development
  </a>.
  <br><br>
  Click the link or scan the QR code below.
  <br><br>
  <a href="https://www.paypal.com/ncp/payment/8LT4JJW7MHW6U">
    <img src="https://raw.githubusercontent.com/DanRobo76/VMC-HELTY-FLOW-MASTER/main/immagini/Informazioni/VMC-HELTY-FLOW-qrcode.png"
         alt="PayPal QR code to support VMC MASTER"
         width="200">
  </a>
  <br><br>
  Thank you for your support!
</p>

</details>
