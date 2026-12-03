"""Il Segnale Luminoso (10.3, corretto nella 10.3.1, nella 10.3.2 e nella 10.3.3; viola con la VMC OFF-Line dalla 10.3.5): una lampadina smart a colori mostra lo stato della VMC.

Il colore è quello della gif di intestazione della scheda per la stessa situazione (stessa
regola: il sensore «Stato LED Interfaccia», ``sensor.vmc_‹nome›_stato_led_interfaccia``, la
velocità letta per l'interfaccia e, dalla 10.3.2, lo Status VMC e, con la VMC di nuovo
ON-Line dopo un Black-Out, le 8 spie velocità del ripristino della velocità in uso prima del
Black-Out), il ritmo è quello del LED della gif: fisso con la VMC in funzione, «respiro» o
lampeggio con la VMC ferma.

SPECIFICA (decisa con l'utente il 01-12-2026; le costanti qui sotto sono il riferimento per
motore, scheda, testi e prove):

Entità nuove, solo della versione nativa, 10 per VMC (entity_id ``<dominio>.vmc_‹nome›_<oggetto>``,
unique_id ``vmc_‹nome›_<oggetto>``):

- switch ``opzione_finestra_segnale_luminoso`` «Finestra Segnale Luminoso» (mdi:lightbulb-on):
  apre la finestra «Opzioni - Segnale Luminoso» (piè di pagina di Opzioni, dopo l'audio);
- switch ``segnale_luminoso`` «Invio Segnale Luminoso» (mdi:light-switch-off): l'opzione, spenta
  di partenza (la accendono il Profilo Segnale Luminoso e il Profilo Inizializzazione,
  anche quello automatico di una VMC nuova);
- select ``selected_light_entity`` «Seleziona Lampadina Segnale Luminoso» (mdi:form-textbox):
  «Aggiorna Elenco Lampadine» e gli entity_id delle sole lampadine a colori;
- select ``segnale_luminoso_stati`` «Segnale Luminoso - Stati Segnalati»
  (mdi:format-list-checks): «Tutti gli Stati» (predefinito) o «Solo Allerte»;
- number ``segnale_luminoso_luminosita`` «Luminosità Lampadina» (mdi:brightness-6): 5-100 %,
  passo 5, cursore, predefinito 60: la luce fissa e il punto alto del respiro e del lampeggio
  di tutte le situazioni (dalla 10.3.1 anche del lampeggio della VMC OFF-Line, viola dalla
  10.3.5), il punto basso è il 10 %;
- time ``segnale_luminoso_start_time`` «Segnale Luminoso - Ora Inizio» (predefinito 08:00);
- time ``segnale_luminoso_end_time`` «Segnale Luminoso - Ora Fine» (predefinito 21:00);
- sensor ``segnale_luminoso_in_corso`` «Segnale Luminoso in Corso»
  (mdi:lightbulb-on-outline): che cosa sta facendo la lampadina (``STATI_SENSORE`` e i nomi
  degli effetti di ``SITUAZIONI``);
- button ``segnale_luminoso_prova`` «VMC ‹Nome› - Prova Segnale Luminoso» (mdi:cursor-pointer);
- button ``segnale_luminoso_profilo`` «VMC ‹Nome› - Profilo Segnale Luminoso»
  (mdi:cursor-pointer).

MOTORE (sotto le costanti):

- ``SegnaleLuminoso``: il motore di una VMC. Tiene le impostazioni (``valori``, scritte
  dalle sue entità), segue lo Stato LED Interfaccia, la velocità per l'interfaccia, lo Status
  VMC, le 8 spie velocità (10.3.2), le lampadine (dominio ``light``, e i loro cambi di
  entity_id nel registro delle entità, 10.3.2) e le finestre di Opzioni, ricontrolla la fascia
  oraria a ogni minuto e decide che cosa mostra la lampadina (``SITUAZIONI``) o perché non
  mostra nulla (``STATI_SENSORE``). Il ritmo è un task per VMC (``FISSO``: una sola
  chiamata ``light.turn_on``; ``RESPIRO`` e ``LAMPEGGIO``: punto alto e punto basso
  ripetuti), cancellato a ogni cambio; ogni chiamata alla lampadina ha un ``Context``
  suo, così un cambio della lampadina fatto da altri si riconosce. Dalla 10.3.3 un battito
  di respiro o lampeggio parte solo se la lampadina ha risposto al battito di prima (con
  una lampadina lenta o che non risponde le chiamate non si accumulano più).
- Fotografia: quando il segnale parte la lampadina si fotografa (acceso/spento, luminosità,
  modo e colore del modo, effetto) e quando finisce (fine fascia, «Solo Allerte» senza
  allerta, fine della Prova, altra lampadina) si rimette com'era. Dalla 10.3.1 Invio su OFF
  (anche dal Panic Button) la spegne: la fotografia diventa «spenta». La fotografia sta nei
  dati di ripristino del sensore «Segnale Luminoso in Corso» e sopravvive a un riavvio.
  Dalla 10.3.2 un segnale che riparte mentre la lampadina si sta rimettendo com'era usa la
  fotografia di quella chiamata (``_fotografa``); la fotografia di una lampadina lasciata
  mentre non è disponibile (scelta un'altra lampadina) resta in attesa (``in_attesa``,
  anche nei dati di ripristino) e la lampadina torna com'era appena torna disponibile; una
  lampadina rinominata nel registro delle entità resta scelta, con la sua fotografia e la
  sua pausa. Dalla 10.3.3 la fotografia di un gruppo di lampadine ha anche quella di ogni sua
  lampadina (``MEMBRI``, anche dei gruppi dentro il gruppo) e alla fine ogni lampadina torna
  com'era lei (prima tutto il gruppo tornava acceso con il colore medio: si accendevano anche
  le lampadine che erano spente).
- Pausa: la lampadina spenta da altri mentre era accesa ferma il segnale senza rimetterla
  com'era, fino al prossimo cambio di situazione (o di interruttore, lampadina, fascia
  oraria). Dalla 10.3.1 una lampadina che torna (da non disponibile o sconosciuta, per
  esempio dopo un Black-Out) non è spenta a mano anche se torna spenta.
- Dopo un Black-Out (10.3.1): una chiamata non riuscita (la lampadina non risponde, dalla
  10.3.2 con qualsiasi errore) si ripete dopo ``RIPROVA_SECONDI`` finché riesce, anche quella
  che la rimette o la spegne; il colore fisso che la lampadina non mostra più (riaccesa con
  il suo colore di partenza, un'altra automazione: ``come_mandata``) si rimanda, al massimo
  ``CORREZIONI_MAX`` volte per colore.
- Prova (pulsante): le 8 situazioni in ordine, ``PROVA_SECONDI`` ciascuna; Profilo
  (pulsante e Profilo Inizializzazione): accende Invio (10.3.1, come il Profilo Audio con
  Invio Notifica Audio) e rimette fascia, luminosità e stati di ``PROFILO``.
- Una lampadina, una VMC (10.3.1): la stessa lampadina scelta in più VMC è di quella che la
  tiene; dalla 10.3.2 la VMC ricorda tutte le lampadine che tiene e, per ognuna che lascia
  (anche quando è tolta, ``lascia``), le altre VMC la prendono subito o ``RILASCIO_SECONDI``
  dopo la fine della chiamata che la rimette com'era. Dalla 10.3.3 il blocco guarda anche
  dentro i gruppi di lampadine (``coperte``, anche gruppi dentro gruppi): un gruppo e una sua
  lampadina, o due gruppi con una lampadina in comune, valgono come la stessa lampadina
  (prima le due VMC si sovrascrivevano il colore e la fotografia di una poteva prendere il
  colore d'allerta dell'altra, che restava acceso anche senza allerte).
- Notifica persistente «Aggiornare Manualmente l'Entità Lampadina...» negli stessi momenti
  dell'avviso del cellulare (accendendo Invio, all'avvio e con la VMC di nuovo ON-Line,
  con Agg. Sensori), tolta appena la lampadina è scelta o l'interruttore si spegne.
- Agganci agli script del motore (``SegnaleLuminoso.agganci``, ``ScriptInterno.aggancia``):
  Booleans Off chiude la finestra (salvo ``mantieni_pannelli``; non spegne Invio, come il
  package non spegne le notifiche audio e di stato), il Profilo Inizializzazione esegue il
  Profilo Segnale Luminoso, Pulisci Cronologia pulisce anche le 10 entità, Agg. Sensori
  controlla la notifica.
- Esclusività della finestra con le altre finestre di Opzioni (regola b42: resta aperta
  l'ultima toccata, ogni evento si esegue solo se la finestra è ancora nello stato che lo ha
  fatto scattare, in coda come ``mode: queued``).
- Le entità: ``InterruttoreSegnale``, ``SceltaLampadina``, ``SceltaStati``,
  ``LuminositaSegnale``, ``OraSegnale``, ``SensoreSegnale``, ``PulsanteSegnale``.
"""

from __future__ import annotations

import asyncio
import datetime as dt
import logging
from collections import deque
from collections.abc import Awaitable, Callable, Iterable, Mapping
from dataclasses import dataclass, field
from typing import TYPE_CHECKING, Any

import probatio
from homeassistant.components import persistent_notification
from homeassistant.components.button import ButtonEntity
from homeassistant.components.light import (
    ATTR_BRIGHTNESS,
    ATTR_BRIGHTNESS_PCT,
    ATTR_COLOR_MODE,
    ATTR_COLOR_TEMP_KELVIN,
    ATTR_EFFECT,
    ATTR_EFFECT_LIST,
    ATTR_HS_COLOR,
    ATTR_RGB_COLOR,
    ATTR_RGBW_COLOR,
    ATTR_RGBWW_COLOR,
    ATTR_SUPPORTED_COLOR_MODES,
    ATTR_TRANSITION,
    ATTR_WHITE,
    ATTR_XY_COLOR,
    EFFECT_OFF,
    ColorMode,
)
from homeassistant.components.number import NumberMode, RestoreNumber
from homeassistant.components.select import SelectEntity
from homeassistant.components.sensor import SensorEntity
from homeassistant.components.switch import SwitchEntity
from homeassistant.components.time import TimeEntity
from homeassistant.const import (
    ATTR_ENTITY_ID,
    ATTR_GROUP_ENTITIES,
    PERCENTAGE,
    STATE_OFF,
    STATE_ON,
    STATE_UNAVAILABLE,
    STATE_UNKNOWN,
)
from homeassistant.core import (
    CALLBACK_TYPE,
    Context,
    Event,
    EventStateChangedData,
    HomeAssistant,
    State,
    callback,
)
from homeassistant.helpers import config_validation as cv
from homeassistant.helpers import entity_registry as er
from homeassistant.helpers.entity import Entity
from homeassistant.helpers.event import (
    TrackStates,
    async_call_later,
    async_track_state_change_filtered,
    async_track_time_change,
)
from homeassistant.helpers.restore_state import ExtraStoredData, RestoreEntity
from homeassistant.helpers.start import async_at_started
from homeassistant.util import color as color_util
from homeassistant.util import dt as dt_util
from homeassistant.util.hass_dict import HassKey

from .entita import nome_visibile
from .tabelle import DOMANI

if TYPE_CHECKING:
    from .comandi import ScritturaComandi
    from .motore.interni import Aggancio

_LOGGER = logging.getLogger(__name__)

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

# Il Profilo Segnale Luminoso (anche dentro il Profilo Inizializzazione): dalla 10.3.1 accende
# «Invio Segnale Luminoso» (come il Profilo Audio accende «Invio Notifica Audio») e non cambia
# la lampadina scelta; senza una lampadina scelta la notifica per sceglierla compare solo se
# Invio passa da spento ad acceso (con Invio già acceso non compare di nuovo)
PROFILO_INVIO = True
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
    " Assistant e poi sceglierla nella finestra «Opzioni - Segnale Luminoso»,"
    " «Seleziona Lampadina Segnale Luminoso»"
)
"""10.3.2: il nome esatto della finestra in cui si sceglie la lampadina (prima «in Opzioni»)."""

