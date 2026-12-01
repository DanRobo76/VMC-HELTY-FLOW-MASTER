"""Il Segnale Luminoso (10.3): una lampadina smart a colori mostra lo stato della VMC.

Il colore è quello della gif di intestazione della scheda per la stessa situazione (stessa
regola: il sensore «Stato LED Interfaccia», ``sensor.vmc_‹nome›_stato_led_interfaccia``, e la
velocità letta per l'interfaccia), il ritmo è quello del LED della gif: fisso con la VMC in
funzione, «respiro» o lampeggio con la VMC ferma.

SPECIFICA (decisa con l'utente il 01-12-2026; le costanti qui sotto sono il riferimento per
motore, scheda, testi e prove):

Entità nuove, solo della versione nativa, 10 per VMC (entity_id ``<dominio>.vmc_‹nome›_<oggetto>``,
unique_id ``vmc_‹nome›_<oggetto>``):

- switch ``opzione_finestra_segnale_luminoso`` «Finestra Segnale Luminoso» (mdi:lightbulb-on):
  apre la finestra «Opzioni - Segnale Luminoso» (piè di pagina di Opzioni, dopo l'audio);
- switch ``segnale_luminoso`` «Invio Segnale Luminoso» (mdi:light-switch-off): l'opzione, spenta
  di partenza (la attiva solo chi la vuole);
- select ``selected_light_entity`` «Seleziona Lampadina Segnale Luminoso» (mdi:form-textbox):
  «Aggiorna Elenco Lampadine» e gli entity_id delle sole lampadine a colori;
- select ``segnale_luminoso_stati`` «Segnale Luminoso - Stati Segnalati»
  (mdi:format-list-checks): «Tutti gli Stati» (predefinito) o «Solo Allerte»;
- number ``segnale_luminoso_luminosita`` «Luminosità Lampadina» (mdi:brightness-6): 5-100 %,
  passo 5, cursore, predefinito 60;
- time ``segnale_luminoso_start_time`` «Segnale Luminoso - Ora Inizio» (predefinito 08:00);
- time ``segnale_luminoso_end_time`` «Segnale Luminoso - Ora Fine» (predefinito 21:00);
- sensor ``segnale_luminoso_in_corso`` «Segnale Luminoso in Corso»
  (mdi:lightbulb-on-outline): che cosa sta facendo la lampadina (``STATI_SENSORE`` e i nomi
  degli effetti di ``SITUAZIONI``);
- button ``segnale_luminoso_prova`` «VMC ‹Nome› - Prova Segnale Luminoso» (mdi:cursor-pointer);
- button ``segnale_luminoso_profilo`` «VMC ‹Nome› - Profilo Segnale Luminoso»
  (mdi:cursor-pointer).
"""

from __future__ import annotations

from dataclasses import dataclass

# --- entità -----------------------------------------------------------------------------

OGGETTO_FINESTRA = "opzione_finestra_segnale_luminoso"
OGGETTO_INVIO = "segnale_luminoso"
OGGETTO_LAMPADINA = "selected_light_entity"
OGGETTO_STATI = "segnale_luminoso_stati"
OGGETTO_LUMINOSITA = "segnale_luminoso_luminosita"
OGGETTO_INIZIO = "segnale_luminoso_start_time"
OGGETTO_FINE = "segnale_luminoso_end_time"
OGGETTO_IN_CORSO = "segnale_luminoso_in_corso"
OGGETTO_PROVA = "segnale_luminoso_prova"
OGGETTO_PROFILO = "segnale_luminoso_profilo"

NOME_FINESTRA = "Finestra Segnale Luminoso"
NOME_INVIO = "Invio Segnale Luminoso"
NOME_LAMPADINA = "Seleziona Lampadina Segnale Luminoso"
NOME_STATI = "Segnale Luminoso - Stati Segnalati"
NOME_LUMINOSITA = "Luminosità Lampadina"
NOME_INIZIO = "Segnale Luminoso - Ora Inizio"
NOME_FINE = "Segnale Luminoso - Ora Fine"
NOME_IN_CORSO = "Segnale Luminoso in Corso"
NOME_PROVA = "VMC {Nome} - Prova Segnale Luminoso"
NOME_PROFILO = "VMC {Nome} - Profilo Segnale Luminoso"

ICONA_FINESTRA = "mdi:lightbulb-on"
ICONA_INVIO = "mdi:light-switch-off"
ICONA_LAMPADINA = "mdi:form-textbox"
ICONA_STATI = "mdi:format-list-checks"
ICONA_LUMINOSITA = "mdi:brightness-6"
ICONA_IN_CORSO = "mdi:lightbulb-on-outline"
ICONA_PULSANTE = "mdi:cursor-pointer"

ENTITA: tuple[tuple[str, str], ...] = (
    ("switch", OGGETTO_FINESTRA),
    ("switch", OGGETTO_INVIO),
    ("select", OGGETTO_LAMPADINA),
    ("select", OGGETTO_STATI),
    ("number", OGGETTO_LUMINOSITA),
    ("time", OGGETTO_INIZIO),
    ("time", OGGETTO_FINE),
    ("sensor", OGGETTO_IN_CORSO),
    ("button", OGGETTO_PROVA),
    ("button", OGGETTO_PROFILO),
)
"""Le 10 entità nuove (dominio, oggetto), nell'ordine delle righe della finestra (la
finestra per ultima nel piè di pagina di Opzioni)."""


def entity_id(dominio: str, oggetto: str, nome: str) -> str:
    """L'entity_id di un'entità del Segnale Luminoso della VMC ``nome``."""
    return f"{dominio}.vmc_{nome}_{oggetto}"


