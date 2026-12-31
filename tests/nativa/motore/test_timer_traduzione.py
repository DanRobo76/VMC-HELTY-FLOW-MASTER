"""Il traduttore con ``timer_motore`` (fase 4): cosa cambia nel package, e cosa ferma la
traduzione.

- Spento (il valore normale) il codice è quello di sempre (``generato/`` non cambia: lo
  controlla ``test_traduzione.py``).
- Acceso, nel package cambiano esattamente: i 16 servizi dei timer (10 ``start``, 6
  ``cancel``) che vanno a ``motore_timer.*``, il trigger ``timer.finished`` della
  Countdown Letture VMC che diventa ``motore_timer``, e le letture di 7 modelli che
  possono riguardare un timer, che passano da ``c.timer``. Nient'altro.
- Quello che i timer del motore non sanno fare (un trigger o una condizione sullo stato
  di un timer, un modello seguito da Home Assistant che legge un timer, l'attesa della
  chiamata di un servizio dei timer, letture di tutti gli stati...) ferma la traduzione
  invece di tradursi in qualcosa d'altro.
"""

from __future__ import annotations

import re
from collections import Counter
from typing import Any

import pytest
from homeassistant.core import HomeAssistant

from .rinomina import Rinomina
from .traduci import leggi_comandi, leggi_package, traduzione
from .traduci_jinja import NonTraducibile

