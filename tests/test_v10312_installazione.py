"""10.3.12: installazione e ciclo di vita della voce (audit A5 della 10.3.11).

Le prove dell'audit (``a5-scratch/prove``) diventate test permanenti: falliscono sulla
10.3.11 e passano dalla 10.3.12.

- R1: il Profilo Inizializzazione automatico di una VMC nuova non si perde scaricando la voce
  (Ricarica, Cambia IP, Disattiva) con la VMC OFF-Line dopo i 140 s, senza errori nel registro;
  «Status VMC» non passa per «ON-Line» con la VMC spenta mentre la voce si scarica.
- R6: VMC aggiunta spenta: il titolo diventa il nome della VMC quando torna ON-Line.
- R11: l'avviso «package della VMC ‹nome› ancora presente» sparisce dopo i due passi che chiede.
"""

from __future__ import annotations

import asyncio
import shutil
import threading
from contextlib import ExitStack
from datetime import timedelta
from unittest.mock import AsyncMock, patch

import pytest
from homeassistant import config_entries
from homeassistant.components.persistent_notification import (
    _async_get_or_create_notifications,
)
from homeassistant.config_entries import ConfigEntryDisabler
from homeassistant.const import EVENT_STATE_CHANGED
from homeassistant.core import HomeAssistant
from homeassistant.helpers import entity_registry as er
from homeassistant.helpers import issue_registry as ir
from homeassistant.setup import async_setup_component
from homeassistant.util import dt as dt_util
from pytest_homeassistant_custom_component.common import async_fire_time_changed

from custom_components.vmc_master import config_flow as cf
from custom_components.vmc_master import motore_installa_vmc as motore
from custom_components.vmc_master import prima_installazione as pi
from custom_components.vmc_master.const import DOMAIN
from custom_components.vmc_master.nativa.letture import LetturaPing, LetturaVersione
from custom_components.vmc_master.nativa.lettore import Lettore
from custom_components.vmc_master.nativa.modelli import MODELLI, Calcolo
from custom_components.vmc_master.passaggio import cartella_package
from tests.nativa.passaggio.banco import (
    IP_BASE,
    _da_json,
    aggiungi_e_avvia,
    entity_id_attesi,
    riavvio,
    scrivi_package_beta,
    voce,
)

INVIO = "switch.vmc_master_segnale_luminoso"
STATUS_VMC = "sensor.vmc_master_status_ip_interfaccia"
PANNELLO = "switch.vmc_master_opzioni_lettura_sensori"


async def _base(hass: HomeAssistant) -> None:
    """Come in Home Assistant: le azioni homeassistant.* e le notifiche ci sono."""
    for componente in ("homeassistant", "persistent_notification"):
        assert await async_setup_component(hass, componente, {})


async def _avanza(hass: HomeAssistant, giri: int = 25) -> None:
    """Il tempo dei timer passa a passi di 150 s (l'orologio resta quello vero)."""
    for _ in range(giri):
        async_fire_time_changed(hass, dt_util.utcnow() + timedelta(seconds=150))
        for _ in range(30):
            await asyncio.sleep(0)
    await hass.async_block_till_done()


def _vmc_accesa() -> ExitStack:
    pila = ExitStack()
    pila.enter_context(
        patch.object(LetturaPing, "_async_update_data", AsyncMock(return_value="ON-Line"))
    )
    return pila


# --- R1: Profilo Inizializzazione automatico e «Status VMC» scaricando la voce -------------


async def _scarica(hass: HomeAssistant, entry, come: str) -> None:
    if come == "ricarica":
        assert await hass.config_entries.async_reload(entry.entry_id)
    elif come == "cambia_ip":
        r = await hass.config_entries.options.async_init(entry.entry_id)
        r = await hass.config_entries.options.async_configure(
            r["flow_id"], {"next_step_id": "cambia_ip"}
        )
        r = await hass.config_entries.options.async_configure(
            r["flow_id"], {"host": "192.168.1.99"}
        )
        # la VMC è spenta: avviso «non risponde», un secondo Invia salva (README)
        r = await hass.config_entries.options.async_configure(
            r["flow_id"], {"host": "192.168.1.99"}
        )
        assert r["type"].value == "create_entry"
    else:
        await hass.config_entries.async_set_disabled_by(
            entry.entry_id, ConfigEntryDisabler.USER
        )
        await hass.async_block_till_done()
        await hass.config_entries.async_set_disabled_by(entry.entry_id, None)
    await hass.async_block_till_done()


