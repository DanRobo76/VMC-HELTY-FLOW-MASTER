"""Traduttore della scheda «VMC Master» ai nomi delle entità native (fase 4).

La scheda di oggi è ``package/vmc_master_scheda_manuale_interfaccia.txt``: l'integrazione
la serve a ogni VMC con ``trasforma.per_vmc`` (tolte le sezioni Clona VMC e Installa VMC,
poi nome e IP della VMC). Usa gli aiutanti, i timer, gli script e i comandi di shell del
package; domani quelli che la scheda mostra o comanda sono entità native con lo stesso
oggetto dopo il punto e il dominio nuovo (colonna «Domani» di ``aiutanti_fase1.csv``).

Il traduttore parte dalla scheda della VMC Master senza le due sezioni
(``rimuovi_sezioni_solo_master``) e cambia soltanto:

- ``nome``: ogni entità prende il nome di domani (``input_boolean.vmc_master_x`` ->
  ``switch.vmc_master_x``), ovunque compaia (righe, condizioni, bersagli, modelli);
- ``frammento``: i nomi che i modelli compongono a pezzi
  (``'input_datetime.vmc_master_accensione_' ~ giorno``) cambiano dominio, se tutte le
  entità che cominciano così vanno nello stesso dominio con lo stesso oggetto;
- ``servizio``: ``input_boolean.toggle`` / ``turn_on`` / ``turn_off`` -> ``switch.*``;
  ``script.turn_on`` dello script ``x`` -> ``button.press`` del pulsante ``x``;
- ``comando``: un comando di shell chiamato dalla scheda
  (``shell_command.vmc_master_velocita_1``, senza bersaglio) -> ``button.press`` con
  bersaglio il pulsante dello stesso oggetto;
- ``riga conto alla rovescia``: la riga di un timer (conto alla rovescia «0:04:59» o
  «Inattivo») diventa la riga ``custom:vmc-master-conto-alla-rovescia`` della scheda
  (``frontend/vmc-master-card.js``) sul sensore con l'ora di fine, che disegna la stessa
  riga del timer;
- ``colore riga conto alla rovescia``: la stessa riga ha scritto il colore che la scheda
  entities dà oggi alla riga del timer (``color: state``, o ``none`` se la scheda ha
  ``state_color: false``): il frontend lo passa alle righe senza tipo, non a quelle
  ``custom:``, e senza l'icona del timer attivo non sarebbe più colorata;
- ``condizione timer``: ``state: active`` -> ``state_not: [unknown, unavailable]`` e
  ``state: idle`` -> ``state: unknown`` (il sensore vale l'ora di fine mentre il timer
  interno gira, ``unknown`` quando è fermo, vedi ``CONTO_ALLA_ROVESCIA``);
- ``elenco``: dall'elenco di «Pulisci cronologia» escono le voci che domani non sono
  entità (aiutanti e script interni del motore, automazioni del motore, voci tolte);
- ``riga tolta``: escono le righe di una voce tolta (b46: il campo «Cambia IP VMC», che
  domani non c'è) e le righe ``conditional`` con una condizione su una voce tolta; l'IP si
  cambia dall'ingranaggio della VMC;
- ``chiave tipi``: nel modello che conta le voci dell'elenco per tipo, le chiavi dei
  domini di oggi diventano quelle di domani;
- ``riga nuova`` (10.1): dopo la riga di un'entità di oggi entrano le righe delle entità che
  ci sono solo domani (``RIGHE_NUOVE``): in «Opzioni - Audio», dopo il Media Player,
  «Seleziona Voce Notifiche Audio» e (10.2) «Seleziona Nome Voce»;
- ``blocco nuovo`` (10.3): dopo una voce di un elenco YAML di oggi entra una voce nuova, che
  c'è solo domani, con lo stesso rientro (``BLOCCHI_NUOVI``): nel piè di pagina di Opzioni,
  dopo il pulsante della finestra Audio, il pulsante della finestra del Segnale Luminoso e,
  dopo la finestra «Opzioni - Audio», la finestra «Opzioni - Segnale Luminoso»;
- ``voce nuova`` (10.3): nell'elenco di «Pulisci cronologia», dopo la voce di un'entità di
  oggi, entrano le voci delle entità che ci sono solo domani (``ELENCO_NUOVE``: le 10
  entità del Segnale Luminoso, dopo le Notifiche Audio; 10.3.12: le 2 scelte della voce
  delle Notifiche Audio ed «Entità escluse dal Recorder» dopo il Media Player, gli altri 13
  pulsanti dopo «Pulisci cronologia Audio»: tutte le 379 entità della VMC);
- ``esclusioni``: dal modello di «Pulisci cronologia» esce il ramo per le entità escluse dal
  Recorder (da ``{%- set escluse = ...`` a ``{%- else -%}``, e il suo ``{%- endif -%}``):
  domani nessuna entità è esclusa (un'integrazione del catalogo non può escludere entità dal
  Recorder) e il riquadro mostra sempre il ramo che c'era già per questo caso, con tutte le
  entità e il loro numero vero, qualunque cosa scriva il sensore delle entità escluse;
- ``id di adesso`` (10.3.13, audit della 10.3.12, B4-N1): nell'elenco completo del riquadro
  di conferma di «Pulisci cronologia» ogni voce (entity_id di fabbrica) passa per l'entity_id
  di adesso (``CICLO_ID_DI_ADESSO``: attributo ``entita_rinominate`` dell'interruttore della
  conferma, ``comandi.InterruttoreConfermaPulizia``): per un'entità con l'entity_id cambiato
  dall'utente la riga mostra il nome e l'ID di adesso, non l'ID di fabbrica senza nome;
- ``testo``: i testi che domani non sono più veri (il package e i suoi file, i domini degli
  aiutanti, le automazioni e gli script, le esclusioni dal Recorder, i tempi di attesa
  modificabili) e quelli che domani dicono di più (10.1: dove si sceglie la voce delle
  Notifiche Audio; 10.2: il suo nome, e il Profilo Audio che rimette Google Translate;
  10.3: i 7 Profili e i valori impostabili del Segnale Luminoso) diventano quelli di
  ``TESTI``, ognuno trovato esattamente le volte previste;
- ``aggiunta`` (10.3): i testi che ci sono solo domani entrano senza togliere niente, subito
  dopo un testo di oggi trovato una volta (``AGGIUNTE``): nel rigo (le spie della Finestra e
  dell'Invio del Segnale Luminoso nella voce 16 del Pannello Informazioni, accanto a quelle
  dell'audio) o come righe intere dopo la sua riga (il riquadro del 7° Profilo nella voce 15
  e la voce 23 «Segnale Luminoso» in fondo al Pannello);
- ``intestazione``: nelle righe di commento prima della scheda il link al repository di
  prima diventa quello nuovo (``COMMENTI``), con la cornice di «#» allineata.

Tutto il resto (gli altri testi, disposizione, stili, gli altri commenti) resta identico,
byte per byte.
Ogni modifica è nella lista ``Traduzione.modifiche``; un nome che il traduttore non sa
tradurre ferma la traduzione (``NonTraducibile``).
"""

from __future__ import annotations

import bisect
import csv
import io
import re
from collections import Counter
from collections.abc import Iterator
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml

from custom_components.vmc_master.nativa import segnale
from custom_components.vmc_master.trasforma import rimuovi_sezioni_solo_master

RADICE = Path(__file__).resolve().parents[3]
QUI = Path(__file__).resolve().parent
SCHEDA = (
    RADICE
    / "custom_components/vmc_master/package/vmc_master_scheda_manuale_interfaccia.txt"
)
USCITA = RADICE / "custom_components/vmc_master/nativa/scheda_nativa.txt"
MODIFICHE = QUI / "modifiche_scheda.csv"
TOTALI = QUI / "modifiche_scheda_totali.txt"
FASE_1 = RADICE / "tests/nativa/motore/aiutanti_fase1.csv"
TRADUZIONE_FASE_1 = QUI / "traduzione_scheda.csv"

# Riga della scheda (frontend/vmc-master-card.js) che disegna il conto alla rovescia di un
# timer interno dal sensore con l'ora di fine.
RIGA_CONTO = "custom:vmc-master-conto-alla-rovescia"
# Stati del sensore con l'ora di fine (convenzione della fase 4): ora di fine (ISO 8601,
# classe timestamp) mentre il timer interno gira, «unknown» quando è fermo; mai
# «unavailable» mentre l'integrazione gira. Le condizioni del timer diventano:
CONTO_ALLA_ROVESCIA = {
    "active": "state_not: [unknown, unavailable]",
    "idle": "state: unknown",
}

SERVIZI = {
    "input_boolean.toggle": "switch.toggle",
    "input_boolean.turn_on": "switch.turn_on",
    "input_boolean.turn_off": "switch.turn_off",
    "script.turn_on": "button.press",
}
COMANDO = "shell_command"
PREMI = "button.press"

# 10.1: le righe delle entità che ci sono solo domani, ognuna dopo la riga di un'entità di
# oggi (stesso rientro, con l'ora dell'ultimo cambio come la riga di prima).
RIGHE_NUOVE = {
    "input_select.vmc_master_selected_media_player_entity": (
        "select.vmc_master_selected_tts_engine",
        "select.vmc_master_selected_tts_voice",
    ),
}
ENTITA_RIGHE_NUOVE = tuple(e for nuove in RIGHE_NUOVE.values() for e in nuove)
"""Le entità delle righe nuove, nell'ordine delle loro righe."""

# 10.3: le 10 entità del Segnale Luminoso (nativa/segnale.py, ``ENTITA``), nell'ordine delle
# righe della loro finestra (la finestra per prima: il suo pulsante va nel piè di pagina)
SEGNALE = {
    oggetto: segnale.entity_id(dominio, oggetto, "master")
    for dominio, oggetto in segnale.ENTITA
}
ENTITA_SEGNALE = tuple(SEGNALE.values())
ENTITA_NUOVE = ENTITA_RIGHE_NUOVE + ENTITA_SEGNALE
"""Le entità che ci sono solo domani: le righe nuove (10.1, 10.2) e il Segnale Luminoso
(10.3)."""


@dataclass(frozen=True)
class BloccoNuovo:
    """Una voce di un elenco YAML che c'è solo domani (10.3): entra subito dopo la voce di oggi
    ``dopo`` dell'elenco con la chiave ``elenco``, con lo stesso rientro. La voce di oggi è la
    sola, in tutta la scheda, che è una mappa con le chiavi e i valori di ``dopo`` (con i nomi
    di oggi; può averne altre) in un elenco con quella chiave. ``righe``: le righe della voce
    nuova, con i nomi di domani, scritte con il trattino della voce a colonna 0 (il passo le
    sposta al rientro della voce di oggi)."""

    elenco: str
    dopo: dict[str, Any]
    righe: tuple[str, ...]


def durata_prova() -> int:
    """I secondi della Prova del Segnale Luminoso: ogni situazione per ``PROVA_SECONDI``."""
    return len(segnale.SITUAZIONI) * segnale.PROVA_SECONDI


def _pulsante_segnale(entita: str, conferma: str) -> tuple[str, ...]:
    """La riga di un pulsante del Segnale Luminoso, come quelle della finestra Audio."""
    return (
        "- type: button",
        f"  entity: {entita}",
        "  action_name: Esegui",
        "  tap_action:",
        "    action: perform-action",
        f"    perform_action: {PREMI}",
        "    target:",
        f"      entity_id: {entita}",
        "    confirmation:",
        f'      text: "{conferma}"',
    )


def _finestra_segnale() -> tuple[str, ...]:
    """La finestra «Opzioni - Segnale Luminoso», come la finestra «Opzioni - Audio»: le righe
    nell'ordine di ``segnale.ENTITA``, con l'ora dell'ultimo cambio (l'Ora Fine senza, come
    quella dell'audio; il Segnale Luminoso in Corso con l'ora dell'ultimo cambio di stato),
    poi i pulsanti Prova e Profilo."""
    s = segnale
    righe = [
        "- type: conditional",
        "  conditions:",
        "    - condition: state",
        f"      entity: {SEGNALE[s.OGGETTO_FINESTRA]}",
        "      state: 'on'",
        "  card:",
        "    type: vertical-stack",
        "    cards:",
        "      - type: entities",
        "        entities:",
    ]
    informazioni = {
        s.OGGETTO_INVIO: "last-updated",
        s.OGGETTO_LAMPADINA: "last-updated",
        s.OGGETTO_STATI: "last-updated",
        s.OGGETTO_LUMINOSITA: "last-updated",
        s.OGGETTO_INIZIO: "last-updated",
        s.OGGETTO_FINE: None,
        s.OGGETTO_IN_CORSO: "last-changed",
    }
    for oggetto, informazione in informazioni.items():
        righe.append(f"          - entity: {SEGNALE[oggetto]}")
        if informazione:
            righe.append(f"            secondary_info: {informazione}")
    # 10.3.2: la Prova mostra le 8 situazioni (colore e ritmo) della tabella della voce 23,
    # non «i colori» (5)
    prova = (
        f"Vuoi Procedere? La lampadina mostra in fila gli {len(s.SITUAZIONI)} segnali del"
        f" Segnale Luminoso ({s.PROVA_SECONDI} s ciascuno, {durata_prova()} s in tutto) e poi"
        " torna com'era."
    )
    for oggetto, conferma in ((s.OGGETTO_PROVA, prova), (s.OGGETTO_PROFILO, "Vuoi Procedere?")):
        righe += (f"          {riga}" for riga in _pulsante_segnale(SEGNALE[oggetto], conferma))
    righe += [
        "        title: Opzioni - Segnale Luminoso",
        "        state_color: true",
        "        show_header_toggle: false",
    ]
    return tuple(righe)


BLOCCHI_NUOVI = (
    # il settimo pulsante del piè di pagina di Opzioni, dopo quello della finestra Audio
    BloccoNuovo(
        "entities",
        {"entity": "input_boolean.vmc_master_opzione_finestra_audio"},
        (f"- entity: {SEGNALE[segnale.OGGETTO_FINESTRA]}",),
    ),
    # la finestra del Segnale Luminoso, subito dopo la finestra Audio
    BloccoNuovo(
        "cards",
        {
            "type": "conditional",
            "conditions": [
                {
                    "condition": "state",
                    "entity": "input_boolean.vmc_master_opzione_finestra_audio",
                    "state": "on",
                }
            ],
        },
        _finestra_segnale(),
    ),
)

# 10.3.12: le entità che l'elenco di «Pulisci cronologia» di oggi non ha e che domani sono
# entità della VMC (il motore pulisce anche la loro cronologia): «Entità escluse dal
# Recorder» (oggi esclusa dal Recorder, quindi fuori dall'elenco), il pulsante «Pulisci
# cronologia Entità» e i 12 pulsanti dei comandi della finestra Telecomando e del pannello
# (oggi script e comandi di shell senza voce nell'elenco)
ESCLUSE_RECORDER = "sensor.vmc_master_entita_escluse_recorder"
PULSANTI_NUOVI_ELENCO = tuple(
    f"button.vmc_master_{oggetto}"
    for oggetto in (
        "pulisci_cronologia_entita",
        "velocita_0",
        "velocita_1",
        "velocita_2",
        "velocita_3",
        "velocita_4",
        "notturna",
        "iperventilazione",
        "freecooling",
        "sensori_on",
        "sensori_off",
        "pannello_led_on",
        "pannello_led_off",
    )
)

# 10.3: le voci nuove dell'elenco di «Pulisci cronologia» (entità di oggi -> entità nuove,
# che entrano subito dopo la sua voce): le 10 entità del Segnale Luminoso dopo le Notifiche
# Audio (il motore pulisce anche la loro cronologia); 10.3.12: dopo il Media Player le 2
# scelte della voce delle Notifiche Audio (come le righe nuove) ed «Entità escluse dal
# Recorder», dopo «Pulisci cronologia Audio» gli altri 13 pulsanti: l'elenco ha tutte le 379
# entità della VMC
ELENCO_NUOVE = {
    "input_boolean.vmc_master_notifica_allerta_riepilogo": ENTITA_SEGNALE,
    "input_select.vmc_master_selected_media_player_entity": (
        *ENTITA_RIGHE_NUOVE,
        ESCLUSE_RECORDER,
    ),
    "script.vmc_master_pulisci_cronologia_audio": PULSANTI_NUOVI_ELENCO,
}
ENTITA_ELENCO_NUOVE = tuple(e for nuove in ELENCO_NUOVE.values() for e in nuove)
"""Le 26 voci nuove dell'elenco di «Pulisci cronologia»."""

# Chiavi del modello «tipi» di «Pulisci cronologia» (dominio di oggi -> dominio di domani).
CHIAVI_TIPI = {
    "input_boolean": "switch",
    "input_datetime": "time",
    "input_number": "number",
    "input_select": "select",
    "input_text": "text",
}
_INIZIO_TIPI = "{%- set tipi = {"
_INIZIO_ELENCO = "{%- set elenco = ["
_FINE_ELENCO = "] -%}"

# 10.3.13 (audit della 10.3.12, B4-N1): il ciclo delle righe dell'elenco completo di «Pulisci
# cronologia» (nome ed entity_id di ogni voce) e quello di domani, che prima di ogni riga
# passa dall'entity_id di fabbrica della voce a quello di adesso (l'utente può cambiarlo da
# Impostazioni → Entità): l'interruttore della conferma, acceso quando il riquadro è aperto,
# ha l'attributo «entita_rinominate» (di fabbrica → di adesso) solo se qualche entità della
# VMC ha l'entity_id cambiato. Stesso testo reso, carattere per carattere, quando nessuna lo
# ha cambiato (``{%-`` e ``-%}``).
CICLO_ELENCO = "{%- for e in elenco -%}"
CICLO_ID_DI_ADESSO = (
    "{%- set rinominate = state_attr('switch.vmc_master_conferma_pulizia_cronologia',"
    " 'entita_rinominate') or {} -%}"
    "{%- for voce in elenco -%}{%- set e = rinominate.get(voce, voce) -%}"
)


_CELLA = 'style="padding: 4px 8px; border: 1px solid #c3c2b7;"'
# 10.3.7 (decisione del proprietario «Sì, viola come la gif»): quando il LED della gif in
# cima alla scheda (voce 22) e la lampadina del Segnale Luminoso (voce 23) sono viola e
# lampeggiano: le tre condizioni della prima card della scheda (gif ferma_off_line)
QUANDO_VIOLA = (
    "VMC OFF-Line o Non disponibile, anche durante un Black-Out e il ripristino della"
    " velocità in uso prima del Black-Out; VMC ON-Line con la Spia Comando non eseguito del"
    " Calendario accesa: la VMC risponde in rete ma la sua velocità non si legge, la Fascia"
    " riparte da sola appena la velocità torna leggibile (voce 12), non serve fare nulla"
)


@dataclass(frozen=True)
class Testo:
    """Un testo della scheda che domani non è più vero: ``prima`` (parole separate da uno
    spazio; nel file ogni spazio può essere anche un a capo con il rientro; un ``\\n`` è la
    fine di un capoverso, cioè nel file una riga vuota) diventa ``dopo``, esattamente
    ``volte`` volte. In ``dopo`` un ``\\n`` comincia una riga nuova più rientrata del testo
    (come le voci degli elenchi nei ``<pre>``): solo in un testo ripiegato (``>``), alla
    fine della riga di ``prima`` e prima di uno spazio; nel file è un a capo con il rientro
    del testo (vedi ``_Traduttore._testo_nuovo``)."""

    prima: str
    dopo: str
    volte: int = 1


# 10.3: i 7 Profili della voce 15 del Pannello Informazioni, nell'ordine dei riquadri (il
# Profilo Inizializzazione li esegue tutti)
PROFILI = (
    "Elementi Chimici",
    "Umidità Interna di Avvio",
    "Lim. Δ P. di Rugiada",
    "Calendario",
    "Free Heating/Cooling",
    "Audio",
    "Segnale Luminoso",
)
PROFILI_ELENCO = f"{', '.join(PROFILI[:-1])} e {PROFILI[-1]}"

# 10.3.5: i quadratini della tabella dei colori della voce 22 per il LED verde e viola, con
# saturazione e luminosità come quelli del giallo, del blu e del rosso (#c8b33d, #6dbccb,
# #d45b5b); la tinta è quella del LED della gif (verde 82°, viola 275°)
COLORE_VERDE = "#9ac74c"
COLORE_VIOLA = "#a669d1"
# 10.3.5: il «?v=» delle immagini con il LED verde e il LED viola
IMMAGINI_LED_NUOVO = "20261203"
# 10.3.11: il «?v=» dell'immagine della voce 22 con la scritta «Azzurro» (prima «Blu»)
IMMAGINE_23_NUOVA = "20261208"
# 10.3.7: il «?v=» dell'anteprima del video v12 (schermate della scheda con il LED verde,
# legenda con il Free e il comando non eseguito, sottotitolo del Segnale Luminoso, riga «Associa
# una lampadina o un gruppo» nelle Allerte, testi fuori dalle linee del flusso), come nei README;
# 10.3.11: video v13 (riquadro «Rischio Muffa: Status Medie» di oggi nella slide 12, Pannello
# Informazioni con 23 voci nella slide 15, «LED azzurro» nella slide 9)
ANTEPRIMA_VIDEO_NUOVA = "20261208"
# 10.3.12 (rilievo O1 dell'audit della 10.3.11): le 75 immagini della scheda (gif
# dell'intestazione, immagini del Pannello Informazioni, Foglio, anteprima del video) nel file
# vengono da VMC-HELTY-FLOW-MASTER, come i README, come gli altri link della scheda e come la
# scheda servita (che già cambiava il repository con trasforma.adatta_link_repository): il
# repository della beta, VMC-HELTY-FLOW, è archiviato (sola lettura) e lì le immagini cambiate
# dopo (LED verde e viola della 10.3.5, «Azzurro» della 10.3.11, Foglio del 25-11-2026, video
# v13) non ci sono. Stessi percorsi, stessi «?v=»: l'indirizzo servito non cambia.
IMMAGINI_DI_PRIMA = "https://raw.githubusercontent.com/DanRobo76/VMC-HELTY-FLOW/main/"
IMMAGINI = "https://raw.githubusercontent.com/DanRobo76/VMC-HELTY-FLOW-MASTER/main/"

