"""10.3.2: le notifiche degli elenchi delle entità (sensori, cellulare, Media Player).

Aprendo la finestra Opzioni gli elenchi si aggiornano senza avvisi anche quando un elenco è
cambiato (C6 dell'audit della 10.3.1). Prima della 10.3.2 la corsa dello script partita
aprendo la finestra (``senza_avvisi: true``) cambiava le opzioni della scelta
(``input_select.set_options``), il trigger «Save Selected … Entity» dell'automazione scattava
anche sui soli attributi e rilanciava lo script (modo restart) senza ``senza_avvisi``: con un
media player, un sensore o un cellulare nuovo in Home Assistant compariva la notifica
«Aggiornare Manualmente l'Entità…». Ora il rilancio resta senza avvisi quando l'elenco l'ha
cambiato la corsa partita aprendo la finestra Opzioni: opzioni cambiate, con il contesto
della corsa dell'automazione partita aprendo la finestra (lo script usa quello
dell'automazione). Dalla 10.3.7 la corsa scrive il suo contesto fra le ultime 9 aperture della
finestra (``input_text.vmc_master_ultime_aperture_finestra_opzioni``) prima di lanciare gli
script e il rilancio lo cerca lì: prima confrontava il genitore del contesto con il contesto
attuale della finestra, che restava vero anche per un'altra corsa partita nello stesso
contesto (Invio Notifica acceso dal Profilo Inizializzazione) e diventava falso se la finestra
si chiudeva o si riapriva prima del rilancio (tests/test_v1037_notifiche.py).

Le corse degli script restano le stesse (anche il rilancio): cambia solo la variabile del
rilancio, che conta soltanto per le notifiche. Le notifiche restano dove nascono oggi, anche
quando le crea il rilancio dopo un cambio dell'elenco: all'avvio di Home Assistant (le opzioni
partono dalla sola voce «Aggiorna Elenco…»), con la VMC di nuovo ON-Line, accendendo Invio
Notifica o Invio Notifica Audio e con Agg. Sensori.

Testi: i messaggi «Nessun cellulare…» e «Nessun media player…» nominano la finestra della
scheda dove sta la scelta; le descrizioni degli script degli elenchi, del Profilo Audio e
dell'azione della finestra Opzioni dicono quando compare la notifica (VMC ON-Line, il suo
Invio acceso; il Profilo Audio la crea solo se Invio Notifica Audio era spento).

Invio spento (decisione 2 del proprietario, 02-12-2026): spegnendo Invio Notifica
Audio si toglie la notifica del Media Player, spegnendo Invio Notifica le 12 notifiche che
compaiono solo con Invio Notifica acceso (classe ricavata dal package), anche dal Panic Button,
come la notifica della lampadina del Segnale Luminoso.

VMC nativa vera (motore tradotto dal package) e package YAML con Home Assistant vero
(aiutanti, script e Automazione VMC Master).
"""

from __future__ import annotations

import asyncio
import re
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
    " and trigger.to_state.context.id in"
    " states('input_text.vmc_master_ultime_aperture_finestra_opzioni').split() }}"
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


# --- testi (10.3.2) -----------------------------------------------------------------------

NESSUN_CELLULARE = (
    "Nessun cellulare con l'app Home Assistant: installare l'app sul cellulare, accedere a Home"
    " Assistant e poi scegliere il cellulare nella finestra «Opzioni - Sensori da Selezionare»,"
    " «Seleziona Dispositivo per Invio Notifica»"
)
NESSUN_MEDIA_PLAYER = (
    "Nessun media player in Home Assistant: aggiungere il media player (per esempio un"
    " altoparlante smart) a Home Assistant e poi sceglierlo nella finestra «Opzioni - Audio»,"
    " «Seleziona Media Player»"
)


def _pacchetto() -> dict[str, Any]:
    return yaml.load((PKG / "vmc_master.yaml").read_text(encoding="utf-8"), Loader=_Caricatore)


