"""10.1: la voce delle Notifiche Audio («Seleziona Voce Notifiche Audio»).

- le opzioni sono le voci installate in Home Assistant (entità ``tts.*`` e servizi
  ``tts.<piattaforma>_say``) e si aggiornano da sole; la scelta salvata resta fra le opzioni
  anche quando la sua voce manca e si ripristina dopo un riavvio;
- senza scelta: ``tts.google_translate_say`` se c'è (come fino alla 10.0), dalla 10.2 anche
  l'entità di Google Translate, altrimenti la voce predefinita di Home Assistant (Home
  Assistant Cloud per prima);
- la chiamata del motore: con un servizio la stessa di oggi (stessi dati, bersaglio,
  contesto, attesa), con un'entità ``tts.speak`` con la lingua italiana della voce; se la voce
  scelta manca legge un'altra voce che risponde, e senza voci resta la chiamata di oggi;
- ogni VMC ha la sua scelta; la scheda ha la riga sotto il Media Player.

Le voci sono entità vere dell'integrazione tts di Home Assistant (``VoceFinta``, aggiunte
con una piattaforma di prova come quelle di Home Assistant Cloud o di Google Translate) e
``tts.speak`` gira davvero fino a ``media_player.play_media`` (servizio finto); il servizio
``tts.google_translate_say`` è finto, come nel simulatore.
"""

from __future__ import annotations

import logging
from datetime import timedelta
from pathlib import Path
from types import SimpleNamespace
from typing import Any

import pytest
import yaml
from homeassistant.const import EVENT_CALL_SERVICE
from homeassistant.core import Context, HomeAssistant, ServiceCall, State
from homeassistant.exceptions import ServiceNotFound
from homeassistant.helpers import entity_registry as er
from homeassistant.helpers import restore_state as rs
from homeassistant.helpers.entity_platform import EntityPlatform
from homeassistant.setup import async_setup_component
from homeassistant.util import dt as dt_util
from pytest_homeassistant_custom_component.common import async_capture_events

import custom_components.vmc_master  # noqa: F401  # prima delle fixture (vedi conftest)
from custom_components.vmc_master.nativa import voce as modulo_voce
from custom_components.vmc_master.nativa.voce import (
    NOME,
    SERVIZIO_DI_OGGI,
    VoceNotifiche,
    entity_id_scelta,
    lingua_italiana,
    voce_predefinita,
    voci_installate,
)
from custom_components.vmc_master.trasforma import per_vmc
from tests.nativa.passaggio.banco import aggiungi_e_avvia, senza_rete, voce

SCELTA = "select.vmc_master_selected_tts_engine"
MEDIA_PLAYER = "media_player.cucina"
GOOGLE = "tts.google_translate_en_com"
CLOUD = "tts.home_assistant_cloud"
SCHEDA = (
    Path(__file__).resolve().parents[1]
    / "custom_components/vmc_master/nativa/scheda_nativa.txt"
)


@pytest.fixture(autouse=True)
def rete_finta():
    """VMC finta, nessuna lettura del nome dalla rete (come le prove del passaggio)."""
    with senza_rete():
        yield


# la VMC nativa lascia i suoi timer (letture, motore) alla fine della prova
TIMER_RIMASTI = pytest.mark.parametrize("expected_lingering_timers", [True])


# ------------------------------------------------------------------------ voci di prova
def _classe_voce():
    from homeassistant.components.tts import TextToSpeechEntity

    class VoceFinta(TextToSpeechEntity):
        """Una voce TTS: lingua predefinita e lingue come le dichiara l'integrazione."""

        def __init__(self, entity_id: str, predefinita: str, lingue: list[str]) -> None:
            self.entity_id = entity_id
            self._attr_unique_id = entity_id
            self._attr_default_language = predefinita
            self._attr_supported_languages = lingue

        async def async_get_tts_audio(self, message, language, options):
            return "mp3", b""

    return VoceFinta


async def _tts(hass: HomeAssistant) -> None:
    """L'integrazione tts di Home Assistant (con http e ffmpeg, come in una casa)."""
    assert await async_setup_component(hass, "tts", {})
    await hass.async_block_till_done()