# I testi del sensore «Segnale Luminoso in Corso» quando la lampadina non mostra uno stato
SPENTO = "Spento"
DA_SCEGLIERE = "Lampadina da scegliere"
NON_DISPONIBILE = "Lampadina non disponibile"
FUORI_FASCIA = "Fuori fascia oraria"
IN_ATTESA = "In attesa di un'allerta"
IN_PAUSA = "In pausa: lampadina spenta a mano"
PROVA_IN_CORSO = "Prova in corso"
USATA = "Lampadina usata da un'altra VMC"
"""10.3.1: la lampadina scelta è già del Segnale Luminoso di un'altra VMC (``SegnaleLuminoso
._altra_vmc``): ogni VMC ha la sua lampadina, i due segnali non si accavallano. 10.3.3: anche
dentro i gruppi di lampadine (``coperte``)."""
STATI_SENSORE = (SPENTO, DA_SCEGLIERE, NON_DISPONIBILE, FUORI_FASCIA, IN_ATTESA, IN_PAUSA,
                 PROVA_IN_CORSO, USATA)
DATI_SEGNALI: HassKey[list[SegnaleLuminoso]] = HassKey("vmc_master_segnali_luminosi")
"""In ``hass.data``: i motori del Segnale Luminoso avviati, uno per VMC."""
RILASCIO_SECONDI = 1.0
"""10.3.1: dopo aver rimesso la lampadina com'era, la VMC la tiene ancora 1 s (il tempo che
la lampadina dica il suo stato nuovo) prima che un'altra VMC che l'ha scelta la prenda."""
MEMBRI = "membri"
"""10.3.3: nella fotografia di un gruppo di lampadine, le fotografie delle sue lampadine
(anche di quelle dei gruppi dentro il gruppo), per rimetterle com'erano una per una."""
ATTRIBUTI_MEMBRI = (ATTR_ENTITY_ID, ATTR_GROUP_ENTITIES)
"""10.3.3: gli attributi con le lampadine dentro un gruppo: «entity_id» (gruppi di lampadine
di Home Assistant, gruppi Hue), «group_entities» (gruppi di un'integrazione, per esempio MQTT,
ZHA, WLED)."""
DATI_MEMBRI: HassKey[dict[str, tuple[str, ...]]] = HassKey("vmc_master_membri_gruppi")
"""10.3.3: in ``hass.data``, per gruppo, le lampadine dentro viste l'ultima volta: valgono
quando il gruppo non è disponibile (Home Assistant allora non scrive «entity_id»)."""

# --- colori e ritmi ---------------------------------------------------------------------

VERDE = (40, 255, 0)
AZZURRO = (0, 230, 255)
ROSSO = (255, 0, 0)
GIALLO = (255, 220, 0)
VIOLA = (150, 0, 255)
"""10.3.5: il colore della VMC OFF-Line, come il LED viola della gif ferma_off_line (prima
bianco: una lampadina non sa fare il grigio, che è un bianco poco luminoso)."""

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
    """Che cosa mostra la lampadina: colore, ritmo, se è un'allerta (per «Solo Allerte») e il
    testo del sensore. La luminosità è per tutte la «Luminosità Lampadina» (dalla 10.3.1 anche
    per il lampeggio della VMC OFF-Line, prima al 40 %)."""

    nome: str
    colore: tuple[int, int, int]
    ritmo: str
    allerta: bool


SITUAZIONI = {
    # Stato LED Interfaccia «bianco»: VMC in funzione senza allerte / ferma senza allerte (dalla
    # 10.3.5 il LED della gif è verde; lo stato si chiama ancora «bianco», per le automazioni)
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
    # «grigio»: VMC OFF-Line o Non disponibile (anche durante un Black-Out) e, dalla 10.3.2,
    # VMC di nuovo ON-Line con il ripristino della velocità in uso prima del Black-Out in corso;
    # dalla 10.3.5 viola, come il LED della gif (lo stato si chiama ancora «grigio»)
    "grigio": Situazione("Viola, lampeggio veloce", VIOLA, LAMPEGGIO, True),
}
"""Le 8 situazioni, nell'ordine della Prova. Chiave: lo Stato LED Interfaccia, con «_ferma»
quando la velocità per l'interfaccia è «Velocità 0» (solo «bianco» e «giallo» cambiano) e
«grigio» durante il ripristino dopo un Black-Out (``in_ripristino``, 10.3.2)."""

FRAZIONE_BASSA = 0.1
"""Nel respiro e nel lampeggio il punto basso è il 10 % del punto alto (almeno 1 %)."""

RIPROVA_SECONDI = 10
"""10.3.1: una chiamata alla lampadina non riuscita (per esempio la lampadina non ancora
collegata dopo un Black-Out) si ripete dopo 10 s, finché riesce."""
CORREZIONI_MAX = 3
"""10.3.1: quante volte, per ogni colore fisso mostrato, il segnale rimette il suo colore
sulla lampadina cambiata da altri (riaccesa dopo un Black-Out con il suo colore di
partenza, un'altra automazione): oltre, la lampadina resta com'è fino al prossimo cambio."""
TOLLERANZA_TINTA = 30.0
"""Gradi di tinta entro cui il colore della lampadina vale come quello mandato (le
lampadine arrotondano il colore)."""
TOLLERANZA_LUMINOSITA = 26
"""Luminosità (0-255, circa il 10 %) entro cui la lampadina vale come quella mandata."""


# --- le regole ---------------------------------------------------------------------------

DOMINIO_LUCE = "light"
ONLINE = "ON-Line"
"""Lo Status VMC (``sensor.vmc_‹nome›_status_ip_interfaccia``) con la VMC in rete."""
OFFLINE = "OFF-Line"
"""10.3.2: lo Status VMC con la VMC fuori rete (la scheda mostra la gif ferma_off_line)."""
VELOCITA_FERMA = "Velocità 0"
"""La velocità per l'interfaccia con la VMC ferma."""
FERMA = "_ferma"
GRIGIO = "grigio"
SITUAZIONE_SCONOSCIUTA = GRIGIO
"""Uno Stato LED Interfaccia sconosciuto o non disponibile vale come «grigio»."""
SPIE_VELOCITA = ("0", "1", "2", "3", "4", "notturna", "iperventilazione", "freecooling")
"""10.3.2: le 8 spie velocità (``binary_sensor.vmc_‹nome›_spia_velocita_‹spia›``, aiutanti
``input_boolean.spia_velocita_‹spia›`` del package). Con la VMC di nuovo ON-Line una spia
accesa vuol dire «ripristino della velocità in uso prima del Black-Out in corso»: la scheda
mostra la gif ferma_off_line (LED viola che lampeggia) e, con tutte le spie spente, le gif
dello Stato LED Interfaccia."""

MODI_A_COLORI = frozenset(
    {ColorMode.HS, ColorMode.RGB, ColorMode.RGBW, ColorMode.RGBWW, ColorMode.XY}
)
"""Una lampadina è a colori se fra i suoi ``supported_color_modes`` c'è uno di questi."""

COLORE_DEL_MODO = {
    ColorMode.HS: ATTR_HS_COLOR,
    ColorMode.XY: ATTR_XY_COLOR,
    ColorMode.RGB: ATTR_RGB_COLOR,
    ColorMode.RGBW: ATTR_RGBW_COLOR,
    ColorMode.RGBWW: ATTR_RGBWW_COLOR,
    ColorMode.COLOR_TEMP: ATTR_COLOR_TEMP_KELVIN,
}
"""Il colore che la fotografia prende dal modo (``color_mode``) della lampadina."""
CHIAVI_RIPRISTINO = (ATTR_BRIGHTNESS, *COLORE_DEL_MODO.values(), ATTR_EFFECT)
"""Quello che della fotografia torna a ``light.turn_on`` per rimettere la lampadina."""
ACCESA = "acceso"

PROFILO: dict[str, Any] = {
    OGGETTO_INIZIO: dt_util.parse_time(PROFILO_INIZIO),
    OGGETTO_FINE: dt_util.parse_time(PROFILO_FINE),
    OGGETTO_LUMINOSITA: float(PROFILO_LUMINOSITA),
    OGGETTO_STATI: PROFILO_STATI,
}
"""Il Profilo Segnale Luminoso: le impostazioni che rimette."""
PREDEFINITI: dict[str, Any] = {
    OGGETTO_FINESTRA: False,
    OGGETTO_INVIO: False,
    OGGETTO_LAMPADINA: AGGIORNA_ELENCO,
    **PROFILO,
}
"""Le impostazioni senza un valore salvato: interruttori spenti, nessuna lampadina e i
valori del Profilo."""

FINESTRE_OPZIONI = (
    "opzioni_calendario_main",
    "opzioni_free_heating_o_free_cooling",
    "opzioni_calendario",
    "opzioni_punto_di_rugiada",
    "opzioni_scelta_sensori",
    "opzioni_elementi_chimici",
    "opzione_finestra_audio",
    "conferma_pulizia_cronologia",
    "opzione_finestra_tempi_attesa",
)
"""Le finestre di Opzioni che la Finestra Segnale Luminoso chiude e che la chiudono (come
nell'automazione «Esclusività Finestre Opzioni» del package)."""
PANNELLO_OPZIONI = "opzioni_offset_sensori"
"""Il pannello Opzioni: aprendolo o chiudendolo si chiude la Finestra Segnale Luminoso."""

Fotografia = dict[str, Any]


def entity_id_nativo(oggetto: str, nome: str) -> str:
    """L'entity_id nativo di un aiutante ``input_boolean`` del package (dominio di domani
    dalla tabella ``DOMANI``: le finestre sono switch, Tempi di Attesa un binary_sensor)."""
    return f"{DOMANI[f'input_boolean.{oggetto}']}.vmc_{nome}_{oggetto}"


def in_ripristino(ip: str | None, spie: Iterable[str | None]) -> bool:
    """10.3.2: la VMC di nuovo ON-Line dopo un Black-Out sta ripristinando la velocità in uso
    prima del Black-Out: Status VMC ``ip`` «ON-Line» e una delle 8 spie velocità (i loro stati,
    ``spie``) accesa, come la condizione della prima scheda della scheda nativa con la gif
    ferma_off_line («VMC di nuovo ON-Line, ripristino della velocità in uso prima del
    Black-Out in corso...»)."""
    return ip == ONLINE and any(spia == STATE_ON for spia in spie)


def gif_ferma_off_line(ip: str | None, spie: Iterable[str | None]) -> bool:
    """10.3.2: la scheda mostra la gif ferma_off_line (prima card dell'intestazione): Status
    VMC «OFF-Line», anche nell'istante in cui lo Stato LED Interfaccia non è ancora «grigio»,
    o il ripristino dopo un Black-Out (``in_ripristino``). La terza condizione della card
    (spia «Comando non eseguito all'interno del Calendario» con la VMC ON-Line) non è
    seguita."""
    return ip == OFFLINE or in_ripristino(ip, spie)


def chiave_situazione(
    led: str | None, velocita: str | None, ripristinando: bool = False
) -> str:
    """La chiave di ``SITUAZIONI`` per lo Stato LED Interfaccia ``led`` e la velocità per
    l'interfaccia ``velocita``: «_ferma» per bianco e giallo con «Velocità 0», «grigio» per
    uno stato sconosciuto e (10.3.2) quando la scheda mostra la gif ferma_off_line
    (``ripristinando``: VMC OFF-Line o ripristino dopo un Black-Out, ``gif_ferma_off_line``)."""
    if ripristinando:
        return GRIGIO
    if led in ("bianco", "giallo") and velocita == VELOCITA_FERMA:
        return f"{led}{FERMA}"
    return led if led in SITUAZIONI else SITUAZIONE_SCONOSCIUTA


def in_fascia(ora: dt.time, inizio: dt.time, fine: dt.time) -> bool:
    """Se ``ora`` è nella fascia: Inizio <= ora < Fine; oltre la mezzanotte se Inizio viene
    dopo Fine; con Inizio uguale a Fine tutto il giorno."""
    if inizio == fine:
        return True
    if inizio < fine:
        return inizio <= ora < fine
    return ora >= inizio or ora < fine


