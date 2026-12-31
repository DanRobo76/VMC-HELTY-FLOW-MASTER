"""10.3.11: i due totali dell'aria scambiata con il registro (recorder) vero di Home Assistant
(rilievo S e nota S2 dell'audit a1 della 10.3.9, nati nella 10.3.8).

S. Lo script «Azzera Totale Aria Scambiata» riporta a 0 i contatori uno alla volta: fino alla 10.3.10
«Totale Aria Scambiata al Giorno» (``state_class: total_increasing``) scendeva a scalini (30 -> 20 ->
10 -> 0). Per Home Assistant ogni scalino oltre il 10 % è un nuovo ciclo del contatore: i valori
intermedi si sommavano alla «sum» delle statistiche (+30 m³ senza aria scambiata); un calo minore
scriveva nel registro l'avviso «... not strictly increasing». Dalla 10.3.11 il totale non scende mai,
tranne quando torna a 0: resta al valore di prima finché i contatori non sono tutti a 0 (un solo
cambio, 30 -> 0), nel package e nella nativa (motore tradotto dal package).
Si vedeva quando gli scalini erano nel database a una compilazione delle statistiche (ogni 5
minuti, alle :x0:10 e :x5:10): pulsante premuto nei 30 s prima di una compilazione, o VMC
ricaricata (Home Assistant riavviato) nei 30 s dopo la mezzanotte. «mezzanotte» (senza riavvio) è il
controllo: passa anche prima.

S2. Lo script cancella lo storico al secondo dei due totali 30 s dopo l'azzeramento: con Home
Assistant riavviato (qui la VMC ricaricata) in quei 30 s lo script si fermava prima e lo storico del
giorno prima restava nel database fino all'azzeramento dopo. Dalla 10.3.11 all'avvio la VMC fa la
cancellazione rimasta da fare (``StatisticheTotali.avvia``): solo lo storico di prima
dell'azzeramento, almeno 30 s dopo l'azzeramento (le statistiche delle 00:00:10 hanno ancora
l'ultimo valore del giorno anche con la VMC ricaricata alle 00:00:05); lo storico dall'azzeramento in
poi (oggi) e le statistiche restano.

VMC nativa vera (motore tradotto), VMC finta che non risponde (nessuna aria scambiata: i contatori
li scrive la prova), fuso orario Europe/Rome, orologio fermo che avanza a mano (strumenti di
tests/test_v1038_statistiche_registro.py). Sulla base 161236c (10.3.10 con le altre correzioni della
10.3.11) falliscono tutte tranne i controlli «mezzanotte» e «ricarica dopo la cancellazione».
"""

from __future__ import annotations

import logging
import re
from pathlib import Path

import pytest
from freezegun.api import FrozenDateTimeFactory
from homeassistant.components.recorder import Recorder, get_instance
from homeassistant.components.recorder.statistics import statistics_during_period
from homeassistant.core import Context, HomeAssistant, callback
from homeassistant.setup import async_setup_component

import custom_components.vmc_master  # noqa: F401  # prima delle fixture (vedi conftest)
from tests.test_v1038_statistiche_registro import (  # noqa: F401  # fixture
    CICLI,
    ROMA,
    TOTALE,
    VOLUME,
    _avvia,
    _contatore,
    _fino_a,
    _registrato,
    _roma,
    _storico,
    auto_enable_custom_integrations,
    cartella_config_temporanea,
    orologio,
    rete_finta,
)

P = "input_number.vmc_master_aria_scambiata_"
PACKAGE = (
    Path(__file__).resolve().parents[1]
    / "custom_components/vmc_master/package/vmc_master.yaml"
)
NOMI = ("v1", "v2", "v3", "v4", "iperventilazione", "notte", "freecooling", "ricomincio")
pytestmark = pytest.mark.parametrize(
    ("enable_statistics", "expected_lingering_timers"), [(True, True)]
)


async def _somme(hass: HomeAssistant, inizio, fine) -> list[tuple[float, float]]:
    """Le statistiche dei 5 minuti del totale: (state, sum)."""
    righe = await get_instance(hass).async_add_executor_job(
        statistics_during_period,
        hass,
        inizio,
        fine,
        {TOTALE},
        "5minute",
        None,
        {"state", "sum"},
    )
    return [(r["state"], r["sum"]) for r in righe.get(TOTALE, [])]


async def _tre_contatori(hass, freezer, vmc, giorno: int, ora: int, minuto: int) -> None:
    """Tre contatori a 10, ognuno al suo istante: il totale arriva a 30."""
    await _fino_a(hass, freezer, _roma(giorno, ora, minuto), 5)
    for k, nome in enumerate(("v1", "v2", "v3")):
        await _fino_a(hass, freezer, _roma(giorno, ora, minuto, 5 * (k + 1)), 1)
        await _contatore(vmc, P + nome, 10.0)