def _create(nodo: Any) -> list[dict[str, Any]]:
    """I dati di ogni ``persistent_notification.create`` sotto ``nodo``."""
    if isinstance(nodo, dict):
        trovate = [nodo["data"]] if nodo.get("action") == "persistent_notification.create" else []
        return trovate + [d for v in nodo.values() for d in _create(v)]
    if isinstance(nodo, list):
        return [d for v in nodo for d in _create(v)]
    return []


def _finestre() -> dict[str, set[str]]:
    """Le finestre della scheda del package: titolo -> entità mostrate."""
    scheda = yaml.load(
        (PKG / "vmc_master_scheda_manuale_interfaccia.txt").read_text(encoding="utf-8"), Loader=_Caricatore
    )
    finestre: dict[str, set[str]] = {}

    def visita(nodo: Any) -> None:
        if isinstance(nodo, dict):
            if isinstance(nodo.get("title"), str) and isinstance(nodo.get("entities"), list):
                finestre.setdefault(nodo["title"], set()).update(
                    e if isinstance(e, str) else e.get("entity") for e in nodo["entities"]
                )
            for v in nodo.values():
                visita(v)
        elif isinstance(nodo, list):
            for v in nodo:
                visita(v)

    visita(scheda)
    return finestre


def test_le_notifiche_nessun_nominano_la_finestra_della_scelta() -> None:
    """(d) «Nessun cellulare…» e «Nessun media player…» nominano la finestra dove sta la
    scelta (10.3.1: solo «in Opzioni»)."""
    script = _pacchetto()["script"]
    for nome, testo in (
        ("vmc_master_aggiorna_elenco_entita_notifica_dispositivo", NESSUN_CELLULARE),
        ("vmc_master_aggiorna_elenco_entita_media_player", NESSUN_MEDIA_PLAYER),
    ):
        nessun = [d["message"] for d in _create(script[nome]) if d["message"].startswith("Nessun")]
        assert nessun == [testo], nome


def test_ogni_scelta_citata_in_una_notifica_con_la_sua_finestra() -> None:
    """Classe di (d): ogni «Seleziona …» citato in un messaggio di notifica del package
    (script e automazione) è il nome di una sola entità del package e il messaggio nomina una
    finestra della scheda del package che mostra quell'entità."""
    pacchetto = _pacchetto()
    nomi = {
        f"{dominio}.{oggetto}": configurazione.get("name")
        for dominio in ("input_select", "input_boolean", "input_number", "input_text", "input_datetime")
        for oggetto, configurazione in (pacchetto.get(dominio) or {}).items()
        if isinstance(configurazione, dict)
    }
    finestre = _finestre()
    citate = []
    for dati in _create(pacchetto) + _create(_automazione()):
        messaggio = " ".join(str(dati["message"]).split())
        for etichetta in re.findall(r"«(Seleziona [^»]+)»", messaggio):
            entita = [e for e, nome in nomi.items() if nome == etichetta]
            assert len(entita) == 1, etichetta
            titoli = sorted(t for t, mostrate in finestre.items() if entita[0] in mostrate)
            assert titoli, entita
            assert any(titolo in messaggio for titolo in titoli), (messaggio, titoli)
            citate.append(dati["notification_id"])
    # «Nessun cellulare…», «Nessun media player…» e la notifica «Non Disponibile» del cellulare
    assert sorted(citate) == [
        "vmc_master_aggiorna_entita_dispositivo_notifica",
        "vmc_master_aggiorna_entita_media_player",
        "vmc_master_entita_non_disponibile_dispositivo_notifica",
    ]


def _una_riga(testo: str) -> str:
    return " ".join(testo.split())


