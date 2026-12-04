"""10.3.8: la mezzanotte dei due totali dell'aria scambiata con il registro (recorder) vero di
Home Assistant, statistiche comprese (simulazione mirata della scelta B del proprietario).

VMC nativa vera (motore tradotto dal package, VMC finta che non risponde), fuso orario
Europe/Rome, orologio fermo che avanza a mano dalle 23:50 alle 00:01:

- prima della mezzanotte i due totali crescono e Home Assistant ne salva lo storico;
- alle 00:00:00 l'automazione «Aggiorna Aria Scambiata e Gestisci Countdown» chiama «Azzera
  Totale Aria Scambiata»: i totali tornano a 0;
- alle 00:00:10 Home Assistant salva le statistiche dei 5 minuti 23:55-00:00 e quelle
  dell'ora 23:00-00:00, con l'ultimo valore del giorno;
- alle 00:00:30 lo storico al secondo dei due totali si cancella, le statistiche restano;
- «Pulisci cronologia Entità» cancella anche le statistiche dei due totali, non le altre (per
  esempio quelle della temperatura interna, che servono alle medie del Rischio Muffa).
"""

from __future__ import annotations

import asyncio
from datetime import datetime, timedelta

import pytest
from freezegun.api import FrozenDateTimeFactory
from homeassistant.components.recorder import Recorder, history
from homeassistant.components.recorder.models import StatisticMeanType
from homeassistant.components.recorder.statistics import (
    async_import_statistics,
    get_metadata,
    statistics_during_period,
)
from homeassistant.core import Context, HomeAssistant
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

TOTALE = "sensor.vmc_master_status_calcolo_aria_scambiata_totale"
CICLI = "sensor.vmc_master_cicli_ricambio_aria"
TEMPO_MANCANTE = "sensor.vmc_master_tempo_mancante_ricambio"
TEMPERATURA = "sensor.vmc_master_temp_interna_numeric"
V1 = "input_number.vmc_master_aria_scambiata_v1"
V2 = "input_number.vmc_master_aria_scambiata_v2"
VOLUME = "number.vmc_master_volume_da_inserire"
ROMA = "Europe/Rome"

# statistiche compilate dal recorder (ogni 5 minuti, alle :10) e timer lasciati dalla VMC
pytestmark = pytest.mark.parametrize(
    ("enable_statistics", "expected_lingering_timers"), [(True, True)]
)


@pytest.fixture
def orologio(freezer: FrozenDateTimeFactory) -> FrozenDateTimeFactory:
    """L'orologio fermo alle 23:50 di Roma del 3 dicembre, prima del registro: il registro
    fissa allora la prima compilazione delle statistiche (ogni 5 minuti, alle :10)."""
    freezer.move_to(_roma(3, 23, 50))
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


def _roma(giorno: int, ore: int, minuti: int, secondi: int = 0) -> datetime:
    return datetime(
        2026, 12, giorno, ore, minuti, secondi, tzinfo=dt_util.get_time_zone(ROMA)
    )


async def _lascia_girare() -> None:
    for _ in range(200):
        await asyncio.sleep(0)


async def _fino_a(
    hass: HomeAssistant, freezer: FrozenDateTimeFactory, quando: datetime, passo: int
) -> None:
    """Avanza l'orologio fino a ``quando`` a passi di ``passo`` secondi."""
    while dt_util.utcnow() < quando:
        prossimo = min(dt_util.utcnow() + timedelta(seconds=passo), quando)
        freezer.move_to(prossimo)
        async_fire_time_changed(hass, prossimo)
        await _lascia_girare()


async def _registrato(hass: HomeAssistant) -> None:
    """Come ``async_wait_recording_done``, senza ``hass.async_block_till_done`` (aspetterebbe
    per sempre gli script fermi nelle loro pause, con l'orologio fermo): il recorder ha
    scritto tutto quello che ha in coda."""
    await _lascia_girare()
    async_trigger_db_commit(hass)
    await get_instance(hass).async_block_till_done()
    await hass.async_add_executor_job(get_instance(hass).block_till_done)
    await _lascia_girare()


async def _contatore(vmc, entity_id: str, valore: float) -> None:
    await vmc.memoria.async_chiama(
        "input_number",
        "set_value",
        {"entity_id": entity_id, "value": valore},
        Context(),
    )
    await _lascia_girare()


async def _storico(hass: HomeAssistant, inizio: datetime) -> dict[str, list]:
    """Lo storico dei due totali nel database da ``inizio`` (senza lo stato all'inizio)."""
    return await get_instance(hass).async_add_executor_job(
        lambda: history.get_significant_states(
            hass,
            inizio,
            None,
            [TOTALE, CICLI],
            include_start_time_state=False,
            significant_changes_only=False,
        )
    )


async def _statistiche(
    hass: HomeAssistant, inizio: datetime, fine: datetime, periodo: str
) -> dict[str, list]:
    return await get_instance(hass).async_add_executor_job(
        statistics_during_period,
        hass,
        inizio,
        fine,
        {TOTALE, CICLI},
        periodo,
        None,
        {"state"},
    )


