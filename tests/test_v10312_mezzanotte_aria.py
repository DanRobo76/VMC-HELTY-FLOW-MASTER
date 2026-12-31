"""10.3.12, audit A4-N1: il secondo delle 00:00:00 dell'aria scambiata va sempre al giorno che finisce.

Fino alla 10.3.11 l'automazione «Aggiorna Aria Scambiata e Gestisci Countdown» (modo queued) aveva
alle 00:00:00 due attivazioni nello stesso secondo: «ogni secondo» (incremento) e «00:00:00»
(azzeramento dei totali). Home Assistant fa scattare ogni attivazione a orario a un microsecondo
a caso fra 0,05 e 0,5 s, scelto quando l'attivazione si aggancia (a ogni avvio): se scattava prima
«ogni secondo» l'incremento delle 00:00:00 andava al giorno che finisce, se scattava prima
«00:00:00» andava al giorno nuovo (al massimo 42/3600 = 0,0117 m³ spostati fra due giorni, nel
package come nella nativa). E con Home Assistant spento a mezzanotte l'azzeramento si perdeva: il
«Totale Aria Scambiata al Giorno» del giorno dopo partiva dal totale del giorno prima.

Dalla 10.3.12 il trigger delle 00:00:00 non c'è più: ogni secondo confronta la data del trigger con
la data dei totali salvata (``input_text.vmc_master_data_totali_aria_scambiata``, nella nativa un
valore della memoria interna) e, quando cambia, prima conta l'incremento di quel secondo (l'aria fra
le 23:59:59 e le 00:00:00), poi salva la data nuova e azzera i totali.

E ogni secondo si conta una volta sola, nell'esecuzione di quel secondo: fino alla 10.3.11 (e nel
primo commit della correzione) nel secondo in cui cambiava velocità l'esecuzione «ogni secondo»
chiedeva il reset del countdown e lasciava l'incremento all'esecuzione del reset che seguiva; alle
00:00:00 quell'esecuzione veniva dopo l'azzeramento e l'aria di quel secondo finiva nel giorno nuovo
(trovato dalle simulazioni della correzione: 20 scenari su 1.077 con un cambio di velocità proprio
nel secondo di mezzanotte).

Le prove girano con il package VERO (automazione, script e sensori template di Home Assistant, nomi
``vmc_orac_``) e con la nativa (VMC vera, motore tradotto) nello stesso hass, con gli stessi ingressi
(Iperventilazione, 42 m³/h). I due microsecondi si fissano (``_TrackUTCTimeChange.async_attach``):
l'orologio avanza un secondo alla volta e i timer scaduti partono in ordine di ``when()``, con il
ciclo che gira fra uno e l'altro (come nel ciclo vero).

Sulla 10.3.11 falliscono: l'ordine «orario prima» (l'incremento delle 00:00:00 nel giorno nuovo, 6
incrementi alle 00:00:05 invece di 5) e le due prove con Home Assistant spento a mezzanotte (nessun
azzeramento). Il cambio di velocità nel secondo delle 00:00:00 fallisce sul primo commit della
correzione (e051a9b, tutti e due gli ordini) e sulla 10.3.11 in uno dei due: alle 00:00:00 prima lo
0, poi l'incremento.
"""

from __future__ import annotations

import asyncio
import json
import time
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any
from unittest.mock import patch

import pytest
import yaml
from homeassistant.core import HomeAssistant, ServiceCall, callback
from homeassistant.helpers import event as ha_event
from homeassistant.setup import async_setup_component
from homeassistant.util import dt as dt_util

import custom_components.vmc_master  # noqa: F401
from custom_components.vmc_master.nativa.client import ErroreVMC
from tests.nativa.passaggio.banco import aggiungi_e_avvia, senza_rete, voce

RADICE = Path(__file__).resolve().parents[1]
PACKAGE = RADICE / "custom_components/vmc_master/package/vmc_master.yaml"
ORAC = "orac"
IPER = "VMGO,00005,00000,00000,00001,00000,00000,00000,00000,00000,00000,00000,00000,00000,00001"
VEL3 = "VMGO,00003,00000,00000,00001,00000,00000,00000,00000,00000,00000,00000,00000,00000,00001"
RISPOSTA = {"VMGH?": IPER}
TOT_N = "sensor.vmc_master_status_calcolo_aria_scambiata_totale"
TOT_P = f"sensor.vmc_{ORAC}_status_calcolo_aria_scambiata_totale"
VEL_N = "sensor.vmc_master_status_ventola_lettura_codice_interpretato"
VEL_P = f"sensor.vmc_{ORAC}_status_ventola_lettura_codice_interpretato"
AUTOMAZIONE = "vmc_master_aggiorna_aria_scambiata_e_gestisci_countdown"
INCREMENTO = 42 / 3600
CINQUE = f"{round(5 * INCREMENTO, 3)}"  # «0.058»: i 5 secondi dalle 00:00:01 alle 00:00:05
SOLO_MASTER = ("installa_vmc", "clona_", "verifica_ip_inserito")


