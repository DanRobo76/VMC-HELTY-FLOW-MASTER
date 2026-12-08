"""10.3.9 (richiesta del proprietario, 08-12-2026): l'elenco delle lampadine di una VMC non
mostra quelle già scelte in un'altra VMC.

L'elenco «Seleziona Lampadina Segnale Luminoso» (``select.vmc_‹nome›_selected_light_entity``)
di una VMC mostra solo le lampadine a colori che non hanno niente in comune con la lampadina
scelta in un'altra VMC, anche con Invio Segnale Luminoso spento:

1. la stessa lampadina o lo stesso gruppo scelto in un'altra VMC non c'è;
2. le lampadine dentro un gruppo scelto in un'altra VMC non ci sono (anche dentro i gruppi
   che il gruppo contiene);
3. i gruppi con dentro una lampadina scelta in un'altra VMC, e due gruppi con una lampadina
   in comune, non ci sono (il blocco del motore li tratta come la stessa lampadina dalla
   10.3.3);
4. scegliendo «Aggiorna Elenco Lampadine» (o un'altra lampadina) la lampadina torna subito
   negli elenchi delle altre VMC; la VMC tolta (eliminata, disattivata o ricaricata) la
   lascia a tutte;
5. la lampadina scelta in una VMC resta sempre nel suo elenco, anche quando è una scelta
   doppia di prima della 10.3.9 (ripristinata all'avvio); una VMC che parte dopo toglie la
   sua lampadina dagli elenchi delle altre;
6. un gruppo che cambia (lampadina aggiunta o tolta) cambia gli elenchi; i gruppi Hue
   (``entity_id`` è un insieme) e i gruppi ZHA/MQTT/WLED (``group_entities``) valgono come
   quelli di Home Assistant; le lampadine del gruppo scelto salvate nella sua fotografia
   valgono anche con il gruppo non disponibile;
7. la scelta di una lampadina che l'elenco non mostra non passa (Home Assistant la rifiuta);
8. con tutte le lampadine a colori scelte in altre VMC la notifica per scegliere la
   lampadina dice che sono già tutte scelte (``NOTIFICA_TUTTE_USATE``) invece di chiedere di
   sceglierne una.

Prima della 10.3.9 l'elenco mostrava tutte le lampadine a colori e la lampadina era della VMC
che la stava usando in quel momento: quella che non mostrava nulla (fuori fascia, «Solo
Allerte» senza allerta, Invio spento) la lasciava all'altra e alla sua allerta restava senza
lampadina (prova ``test_prima_la_vmc_in_attesa_perdeva_la_lampadina``). Ogni prova qui
sotto non passa con il codice della 10.3.8 (tag v10.3.8) e passa con la 10.3.9, tranne
``test_una_vmc_sola_vede_tutte_le_lampadine``, che controlla che con una VMC sola non cambi
nulla.
"""

from __future__ import annotations

from datetime import timedelta

import pytest
from homeassistant.components.persistent_notification.helpers import (
    _async_get_or_create_notifications,
)
from homeassistant.components import persistent_notification
from homeassistant.const import STATE_ON, STATE_UNAVAILABLE
from homeassistant.core import CoreState, HomeAssistant, State
from homeassistant.exceptions import ServiceValidationError
from homeassistant.helpers import entity_registry as er
from pytest_homeassistant_custom_component.common import MockConfigEntry

import custom_components.vmc_master  # noqa: F401  # prima delle fixture (vedi conftest)
from custom_components.vmc_master.nativa import segnale as modulo
from custom_components.vmc_master.nativa.assemblaggio import aggiungi_con_piattaforme
from custom_components.vmc_master.nativa.comandi import ScritturaComandi
from custom_components.vmc_master.nativa.segnale import (
    AGGIORNA_ELENCO,
    CHIAVE_MEMBRI_SALVATI,
    MEMBRI,
    NOTIFICA_DA_SCEGLIERE,
    NOTIFICA_TUTTE_USATE,
    OGGETTO_IN_CORSO,
    OGGETTO_INVIO,
    OGGETTO_LAMPADINA,
    USATA,
    SegnaleLuminoso,
    entity_id,
    membri_salvati_validi,
)
from tests.test_v101_voce_notifiche import _ricorda
from tests.test_v103_segnale_luminoso import (  # noqa: F401  (banco: fixture)
    _avanza,
    _ora,
    _scegli,
    _servizio,
    _vmc,
    banco,
)
from tests.test_v1032_segnale import _segnale
from tests.test_v1033_segnale_gruppi import (
    ALFA,
    BETA,
    DELTA,
    ESTERNO,
    GAMMA,
    GRUPPO,
    GRUPPO_DUE,
    _casa,
    _vmc_seconda,
)

