"""L'inventario degli aiutanti (fase 4) è aggiornato e i suoi conti tornano.

Con ``VMC_RIGENERA=1`` il test riscrive i file ``inventario_aiutanti*``.
"""

from __future__ import annotations

import os
import re
from collections import Counter

from homeassistant.core import HomeAssistant

from .inventario_aiutanti import (
    DOMINI_SIMILI,
    QUI,
    Inventario,
    inventario,
    leggi_fase1,
    uscite,
)

_FATTO: list[Inventario] = []


async def _inventario(hass: HomeAssistant) -> Inventario:
    """L'inventario, calcolato una volta sola per processo."""
    if not _FATTO:
        _FATTO.append(await inventario(hass))
    return _FATTO[0]


async def test_inventario_aggiornato(hass: HomeAssistant) -> None:
    """I file dell'inventario sono quelli che lo script scrive oggi."""
    testi = uscite(await _inventario(hass))
    if os.environ.get("VMC_RIGENERA"):
        for nome, testo in testi.items():
            (QUI / nome).write_text(testo, encoding="utf-8")
    vecchi = [
        nome
        for nome, testo in testi.items()
        if not (QUI / nome).exists() or (QUI / nome).read_text("utf-8") != testo
    ]
    assert not vecchi, f"da rigenerare (VMC_RIGENERA=1): {vecchi}"


async def test_le_voci_sono_quelle_della_fase_1(hass: HomeAssistant) -> None:
    """Le 348 voci «da aiutante» del package sono quelle dell'inventario approvato (10.3.7: +1,
    il valore interno con i contesti delle ultime corse della finestra Opzioni; 10.3.12: +1, la
    data del giorno dei totali dell'aria scambiata; 10.3.13: +1, i comandi e i tasti in viaggio
    verso la VMC del Registro Comandi e Scelte; tre scelte T2 (r2): +1, la scelta di velocità
    dell'utente di prima del Registro Comandi e Scelte; quattro scelte Q2 (D2): +1, l'evento allo scadere di
    un'attesa dell'Automazione VMC Master; quattro scelte Q4 (U1): +1, l'ora dell'avvio dell'Umidità partita in
    moto)."""
    inv = await _inventario(hass)
    fase1 = leggi_fase1()
    del_package = {e for e, tipo in inv.entita.items() if tipo in DOMINI_SIMILI}
    assert set(fase1) == del_package
    assert Counter(riga["Tipo oggi"] for riga in fase1.values()) == {
        "input_boolean": 115,
        "input_number": 43,
        "input_text": 44,  # quattro scelte Q4 (U1): + l'avvio dell'Umidità partita in moto; quattro scelte Q2 (D2): + l'evento allo scadere di un'attesa dell'automazione
        "input_select": 15,
        "input_datetime": 30,
        "timer": 34,
        "script": 51,
        "shell_command": 16,
    }
    interne = [r for r in fase1.values() if r["Domani"].startswith("interna")]
    # con le 13 automazioni del motore fanno le 123 voci «interne»; dalla b46 3 voci sono
    # tolte (il campo «Cambia IP VMC», il suo esito e il comando che scriveva l'IP); 10.3.13: +1, i comandi
    # in viaggio verso la VMC del Registro Comandi e Scelte; tre scelte T2 (r2): +1, la scelta di velocità dell'utente
    # di prima del Registro Comandi e Scelte; quattro scelte Q2 (D2): +1, l'evento allo scadere di un'attesa
    # dell'Automazione VMC Master; quattro scelte Q4 (U1): +1, l'ora dell'avvio dell'Umidità partita in moto
    assert len(interne) == 114
    assert sum(r["Domani"] == "tolta" for r in fase1.values()) == 3


async def test_i_conti_tornano_con_il_testo(hass: HomeAssistant) -> None:
    """Controllo indipendente: per ogni entità del package, le volte che il suo
    entity_id è scritto nei modelli (cercato nel testo, senza i commenti di Jinja) sono
    le letture più le citazioni come costante che l'inventario ha contato dall'albero."""
    inv = await _inventario(hass)
    contate: Counter[str] = Counter()
    for (entita, *_resto), quante in inv.letture.items():
        contate[entita] += quante
    for (entita, _posizione, dove), quante in inv.costanti.items():
        if dove != "costante nella configurazione":
            contate[entita] += quante
    nel_testo: Counter[str] = Counter()
    cerca = re.compile(r"(?<![A-Za-z0-9_])(?:states\.)?([a-z_]+\.[a-z0-9_]+)")
    for sorgente, posti in inv.posti.items():
        senza_commenti = re.sub(r"\{#.*?#\}", "", sorgente, flags=re.DOTALL)
        for trovato in cerca.finditer(senza_commenti.replace("\\.", ".")):
            if trovato.group(1) in inv.entita:
                nel_testo[trovato.group(1)] += posti
    assert nel_testo == contate
    assert sum(contate.values()) > 25000