# --- la VMC finta della nativa -------------------------------------------------------------------
class ClientScenario:
    def __init__(self, host: str, *_a: Any, **_k: Any) -> None:
        self.host = host

    async def interroga(self, richiesta: str) -> str:
        if richiesta == "VMGH?":
            return RISPOSTA["VMGH?"]
        if richiesta == "VMNM?":
            return "VMNM Prova"
        raise ErroreVMC("non letta")

    async def comanda(self, comando: str) -> str:
        return "OK"


async def _ping(*_a: Any, **_k: Any) -> str:
    return "ON-Line"


@pytest.fixture(autouse=True)
def rete_finta():
    from custom_components.vmc_master.nativa.letture import LetturaPing

    RISPOSTA["VMGH?"] = IPER
    with (
        senza_rete(),
        patch("custom_components.vmc_master.nativa.vmc.ClientVMC", ClientScenario),
        patch.object(LetturaPing, "_async_update_data", _ping),
    ):
        yield


# --- il package vero con i nomi vmc_orac_ ---------------------------------------------------------
class _Caricatore(yaml.SafeLoader):
    pass


def _qualsiasi(loader: yaml.SafeLoader, _suffisso: str, nodo: yaml.Node) -> Any:
    if isinstance(nodo, yaml.ScalarNode):
        return loader.construct_scalar(nodo)
    if isinstance(nodo, yaml.SequenceNode):
        return loader.construct_sequence(nodo)
    return loader.construct_mapping(nodo)  # type: ignore[arg-type]


_Caricatore.add_multi_constructor("!", _qualsiasi)


def _a_orac(dati: Any) -> Any:
    testo = json.dumps(dati, ensure_ascii=False)
    return json.loads(testo.replace("vmc_master_", f"vmc_{ORAC}_").replace("VMC Master", "VMC Orac"))


def _sensori_template(d: dict[str, Any]) -> list[dict[str, Any]]:
    """La sezione template del package, solo i sensori senza trigger (VMC qualsiasi)."""
    blocchi: dict[str, list[Any]] = {"sensor": [], "binary_sensor": []}
    for blocco in d["template"]:
        if "triggers" in blocco or "trigger" in blocco:
            continue
        for dominio in blocchi:
            for s in blocco.get(dominio, []):
                if not any(x in s["default_entity_id"] for x in SOLO_MASTER):
                    blocchi[dominio].append(s)
    return [{"sensor": blocchi["sensor"]}, {"binary_sensor": blocchi["binary_sensor"]}]


async def _package(hass: HomeAssistant) -> None:
    d = yaml.load(PACKAGE.read_text(encoding="utf-8"), Loader=_Caricatore)  # noqa: S506
    numeri = {
        k: v
        for k, v in d["input_number"].items()
        if "aria_scambiata" in k or k == "vmc_master_volume_da_inserire"
    }
    testi = {
        k: v
        for k, v in d["input_text"].items()
        if k
        in (
            "vmc_master_velocita_precedente",
            "vmc_master_tempo_mancante_reset",
            "vmc_master_data_totali_aria_scambiata",  # dalla 10.3.12
        )
    }
    script = {
        k: v
        for k, v in d["script"].items()
        if k in ("vmc_master_azzera_aria_scambiata", "vmc_master_azzera_aria_scambiata_puntuale")
    }
    auto = [a for a in d["automation"] if a.get("id") == AUTOMAZIONE]
    assert len(auto) == 1
    assert await async_setup_component(hass, "input_number", {"input_number": _a_orac(numeri)})
    assert await async_setup_component(hass, "input_text", {"input_text": _a_orac(testi)})
    assert await async_setup_component(hass, "script", {"script": _a_orac(script)})
    assert await async_setup_component(hass, "template", {"template": _a_orac(_sensori_template(d))})
    assert await async_setup_component(hass, "automation", {"automation": _a_orac(auto)})
    await hass.async_block_till_done()