TUTTE = [ALFA, BETA, DELTA, ESTERNO, GAMMA, GRUPPO, GRUPPO_DUE]
"""Le lampadine a colori della casa di prova (``_casa``): alfa, beta, gamma, delta e i
gruppi «gruppo» (alfa, beta), «gruppo_due» (alfa, gamma), «esterno» (gruppo, delta)."""


def _della(dominio: str, oggetto: str, nome: str = "prova") -> str:
    return entity_id(dominio, oggetto, nome)


def _elenco(hass: HomeAssistant, nome: str = "prova") -> list[str]:
    """Le lampadine dell'elenco della VMC ``nome`` (senza «Aggiorna Elenco Lampadine»)."""
    opzioni = hass.states.get(_della("select", OGGETTO_LAMPADINA, nome)).attributes["options"]
    assert opzioni[0] == AGGIORNA_ELENCO
    return list(opzioni[1:])


async def _scegli_in(hass: HomeAssistant, nome: str, lampadina: str) -> None:
    await _scegli(hass, _della("select", OGGETTO_LAMPADINA, nome), lampadina)


async def _due_vmc(hass: HomeAssistant, banco, freezer) -> None:
    """Alle 10:00:20 la «prova» (verde fisso) e la «seconda» (ferma con un'allerta), nella
    casa di prova, Invio spento in tutte e due."""
    freezer.move_to(_ora(10) + timedelta(seconds=20))
    await _casa(hass)
    _vmc(hass, "bianco", "Velocità 1")
    _vmc_seconda(hass)
    await banco()
    await banco("seconda")


# ------------------------------------------------------------- 1-3. che cosa sparisce
async def test_una_vmc_sola_vede_tutte_le_lampadine(hass: HomeAssistant, banco, freezer) -> None:
    """Con una VMC sola l'elenco è quello di prima: tutte le lampadine a colori."""
    freezer.move_to(_ora(10))
    await _casa(hass)
    await banco()
    assert _elenco(hass) == TUTTE
    await _scegli_in(hass, "prova", GRUPPO)
    assert _elenco(hass) == TUTTE


@pytest.mark.parametrize(
    ("scelta", "nascoste"),
    [
        # 1. la stessa lampadina; 3. i gruppi che la contengono (anche quello che contiene
        # il gruppo che la contiene)
        (ALFA, {ALFA, GRUPPO, GRUPPO_DUE, ESTERNO}),
        (BETA, {BETA, GRUPPO, ESTERNO}),
        (DELTA, {DELTA, ESTERNO}),
        # 2. le lampadine del gruppo; 3. i gruppi con una lampadina in comune e quello che
        # lo contiene
        (GRUPPO, {GRUPPO, ALFA, BETA, GRUPPO_DUE, ESTERNO}),
        (GRUPPO_DUE, {GRUPPO_DUE, ALFA, GAMMA, GRUPPO, ESTERNO}),
        # 2. anche dentro i gruppi che contiene: tutte tranne gamma, e «gruppo_due» (alfa)
        (ESTERNO, {ESTERNO, GRUPPO, ALFA, BETA, DELTA, GRUPPO_DUE}),
    ],
)
async def test_sparisce_tutto_quello_che_ha_in_comune(
    hass: HomeAssistant, banco, freezer, scelta: str, nascoste: set[str]
) -> None:
    """Scelta una lampadina nella «prova» (Invio spento), l'elenco della «seconda» non
    mostra nulla che abbia qualcosa in comune con lei; quello della «prova» resta intero."""
    await _due_vmc(hass, banco, freezer)
    await _scegli_in(hass, "prova", scelta)
    assert _elenco(hass, "seconda") == [l for l in TUTTE if l not in nascoste]
    assert _elenco(hass) == TUTTE
    assert hass.states.get(_della("switch", OGGETTO_INVIO)).state != STATE_ON