# I modelli del package che leggono un timer (o qualcosa che può esserlo). Dalla b42 anche
# m0396, la guardia delle 4 opzioni dell'Esclusività Finestre Opzioni
# («is_state(trigger.entity_id, trigger.to_state.state)»: l'entità del trigger non è nota
# prima); i 22 modelli nuovi della b42 spostano di 22 i numeri dopo di lei (m0775 e m0942
# della b41). Il modello nuovo della b44 (nessun avviso dei cellulari aprendo la finestra
# Opzioni) sposta di 1 l'ultimo (m0964 della b43); quello della 10.3.1 (la notifica del
# Media Player: almeno un media player nell'elenco) di un altro (m0965 della 10.3.0). Quello
# della 10.3.2 (senza_avvisi del rilancio degli script degli elenchi, m0717) sposta di 1 gli
# ultimi due (m0797 e m0966 della 10.3.1), quello di Invio Notifica spento (``{{ repeat.item }}``,
# m0718) di un altro. Quello della 10.3.7 (le ultime aperture della finestra Opzioni, m0411)
# sposta di 1 gli ultimi due (m0799 e m0968 della 10.3.6). Nella 10.3.12 il Rimando della Scelta
# legge la memoria della velocità scelta dell'allerta in corso («is_state(memoria, 'on')» in m0382,
# m0385 e m0386 dalla correzione A4-N1: l'entità non è nota prima); i 10 modelli nuovi della 10.3.12 (1 del Registro, 9 del
# Rimando) spostano di 10 gli ultimi tre (m0396, m0800 e m0969 della 10.3.11). Con la correzione
# A4-N1 (10.3.12) l'automazione dell'aria scambiata, la prima del package, ha 3 modelli in più (5
# nuovi, 2 tolti; 1 in più prima dei primi due): +1 i primi due, +3 gli altri. 10.3.12 (audit
# 10.3.12, A1-N1): i 32 modelli nuovi dei cicli delle allerte che impongono la velocità spostano di
# 32 gli ultimi due (m0813 e m0982). 10.3.12 (audit 10.3.12, A1-N7): il Rimando della Scelta legge
# anche la memoria della nuova allerta («is_state(memoria_superiore, 'on')») nella condizione del segno
# per la nuova allerta (m0387) e nella fine dell'attesa della sua memoria (m0386); i modelli, numerati
# in ordine di testo, diventano m0382 e m0391 (fine dell'attesa della memoria e condizione finale,
# che ora guardano anche il Congelamento e il Δ Temp.) e m0390 (la condizione del segno); i 5 modelli
# nuovi del Rimando spostano di 5 gli ultimi tre. 10.3.12 (audit 10.3.12, A1-N3): il Rimando legge
# anche la memoria dell'allerta in corso dopo un comando nuovo («is_state(memoria_ora, 'on')» nella
# scelta da segnare subito, m0382); gli 8 modelli nuovi spostano di 7 i cinque del Rimando (m0389,
# m0393, m0394, m0397, m0398) e di 8 gli ultimi tre. 10.3.12 (audit 10.3.12, A1-N4): i 4 modelli nuovi
# della fine del Congelamento spostano di 4 gli ultimi due (m0858 e m1027). 10.3.12 (audit 10.3.12, A4-X1): la
# condizione del giorno nuovo dell'aria scambiata passa da «>» a «!=» e, in ordine di testo, il secondo modello diventa
# m0014 (stesso testo di prima, solo rinumerato). 10.3.12 (audit 10.3.12, A2-R1b e A1-N2): i 3 modelli nuovi del
# Registro Comandi e Scelte spostano di 3 dal quinto in poi (stessi testi, controllato modello per modello).
# 10.3.13 (audit della 10.3.12 pubblicata, B1-N4, B1-N5, B1-N2): nel Registro Comandi e Scelte 6 modelli nuovi (comandi
# in viaggio) e 2 tolti (variabili ``scelta`` ed ``eseguito``); in ordine di testo spostano di 3 dal quinto al decimo e
# di 4 gli ultimi tre (stessi testi, controllato modello per modello).
# 10.3.13 (audit B1-N1, B1-N3, B1-X3): i 12 modelli nuovi dei cicli del riavvio degli Inquinanti (SCELTA salvo la Velocità 0)
# vengono prima degli ultimi due e li spostano di 12 (stessi testi); i modelli del Rimando restano agli stessi numeri.
# 10.3.13 (audit B1-N3, GEM|354 e GEM|2684): il modello nuovo del Rimando (la variabile ``pari_alla_scelta``) sposta
# di 1 gli ultimi tre (m0425, m0877 e m1046; stessi testi, controllato).
# Unione 10.3.13 (Registro + allerte): i primi dieci come il Registro, gli ultimi tre spostati di 4 + 13
# (stessi testi, controllato).
# 10.3.13 (audit B1-X2 e B1-X4): i 18 modelli nuovi (velocità scelta dopo l'evento che fa ripartire gli Inquinanti,
# velocità tenuta alla fine del Δ Temp. e delle allerte con un'attesa, condizione nuova del Rimando) spostano di 1 dal
# quinto all'undicesimo e di 18 gli ultimi due (stessi testi, controllato modello per modello).
# 10.3.13 (audit B1-X1): i 5 modelli nuovi del Rimando (i comandi mandati nello stesso istante del primo rimando e
# l'attesa del loro arrivo) spostano di 1 dal quinto al decimo e di 5 gli ultimi tre (stessi testi, controllato
# modello per modello).
# Dopo l'unione di B1-X2/B1-X4 e B1-X1: +2 dal quinto al decimo, +6 l'undicesimo, +23 gli ultimi due (le due
# serie sopra sommate, stessi testi).
# Unione 10.3.13 (Rimando della Scelta, RCN|696): il modello nuovo del Rimando (la variabile ``nuovi_in_viaggio``)
# sposta di 1 dal quinto all'ultimo (stessi testi, controllato modello per modello).
# 10.3.14 (C2-N5): m0906 -> m0910 e m1075 -> m1079 (4 testi nuovi prima: i nomi dei due passi nuovi dei cicli di
# ripetizione, con 4,05 e 5,05 Secondi)
# Unione 10.3.14 (C1-N1, C1-N4, C1-N8 con C2-N5): m0910 -> m0916 e m1079 -> m1085 (6 testi nuovi prima, della fine
# delle allerte; stessi testi, controllato modello per modello)
# 10.3.14 (audit della 10.3.13 pubblicata, C1-N9, C1-N7, RZD|2108 e giro di 4,05 s del Rimando della Scelta, C1-N6,
# C1-N2): i 20 testi nuovi spostano di 8 dal quinto al decimo, di 10 l'undicesimo e di 20 gli ultimi due (stessi testi,
# controllato modello per modello contro la 10.3.13).
# Unione 10.3.14 (F1, F3, F4, F5 con F2): dalla 10.3.13 +8 dal quinto al decimo, +11 l'undicesimo e +28 gli ultimi
# due (stessi testi, controllato modello per modello contro la 10.3.13 e il ramo di F2 con il test temporaneo
# test_zz_dump_f2.py di F2, poi tolto).
# 10.3.14 (R2, Velocità 0 nello stesso decimo del comando): +1 dal quinto all'undicesimo e +23 gli ultimi due (stessi
# testi, controllato modello per modello contro il codice di prima: stesso sorgente)
# 10.3.14 (correzione R1 del Registro Comandi e Scelte, classe R2): il modello nuovo del Registro (la variabile
# ``tasto_non_eseguito``) sposta di 1 dal quinto all'ultimo (spostamento uguale per tutti; testi non ricontrollati
# modello per modello). 10.3.14 (correzione R1, Inquinanti: tasto della finestra Telecomando mai letto): i 4 modelli
# nuovi della fine degli Inquinanti spostano di 4 gli ultimi due.
# Unione 10.3.14 di R1 con R2: +2 dal quinto all'undicesimo e +28 gli ultimi due (13 testi identici, nello stesso
# ordine, a quelli dell'unione con F2: controllato modello per modello con il test temporaneo di F2).
# 10.3.14 (verifica finale, W-2 e W-3): il modello nuovo del Rimando della Scelta (``zero_vista`` del primo giro) sposta
# di 1 dal quinto all'ultimo (stessi testi).
# 10.3.15 (giri 1-5): i modelli nuovi spostano gli indici e 3 modelli nuovi leggono un timer (conteggio aggiornato
# con il package di bff459f).
# 10.3.15 giro 7 (g7-g, D-G1 e D-G2): i modelli nuovi spostano gli indici e ``interruttore_spento_dopo_la_scelta`` del
# Rimando della Scelta (m0446: legge ``last_changed`` di uno stato preso da un elenco, che potrebbe essere un timer) va
# ai timer del motore. Unione del giro 7 (fasce, interruttori, Free, Black-Out, due scelte): i modelli nuovi spostano
# gli indici (stessi 17 modelli instradati).
# 10.3.15 giro 8 (g8-c1): + 1 dopo m0431 (``tasto_prima_in_viaggio`` del Rimando della Scelta, modello nuovo). Unione
# del giro 8 (due scelte, Free sospesa, memorie dell'Umidità e degli Inquinanti): i modelli nuovi spostano gli indici
# (stessi 17 modelli instradati).
# 10.3.15 giro 9 (g9-c1): + 1 da m0412 (``arrivo_comando_gia_letto`` del Registro Comandi e Scelte, modello nuovo).
# Unione del giro 9 (Registro, QC2, QC5, G4, Free con il comando dell'avviso in viaggio): i modelli nuovi spostano gli
# indici (stessi 17 modelli instradati).
# 10.3.15 giro 10 (g10-c1): + 4 da m0413 (G2 nel Rimando della Scelta: variabile ``qc1_zero_all_inizio``, condizione e
# due bersagli del passo nuovo; stessi 17 modelli instradati). Unione del giro 10 (g10-f: passo nuovo del ripristino
# del Black-Out e D-F2): + 9 dopo m0478 (stessi 17 modelli instradati).
# 10.3.15 giro 11 (g11-c5): + 6 modelli (QC5 nel Rimando della Scelta: variabile ``qc5_dopo_lo_scadere`` e le 5
# variabili del passo nuovo nell'attesa del comando in viaggio): gli indici si spostano (stessi 17 modelli instradati).
# Unione del giro 11: + 1 (g11-c, G5: condizione nuova del ramo «Umidità ON Vel. 0») e + 1 da m0682 (g11-f, condizione
# «Velocità scelta dall'utente prima del ripristino» degli 8 rami del Black-Out, testo nuovo: legge con ``is_state`` le
# spie delle allerte prese da un elenco, che potrebbero essere timer: va ai timer del motore; il vecchio testo resta nel
# ritorno della Fascia del Calendario): 18 modelli instradati.
# 10.3.15 giro 12 (g12-c5, QC5 con la scelta dall'App): + 3 da m0682 (le 3 variabili nuove della rilettura allo
# scadere; stessi 18 modelli instradati). Unione del giro 12: - 1 dopo m0685 (g12-f, la condizione della scelta nel
# ritorno della Fascia del Calendario ha ora lo stesso testo degli 8 rami del Black-Out; stessi 18 modelli instradati).
# 10.3.15 giro 13 (g13-c): + 2 dopo m0897 (until e controllo dopo il ciclo dei 2 cicli «PdR Vel. 0 con Spia Free»,
# testo nuovo; stessi 18 modelli instradati).
# 10.3.15 giro 13 (g13-f2, QF2 = A): + m0684, la condizione del ramo «Velocità scelta prima del Ripristino» legge la
# spia del Black-Out della velocità scelta con un nome calcolato ('input_boolean.vmc_master_spia_velocita_' ~ ...);
# + 1 da m0685 (la condizione della Velocità 0 per gli Inquinanti nello stesso ramo): 19 modelli instradati.
# 10.3.15 giro 14 (g14-e): +2 dopo m0742, i due modelli nuovi m0743 e m0744 del passo «[QE4 = A, QE6 = A]»
# Unione del giro 14: + 1 da m0422 (g14-c, ``invio_tasto_di_prima`` del Rimando della Scelta) e + 1 da m0684 (g14-fc,
# la variabile «lettura_ripartenza_black_out» in cima alle azioni); stessi 19 modelli instradati.
# 10.3.15 giro 16 (g16-u): + 1 da m0499 (la variabile «umidita_partita_in_moto» in cima alle azioni): gli
# instradati da m0686 si spostano di 1; stessi 19 modelli instradati (stessi testi, verificato con la traduzione).
# 10.3.15 giro 22 (g22-d, DQ5): + 1 da m0757 (la variabile «ritorno_a_0_da_tenere» della ripresa degli Inquinanti) e
# + 1 da m0791 (la condizione «not ritorno_a_0_da_tenere» dei 4 rami «Velocità diversa da 0»): gli instradati da
# m0903 si spostano di 2; stessi 19 modelli instradati (stessi testi, verificato con la traduzione).
# 10.3.15 giro 25 (g25-d): + 1 da m0431, la condizione del passo nuovo del Rimando della Scelta (Velocità 1 scelta
# prima dell'inizio del Δ Temp.: legge l'istante di inizio della spia del Δ Temp.), che è instradata anche lei: gli
# instradati da m0432 si spostano di 1; 20 modelli instradati (gli altri 19 con gli stessi testi).
# Unione del giro «tre scelte» T1: + 4 e + 1 di f3 (Registro e Rimando, prima di m0423 e di m0469) e + 1 di f1 (fine
# degli Inquinanti, m0807 della base): gli instradati da m0423 si spostano di 4, da m0469 di 5, da m0807 di 6.
# Tre scelte T1 (f1): + 1 da m0807 (la variabile «velocita_1_cambiata_non_memorizzata» della fine degli Inquinanti, non
# instradata: legge solo entità con il nome scritto): gli instradati da m0906 si spostano di 1; stessi 20 modelli
# instradati (stessi testi, verificato con la traduzione).
# Tre scelte T1 (f3): + 4 nel Registro Comandi e Scelte (le variabili «latenza_su_tasto», «tasto_ripetuto» e
# «tasto_gia_scelto» e la condizione del comando senza utente) e + 1 nel Rimando della Scelta (la variabile
# «invio_tasto_ripetuto», prima di m0469): gli instradati da m0423 si spostano di 4, quelli da m0469 di 5; stessi 20
# modelli instradati (lista presa dalla traduzione con timer_motore).
# Tre scelte T2 (r2): + 3 nel Registro Comandi e Scelte (i valori della scelta di prima scritti nei rami del tasto e
# della lettura e la condizione del ramo nuovo della velocità letta scelta prima del tasto ancora in viaggio): gli
# instradati da m0427 si spostano di 3; stessi 20 modelli instradati (lista presa dalla traduzione con timer_motore).
# Quattro scelte Q1: + 1 nel Rimando della Scelta (f7, la variabile «tasto_vecchio_in_viaggio», prima di m0477) e + 5
# negli Inquinanti (f3, il passo nuovo del riavvio dalla Velocità 0 nuova, prima di m0915): gli instradati da m0477 si
# spostano di 1, quelli da m0915 di 6; stessi 20 modelli instradati (lista presa dalla traduzione con timer_motore).
# Quattro scelte Q2 (D2): + 3 nell'Automazione VMC Master (i due valori dell'evento allo scadere di un'attesa, scritti
# allo scadere e alla decisione, e la condizione del passo della decisione, prima di m0697): gli instradati da m0697 si
# spostano di 3; stessi 20 modelli instradati (lista presa dalla traduzione con timer_motore).
# Quattro scelte Q4 (U1): + 1 nell'Automazione VMC Master (il valore dell'ora dell'avvio dell'Umidità partita in moto,
# scritto all'avvio dell'Umidità, prima di m1085): gli instradati da m1085 si spostano di 1; stessi 20 modelli
# instradati (lista presa dalla traduzione con timer_motore).
# Quattro scelte Q4 (g2): + 1 nell'Automazione VMC Master (la condizione della rilettura allo scadere dell'attesa della
# Velocità 0 scelta di nuovo, dopo m0924 in ordine di testo): gli ultimi tre instradati si spostano di 1; stessi 20
# modelli instradati (lista presa dalla traduzione con timer_motore).
# Quattro scelte Q6 (Q6C-4): l'unione dei giri Q4 (80543a3) ha tenuto la lista di un solo ramo: con U1 (+ 1 prima di
# m1085) e g2 (+ 1 dopo m0924) insieme gli ultimi tre instradati si spostano di 2 (m1087, m1091, m1271). Quattro scelte
# Q5 (Q5b FM): + 1 nel Registro Comandi e Scelte (il valore dell'ultima scelta nel ramo della velocità letta, prima di
# m0368): gli instradati da m0430 si spostano di 1; stessi 20 modelli instradati (lista presa dalla traduzione con
# timer_motore sull'unione fa35a8f; prima m0430 ... m0924, m1086, m1090, m1270).
# Quattro scelte Q6 (unione Q6a, Q6b, Q6c): + 2 nel Registro Comandi e Scelte (Q6b FG-b: la condizione e il valore del
# ramo nuovo che riscrive uguale la scelta di prima, prima di m0431): gli instradati da m0431 si spostano di 2; stessi
# 20 modelli instradati (lista presa dalla traduzione con timer_motore sull'unione; prima m0431 ... m1272).
# Quattro scelte Q7 (giro Q7a): + 10 modelli nel Rimando della Scelta (FZ, W4: la regola QC1 in un ciclo, prima di
# m0433) e + 2 nell'Automazione VMC Master (FZ-C, prima di m0927): gli instradati da m0433 si spostano di 10, da m0927
# di 12; stessi 20 modelli instradati (lista presa dalla traduzione con timer_motore sul ramo t9/q7a; prima m0433 ...
# m0705, m0927 ... m1274).
# Quattro scelte Q7 (Q7B-1): + 1 nel Rimando della Scelta (la variabile «avvio_umidita_alla_scelta», prima di m0481 in
# ordine di testo): gli instradati da m0481 si spostano di 1; stessi 20 modelli instradati (lista presa dalla
# traduzione con timer_motore; prima m0481 ... m1274).
# Unione Q7 (Q7a + Q7b): da m0481 di Q6 si sommano i +10 di Q7a e il +1 di Q7B-1 (m0492, m0509, m0714, m0716), da
# m0927 anche i +2 di Q7a (m0940 ... m1287); stessi 20 modelli instradati (lista presa dalla traduzione con
# timer_motore sull'unione).
# Quattro scelte Q10 (unione del giro Q10): i due spostamenti insieme, + 5 da m0443 e + 6 da m0492 (giro Q10b) e
# + 2 da m0714 (giro Q10a, prima di m0714 nell'Automazione VMC Master): da m0714 + 8; stessi 20 modelli instradati
# (lista presa dalla traduzione con timer_motore sull'unione; prima, sui due rami, quelle qui sotto).
# Quattro scelte Q10 (giro Q10b): + 5 modelli nel Registro Comandi e Scelte (Q10B-2, passo nuovo della memoria
# dell'allerta per l'ultima scelta, prima di m0443 in ordine di testo) e + 1 nel Rimando della Scelta (Q10B-3, la
# variabile «velocita_1_durante_il_delta», prima di m0492): gli instradati da m0443 si spostano di 5, da m0492 di 6;
# stessi 20 modelli instradati (lista presa dalla traduzione con timer_motore sul ramo t12/q10b; prima m0443 ... m0467,
# m0492 ... m1287).
# Quattro scelte Q10 (Q10A-6): + 2 nell'Automazione VMC Master (l'attesa di una lettura nuova e la condizione della
# rilettura senza lettura nuova nella rilettura allo scadere, prima di m0714 in ordine di testo): gli instradati da
# m0714 si spostano di 2; stessi 20 modelli instradati (lista presa dalla traduzione con timer_motore sul ramo
# t12/q10a; prima m0714, m0716, m0940, m1103, m1107, m1287).
# Quattro scelte Q10 (Q10U-6): + 2 nell'Automazione VMC Master (la variabile «qc5_secondi_al_giro» e il tempo calcolato
# dell'attesa di una lettura nuova nella rilettura allo scadere, prima di m0722 in ordine di testo): gli instradati da
# m0722 si spostano di 2; stessi 20 modelli instradati (lista presa dalla traduzione con timer_motore; prima m0722,
# m0724, m0948, m1111, m1115, m1295).
# Quattro scelte Q11 (Q11A-4): + 7 testi nuovi nell'Automazione VMC Master (il TIMING dei 7 trigger della memoria del
# Lim. Δ PdR, prima di m1297 in ordine di testo): l'ultimo instradato si sposta di 7; stessi 20 modelli instradati
# (lista presa dalla traduzione con timer_motore; prima m1297).
INSTRADATI = ["m0012", "m0014", "m0350", "m0353", "m0448", "m0456", "m0458", "m0462", "m0463", "m0468", "m0470",
              "m0472", "m0498", "m0515", "m0724", "m0726", "m0950", "m1113", "m1117", "m1304"]


