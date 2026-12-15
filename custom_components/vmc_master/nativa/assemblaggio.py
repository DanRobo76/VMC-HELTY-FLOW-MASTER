"""Una VMC nativa intera (fase 4): letture, stato, entità e motore insieme.

Qui si mettono insieme le parti delle fasi 2, 3 e 4 per una VMC, al posto di tutto il
package di oggi (aiutanti, timer, script, comandi di shell, automazioni, sensori
template, tcp, ping e rest):

- ``VMCNativa`` (vmc.py): coordinatori delle letture e ``StatoVMC``, con i 120 modelli;
- le 136 entità dei sensori: 120 sensori calcolati con i modelli tradotti, entità
  dell'integrazione che si comportano come i sensori template (sensori_template.py,
  sensori_modello.py: stessi istanti e stesso ordine dei sensori template di oggi; i
  cambi dei timer del motore arrivano a chi li legge con ``AnnunciDeiTimer``),
  gli altri 16 (letture, sensori con memoria) viste su ``StatoVMC`` (entita.py);
- le 172 impostazioni native (comandi.py), viste su ``StatoVMC``;
- la memoria interna (motore/memoria_interna.py): i 68 valori interni, con il loro
  archivio (``Store``) e i loro cambi anche in ``StatoVMC`` (i sensori che li leggono);
- il motore (motore/ha.py) con il codice tradotto con tutte le opzioni della fase 4
  (``motore/generato_fase4/``: mappa dei nomi, script e comandi di shell dentro il
  motore, timer del motore, valori interni nella memoria): le automazioni sono logiche
  dell'integrazione, senza entità (motore/logiche.py); il motore legge le entità visibili dalla macchina degli stati
  con i nomi di domani; scrive le impostazioni (e i valori interni insieme a loro) con
  ``ScritturaComandi`` (i servizi degli aiutanti di oggi); manda i comandi alla VMC con
  ``ClientVMC``;
- i 34 sensori con l'istante di fine dei timer del motore (sensori_timer.py);
- i 25 pulsanti degli script e dei comandi della scheda (pulsanti.py);
- la voce delle Notifiche Audio (10.1, voce.py): la scelta «Seleziona Voce Notifiche
  Audio», impostazione solo della versione nativa, e la chiamata che il motore fa per ogni
  Notifica Audio (``Contesto.voce``); dalla 10.2 anche «Seleziona Nome Voce», e il Profilo
  Audio rimette Google Translate (``ScriptInterno.alla_partenza``);
- il Segnale Luminoso (10.3, segnale.py): le sue 10 entità, solo della versione nativa, e
  il suo motore (una lampadina a colori mostra lo stato della VMC), agganciato agli script
  del motore (``ScriptInterno.aggancia``);
- «Pulisci cronologia Entità» (10.3.12): lo script del package cancella lo storico delle
  entità che nomina con il loro entity_id (quello di adesso, anche se l'utente lo ha
  cambiato: audit della 10.3.12, A4-X4, ``Contesto.chiama_servizio``); l'aggancio
  ``_pulisci_cronologia`` cancella quello di tutte le altre entità della VMC
  (``_fuori_dalla_pulizia_del_package``), così lo storico si cancella per tutte le entità
  della VMC, ognuna una volta sola;
- «Entità escluse dal Recorder» (10.3.12, ``SensoreEscluseRecorder``): le entità della VMC
  che il Recorder di Home Assistant non registra, riscritto quando ci sono tutte e quando
  l'utente cambia l'entity_id di un'entità (audit della 10.3.12, A4-X5);
- il riquadro di conferma di «Pulisci cronologia Entità» (10.3.13, audit della 10.3.12,
  B4-N1, ``InterruttoreConfermaPulizia``): l'interruttore della conferma dice quali entità
  della VMC hanno l'entity_id cambiato dall'utente (di fabbrica → di adesso), riscritto
  quando ci sono tutte e a ogni cambio, così l'elenco del riquadro mostra nome e ID di
  adesso;
- le statistiche orarie dei due totali dell'aria scambiata (10.3.8, statistiche.py):
  «Pulisci cronologia Entità» cancella anche quelle (``ScriptInterno.aggancia``); dalla
  10.3.11 all'avvio la cancellazione dello storico dei due totali rimasta da fare
  (``StatisticheTotali.avvia``).

Il collegamento con la voce di configurazione dell'integrazione è della fase 5:
``VMCAssemblata.avvia`` riceve chi aggiunge le entità a Home Assistant (``aggiungi``),
e ``aggiungi_con_piattaforme`` è il modo interno (simulatore, prove) di farlo senza
voce di configurazione.
"""