# --- l'orologio, un secondo alla volta -----------------------------------------------------------
def _microsecondi_fissi(us_orario: int, us_secondo: int):
    """Il microsecondo dell'attivazione delle 00:00:00 (fino alla 10.3.11) e di «ogni secondo»."""
    originale = ha_event._TrackUTCTimeChange.async_attach

    def aggancia(self: Any) -> None:
        secondi, minuti, ore = self.time_match_expression
        if (list(secondi), list(minuti), list(ore)) == ([0], [0], [0]):
            self.microsecond = us_orario
        elif len(secondi) == 60 and len(minuti) == 60 and len(ore) == 24:
            self.microsecond = us_secondo
        originale(self)

    return patch.object(ha_event._TrackUTCTimeChange, "async_attach", aggancia)


async def _gira(n: int = 400) -> None:
    for _ in range(n):
        await asyncio.sleep(0)


async def _secondo(hass: HomeAssistant, freezer) -> None:
    """Un secondo dopo: i timer scaduti in ordine di when(), il ciclo che gira fra uno e l'altro."""
    freezer.tick(timedelta(seconds=1))
    adesso = dt_util.utcnow() + timedelta(microseconds=ha_event.RANDOM_MICROSECOND_MAX)
    while True:
        dovuti = sorted(
            (
                h
                for h in hass.loop._scheduled  # noqa: SLF001
                if isinstance(h, asyncio.TimerHandle)
                and not h.cancelled()
                and adesso.timestamp() - time.time() >= h.when() - (hass.loop.time() + 1e-6)
            ),
            key=lambda h: h.when(),
        )
        if not dovuti:
            break
        h = dovuti[0]
        with (
            patch("homeassistant.helpers.event.time_tracker_utcnow", return_value=adesso),
            patch(
                "homeassistant.helpers.event.time_tracker_timestamp",
                return_value=adesso.timestamp(),
            ),
        ):
            h._run()  # noqa: SLF001
            h.cancel()
        await _gira()
    await _gira()


async def _fino_a(hass: HomeAssistant, freezer, quando: datetime) -> None:
    while dt_util.now() < quando:
        await _secondo(hass, freezer)


async def _avvia(hass: HomeAssistant, freezer, us_orario: int, us_secondo: int, ora: datetime) -> None:
    freezer.move_to(ora)

    async def purge(_c: ServiceCall) -> None:
        return None

    hass.services.async_register("recorder", "purge_entities", purge)
    with _microsecondi_fissi(us_orario, us_secondo):
        for componente in ("homeassistant", "persistent_notification"):
            assert await async_setup_component(hass, componente, {})
        await aggiungi_e_avvia(hass, [voce("master")])
        await _package(hass)
    hass.states.async_set(f"sensor.vmc_{ORAC}_status_ventola_memorizzata", IPER)
    await hass.services.async_call(
        "number", "set_value", {"entity_id": "number.vmc_master_volume_da_inserire", "value": 100}
    )
    await hass.services.async_call(
        "input_number",
        "set_value",
        {"entity_id": f"input_number.vmc_{ORAC}_volume_da_inserire", "value": 100},
    )
    await _gira()


def _roma(giorno: int, ora: int, minuto: int, secondo: int = 0) -> datetime:
    return datetime(2026, 12, giorno, ora, minuto, secondo, tzinfo=dt_util.get_default_time_zone())