def a_colori(stato: State) -> bool:
    """Se la lampadina sa fare i colori (``supported_color_modes``)."""
    modi = stato.attributes.get(ATTR_SUPPORTED_COLOR_MODES) or ()
    return any(modo in MODI_A_COLORI for modo in modi)


def lampadine_a_colori(hass: HomeAssistant) -> list[str]:
    """Gli entity_id delle lampadine a colori di Home Assistant, in ordine."""
    return sorted(
        stato.entity_id for stato in hass.states.async_all(DOMINIO_LUCE) if a_colori(stato)
    )


def membri_diretti(hass: HomeAssistant, lampadina: str) -> tuple[str, ...]:
    """10.3.3: le lampadine direttamente dentro il gruppo ``lampadina`` (``ATTRIBUTI_MEMBRI``),
    nessuna se non è un gruppo. Con il gruppo non disponibile o sconosciuto senza l'elenco
    valgono quelle viste l'ultima volta (``DATI_MEMBRI``). L'elenco può essere una lista, una
    tupla o un insieme (i gruppi Hue: ``entity_id`` è un set, messo in ordine)."""
    noti = hass.data.setdefault(DATI_MEMBRI, {})
    stato = hass.states.get(lampadina)
    membri: list[str] = []
    attributi = stato.attributes if stato is not None else {}
    for attributo in ATTRIBUTI_MEMBRI:
        elenco = attributi.get(attributo)
        if isinstance(elenco, set | frozenset):
            elenco = sorted(m for m in elenco if isinstance(m, str))
        if not isinstance(elenco, list | tuple):
            continue
        for membro in elenco:
            if (
                isinstance(membro, str)
                and membro.startswith(f"{DOMINIO_LUCE}.")
                and membro != lampadina
                and membro not in membri
            ):
                membri.append(membro)
    if membri:
        noti[lampadina] = tuple(membri)
        return tuple(membri)
    if stato is None or stato.state in (STATE_UNAVAILABLE, STATE_UNKNOWN):
        return noti.get(lampadina, ())
    noti.pop(lampadina, None)  # disponibile senza elenco: non è (più) un gruppo
    return ()


def coperte(
    hass: HomeAssistant, lampadina: str, dentro: Iterable[str] = ()
) -> set[str]:
    """10.3.3: la lampadina e, se è un gruppo, tutto quello che c'è dentro: lampadine e
    gruppi, anche dentro i gruppi che contiene (``dentro``: altre lampadine che si sa che
    sono dentro, quelle della sua fotografia). Due lampadine si accavallano se hanno qualcosa
    in comune: la stessa, un gruppo e una sua lampadina, due gruppi con una lampadina in
    comune."""
    viste: set[str] = set()
    da_vedere = [lampadina, *dentro]
    while da_vedere:
        if (una := da_vedere.pop()) not in viste:
            viste.add(una)
            da_vedere.extend(membri_diretti(hass, una))
    return viste


def foglie(hass: HomeAssistant, lampadina: str) -> list[str]:
    """10.3.3: le lampadine vere (non gruppi) dentro il gruppo ``lampadina``, anche dentro i
    gruppi che contiene, in ordine e senza ripetizioni; nessuna se non è un gruppo."""
    trovate: list[str] = []
    viste = {lampadina}
    da_aprire = [lampadina]
    while da_aprire:
        for membro in membri_diretti(hass, da_aprire.pop(0)):
            if membro in viste:
                continue
            viste.add(membro)
            if membri_diretti(hass, membro):
                da_aprire.append(membro)
            else:
                trovate.append(membro)
    return trovate


def luminosita_alta(luminosita: float) -> int:
    """Il punto alto (%), lo stesso per tutte le situazioni: la «Luminosità Lampadina»
    (la luce fissa e il punto più alto del respiro e del lampeggio), almeno 1."""
    return max(1, round(luminosita))


def luminosita_bassa(alta: int) -> int:
    """Il punto basso (%) del respiro e del lampeggio, almeno 1."""
    return max(1, round(alta * FRAZIONE_BASSA))


def come_mandata(stato: State, colore: tuple[int, int, int], luminosita: int) -> bool:
    """Se la lampadina mostra il colore fisso mandato (``colore`` alla ``luminosita`` %):
    accesa, in un modo a colori, con la tinta e la luminosità vicine (``TOLLERANZA_TINTA``,
    ``TOLLERANZA_LUMINOSITA``). Senza tinta o luminosità negli attributi vale come uguale."""
    attributi = stato.attributes
    if stato.state != STATE_ON or attributi.get(ATTR_COLOR_MODE) not in MODI_A_COLORI:
        return False
    tinta, luce = attributi.get(ATTR_HS_COLOR), attributi.get(ATTR_BRIGHTNESS)
    if tinta is None or luce is None:
        return True
    distanza = abs(float(tinta[0]) - color_util.color_RGB_to_hs(*colore)[0]) % 360
    return (
        min(distanza, 360 - distanza) <= TOLLERANZA_TINTA
        and abs(float(luce) - round(luminosita * 255 / 100)) <= TOLLERANZA_LUMINOSITA
    )


def fotografia(
    entity_id: str, stato: State | None, membri: Iterable[Fotografia] | None = None
) -> Fotografia:
    """Com'è la lampadina adesso: accesa o spenta e, accesa, luminosità, modo e colore del
    modo, effetto (se è fra i suoi effetti). 10.3.3: per un gruppo anche le fotografie delle
    sue lampadine (``membri``, in ``MEMBRI``, anche nessuna: le lampadine del gruppo non
    disponibili non si fotografano). Una fotografia di un gruppo senza ``MEMBRI`` è di una
    versione prima della 10.3.3 e si rimette come allora, con il gruppo intero."""
    foto: Fotografia = {ATTR_ENTITY_ID: entity_id, ACCESA: False}
    if membri is not None:
        foto[MEMBRI] = list(membri)
    if stato is None or stato.state != STATE_ON:
        return foto
    foto[ACCESA] = True
    attributi = stato.attributes
    if (luminosita := attributi.get(ATTR_BRIGHTNESS)) is not None:
        foto[ATTR_BRIGHTNESS] = luminosita
    if (modo := attributi.get(ATTR_COLOR_MODE)) is not None:
        foto[ATTR_COLOR_MODE] = str(modo)
    chiave = COLORE_DEL_MODO.get(modo)  # type: ignore[call-overload]
    if chiave is not None and (colore := attributi.get(chiave)) is not None:
        foto[chiave] = list(colore) if isinstance(colore, list | tuple) else colore
    effetto = attributi.get(ATTR_EFFECT)
    if effetto is not None and effetto in (attributi.get(ATTR_EFFECT_LIST) or ()):
        foto[ATTR_EFFECT] = effetto
    return foto


def fotografia_valida(dati: Any) -> Fotografia | None:
    """La fotografia ripresa dopo un riavvio, solo se è valida (una lampadina, acceso o
    spento) e solo con le sue chiavi; None altrimenti. 10.3.3: per un gruppo anche le
    fotografie valide delle sue lampadine (``MEMBRI``, senza altri gruppi dentro)."""
    foto = _fotografia_valida(dati)
    if foto is not None and isinstance(membri := dati.get(MEMBRI), list | tuple):
        foto[MEMBRI] = [m for m in map(_fotografia_valida, membri) if m is not None]
    return foto


def _fotografia_valida(dati: Any) -> Fotografia | None:
    """Una fotografia valida senza ``MEMBRI`` (``fotografia_valida``)."""
    if not isinstance(dati, Mapping):
        return None
    entity_id, acceso = dati.get(ATTR_ENTITY_ID), dati.get(ACCESA)
    if not (
        isinstance(entity_id, str)
        and entity_id.startswith(f"{DOMINIO_LUCE}.")
        and isinstance(acceso, bool)
    ):
        return None
    foto: Fotografia = {ATTR_ENTITY_ID: entity_id, ACCESA: acceso}
    foto.update(
        (chiave, dati[chiave])
        for chiave in (ATTR_COLOR_MODE, *CHIAVI_RIPRISTINO)
        if chiave in dati
    )
    return foto


def fotografie_valide(dati: Any) -> dict[str, Fotografia]:
    """10.3.2: le fotografie in attesa riprese dopo un riavvio (una lista), per lampadina,
    solo quelle valide (``fotografia_valida``)."""
    if not isinstance(dati, list | tuple):
        return {}
    valide = (fotografia_valida(foto) for foto in dati)
    return {foto[ATTR_ENTITY_ID]: foto for foto in valide if foto is not None}


def rinomina(foto: Fotografia, vecchio: str, nuovo: str) -> Fotografia:
    """10.3.3: la fotografia con la lampadina ``vecchio`` rinominata ``nuovo`` nel registro
    delle entità, anche fra le lampadine di un gruppo (``MEMBRI``)."""
    rinominata = dict(foto)
    if foto[ATTR_ENTITY_ID] == vecchio:
        rinominata[ATTR_ENTITY_ID] = nuovo
    if MEMBRI in foto:
        rinominata[MEMBRI] = [rinomina(membro, vecchio, nuovo) for membro in foto[MEMBRI]]
    return rinominata


def ripristino(foto: Fotografia) -> tuple[str, dict[str, Any]]:
    """La chiamata (servizio, dati) che rimette la lampadina come nella fotografia."""
    dati: dict[str, Any] = {ATTR_ENTITY_ID: foto[ATTR_ENTITY_ID]}
    if not foto[ACCESA]:
        return "turn_off", dati
    dati.update((chiave, foto[chiave]) for chiave in CHIAVI_RIPRISTINO if chiave in foto)
    if foto.get(ATTR_COLOR_MODE) == ColorMode.WHITE:
        # 10.3.1: la lampadina era nel suo bianco (modo «white», senza un colore): torna
        # nel bianco, alla sua luminosità
        dati[ATTR_WHITE] = foto.get(ATTR_BRIGHTNESS, True)
    return "turn_on", dati


def _vero(valore: Any) -> bool:
    """Una variabile di uno script letta come il filtro ``bool`` dei modelli (falso se non
    è un booleano)."""
    try:
        return bool(cv.boolean(valore))
    except probatio.Invalid:
        return False


# --- il motore -----------------------------------------------------------------------------