def entita_della_vmc(nome: str) -> list[str]:
    """Gli entity_id delle 10 entità del Segnale Luminoso della VMC ``nome``."""
    return [entity_id(dominio, oggetto, nome) for dominio, oggetto in ENTITA]


# --- valori ----------------------------------------------------------------------------

AGGIORNA_ELENCO = "Aggiorna Elenco Lampadine"
"""La voce della scelta della lampadina senza una lampadina scelta (come «Aggiorna Elenco
Media Player»)."""
TUTTI_GLI_STATI = "Tutti gli Stati"
SOLO_ALLERTE = "Solo Allerte"
OPZIONI_STATI = (TUTTI_GLI_STATI, SOLO_ALLERTE)
LUMINOSITA_MIN, LUMINOSITA_MAX, LUMINOSITA_PASSO = 5, 100, 5

# Il Profilo Segnale Luminoso (anche dentro il Profilo Inizializzazione): non accende e non
# spegne «Invio Segnale Luminoso» e non cambia la lampadina scelta
PROFILO_INIZIO = "08:00:00"
PROFILO_FINE = "21:00:00"
PROFILO_LUMINOSITA = 60
PROFILO_STATI = TUTTI_GLI_STATI

PROVA_SECONDI = 3
"""La Prova mostra ogni situazione di ``SITUAZIONI`` per 3 s, poi la lampadina torna com'era."""

NOTIFICA_ID = "vmc_{nome}_aggiorna_entita_lampadina_segnale_luminoso"
NOTIFICA_DA_SCEGLIERE = "Aggiornare Manualmente l'Entità Lampadina Segnale Luminoso"
NOTIFICA_NESSUNA = (
    "Nessuna lampadina a colori in Home Assistant: aggiungere la lampadina smart a Home"
    " Assistant e poi sceglierla in Opzioni, «Seleziona Lampadina Segnale Luminoso»"
)

# I testi del sensore «Segnale Luminoso in Corso» quando la lampadina non mostra uno stato
SPENTO = "Spento"
DA_SCEGLIERE = "Lampadina da scegliere"
NON_DISPONIBILE = "Lampadina non disponibile"
FUORI_FASCIA = "Fuori fascia oraria"
IN_ATTESA = "In attesa di un'allerta"
IN_PAUSA = "In pausa: lampadina spenta a mano"
PROVA_IN_CORSO = "Prova in corso"
STATI_SENSORE = (SPENTO, DA_SCEGLIERE, NON_DISPONIBILE, FUORI_FASCIA, IN_ATTESA, IN_PAUSA,
                 PROVA_IN_CORSO)

# --- colori e ritmi ---------------------------------------------------------------------

VERDE = (40, 255, 0)
AZZURRO = (0, 230, 255)
ROSSO = (255, 0, 0)
GIALLO = (255, 220, 0)
BIANCO = (255, 255, 255)

FISSO = "fisso"
RESPIRO = "respiro"
"""Respiro lento: 4 s (2 s a salire, 2 s a scendere), come il LED delle gif ferma_normale e
ferma_allerta_lenta."""
LAMPEGGIO = "lampeggio"
"""Lampeggio veloce: 1 s (0,5 s acceso, 0,5 s basso), come il LED delle gif ferma_allerta e
ferma_off_line."""
PERIODO = {RESPIRO: 4.0, LAMPEGGIO: 1.0}


@dataclass(frozen=True)
class Situazione:
    """Che cosa mostra la lampadina: colore, ritmo, luminosità (frazione della «Luminosità
    Lampadina»), se è un'allerta (per «Solo Allerte») e il testo del sensore."""

    nome: str
    colore: tuple[int, int, int]
    ritmo: str
    allerta: bool
    frazione: float = 1.0


SITUAZIONI = {
    # Stato LED Interfaccia «bianco»: VMC in funzione senza allerte / ferma senza allerte
    "bianco": Situazione("Verde fisso", VERDE, FISSO, False),
    "bianco_ferma": Situazione("Verde, respiro lento", VERDE, RESPIRO, False),
    # «blu»: Umidità
    "blu": Situazione("Azzurro fisso", AZZURRO, FISSO, True),
    # «rosso»: Inquinanti (CO₂/VOC)
    "rosso": Situazione("Rosso fisso", ROSSO, FISSO, True),
    # «giallo»: Congelamento o Δ Temp. con la VMC in funzione; con la VMC ferma anche P. di
    # Rugiada e Free arrestato
    "giallo": Situazione("Giallo fisso", GIALLO, FISSO, True),
    "giallo_ferma": Situazione("Giallo, lampeggio veloce", GIALLO, LAMPEGGIO, True),
    # «giallo lento»: VMC ferma con un'altra allerta in corso
    "giallo lento": Situazione("Giallo, respiro lento", GIALLO, RESPIRO, True),
    # «grigio»: VMC OFF-Line o Non disponibile (anche durante un Black-Out)
    "grigio": Situazione("Bianco tenue, lampeggio veloce", BIANCO, LAMPEGGIO, True, 0.4),
}
"""Le 8 situazioni, nell'ordine della Prova. Chiave: lo Stato LED Interfaccia, con «_ferma»
quando la velocità per l'interfaccia è «Velocità 0» (solo «bianco» e «giallo» cambiano)."""

FRAZIONE_BASSA = 0.1
"""Nel respiro e nel lampeggio il punto basso è il 10 % del punto alto (almeno 1 %)."""