async def test_tre_vmc(hass: HomeAssistant, banco, freezer) -> None:
    """Ogni VMC non vede quello che hanno scelto le altre due; la sua scelta la vede."""
    await _due_vmc(hass, banco, freezer)
    await banco("terza")
    await _scegli_in(hass, "prova", BETA)
    await _scegli_in(hass, "seconda", GAMMA)
    assert _elenco(hass, "terza") == [ALFA, DELTA]
    # i gruppi con dentro la propria lampadina restano: sceglierli non tocca le altre VMC
    assert _elenco(hass) == [ALFA, BETA, DELTA, ESTERNO, GRUPPO]
    assert _elenco(hass, "seconda") == [ALFA, DELTA, GAMMA, GRUPPO_DUE]
    await _scegli_in(hass, "terza", DELTA)
    assert _elenco(hass) == [ALFA, BETA, GRUPPO]
    assert _elenco(hass, "seconda") == [ALFA, GAMMA, GRUPPO_DUE]
    assert _elenco(hass, "terza") == [ALFA, DELTA]


# ------------------------------------------------------------- 4. liberare la lampadina
async def test_aggiorna_elenco_libera_la_lampadina(hass: HomeAssistant, banco, freezer) -> None:
    """«Aggiorna Elenco Lampadine» (o un'altra lampadina) nella VMC che la usa: la lampadina
    torna subito nell'elenco dell'altra, che ora la può scegliere."""
    await _due_vmc(hass, banco, freezer)
    await _scegli_in(hass, "prova", GRUPPO)
    assert ALFA not in _elenco(hass, "seconda")
    await _scegli_in(hass, "prova", GAMMA)  # un'altra lampadina
    assert _elenco(hass, "seconda") == [ALFA, BETA, DELTA, ESTERNO, GRUPPO]
    await _scegli_in(hass, "prova", AGGIORNA_ELENCO)
    assert _elenco(hass, "seconda") == TUTTE
    await _scegli_in(hass, "seconda", ALFA)
    assert hass.states.get(_della("select", OGGETTO_LAMPADINA, "seconda")).state == ALFA


async def test_vmc_tolta_lascia_la_lampadina(hass: HomeAssistant, banco, freezer) -> None:
    """La VMC tolta (eliminata, disattivata o ricaricata) non ha più una lampadina: la sua
    torna negli elenchi delle altre."""
    await _due_vmc(hass, banco, freezer)
    await _scegli_in(hass, "prova", DELTA)
    assert DELTA not in _elenco(hass, "seconda")
    _segnale(hass, "prova").lascia()
    await hass.async_block_till_done()
    assert _elenco(hass, "seconda") == TUTTE


# ---------------------------------------------- 5. la scelta propria e le VMC che partono
async def test_vmc_che_parte_dopo_toglie_la_sua_lampadina(
    hass: HomeAssistant, banco, freezer
) -> None:
    """La «seconda» parte dopo la «prova» con la sua lampadina ripristinata: la lampadina
    sparisce subito dall'elenco della «prova»."""
    freezer.move_to(_ora(10))
    await _casa(hass)
    await banco()
    assert _elenco(hass) == TUTTE
    _ricorda(hass, State(_della("select", OGGETTO_LAMPADINA, "seconda"), BETA), None)
    await banco("seconda")
    assert _elenco(hass) == [ALFA, DELTA, GAMMA, GRUPPO_DUE]


