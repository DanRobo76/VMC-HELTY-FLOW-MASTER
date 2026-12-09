"""10.3.12 (audit A4-R1, A4-R2): «Pulisci cronologia Entità» ed «Entità escluse dal Recorder»
con il Recorder vero di Home Assistant.

VMC nativa vera (motore tradotto dal package, VMC finta che non risponde), orologio fermo che
avanza a mano:

- A4-R1: dopo «Pulisci cronologia Entità» nel database non resta nessuno stato, di prima della
  pressione, di nessuna delle 379 entità della VMC (sulla 10.3.11 ne restavano 62: i 25
  pulsanti, i 34 sensori con l'istante di fine dei timer, le 2 scelte della voce delle
  Notifiche Audio ed «Entità escluse dal Recorder»); lo storico delle entità di un'altra VMC
  resta;
- A4-R2: con il Recorder che esclude i pulsanti della VMC e la temperatura interna,
  «Entità escluse dal Recorder» dice quante e quali sono; senza esclusioni dice 0.
"""

from __future__ import annotations

import asyncio
from datetime import datetime, timedelta

import pytest
from freezegun.api import FrozenDateTimeFactory
from homeassistant.components.recorder import Recorder, history
from homeassistant.core import Context, HomeAssistant
from homeassistant.helpers import entity_registry as er
from homeassistant.helpers.recorder import get_instance
from homeassistant.util import dt as dt_util
from pytest_homeassistant_custom_component.common import async_fire_time_changed
from pytest_homeassistant_custom_component.components.recorder.common import (
    async_trigger_db_commit,
)

import custom_components.vmc_master  # noqa: F401  # prima delle fixture (vedi conftest)
from tests.test_v101_voce_notifiche import (
    _avvia,
    rete_finta,  # noqa: F401  # la fixture automatica (VMC finta, nessuna rete)
)

ESCLUSE = "sensor.vmc_master_entita_escluse_recorder"
TEMPERATURA = "sensor.vmc_master_temp_interna_numeric"
INIZIO = datetime(2026, 12, 3, 10, 0, tzinfo=dt_util.UTC)

pytestmark = pytest.mark.parametrize("expected_lingering_timers", [True])


@pytest.fixture
def orologio(freezer: FrozenDateTimeFactory) -> FrozenDateTimeFactory:
    """L'orologio fermo, prima del registro."""
    freezer.move_to(INIZIO)
    return freezer


# Il registro va preparato prima di Home Assistant (e dopo l'orologio): qui le due
# impostazioni comuni dei test (conftest.py) chiedono prima recorder_mock.
@pytest.fixture(autouse=True)
def auto_enable_custom_integrations(
    orologio, recorder_mock, enable_custom_integrations
):
    """Integrazioni personalizzate abilitate, dopo l'orologio e il registro."""
    yield


@pytest.fixture(autouse=True)
def cartella_config_temporanea(recorder_mock, hass, tmp_path):
    """Cartella di configurazione temporanea, dopo il registro."""
    hass.config.config_dir = str(tmp_path)
    yield


def _della_vmc(hass: HomeAssistant, nome: str) -> list[str]:
    """Gli entity_id delle entità della VMC ``nome`` nel registro delle entità."""
    registro = er.async_get(hass)
    return sorted(
        e.entity_id for e in er.async_entries_for_config_entry(registro, f"voce_{nome}")
    )


async def _lascia_girare() -> None:
    for _ in range(200):
        await asyncio.sleep(0)


async def _avanza(hass: HomeAssistant, freezer: FrozenDateTimeFactory, secondi: int) -> None:
    for _ in range(secondi):
        prossimo = dt_util.utcnow() + timedelta(seconds=1)
        freezer.move_to(prossimo)
        async_fire_time_changed(hass, prossimo)
        await _lascia_girare()


async def _registrato(hass: HomeAssistant) -> None:
    """Il recorder ha scritto (e cancellato) tutto quello che ha in coda (senza
    ``hass.async_block_till_done``, che aspetterebbe gli script fermi nelle loro pause)."""
    for _ in range(3):
        await _lascia_girare()
        async_trigger_db_commit(hass)
        await get_instance(hass).async_block_till_done()
        await hass.async_add_executor_job(get_instance(hass).block_till_done)
    await _lascia_girare()


async def _storico(hass: HomeAssistant, ids: list[str], fine: datetime) -> dict[str, list]:
    """Gli stati salvati nel database prima di ``fine``, per entità."""
    return await get_instance(hass).async_add_executor_job(
        lambda: history.get_significant_states(
            hass,
            INIZIO - timedelta(hours=1),
            fine,
            ids,
            include_start_time_state=False,
            significant_changes_only=False,
        )
    )


async def test_pulisci_cronologia_con_il_registro_vero(
    recorder_mock: Recorder, hass: HomeAssistant, freezer: FrozenDateTimeFactory
) -> None:
    """Nessuno stato di prima della pressione resta, di nessuna delle 379 entità della VMC;
    quelli dell'altra VMC restano."""
    master, _sala = await _avvia(hass, "master", "sala")
    entita = _della_vmc(hass, "master")
    altre = _della_vmc(hass, "sala")
    assert len(entita) == len(set(entita)) == 379
    await _avanza(hass, freezer, 5)
    await _registrato(hass)
    pressione = dt_util.utcnow()
    prima = await _storico(hass, entita + altre, pressione)
    # ogni entità delle due VMC ha il suo storico
    assert set(prima) == set(entita) | set(altre)

    await _avanza(hass, freezer, 1)
    await master.c.interni.chiama(
        "vmc_master_pulisci_cronologia_entita", {}, {}, Context()
    )
    await _lascia_girare()
    await _registrato(hass)
    dopo = await _storico(hass, entita + altre, pressione + timedelta(seconds=1))
    rimaste = sorted(e for e in entita if e in dopo)
    assert rimaste == [], f"{len(rimaste)} entità con lo storico: {rimaste[:5]}"
    assert set(dopo) == set(altre)


@pytest.mark.parametrize(
    "recorder_config",
    [
        {
            "exclude": {
                "entities": [TEMPERATURA],
                "entity_globs": ["button.vmc_master_*"],
            }
        }
    ],
)
async def test_entita_escluse_con_il_registro_vero(
    recorder_mock: Recorder, hass: HomeAssistant
) -> None:
    """I pulsanti della VMC e la temperatura interna, esclusi dal Recorder: «Entità escluse
    dal Recorder» li conta e li elenca (solo entità della VMC, tutte esistenti)."""
    await _avvia(hass)
    entita = _della_vmc(hass, "master")
    attese = [e for e in entita if e.startswith("button.vmc_master_") or e == TEMPERATURA]
    assert len(attese) == 28  # i 27 pulsanti della VMC (Segnale Luminoso compreso) e la temperatura
    stato = hass.states.get(ESCLUSE)
    assert stato.state == "28"
    assert sorted(stato.attributes["options"]) == sorted(attese)
    assert all(hass.states.get(e) is not None for e in stato.attributes["options"])


async def test_nessuna_entita_esclusa_con_il_registro_vero(
    recorder_mock: Recorder, hass: HomeAssistant
) -> None:
    """Senza esclusioni: 0 e nessuna entità."""
    await _avvia(hass)
    stato = hass.states.get(ESCLUSE)
    assert stato.state == "0"
    assert stato.attributes["options"] == []