# 10.3.12 (A5-R2, A2-N3 e A5 §4 dell'audit della 10.3.11): i testi della voce 17 che sono anche
# nella descrizione dell'Automazione VMC Master (package/vmc_master_automazione.txt), dove
# cambiano allo stesso modo; la scheda della beta (package) resta com'è, così le prove che
# confrontano la descrizione con la sua voce 17 applicano queste stesse correzioni
# (``correggi_10312``). Regola 4 del proprietario: il Black-Out non dice mai che la VMC riparte
# da sola a Velocità 1; 10.3.12 (audit 10.3.12, T1): nemmeno che la sua velocità torna leggibile
# a Velocità 1 o che una scelta non si distingue dalla ripartenza (la velocità della VMC torna
# leggibile senza un comando); i tasti della scheda sono la «finestra Telecomando».
CORREZIONI_10312 = (
    # 10.3.13 (B1-X4 dell'audit della 10.3.12): la velocità dell'allerta scelta nell'attesa della
    # fine allerta non annulla la Velocità scelta durante l'allerta e non ancora memorizzata, che
    # resta [Foglio Logiche D6, E6, F6]; 10.3.14 (C1-N3, C1-N1, C1-N4 dell'audit della 10.3.13): anche
    # prima che la Velocità scelta sia letta; l'avvio dell'Umidità scelto nell'attesa non cambia la
    # memoria; con gli Inquinanti partiti da Velocità 0 la Velocità 1 scelta nell'attesa resta (A28)
    Testo(
        "la Velocità scelta resta); scegliere",
        "la Velocità scelta resta, anche se poi nell'attesa della fine allerta si sceglie"
        " Velocità 1, pure prima che la Velocità scelta sia letta); scegliere",
    ),
    Testo(
        "resta la Velocità scelta); scegliere Velocità 1",
        "resta la Velocità scelta, anche se poi nell'attesa della fine allerta si sceglie"
        " Velocità 1, pure prima che la Velocità scelta sia letta); scegliere Velocità 1",
    ),
    Testo(
        "che ha la sua ripresa)</td>",
        "che ha la sua ripresa); con la VMC partita da Velocità 0 resta anche la Velocità 1"
        " scelta nell'attesa (la ripresa a Velocità 0 non avviene)</td>",
    ),
    Testo(
        "ripristinata a fine allerta (se l'allerta finisce prima che sia memorizzata, resta"
        " la Velocità scelta)",
        "ripristinata a fine allerta (se l'allerta finisce prima che sia memorizzata, resta"
        " la Velocità scelta, anche se poi nell'attesa della fine allerta si sceglie"
        " Velocità 0, pure prima che la Velocità scelta sia letta)",
    ),
    Testo(
        "resta la Velocità scelta); la stessa Velocità di avvio non cambia nulla",
        "resta la Velocità scelta, anche se poi nell'attesa della fine Umidità si sceglie"
        " la Velocità di avvio, pure prima che la Velocità scelta sia letta); la stessa"
        " Velocità di avvio non cambia nulla (scelta nell'attesa della fine Umidità non"
        " cambia nemmeno la Velocità già memorizzata, che resta)",
    ),
    # 10.3.14 (regola del proprietario): i tasti delle velocità in Home Assistant sono solo la finestra
    # Telecomando; la scelta arriva da lì, dal telecomando della VMC o dall'App (Registro Comandi e Scelte)
    Testo("(Telecomando, scheda o App)", "(finestra Telecomando, telecomando della VMC o App)", 2),
    Testo(
        "(per esempio con il Telecomando)", "(per esempio con la finestra Telecomando)"
    ),
    Testo(
        "(la Velocità 1 scelta dall'App con la VMC già a Velocità 1 no: l'automazione non"
        " la distingue dalla ripartenza della VMC, che dopo un Black-Out può riaccendersi"
        " da sola a Velocità 1)",
        "(tranne una Velocità scelta dal telecomando della VMC o dall'App uguale a quella che"
        " la VMC ha già: la lettura non cambia e Home Assistant non la vede)",
    ),
    # 10.3.14 (audit C2-N2 della 10.3.13): dei tasti della finestra Telecomando la Ripartenza della
    # VMC guarda solo l'ultimo premuto (un tasto di un'altra velocità e poi quello della velocità
    # di prima non la fermano)
    Testo(
        "se la VMC riparte da sola a Velocità 1 dopo un taglio della corrente troppo breve"
        " per il Rilevamento o avvenuto a Home Assistant spento (la sua velocità torna"
        " leggibile a Velocità 1 senza un comando di un'altra Velocità mandato dopo l'ultima"
        " lettura), la ripartenza vale come un Black-Out:",
        "un taglio della corrente troppo breve per il Rilevamento o avvenuto a Home Assistant"
        " spento (la velocità della VMC torna leggibile senza un comando di un'altra"
        " Velocità mandato dopo l'ultima lettura; dei tasti della finestra Telecomando conta"
        " solo l'ultimo premuto) vale come un Black-Out:",
    ),
    Testo(
        "una Velocità 1 scelta dall'App o dal telecomando della VMC mentre la velocità non si"
        " leggeva non si distingue dalla ripartenza)",
        "una Velocità 1 scelta dall'App o dal telecomando della VMC mentre la velocità non si"
        " leggeva non viene riconosciuta come una scelta)",
    ),
)


# 10.3.13 (audit della 10.3.12, B2-N2): regola del proprietario, mai la Velocità 1 nella
# stessa frase del ritorno della corrente o del Black-Out. Il comando dato spegnendo
# l'interruttore del Calendario con Inquinanti presenti resta detto come nel Foglio Logiche
# A27 («SALVO INQUINANTI»: la VMC si arresta quando rientrano), senza nominarne la velocità.
CORREZIONI_10313 = (
    Testo(
        "al ritorno della corrente la VMC si arresta dopo 32 Secondi (o va a Velocità 1, se"
        " l'interruttore è stato spento con Inquinanti presenti);",
        "al ritorno della corrente la VMC si arresta dopo 32 Secondi (se l'interruttore è stato"
        " spento con Inquinanti presenti, si arresta quando rientrano);",
    ),
)


def correggi_10312(testo: str) -> str:
    """``testo`` (la voce 17 della scheda della beta, che resta com'è) con le correzioni della
    10.3.12 e della 10.3.13 che hanno anche la descrizione dell'automazione e la scheda nativa."""
    for correzione in (*CORREZIONI_10312, *CORREZIONI_10313):
        testo = modello_testo(correzione.prima).sub(lambda _m, c=correzione: c.dopo, testo)
    return testo


