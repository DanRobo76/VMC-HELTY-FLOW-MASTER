"""Il Segnale Luminoso (10.3, corretto nella 10.3.1, nella 10.3.2, nella 10.3.3, nella 10.3.7 e nella 10.3.10; viola con la VMC OFF-Line dalla 10.3.5; dalla 10.3.9 l'elenco delle lampadine senza quelle scelte in altre VMC): una lampadina smart a colori mostra lo stato della VMC.

Il colore è quello della gif di intestazione della scheda per la stessa situazione (stessa
regola: il sensore «Stato LED Interfaccia», ``sensor.vmc_‹nome›_stato_led_interfaccia``, la
velocità letta per l'interfaccia e, dalla 10.3.2, lo Status VMC e, con la VMC di nuovo
ON-Line dopo un Black-Out, le 8 spie velocità del ripristino della velocità in uso prima del
Black-Out; dalla 10.3.7 anche la spia «Comando non eseguito all'interno del Calendario» con la
VMC ON-Line), il ritmo è quello del LED della gif: fisso con la VMC in funzione, «respiro» o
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
  «Aggiorna Elenco Lampadine» e gli entity_id delle sole lampadine a colori; dalla 10.3.9
  (richiesta del proprietario) senza quelle che hanno qualcosa in comune con la lampadina
  scelta in un'altra VMC (``SegnaleLuminoso.opzioni_lampadina``);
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
  degli effetti di ``SITUAZIONI``; dalla 10.3.7 durante la Prova «Prova in corso · » e il nome
  del passo, ``passo_prova``);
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
  una lampadina lenta o che non risponde le chiamate non si accumulano più). Dalla 10.3.7,
  per un gruppo di lampadine, il colore fisso e ogni battito vanno a ogni sua lampadina
  (``_bersagli``), ognuna con il suo «battito finito»: una lampadina lenta o che non
  risponde non rallenta e non ferma le altre (prima un battito era una chiamata al gruppo).
  Dalla 10.3.11 (audit della 10.3.9) un cambio della lampadina è del segnale solo se va
  d'accordo con quello che una sua chiamata ha mandato o con una chiamata ancora in corso
  (``Chiamata``, ``_nostro``: prima bastava il Context, che Home Assistant mette anche sullo
  stato scritto dalla lampadina fino a 5 s dopo la chiamata, per esempio spenta dalla sua
  app); una lampadina lenta riceve il punto di adesso appena risponde (alterna più piano);
  a un gruppo di un'integrazione (Hue, ZHA, MQTT) colore fisso e battiti vanno con un solo
  comando, lampadina per lampadina solo con una sua lampadina spenta a mano (``_comandi``).
- Fotografia: quando il segnale parte la lampadina si fotografa (acceso/spento, luminosità,
  modo e colore del modo, effetto) e quando finisce (fine fascia, «Solo Allerte» senza
  allerta, fine della Prova, altra lampadina) si rimette com'era. Dalla 10.3.1 Invio su OFF
  (anche dal Panic Button; dalla 10.3.12 il Panic Button anche durante la Prova con Invio
  già spento) la spegne: la fotografia diventa «spenta». La fotografia sta nei
  dati di ripristino del sensore «Segnale Luminoso in Corso» e sopravvive a un riavvio.
  Dalla 10.3.2 un segnale che riparte mentre la lampadina si sta rimettendo com'era usa la
  fotografia di quella chiamata (``_fotografa``); la fotografia di una lampadina lasciata
  mentre non è disponibile (scelta un'altra lampadina) resta in attesa (``in_attesa``,
  anche nei dati di ripristino) e la lampadina torna com'era appena torna disponibile; una
  lampadina rinominata nel registro delle entità resta scelta, con la sua fotografia e la
  sua pausa. Dalla 10.3.3 la fotografia di un gruppo di lampadine ha anche quella di ogni sua
  lampadina (``MEMBRI``, anche dei gruppi dentro il gruppo) e alla fine ogni lampadina torna
  com'era lei (prima tutto il gruppo tornava acceso con il colore medio: si accendevano anche
  le lampadine che erano spente). Dalla 10.3.7 una lampadina aggiunta al gruppo durante il
  segnale entra nella fotografia (``_completa``) e alla fine torna com'era; con il gruppo
  eliminato durante il segnale le sue lampadine tornano com'erano (``_eliminato``); Invio su OFF
  spegne il gruppo lampadina per lampadina (anche quella senza corrente, appena torna). Dalla
  10.3.10 (richiesta del proprietario) una lampadina tolta dal gruppo durante il segnale (anche
  da un gruppo dentro il gruppo, o a Home Assistant spento) torna subito com'era ed esce dalla
  fotografia (``_gruppo_cambiato``: prima restava del colore del segnale fino alla fine, e
  fino ad allora della VMC); con il colore fisso una lampadina aggiunta lo riceve subito
  (prima, con un gruppo di un'integrazione, solo al prossimo cambio di situazione). Dalla
  10.3.11 la fotografia di un gruppo ancora vuoto ha ``MEMBRI`` vuoto (alla fine ogni
  lampadina entrata torna com'era) e un gruppo di un'integrazione con lampadine disattivate
  in Home Assistant torna prima tutto com'era, poi ogni lampadina (``_rimetti``). Dalla
  10.3.16 (verifica della Prova del 24-12-2026: un bridge Hue ha riacceso una lampadina viola
  al 6 % 4 s dopo averla spenta) ogni chiamata alla lampadina parte dopo quelle del segnale
  ancora in corso alla stessa lampadina (``_luce``: un battito in volo non arriva più dopo la
  chiamata che la rimette com'era) e per ``VIGILANZA_SECONDI`` dopo la chiamata che la rimette
  com'era (o la spegne) la lampadina che torna a un colore mandato dal segnale si rimette
  com'era di nuovo, al massimo ``CORREZIONI_MAX`` volte (``_vigilata``).
- Pausa: la lampadina spenta da altri mentre era accesa ferma il segnale senza rimetterla
  com'era, fino al prossimo cambio di situazione (o di interruttore, lampadina, fascia
  oraria). Dalla 10.3.1 una lampadina che torna (da non disponibile o sconosciuta, per
  esempio dopo un Black-Out) non è spenta a mano anche se torna spenta. Dalla 10.3.7
  (decisione del proprietario «Resta spenta, le altre vanno»), in un gruppo, una lampadina
  spenta da altri resta spenta fino alla fine del segnale (``SPENTE``, anche nei dati di
  ripristino) e alla fine resta come l'ha lasciata chi l'ha spenta; le altre continuano e
  tornano com'erano. Spente tutte le lampadine del gruppo (o il gruppo) è la pausa di prima;
  vale anche per un gruppo «Tutte le entità» (spento appena se ne spegne una). Dalla 10.3.11
  una lampadina spenta a mano che un battito già partito riaccende si rispegne subito
  (``_battito_in_volo``, ``_riaccesa_in_pausa``).
- Dopo un Black-Out (10.3.1): una chiamata non riuscita (la lampadina non risponde, dalla
  10.3.2 con qualsiasi errore) si ripete dopo ``RIPROVA_SECONDI`` finché riesce, anche quella
  che la rimette o la spegne; il colore fisso che la lampadina non mostra più (riaccesa con
  il suo colore di partenza, un'altra automazione: ``come_mandata``; dalla 10.3.12 anche
  diventata bianca, con la saturazione: ``colore_vicino``; il colore come lo mostra una
  lampadina Hue, anche «gamut B», vale come il suo: ``rese_hue``; dalla 10.3.13 solo quello
  del gamut che la lampadina mostra davvero, ``SegnaleLuminoso._gamut``) si rimanda, al massimo
  ``CORREZIONI_MAX`` volte per colore (dalla 10.3.11 per lampadina). Dalla 10.3.7 una
  chiamata senza risposta dopo ``TEMPO_MASSIMO_SECONDI`` vale come non riuscita (si ripete,
  prima restava in corso per sempre); in un gruppo il colore fisso si controlla lampadina per lampadina: quella che
  torna lo riprende subito, quella cambiata da altri conta per ``CORREZIONI_MAX`` (prima si
  guardava solo il colore medio del gruppo).
- Prova (pulsante): le 8 situazioni in ordine, ``PROVA_SECONDI`` ciascuna (dalla 10.3.7 il
  sensore scrive a ogni passo «Prova in corso · » e il nome del passo; dalla 10.3.11 Invio
  su OFF la ferma, come il Panic Button); Profilo
  (pulsante e Profilo Inizializzazione): accende Invio (10.3.1, come il Profilo Audio con
  Invio Notifica Audio) e rimette fascia, luminosità e stati di ``PROFILO``.
- Una lampadina, una VMC (10.3.1): la stessa lampadina scelta in più VMC è di quella che la
  tiene; dalla 10.3.2 la VMC ricorda tutte le lampadine che tiene e, per ognuna che lascia
  (anche quando è tolta, ``lascia``), le altre VMC la prendono subito o ``RILASCIO_SECONDI``
  dopo la fine della chiamata che la rimette com'era. Dalla 10.3.3 il blocco guarda anche
  dentro i gruppi di lampadine (``coperte``, anche gruppi dentro gruppi): un gruppo e una sua
  lampadina, o due gruppi con una lampadina in comune, valgono come la stessa lampadina
  (prima le due VMC si sovrascrivevano il colore e la fotografia di una poteva prendere il
  colore d'allerta dell'altra, che restava acceso anche senza allerte). Dalla 10.3.7 un
  gruppo si rilascia lampadina per lampadina (una lampadina che non risponde non trattiene
  le altre); la VMC tolta mentre una lampadina non si può rimettere com'era (non
  disponibile o chiamata non riuscita) la tiene finché torna o la chiamata riesce e poi la
  rimette com'era (prima restava del colore del segnale); una lampadina rinominata nel
  registro delle entità resta della VMC che la teneva, qualunque sia l'ordine delle VMC.
  Dalla 10.3.9 (richiesta del proprietario) l'elenco di una VMC non mostra le lampadine
  che hanno qualcosa in comune (``coperte``) con quella scelta in un'altra VMC, anche con
  Invio spento: la stessa lampadina o lo stesso gruppo, le lampadine dentro un gruppo scelto
  altrove (anche dentro i gruppi che contiene), i gruppi con dentro una lampadina scelta
  altrove, due gruppi con una lampadina in comune. Prima l'elenco le mostrava tutte e la
  lampadina era della VMC che la stava usando in quel momento: quella che non mostrava
  nulla (fuori fascia, «Solo Allerte» senza allerta, Invio spento) la perdeva e alla sua
  allerta restava senza lampadina. Il blocco qui sopra resta per le scelte doppie di prima
  della 10.3.9 e per una lampadina aggiunta dopo a un gruppo già scelto altrove.
- Notifica persistente «Aggiornare Manualmente l'Entità Lampadina...» negli stessi momenti
  dell'avviso del cellulare (accendendo Invio, all'avvio e con la VMC di nuovo ON-Line,
  con Agg. Sensori; dalla 10.3.12 anche scegliendo «Aggiorna Elenco Lampadine» con Invio
  acceso), tolta appena la lampadina è scelta o l'interruttore si spegne.
  Dalla 10.3.9, con le lampadine a colori tutte scelte in altre VMC, il testo lo dice
  (``NOTIFICA_TUTTE_USATE``) invece di chiedere di sceglierne una.
- Agganci agli script del motore (``SegnaleLuminoso.agganci``, ``ScriptInterno.aggancia``):
  Booleans Off chiude la finestra (salvo ``mantieni_pannelli``; non spegne Invio, come il
  package non spegne le notifiche audio e di stato), il Profilo Inizializzazione esegue il
  Profilo Segnale Luminoso, Agg. Sensori controlla la notifica. Lo storico delle 10 entità
  lo cancella «Pulisci cronologia Entità» con le altre entità della VMC che lo script del
  package non nomina (dalla 10.3.12 un solo aggancio, ``VMCAssemblata._pulisci_cronologia``).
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
import math
from collections.abc import Callable, Iterable, Mapping
from dataclasses import dataclass, field
from functools import cache, lru_cache, partial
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
    ATTR_RESTORED,
    EVENT_HOMEASSISTANT_STOP,
    PERCENTAGE,
    STATE_OFF,
    STATE_ON,
    STATE_UNAVAILABLE,
    STATE_UNKNOWN,
)
from homeassistant.core import (
    CALLBACK_TYPE,
    Context,
    CoreState,
    Event,
    EventStateChangedData,
    HomeAssistant,
    State,
    callback,
)
from homeassistant.helpers import config_validation as cv
from homeassistant.helpers import entity_registry as er
from homeassistant.helpers.entity import CONTEXT_RECENT_TIME_SECONDS, Entity
from homeassistant.helpers.entity_platform import async_get_platforms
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
# Invio passa da spento ad acceso (con Invio già acceso non compare di nuovo) e, 10.3.7 nei
# testi, con la VMC ON-Line (con la VMC OFF-Line arriva al ritorno ON-Line)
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
NOTIFICA_TUTTE_USATE = (
    "Tutte le lampadine a colori di Home Assistant sono già scelte in altre VMC: liberarne"
    " una (nella VMC che la usa scegliere un'altra lampadina o «Aggiorna Elenco Lampadine»)"
    " o aggiungere un'altra lampadina smart a Home Assistant, poi sceglierla nella finestra"
    " «Opzioni - Segnale Luminoso», «Seleziona Lampadina Segnale Luminoso»"
)
"""10.3.9: con le lampadine a colori tutte scelte in altre VMC l'elenco di questa VMC è
vuoto (``SegnaleLuminoso.opzioni_lampadina``): la notifica non chiede di scegliere una
lampadina che non c'è."""

# I testi del sensore «Segnale Luminoso in Corso» quando la lampadina non mostra uno stato
SPENTO = "Spento"
DA_SCEGLIERE = "Lampadina da scegliere"
NON_DISPONIBILE = "Lampadina non disponibile"
FUORI_FASCIA = "Fuori fascia oraria"
IN_ATTESA = "In attesa di un'allerta"
IN_PAUSA = "In pausa: lampadina spenta a mano"
PROVA_IN_CORSO = "Prova in corso"
"""L'inizio del testo durante la Prova. 10.3.7 (scelta del proprietario): seguito da
``SEPARATORE_PROVA`` e dal nome del passo che la lampadina mostra (``passo_prova``), per
esempio «Prova in corso · Verde fisso»; prima solo «Prova in corso» per tutta la Prova."""
SEPARATORE_PROVA = " · "
USATA = "Lampadina usata da un'altra VMC"
"""10.3.1: la lampadina scelta è già del Segnale Luminoso di un'altra VMC (``SegnaleLuminoso
._altra_vmc``): ogni VMC ha la sua lampadina, i due segnali non si accavallano. 10.3.3: anche
dentro i gruppi di lampadine (``coperte``)."""
DATI_SEGNALI: HassKey[list[SegnaleLuminoso]] = HassKey("vmc_master_segnali_luminosi")
"""In ``hass.data``: i motori del Segnale Luminoso avviati, uno per VMC."""
RILASCIO_SECONDI = 1.0
"""10.3.1: dopo aver rimesso la lampadina com'era, la VMC la tiene ancora 1 s (il tempo che
la lampadina dica il suo stato nuovo) prima che un'altra VMC che l'ha scelta la prenda."""
MEMBRI = "membri"
"""10.3.3: nella fotografia di un gruppo di lampadine, le fotografie delle sue lampadine
(anche di quelle dei gruppi dentro il gruppo), per rimetterle com'erano una per una."""
SPENTE = "spente_a_mano"
"""10.3.7: nella fotografia di un gruppo di lampadine, le sue lampadine spente da altri
durante il segnale (decisione del proprietario «Resta spenta, le altre vanno»): il segnale
non le riaccende più e alla fine restano come le ha lasciate chi le ha spente (non sono più
in ``MEMBRI``)."""
ATTRIBUTI_MEMBRI = (ATTR_ENTITY_ID, ATTR_GROUP_ENTITIES)
"""10.3.3: gli attributi con le lampadine dentro un gruppo: «entity_id» (gruppi di lampadine
di Home Assistant, gruppi Hue), «group_entities» (gruppi di un'integrazione, per esempio MQTT,
ZHA). 10.3.7: tolto WLED dagli esempi (la luce principale di WLED ha solo la luminosità: non
è una lampadina a colori e non si può scegliere)."""
DATI_MEMBRI: HassKey[dict[str, tuple[str, ...]]] = HassKey("vmc_master_membri_gruppi")
"""10.3.3: in ``hass.data``, per gruppo, le lampadine dentro viste l'ultima volta: valgono
quando il gruppo non è disponibile (Home Assistant allora non scrive «entity_id»). 10.3.11:
anche quelle dell'ultimo stato di un gruppo che diventa non disponibile o si toglie
(``impara_membri``: prima solo se qualcuno le aveva chieste con il gruppo disponibile),
spostate sul nome nuovo quando il gruppo si rinomina e tolte quando il gruppo è tolto dal
registro delle entità (``membri_nel_registro``); non valgono mai per un gruppo eliminato
(``eliminata``: prima valevano fino al riavvio)."""
PIATTAFORMA_GRUPPI = "group"
"""10.3.11: la piattaforma dei gruppi di luci di Home Assistant (aiutante «Gruppo» e gruppi
YAML ``platform: group``), di cui si sanno le lampadine anche con il gruppo non disponibile
(``membri_configurati``)."""
DATI_MEMBRI_SALVATI: HassKey[dict[str, tuple[str, ...]]] = HassKey(
    "vmc_master_membri_gruppi_salvati"
)
"""10.3.9: le lampadine dei gruppi viste prima dell'ultimo riavvio (dati di ripristino della
scelta della lampadina, ``CHIAVE_MEMBRI_SALVATI``): per l'elenco delle lampadine valgono per
un gruppo non disponibile, sconosciuto o non ancora creato dopo un riavvio, finché Home
Assistant non dice le sue (``membri_per_elenco``). 10.3.11: spostate sul nome nuovo quando
il gruppo si rinomina e tolte quando il gruppo è eliminato."""
CHIAVE_MEMBRI_SALVATI = "membri_gruppi"
DATI_GIRO_ELENCHI: HassKey[list[int]] = HassKey("vmc_master_giro_elenchi_lampadine")
"""10.3.9: cresce a ogni cambio delle lampadine che può cambiare gli elenchi delle lampadine
(``cambio_per_elenco``), all'avvio di un motore e con le lampadine dei gruppi riprese dopo un
riavvio: ``SegnaleLuminoso.opzioni_lampadina`` rifà l'elenco solo allora o quando cambiano
le scelte delle VMC (non a ogni battito di un respiro o di un lampeggio). 10.3.11: una volta
sola per evento anche con più VMC (``conta_per_elenco``; prima ogni VMC lo alzava a turno e
le VMC passate prima rifacevano l'elenco anche all'evento dopo: 2N-1 elenchi invece di N),
anche con una luce eliminata, disattivata o rinominata nel registro delle entità e a Home
Assistant avviato."""
DATI_EVENTO_CONTATO: HassKey[tuple[Event[Any], bool]] = HassKey(
    "vmc_master_evento_elenchi_lampadine"
)
"""10.3.11: l'ultimo evento di una luce già contato per gli elenchi (``conta_per_elenco``) e se
conta: le altre VMC che lo ricevono non lo contano di nuovo."""
DATI_GIRO_CALCOLATO: HassKey[list[Any]] = HassKey(
    "vmc_master_giro_calcolato_lampadine"
)
"""10.3.11: per il giro degli elenchi (``DATI_GIRO_ELENCHI``), le lampadine a colori, per
lampadina i gruppi che la contengono e, per le lampadine scelte nelle VMC, tutto quello che
hanno dentro (``_giro_calcolato``): calcolati una volta per giro per tutte le VMC (prima ogni
VMC rifaceva il giro su tutte le luci di Home Assistant e sulle scelte delle altre VMC)."""