def test_descrizioni_degli_elenchi_del_profilo_audio_e_della_finestra_opzioni() -> None:
    """(a) Profilo Audio: la notifica solo se Invio Notifica Audio era spento; (b) gli script
    degli elenchi: la notifica solo con la VMC ON-Line (con la VMC OFF-Line al ritorno
    ON-Line) e il suo Invio acceso; (c) la finestra Opzioni: per il Media Player serve Invio
    Notifica Audio acceso."""
    script = _pacchetto()["script"]
    for nome in ELENCHI:
        descrizione = _una_riga(script[f"vmc_master_aggiorna_elenco_entita_{nome}"]["description"])
        invio = "Invio Notifica Audio" if nome == "media_player" else "Invio Notifica"
        assert f"Altrimenti, solo con la VMC ON-Line e {invio} acceso, avvisa con una" in descrizione, nome
        assert "con la VMC OFF-Line la notifica arriva al ritorno ON-Line." in descrizione, nome
        assert descrizione.endswith(
            "Aprendo la finestra Opzioni aggiorna l'elenco senza avvisi, anche quando l'elenco cambia."
        ), nome
        # le occasioni dell'avviso, una volta sola (la VMC di nuovo ON-Line è il «ritorno ON-Line»)
        assert descrizione.count("all'avvio di Home Assistant") == 1, nome
        assert descrizione.count("con Agg. Sensori e scegliendo la voce «Aggiorna Elenco") == 1, nome
        assert "di nuovo ON-Line" not in descrizione, nome
    assert _una_riga(script["vmc_master_audio_profilo"]["description"]).endswith(
        "Non cambia il Media Player scelto; se manca e Invio Notifica Audio era spento, con la VMC"
        " ON-Line una sola notifica chiede di sceglierlo."
    )
    opzioni = [
        passo
        for ramo in _rami(_automazione())
        for passo in ramo["sequence"]
        if (passo.get("data") or {}).get("variables") == {"senza_avvisi": True}
    ]
    assert len(opzioni) == 1
    assert _una_riga(opzioni[0]["alias"]).endswith(
        "compaiono solo con la VMC ON-Line e Invio Notifica acceso (quelli del Media Player con"
        " Invio Notifica Audio acceso), all'avvio di Home Assistant, con la VMC di nuovo ON-Line,"
        " accendendo Invio Notifica (per il Media Player anche Invio Notifica Audio), con Agg."
        " Sensori e scegliendo la voce «Aggiorna Elenco…»; mai aprendo la finestra Opzioni, anche"
        " quando un elenco cambia"
    )


@pytest.mark.parametrize("expected_lingering_timers", [True])
async def test_profilo_audio_avvisa_solo_se_invio_notifica_audio_era_spento(
    hass: HomeAssistant, freezer: FrozenDateTimeFactory, ping
) -> None:
    """(a) Nessun Media Player scelto: con Invio Notifica Audio già acceso il Profilo Audio
    non crea la notifica; con Invio Notifica Audio spento la crea (VMC ON-Line)."""
    nid = ELENCHI["media_player"][1]
    await _nativa(hass, freezer)
    profilo = {"entity_id": "button.vmc_master_audio_profilo"}
    await hass.services.async_call("button", "press", profilo)
    await _lascia_girare()
    await _avanza(hass, freezer, 20)
    assert nid not in _notifiche(hass)
    await _interruttore(hass, INVIO_AUDIO, "turn_off")
    await _avanza(hass, freezer, 10)
    _togli_tutte(hass)
    await hass.services.async_call("button", "press", profilo)
    await _lascia_girare()
    await _avanza(hass, freezer, 20)
    assert nid in _notifiche(hass)


# --- Nota Entità Scelte non Disponibili della scheda: le sue 3 notifiche ---------------------
# «Non Disponibile» (entità scelta e cellulare) e «Aggiornare Manualmente…» compaiono solo con
# Invio Notifica acceso e la VMC ON-Line, come dice la scheda dalla 10.3.2

TEMPERATURA = "select.vmc_master_selected_temp_external_entity"
AGGIORNA_TEMPERATURA = "Aggiorna Elenco Entità Temperatura Esterna"
NON_DISPONIBILE = "vmc_master_entita_non_disponibile_temperatura_esterna"