async def test_i_totali_principali(hass: HomeAssistant) -> None:
    """I numeri che il resoconto della fase 4 cita."""
    inv = await _inventario(hass)
    assert {k: v for k, v in inv.trigger.items() if " " not in k} == {
        "template": 437,  # 10.3.15 giro 9 (D_SCELTA_FREE): +4, i trigger gemelli dei 4 avvisi della Free (Free scelta con il comando dell'avviso in viaggio)
        # 10.3.1: +1, Invio Notifica Audio acceso riverifica il Media Player; 10.3.2: +2, Invio
        # Notifica e Invio Notifica Audio spenti tolgono le loro notifiche; 10.3.12 (audit 10.3.12,
        # A2-R1b): +1, il Registro Comandi e Scelte ascolta anche la lettura fallita dopo una lettura valida
        # 10.3.15 giro 13 (g13-f2, QF2 = A): +6 eventi (tasti delle altre velocità della finestra Telecomando) e +1 stato
        # (velocità letta interpretata) del ramo «Velocità scelta prima del Ripristino»
        "state": 84,
        "event": 24,
        "homeassistant": 6,
        # 10.3.12: -1, i totali dell'aria scambiata si azzerano al cambio di data del trigger
        # di ogni secondo, non più dal trigger delle 00:00:00 (audit A4-N1)
        "time": 2,
        "time_pattern": 2,
    }
    # 10.3.15 giro 13 (g13-f2, QF2 = A): +6, i tasti delle altre velocità della finestra Telecomando nel ramo «Velocità
    # scelta prima del Ripristino»
    assert len(inv.eventi) == 24
    assert Counter(evento[3] for evento in inv.eventi) == {
        "call_service": 23,
        "timer.finished": 1,
    }
    # 10.3.1: +4, le due condizioni e i due titoli della notifica del Media Player; 10.3.2: +7,
    # ``senza_avvisi`` dei 7 rilanci «Save Selected … Entity», +1 il notification_id
    # ``{{ repeat.item }}`` delle notifiche tolte spegnendo Invio Notifica; 10.3.7: +1, il valore
    # con i contesti delle ultime corse della finestra Opzioni; 10.3.12: +1, la variabile ``ultima``
    # del Registro Comandi e Scelte (l'ultima velocità letta, per la prima lettura dopo letture fallite);
    # +9 nel Rimando della Scelta (variabili ``chiave``, ``allerta`` e ``memoria``, le condizioni della
    # scelta da segnare per l'allerta, dell'attesa della sua memoria, del segno da togliere e del rimando,
    # i due valori scritti nell'Ultima Scelta di Velocità dell'Utente); +215, la variabile
    # ``ora_prima_del_comando`` accanto a ogni ``vel_prima_del_comando`` (213 + 2): la scelta
    # dell'utente registrata dopo il comando ferma il ciclo di conferma (A1-R2); +4 nell'aria scambiata
    # (A4-N1): le variabili ``giorno_trigger`` e ``giorno_totali``, le due condizioni del giorno nuovo e
    # della prima data al posto delle due su ``trigger.platform`` del trigger delle 00:00:00, i due
    # valori della data salvata; 10.3.12 (audit 10.3.12, A4-X2): +2, il ricambio completato con «0 secondi»
    # somma anche l'incremento del secondo al totale (bersaglio e valore, gli stessi testi del ramo dopo);
    # audit 10.3.12, A1-N7: +5 nel Rimando della Scelta (variabili ``superiore`` e
    # ``memoria_superiore``, la condizione del segno per la nuova allerta, il valore scritto, l'attesa della sua memoria);
    # audit 10.3.12, A1-N3: +8 nel Rimando della Scelta (variabili ``allerta_scelta``, ``nuovi``, ``attesi``,
    # ``ultimo``, ``allerta_ora``, ``memoria_ora`` e ``segna_subito``, la condizione dell'attesa del comando nuovo);
    # audit 10.3.12, A1-N4: +4 nella fine del Congelamento (la variabile ``scelta_fine_congelamento``, la sua
    # condizione, le due memorie del cambio)
    # 10.3.12 (audit 10.3.12, A2-R1b): +2 nel Registro Comandi e Scelte, la condizione e il valore
    # dell'ultima velocità letta annotata alla lettura fallita con il Registro vuoto; 10.3.12 (audit
    # 10.3.12, A1-N2): +1, la variabile ``eseguito`` del Registro (ultimo comando già eseguito)
    # 10.3.13 (audit della 10.3.12 pubblicata, B1-N4, B1-N5, B1-N2): +4 nel Registro Comandi e Scelte, -2 le
    # variabili ``scelta`` ed ``eseguito`` (la condizione della scelta cambia testo, resta una), +6 le variabili
    # ``in_viaggio``, ``latenza`` e ``spiegata``, i comandi in viaggio aggiornati dalla lettura, la condizione e il
    # valore del comando o tasto messo in viaggio
    # 10.3.13 (audit B1-N3, GEM|354 e GEM|2684): +1, la variabile ``pari_alla_scelta`` del Rimando della Scelta (i
    # comandi in viaggio annotati nello stesso decimo di secondo della scelta)
    # 10.3.13 (audit B1-X2 e B1-X4): +20 (9 condizioni, 5 variabili, 4 bersagli, 1 nome e 1 dato del servizio) nei
    # passi nuovi dell'Automazione VMC Master (la velocità scelta dopo il ripristino di fine Congelamento o Δ Temp.
    # all'arrivo degli Inquinanti, la velocità scelta durante il Δ Temp. e tenuta alla sua fine, la velocità tenuta
    # alla fine delle allerte con un'attesa e il suo ciclo di conferma) e nella condizione nuova del Rimando della
    # Scelta (la velocità dell'allerta scelta nell'attesa della fine non si rimanda)
    # 10.3.13 (audit B1-X1): +5 nel Rimando della Scelta, le variabili ``comandi_alla_decisione`` e ``contemporanei``
    # (valore iniziale e comandi mandati nello stesso istante del primo rimando), la condizione e la fine dell'attesa
    # del loro arrivo (la fine del ciclo dei rimandi cambia testo, resta una)
    # Unione 10.3.13 (Rimando della Scelta, RCN|696): +1 modello e +1 posto (la variabile ``nuovi_in_viaggio``)
    # 10.3.14 (audit della 10.3.13 pubblicata, C1-N1 e C1-N4): +7, la condizione «velocità di avvio scelta
    # nell'attesa della fine dell'Umidità partita da Velocità 0» nei 6 rami della memoria dell'Umidità e la variabile
    # ``velocita_1_scelta_nell_attesa`` della fine degli Inquinanti
    # 10.3.14 (audit C1-N8): +6, nella fine del Congelamento e del Δ Temp. la variabile ``fasce_dentro_l_allerta``
    # (Fasce del Calendario iniziate e finite durante l'allerta), la sua condizione e le Spie delle Fasce da accendere
    # 10.3.14 (audit della 10.3.13 pubblicata, C2-N5): +1716 nei 572 cicli di ripetizione di un comando (212
    # dell'automazione, 360 degli script), le variabili ``ora_invio_comando`` ed ``esito_invio_comando``, la
    # condizione della rilettura solo con il comando arrivato alla VMC e l'attesa dopo la rilettura che tiene il
    # giro di 4,05 s (5,05 s) dall'invio del comando
    # 10.3.14 (audit C1-N9): +1, la variabile ``invio_in_viaggio`` del Rimando della Scelta (la fine dell'attesa del
    # comando in viaggio e la variabile ``ultimo`` cambiano testo); 10.3.14 (audit C1-N6): +1, la variabile
    # ``scelta_nell_attesa`` della fine degli Inquinanti (la condizione della velocità cambiata nell'attesa cambia testo)
    # 10.3.14 (audit C1-N2): +21, le pause dopo una seconda Velocità 0 nei 20 cicli del riavvio degli Inquinanti e nel
    # ciclo del ritorno dell'Umidità alla velocità di avvio; (audit C1-N7): +2 nel Rimando della Scelta, la condizione
    # «nessun comando in viaggio all'avvio» dell'attesa di 1 secondo e ``in_viaggio`` calcolata di nuovo dopo l'attesa;
    # (audit C1-N7, RZD|2108): +4 nel Rimando della Scelta, le variabili del primo giro dell'attesa
    # (``nello_stesso_istante``, ``in_viaggio``, ``pari_alla_scelta``, ``invio_in_viaggio``); (Foglio A27, giro di 4,05
    # s): +3 nel ciclo dei rimandi, ``ora_invio_comando`` (inizio del giro e dopo l'attesa del ripristino contemporaneo)
    # e l'attesa dopo la rilettura; (audit C1-N6, gemella nell'Umidità): +1, la variabile ``scelta_negli_ultimi_secondi``
    # della fine Umidità partita da Velocità 0 (la condizione della velocità cambiata negli ultimi secondi cambia testo)
    # Unione 10.3.14 (F1, F3, F4, F5 con F2): 5265 + 33 di F2 + 1 del giro del Rimando della Scelta nella forma 2 di
    # C2-N5 (la condizione della rilettura solo con il comando arrivato alla VMC)
    # 10.3.14 (R2, Velocità 0 nello stesso decimo del comando): +1, la variabile ``zero_vista`` del Rimando della Scelta
    # (``pari_alla_scelta`` e la sua somma con ``nello_stesso_istante`` cambiano testo)
    # 10.3.14 (correzione R1 del Registro Comandi e Scelte, classe R2): +1, la variabile ``tasto_non_eseguito``
    # 10.3.14 (correzione R1, Inquinanti: tasto della finestra Telecomando mai letto): +4, la variabile
    # ``tasto_mai_letto_inquinanti``, la condizione e i due bersagli della memoria nuova a fine Inquinanti
    # Unione 10.3.14 di R1 con R2: 5300 + 5 di R1
    # 10.3.14 (verifica finale, W-2 e W-3): +1, ``zero_vista`` calcolata di nuovo al primo giro dell'attesa del Rimando
    # della Scelta (Congelamento o Δ Temp. iniziato o finito nello stesso decimo della scelta e annotato dopo l'avvio)
    # 10.3.15 (punto 1, Velocità 0 scelta con gli Inquinanti e Congelamento prima del riavvio): +2, la variabile
    # ``arrivo_comando_inquinanti`` del Congelamento e la sua condizione nell'opzione Velocità 0 (la condizione della
    # regola che azzera la memoria Inquinanti cambia testo, resta una)
    # 10.3.15 (punto 7, tasto nello stesso decimo del ripristino di fine allerta): +1, la variabile
    # ``nell_attesa_alla_scelta`` del Rimando della Scelta (la condizione della velocità dell'allerta scelta nell'attesa,
    # quella dell'attesa di 1 secondo, la ripartenza degli Inquinanti e la rilettura allo scadere di un'attesa
    # cambiano testo)
    # 10.3.15 giro 1 del controllo completo: +5 Δ Temp. (Rimando della Scelta, fine allerta con la scelta: 2
    # condizioni, 1 variabile, 2 bersagli), +16 Umidità (le 2 condizioni nuove negli 8 rami «Umidità ON Vel. X»)
    # 10.3.15 giro 2 (proposte sui punti da decidere): +8 Lim. Δ PdR (avvio unico «PdR Avvio -> Imposta Velocità 0» con la
    # velocità riletta allo scadere, condizioni dei 7 trigger «PdR Vel. X» con l'allerta già avviata), +1 Velocità 0
    # all'avvio di Inquinanti e Umidità (variabile ``zero_in_uso_all_avvio`` del Rimando della Scelta)
    # 10.3.15 giro 4 (g4-rip, memoria dell'Umidità già uguale): +16, la variabile ``memoria_umidita_gia_uguale`` e la
    # condizione dell'«if» che salta il comando ripetuto negli 8 rami «Umidità ON Vel. X»
    # 10.3.15 giro 5 (g5-qp, QP proposta A e G2): +7, la variabile ``qp_zero_per_gli_inquinanti`` nei 6 ripristini di
    # fine Lim. Δ PdR con gli Inquinanti (Velocità 2, 3, 4, Notturna, Iperventilazione, Free Cool./Heat.) e nel Rimando
    # della Scelta (le condizioni dei ripristini, ``allerta_scelta`` e la condizione del riavvio con il Lim. Δ PdR della
    # Velocità 1 cambiano testo, restano tante)
    # 10.3.15 giro 5 (g5-qb9, QB9 proposta A): -7, tolta la condizione «Umidità partita da Velocità 0 e già finita» in
    # testa ai 7 ripristini di fine Lim. Δ PdR (Velocità 1-4, Notturna, Free, Iperventilazione): torna la velocità
    # dell'Umidità e poi l'Umidità finisce con la sua attesa
    # 10.3.15 giro 5 (QB11, fine Umidità con gli Inquinanti in corso): +2, le condizioni nuove dei rami «Spia Umidità
    # OFF» e «Umidità finita con Inquinanti in corso» (i 2 trigger e le loro copie cambiano testo)
    # 10.3.15 giro 7 (g7-e, Classe E): +8 modelli (4 testi nuovi in ognuno dei 2 script delle fasce): le 3 variabili
    # dopo l'attesa di 5 s (Lim. Δ PdR avviato, Inquinanti avviati, Congelamento/Δ Temp. partiti nell'attesa) e la
    # condizione del passo QE7; i 360 template dei rami PdR/Inquinanti cambiano testo (8 testi, restano 8)
    assert sum(inv.modelli.values()) == 5649  # quattro scelte Q10 (Q10U-6): +2, nella rilettura allo scadere dell'Automazione VMC Master la variabile «qc5_secondi_al_giro» e il tempo calcolato dell'attesa di una lettura nuova; quattro scelte Q10 (unione del giro Q10): 5638 + 3 (giro Q10a) + 6 (giro Q10b); quattro scelte Q10 (Q10B-3): +1, la variabile «velocita_1_durante_il_delta» del Rimando della Scelta (la condizione del rimando cambia testo, resta una); quattro scelte Q10 (Q10B-2): +5, nel Registro Comandi e Scelte le variabili «memoria_dell_ultima_scelta» e «memorie_da_spegnere», la condizione e i due bersagli del passo nuovo (durante il Lim. Δ PdR e il Δ Temp. la lettura della velocità dell'allerta presa per l'arrivo di un tasto mandato prima dell'ultima scelta fa memorizzare l'ultima scelta); quattro scelte Q10 (Q10A-6): +3, nella rilettura allo scadere dell'Automazione VMC Master la variabile «qc5_codice_al_giro», l'attesa di una lettura nuova (con il suo timeout) e la condizione della rilettura senza lettura nuova; quattro scelte Q7 (FZ, FZ-C): +12, nel Rimando della Scelta le variabili «qc1_attesa_lettura», «qc1_attesa_secondi», «qc1_lettura_vista» e «qc1_lettura_in_viaggio», la condizione e l'attesa (con il suo timeout) del passo nuovo, la condizione e l'attesa del passo dell'annotazione del tasto della Velocità 0 (W4) e la condizione del ciclo della regola QC1 (10), nell'Automazione VMC Master la variabile «arrivo_tasto_prima_dello_zero» del ramo del Congelamento e la sua condizione nel ramo «Velocità 0» (2); quattro scelte Q7 (Q7B-1): +1, la variabile «avvio_umidita_alla_scelta» del Rimando della Scelta (la velocità di avvio dell'Umidità vista all'istante della scelta); quattro scelte Q6 (FG-B): +2, la condizione e il valore del ramo nuovo del Registro Comandi e Scelte (la scelta di prima riscritta uguale all'arrivo letto di un tasto mandato prima del tasto dell'ultima scelta); quattro scelte Q4 (u1): +1, il valore dell'ora dell'avvio dell'Umidità partita in moto scritto dall'Automazione VMC Master all'avvio dell'Umidità (il TIMING degli 8 trigger della memoria dell'Umidità e la variabile «umidita_partita_in_moto» cambiano testo); quattro scelte Q4 (g2): +2, la condizione e l'attesa della rilettura nuova allo scadere dei 4 secondi della Velocità 0 scelta di nuovo nel riavvio dell'Umidità partita da 0; quattro scelte Q2 (d2): +3, i due valori dell'evento allo scadere scritti dall'Automazione VMC Master (inizio della rilettura e decisione) e la condizione del passo della decisione; quattro scelte Q1 (f7): +1, la variabile «tasto_vecchio_in_viaggio» del Rimando della Scelta; quattro scelte Q1 (f3): +5, le variabili «scelta_al_riavvio» e «attesa_nuova_velocita_0», la condizione e l'attesa del passo nuovo e la condizione dopo l'attesa nel riavvio degli Inquinanti dalla Velocità 0; tre scelte T2 (r2): +4, i valori della scelta di prima scritti dal Registro Comandi e Scelte (tasto, lettura e ramo nuovo della velocità letta scelta prima del tasto ancora in viaggio) e la condizione del ramo nuovo; unione del giro «tre scelte» T1: +1 (f1) +4 (f3); tre scelte T1 (f1): +1, la variabile «velocita_1_cambiata_non_memorizzata» della fine degli Inquinanti; tre scelte T1 (f3): +4, le variabili «latenza_su_tasto» (F3-E), «tasto_gia_scelto» e «tasto_ripetuto» (F3-B) del Registro Comandi e Scelte e «invio_tasto_ripetuto» (F3-B) del Rimando della Scelta; 10.3.15 giro 25 (g25-d): +1, la condizione del passo nuovo del Rimando della Scelta (Velocità 1 scelta prima dell'inizio del Δ Temp. e cancellata da un comando in viaggio: memoria del Δ Temp. subito); 10.3.15 giro 22 (g22-d, DQ5): +5, la variabile «ritorno_a_0_da_tenere» della ripresa degli Inquinanti e la condizione del passo nuovo nei 4 rami «Velocità diversa da 0»; 10.3.15 giro 16 (g16-u): +1, la variabile «umidita_partita_in_moto»; 10.3.15 giro 14 (g14-e, QE4 = A, QE6 = A): +28, la condizione e il valore del passo «[QE4 = A, QE6 = A]» nei 14 rami dell'uscita dalla Fascia del Calendario; 10.3.15: 5306 + 3 (punti 1 e 7) + 21 (giro 1) + 9 (giro 2: PdR 8, Velocità 0 all'avvio 1) + 16 (giro 4) + 7 (giro 5, QP) - 7 (giro 5, QB9) + 2 (giro 5, QB11) + 8 (giro 7, fasce: 3 allerte avviate + QE7, 2 script) + 5 (giro 7, interruttori D-G1/D-G2) + 3 (giro 7, Free) + 4 (giro 7, Black-Out) + 5 (giro 7, due scelte) + 17 (giro 8: Free sospesa 2 = Velocità 0 all'avvio degli Inquinanti e vista dalla ripresa; QC1 del Lim. Δ PdR 3 = condizione e due bersagli del passo nuovo del Rimando; tasto_prima_in_viaggio del Rimando 1; memorie Umidità/Inquinanti 11 = variabile G4/QC3 e 7 condizioni «nulla» dei rami Umidità ON, variabile, condizione e attesa della memoria Inquinanti Velocità 1 di QC6) + 8 (giro 9, D_SCELTA_FREE: i 4 trigger gemelli degli avvisi della Free, condizione e attesa) [unione del giro 9: 5407 + 1 (g9-c1, ``arrivo_comando_gia_letto`` del Registro) + 20 (g9-c2, QC2 ``qc2_velocita_scelta_prima``, QC5 ``qc5`` e G4 nel Rimando)] + 4 (giro 10, g10-c1: G2 nel Rimando = variabile ``qc1_zero_all_inizio``, condizione e due bersagli del passo nuovo) [unione del giro 10: 5432 di g10-c1 + 92 (g10-f: il passo «allerta finita durante l'interruzione» negli 8 rami del ripristino del Black-Out, D-F6 e QF4 A, e la Velocità 0 degli Inquinanti dopo il ritorno, D-F2)] + 6 (giro 11, g11-c5: QC5 nel Rimando = variabile ``qc5_dopo_lo_scadere`` e le 5 variabili del passo nuovo nell'attesa del comando in viaggio) + 1 (giro 11, g11-c: G5, condizione nuova del ramo «Umidità ON Vel. 0») + 3 (giro 12, g12-c5: QC5 con la scelta dall'App, 3 variabili della rilettura allo scadere) + 30 (giro 13, g13-f1: l'attesa della conferma nei 30 cicli del ripristino dopo il Black-Out, timeout del giro come modello nuovo, A23) + 1 (giro 13, g13-f2: la condizione della Velocità 0 scelta prima del ripristino per gli Inquinanti nel ramo «Velocità scelta prima del Ripristino») + 1 (giro 14, g14-c: invio_tasto_di_prima del Rimando, tasto della finestra Telecomando di prima fuori da invio_in_viaggio) + 1 (giro 14, g14-fc: la variabile «lettura_ripartenza_black_out», QF2 = A con l'Umidità)
    # 10.3.1: +1, la condizione «almeno un media player nell'elenco» della notifica; 10.3.2: +1,
    # ``senza_avvisi`` dei rilanci (lo stesso testo nei 7 rami), +1 ``{{ repeat.item }}``; 10.3.7:
    # +1 il valore con i contesti delle ultime corse della finestra Opzioni (il testo dei 7
    # rilanci cambia, resta uno); 10.3.12: +1 la variabile ``ultima`` del Registro Comandi e Scelte, +9 i
    # modelli nuovi del Rimando della Scelta (i 21 trigger di memoria della velocità scelta cambiano testo,
    # restano 21); +3 nell'aria scambiata (A4-N1): 5 testi nuovi (la data del trigger, la data salvata, le
    # due condizioni del giorno nuovo e della prima data, il valore scritto) e 2 tolti (le due condizioni
    # su ``trigger.platform`` del trigger delle 00:00:00)
    # 10.3.12 (audit 10.3.12, A1-N1): +32, i controlli (fine giro e dopo il ciclo) dei 24 cicli che impongono la
    # velocità di un'allerta e memorizzano una velocità: scelta registrata salvo la velocità memorizzata (Congelamento
    # 8 velocità, Δ Temp. 8, Lim. Δ PdR 7: 46 testi nuovi) al posto dei testi di prima (14 non più usati)
    # 10.3.12 (audit 10.3.12, A1-N7): +5, i modelli nuovi del Rimando della Scelta (Congelamento o Δ Temp. iniziato
    # mentre il Rimando aspetta la memoria dell'allerta segnata)
    # 10.3.12 (audit 10.3.12, A1-N3): +8, i testi nuovi del Rimando della Scelta (l'allerta con una velocità
    # memorizzata alla scelta, il calcolo dell'allerta senza la lettura dopo l'attesa, i comandi nuovi e attesi, l'ora
    # dell'ultimo, la memoria dell'allerta in corso, la scelta da segnare subito, l'attesa del comando nuovo; la
    # condizione dopo l'attesa e quella della lettura cambiano testo)
    # 10.3.12 (audit 10.3.12, A1-N4): +4, la velocità scelta durante il Congelamento che diventa la memoria prima del
    # ripristino (la variabile, la sua condizione, la memoria da accendere e quelle da spegnere)
    # 10.3.12 (audit 10.3.12, A2-R1b): +2 nel Registro Comandi e Scelte (condizione e valore dell'ultima
    # velocità letta annotata alla lettura fallita); 10.3.12 (audit 10.3.12, A1-N2): +1 la variabile
    # ``eseguito`` del Registro (la condizione della scelta cambia testo)
    # 10.3.13 (audit della 10.3.12 pubblicata, B1-N4, B1-N5, B1-N2): +4 nel Registro Comandi e Scelte (gli stessi
    # testi contati sopra: 6 nuovi, 2 non più usati; la condizione della scelta cambia testo)
    # 10.3.13 (audit B1-N1): +12, i controlli dei cicli del riavvio degli Inquinanti con SCELTA salvo la
    # Velocità 0 (il ciclo del ritorno dell'Umidità cambia testo); audit B1-N3 e B1-X3: i testi del Rimando
    # della Scelta cambiano senza modelli nuovi; audit B1-N3 (GEM|354 e GEM|2684): +1, la variabile
    # ``pari_alla_scelta`` del Rimando della Scelta
    # 10.3.13 (audit B1-X2 e B1-X4): +18, i testi nuovi dei modelli contati sopra (20 modelli, 2 testi uguali)
    # 10.3.13 (audit B1-X1): +5, gli stessi testi nuovi del Rimando della Scelta contati sopra (la fine del ciclo dei
    # rimandi cambia testo)
    # 10.3.14 (audit C1-N1 e C1-N4): +2, i testi nuovi dei modelli contati sopra (la condizione è la stessa nei 6 rami)
    # 10.3.14 (audit C1-N8): +4, i testi nuovi dei modelli contati sopra (la condizione e il bersaglio sono gli stessi
    # nel Congelamento e nel Δ Temp.)
    # 10.3.14 (audit della 10.3.13 pubblicata, C2-N5): +4, i testi nuovi dei modelli contati sopra (l'ora
    # dell'invio del comando, la condizione della rilettura con il comando arrivato e le due attese dopo la
    # rilettura, dei cicli con 3 s e con 4 s)
    # 10.3.14 (audit C1-N9): +1, la variabile ``invio_in_viaggio`` del Rimando della Scelta; (audit C1-N6): +1, la
    # variabile ``scelta_nell_attesa`` della fine degli Inquinanti
    # 10.3.14 (audit C1-N2): +2, i testi delle pause dopo una seconda Velocità 0 (Inquinanti, Umidità: 21 pause, 2
    # testi); (audit C1-N7): +2, i due testi nuovi del Rimando della Scelta contati sopra
    # 10.3.14 (audit C1-N7, RZD|2108, e giro di 4,05 s del Rimando della Scelta): +7, i testi nuovi contati sopra (due,
    # ``ora_invio_comando`` all'inizio del giro e l'attesa dopo la rilettura, sono gli stessi dei cicli di conferma con
    # il giro di 4,05 s: dopo l'unione con quella correzione contano una volta sola); (audit C1-N6, gemella
    # nell'Umidità): +1, la variabile ``scelta_negli_ultimi_secondi``
    # 10.3.14 (audit C1-N2, GRN|2155): +6, le pause dopo una seconda Velocità 0 guardano la velocità del comando del loro
    # ciclo (8 testi invece di 2: 7 velocità del riavvio degli Inquinanti e l'Umidità)
    # Unione 10.3.14 (F1, F3, F4, F5 con F2): 1153 + 20 di F2 - 2 (nel giro dei rimandi nella forma 2 di C2-N5
    # ``ora_invio_comando`` all'inizio del giro e l'attesa dopo la rilettura hanno lo stesso testo dei cicli di
    # conferma; la condizione della rilettura del Rimando anche)
    # 10.3.14 (R2, gemella di C1-N2 nel ciclo di avvio, RZD|4202, RZD|2953, XIQ|4430): +15, la condizione di fine dei 27
    # cicli di avvio degli Inquinanti (10) e dell'Umidità (17) con la Velocità 0 scelta nello stesso decimo di secondo
    # del comando ha un testo nuovo (15 testi distinti, nuovi; i 15 testi di prima restano usati da altri cicli); +7, la
    # stessa condizione negata nel passo «Comando non eseguito» dopo i 10 cicli degli Inquinanti (7 testi distinti, nuovi)
    # 10.3.14 (R2, la stessa Velocità 0 nel riavvio degli Inquinanti, nel ritorno dell'Umidità e nel Rimando della
    # Scelta): +1, la variabile ``zero_vista`` del Rimando; le 21 pause «Velocità 0 scelta di nuovo dopo l'invio del
    # comando» (20 del riavvio degli Inquinanti, 1 del ritorno dell'Umidità) cambiano testo (8 testi distinti prima e
    # dopo), ``pari_alla_scelta`` e la sua somma con ``nello_stesso_istante`` anche
    # 10.3.14 (correzione R1 del Registro Comandi e Scelte, classe R2): +1, la variabile ``tasto_non_eseguito``
    # 10.3.14 (correzione R1, Inquinanti: tasto della finestra Telecomando mai letto): +4, la variabile
    # ``tasto_mai_letto_inquinanti``, la condizione e i due bersagli della memoria nuova
    # Unione 10.3.14 di R1 con R2: 1194 + 5 di R1
    # 10.3.14 (verifica finale, W-2 e W-3): +1, ``zero_vista`` del primo giro dell'attesa del Rimando della Scelta (la
    # ``zero_vista`` del passo «Comandi in viaggio», ``in_viaggio`` e ``invio_in_viaggio`` del primo giro cambiano testo)
    # 10.3.15 (punto 1): +2, i testi nuovi dei modelli contati sopra
    # 10.3.15 (punto 7): +1, la variabile ``nell_attesa_alla_scelta`` del Rimando della Scelta
    # 10.3.15 giro 1: +5 i testi nuovi del Δ Temp. contati sopra, +2 i testi nuovi dell'Umidità (uguali negli 8 rami)
    # 10.3.15 giro 2: +14 i testi nuovi del Lim. Δ PdR contati sopra, +1 ``zero_in_uso_all_avvio``
    # 10.3.15 giro 4 (g4-rip): +9, le 8 variabili ``memoria_umidita_gia_uguale`` (una spia per ramo) e la condizione
    # dell'«if» (uguale negli 8 rami)
    # 10.3.15 giro 5 (g5-qp): +7, le 6 variabili ``qp_zero_per_gli_inquinanti`` dei ripristini di fine Lim. Δ PdR con
    # gli Inquinanti (una memoria per ramo) e quella del Rimando della Scelta
    # 10.3.15 giro 5 (g5-qb9, QB9 proposta A): -1, la condizione «Umidità partita da Velocità 0 e già finita» tolta dai
    # 7 ripristini di fine Lim. Δ PdR (stesso testo nei 7 rami)
    # 10.3.15 giro 5 (QB11): +2, le condizioni nuove dei rami «Spia Umidità OFF» e «Umidità finita con Inquinanti in
    # corso» (i 2 trigger, le loro copie e la condizione della rilettura allo scadere di un'attesa cambiano testo)
    # 10.3.15 giro 13 (g13-c): +2, la condizione «until» e il controllo dopo il ciclo dei 2 cicli «PdR Vel. 0 con Spia
    # Free» (la scelta della Velocità 0 dell'allerta non ferma più il ciclo: testo nuovo, uguale nei 2 cicli)
    assert len(inv.posti) == 1376  # quattro scelte Q11 (Q11A-4): +7, i testi nuovi del TIMING dei 7 trigger della memoria del Lim. Δ PdR, contato dalla scelta rimandata (uno per velocità; il testo di prima resta negli altri trigger); Q11A-1, Q11A-2 e Q11A-3 cambiano testi che c'erano; quattro scelte Q10 (Q10U-6): +2, i testi nuovi della variabile «qc5_secondi_al_giro» e del tempo calcolato dell'attesa di una lettura nuova nella rilettura allo scadere; quattro scelte Q10 (unione del giro Q10): 1359 + 2 (giro Q10a) + 6 (giro Q10b); quattro scelte Q10: +1 (Q10B-3: la variabile «velocita_1_durante_il_delta» del Rimando della Scelta); +5 (Q10B-2: le 2 variabili, la condizione e i 2 bersagli del passo nuovo del Registro Comandi e Scelte, la memoria dell'allerta per l'ultima scelta); quattro scelte Q10 (Q10A-6): +2, i testi nuovi dell'attesa di una lettura nuova e della condizione della rilettura senza lettura nuova nella rilettura allo scadere (la variabile «qc5_codice_al_giro» ha il testo di una che c'era già); quattro scelte Q7: +12 (FZ: le 4 variabili, la condizione, l'attesa con il suo timeout, la condizione e l'attesa del passo dell'annotazione del tasto della Velocità 0 (W4) e la condizione del ciclo della regola QC1 nel Rimando della Scelta; FZ-C: la variabile «arrivo_tasto_prima_dello_zero» e la sua condizione nel ramo del Congelamento); quattro scelte Q7 (Q7B-1): +1, il testo nuovo della variabile «avvio_umidita_alla_scelta» del Rimando della Scelta; quattro scelte Q6: +2 (FG-B, la condizione e il valore del ramo nuovo del Registro Comandi e Scelte che riscrive uguale la scelta di prima all'arrivo letto di un tasto mandato prima del tasto dell'ultima scelta; FB, FT, FR e FP cambiano solo testi che c'erano); quattro scelte Q5: +1 (fm, il valore dell'ultima scelta scritto dal Registro Comandi e Scelte alla velocità letta, che tiene il tasto della finestra Telecomando della stessa velocità; il ramo nuovo della scelta di prima ha ancora il testo di prima); quattro scelte Q4: +1 (u1, il valore dell'ora dell'avvio dell'Umidità partita in moto scritto dall'Automazione VMC Master all'avvio dell'Umidità; il TIMING degli 8 trigger della memoria dell'Umidità e la variabile «umidita_partita_in_moto» hanno un testo nuovo al posto di quello di prima); quattro scelte Q4: +1 (g2: la condizione nuova della rilettura allo scadere dei 4 secondi della Velocità 0 scelta di nuovo; l'attesa ha lo stesso testo di quella della rilettura allo scadere di un'attesa); quattro scelte Q3: +0 (c4: il TIMING degli 8 trigger della memoria dell'Umidità, contato anche dalla velocità scelta prima, e la condizione «Evento in coda» degli 8 rami della memoria hanno ciascuno un testo nuovo, uguale negli 8, al posto di quello di prima); quattro scelte Q2: +3 (d2, i due valori dell'evento allo scadere scritti dall'Automazione VMC Master e la condizione del passo della decisione); quattro scelte Q1: +5 (f3, i cinque modelli del passo nuovo del riavvio degli Inquinanti dalla Velocità 0) +1 (f7, «tasto_vecchio_in_viaggio» del Rimando della Scelta); tre scelte T2 (r2): +3, i valori della scelta di prima scritti dal Registro Comandi e Scelte (tasto e lettura; il valore del ramo nuovo ha lo stesso testo di quello della lettura) e la condizione del ramo nuovo; unione del giro «tre scelte» T1: +1 (f1) +5 (f3); tre scelte T1 (f1): +1, la variabile «velocita_1_cambiata_non_memorizzata» della fine degli Inquinanti; tre scelte T1 (f3): +5, i testi nuovi del Registro Comandi e Scelte (le variabili «latenza_su_tasto», «tasto_gia_scelto» e «tasto_ripetuto», e la condizione del comando senza utente, il cui testo di prima resta nel passo «in viaggio») e la variabile «invio_tasto_ripetuto» del Rimando della Scelta; 10.3.15 giro 25 (g25-d): +1, la condizione del passo nuovo del Rimando della Scelta; 10.3.15 giro 22 (g22-d, DQ5): +2, i due testi nuovi (la variabile «ritorno_a_0_da_tenere» e la condizione, uguale nei 4 rami «Velocità diversa da 0»); 10.3.15 giro 16 (g16-u): +1, la variabile «umidita_partita_in_moto»; 10.3.15 giro 14 (g14-e): +2, i due testi nuovi (condizione e valore) del passo «[QE4 = A, QE6 = A]», uguali nei 14 rami dell'uscita dalla Fascia; 10.3.15: 1200 + 3 (punti 1 e 7) + 7 (giro 1) + 15 (giro 2: PdR 14, Velocità 0 all'avvio 1) + 9 (giro 4) + 7 (giro 5, QP) - 1 (giro 5, QB9) + 2 (giro 5, QB11) + 4 (giro 7, fasce) + 5 (giro 7, interruttori) + 5 (giro 7, Free) + 4 (giro 7, Black-Out) + 5 (giro 7, due scelte) + 10 (giro 8: Free sospesa 2, QC1 del Lim. Δ PdR 3, tasto_prima_in_viaggio 1, memorie Umidità/Inquinanti 4) + 4 (giro 9, D_SCELTA_FREE: le condizioni dei 4 trigger gemelli degli avvisi della Free; le attese hanno lo stesso testo) [unione del giro 9: 1279 + 1 (g9-c1) + 8 (g9-c2)] + 4 (giro 10, g10-c1: G2 nel Rimando, 4 testi nuovi) [unione del giro 10: 1292 di g10-c1 + 9 di g10-f] + 6 (giro 11, g11-c5: QC5 nel Rimando) + 1 (giro 11, g11-c: G5, condizione nuova del ramo «Umidità ON Vel. 0») + 1 (giro 11, g11-f: condizione della scelta prima del ripristino negli 8 rami del Black-Out, testo nuovo) + 4 (giro 12, g12-c5: 3 variabili della rilettura allo scadere e la condizione dei rami dell'Umidità in moto) - 1 (giro 12, g12-f: la condizione della scelta nel ritorno della Fascia del Calendario ha ora lo stesso testo degli 8 rami del Black-Out) + 1 (giro 13, g13-f2: la condizione della Velocità 0 scelta prima del ripristino per gli Inquinanti nel ramo «Velocità scelta prima del Ripristino») + 1 (giro 14, g14-c: invio_tasto_di_prima del Rimando, tasto della finestra Telecomando di prima fuori da invio_in_viaggio) + 1 (giro 14, g14-fc: la variabile «lettura_ripartenza_black_out», QF2 = A con l'Umidità)
    # nessun timer si ripristina al riavvio, nessun servizio dei timer oltre start/cancel
    assert not any(timer.get("restore") for timer in inv.timer.values())
    assert {s for s in inv.servizi if s.startswith("timer.")} == {
        "timer.start",
        "timer.cancel",
    }
    # dei servizi degli aiutanti il package usa solo questi
    assert {s for s in inv.servizi if s.split(".")[0].startswith("input_")} == {
        "input_boolean.turn_on",
        "input_boolean.turn_off",
        "input_number.set_value",
        "input_select.select_option",
        "input_select.set_options",
        "input_text.set_value",
        "input_datetime.set_datetime",
    }
    # il contesto si legge dall'evento call_service (3), dalla 10.3.2 nei 7 rilanci «Save
    # Selected … Entity» (dalla 10.3.7 il contesto del cambio dell'elenco, 7) e, dalla 10.3.7,
    # come variabile ``context`` (1: la corsa della finestra Opzioni memorizza il suo); mai
    # ``this``; 10.3.12: +2 ``last_changed``, la lettura fallita e la fine del riallineamento nella
    # scelta letta dopo letture fallite del Registro Comandi e Scelte; 10.3.12 (audit 10.3.12, A1-N7): +1
    # ``last_changed``, il Δ Temp. attivato (sensore 'Si' da almeno l'attesa del suo trigger) che ferma la
    # ripetizione degli invii del Rimando della Scelta; A1-N4: +2 ``last_changed``, l'inizio (spia) e la fine
    # (sensore) del Congelamento confrontati con l'ora dell'Ultima Scelta prima del ripristino
    # 10.3.12 (audit 10.3.12, A2-D1): +705 ``last_reported``, l'ora dell'ultima lettura riuscita dello
    # stato ventola nei 705 controlli «velocità raggiunta letta dopo il comando» dei cicli di conferma;
    # 10.3.12 (audit 10.3.12, A2-R1b): +1 ``last_changed``, l'ora dell'ultima lettura valida annotata
    # dal Registro Comandi e Scelte alla lettura fallita; 10.3.13 (audit B1-X3): +8 ``last_changed``, il Δ Temp.
    # che vale iniziato dopo l'attesa del suo trigger anche nelle altre letture del Rimando della Scelta (allerta
    # alla scelta e dopo l'attesa, attesa della memoria, allerta superiore e sua attesa, condizione del rimando)
    # 10.3.13 (audit B1-X2 e B1-X4): +11 ``last_changed`` (gli eventi che fanno ripartire la logica Inquinanti, 4:
    # fine del Congelamento e del Δ Temp., la Spia Black-Out del Calendario e la VMC ON-Line, confrontati con l'ora
    # della scelta; la fine e l'inizio del Δ Temp. per la velocità tenuta alla sua
    # fine; la fine del Lim. Δ PdR, della CO₂, dei VOC e dell'Umidità per la velocità tenuta alla fine delle allerte
    # con un'attesa; la velocità non leggibile da 32 secondi nel suo ciclo di conferma), +2 ``last_reported`` (il
    # ciclo di conferma della velocità tenuta)
    # 10.3.13 (unione delle correzioni, Rimando della Scelta): +4 ``last_changed`` (da quando la VMC ha la velocità di un
    # comando in viaggio confermato dopo la scelta: la conferma della velocità che la VMC ha già non è una decisione nuova;
    # 3 controlli e la variabile ``nuovi_in_viaggio``)
    # 10.3.14 (audit della 10.3.13 pubblicata, C1-N1, C1-N3 e C1-N4): +30 ``last_changed`` (le memorie del Δ Temp., del
    # Lim. Δ PdR e dell'Umidità lette per la velocità tenuta alla fine, 2; l'Umidità partita da Velocità 0 riconosciuta
    # dalle Spie Umidità, Velocità 0 e Velocità 0 mantenuta, 4 nella velocità tenuta e 24 nei 6 rami della memoria
    # dell'Umidità; la fine della CO₂ e dei VOC per la Velocità 1 scelta nell'attesa della ripresa, 2, al posto delle 2
    # tolte dalla velocità tenuta)
    # 10.3.14 (audit C1-N8): +2 ``last_changed`` (l'inizio del Congelamento e del Δ Temp. per le Fasce del Calendario
    # iniziate e finite durante l'allerta)
    # 10.3.14 (audit C1-N9): +1 ``last_changed`` (la variabile ``ultimo`` del Rimando della Scelta: una conferma mandata
    # con la VMC già alla velocità del comando in viaggio non allunga l'attesa del suo arrivo)
    # 10.3.14 (audit C1-N2, GRN|2155): +20 ``last_reported`` (le pause dopo una seconda Velocità 0 nei 20 cicli del
    # riavvio degli Inquinanti guardano se la VMC è già letta alla velocità del comando, con la condizione del loro ``until``)
    # Unione 10.3.14 (F1, F3, F4, F5 con F2): 1066 + 1 di F2
    # 10.3.14 (R2-U): +5 ``last_changed`` nella condizione del Rimando della Scelta «velocità dell'allerta scelta
    # nell'attesa della fine» (la velocità di avvio dell'Umidità partita da Velocità 0: la fine dell'umidità e le Spie
    # Umidità, Velocità 0 e Velocità 0 mantenuta, come nella velocità tenuta a fine Umidità)
    # 10.3.14 (correzione R1, Inquinanti): +2 ``last_changed`` (la variabile ``tasto_mai_letto_inquinanti`` guarda quando
    # si sono accese la Spia Partenza e Ritorno a Velocità 0 e la memoria Velocità 0 degli Inquinanti)
    # 10.3.14 (verifica finale, W-2): +4 ``last_changed`` (``zero_vista`` del Rimando della Scelta, nel passo «Comandi in
    # viaggio» e al primo giro, guarda se il Congelamento o il Δ Temp. è iniziato o finito nello stesso decimo della scelta)
    # 10.3.15 (punto 13, tasto mai letto con gli Inquinanti partiti da una velocità diversa da 0): +1 ``last_changed``
    # (``m.last_changed`` nella variabile ``tasto_mai_letto_inquinanti``: quando si è accesa la memoria Inquinanti della
    # velocità tenuta, Velocità 1 … Free Cool./Heat.)
    # 10.3.15 (punto 7, tasto nello stesso decimo del ripristino di fine allerta): +10 ``last_changed`` (nel Rimando
    # della Scelta le memorie del Δ Temp. o del Lim. Δ PdR spente nello stesso decimo della scelta, 1, e la variabile
    # ``nell_attesa_alla_scelta`` con l'Umidità partita da Velocità 0, 5; nella rilettura allo scadere di un'attesa
    # l'Umidità partita da Velocità 0, 4)
    # 10.3.15 (giro 1 del controllo completo, Umidità): +16 ``last_changed`` (le 2 condizioni nuove degli 8 rami
    # «Umidità ON Vel. X»: la memoria della velocità di un comando in viaggio che ha cancellato una scelta e l'evento
    # della memoria rimasto in coda dopo un cambio della lettura)
    # 10.3.15 (giro 2, Velocità 0 all'avvio di Inquinanti e Umidità): +4 ``last_changed`` (``zero_in_uso_all_avvio`` del
    # Rimando della Scelta guarda quando sono partiti gli Inquinanti o l'Umidità)
    # 10.3.15 (giro 5, g5-qp): +12 ``last_changed`` (``qp_zero_per_gli_inquinanti`` dei 6 ripristini di fine Lim. Δ PdR
    # con gli Inquinanti guarda quando sono partiti gli Inquinanti e quando si è accesa la memoria del Lim. Δ PdR)
    # 10.3.15 (giro 7, g7-e, Classe E): +12 ``last_changed`` (6 per script delle fasce: da quando il Punto di Rugiada e
    # il suo interruttore, CO₂, VOC e l'interruttore degli Inquinanti, il Δ Temp. sono nello stato di adesso, per le
    # allerte avviate allo scadere del loro TIMING)
    assert Counter(c[0] for c in inv.contesto) == {
        "last_changed": 1529,  # quattro scelte Q11 (Q11B-4): +1, l'ultimo cambio dell'ultima scelta (il tasto Velocità 0 nello stesso istante dello scadere) nella variabile «zero_con_tasto_in_viaggio» della velocità allo scadere del Punto QC5; quattro scelte Q11 (Q11A-4): +49, il TIMING dei 7 trigger della memoria del Lim. Δ PdR (7 ciascuno: da quando il Punto di Rugiada, il suo interruttore, la spia degli Inquinanti, le spie del Congelamento e del Δ Temp., lo stato dell'interfaccia e la fase del riallineamento sono nello stato di adesso); quattro scelte Q10 (Q10U-6): +14, le ore della copia gemella della condizione del ciclo della rilettura allo scadere nella variabile «qc5_secondi_al_giro» dell'Automazione VMC Master; quattro scelte Q10 (Q10B-2): +3, l'ora della memoria del Δ Temp. e del Lim. Δ PdR accesa e del rientro della condizione del Lim. Δ PdR nella variabile «memoria_dell_ultima_scelta» del Registro Comandi e Scelte; quattro scelte Q9 (Q9A-10): +2, l'annotazione dell'evento allo scadere e la scelta (trigger.to_state) nella variabile «qc5_dopo_lo_scadere» del Rimando della Scelta (tasto premuto nello stesso decimo dello scadere, dopo l'annotazione dell'evento in attesa della decisione); quattro scelte Q8 (Q8B-1): +1, la fine del Congelamento (sensore della soglia) arrotondata al decimo nella variabile «scelta_fine_congelamento» del ramo «Congelamento OFF» (tasto della Velocità 0 nello stesso decimo della fine); quattro scelte Q7 (FZ-C): +1, l'inizio del Congelamento (spia) nella variabile «arrivo_tasto_prima_dello_zero» del ramo del Congelamento; quattro scelte Q7 (Q7B-4): +1, la Velocità 0 mantenuta spenta adesso dal ripristino di fine Umidità (era accesa) nella condizione della velocità di avvio letta con l'Umidità partita in moto; quattro scelte Q6 (Q6C-10): +1, la fine dell'Umidità (rientro del sensore più il suo TIMING) nella condizione del Rimando della Scelta per la velocità di avvio scelta con un comando in viaggio; quattro scelte Q6: +10, l'ora vera del tasto dell'ultima scelta nel Registro Comandi e Scelte (FB in «tasto_non_eseguito» +2, FT in «spiegata» +2), l'ora vera del tasto della scelta di prima nel Rimando della Scelta (FP in «qc1_scelta_prima_dello_zero» +2) e la scelta di prima riscritta uguale nelle due copie di fine allerta (FG-B in «velocita_tenuta» e «scelta_prima_della_velocita_1», +2 ciascuna); quattro scelte Q4 (u1): +1, l'inizio dell'Umidità (spia) scritto come ora dell'avvio dell'Umidità partita in moto; quattro scelte Q3 (c4): +72, il TIMING degli 8 trigger della memoria dell'Umidità (lo stesso testo negli 8, 9 ciascuno: inizio dell'Umidità, memoria Velocità 0 e Velocità 0 mantenuta, le memorie nei controlli «partita in moto» come in «umidita_partita_in_moto» e l'ultima memoria accesa); quattro scelte Q2 (r1): +2, nella variabile «umidita_partita_in_moto» l'ultimo cambio delle memorie dell'Umidità accese nello stesso istante della memoria Velocità 0 spenta (memoria QC2 della velocità scelta prima, senza comando); unione del giro «tre scelte» T1: +4 (f1) +19 (f2); tre scelte T1 (f1): +4, la variabile «velocita_1_cambiata_non_memorizzata» della fine degli Inquinanti (l'avvio, la spia «Partenza e Ritorno a Velocità 0»; il rientro, i monitoraggi della CO₂ e dei VOC; l'ultima lettura della Velocità 1, il sensore della velocità letta); giro «tre scelte» T1 (f2): +19, «memorie[k].last_changed» nella variabile «qc2_velocita_scelta_prima» (1) e in «velocita_tenuta» (16: le memorie dell'Umidità e del Lim. Δ PdR, la copia della memoria), la memoria Velocità 0 dell'Umidità («z.last_changed») e la Velocità 0 mantenuta in «umidita_partita_in_moto» (2); giro 25 (g25-d): +2, l'inizio del Δ Temp. («inizio_delta.last_changed») nella variabile «allerta» del Rimando della Scelta e nella condizione del suo passo nuovo; giro 21 (g21-q): +4, nella ripresa degli Inquinanti dopo il Congelamento o il Δ Temp. (DQ1: fine delle due allerte e avvio degli Inquinanti, 3) e nel passo del Rimando della Scelta che segna la scelta per l'allerta (DQ2, DQ3: inizio del Congelamento, 1); giro 17 (g17-r): +18, nei due modelli della rilettura allo scadere (ciclo e velocità allo scadere) l'ultimo cambio dei Comandi in Viaggio (comando tolto dal viaggio dal Registro) e delle 8 memorie del Black-Out (ripristino confermato); giro 16 (g16-u): -2, il segno «Umidità partita in moto» calcolato una volta sola (variabile «umidita_partita_in_moto»: prima nella velocità di avvio e nella fine dell'Umidità, con l'avvio e la memoria letti in tutte e due); giro 14 (g14-fc): +1, la variabile «lettura_ripartenza_black_out» (quando si è spenta la memoria del Black-Out); giro 13 (g13-f2): +3, la condizione del ramo «Velocità scelta prima del Ripristino» (trigger.to_state, fase, lettura); unione del giro 12: + 2 (g12-c: la fine degli Inquinanti, sensori di CO₂ e VOC, nel caso nuovo della QC6 di ``tasto_mai_letto_inquinanti``) + 1 (g12-f: la velocità letta nella condizione della scelta del ritorno della Fascia del Calendario, gemella degli 8 rami); giro 12 (g12-c5): + 2 (``zero_all_avvio`` della velocità allo scadere, Spia Umidità del Rimando con la scelta letta); unione del giro 11: + 4 (g11-c: G5 1, velocità tenuta di fine Umidità 3) + 8 (g11-f: la velocità letta nella condizione della scelta prima del ripristino degli 8 rami del Black-Out); 10.3.15 giro 11 (g11-c5, QC5 nel Rimando: variabile qc5_dopo_lo_scadere e ora dell'evento): + 15; unione 10.3.14 di R1 con R2: 1072 + 2 di R1; verifica finale W-2: + 4; 10.3.15: + 1 (punto 13) + 10 (punto 7) + 16 (giro 1 Umidità) + 4 (giro 2) + 12 (giro 5, QP) + 4 (giro 5, QB11: i sensori di CO₂ e VOC rientrati nelle condizioni dei 2 rami di fine Umidità) + 12 (giro 7, fasce) + 9 (giro 7: interruttori, Free, Black-Out, due scelte) + 7 (giro 8: le due spie della Free sospesa nel Rimando della Scelta e la Velocità 0 vista dalla ripresa 2, QC1 del Lim. Δ PdR 2 = memoria dell'allerta e rientro della condizione nel Rimando, memorie Umidità/Inquinanti 3) + 8 (giro 9: l'ultimo cambio del sensore dell'avviso nei 4 trigger gemelli della Free, le due spie della Free sospesa e la Spia Umidità nel passo prima del ripristino di fine Umidità, la memoria Free Cooling accesa all'avvio nella variabile G4/QC3) [unione del giro 9: 1161 + 6 (g9-c2, QC2)] + 2 (giro 10, g10-c1: inizio del Congelamento in ``tasto_non_eseguito`` del Registro e in ``qc1_zero_all_inizio`` del Rimando) [unione del giro 10: 1169 di g10-c1 + 121 di g10-f (sensori e spie delle allerte letti nel passo nuovo degli 8 rami del ripristino)]
        "context": 14,  # tre scelte T1 (f3): +2, il tasto con un utente (trigger.event.context) nella variabile «tasto_gia_scelto» e il comando senza utente nel Registro Comandi e Scelte; giro 14 (g14-fc): +1, il tasto con un utente (trigger.event.context) anche con la memoria della stessa velocità
        "last_reported": 779,  # quattro scelte Q10 (Q10U-6): +1, l'ultima lettura (tasto_gia_superato) nella copia gemella della condizione del ciclo della rilettura allo scadere, variabile «qc5_secondi_al_giro»; quattro scelte Q6: +5, la rilettura confrontata con l'ora vera del tasto in «riportata_dopo» del Registro (FB, +1: due al posto di una) e la riscrittura uguale della scelta di prima nelle due copie di fine allerta (FG-B in «velocita_tenuta» e «scelta_prima_della_velocita_1», +2 ciascuna); quattro scelte Q5 (q5a-4): +1, la VMC riletta a Velocità 1 nella copia di «uno_dopo_il_tasto» in «velocita_1_scelta_nell_attesa»; quattro scelte Q3: +2, la VMC riletta a Velocità 1 in «qc6_velocita_1_cambiata» e nella sua copia «velocita_1_cambiata_non_memorizzata» (c3); tre scelte T3 (s4-1, s4-2): +3, la rilettura della VMC dopo il tasto (``tasto_gia_superato``) nel ciclo della rilettura allo scadere e nella velocità allo scadere del Punto QC5 (2), e ``riletta`` della variabile «spiegata» del Registro (1); 10.3.15 giro 13 (g13-f1, A23): + 30 (l'ora della lettura nell'attesa della conferma dei 30 cicli del ripristino dopo il Black-Out, la stessa condizione dell'until); 10.3.15 giro 8 (G1b): + 1 (``riportata_dopo`` di ``tasto_non_eseguito`` del Registro); 10.3.15 giro 10 (g10-f): + 8 (passo nuovo negli 8 rami del ripristino)
    }
    assert not any(catena.split(".")[0] == "this" for catena, _ in inv.radici)
    assert {
        chiave: quante
        for chiave, quante in inv.radici.items()
        if chiave[0].split(".")[0] == "context"
    } == {("context.id", "dati del servizio"): 1}
