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
"""

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any

from homeassistant.core import HomeAssistant, callback
from homeassistant.helpers import recorder

if TYPE_CHECKING:
    from .motore.interni import Aggancio

OGGETTI_TOTALI = ("status_calcolo_aria_scambiata_totale", "cicli_ricambio_aria")
"""Gli oggetti degli entity_id dei due totali dell'aria scambiata, con le statistiche."""


def statistiche_della_vmc(nome: str) -> list[str]:
    """Gli id delle statistiche (gli entity_id) dei due totali della VMC ``nome``."""
    return [f"sensor.vmc_{nome}_{oggetto}" for oggetto in OGGETTI_TOTALI]


class StatisticheTotali:
    """Le statistiche orarie dei due totali della VMC ``nome``."""

    def __init__(self, hass: HomeAssistant, nome: str) -> None:
        self.hass = hass
        self.nome = nome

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