async def _scegli_termometro(hass: HomeAssistant, freezer: FrozenDateTimeFactory) -> str:
    """Un termometro nuovo in Home Assistant, scelto come Temperatura Esterna (finestra Opzioni
    aperta: l'elenco lo mostra)."""
    _scelta, _nid, nuova, attributi = ELENCHI["temperatura_esterna"]
    hass.states.async_set(nuova, "20", attributi)
    await _interruttore(hass, OPZIONI, "turn_off")
    await _avanza(hass, freezer, 10)
    await _interruttore(hass, OPZIONI, "turn_on")
    await _avanza(hass, freezer, 20)
    await hass.services.async_call(
        "select", "select_option", {"entity_id": TEMPERATURA, "option": nuova}, blocking=True
    )
    await _avanza(hass, freezer, 20)
    assert hass.states.get(TEMPERATURA).state == nuova
    return nuova


async def _vmc(hass: HomeAssistant, freezer: FrozenDateTimeFactory, ping, stato: str) -> None:
    ping.return_value = stato
    await _avanza(hass, freezer, 30, 5)
    assert hass.states.get(STATUS).state == stato
    await _avanza(hass, freezer, 20)


async def _scelto_tolto_e_aggiorna_elenco(hass: HomeAssistant, freezer: FrozenDateTimeFactory) -> str:
    """Il termometro scelto viene tolto da Home Assistant, poi si sceglie «Aggiorna Elenco…»
    (dalla scelta del termometro, perché la scelta cambi davvero)."""
    nuova = await _scegli_termometro(hass, freezer)
    hass.states.async_remove(nuova)
    await _avanza(hass, freezer, 10)
    _togli_tutte(hass)
    await hass.services.async_call(
        "select", "select_option", {"entity_id": TEMPERATURA, "option": AGGIORNA_TEMPERATURA}, blocking=True
    )
    await _avanza(hass, freezer, 20)
    assert nuova not in _opzioni_di(hass, TEMPERATURA)
    assert hass.states.get(TEMPERATURA).state == AGGIORNA_TEMPERATURA
    return nuova


@pytest.mark.parametrize("expected_lingering_timers", [True])
async def test_scheda_aggiornare_manualmente_solo_con_invio_notifica_e_vmc_on_line(
    hass: HomeAssistant, freezer: FrozenDateTimeFactory, ping
) -> None:
    """«Scegliendo «Aggiorna Elenco…»…: se l'entità di prima non è più nell'elenco va scelta
    di nuovo: con [Invio Notifica] acceso e la VMC ON-Line lo ricorda la notifica «Aggiornare
    Manualmente…»» (10.3.1: «compare la notifica», senza condizioni)."""
    nid = ELENCHI["temperatura_esterna"][1]
    await _nativa(hass, freezer)
    # Invio Notifica spento, VMC ON-Line: nessuna notifica
    await _interruttore(hass, INVIO_NOTIFICA, "turn_off")
    await _avanza(hass, freezer, 10)
    await _scelto_tolto_e_aggiorna_elenco(hass, freezer)
    assert nid not in _notifiche(hass)
    # Invio Notifica acceso, VMC OFF-Line: nessuna notifica
    await _vmc(hass, freezer, ping, "OFF-Line")
    await _interruttore(hass, INVIO_NOTIFICA, "turn_on")
    await _avanza(hass, freezer, 20)
    await _scelto_tolto_e_aggiorna_elenco(hass, freezer)
    assert nid not in _notifiche(hass)
    # Invio Notifica acceso, VMC ON-Line: la notifica
    await _vmc(hass, freezer, ping, "ON-Line")
    await _scelto_tolto_e_aggiorna_elenco(hass, freezer)
    assert pn._async_get_or_create_notifications(hass)[nid]["message"] == (
        "Aggiornare Manualmente l'Entità Temperatura Esterna"
    )


