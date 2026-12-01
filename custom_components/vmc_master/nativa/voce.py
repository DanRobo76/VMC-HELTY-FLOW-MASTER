"""La voce delle Notifiche Audio (10.1): quale sintesi vocale (TTS) di Home Assistant le legge.

Fino alla 10.0 le Notifiche Audio del motore (gli script ``audio_*`` del package, tradotti in
``motore/generato_fase4``) chiamano sempre ``tts.google_translate_say`` con lingua «it»: il
servizio di Google Translate che c'è solo con ``tts: - platform: google_translate`` in
configuration.yaml. Dalla 10.1 ogni VMC ha la sua scelta, «Seleziona Voce Notifiche Audio»
(``select.vmc_‹nome›_selected_tts_engine``), fra le voci installate in Home Assistant: le
entità ``tts.*`` (Google Translate, Home Assistant Cloud...) e i servizi
``tts.<piattaforma>_say`` (le righe ``tts:`` di configuration.yaml).

- ``VoceNotifiche``: la scelta della VMC e la chiamata che ne viene. Il motore
  (``Contesto.chiama_servizio``) le passa ogni ``tts.google_translate_say``: con un servizio
  scelto la chiamata resta quella di oggi (stessi dati, stesso bersaglio, solo il nome del
  servizio scelto); con un'entità diventa ``tts.speak`` sul Media Player, con la lingua
  italiana della voce. Senza una scelta salvata la voce è quella predefinita
  (``voce_predefinita``): ``tts.google_translate_say`` se c'è (come fino alla 10.0),
  altrimenti quella predefinita di Home Assistant (Home Assistant Cloud per prima).
- ``SceltaVoceVMC``: l'entità select della scelta. L'elenco segue da solo le voci che si
  aggiungono e si tolgono; la scelta salvata resta fra le opzioni anche quando la sua voce
  manca (all'avvio l'integrazione può partire prima di tts e di Home Assistant Cloud) e si
  ripristina dopo un riavvio. Il Profilo Audio non la cambia, come il Media Player.

L'integrazione tts si importa solo quando è caricata (``_tts_caricato``): prima i suoi
requisiti potrebbero non esserci, e i servizi ``tts.*_say`` si riconoscono dal nome.
"""

from __future__ import annotations

import logging
from collections.abc import Mapping
from dataclasses import dataclass
from typing import TYPE_CHECKING, Any

from homeassistant.components.select import SelectEntity
from homeassistant.const import (
    ATTR_ENTITY_ID,
    EVENT_SERVICE_REGISTERED,
    EVENT_SERVICE_REMOVED,
)
from homeassistant.core import Event, HomeAssistant, callback
from homeassistant.helpers.event import TrackStates, async_track_state_change_filtered
from homeassistant.helpers.restore_state import ExtraStoredData, RestoreEntity

if TYPE_CHECKING:
    from homeassistant.components.tts import TextToSpeechEntity

_LOGGER = logging.getLogger(__name__)

DOMINIO_TTS = "tts"
SERVIZIO_DI_OGGI = "tts.google_translate_say"
"""Il servizio delle Notifiche Audio del package (e della 10.0): la voce di Google Translate
di configuration.yaml."""
PARLA = "speak"
"""``tts.speak``: una voce che è un'entità legge sul Media Player."""
FINE_SERVIZIO = "_say"
"""I servizi delle voci di configuration.yaml: ``tts.<piattaforma>_say``."""
OGGETTO = "selected_tts_engine"
NOME = "Seleziona Voce Notifiche Audio"
ICONA = "mdi:account-voice"


def entity_id_scelta(nome: str) -> str:
    """L'entity_id della scelta della voce della VMC ``nome``."""
    return f"select.vmc_{nome}_{OGGETTO}"


def _tts_caricato(hass: HomeAssistant) -> bool:
    return DOMINIO_TTS in hass.config.components


def servizi_delle_voci(hass: HomeAssistant) -> list[str]:
    """Le voci di configuration.yaml: i servizi ``tts.<piattaforma>_say``, in ordine."""
    return sorted(
        f"{DOMINIO_TTS}.{servizio}"
        for servizio in hass.services.async_services_for_domain(DOMINIO_TTS)
        if servizio.endswith(FINE_SERVIZIO)
    )


def voci_installate(hass: HomeAssistant) -> list[str]:
    """Le voci di Home Assistant in ordine: le entità ``tts.*`` e i servizi
    ``tts.<piattaforma>_say``."""
    return sorted(
        {*hass.states.async_entity_ids(DOMINIO_TTS), *servizi_delle_voci(hass)}
    )