# I testi da aggiornare (regola del progetto: quando il comportamento cambia, si aggiornano
# tutte le descrizioni). Domani non ci sono il package né i suoi file (vmc_master.yaml, le
# esclusioni dal Recorder, la cartella dei backup), gli aiutanti, le automazioni e gli
# script: c'è l'integrazione, con spie (sensori binari), interruttori e pulsanti.
TESTI = (
    Testo(
        "il package usa la sonda della VMC", "l'integrazione usa la sonda della VMC", 2
    ),
    Testo("'Interruttori (input_boolean)'", "'Interruttori'"),
    Testo("'Orari (input_datetime)'", "'Orari'"),
    Testo("'Valori numerici (input_number)'", "'Valori numerici'"),
    Testo("'Selettori (input_select)'", "'Selettori'"),
    Testo("'Testi (input_text)'", "'Testi'"),
    Testo("Se il Package ti è utile", "Se l'integrazione ti è utile"),
    Testo(
        "/marketplace/repository?owner=DanRobo76&repository=VMC-HELTY-FLOW-MARKETPLACE&",
        "/marketplace/repository?owner=DanRobo76&repository=VMC-HELTY-FLOW-MASTER&",
    ),
    Testo(
        '<a href="https://github.com/DanRobo76/VMC-HELTY-FLOW">GitHub</a>',
        '<a href="https://github.com/DanRobo76/VMC-HELTY-FLOW-MASTER">GitHub</a>',
    ),
    Testo(
        "Sono i dati da cui il Package ricava",
        "Sono i dati da cui l'integrazione ricava",
    ),
    # 10.3.2: a fine Fascia la finestra «Timer Lettura Dati VMC» resta aperta (Booleans Off
    # con mantieni_pannelli, come le altre schede e finestre)
    Testo(
        "chiude con la scheda «Sensori - Selezionati» e alla fine di ogni Fascia del"
        " Calendario. Gli intervalli sono gli scan_interval del file vmc_master.yaml e non si"
        " modificano dalla scheda.",
        "chiude con la scheda «Sensori - Selezionati». Gli intervalli sono fissati"
        " dall'integrazione e non si modificano dalla scheda.",
    ),
    Testo(
        "si sovrappongono ai comandi dell'automazione VMC Master:",
        "si sovrappongono ai comandi dell'integrazione VMC Master:",
    ),
    Testo(
        "le decisioni restano solo all'automazione,",
        "le decisioni restano solo all'integrazione,",
    ),
    Testo(
        "influenzano il comportamento del Package",
        "influenzano il comportamento dell'integrazione",
        2,
    ),
    Testo("bypassando il presente Package.", "bypassando l'integrazione."),
    Testo(
        "Il Package confronta il Δ solo con il Set",
        "L'integrazione confronta il Δ solo con il Set",
    ),
    Testo("dello script della Fascia", "della procedura della Fascia", 4),
    Testo(
        "Il controllo che il Package esegue", "Il controllo che l'integrazione esegue"
    ),
    Testo(
        "Cancella dal database lo storico (grafici e registro) delle entità del Package;"
        " entità e impostazioni restano invariate. Prima di procedere mostra un riquadro"
        " con il numero e l'elenco delle sole entità registrate nel database e chiede"
        " conferma con «Sì» o «No». Le entità registrate e quelle escluse sono indicate"
        " nell'unico elenco della sezione «recorder» del file vmc_master.yaml (riga"
        " commentata con # = registrata). Il file è scritto dall'integrazione e non va"
        " modificato: se viene modificato a mano, all'avvio di Home Assistant la sua copia"
        " viene salvata nella cartella vmc_master_backup, il file torna quello"
        " dell'integrazione e compare una notifica.",
        "Cancella dal database lo storico (grafici e registro) delle entità della VMC,"
        " compresi i valori orari di Totale Aria Scambiata e Totale N° Ricambi Aria;"
        " entità e impostazioni restano invariate. Prima di procedere mostra un riquadro"
        " con il numero e l'elenco delle entità e chiede conferma con «Sì» o «No».",
    ),
    # 10.3.8: «Pulisci cronologia Entità» cancella anche le statistiche orarie dei due totali
    # dell'aria scambiata (aggancio dell'integrazione, nativa/statistiche.py): il riquadro di
    # conferma e la voce 20 lo dicono
    Testo(
        "elencate qui sotto. Le entità, i loro valori attuali e le impostazioni restano"
        " invariati. L'operazione non si può annullare. <table",
        "elencate qui sotto, compresi i valori orari di Totale Aria Scambiata e Totale N°"
        " Ricambi Aria. Le entità, i loro valori attuali e le impostazioni restano"
        " invariati. L'operazione non si può annullare. <table",
    ),
    # con la 10.3.11 (nota S2 dell'audit a1) anche: con Home Assistant riavviato nei 30
    # secondi dopo l'azzeramento il dettaglio al secondo si cancella al riavvio
    # (StatisticheTotali.avvia)
    Testo(
        "30 secondi dopo l'azzeramento il dettaglio al secondo si cancella dal database,"
        " mentre i valori orari restano (statistiche a lungo termine di Home Assistant, che"
        " la pulizia periodica del database non cancella).",
        "30 secondi dopo l'azzeramento (o al riavvio, se Home Assistant si riavvia prima) il"
        " dettaglio al secondo si cancella dal database, mentre i valori orari restano"
        " (statistiche a lungo termine di Home Assistant, che la pulizia periodica del"
        " database non cancella). «Pulisci cronologia Entità» cancella anche i valori"
        " orari.",
    ),
    Testo(
        "<b>Quando i sensori della VMC vengono ricaricati</b>: dopo un aggiornamento"
        " dell'integrazione, 20-60 secondi dopo l'avvio, oppure con Impostazioni →"
        " Strumenti → YAML → Ricarica.",
        "<b>Quando i sensori della VMC vengono ricaricati</b>: dopo un aggiornamento"
        " dell'integrazione oppure con «Ricarica» nel menu dell'integrazione"
        " (Impostazioni → Dispositivi e servizi).",
    ),
    Testo(
        "<strong>Nota Conferma degli Script</strong>",
        "<strong>Nota Conferma dei Pulsanti</strong>",
    ),
    Testo("Ogni script chiede conferma", "Ogni pulsante chiede conferma"),
    Testo(
        "<strong>Nota Countdown degli Script</strong>",
        "<strong>Nota Countdown dei Pulsanti</strong>",
    ),
    Testo(
        "Mentre gira uno script che dura qualche secondo,",
        "Mentre è in corso un'operazione che dura qualche secondo,",
    ),
    Testo(
        "se l'automazione finisce prima gli eventi in coda), Profilo Inizializzazione 10"
        " s, Reset Filtro 5 s. Alla fine dello script la riga scompare. Gli altri script"
        " durano al massimo pochi secondi",
        "se l'integrazione finisce prima gli eventi in coda), Profilo Inizializzazione 10"
        " s, Reset Filtro 5 s. Alla fine dell'operazione la riga scompare. Le altre"
        " operazioni durano al massimo pochi secondi",
    ),
    # b46: il campo «Cambia IP VMC» non c'è più (riga tolta): la sua nota dice solo dove
    # si cambia l'IP
    Testo(
        "<strong>Nota Cambia IP VMC (Riavvio di H.A.)</strong>",
        "<strong>Nota Cambia IP VMC</strong>",
    ),
    Testo(
        "Il campo cambia l'IP con cui Home Assistant comunica con la VMC sulla porta 5001."
        " Sono ammessi quattro numeri da 0 a 255 separati da punti, senza zeri iniziali."
        " Non sono ammessi 0.x.x.x, 127.x.x.x, 169.254.x.x e gli indirizzi da 224.x.x.x"
        " in su. L'IP non deve essere già usato da un'altra VMC. Questo controllo vede"
        " solo le VMC già attive: una VMC appena aggiunta, in attesa del riavvio di Home"
        " Assistant, non viene vista. In quel caso, dopo il riavvio l'integrazione rimette"
        " l'IP di prima e lo segnala. Poi l'integrazione controlla che a quell'IP risponda"
        " la VMC con il suo nome. Se il nome della VMC non è ancora stato letto, basta che"
        " risponda una VMC. Se un controllo non va bene, non cambia nulla e sotto il campo"
        " compare il motivo. Altrimenti l'IP viene aggiornato in tutti i file del Package"
        " e dopo 2 secondi Home Assistant si riavvia. Il riavvio parte anche se"
        " l'Automazione VMC Master sta eseguendo altri eventi. Il campo non chiede"
        " conferma: verificare l'IP prima di scriverlo. Per salvare un IP a cui la VMC non"
        " risponde: Impostazioni → Dispositivi e servizi, nella pagina dell'integrazione,"
        " icona ingranaggio sulla riga della VMC → «Cambia l'IP della VMC».",
        "L'IP della VMC si cambia da *Impostazioni → Dispositivi e servizi → VMC Master →"
        " ⚙️ → Cambia l'IP della VMC*.",
    ),
    Testo(
        "si è appena avviato (per esempio dopo Cambia IP VMC), prima",
        "si è appena avviato, prima",
    ),
    Testo(
        "correttamente alle automazioni e/o comandi.",
        "correttamente alle logiche automatiche e/o ai comandi.",
    ),
    Testo(
        "attende che l'automazione termini l'azione in corso",
        "attende che l'integrazione termini l'azione in corso",
    ),
    Testo(
        "Inizializza tutte le Variabili Booleane su [False]",
        "Inizializza tutte le Spie e tutti gli Interruttori su Off",
        2,
    ),
    # b44: per una VMC nuova il Profilo Inizializzazione parte da solo, una volta
    # (__init__._inizializza_una_volta); il pulsante serve per rifarlo
    Testo(
        "Da impiegare solo la prima volta appena installato il Package.",
        "Parte da solo una volta, 140 s dopo l'aggiunta di una VMC nuova (se la VMC è "
        "spenta, quando si accende); non parte per una VMC riaggiunta o passata dalla "
        "versione Marketplace. Il pulsante serve per rifarlo.",
    ),
    # I 24 Tempi di Attesa domani sono valori interni del motore (nessuna entità: nessuno li
    # può cambiare) e lo script che li ripristina è interno (nessun pulsante): riportarli ai
    # valori originali, nel Profilo Inizializzazione o a ogni avvio, non cambia niente di
    # quello che l'utente vede. 10.3: i Profili sono 7 (il 7° è il Profilo Segnale Luminoso),
    # e il Profilo Inizializzazione dice quali esegue
    Testo(
        "Attiva i 6 Profili sopra Esposti, Riporta i Tempi di Attesa ai Valori Originali,",
        f"Attiva i 7 Profili sopra Esposti ({PROFILI_ELENCO}),",
    ),
    Testo("Disattiva i 6 Profili sopra Esposti,", "Disattiva i 7 Profili sopra Esposti,"),
    # 10.3: a fine Fascia il Segnale Luminoso resta com'è (Booleans Off con
    # mantieni_pannelli), il Panic Button spegne Invio Notifica Audio (come nel package) e
    # Invio Segnale Luminoso; 10.3.2: a fine Fascia anche le schede e le finestre aperte
    # restano aperte (mantieni_pannelli) e la lampadina si spegne solo se mostra il segnale;
    # 10.3.12 (audit della 10.3.12, A3-N5): il Panic Button spegne la lampadina anche se mostra
    # la Prova (voce 23), il testo lo dice
    Testo(
        "le spie (e le schede aperte dell'interfaccia) vengono riportate su OFF, mentre gli"
        " interruttori VMC ON/OFF e le impostazioni Audio restano invariati. Il"
        " Panic Button spegne anche gli interruttori VMC ON/OFF e arresta la VMC.",
        "le spie vengono riportate su OFF, mentre le schede e le finestre aperte"
        " dell'interfaccia, gli interruttori VMC ON/OFF, le impostazioni Audio e quelle del"
        " Segnale Luminoso restano invariati. Il Panic Button spegne anche gli interruttori"
        " VMC ON/OFF, [Invio Notifica Audio] e [Invio Segnale Luminoso] (dalla 10.3.1 anche"
        " la sua lampadina, se mostra il segnale o la Prova) e arresta la VMC.",
    ),
    # lo script non è nella scheda nativa: la sua nota non serve (prova del proprietario del
    # 27-11-2026); il testo parte dalla fine della nota di prima, che resta con il suo «<br>»
    Testo(
        "(10 s). Non riavvia Home Assistant.\n<br>\n<strong>VMC Master - Ripristina Tempi di"
        " Attesa Originali</strong>\nNon ha un pulsante nella scheda: i Tempi di Attesa sono"
        " fissi e non vanno modificati.\nRiporta i 24 Tempi di Attesa dell'Automazione ai"
        " Valori Originali. È compreso nel Profilo Inizializzazione e parte da solo a ogni"
        " avvio di Home Assistant.",
        "(10 s). Non riavvia Home Assistant.",
    ),
    Testo(
        "<summary><b>16 Booleans ON</b></summary>",
        "<summary><b>16 Spie e Interruttori ON</b></summary>",
    ),
    Testo(
        "le variabili booleane (input_boolean) del Package che in questo momento sono su"
        " ON. Sono le «spie» con cui le automazioni ricordano quale logica sta comandando"
        " la VMC e a quale velocità tornare. Le variabili sono raggruppate per funzione:"
        " un riquadro compare solo se almeno una sua variabile è ON; se nessuna è ON la"
        " voce resta vuota.",
        "le spie e gli interruttori dell'integrazione che in questo momento sono su ON."
        " Con le «spie» l'integrazione ricorda quale logica sta comandando la VMC e a"
        " quale velocità tornare. Spie e interruttori sono raggruppati per funzione: un"
        " riquadro compare solo se almeno uno dei suoi è ON; se nessuno è ON la voce resta"
        " vuota.",
    ),
    Testo(
        "Le spie sono gestite solo dalle automazioni e non vanno modificate a mano.",
        "Le spie sono gestite solo dall'integrazione e non si possono modificare a mano.",
    ),
    Testo(
        "I Secondi indicati sono fissi e non vanno modificati: il Profilo"
        " Inizializzazione li riporta comunque ai valori",
        "I Secondi indicati sono fissi e non si possono modificare.",
    ),
    Testo("originali. Mentre l'automazione", "Mentre l'integrazione"),
    # 10.3.12 (audit 10.3.12, T1): «l'automazione non la distingue» non c'è più (CORREZIONI_10312)
    Testo(
        "(automazione «VMC Master - Ripartenza della VMC»;",
        "(logica «Ripartenza della VMC» dell'integrazione;",
    ),
    Testo(
        "avviso di aggiornamento del Package",
        "avviso di aggiornamento dell'integrazione",
    ),
    # 10.3.15: 5 volte, con «la velocità di un comando dell'automazione ancora in viaggio» che va persa
    # (voce 17, punto 3 del Foglio Logiche del 16-12-2026, A27 N.B.); tre scelte (QC11, Foglio del 25-12-2026): 6 volte,
    # con «uguale a quella di un comando dell'automazione mandato prima di un'altra scelta dall'App»
    Testo("comando dell'automazione", "comando dell'integrazione", 6),
    Testo("Il Package lo ricava dal", "L'integrazione lo ricava dal"),
    Testo(
        "Il Package confronta il Punto di Rugiada Interno",
        "L'integrazione confronta il Punto di Rugiada Interno",
    ),
    Testo(
        "che leggono le spie e le allerte dell'automazione. Servono solo"
        " all'interfaccia: non comandano la VMC e non registrano storico. Dopo il Panic"
        " Button o il Profilo Inizializzazione si ricalcolano da soli.",
        "che leggono le spie e le allerte dell'integrazione. Servono solo"
        " all'interfaccia: non comandano la VMC. Dopo il Panic Button o il Profilo"
        " Inizializzazione si ricalcolano da soli."
        # 10.3.5: il LED verde e il LED viola hanno ancora i nomi di prima nel sensore
        " Nel sensore [Stato LED Interfaccia] il LED verde ha il valore «bianco» e il LED"
        " viola il valore «grigio».",
    ),
    # 9.0.0b47 (testi più chiari, il comportamento non cambia): la durata del Ping; 10.3.1:
    # la durata vera senza risposta (circa 5 s con icmplib, non 4) e quando compare OFF-Line;
    # 10.3.2: i ping non partono «uno al secondo» (senza risposta a 0, 2 e 4 s: 1 s di attesa
    # più 1 s di pausa; con la risposta a 0, 1 e 2 s) ...
    Testo(
        "Home Assistant la controlla ogni 10 secondi.",
        "Home Assistant la controlla ogni 10 secondi. Ogni controllo invia 3 ping uno dopo"
        " l'altro: per ognuno aspetta la risposta al massimo 1 secondo, poi fa 1 secondo di"
        " pausa; basta una risposta perché la VMC risulti ON-Line. Con la VMC accesa il"
        " controllo dura circa 2 secondi. Con la VMC spenta nessun ping riceve risposta:"
        " OFF-Line compare quando"
        " anche il terzo resta senza risposta, circa 5 secondi dopo l'inizio del controllo,"
        " quindi da circa 5 a circa 15 secondi dopo lo spegnimento (dipende da quando parte"
        " il controllo). OFF-Line compare già al primo controllo senza risposta; i 32"
        " secondi di «Rilevazione Black-Out tra» servono solo a considerare la VMC in"
        " Black-Out.",
    ),
    # ... e (10.3.1) la finestra «Timer Lettura Dati VMC»: come si legge il tempo, che cosa
    # legge ogni voce, che cosa è la riga sotto ogni voce (l'ultima volta che è cambiato
    # l'istante di fine del conto, non sempre l'ultima lettura; 10.3.2: anche per Ping e
    # Sensori Ventilazione, appena aperta la finestra, è l'apertura) e che cosa segna il conto
    # del Ping; 10.3.4: una lettura o un Ping falliti solo per Home Assistant fermo si
    # ripetono subito; 10.3.7: solo se il blocco copre la fine dell'attesa (o, per il Ping,
    # non lascia finire i 3 ping), fino a 3 volte (nativa/letture.py)
    Testo(
        "calcolato dall'ultima lettura registrata, e sotto ogni voce da quanto tempo è"
        " avvenuta l'ultima lettura.",
        "calcolato dall'ultima lettura registrata. Il tempo si legge come un timer: «9»"
        " sono 9 secondi, «13:38» sono 13 minuti e 38 secondi, «15:33:25» sono 15 ore, 33"
        " minuti e 25 secondi. Sensori Ventilazione (comando VMGH?) legge velocità, LED del"
        " pannello, sensori accesi o spenti e portata; Sensori Ambientali (comando VMGI?)"
        " legge temperature, umidità, CO₂ e VOC delle sonde della VMC; Sensori Lan (VMSL?)"
        " legge i dati di rete e Sensore Nome (VMNM?) il nome della VMC. Sotto ogni voce c'è"
        " da quanto tempo quel conto è ripartito: per Ping e Sensori Ventilazione è l'ultima"
        " lettura (appena aperta la finestra, l'apertura), per le altre può essere anche un"
        " riallineamento del conto o l'apertura della finestra; l'ultima lettura vera è"
        " l'intervallo meno il tempo che manca (es."
        " Sensori Ambientali a 13:38: 20:27 meno 13:38, cioè 6 minuti e 49 secondi fa). Per"
        " il Ping l'ultima lettura registrata è la fine del controllo precedente: il"
        " controllo successivo parte di solito quando il conto segna circa 2-3 secondi e,"
        " con la VMC spenta, OFF-Line compare circa 5 secondi dopo, quando il conto è già"
        " ripartito. Il conto è solo un'indicazione, riallineata una volta al minuto se è"
        " spostata di più di 2 secondi: non è lui a far partire le letture. Se Home"
        " Assistant resta fermo (per esempio con la memoria del computer piena) fino alla"
        " fine dell'attesa della risposta, o durante un controllo del Ping così a lungo da"
        " non lasciar finire i 3 ping, si ripete subito solo la lettura o il controllo non"
        " riuscito, fino a 3 volte se Home Assistant si ferma ancora (poi OFF-Line o"
        " l'errore compaiono lo stesso); un blocco più breve, a metà attesa, non fa ripetere"
        " niente. Così un blocco di Home Assistant da solo"
        " non rende la VMC OFF-Line e non scrive errori nel registro; con la VMC davvero"
        " spenta, OFF-Line e l'errore arrivano dopo la ripetizione.",
    ),
    # ... e la [Nota 3] (Nota 3 dello schema «Logiche di Funzionamento»), spiegata nelle
    # Note della voce 7; la voce 17 e le scritte delle allerte dicono dove leggerla
    Testo(
        "• L'avvio e l'arresto non hanno effetto durante le Fasce del Calendario.",
        "• <b>[Nota 3] Velocità 1 dell'Umidità con la Free Cool./Heat. sospesa</b> (è la"
        " Nota 3 dello schema «Logiche di Funzionamento» in fondo alla voce 17). Con"
        " l'interruttore della Free Cooling o della Free Heating su ON, nel mese"
        " programmato, se la temperatura esterna non è favorevole la Free è sospesa e la"
        " VMC resta ferma in attesa. Se in questa attesa è in corso un'allerta Umidità, la"
        " VMC va a Velocità 1, qualunque sia la [Set Velocità Umidità di Avvio] (con"
        " Velocità 0 resta ferma), e a fine Umidità torna a Velocità 0; con gli Inquinanti"
        " va a Velocità 1 fino al loro rientro. Quando la temperatura esterna torna"
        " favorevole la VMC riprende da sola la Free Cooling o la Free Heating, dopo 24"
        " secondi (20 secondi con gli Inquinanti). <br><br> • L'avvio e l'arresto non"
        " hanno effetto durante le Fasce del Calendario.",
    ),
    Testo(
        "un'altra Velocità di avvio la VMC va a Velocità 1 [Nota 3]",
        "un'altra Velocità di avvio la VMC va a Velocità 1 [Nota 3, voce 7]",
    ),
    Testo(
        "(con un'allerta Umidità in corso la VMC, a Velocità 1 [Nota 3], si ferma",
        "(con un'allerta Umidità in corso la VMC, a Velocità 1 [Nota 3, voce 7], si ferma",
    ),
    Testo(
        "finché quell'allerta non è finita (salvo la sospensione Free Cool./Heat.:"
        " l'Umidità parte comunque a Velocità 1 [Nota 3]",
        "finché quell'allerta non è finita (salvo la sospensione Free Cool./Heat.:"
        " l'Umidità parte comunque a Velocità 1 [Nota 3, voce 7]",
    ),
    Testo(
        "Se invece si entra prima nel Calendario, oppure è già in corso un'altra allerta, e"
        " poi sale l'umidità, l'allerta Umidità non scatta e l'interruttore si spegne"
        " normalmente (salvo la sospensione Free Cool./Heat.: l'Umidità parte comunque a"
        " Velocità 1 [Nota 3]",
        "Se invece si entra prima nel Calendario, oppure è già in corso un'altra allerta, e"
        " poi sale l'umidità, l'allerta Umidità non scatta e l'interruttore si spegne"
        " normalmente (salvo la sospensione Free Cool./Heat.: l'Umidità parte comunque a"
        " Velocità 1 [Nota 3, voce 7]",
    ),
    Testo(
        "VELOCITÀ 1 PER L'ALLERTA UMIDITÀ [NOTA 3]:",
        "VELOCITÀ 1 PER L'ALLERTA UMIDITÀ [NOTA 3, PANNELLO INFORMAZIONI, VOCE 7]:",
        2,
    ),
    # 10.1: la voce 15 dice dove si sceglie la voce che legge le Notifiche Audio; 10.2: e
    # il suo nome, che il Profilo Audio rimette a Google Translate con «Predefinita»; 10.3:
    # i valori impostabili del Segnale Luminoso, dopo quelli dell'audio
    Testo(
        "[Volume Media Player] da 0 a 1 (passo 0,05; 0,30 = 30 %); orari di inizio e fine"
        " della Notifica Audio in ore e minuti. I valori impostati dai Profili si possono poi"
        " modificare liberamente entro i rispettivi intervalli.",
        "[Volume Media Player] da 0 a 1 (passo 0,05; 0,30 = 30 %); orari di inizio e fine"
        f" della Notifica Audio in ore e minuti; [{segnale.NOME_LUMINOSITA}] da"
        f" {segnale.LUMINOSITA_MIN} a {segnale.LUMINOSITA_MAX} % (passo"
        f" {segnale.LUMINOSITA_PASSO}); orari di inizio e fine del Segnale Luminoso in ore e"
        " minuti. I valori impostati dai Profili si possono poi modificare liberamente entro i"
        " rispettivi intervalli. La voce che legge le Notifiche Audio si sceglie in"
        " [Seleziona Voce Notifiche Audio], fra quelle installate in Home Assistant, e il"
        " suo nome in [Seleziona Nome Voce] («Predefinita» o uno dei nomi italiani della"
        " voce, per esempio Elsa o Diego di Home Assistant Cloud). Il Profilo Audio rimette"
        " Google Translate (se è installato) con il nome «Predefinita».",
    ),
    # 10.2: il Profilo Audio rimette Google Translate come voce delle Notifiche Audio (una
    # voce in più nell'elenco del «<pre>», dopo l'ultima riga dell'elenco)
    Testo(
        "Inquinanti, PdR, Free Cool./Heat., Umidità, Black-Out, Status Velocità, Riepilogo)",
        "Inquinanti, PdR, Free Cool./Heat., Umidità, Black-Out, Status Velocità, Riepilogo)"
        "\n - Google Translate come voce delle Notifiche Audio (se è installato), con il"
        " nome «Predefinita»",
    ),
    # i richiami alle Note della voce 15 dicono dove sono
    Testo(
        "Vedere Pannello Informazioni, Nota Entità Scelte non Disponibili.",
        "Vedere Pannello Informazioni, voce 15, Nota Entità Scelte non Disponibili.",
    ),
    Testo(
        "sono spiegati nella Nota Entità Scelte non Disponibili.",
        "sono spiegati nella Nota Entità Scelte non Disponibili, qui sopra.",
    ),
    Testo(
        "(vedere la Nota Avvio di Home Assistant).",
        "(vedere la Nota Avvio di Home Assistant, qui sotto).",
        2,
    ),
    # 10.3.2: le notifiche della Nota Entità Scelte non Disponibili compaiono solo con Invio
    # Notifica acceso e la VMC ON-Line (trigger «… Errore [Interfaccia]» e script degli
    # elenchi, come dicono le loro descrizioni)
    Testo(
        "Selezionati» e dalla notifica «Non Disponibile» (con il valore della VMC in uso);",
        "Selezionati» e, con [Invio Notifica] acceso e la VMC ON-Line, dalla notifica «Non"
        " Disponibile» (con il valore della VMC in uso);",
    ),
    Testo(
        "è più nell'elenco compare la notifica «Aggiornare Manualmente…»: va scelta di nuovo.",
        "è più nell'elenco va scelta di nuovo: con [Invio Notifica] acceso e la VMC ON-Line lo"
        " ricorda la notifica «Aggiornare Manualmente…».",
    ),
    # ... e (decisione del proprietario del 02-12-2026) spegnendo Invio Notifica si tolgono
    # (anche dal Panic Button)
    Testo(
        "nell'app, compare la notifica «Non Disponibile», solo in Home Assistant: le notifiche"
        " sul cellulare non partono finché non lo si sceglie di nuovo.",
        "nell'app, con [Invio Notifica] acceso e la VMC ON-Line compare la notifica «Non"
        " Disponibile», solo in Home Assistant: le notifiche sul cellulare non partono finché"
        " non lo si sceglie di nuovo. Le notifiche di questa Nota si tolgono anche spegnendo"
        " [Invio Notifica].",
    ),
    # 10.3.5 (decisione del proprietario del 03-12-2026): nella gif il LED senza allerte è
    # verde (prima bianco) e il LED della VMC OFF-Line è viola (prima grigio), come la
    # lampadina del Segnale Luminoso (una lampadina non sa fare il grigio)
    Testo(
        "il LED bianco si accende e si spegne lentamente,",
        "il LED verde si accende e si spegne lentamente,",
    ),
    # 10.3.7: il LED viola anche nel ripristino dopo un Black-Out e con il Comando non
    # eseguito nel Calendario (la prima card della scheda, come la lampadina)
    Testo(
        "il LED giallo (allerta che blocca la VMC) e il LED grigio (OFF-Line) lampeggiano.",
        "il LED giallo (allerta che blocca la VMC) e il LED viola (OFF-Line e gli altri casi"
        " della tabella) lampeggiano.",
    ),
    Testo(
        f"LED lampeggiante</td><td {_CELLA}>VMC OFF-Line o Non disponibile</td>",
        f"LED lampeggiante</td><td {_CELLA}>{QUANDO_VIOLA}</td>",
    ),
    Testo(
        '<font color="#a6ada2">■</font> Grigio</td>',
        f'<font color="{COLORE_VIOLA}">■</font> Viola</td>',
    ),
    Testo(
        '<font color="#a0c48c">■</font> Bianco</td>',
        f'<font color="{COLORE_VERDE}">■</font> Verde</td>',
        2,
    ),
    # 10.3.11 (nota N5 dell'audit): il LED dell'Umidità ha un nome solo, «Azzurro», come nella
    # voce 23, nei README, nel sensore «Segnale Luminoso in Corso», nell'immagine e nel video
    # (i valori del sensore Stato LED Interfaccia restano quelli di sempre: «blu»)
    Testo(
        '<font color="#6dbccb">■</font> Blu</td>',
        '<font color="#6dbccb">■</font> Azzurro</td>',
    ),
    # 10.3.5: le 7 gif con il LED nuovo, l'immagine della voce 22 e l'anteprima del video
    # hanno un «?v=» nuovo (con quello di prima il browser può mostrare l'immagine vecchia
    # dalla sua cache); 10.3.11: l'immagine della voce 22 un altro (scritta «Azzurro»)
    *(
        Testo(f"{nome}?v={prima}", f"{nome}?v={dopo}", volte)
        for nome, prima, dopo, volte in (
            ("ferma_normale.webp", "20261107b", IMMAGINI_LED_NUOVO, 1),
            ("ferma_off_line.webp", "20261107b", IMMAGINI_LED_NUOVO, 2),
            ("normale_iperventilazione.webp", "20261107", IMMAGINI_LED_NUOVO, 1),
            ("normale_velocita_1_notturna.webp", "20261107", IMMAGINI_LED_NUOVO, 1),
            ("normale_velocita_2.webp", "20261107", IMMAGINI_LED_NUOVO, 1),
            ("normale_velocita_3_free.webp", "20261107", IMMAGINI_LED_NUOVO, 1),
            ("normale_velocita_4.webp", "20261107", IMMAGINI_LED_NUOVO, 1),
            ("23_intestazione.png", "20261107b", IMMAGINE_23_NUOVA, 2),
        )
    ),
    # il video di presentazione (come nei README): v11 con i LED nuovi della 10.3.5, v12 della
    # 10.3.7, v13 della 10.3.11 (vedi ANTEPRIMA_VIDEO_NUOVA)
    Testo(
        "anteprima_scene_IT.webp?v=20261201",
        f"anteprima_scene_IT.webp?v={ANTEPRIMA_VIDEO_NUOVA}",
    ),
    # 10.3.11 (nota A5-2 dell'audit): il riquadro «Rischio Muffa: Status Medie» scrive i giorni
    # interi già passati (per difetto): con ``round(0)`` da 27,5 a 27,9 giorni scriveva
    # «28 / 28 giorni» senza «(completa)» (e così per 56 e 84); così «N / N» c'è solo con
    # «(completa)» e la riga delle 12 Settimane arriva al massimo a «83 / 84»
    *(
        Testo(
            f"{{{{ [g, {n}] | min | round(0) | int }}}} / {n} giorni",
            f"{{{{ [g, {n}] | min | int }}}} / {n} giorni",
        )
        for n in (28, 56, 84)
    ),
    # 10.3.11 (nota A5-3 dell'audit): la media è mobile ora per ora (finestra «adesso - 84
    # giorni», memoria.media): alla prima ora dell'85° giorno contiene ancora 23 ore del 1°;
    # nessuna ora del 1° giorno solo dopo 85 giorni
    Testo(
        "(per esempio all'85° giorno la media di 12 Settimane va dal 2° all'85° giorno).",
        "(per esempio dopo 85 giorni la media di 12 Settimane non contiene più il 1° giorno).",
    ),
    # 10.3.12 e 10.3.13: le correzioni della voce 17 che ha anche la descrizione dell'automazione
    *CORREZIONI_10312,
    *CORREZIONI_10313,
    # 10.3.12 (A5-R2, A2-N3): la Nota VMC di nuovo ON-Line della voce 1, senza «la VMC riparte
    # da sola a velocità 1» (regola 4 del proprietario); 10.3.14 (audit C2-N2 della 10.3.13): dei
    # tasti della finestra Telecomando conta solo l'ultimo premuto
    Testo(
        "Lo stesso compare se la VMC riparte da sola a velocità 1 dopo un taglio della corrente"
        " troppo breve per la rilevazione del Black-Out o avvenuto a Home Assistant spento (la"
        " sua velocità torna leggibile a velocità 1 senza un comando)",
        "Lo stesso compare anche dopo un taglio della corrente troppo breve per la rilevazione"
        " del Black-Out o avvenuto a Home Assistant spento (la velocità della VMC torna"
        " leggibile senza un comando; dei tasti della finestra Telecomando conta solo l'ultimo"
        " premuto)",
    ),
    # 10.3.12 (A5 §4): i tasti della scheda sono la «finestra Telecomando» (il telecomando
    # fisico è il «telecomando della VMC»): voci 2 e 3; niente «camera» negli esempi (voce 8)
    Testo("<b>Telecomando.</b>", "<b>Finestra Telecomando.</b>", 2),
    Testo("- Locale Camera: -5°C", "- Zona Notte: -5°C"),
    # 10.3.12 (O1): le immagini da VMC-HELTY-FLOW-MASTER (vedi IMMAGINI)
    Testo(IMMAGINI_DI_PRIMA, IMMAGINI, 75),
    # 10.3.14 (classe di N-C4-1, audit della 10.3.13): con il dato mancante i Punti di Rugiada e la
    # Verifica Lim. Δ P. di Rugiada dicono «Non disponibile» (non più «[Non Disponibile]», valore
    # che il Pannello non conosce). Il Msg 24 compare come prima: con il Lim. Δ PdR «Non
    # disponibile» per il dato mancante, non quando manca la lettura delle sonde della VMC
    # (sensori memorizzata), che dà anch'essa «Non disponibile»
    Testo(
        "[NON CALCOLABILE] O [NON DISPONIBILE], L'ALLERTA TERMINA",
        "[NON CALCOLABILE] O NON DISPONIBILE, L'ALLERTA TERMINA",
        8,
    ),
    Testo(
        "states('sensor.vmc_master_punto_di_rugiada_verifica_confronto') =="
        ' "[Non Disponibile]" )',
        "(states('sensor.vmc_master_punto_di_rugiada_verifica_confronto') =="
        ' "Non disponibile" and states(\'sensor.vmc_master_sensori_memorizzata\') not in'
        ' ["sconosciuto", "unknown", "", "unavailable", "Non disponibile"]) )',
    ),
)
# Fra due parole del testo: uno spazio, oppure un a capo con il rientro (mai una riga vuota)
_SPAZIO = r"(?:[ \t]+|[ \t]*\r?\n[ \t]*)"
# Fra due capoversi: un a capo, una riga vuota e un a capo con il rientro
_CAPOVERSO = r"[ \t]*\r?\n[ \t]*\r?\n[ \t]*"


