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
"""

from __future__ import annotations

import asyncio
from collections.abc import Mapping
from datetime import datetime, timedelta
from itertools import pairwise
from typing import TYPE_CHECKING, Any

from homeassistant.core import CALLBACK_TYPE, HomeAssistant, callback
from homeassistant.helpers import recorder
from homeassistant.util import dt as dt_util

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
        azzerato = await istanza.async_add_executor_job(self._ultimo_azzeramento)
        if azzerato is None:
            return
        await asyncio.sleep((azzerato + ATTESA_PULIZIA - dt_util.utcnow()).total_seconds())
        istanza.queue_task(
            PurgeEntitiesTask(set(statistiche_della_vmc(self.nome)).__contains__, azzerato)
        )

    def _ultimo_azzeramento(self) -> datetime | None:
        """L'istante dell'ultimo azzeramento del totale nel database (nel thread del
        recorder): l'ultimo 0 salvato subito dopo un valore sopra 0."""
        from homeassistant.components.recorder.history import state_changes_during_period

        totale = statistiche_della_vmc(self.nome)[0]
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
            statistiche_della_vmc(self.nome)
        )
