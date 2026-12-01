"""10.3.1: torna la notifica del Media Player (Audio), uguale a quella del Dispositivo di
Notifica (richiesta del proprietario: «uguale ma deve uscire solo 1 volta!»).

Con la VMC ON-Line, [Invio Notifica Audio] acceso e nessun Media Player scelto compare una
sola notifica, sempre con lo stesso id (``vmc_master_aggiorna_entita_media_player``: la
successiva sovrascrive la precedente, mai due notifiche): «Aggiornare Manualmente l'Entità
Media Player» se in Home Assistant c'è almeno un media player, altrimenti il testo «Nessun
media player in Home Assistant: …». Con [Invio Notifica Audio] spento nessuna notifica;
aprendo la finestra Opzioni l'elenco si aggiorna senza avvisi; la notifica torna accendendo
[Invio Notifica Audio] e con la VMC di nuovo ON-Line; sparisce scegliendo un Media Player
e (10.3.2, decisione 2) spegnendo [Invio Notifica Audio]. Esce una volta sola: ogni comparsa
è un solo «added» delle notifiche persistenti di Home Assistant (riscritta con la notifica
ancora presente, un solo «updated» dello stesso id).

VMC nativa vera (motore tradotto dal package, script interni, automazione in coda), VMC finta
che non risponde alle letture, ping finto che si può mettere OFF-Line e di nuovo ON-Line.
"""

from __future__ import annotations

import asyncio
from datetime import timedelta
from unittest.mock import AsyncMock, patch

import pytest
from freezegun.api import FrozenDateTimeFactory
from homeassistant.components import persistent_notification as pn
from homeassistant.core import HomeAssistant, callback
from homeassistant.setup import async_setup_component
from pytest_homeassistant_custom_component.common import async_fire_time_changed

import custom_components.vmc_master  # noqa: F401  # prima delle fixture (vedi conftest)
from custom_components.vmc_master.nativa.letture import LetturaPing
from tests.nativa.passaggio.banco import ClientFinto, aggiungi_e_avvia, senza_rete, voce

ID_NOTIFICA = "vmc_master_aggiorna_entita_media_player"
DA_SCEGLIERE = "Aggiornare Manualmente l'Entità Media Player"
NESSUNO = (
    "Nessun media player in Home Assistant: aggiungere il media player (per esempio un"
    " altoparlante smart) a Home Assistant e poi sceglierlo nella finestra «Opzioni - Audio»,"
    " «Seleziona Media Player»"
)
INVIO_AUDIO = "switch.vmc_master_notifica_audio"
INVIO_CELLULARE = "switch.vmc_master_notifica_status_vmc"
OPZIONI = "switch.vmc_master_opzioni_offset_sensori"
SCELTA = "select.vmc_master_selected_media_player_entity"
AGGIORNA_ELENCO = "Aggiorna Elenco Media Player"
STATUS = "sensor.vmc_master_status_ip_interfaccia"
NOME_STATUS = "sensor.vmc_master_nome_status"
ALTOPARLANTE = "media_player.altoparlante"


@pytest.fixture
def ping():
    """VMC finta e ping finto: ON-Line finché la prova non lo cambia."""
    ClientFinto.istanze.clear()
    lettura = AsyncMock(return_value="ON-Line")
    with senza_rete(), patch.object(LetturaPing, "_async_update_data", lettura):
        yield lettura


def _notifiche(hass: HomeAssistant) -> dict:
    return pn._async_get_or_create_notifications(hass)


def _del_media_player(hass: HomeAssistant) -> list[dict]:
    """Le notifiche del Media Player: con quell'id o con uno dei suoi due testi."""
    return [
        n
        for i, n in _notifiche(hass).items()
        if i == ID_NOTIFICA
        or "media_player" in i
        or n["message"] in (DA_SCEGLIERE, NESSUNO)
    ]