def modello_testo(prima: str) -> re.Pattern[str]:
    """Il testo ``prima`` come espressione regolare: ogni spazio è uno spazio o un a capo,
    ogni ``\\n`` una riga vuota."""
    return re.compile(
        _CAPOVERSO.join(
            _SPAZIO.join(re.escape(p) for p in capoverso.split(" "))
            for capoverso in prima.split("\n")
        )
    )


@dataclass(frozen=True)
class Aggiunta:
    """Un testo che c'è solo domani (10.3), aggiunto senza togliere niente: entra subito dopo
    il testo di oggi ``dopo`` (come il ``prima`` di ``Testo``; può avere nomi di oggi, che il
    passo «nome» traduce come sempre), trovato una volta sola in tutta la scheda, dentro un
    testo ripiegato (``>``).

    ``nuovo``: il testo che entra nel rigo, subito dopo ``dopo`` (con i nomi di domani, senza a
    capo); ``righe``: le righe intere che entrano dopo la riga dove finisce ``dopo`` (che lì
    deve finire), con il rientro del testo (``""``: una riga vuota). Uno solo dei due."""

    dopo: str
    nuovo: str = ""
    righe: tuple[str, ...] = ()


def _spia(entita: str) -> tuple[str, str]:
    """Una spia nuova della voce 16 «Spie e Interruttori ON»: la condizione da aggiungere al
    riquadro (``or is_state(...)``) e la riga del riquadro, come quelle dell'audio."""
    oggetto = entita.split(".", 1)[1]
    return (
        f" or is_state('{entita}', 'on')",
        f"{{% if is_state('{entita}', 'on') %}}{oggetto}: On <br>{{% endif %}}",
    )


def _riquadro_profilo() -> tuple[str, ...]:
    """Il riquadro del 7° Profilo nella voce 15, come quello del 6° (Profilo Audio)."""
    s = segnale
    return (
        "",
        f"<strong>7° VMC Master - Profilo {PROFILI[6]}</strong>",
        "",
        "Imposta:",
        # 10.3.1: come il 6° Profilo con l'Invio delle Notifiche Audio
        " - On, l'Invio del Segnale Luminoso",
        f" - la fascia oraria del Segnale Luminoso dalle {s.PROFILO_INIZIO[:5]} alle"
        f" {s.PROFILO_FINE[:5]}",
        f" - la {s.NOME_LUMINOSITA} al {s.PROFILO_LUMINOSITA} %",
        f" - gli {_breve(s.NOME_STATI)} su «{s.PROFILO_STATI}»",
        # subito dopo l'elenco, senza la riga vuota: letta dal YAML una riga vuota dopo le
        # righe più rientrate resta e farebbe di questa frase un capoverso del markdown, fuori
        # dal blocco HTML del «<pre>»
        # 10.3.2: la notifica la fa comparire solo l'Invio che passa da spento ad acceso;
        # 10.3.7: e solo con la VMC ON-Line (segnale._controlla_notifica)
        "Non cambia la lampadina scelta. Se la lampadina manca e l'Invio era spento,",
        "con la VMC ON-Line una notifica chiede di sceglierla.",
        "",
        "<br>",
    )


def _breve(nome: str) -> str:
    """Il nome di un'entità del Segnale Luminoso senza la parte prima del trattino («Segnale
    Luminoso - Ora Inizio» -> «Ora Inizio»), come lo dice il Pannello Informazioni."""
    return nome.rsplit(" - ", 1)[-1]


# La voce 23 del Pannello Informazioni: che cosa dice la lampadina in ogni situazione del
# Segnale Luminoso (nativa/segnale.py, ``SITUAZIONI``, nell'ordine della Prova)
QUANDO_SEGNALE = {
    "bianco": "VMC in funzione senza allerte",
    "bianco_ferma": "Velocità 0 senza allerte",
    "blu": "Allerta Umidità",
    "rosso": "Allerta CO₂/VOC",
    "giallo": "Congelamento o Δ Temp. con la VMC in funzione",
    "giallo_ferma": "VMC ferma per Congelamento, Δ Temp., P. di Rugiada o Free arrestato",
    "giallo lento": "VMC ferma con un'altra allerta",
    # 10.3.2: anche durante il ripristino della velocità dopo un Black-Out, come la gif;
    # 10.3.7: anche con il Comando non eseguito nel Calendario, come la gif
    "grigio": QUANDO_VIOLA,
}


def colori_segnale() -> list[tuple[str, str]]:
    """(colore e ritmo, quando) per ogni situazione del Segnale Luminoso: il nome della
    situazione, con la durata del ritmo la prima volta che compare (respiro 4 s, lampeggio
    1 s)."""
    righe, visti = [], set()
    for chiave, situazione in segnale.SITUAZIONI.items():
        colore = situazione.nome
        if situazione.ritmo in segnale.PERIODO and situazione.ritmo not in visti:
            visti.add(situazione.ritmo)
            colore += f" ({segnale.PERIODO[situazione.ritmo]:g} s)"
        righe.append((colore, QUANDO_SEGNALE[chiave]))
    return righe


def _voce_segnale() -> tuple[str, ...]:
    """La voce 23 «Segnale Luminoso» del Pannello Informazioni, scritta come la voce 22 (un
    riquadro per argomento, la tabella dei colori fra due riquadri): i sottomenu li inserisce
    poi il passo dei sottomenu (``SOTTOMENU``). 10.3.2: i passi di «Come si imposta» sono
    quelli dei README, nello stesso ordine (Invio su ON per ultimo), una azione per riga."""
    s = segnale
    invio, stati = s.NOME_INVIO, _breve(s.NOME_STATI)
    return (
        "",
        "<details>",
        "<summary><b>23 Segnale Luminoso</b></summary>",
        '<table><tr><td align="justify">',
        # 10.3.2: il colore era quello dell'allerta (il LED della gif era bianco e grigio, la
        # lampadina verde e bianca); 10.3.5: il LED della gif è verde e viola, come la
        # lampadina: colore e ritmo sono quelli del LED; 10.3.7: anche un gruppo di luci (come il
        # video v12)
        "<b>Che cos'è.</b> Una lampadina smart a colori o un gruppo di luci, a scelta, ripete lo"
        " stato della VMC con il colore e il ritmo",
        # decisione 1 (in attesa): una VMC nuova ha il Profilo Inizializzazione automatico,
        # che dalla 10.3.1 accende Invio Segnale Luminoso
        "del LED dell'immagine in cima alla scheda (voce 22). È un'opzione facoltativa; in una"
        f" VMC nuova il Profilo Inizializzazione automatico accende [{s.NOME_INVIO}]: chi non lo"
        " usa lo spegne.",
        # 10.3.9 (richiesta del proprietario): l'elenco non mostra le lampadine che hanno
        # qualcosa in comune con quella scelta in un'altra VMC (``opzioni_lampadina``), anche
        # con Invio spento; 10.3.3: un gruppo e le sue lampadine (``coperte``)
        f"Ogni VMC ha la sua lampadina: una lampadina o un gruppo scelto in una VMC sparisce"
        f" dagli elenchi delle altre VMC, anche con [{invio}] su OFF. Un gruppo e una lampadina"
        " che c'è dentro, o due gruppi con una lampadina in comune, contano come la stessa"
        " lampadina: scelto un gruppo, le sue lampadine spariscono dagli altri elenchi; scelta"
        " una lampadina, spariscono i gruppi che la contengono. Per liberare una lampadina,"
        " nella VMC che la usa scegliere un'altra lampadina o"
        f" «{s.AGGIORNA_ELENCO}».",
        # 10.3.1: la stessa lampadina scelta in più VMC è di quella che la prende per prima;
        # 10.3.2: quando la lascia, passa all'altra dopo RILASCIO_SECONDI in tutti i casi;
        # 10.3.9: resta solo per le scelte doppie di prima e per la lampadina aggiunta dopo;
        # 10.3.11: anche la VMC disattivata e riattivata (N3: una VMC disattivata non conta) e
        # il gruppo di un'altra integrazione non disponibile mai visto con le sue lampadine
        # (B1: limite, ``membri_per_elenco``)
        "Se due VMC hanno già la stessa lampadina (per esempio scelta prima della versione"
        " 10.3.9, o aggiunta dopo a un gruppo già scelto), la lampadina resta a quella che la"
        " sta usando"
        f" e passa all'altra {s.RILASCIO_SECONDI:g} s dopo che quella la lascia. Succede anche"
        " riattivando una VMC disattivata, se intanto un'altra VMC ha scelto la sua lampadina"
        " (disattivando una VMC, la sua lampadina torna libera), e con un gruppo non"
        " disponibile di un'altra integrazione (non un gruppo di Home Assistant) mai visto"
        " disponibile con la versione 10.3.9 o successive: le sue lampadine restano negli"
        " elenchi delle altre VMC finché il gruppo non torna disponibile.",
        # 10.3.7: colore e ritmo lampadina per lampadina (M2, M3), lampadina aggiunta al
        # gruppo (B5), gruppo eliminato o disattivato (B6); 10.3.10 (richiesta del
        # proprietario): lampadina tolta dal gruppo durante il segnale, lampadina aggiunta con
        # il colore fisso; 10.3.11 (audit della 10.3.9, F3 e chiamate per battito): un solo
        # comando al gruppo di un'integrazione, lampadina per lampadina con una spenta a mano
        "Con un gruppo di Home Assistant il colore e il ritmo vanno a ogni sua lampadina: una"
        " lampadina lenta o che non risponde non ferma le altre. A un gruppo di Hue, ZHA, MQTT"
        " o di un'altra integrazione va un solo comando, che arriva anche alle lampadine"
        " disattivate in Home Assistant; con una sua lampadina spenta a mano, lampadina per"
        " lampadina. Alla fine ogni lampadina torna com'era. Una"
        " lampadina aggiunta al gruppo durante il segnale prende subito il segnale; una"
        " lampadina tolta dal gruppo torna subito com'era (se è senza corrente, appena torna) e"
        " subito negli elenchi delle altre VMC. Eliminando o disattivando il gruppo le sue"
        " lampadine tornano subito com'erano.",
        "<br><br>",
        # 10.3.7: il viola lampeggia anche nel ripristino e con il Comando non eseguito
        "<b>Colori.</b> Con la VMC in funzione la luce è fissa; con la VMC ferma «respira»"
        " (sale e scende piano) o lampeggia; il viola lampeggia sempre.",
        "</td></tr></table>",
        '<table width="100%">',
        f"<tr><th {_CELLA}>Colore e ritmo</th><th {_CELLA}>Quando</th></tr>",
        *(
            f"<tr><td {_CELLA}>{colore}</td><td {_CELLA}>{quando}</td></tr>"
            for colore, quando in colori_segnale()
        ),
        "</table>",
        '<table><tr><td align="justify">',
        "<b>Come si imposta.</b>",
        f'<br>1. premere il pulsante <ha-icon icon="{s.ICONA_FINESTRA}"></ha-icon>'
        f" [{s.NOME_FINESTRA}] in fondo alla scheda Opzioni: si apre la finestra «Opzioni -"
        " Segnale Luminoso»;",
        # 10.3.9: senza le lampadine scelte in un'altra VMC
        f"<br>2. in [{s.NOME_LAMPADINA}] scegliere la lampadina (l'elenco mostra solo le"
        " lampadine a colori non scelte in un'altra VMC);",
        f"<br>3. impostare [{_breve(s.NOME_INIZIO)}];",
        f"<br>4. impostare [{_breve(s.NOME_FINE)}]: la fascia oraria può andare oltre la"
        " mezzanotte; con Inizio uguale a Fine il segnale resta attivo tutto il giorno;",
        # 10.3.2: con «Solo Allerte» la lampadina mostra anche il lampeggio della VMC OFF-Line
        # (la situazione «grigio» conta come un'allerta), viola dalla 10.3.5
        f"<br>5. in [{stati}] scegliere «{s.TUTTI_GLI_STATI}» o «{s.SOLO_ALLERTE}»: con"
        f" «{s.SOLO_ALLERTE}» la lampadina mostra il segnale solo con un'allerta o con il viola"
        " lampeggiante (VMC OFF-Line, anche nel ripristino della velocità dopo un Black-Out, o"
        " Comando non eseguito nel Calendario);",
        f"<br>6. regolare [{s.NOME_LUMINOSITA}]: è la luminosità della luce fissa e il punto"
        " più alto del respiro e del lampeggio;",
        f"<br>7. [{invio}] su ON.",
        "<br><br>",
        "<b>Note.</b>",
        # 10.3.1: anche togliendo la VMC (prima la lampadina restava con il segnale); 10.3.2:
        # la lampadina lasciata mentre non è disponibile torna com'era quando torna
        # 10.3.7: anche con la VMC eliminata mentre la lampadina non è disponibile o non
        # risponde (B3); se prima Home Assistant si riavvia, la fotografia si perde
        "<br>• A fine fascia, dopo la Prova o eliminando la VMC la lampadina torna com'era;"
        " scegliendo un'altra lampadina, quella di prima torna com'era. Se in quel momento la"
        " lampadina non è disponibile o non risponde, torna com'era appena torna (eliminando"
        " la VMC, se prima Home Assistant si riavvia resta com'è).",
        # 10.3.2: Invio su OFF spegne la lampadina solo se in quel momento è del segnale;
        # 10.3.7: un gruppo lampadina per lampadina, anche quella senza corrente (B7)
        f"<br>• Con [{invio}] su OFF (anche dal Panic Button) la lampadina si spegne se in quel"
        " momento mostra il segnale o la Prova (se non risponde, appena torna; con un gruppo"
        " ogni sua lampadina); altrimenti resta com'è.",
        # 10.3.16 (verifica della Prova del 24-12-2026): un comando del segnale arrivato dopo
        # (bridge Hue occupato) riaccendeva la lampadina viola al 6 % (segnale._vigilata)
        f"<br>• Per {s.VIGILANZA_SECONDI} s dopo la fine del segnale o della Prova (o dopo lo"
        " spegnimento) la VMC controlla ancora la lampadina: se torna a un colore del segnale"
        " (un comando arrivato in ritardo, per esempio da un bridge Hue occupato), la rimette"
        f" com'era (al massimo {s.CORREZIONI_MAX} volte).",
        # 10.3.1: dopo un Black-Out la lampadina riprende il segnale; 10.3.7: una chiamata
        # senza risposta per 10 s vale come non riuscita (B4), anche per ogni lampadina di
        # un gruppo (M2)
        "<br>• Se la lampadina resta senza corrente (per esempio un Black-Out) o non risponde,"
        f" il segnale riprende appena torna: riprova ogni {s.RIPROVA_SECONDI} s (anche una"
        f" chiamata senza risposta dopo {s.TEMPO_MASSIMO_SECONDI} s) e rimette il colore se"
        " la lampadina si riaccende con il suo; con un gruppo, lampadina per lampadina.",
        # 10.3.11: il colore cambiato da altri si rimette (CORREZIONI_MAX); 10.3.12: anche la
        # lampadina resa bianca, il colore vicino resta; 10.3.13 (audit della 10.3.12
        # pubblicata, B3-N3): il limite delle Hue «gamut B» (segnale.TINTE_DEI_BIANCHI,
        # TOLLERANZA_RESA), che mostrano quei bianchi come il rosso e l'azzurro del segnale; B3-N2:
        # un azzurro vicino verso il verde (da 6 gradi) una «gamut B» lo mostra come un bianco
        # freddo (segnale.vicino_tagliato) e si rimette; 10.3.14 (audit della 10.3.13
        # pubblicata, C3-N2): i numeri esatti del motore (prima «sotto i 1300 K», «da 11300 K» e
        # «non resta»: restavano i bianchi fino a 1293 K e da 11296 K, e l'azzurro vicino verso
        # il verde fino a 5 gradi), controllati da tests/test_v10314_segnale_gamut.py; C3-N1: il
        # limite della resa «gamut B» scritta dalla sua app entro 5 s da un comando
        # (segnale.RICORDO_CHIAMATE_SECONDI) su una lampadina che mostra i colori pieni, entro 2
        # (segnale.TOLLERANZA_RICONOSCIMENTO): è quello che scrive una «gamut B» di
        # un'integrazione ottimista (segnale._chiesto), non si distingue
        "<br>• Se altri (un'app, una scena) cambiano il colore della lampadina o la rendono"
        f" bianca, la VMC rimette il colore del segnale (al massimo {s.CORREZIONI_MAX} volte per"
        " colore); un colore vicino resta. Una Hue «gamut B» (le prime Hue, fino al 2015)"
        " mostra i bianchi mandati come colore fino a 1293 K come il rosso e da 11296 K in su"
        " come l'azzurro: quei bianchi restano. Lì un azzurro vicino che tende al verde appare"
        " biancastro: resta fino a 5 gradi di tinta con saturazione da 80 in su (con"
        " saturazione 60 fino a 2 gradi); da 6 gradi la VMC rimette il colore del segnale."
        " Se entro 5 secondi da un comando del segnale l'app di una lampadina che mostra i"
        " colori pieni mette proprio il colore che mostra una «gamut B» (verde-lime al posto"
        " del verde, lavanda al posto dell'azzurro, rosso-arancio al posto del rosso, fino a 2"
        " punti di distanza nel cerchio dei colori con la saturazione da 0 a 100), quel colore"
        " resta e la lampadina vale come una «gamut B» fino al prossimo colore del segnale:"
        " così risponde una «gamut B» con ZHA o MQTT.",
        # 10.3.7 (decisione del proprietario «Resta spenta, le altre vanno»)
        "<br>• Se la lampadina viene spenta a mano il segnale va in pausa fino al prossimo"
        " cambio di stato della VMC, anche dopo un riavvio. Con un gruppo, una sua lampadina"
        " spenta a mano resta spenta fino alla fine del segnale e poi resta come l'ha lasciata"
        " l'utente; le altre continuano e alla fine tornano com'erano. Spegnendo tutte le"
        " lampadine del gruppo, o il gruppo, il segnale va in pausa.",
        f"<br>• [{s.NOME_IN_CORSO}] dice che cosa sta facendo la lampadina.",
        # 10.3.2: la notifica c'è solo con l'Invio acceso; 10.3.7: e solo con la VMC ON-Line
        # (segnale._controlla_notifica: con la VMC OFF-Line arriva al ritorno ON-Line)
        # 10.3.9: con le lampadine a colori tutte scelte in altre VMC la notifica lo dice
        # (``NOTIFICA_TUTTE_USATE``)
        f"<br>• Con [{invio}] su ON, la VMC ON-Line e nessuna lampadina scelta compare una sola"
        f" notifica, che sparisce scegliendo la lampadina o spegnendo [{invio}]. Se tutte le"
        " lampadine a colori sono già scelte in altre VMC, la notifica lo dice e spiega come"
        " liberarne una.",
        # 10.3.2: le 8 situazioni della tabella, 24 s in tutto; 10.3.7 (scelta del
        # proprietario): il sensore scrive il passo («Prova in corso · » e il nome)
        f"<br>• [{_breve(s.NOME_PROVA)}] mostra in fila gli {len(s.SITUAZIONI)} segnali della"
        f" tabella, {s.PROVA_SECONDI} s ciascuno ({durata_prova()} s in tutto); intanto"
        f" [{s.NOME_IN_CORSO}] scrive il segnale del momento, per esempio"
        f" «{s.passo_prova(s.SITUAZIONI['bianco'])}».",
        "</td></tr></table>",
        "</details>",
    )


_FINESTRA_NUOVA, _RIGA_FINESTRA = _spia(SEGNALE[segnale.OGGETTO_FINESTRA])
_INVIO_NUOVO, _RIGA_INVIO = _spia(SEGNALE[segnale.OGGETTO_INVIO])
AGGIUNTE = (
    # voce 15: il riquadro del 7° Profilo, dopo quello del 6° (Profilo Audio)
    Aggiunta("Status Velocità, Riepilogo)\n<br>", righe=_riquadro_profilo()),
    # voce 16: la Finestra Segnale Luminoso nel riquadro SCHEDE, dopo la Finestra Audio ...
    Aggiunta(
        "or is_state('input_boolean.vmc_master_opzione_finestra_audio', 'on')",
        _FINESTRA_NUOVA,
    ),
    Aggiunta("%}vmc_master_opzione_finestra_audio: On <br>{% endif %}", _RIGA_FINESTRA),
    # ... e l'Invio Segnale Luminoso nel riquadro AUTOMAZIONI, dopo l'Invio Notifica Audio
    Aggiunta("or is_state('input_boolean.vmc_master_notifica_audio', 'on')", _INVIO_NUOVO),
    Aggiunta("%}vmc_master_notifica_audio: On <br>{% endif %}", _RIGA_INVIO),
    # la voce 23 «Segnale Luminoso», in fondo al Pannello Informazioni (dopo la voce 22)
    Aggiunta(
        "Dopo il Panic Button o il Profilo Inizializzazione si ricalcolano da soli."
        " </td></tr></table> </details>",
        righe=_voce_segnale(),
    ),
)


@dataclass(frozen=True)
class Commento:
    """Un testo dell'intestazione della scheda (le righe di commento «#» prima della scheda)
    che domani non è più vero: ``prima`` diventa ``dopo``, una volta. La riga resta lunga
    uguale (in caratteri): gli spazi prima del «#» che chiude la cornice crescono o calano
    di quanto il testo si accorcia o si allunga."""

    prima: str
    dopo: str