from __future__ import annotations

import importlib
import logging
from collections.abc import Awaitable, Callable, Mapping
from datetime import timedelta
from types import ModuleType
from typing import Any

from homeassistant.const import ATTR_ENTITY_ID
from homeassistant.core import CALLBACK_TYPE, Event, HomeAssistant, callback
from homeassistant.helpers import entity_registry as er
from homeassistant.helpers.entity import Entity
from homeassistant.helpers.entity_platform import EntityPlatform
from homeassistant.setup import async_setup_component

from .client import ClientVMC
from .comandi import (
    ComandoVMC,
    InterruttoreConfermaPulizia,
    ScritturaComandi,
    SensoreEscluseRecorder,
    crea_comandi,
)
from .entita import crea_entita, nome_visibile
from .motore.ha import Motore
from .motore.memoria_interna import MemoriaInterna
from .pulsanti import PulsanteVMC, crea_pulsanti
from .segnale import SegnaleLuminoso
from .sensori_template import (
    AnnunciDeiTimer,
    a_gruppi,
    chiave_del_sensore,
    in_ordine,
)
from .sensori_timer import SensoreTimer, collega_a_stato, crea_sensori_timer
from .statistiche import StatisticheTotali
from .tabelle import IMPOSTAZIONI
from .vmc import CHIAVE_VERSIONE, VMCNativa
from .voce import SceltaNomeVoceVMC, SceltaVoceVMC, VoceNotifiche

_LOGGER = logging.getLogger(__name__)

DOMINIO = "vmc_master"
CODICE_FASE4 = "custom_components.vmc_master.nativa.motore.generato_fase4.motore"
"""Il codice tradotto della fase 4 (``crea`` e ``comandi``)."""
CODICE_SENSORI = "custom_components.vmc_master.nativa.motore.generato_fase4.sensori"
"""I sensori template tradotti della fase 4 (``sensori``)."""

Aggiungi = Callable[[str, list[Entity]], Awaitable[None]]
"""Chi aggiunge a Home Assistant le entità di un dominio (es. «switch»)."""


@callback
def _rinomina(dati: er.EventEntityRegistryUpdatedData) -> bool:
    """Un evento del registro delle entità che cambia un entity_id (10.3.12, audit A4-X5)."""
    return dati["action"] == "update" and "old_entity_id" in dati


def configurazione_timer(nome: str) -> dict[str, dict[str, Any]]:
    """I 34 timer del package della VMC ``nome`` come la chiave ``timer:`` del package
    (oggetto -> nome, icona, durata): la configurazione dei timer del motore."""
    timer: dict[str, dict[str, Any]] = {}
    for chiave, voce in IMPOSTAZIONI.items():
        if not chiave.startswith("timer."):
            continue
        conf: dict[str, Any] = {"name": nome_visibile(voce["name"], nome)}
        for campo in ("icon", "duration"):
            if campo in voce:
                conf[campo] = voce[campo]
        timer[f"vmc_{nome}_{chiave.split('.', 1)[1]}"] = conf
    return timer