async def _ricarica(hass: HomeAssistant) -> None:
    """La VMC ricaricata (come Home Assistant riavviato: lo script si ferma)."""
    (voce,) = hass.config_entries.async_entries("vmc_master")
    assert await hass.config_entries.async_reload(voce.entry_id)


def _azzera(hass: HomeAssistant, vmc) -> None:
    """Il pulsante «Azzera Totale Aria Scambiata»: lo script parte e resta nella sua pausa."""
    hass.async_create_task(
        vmc.c.interni.chiama("vmc_master_azzera_aria_scambiata", {}, {}, Context())
    )


# --- S: il totale va a 0 in un solo cambio ------------------------------------------------------


@pytest.mark.parametrize("caso", ["pulsante", "pulsante_giorno", "ricarica", "mezzanotte"])
async def test_totale_a_zero_in_un_cambio_nelle_statistiche(
    recorder_mock: Recorder,
    hass: HomeAssistant,
    freezer: FrozenDateTimeFactory,
    caplog: pytest.LogCaptureFixture,
    caso: str,
) -> None:
    """La «sum» delle statistiche resta uguale dopo l'azzeramento (nessuna aria scambiata) e nel
    database il totale passa da 30 a 0 senza valori intermedi. Sulla 10.3.10 «pulsante»,
    «pulsante_giorno» e «ricarica» falliscono: (state, sum) (30, 30) -> (0, 60), 3 «Detected new
    cycle»."""
    caplog.set_level(logging.INFO, logger="homeassistant.components.sensor.recorder")
    await hass.config.async_set_time_zone(ROMA)
    (vmc,) = await _avvia(hass)
    if caso == "pulsante_giorno":
        # lontano dalla mezzanotte: pulsante alle 00:14:45, statistiche delle 00:15:10
        await _tre_contatori(hass, freezer, vmc, 4, 0, 6)
        await _fino_a(hass, freezer, _roma(4, 0, 14, 45), 5)
        _azzera(hass, vmc)
        await _fino_a(hass, freezer, _roma(4, 0, 15, 12), 1)
        inizio, somme = _roma(4, 0, 14, 44), (_roma(4, 0, 5), _roma(4, 0, 15))
    elif caso == "pulsante":
        # pulsante alle 23:59:45, statistiche delle 00:00:10
        await _tre_contatori(hass, freezer, vmc, 3, 23, 51)
        await _fino_a(hass, freezer, _roma(3, 23, 59, 45), 5)
        _azzera(hass, vmc)
        await _fino_a(hass, freezer, _roma(4, 0, 0, 12), 1)
        inizio, somme = _roma(3, 23, 59, 44), (_roma(3, 23, 50), _roma(4, 0, 0))
    else:
        # azzeramento delle 00:00:00 (con la VMC ricaricata alle 00:00:15), statistiche delle
        # 00:05:10
        await _tre_contatori(hass, freezer, vmc, 3, 23, 51)
        await _fino_a(hass, freezer, _roma(4, 0, 0, 15), 1)
        if caso == "ricarica":
            await _ricarica(hass)
        await _fino_a(hass, freezer, _roma(4, 0, 5, 20), 5)
        inizio, somme = _roma(3, 23, 59, 59), (_roma(3, 23, 55), _roma(4, 0, 5))
    await _registrato(hass)
    valori = [s.state for s in (await _storico(hass, inizio)).get(TOTALE, [])]
    statistiche = await _somme(hass, *somme)
    nuovi_cicli = sum("Detected new cycle" in r.getMessage() for r in caplog.records)
    print(f"\n{caso}: totale {valori}; (state, sum) {statistiche}; nuovi cicli {nuovi_cicli}")
    assert statistiche[0][0] == 30.0
    assert statistiche[-1][0] == 0.0
    assert statistiche[-1][1] == statistiche[0][1], f"somma cambiata: {statistiche}"
    assert nuovi_cicli <= 1
    assert not {"20.0", "10.0"} & set(valori), f"il totale scende a scalini: {valori}"