def voce_predefinita(hass: HomeAssistant) -> str | None:
    """La voce senza una scelta salvata: ``tts.google_translate_say`` se c'è (come fino
    alla 10.0), altrimenti quella predefinita di Home Assistant
    (``tts.async_default_engine``: Home Assistant Cloud per prima, poi la prima entità),
    altrimenti il primo servizio ``tts.*_say``; None se non c'è nessuna voce."""
    servizi = servizi_delle_voci(hass)
    if SERVIZIO_DI_OGGI in servizi:
        return SERVIZIO_DI_OGGI
    if _tts_caricato(hass):
        from homeassistant.components.tts import async_default_engine

        # un'entità (tts.*) o, senza entità, il nome di una piattaforma di configuration.yaml
        motore = async_default_engine(hass)
        if motore is not None and motore.startswith(f"{DOMINIO_TTS}."):
            return motore
    return servizi[0] if servizi else None


def entita_della_voce(hass: HomeAssistant, voce: str) -> TextToSpeechEntity | None:
    """L'entità TTS della voce, se c'è e risponde (non un servizio di configuration.yaml)."""
    if not _tts_caricato(hass):
        return None
    from homeassistant.components.tts import TextToSpeechEntity
    from homeassistant.components.tts.helper import get_engine_instance

    motore = get_engine_instance(hass, voce)
    if isinstance(motore, TextToSpeechEntity) and motore.available:
        return motore
    return None


def _servizio_presente(hass: HomeAssistant, voce: str) -> bool:
    dominio, _, servizio = voce.partition(".")
    return (
        dominio == DOMINIO_TTS
        and servizio.endswith(FINE_SERVIZIO)
        and hass.services.has_service(dominio, servizio)
    )


def _italiana(lingua: str) -> bool:
    lingua = lingua.lower()
    return lingua == "it" or lingua[:3] in ("it-", "it_")


def lingua_italiana(motore: TextToSpeechEntity) -> str | None:
    """La lingua con cui la voce legge in italiano: la sua lingua predefinita se è italiana,
    altrimenti «it» se la ha, altrimenti la prima delle sue lingue it-* / it_* (per esempio
    «it-IT» di Home Assistant Cloud); None se non ha l'italiano."""
    predefinita = motore.default_language
    if predefinita and _italiana(predefinita):
        return predefinita
    lingue = list(motore.supported_languages or ())
    if "it" in lingue:
        return "it"
    return next((lingua for lingua in lingue if _italiana(lingua)), None)


class VoceNotifiche:
    """La voce delle Notifiche Audio di una VMC: la scelta e la chiamata che ne viene."""

    def __init__(self, hass: HomeAssistant, nome: str) -> None:
        """Senza scelta (``scelta`` None) la voce è quella predefinita."""
        self.hass = hass
        self.nome = nome
        self.scelta: str | None = None
        # gli avvisi già scritti nel registro (uno solo per caso)
        self._avvisi: set[tuple[str, ...]] = set()

    def attuale(self) -> str | None:
        """La voce scelta o, senza scelta salvata, quella predefinita."""
        return self.scelta or voce_predefinita(self.hass)

    def opzioni(self) -> list[str]:
        """Le voci installate, più quella attuale anche se adesso manca."""
        voci = set(voci_installate(self.hass))
        if (attuale := self.attuale()) is not None:
            voci.add(attuale)
        return sorted(voci)

    def _risponde(self, voce: str) -> bool:
        return (
            _servizio_presente(self.hass, voce)
            or entita_della_voce(self.hass, voce) is not None
        )

    def _avvisa(self, chiave: tuple[str, ...], messaggio: str, *argomenti: Any) -> None:
        if chiave not in self._avvisi:
            self._avvisi.add(chiave)
            _LOGGER.warning(messaggio, *argomenti)

    def _voce_che_legge(self) -> str | None:
        """La voce attuale se risponde, altrimenti la prima che risponde fra la predefinita
        e le altre installate (le Notifiche Audio non restano mute se un'altra voce
        funziona); None se nessuna risponde."""
        attuale = self.attuale()
        if attuale is None or self._risponde(attuale):
            return attuale
        candidate = [voce_predefinita(self.hass), *voci_installate(self.hass)]
        sostituta = next(
            (v for v in candidate if v is not None and v != attuale and self._risponde(v)),
            None,
        )
        if sostituta is None:
            self._avvisa(
                ("nessuna", attuale),
                "VMC %s: la voce delle Notifiche Audio %s non risponde e non c'è un'altra"
                " voce",
                self.nome,
                attuale,
            )
        else:
            self._avvisa(
                ("sostituta", attuale, sostituta),
                "VMC %s: la voce delle Notifiche Audio %s non risponde: legge %s",
                self.nome,
                attuale,
                sostituta,
            )
        return sostituta

    def chiamata(
        self, dati: Mapping[str, Any], bersaglio: Mapping[str, Any]
    ) -> tuple[str, Any, Any]:
        """La chiamata (servizio, dati, bersaglio) al posto di ``tts.google_translate_say``
        con ``dati`` (message e language «it») e ``bersaglio`` (il Media Player).

        Con un servizio ``tts.*_say``, o senza nessuna voce che risponde (stesso errore di
        oggi), dati e bersaglio restano quelli (gli stessi oggetti). Con un'entità:
        ``tts.speak`` con bersaglio l'entità, il Media Player in ``media_player_entity_id``
        e la lingua italiana della voce (senza, la sua lingua predefinita e un avviso)."""
        voce = self._voce_che_legge()
        if voce is None:
            return SERVIZIO_DI_OGGI, dati, bersaglio
        motore = entita_della_voce(self.hass, voce)
        if motore is None:
            return voce, dati, bersaglio
        nuovi: dict[str, Any] = {
            "media_player_entity_id": bersaglio.get(ATTR_ENTITY_ID),
            "message": dati.get("message"),
        }
        if (lingua := lingua_italiana(motore)) is not None:
            nuovi["language"] = lingua
        else:
            self._avvisa(
                ("lingua", voce),
                "VMC %s: la voce %s non ha l'italiano: le Notifiche Audio sono lette nella"
                " sua lingua (%s)",
                self.nome,
                voce,
                motore.default_language,
            )
        return f"{DOMINIO_TTS}.{PARLA}", nuovi, {ATTR_ENTITY_ID: voce}