async def test_scelta_doppia_di_prima_resta(hass: HomeAssistant, banco, freezer) -> None:
    """Due VMC con la stessa lampadina di prima della 10.3.9 (ripristinata all'avvio): ognuna
    la tiene nel suo elenco (nessuna scelta cambia da sola) e il blocco del motore resta:
    l'altra scrive «Lampadina usata da un'altra VMC»."""
    freezer.move_to(_ora(10) + timedelta(seconds=20))
    await _casa(hass)
    _vmc(hass, "bianco", "Velocità 1")
    _vmc_seconda(hass)
    for nome in ("prova", "seconda"):
        _ricorda(hass, State(_della("select", OGGETTO_LAMPADINA, nome), ALFA), None)
        _ricorda(hass, State(_della("switch", OGGETTO_INVIO, nome), STATE_ON), None)
        await banco(nome)
    await _avanza(hass, freezer, 3)
    for nome in ("prova", "seconda"):
        assert hass.states.get(_della("select", OGGETTO_LAMPADINA, nome)).state == ALFA
        assert ALFA in _elenco(hass, nome)
        assert GRUPPO not in _elenco(hass, nome)
    testi = {
        hass.states.get(_della("sensor", OGGETTO_IN_CORSO, nome)).state
        for nome in ("prova", "seconda")
    }
    assert testi == {"Verde fisso", USATA}


# ------------------------------------------------------------- 6. i gruppi che cambiano
async def test_gruppo_che_cambia(hass: HomeAssistant, banco, freezer) -> None:
    """Un gruppo con una lampadina in più (o in meno) cambia gli elenchi delle altre VMC,
    da solo (gruppo di luci creato da Impostazioni → Aiutanti e poi modificato)."""
    await _due_vmc(hass, banco, freezer)
    voce = MockConfigEntry(
        domain="group",
        title="lampadine",
        options={"group_type": "light", "name": "lampadine", "entities": [ALFA],
                 "hide_members": False, "all": False},
    )
    voce.add_to_hass(hass)
    assert await hass.config_entries.async_setup(voce.entry_id)
    await hass.async_block_till_done()
    await _scegli_in(hass, "prova", "light.lampadine")
    assert _elenco(hass, "seconda") == [BETA, DELTA, GAMMA]
    for membri, attesa in (
        ([ALFA, DELTA], [BETA, GAMMA]),
        ([DELTA], [ALFA, BETA, GAMMA, GRUPPO, GRUPPO_DUE]),
    ):
        hass.config_entries.async_update_entry(voce, options={**voce.options, "entities": membri})
        await hass.config_entries.async_reload(voce.entry_id)
        await hass.async_block_till_done()
        assert _elenco(hass, "seconda") == attesa


@pytest.mark.parametrize("attributo", ["entity_id", "group_entities"])
async def test_gruppi_hue_e_zha(hass: HomeAssistant, banco, freezer, attributo: str) -> None:
    """Un gruppo Hue (``entity_id`` è un insieme) o ZHA/MQTT/WLED (``group_entities``)
    scelto nella «prova»: le sue lampadine spariscono dall'elenco della «seconda»."""
    await _due_vmc(hass, banco, freezer)
    membri = {BETA, DELTA} if attributo == "entity_id" else [BETA, DELTA]
    hass.states.async_set(
        "light.hue", STATE_ON, {"supported_color_modes": ["hs"], attributo: membri}
    )
    await hass.async_block_till_done()
    await _scegli_in(hass, "prova", "light.hue")
    assert _elenco(hass, "seconda") == [ALFA, GAMMA, GRUPPO_DUE]


async def test_gruppo_scelto_non_disponibile(hass: HomeAssistant, banco, freezer) -> None:
    """Il gruppo scelto nella «prova» non disponibile dopo un riavvio (lampadine non ancora
    note): valgono le lampadine della sua fotografia, che restano fuori dall'elenco della
    «seconda»."""
    freezer.move_to(_ora(10))
    hass.states.async_set(ALFA, STATE_ON, {"supported_color_modes": ["hs"]})
    hass.states.async_set(BETA, STATE_ON, {"supported_color_modes": ["hs"]})
    hass.states.async_set(GRUPPO, STATE_UNAVAILABLE, {"supported_color_modes": ["hs"]})
    await banco()
    await banco("seconda")
    prova = _segnale(hass, "prova")
    prova.valori[OGGETTO_LAMPADINA] = GRUPPO
    prova.fotografia = {
        "entity_id": GRUPPO,
        "accesa": False,
        MEMBRI: [{"entity_id": ALFA, "accesa": False}],
    }
    prova.avvisa_gli_elenchi()
    await hass.async_block_till_done()
    assert _elenco(hass, "seconda") == [BETA]