# --- le prove --------------------------------------------------------------------------------------
@pytest.mark.parametrize(
    ("us_orario", "us_secondo"),
    [(400_000, 100_000), (100_000, 400_000)],
    ids=["ogni_secondo_prima", "orario_prima"],
)
@pytest.mark.parametrize("expected_lingering_timers", [True])
async def test_il_secondo_delle_00_00_00_va_al_giorno_che_finisce(
    hass: HomeAssistant, freezer, us_orario: int, us_secondo: int
) -> None:
    """In tutti e due gli ordini (fino alla 10.3.11 decisi dai microsecondi): alle 00:00:00 prima
    l'incremento, poi lo 0; alle 00:00:05 i 5 incrementi del giorno nuovo; nativa = package."""
    await hass.config.async_set_time_zone("Europe/Rome")
    await _avvia(hass, freezer, us_orario, us_secondo, _roma(3, 23, 59, 30))
    valori: dict[str, list[tuple[str, str]]] = {TOT_N: [], TOT_P: []}

    # @callback: ora e ordine di quando il bus consegna il cambio (una funzione normale
    # girerebbe dopo, in un thread dell'esecutore, con l'ora di quel momento)
    @callback
    def annota(evento: Any) -> None:
        entita = evento.data["entity_id"]
        if entita in valori and evento.data["new_state"] is not None:
            valori[entita].append(
                (dt_util.now().strftime("%H:%M:%S"), evento.data["new_state"].state)
            )

    await _fino_a(hass, freezer, _roma(3, 23, 59, 55))
    fine = hass.bus.async_listen("state_changed", annota)
    await _fino_a(hass, freezer, _roma(4, 0, 0, 5))
    fine()
    assert hass.states.get(VEL_N).state == hass.states.get(VEL_P).state == "Iperventilazione"
    esiti = {}
    for mondo, entita in (("nativa", TOT_N), ("package", TOT_P)):
        seq = valori[entita]
        alle_00 = [float(v) for t, v in seq if t == "00:00:00"]
        prima = [float(v) for t, v in seq if t == "23:59:59"]
        # alle 00:00:00 l'incremento di quel secondo cade nel giorno che finisce, poi lo 0
        assert len(alle_00) == 2 and alle_00[1] == 0, (mondo, seq)
        assert round(alle_00[0] - prima[-1], 3) == round(INCREMENTO, 3), (mondo, seq)
        # il giorno nuovo conta dalle 00:00:01: 5 incrementi alle 00:00:05
        assert hass.states.get(entita).state == CINQUE, (mondo, seq)
        esiti[mondo] = (alle_00[0], hass.states.get(entita).state)
    assert esiti["nativa"] == esiti["package"]


@pytest.mark.parametrize(
    ("us_orario", "us_secondo"),
    [(400_000, 100_000), (100_000, 400_000)],
    ids=["ogni_secondo_prima", "orario_prima"],
)
@pytest.mark.parametrize("expected_lingering_timers", [True])
async def test_cambio_di_velocita_nel_secondo_delle_00_00_00(
    hass: HomeAssistant, freezer, us_orario: int, us_secondo: int
) -> None:
    """La velocità cambia (Iperventilazione -> Velocità 3) fra le 23:59:59 e le 00:00:00: l'aria di
    quel secondo (alla velocità nuova, come in ogni secondo con un cambio) va al giorno che finisce,
    poi lo 0; alle 00:00:05 i 5 incrementi di Velocità 3 del giorno nuovo; nativa = package."""
    await hass.config.async_set_time_zone("Europe/Rome")
    await _avvia(hass, freezer, us_orario, us_secondo, _roma(3, 23, 59, 30))
    valori: dict[str, list[tuple[str, str]]] = {TOT_N: [], TOT_P: []}

    # @callback: ora e ordine di quando il bus consegna il cambio (una funzione normale
    # girerebbe dopo, in un thread dell'esecutore, con l'ora di quel momento)
    @callback
    def annota(evento: Any) -> None:
        entita = evento.data["entity_id"]
        if entita in valori and evento.data["new_state"] is not None:
            valori[entita].append(
                (dt_util.now().strftime("%H:%M:%S"), evento.data["new_state"].state)
            )

    await _fino_a(hass, freezer, _roma(3, 23, 59, 55))
    fine = hass.bus.async_listen("state_changed", annota)
    await _fino_a(hass, freezer, _roma(3, 23, 59, 59))
    # il cambio di velocità prima dell'attivazione delle 00:00:00, nei due mondi
    RISPOSTA["VMGH?"] = VEL3
    hass.states.async_set(f"sensor.vmc_{ORAC}_status_ventola_memorizzata", VEL3)
    await hass.services.async_call(
        "homeassistant", "update_entity", {"entity_id": "sensor.vmc_master_status_ventola"}, blocking=True
    )
    await _gira()
    assert hass.states.get(VEL_N).state == hass.states.get(VEL_P).state == "Velocità 3"
    await _fino_a(hass, freezer, _roma(4, 0, 0, 5))
    fine()
    v3 = 26 / 3600
    esiti = {}
    for mondo, entita in (("nativa", TOT_N), ("package", TOT_P)):
        seq = valori[entita]
        alle_00 = [float(v) for t, v in seq if t == "00:00:00"]
        prima = [float(v) for t, v in seq if t == "23:59:59"]
        # alle 00:00:00 prima l'incremento di quel secondo (Velocità 3), poi lo 0
        assert len(alle_00) == 2 and alle_00[1] == 0, (mondo, seq)
        assert abs(alle_00[0] - prima[-1] - v3) < 0.0011, (mondo, seq)
        # il giorno nuovo conta dalle 00:00:01: 5 incrementi di Velocità 3 alle 00:00:05
        assert hass.states.get(entita).state == f"{round(5 * v3, 3)}", (mondo, seq)
        esiti[mondo] = (alle_00[0], hass.states.get(entita).state)
    assert esiti["nativa"] == esiti["package"]