@pytest.mark.parametrize("expected_lingering_timers", [True])
async def test_scheda_non_disponibile_solo_con_invio_notifica_e_vmc_on_line(
    hass: HomeAssistant, freezer: FrozenDateTimeFactory, ping
) -> None:
    """«Il cambio è segnalato da un riquadro arancione… e, con [Invio Notifica] acceso e la VMC
    ON-Line, dalla notifica «Non Disponibile»» (10.3.1: senza condizioni)."""
    await _nativa(hass, freezer)
    nuova = await _scegli_termometro(hass, freezer)
    await _interruttore(hass, INVIO_NOTIFICA, "turn_off")
    await _avanza(hass, freezer, 10)
    _togli_tutte(hass)
    # l'entità scelta non disponibile con Invio Notifica spento: nessuna notifica
    hass.states.async_set(nuova, "unavailable", ELENCHI["temperatura_esterna"][3])
    await _avanza(hass, freezer, 20)
    assert hass.states.get("sensor.vmc_master_temperatura_esterna_selezionata").state == "-100"
    assert NON_DISPONIBILE not in _notifiche(hass)
    # Invio Notifica acceso con la VMC OFF-Line: nessuna notifica
    await _vmc(hass, freezer, ping, "OFF-Line")
    await _interruttore(hass, INVIO_NOTIFICA, "turn_on")
    await _avanza(hass, freezer, 20)
    assert NON_DISPONIBILE not in _notifiche(hass)
    # la VMC di nuovo ON-Line: la notifica
    await _vmc(hass, freezer, ping, "ON-Line")
    assert NON_DISPONIBILE in _notifiche(hass)
    assert pn._async_get_or_create_notifications(hass)[NON_DISPONIBILE]["message"].startswith(
        f"Non Disponibile: {nuova}"
    )


def test_scheda_le_notifiche_della_nota_con_invio_notifica_e_vmc_on_line() -> None:
    """La Nota Entità Scelte non Disponibili della scheda nativa: ogni sua notifica con la
    condizione (Invio Notifica acceso e VMC ON-Line), nessuna frase senza."""
    scheda = (PKG.parent / "nativa" / "scheda_nativa.txt").read_text(encoding="utf-8")
    inizio = scheda.index("<strong>Nota Entità Scelte non Disponibili</strong>")
    nota = " ".join(scheda[inizio : scheda.index("</pre>", inizio)].split())
    condizione = "con [Invio Notifica] acceso e la VMC ON-Line"
    for frase in (
        f"«Sensori - Selezionati» e, {condizione}, dalla notifica «Non Disponibile»",
        f"va scelta di nuovo: {condizione} lo ricorda la notifica «Aggiornare Manualmente…»",
        f"nell'app, {condizione} compare la notifica «Non Disponibile», solo in Home Assistant",
    ):
        assert frase in nota, frase
    assert nota.count("notifica «") == 4  # le 3 qui sopra e «senza la notifica «Non Disponibile»»
    # decisione 2 del proprietario (02-12-2026): si tolgono spegnendo l'Invio
    assert nota.endswith(
        "non lo si sceglie di nuovo. Le notifiche di questa Nota si tolgono anche spegnendo"
        " [Invio Notifica]. <br>"
    )
    assert "compare la notifica «Aggiornare" not in nota
    assert "e dalla notifica «Non Disponibile»" not in nota


@pytest.mark.parametrize("expected_lingering_timers", [True])
async def test_con_la_vmc_off_line_la_notifica_arriva_al_ritorno_on_line(
    hass: HomeAssistant, freezer: FrozenDateTimeFactory, ping
) -> None:
    """(b) Accendendo Invio Notifica e Invio Notifica Audio con la VMC OFF-Line nessuna
    notifica degli elenchi; le notifiche del cellulare e del Media Player arrivano quando la
    VMC torna ON-Line."""
    await _nativa(hass, freezer)
    for invio in (INVIO_AUDIO, INVIO_NOTIFICA):
        await _interruttore(hass, invio, "turn_off")
    ping.return_value = "OFF-Line"
    await _avanza(hass, freezer, 30, 5)
    assert hass.states.get(STATUS).state == "OFF-Line"
    _togli_tutte(hass)
    for invio in (INVIO_AUDIO, INVIO_NOTIFICA):
        await _interruttore(hass, invio, "turn_on")
    await _avanza(hass, freezer, 20)
    assert not {nid for _s, nid, _n, _a in ELENCHI.values()} & _notifiche(hass)
    ping.return_value = "ON-Line"
    await _avanza(hass, freezer, 20, 5)
    assert hass.states.get(STATUS).state == "ON-Line"
    await _avanza(hass, freezer, 20)
    assert {ELENCHI["notifica_dispositivo"][1], ELENCHI["media_player"][1]} <= _notifiche(hass)