# ------------------------------------------------- 7. la scelta di una lampadina nascosta
async def test_lampadina_nascosta_non_si_sceglie(hass: HomeAssistant, banco, freezer) -> None:
    """Home Assistant rifiuta la scelta di una lampadina che l'elenco non mostra (per
    esempio da un'automazione): la scelta di prima resta."""
    await _due_vmc(hass, banco, freezer)
    await _scegli_in(hass, "prova", GRUPPO)
    with pytest.raises(ServiceValidationError):
        await _scegli_in(hass, "seconda", BETA)
    assert hass.states.get(_della("select", OGGETTO_LAMPADINA, "seconda")).state == (
        AGGIORNA_ELENCO
    )


# ------------------------------------------------------------------------ 8. la notifica
async def test_notifica_con_tutte_le_lampadine_scelte(hass: HomeAssistant, banco, freezer) -> None:
    """Invio acceso senza lampadina con la VMC ON-Line: con tutte le lampadine a colori
    scelte in altre VMC la notifica lo dice; con una lampadina libera chiede di sceglierla."""
    await _due_vmc(hass, banco, freezer)
    notifiche = _async_get_or_create_notifications(hass)
    notifica = "vmc_seconda_aggiorna_entita_lampadina_segnale_luminoso"
    hass.states.async_set("sensor.vmc_seconda_status_ip_interfaccia", "ON-Line")
    await hass.async_block_till_done()
    await _scegli_in(hass, "prova", ESTERNO)  # libera solo gamma
    await _servizio(hass, "switch", "turn_on", _della("switch", OGGETTO_INVIO, "seconda"))
    assert notifiche.pop(notifica)["message"] == NOTIFICA_DA_SCEGLIERE
    await _servizio(hass, "switch", "turn_off", _della("switch", OGGETTO_INVIO, "seconda"))
    await banco("terza")
    await _scegli_in(hass, "terza", GAMMA)
    assert _elenco(hass, "seconda") == []
    await _servizio(hass, "switch", "turn_on", _della("switch", OGGETTO_INVIO, "seconda"))
    assert notifiche[notifica]["message"] == NOTIFICA_TUTTE_USATE


def test_testo_della_notifica() -> None:
    """La notifica nuova dice che cosa fare con le stesse parole della scheda: la finestra
    e la riga esatte, «Aggiorna Elenco Lampadine»."""
    assert "«Opzioni - Segnale Luminoso», «Seleziona Lampadina Segnale Luminoso»" in (
        NOTIFICA_TUTTE_USATE
    )
    assert f"«{AGGIORNA_ELENCO}»" in NOTIFICA_TUTTE_USATE
    assert modulo.NOME_LAMPADINA == "Seleziona Lampadina Segnale Luminoso"


# ------------------------------------------------------------- perché serviva (10.3.8)
async def test_prima_la_vmc_in_attesa_perdeva_la_lampadina(
    hass: HomeAssistant, banco, freezer
) -> None:
    """La «prova» ha scelto il gruppo ma non mostra nulla (Invio spento): la «seconda» non
    può più scegliere il gruppo né una sua lampadina, quindi all'allerta della «prova» la
    lampadina è libera. Con la 10.3.8 la «seconda» sceglieva alfa, la prendeva e la «prova»
    restava con «Lampadina usata da un'altra VMC»."""
    await _due_vmc(hass, banco, freezer)
    await _scegli_in(hass, "prova", GRUPPO)
    with pytest.raises(ServiceValidationError):
        await _scegli_in(hass, "seconda", ALFA)
    await _scegli_in(hass, "seconda", GAMMA)
    for nome in ("prova", "seconda"):
        await _servizio(hass, "switch", "turn_on", _della("switch", OGGETTO_INVIO, nome))
    await _avanza(hass, freezer, 3)
    assert hass.states.get(_della("sensor", OGGETTO_IN_CORSO)).state == "Verde fisso"
    assert hass.states.get(_della("sensor", OGGETTO_IN_CORSO, "seconda")).state != USATA



