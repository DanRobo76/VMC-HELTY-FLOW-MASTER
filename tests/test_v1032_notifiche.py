"""10.3.2: le notifiche degli elenchi delle entità (sensori, cellulare, Media Player).

Aprendo la finestra Opzioni gli elenchi si aggiornano senza avvisi anche quando un elenco è
cambiato (C6 dell'audit della 10.3.1). Prima della 10.3.2 la corsa dello script partita
aprendo la finestra (``senza_avvisi: true``) cambiava le opzioni della scelta
(``input_select.set_options``), il trigger «Save Selected … Entity» dell'automazione scattava
anche sui soli attributi e rilanciava lo script (modo restart) senza ``senza_avvisi``: con un
media player, un sensore o un cellulare nuovo in Home Assistant compariva la notifica
«Aggiornare Manualmente l'Entità…». Ora il rilancio resta senza avvisi quando l'elenco l'ha
cambiato la corsa partita aprendo la finestra Opzioni: opzioni cambiate, con il contesto
figlio di quello dell'apertura della finestra (l'automazione parte con un contesto figlio di
quello del trigger e lo script usa quello dell'automazione).

Le corse degli script restano le stesse (anche il rilancio): cambia solo la variabile del
rilancio, che conta soltanto per le notifiche. Le notifiche restano dove nascono oggi, anche
quando le crea il rilancio dopo un cambio dell'elenco: all'avvio di Home Assistant (le opzioni
partono dalla sola voce «Aggiorna Elenco…»), con la VMC di nuovo ON-Line, accendendo Invio
Notifica o Invio Notifica Audio e con Agg. Sensori.

VMC nativa vera (motore tradotto dal package) e package YAML con Home Assistant vero
(aiutanti, script e Automazione VMC Master).
"""

from __future__ import annotations

import asyncio
from datetime import timedelta
from pathlib import Path
from typing import Any

import pytest
import yaml
from freezegun.api import FrozenDateTimeFactory
from homeassistant.components import persistent_notification as pn
from homeassistant.core import CoreState, HomeAssistant
from homeassistant.helpers import device_registry as dr, entity_registry as er
from homeassistant.setup import async_setup_component
from pytest_homeassistant_custom_component.common import (
    MockConfigEntry,
    async_fire_time_changed,
)

from tests.nativa.passaggio.banco import (
    aggiungi_e_avvia,
    carica_package,
    scrivi_package_beta,
    voce,
)
from tests.test_v1031_notifica_media_player import (  # noqa: F401  (ping: fixture)
    _avanza,
    _interruttore,
    _lascia_girare,
    _togli_tutte,
    ping,
)

PKG = Path(__file__).parent.parent / "custom_components" / "vmc_master" / "package"

INVIO_AUDIO = "switch.vmc_master_notifica_audio"
INVIO_NOTIFICA = "switch.vmc_master_notifica_status_vmc"
OPZIONI = "switch.vmc_master_opzioni_offset_sensori"
STATUS = "sensor.vmc_master_status_ip_interfaccia"

