"""10.2: il nome della voce delle Notifiche Audio («Seleziona Nome Voce») e il Profilo Audio.

- «Seleziona Nome Voce» (``select.vmc_‹nome›_selected_tts_voice``): «Predefinita» e i nomi
  italiani della voce scelta (``async_get_supported_voices`` della sua lingua italiana,
  come Elsa, Diego... di Home Assistant Cloud); due nomi uguali si distinguono con il
  codice; ogni voce ricorda il suo nome, salvato per il riavvio; con «Predefinita» la
  chiamata è quella della 10.1, con un nome ``tts.speak`` ha ``options: {voice: codice}``;
  un nome che la voce non ha più: legge con il suo nome predefinito e un avviso;
- il Profilo Audio (pulsante o script del motore, anche dentro il Profilo
  Inizializzazione) rimette Google Translate (``tts.google_translate_say`` o la sua
  entità, quella italiana per prima) con il nome «Predefinita»; senza Google Translate la
  voce predefinita di Home Assistant.

Le voci sono entità vere dell'integrazione tts (come in tests/test_v101_voce_notifiche.py)
e ``tts.speak`` gira davvero fino a ``media_player.play_media`` (servizio finto).
"""

from __future__ import annotations

import json
import logging
from datetime import timedelta
from typing import Any
from urllib.parse import parse_qs, urlsplit

import pytest
import yaml
from homeassistant.const import EVENT_CALL_SERVICE
from homeassistant.core import Context, HomeAssistant, State
from homeassistant.helpers import entity_registry as er
from homeassistant.helpers import restore_state as rs
from homeassistant.helpers.entity_platform import EntityPlatform
from homeassistant.setup import async_setup_component
from pytest_homeassistant_custom_component.common import async_capture_events

import custom_components.vmc_master  # noqa: F401  # prima delle fixture (vedi conftest)
from custom_components.vmc_master.nativa.voce import (
    NOME_DEL_NOME,
    PREDEFINITA,
    SERVIZIO_DI_OGGI,
    VoceNotifiche,
    entity_id_nome,
    etichette,
    voce_google,
)
from custom_components.vmc_master.trasforma import per_vmc
from tests.test_v101_voce_notifiche import (
    CLOUD,
    GOOGLE,
    SCELTA,
    SCHEDA,
    TIMER_RIMASTI,
    _audio,
    _avvia,
    _notifica,
    _ricorda,
    _riproduzioni,
    _servizio_google,
    _stato,
    _tts,
    rete_finta,  # noqa: F401  # la fixture automatica (VMC finta, nessuna rete)
)

NOME_VOCE = "select.vmc_master_selected_tts_voice"
PROFILO = "button.vmc_master_audio_profilo"
GOOGLE_IT = "tts.google_translate_it_com"


def _voce(voice_id: str, nome: str):
    from homeassistant.components.tts import Voice

    return Voice(voice_id, nome)


def _classe_voce():
    from homeassistant.components.tts import TextToSpeechEntity

    class VoceConNomi(TextToSpeechEntity):
        """Una voce TTS con i nomi per lingua, come Home Assistant Cloud."""

        def __init__(
            self,
            entity_id: str,
            predefinita: str,
            lingue: list[str],
            nomi: dict[str, list[Any]] | None = None,
        ) -> None:
            self.entity_id = entity_id
            self._attr_unique_id = entity_id
            self._attr_default_language = predefinita
            self._attr_supported_languages = lingue
            self._attr_supported_options = ["voice"]
            self.nomi = nomi or {}

        def async_get_supported_voices(self, language: str) -> list[Any] | None:
            return self.nomi.get(language)

        async def async_get_tts_audio(self, message, language, options):
            return "mp3", b""

    return VoceConNomi


async def _voci(hass: HomeAssistant, piattaforma: str, *voci: tuple) -> list[Any]:
    """Voci TTS con i loro nomi, della piattaforma ``piattaforma``."""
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
    return entita