# --- colori e ritmi ---------------------------------------------------------------------

VERDE = (40, 255, 0)
AZZURRO = (0, 230, 255)
ROSSO = (255, 0, 0)
GIALLO = (255, 220, 0)
VIOLA = (150, 0, 255)
"""10.3.5: il colore della VMC OFF-Line, come il LED viola della gif ferma_off_line (prima
bianco: una lampadina non sa fare il grigio, che è un bianco poco luminoso). 10.3.7: anche
con la spia «Comando non eseguito all'interno del Calendario» accesa e la VMC ON-Line,
come la gif (``gif_ferma_off_line``)."""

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
    # dalla 10.3.5 viola, come il LED della gif (lo stato si chiama ancora «grigio»); dalla
    # 10.3.7 anche con la spia «Comando non eseguito all'interno del Calendario» accesa e la
    # VMC ON-Line (la VMC risponde in rete ma la sua velocità non si legge)
    "grigio": Situazione("Viola, lampeggio veloce", VIOLA, LAMPEGGIO, True),
}
"""Le 8 situazioni, nell'ordine della Prova. Chiave: lo Stato LED Interfaccia, con «_ferma»
quando la velocità per l'interfaccia è «Velocità 0» (solo «bianco» e «giallo» cambiano) e
«grigio» durante il ripristino dopo un Black-Out (``in_ripristino``, 10.3.2) e con il
«Comando non eseguito» nel Calendario (10.3.7, ``gif_ferma_off_line``)."""


def passo_prova(situazione: Situazione) -> str:
    """10.3.7: il testo del sensore durante il passo della Prova che mostra ``situazione``:
    «Prova in corso · » e il suo nome, lo stesso testo del funzionamento normale."""
    return f"{PROVA_IN_CORSO}{SEPARATORE_PROVA}{situazione.nome}"


STATI_SENSORE = (
    SPENTO,
    DA_SCEGLIERE,
    NON_DISPONIBILE,
    FUORI_FASCIA,
    IN_ATTESA,
    IN_PAUSA,
    *(passo_prova(situazione) for situazione in SITUAZIONI.values()),
    USATA,
)
"""I testi del sensore quando la lampadina non mostra uno stato della VMC (gli stati: i nomi
di ``SITUAZIONI``). 10.3.7: per la Prova un testo per passo (prima solo «Prova in corso»)."""

FRAZIONE_BASSA = 0.1
"""Nel respiro e nel lampeggio il punto basso è il 10 % del punto alto (almeno 1 %)."""

RIPROVA_SECONDI = 10
"""10.3.1: una chiamata alla lampadina non riuscita (per esempio la lampadina non ancora
collegata dopo un Black-Out) si ripete dopo 10 s, finché riesce."""
TEMPO_MASSIMO_SECONDI = RIPROVA_SECONDI
"""10.3.7: una chiamata alla lampadina senza risposta dopo 10 s (un'integrazione che l'ha
persa) vale come non riuscita e si ripete come le altre (prima restava in corso per sempre e
la lampadina restava di questa VMC)."""
CORREZIONI_MAX = 3
"""10.3.1: quante volte, per ogni colore fisso mostrato, il segnale rimette il suo colore
sulla lampadina cambiata da altri (riaccesa dopo un Black-Out con il suo colore di
partenza, un'altra automazione): oltre, la lampadina resta com'è fino al prossimo cambio."""
TOLLERANZA_TINTA = 30.0
"""Gradi di tinta entro cui il colore della lampadina vale come quello mandato (le
lampadine arrotondano il colore)."""
SATURAZIONE_MIN = 60.0
"""10.3.12 (audit della 10.3.11, A3-R3): saturazione (0-100) da cui il colore della lampadina
vale come un colore del segnale (tutti saturi al 100 %). Prima si guardava solo la tinta, ma
per Home Assistant il bianco ha la tinta del rosso (rgb (255, 255, 255) → hs (0, 0)) e un
bianco freddo è vicino all'azzurro (hs (210, 15)): una lampadina diventata bianca valeva come
il colore del segnale e il colore non si rimetteva. Da 60 valgono ancora i colori delle
lampadine che non arrivano al colore pieno (Hue «gamut A»: viola hs (262, 67), azzurro
(188, 72); «gamut C»: azzurro (188, 78), giallo (49, 79))."""
TINTE_DEI_BIANCHI = (15.0, 40.0)
"""10.3.12: le tinte (gradi) dei bianchi caldi, vicine al rosso e al giallo del segnale: fra
queste tinte nessun colore della lampadina vale come un colore del segnale, a qualunque
saturazione (salvo il colore come lo mostra la lampadina Hue del gamut ricordato,
``colore_vicino``). Per Home Assistant i bianchi da 1000 a 5000 K hanno la tinta fra 15,5 e 31
gradi (con la saturazione da 60 in su mai oltre 36: i due bianchi di una rgbww quasi spenti), anche quelli che arrivano come colore a una lampadina rgb, rgbw, rgbww o xy senza la
temperatura di colore (1000 K → hs (15.6, 100), in xy (16, 98.4); 1190 K → (19.8, 100); 2700 K
→ hs (28.4, 65.7); 2200 K → hs (29.8, 84.6) e, in xy, (29.7, 83.1); 2000 K → hs (30.6, 94.5); il
solo bianco caldo di una rgbww (0, 0, 0, 0, 255) → hs (30.6, 94.5)); quelli più freddi hanno la
saturazione sotto ``SATURAZIONE_MIN`` (5000 K → hs (27, 19); 6500 K → (49, 2)). Il rosso e il
giallo resi dalle lampadine stanno fuori: rosso Hue «gamut A» hs (359.3, 100), «gamut C»
(10.1, 100); giallo da 49 gradi in su (Hue «gamut B» (49.1, 78), «gamut C» (49.3, 79)), e anche
un giallo appena più arancio chiesto da un'altra automazione (fino a 6 gradi meno) che una Hue
«gamut B» o «gamut C» mostra da 42 gradi in su (hs (42.3, 81.2)). 10.3.12 (audit della 10.3.12,
A3-N1): prima le tinte erano 15-45 e da una saturazione di 75 il colore valeva ancora come il
rosso o il giallo: i bianchi da 2000 a 2400 K e il canale bianco caldo delle rgbww valevano come
il colore del segnale e il colore non si rimetteva; con 20-45 quel giallo vicino su una Hue
valeva come un colore cambiato da altri (un comando in più e una correzione consumata).
10.3.13 (audit della 10.3.12 pubblicata, B3-N3): da 15 gradi, prima da 20: i bianchi sotto
1200 K (tinta 15,5-19,8) valevano come il rosso e il colore non si rimetteva; un rosso più
arancio di 15 gradi vale come un bianco (è lo stesso colore di un bianco da 1000 K). Il rosso di
una Hue «gamut B» (16.5, 100) sta fra queste tinte: vale come il rosso del segnale solo come
colore della «gamut B» ricordata per la lampadina (``SegnaleLuminoso._gamut``). Limite: una Hue
«gamut B» mostra i bianchi fino a 1293 K come il suo rosso (1000 K (16, 98.4), 1250 K (20.2,
96.5)): valgono come il rosso (10.3.14, audit della 10.3.13 pubblicata, C3-N2: prima qui e nei
testi «sotto 1300 K»)."""
GAMUT_HUE = (
    color_util.GamutType(
        color_util.XYPoint(0.704, 0.296),
        color_util.XYPoint(0.2151, 0.7106),
        color_util.XYPoint(0.138, 0.08),
    ),
    color_util.GamutType(
        color_util.XYPoint(0.675, 0.322),
        color_util.XYPoint(0.409, 0.518),
        color_util.XYPoint(0.167, 0.04),
    ),
    color_util.GamutType(
        color_util.XYPoint(0.6915, 0.3083),
        color_util.XYPoint(0.17, 0.7),
        color_util.XYPoint(0.1532, 0.0475),
    ),
)
"""10.3.12 (audit della 10.3.12, A3-N2): i triangoli dei colori (xy) delle lampadine Hue,
come li dice il bridge: «gamut A» (le prime LivingColors, Bloom, Iris e LightStrip), «gamut B»
(le prime lampadine Hue, fino al 2015), «gamut C» (le Hue dal 2015). Il bridge porta un colore
che la lampadina non sa fare al punto più vicino del suo triangolo e lo dice così (``rese_hue``):
su una «gamut B» il verde del segnale è hs (66.4, 73.7), a 44 gradi dal verde mandato, e
l'azzurro (241.7, 27.8)."""
TOLLERANZA_RESA = 8.5
"""10.3.12 (audit della 10.3.12, A3-N2): distanza nel cerchio dei colori (la tinta come angolo,
la saturazione 0-100 come raggio) entro cui il colore di una lampadina in xy vale come il colore
del segnale reso da una lampadina Hue (``rese_hue``; gli arrotondamenti del bridge e di Home
Assistant spostano meno di 1). Vale anche un colore vicino chiesto da un'altra automazione
(fino a 5 gradi dall'azzurro, saturazione da 95): una Hue «gamut B» lo mostra fino a 8 dal suo
azzurro (hs (238.8, 20.4) e (244.6, 35.7) per l'azzurro (241.7, 27.8)), come una lampadina che
mostra i colori pieni lo mostra entro ``TOLLERANZA_TINTA`` (prima, con 5, un comando in più e
una correzione consumata). I bianchi stanno più lontani: dal colore reso meno saturo,
l'azzurro «gamut B», i bianchi fino a 11000 K distano almeno 9,1 (11000 K su una «gamut B»,
hs (238.8, 18.8)) e quelli che la lampadina mostra come li riceve almeno 9,9 (12000 K, hs
(220.8, 25.1)). Limite: una Hue «gamut B» mostra un bianco da 11296 K in su (10.3.14, C3-N2:
prima qui e nei testi «da 11300 K») come un azzurro
vicino al suo (hs (238.8, 19.6)), che vale come l'azzurro (le Hue hanno la temperatura di
colore: un bianco chiesto in kelvin non arriva in xy). 10.3.13 (audit della 10.3.12 pubblicata,
B3-N1): solo la resa del gamut ricordato per la lampadina (``SegnaleLuminoso._gamut``): prima
le rese dei tre gamut valevano per ogni lampadina in xy e un verde-lime (66.4, 73.7) o un
lavanda (241.7, 27.8) messi da un'altra automazione su una Hue «gamut A» o «gamut C» o su una
lampadina xy di un'altra marca valevano come il verde e l'azzurro del segnale."""
TOLLERANZA_RICONOSCIMENTO = 2.0
"""10.3.13 (audit della 10.3.12 pubblicata, B3-N1): distanza nel cerchio dei colori entro cui il
colore che una lampadina in xy scrive dopo un comando del colore del segnale è la resa di un
gamut Hue (``gamut_riconosciuto``; il bridge e Home Assistant arrotondano meno di 1, le rese
dei gamut di uno stesso colore che non vale già come il colore distano più di 11)."""
GAMUT_RICHIESTE = color_util.GamutType(
    *(
        color_util.XYPoint(*color_util.color_RGB_to_xy(*rgb))
        for rgb in ((255, 0, 0), (0, 255, 0), (0, 0, 255))
    )
)
"""10.3.13 (audit della 10.3.12 pubblicata, B3-N2): il triangolo (xy) dei colori che Home
Assistant manda a una lampadina in xy (i colori pieni, saturazione 100, sono sul bordo)."""
BORDO_GAMUT = 0.0005
"""10.3.13 (audit della 10.3.12 pubblicata, B3-N2): distanza (xy) dal bordo del triangolo di una
Hue entro cui il suo colore è un colore portato lì dal bridge (lo dice con 4 decimali)."""
PASSO_TAGLIO = 0.004
"""10.3.13 (audit della 10.3.12 pubblicata, B3-N2): il passo (xy) con cui ``vicino_tagliato``
cerca i colori che il bridge porta sul bordo, fino a ``LUNGHEZZA_TAGLIO``."""
LUNGHEZZA_TAGLIO = 0.6
"""10.3.13 (audit della 10.3.12 pubblicata, B3-N2): fin dove (xy) ``vicino_tagliato`` cerca i
colori che il bridge porta sul bordo (oltre il triangolo dei colori di Home Assistant)."""
TOLLERANZA_LUMINOSITA = 26
"""Luminosità (0-255, circa il 10 %) entro cui la lampadina vale come quella mandata."""
RICORDO_CHIAMATE_SECONDI = CONTEXT_RECENT_TIME_SECONDS
"""10.3.11: per quanto, dopo la sua fine, il segnale ricorda una sua chiamata alla lampadina
(``SegnaleLuminoso._nostro``): Home Assistant dà agli stati che la lampadina scrive fino a 5 s
dopo l'ultima chiamata il Context di quella chiamata (``CONTEXT_RECENT_TIME_SECONDS``)."""
VIGILANZA_SECONDI = 15
"""10.3.16 (verifica della Prova del 24-12-2026): per quanto, dopo la fine della chiamata che la
rimette com'era (o la spegne), il segnale guarda ancora la lampadina: se torna a mostrare un
colore che il segnale le aveva mandato (un battito arrivato dopo, o lo spegnimento perso: un
bridge Hue l'ha detto 4 s dopo) la rimette com'era di nuovo (``SegnaleLuminoso._vigilata``)."""
PIATTAFORMA_GRUPPI = "group"
"""10.3.11: la piattaforma dei gruppi di luci di Home Assistant (aiutante o YAML): Home
Assistant manda comunque un comando al gruppo a ogni sua lampadina, una chiamata ciascuna
(``gruppo_di_un_integrazione``)."""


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
SPIA_COMANDO_NON_ESEGUITO = "spia_calendario_comando_non_eseguito"
"""10.3.7: la spia «Comando non eseguito all'interno del Calendario»
(``binary_sensor.vmc_‹nome›_spia_calendario_comando_non_eseguito``, aiutante
``input_boolean.spia_calendario_comando_non_eseguito`` del package): accesa con la VMC
ON-Line vuol dire che la VMC risponde in rete ma la sua velocità non si legge (il comando
della fascia del Calendario riparte da solo); la scheda mostra la gif ferma_off_line."""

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


def gif_ferma_off_line(
    ip: str | None, spie: Iterable[str | None], comando_non_eseguito: str | None = None
) -> bool:
    """10.3.2: la scheda mostra la gif ferma_off_line (prima card dell'intestazione): Status
    VMC «OFF-Line», anche nell'istante in cui lo Stato LED Interfaccia non è ancora «grigio»,
    o il ripristino dopo un Black-Out (``in_ripristino``). 10.3.7 (decisione del proprietario
    «Sì, viola come la gif»): anche la terza condizione della card, la spia «Comando non
    eseguito all'interno del Calendario» accesa (``comando_non_eseguito``, il suo stato) con
    la VMC ON-Line (prima non era seguita: la lampadina restava del colore dell'ultimo Stato
    LED letto mentre la scheda mostrava la gif viola)."""
    return (
        ip == OFFLINE
        or in_ripristino(ip, spie)
        or (ip == ONLINE and comando_non_eseguito == STATE_ON)
    )


def chiave_situazione(
    led: str | None, velocita: str | None, ripristinando: bool = False
) -> str:
    """La chiave di ``SITUAZIONI`` per lo Stato LED Interfaccia ``led`` e la velocità per
    l'interfaccia ``velocita``: «_ferma» per bianco e giallo con «Velocità 0», «grigio» per
    uno stato sconosciuto e (10.3.2) quando la scheda mostra la gif ferma_off_line
    (``ripristinando``: VMC OFF-Line, ripristino dopo un Black-Out o, dalla 10.3.7, «Comando
    non eseguito» nel Calendario con la VMC ON-Line, ``gif_ferma_off_line``)."""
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


def _membri_scritti(lampadina: str, attributi: Mapping[str, Any]) -> tuple[str, ...]:
    """10.3.3: le lampadine scritte negli attributi ``ATTRIBUTI_MEMBRI`` del gruppo
    ``lampadina``: solo lampadine, senza sé stesso e senza doppioni. L'elenco può essere una
    lista, una tupla o un insieme (i gruppi Hue: ``entity_id`` è un set, messo in ordine).
    10.3.11 (N2): subito nessuna per una luce senza quegli attributi (le lampadine)."""
    if all(attributo not in attributi for attributo in ATTRIBUTI_MEMBRI):
        return ()
    membri: list[str] = []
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
    return tuple(membri)


def eliminata(
    hass: HomeAssistant, lampadina: str, voce: er.RegistryEntry | None = None
) -> bool:
    """10.3.11: la luce senza stato non c'è più: senza voce (``voce``, se già cercata) o con la
    voce disattivata nel registro delle entità (la stessa prova di
    ``SegnaleLuminoso._eliminato``). Non una luce che si ricarica o si rinomina (la voce c'è)."""
    if hass.states.get(lampadina) is not None:
        return False
    if voce is None:
        voce = er.async_get(hass).async_get(lampadina)
    return voce is None or voce.disabled