async def test_il_package_con_i_timer_del_motore(hass: HomeAssistant) -> None:
    """Le sole differenze del package tradotto con ``timer_motore``, contate."""
    automazioni, script = leggi_package()
    jinja, _, modelli, motore = await traduzione(hass, automazioni, script)
    spento = await traduzione(hass, automazioni, script, timer_motore=False)
    assert spento[2:] == (modelli, motore)
    assert not jinja.instradati
    jinja_t, _, modelli_t, motore_t = await traduzione(
        hass, automazioni, script, timer_motore=True
    )
    assert sorted(jinja_t.instradati) == INSTRADATI

    # servizi
    assert Counter(re.findall(r"r\.servizio\('timer\.(\w+)'", motore)) == {
        "start": 10,
        "cancel": 6,
    }
    assert Counter(re.findall(r"r\.servizio\('motore_timer\.(\w+)'", motore_t)) == {
        "start": 10,
        "cancel": 6,
    }
    assert not re.findall(r"r\.servizio\('timer\.", motore_t)
    # trigger
    trigger = (
        "{'event_type': [c.statico('timer.finished')], 'id': 'scaduto', 'platform': "
    )
    assert motore.count(trigger + "'event'}") == 1
    assert motore_t.count(trigger + "'motore_timer'}") == 1
    assert motore_t.count("'platform': 'motore_timer'") == 1
    # letture
    letture = Counter(re.findall(r"c\.timer\.(\w+)", modelli_t))
    # 10.3.12: + 3 is_state del Rimando della Scelta (la memoria dell'allerta, m0382, m0385, m0386);
    # 10.3.12 (audit 10.3.12, A1-N7): + 2, la memoria della nuova allerta (m0386, m0387); A1-N3: + 1, la
    # memoria dell'allerta in corso dopo un comando nuovo (m0382)
    # 10.3.15 (giri 1-5): + 3 is_state con l'entità composta nel modello (non si sa prima se è un timer), nei 3 modelli
    # nuovi instradati
    # 10.3.15 giro 7 (g7-g): +1 is_state, ``interruttori_alla_scelta`` del Rimando della Scelta (interruttore preso da
    # un elenco)
    # Unione del giro 11 (g11-f): +1 is_state, la condizione nuova «Velocità scelta dall'utente prima del ripristino»
    # degli 8 rami del Black-Out (m0682, spie delle allerte prese da un elenco); già così su cfce72d (contato dal giro 12)
    # 10.3.15 giro 13 (g13-f2): is_state + 1 (m0684, la spia del Black-Out della velocità scelta con un nome calcolato)
    # 10.3.15 giro 25 (g25-d): is_state + 1 (m0431, la memoria dell'allerta nella condizione del passo nuovo del Rimando
    # della Scelta, Velocità 1 scelta prima dell'inizio del Δ Temp.)
    assert letture == {"states": 2, "stati": 2, "state_attr": 2, "is_state": 16}
    assert "c.timer." not in modelli

    # nient'altro: tolte le differenze contate, il testo è lo stesso
    assert (
        motore_t.replace("r.servizio('motore_timer.", "r.servizio('timer.").replace(
            trigger + "'motore_timer'}", trigger + "'event'}"
        )
        == motore
    )
    indietro = modelli_t
    for nome in ("states(", "state_attr(", "is_state("):
        indietro = indietro.replace(f"c.timer.{nome}", f"c.{nome}")
    assert indietro.replace("c.timer.stati", "c.states") == modelli


