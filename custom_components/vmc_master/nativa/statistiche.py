"""Le statistiche orarie dei due totali dell'aria scambiata (10.3.8, solo nativa).

«Totale Aria Scambiata al Giorno» e «Totale N° Ricambi Aria al Giorno» hanno le statistiche
orarie a lungo termine di Home Assistant (``state_class``): a mezzanotte lo script «Azzera
Totale Aria Scambiata» cancella il loro storico al secondo (``recorder.purge_entities``, che
non tocca le statistiche) e le statistiche orarie restano, così il grafico dei due totali
mostra anche i giorni passati, ora per ora.

«Pulisci cronologia Entità» cancella lo storico di tutte le entità della VMC; con
l'aggancio di ``StatisticheTotali`` cancella anche le statistiche orarie dei due totali, così
l'utente può togliere dal database anche quelle. Le statistiche dei sensori del Rischio
Muffa restano: servono alle medie di 4, 8 e 12 settimane.

10.3.11: lo script cancella lo storico dei due totali 30 s dopo l'azzeramento; se nel frattempo
Home Assistant si riavvia (o la VMC si ricarica) lo script si ferma prima e lo storico al
secondo di prima dell'azzeramento resterebbe nel database fino all'azzeramento dopo. All'avvio
della VMC ``StatisticheTotali.avvia`` fa la cancellazione rimasta da fare: cerca nel database
l'ultimo azzeramento del totale (un valore sopra 0 seguito subito da 0) e cancella lo storico
dei due totali di prima di quell'istante, quando il recorder ha in coda le statistiche
mancanti dell'avvio e almeno 30 s dopo l'azzeramento (come lo script: Home Assistant ha già
salvato le statistiche con l'ultimo valore prima dell'azzeramento). Lo storico
dall'azzeramento in poi e le statistiche restano; se lo script ha già cancellato lo storico non
c'è più nessun azzeramento da trovare e non si cancella nulla.

10.3.12 (audit della 10.3.12, A4-X4): l'utente può cambiare l'entity_id di un'entità della VMC
(Impostazioni → Entità) e il Recorder sposta storico e statistiche sull'entity_id nuovo. Ogni
cancellazione e ogni lettura nel Recorder usa quindi l'entity_id di adesso (``di_adesso``): le
statistiche dei due totali, lo storico rimasto da cancellare, i passi ``recorder.purge_entities``
degli script del motore e le statistiche delle medie.
"""

from __future__ import annotations

import asyncio
from collections.abc import Mapping
from datetime import datetime, timedelta
from itertools import pairwise
from typing import TYPE_CHECKING, Any

from homeassistant.core import CALLBACK_TYPE, HomeAssistant, callback
from homeassistant.helpers import entity_registry as er
from homeassistant.helpers import recorder
from homeassistant.util import dt as dt_util

from ..const import DOMAIN

if TYPE_CHECKING:
    from .motore.interni import Aggancio

OGGETTI_TOTALI = ("status_calcolo_aria_scambiata_totale", "cicli_ricambio_aria")
"""Gli oggetti degli entity_id dei due totali dell'aria scambiata, con le statistiche."""


ATTESA_PULIZIA = timedelta(seconds=30)
"""Come lo script «Azzera Totale Aria Scambiata»: lo storico dei due totali si cancella 30 s
dopo l'azzeramento, quando Home Assistant ha già salvato le statistiche (10.3.11)."""


def statistiche_della_vmc(nome: str) -> list[str]:
    """Gli id delle statistiche (gli entity_id) dei due totali della VMC ``nome``."""
    return [f"sensor.vmc_{nome}_{oggetto}" for oggetto in OGGETTI_TOTALI]