def membri_configurati(
    hass: HomeAssistant, gruppo: str, voce: er.RegistryEntry | None
) -> tuple[str, ...]:
    """10.3.11 (B1): le lampadine di un gruppo di luci di Home Assistant (``PIATTAFORMA_GRUPPI``:
    aiutante «Gruppo» o gruppo YAML) come sono configurate, che Home Assistant tiene anche con
    il gruppo non disponibile (che allora non scrive «entity_id»), non ancora creato o che si
    sta ricaricando: per l'aiutante quelle delle opzioni della sua voce di configurazione
    (``voce``: la voce del gruppo nel registro delle entità; valgono subito anche cambiate
    mentre il gruppo non è disponibile), per il gruppo YAML quelle della sua entità (sono
    quelle che scrive in «entity_id» da disponibile). Nessuna per i gruppi delle altre
    integrazioni."""
    if voce is not None and voce.platform == PIATTAFORMA_GRUPPI and voce.config_entry_id:
        configurazione = hass.config_entries.async_get_entry(voce.config_entry_id)
        if (
            configurazione is not None
            and configurazione.domain == PIATTAFORMA_GRUPPI
            and configurazione.options.get("group_type") == DOMINIO_LUCE
            and isinstance(elenco := configurazione.options.get("entities"), list)
        ):
            registro = er.async_get(hass)
            return _membri_scritti(gruppo, {ATTR_ENTITY_ID: [
                er.async_resolve_entity_id(registro, m) for m in elenco if isinstance(m, str)
            ]})
    # gruppo YAML: la sua entità fra quelle delle piattaforme luce dell'integrazione dei gruppi
    # (funzione pubblica di Home Assistant, niente chiavi di hass.data di altre integrazioni)
    entita = None
    for piattaforma in async_get_platforms(hass, PIATTAFORMA_GRUPPI):
        if piattaforma.domain == DOMINIO_LUCE and gruppo in piattaforma.entities:
            entita = piattaforma.entities[gruppo]
            break
    if entita is None or not isinstance(attributi := entita.extra_state_attributes, Mapping):
        return ()
    return _membri_scritti(gruppo, attributi)


def membri_diretti(hass: HomeAssistant, lampadina: str) -> tuple[str, ...]:
    """10.3.3: le lampadine direttamente dentro il gruppo ``lampadina`` (``ATTRIBUTI_MEMBRI``,
    ``_membri_scritti``), nessuna se non è un gruppo. Con il gruppo non disponibile o
    sconosciuto senza l'elenco valgono quelle viste l'ultima volta (``DATI_MEMBRI``).
    10.3.11: prima di quelle viste l'ultima volta, per un gruppo di Home Assistant quelle
    configurate (``membri_configurati``: valgono anche se il gruppo non è mai stato visto
    disponibile, B1, e se è cambiato mentre non era disponibile); per un gruppo eliminato
    nessuna (``eliminata``: prima restavano quelle viste l'ultima volta fino al riavvio, B3:
    con un gruppo eliminato dentro un altro gruppo le sue lampadine restavano nascoste negli
    elenchi, prese dal segnale dell'altro gruppo e «usate» per le altre VMC)."""
    noti = hass.data.setdefault(DATI_MEMBRI, {})
    stato = hass.states.get(lampadina)
    if membri := _membri_scritti(lampadina, stato.attributes if stato is not None else {}):
        noti[lampadina] = membri
        return membri
    if stato is not None and stato.state not in (STATE_UNAVAILABLE, STATE_UNKNOWN):
        noti.pop(lampadina, None)  # disponibile senza elenco: non è (più) un gruppo
        return ()
    voce = er.async_get(hass).async_get(lampadina)
    if stato is None and eliminata(hass, lampadina, voce):
        return ()
    if configurati := membri_configurati(hass, lampadina, voce):
        return configurati
    return noti.get(lampadina, ())


def coperte(
    hass: HomeAssistant,
    lampadina: str,
    dentro: Iterable[str] = (),
    membri: Callable[[HomeAssistant, str], tuple[str, ...]] | None = None,
) -> set[str]:
    """10.3.3: la lampadina e, se è un gruppo, tutto quello che c'è dentro: lampadine e
    gruppi, anche dentro i gruppi che contiene (``dentro``: altre lampadine che si sa che
    sono dentro, quelle della sua fotografia). Due lampadine si accavallano se hanno qualcosa
    in comune: la stessa, un gruppo e una sua lampadina, due gruppi con una lampadina in
    comune. ``membri``: chi dice le lampadine di un gruppo (``membri_diretti``; 10.3.9 per
    l'elenco ``membri_per_elenco``)."""
    trova = membri_diretti if membri is None else membri
    viste: set[str] = set()
    da_vedere = [lampadina, *dentro]
    while da_vedere:
        if (una := da_vedere.pop()) not in viste:
            viste.add(una)
            da_vedere.extend(trova(hass, una))
    return viste


def cambio_per_elenco(vecchio: State | None, nuovo: State | None) -> bool:
    """10.3.9: il cambio di una lampadina può cambiare gli elenchi: lampadina nuova o tolta,
    che diventa disponibile o non disponibile, colori che sa fare o lampadine del gruppo
    (non luminosità, colore o acceso/spento). 10.3.11: anche la luce che si ricarica (Home
    Assistant la scrive «ripristinata», ``ATTR_RESTORED``, e poi di nuovo com'è): un gruppo
    di Home Assistant non disponibile ricaricato con lampadine nuove non cambia altro nel suo
    stato (``membri_configurati``)."""
    if vecchio is None or nuovo is None:
        return True
    ignoti = (STATE_UNAVAILABLE, STATE_UNKNOWN)
    if (vecchio.state in ignoti) != (nuovo.state in ignoti):
        return True
    return any(
        vecchio.attributes.get(attributo) != nuovo.attributes.get(attributo)
        for attributo in (ATTR_SUPPORTED_COLOR_MODES, *ATTRIBUTI_MEMBRI, ATTR_RESTORED)
    )


def membri_cambiati(vecchio: State | None, nuovo: State) -> bool:
    """10.3.10: le lampadine dentro il gruppo sono cambiate (``ATTRIBUTI_MEMBRI``), anche per
    il gruppo appena creato (``vecchio`` None: l'aiutante ricaricato, l'avvio)."""
    prima = vecchio.attributes if vecchio is not None else {}
    return any(
        prima.get(attributo) != nuovo.attributes.get(attributo) for attributo in ATTRIBUTI_MEMBRI
    )


def nuovo_giro_elenchi(hass: HomeAssistant) -> None:
    """10.3.9: gli elenchi delle lampadine di tutte le VMC si rifanno (``DATI_GIRO_ELENCHI``)."""
    hass.data.setdefault(DATI_GIRO_ELENCHI, [0])[0] += 1


def impara_membri(
    hass: HomeAssistant, entity_id: str, vecchio: State | None, nuovo: State | None
) -> None:
    """10.3.11 (B1): il gruppo che diventa non disponibile o sconosciuto, o si toglie (si
    ricarica, si rinomina, è eliminato), lascia le lampadine del suo ultimo stato fra quelle
    viste l'ultima volta (``DATI_MEMBRI``): prima si ricordavano solo se qualcuno le aveva
    chieste con il gruppo disponibile (una VMC con una lampadina scelta, il salvataggio dei dati
    di ripristino) e un gruppo creato o cambiato a Home Assistant avviato, diventato non
    disponibile prima, lasciava le sue lampadine negli elenchi delle altre VMC. Finché il
    gruppo non c'è (``eliminata``) non contano (``membri_diretti``); tolto dal registro delle
    entità si dimentica (``membri_nel_registro``)."""
    if (
        vecchio is not None
        and (nuovo is None or nuovo.state in (STATE_UNAVAILABLE, STATE_UNKNOWN))
        and (membri := _membri_scritti(entity_id, vecchio.attributes))
    ):
        hass.data.setdefault(DATI_MEMBRI, {})[entity_id] = membri


@callback
def _di_una_luce(dati: Mapping[str, Any]) -> bool:
    """10.3.11: l'evento del registro delle entità è di una luce (``light.*``)."""
    return str(dati["entity_id"]).startswith(f"{DOMINIO_LUCE}.")


def membri_nel_registro(hass: HomeAssistant, dati: Mapping[str, Any]) -> bool:
    """10.3.11: una luce rinominata, eliminata o disattivata nel registro delle entità (dati
    dell'evento ``dati``): le lampadine ricordate del gruppo (``DATI_MEMBRI`` e quelle salvate
    prima del riavvio, ``DATI_MEMBRI_SALVATI``) passano al nome nuovo (B2: prima un gruppo
    scelto in un'altra VMC rinominato mentre non era disponibile perdeva le sue lampadine, che
    tornavano negli altri elenchi) o, con la luce eliminata, si tolgono (B3: una luce nuova con
    lo stesso nome è un'altra luce). True se gli elenchi possono cambiare (non per le altre
    modifiche della voce, come il nome visibile)."""
    memorie = (hass.data.setdefault(DATI_MEMBRI, {}), hass.data.get(DATI_MEMBRI_SALVATI, {}))
    if dati["action"] == "remove":
        for memoria in memorie:
            memoria.pop(dati["entity_id"], None)
        return True
    if dati["action"] != "update":
        return False
    if (vecchio := dati.get("old_entity_id")) is not None:
        for memoria in memorie:
            if vecchio in memoria:
                memoria[dati["entity_id"]] = memoria.pop(vecchio)
        return True
    return "disabled_by" in dati.get("changes", {})


def conta_per_elenco(hass: HomeAssistant, evento: Event[Any]) -> bool:
    """10.3.11 (N1): l'evento di una luce (cambio di stato, o della sua voce nel registro delle
    entità) si guarda per gli elenchi delle lampadine una volta sola, nella prima VMC che lo
    riceve: le lampadine dei gruppi (``impara_membri``, ``membri_nel_registro``) e, se il cambio
    può cambiare gli elenchi, il giro (``nuovo_giro_elenchi``). Le altre VMC ricevono lo stesso
    evento e hanno solo la risposta (True: conta). Prima ogni VMC alzava il giro a turno: con N
    VMC gli elenchi si rifacevano 2N-1 volte invece di N (anche all'evento dopo)."""
    if (contato := hass.data.get(DATI_EVENTO_CONTATO)) is not None and contato[0] is evento:
        return contato[1]
    if evento.event_type == er.EVENT_ENTITY_REGISTRY_UPDATED:
        conta = membri_nel_registro(hass, evento.data)
    else:
        vecchio, nuovo = evento.data["old_state"], evento.data["new_state"]
        impara_membri(hass, evento.data["entity_id"], vecchio, nuovo)
        conta = cambio_per_elenco(vecchio, nuovo)
    if conta:
        nuovo_giro_elenchi(hass)
    hass.data[DATI_EVENTO_CONTATO] = (evento, conta)
    return conta


def _giro_calcolato(hass: HomeAssistant) -> list[Any]:
    """10.3.11 (N2): [chiave, lampadine a colori, gruppi che contengono ogni lampadina o None
    se non ancora calcolati, ``coperte`` delle lampadine scelte] del giro degli elenchi
    (``DATI_GIRO_CALCOLATO``); la chiave è il giro e se Home Assistant è avviato
    (``membri_per_elenco``)."""
    chiave = (hass.data.setdefault(DATI_GIRO_ELENCHI, [0])[0], hass.state is CoreState.running)
    calcolato = hass.data.get(DATI_GIRO_CALCOLATO)
    if calcolato is None or calcolato[0] != chiave:
        calcolato = hass.data[DATI_GIRO_CALCOLATO] = [chiave, lampadine_a_colori(hass), None, {}]
    return calcolato


def a_colori_del_giro(hass: HomeAssistant) -> list[str]:
    """10.3.11 (N2): ``lampadine_a_colori``, una volta per giro degli elenchi per tutte le VMC
    (non si cambia)."""
    a_colori: list[str] = _giro_calcolato(hass)[1]
    return a_colori


def contenitori_del_giro(hass: HomeAssistant) -> dict[str, set[str]]:
    """10.3.11 (N2): per lampadina, i gruppi che la contengono direttamente (``membri_per_elenco``
    di ogni luce di Home Assistant, di quelle viste da questo avvio e di quelle salvate prima),
    una volta per giro degli elenchi per tutte le VMC (prima ogni VMC rifaceva questo giro su
    tutte le luci, il costo più grande dell'elenco; non si cambia)."""
    calcolato = _giro_calcolato(hass)
    if calcolato[2] is None:
        contenitori: dict[str, set[str]] = {}
        gruppi = {stato.entity_id for stato in hass.states.async_all(DOMINIO_LUCE)}
        gruppi |= set(hass.data.get(DATI_MEMBRI, {}))
        gruppi |= set(hass.data.get(DATI_MEMBRI_SALVATI, {}))
        for gruppo in gruppi:
            for membro in membri_per_elenco(hass, gruppo):
                contenitori.setdefault(membro, set()).add(gruppo)
        calcolato[2] = contenitori
    risultato: dict[str, set[str]] = calcolato[2]
    return risultato


def coperte_del_giro(hass: HomeAssistant, lampadina: str, dentro: tuple[str, ...]) -> set[str]:
    """10.3.11 (N2): ``coperte`` con ``membri_per_elenco`` della lampadina scelta in una VMC
    (``dentro``: le lampadine della sua fotografia), una volta per giro degli elenchi per
    tutte le VMC (prima ogni VMC la rifaceva per le scelte di tutte le altre; non si cambia)."""
    gia: dict[tuple[str, tuple[str, ...]], set[str]] = _giro_calcolato(hass)[3]
    if (viste := gia.get((lampadina, dentro))) is None:
        viste = gia[(lampadina, dentro)] = coperte(hass, lampadina, dentro, membri_per_elenco)
    return viste


def membri_per_elenco(hass: HomeAssistant, lampadina: str) -> tuple[str, ...]:
    """10.3.9: per l'elenco delle lampadine, ``membri_diretti`` o, se non si sanno (gruppo
    non disponibile, sconosciuto o non ancora creato dopo un riavvio, che da allora Home
    Assistant non ha ancora mostrato con le sue lampadine), quelle salvate prima del riavvio
    (``DATI_MEMBRI_SALVATI``): un gruppo scelto in un'altra VMC con le lampadine senza
    corrente all'avvio nasconde lo stesso le sue lampadine. 10.3.11 (B3): non per un gruppo
    che a Home Assistant avviato non c'è più (``eliminata``, anche eliminato a Home Assistant
    spento: prima le lampadine salvate valevano fino al riavvio dopo).

    Limite (N4): per un gruppo di un'altra integrazione (non ``PIATTAFORMA_GRUPPI``) non
    disponibile valgono le lampadine viste l'ultima volta o salvate prima del riavvio: se
    cambiano mentre il gruppo non è disponibile, Home Assistant non lo dice finché il gruppo
    non torna; se non si sono mai viste (gruppo non disponibile da prima della 10.3.9, o da
    prima che Home Assistant lo mostri con le sue lampadine) non se ne sa nessuna e le
    lampadine restano negli altri elenchi finché il gruppo non torna (vale il blocco
    «Lampadina usata da un'altra VMC», ``USATA``): la scelta più sicura che resta, perché
    nascondere lampadine che forse non sono nel gruppo toglierebbe lampadine libere."""
    if membri := membri_diretti(hass, lampadina):
        return membri
    stato = hass.states.get(lampadina)
    if stato is not None and stato.state not in (STATE_UNAVAILABLE, STATE_UNKNOWN):
        return ()
    if stato is None and hass.state is CoreState.running and eliminata(hass, lampadina):
        return ()
    return hass.data.get(DATI_MEMBRI_SALVATI, {}).get(lampadina, ())


def membri_da_salvare(hass: HomeAssistant) -> dict[str, list[str]]:
    """10.3.9: le lampadine di ogni gruppo che si sa (``membri_per_elenco``: i gruppi di
    adesso, quelli visti da questo avvio e quelli salvati prima), per i dati di ripristino
    della scelta della lampadina; non i gruppi eliminati (senza stato e tolti, o disattivati,
    nel registro delle entità)."""
    registro = er.async_get(hass)
    gruppi = {stato.entity_id for stato in hass.states.async_all(DOMINIO_LUCE)}
    gruppi |= set(hass.data.get(DATI_MEMBRI, {})) | set(hass.data.get(DATI_MEMBRI_SALVATI, {}))
    salvare: dict[str, list[str]] = {}
    for gruppo in sorted(gruppi):
        if hass.states.get(gruppo) is None and (
            (voce := registro.async_get(gruppo)) is None or voce.disabled
        ):
            continue
        if membri := membri_per_elenco(hass, gruppo):
            salvare[gruppo] = list(membri)
    return salvare


def membri_salvati_validi(dati: Any) -> dict[str, tuple[str, ...]]:
    """10.3.9: le lampadine dei gruppi riprese dopo un riavvio: solo gruppi ``light.*`` con
    un elenco di ``light.*``."""
    if not isinstance(dati, dict):
        return {}
    validi: dict[str, tuple[str, ...]] = {}
    for gruppo, membri in dati.items():
        if (
            isinstance(gruppo, str)
            and gruppo.startswith(f"{DOMINIO_LUCE}.")
            and isinstance(membri, list)
            and (buoni := tuple(
                m for m in membri if isinstance(m, str) and m.startswith(f"{DOMINIO_LUCE}.")
            ))
        ):
            validi[gruppo] = buoni
    return validi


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


@cache
def rese_hue(colore: tuple[int, ...]) -> tuple[tuple[float, float], ...]:
    """10.3.12 (audit della 10.3.12, A3-N2): il colore ``colore`` del segnale come lo mostrano
    (``hs_color``) le lampadine Hue dei tre ``GAMUT_HUE``: Home Assistant lo manda in xy e il
    bridge lo porta al punto più vicino del triangolo della lampadina."""
    return tuple(
        color_util.color_xy_to_hs(*color_util.color_RGB_to_xy(*colore, gamut))
        for gamut in GAMUT_HUE
    )


def nel_cerchio(tinta: Any) -> tuple[float, float]:
    """10.3.12 (audit della 10.3.12, A3-N2): il colore ``tinta`` (``hs_color``) come punto del
    cerchio dei colori (la tinta come angolo, la saturazione come raggio)."""
    angolo = math.radians(float(tinta[0]))
    return float(tinta[1]) * math.cos(angolo), float(tinta[1]) * math.sin(angolo)