class SegnaleLuminoso:
    """Il Segnale Luminoso di una VMC: impostazioni, lampadina, ritmo, avvisi."""

    def __init__(
        self, hass: HomeAssistant, nome: str, scrittura: ScritturaComandi
    ) -> None:
        """Il segnale della VMC ``nome``; ``scrittura`` chiude le altre finestre di Opzioni
        (le impostazioni native, con le scritture del motore)."""
        self.hass = hass
        self.nome = nome
        self.scrittura = scrittura
        self.valori: dict[str, Any] = dict(PREDEFINITI)
        self.testo = SPENTO
        """Il testo del sensore «Segnale Luminoso in Corso»."""
        self.fotografia: Fotografia | None = None
        """La lampadina com'era prima del segnale (None: non è del segnale)."""
        self.in_attesa: dict[str, Fotografia] = {}
        """10.3.2: per lampadina, le fotografie delle lampadine lasciate (non più scelte)
        mentre non erano disponibili o con la chiamata che le rimette non riuscita: tornano
        com'erano appena tornano disponibili (al prossimo controllo, ``_valuta``)."""
        self._led = f"sensor.vmc_{nome}_stato_led_interfaccia"
        self._velocita = (
            f"sensor.vmc_{nome}_status_ventola_lettura_codice_interpretato_interfaccia"
        )
        self._ip = f"sensor.vmc_{nome}_status_ip_interfaccia"
        self._spie = [
            entity_id_nativo(f"spia_velocita_{spia}", nome) for spia in SPIE_VELOCITA
        ]
        self._nome_status = f"sensor.vmc_{nome}_nome_status"
        self._finestra = entity_id("switch", OGGETTO_FINESTRA, nome)
        self._pannello = entity_id_nativo(PANNELLO_OPZIONI, nome)
        self._finestre = [entity_id_nativo(oggetto, nome) for oggetto in FINESTRE_OPZIONI]
        self._id_notifica = NOTIFICA_ID.format(nome=nome)
        self._avviato = False
        self._mostrata: tuple[str, Situazione, int] | None = None
        self._ritmo: asyncio.Task[None] | None = None
        self._prova: asyncio.Task[None] | None = None
        self._lampadina_prova: str | None = None
        self._pausa: tuple[str, str] | None = None
        self._correzioni = 0
        """Le volte che il colore fisso mostrato è stato rimesso (``CORREZIONI_MAX``)."""
        self._riprova: CALLBACK_TYPE | None = None
        self._rimettendo: dict[str, int] = {}
        """Per lampadina: le chiamate che la rimettono com'era non ancora finite (più
        ``RILASCIO_SECONDI``): fino ad allora la lampadina è ancora di questa VMC."""
        self._rilasci: set[CALLBACK_TYPE] = set()
        self._in_volo: dict[str, Fotografia] = {}
        """10.3.2: per lampadina, la fotografia della chiamata che la rimette com'era non
        ancora arrivata alla lampadina: un segnale che riparte intanto la usa come sua
        fotografia (la lampadina mostra ancora il colore del segnale finito)."""
        self._tenute: set[str] = set()
        self._coperte: set[str] = set()  # 10.3.3: _coperte_tenute all'ultimo controllo
        """10.3.2: le lampadine che questa VMC teneva all'ultimo controllo
        (``_controlla_tenuta``; prima solo una)."""
        self._lasciata = False
        """10.3.2: la VMC tolta (``lascia``) che rimette ancora com'era una lampadina: resta
        nell'elenco dei segnali finché la tiene (``RILASCIO_SECONDI`` dopo la chiamata)."""
        self._ultima: tuple[str, Situazione, int] | None = None
        """L'ultimo colore mostrato (anche dopo un ritmo fermato), per il conto delle
        correzioni."""
        # i Context delle ultime chiamate alla lampadina (i suoi cambi fatti dal segnale)
        self._nostri: deque[str] = deque(maxlen=50)
        self._coda = asyncio.Lock()
        self._avvisi: set[tuple[str, ...]] = set()
        self._ascoltatori: list[Callable[[Context | None], None]] = []
        self._togli: list[CALLBACK_TYPE] = []
        self._entita: list[Entity] = [
            InterruttoreSegnale(self, OGGETTO_FINESTRA, NOME_FINESTRA, ICONA_FINESTRA),
            InterruttoreSegnale(self, OGGETTO_INVIO, NOME_INVIO, ICONA_INVIO),
            SceltaLampadina(self),
            SceltaStati(self),
            LuminositaSegnale(self),
            OraSegnale(self, OGGETTO_INIZIO, NOME_INIZIO),
            OraSegnale(self, OGGETTO_FINE, NOME_FINE),
            SensoreSegnale(self),
            PulsanteSegnale(self, OGGETTO_PROVA, NOME_PROVA, self.prova),
            PulsanteSegnale(self, OGGETTO_PROFILO, NOME_PROFILO, self.profilo),
        ]

    # --- entità e agganci ----------------------------------------------------------------

    def entita(self) -> dict[str, list[Entity]]:
        """Le 10 entità per dominio, nell'ordine di ``ENTITA``."""
        uscita: dict[str, list[Entity]] = {}
        for entita in self._entita:
            uscita.setdefault(entita.entity_id.partition(".")[0], []).append(entita)
        return uscita

    def agganci(self) -> dict[str, Aggancio]:
        """Gli agganci agli script del motore (chiave dello script senza «vmc_‹nome›_»)."""
        return {
            "azzera_booleans": self._azzera_booleans,
            "profilo_inizializzazione": self._profilo_inizializzazione,
            "pulisci_cronologia_entita": self._pulisci_cronologia,
            "upgrade_sensors": self._agg_sensori,
            "bottone_panico": self._panico,
        }

    @callback
    def ascolta(self, ascoltatore: Callable[[Context | None], None]) -> CALLBACK_TYPE:
        """``ascoltatore`` è chiamato a ogni cambio (con il contesto del cambio, se c'è);
        ritorna la funzione che lo stacca."""
        self._ascoltatori.append(ascoltatore)
        return lambda: self._ascoltatori.remove(ascoltatore)

    @callback
    def _avvisa_entita(self, contesto: Context | None = None) -> None:
        for ascoltatore in list(self._ascoltatori):
            ascoltatore(contesto)

    # --- avvio e fermata -----------------------------------------------------------------

    @callback
    def avvia(self) -> None:
        """Segue stati, lampadine e finestre, ricontrolla la fascia a ogni minuto; il primo
        controllo (e quello della notifica) a Home Assistant avviato."""
        seguiti = TrackStates(
            all_states=False,
            entities={
                self._led,
                self._velocita,
                self._ip,
                *self._spie,
                self._finestra,
                self._pannello,
                *self._finestre,
            },
            domains={DOMINIO_LUCE},
        )
        self._togli.append(
            async_track_state_change_filtered(self.hass, seguiti, self._cambio).async_remove
        )
        # 10.3.2: una lampadina del segnale rinominata nel registro delle entità
        self._togli.append(
            self.hass.bus.async_listen(
                er.EVENT_ENTITY_REGISTRY_UPDATED, self._rinominata, self._da_rinominare
            )
        )
        self._togli.append(async_track_time_change(self.hass, self._minuto, second=0))
        self._togli.append(async_at_started(self.hass, self._partito))
        self._segnali().append(self)

    @callback
    def _partito(self, _hass: HomeAssistant) -> None:
        self._avviato = True
        self._controlla_notifica(avvisa=True)
        self._valuta()

    @callback
    def lascia(self) -> None:
        """10.3.1: la VMC eliminata, disattivata o ricaricata (non all'arresto di Home
        Assistant, ``ferma``): la lampadina torna com'era e la notifica si toglie. Dopo una
        ricarica il segnale riparte con una fotografia nuova. 10.3.2: le altre VMC che hanno
        scelto una lampadina di questa VMC la prendono subito (la pausa: la lampadina è già
        come la vuole chi l'ha spenta) o, quella che torna com'era, ``RILASCIO_SECONDI`` dopo
        la fine della chiamata che la rimette (fino ad allora la VMC resta nell'elenco dei
        segnali: ``_lasciata``). Le fotografie in attesa restano nei dati di ripristino."""
        if self.hass.is_stopping:
            self.ferma()
            return
        persistent_notification.async_dismiss(self.hass, self._id_notifica)
        self._smetti()
        self._lasciata = True
        foto = self.fotografia
        if foto is not None and self._disponibile(foto[ATTR_ENTITY_ID]):
            self._ripristina()
        self._controlla_tenuta()

    @callback
    def ferma(self) -> None:
        """Niente più ritmo, prova, ascolti e conti alla rovescia (anche quelli di
        ``lascia``). La lampadina resta com'è e la fotografia nei dati di ripristino: dopo un
        riavvio (o una ricarica) il segnale riprende o la rimette com'era. Da sola è la
        fermata all'arresto di Home Assistant: tutte le VMC si fermano, nessuna avvisa le
        altre (una chiamata che rimetteva una lampadina e finisce dopo la lascia subito,
        ``_rilascia``)."""
        self._smetti()
        for annulla in self._rilasci:
            annulla()
        self._rilasci.clear()
        self._rimettendo.clear()
        self._lasciata = False
        self._esci()

    @callback
    def _smetti(self) -> None:
        """Niente più ascolti, prova, ritmo e nuovi tentativi."""
        for togli in self._togli:
            togli()
        self._togli.clear()
        self._ferma_prova()
        self._ferma_ritmo()
        self._annulla_riprova()
        self._avviato = False

    @callback
    def _esci(self) -> None:
        """Fuori dall'elenco dei segnali: le altre VMC non la vedono più."""
        if self in (segnali := self._segnali()):
            segnali.remove(self)

    # --- impostazioni --------------------------------------------------------------------

    @callback
    def imposta(self, valori: Mapping[str, Any], contesto: Context | None = None) -> None:
        """Nuovi valori delle impostazioni (dalle entità, dal Profilo, dagli agganci): le
        entità si riscrivono, poi notifica e lampadina."""
        accesa = valori.get(OGGETTO_INVIO) is True and not self.valori[OGGETTO_INVIO]
        spenta = valori.get(OGGETTO_INVIO) is False and self.valori[OGGETTO_INVIO]
        self.valori.update(valori)
        if spenta and self.fotografia is not None:
            # 10.3.1: Invio Segnale Luminoso su OFF (anche dal Panic Button) spegne la
            # lampadina del segnale invece di rimetterla com'era (se ora non risponde, si
            # spegne appena torna: la «fotografia» diventa «spenta»)
            self.fotografia = {
                ATTR_ENTITY_ID: self.fotografia[ATTR_ENTITY_ID],
                ACCESA: False,
            }
        self._avvisa_entita(contesto)
        if OGGETTO_INVIO in valori or OGGETTO_LAMPADINA in valori:
            self._controlla_notifica(avvisa=accesa)
        self._valuta(contesto)

    def opzioni_lampadina(self) -> list[str]:
        """«Aggiorna Elenco Lampadine», poi le lampadine a colori (più quella scelta anche
        se adesso manca: all'avvio la lampadina può arrivare dopo)."""
        lampadine = set(lampadine_a_colori(self.hass))
        if (scelta := self.valori[OGGETTO_LAMPADINA]) != AGGIORNA_ELENCO:
            lampadine.add(scelta)
        return [AGGIORNA_ELENCO, *sorted(lampadine)]

    @callback
    def profilo(self, contesto: Context | None = None) -> None:
        """Il Profilo Segnale Luminoso: Invio Segnale Luminoso su ON (10.3.1), Ora Inizio
        08:00, Ora Fine 21:00, Luminosità 60, «Tutti gli Stati»; la lampadina resta quella
        scelta (senza una lampadina la notifica per sceglierla compare solo se Invio era
        spento, ``imposta``)."""
        self.imposta({OGGETTO_INVIO: PROFILO_INVIO, **PROFILO}, contesto)

    # --- agganci agli script del motore ----------------------------------------------------

    @callback
    def _azzera_booleans(self, variabili: Mapping[str, Any]) -> None:
        """Booleans Off: chiude la finestra, salvo ``mantieni_pannelli`` (fine Fascia del
        Calendario); Invio Segnale Luminoso resta com'è."""
        if not _vero(variabili.get("mantieni_pannelli", False)):
            self.imposta({OGGETTO_FINESTRA: False})

    @callback
    def _profilo_inizializzazione(self, _variabili: Mapping[str, Any]) -> None:
        self.profilo()

    @callback
    def _panico(self, _variabili: Mapping[str, Any]) -> None:
        """Panic Button: spegne Invio Segnale Luminoso (come Invio Notifica Audio) e la
        lampadina si spegne (10.3.1, ferma anche una Prova in corso); la finestra la chiude
        il suo Booleans Off."""
        self._ferma_prova()
        self.imposta({OGGETTO_INVIO: False})

    def _pulisci_cronologia(self, _variabili: Mapping[str, Any]) -> Awaitable[Any] | None:
        """Pulisci Cronologia Entità: anche le 10 entità del segnale, se c'è il recorder."""
        if "recorder" not in self.hass.config.components:
            return None
        return self.hass.services.async_call(
            "recorder",
            "purge_entities",
            {ATTR_ENTITY_ID: entita_della_vmc(self.nome), "keep_days": 0},
            blocking=True,
        )

    @callback
    def _agg_sensori(self, _variabili: Mapping[str, Any]) -> None:
        self._controlla_notifica(avvisa=True)

    # --- notifica --------------------------------------------------------------------------

    def _stato(self, entity_id: str) -> str | None:
        stato = self.hass.states.get(entity_id)
        return None if stato is None else stato.state

    @callback
    def _controlla_notifica(self, *, avvisa: bool) -> None:
        """Con Invio acceso e nessuna lampadina scelta, ``avvisa`` e la VMC ON-Line:
        l'avviso di scegliere la lampadina (o che non ce n'è nessuna a colori); con la
        lampadina scelta o Invio spento l'avviso si toglie."""
        if (
            not self.valori[OGGETTO_INVIO]
            or self.valori[OGGETTO_LAMPADINA] != AGGIORNA_ELENCO
        ):
            persistent_notification.async_dismiss(self.hass, self._id_notifica)
        elif avvisa and self._stato(self._ip) == ONLINE:
            persistent_notification.async_create(
                self.hass,
                NOTIFICA_DA_SCEGLIERE
                if lampadine_a_colori(self.hass)
                else NOTIFICA_NESSUNA,
                f'VMC "{self._stato(self._nome_status)}"',
                self._id_notifica,
            )

    # --- cambi ----------------------------------------------------------------------------

    @callback
    def _cambio(self, evento: Event[EventStateChangedData]) -> None:
        entity_id = evento.data["entity_id"]
        vecchio, nuovo = evento.data["old_state"], evento.data["new_state"]
        if entity_id == self._finestra or entity_id == self._pannello or (
            entity_id in self._finestre
        ):
            self.hass.async_create_task(
                self._esclusivita(entity_id, nuovo), eager_start=False
            )
            return
        if (
            entity_id == self._ip
            and nuovo is not None
            and nuovo.state == ONLINE
            and (vecchio is None or vecchio.state != ONLINE)
        ):
            # la VMC di nuovo ON-Line (anche all'avvio, quando prima non era in rete)
            self._controlla_notifica(avvisa=True)
        if entity_id.startswith(f"{DOMINIO_LUCE}."):
            self._luce_cambiata(entity_id, vecchio, nuovo)
            self._avvisa_entita(evento.context)  # l'elenco delle lampadine
        self._valuta(evento.context)

    @callback
    def _minuto(self, _adesso: dt.datetime) -> None:
        self._valuta()

    @callback
    def _luce_cambiata(
        self, entity_id: str, vecchio: State | None, nuovo: State | None
    ) -> None:
        """La lampadina del segnale cambiata da altri (non da una chiamata del segnale).
        Spenta mentre era accesa: è spenta a mano, il segnale va in pausa e la lampadina
        resta come la vuole chi l'ha spenta. Dalla 10.3.1 una lampadina che torna (da non
        disponibile o sconosciuta, per esempio dopo un Black-Out) non è spenta a mano anche
        se torna spenta; e se non mostra più il colore fisso del segnale (riaccesa con il
        suo colore di partenza, un'altra automazione) il colore si rimette, al massimo
        ``CORREZIONI_MAX`` volte per colore. 10.3.3: una lampadina del gruppo del segnale
        che torna (da non disponibile o sconosciuta) senza fotografia si fotografa adesso,
        com'è tornata, prima che il segnale la colori: alla fine torna così."""
        foto = self.fotografia
        if (
            foto is None
            or nuovo is None
            or nuovo.context.id in self._nostri
            or self._da_una_nostra_chiamata(entity_id, nuovo)
        ):
            return
        if entity_id != foto[ATTR_ENTITY_ID]:
            membri = foto.get(MEMBRI)
            if (
                membri is not None  # non per un gruppo fotografato prima della 10.3.3
                and nuovo.state not in (STATE_UNAVAILABLE, STATE_UNKNOWN)
                and (vecchio is None or vecchio.state in (STATE_UNAVAILABLE, STATE_UNKNOWN))
                and all(membro[ATTR_ENTITY_ID] != entity_id for membro in membri)
                and entity_id in foglie(self.hass, foto[ATTR_ENTITY_ID])
            ):
                self.fotografia = {**foto, MEMBRI: [*membri, fotografia(entity_id, nuovo)]}
            return
        if vecchio is not None and vecchio.state == STATE_ON and nuovo.state == STATE_OFF:
            self._ferma_prova()
            self._ferma_ritmo()
            self.fotografia = None
            self._pausa = (entity_id, self._chiave())
            return
        mostrata = self._mostrata
        if (
            mostrata is not None
            and mostrata[0] == entity_id
            and mostrata[1].ritmo == FISSO
            and self._prova is None
            and self._correzioni < CORREZIONI_MAX
            and nuovo.state not in (STATE_UNAVAILABLE, STATE_UNKNOWN)
            and not come_mandata(nuovo, mostrata[1].colore, mostrata[2])
        ):
            # al prossimo _valuta (subito dopo, in _cambio) il colore si rimanda
            self._correzioni += 1
            self._mostrata = None

    def _da_una_nostra_chiamata(self, lampadina: str, nuovo: State) -> bool:
        """10.3.3: il cambio del gruppo ``lampadina`` viene da una chiamata del segnale alle
        sue lampadine. I gruppi delle integrazioni (``group_entities``: ZHA, MQTT, WLED)
        ricevono le chiamate lampadina per lampadina e scrivono il loro stato senza il
        Context della chiamata: vale se l'ultima lampadina del gruppo che è cambiata è
        cambiata con una chiamata del segnale, al massimo ``RILASCIO_SECONDI`` prima, e (gruppo
        spento) nessuna sua lampadina è ancora accesa (un gruppo spento da fuori Home
        Assistant, con le lampadine ancora accese, resta spento a mano). Prima un gruppo
        rimesso com'era e subito di nuovo nel segnale sembrava spento a mano e il segnale
        andava in pausa."""
        stati = [
            stato
            for foglia in foglie(self.hass, lampadina)
            if (stato := self.hass.states.get(foglia)) is not None
        ]
        if not stati or (
            nuovo.state == STATE_OFF and any(stato.state == STATE_ON for stato in stati)
        ):
            return False
        # a pari tempo vale il cambio non del segnale (la correzione del colore si fa)
        ultima = max(
            stati, key=lambda stato: (stato.last_updated, stato.context.id not in self._nostri)
        )
        return ultima.context.id in self._nostri and (
            nuovo.last_updated - ultima.last_updated
        ).total_seconds() <= RILASCIO_SECONDI

    @callback
    def _da_rinominare(self, dati: Mapping[str, Any]) -> bool:
        """10.3.2: un entity_id cambiato nel registro delle entità è di una lampadina del
        segnale: la scelta, quella della fotografia, della pausa o di una fotografia in
        attesa (10.3.3: anche una lampadina di un gruppo nella fotografia)."""
        legate = {self.valori[OGGETTO_LAMPADINA], *self.in_attesa}
        for foto in (self.fotografia, *self.in_attesa.values()):
            if foto is not None:
                legate.add(foto[ATTR_ENTITY_ID])
                legate.update(membro[ATTR_ENTITY_ID] for membro in foto.get(MEMBRI, ()))
        if self._pausa is not None:
            legate.add(self._pausa[0])
        return dati.get("old_entity_id") in legate

    @callback
    def _rinominata(self, evento: Event[er.EventEntityRegistryUpdatedData]) -> None:
        """10.3.2: la lampadina rinominata (nuovo entity_id nel registro delle entità) resta
        quella scelta, con la sua fotografia, la sua pausa e la sua fotografia in attesa
        (prima la scelta restava sul nome vecchio e la fotografia si perdeva). Il colore va
        al nome nuovo appena la lampadina c'è (``_valuta``). 10.3.3: anche una lampadina di
        un gruppo nelle fotografie (``rinomina``)."""
        vecchio: str = evento.data["old_entity_id"]  # type: ignore[typeddict-item]
        nuovo = evento.data["entity_id"]
        if self.fotografia is not None:
            self.fotografia = rinomina(self.fotografia, vecchio, nuovo)
        self.in_attesa = {
            (nuovo if lampadina == vecchio else lampadina): rinomina(foto, vecchio, nuovo)
            for lampadina, foto in self.in_attesa.items()
        }
        if self._pausa is not None and self._pausa[0] == vecchio:
            self._pausa = (nuovo, self._pausa[1])
        if self.valori[OGGETTO_LAMPADINA] == vecchio:
            self.imposta({OGGETTO_LAMPADINA: nuovo}, evento.context)
        else:
            self._valuta(evento.context)

    # --- che cosa mostra la lampadina ------------------------------------------------------

    def _chiave(self) -> str:
        return chiave_situazione(
            self._stato(self._led),
            self._stato(self._velocita),
            gif_ferma_off_line(self._stato(self._ip), map(self._stato, self._spie)),
        )

    def _disponibile(self, lampadina: str) -> bool:
        return self._stato(lampadina) not in (None, STATE_UNAVAILABLE)

    def _da_mostrare(self, lampadina: str) -> Situazione | str:
        """La situazione da mostrare, o il testo del sensore se la lampadina non mostra
        nulla. Una pausa finisce con un'altra situazione o quando il segnale si ferma (non
        con la lampadina che manca per un momento)."""
        if not self.valori[OGGETTO_INVIO]:
            esito: Situazione | str = SPENTO
        elif lampadina == AGGIORNA_ELENCO:
            esito = DA_SCEGLIERE
        elif not self._disponibile(lampadina):
            return NON_DISPONIBILE
        elif self._altra_vmc(lampadina) is not None:
            esito = USATA
        elif not in_fascia(
            dt_util.now().time(), self.valori[OGGETTO_INIZIO], self.valori[OGGETTO_FINE]
        ):
            esito = FUORI_FASCIA
        else:
            chiave = self._chiave()
            situazione = SITUAZIONI[chiave]
            if self.valori[OGGETTO_STATI] == SOLO_ALLERTE and not situazione.allerta:
                esito = IN_ATTESA
            elif self._pausa == (lampadina, chiave):
                return IN_PAUSA
            else:
                esito = situazione
        self._pausa = None
        return esito

    @callback
    def _valuta(self, contesto: Context | None = None) -> None:
        """Che cosa mostra la lampadina adesso: segnale (con la fotografia quando parte),
        nulla (la lampadina torna com'era) o pausa. Il sensore cambia con ``contesto``, il
        contesto del cambio che lo ha fatto cambiare."""
        if not self._avviato:
            return
        lampadina = self.valori[OGGETTO_LAMPADINA]
        if self._prova is not None:
            if self._lampadina_prova == lampadina:
                return
            self._ferma_prova()
        self._lascia_le_altre(lampadina)
        voluto = self._da_mostrare(lampadina)
        if isinstance(voluto, Situazione):
            if self.fotografia is None:
                self.fotografia = self._fotografa(lampadina)
            self._mostra(lampadina, voluto)
            self._scrivi_testo(voluto.nome, contesto)
            self._controlla_tenuta()
            return
        self._ferma_ritmo()
        self._ultima = None  # il conto delle correzioni riparte con il prossimo colore
        # una lampadina che manca si rimette quando torna (la fotografia resta)
        foto = self.fotografia
        if foto is not None and self._disponibile(foto[ATTR_ENTITY_ID]):
            self._ripristina()
        self._scrivi_testo(voluto, contesto)
        self._controlla_tenuta()

    @property
    def pausa(self) -> tuple[str, str] | None:
        """La pausa (lampadina, situazione), salvata nei dati di ripristino (10.3.1)."""
        return self._pausa

    @pausa.setter
    def pausa(self, valore: tuple[str, str] | None) -> None:
        self._pausa = valore

    # --- una lampadina, una VMC (10.3.1) ---------------------------------------------------

    def _segnali(self) -> list[SegnaleLuminoso]:
        return self.hass.data.setdefault(DATI_SEGNALI, [])

    def _tiene(self, lampadina: str) -> bool:
        """La lampadina è di questa VMC: la sta rimettendo com'era o (non per la VMC tolta,
        10.3.2) c'è il suo segnale (o la fotografia da rimettere), la sua pausa, la sua Prova
        o la sua fotografia in attesa (10.3.2)."""
        if self._rimettendo.get(lampadina, 0) > 0:
            return True
        return not self._lasciata and (
            (self.fotografia is not None and self.fotografia[ATTR_ENTITY_ID] == lampadina)
            or (self._pausa is not None and self._pausa[0] == lampadina)
            or (self._prova is not None and self._lampadina_prova == lampadina)
            or lampadina in self.in_attesa
        )

    def _altra_vmc(self, lampadina: str) -> SegnaleLuminoso | None:
        """L'altra VMC che tiene la lampadina, se c'è: la stessa lampadina scelta in più VMC
        è di quella che l'ha presa per prima, finché non la lascia. 10.3.3: anche dentro i
        gruppi (``coperte``): un gruppo e una sua lampadina, o due gruppi con una lampadina
        in comune, sono la stessa lampadina."""
        mie = coperte(self.hass, lampadina)
        return next(
            (
                altra
                for altra in self._segnali()
                if altra is not self and not mie.isdisjoint(altra._coperte_tenute())
            ),
            None,
        )

    def _coperte_tenute(self) -> set[str]:
        """10.3.3: le lampadine di questa VMC adesso (``_lampadine_tenute``) con, per i
        gruppi, tutto quello che c'è dentro (``coperte``), anche le lampadine della loro
        fotografia: valgono anche con il gruppo non disponibile o dopo un riavvio."""
        tenute: set[str] = set()
        for lampadina in self._lampadine_tenute():
            tenute |= coperte(self.hass, lampadina, self._membri_fotografati(lampadina))
        return tenute

    def _membri_fotografati(self, lampadina: str) -> list[str]:
        """10.3.3: le lampadine del gruppo ``lampadina`` nelle sue fotografie (del segnale,
        in attesa, della chiamata che lo rimette com'era)."""
        return [
            membro[ATTR_ENTITY_ID]
            for foto in (
                self.fotografia,
                self.in_attesa.get(lampadina),
                self._in_volo.get(lampadina),
            )
            if foto is not None and foto[ATTR_ENTITY_ID] == lampadina
            for membro in foto.get(MEMBRI, ())
        ]

    def _lampadine_tenute(self) -> set[str]:
        """Le lampadine di questa VMC adesso (``_tiene``)."""
        return {
            lampadina
            for lampadina in (
                self.fotografia[ATTR_ENTITY_ID] if self.fotografia else None,
                self._pausa[0] if self._pausa else None,
                self._lampadina_prova if self._prova is not None else None,
                *self.in_attesa,
                *self._rimettendo,
            )
            if lampadina is not None and self._tiene(lampadina)
        }

    @callback
    def _controlla_tenuta(self) -> None:
        """Per ogni lampadina che la VMC ha appena lasciato (10.3.2: tutte, prima solo
        l'ultima) le altre VMC che l'hanno scelta ricontrollano (una la prende). 10.3.3: tutto
        quello che non copre più (``_coperte_tenute``), anche le lampadine dei gruppi che
        erano solo nelle fotografie. La VMC tolta (``lascia``) esce dall'elenco dei segnali
        quando non ne tiene più nessuna."""
        self._tenute = self._lampadine_tenute()
        coperte_prima, self._coperte = self._coperte, self._coperte_tenute()
        if lasciate := coperte_prima - self._coperte:
            self._avvisa_le_altre(lasciate)
        if self._lasciata and not self._tenute:
            self._lasciata = False
            self._esci()

    @callback
    def _avvisa_le_altre(self, lasciate: set[str]) -> None:
        """Le altre VMC con una lampadina scelta che si accavalla con quelle lasciate
        (10.3.3: anche dentro i gruppi, ``coperte``, e le lampadine delle fotografie dei
        gruppi tenuti prima) ricontrollano."""
        for altra in self._segnali():
            if altra is not self and not lasciate.isdisjoint(
                coperte(self.hass, altra.valori[OGGETTO_LAMPADINA])
            ):
                self.hass.loop.call_soon(altra._valuta)

    @callback
    def _lascia_le_altre(self, lampadina: str) -> None:
        """Una lampadina che non è più quella scelta torna com'era. 10.3.2: se non è
        disponibile (Home Assistant salterebbe la chiamata e la fotografia andrebbe persa) la
        sua fotografia resta in attesa e la lampadina torna com'era appena torna
        disponibile; scelta di nuovo, la sua fotografia in attesa torna la fotografia del
        segnale. 10.3.3: con il segnale in corso sulla lampadina scelta, le lampadine che
        sono anche sue (dentro i gruppi, ``coperte``) restano in attesa fino alla fine del
        segnale (prima la lampadina tornava com'era mentre mostrava il segnale)."""
        if self.fotografia is not None and self.fotografia[ATTR_ENTITY_ID] != lampadina:
            self._ferma_ritmo()
            self.in_attesa[self.fotografia[ATTR_ENTITY_ID]] = self.fotografia
            self.fotografia = None
        if self.fotografia is None and lampadina in self.in_attesa:
            self.fotografia = self.in_attesa.pop(lampadina)
        occupate = (
            coperte(self.hass, lampadina, self._membri_fotografati(lampadina))
            if self.fotografia is not None
            else set()
        )
        for altra in [altra for altra, foto in self.in_attesa.items() if self._pronta(foto)]:
            if (foto := self._libera(self.in_attesa.pop(altra), occupate)) is not None:
                self._rimetti(foto)

    def _pronta(self, foto: Fotografia) -> bool:
        """La lampadina della fotografia in attesa si può rimettere com'era: è disponibile o
        (10.3.3) è un gruppo con una sua lampadina disponibile (anche un gruppo eliminato:
        ogni lampadina torna com'era da sola; prima la fotografia restava in attesa per
        sempre e le sue lampadine restavano di questa VMC)."""
        return self._disponibile(foto[ATTR_ENTITY_ID]) or any(
            self._disponibile(membro[ATTR_ENTITY_ID]) for membro in foto.get(MEMBRI, ())
        )

    @callback
    def _libera(self, foto: Fotografia, occupate: set[str]) -> Fotografia | None:
        """10.3.3: la parte della fotografia in attesa ``foto`` da rimettere com'era subito,
        senza le lampadine ``occupate`` dal segnale in corso, che entrano nella fotografia
        del segnale (``_unisci``); None se non resta nulla."""
        if foto[ATTR_ENTITY_ID] in occupate:
            self._unisci(foto)
            return None
        membri = foto.get(MEMBRI)
        if membri is None:
            if occupate.isdisjoint(coperte(self.hass, foto[ATTR_ENTITY_ID])):
                return foto
            # un gruppo senza le fotografie delle sue lampadine (salvato da una versione
            # prima della 10.3.3): tutto in attesa fino alla fine del segnale
            self.in_attesa.setdefault(foto[ATTR_ENTITY_ID], foto)
            return None
        if occupate.isdisjoint(membro[ATTR_ENTITY_ID] for membro in membri):
            return foto
        libere = []
        for membro in membri:
            if membro[ATTR_ENTITY_ID] in occupate:
                self._unisci(membro)
            else:
                libere.append(membro)
        return {**foto, MEMBRI: libere} if libere else None

    @callback
    def _unisci(self, foto: Fotografia) -> None:
        """10.3.3: la fotografia in attesa ``foto`` di una lampadina coperta dal segnale in
        corso entra nella fotografia del segnale al posto di quella presa dopo (è com'era
        prima di tutto): alla fine torna com'era con le altre, e con la pausa o Invio su OFF
        vale come il resto del segnale (prima restava in attesa e, con il gruppo spento a
        mano, la lampadina si riaccendeva). Resta in attesa se non si può (un gruppo
        fotografato prima della 10.3.3)."""
        attuale = self.fotografia
        assert attuale is not None
        lampadina, membri = foto[ATTR_ENTITY_ID], foto.get(MEMBRI)
        if lampadina == attuale[ATTR_ENTITY_ID] and (membri is None or MEMBRI not in attuale):
            self.fotografia = foto
            return
        if membri is not None:  # un gruppo: lampadina per lampadina
            for membro in membri:
                self._unisci(membro)
            return
        dentro = attuale.get(MEMBRI)
        if dentro is not None and (
            lampadina in foglie(self.hass, attuale[ATTR_ENTITY_ID])
            or any(membro[ATTR_ENTITY_ID] == lampadina for membro in dentro)
        ):
            self.fotografia = {
                **attuale,
                MEMBRI: [m for m in dentro if m[ATTR_ENTITY_ID] != lampadina] + [foto],
            }
            return
        self.in_attesa.setdefault(lampadina, foto)

    @callback
    def _scrivi_testo(self, testo: str, contesto: Context | None = None) -> None:
        self.testo = testo
        self._avvisa_entita(contesto)

    @callback
    def _mostra(self, lampadina: str, situazione: Situazione) -> None:
        """Colore e ritmo della situazione (solo se sono cambiati, o è cambiata la
        luminosità): il ritmo di prima si ferma."""
        alta = luminosita_alta(self.valori[OGGETTO_LUMINOSITA])
        if (lampadina, situazione, alta) == self._mostrata:
            return
        correzioni = self._correzioni
        self._ferma_ritmo()
        self._mostrata = (lampadina, situazione, alta)
        # una correzione (o un nuovo tentativo) rimanda lo stesso colore: il conto resta
        self._correzioni = correzioni if (lampadina, situazione, alta) == self._ultima else 0
        self._ultima = (lampadina, situazione, alta)
        if situazione.ritmo == FISSO:
            self._accendi(lampadina, situazione.colore, alta)
            return
        self._ritmo = self.hass.async_create_background_task(
            self._ripeti(lampadina, situazione, alta),
            f"vmc_{self.nome}_segnale_luminoso_ritmo",
            eager_start=False,
        )

    async def _ripeti(self, lampadina: str, situazione: Situazione, alta: int) -> None:
        """Respiro (con la transizione lenta) e lampeggio: punto alto, punto basso, ogni
        mezzo periodo, finché il task non si cancella. 10.3.3: un battito parte solo se la
        chiamata del battito di prima ha già avuto la risposta della lampadina; se no
        salta (prima, con una lampadina lenta o che non risponde, le chiamate si
        accumulavano senza limite, e quando la lampadina tornava a rispondere arrivavano
        tutte insieme, vecchie)."""
        bassa = luminosita_bassa(alta)
        meta = PERIODO[situazione.ritmo] / 2
        transizione = meta if situazione.ritmo == RESPIRO else None
        battito: asyncio.Task[None] | None = None
        while True:
            for luminosita in (alta, bassa):
                if battito is None or battito.done():
                    battito = self._accendi(
                        lampadina, situazione.colore, luminosita, transizione
                    )
                await asyncio.sleep(meta)

    @callback
    def _ferma_ritmo(self) -> None:
        if self._ritmo is not None:
            self._ritmo.cancel()
            self._ritmo = None
        self._mostrata = None

    @callback
    def _ripristina(self) -> None:
        """La lampadina torna com'era nella fotografia, che si cancella (se la chiamata non
        riesce la fotografia torna, ``_non_riuscita``)."""
        assert self.fotografia is not None
        self._ferma_ritmo()
        foto, self.fotografia = self.fotografia, None
        self._rimetti(foto)

    def _fotografa(self, lampadina: str) -> Fotografia:
        """La lampadina com'è adesso o, se una chiamata la sta rimettendo com'era (10.3.2),
        com'era: prima la fotografia nuova prendeva il colore del segnale appena finito
        (un'allerta che finisce e un'altra che parte nello stesso istante) e alla fine la
        lampadina restava di quel colore. 10.3.3: anche una lampadina che una chiamata sta
        rimettendo com'era come lampadina di un gruppo (scelta una lampadina del gruppo
        lasciato, o un gruppo con dentro la lampadina lasciata); la fotografia di un gruppo
        ha quella di ogni sua lampadina (``MEMBRI``), ognuna presa allo stesso modo. Una
        lampadina del gruppo non disponibile non si fotografa (non si sa com'era): si
        fotografa quando torna, durante il segnale (``_luce_cambiata``)."""
        if (foto := self._in_volo_di(lampadina)) is not None:
            return foto
        if not (dentro := foglie(self.hass, lampadina)):
            return fotografia(lampadina, self.hass.states.get(lampadina))
        membri: list[Fotografia] = []
        for foglia in dentro:
            if (della_foglia := self._in_volo_di(foglia)) is None:
                stato = self.hass.states.get(foglia)
                if stato is None or stato.state in (STATE_UNAVAILABLE, STATE_UNKNOWN):
                    continue
                della_foglia = fotografia(foglia, stato)
            membri.append(della_foglia)
        return fotografia(lampadina, self.hass.states.get(lampadina), membri)

    def _in_volo_di(self, lampadina: str) -> Fotografia | None:
        """La fotografia della chiamata che sta rimettendo com'era la lampadina, da sola o
        (10.3.3) come lampadina di un gruppo; None se non c'è."""
        return self._in_volo.get(lampadina) or next(
            (
                membro
                for foto in self._in_volo.values()
                for membro in foto.get(MEMBRI, ())
                if membro[ATTR_ENTITY_ID] == lampadina
            ),
            None,
        )

    @callback
    def _rimetti(self, foto: Fotografia) -> None:
        """La chiamata che rimette la lampadina della fotografia ``foto`` com'era: fino alla
        sua fine (più ``RILASCIO_SECONDI``) la lampadina è ancora di questa VMC. 10.3.3: per
        un gruppo una chiamata per ogni sua lampadina, ognuna come era lei (prima il gruppo
        intero tornava acceso con il colore medio, anche le lampadine che erano spente); una
        lampadina del gruppo non disponibile resta in attesa (``in_attesa``)."""
        lampadina = foto[ATTR_ENTITY_ID]
        if (membri := foto.get(MEMBRI)) is not None:
            pronte = [m for m in membri if self._disponibile(m[ATTR_ENTITY_ID])]
            for membro in membri:
                if not self._disponibile(membro[ATTR_ENTITY_ID]):
                    self.in_attesa.setdefault(membro[ATTR_ENTITY_ID], membro)
            if not pronte:
                return
            foto = {**foto, MEMBRI: pronte}
            chiamate = [ripristino(membro) for membro in pronte]
        else:
            chiamate = [ripristino(foto)]
        self._rimettendo[lampadina] = self._rimettendo.get(lampadina, 0) + 1
        self._in_volo[lampadina] = foto
        self._luci(chiamate, foto)

    @callback
    def _accendi(
        self,
        lampadina: str,
        colore: tuple[int, int, int],
        luminosita: int,
        transizione: float | None = None,
    ) -> asyncio.Task[None]:
        dati: dict[str, Any] = {
            ATTR_ENTITY_ID: lampadina,
            ATTR_RGB_COLOR: list(colore),
            ATTR_BRIGHTNESS_PCT: luminosita,
        }
        if transizione is not None:
            dati[ATTR_TRANSITION] = transizione
        if (stato := self.hass.states.get(lampadina)) is not None and stato.attributes.get(
            ATTR_EFFECT
        ) not in (None, EFFECT_OFF) and EFFECT_OFF in (
            stato.attributes.get(ATTR_EFFECT_LIST) or ()
        ):
            # 10.3.1: un effetto in corso (per esempio un arcobaleno) coprirebbe il colore
            # del segnale: si spegne (la fotografia lo rimette alla fine)
            dati[ATTR_EFFECT] = EFFECT_OFF
        return self._luce("turn_on", dati)

    @callback
    def _luce(
        self, servizio: str, dati: dict[str, Any], foto: Fotografia | None = None
    ) -> asyncio.Task[None]:
        """Una chiamata alla lampadina, con un Context suo (i cambi che ne vengono sono
        del segnale). Parte al prossimo giro del ciclo degli eventi, nell'ordine: i cambi
        della lampadina arrivano dopo che il motore ha finito di decidere. ``foto``: la
        fotografia che la chiamata rimette. Restituisce il task della chiamata."""
        return self._luci([(servizio, dati)], foto)

    @callback
    def _luci(
        self, chiamate: list[tuple[str, dict[str, Any]]], foto: Fotografia | None = None
    ) -> asyncio.Task[None]:
        """Come ``_luce``, per una o più chiamate insieme (10.3.3: quelle che rimettono
        com'erano le lampadine di un gruppo), ognuna con un Context suo."""
        con_contesto = [(servizio, dati, Context()) for servizio, dati in chiamate]
        self._nostri.extend(contesto.id for _servizio, _dati, contesto in con_contesto)
        return self.hass.async_create_task(
            self._chiama(con_contesto, foto), eager_start=False
        )

    async def _chiama(
        self,
        chiamate: list[tuple[str, dict[str, Any], Context]],
        foto: Fotografia | None = None,
    ) -> None:
        """In un task suo (il ritmo resta puntuale), aspettando la risposta della lampadina
        (10.3.1: ``blocking``, così una lampadina che non risponde si vede e si riprova); un
        errore si annota una volta sola per lampadina e servizio. 10.3.2: qualsiasi errore
        (non solo HomeAssistantError e dati non validi: anche TimeoutError, ConnectionError
        di un'integrazione), così il nuovo tentativo e la fine della chiamata che rimette la
        lampadina (``_rilascia``) ci sono sempre. 10.3.3: più chiamate (le lampadine di un
        gruppo) partono tutte subito, nell'ordine, prima delle chiamate decise dopo (così
        una lampadina rimessa com'era e subito dopo di nuovo nel segnale mostra il segnale);
        una sola non riuscita vale per tutte (la fotografia intera si rimette di nuovo)."""
        servizio, dati, contesto = chiamate[0]
        lampadina = foto[ATTR_ENTITY_ID] if foto is not None else dati[ATTR_ENTITY_ID]
        if len(chiamate) == 1:
            esiti = [await self._una_chiamata(servizio, dati, contesto)]
        else:
            esiti = await asyncio.gather(
                *(
                    self.hass.async_create_task(
                        self._una_chiamata(servizio, dati, contesto), eager_start=True
                    )
                    for servizio, dati, contesto in chiamate
                )
            )
        if not all(esiti):
            if foto is not None:
                self._in_volo.pop(lampadina, None)
            self._non_riuscita(dati, foto)
            if foto is not None:
                self._rilascia(lampadina)
            return
        if foto is None:
            return
        self._in_volo.pop(lampadina, None)
        if not (self._avviato or self._lasciata):
            self._rilascia(lampadina)  # la VMC si è fermata: la lascia subito
            return
        # rimessa com'era: ancora di questa VMC per RILASCIO_SECONDI
        annulla: CALLBACK_TYPE | None = None

        @callback
        def dopo(_adesso: dt.datetime) -> None:
            self._rilasci.discard(annulla)
            self._rilascia(lampadina)

        annulla = async_call_later(self.hass, RILASCIO_SECONDI, dopo)
        self._rilasci.add(annulla)

    async def _una_chiamata(
        self, servizio: str, dati: dict[str, Any], contesto: Context
    ) -> bool:
        """Una chiamata alla lampadina (``_chiama``): True se è riuscita."""
        try:
            await self.hass.services.async_call(
                DOMINIO_LUCE, servizio, dati, blocking=True, context=contesto
            )
        except Exception as err:  # noqa: BLE001 - qualsiasi errore della lampadina si riprova
            chiave = (servizio, dati[ATTR_ENTITY_ID])
            if chiave not in self._avvisi:
                self._avvisi.add(chiave)
                _LOGGER.warning(
                    "VMC %s: Segnale Luminoso, light.%s su %s non riuscito: %s (%s)",
                    self.nome,
                    servizio,
                    dati[ATTR_ENTITY_ID],
                    err,
                    type(err).__name__,
                )
            return False
        return True

    @callback
    def _non_riuscita(self, dati: dict[str, Any], foto: Fotografia | None) -> None:
        """10.3.1: una chiamata non riuscita (la lampadina non risponde, per esempio appena
        tornata la corrente dopo un Black-Out) si ripete dopo ``RIPROVA_SECONDI``, finché
        riesce: il colore fisso ancora da mostrare si rimanda, la lampadina da rimettere
        com'era riprende la sua fotografia (se il segnale non è già ripartito; 10.3.2: una
        lampadina non più scelta in attesa, ``in_attesa``). Il ritmo di respiro e lampeggio
        non serve: le sue chiamate si ripetono da sole."""
        mostrata = self._mostrata
        if foto is not None:
            if foto[ATTR_ENTITY_ID] != self.valori[OGGETTO_LAMPADINA]:
                # 10.3.2: una lampadina non più scelta: la sua fotografia resta in attesa
                # (prima, con il segnale già su un'altra lampadina, si perdeva)
                self.in_attesa.setdefault(foto[ATTR_ENTITY_ID], foto)
            elif self.fotografia is not None or mostrata is not None:
                return
            else:
                self.fotografia = foto
        elif (
            mostrata is None
            or mostrata[0] != dati[ATTR_ENTITY_ID]
            or mostrata[1].ritmo != FISSO
            or dati.get(ATTR_RGB_COLOR) != list(mostrata[1].colore)
            or dati.get(ATTR_BRIGHTNESS_PCT) != mostrata[2]
        ):
            return
        else:
            self._mostrata = None
        if self._riprova is None and self._avviato:
            self._riprova = async_call_later(self.hass, RIPROVA_SECONDI, self._riprova_ora)

    @callback
    def _rilascia(self, lampadina: str) -> None:
        """Finita una chiamata che rimette la lampadina com'era (o non riuscita: la
        fotografia è tornata, ``_non_riuscita``)."""
        rimaste = self._rimettendo.get(lampadina, 0) - 1
        if rimaste > 0:
            self._rimettendo[lampadina] = rimaste
        else:
            self._rimettendo.pop(lampadina, None)
        self._controlla_tenuta()

    @callback
    def _riprova_ora(self, _adesso: dt.datetime) -> None:
        self._riprova = None
        self._valuta()

    @callback
    def _annulla_riprova(self) -> None:
        if self._riprova is not None:
            self._riprova()
            self._riprova = None

    # --- prova -----------------------------------------------------------------------------

    @callback
    def prova(self, contesto: Context | None = None) -> None:
        """Con una lampadina scelta e disponibile le 8 situazioni in ordine, anche con Invio
        spento o fuori fascia; poi il segnale normale o la lampadina com'era."""
        lampadina = self.valori[OGGETTO_LAMPADINA]
        if (
            lampadina == AGGIORNA_ELENCO
            or not self._disponibile(lampadina)
            or self._altra_vmc(lampadina) is not None
        ):
            return
        self._ferma_prova()
        self._lascia_le_altre(lampadina)
        if self.fotografia is None:
            self.fotografia = self._fotografa(lampadina)
        self._lampadina_prova = lampadina
        self._prova = self.hass.async_create_background_task(
            self._esegui_prova(lampadina),
            f"vmc_{self.nome}_segnale_luminoso_prova",
            eager_start=False,
        )
        self._scrivi_testo(PROVA_IN_CORSO, contesto)

    async def _esegui_prova(self, lampadina: str) -> None:
        for situazione in SITUAZIONI.values():
            self._mostra(lampadina, situazione)
            await asyncio.sleep(PROVA_SECONDI)
        self._prova = None
        self._valuta()

    @callback
    def _ferma_prova(self) -> None:
        if self._prova is not None:
            self._prova.cancel()
            self._prova = None

    # --- esclusività delle finestre --------------------------------------------------------

    async def _esclusivita(self, entity_id: str, nuovo: State | None) -> None:
        """Come l'automazione «Esclusività Finestre Opzioni» (in coda, regola b42): la
        Finestra Segnale Luminoso aperta chiude le finestre di Opzioni aperte prima di lei;
        una di loro aperta, o il pannello Opzioni aperto, chiude la finestra se aperta
        prima; il pannello chiuso la chiude sempre. Un evento vecchio (la finestra già
        cambiata di nuovo) non fa nulla."""
        async with self._coda:
            if nuovo is None or self._stato(entity_id) != nuovo.state:
                return
            if entity_id == self._finestra:
                if nuovo.state == STATE_ON:
                    await self._chiudi_opzioni(nuovo)
                return
            mia = self.hass.states.get(self._finestra)
            if mia is None or mia.state != STATE_ON:
                return
            if (nuovo.state == STATE_ON and mia.last_changed <= nuovo.last_changed) or (
                entity_id == self._pannello and nuovo.state == STATE_OFF
            ):
                self.imposta({OGGETTO_FINESTRA: False})

    async def _chiudi_opzioni(self, finestra: State) -> None:
        aperte = [
            entity_id
            for entity_id in self._finestre
            if (stato := self.hass.states.get(entity_id)) is not None
            and stato.state == STATE_ON
            and stato.last_changed <= finestra.last_changed
        ]
        if aperte:
            await self.scrittura.chiama(
                "input_boolean.turn_off", None, Context(), {ATTR_ENTITY_ID: aperte}
            )