@pytest.mark.parametrize("expected_lingering_timers", [True])
async def test_scegliendo_aggiorna_elenco_avvisa_se_l_ultima_scelta_non_c_e_piu(
    hass: HomeAssistant, freezer: FrozenDateTimeFactory, ping
) -> None:
    """(b) Scegliendo la voce «Aggiorna Elenco Media Player» l'elenco si aggiorna e, se
    l'ultimo Media Player scelto non è più in Home Assistant, compare la notifica (qui «Nessun
    media player…»: non ce n'è nessuno)."""
    scelta, nid, nuova, attributi = ELENCHI["media_player"]
    select = f"select.vmc_master_{scelta}"
    await _nativa(hass, freezer)
    hass.states.async_set(nuova, "idle", attributi)
    await _interruttore(hass, OPZIONI, "turn_on")
    await _avanza(hass, freezer, 20)
    await hass.services.async_call("select", "select_option", {"entity_id": select, "option": nuova}, blocking=True)
    await _avanza(hass, freezer, 20)
    assert hass.states.get(select).state == nuova
    hass.states.async_remove(nuova)
    _togli_tutte(hass)
    await hass.services.async_call(
        "select", "select_option", {"entity_id": select, "option": "Aggiorna Elenco Media Player"}, blocking=True
    )
    await _avanza(hass, freezer, 20)
    assert nuova not in _opzioni_di(hass, select)
    assert pn._async_get_or_create_notifications(hass)[nid]["message"] == NESSUN_MEDIA_PLAYER


# --- Invio spento (decisione 2 del proprietario, 02-12-2026) --------------------------------

# le notifiche che compaiono solo con Invio Notifica acceso (classe ricavata dal package nella
# prova strutturale qui sotto) e quella che compare solo con Invio Notifica Audio acceso
DI_INVIO_NOTIFICA = [
    "vmc_master_aggiorna_entita_temperatura_esterna",
    "vmc_master_aggiorna_entita_temperatura_interna",
    "vmc_master_aggiorna_entita_umidita_esterna",
    "vmc_master_aggiorna_entita_umidita_interna",
    "vmc_master_aggiorna_entita_co2_interna",
    "vmc_master_aggiorna_entita_dispositivo_notifica",
    "vmc_master_entita_non_disponibile_temperatura_esterna",
    "vmc_master_entita_non_disponibile_temperatura_interna",
    "vmc_master_entita_non_disponibile_umidita_esterna",
    "vmc_master_entita_non_disponibile_umidita_interna",
    "vmc_master_entita_non_disponibile_co2_interna",
    "vmc_master_entita_non_disponibile_dispositivo_notifica",
]
DI_INVIO_AUDIO = ["vmc_master_aggiorna_entita_media_player"]
# notifiche senza condizioni sugli Invio: restano
SENZA_INVIO = [
    "vmc_master_verifica_filtro",
    "vmc_master_installa_vmc_esito",
    "vmc_master_clona_cancella_vmc",
    "vmc_master_clona_file_obsoleti",
]
LAMPADINA = "vmc_master_aggiorna_entita_lampadina_segnale_luminoso"


def _crea_tutte(hass: HomeAssistant, ids: list[str]) -> None:
    for nid in ids:
        pn.async_create(hass, "prova", "VMC", nid)