async def test_con_gli_script_interni_le_stesse_differenze(hass: HomeAssistant) -> None:
    """Con gli script e i comandi dentro il motore (``comandi=``) ``timer_motore`` cambia
    le stesse cose e nient'altro: i due parametri sono indipendenti."""
    automazioni, script = leggi_package()
    comandi = leggi_comandi()
    _, _, modelli, motore = await traduzione(hass, automazioni, script, comandi=comandi)
    jinja_t, _, modelli_t, motore_t = await traduzione(
        hass, automazioni, script, comandi=comandi, timer_motore=True
    )
    assert sorted(jinja_t.instradati) == INSTRADATI
    assert Counter(re.findall(r"r\.servizio\('motore_timer\.(\w+)'", motore_t)) == {
        "start": 10,
        "cancel": 6,
    }
    assert motore_t.count("'platform': 'motore_timer'") == 1
    assert "def comandi(c):" in motore_t
    trigger = (
        "{'event_type': [c.statico('timer.finished')], 'id': 'scaduto', 'platform': "
    )
    assert (
        motore_t.replace("r.servizio('motore_timer.", "r.servizio('timer.").replace(
            trigger + "'motore_timer'}", trigger + "'event'}"
        )
        == motore
    )
    indietro = modelli_t
    for nome in ("states(", "state_attr(", "is_state("):
        indietro = indietro.replace(f"c.timer.{nome}", f"c.{nome}")
    assert indietro.replace("c.timer.stati", "c.states") == modelli