def _nomi_cloud() -> dict[str, list[Any]]:
    """I nomi di Home Assistant Cloud: italiani (con due uguali e uno «Predefinita») e
    inglesi."""
    return {
        "it-IT": [
            _voce("ElsaNeural", "Elsa"),
            _voce("DiegoNeural", "Diego"),
            _voce("DiegoNeural||cheerful", "Diego"),
            _voce("Strano", PREDEFINITA),
        ],
        "en-US": [_voce("JennyNeural", "Jenny")],
    }


async def _scegli(hass: HomeAssistant, entity_id: str, opzione: str) -> None:
    await hass.services.async_call(
        "select",
        "select_option",
        {"entity_id": entity_id, "option": opzione},
        blocking=True,
    )


def _opzioni_tts(riproduzione) -> dict[str, Any] | None:
    """Le opzioni che tts.speak passa al Media Player (``tts_options`` dell'indirizzo)."""
    contenuto = urlsplit(riproduzione.data["media_content_id"])
    opzioni = parse_qs(contenuto.query).get("tts_options")
    return None if opzioni is None else json.loads(opzioni[0])


def _parla(eventi) -> list[dict[str, Any]]:
    return [e.data["service_data"] for e in eventi if e.data["service"] == "speak"]


# ------------------------------------------------------------------------- l'entità
@TIMER_RIMASTI
async def test_entita_del_nome(hass: HomeAssistant) -> None:
    """Una per VMC, con unique_id stabile, nome italiano e icona; senza voci solo
    «Predefinita»."""
    await _avvia(hass, "master", "nord")
    for nome in ("master", "nord"):
        stato = hass.states.get(entity_id_nome(nome))
        assert stato.state == PREDEFINITA
        assert stato.attributes["options"] == [PREDEFINITA]
        assert stato.attributes["friendly_name"] == NOME_DEL_NOME
        assert stato.attributes["icon"] == "mdi:account-tie-voice"
        voce = er.async_get(hass).async_get(entity_id_nome(nome))
        assert voce.unique_id == f"vmc_{nome}_selected_tts_voice"
    # «Predefinita» senza nessuna voce: niente da ricordare
    await _scegli(hass, NOME_VOCE, PREDEFINITA)
    assert hass.states.get(NOME_VOCE).state == PREDEFINITA


def test_etichette() -> None:
    """Il nome; con il codice se due nomi sono uguali; «Predefinita» non c'è."""
    assert etichette(_nomi_cloud()["it-IT"]) == {
        "Elsa": "ElsaNeural",
        "Diego (DiegoNeural)": "DiegoNeural",
        "Diego (DiegoNeural||cheerful)": "DiegoNeural||cheerful",
    }
    assert etichette([]) == {}