@pytest.mark.parametrize("expected_lingering_timers", [True])
async def test_spegnendo_gli_invio_si_tolgono_le_loro_notifiche_nativa(
    hass: HomeAssistant, freezer: FrozenDateTimeFactory, ping
) -> None:
    """Spegnendo Invio Notifica Audio si toglie la notifica del Media Player; spegnendo Invio
    Notifica le 12 che compaiono solo con Invio Notifica acceso; le altre restano (10.3.1:
    restavano tutte)."""
    await _nativa(hass, freezer)
    # le notifiche vere: Media Player e cellulare (nessuno dei due in Home Assistant)
    for invio in (INVIO_AUDIO, INVIO_NOTIFICA):
        await _interruttore(hass, invio, "turn_off")
    await _avanza(hass, freezer, 10)
    for invio in (INVIO_AUDIO, INVIO_NOTIFICA):
        await _interruttore(hass, invio, "turn_on")
    await _avanza(hass, freezer, 20)
    assert {DI_INVIO_AUDIO[0], "vmc_master_aggiorna_entita_dispositivo_notifica"} <= _notifiche(hass)
    _crea_tutte(hass, DI_INVIO_NOTIFICA + SENZA_INVIO)
    await _interruttore(hass, INVIO_AUDIO, "turn_off")
    await _avanza(hass, freezer, 10)
    assert _notifiche(hass) == set(DI_INVIO_NOTIFICA + SENZA_INVIO)
    await _interruttore(hass, INVIO_NOTIFICA, "turn_off")
    await _avanza(hass, freezer, 10)
    assert _notifiche(hass) == set(SENZA_INVIO)
    # riaccendendoli tornano le notifiche degli elenchi (la scelta manca ancora)
    for invio in (INVIO_AUDIO, INVIO_NOTIFICA):
        await _interruttore(hass, invio, "turn_on")
    await _avanza(hass, freezer, 20)
    assert {DI_INVIO_AUDIO[0], "vmc_master_aggiorna_entita_dispositivo_notifica"} <= _notifiche(hass)


@pytest.mark.parametrize("expected_lingering_timers", [True])
async def test_il_panic_button_toglie_le_notifiche_degli_invio_che_spegne(
    hass: HomeAssistant, freezer: FrozenDateTimeFactory, ping
) -> None:
    """Il Panic Button spegne Invio Notifica, Invio Notifica Audio e Invio Segnale Luminoso:
    si tolgono tutte le notifiche che compaiono solo con quegli Invio accesi (come quella della
    lampadina), restano le altre."""
    await _nativa(hass, freezer)
    await _interruttore(hass, "switch.vmc_master_segnale_luminoso", "turn_on")
    await _avanza(hass, freezer, 10)
    _crea_tutte(hass, DI_INVIO_NOTIFICA + DI_INVIO_AUDIO + SENZA_INVIO + [LAMPADINA])
    await hass.services.async_call("button", "press", {"entity_id": "button.vmc_master_bottone_panico"})
    await _lascia_girare()
    await _avanza(hass, freezer, 90, 5)
    for invio in (INVIO_AUDIO, INVIO_NOTIFICA, "switch.vmc_master_segnale_luminoso"):
        assert hass.states.get(invio).state == "off", invio
    assert _notifiche(hass) == set(SENZA_INVIO)


@pytest.mark.parametrize("expected_lingering_timers", [True])
async def test_spegnendo_gli_invio_si_tolgono_le_loro_notifiche_package(
    hass: HomeAssistant, freezer: FrozenDateTimeFactory
) -> None:
    """La stessa prova con il package YAML (Home Assistant vero)."""
    await _package(hass, freezer)
    _crea_tutte(hass, DI_INVIO_NOTIFICA + DI_INVIO_AUDIO + SENZA_INVIO)
    for invio, restano in (
        ("notifica_audio", DI_INVIO_NOTIFICA + SENZA_INVIO),
        ("notifica_status_vmc", SENZA_INVIO),
    ):
        await hass.services.async_call(
            "input_boolean", "turn_off", {"entity_id": f"input_boolean.vmc_master_{invio}"}, blocking=True
        )
        await _avanza(hass, freezer, 10, 1)
        assert _notifiche(hass) == set(restano), invio