# Il repository dell'integrazione domani si chiama VMC-HELTY-FLOW-MASTER (il proprietario
# rinomina VMC-HELTY-FLOW-MARKETPLACE quando esce la versione nativa)
COMMENTI = (
    Commento(
        "(https://github.com/DanRobo76/VMC-HELTY-FLOW-MARKETPLACE)",
        "(https://github.com/DanRobo76/VMC-HELTY-FLOW-MASTER)",
    ),
    # la scheda nativa è cambiata con la 9.0.0b46 (campo «Cambia IP VMC» tolto), con la
    # 9.0.0b47 (testi più chiari: Ping e Note), con la 10.1.0 (voce delle Notifiche Audio,
    # sottomenu del pannello Informazioni), con la 10.2.0 (nome della voce, Profilo Audio
    # che rimette Google Translate), con la 10.3.0 (Segnale Luminoso: finestra, Pulisci
    # cronologia, spie, 7° Profilo e voce 23 del pannello Informazioni), con la 10.3.1 (il
    # 7° Profilo accende Invio Segnale Luminoso; testi del Ping: durata del controllo e conto
    # alla rovescia) e con la 10.3.2 (testi più precisi del Ping, della fine Fascia e del
    # Segnale Luminoso, anteprima del video), con la 10.3.3 (gruppi di lampadine nella voce
    # 23), con la 10.3.4 (letture ripetute con Home Assistant fermo, finestra «Timer
    # Lettura Dati VMC») e con la 10.3.5 (LED verde e viola nella voce 22, colore viola
    # della VMC OFF-Line nella voce 23, «?v=» delle immagini nuove), con la 10.3.7 (viola
    # anche con il Comando non eseguito nel Calendario nelle voci 22 e 23, gruppi di
    # lampadine lampadina per lampadina nella voce 23) e con la 10.3.8 (valori orari dei due
    # totali dell'aria scambiata nella voce 20 e in «Pulisci cronologia Entità») e con la
    # 10.3.9 (elenco delle lampadine senza quelle scelte in altre VMC nella voce 23) e con la
    # 10.3.10 (lampadina tolta dal gruppo o aggiunta durante il segnale nella voce 23) e con la
    # 10.3.11 (correzioni dell'audit della 10.3.9: voci 1, 19, 20, 22, 23, immagine 23) e con la
    # 10.3.12 (correzioni dell'audit della 10.3.11: immagini, voci 1, 2, 3, 8, 17, pulizia della
    # cronologia) e con la 10.3.13 (correzioni dell'audit della 10.3.12 pubblicata: voci 17 e 23, riquadro di
    # conferma della pulizia) e con la 10.3.14 (correzioni dell'audit 1:1 della 10.3.13 pubblicata: Punti di
    # Rugiada «Non disponibile», finestra Telecomando, fine delle allerte, Segnale Luminoso) e con la 10.3.15 (frasi
    # del Foglio Logiche del 16-12-2026 nelle voci 7 e 17, previsione di fine allerta con le Fasce dei giorni prima):
    # la sua versione (la scheda del package resta quella della 9.0.0b44)
    Commento("RELEASE [VER. 9.0.0b44]", "RELEASE [VER. 10.3.16]"),
)
_CORNICE = re.compile(r"( +)#")

# Il ramo del modello di «Pulisci cronologia» per le entità escluse dal Recorder: le sue
# prime tre righe (intere); poi la riga che lo chiude e quella che chiude il «se».
RAMO_ESCLUSE = (
    (
        "{%- set escluse = state_attr('input_select.vmc_master_entita_escluse_recorder',"
        " 'options') -%}"
    ),
    "{%- set registrate = elenco | reject('in', escluse or []) | list -%}",
    "{%- if escluse is not none -%}",
)
_ALTRIMENTI = "{%- else -%}"
_FINE_SE = "{%- endif -%}"


# ------------------------------------------------------------------ sottomenu
@dataclass(frozen=True)
class Sottomenu:
    """Un sottomenu di una voce del Pannello Informazioni (richiesta del proprietario per la
    10.1.0: le voci lunghe divise per argomento in sottomenu cliccabili come il menù
    principale, senza cambiare il testo).

    Comincia dove comincia il testo ``inizio`` (parole separate da uno spazio; nel file fra due
    parole qualsiasi spazio, a capo o riga vuota), trovato una volta sola nella voce numero
    ``voce``, e finisce dove comincia il sottomenu che segue nella stessa voce o alla fine della
    voce. ``titolo`` è la riga cliccabile, presa dal testo (le intestazioni in grassetto senza il
    punto finale, i nomi delle voci di un elenco, delle Note, delle immagini); ``None``: da
    ``inizio`` alla fine la voce resta visibile, fuori dai sottomenu (letture in tempo reale,
    motto finale)."""

    voce: int
    inizio: str
    titolo: str | None


def _paragrafi(voce: int, *titoli: str) -> tuple[Sottomenu, ...]:
    """I sottomenu che cominciano dalle intestazioni ``<b>Titolo.</b>`` della voce."""
    return tuple(Sottomenu(voce, f"<b>{t}.</b>", t) for t in titoli)


# Le voci lunghe (più di due capoversi o più di circa 600 caratteri di testo); restano come
# sono le voci corte: 3 Status Pannello Led, 9 Umidità Assoluta, 21 Elenco VMC Installate.
# Le immagini restano nel sottomenu che illustrano (quello che finisce con loro), quelle a sé
# hanno un sottomenu con il loro testo alternativo («alt») come titolo.
SOTTOMENU = (
    # 1 Info Lettura Dati nella VMC: le letture in tempo reale restano visibili
    *_paragrafi(
        1,
        "Che cosa mostra",
        "A cosa serve",
        "Verifica On-Line (Ping)",
        "Timer Lettura Dati VMC",
    ),
    Sottomenu(1, "<strong>- Verifica On-Line (Ping)</strong>", None),
    # 2 Status Routine Sensori
    *_paragrafi(2, "Che cos'è", "Impostazione consigliata: Off"),
    Sottomenu(2, "<b>Con le routine spente</b>", "Con le routine spente"),
    *_paragrafi(2, "Finestra Telecomando"),
    Sottomenu(2, "<b>N.b.</b>", "N.b."),
    # 4 Congelamento, 5 Diff. Temp.
    *(
        sottomenu
        for voce in (4, 5)
        for sottomenu in (
            *_paragrafi(voce, "Che cos'è", "Come interviene", "Priorità sulle impostazioni"),
            Sottomenu(voce, "<b>N.b.</b>", "N.b."),
            *_paragrafi(voce, "Valori impostabili"),
        )
    ),
    # 6 Punto di Rugiada
    *_paragrafi(6, "Che cos'è", "Formazione di condensa", "Calcolo"),
    # 7 Umidità Interna: la tabella delle fasce, il Limite e l'immagine con il titolo della voce
    *_paragrafi(7, "Che cos'è"),
    Sottomenu(7, '<table width="100%">', "Fasce, Avvio e Arresto"),
    *_paragrafi(7, "Note", "Valori impostabili"),
    # 8 Verifica Superamento del [Lim. Δ P. di Rugiada]
    *_paragrafi(8, "Che cos'è"),
    Sottomenu(8, "<b>Δ P. di Rugiada</b> =", "Δ P. di Rugiada"),
    Sottomenu(
        8, "<b>Se il Δ raggiunge o supera il Set</b>", "Se il Δ raggiunge o supera il Set"
    ),
    Sottomenu(
        8,
        "<b>Tabella di Attivazione della VMC in Base al Punto di Rugiada:</b>",
        "Tabella di Attivazione della VMC in Base al Punto di Rugiada",
    ),
    Sottomenu(8, "### Spiegazione", "Spiegazione"),
    Sottomenu(
        8,
        f'<a href="{IMMAGINI}immagini/'
        'Informazioni/formula_delta_pdr.png',
        "Confronto del Δ Punto di Rugiada con il Set",
    ),
    Sottomenu(
        8,
        "Suggerimenti di impostazione del [Set Lim. Δ P. di Rugiada]:",
        "Suggerimenti di impostazione del [Set Lim. Δ P. di Rugiada]",
    ),
    # 10 Range Sensore CO₂, 11 Range Sensore VOC: l'immagine e la tabella delle fasce insieme
    *_paragrafi(10, "Che cosa indica"),
    Sottomenu(
        10,
        f'<a href="{IMMAGINI}immagini/'
        'Informazioni/11_co2.png',
        "Fasce di concentrazione",
    ),
    *_paragrafi(10, "Riquadro di avviso Inquinanti"),
    Sottomenu(
        10,
        "<b>Con l'interruttore [VMC ON/OFF, in Funzione del Lim. CO₂ e/o VOC] su ON:</b>",
        "Con l'interruttore [VMC ON/OFF, in Funzione del Lim. CO₂ e/o VOC] su ON",
    ),
    Sottomenu(10, "<b>Con l'interruttore su OFF:</b>", "Con l'interruttore su OFF"),
    *_paragrafi(10, "Valori impostabili"),
    *_paragrafi(11, "Che cosa indica"),
    Sottomenu(
        11,
        f'<a href="{IMMAGINI}immagini/'
        'Informazioni/12_voc.png',
        "Fasce di concentrazione",
    ),
    *_paragrafi(11, "Riquadro di avviso Inquinanti", "Valori impostabili"),
    # 12 Calendario
    *_paragrafi(12, "Che cos'è", "Come interviene", "Giorno non valido"),
    Sottomenu(
        12,
        f'<a href="{IMMAGINI}immagini/'
        'Informazioni/13_calendario.png',
        "Esempio di programmazione del Calendario",
    ),
    Sottomenu(12, '<pre style="font-size: smaller;">', "Regole"),
    Sottomenu(
        12,
        "<strong>Es. Programmazione 1° e 2° Fascia contigue,",
        "Es. Programmazione 1° e 2° Fascia contigue",
    ),
    Sottomenu(
        12,
        "<strong>Es. Programmazione 1° e 2° Fascia non contigue,",
        "Es. Programmazione 1° e 2° Fascia non contigue",
    ),
    *_paragrafi(12, "Valori impostabili"),
    # 13 Free Heating / Free Cooling
    *_paragrafi(13, "Che cos'è", "Come si imposta"),
    Sottomenu(13, '<pre style="font-size: smaller;">', "Regole"),
    *_paragrafi(13, "Valori impostabili"),
    # 14 Riscaldamento / Raffrescamento
    *_paragrafi(
        14,
        "Che cos'è",
        "Come interviene",
        "Cambio di velocità durante l'avviso",
        "Cambio del mese programmato",
        "Mesi non programmati",
        "Prima dell'avvio",
        "Perché conviene",
        "Esempio di programmazione",
        "Consigli",
        "Programmazione Giornaliera / Mensile",
        "Valori impostabili",
    ),
    # 15 Profili: ogni Profilo, ogni Nota e ogni pulsante (il titolo è la sua intestazione)
    Sottomenu(
        15,
        "<strong>1° VMC Master - Profilo Elementi Chimici",
        "1° VMC Master - Profilo Elementi Chimici",
    ),
    *(
        Sottomenu(15, f"<strong>{titolo}</strong>", titolo)
        for titolo in (
            "2° VMC Master - Profilo Umidità Interna di Avvio",
            "3° VMC Master - Profilo Lim. Δ P. di Rugiada",
            "4° VMC Master - Profilo Calendario",
            "5° VMC Master - Profilo Free Heating/Cooling",
            "6° VMC Master - Profilo Audio",
            "7° VMC Master - Profilo Segnale Luminoso",
            "Nota VMC Master - Pulisci cronologia Audio",
            "Nota VMC Master - Pulisci cronologia Entità",
            "Nota Entità Scelte non Disponibili",
            "Nota VMC Master - Agg. Sensori",
            "Nota Grafici dei Sensori",
            "Nota Conferma dei Pulsanti",
            "Nota Countdown dei Pulsanti",
            "Nota VMC OFF-Line",
            "Nota VMC di nuovo ON-Line",
            "Nota Avvio di Home Assistant",
            "Nota Cambia IP VMC",
            "Nota Cambia Nome VMC",
            "VMC Master - Panic Button",
            "VMC Master - Profilo Inizializzazione",
        )
    ),
    *_paragrafi(15, "Valori impostabili"),
    # 16 Spie e Interruttori ON: il pannello delle spie in tempo reale resta visibile
    *_paragrafi(16, "Che cos'è", "A cosa serve"),
    Sottomenu(16, "<b>N.b.</b>", "N.b."),
    Sottomenu(16, "{% if is_state('switch.vmc_master_opzioni_vmc', 'on') or", None),
    # 17 Logiche di Funzionamento: le voci dell'elenco delle priorità come nell'esempio del
    # proprietario («- Congelamento», «- VMC Sensori Int. Δ Temp. > 23 [°C]»), poi i titoli
    # dei capoversi in maiuscolo, la tabella, gli esempi e gli schemi
    Sottomenu(
        17,
        "<b>PRIORITA' DI ATTIVAZIONE DEGLI ALLARMI",
        "Priorità di attivazione degli allarmi",
    ),
    *(
        Sottomenu(17, f"- {inizio}", f"- {titolo}")
        for inizio, titolo in (
            ("Congelamento ≤ -18 [°C]", "Congelamento"),
            ("VMC Sensori Int. Δ Temp. > 23 [°C]:", "VMC Sensori Int. Δ Temp. > 23 [°C]"),
            ("Inquinanti (CO₂ e VOC):", "Inquinanti (CO₂ e VOC)"),
            ("Sup. Lim. Δ PdR con Inquinanti:", "Sup. Lim. Δ PdR con Inquinanti"),
            ("Sup. Lim. Δ PdR:", "Sup. Lim. Δ PdR"),
            ("Free Cool./Heat. con Inquinanti:", "Free Cool./Heat. con Inquinanti"),
            ("Free Cool./Heat.:", "Free Cool./Heat."),
            ("Umidità: 28 Secondi", "Umidità"),
            ("Black-Out:", "Black-Out"),
            ("Avvisi (riquadro degli Avvisi", "Avvisi"),
        )
    ),
    Sottomenu(17, "<b>CAMBIO MANUALE DELLA VELOCITÀ:</b>", "Cambio manuale della velocità"),
    Sottomenu(
        17,
        '<table width="100%">',
        "Cambio di velocità durante un'allerta (comportamento misurato)",
    ),
    Sottomenu(17, "Esempio: la VMC è a Velocità 2 e la CO₂ sale;", "Esempi"),
    Sottomenu(17, "<b>CALENDARIO:</b>", "Calendario"),
    Sottomenu(
        17,
        "<b>COSA SUCCEDE SE SI SPEGNE UN INTERRUTTORE",
        "Cosa succede se si spegne un interruttore",
    ),
    Sottomenu(
        17,
        f'<a href="{IMMAGINI}immagini/'
        'Informazioni/18_priorita_allarmi.png',
        "Schemi",
    ),
    # 18 Indice di Benessere
    *_paragrafi(
        18,
        "Che cos'è",
        "Perché il Punto di Rugiada",
        "Come si legge",
        "Esempi",
        "Altri valori",
        "Solo informativo",
        "Tabella di consultazione",
    ),
    # 19 Andamento Rischio Muffa: il grafico in cima, i capoversi e le tre tabelle (ognuna con
    # la sua riga di separazione); il motto finale resta visibile
    Sottomenu(19, '<p align="center">', "Grafico Muffa"),
    *_paragrafi(
        19, "Che cos'è", "Fonte", "Come si calcolano le medie", "Periodo di avvio"
    ),
    Sottomenu(19, "--- ### Tabella Livelli", "Tabella Livelli"),
    Sottomenu(19, "--- ### Logica dell'Andamento", "Logica dell'Andamento"),
    Sottomenu(19, "--- ### Soglie di Rischio", "Soglie di Rischio"),
    Sottomenu(19, "--- *Mantieni l’ambiente sotto controllo:", None),
    # 20 Ricambi Aria al Giorno
    *_paragrafi(
        20,
        "Che cos'è",
        "Come funziona",
        "Da dove vengono le portate",
        "Quanto dura un ricambio",
        "Esempio",
        "Ricambio in corso",
        "Totali del giorno",
        "Valori impostabili",
    ),
    # 22 Intestazione Animata e Scritte Alert
    *_paragrafi(
        22,
        "Che cos'è",
        "Colore del LED e del flusso",
        "Scritte Alert sotto i tasti",
        "Come funziona",
    ),
    # 23 Segnale Luminoso (10.3, voce aggiunta: ``AGGIUNTE``)
    *_paragrafi(23, "Che cos'è", "Colori", "Come si imposta", "Note"),
)
SOTTOMENU_NUOVI = (
    Sottomenu(
        15,
        "<strong>7° VMC Master - Profilo Segnale Luminoso</strong>",
        "7° VMC Master - Profilo Segnale Luminoso",
    ),
    *(s for s in SOTTOMENU if s.voce == 23),
)
"""I sottomenu dei testi aggiunti (10.3, ``AGGIUNTE``): il riquadro del 7° Profilo e la voce
23."""

# Il marcatore dei sottomenu: le voci con sottomenu li hanno tutti dentro un «blockquote» (il
# frontend lo disegna rientrato, con la riga verticale a sinistra: un livello sotto le voci
# del menù principale); ogni sottomenu è un «details» con il titolo nel «summary», senza
# grassetto (le voci del menù principale sono in grassetto). Tag e attributi sono quelli che
# ha-markdown tiene (filterXSS di markdown-worker: blockquote, details, summary, table, tr,
# td con align, pre senza attributi utili).
GRUPPO_APERTO, GRUPPO_CHIUSO = "<blockquote>", "</blockquote>"
SOTTOMENU_CHIUSO = "</details>"


def sottomenu_aperto(titolo: str) -> str:
    """La riga cliccabile di un sottomenu."""
    return f"<details><summary>{titolo}</summary>"


# I contenitori aperti dove comincia un sottomenu, che il passo chiude prima del sottomenu e
# riapre subito dopo il titolo con gli stessi tag (nomi dei tag aperti -> tag di apertura
# come sono scritti nel testo, tag di chiusura): il testo dentro resta lo stesso.
CONTENITORI = {
    (): ("", ""),
    ("table", "tr", "td"): ('<table><tr><td align="justify">', "</td></tr></table>"),
    ("pre",): ('<pre style="font-size: smaller;">', "</pre>"),
}
# Un pezzo inserito dal passo: la chiusura di un contenitore, l'inizio del gruppo o la fine
# del sottomenu di prima, la riga del titolo (o la fine del gruppo), la riapertura dello
# stesso contenitore; poi, se il pezzo è un blocco a sé del markdown, le righe vuote (nel file
# due righe vuote e il rientro, nel testo letto una riga vuota). Nessun pezzo così c'è nella
# scheda senza sottomenu: le sue righe di titolo hanno il grassetto e «</details></blockquote>»
# non c'è.
_CENTRO = (
    rf"(?:(?:{re.escape(GRUPPO_APERTO)}|{re.escape(SOTTOMENU_CHIUSO)})"
    r"<details><summary>[^<\r\n]+</summary>"
    rf"|{re.escape(SOTTOMENU_CHIUSO + GRUPPO_CHIUSO)})"
)
PEZZO_SOTTOMENU = re.compile(
    "(?:"
    + "|".join(
        f"{re.escape(chiudi)}{_CENTRO}{re.escape(apri)}"
        for apri, chiudi in sorted(CONTENITORI.values(), reverse=True)
    )
    + r")(?:(?:\r?\n){3}[ ]*|\n\n)?"
)


def togli_sottomenu(testo: str) -> str:
    """Il testo (file della scheda, testo letto dal YAML o reso dal modello Jinja) senza i
    pezzi inseriti dal passo dei sottomenu."""
    return PEZZO_SOTTOMENU.sub("", testo)


@dataclass(frozen=True)
class Inserimento:
    """Un pezzo inserito dal passo dei sottomenu, a ``posizione`` del testo prima del passo
    (``inizio``: il testo dove comincia il sottomenu, vuoto alla fine della voce)."""

    posizione: int
    testo: str
    voce: int
    inizio: str
    titolo: str | None


# Dove comincia un sottomenu: un tag HTML, un modello Jinja o un commento
_TOKEN_HTML = re.compile(
    r"(?P<jinja>\{%.*?%\}|\{\{.*?\}\}|\{#.*?#\})"
    r"|<!--.*?-->"
    r"|<(?P<chiude>/?)(?P<nome>[A-Za-z][A-Za-z0-9-]*)(?:\s[^<>]*)?/?>",
    re.DOTALL,
)
_JINJA_APRE = re.compile(r"\{%-?\s*(?:if|for|macro|call|filter|raw|with|block)\b")
_JINJA_CHIUDE = re.compile(r"\{%-?\s*end(?:if|for|macro|call|filter|raw|with|block)\b")
_VUOTI = frozenset(
    {
        "area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta",
        "param", "source", "track", "wbr",
    }
)
_VOCE_INFORMAZIONI = re.compile(r"\s*<summary><(?:b|strong)>(\d+)\s")
# Le righe che cominciano un blocco HTML del markdown (marked, come CommonMark: tipo 1 fino al
# tag di chiusura, tipo 6 e 7 fino alla riga vuota; i tipi 1 e 6 interrompono un capoverso)
_TAG_BLOCCO = (
    "address|article|aside|base|basefont|blockquote|body|caption|center|col|colgroup|dd|"
    "details|dialog|dir|div|dl|dt|fieldset|figcaption|figure|footer|form|frame|frameset|"
    "h[1-6]|head|header|hr|html|iframe|legend|li|link|main|menu|menuitem|meta|nav|noframes|"
    "ol|optgroup|option|p|param|search|section|summary|table|tbody|td|tfoot|th|thead|title|"
    "tr|track|ul"
)
_HTML_1 = re.compile(r" {0,3}<(script|pre|style|textarea)(?:[\s>]|$)", re.IGNORECASE)
_HTML_6 = re.compile(rf" {{0,3}}</?(?:{_TAG_BLOCCO})(?:[ \t>]|/>|$)", re.IGNORECASE)
_HTML_7 = re.compile(
    r" {0,3}(?:<(?!(?:script|pre|style|textarea)\b)[A-Za-z][\w-]*(?:\s[^<>]*)?/?>"
    r"|</(?!(?:script|pre|style|textarea)\b)[A-Za-z][\w-]*\s*>)[ \t]*$",
    re.IGNORECASE,
)