# ------------------------------------------------------------------ nomi e chiamata
@TIMER_RIMASTI
async def test_nomi_della_voce_e_chiamata(
    hass: HomeAssistant, caplog: pytest.LogCaptureFixture
) -> None:
    """I nomi italiani della voce scelta; con un nome tts.speak ha l'opzione «voice» e
    Home Assistant la passa al Media Player; con «Predefinita» la chiamata della 10.1."""
    (vmc,) = await _avvia(hass)
    _servizio_google(hass)
    (cloud,) = await _voci(hass, "cloud", (CLOUD, "en-US", ["en-US", "it-IT"], _nomi_cloud()))
    riproduzioni = _riproduzioni(hass)
    eventi = async_capture_events(hass, EVENT_CALL_SERVICE)
    # la voce di oggi (un servizio) ha un solo nome
    assert _stato(hass, NOME_VOCE) == (PREDEFINITA, [PREDEFINITA])
    await _scegli(hass, SCELTA, CLOUD)
    await hass.async_block_till_done()
    opzioni = [PREDEFINITA, "Elsa", "Diego (DiegoNeural)", "Diego (DiegoNeural||cheerful)"]
    assert _stato(hass, NOME_VOCE) == (PREDEFINITA, opzioni)
    await _notifica(vmc)
    await _scegli(hass, NOME_VOCE, "Elsa")
    assert _stato(hass, NOME_VOCE) == ("Elsa", opzioni)
    await _notifica(vmc)
    await _scegli(hass, NOME_VOCE, "Diego (DiegoNeural||cheerful)")
    await _notifica(vmc)
    parla = _parla(eventi)
    assert "options" not in parla[0]
    assert parla[1]["options"] == {"voice": "ElsaNeural"}
    assert parla[1]["language"] == "it-IT"
    assert parla[2]["options"] == {"voice": "DiegoNeural||cheerful"}
    assert len(riproduzioni) == 3
    assert _opzioni_tts(riproduzioni[0]) is None
    assert _opzioni_tts(riproduzioni[1]) == {"voice": "ElsaNeural"}
    # la voce non ha più il nome scelto: legge con il suo nome predefinito, un avviso
    cloud.nomi = {"it-IT": [_voce("ElsaNeural", "Elsa")]}
    await _notifica(vmc)
    await _notifica(vmc)
    parla = _parla(eventi)
    assert "options" not in parla[3] and "options" not in parla[4]
    avvisi = [r for r in caplog.records if "non ha più il nome" in r.getMessage()]
    assert len(avvisi) == 1
    # il nome scelto resta fra le opzioni (la voce può tornare ad averlo)
    assert vmc.voce.opzioni_nome() == [
        PREDEFINITA,
        "Elsa",
        "Diego (DiegoNeural||cheerful)",
    ]
    vmc.voce.scegli_nome("Diego (DiegoNeural||cheerful)")
    assert vmc.voce.nomi[CLOUD] == (
        "DiegoNeural||cheerful",
        "Diego (DiegoNeural||cheerful)",
    )
    await _scegli(hass, NOME_VOCE, PREDEFINITA)
    assert vmc.voce.nomi == {}
    await _notifica(vmc)
    assert "options" not in _parla(eventi)[5]


@TIMER_RIMASTI
async def test_ogni_voce_ricorda_il_suo_nome(hass: HomeAssistant) -> None:
    """Il nome scelto per una voce resta suo: cambiando voce l'elenco segue la voce
    scelta, tornando alla prima torna il suo nome; un'altra VMC ha i suoi nomi."""
    (master, nord) = await _avvia(hass, "master", "nord")
    await _voci(
        hass,
        "cloud",
        (CLOUD, "it-IT", ["it-IT"], _nomi_cloud()),
        ("tts.piper", "it_IT", ["it_IT"], {"it_IT": [_voce("paola", "Paola")]}),
    )
    await _scegli(hass, SCELTA, CLOUD)
    await _scegli(hass, NOME_VOCE, "Elsa")
    await _scegli(hass, SCELTA, "tts.piper")
    await hass.async_block_till_done()
    assert _stato(hass, NOME_VOCE) == (PREDEFINITA, [PREDEFINITA, "Paola"])
    await _scegli(hass, NOME_VOCE, "Paola")
    await _scegli(hass, SCELTA, CLOUD)
    await hass.async_block_till_done()
    assert _stato(hass, NOME_VOCE)[0] == "Elsa"
    assert master.voce.nomi == {
        CLOUD: ("ElsaNeural", "Elsa"),
        "tts.piper": ("paola", "Paola"),
    }
    assert nord.voce.nomi == {}
    # quello che Home Assistant salva per il riavvio
    salvati = {
        s.state.entity_id: s for s in rs.async_get(hass).async_get_stored_states()
    }
    assert salvati[NOME_VOCE].state.state == "Elsa"
    assert salvati[NOME_VOCE].extra_data.as_dict() == {
        "nomi": {CLOUD: ["ElsaNeural", "Elsa"], "tts.piper": ["paola", "Paola"]}
    }