def _condizionate(nodo: Any, condizioni: tuple[str, ...], trovate: dict[str, set[str]], modelli: dict[str, str]) -> None:
    """notification_id di ogni create sotto ``nodo`` -> testi delle condizioni (if, conditions,
    trigger template dei rami dell'automazione) che la precedono."""
    if isinstance(nodo, list):
        for v in nodo:
            _condizionate(v, condizioni, trovate, modelli)
        return
    if not isinstance(nodo, dict):
        return
    proprie = []
    for chiave in ("if", "conditions"):
        valore = nodo.get(chiave) or []
        for condizione in [valore] if isinstance(valore, str) else valore:
            if isinstance(condizione, dict):
                proprie.append(str(condizione.get("value_template", "")))
                ids = condizione.get("id") if condizione.get("condition") == "trigger" else None
                for i in [ids] if isinstance(ids, str) else ids or []:
                    proprie.append(modelli.get(i, ""))
            else:
                proprie.append(str(condizione))
    if nodo.get("action") == "persistent_notification.create":
        trovate.setdefault(str(nodo["data"]["notification_id"]), set()).update(condizioni)
    for chiave, v in nodo.items():
        # le condizioni valgono per la sequenza del ramo (then/sequence), non per l'else
        _condizionate(v, condizioni + tuple(proprie) if chiave in ("then", "sequence") else condizioni, trovate, modelli)


def _acceso(invio: str, testi: set[str]) -> bool:
    return any(
        re.search(rf"states\(\s*'input_boolean\.vmc_master_{invio}'\s*\)\s*==\s*'on'", testo) for testo in testi
    )


def test_spegnendo_gli_invio_si_toglie_tutta_la_classe() -> None:
    """Classe della decisione 2, ricavata dal package: ogni notifica che compare solo con Invio
    Notifica acceso (una condizione «Invio Notifica == on» prima della create, nello script o
    nel trigger template del ramo) si toglie spegnendo Invio Notifica; quella che compare solo
    con Invio Notifica Audio acceso spegnendo Invio Notifica Audio; nessun'altra."""
    automazione = _automazione()
    modelli = {str(t["id"]): str(t.get("value_template", "")) for t in automazione["triggers"] if "id" in t}
    trovate: dict[str, set[str]] = {}
    _condizionate(_pacchetto(), (), trovate, modelli)
    _condizionate(automazione, (), trovate, modelli)
    assert sorted(trovate) == sorted(DI_INVIO_NOTIFICA + DI_INVIO_AUDIO + SENZA_INVIO)
    assert sorted(n for n, t in trovate.items() if _acceso("notifica_status_vmc", t)) == sorted(DI_INVIO_NOTIFICA)
    assert sorted(n for n, t in trovate.items() if _acceso("notifica_audio", t)) == DI_INVIO_AUDIO
    per_id = {str(t.get("id")): t for t in automazione["triggers"]}
    tolte = {}
    for invio, nome in (("notifica_status_vmc", "Invio Notifica"), ("notifica_audio", "Invio Notifica Audio")):
        trigger_id = f"VMC Master Elenco Entità con {nome} spento"
        trigger = per_id[trigger_id]
        assert (trigger["trigger"], trigger["entity_id"], trigger["from"], trigger["to"]) == (
            "state", f"input_boolean.vmc_master_{invio}", "on", "off"
        )
        (ramo,) = [r for r in _rami(automazione) if r["conditions"][0].get("id") == [trigger_id]]
        (passo,) = ramo["sequence"]
        if "repeat" in passo:
            assert passo["repeat"]["sequence"] == [
                {"action": "persistent_notification.dismiss", "metadata": {}, "data": {"notification_id": "{{ repeat.item }}"}}
            ]
            tolte[invio] = passo["repeat"]["for_each"]
        else:
            assert passo["action"] == "persistent_notification.dismiss"
            tolte[invio] = [passo["data"]["notification_id"]]
    assert tolte == {"notifica_status_vmc": DI_INVIO_NOTIFICA, "notifica_audio": DI_INVIO_AUDIO}