async def _voci(
    hass: HomeAssistant, piattaforma: str, *voci: tuple[str, str, list[str]]
) -> tuple[EntityPlatform, list[Any]]:
    """Voci TTS della piattaforma ``piattaforma`` (es. «cloud», «google_translate»)."""
    await _tts(hass)
    gestore = EntityPlatform(
        hass=hass,
        logger=logging.getLogger(__name__),
        domain="tts",
        platform_name=piattaforma,
        platform=None,
        scan_interval=timedelta(seconds=30),
        entity_namespace=None,
    )
    classe = _classe_voce()
    entita = [classe(*v) for v in voci]
    await gestore.async_add_entities(entita)
    await hass.async_block_till_done()
    return gestore, entita


def _servizio_google(
    hass: HomeAssistant, nome: str = "google_translate_say"
) -> list[ServiceCall]:
    """Il servizio delle righe ``tts: - platform: google_translate`` (finto)."""
    chiamate: list[ServiceCall] = []

    async def parla(chiamata: ServiceCall) -> None:
        chiamate.append(chiamata)

    hass.services.async_register("tts", nome, parla)
    return chiamate


def _riproduzioni(hass: HomeAssistant) -> list[ServiceCall]:
    """``media_player.play_media`` finto: quello che ``tts.speak`` chiede al Media Player."""
    chiamate: list[ServiceCall] = []

    async def riproduci(chiamata: ServiceCall) -> None:
        chiamate.append(chiamata)

    hass.services.async_register("media_player", "play_media", riproduci)
    return chiamate


async def _avvia(hass: HomeAssistant, *nomi: str):
    voci = [voce(nome, i) for i, nome in enumerate(nomi or ("master",))]
    await aggiungi_e_avvia(hass, voci)
    return [v.runtime_data.vmc for v in voci]


def _stato(hass: HomeAssistant, entity_id: str = SCELTA) -> tuple[str, list[str]]:
    stato = hass.states.get(entity_id)
    return stato.state, stato.attributes["options"]


async def _notifica(vmc, contesto: Context | None = None):
    """Una Notifica Audio come la manda il motore (passo «call service» degli script
    audio_*): ``tts.google_translate_say`` con messaggio, lingua «it» e il Media Player."""
    r = SimpleNamespace(contesto=contesto or Context())
    return await vmc.c.chiama_servizio(
        r,
        SERVIZIO_DI_OGGI,
        {"message": "Sulla VMC Master la Velocità Attuale è: Velocità 1", "language": "it"},
        {"entity_id": MEDIA_PLAYER},
    )


# ------------------------------------------------------------------------- l'entità
@TIMER_RIMASTI
async def test_entita_della_scelta(hass: HomeAssistant) -> None:
    """Una per VMC, con unique_id stabile, nome italiano, icona; senza voci è sconosciuta."""
    (vmc,) = await _avvia(hass)
    voce_registro = er.async_get(hass).async_get(SCELTA)
    assert voce_registro.unique_id == "vmc_master_selected_tts_engine"
    assert voce_registro.platform == "vmc_master"
    assert voce_registro.config_entry_id == "voce_master"
    stato = hass.states.get(SCELTA)
    assert stato.attributes["friendly_name"] == NOME == "Seleziona Voce Notifiche Audio"
    assert stato.attributes["icon"] == "mdi:account-voice"
    assert _stato(hass) == ("unknown", [])
    assert vmc.scelta_voce in vmc.entita()["select"]
    assert entity_id_scelta("sala") == "select.vmc_sala_selected_tts_engine"


