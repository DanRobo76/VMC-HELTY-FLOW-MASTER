"""10.3.8: il grafico di «Totale Aria Scambiata al Giorno» e «Totale N° Ricambi Aria al
Giorno» mostra anche i giorni passati, ora per ora (scelta B del proprietario, 04-12-2026:
«B, se poi l'utente vuole cancellare i registri con lo script può farlo», solo «per questi
sensori»).

- I due totali hanno ``state_class`` (statistiche orarie a lungo termine di Home Assistant):
  il totale ``total_increasing`` (cresce e a mezzanotte riparte da 0), i ricambi ``total``
  (scendono anche quando si aumenta il volume ambiente). Nessun altro sensore cambia:
  «Tempo Mancante al Prossimo Ricambio» resta senza statistiche.
- «Azzera Totale Aria Scambiata» (a mezzanotte e dal pulsante della scheda) azzera subito i
  contatori e cancella subito lo storico di Tempo Mancante e dei contatori; quello dei due
  totali lo cancella 30 secondi dopo, quando Home Assistant ha salvato le statistiche dei 5
  minuti prima della mezzanotte (alle 00:00:10).
- «Pulisci cronologia Entità» cancella anche le statistiche orarie dei due totali della sua
  VMC (solo quelle: le statistiche del Rischio Muffa servono alle medie), se c'è il recorder.

La prova con il registro vero (mezzanotte, statistiche, pulizia) è in
test_v1038_statistiche_registro.py.
"""

from __future__ import annotations

import asyncio
import re
from datetime import timedelta
from pathlib import Path
from typing import Any
from unittest.mock import MagicMock

import pytest
from freezegun.api import FrozenDateTimeFactory
from homeassistant.core import Context, HomeAssistant, ServiceCall
from homeassistant.helpers.recorder import DATA_INSTANCE
from homeassistant.util import dt as dt_util
from pytest_homeassistant_custom_component.common import async_fire_time_changed

import custom_components.vmc_master  # noqa: F401  # prima delle fixture (vedi conftest)
from custom_components.vmc_master.nativa.statistiche import (
    OGGETTI_TOTALI,
    StatisticheTotali,
    statistiche_della_vmc,
)
from custom_components.vmc_master.nativa.tabelle import SENSORI
from tests.test_v101_voce_notifiche import (
    TIMER_RIMASTI,
    _avvia,
    rete_finta,  # noqa: F401  # la fixture automatica (VMC finta, nessuna rete)
)

RADICE = Path(__file__).resolve().parents[1]
PACKAGE = RADICE / "custom_components" / "vmc_master" / "package" / "vmc_master.yaml"
TOTALE = "sensor.vmc_master_status_calcolo_aria_scambiata_totale"
CICLI = "sensor.vmc_master_cicli_ricambio_aria"
TEMPO_MANCANTE = "sensor.vmc_master_tempo_mancante_ricambio"
CONTATORI = [
    f"input_number.vmc_master_aria_scambiata_{c}"
    for c in ("v1", "v2", "v3", "v4", "iperventilazione", "notte", "freecooling")
]
RICOMINCIO = "input_number.vmc_master_aria_scambiata_ricomincio"
AZZERA = "script.vmc_master_azzera_aria_scambiata"


def _classi_di_stato_package() -> dict[str, str | None]:
    """Per ogni sensore del package (``default_entity_id``) la sua ``state_class``."""
    classi: dict[str, str | None] = {}
    attuale = None
    for riga in PACKAGE.read_text(encoding="utf-8").splitlines():
        if trovato := re.match(r"\s*- default_entity_id: (sensor\.\S+)", riga):
            attuale = trovato.group(1)
            classi[attuale] = None
        elif re.match(r"\s*- (sensor|binary_sensor|trigger):", riga):
            attuale = None
        elif attuale and (trovato := re.match(r"\s+state_class: (\S+)", riga)):
            classi[attuale] = trovato.group(1)
    return classi


def test_classi_di_stato_package() -> None:
    """Nel package (la fonte del motore) i due totali hanno ``state_class``; solo loro sono
    totali, Tempo Mancante resta senza."""
    classi = _classi_di_stato_package()
    assert classi[TOTALE] == "total_increasing"
    assert classi[CICLI] == "total"
    assert classi[TEMPO_MANCANTE] is None
    totali = {e for e, c in classi.items() if c in ("total", "total_increasing")}
    assert totali == {TOTALE, CICLI}