def _blocchi_markdown(testo: str) -> list[tuple[int, int, bool]]:
    """I blocchi del markdown del testo letto: (inizio, fine, blocco HTML)."""
    righe, inizi, a = testo.split("\n"), [], 0
    for riga in righe:
        inizi.append(a)
        a += len(riga) + 1
    vuota = [not r.strip(" \t") for r in righe]
    blocchi, i = [], 0
    while i < len(righe):
        if vuota[i]:
            i += 1
            continue
        j, html = i, True
        if tipo_1 := _HTML_1.match(righe[i]):
            fine = re.compile(rf"</{tipo_1[1]}>", re.IGNORECASE)
            while j + 1 < len(righe) and not fine.search(righe[j]):
                j += 1
        elif _HTML_6.match(righe[i]) or _HTML_7.match(righe[i]):
            while j + 1 < len(righe) and not vuota[j + 1]:
                j += 1
        else:
            html = False
            while (
                j + 1 < len(righe)
                and not vuota[j + 1]
                and not _HTML_1.match(righe[j + 1])
                and not _HTML_6.match(righe[j + 1])
            ):
                j += 1
        blocchi.append((inizi[i], inizi[j] + len(righe[j]), html))
        i = j + 1
    return blocchi


@dataclass
class _Aperto:
    """Un tag HTML aperto: nome, testo del tag, inizio e fine del tag nel testo."""

    nome: str
    tag: str
    inizio: int
    fine: int
    voce: int | None = None


@dataclass
class _Voce:
    numero: int
    elemento: _Aperto
    corpo: int  # dopo «</summary>»
    fine: int = -1  # inizio del «</details>» che la chiude


def _scansiona(
    testo: str, inizio: int, fine: int, posti: list[int]
) -> tuple[dict[int, _Voce], dict[int, tuple[list[_Aperto], int, bool]]]:
    """Le voci del Pannello Informazioni in [inizio, fine) e, per ogni posizione di ``posti``,
    i tag HTML aperti, la profondità dei blocchi Jinja e se la posizione cade dentro un tag o
    un modello."""
    voci: dict[int, _Voce] = {}
    aperti: list[_Aperto] = []
    profondita = 0
    stati: dict[int, tuple[list[_Aperto], int, bool]] = {}
    attesi = sorted(set(posti))
    k = 0
    for token in _TOKEN_HTML.finditer(testo, inizio, fine):
        a, b = token.span()
        while k < len(attesi) and attesi[k] < b:
            dentro = a < attesi[k]
            stati[attesi[k]] = (list(aperti), profondita, dentro)
            k += 1
        if token["jinja"]:
            if _JINJA_APRE.match(token["jinja"]):
                profondita += 1
            elif _JINJA_CHIUDE.match(token["jinja"]):
                profondita -= 1
            continue
        nome = (token["nome"] or "").lower()
        if not nome:
            continue
        if token["chiude"]:
            trovati = [i for i, e in enumerate(aperti) if e.nome == nome]
            if not trovati:
                continue
            chiusi, aperti = aperti[trovati[-1] :], aperti[: trovati[-1]]
            for elemento in chiusi:
                if elemento.voce is not None:
                    if elemento is not chiusi[0]:
                        raise NonTraducibile(
                            f"voce {elemento.voce}: chiusa da un «</{nome}>»"
                        )
                    voci[elemento.voce].fine = a
        elif nome not in _VUOTI and not token.group(0).endswith("/>"):
            elemento = _Aperto(nome, token.group(0), a, b)
            numero = nome == "details" and _VOCE_INFORMAZIONI.match(testo, b)
            if numero:
                elemento.voce = int(numero[1])
                if elemento.voce in voci:
                    raise NonTraducibile(f"voce {elemento.voce} del Pannello due volte")
                corpo = testo.index("</summary>", b) + len("</summary>")
                voci[elemento.voce] = _Voce(elemento.voce, elemento, corpo)
            aperti.append(elemento)
    for posto in attesi[k:]:
        stati[posto] = (list(aperti), profondita, False)
    return voci, stati


_CARICATORE = getattr(yaml, "CSafeLoader", yaml.SafeLoader)


def _modello_inizio(inizio: str) -> re.Pattern[str]:
    """Il testo ``inizio`` come espressione regolare: fra due parole qualsiasi spazio, a capo
    o riga vuota."""
    return re.compile(r"\s+".join(re.escape(p) for p in inizio.split()))


def _scalare_informazioni(testo: str) -> tuple[int, int, int]:
    """Il testo della scheda markdown del Pannello Informazioni (``content: >-``): posizione
    dell'indicatore «>-», fine del testo, rientro delle sue righe."""
    if testo.count("<strong>Indice:</strong>") != 1:
        raise NonTraducibile("Pannello Informazioni: «Indice:» non trovato una volta")
    indice = testo.index("<strong>Indice:</strong>")
    chiave = testo.rfind("content: >-", 0, indice)
    if chiave < 0:
        raise NonTraducibile("Pannello Informazioni: «content: >-» non trovato")
    riga = testo.find("\n", chiave) + 1
    prima = re.compile(r"[ ]*\S").search(testo, riga)
    rientro = len(re.match(r"[ ]*", testo[testo.rfind("\n", 0, prima.start()) + 1 :])[0])
    for trovata in re.finditer(r"^([ ]*)\S", testo[riga:], re.MULTILINE):
        if len(trovata[1]) < rientro:
            fine = riga + trovata.start()
            break
    else:
        fine = len(testo)
    if not chiave < indice < fine:
        raise NonTraducibile("Pannello Informazioni: «Indice:» fuori dal suo testo")
    return chiave + len("content: "), fine, rientro


def inserisci_sottomenu(
    testo: str, sottomenu: tuple[Sottomenu, ...], a_capo: str = "\r\n"
) -> tuple[str, list[Inserimento]]:
    """Il testo della scheda con i sottomenu e i pezzi inseriti (le posizioni sono quelle del
    testo prima del passo). Il passo inserisce soltanto: le righe di titolo, la fine dei
    sottomenu e del gruppo e, dove un sottomenu comincia dentro un riquadro
    ``<table><tr><td align="justify">`` o un ``<pre>``, la loro chiusura e riapertura con gli
    stessi tag; tutto il resto resta identico, byte per byte.

    Un sottomenu che comincia subito dopo l'apertura di un riquadro (solo spazi in mezzo)
    comincia prima del riquadro, per non lasciare un riquadro vuoto. Dentro un blocco HTML del
    markdown il pezzo va nella riga; all'inizio di un blocco è un blocco a sé (con le righe
    vuote), così il blocco che segue resta lo stesso markdown. Ferma la traduzione
    (``NonTraducibile``) un inizio non trovato una volta nella sua voce, o dentro un tag, un
    modello Jinja, un blocco Jinja, un blocco markdown che non è HTML, un contenitore diverso
    da quelli di ``CONTENITORI``."""
    if not sottomenu:
        return testo, []
    indicatore, fine_scalare, rientro = _scalare_informazioni(testo)
    voci, _stati = _scansiona(testo, indicatore, fine_scalare, [])
    # gli inizi, voce per voce, nell'ordine dei sottomenu
    punti: list[tuple[int, Sottomenu | None, int]] = []  # (posizione, sottomenu, voce)
    per_voce: dict[int, list[Sottomenu]] = {}
    for s in sottomenu:
        per_voce.setdefault(s.voce, []).append(s)
    for numero, elenco in per_voce.items():
        voce = voci.get(numero)
        if voce is None or voce.fine < 0:
            raise NonTraducibile(f"voce {numero} del Pannello Informazioni non trovata")
        if [s.titolo for s in elenco[:-1]].count(None) or elenco[0].titolo is None:
            raise NonTraducibile(f"voce {numero}: la fine dei sottomenu non è l'ultima")
        ultimo = voce.corpo
        for s in elenco:
            trovati = list(_modello_inizio(s.inizio).finditer(testo, voce.corpo, voce.fine))
            if len(trovati) != 1:
                raise NonTraducibile(
                    f"voce {numero}: inizio {s.inizio!r} trovato {len(trovati)} volte"
                )
            if trovati[0].start() <= ultimo:
                raise NonTraducibile(f"voce {numero}: inizio {s.inizio!r} fuori ordine")
            ultimo = trovati[0].start()
            punti.append((ultimo, s, numero))
        if elenco[-1].titolo is not None:
            punti.append((voce.fine, None, numero))
    _voci, stati = _scansiona(testo, indicatore, fine_scalare, [p for p, _s, _v in punti])
    # i contenitori aperti in ogni punto (dentro la voce), spostando il punto prima di un
    # contenitore appena aperto
    tagli: list[tuple[int, Sottomenu | None, int, tuple[str, ...]]] = []
    for posizione, s, numero in punti:
        aperti, profondita, dentro = stati[posizione]
        dove = f"voce {numero}, inizio {s.inizio if s else '(fine della voce)'!r}"
        if dentro or profondita:
            raise NonTraducibile(f"{dove}: dentro un tag, un modello o un blocco Jinja")
        voce = voci[numero]
        if voce.elemento not in aperti:
            raise NonTraducibile(f"{dove}: fuori dalla voce")
        aperti = aperti[aperti.index(voce.elemento) + 1 :]
        while aperti and not testo[aperti[-1].fine : posizione].strip():
            posizione = aperti.pop().inizio
        nomi = tuple(e.nome for e in aperti)
        tag = re.sub(r"\s+", " ", "".join(e.tag for e in aperti))
        if CONTENITORI.get(nomi, ("?",))[0] != tag:
            raise NonTraducibile(f"{dove}: dentro {tag!r}")
        tagli.append((posizione, s, numero, nomi))
    # dove cade ogni punto nel markdown: si legge il testo con un segno in ogni punto
    segni = {p: chr(0xE000 + i) for i, (p, *_resto) in enumerate(tagli)}
    if len(segni) != len(tagli) or any(segno in testo for segno in segni.values()):
        raise NonTraducibile("segni dei sottomenu non unici")
    pezzi, dove = [], indicatore
    for p in sorted(segni):
        pezzi += [testo[dove:p], segni[p]]
        dove = p
    pezzi.append(testo[dove:fine_scalare])
    letto = yaml.load("x: " + "".join(pezzi), Loader=_CARICATORE)["x"]
    posti_letti: dict[str, int] = {}
    for c in segni.values():
        posti_letti[c] = letto.index(c) - len(posti_letti)
    pulito = letto
    for c in segni.values():
        pulito = pulito.replace(c, "")
    blocchi = _blocchi_markdown(pulito)
    inserimenti: list[Inserimento] = []
    gruppo_aperto: set[int] = set()
    for posizione, s, numero, nomi in tagli:
        o = posti_letti[segni[posizione]]
        blocco = next((b for b in blocchi if b[0] <= o < b[1]), None)
        dove = f"voce {numero}, inizio {s.inizio if s else '(fine della voce)'!r}"
        if blocco is None:
            raise NonTraducibile(f"{dove}: fuori dai blocchi del markdown")
        riga = pulito[blocco[0] : blocco[1]].split("\n", 1)[0]
        a_inizio = o == blocco[0] + len(riga) - len(riga.lstrip(" "))
        apri, chiudi = CONTENITORI[nomi]
        if s is None or s.titolo is None:
            centro = SOTTOMENU_CHIUSO + GRUPPO_CHIUSO
            gruppo_aperto.discard(numero)
        elif numero in gruppo_aperto:
            centro = SOTTOMENU_CHIUSO + sottomenu_aperto(s.titolo)
        else:
            centro = GRUPPO_APERTO + sottomenu_aperto(s.titolo)
            gruppo_aperto.add(numero)
        pezzo = f"{chiudi}{centro}{apri}"
        if a_inizio:
            inizio_riga = testo.rfind("\n", 0, posizione) + 1
            if nomi or testo[inizio_riga:posizione] != " " * rientro:
                raise NonTraducibile(f"{dove}: blocco del markdown non a inizio riga")
            pezzo += a_capo * 3 + " " * rientro
        elif not blocco[2]:
            raise NonTraducibile(f"{dove}: dentro un blocco markdown che non è HTML")
        inserimenti.append(
            Inserimento(posizione, pezzo, numero, s.inizio if s else "", s and s.titolo)
        )
    inserimenti.sort(key=lambda i: i.posizione)
    pezzi, dove = [], 0
    for inserimento in inserimenti:
        pezzi += [testo[dove : inserimento.posizione], inserimento.testo]
        dove = inserimento.posizione
    pezzi.append(testo[dove:])
    nuovo = "".join(pezzi)
    if togli_sottomenu(nuovo) != testo:
        raise NonTraducibile("i pezzi dei sottomenu non si tolgono senza ambiguità")
    return nuovo, inserimenti


DOMINI_DI_OGGI = frozenset(
    {
        "automation",
        "binary_sensor",
        "input_boolean",
        "input_datetime",
        "input_number",
        "input_select",
        "input_text",
        "script",
        "sensor",
        COMANDO,
        "timer",
    }
)
# Un nome «dominio.oggetto» (anche solo l'inizio dell'oggetto) dentro un testo.
_NOME = re.compile(r"(?<![A-Za-z0-9_.])([a-z_]+)\.([a-z0-9_]*)")
_VOCE_ELENCO = re.compile(
    r"^(?P<rientro>[ ]*)'(?P<nome>[a-z_]+\.[a-z0-9_]+)'(?P<virgola>,?)$"
)


class NonTraducibile(Exception):
    """Un pezzo della scheda che il traduttore non sa tradurre."""


# ----------------------------------------------------------------------------- mappa
def _leggi_csv(percorso: Path) -> list[dict[str, str]]:
    with percorso.open(encoding="utf-8-sig", newline="") as flusso:
        return list(csv.DictReader(flusso, delimiter=";"))


TOLTA = "tolta"
"""Una voce che domani non c'è più (b46: il campo «Cambia IP VMC» e chi lo serve)."""


def mappa_fase_1() -> dict[str, str | None]:
    """Entità di oggi -> entità di domani (``None``: domani non è un'entità, interna o
    tolta).

    Aiutanti, script e comandi di shell dalla colonna «Domani» di ``aiutanti_fase1.csv``;
    sensori, sensori binari e automazioni dalla tabella di traduzione della scheda della
    fase 1 (``traduzione_scheda.csv``, colonna «Diventa»). Dove ci sono tutte e due devono
    dire la stessa cosa.
    """
    mappa: dict[str, str | None] = {}
    for riga in _leggi_csv(FASE_1):
        domani = riga["Domani"]
        interna = domani.startswith("interna") or domani == TOLTA
        mappa[riga["Entità oggi"]] = None if interna else domani
    for riga in _leggi_csv(TRADUZIONE_FASE_1):
        oggi, diventa = riga["Entità nella scheda oggi"], riga["Diventa"]
        domani = None if "(tolta dalla scheda)" in diventa else diventa
        if oggi in mappa and mappa[oggi] != domani:
            raise NonTraducibile(f"{oggi}: le due tabelle della fase 1 non coincidono")
        mappa[oggi] = domani
    return mappa


def tolte_fase_1() -> frozenset[str]:
    """Le voci di oggi tolte (b46): «tolta» nella colonna «Domani» di ``aiutanti_fase1.csv``
    o nella colonna «Diventa» di ``traduzione_scheda.csv``."""
    tolte = {r["Entità oggi"] for r in _leggi_csv(FASE_1) if r["Domani"] == TOLTA}
    tolte |= {
        r["Entità nella scheda oggi"]
        for r in _leggi_csv(TRADUZIONE_FASE_1)
        if r["Diventa"].startswith(f"{TOLTA} ")
    }
    return frozenset(tolte)


@dataclass
class Mappa:
    """Nomi di oggi -> nomi di domani; ``tolte``: le voci tolte (le loro righe escono)."""

    entita: dict[str, str | None]
    tolte: frozenset[str] = frozenset()

    def frammento(self, nome: str) -> str:
        """Il pezzo di nome ``nome`` (inizio di più entità) con il dominio di domani (le
        voci tolte non contano: domani non ci sono)."""
        _dominio, oggetto = nome.split(".", 1)
        domani = set()
        for vecchia, nuova in self.entita.items():
            if not vecchia.startswith(nome) or vecchia in self.tolte:
                continue
            if nuova is None or nuova.split(".", 1)[1] != vecchia.split(".", 1)[1]:
                raise NonTraducibile(
                    f"{nome!r}: {vecchia} domani non ha lo stesso oggetto"
                )
            domani.add(nuova.split(".", 1)[0])
        if len(domani) != 1:
            raise NonTraducibile(
                f"{nome!r}: inizio di entità di domini {sorted(domani)}"
            )
        return f"{domani.pop()}.{oggetto}"


# ------------------------------------------------------------------------ traduzione
@dataclass(frozen=True)
class Modifica:
    """Una modifica della scheda (riga e colonna nella scheda master, da 1)."""

    riga: int
    colonna: int
    tipo: str
    posto: str
    prima: str
    dopo: str


@dataclass
class Traduzione:
    """La scheda tradotta e l'elenco delle modifiche."""

    testo: str
    modifiche: list[Modifica]
    # i pezzi inseriti dal passo dei sottomenu (posizioni nel testo prima del passo)
    sottomenu: list[Inserimento] = field(default_factory=list)

    def totali(self) -> Counter[tuple[str, str]]:
        """Numero di modifiche per tipo e per «cosa» (domini, servizio...)."""
        return Counter((m.tipo, _cosa(m)) for m in self.modifiche)


def _cosa(m: Modifica) -> str:
    if m.tipo in ("nome", "frammento", "elenco"):
        dopo = m.dopo.split(".", 1)[0] if m.dopo else "(tolta)"
        return f"{m.prima.split('.', 1)[0]} -> {dopo} [{m.posto}]"
    if m.tipo in ("servizio", "comando"):
        return (
            f"{m.prima.split('.', 1)[0]} -> {PREMI if m.tipo == 'comando' else m.dopo}"
        )
    if m.tipo == "condizione timer":
        return m.prima
    if m.tipo == "voce nuova":
        return f"{m.dopo.split('.', 1)[0]} [{m.posto}]"
    return m.posto


@dataclass(order=True)
class _Taglio:
    """Un pezzo del testo da sostituire: [inizio, fine) -> nuovo."""

    inizio: int
    fine: int
    nuovo: str = field(compare=False)
    modifiche: list[tuple[int, str, str, str, str]] = field(
        compare=False, default_factory=list
    )