@pytest.mark.parametrize(
    ("salvato", "attesi"),
    [
        (
            {
                "nomi": {
                    CLOUD: ["ElsaNeural", "Elsa"],
                    "media_player.x": ["a", "b"],
                    "tts.uno": ["a"],
                    "tts.due": ["", "b"],
                    "tts.tre": ["a", PREDEFINITA],
                    "tts.quattro": "ab",
                    "tts.cinque": [1, "b"],
                }
            },
            {CLOUD: ("ElsaNeural", "Elsa")},
        ),
        ({"nomi": ["x"]}, {}),
        ({}, {}),
        (None, {}),
    ],
)
@TIMER_RIMASTI
async def test_nomi_ripristinati_dopo_il_riavvio(
    hass: HomeAssistant, salvato: dict[str, Any] | None, attesi: dict[str, Any]
) -> None:
    """Dopo un riavvio i nomi salvati tornano subito, anche prima della voce (il nome resta
    fra le opzioni); quelli che non sono validi non contano."""
    _ricorda(hass, State(SCELTA, CLOUD), {"scelta": CLOUD})
    _ricorda(hass, State(NOME_VOCE, "Elsa"), salvato)
    (vmc,) = await _avvia(hass)
    assert vmc.voce.nomi == attesi
    if attesi:
        assert _stato(hass, NOME_VOCE) == ("Elsa", [PREDEFINITA, "Elsa"])
        # la voce arriva dopo: il nome è fra i suoi
        await _voci(hass, "cloud", (CLOUD, "it-IT", ["it-IT"], _nomi_cloud()))
        assert _stato(hass, NOME_VOCE) == (
            "Elsa",
            [PREDEFINITA, "Elsa", "Diego (DiegoNeural)", "Diego (DiegoNeural||cheerful)"],
        )
    else:
        assert _stato(hass, NOME_VOCE) == (PREDEFINITA, [PREDEFINITA])


@TIMER_RIMASTI
async def test_nome_riscritto_solo_se_cambia(hass: HomeAssistant) -> None:
    """Lo stato del nome si riscrive solo se opzioni o nome cambiano (non per una voce
    che non c'entra)."""
    await _avvia(hass)
    await _voci(hass, "cloud", (CLOUD, "it-IT", ["it-IT"], _nomi_cloud()))
    await _scegli(hass, SCELTA, CLOUD)
    await hass.async_block_till_done()
    prima = hass.states.get(NOME_VOCE).last_reported
    hass.services.async_register("tts", "voicerss_say", lambda chiamata: None)
    await hass.async_block_till_done()
    assert hass.states.get(NOME_VOCE).last_reported == prima


# -------------------------------------------------------------- Google Translate
@TIMER_RIMASTI
async def test_voce_google(hass: HomeAssistant) -> None:
    """Google Translate: il servizio di oggi; senza, la sua entità italiana per prima,
    altrimenti la prima (anche non disponibile); le voci di altre integrazioni e gli stati
    tts senza registro non contano."""
    assert voce_google(hass) is None
    await _tts(hass)
    hass.states.async_set("tts.google_translate_finta", "unknown")  # senza registro
    await _voci(hass, "cloud", (CLOUD, "it-IT", ["it-IT"]))
    assert voce_google(hass) is None
    (inglese, italiana) = await _voci(
        hass,
        "google_translate",
        (GOOGLE, "en", ["en", "it"]),
        (GOOGLE_IT, "it", ["en", "it"]),
    )
    assert voce_google(hass) == GOOGLE_IT
    italiana._attr_available = False
    italiana.async_write_ha_state()
    assert voce_google(hass) == GOOGLE
    inglese._attr_default_language = None
    assert voce_google(hass) == GOOGLE
    _servizio_google(hass)
    assert voce_google(hass) == SERVIZIO_DI_OGGI


# ------------------------------------------------------------------ il Profilo Audio
async def _servizi_di_home_assistant(hass: HomeAssistant) -> None:
    """I servizi «homeassistant.*», come in una casa: dalla 10.3.1 il Profilo Audio accende
    Invio Notifica Audio e l'automazione riesegue lo script dell'elenco dei Media Player,
    che finisce con ``homeassistant.update_entity``."""
    assert await async_setup_component(hass, "homeassistant", {})