# ========================== correzioni della revisione indipendente della 10.3.9
async def test_avvio_intrecciato_elenco_giusto_subito(hass: HomeAssistant, freezer) -> None:
    """All'avvio di Home Assistant le entità di tutte le VMC arrivano prima dei motori: anche
    la VMC che parte per ultima ha subito l'elenco senza le lampadine delle altre (prima lo
    sistemava solo Home Assistant avviato o il prossimo cambio di una lampadina)."""
    freezer.move_to(_ora(10))
    await _casa(hass)
    hass.set_state(CoreState.starting)
    _ricorda(hass, State(_della("select", OGGETTO_LAMPADINA, "prova"), DELTA), None)
    _ricorda(hass, State(_della("select", OGGETTO_LAMPADINA, "seconda"), GAMMA), None)
    segnali = [
        SegnaleLuminoso(hass, nome, ScritturaComandi(hass, [])) for nome in ("prova", "seconda")
    ]
    for segnale in segnali:
        aggiungi = await aggiungi_con_piattaforme(hass)
        for dominio, gruppo in segnale.entita().items():
            await aggiungi(dominio, gruppo)
    for segnale in segnali:
        segnale.avvia()
    await hass.async_block_till_done()
    assert _elenco(hass) == [ALFA, BETA, DELTA, ESTERNO, GRUPPO]
    assert _elenco(hass, "seconda") == [ALFA, BETA, GAMMA, GRUPPO, GRUPPO_DUE]
    for segnale in segnali:
        segnale.ferma()
    await hass.async_block_till_done()


def _membri_salvati(hass: HomeAssistant, nome: str, scelta: str, membri: dict) -> None:
    """La scelta della VMC ``nome`` e le lampadine dei gruppi salvate prima del riavvio."""
    _ricorda(
        hass,
        State(_della("select", OGGETTO_LAMPADINA, nome), scelta),
        {CHIAVE_MEMBRI_SALVATI: membri},
    )


async def test_gruppo_non_disponibile_dopo_il_riavvio(hass: HomeAssistant, banco, freezer) -> None:
    """Il gruppo scelto nella «prova» non disponibile dopo un riavvio (lampadine senza
    corrente), Invio spento, nessuna fotografia: le sue lampadine salvate prima del riavvio
    restano fuori dall'elenco della «seconda», e anche un altro gruppo non disponibile che
    contiene una di loro. Tornato disponibile, il gruppo dice le sue (anche cambiate)."""
    freezer.move_to(_ora(10))
    colori = {"supported_color_modes": ["hs"]}
    for luce in (ALFA, BETA, GAMMA, GRUPPO, GRUPPO_DUE):
        hass.states.async_set(luce, STATE_UNAVAILABLE, colori)
    _membri_salvati(
        hass, "prova", GRUPPO, {GRUPPO: [ALFA, BETA], GRUPPO_DUE: [ALFA, GAMMA]}
    )
    await banco()
    await banco("seconda")
    assert _elenco(hass, "seconda") == [GAMMA]
    with pytest.raises(ServiceValidationError):
        await _scegli_in(hass, "seconda", ALFA)
    hass.states.async_set(GRUPPO, STATE_ON, {**colori, "entity_id": [BETA]})
    await hass.async_block_till_done()
    assert _elenco(hass, "seconda") == [ALFA, GAMMA, GRUPPO_DUE]


async def test_lampadine_dei_gruppi_nei_dati_di_ripristino(
    hass: HomeAssistant, banco, freezer
) -> None:
    """La scelta della lampadina salva le lampadine di ogni gruppo che si sa (anche di un
    gruppo non disponibile, da prima del riavvio), non quelle dei gruppi eliminati o
    disattivati; i dati salvati non validi non contano."""
    freezer.move_to(_ora(10))
    await _casa(hass)
    registro = er.async_get(hass)
    for gruppo in ("light.spento", "light.disattivato"):
        registro.async_get_or_create("light", "prova", gruppo, suggested_object_id=gruppo[6:])
    registro.async_update_entity(
        "light.disattivato", disabled_by=er.RegistryEntryDisabler.USER
    )
    hass.states.async_set("light.spento", STATE_UNAVAILABLE, {"supported_color_modes": ["hs"]})
    _membri_salvati(
        hass,
        "prova",
        AGGIORNA_ELENCO,
        {
            "light.spento": [DELTA, "sensor.x", 3],
            "light.disattivato": [ALFA],
            "light.eliminato": [BETA],
            "light.vuoto": ["switch.y"],
            "sensor.non_luce": [ALFA],
            "light.non_elenco": "light.alfa",
        },
    )
    await banco()
    scelta = next(
        e for e in _segnale(hass, "prova").entita()["select"] if e.entity_id.endswith(
            OGGETTO_LAMPADINA
        )
    )
    assert scelta.extra_restore_state_data.as_dict() == {
        CHIAVE_MEMBRI_SALVATI: {
            ESTERNO: [GRUPPO, DELTA],
            GRUPPO: [ALFA, BETA],
            GRUPPO_DUE: [ALFA, GAMMA],
            "light.spento": [DELTA],
        }
    }
    assert membri_salvati_validi(["light.alfa"]) == {}