@TIMER_RIMASTI
async def test_opzioni_che_si_aggiornano_da_sole(hass: HomeAssistant) -> None:
    """Servizi e entità tts che arrivano e se ne vanno cambiano opzioni e voce predefinita
    senza «Aggiorna Elenco»; un servizio di un altro dominio non riscrive lo stato."""
    await _avvia(hass)
    _servizio_google(hass)
    await hass.async_block_till_done()
    assert _stato(hass) == (SERVIZIO_DI_OGGI, [SERVIZIO_DI_OGGI])
    gestore, _ = await _voci(hass, "google_translate", (GOOGLE, "en", ["en", "it"]))
    # con il servizio di oggi la voce resta quella (come fino alla 10.0)
    assert _stato(hass) == (SERVIZIO_DI_OGGI, [GOOGLE, SERVIZIO_DI_OGGI])
    hass.services.async_remove("tts", "google_translate_say")
    await hass.async_block_till_done()
    assert _stato(hass) == (GOOGLE, [GOOGLE])
    # Home Assistant Cloud: con Google Translate la voce resta Google Translate (10.2)
    cloud, _ = await _voci(hass, "cloud", (CLOUD, "en-US", ["en-US", "it-IT"]))
    assert _stato(hass) == (GOOGLE, [GOOGLE, CLOUD])
    prima = hass.states.get(SCELTA).last_reported
    hass.services.async_register("notify", "prova", lambda chiamata: None)
    hass.states.async_set("sensor.altro", "1")
    await hass.async_block_till_done()
    assert hass.states.get(SCELTA).last_reported == prima
    # Home Assistant Cloud tolto senza cancellarlo: la sua voce resta «non disponibile»
    await cloud.async_remove_entity(CLOUD)
    await hass.async_block_till_done()
    assert hass.states.get(CLOUD).state == "unavailable"
    assert _stato(hass) == (GOOGLE, [GOOGLE, CLOUD])
    # cancellate: le voci se ne vanno dall'elenco
    er.async_get(hass).async_remove(CLOUD)
    await hass.async_block_till_done()
    assert _stato(hass) == (GOOGLE, [GOOGLE])
    er.async_get(hass).async_remove(GOOGLE)
    await hass.async_block_till_done()
    assert hass.states.get(GOOGLE) is None
    assert _stato(hass) == ("unknown", [])


@TIMER_RIMASTI
async def test_scelta_che_resta_anche_se_la_voce_manca(hass: HomeAssistant) -> None:
    """La scelta dell'utente resta voce e opzione anche quando la sua voce se ne va e
    torna; è la scelta salvata per il riavvio (non la voce predefinita)."""
    (vmc,) = await _avvia(hass)
    _servizio_google(hass)
    cloud, _ = await _voci(hass, "cloud", (CLOUD, "en-US", ["en-US", "it-IT"]))
    assert _stato(hass) == (SERVIZIO_DI_OGGI, [SERVIZIO_DI_OGGI, CLOUD])
    assert vmc.scelta_voce.extra_restore_state_data.as_dict() == {"scelta": None}
    await hass.services.async_call(
        "select", "select_option", {"entity_id": SCELTA, "option": CLOUD}, blocking=True
    )
    assert _stato(hass) == (CLOUD, [SERVIZIO_DI_OGGI, CLOUD])
    await cloud.async_remove_entity(CLOUD)
    await hass.async_block_till_done()
    assert _stato(hass) == (CLOUD, [SERVIZIO_DI_OGGI, CLOUD])
    # quello che Home Assistant salva per il riavvio
    salvati = {
        s.state.entity_id: s for s in rs.async_get(hass).async_get_stored_states()
    }
    assert salvati[SCELTA].state.state == CLOUD
    assert salvati[SCELTA].extra_data.as_dict() == {"scelta": CLOUD}


def _ricorda(hass: HomeAssistant, stato: State, extra: dict[str, Any] | None) -> None:
    """Lo stato di «prima del riavvio» nella memoria del ripristino di Home Assistant
    (nel 2026.11 per entity_id, vedi tests/nativa/test_vmc_nativa.py), con i dati in più."""
    rs.async_get(hass).last_states_by_entity_id[stato.entity_id] = rs.StoredState(
        stato,
        None if extra is None else rs.RestoredExtraData(extra),
        dt_util.utcnow(),
    )


@pytest.mark.parametrize(
    ("salvato", "attesa"),
    [
        ({"scelta": CLOUD}, CLOUD),
        ({"scelta": None}, "unknown"),
        ({"scelta": "media_player.x"}, "unknown"),
        ({}, "unknown"),
        (None, "unknown"),
    ],
)
@TIMER_RIMASTI
async def test_scelta_ripristinata_dopo_il_riavvio(
    hass: HomeAssistant, salvato: dict[str, Any] | None, attesa: str
) -> None:
    """Dopo un riavvio la scelta salvata torna subito, anche prima che tts e Home
    Assistant Cloud partano; una scelta salvata che non è una voce non conta."""
    _ricorda(hass, State(SCELTA, CLOUD), salvato)
    (vmc,) = await _avvia(hass)
    assert _stato(hass) == (attesa, [CLOUD] if attesa == CLOUD else [])
    assert vmc.voce.scelta == (CLOUD if attesa == CLOUD else None)