@pytest.mark.parametrize("expected_lingering_timers", [True])
async def test_spenta_a_mezzanotte_si_azzera_al_primo_secondo_dopo_l_avvio(
    hass: HomeAssistant, freezer
) -> None:
    """La VMC (nativa) ricaricata e l'automazione del package riaccesa dopo una mezzanotte passata
    da spente (come Home Assistant spento a mezzanotte): al primo secondo i totali si azzerano e il
    giorno nuovo riparte da 0. Fino alla 10.3.11 l'azzeramento si perdeva."""
    await hass.config.async_set_time_zone("Europe/Rome")
    await _avvia(hass, freezer, 100_000, 400_000, _roma(3, 23, 58, 0))
    await _fino_a(hass, freezer, _roma(3, 23, 59, 50))
    giorno_prima = {e: float(hass.states.get(e).state) for e in (TOT_N, TOT_P)}
    assert all(v > 1 for v in giorno_prima.values()), giorno_prima
    # spente: la VMC scaricata (la memoria interna si salva), l'automazione del package spenta
    (voce_vmc,) = hass.config_entries.async_entries("vmc_master")
    assert await hass.config_entries.async_unload(voce_vmc.entry_id)
    await hass.services.async_call(
        "automation", "turn_off", {"entity_id": f"automation.vmc_{ORAC}_aggiorna_aria_scambiata_e_gestisci_countdown"},
        blocking=True,
    )
    await _gira()
    freezer.move_to(_roma(4, 7, 30, 0))
    await _gira()
    with _microsecondi_fissi(100_000, 400_000):
        assert await hass.config_entries.async_setup(voce_vmc.entry_id)
        await hass.services.async_call(
            "automation", "turn_on", {"entity_id": f"automation.vmc_{ORAC}_aggiorna_aria_scambiata_e_gestisci_countdown"},
            blocking=True,
        )
        await _gira()
    await _fino_a(hass, freezer, _roma(4, 7, 30, 10))
    assert hass.states.get(VEL_N).state == hass.states.get(VEL_P).state == "Iperventilazione"
    for entita in (TOT_N, TOT_P):
        # il giorno nuovo: al più i 10 secondi dopo l'avvio, non il totale del giorno prima (qui
        # la nativa riparte con la velocità precedente vuota, come dopo un riavvio, e il package
        # con quella di prima: il primo secondo dopo l'avvio può differire di un incremento)
        assert 0 < float(hass.states.get(entita).state) <= round(10 * INCREMENTO, 3), (
            entita,
            giorno_prima[entita],
            hass.states.get(entita).state,
        )


@pytest.mark.parametrize("expected_lingering_timers", [True])
async def test_prima_esecuzione_senza_data_non_azzera(hass: HomeAssistant, freezer) -> None:
    """Alla prima esecuzione (nessuna data salvata, come dopo l'aggiornamento alla 10.3.12) la data
    si salva senza azzerare: i totali del giorno restano."""
    await hass.config.async_set_time_zone("Europe/Rome")
    await _avvia(hass, freezer, 100_000, 400_000, _roma(4, 10, 0, 0))
    await _fino_a(hass, freezer, _roma(4, 10, 0, 30))
    dati = f"input_text.vmc_{ORAC}_data_totali_aria_scambiata"
    assert hass.states.get(dati).state == "2026-12-04"
    prima = float(hass.states.get(TOT_P).state)
    assert prima > 0
    # come dopo l'aggiornamento: data assente, totali di oggi già contati
    await hass.services.async_call("input_text", "set_value", {"entity_id": dati, "value": ""}, blocking=True)
    await _fino_a(hass, freezer, _roma(4, 10, 0, 35))
    assert hass.states.get(dati).state == "2026-12-04"
    assert float(hass.states.get(TOT_P).state) > prima