class VMCAssemblata:
    """Una VMC dell'integrazione nativa: tutte le sue parti, collegate."""

    def __init__(
        self,
        hass: HomeAssistant,
        nome: str,
        host: str,
        *,
        client: ClientVMC | None = None,
        prova_ping: Callable[[str], Any] | None = None,
        codice: ModuleType | None = None,
        codice_sensori: ModuleType | None = None,
        versione: bool = True,
    ) -> None:
        """Le parti della VMC ``nome`` all'indirizzo ``host``.

        ``client`` e ``prova_ping`` (facoltativi) sostituiscono il collegamento TCP e il
        ping veri (prove, simulatore); ``codice`` è il codice tradotto (di norma
        ``generato_fase4``) e ``codice_sensori`` quello dei sensori template (di norma
        ``generato_fase4.sensori``); con ``versione`` False la lettura della versione su
        GitHub non c'è (nessun sensore e nessuna lettura: come nel simulatore, che non va
        in rete).
        """
        self.hass = hass
        self.nome = nome
        self.vmc = VMCNativa(
            hass,
            None,
            nome,
            host,
            client=client,
            prova_ping=prova_ping,
            versione=versione,
        )
        self.stato = self.vmc.stato
        self.client = self.vmc.client
        self.memoria = MemoriaInterna(hass, nome, stato=self.stato)
        self.motore = Motore(hass, nome, memoria=self.memoria)
        self.c = self.motore.c
        # la voce delle Notifiche Audio (10.1): il motore manda ogni Notifica Audio alla
        # voce scelta per la VMC
        self.voce = VoceNotifiche(hass, nome)
        self.scelta_voce = SceltaVoceVMC(self.voce)
        self.scelta_nome_voce = SceltaNomeVoceVMC(self.voce)
        self.c.voce = self.voce
        self._codice = codice
        self._versione = versione
        if codice_sensori is None:
            codice_sensori = importlib.import_module(CODICE_SENSORI)
        # i sensori template (dopo il motore: i loro modelli leggono come il motore)
        self.template = in_ordine(hass, self.c, codice_sensori, host)
        # la chiave dall'unique_id (nel package è l'oggetto dell'entity_id): l'entity_id
        # che il sensore template si dà da solo evita quelli che hanno uno stato, quindi
        # dopo una ricarica (stati «unavailable» delle entità scaricate) sarebbe «..._2»
        coperti = {
            chiave_del_sensore(f"{e.entity_id.partition('.')[0]}.{e.unique_id}", nome)
            for e in self.template
        }
        sensori, binari = crea_entita(self.stato, self.vmc.letture_dei_sensori())
        if not versione:
            sensori = [s for s in sensori if s.chiave != CHIAVE_VERSIONE]
        # gli altri sensori: letture, sensori con memoria, i modelli che restano
        self.sensori = [s for s in sensori if s.chiave not in coperti]
        self.binari = [s for s in binari if s.chiave not in coperti]
        self.comandi: dict[str, list[ComandoVMC]] = crea_comandi(self.stato)
        # «Entità escluse dal Recorder» (10.3.12): le entità della VMC gliele dà ``avvia``
        self.escluse_recorder = next(
            voce
            for voce in self.comandi["sensor"]
            if isinstance(voce, SensoreEscluseRecorder)
        )
        # 10.3.13 (B4-N1): l'interruttore del riquadro di conferma di «Pulisci cronologia
        # Entità»; le entità rinominate gliele dà ``avvia``
        self.conferma_pulizia = next(
            voce
            for voce in self.comandi["switch"]
            if isinstance(voce, InterruttoreConfermaPulizia)
        )
        self.scrittura = ScritturaComandi(
            hass,
            [voce for gruppo in self.comandi.values() for voce in gruppo],
            memoria=self.memoria,
        )
        # il Segnale Luminoso (10.3): chiude le altre finestre di Opzioni con le
        # scritture delle impostazioni native
        self.segnale = SegnaleLuminoso(hass, nome, self.scrittura)
        # le statistiche orarie dei due totali dell'aria scambiata (10.3.8)
        self.statistiche = StatisticheTotali(hass, nome)
        self.pulsanti: list[PulsanteVMC] = []
        self.sensori_timer: list[SensoreTimer] = []
        self.annunci_timer: AnnunciDeiTimer | None = None
        self._annulla: list[CALLBACK_TYPE] = []

    @property
    def codice(self) -> ModuleType:
        """Il codice tradotto con tutte le opzioni della fase 4."""
        if self._codice is None:
            self._codice = importlib.import_module(CODICE_FASE4)
        return self._codice

    def entita(self) -> dict[str, list[Entity]]:
        """Le entità della VMC per dominio (dopo ``avvia``)."""
        uscita: dict[str, list[Entity]] = {}
        for dominio, gruppo in self.comandi.items():
            uscita.setdefault(dominio, []).extend(gruppo)
        uscita.setdefault("select", []).extend((self.scelta_voce, self.scelta_nome_voce))
        uscita.setdefault("sensor", []).extend(self.sensori)
        uscita.setdefault("binary_sensor", []).extend(self.binari)
        for dominio, gruppo in a_gruppi(self.template):
            uscita[dominio].extend(gruppo)
        uscita["sensor"].extend(self.sensori_timer)
        uscita.setdefault("button", []).extend(self.pulsanti)
        for dominio, gruppo in self.segnale.entita().items():
            uscita[dominio].extend(gruppo)
        return uscita

    async def avvia(self, aggiungi: Aggiungi) -> None:
        """Avvia la VMC: impostazioni, letture e sensori, motore, timer e pulsanti.

        ``aggiungi(dominio, entità)`` aggiunge le entità a Home Assistant.
        """
        # i valori interni e le impostazioni prima di tutto: i loro valori (iniziali o
        # ripristinati, come gli aiutanti all'avvio) sono gli ingressi dei modelli
        await self.memoria.async_carica()
        for dominio, gruppo in self.comandi.items():
            await aggiungi(dominio, list(gruppo))
        # con le impostazioni anche la voce delle Notifiche Audio (scelta ripristinata)
        await aggiungi("select", [self.scelta_voce, self.scelta_nome_voce])
        await self.vmc.avvia()
        await aggiungi("sensor", list(self.sensori))
        await aggiungi("binary_sensor", list(self.binari))
        # il motore: le impostazioni native per le scritture, poi logiche, script,
        # comandi e timer
        self.c.scrittura = self.scrittura
        codice = self.codice
        await self.motore.avvia(
            codice.crea,
            comandi=codice.comandi,
            invia=self.client.comanda,
            timer=configurazione_timer(self.nome),
        )
        # 10.2: il Profilo Audio (anche dentro il Profilo Inizializzazione) rimette Google
        # Translate come voce delle Notifiche Audio, a ogni partenza
        interni = self.c.interni
        assert interni is not None
        interni.script[f"vmc_{self.nome}_audio_profilo"].alla_partenza = (
            self.voce.profilo_audio
        )
        # i sensori template dopo il motore: i loro modelli leggono anche dai timer del
        # motore (che ci sono da qui), e i cambi dei timer arrivano a chi li segue.
        # Home Assistant li fa partire all'avvio (EVENT_HOMEASSISTANT_START, prima che
        # le automazioni agganciano i trigger), o subito se è già avviato
        timer = self.c.timer
        assert timer is not None
        self.annunci_timer = AnnunciDeiTimer(self.hass, timer)
        self._annulla.append(self.annunci_timer.ferma)
        # nell'ordine del package, sensori e sensori binari insieme (a_gruppi)
        for dominio, gruppo in a_gruppi(self.template):
            await aggiungi(dominio, gruppo)
        self._annulla.append(collega_a_stato(timer, self.stato))
        self.sensori_timer = crea_sensori_timer(timer, self.stato)
        self.pulsanti = crea_pulsanti(self.c)
        await aggiungi("sensor", list(self.sensori_timer))
        await aggiungi("button", list(self.pulsanti))
        # 10.3: il Segnale Luminoso per ultimo (impostazioni e fotografia ripristinate),
        # agganciato agli script del motore, poi il suo motore
        for dominio, gruppo in self.segnale.entita().items():
            await aggiungi(dominio, gruppo)
        for chiave, aggancio in self.segnale.agganci().items():
            self._annulla.append(
                interni.script[f"vmc_{self.nome}_{chiave}"].aggancia(aggancio)
            )
        self.segnale.avvia()
        # 10.3.12: «Pulisci cronologia Entità» cancella anche lo storico delle entità della
        # VMC che lo script del package non nomina
        self._annulla.append(
            interni.script[f"vmc_{self.nome}_pulisci_cronologia_entita"].aggancia(
                self._pulisci_cronologia
            )
        )
        # 10.3.8: «Pulisci cronologia Entità» cancella anche le statistiche orarie dei due
        # totali dell'aria scambiata
        for chiave, aggancio in self.statistiche.agganci().items():
            self._annulla.append(
                interni.script[f"vmc_{self.nome}_{chiave}"].aggancia(aggancio)
            )
        # 10.3.11: la cancellazione dello storico dei due totali rimasta da fare (Home
        # Assistant riavviato o VMC ricaricata nei 30 s dopo l'azzeramento)
        self._annulla.append(self.statistiche.avvia())
        # 10.3.1: VMC tolta (eliminata, disattivata o ricaricata): la lampadina torna com'era
        self._annulla.append(self.segnale.lascia)
        # 10.3.12: le entità escluse dal Recorder, ora che ci sono tutte le entità
        self.escluse_recorder.entita_della_vmc = self.entita_registrate
        self.escluse_recorder.aggiorna()
        # 10.3.13 (audit della 10.3.12, B4-N1): le entità con l'entity_id cambiato per il
        # riquadro di conferma di «Pulisci cronologia Entità»
        self.conferma_pulizia.rinominate = self.entita_rinominate
        self.conferma_pulizia.aggiorna()
        # 10.3.12 (audit della 10.3.12, A4-X5): e di nuovo quando l'utente cambia l'entity_id
        # di un'entità (prima giuste solo dopo il ricaricamento della VMC)
        self._annulla.append(
            self.hass.bus.async_listen(
                er.EVENT_ENTITY_REGISTRY_UPDATED, self._rinominata, _rinomina
            )
        )

    def entita_registrate(self) -> list[str]:
        """Gli entity_id di tutte le entità della VMC aggiunte a Home Assistant (quelli di
        adesso, anche se l'utente li ha cambiati). 10.3.12 (audit A4-X5): dal registro delle
        entità, giusti anche subito dopo la rinomina, prima che Home Assistant rimetta
        l'entità con l'entity_id nuovo."""
        registro = er.async_get(self.hass)
        return [
            registro.async_get_entity_id(
                voce.entity_id.partition(".")[0], DOMINIO, voce.unique_id
            )
            or voce.entity_id
            for gruppo in self.entita().values()
            for voce in gruppo
        ]

    def entita_rinominate(self) -> dict[str, str]:
        """Le entità della VMC a cui l'utente ha cambiato l'entity_id: entity_id di fabbrica
        (dominio e unique_id, che è l'oggetto di fabbrica) → entity_id di adesso, dal
        registro delle entità come ``entita_registrate`` (10.3.13, audit della 10.3.12,
        B4-N1)."""
        registro = er.async_get(self.hass)
        rinominate = {}
        for gruppo in self.entita().values():
            for voce in gruppo:
                dominio = voce.entity_id.partition(".")[0]
                fabbrica = f"{dominio}.{voce.unique_id}"
                adesso = (
                    registro.async_get_entity_id(dominio, DOMINIO, voce.unique_id)
                    or voce.entity_id
                )
                if adesso != fabbrica:
                    rinominate[fabbrica] = adesso
        return rinominate

    @callback
    def _rinominata(self, _evento: Event[er.EventEntityRegistryUpdatedData]) -> None:
        """Un entity_id cambiato nel registro delle entità: «Entità escluse dal Recorder»
        si riscrive con gli entity_id di adesso (10.3.12, audit A4-X5) e l'interruttore della
        conferma di «Pulisci cronologia Entità» con le entità rinominate (10.3.13, B4-N1)."""
        self.escluse_recorder.aggiorna()
        self.conferma_pulizia.aggiorna()

    def _fuori_dalla_pulizia_del_package(self) -> list[Entity]:
        """Le entità della VMC che il passo ``recorder.purge_entities`` dello script «Pulisci
        cronologia Entità» del package non nomina con il loro entity_id: i 25 pulsanti (nel
        package script e comandi di shell), i 34 sensori con l'istante di fine dei timer (nel
        package timer), le 2 scelte della voce delle Notifiche Audio e le 10 entità del
        Segnale Luminoso (solo della versione nativa) e «Entità escluse dal Recorder» (nel
        package esclusa dal Recorder, quindi fuori dall'elenco)."""
        return [
            *self.pulsanti,
            *self.sensori_timer,
            self.scelta_voce,
            self.scelta_nome_voce,
            *(voce for gruppo in self.segnale.entita().values() for voce in gruppo),
            self.escluse_recorder,
        ]

    def _pulisci_cronologia(self, _variabili: Mapping[str, Any]) -> Awaitable[Any] | None:
        """«Pulisci cronologia Entità» (10.3.12): lo storico delle entità della VMC che lo
        script del package non nomina (``_fuori_dalla_pulizia_del_package``), con lo stesso
        servizio e lo stesso ``keep_days`` dello script, se c'è il recorder; lo script parte
        dopo la chiamata. Le statistiche non si toccano (``recorder.purge_entities`` cancella
        solo lo storico): le medie del Rischio Muffa restano."""
        if "recorder" not in self.hass.config.components:
            return None
        return self.hass.services.async_call(
            "recorder",
            "purge_entities",
            {
                ATTR_ENTITY_ID: [
                    voce.entity_id for voce in self._fuori_dalla_pulizia_del_package()
                ],
                "keep_days": 0,
            },
            blocking=True,
        )

    async def ferma(self) -> None:
        """Ferma letture, motore (logiche, script e timer) e collegamenti."""
        for annulla in self._annulla:
            annulla()
        self._annulla.clear()
        await self.motore.ferma()
        if self.c.timer is not None:
            self.c.timer.ferma()
        self.vmc.ferma()
        self.memoria.ferma()


async def aggiungi_con_piattaforme(hass: HomeAssistant) -> Aggiungi:
    """Il modo interno di aggiungere le entità senza voce di configurazione (simulatore,
    prove): una piattaforma ``vmc_master`` per dominio, come quelle che la voce di
    configurazione creerà nella fase 5. Avvia le integrazioni dei domini che servono."""
    piattaforme: dict[str, EntityPlatform] = {}

    async def aggiungi(dominio: str, entita: list[Entity]) -> None:
        if (piattaforma := piattaforme.get(dominio)) is None:
            if not await async_setup_component(hass, dominio, {}):
                raise RuntimeError(f"{dominio} non si avvia")
            piattaforma = piattaforme[dominio] = EntityPlatform(
                hass=hass,
                logger=_LOGGER,
                domain=dominio,
                platform_name=DOMINIO,
                platform=None,
                scan_interval=timedelta(seconds=30),
                entity_namespace=None,
            )
        await piattaforma.async_add_entities(entita)

    return aggiungi