@pytest.mark.parametrize("come", ["nessuno", "ricarica", "cambia_ip", "disattiva"])
async def test_r1_profilo_inizializzazione_non_si_perde(
    hass: HomeAssistant, come: str, caplog
) -> None:
    """VMC nuova aggiunta spenta, voce scaricata dopo i 140 s con la VMC ancora OFF-Line: la
    voce chiede ancora il Profilo, che parte quando la VMC si accende («nessuno» è il
    controllo, senza scaricare la voce)."""
    await _base(hass)
    entry = voce("master", da_inizializzare=True)
    with patch.object(cf, "async_nome_vmc", AsyncMock(return_value=None)):
        await aggiungi_e_avvia(hass, [entry])
        try:
            await _avanza(hass)  # passano i 140 s dell'avvio: la VMC è ancora OFF-Line
            assert hass.states.get(STATUS_VMC).state == "OFF-Line"
            assert entry.data.get("da_inizializzare") is True
            if come != "nessuno":
                await _scarica(hass, entry, come)
            errori = [
                r.getMessage()
                for r in caplog.records
                if "after it has been unloaded" in r.getMessage()
                or "after it has been unloaded" in str(r.exc_info)
            ]
            assert not errori, errori
            assert entry.data.get("da_inizializzare") is True, (
                f"{come}: la VMC non è mai stata ON-Line ma la voce non chiede più il "
                "Profilo Inizializzazione automatico"
            )
            # la VMC si accende: dopo i 140 s il Profilo accende Invio Segnale Luminoso
            with _vmc_accesa():
                await _avanza(hass)
                assert hass.states.get(STATUS_VMC).state == "ON-Line"
                assert hass.states.get(INVIO).state == "on"
                assert "da_inizializzare" not in entry.data
        finally:
            await hass.config_entries.async_unload(entry.entry_id)
            await hass.async_block_till_done()


@pytest.mark.parametrize("come", ["ricarica", "cambia_ip", "disattiva"])
async def test_r1_status_vmc_non_passa_on_line_scaricando(
    hass: HomeAssistant, come: str
) -> None:
    """Scaricando la voce con la VMC OFF-Line, «Status VMC» non passa per «ON-Line» (lo
    vedrebbero la cronologia e le automazioni dell'utente): diventa non disponibile."""
    await _base(hass)
    entry = voce("master")
    with patch.object(cf, "async_nome_vmc", AsyncMock(return_value=None)):
        await aggiungi_e_avvia(hass, [entry])
        try:
            await _avanza(hass, 3)
            assert hass.states.get(STATUS_VMC).state == "OFF-Line"
            visti: list[str] = []

            def _annota(evento) -> None:
                if evento.data["entity_id"] == STATUS_VMC and evento.data["new_state"]:
                    visti.append(evento.data["new_state"].state)

            annulla = hass.bus.async_listen(EVENT_STATE_CHANGED, _annota)
            await _scarica(hass, entry, come)
            annulla()
            assert "ON-Line" not in visti, f"{come}: Status VMC con la VMC spenta: {visti}"
            assert visti[0] == "unavailable", visti
            assert hass.states.get(STATUS_VMC).state == "OFF-Line"
        finally:
            await hass.config_entries.async_unload(entry.entry_id)
            await hass.async_block_till_done()


@pytest.mark.parametrize(
    ("ping", "disponibile", "stato"),
    [
        ("ON-Line", True, "ON-Line"),
        ("OFF-Line", True, "OFF-Line"),
        ("unavailable", False, None),
        ("unknown", False, None),
    ],
)
def test_r1_modello_status_vmc(ping: str, disponibile: bool, stato: str | None) -> None:
    """La copia Python del modello del package: «Status VMC» non disponibile senza un ping
    (come la sua ``availability`` nel package e nel codice generato)."""
    lettore = Lettore(
        "master",
        lambda chiave: ping if chiave == "sensor.status_ip" else None,
        lambda _e: None,
        dt_util.utcnow,
        lambda _c, _n: None,
        lambda _e, _n: None,
    )
    modello = MODELLI["sensor.status_ip_interfaccia"]
    assert modello.disponibile is not None
    assert modello.disponibile(lettore) is disponibile
    if stato is not None:
        assert modello.stato(lettore) == stato


