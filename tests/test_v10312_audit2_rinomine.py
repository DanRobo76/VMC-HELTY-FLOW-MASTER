"""10.3.12 (audit della 10.3.12): le entità della VMC con l'entity_id cambiato dall'utente.

L'utente può cambiare l'entity_id di un'entità della VMC (Impostazioni → Entità → ID entità): il
Recorder sposta allora storico e statistiche sull'entity_id nuovo.

A4-X4 (c'era già nella 10.3.11). «Pulisci cronologia Entità» passava al Recorder l'entity_id di
fabbrica delle entità che lo script del package nomina: lo storico delle entità rinominate restava
nel database, come le statistiche dei due totali dell'aria scambiata se rinominati. Uguale per la
cancellazione rimasta da fare all'avvio (``StatisticheTotali.avvia``) e per la lettura delle
statistiche delle medie del Rischio Muffa (medie senza dati e 0 giorni con i due sensori
rinominati). Ora ogni cancellazione e lettura nel Recorder usa l'entity_id di adesso
(``statistiche.di_adesso``, dal registro delle entità).

VMC nativa vera (motore tradotto, VMC finta che non risponde), Recorder vero con le statistiche,
fuso orario Europe/Rome, orologio fermo che avanza a mano (strumenti di
``test_v1038_statistiche_registro.py`` e ``test_v10311_statistiche.py``).

A4-X5 (nato nella 10.3.12). «Entità escluse dal Recorder» si calcolava una volta, quando la VMC
aveva aggiunto tutte le entità: dopo una rinomina restava con l'entity_id vecchio (giusto solo
dopo il ricaricamento della VMC). Ora si riscrive anche all'evento di rinomina del registro delle
entità, con gli entity_id presi dal registro (``VMCAssemblata.entita_registrate``).

Su 544baef falliscono tutte: lo storico del sensore rinominato e le statistiche dei due totali
rinominati restano, lo storico di ieri dei due totali rinominati resta dopo la ricarica, le medie
non hanno dati (``di_adesso`` non c'è); «Entità escluse dal Recorder» resta con l'entity_id
vecchio.
"""

from __future__ import annotations

from datetime import timedelta

import pytest
from freezegun.api import FrozenDateTimeFactory
from homeassistant.components.recorder import Recorder, history
from homeassistant.components.recorder.models import StatisticMeanType
from homeassistant.components.recorder.statistics import async_import_statistics
from homeassistant.core import HomeAssistant, ServiceResponse, SupportsResponse
from homeassistant.helpers import entity_registry as er
from homeassistant.helpers.recorder import get_instance
from homeassistant.util import dt as dt_util

import custom_components.vmc_master  # noqa: F401  # prima delle fixture (vedi conftest)
from custom_components.vmc_master.nativa.letture import leggi_statistiche
from custom_components.vmc_master.nativa.memoria import GIORNI_DATI, calcola_medie
from tests.test_v1038_statistiche_registro import (  # noqa: F401  # fixture
    CICLI,
    ROMA,
    TEMPERATURA,
    TOTALE,
    VOLUME,
    _avvia,
    _contatore,
    _fino_a,
    _ids,
    _importa_temperatura,
    _lascia_girare,
    _registrato,
    _roma,
    auto_enable_custom_integrations,
    cartella_config_temporanea,
    orologio,
    rete_finta,
)
from tests.test_v10311_statistiche import P, _ricarica, _tre_contatori, pytestmark  # noqa: F401

PULISCI = "button.vmc_master_pulisci_cronologia_entita"
TREND = "sensor.vmc_master_trend_muffa"
PROFILO = "button.vmc_master_audio_profilo"
UMIDITA = "sensor.vmc_master_hum_interna_numeric"
ESCLUSE = "sensor.vmc_master_entita_escluse_recorder"
RICAMBIO = "sensor.vmc_master_tempo_mancante_ricambio"
# gli entity_id scelti dall'utente
NUOVI = {
    TREND: "sensor.cucina_trend_muffa",
    PROFILO: "button.profilo_audio_cucina",
    TOTALE: "sensor.totale_aria_cucina",
    CICLI: "sensor.ricambi_aria_cucina",
    TEMPERATURA: "sensor.temperatura_cucina",
    UMIDITA: "sensor.umidita_cucina",
    ESCLUSE: "sensor.escluse_dal_recorder_cucina",
    RICAMBIO: "sensor.vmc_master_ricambio_cucina",
}


async def _rinomina(hass: HomeAssistant, *entita: str) -> None:
    """L'utente cambia l'entity_id delle ``entita`` (il Recorder sposta storico e statistiche)."""
    registro = er.async_get(hass)
    for entity_id in entita:
        registro.async_update_entity(entity_id, new_entity_id=NUOVI[entity_id])
    await _lascia_girare()
    await _registrato(hass)


def _entita_della_vmc(hass: HomeAssistant) -> list[str]:
    (voce,) = hass.config_entries.async_entries("vmc_master")
    registro = er.async_get(hass)
    return sorted(
        e.entity_id for e in er.async_entries_for_config_entry(registro, voce.entry_id)
    )


