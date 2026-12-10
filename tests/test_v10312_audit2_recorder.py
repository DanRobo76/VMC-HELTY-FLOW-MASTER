"""10.3.12 (audit della 10.3.12, A4-X3): la versione nativa senza il Recorder.

La versione nativa funziona anche senza il Recorder (Home Assistant senza ``recorder:`` né
``default_config``): gli agganci di «Pulisci cronologia Entità», le statistiche dei due totali ed
«Entità escluse dal Recorder» lo controllano già. Gli script del motore, tradotti dal package (dove
il Recorder c'è sempre), cominciano invece con ``recorder.purge_entities``: senza il Recorder il
servizio non c'è e lo script si fermava al primo passo. «Azzera Totale Aria Scambiata» non azzerava
mai i totali (né con il pulsante né a mezzanotte) e «Pulisci cronologia Entità» non spegneva la
conferma. Ora il passo, senza il servizio, non fa nulla e lo script va avanti (``PULIZIA_STORICO``
del motore); con il Recorder il passo resta com'era.

Su 544baef falliscono tutte e tre: i totali restano e la conferma resta accesa.
"""

from __future__ import annotations

import asyncio
import logging
from datetime import timedelta

import pytest
from freezegun.api import FrozenDateTimeFactory
from homeassistant.core import Context, HomeAssistant
from homeassistant.util import dt as dt_util
from pytest_homeassistant_custom_component.common import async_fire_time_changed

import custom_components.vmc_master  # noqa: F401  # prima delle fixture (vedi conftest)
from tests.test_v101_voce_notifiche import (
    TIMER_RIMASTI,
    _avvia,
    rete_finta,  # noqa: F401  # la fixture automatica (VMC finta, nessuna rete)
)

CONTATORI = [
    f"input_number.vmc_master_aria_scambiata_{c}"
    for c in ("v1", "v2", "v3", "v4", "iperventilazione", "notte", "freecooling")
]
TOTALE = "sensor.vmc_master_status_calcolo_aria_scambiata_totale"
AZZERA = "button.vmc_master_azzera_aria_scambiata"
PULISCI = "button.vmc_master_pulisci_cronologia_entita"
CONFERMA = "switch.vmc_master_conferma_pulizia_cronologia"


async def _lascia_girare() -> None:
    for _ in range(200):
        await asyncio.sleep(0)


async def _contatore(vmc, entity_id: str, valore: float) -> None:
    """Un contatore dell'aria scambiata (valore interno della VMC) come lo scrive il motore."""
    await vmc.memoria.async_chiama(
        "input_number", "set_value", {"entity_id": entity_id, "value": valore}, Context()
    )
    await _lascia_girare()


def _errori_degli_script(caplog: pytest.LogCaptureFixture) -> list[str]:
    return [
        r.getMessage()
        for r in caplog.records
        if r.levelno >= logging.ERROR and "purge_entities" in r.getMessage()
    ]


@TIMER_RIMASTI
async def test_azzera_senza_recorder_azzera_i_totali(
    hass: HomeAssistant, freezer: FrozenDateTimeFactory, caplog: pytest.LogCaptureFixture
) -> None:
    """Senza il Recorder il pulsante «Azzera Totale Aria Scambiata» riporta a 0 i contatori e lo
    script arriva in fondo (anche il passo dopo la pausa di 30 s), senza errori."""
    (vmc,) = await _avvia(hass)
    assert not hass.services.has_service("recorder", "purge_entities")
    for k, contatore in enumerate(CONTATORI):
        await _contatore(vmc, contatore, 10.0 + k)
    assert float(hass.states.get(TOTALE).state) == 91.0
    await hass.services.async_call("button", "press", {"entity_id": AZZERA}, blocking=True)
    await _lascia_girare()
    assert [vmc.memoria.stato(c).state for c in CONTATORI] == ["0.0"] * 7
    assert float(hass.states.get(TOTALE).state) == 0.0
    for _ in range(31):
        freezer.tick(timedelta(seconds=1))
        async_fire_time_changed(hass, dt_util.utcnow())
        await _lascia_girare()
    script = vmc.c.interni.script["vmc_master_azzera_aria_scambiata"]
    assert not script.in_corso
    assert _errori_degli_script(caplog) == []


@TIMER_RIMASTI
async def test_pulisci_senza_recorder_spegne_la_conferma(
    hass: HomeAssistant, caplog: pytest.LogCaptureFixture
) -> None:
    """Senza il Recorder «Pulisci cronologia Entità» arriva in fondo: la conferma si spegne."""
    await _avvia(hass)
    await hass.services.async_call("switch", "turn_on", {"entity_id": CONFERMA}, blocking=True)
    assert hass.states.get(CONFERMA).state == "on"
    await hass.services.async_call("button", "press", {"entity_id": PULISCI}, blocking=True)
    await _lascia_girare()
    assert hass.states.get(CONFERMA).state == "off"
    assert _errori_degli_script(caplog) == []