def test_classi_di_stato_nativa() -> None:
    """Le tabelle della nativa: le stesse due classi, sugli stessi due sensori."""
    totali = {
        chiave: voce["classe_stato"]
        for chiave, voce in SENSORI.items()
        if voce.get("classe_stato") in ("total", "total_increasing")
    }
    assert totali == {
        "sensor.status_calcolo_aria_scambiata_totale": "total_increasing",
        "sensor.cicli_ricambio_aria": "total",
    }
    assert "classe_stato" not in SENSORI["sensor.tempo_mancante_ricambio"]


def test_statistiche_della_vmc() -> None:
    """Gli id delle statistiche sono gli entity_id dei due totali della VMC."""
    assert OGGETTI_TOTALI == (
        "status_calcolo_aria_scambiata_totale",
        "cicli_ricambio_aria",
    )
    assert statistiche_della_vmc("master") == [TOTALE, CICLI]
    assert statistiche_della_vmc("sala") == [
        "sensor.vmc_sala_status_calcolo_aria_scambiata_totale",
        "sensor.vmc_sala_cicli_ricambio_aria",
    ]


# ------------------------------------------------------------------- con la VMC nativa
async def _lascia_girare() -> None:
    """Lascia girare il ciclo degli eventi senza aspettare gli script fermi nelle pause."""
    for _ in range(200):
        await asyncio.sleep(0)


async def _contatore(vmc, entity_id: str, valore: float) -> None:
    """Un contatore dell'aria scambiata (valore interno della VMC) come lo scrive il motore."""
    await vmc.memoria.async_chiama(
        "input_number",
        "set_value",
        {"entity_id": entity_id, "value": valore},
        Context(),
    )
    await _lascia_girare()


def _purge(hass: HomeAssistant) -> list[tuple[Any, list[str], int]]:
    """``recorder.purge_entities`` finto: (quando, entity_id, keep_days) di ogni chiamata."""
    pulizie: list[tuple[Any, list[str], int]] = []

    async def pulisci(chiamata: ServiceCall) -> None:
        entita = chiamata.data["entity_id"]
        pulizie.append(
            (
                dt_util.utcnow(),
                [entita] if isinstance(entita, str) else list(entita),
                chiamata.data["keep_days"],
            )
        )

    hass.services.async_register("recorder", "purge_entities", pulisci)
    return pulizie


@TIMER_RIMASTI
async def test_attributi_dei_due_totali(hass: HomeAssistant) -> None:
    """In Home Assistant i due totali hanno ``state_class`` e unità; Tempo Mancante no.
    Con i contatori il totale è la loro somma, i ricambi il totale diviso per il volume."""
    (vmc,) = await _avvia(hass)
    totale = hass.states.get(TOTALE)
    cicli = hass.states.get(CICLI)
    assert totale.attributes["state_class"] == "total_increasing"
    assert totale.attributes["unit_of_measurement"] == "m³"
    assert cicli.attributes["state_class"] == "total"
    assert cicli.attributes["unit_of_measurement"] == "Ricambi"
    assert "state_class" not in hass.states.get(TEMPO_MANCANTE).attributes
    await _contatore(vmc, CONTATORI[0], 10.0)
    await _contatore(vmc, CONTATORI[1], 5.5)
    assert float(hass.states.get(TOTALE).state) == 15.5
    assert float(hass.states.get(CICLI).state) == 0.0  # volume ambiente non inserito
    await hass.services.async_call(
        "number",
        "set_value",
        {"entity_id": "number.vmc_master_volume_da_inserire", "value": 50},
        blocking=True,
    )
    await _lascia_girare()
    assert float(hass.states.get(CICLI).state) == 0.31  # 15,5 m³ / 50 m³