async def _storico(hass: HomeAssistant, entita: list[str]) -> dict[str, list]:
    """Lo storico nel database delle ``entita`` (dal 3 dicembre, senza lo stato all'inizio)."""
    return await get_instance(hass).async_add_executor_job(
        lambda: history.get_significant_states(
            hass,
            _roma(3, 0, 0),
            None,
            entita,
            include_start_time_state=False,
            significant_changes_only=False,
        )
    )


def _importa_umidita(hass: HomeAssistant) -> None:
    """Statistiche orarie dell'umidità interna (come per le medie del Rischio Muffa)."""
    adesso = dt_util.utcnow().replace(minute=0, second=0, microsecond=0)
    async_import_statistics(
        hass,
        {
            "has_sum": False,
            "mean_type": StatisticMeanType.ARITHMETIC,
            "name": None,
            "source": "recorder",
            "statistic_id": UMIDITA,
            "unit_of_measurement": "%",
            "unit_class": None,
        },
        [
            {"start": adesso - timedelta(hours=i), "mean": 60.0, "min": 55.0, "max": 65.0}
            for i in range(3, 0, -1)
        ],
    )


# --- A4-X4: «Pulisci cronologia Entità» ----------------------------------------------------------


async def test_pulisci_con_gli_entity_id_cambiati(
    recorder_mock: Recorder, hass: HomeAssistant, freezer: FrozenDateTimeFactory
) -> None:
    """Quattro entità rinominate dopo che il Recorder ne ha salvato storico e statistiche: un
    sensore che lo script del package nomina, un pulsante (aggancio della 10.3.12) e i due totali.
    Dopo «Pulisci cronologia Entità» nessuna entità della VMC ha più storico di prima della
    pressione e le statistiche dei due totali non ci sono più (con l'entity_id nuovo); quelle della
    temperatura interna restano. Su 544baef restano lo storico del sensore e dei due totali e le
    statistiche dei due totali."""
    await hass.config.async_set_time_zone(ROMA)
    (vmc,) = await _avvia(hass)
    await hass.services.async_call(
        "number", "set_value", {"entity_id": VOLUME, "value": 50}, blocking=True
    )
    await _fino_a(hass, freezer, _roma(3, 23, 52), 5)
    await _contatore(vmc, P + "v1", 10.0)
    # 23:55:10: Home Assistant salva le statistiche dei due totali
    await _fino_a(hass, freezer, _roma(3, 23, 55, 20), 5)
    _importa_temperatura(hass)
    await _registrato(hass)
    assert {TOTALE, CICLI, TEMPERATURA} <= await _ids(hass)
    await _rinomina(hass, TREND, PROFILO, TOTALE, CICLI)
    rinominate = [NUOVI[e] for e in (TREND, PROFILO, TOTALE, CICLI)]
    ids = await _ids(hass)
    assert {NUOVI[TOTALE], NUOVI[CICLI]} <= ids
    assert not {TOTALE, CICLI} & ids
    entita = _entita_della_vmc(hass)
    assert len(entita) == 379
    assert set(rinominate) <= set(entita)
    prima = await _storico(hass, entita)
    assert all(prima.get(e) for e in rinominate), {e: prima.get(e) for e in rinominate}

    await _fino_a(hass, freezer, _roma(3, 23, 56), 5)
    premuto = dt_util.utcnow()
    await hass.services.async_call("button", "press", {"entity_id": PULISCI}, blocking=True)
    await _lascia_girare()
    await _registrato(hass)
    dopo = await _storico(hass, entita)
    rimasto = {
        e: [s.state for s in stati if s.last_updated < premuto]
        for e, stati in dopo.items()
    }
    assert {e: s for e, s in rimasto.items() if s} == {}
    ids = await _ids(hass)
    assert not {NUOVI[TOTALE], NUOVI[CICLI]} & ids
    assert TEMPERATURA in ids


async def test_ricarica_con_i_totali_rinominati(
    recorder_mock: Recorder, hass: HomeAssistant, freezer: FrozenDateTimeFactory
) -> None:
    """La cancellazione rimasta da fare all'avvio (10.3.11) con i due totali rinominati: VMC
    ricaricata alle 00:00:15, alle 00:05:20 nel database non c'è più lo storico dei due totali di
    prima della mezzanotte (con l'entity_id nuovo). Su 544baef resta: la VMC cerca l'azzeramento e
    cancella con l'entity_id di fabbrica."""
    await hass.config.async_set_time_zone(ROMA)
    (vmc,) = await _avvia(hass)
    await hass.services.async_call(
        "number", "set_value", {"entity_id": VOLUME, "value": 50}, blocking=True
    )
    await _rinomina(hass, TOTALE, CICLI)
    await _tre_contatori(hass, freezer, vmc, 3, 23, 51)
    assert float(hass.states.get(NUOVI[TOTALE]).state) == 30.0
    await _fino_a(hass, freezer, _roma(4, 0, 0, 15), 1)
    await _ricarica(hass)
    await _fino_a(hass, freezer, _roma(4, 0, 5, 20), 5)
    await _registrato(hass)
    nuovi = [NUOVI[TOTALE], NUOVI[CICLI]]
    storico = await _storico(hass, nuovi)
    mezzanotte = _roma(4, 0, 0)
    assert storico.get(NUOVI[TOTALE]), storico
    ieri = {
        e: [(s.state, s.last_updated) for s in storico.get(e, []) if s.last_updated < mezzanotte]
        for e in nuovi
    }
    assert ieri == {e: [] for e in nuovi}