def test_r1_icona_status_vmc_non_disponibile() -> None:
    """Come Home Assistant con la ``availability`` del package: mentre «Status VMC» non è
    disponibile l'icona resta quella di prima (la prima volta si rende); tornato
    disponibile si rende di nuovo."""
    memoria: dict = {}
    ping = {"valore": "unavailable"}

    def calcolo() -> Calcolo:
        nuovo = Calcolo(lambda chiave: ping["valore"] if chiave == "sensor.status_ip" else None)
        nuovo.lettore = Lettore(
            "master",
            nuovo.valore,
            lambda _e: None,
            dt_util.utcnow,
            lambda _c, _n: None,
            lambda _e, _n: None,
            memoria=memoria,
        )
        return nuovo

    chiave = "sensor.status_ip_interfaccia"
    assert calcolo().icona(chiave) == "mdi:fan-chevron-down"  # prima volta: si rende
    ping["valore"] = "OFF-Line"
    assert calcolo().valore(chiave) == "OFF-Line"
    assert calcolo().icona(chiave) == "mdi:fan-alert"
    ping["valore"] = "unavailable"
    assert calcolo().valore(chiave) == "unavailable"
    assert calcolo().icona(chiave) == "mdi:fan-alert"  # resta quella di prima
    ping["valore"] = "ON-Line"
    assert calcolo().icona(chiave) == "mdi:fan-chevron-down"


# --- R6: VMC aggiunta spenta, titolo quando si accende -------------------------------------


async def _vmc_spenta(hass: HomeAssistant):
    await _base(hass)
    entry = voce("master")  # come la crea «Aggiungi comunque»: titolo «VMC master»
    await aggiungi_e_avvia(hass, [entry])
    await hass.async_block_till_done()
    assert entry.title == "VMC master"
    return entry


async def test_r6_titolo_quando_la_vmc_si_accende(hass: HomeAssistant) -> None:
    nome_letto = AsyncMock(return_value=None)
    with patch.object(cf, "async_nome_vmc", nome_letto):
        entry = await _vmc_spenta(hass)
        try:
            nome_letto.return_value = "VMC Principale"  # la VMC si accende
            with _vmc_accesa():
                await _avanza(hass, 10)
                assert hass.states.get(STATUS_VMC).state == "ON-Line"
                assert entry.title == "VMC Principale", (
                    f"riga ancora {entry.title!r} con la VMC accesa"
                )
                assert entry.data["titolo"] == "VMC Principale"
        finally:
            await hass.config_entries.async_unload(entry.entry_id)
            await hass.async_block_till_done()


async def test_r6_titolo_dopo_ricarica(hass: HomeAssistant) -> None:
    """Controllo: dopo una Ricarica la riga mostra il nome della VMC."""
    nome_letto = AsyncMock(return_value=None)
    with patch.object(cf, "async_nome_vmc", nome_letto):
        entry = await _vmc_spenta(hass)
        try:
            nome_letto.return_value = "VMC Principale"
            assert await hass.config_entries.async_reload(entry.entry_id)
            await hass.async_block_till_done()
            assert entry.title == "VMC Principale"
        finally:
            await hass.config_entries.async_unload(entry.entry_id)
            await hass.async_block_till_done()


async def test_r6_una_volta_sola(hass: HomeAssistant) -> None:
    """Il nome si rilegge una volta al ritorno ON-Line: se neanche allora si legge, il
    titolo resta e non si riprova a ogni ritorno."""
    nome_letto = AsyncMock(return_value=None)
    with patch.object(cf, "async_nome_vmc", nome_letto):
        entry = await _vmc_spenta(hass)
        try:
            letture = nome_letto.await_count
            with _vmc_accesa():
                await _avanza(hass, 3)
            assert nome_letto.await_count == letture + 1
            await _avanza(hass, 3)  # di nuovo OFF-Line
            assert hass.states.get(STATUS_VMC).state == "OFF-Line"
            nome_letto.return_value = "VMC Principale"
            with _vmc_accesa():
                await _avanza(hass, 3)
            assert nome_letto.await_count == letture + 1
            assert entry.title == "VMC master"
        finally:
            await hass.config_entries.async_unload(entry.entry_id)
            await hass.async_block_till_done()


async def test_r6_voce_rinominata_dall_utente(hass: HomeAssistant) -> None:
    """La voce rinominata dall'utente mentre la VMC è spenta tiene il suo nome."""
    nome_letto = AsyncMock(return_value=None)
    with patch.object(cf, "async_nome_vmc", nome_letto):
        entry = await _vmc_spenta(hass)
        try:
            hass.config_entries.async_update_entry(entry, title="Ventilazione")
            nome_letto.return_value = "VMC Principale"
            letture = nome_letto.await_count
            with _vmc_accesa():
                await _avanza(hass, 3)
            assert entry.title == "Ventilazione"
            assert nome_letto.await_count == letture
        finally:
            await hass.config_entries.async_unload(entry.entry_id)
            await hass.async_block_till_done()


# --- R11: avviso «package della VMC ‹nome› ancora presente» --------------------------------

AVVISO = "package_della_beta_rimasto_zona"