async def test_la_mappa_dei_nomi_non_rinomina_i_timer(hass: HomeAssistant) -> None:
    """Con ``timer_motore`` i timer tengono il loro entity_id: la mappa dei nomi non può
    cambiarli."""
    rinomina = Rinomina(
        {"timer.vmc_master_lettura_ping": "sensor.vmc_master_lettura_ping"}
    )
    with pytest.raises(ValueError, match="timer_motore"):
        await traduzione(hass, [], {}, rinomina=rinomina, timer_motore=True)


def _automazione(**parti: Any) -> dict[str, Any]:
    return {
        "id": "prova",
        "alias": "Prova",
        "triggers": [{"trigger": "event", "event_type": "prova"}],
        "actions": [{"delay": 1}],
        **parti,
    }


def _variabile(modello: str) -> dict[str, Any]:
    return _automazione(actions=[{"variables": {"x": modello}}])


TIMER = "timer.vmc_master_lettura_ping"

NON_TRADUCIBILI: dict[str, dict[str, Any]] = {
    "trigger_state": _automazione(
        triggers=[{"trigger": "state", "entity_id": TIMER, "to": "active"}]
    ),
    "trigger_numeric_state": _automazione(
        triggers=[{"trigger": "numeric_state", "entity_id": TIMER, "above": 1}]
    ),
    "trigger_template": _automazione(
        triggers=[
            {
                "trigger": "template",
                "value_template": f"{{{{ is_state('{TIMER}', 'idle') }}}}",
            }
        ]
    ),
    "condizione_state": _automazione(
        conditions=[{"condition": "state", "entity_id": TIMER, "state": "idle"}]
    ),
    "wait_template": _automazione(
        actions=[{"wait_template": f"{{{{ states('{TIMER}') == 'idle' }}}}"}]
    ),
    "trigger_call_service_senza_dominio": _automazione(
        triggers=[{"trigger": "event", "event_type": "call_service"}]
    ),
    "trigger_call_service_dei_timer": _automazione(
        triggers=[
            {
                "trigger": "event",
                "event_type": "call_service",
                "event_data": {"domain": "timer"},
            }
        ]
    ),
    "trigger_evento_dinamico_senza_dominio": _automazione(
        triggers=[{"trigger": "event", "event_type": "{{ 'call_' ~ 'service' }}"}]
    ),
    "servizio_sconosciuto": _automazione(
        actions=[{"action": "timer.reload", "data": {}}]
    ),
    "states_timer": _variabile("{{ states.timer | count }}"),
    "tutti_gli_stati": _variabile("{{ states | count }}"),
    "expand": _variabile(f"{{{{ expand('{TIMER}') | count }}}}"),
    "integration_entities": _variabile("{{ integration_entities('timer') }}"),
}