# elenco: (scelta, notification_id, entità nuova, attributi; None = un cellulare dell'app)
ELENCHI: dict[str, tuple[str, str, str, dict[str, Any] | None]] = {
    "temperatura_esterna": (
        "selected_temp_external_entity",
        "vmc_master_aggiorna_entita_temperatura_esterna",
        "sensor.termometro_nuovo",
        {"device_class": "temperature", "unit_of_measurement": "°C"},
    ),
    "temperatura_interna": (
        "selected_temp_internal_entity",
        "vmc_master_aggiorna_entita_temperatura_interna",
        "sensor.termometro_nuovo",
        {"device_class": "temperature", "unit_of_measurement": "°C"},
    ),
    "umidita_esterna": (
        "selected_humidity_external_entity",
        "vmc_master_aggiorna_entita_umidita_esterna",
        "sensor.igrometro_nuovo",
        {"device_class": "humidity", "unit_of_measurement": "%"},
    ),
    "umidita_interna": (
        "selected_humidity_internal_entity",
        "vmc_master_aggiorna_entita_umidita_interna",
        "sensor.igrometro_nuovo",
        {"device_class": "humidity", "unit_of_measurement": "%"},
    ),
    "co2_interna": (
        "selected_co2_internal_entity",
        "vmc_master_aggiorna_entita_co2_interna",
        "sensor.co2_nuovo",
        {"device_class": "carbon_dioxide", "unit_of_measurement": "ppm"},
    ),
    "notifica_dispositivo": (
        "selected_notification_device",
        "vmc_master_aggiorna_entita_dispositivo_notifica",
        "telefono_prova",
        None,
    ),
    "media_player": (
        "selected_media_player_entity",
        "vmc_master_aggiorna_entita_media_player",
        "media_player.altoparlante",
        {"friendly_name": "Altoparlante"},
    ),
}


def _notifiche(hass: HomeAssistant) -> set[str]:
    return set(pn._async_get_or_create_notifications(hass))


def _aggiungi(hass: HomeAssistant, elenco: str) -> None:
    """L'entità nuova dell'elenco in Home Assistant (dopo l'ultimo aggiornamento)."""
    _scelta, _nid, nuova, attributi = ELENCHI[elenco]
    if attributi is not None:
        hass.states.async_set(nuova, "20", attributi)
        return
    # un cellulare con l'app Home Assistant (integrazione mobile_app)
    voce_app = MockConfigEntry(domain="mobile_app", title="mobile_app")
    voce_app.add_to_hass(hass)
    dispositivo = dr.async_get(hass).async_get_or_create(
        config_entry_id=voce_app.entry_id,
        identifiers={("mobile_app", "tel")},
        name="Telefono Prova",
    )
    er.async_get(hass).async_get_or_create(
        "device_tracker",
        "mobile_app",
        "tel",
        device_id=dispositivo.id,
        config_entry=voce_app,
    )


def _opzioni_di(hass: HomeAssistant, entity_id: str) -> list[str]:
    return list(hass.states.get(entity_id).attributes["options"])


# --- VMC nativa ----------------------------------------------------------------------------


async def _nativa(hass: HomeAssistant, freezer: FrozenDateTimeFactory) -> None:
    """VMC nativa avviata, ON-Line, Invio Notifica e Invio Notifica Audio accesi, nessuna
    scelta, notifiche tolte."""
    for componente in ("homeassistant", "persistent_notification"):
        assert await async_setup_component(hass, componente, {})
    await aggiungi_e_avvia(hass, [voce("master")])
    await _avanza(hass, freezer, 200, 20)  # avvio della VMC (140 s) e prime letture
    for invio in (INVIO_AUDIO, INVIO_NOTIFICA):
        await _interruttore(hass, invio, "turn_on")
    await _avanza(hass, freezer, 10)
    assert hass.states.get(STATUS).state == "ON-Line"
    _togli_tutte(hass)


@pytest.mark.parametrize("expected_lingering_timers", [True])
@pytest.mark.parametrize("elenco", list(ELENCHI))
async def test_opzioni_senza_avvisi_con_elenco_cambiato_nativa(
    hass: HomeAssistant, freezer: FrozenDateTimeFactory, ping, elenco: str
) -> None:
    """Un'entità nuova in Home Assistant, poi la finestra Opzioni aperta: l'elenco la
    mostra e la notifica dell'elenco non compare (10.3.1: compariva)."""
    scelta, nid, nuova, _attributi = ELENCHI[elenco]
    await _nativa(hass, freezer)
    _aggiungi(hass, elenco)
    await _lascia_girare()
    await _interruttore(hass, OPZIONI, "turn_on")
    await _avanza(hass, freezer, 20)
    assert nuova in _opzioni_di(hass, f"select.vmc_master_{scelta}")
    assert nid not in _notifiche(hass)