async def test_entity_id_di_adesso(recorder_mock: Recorder, hass: HomeAssistant) -> None:
    """``di_adesso``: dall'entity_id di fabbrica quello di adesso (anche non cambiato); un
    valore interno del motore o un'entità di un'altra integrazione restano com'erano."""
    from custom_components.vmc_master.nativa.statistiche import di_adesso

    await _avvia(hass)
    await _rinomina(hass, TREND)
    assert di_adesso(hass, TREND) == NUOVI[TREND]
    assert di_adesso(hass, TOTALE) == TOTALE
    for altro in ("timer.vmc_master_countdown_avvisi", "sensor.temperatura_esterna"):
        assert di_adesso(hass, altro) == altro


# --- A4-X4: le statistiche delle medie del Rischio Muffa -----------------------------------------


async def test_medie_con_i_sensori_rinominati(
    recorder_mock: Recorder, hass: HomeAssistant
) -> None:
    """Statistiche orarie di temperatura e umidità interna, poi i due sensori rinominati: la
    lettura per le medie trova le righe (sotto l'entity_id di fabbrica, quello che legge
    ``calcola_medie``) e le medie hanno i valori. Su 544baef nessuna riga: medie senza dati e 0
    giorni. Una risposta senza statistiche torna com'è."""
    await _avvia(hass)
    _importa_temperatura(hass)
    _importa_umidita(hass)
    await _registrato(hass)
    await _rinomina(hass, TEMPERATURA, UMIDITA)
    assert {NUOVI[TEMPERATURA], NUOVI[UMIDITA]} <= await _ids(hass)
    lette = await leggi_statistiche(hass, "master")
    assert set(lette["statistics"]) == {TEMPERATURA, UMIDITA}
    assert [r["mean"] for r in lette["statistics"][TEMPERATURA]] == [20.0] * 3
    assert [r["mean"] for r in lette["statistics"][UMIDITA]] == [60.0] * 3
    medie = calcola_medie(lette, dt_util.utcnow(), "master")
    assert medie["sensor.temp_interna_media_4w"] == 20.0
    assert medie["sensor.hum_interna_media_4w"] == 60.0
    assert medie[GIORNI_DATI] > 0

    async def senza_statistiche(_chiamata) -> ServiceResponse:
        return {}

    hass.services.async_register(
        "recorder", "get_statistics", senza_statistiche, supports_response=SupportsResponse.ONLY
    )
    assert await leggi_statistiche(hass, "master") == {}


# --- A4-X5: «Entità escluse dal Recorder» dopo una rinomina --------------------------------------


@pytest.mark.parametrize(
    "recorder_config", [{"exclude": {"entity_globs": ["sensor.vmc_master_*"]}}]
)
async def test_escluse_dal_recorder_dopo_una_rinomina(
    recorder_mock: Recorder, hass: HomeAssistant, recorder_config: dict
) -> None:
    """Il Recorder dell'utente esclude ``sensor.vmc_master_*``. Un sensore rinominato fuori dal
    filtro esce subito dall'elenco (uno in meno); uno rinominato dentro il filtro resta, con
    l'entity_id nuovo; rinominato il sensore stesso, esce anche lui. Su 544baef l'elenco resta
    quello di prima fino al ricaricamento della VMC."""
    await _avvia(hass)
    prima = hass.states.get(ESCLUSE)
    elenco = prima.attributes["options"]
    assert int(prima.state) == len(elenco) > 100
    assert {TREND, RICAMBIO, ESCLUSE} <= set(elenco)
    assert all(e.startswith("sensor.vmc_master_") for e in elenco)

    await _rinomina(hass, TREND)
    dopo = hass.states.get(ESCLUSE)
    assert dopo.attributes["options"] == [e for e in elenco if e != TREND]
    assert dopo.state == str(len(elenco) - 1)

    await _rinomina(hass, RICAMBIO)
    dopo = hass.states.get(ESCLUSE)
    assert dopo.attributes["options"] == [
        NUOVI[RICAMBIO] if e == RICAMBIO else e for e in elenco if e != TREND
    ]
    assert dopo.state == str(len(elenco) - 1)

    await _rinomina(hass, ESCLUSE)
    assert hass.states.get(ESCLUSE) is None
    nuovo = hass.states.get(NUOVI[ESCLUSE])
    assert nuovo.state == str(len(elenco) - 2)
    assert ESCLUSE not in nuovo.attributes["options"]