# --- le entità -----------------------------------------------------------------------------


class _ImpostazioneSegnale(RestoreEntity):
    """Parte comune delle entità del segnale: identità dalla specifica, valore nel motore,
    stato riscritto solo quando cambia."""

    _attr_should_poll = False

    def __init__(
        self,
        segnale: SegnaleLuminoso,
        dominio: str,
        oggetto: str,
        nome: str,
        icona: str | None = None,
    ) -> None:
        """L'entità ``<dominio>.vmc_‹nome›_<oggetto>`` del segnale ``segnale``."""
        self.segnale = segnale
        self._oggetto = oggetto
        self.entity_id = entity_id(dominio, oggetto, segnale.nome)
        self._attr_unique_id = f"vmc_{segnale.nome}_{oggetto}"
        self._attr_name = nome_visibile(nome, segnale.nome)
        self._attr_icon = icona
        self._scritto: Any = None

    def _impronta(self) -> Any:
        return self.segnale.valori.get(self._oggetto)

    def _dal_testo(self, testo: str) -> Any: ...  # ogni impostazione la sua regola

    async def _valore_salvato(self) -> Any:
        """Il valore di prima del riavvio (None: quello predefinito)."""
        stato = await self.async_get_last_state()
        return None if stato is None else self._dal_testo(stato.state)

    async def async_added_to_hass(self) -> None:
        """Riprende il valore salvato e segue i cambi del motore."""
        await super().async_added_to_hass()
        if (valore := await self._valore_salvato()) is not None:
            self.segnale.valori[self._oggetto] = valore
        self.async_on_remove(self.segnale.ascolta(self._aggiorna))
        # Home Assistant scrive lo stato subito dopo
        self._scritto = self._impronta()

    @callback
    def _aggiorna(self, contesto: Context | None = None) -> None:
        if (impronta := self._impronta()) != self._scritto:
            self._scritto = impronta
            if contesto is not None:
                self.async_set_context(contesto)
            self.async_write_ha_state()

    @callback
    def _imposta(self, valore: Any) -> None:
        """Il valore scelto dall'utente, con il contesto della sua chiamata."""
        self.segnale.imposta({self._oggetto: valore}, self._context)