# -------------------------------------------------------------------- voce predefinita
@TIMER_RIMASTI
async def test_voce_predefinita(hass: HomeAssistant) -> None:
    """Nessuna voce: None. Il servizio di oggi vince su tutto; senza, l'entità di Google
    Translate (10.2); senza, la voce predefinita di Home Assistant (Cloud per prima,
    altrimenti la prima entità); senza entità il primo servizio tts.*_say."""
    assert voce_predefinita(hass) is None
    assert voci_installate(hass) == []
    _servizio_google(hass, "voicerss_say")
    assert voce_predefinita(hass) == "tts.voicerss_say"
    _servizio_google(hass, "clear_cache")  # non è una voce
    await _tts(hass)  # tts senza entità: il nome della piattaforma non è una voce
    hass.data["tts_manager"].providers["voicerss"] = object()
    assert voce_predefinita(hass) == "tts.voicerss_say"
    await _voci(hass, "cloud", (CLOUD, "en-US", ["en-US"]))
    assert voce_predefinita(hass) == CLOUD
    # 10.2: Google Translate prima della voce predefinita di Home Assistant
    await _voci(hass, "google_translate", (GOOGLE, "en", ["en"]))
    assert voce_predefinita(hass) == GOOGLE
    _servizio_google(hass)
    assert voce_predefinita(hass) == SERVIZIO_DI_OGGI
    assert voci_installate(hass) == [
        GOOGLE,
        SERVIZIO_DI_OGGI,
        CLOUD,
        "tts.voicerss_say",
    ]


# --------------------------------------------------------------------- la chiamata
@TIMER_RIMASTI
async def test_servizio_di_oggi_chiamata_identica(hass: HomeAssistant) -> None:
    """Con la voce predefinita tts.google_translate_say la Notifica Audio è la chiamata di
    oggi, identica: stesso servizio, stessi dati e bersaglio, stesso contesto, attesa."""
    (vmc,) = await _avvia(hass)
    google = _servizio_google(hass)
    await _voci(hass, "cloud", (CLOUD, "en-US", ["en-US", "it-IT"]))
    eventi = async_capture_events(hass, EVENT_CALL_SERVICE)
    contesto = Context()
    risoluzione = vmc.c.voce
    vmc.c.voce = None  # come senza la 10.1
    assert await _notifica(vmc, contesto) is None
    vmc.c.voce = risoluzione
    assert await _notifica(vmc, contesto) is None
    assert len(google) == 2 and len(eventi) == 2
    prima, dopo = google
    assert (prima.domain, prima.service, prima.data, prima.context) == (
        dopo.domain,
        dopo.service,
        dopo.data,
        dopo.context,
    )
    assert dopo.data == {
        "message": "Sulla VMC Master la Velocità Attuale è: Velocità 1",
        "language": "it",
        "entity_id": MEDIA_PLAYER,
    }
    assert dopo.context is contesto
    assert eventi[0].data == eventi[1].data
    assert eventi[0].context is eventi[1].context is contesto
    # la risoluzione rende gli stessi oggetti
    dati, bersaglio = {"message": "x", "language": "it"}, {"entity_id": MEDIA_PLAYER}
    servizio, dati2, bersaglio2 = vmc.voce.chiamata(dati, bersaglio)
    assert (servizio, dati2, bersaglio2) == (SERVIZIO_DI_OGGI, dati, bersaglio)
    assert dati2 is dati and bersaglio2 is bersaglio


@TIMER_RIMASTI
async def test_altro_servizio_scelto(hass: HomeAssistant) -> None:
    """Un altro servizio tts.*_say scelto: la stessa chiamata con quel servizio."""
    (vmc,) = await _avvia(hass)
    _servizio_google(hass)
    voicerss = _servizio_google(hass, "voicerss_say")
    await hass.async_block_till_done()
    await hass.services.async_call(
        "select",
        "select_option",
        {"entity_id": SCELTA, "option": "tts.voicerss_say"},
        blocking=True,
    )
    await _notifica(vmc)
    assert [c.data for c in voicerss] == [
        {
            "message": "Sulla VMC Master la Velocità Attuale è: Velocità 1",
            "language": "it",
            "entity_id": MEDIA_PLAYER,
        }
    ]