def _registro(hass: HomeAssistant) -> list[tuple[str, str]]:
    """Ogni volta che una notifica del Media Player compare (``added``), si riscrive
    (``updated``) o si toglie (``removed``): (tipo, notification_id)."""
    eventi: list[tuple[str, str]] = []

    @callback  # subito, nel ciclo degli eventi (senza, il dispatcher la manda a un thread)
    def annota(tipo: pn.UpdateType, notifiche: dict) -> None:
        eventi.extend(
            (str(tipo), i)
            for i, n in notifiche.items()
            if i == ID_NOTIFICA
            or "media_player" in i
            or n.get("message") in (DA_SCEGLIERE, NESSUNO)
        )

    pn.async_register_callback(hass, annota)
    return eventi


def _togli_tutte(hass: HomeAssistant) -> None:
    for avviso in list(_notifiche(hass)):
        pn.async_dismiss(hass, avviso)


async def _lascia_girare() -> None:
    """Lascia girare il ciclo degli eventi senza aspettare gli script fermi nelle loro
    pause (con l'orologio fermo non finiscono)."""
    for _ in range(200):
        await asyncio.sleep(0)


async def _avanza(
    hass: HomeAssistant, freezer: FrozenDateTimeFactory, secondi: int, passo: int = 2
) -> None:
    """Avanza di ``secondi`` a passi di ``passo`` (le pause degli script, 2 s e 3 s)."""
    for _ in range(0, secondi, passo):
        freezer.tick(timedelta(seconds=passo))
        async_fire_time_changed(hass)
        await _lascia_girare()


async def _interruttore(hass: HomeAssistant, entity_id: str, servizio: str) -> None:
    await hass.services.async_call("switch", servizio, {"entity_id": entity_id})
    await _lascia_girare()


async def _riaccendi(
    hass: HomeAssistant, freezer: FrozenDateTimeFactory, entity_id: str
) -> None:
    """Spento e poi acceso (off -> on), poi il tempo degli script (2 s + 3 s)."""
    await _interruttore(hass, entity_id, "turn_off")
    await _avanza(hass, freezer, 10)
    await _interruttore(hass, entity_id, "turn_on")
    await _avanza(hass, freezer, 10)


async def _di_nuovo_on_line(
    hass: HomeAssistant, freezer: FrozenDateTimeFactory, ping: AsyncMock
) -> None:
    """La VMC va OFF-Line (ping senza risposta) e torna ON-Line."""
    ping.return_value = "OFF-Line"
    await _avanza(hass, freezer, 30, 5)
    assert hass.states.get(STATUS).state == "OFF-Line"
    ping.return_value = "ON-Line"
    await _avanza(hass, freezer, 20, 5)
    assert hass.states.get(STATUS).state == "ON-Line"
    await _avanza(hass, freezer, 40)