async def test_nessun_avviso_not_strictly_increasing(
    recorder_mock: Recorder,
    hass: HomeAssistant,
    freezer: FrozenDateTimeFactory,
    caplog: pytest.LogCaptureFixture,
) -> None:
    """Tre giri, uno per contatore: quel contatore a 1, gli altri due a 100, e il pulsante premuto
    nei 30 s prima di una compilazione (00:09:45, 00:14:45, 00:19:45). Sulla 10.3.10, se il
    contatore piccolo non è l'ultimo azzerato (l'ordine dei contatori dipende dall'insieme delle
    entità: almeno due giri su tre, con qualsiasi ordine), il totale scende di meno del 10 % (201 ->
    200 o 101 -> 100) e al secondo calo il registro di Home Assistant scrive l'avviso WARNING «...
    has state class total_increasing, but its state is not strictly increasing»."""
    await hass.config.async_set_time_zone(ROMA)
    (vmc,) = await _avvia(hass)
    for giro, piccolo in enumerate(("v1", "v2", "v3")):
        minuto = 6 + 5 * giro
        await _fino_a(hass, freezer, _roma(4, 0, minuto), 5)
        for k, nome in enumerate(("v1", "v2", "v3")):
            await _fino_a(hass, freezer, _roma(4, 0, minuto, 5 * (k + 1)), 1)
            await _contatore(vmc, P + nome, 1.0 if nome == piccolo else 100.0)
        await _fino_a(hass, freezer, _roma(4, 0, minuto + 3, 45), 5)
        _azzera(hass, vmc)
        await _fino_a(hass, freezer, _roma(4, 0, minuto + 4, 12), 1)
        await _registrato(hass)
    avvisi = [
        r.getMessage()[:160]
        for r in caplog.records
        if r.levelno >= logging.WARNING and "not strictly increasing" in r.getMessage()
    ]
    assert avvisi == [], avvisi


async def test_package_totale_a_zero_in_un_cambio(
    hass: HomeAssistant, caplog: pytest.LogCaptureFixture
) -> None:
    """Copia gemella nel package: il template del totale e l'elenco dei contatori dello script
    presi dal package, con le integrazioni input_number e template vere di Home Assistant. Sulla
    10.3.10 il totale passa per 20 e 10 prima di 0. Il totale cresce con i contatori, torna a 0
    solo quando sono tutti a 0 e poi riparte; un contatore corretto all'ingiù (a mano: nel package
    i contatori si vedono; mai dall'integrazione, che li fa solo crescere o li azzera tutti) lascia
    il totale com'era finché la somma non lo supera. Il template legge il proprio stato senza
    l'avviso «Template loop detected» di Home Assistant."""
    testo = PACKAGE.read_text(encoding="utf-8").replace("\r\n", "\n")
    blocco = testo.split(f"default_entity_id: {TOTALE}", 1)[1]
    modello = blocco.split("state: >\n", 1)[1].split("        icon:", 1)[0]
    modello = "\n".join(r[10:] for r in modello.splitlines())
    assert "state_class: total_increasing" in blocco.split("state: >", 1)[0]
    script = testo.split("  vmc_master_azzera_aria_scambiata:", 1)[1].split("    mode:", 1)[0]
    azzera = script.split("action: input_number.set_value", 1)[1].split("value: 0", 1)[0]
    elenco = re.findall(r"- (input_number\.vmc_master_aria_scambiata_\w+)", azzera)
    assert len(elenco) == 8
    assert await async_setup_component(
        hass,
        "input_number",
        {
            "input_number": {
                f"vmc_master_aria_scambiata_{n}": {
                    "min": 0,
                    "max": 1e13,
                    "step": 0.001,
                    "mode": "box",
                }
                for n in NOMI
            }
        },
    )
    assert await async_setup_component(
        hass,
        "template",
        {
            "template": [
                {
                    "sensor": [
                        {
                            "default_entity_id": TOTALE,
                            "name": "Totale Aria Scambiata al Giorno",
                            "unit_of_measurement": "m³",
                            "state_class": "total_increasing",
                            "state": modello,
                        }
                    ]
                }
            ]
        },
    )
    await hass.async_block_till_done()
    stati: list[str] = []
    # @callback: i cambi nell'ordine del bus (una funzione normale girerebbe in un thread
    # dell'esecutore, un cambio per thread, in ordine qualsiasi)
    hass.bus.async_listen(
        "state_changed",
        callback(
            lambda e: (
                stati.append(e.data["new_state"].state)
                if e.data["entity_id"] == TOTALE
                else None
            )
        ),
    )

    async def imposta(entity_id: str | list[str], valore: float) -> None:
        await hass.services.async_call(
            "input_number",
            "set_value",
            {"entity_id": entity_id, "value": valore},
            blocking=True,
        )
        await hass.async_block_till_done()

    for nome in ("v1", "v2", "v3"):
        await imposta(f"{P}{nome}", 10)
    assert stati == ["10.0", "20.0", "30.0"]
    stati.clear()
    await imposta(elenco, 0)
    assert stati == ["0.0"], f"il totale scende a scalini: {stati}"
    await imposta(f"{P}v2", 2.5)
    assert stati == ["0.0", "2.5"]
    await imposta(f"{P}v2", 1.0)  # corretto all'ingiù: il totale resta 2.5
    await imposta(f"{P}v1", 1.0)  # somma 2.0, sotto 2.5: resta
    await imposta(f"{P}v3", 1.0)  # somma 3.0: cresce
    assert stati == ["0.0", "2.5", "3.0"]
    assert hass.states.get(TOTALE).state == "3.0"
    assert "Template loop detected" not in caplog.text