async def _evento(
    hass: HomeAssistant, freezer: FrozenDateTimeFactory, ping, evento: str
) -> None:
    if evento == "invio_notifica":
        await _interruttore(hass, INVIO_NOTIFICA, "turn_off")
        await _avanza(hass, freezer, 10)
        _togli_tutte(hass)
        await _interruttore(hass, INVIO_NOTIFICA, "turn_on")
    elif evento == "invio_notifica_audio":
        await _interruttore(hass, INVIO_AUDIO, "turn_off")
        await _avanza(hass, freezer, 10)
        _togli_tutte(hass)
        await _interruttore(hass, INVIO_AUDIO, "turn_on")
    elif evento == "agg_sensori":
        await hass.services.async_call(
            "button", "press", {"entity_id": "button.vmc_master_upgrade_sensors"}
        )
        await _lascia_girare()
        await _avanza(hass, freezer, 60)
    else:  # la VMC di nuovo ON-Line
        ping.return_value = "OFF-Line"
        await _avanza(hass, freezer, 30, 5)
        assert hass.states.get(STATUS).state == "OFF-Line"
        _togli_tutte(hass)
        ping.return_value = "ON-Line"
        await _avanza(hass, freezer, 20, 5)
        assert hass.states.get(STATUS).state == "ON-Line"
    await _avanza(hass, freezer, 20)


@pytest.mark.parametrize("expected_lingering_timers", [True])
@pytest.mark.parametrize(
    ("elenco", "evento"),
    [
        (elenco, evento)
        for elenco in ("temperatura_esterna", "notifica_dispositivo", "media_player")
        for evento in ("vmc_di_nuovo_on_line", "invio_notifica", "invio_notifica_audio", "agg_sensori")
        # Invio Notifica Audio riverifica solo il Media Player
        if evento != "invio_notifica_audio" or elenco == "media_player"
    ],
)
async def test_le_notifiche_restano_con_elenco_cambiato_nativa(
    hass: HomeAssistant, freezer: FrozenDateTimeFactory, ping, elenco: str, evento: str
) -> None:
    """Con un'entità nuova (l'elenco cambia nella corsa dell'evento e il trigger «Save
    Selected … Entity» rilancia lo script) la notifica compare come prima della 10.3.2: la
    VMC di nuovo ON-Line, Invio Notifica acceso, Invio Notifica Audio acceso (solo il Media
    Player), Agg. Sensori."""
    scelta, nid, nuova, _attributi = ELENCHI[elenco]
    await _nativa(hass, freezer)
    _aggiungi(hass, elenco)
    await _lascia_girare()
    await _evento(hass, freezer, ping, evento)
    assert nuova in _opzioni_di(hass, f"select.vmc_master_{scelta}")
    assert nid in _notifiche(hass)


@pytest.mark.parametrize("expected_lingering_timers", [True])
async def test_le_notifiche_restano_all_avvio_di_home_assistant_nativa(
    hass: HomeAssistant, freezer: FrozenDateTimeFactory, ping
) -> None:
    """All'avvio di Home Assistant gli elenchi partono dalla sola voce «Aggiorna Elenco…»:
    con un media player, un sensore e un cellulare in Home Assistant ogni elenco cambia, lo
    script riparte dal trigger «Save Selected … Entity» e la notifica la crea il rilancio
    (prima e dopo la 10.3.2). Tutte le notifiche degli elenchi compaiono."""
    for componente in ("homeassistant", "persistent_notification"):
        assert await async_setup_component(hass, componente, {})
    hass.set_state(CoreState.not_running)
    for elenco in ELENCHI:
        _aggiungi(hass, elenco)
    await aggiungi_e_avvia(hass, [voce("master")])
    for invio in (INVIO_AUDIO, INVIO_NOTIFICA):
        await _interruttore(hass, invio, "turn_on")
    await _avanza(hass, freezer, 20, 5)
    _togli_tutte(hass)
    avvio = asyncio.ensure_future(hass.async_start())
    for _ in range(2000):
        await _lascia_girare()
        if avvio.done():
            break
        freezer.tick(timedelta(milliseconds=100))
        async_fire_time_changed(hass)
    assert avvio.done()
    await _avanza(hass, freezer, 60, 1)
    for scelta, nid, nuova, _attributi in ELENCHI.values():
        assert nuova in _opzioni_di(hass, f"select.vmc_master_{scelta}"), scelta
        assert nid in _notifiche(hass), nid