class InterruttoreSegnale(_ImpostazioneSegnale, SwitchEntity):
    """«Finestra Segnale Luminoso» e «Invio Segnale Luminoso»: spenti di partenza."""

    def __init__(
        self, segnale: SegnaleLuminoso, oggetto: str, nome: str, icona: str
    ) -> None:
        """L'interruttore ``oggetto``."""
        super().__init__(segnale, "switch", oggetto, nome, icona)

    def _dal_testo(self, testo: str) -> bool:
        return testo == STATE_ON

    @property
    def is_on(self) -> bool:
        """Acceso o spento, nel motore."""
        return bool(self.segnale.valori[self._oggetto])

    async def async_turn_on(self, **kwargs: Any) -> None:
        """Accende."""
        self._imposta(True)

    async def async_turn_off(self, **kwargs: Any) -> None:
        """Spegne."""
        self._imposta(False)


class SceltaLampadina(_ImpostazioneSegnale, SelectEntity):
    """«Seleziona Lampadina Segnale Luminoso»: «Aggiorna Elenco Lampadine» e le lampadine a
    colori, aggiornate da sole; la scelta resta fra le opzioni anche se la sua lampadina
    manca per un momento."""

    def __init__(self, segnale: SegnaleLuminoso) -> None:
        """La scelta della lampadina del segnale."""
        super().__init__(
            segnale, "select", OGGETTO_LAMPADINA, NOME_LAMPADINA, ICONA_LAMPADINA
        )

    def _dal_testo(self, testo: str) -> str | None:
        return testo if testo.startswith(f"{DOMINIO_LUCE}.") else None

    def _impronta(self) -> tuple[tuple[str, ...], str]:
        return tuple(self.options), self.current_option

    @property
    def options(self) -> list[str]:
        """«Aggiorna Elenco Lampadine» e le lampadine a colori."""
        return self.segnale.opzioni_lampadina()

    @property
    def current_option(self) -> str:
        """La lampadina scelta o «Aggiorna Elenco Lampadine»."""
        return str(self.segnale.valori[OGGETTO_LAMPADINA])

    async def async_select_option(self, option: str) -> None:
        """La lampadina scelta (Home Assistant controlla che sia fra le opzioni)."""
        self._imposta(option)