class _Traduttore:
    def __init__(
        self,
        testo: str,
        mappa: Mappa,
        testi: tuple[Testo, ...],
        commenti: tuple[Commento, ...] = (),
        sottomenu: tuple[Sottomenu, ...] = (),
        blocchi: tuple[BloccoNuovo, ...] = (),
        aggiunte: tuple[Aggiunta, ...] = (),
    ) -> None:
        self.testo = testo
        self.mappa = mappa
        self.testi = testi
        self.commenti = commenti
        self.sottomenu = sottomenu
        self.blocchi = blocchi
        self.aggiunte = aggiunte
        # i pezzi del testo tradotto: (inizio e fine nel testo tradotto, inizio e fine nel
        # testo di prima) di ogni taglio
        self._uscita: list[tuple[int, int, int, int]] = []
        self._modelli = [modello_testo(t.prima) for t in testi]
        # quante volte è stato trovato ogni testo di ``testi``
        self.trovati: Counter[int] = Counter()
        # quante righe nuove dopo ogni entità di ``RIGHE_NUOVE``
        self.nuove: Counter[str] = Counter()
        # dove entra ogni voce di ``blocchi`` e ogni testo di ``aggiunte``
        self.blocchi_trovati: dict[int, list[tuple[yaml.SequenceNode, int]]] = {
            i: [] for i in range(len(blocchi))
        }
        self._modelli_aggiunte = [modello_testo(a.dopo) for a in aggiunte]
        self.aggiunte_trovate: Counter[int] = Counter()
        # quante volte ogni entità di ``ELENCO_NUOVE`` nell'elenco di «Pulisci cronologia»
        self.voci_nuove: Counter[str] = Counter()
        self.a_capo = "\r\n" if "\r\n" in testo else "\n"
        self.tagli: list[_Taglio] = []
        # pezzi di testo coperti da un taglio: lì i nomi li cambia il taglio
        self.coperti: list[tuple[int, int]] = []
        # le voci dell'elenco di «Pulisci cronologia»
        self.elenco = (0, 0)
        # le mappe che contengono il nodo che si sta visitando, dalla radice
        self._antenati: list[yaml.MappingNode] = []
        self._inizi_riga = [0] + [i + 1 for i, c in enumerate(testo) if c == "\n"]

    # -------------------------------------------------------------- aiuti
    def _taglio(self, inizio: int, fine: int, nuovo: str, *modifiche) -> None:
        self.tagli.append(_Taglio(inizio, fine, nuovo, list(modifiche)))
        self.coperti.append((inizio, fine))

    def _coperto(self, inizio: int, fine: int) -> bool:
        return any(a <= inizio and fine <= b for a, b in self.coperti)

    def _riga_colonna(self, indice: int) -> tuple[int, int]:
        riga = bisect.bisect_right(self._inizi_riga, indice)
        return riga, indice - self._inizi_riga[riga - 1] + 1

    def _domani(self, nome: str) -> str | None:
        if nome not in self.mappa.entita:
            raise NonTraducibile(f"{nome}: non è nella mappa della fase 1")
        return self.mappa.entita[nome]

    # -------------------------------------------------------------- visita
    def traduci(self) -> Traduzione:
        radice = yaml.compose(self.testo)
        self._intestazione(radice.start_mark.index)
        self._visita(radice, None, None)
        for i, testo in enumerate(self.testi):
            if self.trovati[i] != testo.volte:
                raise NonTraducibile(
                    f"testo {testo.prima!r}: trovato {self.trovati[i]} volte invece di"
                    f" {testo.volte}"
                )
        # una volta ogni entità della mappa (le schede di prova senza mappa non le hanno)
        for entita in RIGHE_NUOVE.keys() & self.mappa.entita.keys():
            if self.nuove[entita] != 1:
                raise NonTraducibile(
                    f"riga nuova dopo {entita}: {self.nuove[entita]} volte invece di 1"
                )
        for entita in ELENCO_NUOVE.keys() & self.mappa.entita.keys():
            if self.voci_nuove[entita] != 1:
                raise NonTraducibile(
                    f"voci nuove dopo {entita}: {self.voci_nuove[entita]} volte invece di 1"
                )
        for i, blocco in enumerate(self.blocchi):
            self._blocco_nuovo(blocco, self.blocchi_trovati[i])
        for i, aggiunta in enumerate(self.aggiunte):
            if self.aggiunte_trovate[i] != 1:
                raise NonTraducibile(
                    f"aggiunta dopo {aggiunta.dopo!r}: trovata {self.aggiunte_trovate[i]}"
                    " volte invece di 1"
                )
        self._nomi(radice, None, None)
        return self._sottomenu(self._applica())

    def _visita(
        self, nodo: yaml.Node, chiave: str | None, padre: yaml.MappingNode | None
    ) -> None:
        """Prima passata: le modifiche di struttura (servizi, timer, elenco, tipi)."""
        if isinstance(nodo, yaml.MappingNode):
            coppie = {
                k.value: (k, v) for k, v in nodo.value if isinstance(k, yaml.ScalarNode)
            }
            self._azione(coppie)
            self._timer(coppie)
            self._antenati.append(nodo)
            for k, v in nodo.value:
                self._visita(
                    v, k.value if isinstance(k, yaml.ScalarNode) else None, nodo
                )
            self._antenati.pop()
        elif isinstance(nodo, yaml.SequenceNode):
            for i, v in enumerate(nodo.value):
                if (tolta := self._riga_tolta(v)) is not None:
                    self._togli_riga(nodo, i, *tolta)
                else:
                    self._visita(v, chiave, padre)
                    self._riga_nuova(nodo, i)
                    self._cerca_blocchi(nodo, i, chiave)
        elif isinstance(nodo, yaml.ScalarNode) and isinstance(nodo.value, str):
            self._testi(nodo, _posto(chiave, padre))
            self._aggiunte(nodo, _posto(chiave, padre))
            if _INIZIO_ELENCO in nodo.value:
                self._elenco(nodo)
                self._esclusioni(nodo, _posto(chiave, padre))
                self._id_di_adesso(nodo, _posto(chiave, padre))
            if _INIZIO_TIPI in nodo.value:
                self._tipi(nodo)

    def _riga_tolta(self, nodo: yaml.Node) -> tuple[str, str] | None:
        """(posto, voce tolta) se ``nodo`` è la riga di una voce tolta o una riga
        ``conditional`` con una condizione su una voce tolta."""
        if not isinstance(nodo, yaml.MappingNode):
            return None
        coppie = {k.value: v for k, v in nodo.value if isinstance(k, yaml.ScalarNode)}
        entita = coppie.get("entity")
        if isinstance(entita, yaml.ScalarNode) and entita.value in self.mappa.tolte:
            return "riga", entita.value
        tipo, condizioni = coppie.get("type"), coppie.get("conditions")
        if (
            isinstance(tipo, yaml.ScalarNode)
            and tipo.value == "conditional"
            and isinstance(condizioni, yaml.SequenceNode)
        ):
            for condizione in condizioni.value:
                tolta = self._riga_tolta(condizione)
                if tolta is not None:
                    return "riga condizionale", tolta[1]
        return None

    def _togli_riga(self, elenco: yaml.SequenceNode, i: int, posto: str, voce: str) -> None:
        """Toglie la voce ``i`` di ``elenco``: dall'inizio della sua riga («- ») all'inizio
        della riga della voce che segue (mai l'ultima: niente da indovinare dopo)."""
        nodo = elenco.value[i]
        inizio = self.testo.rfind("\n", 0, nodo.start_mark.index) + 1
        if self.testo[inizio : nodo.start_mark.index].strip() != "-":
            raise NonTraducibile(f"riga {nodo.start_mark.line + 1}: riga tolta non in un elenco")
        if i + 1 == len(elenco.value):
            raise NonTraducibile(f"riga {nodo.start_mark.line + 1}: riga tolta in fondo")
        seguente = elenco.value[i + 1].start_mark.index
        fine = self.testo.rfind("\n", 0, seguente) + 1
        if self.testo[fine:seguente].strip() != "-":
            raise NonTraducibile(f"riga {nodo.start_mark.line + 1}: riga dopo non prevista")
        self._taglio(inizio, fine, "", (inizio, "riga tolta", posto, voce, ""))

    def _riga_nuova(self, elenco: yaml.SequenceNode, i: int) -> None:
        """Se la voce ``i`` di ``elenco`` è la riga di un'entità di ``RIGHE_NUOVE``, le
        righe delle sue entità nuove entrano subito dopo: all'inizio della riga della voce
        che segue, con lo stesso rientro, una modifica per riga."""
        nodo = elenco.value[i]
        if not isinstance(nodo, yaml.MappingNode):
            return
        coppie = {k.value: v for k, v in nodo.value if isinstance(k, yaml.ScalarNode)}
        entita = coppie.get("entity")
        if (
            not isinstance(entita, yaml.ScalarNode)
            or entita.value not in RIGHE_NUOVE
            or coppie.keys() & {"condition", "state", "state_not"}
        ):
            return
        riga = nodo.start_mark.line + 1
        inizio = self.testo.rfind("\n", 0, nodo.start_mark.index) + 1
        trattino = self.testo[inizio : nodo.start_mark.index]
        if trattino.strip() != "-" or i + 1 == len(elenco.value):
            raise NonTraducibile(f"riga {riga}: riga nuova non dopo una voce di un elenco")
        seguente = elenco.value[i + 1].start_mark.index
        dove = self.testo.rfind("\n", 0, seguente) + 1
        if self.testo[dove:seguente].strip() != "-":
            raise NonTraducibile(f"riga {riga}: riga dopo non prevista")
        rientro, a_capo = " " * trattino.index("-"), self.a_capo
        nuove = RIGHE_NUOVE[entita.value]
        righe = "".join(
            f"{rientro}- entity: {nuova}{a_capo}{rientro}  secondary_info: last-updated{a_capo}"
            for nuova in nuove
        )
        self.tagli.append(
            _Taglio(
                dove,
                dove,
                righe,
                [(dove, "riga nuova", "entity", "", nuova) for nuova in nuove],
            )
        )
        self.nuove[entita.value] += 1

    def _cerca_blocchi(self, elenco: yaml.SequenceNode, i: int, chiave: str | None) -> None:
        """Se la voce ``i`` di ``elenco`` (con la chiave ``chiave``) è la voce di oggi di un
        blocco nuovo, la annota (il blocco entra dopo la visita, quando si sa che è la sola)."""
        valore = _valore(elenco.value[i])
        for j, blocco in enumerate(self.blocchi):
            if (
                chiave == blocco.elenco
                and isinstance(valore, dict)
                and all(valore.get(k) == v for k, v in blocco.dopo.items())
            ):
                self.blocchi_trovati[j].append((elenco, i))

    def _blocco_nuovo(
        self, blocco: BloccoNuovo, trovati: list[tuple[yaml.SequenceNode, int]]
    ) -> None:
        """Il blocco nuovo entra subito dopo la sua voce di oggi, con il suo rientro: all'inizio
        della riga della voce che segue o, se è l'ultima del suo elenco, dopo la sua ultima
        riga (la riga che segue deve essere meno rientrata del trattino: l'elenco finisce
        lì). Una modifica per blocco."""
        prima = yaml.safe_dump(
            blocco.dopo, default_flow_style=True, allow_unicode=True, width=1000
        ).strip()
        if len(trovati) != 1:
            raise NonTraducibile(
                f"blocco nuovo dopo {prima}: voce trovata {len(trovati)} volte invece di 1"
            )
        letto = yaml.safe_load("\n".join(blocco.righe))
        if not isinstance(letto, list) or len(letto) != 1:
            raise NonTraducibile(f"blocco nuovo dopo {prima}: non è una voce di un elenco")
        elenco, i = trovati[0]
        nodo = elenco.value[i]
        riga = nodo.start_mark.line + 1
        inizio = self.testo.rfind("\n", 0, nodo.start_mark.index) + 1
        trattino = self.testo[inizio : nodo.start_mark.index]
        if trattino.strip() != "-":
            raise NonTraducibile(f"riga {riga}: blocco nuovo non dopo una voce di un elenco")
        colonna = trattino.index("-")
        if i + 1 < len(elenco.value):
            seguente = elenco.value[i + 1].start_mark.index
            dove = self.testo.rfind("\n", 0, seguente) + 1
            if self.testo[dove:seguente].strip() != "-":
                raise NonTraducibile(f"riga {riga}: riga dopo non prevista")
        else:
            fine = _fine_del_nodo(nodo)
            fine_riga = self.testo.find("\n", fine)
            if fine_riga < 0 or self.testo[fine:fine_riga].strip():
                raise NonTraducibile(f"riga {riga}: la voce di oggi non finisce a fine riga")
            dove = fine_riga + 1
            seguente = re.compile(r"[ ]*\S").search(self.testo, dove)
            if seguente is None or len(seguente[0]) - 1 >= colonna:
                raise NonTraducibile(f"riga {riga}: l'elenco non finisce dopo la voce")
        rientro, a_capo = " " * colonna, self.a_capo
        righe = "".join(f"{rientro}{r}{a_capo}" for r in blocco.righe)
        self.tagli.append(
            _Taglio(
                dove,
                dove,
                righe,
                [(dove, "blocco nuovo", blocco.elenco, prima, "\n".join(blocco.righe))],
            )
        )

    def _azione(self, coppie: dict[str, tuple[yaml.Node, yaml.Node]]) -> None:
        if "perform_action" not in coppie:
            return
        if "service" in coppie:
            raise NonTraducibile("azione con «service» e «perform_action»")
        k, v = coppie["perform_action"]
        servizio = v.value
        dominio = servizio.split(".", 1)[0]
        if dominio not in DOMINI_DI_OGGI:
            return
        inizio, fine = v.start_mark.index, v.end_mark.index
        if self.testo[inizio:fine] != servizio:
            raise NonTraducibile(
                f"riga {v.start_mark.line + 1}: servizio non scritto semplice"
            )
        if servizio in SERVIZI:
            nuovo = SERVIZI[servizio]
            bersagli = self._bersagli(coppie)
            dominio_nuovo = nuovo.split(".", 1)[0]
            if not bersagli or any(
                (self._domani(b) or "").split(".", 1)[0] != dominio_nuovo
                for b in bersagli
            ):
                raise NonTraducibile(
                    f"{servizio}: bersagli {bersagli} non tutti {dominio_nuovo}"
                )
            self._taglio(
                inizio,
                fine,
                nuovo,
                (inizio, "servizio", "perform_action", servizio, nuovo),
            )
            return
        if dominio != COMANDO:
            raise NonTraducibile(f"servizio {servizio} senza traduzione")
        pulsante = self._domani(servizio)
        if pulsante is None or not pulsante.startswith("button."):
            raise NonTraducibile(f"{servizio}: domani non è un pulsante ({pulsante})")
        rientro = " " * k.start_mark.column
        bersaglio = f"target:{self.a_capo}{rientro}  entity_id: {pulsante}"
        modifica = (
            inizio,
            "comando",
            "perform_action",
            servizio,
            f"{PREMI} -> {pulsante}",
        )
        if "target" in coppie:
            kt, vt = coppie["target"]
            if (
                not isinstance(vt, yaml.MappingNode)
                or vt.value
                or kt.start_mark.column != k.start_mark.column
            ):
                raise NonTraducibile(f"{servizio}: bersaglio non vuoto")
            self._taglio(inizio, fine, PREMI, modifica)
            self._taglio(kt.start_mark.index, vt.end_mark.index, bersaglio)
        else:
            self._taglio(
                inizio, fine, f"{PREMI}{self.a_capo}{rientro}{bersaglio}", modifica
            )

    def _bersagli(self, coppie: dict[str, tuple[yaml.Node, yaml.Node]]) -> list[str]:
        bersagli: list[str] = []
        for chiave in ("target", "data"):
            if chiave not in coppie:
                continue
            _k, v = coppie[chiave]
            if not isinstance(v, yaml.MappingNode):
                raise NonTraducibile(f"{chiave} non è una mappa")
            for kk, vv in v.value:
                if kk.value != "entity_id":
                    raise NonTraducibile(f"{chiave}.{kk.value}: dato non previsto")
                valori = vv.value if isinstance(vv, yaml.SequenceNode) else [vv]
                bersagli += [x.value for x in valori]
        return bersagli

    def _timer(self, coppie: dict[str, tuple[yaml.Node, yaml.Node]]) -> None:
        if "entity" not in coppie:
            return
        k, v = coppie["entity"]
        if not (isinstance(v, yaml.ScalarNode) and str(v.value).startswith("timer.")):
            return
        sensore = self._domani(v.value)
        if sensore is None or not sensore.startswith("sensor."):
            raise NonTraducibile(f"{v.value}: domani non è un sensore ({sensore})")
        if "state" in coppie or "state_not" in coppie or "condition" in coppie:
            if (
                set(coppie) != {"condition", "entity", "state"}
                or coppie["condition"][1].value != "state"
            ):
                raise NonTraducibile(
                    f"riga {k.start_mark.line + 1}: condizione del timer non prevista"
                )
            ks, vs = coppie["state"]
            stato = vs.value
            if stato not in CONTO_ALLA_ROVESCIA:
                raise NonTraducibile(
                    f"riga {k.start_mark.line + 1}: stato del timer {stato!r}"
                )
            prima = self.testo[ks.start_mark.index : vs.end_mark.index]
            nuovo = CONTO_ALLA_ROVESCIA[stato]
            self._taglio(
                ks.start_mark.index,
                vs.end_mark.index,
                nuovo,
                (ks.start_mark.index, "condizione timer", "condizione", prima, nuovo),
            )
            return
        if (
            "type" in coppie
            or v.style is not None
            or self.testo[v.start_mark.index : v.end_mark.index] != v.value
        ):
            raise NonTraducibile(
                f"riga {k.start_mark.line + 1}: riga del timer non prevista"
            )
        if "color" in coppie or "state_color" in coppie:
            raise NonTraducibile(
                f"riga {k.start_mark.line + 1}: riga del timer con colore"
            )
        colore = self._colore_della_scheda(k.start_mark.line + 1)
        rientro = " " * k.start_mark.column
        aggiunta = f"{self.a_capo}{rientro}type: {RIGA_CONTO}{self.a_capo}{rientro}color: {colore}"
        # le righe «type:» e «color:» vanno subito dopo «entity:»; il nome lo cambia la
        # seconda passata
        fine = v.end_mark.index
        self.tagli.append(
            _Taglio(
                fine,
                fine,
                aggiunta,
                [
                    (
                        k.start_mark.index,
                        "riga conto alla rovescia",
                        "riga",
                        v.value,
                        sensore,
                    ),
                    (
                        k.start_mark.index,
                        "colore riga conto alla rovescia",
                        "riga",
                        "",
                        f"color: {colore}",
                    ),
                ],
            )
        )

    def _colore_della_scheda(self, riga: int) -> str:
        """Il colore che la scheda entities che contiene la riga dà alle righe senza tipo
        (frontend 20261028: ``{color: "state", ...config}``, ``state_color: false`` diventa
        ``none``). Alle righe con un tipo ``custom:`` il frontend non lo passa: la riga
        tradotta lo deve avere scritto per restare uguale."""
        for antenato in reversed(self._antenati):
            coppie = {
                k.value: v for k, v in antenato.value if isinstance(k, yaml.ScalarNode)
            }
            tipo = coppie.get("type")
            if isinstance(tipo, yaml.ScalarNode) and tipo.value == "entities":
                if "color" in coppie:
                    return coppie["color"].value
                stato = coppie.get("state_color")
                if stato is not None and stato.value.lower() == "false":
                    return "none"
                return "state"
            if "color" in coppie or "state_color" in coppie:
                raise NonTraducibile(
                    f"riga {riga}: colore fra la scheda e la riga del timer"
                )
        raise NonTraducibile(
            f"riga {riga}: riga del timer fuori da una scheda entities"
        )

    def _elenco(self, nodo: yaml.ScalarNode) -> None:
        inizio = self.testo.index(
            _INIZIO_ELENCO, nodo.start_mark.index, nodo.end_mark.index
        )
        fine = self.testo.index(_FINE_ELENCO, inizio, nodo.end_mark.index)
        self.elenco = (inizio, fine)
        righe = self.testo[inizio:fine].split(self.a_capo)[1:-1]
        posizione = (
            inizio
            + len(self.testo[inizio:fine].split(self.a_capo)[0])
            + len(self.a_capo)
        )
        tenute: list[re.Match[str]] = []
        for riga in righe:
            trovata = _VOCE_ELENCO.match(riga)
            if trovata is None:
                raise NonTraducibile(f"voce dell'elenco non prevista: {riga!r}")
            nome = trovata["nome"]
            domani = self._domani(nome)
            lunghezza = len(riga) + len(self.a_capo)
            if domani is None:
                self._taglio(
                    posizione,
                    posizione + lunghezza,
                    "",
                    (posizione, "elenco", "elenco", nome, ""),
                )
            else:
                tenute.append(trovata)
            posizione += lunghezza
            if nome in ELENCO_NUOVE:
                self._voci_nuove(trovata, domani, posizione)
        if not tenute or tenute[-1]["virgola"] or righe[-1] != tenute[-1].string:
            raise NonTraducibile("l'ultima voce dell'elenco esce o ha la virgola")

    def _voci_nuove(self, voce: re.Match[str], domani: str | None, dove: int) -> None:
        """Dopo la voce ``voce`` dell'elenco entrano le voci di ``ELENCO_NUOVE`` (all'inizio
        della riga che segue, ``dove``), con lo stesso rientro e la virgola: la voce di oggi
        resta e non è l'ultima. Una modifica per voce."""
        nome = voce["nome"]
        if domani is None or not voce["virgola"]:
            raise NonTraducibile(f"voci nuove dopo {nome}: voce tolta o ultima dell'elenco")
        nuove = ELENCO_NUOVE[nome]
        righe = "".join(f"{voce['rientro']}'{e}',{self.a_capo}" for e in nuove)
        self.tagli.append(
            _Taglio(
                dove,
                dove,
                righe,
                [(dove, "voce nuova", "elenco", nome, e) for e in nuove],
            )
        )
        self.voci_nuove[nome] += 1

    def _righe(self, inizio: int, fine: int) -> list[tuple[int, str]]:
        """Le righe che cominciano in [inizio, fine): (inizio della riga, riga senza a capo)."""
        primo = bisect.bisect_left(self._inizi_riga, inizio)
        righe = []
        for a in self._inizi_riga[primo:]:
            if a >= fine:
                break
            b = self.testo.find("\n", a)
            righe.append(
                (a, self.testo[a : len(self.testo) if b < 0 else b].rstrip("\r"))
            )
        return righe

    def _esclusioni(self, nodo: yaml.ScalarNode, posto: str) -> None:
        """Dal modello di «Pulisci cronologia» esce il ramo per le entità escluse dal
        Recorder: le righe da ``RAMO_ESCLUSE`` a ``{%- else -%}`` e la riga
        ``{%- endif -%}`` che chiude il modello. Resta il ramo che la scheda mostra quando
        il sensore delle entità escluse non ha l'attributo ``options``: tutte le entità,
        con il loro numero (stesso testo, carattere per carattere, grazie ai ``-`` di
        ``{%-`` e ``-%}``)."""
        righe = self._righe(nodo.start_mark.index, nodo.end_mark.index)
        testi = [r.strip() for _a, r in righe]
        if testi.count(RAMO_ESCLUSE[0]) != 1:
            raise NonTraducibile("ramo delle entità escluse dal Recorder non trovato")
        primo = testi.index(RAMO_ESCLUSE[0])
        if tuple(testi[primo : primo + len(RAMO_ESCLUSE)]) != RAMO_ESCLUSE:
            raise NonTraducibile("ramo delle entità escluse dal Recorder non previsto")
        if testi.count(_ALTRIMENTI) != 1 or testi.count(_FINE_SE) != 1:
            raise NonTraducibile(
                "ramo delle entità escluse: «else» o «endif» non unici"
            )
        altrimenti, fine_se = testi.index(_ALTRIMENTI), testi.index(_FINE_SE)
        if not primo < altrimenti < fine_se:
            raise NonTraducibile("ramo delle entità escluse: righe fuori ordine")
        a_fine_se, riga_fine_se = righe[fine_se]
        fine_testo = a_fine_se + len(riga_fine_se)
        if self.testo[fine_testo : nodo.end_mark.index].strip():
            raise NonTraducibile("ramo delle entità escluse: «endif» non alla fine")
        tolte = righe[primo : altrimenti + 1]
        self._taglio(
            tolte[0][0],
            righe[altrimenti + 1][0],
            "",
            *((a, "esclusioni", posto, r.strip(), "") for a, r in tolte),
        )
        # la riga «{%- endif -%}» con l'a capo che la precede
        self._taglio(
            a_fine_se - len(self.a_capo),
            fine_testo,
            "",
            (a_fine_se, "esclusioni", posto, _FINE_SE, ""),
        )

    def _id_di_adesso(self, nodo: yaml.ScalarNode, posto: str) -> None:
        """Nel modello di «Pulisci cronologia» il ciclo delle righe dell'elenco completo
        (``CICLO_ELENCO``, al più una volta, fuori dal ramo tolto delle esclusioni; le schede
        di prova possono non averlo) diventa ``CICLO_ID_DI_ADESSO``: ogni riga mostra nome e
        entity_id di adesso (10.3.13). Nella scheda vera una volta: test_conteggi_delle_modifiche."""
        posti = [
            m.start()
            for m in re.finditer(
                re.escape(CICLO_ELENCO),
                self.testo[nodo.start_mark.index : nodo.end_mark.index],
            )
        ]
        if not posti:
            return
        if len(posti) > 1:
            raise NonTraducibile(
                f"ciclo dell'elenco di «Pulisci cronologia»: {len(posti)} volte invece di 1"
            )
        a = nodo.start_mark.index + posti[0]
        b = a + len(CICLO_ELENCO)
        if self._coperto(a, b):
            raise NonTraducibile("ciclo dell'elenco di «Pulisci cronologia» in un taglio")
        self._taglio(
            a, b, CICLO_ID_DI_ADESSO, (a, "id di adesso", posto, CICLO_ELENCO, CICLO_ID_DI_ADESSO)
        )

    def _intestazione(self, fine: int) -> None:
        """I testi di ``commenti`` nelle righe di commento prima della scheda (fino a
        ``fine``): ognuno una volta, su una riga della cornice di «#» che resta lunga
        uguale."""
        for commento in self.commenti:
            posti = [
                m.start()
                for m in re.finditer(re.escape(commento.prima), self.testo[:fine])
            ]
            if len(posti) != 1:
                raise NonTraducibile(
                    f"commento {commento.prima!r}: trovato {len(posti)} volte invece di 1"
                )
            a = posti[0]
            inizio_riga = self.testo.rfind("\n", 0, a) + 1
            riga = self.testo[inizio_riga : self.testo.find("\n", a)].rstrip("\r")
            prima_del_testo = riga[: a - inizio_riga]
            cornice = _CORNICE.fullmatch(riga, a - inizio_riga + len(commento.prima))
            spazi = (
                len(cornice[1]) + len(commento.prima) - len(commento.dopo)
                if cornice
                else 0
            )
            if not prima_del_testo.startswith("#") or spazi < 1:
                raise NonTraducibile(
                    f"commento {commento.prima!r}: non su una riga della cornice"
                )
            self._taglio(
                inizio_riga,
                inizio_riga + len(riga),
                f"{prima_del_testo}{commento.dopo}{' ' * spazi}#",
                (a, "intestazione", "commento", commento.prima, commento.dopo),
            )

    def _tipi(self, nodo: yaml.ScalarNode) -> None:
        inizio = self.testo.index(
            _INIZIO_TIPI, nodo.start_mark.index, nodo.end_mark.index
        )
        fine = self.testo.index("}", inizio + len(_INIZIO_TIPI))
        for oggi, domani in CHIAVI_TIPI.items():
            chiave = f"'{oggi}':"
            if self.testo.count(chiave, inizio, fine) != 1:
                raise NonTraducibile(f"tipi: chiave {chiave} non trovata una volta")
            posto = self.testo.index(chiave, inizio, fine)
            nuovo = f"'{domani}':"
            self._taglio(
                posto,
                posto + len(chiave),
                nuovo,
                (posto, "chiave tipi", "modello tipi", oggi, domani),
            )

    def _testi(self, nodo: yaml.ScalarNode, posto: str) -> None:
        """I testi di ``TESTI`` dentro questo testo della scheda."""
        for i, (testo, modello) in enumerate(
            zip(self.testi, self._modelli, strict=True)
        ):
            for trovato in modello.finditer(
                self.testo, nodo.start_mark.index, nodo.end_mark.index
            ):
                a, b = trovato.span()
                self.trovati[i] += 1
                fine, nuovo = self._testo_nuovo(nodo, a, b, testo.dopo)
                self.tagli.append(
                    _Taglio(
                        a, fine, nuovo, [(a, "testo", posto, testo.prima, testo.dopo)]
                    )
                )

    def _aggiunte(self, nodo: yaml.ScalarNode, posto: str) -> None:
        """I testi di ``aggiunte`` dentro questo testo della scheda: entrano subito dopo il
        loro testo di oggi, nel rigo o come righe intere dopo la sua riga."""
        for i, (aggiunta, modello) in enumerate(
            zip(self.aggiunte, self._modelli_aggiunte, strict=True)
        ):
            for trovato in modello.finditer(
                self.testo, nodo.start_mark.index, nodo.end_mark.index
            ):
                self.aggiunte_trovate[i] += 1
                b = trovato.end()
                riga = self._riga_colonna(b)[0]
                if nodo.style != ">":
                    raise NonTraducibile(f"riga {riga}: aggiunta fuori da un testo ripiegato")
                if bool(aggiunta.nuovo) == bool(aggiunta.righe):
                    raise NonTraducibile(
                        f"riga {riga}: aggiunta nel rigo o in righe intere, una sola delle due"
                    )
                if any("\n" in r or "\r" in r for r in (aggiunta.nuovo, *aggiunta.righe)):
                    raise NonTraducibile(f"riga {riga}: a capo nel testo aggiunto")
                if aggiunta.nuovo:
                    dove, nuovo, scritto = b, aggiunta.nuovo, aggiunta.nuovo
                else:
                    fine_riga = self.testo.find("\n", b)
                    if fine_riga < 0 or self.testo[b:fine_riga].strip():
                        raise NonTraducibile(f"riga {riga}: righe aggiunte non a fine riga")
                    dove = fine_riga + 1
                    if dove > nodo.end_mark.index:
                        raise NonTraducibile(f"riga {riga}: righe aggiunte fuori dal testo")
                    rientro = " " * _rientro_del_blocco(self.testo, nodo)
                    nuovo = "".join(
                        f"{rientro}{r}{self.a_capo}" if r else self.a_capo
                        for r in aggiunta.righe
                    )
                    scritto = "\n".join(aggiunta.righe)
                self.tagli.append(
                    _Taglio(
                        dove,
                        dove,
                        nuovo,
                        [(dove, "aggiunta", posto, aggiunta.dopo, scritto)],
                    )
                )

    def _testo_nuovo(
        self, nodo: yaml.ScalarNode, a: int, b: int, dopo: str
    ) -> tuple[int, str]:
        """Dove finisce il pezzo da sostituire (da ``a``) e il testo nuovo come va scritto
        nel file al suo posto.

        Su una riga sola il pezzo è [a, b) e il testo nuovo resta su una riga, tranne le
        righe nuove più rientrate (``\\n`` in ``dopo``, vedi ``Testo``), che in un testo
        ripiegato (``>``) cominciano con un a capo e il rientro del testo. Su più righe si
        può solo in un testo ripiegato e su righe con il rientro del testo: lì un a capo vale
        uno spazio, così il testo nuovo, con il resto della sua ultima riga, va a capo con
        lo stesso rientro senza superare la riga più lunga di prima (le righe più rientrate,
        invece, tengono i loro a capo)."""
        riga = self._riga_colonna(a)[0]
        if nodo.style == "'" or (nodo.style == '"' and ('"' in dopo or "\\" in dopo)):
            raise NonTraducibile(f"riga {riga}: testo nuovo da scrivere con escape")
        if "\n" not in self.testo[a:b]:
            if "\n" not in dopo:
                return b, dopo
            # una riga nuova più rientrata del testo (nel testo letto un a capo e i suoi
            # spazi): nel file un a capo con il rientro del testo, dopo la fine della riga
            fine_riga = self.testo.find("\n", b)
            if (
                nodo.style != ">"
                or self.testo[b:fine_riga].strip()
                or any(not r.startswith(" ") for r in dopo.split("\n")[1:])
            ):
                raise NonTraducibile(f"riga {riga}: a capo nel testo nuovo non previsto")
            rientro = " " * _rientro_del_blocco(self.testo, nodo)
            return b, dopo.replace("\n", f"{self.a_capo}{rientro}")
        if nodo.style != ">":
            raise NonTraducibile(f"riga {riga}: testo su più righe fuori da un «>»")
        if "\n" in dopo:
            raise NonTraducibile(f"riga {riga}: a capo nel testo nuovo non previsto")
        inizio_riga = self.testo.rfind("\n", 0, a) + 1
        fine_riga = self.testo.find("\n", b)
        righe = [r.rstrip("\r") for r in self.testo[inizio_riga:fine_riga].split("\n")]
        # le righe vuote (fra due capoversi) non hanno rientro
        rientri = {len(r) - len(r.lstrip(" ")) for r in righe if r.strip()}
        if rientri != {_rientro_del_blocco(self.testo, nodo)}:
            raise NonTraducibile(f"riga {riga}: testo su righe più rientrate")
        rientro = rientri.pop()
        larghezza = max(len(r) for r in righe)
        # il resto dell'ultima riga va a capo con il testo nuovo, se ha solo spazi singoli
        resto = self.testo[b:fine_riga].rstrip("\r")
        if "  " in resto or "\t" in resto or resto.endswith(" "):
            fine_taglio, resto = b, ""
        else:
            fine_taglio = b + len(resto)
        nuove: list[str] = []
        corrente, lunghezza = "", a - inizio_riga
        for parola in (dopo + resto).split(" "):
            if corrente and lunghezza + 1 + len(parola) > larghezza:
                nuove.append(corrente)
                corrente, lunghezza = parola, rientro + len(parola)
            else:
                lunghezza += len(parola) + (1 if corrente else 0)
                corrente = f"{corrente} {parola}" if corrente else parola
        return fine_taglio, f"{self.a_capo}{' ' * rientro}".join([*nuove, corrente])

    # -------------------------------------------------------------- nomi
    def _nomi(
        self, nodo: yaml.Node, chiave: str | None, padre: yaml.MappingNode | None
    ) -> None:
        """Seconda passata: i nomi dentro ogni testo (chiavi e valori)."""
        if isinstance(nodo, yaml.MappingNode):
            for k, v in nodo.value:
                self._nomi(k, None, nodo)
                self._nomi(v, k.value if isinstance(k, yaml.ScalarNode) else None, nodo)
        elif isinstance(nodo, yaml.SequenceNode):
            for v in nodo.value:
                self._nomi(v, f"{chiave}[]" if chiave else None, padre)
        elif isinstance(nodo, yaml.ScalarNode):
            self._nomi_testo(nodo, _posto(chiave, padre))

    def _nomi_testo(self, nodo: yaml.ScalarNode, posto: str) -> None:
        inizio, fine = nodo.start_mark.index, nodo.end_mark.index
        for trovato in _NOME.finditer(self.testo, inizio, fine):
            nome, dominio = trovato.group(0), trovato.group(1)
            if dominio not in DOMINI_DI_OGGI:
                continue
            a, b = trovato.span()
            if self._coperto(a, b):
                continue
            if nome in SERVIZI or dominio == COMANDO:
                raise NonTraducibile(
                    f"riga {self._riga_colonna(a)[0]}: servizio {nome} fuori da un'azione"
                )
            if nome in self.mappa.entita:
                nuovo = self.mappa.entita[nome]
                if nuovo is None:
                    raise NonTraducibile(
                        f"riga {self._riga_colonna(a)[0]}: {nome} interna fuori dall'elenco"
                    )
                tipo = "nome"
            else:
                nuovo = self.mappa.frammento(nome)
                tipo = "frammento"
            if nuovo != nome:
                dove = "elenco" if self.elenco[0] <= a < self.elenco[1] else posto
                self.tagli.append(_Taglio(a, b, nuovo, [(a, tipo, dove, nome, nuovo)]))

    # -------------------------------------------------------------- uscita
    def _applica(self) -> Traduzione:
        tagli = sorted(self.tagli)
        pezzi: list[str] = []
        modifiche: list[Modifica] = []
        dove = 0
        lunghezza = 0
        for taglio in tagli:
            if taglio.inizio < dove:
                raise NonTraducibile(
                    f"tagli sovrapposti a {self._riga_colonna(taglio.inizio)}"
                )
            pezzi.append(self.testo[dove : taglio.inizio])
            lunghezza += taglio.inizio - dove
            self._uscita.append(
                (lunghezza, lunghezza + len(taglio.nuovo), taglio.inizio, taglio.fine)
            )
            pezzi.append(taglio.nuovo)
            lunghezza += len(taglio.nuovo)
            dove = taglio.fine
            for indice, tipo, posto, prima, dopo in taglio.modifiche:
                riga, colonna = self._riga_colonna(indice)
                modifiche.append(Modifica(riga, colonna, tipo, posto, prima, dopo))
        pezzi.append(self.testo[dove:])
        modifiche.sort(key=lambda m: (m.riga, m.colonna, m.tipo))
        return Traduzione("".join(pezzi), modifiche)

    def _di_prima(self, posizione: int) -> int:
        """La posizione nel testo di prima di una posizione del testo tradotto (dentro un
        pezzo cambiato: l'inizio del pezzo)."""
        i = bisect.bisect_right(self._uscita, (posizione, float("inf"))) - 1
        if i < 0:
            return posizione
        _inizio, fine, prima, dopo = self._uscita[i]
        return prima if posizione < fine else dopo + posizione - fine

    def _sottomenu(self, traduzione: Traduzione) -> Traduzione:
        """Ultimo passo, sul testo già tradotto (con i testi aggiornati): i sottomenu del
        Pannello Informazioni (``inserisci_sottomenu``). Ogni pezzo inserito è una modifica
        «sottomenu», alla riga e colonna della scheda master dove comincia il sottomenu."""
        testo, inserimenti = inserisci_sottomenu(
            traduzione.testo, self.sottomenu, self.a_capo
        )
        modifiche = list(traduzione.modifiche)
        for inserimento in inserimenti:
            riga, colonna = self._riga_colonna(self._di_prima(inserimento.posizione))
            modifiche.append(
                Modifica(
                    riga,
                    colonna,
                    "sottomenu",
                    f"voce {inserimento.voce}",
                    inserimento.inizio,
                    inserimento.testo.rstrip(),
                )
            )
        modifiche.sort(key=lambda m: (m.riga, m.colonna, m.tipo))
        return Traduzione(testo, modifiche, inserimenti)