@dataclass
class DatiScelta(ExtraStoredData):
    """La scelta salvata (None: nessuna, vale la voce predefinita)."""

    scelta: str | None

    def as_dict(self) -> dict[str, Any]:
        """Per l'archivio degli stati da ripristinare."""
        return {"scelta": self.scelta}


@callback
def _del_tts(dati: Mapping[str, Any]) -> bool:
    return dati.get("domain") == DOMINIO_TTS


class SceltaVoceVMC(SelectEntity, RestoreEntity):
    """«Seleziona Voce Notifiche Audio»: la voce delle Notifiche Audio della VMC.

    Le opzioni sono le voci installate (entity_id o nome del servizio, come il Media Player
    mostra gli entity_id) più quella attuale; lo stato è la voce scelta o, senza scelta
    salvata, quella predefinita."""

    _attr_should_poll = False
    _attr_name = NOME
    _attr_icon = ICONA

    def __init__(self, voce: VoceNotifiche) -> None:
        """La scelta di ``voce`` (stessa VMC, stessa forma degli entity_id delle altre)."""
        self.voce = voce
        self.entity_id = entity_id_scelta(voce.nome)
        self._attr_unique_id = f"vmc_{voce.nome}_{OGGETTO}"
        self._scritto: tuple[tuple[str, ...], str | None] | None = None

    @property
    def options(self) -> list[str]:
        """Le voci installate (più quella attuale)."""
        return self.voce.opzioni()

    @property
    def current_option(self) -> str | None:
        """La voce scelta o quella predefinita."""
        return self.voce.attuale()

    @property
    def extra_restore_state_data(self) -> DatiScelta:
        """La scelta salvata (non quella predefinita, che segue le voci installate)."""
        return DatiScelta(self.voce.scelta)

    async def async_added_to_hass(self) -> None:
        """Riprende la scelta salvata e segue le voci che si aggiungono e si tolgono."""
        await super().async_added_to_hass()
        if (dati := await self.async_get_last_extra_data()) is not None:
            scelta = dati.as_dict().get("scelta")
            if isinstance(scelta, str) and scelta.startswith(f"{DOMINIO_TTS}."):
                self.voce.scelta = scelta
        # ogni stato tts che arriva, cambia o se ne va: un'integrazione tolta lascia la sua
        # voce «non disponibile» (non la toglie), e la voce predefinita cambia lo stesso
        tts = TrackStates(all_states=False, entities=set(), domains={DOMINIO_TTS})
        self.async_on_remove(
            async_track_state_change_filtered(self.hass, tts, self._aggiorna).async_remove
        )
        for evento in (EVENT_SERVICE_REGISTERED, EVENT_SERVICE_REMOVED):
            self.async_on_remove(
                self.hass.bus.async_listen(evento, self._aggiorna, event_filter=_del_tts)
            )
        # Home Assistant scrive lo stato subito dopo
        self._scritto = self._impronta()

    def _impronta(self) -> tuple[tuple[str, ...], str | None]:
        return tuple(self.options), self.current_option

    @callback
    def _aggiorna(self, _evento: Event | None = None) -> None:
        """Una voce aggiunta, cambiata o tolta: lo stato si riscrive solo se opzioni o
        voce sono cambiate."""
        if (impronta := self._impronta()) != self._scritto:
            self._scritto = impronta
            self.async_write_ha_state()

    async def async_select_option(self, option: str) -> None:
        """La voce scelta dall'utente (Home Assistant controlla che sia fra le opzioni)."""
        self.voce.scelta = option
        self._scritto = self._impronta()
        self.async_write_ha_state()