@TIMER_RIMASTI
async def test_azzera_cancella_i_totali_30_secondi_dopo(
    hass: HomeAssistant, freezer: FrozenDateTimeFactory
) -> None:
    """Azzera Totale Aria Scambiata: contatori a 0 e storico di Tempo Mancante e contatori
    cancellato subito; lo storico dei due totali 30 secondi dopo (keep_days 0)."""
    (vmc,) = await _avvia(hass)
    pulizie = _purge(hass)
    await _contatore(vmc, CONTATORI[0], 12.0)
    assert float(hass.states.get(TOTALE).state) == 12.0
    inizio = dt_util.utcnow()
    await vmc.c.interni.chiama("turn_on", {}, {"entity_id": [AZZERA]}, Context())
    await _lascia_girare()
    assert float(hass.states.get(TOTALE).state) == 0.0
    assert float(hass.states.get(CICLI).state) == 0.0
    assert pulizie == [(inizio, [TEMPO_MANCANTE, *CONTATORI, RICOMINCIO], 0)]
    for _ in range(29):
        freezer.tick(timedelta(seconds=1))
        async_fire_time_changed(hass)
        await _lascia_girare()
    assert len(pulizie) == 1  # dopo 29 secondi lo storico dei totali c'è ancora
    freezer.tick(timedelta(seconds=1))
    async_fire_time_changed(hass)
    await _lascia_girare()
    assert pulizie[1] == (inizio + timedelta(seconds=30), [TOTALE, CICLI], 0)
    assert len(pulizie) == 2


@TIMER_RIMASTI
async def test_pulisci_cancella_le_statistiche_dei_due_totali(
    hass: HomeAssistant,
) -> None:
    """Pulisci cronologia Entità: con il recorder chiede subito, prima di cancellare lo
    storico, la cancellazione delle statistiche dei due totali della sua VMC (non di
    un'altra VMC)."""
    master, sala = await _avvia(hass, "master", "sala")
    ordine: list[tuple[str, list[str]]] = []
    istanza = MagicMock()
    istanza.async_clear_statistics.side_effect = lambda ids: ordine.append(
        ("statistiche", list(ids))
    )

    async def pulisci(chiamata: ServiceCall) -> None:
        ordine.append(("storico", list(chiamata.data["entity_id"])))

    hass.services.async_register("recorder", "purge_entities", pulisci)
    hass.config.components.add("recorder")
    hass.data[DATA_INSTANCE] = istanza
    try:
        await master.c.interni.chiama(
            "vmc_master_pulisci_cronologia_entita", {}, {}, Context()
        )
        await hass.async_block_till_done()
        _statistiche_poi_storico(ordine, [TOTALE, CICLI])
        ordine.clear()
        await sala.c.interni.chiama(
            "vmc_sala_pulisci_cronologia_entita", {}, {}, Context()
        )
        await hass.async_block_till_done()
        _statistiche_poi_storico(ordine, statistiche_della_vmc("sala"))
    finally:
        hass.data.pop(DATA_INSTANCE)
        hass.config.components.remove("recorder")


def _statistiche_poi_storico(
    ordine: list[tuple[str, list[str]]], totali: list[str]
) -> None:
    """Una sola cancellazione delle statistiche (dei due totali della VMC), chiesta prima
    della cancellazione dello storico dei due totali (il passo del package)."""
    statistiche = [i for i, (tipo, _) in enumerate(ordine) if tipo == "statistiche"]
    assert statistiche == [statistiche[0]]
    assert ordine[statistiche[0]][1] == totali
    con_i_totali = [
        i
        for i, (tipo, entita) in enumerate(ordine)
        if tipo == "storico" and set(totali) <= set(entita)
    ]
    assert len(con_i_totali) == 1
    assert statistiche[0] < con_i_totali[0]


async def test_senza_recorder_nessuna_cancellazione(hass: HomeAssistant) -> None:
    """Senza il recorder l'aggancio non fa niente (come per le entità del Segnale
    Luminoso); con il recorder cancella le due statistiche."""
    statistiche = StatisticheTotali(hass, "master")
    aggancio = statistiche.agganci()["pulisci_cronologia_entita"]
    istanza = MagicMock()
    hass.data[DATA_INSTANCE] = istanza
    try:
        aggancio({})  # «recorder» non tra i componenti
        istanza.async_clear_statistics.assert_not_called()
        hass.config.components.add("recorder")
        aggancio({"qualsiasi": 1})
    finally:
        hass.data.pop(DATA_INSTANCE)
        if "recorder" in hass.config.components:
            hass.config.components.remove("recorder")
    istanza.async_clear_statistics.assert_called_once_with([TOTALE, CICLI])


@pytest.mark.parametrize("chiave", ["pulisci_cronologia_entita"])
def test_agganci_solo_pulisci(hass: HomeAssistant, chiave: str) -> None:
    """Un solo aggancio, a Pulisci cronologia Entità (Azzera non tocca le statistiche)."""
    assert list(StatisticheTotali(hass, "master").agganci()) == [chiave]