@pytest.mark.parametrize(
    ("predefinita", "lingue", "lingua"),
    [
        ("it-IT", ["en-US", "it-IT"], "it-IT"),  # lingua predefinita italiana
        ("it", ["it"], "it"),
        ("en", ["en", "it", "it-IT"], "it"),  # Google Translate: «it»
        ("en-US", ["en-US", "fr-FR", "it-IT"], "it-IT"),  # Home Assistant Cloud
        ("en_GB", ["en_GB", "IT_it"], "IT_it"),
        ("en", ["en", "de", "ita"], None),  # senza italiano: la lingua della voce
    ],
)
@TIMER_RIMASTI
async def test_entita_scelta_tts_speak(
    hass: HomeAssistant,
    caplog: pytest.LogCaptureFixture,
    predefinita: str,
    lingue: list[str],
    lingua: str | None,
) -> None:
    """Un'entità scelta: tts.speak sul Media Player con la lingua italiana della voce;
    Home Assistant la accetta e la passa al Media Player. Senza italiano: nessuna lingua
    (quella della voce) e un avviso, una volta sola."""
    (vmc,) = await _avvia(hass)
    _servizio_google(hass)
    await _voci(hass, "cloud", (CLOUD, predefinita, lingue))
    riproduzioni = _riproduzioni(hass)
    eventi = async_capture_events(hass, EVENT_CALL_SERVICE)
    await hass.services.async_call(
        "select", "select_option", {"entity_id": SCELTA, "option": CLOUD}, blocking=True
    )
    contesto = Context()
    await _notifica(vmc, contesto)
    await _notifica(vmc, contesto)
    parla = [e for e in eventi if e.data["service"] == "speak"]
    assert len(parla) == 2
    attesi = {
        "media_player_entity_id": MEDIA_PLAYER,
        "message": "Sulla VMC Master la Velocità Attuale è: Velocità 1",
        "entity_id": CLOUD,
    }
    if lingua is not None:
        attesi["language"] = lingua
    assert parla[0].data == {"domain": "tts", "service": "speak", "service_data": attesi}
    assert parla[0].context is contesto
    assert len(riproduzioni) == 2
    contenuto = riproduzioni[0].data["media_content_id"]
    assert contenuto.startswith(f"media-source://tts/{CLOUD}?message=Sulla")
    if lingua is None:
        assert "language=" not in contenuto  # la lingua predefinita della voce
    else:
        assert f"language={lingua}" in contenuto
    assert riproduzioni[0].data["entity_id"] == [MEDIA_PLAYER]
    avvisi = [r for r in caplog.records if "non ha l'italiano" in r.getMessage()]
    assert len(avvisi) == (1 if lingua is None else 0)


@TIMER_RIMASTI
async def test_voce_che_manca_ripiego(
    hass: HomeAssistant, caplog: pytest.LogCaptureFixture
) -> None:
    """La voce scelta non risponde (tolta o non disponibile): legge la voce predefinita
    o un'altra che risponde, con un avviso; senza nessuna voce resta la chiamata di oggi,
    con lo stesso errore di oggi."""
    (vmc,) = await _avvia(hass)
    google = _servizio_google(hass)
    cloud, (voce_cloud,) = await _voci(hass, "cloud", (CLOUD, "en-US", ["en-US", "it-IT"]))
    gestore, (voce_google,) = await _voci(
        hass, "google_translate", (GOOGLE, "en", ["en", "it"])
    )
    riproduzioni = _riproduzioni(hass)
    await hass.services.async_call(
        "select", "select_option", {"entity_id": SCELTA, "option": CLOUD}, blocking=True
    )
    # Cloud non disponibile: la voce predefinita (il servizio di oggi)
    voce_cloud._attr_available = False
    voce_cloud.async_write_ha_state()
    await _notifica(vmc)
    await _notifica(vmc)
    assert len(google) == 2 and riproduzioni == []
    avvisi = [r.getMessage() for r in caplog.records if "non risponde" in r.getMessage()]
    assert avvisi == [
        "VMC master: la voce delle Notifiche Audio tts.home_assistant_cloud non risponde:"
        " legge tts.google_translate_say"
    ]
    # senza il servizio di oggi: un'altra voce che risponde
    hass.services.async_remove("tts", "google_translate_say")
    await _notifica(vmc)
    assert len(google) == 2
    assert riproduzioni[-1].data["media_content_id"].startswith(
        f"media-source://tts/{GOOGLE}?"
    )
    # nessuna voce che risponde: la chiamata di oggi, con l'errore di oggi
    voce_google._attr_available = False
    voce_google.async_write_ha_state()
    with pytest.raises(ServiceNotFound):
        await _notifica(vmc)
    assert _stato(hass)[0] == CLOUD  # la scelta resta
    # di nuovo disponibile: legge Cloud
    voce_cloud._attr_available = True
    voce_cloud.async_write_ha_state()
    await _notifica(vmc)
    assert riproduzioni[-1].data["media_content_id"].startswith(
        f"media-source://tts/{CLOUD}?"
    )
    assert any("non c'è un'altra voce" in r.getMessage() for r in caplog.records)