class SceltaStati(_ImpostazioneSegnale, SelectEntity):
    """«Segnale Luminoso - Stati Segnalati»: «Tutti gli Stati» o «Solo Allerte»."""

    _attr_options = list(OPZIONI_STATI)

    def __init__(self, segnale: SegnaleLuminoso) -> None:
        """La scelta degli stati segnalati."""
        super().__init__(segnale, "select", OGGETTO_STATI, NOME_STATI, ICONA_STATI)

    def _dal_testo(self, testo: str) -> str | None:
        return testo if testo in OPZIONI_STATI else None

    @property
    def current_option(self) -> str:
        """Gli stati scelti."""
        return str(self.segnale.valori[OGGETTO_STATI])

    async def async_select_option(self, option: str) -> None:
        """Gli stati scelti dall'utente."""
        self._imposta(option)


class LuminositaSegnale(_ImpostazioneSegnale, RestoreNumber):
    """«Luminosità Lampadina»: 5-100 %, passo 5, cursore."""

    _attr_native_min_value = LUMINOSITA_MIN
    _attr_native_max_value = LUMINOSITA_MAX
    _attr_native_step = LUMINOSITA_PASSO
    _attr_mode = NumberMode.SLIDER
    _attr_native_unit_of_measurement = PERCENTAGE

    def __init__(self, segnale: SegnaleLuminoso) -> None:
        """La luminosità del segnale."""
        super().__init__(
            segnale, "number", OGGETTO_LUMINOSITA, NOME_LUMINOSITA, ICONA_LUMINOSITA
        )

    async def _valore_salvato(self) -> float | None:
        dati = await self.async_get_last_number_data()
        valore = None if dati is None else dati.native_value
        if valore is None or not LUMINOSITA_MIN <= valore <= LUMINOSITA_MAX:
            return None
        return float(valore)

    @property
    def native_value(self) -> float:
        """La luminosità (%)."""
        return float(self.segnale.valori[OGGETTO_LUMINOSITA])

    async def async_set_native_value(self, value: float) -> None:
        """La luminosità scelta dall'utente."""
        self._imposta(float(value))