def _valore(nodo: yaml.Node) -> Any:
    """Il valore di un nodo YAML come dizionari, elenchi e testi (senza i tipi: ``'on'`` e
    ``on`` sono lo stesso testo)."""
    if isinstance(nodo, yaml.MappingNode):
        return {_valore(k): _valore(v) for k, v in nodo.value}
    if isinstance(nodo, yaml.SequenceNode):
        return [_valore(v) for v in nodo.value]
    return nodo.value


def _fine_del_nodo(nodo: yaml.Node) -> int:
    """Dove finisce il testo di un nodo: la fine del suo ultimo valore (la fine di una mappa
    o di un elenco a blocchi, per YAML, è dove comincia il nodo che segue)."""
    while isinstance(nodo, (yaml.MappingNode, yaml.SequenceNode)) and nodo.value:
        nodo = nodo.value[-1][1] if isinstance(nodo, yaml.MappingNode) else nodo.value[-1]
    return nodo.end_mark.index


def _rientro_del_blocco(testo: str, nodo: yaml.ScalarNode) -> int:
    """Il rientro di un testo a blocco (``>`` o ``|``): quello della sua prima riga non
    vuota."""
    for riga in testo[nodo.start_mark.index : nodo.end_mark.index].split("\n")[1:]:
        if riga.strip():
            return len(riga) - len(riga.lstrip(" "))
    raise NonTraducibile(f"riga {nodo.start_mark.line + 1}: testo a blocco vuoto")


def _posto(chiave: str | None, padre: yaml.MappingNode | None) -> str:
    """Dove sta un testo, per contare le modifiche: chiave YAML e, per «entity», se è
    una condizione."""
    if chiave is None:
        return "chiave"
    if chiave == "entity" and padre is not None:
        chiavi = {k.value for k, _v in padre.value if isinstance(k, yaml.ScalarNode)}
        if chiavi & {"state", "state_not", "condition"}:
            return "condizione"
        return "entity"
    if chiave == "content":
        return "modello markdown"
    return chiave


def scheda_master() -> str:
    """La scheda della VMC Master come la serve l'integrazione, prima del nome e dell'IP:
    senza le sezioni Clona VMC e Installa VMC (CRLF come nel file)."""
    with SCHEDA.open(encoding="utf-8", newline="") as flusso:
        return rimuovi_sezioni_solo_master(flusso.read())


def traduci(
    testo: str | None = None,
    mappa: Mappa | None = None,
    testi: tuple[Testo, ...] = TESTI,
    commenti: tuple[Commento, ...] = COMMENTI,
    sottomenu: tuple[Sottomenu, ...] | None = None,
    blocchi: tuple[BloccoNuovo, ...] | None = None,
    aggiunte: tuple[Aggiunta, ...] | None = None,
) -> Traduzione:
    """La scheda master tradotta ai nomi delle entità native (con ``testi=()`` senza
    aggiornare i testi, con ``commenti=()`` senza toccare l'intestazione, con
    ``sottomenu=()`` senza i sottomenu del Pannello Informazioni, con ``blocchi=()`` senza
    i blocchi nuovi, con ``aggiunte=()`` senza i testi aggiunti; ``None``: ``SOTTOMENU``,
    ``BLOCCHI_NUOVI`` e ``AGGIUNTE`` per la scheda master, nessuno per un altro ``testo``).
    Senza i testi aggiunti mancano i sottomenu della voce 23 e del 7° Profilo
    (``SOTTOMENU_NUOVI``): vanno tolti anche loro."""
    master = testo is None
    return _Traduttore(
        scheda_master() if master else testo,
        mappa or Mappa(mappa_fase_1(), tolte_fase_1()),
        testi,
        commenti,
        (SOTTOMENU if master else ()) if sottomenu is None else sottomenu,
        (BLOCCHI_NUOVI if master else ()) if blocchi is None else blocchi,
        (AGGIUNTE if master else ()) if aggiunte is None else aggiunte,
    ).traduci()


# ---------------------------------------------------------------- file generati
def testo_modifiche(traduzione: Traduzione) -> str:
    """Le modifiche, una per riga (CSV con «;»)."""
    flusso = io.StringIO()
    scrittore = csv.writer(flusso, delimiter=";", lineterminator="\n")
    scrittore.writerow(["riga", "colonna", "tipo", "posto", "prima", "dopo"])
    scrittore.writerows(
        (m.riga, m.colonna, m.tipo, m.posto, m.prima, m.dopo)
        for m in traduzione.modifiche
    )
    return flusso.getvalue()


def testo_totali(traduzione: Traduzione) -> str:
    """I totali delle modifiche per tipo, con il dettaglio."""
    per_tipo = Counter(m.tipo for m in traduzione.modifiche)
    righe = [
        "SCHEDA «VMC MASTER» TRADOTTA AI NOMI DELLE ENTITÀ NATIVE (fase 4) - totali delle modifiche",
        "",
        (
            f"Righe della scheda master: {traduzione_righe(scheda_master())} -> "
            f"{traduzione_righe(traduzione.testo)}"
        ),
        f"Modifiche: {len(traduzione.modifiche)}",
        "",
    ]
    totali = traduzione.totali()
    for tipo, quante in sorted(per_tipo.items(), key=lambda x: (-x[1], x[0])):
        righe.append(f"{quante:6d}  {tipo}")
        dettaglio = sorted(
            ((cosa, n) for (t, cosa), n in totali.items() if t == tipo),
            key=lambda x: (-x[1], x[0]),
        )
        righe += [f"        {n:6d}  {cosa}" for cosa, n in dettaglio]
    return "\n".join(righe) + "\n"


def traduzione_righe(testo: str) -> int:
    """Numero di righe di un testo."""
    return testo.count("\n") + (0 if testo.endswith("\n") else 1)


def file_generati(traduzione: Traduzione) -> Iterator[tuple[Path, str]]:
    """I file scritti dal traduttore: la scheda tradotta, le modifiche e i totali."""
    yield USCITA, traduzione.testo
    yield MODIFICHE, testo_modifiche(traduzione)
    yield TOTALI, testo_totali(traduzione)