def gamut_riconosciuto(tinta: Any, colore: Iterable[int]) -> int | None:
    """10.3.13 (audit della 10.3.12 pubblicata, B3-N1): il gamut (``GAMUT_HUE``, l'indice) di una
    lampadina Hue che mostra il colore ``colore`` del segnale come ``tinta`` (``hs_color``, entro
    ``TOLLERANZA_RICONOSCIMENTO`` dalla resa, ``rese_hue``), fra quelli la cui resa non vale già
    come il colore (``colore_vicino``: il verde, l'azzurro e il rosso di una «gamut B»); None se
    non è nessuno."""
    colore = tuple(colore)
    for gamut, resa in enumerate(rese_hue(colore)):
        if (
            not colore_vicino(resa, colore)
            and math.dist(nel_cerchio(tinta), nel_cerchio(resa)) <= TOLLERANZA_RICONOSCIMENTO
        ):
            return gamut
    return None


def _uscite(punto: Any, gamut: Any) -> list[tuple[float, float]]:
    """10.3.13 (audit della 10.3.12 pubblicata, B3-N2): le direzioni (xy, lunghe 1) che
    escono dal triangolo ``gamut`` dal ``punto`` del suo bordo (entro ``BORDO_GAMUT``): la
    perpendicolare al lato o, a un vertice, quelle fra le perpendicolari dei suoi due lati.
    Nessuna se il punto è dentro."""
    vertici = (gamut.red, gamut.green, gamut.blue)
    normali: list[tuple[float, float]] = []
    for lato in range(3):
        a, b, terzo = vertici[lato], vertici[(lato + 1) % 3], vertici[(lato + 2) % 3]
        vicino = color_util.get_closest_point_to_line(a, b, punto)
        if color_util.get_distance_between_two_points(punto, vicino) > BORDO_GAMUT:
            continue
        nx, ny = b.y - a.y, a.x - b.x
        # verso fuori: dalla parte opposta al terzo vertice (in qualunque ordine i vertici)
        verso = math.copysign(1.0, -(nx * (terzo.x - a.x) + ny * (terzo.y - a.y)))
        lunghezza = math.hypot(nx, ny) * verso
        normali.append((nx / lunghezza, ny / lunghezza))
    if len(normali) < 2:
        return normali
    (ax, ay), (bx, by) = normali
    uscite = []
    for passo in range(9):
        frazione = passo / 8
        dx, dy = ax * (1 - frazione) + bx * frazione, ay * (1 - frazione) + by * frazione
        lunghezza = math.hypot(dx, dy)
        uscite.append((dx / lunghezza, dy / lunghezza))
    return uscite


@lru_cache(maxsize=1024)
def vicino_tagliato(xy: tuple[float, float], colore: tuple[int, ...], gamut: int) -> bool:
    """10.3.13 (audit della 10.3.12 pubblicata, B3-N2): il colore ``xy`` di una lampadina Hue del
    ``gamut`` (indice in ``GAMUT_HUE``) è un colore vicino a ``colore`` del segnale (che vale su
    una lampadina che mostra i colori pieni: ``colore_vicino``) che la lampadina non sa fare e
    che il bridge ha portato al punto più vicino del suo triangolo. Quel punto sta sul bordo e i
    colori che il bridge porta lì stanno sulle rette che ne escono (``_uscite``): si cercano fino
    a ``LUNGHEZZA_TAGLIO``, solo fra i colori che Home Assistant manda (``GAMUT_RICHIESTE``)."""
    punto = color_util.XYPoint(*xy)
    for dx, dy in _uscite(punto, GAMUT_HUE[gamut]):
        for passo in range(1, round(LUNGHEZZA_TAGLIO / PASSO_TAGLIO) + 1):
            fuori = (xy[0] + dx * passo * PASSO_TAGLIO, xy[1] + dy * passo * PASSO_TAGLIO)
            if not color_util.check_point_in_lamps_reach(fuori, GAMUT_RICHIESTE):
                # appena fuori: il colore pieno sul bordo dei colori di Home Assistant
                bordo = color_util.get_closest_point_to_point(fuori, GAMUT_RICHIESTE)
                if math.dist(bordo, fuori) > PASSO_TAGLIO:
                    continue
                fuori = bordo
            if colore_vicino(color_util.color_xy_to_hs(*fuori), colore):
                return True
    return False


def colore_vicino(
    tinta: Any, colore: Iterable[int], gamut: int | None = None, xy: Any = None
) -> bool:
    """Il colore ``tinta`` (``hs_color``) vale come ``colore`` del segnale: la tinta entro
    ``TOLLERANZA_TINTA`` dalla sua e (10.3.12, prima ``tinta_vicina``: solo la tinta) la
    saturazione da ``SATURAZIONE_MIN`` in su; mai fra le ``TINTE_DEI_BIANCHI`` (10.3.12, audit
    della 10.3.12, A3-N1: prima da una saturazione di 75): un bianco non vale come un colore.
    10.3.12 (audit della 10.3.12, A3-N2): per una lampadina in xy vale anche il colore come lo
    mostra una lampadina Hue (``rese_hue``, entro ``TOLLERANZA_RESA``): prima il verde e l'azzurro
    di una Hue «gamut B» valevano come un colore cambiato da altri, il colore si rimandava subito
    e le correzioni si consumavano.

    10.3.13 (audit della 10.3.12 pubblicata): ``gamut`` è il gamut che la lampadina in xy mostra
    davvero (``SegnaleLuminoso._gamut``, riconosciuto dal colore che scrive dopo un comando del
    segnale; None per le altre lampadine e per i modi non xy). Vale solo la resa di quel gamut
    (B3-N1: prima le rese dei tre gamut per ogni lampadina in xy: un verde-lime o un lavanda
    messi da altri su una Hue «gamut A» o «gamut C» o su una lampadina xy di un'altra marca non
    si rimettevano), anche fra le ``TINTE_DEI_BIANCHI`` (il rosso «gamut B», B3-N3); e (B3-N2) vale
    anche un colore che la lampadina mostra come mostra il colore del segnale (la tinta entro
    ``TOLLERANZA_TINTA`` e almeno la stessa saturazione, come la regola di base), se è un colore
    vicino portato dal bridge sul bordo del suo triangolo (``vicino_tagliato``, con il colore
    ``xy``): prima su una «gamut B» un azzurro vicino da 6 gradi verso il blu si rimetteva. Un
    colore meno saturo no: su una «gamut B» un azzurro vicino verso il verde è mostrato come un
    bianco freddo (da 6 gradi come uno da 11000 K) e un bianco non vale come un colore."""
    colore = tuple(colore)
    resa = None if gamut is None else rese_hue(colore)[gamut]
    if resa is not None and math.dist(nel_cerchio(tinta), nel_cerchio(resa)) <= TOLLERANZA_RESA:
        return True
    if TINTE_DEI_BIANCHI[0] <= float(tinta[0]) % 360 <= TINTE_DEI_BIANCHI[1]:
        return False
    if (
        gradi(tinta[0], color_util.color_RGB_to_hs(*colore)[0]) <= TOLLERANZA_TINTA
        and float(tinta[1]) >= SATURAZIONE_MIN
    ):
        return True
    return (
        resa is not None
        and xy is not None
        and gradi(tinta[0], resa[0]) <= TOLLERANZA_TINTA
        and float(tinta[1]) >= resa[1]
        and vicino_tagliato((float(xy[0]), float(xy[1])), colore, gamut)
    )


def gradi(prima: Any, dopo: Any) -> float:
    """10.3.13: i gradi fra le tinte ``prima`` e ``dopo`` (0-180, sul cerchio dei colori)."""
    distanza = abs(float(prima) - float(dopo)) % 360
    return min(distanza, 360 - distanza)


def luce_vicina(luce: Any, luminosita: int) -> bool:
    """La luminosità ``luce`` (0-255) è entro ``TOLLERANZA_LUMINOSITA`` da ``luminosita`` %."""
    return abs(float(luce) - round(luminosita * 255 / 100)) <= TOLLERANZA_LUMINOSITA


def come_mandata(
    stato: State, colore: tuple[int, int, int], luminosita: int, gamut: int | None = None
) -> bool:
    """Se la lampadina mostra il colore fisso mandato (``colore`` alla ``luminosita`` %):
    accesa, in un modo a colori, con il colore e la luminosità vicini (``colore_vicino``: tinta
    e, dalla 10.3.12, saturazione e il colore reso da una lampadina Hue; dalla 10.3.13 solo del
    ``gamut`` ricordato per la lampadina, se è in xy; ``luce_vicina``). Senza tinta o luminosità
    negli attributi vale come uguale."""
    attributi = stato.attributes
    if stato.state != STATE_ON or attributi.get(ATTR_COLOR_MODE) not in MODI_A_COLORI:
        return False
    tinta, luce = attributi.get(ATTR_HS_COLOR), attributi.get(ATTR_BRIGHTNESS)
    if tinta is None or luce is None:
        return True
    if attributi[ATTR_COLOR_MODE] != ColorMode.XY:
        gamut = None
    return colore_vicino(tinta, colore, gamut, attributi.get(ATTR_XY_COLOR)) and luce_vicina(
        luce, luminosita
    )


def mostra_il_colore(stato: State, dati: dict[str, Any], gamut: int | None = None) -> bool:
    """10.3.16 (verifica della Prova del 24-12-2026): la lampadina ``stato`` mostra davvero il
    colore che una chiamata del segnale (``dati``: ``rgb_color`` e ``brightness_pct``) le aveva
    mandato: accesa, in un modo a colori, con la tinta e la luminosità scritte e vicine
    (``colore_vicino``, del ``gamut`` ricordato o, in xy, come lo rende una lampadina Hue:
    ``gamut_riconosciuto``; ``luce_vicina``, qualsiasi con una transizione: nel respiro la
    luminosità è di passaggio). Più stretto di ``Chiamata.coerente`` (che vale anche per uno
    stato a pezzi o con gli attributi di prima) e di ``come_mandata``: per ``_vigilata`` una
    lampadina accesa dalla sua app senza colore o con i colori di prima non è un battito."""
    colore, luminosita = dati.get(ATTR_RGB_COLOR), dati.get(ATTR_BRIGHTNESS_PCT)
    attributi = stato.attributes
    if (
        colore is None
        or luminosita is None
        or stato.state != STATE_ON
        or attributi.get(ATTR_COLOR_MODE) not in MODI_A_COLORI
    ):
        return False
    tinta, luce = attributi.get(ATTR_HS_COLOR), attributi.get(ATTR_BRIGHTNESS)
    if tinta is None or luce is None:
        return False
    in_xy = attributi[ATTR_COLOR_MODE] == ColorMode.XY
    return (
        colore_vicino(tinta, colore, gamut if in_xy else None, attributi.get(ATTR_XY_COLOR))
        or (in_xy and gamut_riconosciuto(tinta, colore) is not None)
    ) and (ATTR_TRANSITION in dati or luce_vicina(luce, luminosita))


def gruppo_di_un_integrazione(hass: HomeAssistant, lampadina: str) -> bool:
    """10.3.11: il gruppo ``lampadina`` è di un'integrazione (Hue, ZHA, MQTT...): un comando al
    gruppo arriva al bridge come un solo messaggio per tutte le sue lampadine, anche per quelle
    disattivate in Home Assistant. Non un gruppo di luci di Home Assistant (``PIATTAFORMA_GRUPPI``,
    che Home Assistant manda comunque a ogni sua lampadina) né un gruppo senza voce nel registro
    delle entità (senza unique_id: non si sa di chi è)."""
    voce = er.async_get(hass).async_get(lampadina)
    return voce is not None and voce.platform != PIATTAFORMA_GRUPPI