class OraSegnale(_ImpostazioneSegnale, TimeEntity):
    """«Segnale Luminoso - Ora Inizio» e «Ora Fine»."""

    def __init__(self, segnale: SegnaleLuminoso, oggetto: str, nome: str) -> None:
        """L'ora ``oggetto``."""
        super().__init__(segnale, "time", oggetto, nome)

    def _dal_testo(self, testo: str) -> dt.time | None:
        return dt_util.parse_time(testo)

    @property
    def native_value(self) -> dt.time:
        """L'ora, nel motore."""
        ora: dt.time = self.segnale.valori[self._oggetto]
        return ora

    async def async_set_value(self, value: dt.time) -> None:
        """L'ora scelta dall'utente."""
        self._imposta(value)


@dataclass
class DatiSegnale(ExtraStoredData):
    """La fotografia della lampadina (None: nessuna lampadina da rimettere), dalla 10.3.1 la
    pausa (lampadina spenta a mano: lampadina e situazione) e dalla 10.3.2 le fotografie in
    attesa (lampadine lasciate mentre non erano disponibili)."""

    fotografia: Fotografia | None
    pausa: tuple[str, str] | None = None
    in_attesa: list[Fotografia] = field(default_factory=list)

    def as_dict(self) -> dict[str, Any]:
        """Per l'archivio degli stati da ripristinare."""
        return {
            "fotografia": self.fotografia,
            "pausa": list(self.pausa) if self.pausa is not None else None,
            "in_attesa": list(self.in_attesa),
        }


def pausa_valida(dati: Any) -> tuple[str, str] | None:
    """La pausa ripresa dopo un riavvio: [lampadina, situazione], o None."""
    if (
        isinstance(dati, list | tuple)
        and len(dati) == 2
        and isinstance(dati[0], str)
        and dati[0].startswith(f"{DOMINIO_LUCE}.")
        and dati[1] in SITUAZIONI
    ):
        return (dati[0], dati[1])
    return None


class SensoreSegnale(SensorEntity, RestoreEntity):
    """«Segnale Luminoso in Corso»: che cosa sta facendo la lampadina. Nei suoi dati di
    ripristino c'è la fotografia della lampadina (con la pausa e, dalla 10.3.2, le fotografie
    in attesa), che sopravvive a un riavvio."""

    _attr_should_poll = False

    def __init__(self, segnale: SegnaleLuminoso) -> None:
        """Il sensore del segnale ``segnale``."""
        self.segnale = segnale
        self.entity_id = entity_id("sensor", OGGETTO_IN_CORSO, segnale.nome)
        self._attr_unique_id = f"vmc_{segnale.nome}_{OGGETTO_IN_CORSO}"
        self._attr_name = NOME_IN_CORSO
        self._attr_icon = ICONA_IN_CORSO
        self._scritto: str | None = None

    @property
    def native_value(self) -> str:
        """Il testo del motore."""
        return self.segnale.testo

    @property
    def extra_restore_state_data(self) -> DatiSegnale:
        """La fotografia della lampadina, la pausa e le fotografie in attesa."""
        return DatiSegnale(
            self.segnale.fotografia,
            self.segnale.pausa,
            list(self.segnale.in_attesa.values()),
        )

    async def async_added_to_hass(self) -> None:
        """Riprende la fotografia salvata e segue il motore."""
        await super().async_added_to_hass()
        if (dati := await self.async_get_last_extra_data()) is not None:
            salvati = dati.as_dict()
            self.segnale.fotografia = fotografia_valida(salvati.get("fotografia"))
            self.segnale.pausa = pausa_valida(salvati.get("pausa"))
            self.segnale.in_attesa = fotografie_valide(salvati.get("in_attesa"))
        self.async_on_remove(self.segnale.ascolta(self._aggiorna))
        self._scritto = self.segnale.testo

    @callback
    def _aggiorna(self, contesto: Context | None = None) -> None:
        if self.segnale.testo != self._scritto:
            self._scritto = self.segnale.testo
            if contesto is not None:
                self.async_set_context(contesto)
            self.async_write_ha_state()


class PulsanteSegnale(ButtonEntity):
    """«Prova Segnale Luminoso» e «Profilo Segnale Luminoso»."""

    _attr_should_poll = False

    def __init__(
        self,
        segnale: SegnaleLuminoso,
        oggetto: str,
        nome: str,
        azione: Callable[[Context | None], None],
    ) -> None:
        """Il pulsante ``oggetto``, che chiama ``azione``."""
        self._azione = azione
        self.entity_id = entity_id("button", oggetto, segnale.nome)
        self._attr_unique_id = f"vmc_{segnale.nome}_{oggetto}"
        self._attr_name = nome_visibile(nome, segnale.nome)
        self._attr_icon = ICONA_PULSANTE

    async def async_press(self) -> None:
        """L'azione, con il contesto della pressione."""
        self._azione(self._context)