async def _carica_avvisi_salvati(nuovo: HomeAssistant, hass_storage: dict) -> None:
    """Il file delle Riparazioni letto dalla nuova istanza, con il caricamento di HA."""
    salvato = _da_json(hass_storage["repairs.issue_registry"]["data"])
    registro = ir.async_get(nuovo)
    with patch.object(registro._store, "async_load", AsyncMock(return_value=salvato)):
        await registro._async_load()


async def _elimina_zona_con_la_cartella_della_beta(
    hass: HomeAssistant, con_altra_vmc: bool
) -> list:
    scrivi_package_beta(hass.config.config_dir, "zona", f"{IP_BASE}1")
    altre = [voce("master")] if con_altra_vmc else []
    zona = voce("zona", 1)
    with patch.object(cf, "async_nome_vmc", AsyncMock(return_value=None)):
        await aggiungi_e_avvia(hass, [*altre, zona])
    assert await hass.config_entries.async_remove(zona.entry_id)
    await hass.async_block_till_done()
    avviso = ir.async_get(hass).async_get_issue(DOMAIN, AVVISO)
    assert avviso is not None and avviso.active
    return altre


async def _dopo_il_riavvio(
    hass: HomeAssistant, hass_storage: dict, altre: list
) -> bool:
    """Riavvio di Home Assistant: True se l'avviso è attivo nella nuova istanza."""
    async with riavvio(hass, altre, hass.config.config_dir) as nuovo:
        await _carica_avvisi_salvati(nuovo, hass_storage)
        if altre:  # senza voci Home Assistant non avvia l'integrazione
            with patch.object(cf, "async_nome_vmc", AsyncMock(return_value=None)):
                await aggiungi_e_avvia(nuovo, [])
        await nuovo.async_block_till_done()
        avviso = ir.async_get(nuovo).async_get_issue(DOMAIN, AVVISO)
        attivo = avviso is not None and avviso.active
        for una in altre:
            await nuovo.config_entries.async_unload(una.entry_id)
        await nuovo.async_block_till_done()
    return attivo


async def test_r11_avviso_resta_se_la_cartella_resta(
    hass: HomeAssistant, hass_storage
) -> None:
    """Controllo: senza eliminare la cartella, dopo il riavvio l'avviso c'è ancora."""
    altre = await _elimina_zona_con_la_cartella_della_beta(hass, True)
    assert await _dopo_il_riavvio(hass, hass_storage, altre)


@pytest.mark.parametrize(
    "con_altra_vmc", [True, False], ids=["con_altra_vmc", "unica_vmc"]
)
async def test_r11_avviso_si_toglie_dopo_i_due_passi(
    hass: HomeAssistant, hass_storage, con_altra_vmc: bool
) -> None:
    altre = await _elimina_zona_con_la_cartella_della_beta(hass, con_altra_vmc)
    # 1. Eliminare quella cartella.
    shutil.rmtree(cartella_package(hass.config.config_dir, "zona"))
    # 2. Riavviare Home Assistant.
    assert not await _dopo_il_riavvio(hass, hass_storage, altre), (
        "cartella eliminata e Home Assistant riavviato, ma l'avviso «package della VMC "
        "zona ancora presente» è ancora nelle Riparazioni"
    )


async def test_r11_avviso_salvato_dalla_10_3_11(hass: HomeAssistant) -> None:
    """L'avviso persistente salvato dalla 10.3.11: all'avvio si toglie se la cartella non c'è
    più o se la VMC è di nuovo nell'integrazione, resta (non persistente) se la cartella c'è."""
    config_dir = hass.config.config_dir
    scrivi_package_beta(config_dir, "zona", f"{IP_BASE}1")
    for nome in ("zona", "vecchia", "master"):
        ir.async_create_issue(
            hass,
            DOMAIN,
            f"package_della_beta_rimasto_{nome}",
            is_fixable=False,
            is_persistent=True,
            severity=ir.IssueSeverity.WARNING,
            translation_key="package_della_beta_rimasto",
            translation_placeholders={"nome": nome},
        )
    scrivi_package_beta(config_dir, "master", f"{IP_BASE}0")
    entry = voce("master")
    entry.add_to_hass(hass)
    with patch(
        "custom_components.vmc_master.async_setup_entry", AsyncMock(return_value=True)
    ):
        assert await async_setup_component(hass, DOMAIN, {})
        await hass.async_block_till_done()
    registro = ir.async_get(hass)
    zona = registro.async_get_issue(DOMAIN, "package_della_beta_rimasto_zona")
    assert zona is not None and zona.active and not zona.is_persistent
    assert registro.async_get_issue(DOMAIN, "package_della_beta_rimasto_vecchia") is None
    assert registro.async_get_issue(DOMAIN, "package_della_beta_rimasto_master") is None