def gruppo_vuoto(stato: State | None) -> bool:
    """10.3.11: ``stato`` è di un gruppo che adesso non ha lampadine (l'elenco delle sue
    lampadine c'è, vuoto: per esempio un gruppo ZHA o MQTT a cui l'utente non ha ancora
    aggiunto lampadine)."""
    return stato is not None and any(
        isinstance(stato.attributes.get(attributo), list | tuple | set | frozenset)
        for attributo in ATTRIBUTI_MEMBRI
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
    fotografie valide delle sue lampadine (``MEMBRI``, senza altri gruppi dentro). 10.3.7:
    e le sue lampadine spente a mano (``SPENTE``, solo lampadine)."""
    foto = _fotografia_valida(dati)
    if foto is None:
        return None
    if isinstance(membri := dati.get(MEMBRI), list | tuple):
        foto[MEMBRI] = [m for m in map(_fotografia_valida, membri) if m is not None]
    if isinstance(spente := dati.get(SPENTE), list | tuple):
        foto[SPENTE] = [
            s for s in spente if isinstance(s, str) and s.startswith(f"{DOMINIO_LUCE}.")
        ]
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
    delle entità, anche fra le lampadine di un gruppo (``MEMBRI``; 10.3.7: anche fra quelle
    spente a mano, ``SPENTE``)."""
    rinominata = dict(foto)
    if foto[ATTR_ENTITY_ID] == vecchio:
        rinominata[ATTR_ENTITY_ID] = nuovo
    if MEMBRI in foto:
        rinominata[MEMBRI] = [rinomina(membro, vecchio, nuovo) for membro in foto[MEMBRI]]
    if SPENTE in foto:
        rinominata[SPENTE] = [nuovo if s == vecchio else s for s in foto[SPENTE]]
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


@dataclass
class Chiamata:
    """10.3.11: una chiamata del segnale alla lampadina (``SegnaleLuminoso._luce``), per
    riconoscere i cambi che ne vengono (``SegnaleLuminoso._nostro``): il servizio, i dati, le
    lampadine che raggiunge (la lampadina e, per un gruppo, le sue lampadine) e quando è
    finita (None: in corso)."""

    servizio: str
    dati: dict[str, Any]
    lampadine: frozenset[str]
    finita: float | None = None
    compito: asyncio.Task[bool] | None = field(default=None, compare=False, repr=False)
    """10.3.16: il task della chiamata (le chiamate dopo alla stessa lampadina lo aspettano)."""

    def coerente(
        self, vecchio: State | None, nuovo: State, gamut: int | None = None
    ) -> bool:
        """Il cambio da ``vecchio`` a ``nuovo`` può venire dalla chiamata: spenta per uno
        spegnimento, accesa per un'accensione (anche ogni stato acceso per la chiamata che
        rimette la lampadina com'era, ``ripristino``) e, per un colore del segnale
        (``_accendi``: ``rgb_color`` e ``brightness_pct``), niente che si
        allontani da quello mandato: il modo, la tinta e (senza transizione: nel respiro la
        luminosità è di passaggio) la luminosità, se cambiano, vanno a quelli mandati
        (``colore_vicino``, dalla 10.3.12 anche con la saturazione: un bianco non è il rosso
        mandato, e il colore reso da una lampadina Hue in xy vale come quello mandato;
        ``luce_vicina``; una lampadina può dire il suo stato a pezzi, prima
        acceso e poi luminosità e colore). Il modo e la tinta solo per una lampadina a colori:
        una lampadina bianca dentro un gruppo riceve il colore come una temperatura di bianco
        (Home Assistant lo converte). 10.3.13 (audit della 10.3.12 pubblicata, B3-N1): in xy
        vale la resa del ``gamut`` ricordato per la lampadina (``SegnaleLuminoso._gamut``) e,
        per riconoscerlo, la resa esatta di un gamut Hue (``gamut_riconosciuto``, entro
        ``TOLLERANZA_RICONOSCIMENTO``), solo finché la lampadina non ha già mostrato il colore
        mandato con lo stesso Context (``_gia_mostrato``: dopo, un altro colore viene dalla sua
        app); prima le rese dei tre gamut entro ``TOLLERANZA_RESA`` per ogni lampadina in xy
        (un verde-lime scritto dalla sua app entro 5 s da un comando valeva come il verde
        mandato)."""
        if self.servizio == "turn_off":
            return nuovo.state == STATE_OFF
        if nuovo.state != STATE_ON:
            return False
        colore = self.dati.get(ATTR_RGB_COLOR)
        if colore is None or ATTR_BRIGHTNESS_PCT not in self.dati:
            # la lampadina rimessa com'era (``ripristino``; 10.3.12, audit della 10.3.12,
            # A3-N3: anche quella con il colore in rgb, che non ha ``brightness_pct``: prima
            # valeva come un colore del segnale e la luminosità cambiata dava KeyError)
            return True
        prima, dopo = (vecchio.attributes if vecchio is not None else {}), nuovo.attributes

        def cambiato(chiave: str) -> Any:
            valore = dopo.get(chiave)
            return valore if valore is not None and valore != prima.get(chiave) else None

        if a_colori(nuovo):
            modo, tinta = cambiato(ATTR_COLOR_MODE), cambiato(ATTR_HS_COLOR)
            in_xy = dopo.get(ATTR_COLOR_MODE) == ColorMode.XY
            if (modo is not None and modo not in MODI_A_COLORI) or (
                tinta is not None
                and not colore_vicino(
                    tinta, colore, gamut if in_xy else None, dopo.get(ATTR_XY_COLOR)
                )
                and not (
                    in_xy
                    and not _gia_mostrato(vecchio, nuovo, colore, gamut)
                    and gamut_riconosciuto(tinta, colore) is not None
                )
            ):
                return False
        return (
            ATTR_TRANSITION in self.dati
            or (luce := cambiato(ATTR_BRIGHTNESS)) is None
            or luce_vicina(luce, self.dati[ATTR_BRIGHTNESS_PCT])
        )


@dataclass
class Vigilata:
    """10.3.16: una lampadina appena rimessa com'era (o spenta) che il segnale guarda ancora
    fino a ``scadenza`` (``VIGILANZA_SECONDI``): la sua fotografia, le chiamate con un colore
    che le aveva mandato e quante volte l'ha già rimessa."""

    foto: Fotografia
    scadenza: float
    chiamate: list[Chiamata]
    volte: int = 0


def _gia_mostrato(
    vecchio: State | None, nuovo: State, colore: Iterable[int], gamut: int | None
) -> bool:
    """10.3.13 (audit della 10.3.12 pubblicata, B3-N1): la lampadina, nello stato ``vecchio``
    con lo stesso Context di ``nuovo`` (la stessa chiamata), mostrava già il ``colore`` mandato
    (``colore_vicino`` con il ``gamut`` ricordato, che quello stato ha già fatto imparare):
    un colore diverso dopo, anche se è la resa di un gamut, viene dalla sua app (Home
    Assistant dà il Context della chiamata a ogni stato entro 5 s), non dal bridge che rende
    il colore. 10.3.14 (audit della 10.3.13 pubblicata, C3-N1): non il colore chiesto scritto
    da un'integrazione «ottimista» (``_chiesto``)."""
    if vecchio is None or vecchio.context.id != nuovo.context.id:
        return False
    tinta, xy = vecchio.attributes.get(ATTR_HS_COLOR), vecchio.attributes.get(ATTR_XY_COLOR)
    return (
        tinta is not None
        and not _chiesto(xy, colore)
        and colore_vicino(tinta, colore, gamut, xy)
    )


def _chiesto(xy: Any, colore: Iterable[int]) -> bool:
    """10.3.14 (audit della 10.3.13 pubblicata, C3-N1): il colore ``xy`` è il ``colore`` del
    segnale come lo chiede Home Assistant a una lampadina in xy (3 decimali), non ancora portato
    nel triangolo della lampadina: lo scrive un'integrazione «ottimista» (ZHA, MQTT) prima del
    colore che la lampadina mostra davvero, che arriva dopo con lo stesso Context. Prima quel
    colore vero, la resa di una Hue «gamut B», sembrava cambiato dalla sua app
    (``_gia_mostrato``): a ogni colore 1 comando più le 3 correzioni, poi un colore messo da
    un'app restava."""
    return xy is not None and tuple(round(float(v), 3) for v in xy) == (
        color_util.color_RGB_to_xy(*colore)
    )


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
        com'erano appena tornano disponibili (al prossimo controllo, ``_valuta``; 10.3.7:
        anche con la VMC tolta, ``lascia``)."""
        self._led = f"sensor.vmc_{nome}_stato_led_interfaccia"
        self._velocita = (
            f"sensor.vmc_{nome}_status_ventola_lettura_codice_interpretato_interfaccia"
        )
        self._ip = f"sensor.vmc_{nome}_status_ip_interfaccia"
        self._spie = [
            entity_id_nativo(f"spia_velocita_{spia}", nome) for spia in SPIE_VELOCITA
        ]
        self._comando_non_eseguito = entity_id_nativo(SPIA_COMANDO_NON_ESEGUITO, nome)
        self._nome_status = f"sensor.vmc_{nome}_nome_status"
        self._finestra = entity_id("switch", OGGETTO_FINESTRA, nome)
        self._pannello = entity_id_nativo(PANNELLO_OPZIONI, nome)
        self._finestre = [entity_id_nativo(oggetto, nome) for oggetto in FINESTRE_OPZIONI]
        self._id_notifica = NOTIFICA_ID.format(nome=nome)
        self._notifica_mostrata = False
        """10.3.9: la notifica per scegliere la lampadina c'è (``_notifiche_cambiate``)."""
        self._testo_notificato = ""
        self._elenco: tuple[tuple[Any, ...], tuple[str, ...]] | None = None
        """10.3.9: l'ultimo elenco delle lampadine con la sua chiave (``_chiave_elenco``)."""
        self._avviato = False
        self._mostrata: tuple[str, Situazione, int] | None = None
        self._ritmo: asyncio.Task[None] | None = None
        self._prova: asyncio.Task[None] | None = None
        self._lampadina_prova: str | None = None
        self._pausa: tuple[str, str] | None = None
        self._correzioni: dict[str, int] = {}
        """Le volte che il colore fisso mostrato è stato rimesso (``CORREZIONI_MAX``), per
        lampadina (10.3.11: prima una sola volta per tutto il gruppo: un cambio d'altri su un
        gruppo di 4 lampadine ne lasciava una del colore sbagliato)."""
        self._gamut: dict[str, int] = {}
        """10.3.13 (audit della 10.3.12 pubblicata, B3-N1): per lampadina in xy, il gamut Hue
        (indice in ``GAMUT_HUE``) con cui mostra i colori del segnale, riconosciuto dal colore
        che scrive dopo un comando del segnale (``_impara``): conta per i cambi d'altri
        (``come_mandata``) e per quelli che vengono dalle chiamate del segnale
        (``Chiamata.coerente``). Senza: la lampadina mostra i colori pieni o come una Hue «gamut
        A» o «gamut C» (che valgono già come i colori del segnale), nessuna resa in più.
        10.3.14 (audit della 10.3.13 pubblicata, C3-N1): anche dallo stato che la lampadina
        mostra a chiamata finita (``_impara_a_fine``: dopo un riavvio), dalla resa che una
        lampadina di un gruppo di un'integrazione scrive dopo la chiamata al gruppo
        (``_resa_dal_gruppo``) e da quella che un'integrazione «ottimista» scrive dopo il colore
        chiesto (``_chiesto``)."""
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
        nell'elenco dei segnali finché la tiene (``RILASCIO_SECONDI`` dopo la chiamata;
        10.3.7: anche finché una sua fotografia è in attesa, ``in_attesa``)."""
        self._ultima: tuple[str, Situazione, int] | None = None
        """L'ultimo colore mostrato (anche dopo un ritmo fermato), per il conto delle
        correzioni."""
        self._chiamate: dict[str, Chiamata] = {}
        """10.3.11: le chiamate alla lampadina in corso o finite da meno di
        ``RICORDO_CHIAMATE_SECONDI``, per Context, nell'ordine (``_nostro``; prima solo i
        Context delle ultime 50)."""
        self._in_corso: dict[str, list[Chiamata]] = {}
        """10.3.11: per lampadina (anche di un gruppo chiamato), le chiamate in corso."""
        self._vigilate: dict[str, Vigilata] = {}
        """10.3.16: le lampadine appena rimesse com'erano che il segnale guarda ancora."""
        self._colori_mandati: dict[str, list[Chiamata]] = {}
        """10.3.16: per lampadina, le chiamate con un colore che le aveva mandato, ricordate
        quando parte la chiamata che la rimette com'era (per ``_vigilate``)."""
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
        controllo (e quello della notifica) a Home Assistant avviato. 10.3.7: le fotografie
        in attesa della VMC tolta con lo stesso nome (ricaricata o riattivata) passano a
        questa, che le rimette com'erano (o riprende il segnale) al primo controllo."""
        for vecchio in self._segnali():
            if vecchio.nome == self.nome and vecchio._lasciata:
                for lampadina, foto in vecchio.in_attesa.items():
                    self.in_attesa.setdefault(lampadina, foto)
                vecchio.in_attesa.clear()
                vecchio._controlla_tenuta()
        seguiti = TrackStates(
            all_states=False,
            entities={
                self._led,
                self._velocita,
                self._ip,
                *self._spie,
                self._comando_non_eseguito,
                self._finestra,
                self._pannello,
                *self._finestre,
            },
            domains={DOMINIO_LUCE},
        )
        self._togli.append(
            async_track_state_change_filtered(self.hass, seguiti, self._cambio).async_remove
        )
        # 10.3.11: ogni luce rinominata, eliminata o disattivata nel registro delle entità (le
        # lampadine ricordate dei gruppi e gli elenchi; prima di _cambio_nel_registro, che
        # trova le lampadine dei gruppi già sul nome nuovo)
        self._togli.append(
            self.hass.bus.async_listen(
                er.EVENT_ENTITY_REGISTRY_UPDATED, self._luce_nel_registro, _di_una_luce
            )
        )
        # 10.3.2: una lampadina del segnale rinominata nel registro delle entità (10.3.7: o
        # il gruppo della fotografia eliminato)
        self._togli.append(
            self.hass.bus.async_listen(
                er.EVENT_ENTITY_REGISTRY_UPDATED,
                self._cambio_nel_registro,
                self._del_segnale_nel_registro,
            )
        )
        self._togli.append(async_track_time_change(self.hass, self._minuto, second=0))
        self._togli.append(async_at_started(self.hass, self._partito))
        nuovo_giro_elenchi(self.hass)  # 10.3.9: lampadine arrivate prima dell'avvio
        # 10.3.9: se la sua notifica c'è (il testo si riscrive quando cambiano gli elenchi)
        self._togli.append(
            persistent_notification.async_register_callback(
                self.hass, self._notifiche_cambiate
            )
        )
        self._segnali().append(self)
        # 10.3.9: la sua lampadina sparisce dagli altri elenchi e il suo elenco perde le
        # lampadine delle VMC partite prima (all'avvio di Home Assistant le entità di tutte
        # le VMC arrivano prima dei motori)
        self.avvisa_gli_elenchi()
        self._avvisa_entita()

    @callback
    def _partito(self, _hass: HomeAssistant) -> None:
        """Il primo controllo, a Home Assistant avviato. 10.3.10: prima le lampadine tolte a
        Home Assistant spento dal gruppo della fotografia ripresa tornano com'erano
        (``_gruppo_cambiato``)."""
        self._avviato = True
        self._controlla_notifica(avvisa=True)
        if self.fotografia is not None and MEMBRI in self.fotografia:
            self._gruppo_cambiato(self.fotografia[ATTR_ENTITY_ID])
        self._valuta()

    @callback
    def lascia(self) -> None:
        """10.3.1: la VMC eliminata, disattivata o ricaricata (non all'arresto di Home
        Assistant, ``ferma``): la lampadina torna com'era e la notifica si toglie. Dopo una
        ricarica il segnale riparte con una fotografia nuova. 10.3.2: le altre VMC che hanno
        scelto una lampadina di questa VMC la prendono subito (la pausa: la lampadina è già
        come la vuole chi l'ha spenta) o, quella che torna com'era, ``RILASCIO_SECONDI`` dopo
        la fine della chiamata che la rimette (fino ad allora la VMC resta nell'elenco dei
        segnali: ``_lasciata``). Le fotografie in attesa restano nei dati di ripristino.
        10.3.7: ogni lampadina della VMC torna com'era come senza una lampadina scelta
        (``_lascia_le_altre``, anche un gruppo eliminato: ``_pronta``); quella che non si può
        rimettere adesso (non disponibile, o con la chiamata non riuscita) resta in attesa e
        la VMC tolta la tiene e la rimette com'era appena torna disponibile (``_aspetta``) o
        al nuovo tentativo, ogni ``RIPROVA_SECONDI`` (prima la fotografia restava nei dati di
        ripristino di una VMC che non c'era più e la lampadina restava del colore del
        segnale). Ricaricata o riattivata, la VMC nuova riprende le sue fotografie in attesa
        (``avvia``). Limite: se Home Assistant si riavvia prima che la lampadina torni, la
        fotografia di una VMC eliminata si perde (come prima)."""
        if self.hass.is_stopping:
            self.ferma()
            return
        persistent_notification.async_dismiss(self.hass, self._id_notifica)
        self._smetti()
        self._lasciata = True
        self.avvisa_gli_elenchi()  # 10.3.9: la sua lampadina torna negli altri elenchi
        self._aspetta()
        self._rimetti_tutte()

    @callback
    def _aspetta(self) -> None:
        """10.3.7: la VMC tolta segue le lampadine (una che torna disponibile si rimette
        com'era, ``_torna``) e l'arresto di Home Assistant (si ferma, ``ferma``), finché tiene
        una lampadina."""
        self._togli.append(
            async_track_state_change_filtered(
                self.hass, TrackStates(False, set(), {DOMINIO_LUCE}), self._torna
            ).async_remove
        )
        self._togli.append(
            self.hass.bus.async_listen(EVENT_HOMEASSISTANT_STOP, self._arresto)
        )

    @callback
    def _torna(self, evento: Event[EventStateChangedData]) -> None:
        """10.3.7: una lampadina tornata disponibile (o nuova): la VMC tolta rimette com'erano
        le lampadine in attesa che adesso si può."""
        vecchio = evento.data["old_state"]
        if vecchio is None or vecchio.state == STATE_UNAVAILABLE:
            self._rimetti_tutte()

    @callback
    def _arresto(self, _evento: Event) -> None:
        self.ferma()

    @callback
    def _rimetti_tutte(self) -> None:
        """10.3.7: la VMC tolta rimette com'erano tutte le sue lampadine che adesso si può
        (come senza una lampadina scelta, ``_lascia_le_altre``), poi le altre VMC
        ricontrollano (``_controlla_tenuta``)."""
        self._lascia_le_altre(AGGIORNA_ELENCO)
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
        """Fuori dall'elenco dei segnali: le altre VMC non la vedono più (10.3.9: e la sua
        lampadina torna nei loro elenchi)."""
        if self in (segnali := self._segnali()):
            segnali.remove(self)
            if not self.hass.is_stopping:  # all'arresto le scelte restano come sono
                self.avvisa_gli_elenchi()

    # --- impostazioni --------------------------------------------------------------------

    @callback
    def imposta(self, valori: Mapping[str, Any], contesto: Context | None = None) -> None:
        """Nuovi valori delle impostazioni (dalle entità, dal Profilo, dagli agganci): le
        entità si riscrivono, poi notifica e lampadina. La notifica per scegliere la lampadina
        compare (con la VMC ON-Line, ``_controlla_notifica``) accendendo Invio senza una
        lampadina e (10.3.12, audit della 10.3.11, A3-R1) scegliendo «Aggiorna Elenco
        Lampadine» con Invio su ON: prima solo accendendo Invio, e la lampadina liberata
        lasciava la VMC senza lampadina e senza notifica fino al prossimo avviso (VMC di nuovo
        ON-Line, avvio, Aggiorna Sensori)."""
        accesa = valori.get(OGGETTO_INVIO) is True and not self.valori[OGGETTO_INVIO]
        spenta = valori.get(OGGETTO_INVIO) is False and self.valori[OGGETTO_INVIO]
        self.valori.update(valori)
        if spenta:
            # 10.3.11 (audit della 10.3.9, N1): Invio su OFF dall'interruttore ferma anche la
            # Prova, come il Panic Button (prima la Prova andava avanti fino alla fine e la
            # lampadina si spegneva solo allora, fino a 24 s dopo)
            self._ferma_prova()
            self._fotografia_spenta()
        self._avvisa_entita(contesto)
        if OGGETTO_LAMPADINA in valori:
            self.avvisa_gli_elenchi(contesto)  # 10.3.9
        if OGGETTO_INVIO in valori or OGGETTO_LAMPADINA in valori:
            self._controlla_notifica(
                avvisa=accesa or valori.get(OGGETTO_LAMPADINA) == AGGIORNA_ELENCO
            )
        self._valuta(contesto)

    @callback
    def _fotografia_spenta(self) -> None:
        """10.3.1: Invio Segnale Luminoso su OFF (anche dal Panic Button) spegne la lampadina
        del segnale invece di rimetterla com'era (se ora non risponde, si spegne appena torna:
        la «fotografia» diventa «spenta»). 10.3.7: per un gruppo lampadina per lampadina,
        anche quella che adesso non risponde (prima la fotografia «spenta» perdeva le
        lampadine del gruppo: quella senza corrente restava accesa del colore del segnale
        quando tornava); quelle spente a mano restano come le ha lasciate l'utente. Senza
        fotografia (la lampadina non mostra il segnale né la Prova) non cambia nulla.
        10.3.12: un metodo a sé (prima dentro ``imposta``), anche per il Panic Button durante
        la Prova con Invio già su OFF (``_panico``)."""
        if (foto := self.fotografia) is None:
            return
        self.fotografia = {ATTR_ENTITY_ID: foto[ATTR_ENTITY_ID], ACCESA: False}
        if MEMBRI in foto:
            self.fotografia[MEMBRI] = [
                {ATTR_ENTITY_ID: membro[ATTR_ENTITY_ID], ACCESA: False}
                for membro in foto[MEMBRI]
            ]
        if SPENTE in foto:  # 10.3.11: per il comando al gruppo (``_rimetti``)
            self.fotografia[SPENTE] = list(foto[SPENTE])

    def opzioni_lampadina(self) -> list[str]:
        """«Aggiorna Elenco Lampadine», poi le lampadine a colori (più quella scelta anche
        se adesso manca: all'avvio la lampadina può arrivare dopo). 10.3.9 (richiesta del
        proprietario): senza quelle che hanno qualcosa in comune (``coperte``) con la
        lampadina scelta in un'altra VMC (``_scelte_altrove``); quella scelta in questa VMC
        resta sempre, anche se l'ha scelta anche un'altra VMC prima della 10.3.9. L'elenco si
        rifà solo quando può cambiare (``_chiave_elenco``): la revisione della 10.3.9 ha
        misurato, a ogni cambio di una lampadina, 4-9 volte il tempo della 10.3.8 rifacendolo
        sempre (il costo misurato di adesso: ``_nascoste``)."""
        chiave = self._chiave_elenco()
        if self._elenco is not None and self._elenco[0] == chiave:
            return list(self._elenco[1])
        nascoste = self._nascoste()
        lampadine = {
            lampadina
            for lampadina in a_colori_del_giro(self.hass)  # 10.3.11: una volta per giro
            if lampadina not in nascoste
        }
        if (scelta := self.valori[OGGETTO_LAMPADINA]) != AGGIORNA_ELENCO:
            lampadine.add(scelta)
        elenco = (AGGIORNA_ELENCO, *sorted(lampadine))
        self._elenco = (chiave, elenco)
        return list(elenco)

    def _chiave_elenco(self) -> tuple[Any, ...]:
        """10.3.9: tutto quello da cui dipende l'elenco, tranne le lampadine stesse: il giro
        degli elenchi (``DATI_GIRO_ELENCHI``: cambi delle lampadine che contano), la scelta di
        questa VMC e, per ogni altra VMC, motore, tolta o no, scelta e lampadine della sua
        fotografia. 10.3.11: e se Home Assistant è avviato (``membri_per_elenco``)."""
        return (
            self.hass.data.setdefault(DATI_GIRO_ELENCHI, [0])[0],
            self.hass.state is CoreState.running,
            self.valori[OGGETTO_LAMPADINA],
            tuple(
                (
                    id(altra),
                    altra._lasciata,
                    (scelta := altra.valori[OGGETTO_LAMPADINA]),
                    tuple(altra._membri_fotografati(scelta)),
                )
                for altra in self._segnali()
                if altra is not self
            ),
        )

    def _nascoste(self) -> set[str]:
        """10.3.9: le lampadine che hanno qualcosa in comune con quelle scelte nelle altre VMC
        (``_scelte_altrove``): quelle e i gruppi che le contengono, anche attraverso i gruppi
        dentro i gruppi: dalle lampadine scelte altrove si sale ai gruppi che le contengono
        (``contenitori_del_giro``: un giro sulle lampadine di ogni gruppo,
        ``membri_per_elenco``).

        Costo misurato (revisione della 10.3.11: 200 luci, 30 gruppi, 5 VMC, tempo di CPU per
        evento con i 5 motori, mediana di 4 prove): nella 10.3.9 e nella 10.3.10 il cambio di
        una lampadina rifaceva gli elenchi 2N-1 volte (N VMC) e ogni elenco rifaceva il giro su
        tutte le luci e sulle scelte delle altre VMC: 3,0 ms per una lampadina che diventa (non)
        disponibile, 3,9 ms per un gruppo che cambia lampadine, 5,0 ms per una scelta. Dalla
        10.3.11 una volta per VMC (``conta_per_elenco``) e il giro una volta per tutte
        (``contenitori_del_giro``, ``coperte_del_giro``): 0,7 ms, 0,9 ms e 1,5 ms (la 10.3.8,
        che non nascondeva nulla: 0,6 ms). Un cambio di luminosità o di colore non rifà
        l'elenco: 0,1 ms in tutto (10.3.8: 0,6 ms)."""
        if not (occupate := self._scelte_altrove()):
            return set()
        contenitori = contenitori_del_giro(self.hass)
        nascoste = set(occupate)
        da_vedere = list(occupate)
        while da_vedere:
            for gruppo in contenitori.get(da_vedere.pop(), ()):
                if gruppo not in nascoste:
                    nascoste.add(gruppo)
                    da_vedere.append(gruppo)
        return nascoste

    def _scelte_altrove(self) -> set[str]:
        """10.3.9: le lampadine scelte nelle altre VMC con, per i gruppi, tutto quello che c'è
        dentro (``coperte``, anche le lampadine della loro fotografia: valgono con il gruppo
        non disponibile o dopo un riavvio), anche con Invio spento. Non quella della VMC
        tolta (``lascia``), che resta nell'elenco dei segnali solo per rimettere com'erano le
        sue lampadine. Le lampadine di un gruppo non disponibile dopo un riavvio sono quelle
        salvate prima (``membri_per_elenco``); quelle di un gruppo eliminato non contano più
        (prima restavano nascoste fino al riavvio)."""
        occupate: set[str] = set()
        for altra in self._segnali():
            scelta = altra.valori[OGGETTO_LAMPADINA]
            if altra is self or altra._lasciata or scelta == AGGIORNA_ELENCO:
                continue
            if altra._eliminato(scelta):
                occupate.add(scelta)
                continue
            occupate |= coperte_del_giro(  # 10.3.11: una volta per giro
                self.hass, scelta, tuple(altra._membri_fotografati(scelta))
            )
        return occupate

    @callback
    def avvisa_gli_elenchi(self, contesto: Context | None = None) -> None:
        """10.3.9: gli elenchi delle lampadine delle altre VMC si riscrivono (la scelta di
        questa VMC è cambiata, la VMC è partita o è stata tolta), e con loro il testo della
        notifica per scegliere la lampadina, se c'è (``_riscrivi_notifica``)."""
        for altra in self._segnali():
            if altra is not self:
                altra._avvisa_entita(contesto)
                altra._riscrivi_notifica()

    @callback
    def profilo(self, contesto: Context | None = None) -> None:
        """Il Profilo Segnale Luminoso: Invio Segnale Luminoso su ON (10.3.1), Ora Inizio
        08:00, Ora Fine 21:00, Luminosità 60, «Tutti gli Stati»; la lampadina resta quella
        scelta (senza una lampadina la notifica per sceglierla compare solo se Invio era
        spento e con la VMC ON-Line, ``imposta`` e ``_controlla_notifica``)."""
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
        il suo Booleans Off. 10.3.12 (audit della 10.3.11, A3-R2): la lampadina che mostra
        la Prova si spegne anche con Invio già su OFF (prima tornava com'era: senza il
        passaggio di Invio da ON a OFF ``imposta`` non rendeva «spenta» la fotografia)."""
        if self._ferma_prova():
            self._fotografia_spenta()
        self.imposta({OGGETTO_INVIO: False})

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
            self._crea_notifica()

    def _testo_notifica(self) -> str:
        """Il testo della notifica: nessuna lampadina a colori, 10.3.9 tutte scelte in altre
        VMC (l'elenco è vuoto), o da scegliere."""
        if not a_colori_del_giro(self.hass):
            return NOTIFICA_NESSUNA
        if self.opzioni_lampadina() == [AGGIORNA_ELENCO]:
            return NOTIFICA_TUTTE_USATE
        return NOTIFICA_DA_SCEGLIERE

    @callback
    def _crea_notifica(self) -> None:
        self._testo_notificato = self._testo_notifica()
        persistent_notification.async_create(
            self.hass,
            self._testo_notificato,
            f'VMC "{self._stato(self._nome_status)}"',
            self._id_notifica,
        )

    @callback
    def _notifiche_cambiate(
        self,
        tipo: persistent_notification.UpdateType,
        notifiche: Mapping[str, Any],
    ) -> None:
        """10.3.9: la notifica di questa VMC compare o si toglie (anche tolta dall'utente)."""
        if self._id_notifica in notifiche:
            self._notifica_mostrata = tipo != persistent_notification.UpdateType.REMOVED

    @callback
    def _riscrivi_notifica(self) -> None:
        """10.3.9: la notifica che c'è ancora riprende il testo giusto quando cambiano gli
        elenchi (un'altra VMC prende l'ultima lampadina libera o ne lascia una) o le
        lampadine a colori. Una notifica tolta dall'utente non torna."""
        if self._notifica_mostrata and self._testo_notifica() != self._testo_notificato:
            self._crea_notifica()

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
            # 10.3.9 (10.3.11: una volta per evento, prima del segnale)
            conta_per_elenco(self.hass, evento)
            self._luce_cambiata(entity_id, vecchio, nuovo)
            if nuovo is None and vecchio is not None:
                self._luce_sparita(entity_id, vecchio)  # 10.3.11
            self._avvisa_entita(evento.context)  # l'elenco delle lampadine
            self._riscrivi_notifica()  # 10.3.9
        self._valuta(evento.context)

    @callback
    def _luce_nel_registro(self, evento: Event[er.EventEntityRegistryUpdatedData]) -> None:
        """10.3.11: una luce rinominata, eliminata o disattivata nel registro delle entità: le
        lampadine ricordate dei gruppi (``conta_per_elenco``, ``membri_nel_registro``), poi
        l'elenco delle lampadine e il testo della notifica e, per un gruppo dentro il gruppo
        della fotografia, le sue lampadine (``_luce_sparita``)."""
        if conta_per_elenco(self.hass, evento):  # non una voce nuova o un nome visibile
            dati = evento.data
            self._luce_sparita(dati.get("old_entity_id", dati["entity_id"]))
            self._avvisa_entita(evento.context)
            self._riscrivi_notifica()

    @callback
    def _luce_sparita(self, entity_id: str, vecchio: State | None = None) -> None:
        """10.3.11 (B3, gemella nel segnale): una luce tolta da Home Assistant (eliminata,
        disattivata, rinominata; ``vecchio``: il suo ultimo stato, se è tolto lo stato, None
        per la voce tolta dal registro delle entità). Se era un gruppo dentro il gruppo della
        fotografia (con lampadine nell'ultimo stato; dal registro: non una lampadina della
        fotografia), le sue lampadine non sono più nel gruppo (Home Assistant scrive ancora il
        suo nome fra quelle del gruppo, ma senza lampadine dentro): tornano subito com'erano ed
        escono dalla fotografia come una lampadina tolta dal gruppo (``_gruppo_cambiato``,
        10.3.10). Prima restavano del colore del segnale fino alla fine, e fino ad allora della
        VMC. Non una lampadina del gruppo rinominata o eliminata (resta nella fotografia, come
        prima)."""
        foto = self.fotografia
        if foto is None or MEMBRI not in foto:
            return
        lampadina = foto[ATTR_ENTITY_ID]
        if vecchio is not None:
            gruppo = bool(_membri_scritti(entity_id, vecchio.attributes))
        else:
            gruppo = entity_id not in {m[ATTR_ENTITY_ID] for m in foto[MEMBRI]}.union(
                foto.get(SPENTE, ())
            )
        if gruppo and entity_id != lampadina and entity_id in coperte(self.hass, lampadina):
            self._gruppo_cambiato(lampadina)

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
        ``CORREZIONI_MAX`` volte per colore. 10.3.7: per un gruppo decidono le sue lampadine,
        una per una (``_foglia_cambiata``): il gruppo spento o con un altro colore medio non
        conta da solo (un gruppo «Tutte le entità» è spento appena se ne spegne una).
        10.3.10: cambiate le lampadine del gruppo della fotografia (o di un gruppo dentro),
        ``_gruppo_cambiato``. 10.3.11 (audit della 10.3.9, F1): «del segnale» lo decide
        ``_nostro`` (lo stato confrontato con quello che il segnale ha mandato, non solo il
        Context); un gruppo senza nessuna lampadina con uno stato (tutte disattivate in Home
        Assistant) decide come una lampadina sola; con il segnale in pausa una lampadina
        riaccesa da un battito partito prima si rispegne (``_riaccesa_in_pausa``)."""
        foto = self.fotografia
        if nuovo is None or self._vigilata(entity_id, nuovo):
            return
        if foto is None:
            self._riaccesa_in_pausa(entity_id, vecchio, nuovo)
            return
        lampadina = foto[ATTR_ENTITY_ID]
        if (
            MEMBRI in foto
            and membri_cambiati(vecchio, nuovo)
            and entity_id in coperte(self.hass, lampadina)
        ):
            self._gruppo_cambiato(lampadina)
        if dentro := [
            f for f in foglie(self.hass, lampadina) if self.hass.states.get(f) is not None
        ]:
            if entity_id in dentro:
                self._foglia_cambiata(lampadina, entity_id, vecchio, nuovo)
            return
        if entity_id != lampadina or self._nostro(entity_id, vecchio, nuovo):
            return
        if vecchio is not None and vecchio.state == STATE_ON and nuovo.state == STATE_OFF:
            self._in_pausa(lampadina)
            return
        mostrata = self._mostrata
        fatte = self._correzioni.get(entity_id, 0)
        if (
            mostrata is not None
            and mostrata[0] == entity_id
            and mostrata[1].ritmo == FISSO
            and self._prova is None
            and fatte < CORREZIONI_MAX
            and nuovo.state not in (STATE_UNAVAILABLE, STATE_UNKNOWN)
            and not come_mandata(
                nuovo, mostrata[1].colore, mostrata[2], self._gamut.get(entity_id)
            )
        ):
            # al prossimo _valuta (subito dopo, in _cambio) il colore si rimanda
            self._correzioni[entity_id] = fatte + 1
            self._mostrata = None

    def _nostro(self, lampadina: str, vecchio: State | None, nuovo: State) -> bool:
        """10.3.11 (audit della 10.3.9, F1): il cambio ``nuovo`` della lampadina ``lampadina``
        viene da una chiamata del segnale (``Chiamata.coerente``): quella del suo Context, se
        lo stato è quello che la chiamata manda, o una chiamata ancora in corso alla lampadina
        (anche al suo gruppo: Home Assistant non dà il Context del gruppo alle sue lampadine).
        Prima bastava il Context, ma Home Assistant lo dà a ogni stato che la lampadina scrive
        entro 5 s dall'ultima chiamata (``CONTEXT_RECENT_TIME_SECONDS``), anche a un cambio
        fatto dalla sua app, dal suo telecomando o da una scena del bridge: durante il respiro
        e il lampeggio (una chiamata ogni 2 s o 0,5 s) la lampadina spenta così sembrava del
        segnale e si riaccendeva, e con il colore fisso un altro colore entro 5 s restava. Uno
        spegnimento mentre il segnale non ha mandato «spento» non è mai del segnale. 10.3.13
        (audit della 10.3.12 pubblicata, B3-N1): con il gamut ricordato per la lampadina
        (``_gamut``), che lo stato del segnale aggiorna (``_impara``). 10.3.14 (audit della
        10.3.13 pubblicata, C3-N1): anche la resa di una lampadina di un gruppo di
        un'integrazione scritta dopo la fine della chiamata al gruppo (``_resa_dal_gruppo``)."""
        gamut = self._gamut.get(lampadina)
        chiamata = self._chiamate.get(nuovo.context.id)
        if (
            chiamata is None
            or lampadina not in chiamata.lampadine
            or not chiamata.coerente(vecchio, nuovo, gamut)
        ):
            chiamata = next(
                (
                    c
                    for c in self._in_corso.get(lampadina, ())
                    if c.coerente(vecchio, nuovo, gamut)
                ),
                None,
            ) or self._resa_dal_gruppo(lampadina, vecchio, nuovo)
            if chiamata is None:
                return False
        self._impara(lampadina, chiamata, vecchio, nuovo)
        return True

    def _resa_dal_gruppo(
        self, lampadina: str, vecchio: State | None, nuovo: State
    ) -> Chiamata | None:
        """10.3.14 (audit della 10.3.13 pubblicata, C3-N1): la chiamata del segnale con un colore
        a un gruppo di un'integrazione (Hue, ZHA, MQTT: un solo comando al gruppo) di cui la
        lampadina ``lampadina`` scrive il suo stato dopo la fine della chiamata (gli eventi del
        bridge, senza il Context della chiamata), se lo stato ``nuovo`` è la resa esatta di un
        gamut Hue del colore mandato (``gamut_riconosciuto``, con ``Chiamata.coerente``): l'ultima
        chiamata che raggiunge la lampadina, finita da al massimo ``RICORDO_CHIAMATE_SECONDI``.
        Non se la lampadina mostrava già quel colore dopo il comando (``vecchio``: il colore
        chiesto, ``_chiesto``, o la resa esatta di un gamut Hue, ``rese_hue``): il cambio viene
        da altri (la sua app). Il colore che mostrava prima del segnale non conta, anche se è
        vicino a quello mandato. Prima quello stato valeva come un colore cambiato da altri: a
        ogni colore la Hue «gamut B» del gruppo riceveva un comando in più, che non cambiava il
        suo stato (così il gamut non si imparava mai)."""
        adesso = self.hass.loop.time()
        gamut = self._gamut.get(lampadina)
        prima = vecchio.attributes if vecchio is not None else {}
        chiamata = next(
            (c for c in reversed(self._chiamate.values()) if lampadina in c.lampadine), None
        )
        if (
            chiamata is None
            or chiamata.dati[ATTR_ENTITY_ID] == lampadina
            or chiamata.finita is None
            or adesso - chiamata.finita > RICORDO_CHIAMATE_SECONDI
            or (colore := chiamata.dati.get(ATTR_RGB_COLOR)) is None
            or ATTR_BRIGHTNESS_PCT not in chiamata.dati
            or nuovo.attributes.get(ATTR_COLOR_MODE) != ColorMode.XY
            or (tinta := nuovo.attributes.get(ATTR_HS_COLOR)) is None
            or gamut_riconosciuto(tinta, colore) is None
            or (
                (mostrata := prima.get(ATTR_HS_COLOR)) is not None
                and (
                    _chiesto(prima.get(ATTR_XY_COLOR), colore)
                    or any(
                        math.dist(nel_cerchio(mostrata), nel_cerchio(resa))
                        <= TOLLERANZA_RICONOSCIMENTO
                        for resa in rese_hue(tuple(colore))
                    )
                )
            )
            or not chiamata.coerente(vecchio, nuovo, gamut)
        ):
            return None
        return chiamata

    @callback
    def _impara(
        self, lampadina: str, chiamata: Chiamata, vecchio: State | None, nuovo: State
    ) -> None:
        """10.3.13 (audit della 10.3.12 pubblicata, B3-N1): come la lampadina ``lampadina`` in xy
        mostra i colori del segnale (``_gamut``), dallo stato ``nuovo`` che viene da una
        ``chiamata`` del segnale con un colore (``_accendi``). Il colore è la resa di una Hue che
        non arriva al colore (``gamut_riconosciuto``, il verde, l'azzurro e il rosso di una «gamut
        B»): si ricorda quel gamut. Il colore è cambiato e vale come quello mandato su una
        lampadina che mostra i colori pieni, ma non è la resa del gamut ricordato (una lampadina
        nuova con lo stesso entity_id): il gamut si dimentica. Altrimenti (un colore che non dice
        il gamut, per esempio il giallo, che le Hue «gamut B» e «gamut C» mostrano quasi uguale,
        o uno stato a pezzi senza il colore nuovo) resta com'era. Prima le rese dei tre gamut
        valevano per ogni lampadina in xy (un verde-lime o un lavanda messi da altri su una Hue
        «gamut A» o «gamut C» non si rimettevano)."""
        colore, attributi = chiamata.dati.get(ATTR_RGB_COLOR), nuovo.attributes
        tinta = attributi.get(ATTR_HS_COLOR)
        if (
            colore is None
            or ATTR_BRIGHTNESS_PCT not in chiamata.dati
            or attributi.get(ATTR_COLOR_MODE) != ColorMode.XY
            or tinta is None
        ):
            return
        if (riconosciuto := gamut_riconosciuto(tinta, colore)) is not None:
            self._gamut[lampadina] = riconosciuto
        elif (
            (noto := self._gamut.get(lampadina)) is not None
            and (vecchio is None or vecchio.attributes.get(ATTR_HS_COLOR) != tinta)
            and colore_vicino(tinta, colore)
            and math.dist(nel_cerchio(tinta), nel_cerchio(rese_hue(tuple(colore))[noto]))
            > TOLLERANZA_RICONOSCIMENTO
        ):
            del self._gamut[lampadina]

    @callback
    def _impara_a_fine(self, chiamata: Chiamata) -> None:
        """10.3.14 (audit della 10.3.13 pubblicata, C3-N1): a chiamata riuscita, il gamut di ogni
        lampadina che la ``chiamata`` raggiunge dallo stato che mostra adesso (``_impara``, senza
        dimenticare: lo stato non è cambiato), anche se la chiamata non l'ha cambiato. Dopo un
        riavvio di Home Assistant il gamut ricordato riparte vuoto e la lampadina mostra già il
        colore del segnale; il colore rimandato a una lampadina che lo mostrava già non cambia il
        suo stato. Prima, senza un cambio, il gamut non si imparava: dopo un riavvio il primo
        colore vicino messo da altri su una Hue «gamut B» si rimetteva."""
        for lampadina in chiamata.lampadine:
            if (stato := self.hass.states.get(lampadina)) is not None:
                self._impara(lampadina, chiamata, stato, stato)

    @callback
    def _battito_in_volo(
        self, lampadina: str, vecchio: State | None, nuovo: State
    ) -> None:
        """10.3.11 (audit della 10.3.9, F1): la lampadina ``lampadina``, spenta da altri, si è
        riaccesa per una chiamata del segnale partita prima dello spegnimento (un battito del
        respiro o del lampeggio, con la lampadina che risponde in qualche decimo di secondo):
        si rispegne. Prima restava accesa del colore del segnale, anche dopo la fine."""
        if nuovo.state == STATE_ON and self._nostro(lampadina, vecchio, nuovo):
            self._luce("turn_off", {ATTR_ENTITY_ID: lampadina})

    @callback
    def _riaccesa_in_pausa(
        self, lampadina: str, vecchio: State | None, nuovo: State
    ) -> None:
        """10.3.11: con il segnale in pausa, la lampadina della pausa (o una sua lampadina, per
        un gruppo) riaccesa da un battito partito prima che la spegnessero
        (``_battito_in_volo``)."""
        if (
            (pausa := self._pausa) is not None
            and nuovo.state == STATE_ON
            and self._nostro(lampadina, vecchio, nuovo)
            and (lampadina == pausa[0] or lampadina in foglie(self.hass, pausa[0]))
        ):
            self._luce("turn_off", {ATTR_ENTITY_ID: lampadina})

    @callback
    def _vigilata(self, lampadina: str, nuovo: State) -> bool:
        """10.3.16 (verifica della Prova del 24-12-2026): la lampadina ``lampadina`` appena
        rimessa com'era (o spenta: ``_vigilate``, fino a ``VIGILANZA_SECONDI`` dopo) torna a
        mostrare un colore che il segnale le aveva mandato (``mostra_il_colore``): un battito
        arrivato dopo, o lo spegnimento perso (il bridge Hue l'ha detto 4 s dopo, senza
        Context). Si rimette com'era di nuovo, al massimo ``CORREZIONI_MAX`` volte; True se è
        partita. Prima restava del colore del battito (viola al 6 % dopo la Prova). Non più
        dopo la scadenza, con un segnale o una Prova di questa VMC di nuovo sulla lampadina o
        con la lampadina presa da un'altra VMC."""
        if (vigilata := self._vigilate.get(lampadina)) is None:
            return False
        foto = self.fotografia
        if (
            self.hass.loop.time() > vigilata.scadenza
            or self._prova is not None
            or (foto is not None and lampadina in coperte(self.hass, foto[ATTR_ENTITY_ID]))
            or self._altra_vmc(lampadina) is not None
        ):
            del self._vigilate[lampadina]
            return False
        gamut = self._gamut.get(lampadina)
        if (
            vigilata.volte >= CORREZIONI_MAX
            or lampadina in self._in_corso
            or not any(mostra_il_colore(nuovo, c.dati, gamut) for c in vigilata.chiamate)
        ):
            return False
        vigilata.volte += 1
        self._rimetti_una(vigilata.foto)
        return True

    @callback
    def _gruppo_cambiato(self, lampadina: str) -> None:
        """10.3.10 (richiesta del proprietario): le lampadine del gruppo ``lampadina`` della
        fotografia sono cambiate durante il segnale (anche in un gruppo dentro il gruppo, o a
        Home Assistant spento: ``_partito``).

        - Una lampadina che non è più nel gruppo (né in un gruppo dentro) esce dalla
          fotografia (``MEMBRI``, e dalle spente a mano ``SPENTE``) e torna subito com'era
          (``_rimetti``; senza corrente resta in attesa e torna com'era appena torna). Prima
          restava del colore del segnale fino alla fine del segnale, e fino ad allora della
          VMC (nascosta negli elenchi delle altre, che non potevano prenderla). Le altre VMC
          la vedono subito nel loro elenco e quella che l'ha scelta la prende
          ``RILASCIO_SECONDI`` dopo la fine della chiamata che la rimette.
        - Gemella della 10.3.7 (``_completa``): con il colore fisso una lampadina entrata nel
          gruppo entra nella fotografia e riceve subito il colore (prima, con un gruppo di
          un'integrazione, che cambia lampadine senza ricaricarsi, restava com'era fino al
          prossimo cambio di situazione; respiro e lampeggio la trovano da soli al battito
          dopo). Non una lampadina ancora di un'altra VMC (per esempio appena tolta dal suo
          gruppo, mentre quella la rimette com'era): il gruppo è «usato» (``_valuta``) finché
          l'altra la lascia, poi il segnale riparte con una fotografia nuova (fotografata
          adesso avrebbe il colore dell'altra VMC e alla fine resterebbe di quel colore).

        Le lampadine del gruppo sono quelle che si sanno (per un gruppo dentro il gruppo non
        disponibile anche quelle salvate prima del riavvio, ``membri_per_elenco``): se non se
        ne sa nessuna non cambia nulla (alla fine tornano com'erano tutte, come prima)."""
        foto = self.fotografia
        assert foto is not None
        if not foglie(self.hass, lampadina):
            return
        nel_gruppo = coperte(self.hass, lampadina, (), membri_per_elenco)
        membri: list[Fotografia] = foto[MEMBRI]
        uscite = [m for m in membri if m[ATTR_ENTITY_ID] not in nel_gruppo]
        spente: list[str] = foto.get(SPENTE, [])
        if uscite or not nel_gruppo.issuperset(spente):
            self.fotografia = {
                **foto,
                MEMBRI: [m for m in membri if m[ATTR_ENTITY_ID] in nel_gruppo],
            }
            if SPENTE in foto:
                self.fotografia[SPENTE] = [s for s in spente if s in nel_gruppo]
            for membro in uscite:
                if self._disponibile(membro[ATTR_ENTITY_ID]):
                    self._rimetti(membro)
                else:
                    self.in_attesa.setdefault(membro[ATTR_ENTITY_ID], membro)
            self.avvisa_gli_elenchi()
        mostrata = self._mostrata
        if (
            mostrata is not None
            and mostrata[0] == lampadina
            and mostrata[1].ritmo == FISSO
            and self._altra_vmc(lampadina) is None
        ):
            fotografate = {m[ATTR_ENTITY_ID] for m in self.fotografia[MEMBRI]}
            for bersaglio in self._bersagli(lampadina):  # con _completa
                if bersaglio not in fotografate:
                    self._accendi(bersaglio, mostrata[1].colore, mostrata[2])

    @callback
    def _foglia_cambiata(
        self, lampadina: str, foglia: str, vecchio: State | None, nuovo: State
    ) -> None:
        """10.3.7: una lampadina ``foglia`` del gruppo ``lampadina`` del segnale è cambiata.

        - Spenta a mano prima: non si guarda più (resta come la vuole l'utente).
        - Tornata (da non disponibile o sconosciuta, per esempio dopo un Black-Out): si
          fotografa com'è tornata se non ha una fotografia (10.3.3) e riprende subito il
          colore fisso, come una lampadina sola che torna (non è una correzione; prima, con
          il gruppo ancora acceso con le altre, restava spenta o del suo colore e lo stato
          tornato con il Context della chiamata del segnale sembrava «nostro»).
        - Spenta da altri mentre era accesa (decisione del proprietario «Resta spenta, le
          altre vanno»): resta spenta fino alla fine del segnale e alla fine resta così
          (``SPENTE``); le altre continuano. Spente tutte, è la pausa (``_in_pausa``).
        - Con un altro colore (un'altra automazione): il colore fisso si rimette su di lei,
          al massimo ``CORREZIONI_MAX`` volte per colore (prima si guardava solo il colore
          medio del gruppo, che restava vicino al colore del segnale).

        10.3.11 (audit della 10.3.9, F1 e F4): «del segnale» lo decide ``_nostro`` (prima il
        solo Context: spenta o cambiata dalla sua app entro 5 s da un comando sembrava del
        segnale); una spenta a mano riaccesa da un battito partito prima si rispegne
        (``_battito_in_volo``); ``CORREZIONI_MAX`` vale per ogni lampadina (prima per tutto
        il gruppo)."""
        foto = self.fotografia
        assert foto is not None
        if foglia in foto.get(SPENTE, ()):
            self._battito_in_volo(foglia, vecchio, nuovo)
            return
        if nuovo.state in (STATE_UNAVAILABLE, STATE_UNKNOWN):
            return
        if vecchio is None or vecchio.state in (STATE_UNAVAILABLE, STATE_UNKNOWN):
            self._completa([foglia])
            self._rimanda(foglia, nuovo)
            return
        if self._nostro(foglia, vecchio, nuovo):
            return
        if vecchio.state == STATE_ON and nuovo.state == STATE_OFF:
            self._spenta_a_mano(lampadina, foglia)
        elif (fatte := self._correzioni.get(foglia, 0)) < CORREZIONI_MAX and self._rimanda(
            foglia, nuovo
        ):
            self._correzioni[foglia] = fatte + 1

    @callback
    def _rimanda(self, foglia: str, nuovo: State) -> bool:
        """10.3.7: il colore fisso mostrato di nuovo sulla lampadina ``foglia`` del gruppo se
        non lo mostra (``come_mandata``; non durante la Prova); True se è partito."""
        mostrata = self._mostrata
        if (
            mostrata is None
            or mostrata[1].ritmo != FISSO
            or self._prova is not None
            or come_mandata(nuovo, mostrata[1].colore, mostrata[2], self._gamut.get(foglia))
        ):
            return False
        self._accendi(foglia, mostrata[1].colore, mostrata[2])
        return True

    @callback
    def _spenta_a_mano(self, lampadina: str, foglia: str) -> None:
        """10.3.7: la lampadina ``foglia`` del gruppo ``lampadina`` spenta da altri: esce dalla
        fotografia (alla fine resta come l'ha lasciata chi l'ha spenta) e va fra le spente a
        mano (``SPENTE``, il segnale non la riaccende più). Se non resta accesa nessuna delle
        altre è la pausa, come il gruppo spento."""
        foto = self.fotografia
        assert foto is not None
        spente = [*foto.get(SPENTE, ()), foglia]
        self.fotografia = {**foto, SPENTE: spente}
        if MEMBRI in foto:
            self.fotografia[MEMBRI] = [m for m in foto[MEMBRI] if m[ATTR_ENTITY_ID] != foglia]
        if not any(
            self._stato(altra) == STATE_ON
            for altra in foglie(self.hass, lampadina)
            if altra not in spente
        ):
            self._in_pausa(lampadina)

    @callback
    def _in_pausa(self, lampadina: str) -> None:
        """La lampadina spenta a mano: il segnale va in pausa e la lampadina resta com'è."""
        self._ferma_prova()
        self._ferma_ritmo()
        self.fotografia = None
        self._pausa = (lampadina, self._chiave())

    @callback
    def _del_segnale_nel_registro(self, dati: Mapping[str, Any]) -> bool:
        """10.3.2: un entity_id cambiato nel registro delle entità è di una lampadina del
        segnale: la scelta, quella della fotografia, della pausa o di una fotografia in
        attesa (10.3.3: anche una lampadina di un gruppo nella fotografia; 10.3.7: anche una
        spenta a mano). 10.3.7: o è eliminata la lampadina della fotografia (un gruppo
        eliminato, ``_eliminato``)."""
        if dati["action"] == "remove":
            return (
                self.fotografia is not None
                and dati["entity_id"] == self.fotografia[ATTR_ENTITY_ID]
            )
        legate = {self.valori[OGGETTO_LAMPADINA], *self.in_attesa}
        for foto in (self.fotografia, *self.in_attesa.values()):
            if foto is not None:
                legate.add(foto[ATTR_ENTITY_ID])
                legate.update(membro[ATTR_ENTITY_ID] for membro in foto.get(MEMBRI, ()))
                legate.update(foto.get(SPENTE, ()))  # 10.3.7
        if self._pausa is not None:
            legate.add(self._pausa[0])
        return dati.get("old_entity_id") in legate

    @callback
    def _cambio_nel_registro(self, evento: Event[er.EventEntityRegistryUpdatedData]) -> None:
        """10.3.7: la lampadina della fotografia eliminata dal registro delle entità: il
        controllo (``_valuta``: un gruppo eliminato rimette com'erano le sue lampadine).
        10.3.2: la lampadina rinominata (nuovo entity_id nel registro delle entità) resta
        quella scelta, con la sua fotografia, la sua pausa e la sua fotografia in attesa
        (prima la scelta restava sul nome vecchio e la fotografia si perdeva). Il colore va
        al nome nuovo appena la lampadina c'è (``_valuta``). 10.3.3: anche una lampadina di
        un gruppo nelle fotografie (``rinomina``). 10.3.7: il controllo dopo la rinomina
        aspetta che tutte le VMC abbiano rinominato (al prossimo giro del ciclo degli
        eventi): prima, con due VMC sulla stessa lampadina, la VMC che riceveva l'avviso per
        prima decideva quando l'altra aveva ancora il nome vecchio e la prendeva (lo scambio,
        la pausa e la fotografia dipendevano dall'ordine di avvio delle VMC)."""
        if evento.data["action"] == "remove":
            self._valuta(evento.context)
            return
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
            self.valori[OGGETTO_LAMPADINA] = nuovo
            self._avvisa_entita(evento.context)
        self.hass.loop.call_soon(self._valuta, evento.context)

    # --- che cosa mostra la lampadina ------------------------------------------------------

    def _chiave(self) -> str:
        return chiave_situazione(
            self._stato(self._led),
            self._stato(self._velocita),
            gif_ferma_off_line(
                self._stato(self._ip),
                map(self._stato, self._spie),
                self._stato(self._comando_non_eseguito),
            ),
        )

    def _disponibile(self, lampadina: str) -> bool:
        return self._stato(lampadina) not in (None, STATE_UNAVAILABLE)

    def _eliminato(self, gruppo: str) -> bool:
        """10.3.7: il gruppo non c'è più: senza stato e tolto (o disattivato) nel registro
        delle entità. Non un gruppo che si ricarica (per esempio l'aiutante modificato), che
        si rinomina o che dopo un riavvio non è ancora disponibile: quello torna e il
        segnale continua con la sua fotografia."""
        if self.hass.states.get(gruppo) is not None:
            return False
        voce = er.async_get(self.hass).async_get(gruppo)
        return voce is None or voce.disabled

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
        # una lampadina che manca si rimette quando torna (la fotografia resta); 10.3.7: un
        # gruppo eliminato si rimette subito lampadina per lampadina (quelle non disponibili
        # restano in attesa; prima le lampadine restavano del colore del segnale e della VMC
        # per sempre)
        foto = self.fotografia
        if foto is not None and (
            self._disponibile(foto[ATTR_ENTITY_ID])
            or (MEMBRI in foto and self._eliminato(foto[ATTR_ENTITY_ID]))
        ):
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
        """La lampadina è di questa VMC: la sta rimettendo com'era, c'è la sua fotografia in
        attesa (10.3.2; 10.3.7: anche per la VMC tolta, che la rimette appena può) o (non per
        la VMC tolta, 10.3.2) c'è il suo segnale (o la fotografia da rimettere), la sua pausa
        o la sua Prova."""
        if self._rimettendo.get(lampadina, 0) > 0 or lampadina in self.in_attesa:
            return True
        return not self._lasciata and (
            (self.fotografia is not None and self.fotografia[ATTR_ENTITY_ID] == lampadina)
            or (self._pausa is not None and self._pausa[0] == lampadina)
            or (self._prova is not None and self._lampadina_prova == lampadina)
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
        quando non ne tiene più nessuna (10.3.7: e smette di seguire lampadine e arresto,
        ``_aspetta``)."""
        self._tenute = self._lampadine_tenute()
        coperte_prima, self._coperte = self._coperte, self._coperte_tenute()
        if lasciate := coperte_prima - self._coperte:
            self._avvisa_le_altre(lasciate)
        if self._lasciata and not self._tenute:
            self._lasciata = False
            self._smetti()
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
        luminosità): il ritmo di prima si ferma. 10.3.7: il colore fisso va a ogni lampadina
        di un gruppo (``_bersagli``); 10.3.11: a un gruppo di un'integrazione con un solo
        comando (``_comandi``)."""
        alta = luminosita_alta(self.valori[OGGETTO_LUMINOSITA])
        if (lampadina, situazione, alta) == self._mostrata:
            return
        correzioni = self._correzioni
        self._ferma_ritmo()
        self._mostrata = (lampadina, situazione, alta)
        # una correzione (o un nuovo tentativo) rimanda lo stesso colore: il conto resta
        self._correzioni = correzioni if (lampadina, situazione, alta) == self._ultima else {}
        self._ultima = (lampadina, situazione, alta)
        if situazione.ritmo == FISSO:
            for bersaglio in self._comandi(lampadina):
                self._accendi(bersaglio, situazione.colore, alta)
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
        tutte insieme, vecchie). 10.3.7: per un gruppo, un battito per ogni sua lampadina
        (``_bersagli``, ricontrollate a ogni mezzo periodo), ognuna con il suo «battito
        finito»: una lampadina lenta o che non risponde salta i suoi battiti senza fermare
        le altre (prima il battito era una chiamata al gruppo, che finiva solo quando
        rispondeva l'ultima lampadina). 10.3.11 (audit della 10.3.9, F2): quando una lampadina
        lenta risponde al suo battito, se intanto il punto è cambiato le si manda subito quello
        di adesso (dopo una chiamata senza risposta il battito riparte al mezzo periodo, come
        prima): lampeggia (o respira) più piano ma alterna punto alto e punto basso, sempre
        con una sola chiamata alla volta (prima, con una risposta fra mezzo periodo e un
        periodo, riceveva solo il punto alto e restava fissa); a un gruppo di
        un'integrazione un solo comando per battito (``_comandi``)."""
        bassa = luminosita_bassa(alta)
        meta = PERIODO[situazione.ritmo] / 2
        transizione = meta if situazione.ritmo == RESPIRO else None
        ritmo = asyncio.current_task()
        battiti: dict[str, asyncio.Task[bool]] = {}
        mandati: dict[str, int] = {}
        voluta = alta

        def manda(bersaglio: str) -> None:
            mandati[bersaglio] = voluta
            battiti[bersaglio] = self._accendi(
                bersaglio, situazione.colore, voluta, transizione
            )
            battiti[bersaglio].add_done_callback(partial(finito, bersaglio))

        def finito(bersaglio: str, battito: asyncio.Task[bool]) -> None:
            if (
                not battito.cancelled()
                and battito.result()
                and self._ritmo is ritmo
                and mandati[bersaglio] != voluta
                and bersaglio in self._comandi(lampadina)
            ):
                manda(bersaglio)

        while True:
            for voluta in (alta, bassa):  # voluta: letta anche da manda e finito
                for bersaglio in self._comandi(lampadina):
                    if (battito := battiti.get(bersaglio)) is None or battito.done():
                        manda(bersaglio)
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
        lampadina restava di quel colore. 10.3.3: la fotografia di un gruppo ha quella di
        ogni sua lampadina (``MEMBRI``), ognuna presa allo stesso modo (``_foto_foglie``).
        10.3.11 (nota dell'audit della 10.3.9): anche quella di un gruppo ancora vuoto
        (``gruppo_vuoto``), con ``MEMBRI`` vuoto: le lampadine che entrano durante il segnale
        si fotografano (``_completa``) e alla fine tornano ognuna com'era (prima la fotografia
        era del gruppo come di una lampadina sola e alla fine tornava tutto il gruppo, con lo
        stato del gruppo vuoto)."""
        if (foto := self._in_volo.get(lampadina)) is not None:
            return foto
        stato = self.hass.states.get(lampadina)
        if not (dentro := foglie(self.hass, lampadina)):
            return fotografia(lampadina, stato, [] if gruppo_vuoto(stato) else None)
        return fotografia(lampadina, stato, self._foto_foglie(dentro))

    def _foto_foglie(self, dentro: Iterable[str]) -> list[Fotografia]:
        """10.3.3: le fotografie delle lampadine ``dentro`` un gruppo: com'erano, se una
        chiamata le sta rimettendo com'erano (anche come lampadine di un gruppo lasciato), se
        no come sono adesso. Una lampadina non disponibile non si fotografa (non si sa
        com'era): si fotografa quando torna, durante il segnale (``_foglia_cambiata``)."""
        membri: list[Fotografia] = []
        for foglia in dentro:
            if (della_foglia := self._in_volo.get(foglia)) is None:
                stato = self.hass.states.get(foglia)
                if stato is None or stato.state in (STATE_UNAVAILABLE, STATE_UNKNOWN):
                    continue
                della_foglia = fotografia(foglia, stato)
            membri.append(della_foglia)
        return membri

    def _bersagli(self, lampadina: str) -> list[str]:
        """10.3.7: le lampadine a cui vanno i comandi del segnale: la lampadina o, per un
        gruppo, ogni sua lampadina disponibile non spenta a mano (``SPENTE``); prima le
        lampadine che entrano nel gruppo durante il segnale (``_completa``)."""
        if not (dentro := foglie(self.hass, lampadina)):
            return [lampadina]
        self._completa(dentro)
        spente = (self.fotografia or {}).get(SPENTE, ())
        return [f for f in dentro if f not in spente and self._disponibile(f)]

    def _comandi(self, lampadina: str) -> list[str]:
        """10.3.11 (audit della 10.3.9, nota sulle chiamate per battito e F3): a chi vanno il
        colore fisso e ogni battito. Un gruppo di un'integrazione (Hue, ZHA, MQTT:
        ``gruppo_di_un_integrazione``) riceve un solo comando, che il bridge manda come un solo
        messaggio a tutte le sue lampadine, anche a quelle disattivate in Home Assistant;
        lampadina per lampadina (``_bersagli``) solo con una sua lampadina spenta a mano (il
        comando al gruppo la riaccenderebbe). La correzione di una lampadina e il colore fisso
        a una lampadina appena entrata vanno solo a lei. Un gruppo di Home Assistant resta
        lampadina per lampadina: Home Assistant lo manda comunque a ogni lampadina, una
        chiamata ciascuna. Prima (10.3.7-10.3.10) sempre una chiamata per lampadina: con il
        lampeggio 2 al secondo per lampadina (100 al secondo con 50 lampadine) e le lampadine
        disattivate in Home Assistant non ricevevano nulla."""
        bersagli = self._bersagli(lampadina)
        if (
            bersagli != [lampadina]
            and gruppo_di_un_integrazione(self.hass, lampadina)
            and not (self.fotografia or {}).get(SPENTE)
        ):
            return [lampadina]
        return bersagli

    @callback
    def _completa(self, dentro: Iterable[str]) -> None:
        """10.3.7: le lampadine ``dentro`` il gruppo della fotografia senza una fotografia
        (aggiunte al gruppo durante il segnale, o tornate disponibili) entrano nella
        fotografia (``MEMBRI``) prima di ricevere il colore del segnale: alla fine tornano
        com'erano (prima restavano del colore del segnale). Non quelle spente a mano e non
        in una fotografia di un gruppo della 10.3.2 (senza ``MEMBRI``)."""
        foto = self.fotografia
        if foto is None or (membri := foto.get(MEMBRI)) is None:
            return
        note = {m[ATTR_ENTITY_ID] for m in membri}.union(foto.get(SPENTE, ()))
        if nuove := self._foto_foglie(f for f in dentro if f not in note):
            self.fotografia = {**foto, MEMBRI: [*membri, *nuove]}

    @callback
    def _rimetti(self, foto: Fotografia) -> None:
        """La chiamata che rimette la lampadina della fotografia ``foto`` com'era: fino alla
        sua fine (più ``RILASCIO_SECONDI``) la lampadina è ancora di questa VMC. 10.3.3: per
        un gruppo una chiamata per ogni sua lampadina, ognuna come era lei (prima il gruppo
        intero tornava acceso con il colore medio, anche le lampadine che erano spente); una
        lampadina del gruppo non disponibile resta in attesa (``in_attesa``). 10.3.7: ogni
        lampadina del gruppo è di questa VMC fino alla fine della sua chiamata (prima tutto
        il gruppo, fino alla fine dell'ultima: una lampadina che non rispondeva tratteneva
        anche le altre). 10.3.11 (audit della 10.3.9, F3): un gruppo di un'integrazione con
        lampadine disattivate in Home Assistant (le raggiunge solo il comando al gruppo,
        ``_comandi``) torna prima tutto com'era il gruppo, poi ogni lampadina com'era lei e
        quelle spente a mano come sono adesso (prima le disattivate non ricevevano il segnale;
        nella 10.3.6 lo ricevevano ma alla fine restavano del suo colore)."""
        if (membri := foto.get(MEMBRI)) is not None:
            gruppo = foto[ATTR_ENTITY_ID]
            if (
                self._disponibile(gruppo)
                and gruppo_di_un_integrazione(self.hass, gruppo)
                and any(self.hass.states.get(f) is None for f in foglie(self.hass, gruppo))
            ):
                self._rimetti_una(foto)
                membri = [
                    *membri,
                    *(
                        fotografia(spenta, self.hass.states.get(spenta))
                        for spenta in foto.get(SPENTE, ())
                        if self._disponibile(spenta)
                    ),
                ]
            for membro in membri:
                if self._disponibile(membro[ATTR_ENTITY_ID]):
                    self._rimetti(membro)
                else:
                    self.in_attesa.setdefault(membro[ATTR_ENTITY_ID], membro)
            return
        self._rimetti_una(foto)

    @callback
    def _rimetti_una(self, foto: Fotografia) -> None:
        """La chiamata che rimette com'era la lampadina della fotografia ``foto`` (10.3.11:
        anche un gruppo intero, ``_rimetti``)."""
        lampadina = foto[ATTR_ENTITY_ID]
        self._rimettendo[lampadina] = self._rimettendo.get(lampadina, 0) + 1
        self._in_volo[lampadina] = foto
        # 10.3.16: i colori che il segnale le aveva mandato (per ``_vigilata``)
        self._colori_mandati[lampadina] = [
            c for c in self._chiamate.values()
            if lampadina in c.lampadine and ATTR_RGB_COLOR in c.dati
        ] or self._colori_mandati.get(lampadina, [])
        self._luce(*ripristino(foto), foto)

    @callback
    def _accendi(
        self,
        lampadina: str,
        colore: tuple[int, int, int],
        luminosita: int,
        transizione: float | None = None,
    ) -> asyncio.Task[bool]:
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
    ) -> asyncio.Task[bool]:
        """Una chiamata alla lampadina, con un Context suo (i cambi che ne vengono sono
        del segnale). Parte al prossimo giro del ciclo degli eventi, nell'ordine: i cambi
        della lampadina arrivano dopo che il motore ha finito di decidere (10.3.3: le
        chiamate che rimettono com'erano le lampadine di un gruppo partono prima di quelle
        decise dopo). ``foto``: la fotografia che la chiamata rimette. Restituisce il task
        della chiamata. 10.3.11: la chiamata si ricorda (``Chiamata``, con le lampadine che
        raggiunge) finché è in corso e fino a ``RICORDO_CHIAMATE_SECONDI`` dopo (``_nostro``)."""
        adesso = self.hass.loop.time()
        while self._chiamate:
            vecchia = next(iter(self._chiamate))
            finita = self._chiamate[vecchia].finita
            if finita is None or adesso - finita <= RICORDO_CHIAMATE_SECONDI:
                break
            del self._chiamate[vecchia]
        contesto = Context()
        lampadina = dati[ATTR_ENTITY_ID]
        chiamata = Chiamata(
            servizio, dati, frozenset((lampadina, *foglie(self.hass, lampadina)))
        )
        # 10.3.16: la chiamata parte dopo quelle del segnale ancora in corso alla stessa
        # lampadina (anche a un suo gruppo): prima un battito ancora in volo poteva arrivare
        # dopo la chiamata che rimette la lampadina com'era e lasciarla del colore del battito
        prima = {
            c.compito
            for raggiunta in chiamata.lampadine
            for c in self._in_corso.get(raggiunta, ())
            if c.compito is not None and not c.compito.done()
        }
        self._chiamate[contesto.id] = chiamata
        for raggiunta in chiamata.lampadine:
            self._in_corso.setdefault(raggiunta, []).append(chiamata)
        chiamata.compito = self.hass.async_create_task(
            self._chiama(servizio, dati, contesto, foto, prima), eager_start=False
        )
        return chiamata.compito

    @callback
    def _finita(self, chiamata: Chiamata) -> None:
        """10.3.11: la chiamata ``chiamata`` è finita (``_nostro``)."""
        chiamata.finita = self.hass.loop.time()
        for raggiunta in chiamata.lampadine:
            in_corso = self._in_corso[raggiunta]
            in_corso.remove(chiamata)
            if not in_corso:
                del self._in_corso[raggiunta]

    async def _chiama(
        self,
        servizio: str,
        dati: dict[str, Any],
        contesto: Context,
        foto: Fotografia | None = None,
        prima: set[asyncio.Task[bool]] | None = None,
    ) -> bool:
        """In un task suo (il ritmo resta puntuale), aspettando la risposta della lampadina
        (10.3.1: ``blocking``, così una lampadina che non risponde si vede e si riprova); un
        errore si annota una volta sola per lampadina e servizio. 10.3.2: qualsiasi errore
        (non solo HomeAssistantError e dati non validi: anche TimeoutError, ConnectionError
        di un'integrazione), così il nuovo tentativo e la fine della chiamata che rimette la
        lampadina (``_rilascia``) ci sono sempre. 10.3.7: anche nessuna risposta dopo
        ``TEMPO_MASSIMO_SECONDI``; una chiamata per lampadina (anche per le lampadine di un
        gruppo, ognuna con la sua fine). 10.3.11: restituisce se la lampadina ha risposto
        (il recupero del ritmo, ``_ripeti``)."""
        try:
            if prima:  # 10.3.16: dopo le chiamate in corso alla stessa lampadina
                await asyncio.wait(prima, timeout=TEMPO_MASSIMO_SECONDI)
            async with asyncio.timeout(TEMPO_MASSIMO_SECONDI):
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
                    str(err) or f"nessuna risposta in {TEMPO_MASSIMO_SECONDI} s",
                    type(err).__name__,
                )
            riuscita = False
        else:
            riuscita = True
        finally:
            self._finita(self._chiamate[contesto.id])  # 10.3.11
        if riuscita:
            self._impara_a_fine(self._chiamate[contesto.id])  # 10.3.14
        if foto is None:
            if not riuscita:
                self._non_riuscita(dati, None)
            return riuscita
        lampadina = foto[ATTR_ENTITY_ID]
        self._in_volo.pop(lampadina, None)
        mandati = self._colori_mandati.pop(lampadina, [])
        if not riuscita:
            self._non_riuscita(dati, foto)
            self._rilascia(lampadina)
            return riuscita
        if not (self._avviato or self._lasciata):
            self._rilascia(lampadina)  # la VMC si è fermata: la lascia subito
            return riuscita
        if mandati:  # 10.3.16
            vecchia = self._vigilate.get(lampadina)
            self._vigilate[lampadina] = Vigilata(
                foto,
                self.hass.loop.time() + VIGILANZA_SECONDI,
                mandati,
                vecchia.volte if vecchia is not None and vecchia.foto == foto else 0,
            )
        # rimessa com'era: ancora di questa VMC per RILASCIO_SECONDI
        annulla: CALLBACK_TYPE | None = None

        @callback
        def dopo(_adesso: dt.datetime) -> None:
            self._rilasci.discard(annulla)
            self._rilascia(lampadina)

        annulla = async_call_later(self.hass, RILASCIO_SECONDI, dopo)
        self._rilasci.add(annulla)
        return riuscita

    @callback
    def _non_riuscita(self, dati: dict[str, Any], foto: Fotografia | None) -> None:
        """10.3.1: una chiamata non riuscita (la lampadina non risponde, per esempio appena
        tornata la corrente dopo un Black-Out) si ripete dopo ``RIPROVA_SECONDI``, finché
        riesce: il colore fisso ancora da mostrare si rimanda, la lampadina da rimettere
        com'era riprende la sua fotografia (se il segnale non è già ripartito; 10.3.2: una
        lampadina non più scelta in attesa, ``in_attesa``). Il ritmo di respiro e lampeggio
        non serve: le sue chiamate si ripetono da sole. 10.3.7: anche il colore fisso di una
        lampadina di un gruppo; per la VMC tolta la fotografia resta in attesa e il nuovo
        tentativo c'è anche per lei (prima la lampadina restava del colore del segnale)."""
        mostrata = self._mostrata
        if foto is not None:
            if self._lasciata or foto[ATTR_ENTITY_ID] != self.valori[OGGETTO_LAMPADINA]:
                # 10.3.2: una lampadina non più scelta: la sua fotografia resta in attesa
                # (prima, con il segnale già su un'altra lampadina, si perdeva)
                self.in_attesa.setdefault(foto[ATTR_ENTITY_ID], foto)
            elif self.fotografia is not None or mostrata is not None:
                return
            else:
                self.fotografia = foto
        elif (
            mostrata is None
            or dati[ATTR_ENTITY_ID] not in {mostrata[0], *foglie(self.hass, mostrata[0])}
            or mostrata[1].ritmo != FISSO
            or dati.get(ATTR_RGB_COLOR) != list(mostrata[1].colore)
            or dati.get(ATTR_BRIGHTNESS_PCT) != mostrata[2]
        ):
            return
        else:
            self._mostrata = None
        if self._riprova is None and (self._avviato or self._lasciata):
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
        if self._lasciata:
            self._rimetti_tutte()  # 10.3.7: la VMC tolta
        else:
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
        self._scrivi_testo(passo_prova(next(iter(SITUAZIONI.values()))), contesto)

    async def _esegui_prova(self, lampadina: str) -> None:
        """Le 8 situazioni in ordine, ``PROVA_SECONDI`` ciascuna; 10.3.7: a ogni passo il
        sensore scrive «Prova in corso · » e il nome del passo (``passo_prova``)."""
        for situazione in SITUAZIONI.values():
            self._mostra(lampadina, situazione)
            self._scrivi_testo(passo_prova(situazione))
            await asyncio.sleep(PROVA_SECONDI)
        self._prova = None
        self._valuta()

    @callback
    def _ferma_prova(self) -> bool:
        """Ferma la Prova in corso; True se c'era (10.3.12, per ``_panico``)."""
        if self._prova is None:
            return False
        self._prova.cancel()
        self._prova = None
        return True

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
    manca per un momento. 10.3.9: senza le lampadine scelte in altre VMC (e quelle che hanno
    qualcosa in comune con loro, ``SegnaleLuminoso.opzioni_lampadina``); nei suoi dati di
    ripristino le lampadine dei gruppi (``membri_da_salvare``), per l'elenco dopo un riavvio
    con un gruppo non disponibile."""

    def __init__(self, segnale: SegnaleLuminoso) -> None:
        """La scelta della lampadina del segnale."""
        super().__init__(
            segnale, "select", OGGETTO_LAMPADINA, NOME_LAMPADINA, ICONA_LAMPADINA
        )

    @property
    def extra_restore_state_data(self) -> MembriGruppi:
        """10.3.9: le lampadine dei gruppi che si sanno adesso."""
        return MembriGruppi(membri_da_salvare(self.hass))

    async def async_added_to_hass(self) -> None:
        """10.3.9: prima le lampadine dei gruppi salvate (senza cambiare quelle già riprese
        da un'altra VMC), poi la scelta salvata."""
        if (dati := await self.async_get_last_extra_data()) is not None:
            salvati = self.hass.data.setdefault(DATI_MEMBRI_SALVATI, {})
            for gruppo, membri in membri_salvati_validi(
                dati.as_dict().get(CHIAVE_MEMBRI_SALVATI)
            ).items():
                salvati.setdefault(gruppo, membri)
            nuovo_giro_elenchi(self.hass)
        await super().async_added_to_hass()

    def _dal_testo(self, testo: str) -> str | None:
        return testo if testo.startswith(f"{DOMINIO_LUCE}.") else None

    def _impronta(self) -> tuple[tuple[str, ...], str]:
        return tuple(self.options), self.current_option

    @property
    def options(self) -> list[str]:
        """«Aggiorna Elenco Lampadine» e le lampadine a colori libere (10.3.9)."""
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
class MembriGruppi(ExtraStoredData):
    """10.3.9: le lampadine dei gruppi, nei dati di ripristino della scelta della lampadina
    (``CHIAVE_MEMBRI_SALVATI``)."""

    membri: dict[str, list[str]]

    def as_dict(self) -> dict[str, Any]:
        """Per l'archivio degli stati da ripristinare."""
        return {CHIAVE_MEMBRI_SALVATI: self.membri}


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