@pytest.mark.parametrize("expected_lingering_timers", [True])
async def test_notifica_media_player_come_quella_del_cellulare(
    hass: HomeAssistant, freezer: FrozenDateTimeFactory, ping: AsyncMock
) -> None:
    for componente in ("homeassistant", "persistent_notification"):
        assert await async_setup_component(hass, componente, {})
    await aggiungi_e_avvia(hass, [voce("master")])
    await _avanza(hass, freezer, 200, 20)  # avvio della VMC (140 s) e prime letture
    assert hass.states.get(STATUS).state == "ON-Line"
    # nessun media player in Home Assistant, nessuna scelta
    assert not hass.states.async_entity_ids("media_player")
    await _interruttore(hass, INVIO_AUDIO, "turn_off")
    await _avanza(hass, freezer, 10)
    _togli_tutte(hass)
    eventi = _registro(hass)

    # [Invio Notifica Audio] spento: nessuna notifica, neanche con la VMC di nuovo
    # ON-Line e accendendo Invio Notifica (cellulare), che verificano tutte le entità
    await _di_nuovo_on_line(hass, freezer, ping)
    await _riaccendi(hass, freezer, INVIO_CELLULARE)
    assert not _del_media_player(hass)
    assert not eventi
    assert hass.states.get(SCELTA).state == AGGIORNA_ELENCO

    # [Invio Notifica Audio] acceso, nessun media player: una notifica che spiega cosa fare
    await _interruttore(hass, INVIO_AUDIO, "turn_on")
    await _avanza(hass, freezer, 10)
    (notifica,) = _del_media_player(hass)
    assert notifica["notification_id"] == ID_NOTIFICA
    assert notifica["message"] == NESSUNO
    assert notifica["title"] == f'VMC "{hass.states.get(NOME_STATUS).state}"'
    assert eventi == [("added", ID_NOTIFICA)]  # esce una volta sola
    pn.async_dismiss(hass, ID_NOTIFICA)
    eventi.clear()

    # aprendo la finestra Opzioni (due volte) l'elenco si aggiorna senza avvisi
    for _volta in range(2):
        await _interruttore(hass, OPZIONI, "turn_on")
        await _avanza(hass, freezer, 10)
        assert not _del_media_player(hass)
        await _interruttore(hass, OPZIONI, "turn_off")
        await _avanza(hass, freezer, 4)
    assert not eventi

    # un media player in Home Assistant, non ancora scelto: accendendo [Invio Notifica
    # Audio] la notifica chiede di sceglierlo (una sola, sempre con lo stesso id)
    hass.states.async_set(ALTOPARLANTE, "idle", {"friendly_name": "Altoparlante"})
    await _riaccendi(hass, freezer, INVIO_AUDIO)
    assert ALTOPARLANTE in hass.states.get(SCELTA).attributes["options"]
    assert hass.states.get(SCELTA).state == AGGIORNA_ELENCO
    (notifica,) = _del_media_player(hass)
    assert (notifica["notification_id"], notifica["message"]) == (ID_NOTIFICA, DA_SCEGLIERE)
    assert eventi == [("added", ID_NOTIFICA)]
    eventi.clear()
    # spento e riacceso, senza toglierla a mano: spegnendo Invio Notifica Audio la notifica si
    # toglie (10.3.2, decisione 2; nella 10.3.1 restava e si riscriveva, «updated»), riaccendendolo
    # torna: sempre una sola, con lo stesso id
    await _riaccendi(hass, freezer, INVIO_AUDIO)
    assert [n["notification_id"] for n in _del_media_player(hass)] == [ID_NOTIFICA]
    assert eventi == [("removed", ID_NOTIFICA), ("added", ID_NOTIFICA)]

    # tolta a mano, torna con la VMC di nuovo ON-Line (una sola, stesso id)
    pn.async_dismiss(hass, ID_NOTIFICA)
    eventi.clear()
    await _di_nuovo_on_line(hass, freezer, ping)
    (notifica,) = _del_media_player(hass)
    assert (notifica["notification_id"], notifica["message"]) == (ID_NOTIFICA, DA_SCEGLIERE)
    assert eventi == [("added", ID_NOTIFICA)]
    eventi.clear()
    # ancora presente, con la VMC di nuovo ON-Line: la stessa notifica riscritta, non una seconda
    await _di_nuovo_on_line(hass, freezer, ping)
    assert [n["notification_id"] for n in _del_media_player(hass)] == [ID_NOTIFICA]
    assert eventi == [("updated", ID_NOTIFICA)]
    eventi.clear()

    # aprendo la finestra Opzioni la notifica già comparsa resta (non si toglie da sola)
    await _interruttore(hass, OPZIONI, "turn_on")
    await _avanza(hass, freezer, 10)
    assert [n["notification_id"] for n in _del_media_player(hass)] == [ID_NOTIFICA]
    await _interruttore(hass, OPZIONI, "turn_off")
    await _avanza(hass, freezer, 4)
    assert not eventi

    # scegliendo il Media Player la notifica sparisce e non torna più
    await hass.services.async_call(
        "select", "select_option", {"entity_id": SCELTA, "option": ALTOPARLANTE}
    )
    await _avanza(hass, freezer, 10)
    assert hass.states.get(SCELTA).state == ALTOPARLANTE
    assert not _del_media_player(hass)
    assert eventi == [("removed", ID_NOTIFICA)]
    eventi.clear()
    await _riaccendi(hass, freezer, INVIO_AUDIO)
    await _di_nuovo_on_line(hass, freezer, ping)
    assert not _del_media_player(hass)
    assert not eventi
    assert hass.states.get(SCELTA).state == ALTOPARLANTE