# --- S2: la cancellazione rimasta da fare all'avvio ---------------------------------------------


@pytest.mark.parametrize("secondi", [15, 5], ids=["ricarica", "ricarica_prima_delle_statistiche"])
async def test_ricarica_nei_30_secondi_dopo_l_azzeramento(
    recorder_mock: Recorder,
    hass: HomeAssistant,
    freezer: FrozenDateTimeFactory,
    secondi: int,
) -> None:
    """VMC ricaricata alle 00:00:15 (o alle 00:00:05, prima delle statistiche delle 00:00:10):
    alle 00:05:20 nel database non c'è più lo storico dei due totali di prima della mezzanotte; lo
    storico di oggi resta (lo 0 dell'azzeramento e il contatore scritto alle 00:00:20, prima della
    cancellazione delle 00:00:30) e le statistiche hanno l'ultimo valore del giorno (30) con la
    stessa «sum». Sulla 10.3.10 restano gli stati delle 23:51."""
    await hass.config.async_set_time_zone(ROMA)
    (vmc,) = await _avvia(hass)
    await hass.services.async_call(
        "number", "set_value", {"entity_id": VOLUME, "value": 50}, blocking=True
    )
    await _tre_contatori(hass, freezer, vmc, 3, 23, 51)
    await _fino_a(hass, freezer, _roma(4, 0, 0, secondi), 1)
    await _ricarica(hass)
    await _fino_a(hass, freezer, _roma(4, 0, 0, 20), 1)
    (voce,) = hass.config_entries.async_entries("vmc_master")
    await _contatore(voce.runtime_data.vmc, P + "v1", 2.0)
    await _fino_a(hass, freezer, _roma(4, 0, 5, 20), 5)
    await _registrato(hass)
    storico = await _storico(hass, _roma(3, 23, 0))
    mezzanotte = _roma(4, 0, 0)
    for entita in (TOTALE, CICLI):
        prima = [
            (s.state, s.last_updated)
            for s in storico.get(entita, [])
            if s.last_updated < mezzanotte
        ]
        assert prima == [], f"{entita}: storico di ieri rimasto {prima}"
    oggi = [(s.state, s.last_updated) for s in storico[TOTALE]]
    assert ("0.0", mezzanotte) in oggi, oggi
    assert ("2.0", _roma(4, 0, 0, 20)) in oggi, oggi
    assert (storico[CICLI][-1].state, storico[CICLI][-1].last_updated) == (
        "0.04",
        _roma(4, 0, 0, 20),
    )
    assert await _somme(hass, _roma(3, 23, 55), _roma(4, 0, 5)) == [(30.0, 30.0), (2.0, 32.0)]


async def test_ricarica_dopo_la_cancellazione_lascia_lo_storico_di_oggi(
    recorder_mock: Recorder,
    hass: HomeAssistant,
    freezer: FrozenDateTimeFactory,
) -> None:
    """Controllo: azzeramento delle 00:00:00 finito (storico di ieri cancellato alle 00:00:30),
    contatore alle 00:10, VMC ricaricata alle 00:20: lo storico di oggi resta tutto e il totale dopo
    la ricarica vale ancora 2 (passa anche sulla 10.3.10)."""
    await hass.config.async_set_time_zone(ROMA)
    (vmc,) = await _avvia(hass)
    await _tre_contatori(hass, freezer, vmc, 3, 23, 51)
    await _fino_a(hass, freezer, _roma(4, 0, 10), 5)
    await _contatore(vmc, P + "v1", 2.0)
    await _fino_a(hass, freezer, _roma(4, 0, 20), 5)
    await _registrato(hass)
    prima = (await _storico(hass, _roma(3, 23, 0)))[TOTALE]
    assert [(s.state, s.last_updated) for s in prima] == [("2.0", _roma(4, 0, 10))]
    await _ricarica(hass)
    await _fino_a(hass, freezer, _roma(4, 0, 21), 5)
    await _registrato(hass)
    dopo = (await _storico(hass, _roma(3, 23, 0)))[TOTALE]
    assert [(s.state, s.last_updated) for s in dopo][0] == ("2.0", _roma(4, 0, 10))
    assert float(hass.states.get(TOTALE).state) == 2.0


def test_numero() -> None:
    """Gli stati salvati che non sono numeri non contano come azzeramento."""
    from custom_components.vmc_master.nativa.statistiche import _numero

    assert _numero("0.0") == 0
    assert _numero("30") == 30
    assert _numero("unavailable") is None