@pytest.mark.parametrize(
    ("google", "attesa"),
    [("servizio", SERVIZIO_DI_OGGI), ("entita", GOOGLE), (None, CLOUD)],
)
@TIMER_RIMASTI
async def test_profilo_audio_rimette_google(
    hass: HomeAssistant, google: str | None, attesa: str
) -> None:
    """Il pulsante Profilo Audio rimette Google Translate con il nome «Predefinita»; senza
    Google Translate la voce predefinita di Home Assistant (nessuna scelta salvata)."""
    await _servizi_di_home_assistant(hass)
    (vmc,) = await _avvia(hass)
    await _voci(
        hass,
        "cloud",
        (CLOUD, "it-IT", ["it-IT"], _nomi_cloud()),
        ("tts.piper", "it_IT", ["it_IT"], {"it_IT": [_voce("paola", "Paola")]}),
    )
    if google == "servizio":
        _servizio_google(hass)
    elif google == "entita":
        await _voci(hass, "google_translate", (GOOGLE, "en", ["en", "it"]))
    await _scegli(hass, SCELTA, "tts.piper")
    await _scegli(hass, NOME_VOCE, "Paola")
    if google is None:
        await _scegli(hass, SCELTA, CLOUD)
        await _scegli(hass, NOME_VOCE, "Elsa")
    await hass.services.async_call("button", "press", {"entity_id": PROFILO}, blocking=True)
    await hass.async_block_till_done()
    assert _stato(hass)[0] == attesa
    assert hass.states.get(NOME_VOCE).state == PREDEFINITA
    assert vmc.voce.scelta == (None if google is None else attesa)
    # il nome delle altre voci resta (solo quello della voce del Profilo torna «Predefinita»)
    assert vmc.voce.nomi == {"tts.piper": ("paola", "Paola")}
    # il resto del Profilo Audio (gli altri passi dello script) c'è ancora
    assert hass.states.get("number.vmc_master_audio_volume").state == "0.3"


@TIMER_RIMASTI
async def test_profilo_audio_dal_motore(hass: HomeAssistant) -> None:
    """Lo script del Profilo Audio chiamato dal motore (come fa il Profilo
    Inizializzazione) rimette la voce anche lui; il nome si riscrive anche se la voce
    resta la stessa."""
    await _servizi_di_home_assistant(hass)
    (vmc,) = await _avvia(hass)
    await _voci(
        hass, "google_translate", (GOOGLE, "it", ["it"], {"it": [_voce("it", "Gina")]})
    )
    await _scegli(hass, NOME_VOCE, "Gina")
    assert _stato(hass) == (GOOGLE, [GOOGLE])
    assert hass.states.get(NOME_VOCE).state == "Gina"
    profilo = vmc.c.interni.script["vmc_master_audio_profilo"]
    assert profilo.alla_partenza == vmc.voce.profilo_audio
    await vmc.c.interni.chiama("vmc_master_audio_profilo", {}, {}, Context())
    await hass.async_block_till_done()
    assert hass.states.get(NOME_VOCE).state == PREDEFINITA
    assert vmc.voce.scelta == GOOGLE


def test_ascolta_e_stacca(hass: HomeAssistant) -> None:
    """Chi ascolta la voce si stacca con la funzione che riceve."""
    voce = VoceNotifiche(hass, "master")
    chiamate: list[int] = []
    stacca = voce.ascolta(lambda: chiamate.append(1))
    voce.profilo_audio()
    stacca()
    voce.profilo_audio()
    assert chiamate == [1]
    assert voce.scelta is None


# ------------------------------------------------------------------------- la scheda
def test_riga_del_nome_nella_scheda() -> None:
    """Nel pannello «Opzioni - Audio» la riga del nome viene subito dopo quella della
    voce, una volta sola."""
    testo = SCHEDA.read_text(encoding="utf-8")
    scheda = yaml.safe_load(per_vmc(testo, "sala", "192.168.1.161"))
    (audio,) = _audio(scheda)
    righe = [r.get("entity") for r in audio["entities"]]
    voce = righe.index("select.vmc_sala_selected_tts_engine")
    assert audio["entities"][voce + 1] == {
        "entity": "select.vmc_sala_selected_tts_voice",
        "secondary_info": "last-updated",
    }
    # la riga e (10.3.12) la voce dell'elenco di «Pulisci cronologia Entità»
    assert testo.count("select.vmc_master_selected_tts_voice") == 2