# --- package YAML con Home Assistant vero ------------------------------------------------


async def _package(hass: HomeAssistant, freezer: FrozenDateTimeFactory) -> None:
    """Package della VMC «master» con l'Automazione VMC Master accesa, VMC ON-Line,
    Invio Notifica e Invio Notifica Audio accesi, notifiche tolte."""
    for componente in ("homeassistant", "persistent_notification"):
        assert await async_setup_component(hass, componente, {})
    cartella = scrivi_package_beta(hass.config.config_dir, "master", "192.168.1.160")
    await carica_package(hass, [cartella])
    hass.states.async_set("sensor.vmc_master_status_ip", "ON-Line")
    await _lascia_girare()
    await hass.services.async_call(
        "automation", "turn_on", {"entity_id": "automation.automazione_vmc_master"}, blocking=True
    )
    for invio in ("notifica_audio", "notifica_status_vmc"):
        await hass.services.async_call(
            "input_boolean", "turn_on", {"entity_id": f"input_boolean.vmc_master_{invio}"}, blocking=True
        )
        await _avanza(hass, freezer, 12, 1)
    assert hass.states.get(STATUS).state == "ON-Line"
    _togli_tutte(hass)


@pytest.mark.parametrize("expected_lingering_timers", [True])
@pytest.mark.parametrize("elenco", list(ELENCHI))
async def test_opzioni_senza_avvisi_con_elenco_cambiato_package(
    hass: HomeAssistant, freezer: FrozenDateTimeFactory, elenco: str
) -> None:
    """La stessa prova con il package YAML (Home Assistant vero: contesti dell'automazione
    e degli script, trigger «Save Selected … Entity» anche sui soli attributi)."""
    scelta, nid, nuova, _attributi = ELENCHI[elenco]
    await _package(hass, freezer)
    _aggiungi(hass, elenco)
    await _lascia_girare()
    await hass.services.async_call(
        "input_boolean", "turn_on", {"entity_id": "input_boolean.vmc_master_opzioni_offset_sensori"}, blocking=True
    )
    await _avanza(hass, freezer, 30, 1)
    assert nuova in _opzioni_di(hass, f"input_select.vmc_master_{scelta}")
    assert nid not in _notifiche(hass)


@pytest.mark.parametrize("expected_lingering_timers", [True])
@pytest.mark.parametrize("elenco", ["temperatura_esterna", "notifica_dispositivo", "media_player"])
async def test_le_notifiche_restano_con_elenco_cambiato_package(
    hass: HomeAssistant, freezer: FrozenDateTimeFactory, elenco: str
) -> None:
    """Package: con un'entità nuova la notifica compare ancora accendendo Invio Notifica (il
    rilancio dopo il cambio dell'elenco non è della finestra Opzioni)."""
    scelta, nid, nuova, _attributi = ELENCHI[elenco]
    await _package(hass, freezer)
    _aggiungi(hass, elenco)
    await _lascia_girare()
    invio = "input_boolean.vmc_master_notifica_status_vmc"
    await hass.services.async_call("input_boolean", "turn_off", {"entity_id": invio}, blocking=True)
    await _avanza(hass, freezer, 12, 1)
    _togli_tutte(hass)
    await hass.services.async_call("input_boolean", "turn_on", {"entity_id": invio}, blocking=True)
    await _avanza(hass, freezer, 30, 1)
    assert nuova in _opzioni_di(hass, f"input_select.vmc_master_{scelta}")
    assert nid in _notifiche(hass)