async def _ids(hass: HomeAssistant) -> set[str]:
    """Gli id delle statistiche salvate nel database (``list_statistic_ids`` elenca anche
    quelle dei sensori con ``state_class`` che verranno salvate alla prossima compilazione)."""
    return set(await get_instance(hass).async_add_executor_job(get_metadata, hass))


def _importa_temperatura(hass: HomeAssistant) -> None:
    """Statistiche orarie della temperatura interna (come per le medie del Rischio Muffa)."""
    adesso = dt_util.utcnow().replace(minute=0, second=0, microsecond=0)
    async_import_statistics(
        hass,
        {
            "has_sum": False,
            "mean_type": StatisticMeanType.ARITHMETIC,
            "name": None,
            "source": "recorder",
            "statistic_id": TEMPERATURA,
            "unit_of_measurement": "°C",
            "unit_class": None,
        },
        [
            {
                "start": adesso - timedelta(hours=i),
                "mean": 20.0,
                "min": 19.0,
                "max": 21.0,
            }
            for i in range(3, 0, -1)
        ],
    )


async def test_mezzanotte_con_il_registro_vero(
    recorder_mock: Recorder, hass: HomeAssistant, freezer: FrozenDateTimeFactory
) -> None:
    """Statistiche salvate con l'ultimo valore del giorno, storico al secondo cancellato 30 s
    dopo la mezzanotte, statistiche cancellate da Pulisci cronologia Entità."""
    await hass.config.async_set_time_zone(ROMA)
    assert dt_util.now() == _roma(3, 23, 50)
    (vmc,) = await _avvia(hass)
    await hass.services.async_call(
        "number", "set_value", {"entity_id": VOLUME, "value": 50}, blocking=True
    )
    await _fino_a(hass, freezer, _roma(3, 23, 52), 5)
    await _contatore(vmc, V1, 10.0)
    await _contatore(vmc, V2, 5.5)
    await _fino_a(hass, freezer, _roma(3, 23, 58), 5)
    await _contatore(vmc, V1, 20.0)
    await _fino_a(hass, freezer, _roma(3, 23, 59, 59), 1)
    # l'ultimo valore del giorno (la VMC finta non risponde: i contatori restano fermi)
    assert float(hass.states.get(TOTALE).state) == 25.5
    assert float(hass.states.get(CICLI).state) == 0.51
    await _registrato(hass)
    prima = await _storico(hass, _roma(3, 23, 50))
    assert {s.state for s in prima[TOTALE]} >= {"15.5", "25.5"}
    assert {s.state for s in prima[CICLI]} >= {"0.31", "0.51"}

    # 00:00:00: l'automazione azzera i totali
    await _fino_a(hass, freezer, _roma(4, 0, 0, 0), 1)
    assert float(hass.states.get(TOTALE).state) == 0.0
    assert float(hass.states.get(CICLI).state) == 0.0
    # 00:00:10: Home Assistant salva le statistiche (lo storico dei totali c'è ancora)
    await _fino_a(hass, freezer, _roma(4, 0, 0, 20), 1)
    await _registrato(hass)
    assert (await _storico(hass, _roma(3, 23, 50)))[TOTALE]
    # 00:00:30: lo storico al secondo dei due totali si cancella
    await _fino_a(hass, freezer, _roma(4, 0, 0, 40), 1)
    await _registrato(hass)
    dopo = await _storico(hass, _roma(3, 23, 0))
    assert all(
        s.last_updated >= _roma(4, 0, 0, 30)
        for e in (TOTALE, CICLI)
        for s in dopo.get(e, [])
    )

    # le statistiche restano, con l'ultimo valore del giorno
    cinque = await _statistiche(hass, _roma(3, 23, 55), _roma(4, 0, 0), "5minute")
    assert [r["state"] for r in cinque[TOTALE]] == [25.5]
    assert [r["state"] for r in cinque[CICLI]] == [0.51]
    ora = await _statistiche(hass, _roma(3, 23, 0), _roma(4, 0, 0), "hour")
    assert [r["state"] for r in ora[TOTALE]] == [25.5]
    assert [r["state"] for r in ora[CICLI]] == [0.51]
    # le ore prima (23:50-23:55 con 0, poi 15,5): un valore ogni 5 minuti
    tutte = await _statistiche(hass, _roma(3, 23, 50), _roma(4, 0, 0), "5minute")
    assert [r["state"] for r in tutte[TOTALE]] == [15.5, 25.5]
    assert TEMPO_MANCANTE not in await _ids(hass)

    # Pulisci cronologia Entità: via le statistiche dei due totali, non le altre
    _importa_temperatura(hass)
    await _registrato(hass)
    assert {TOTALE, CICLI, TEMPERATURA} <= await _ids(hass)
    await vmc.c.interni.chiama(
        "vmc_master_pulisci_cronologia_entita", {}, {}, Context()
    )
    await _lascia_girare()
    await _registrato(hass)
    rimaste = await _ids(hass)
    assert TOTALE not in rimaste
    assert CICLI not in rimaste
    assert TEMPERATURA in rimaste
    assert await _statistiche(hass, _roma(3, 23, 0), _roma(4, 0, 0), "hour") == {}