@TIMER_RIMASTI
async def test_senza_voci_chiamata_di_oggi(hass: HomeAssistant) -> None:
    """Nessuna voce installata: la chiamata di oggi (stesso errore di oggi)."""
    (vmc,) = await _avvia(hass)
    with pytest.raises(ServiceNotFound):
        await _notifica(vmc)
    assert VoceNotifiche(hass, "x").chiamata({"message": "m"}, {}) == (
        SERVIZIO_DI_OGGI,
        {"message": "m"},
        {},
    )


@TIMER_RIMASTI
async def test_ogni_vmc_la_sua_voce(hass: HomeAssistant) -> None:
    """Due VMC: ognuna la sua scelta e la sua chiamata."""
    master, nord = await _avvia(hass, "master", "nord")
    google = _servizio_google(hass)
    await _voci(hass, "cloud", (CLOUD, "en-US", ["en-US", "it-IT"]))
    riproduzioni = _riproduzioni(hass)
    await hass.services.async_call(
        "select",
        "select_option",
        {"entity_id": "select.vmc_nord_selected_tts_engine", "option": CLOUD},
        blocking=True,
    )
    assert _stato(hass)[0] == SERVIZIO_DI_OGGI
    assert _stato(hass, "select.vmc_nord_selected_tts_engine")[0] == CLOUD
    await _notifica(master)
    await _notifica(nord)
    assert len(google) == 1 and len(riproduzioni) == 1
    assert master.voce is not nord.voce and master.c.voce is master.voce
    assert nord.c.voce is nord.voce


def test_lingua_italiana() -> None:
    """La regola della lingua, anche con lingue mancanti."""
    voce_senza = SimpleNamespace(default_language=None, supported_languages=None)
    assert lingua_italiana(voce_senza) is None
    assert modulo_voce._italiana("IT-it") and not modulo_voce._italiana("ita")


# ------------------------------------------------------------------------- la scheda
def _audio(scheda: Any) -> list[Any]:
    if isinstance(scheda, dict):
        if scheda.get("title") == "Opzioni - Audio":
            return [scheda]
        return [x for v in scheda.values() for x in _audio(v)]
    if isinstance(scheda, list):
        return [x for v in scheda for x in _audio(v)]
    return []


@pytest.mark.parametrize("nome", ["master", "sala"])
def test_riga_nella_scheda(nome: str) -> None:
    """Nel pannello «Opzioni - Audio» la riga della voce viene subito dopo il Media
    Player, con l'ultimo aggiornamento (anche per un'altra VMC)."""
    testo = SCHEDA.read_text(encoding="utf-8")
    scheda = yaml.safe_load(per_vmc(testo, nome, "192.168.1.161"))
    (audio,) = _audio(scheda)
    righe = [r.get("entity") for r in audio["entities"]]
    media = righe.index(f"select.vmc_{nome}_selected_media_player_entity")
    assert audio["entities"][media + 1] == {
        "entity": f"select.vmc_{nome}_selected_tts_engine",
        "secondary_info": "last-updated",
    }
    # la riga e (10.3.12) la voce dell'elenco di «Pulisci cronologia Entità»
    assert testo.count("select.vmc_master_selected_tts_engine") == 2