# --- controlli sul package ----------------------------------------------------------------


class _Caricatore(yaml.SafeLoader):
    pass


_Caricatore.add_multi_constructor("!", lambda loader, suffix, node: None)


def _automazione() -> dict[str, Any]:
    return yaml.load((PKG / "vmc_master_automazione.txt").read_text(encoding="utf-8"), Loader=_Caricatore)


def _rami(automazione: dict[str, Any]) -> list[dict[str, Any]]:
    return next(b for b in automazione["actions"] if "choose" in b)["choose"]


SENZA_AVVISI_DEL_RILANCIO = (
    "{{ trigger.from_state is not none and trigger.to_state is not none"
    " and trigger.from_state.attributes.options != trigger.to_state.attributes.options"
    " and trigger.to_state.context.parent_id =="
    " states.input_boolean.vmc_master_opzioni_offset_sensori.context.id }}"
)


def test_ogni_rilancio_da_una_scelta_resta_senza_avvisi_come_la_finestra_opzioni() -> None:
    """Classe di C6: ogni trigger dell'automazione su una delle 7 scelte degli elenchi scatta
    anche sui soli attributi (nessun from/to/attribute) e il suo ramo rilancia lo script
    passandogli ``senza_avvisi`` con la stessa regola; la finestra Opzioni lancia i 7 script
    con ``senza_avvisi: true``; nessun altro ramo lancia quegli script con variabili."""
    automazione = _automazione()
    scelte = {f"input_select.vmc_master_{scelta}": nome for nome, (scelta, *_r) in ELENCHI.items()}
    trigger_scelte = {
        str(t["id"]): t
        for t in automazione["triggers"]
        if t.get("trigger") == "state"
        and set(t["entity_id"] if isinstance(t["entity_id"], list) else [t["entity_id"]]) & set(scelte)
    }
    assert len(trigger_scelte) == 7
    script_lanciati: dict[str, list[Any]] = {}
    for ramo in _rami(automazione):
        ids = ramo["conditions"][0].get("id") if ramo["conditions"][0].get("condition") == "trigger" else None
        ids = [ids] if isinstance(ids, str) else (ids or [])
        for passo in ramo["sequence"]:
            if passo.get("action") != "script.turn_on":
                continue
            bersagli = passo["target"]["entity_id"]
            bersagli = [bersagli] if isinstance(bersagli, str) else bersagli
            for bersaglio in bersagli:
                if bersaglio.startswith("script.vmc_master_aggiorna_elenco_entita_"):
                    script_lanciati.setdefault(bersaglio, []).append(
                        (ids, (passo.get("data") or {}).get("variables"))
                    )
    for trigger_id, trigger in trigger_scelte.items():
        assert not {"from", "to", "attribute", "not_from", "not_to"} & set(trigger), trigger_id
        nome = scelte[trigger["entity_id"][0]]
        lanci = [v for ids, v in script_lanciati[f"script.vmc_master_aggiorna_elenco_entita_{nome}"] if trigger_id in ids]
        assert lanci == [{"senza_avvisi": SENZA_AVVISI_DEL_RILANCIO}], trigger_id
    for nome in ELENCHI:
        variabili = sorted(
            str(v) for _ids, v in script_lanciati[f"script.vmc_master_aggiorna_elenco_entita_{nome}"]
        )
        # avvio / VMC di nuovo ON-Line / Invio Notifica (senza variabili), finestra Opzioni,
        # rilancio dalla scelta
        assert variabili == sorted(
            ["None", "{'senza_avvisi': True}", str({"senza_avvisi": SENZA_AVVISI_DEL_RILANCIO})]
        ), nome