@pytest.mark.parametrize("nome", sorted(NON_TRADUCIBILI))
async def test_quello_che_i_timer_del_motore_non_sanno_fare(
    hass: HomeAssistant, nome: str
) -> None:
    """Si traduce senza ``timer_motore``, ferma la traduzione con ``timer_motore``."""
    automazione = NON_TRADUCIBILI[nome]
    await traduzione(hass, [automazione], {})
    with pytest.raises(NonTraducibile):
        await traduzione(hass, [automazione], {}, timer_motore=True)


# modello -> instradato (passa da ``c.timer``)
LETTURE: dict[str, bool] = {
    f"{{{{ states('{TIMER}') }}}}": True,
    f"{{{{ is_state('{TIMER}', 'active') }}}}": True,
    f"{{{{ state_attr('{TIMER}', 'finishes_at') }}}}": True,
    f"{{{{ '{TIMER}' | states }}}}": True,
    f"{{{{ '{TIMER}' is is_state('idle') }}}}": True,
    f"{{{{ states['{TIMER}'].state }}}}": True,
    f"{{{{ states.{TIMER}.last_changed }}}}": True,
    "{{ states(x) }}": True,
    "{{ states('timer.vmc_master_' ~ x) }}": True,
    "{{ states('sensor.vmc_master_t') }}": False,
    "{{ states('sensor.' ~ x) }}": False,
    "{{ is_state('input_boolean.vmc_master_a', 'on') }}": False,
    "{{ states.sensor.vmc_master_t.state }}": False,
    "{{ states['sensor.vmc_master_t'].state }}": False,
    "{{ integration_entities('mobile_app') | select('is_state', 'on') | list }}": False,
    "{{ now() }}": False,
}


@pytest.mark.parametrize("modello", list(LETTURE), ids=range(len(LETTURE)))
async def test_letture_che_passano_dai_timer_del_motore(
    hass: HomeAssistant, modello: str
) -> None:
    """Passano da ``c.timer`` solo le letture che possono riguardare un timer
    (``c.timer`` manda a Home Assistant quelle che non lo riguardano)."""
    jinja, _, modelli, _ = await traduzione(
        hass, [_variabile(modello)], {}, timer_motore=True
    )
    assert bool(jinja.instradati) is LETTURE[modello]
    assert ("c.timer." in modelli) is LETTURE[modello]