def di_adesso(hass: HomeAssistant, entity_id: str) -> str:
    """L'entity_id di adesso di un'entità della VMC, dal suo entity_id di fabbrica
    (10.3.12, audit A4-X4): l'utente può cambiarlo (Impostazioni → Entità), l'unique_id
    resta l'oggetto di fabbrica (``vmc_‹nome›_‹oggetto›``). Un entity_id che non è di
    un'entità della VMC (un valore interno del motore, un'entità di un'altra integrazione)
    resta com'è."""
    dominio, _, oggetto = entity_id.partition(".")
    return er.async_get(hass).async_get_entity_id(dominio, DOMAIN, oggetto) or entity_id


def _numero(stato: str) -> float | None:
    """Il valore di uno stato salvato, se è un numero."""
    try:
        return float(stato)
    except ValueError:
        return None


class StatisticheTotali:
    """Le statistiche orarie dei due totali della VMC ``nome``."""

    def __init__(self, hass: HomeAssistant, nome: str) -> None:
        self.hass = hass
        self.nome = nome

    @callback
    def avvia(self) -> CALLBACK_TYPE:
        """All'avvio della VMC: la cancellazione dello storico dei due totali rimasta da fare
        (10.3.11), se c'è il recorder; rende la funzione che la ferma (VMC tolta)."""
        if "recorder" not in self.hass.config.components:
            return lambda: None
        compito = self.hass.async_create_background_task(
            self._pulizia_rimasta(), f"vmc_master {self.nome}: storico dei due totali"
        )

        @callback
        def ferma() -> None:
            compito.cancel()

        return ferma

    async def _pulizia_rimasta(self) -> None:
        """Cancella lo storico dei due totali di prima dell'ultimo azzeramento nel database
        (il recorder lo cancella con la stessa operazione di ``recorder.purge_entities``)."""
        from homeassistant.components.recorder.tasks import PurgeEntitiesTask

        istanza = recorder.get_instance(self.hass)
        # all'avvio di Home Assistant il recorder è pronto dopo aver messo in coda le
        # statistiche mancanti: la cancellazione arriva dopo
        await istanza.async_recorder_ready.wait()
        # 10.3.12 (A4-X4): gli entity_id di adesso dei due totali
        totali = [di_adesso(self.hass, s) for s in statistiche_della_vmc(self.nome)]
        azzerato = await istanza.async_add_executor_job(
            self._ultimo_azzeramento, totali[0]
        )
        if azzerato is None:
            return
        await asyncio.sleep((azzerato + ATTESA_PULIZIA - dt_util.utcnow()).total_seconds())
        istanza.queue_task(PurgeEntitiesTask(set(totali).__contains__, azzerato))

    def _ultimo_azzeramento(self, totale: str) -> datetime | None:
        """L'istante dell'ultimo azzeramento del ``totale`` nel database (nel thread del
        recorder): l'ultimo 0 salvato subito dopo un valore sopra 0."""
        from homeassistant.components.recorder.history import state_changes_during_period

        stati = state_changes_during_period(
            self.hass,
            dt_util.utc_from_timestamp(0),
            entity_id=totale,
            no_attributes=True,
            include_start_time_state=False,
        ).get(totale, [])
        azzeramenti = [
            dopo.last_updated
            for prima, dopo in pairwise(stati)
            if _numero(prima.state) and _numero(dopo.state) == 0
        ]
        return azzeramenti[-1] if azzeramenti else None

    def agganci(self) -> dict[str, Aggancio]:
        """Gli agganci agli script del motore (chiave dello script senza «vmc_‹nome›_»)."""
        return {"pulisci_cronologia_entita": self._pulisci_cronologia}

    @callback
    def _pulisci_cronologia(self, _variabili: Mapping[str, Any]) -> None:
        """Pulisci cronologia Entità: anche le statistiche orarie dei due totali, se c'è il
        recorder (come per le entità del Segnale Luminoso; l'istanza dall'aiuto pubblico
        ``get_instance``, mai da ``hass.data``). La cancellazione va in coda al recorder
        prima di quella dello storico dei due totali, che lo script chiede dopo."""
        if "recorder" not in self.hass.config.components:
            return
        recorder.get_instance(self.hass).async_clear_statistics(
            [di_adesso(self.hass, s) for s in statistiche_della_vmc(self.nome)]
        )