async def test_gruppo_eliminato_scelto_altrove(hass: HomeAssistant, banco, freezer) -> None:
    """Il gruppo scelto nella «prova» viene eliminato: le sue lampadine tornano subito
    nell'elenco della «seconda» (prima restavano nascoste fino al riavvio); il gruppo resta
    la scelta della «prova»."""
    await _due_vmc(hass, banco, freezer)
    voce = MockConfigEntry(
        domain="group",
        title="lampadine",
        options={"group_type": "light", "name": "lampadine", "entities": [ALFA, DELTA],
                 "hide_members": False, "all": False},
    )
    voce.add_to_hass(hass)
    assert await hass.config_entries.async_setup(voce.entry_id)
    await hass.async_block_till_done()
    await _scegli_in(hass, "prova", "light.lampadine")
    assert ALFA not in _elenco(hass, "seconda")
    assert await hass.config_entries.async_remove(voce.entry_id)
    await hass.async_block_till_done()
    assert _elenco(hass, "seconda") == TUTTE
    assert hass.states.get(_della("select", OGGETTO_LAMPADINA)).state == "light.lampadine"


async def test_testo_della_notifica_si_aggiorna(hass: HomeAssistant, banco, freezer) -> None:
    """La notifica della «seconda» (Invio acceso, nessuna lampadina, ON-Line) riprende il
    testo giusto quando un'altra VMC prende l'ultima lampadina libera o ne lascia una, o
    quando la lampadina libera sparisce; tolta dall'utente non torna."""
    await _due_vmc(hass, banco, freezer)
    notifiche = _async_get_or_create_notifications(hass)
    notifica = "vmc_seconda_aggiorna_entita_lampadina_segnale_luminoso"
    hass.states.async_set("sensor.vmc_seconda_status_ip_interfaccia", "ON-Line")
    await hass.async_block_till_done()
    await _scegli_in(hass, "prova", ESTERNO)  # libera solo gamma
    await banco("terza")
    await _servizio(hass, "switch", "turn_on", _della("switch", OGGETTO_INVIO, "seconda"))
    assert notifiche[notifica]["message"] == NOTIFICA_DA_SCEGLIERE
    await _scegli_in(hass, "terza", GAMMA)
    assert notifiche[notifica]["message"] == NOTIFICA_TUTTE_USATE
    await _scegli_in(hass, "terza", AGGIORNA_ELENCO)
    assert notifiche[notifica]["message"] == NOTIFICA_DA_SCEGLIERE
    # gamma tolta da Home Assistant: nessuna lampadina libera
    stato_gamma = hass.states.get(GAMMA)
    hass.states.async_remove(GAMMA)
    await hass.async_block_till_done()
    assert notifiche[notifica]["message"] == NOTIFICA_TUTTE_USATE
    hass.states.async_set(GAMMA, stato_gamma.state, stato_gamma.attributes)
    await hass.async_block_till_done()
    assert notifiche[notifica]["message"] == NOTIFICA_DA_SCEGLIERE
    # tolta dall'utente: non torna
    persistent_notification.async_dismiss(hass, notifica)
    await _scegli_in(hass, "terza", GAMMA)
    assert notifica not in notifiche
    # un'altra notifica non conta
    persistent_notification.async_create(hass, "altro", "altro", "altra_notifica")
    await _scegli_in(hass, "terza", AGGIORNA_ELENCO)
    assert notifica not in notifiche
