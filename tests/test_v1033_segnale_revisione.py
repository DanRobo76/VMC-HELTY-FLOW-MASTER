"""10.3.3: i casi trovati dalla revisione indipendente del Segnale Luminoso con i gruppi.

Ogni prova non passava con la prima versione della correzione dei gruppi (e passava sulla
10.3.2, tranne quella del gruppo di un'integrazione, che non passava neanche lì): una lampadina del gruppo senza corrente quando il segnale parte, una fotografia in
attesa di una lampadina del gruppo con il gruppo spento a mano o Invio su OFF, un gruppo
eliminato con la sua fotografia in attesa, una lampadina che non c'è più nell'elenco del
gruppo, la fotografia di un gruppo salvata dalla 10.3.2 e un gruppo di un'integrazione
(``group_entities``) che scrive il suo stato senza il Context della chiamata.

Gruppi veri di Home Assistant (piattaforma ``group``) e lampadine vere (``LampadinaVera``).
"""

from __future__ import annotations

from datetime import timedelta
from typing import Any

from homeassistant.components.light import ColorMode, LightEntity
from homeassistant.const import STATE_OFF, STATE_ON, STATE_UNAVAILABLE
from homeassistant.core import HomeAssistant, State, callback
from homeassistant.helpers import entity_registry as er
from homeassistant.helpers.event import async_track_state_change_event
from homeassistant.helpers.group import GenericGroup
from homeassistant.setup import async_setup_component

import custom_components.vmc_master  # noqa: F401  # prima delle fixture (vedi conftest)
from custom_components.vmc_master.nativa.assemblaggio import aggiungi_con_piattaforme
from custom_components.vmc_master.nativa.segnale import (
    OGGETTO_FINE,
    OGGETTO_IN_CORSO,
    OGGETTO_INVIO,
    OGGETTO_LAMPADINA,
    OGGETTO_STATI,
    SOLO_ALLERTE,
    TUTTI_GLI_STATI,
    entity_id,
)
from tests.test_v101_voce_notifiche import _ricorda
from tests.test_v103_segnale_luminoso import (  # noqa: F401  (banco: fixture)
    IN_CORSO,
    _avanza,
    _ora,
    _ricorda_impostazioni,
    _scegli,
    _scegli_doppione,
    _servizio,
    _vmc,
    banco,
)
from tests.test_v1032_segnale import LampadinaVera

ALFA, BETA, GAMMA, GRUPPO = "light.alfa", "light.beta", "light.gamma", "light.gruppo"
ROSSO_HS = (0.0, 100.0)


async def _casa(
    hass: HomeAssistant,
    alfa_acceso: bool = True,
    beta_acceso: bool = False,
    membri: list[str] | None = None,
) -> tuple[LampadinaVera, LampadinaVera]:
    """Il gruppo vero «gruppo» (alfa e beta, o ``membri``) e le lampadine vere alfa e beta."""
    assert await async_setup_component(
        hass,
        "light",
        {
            "light": [
                {
                    "platform": "group",
                    "name": "gruppo",
                    "unique_id": "g_gruppo",
                    "entities": membri or [ALFA, BETA],
                }
            ]
        },
    )
    alfa, beta = LampadinaVera("alfa", alfa_acceso), LampadinaVera("beta", beta_acceso)
    await (await aggiungi_con_piattaforme(hass))("light", [alfa, beta])
    await hass.async_block_till_done()
    return alfa, beta


def _della(dominio: str, oggetto: str, nome: str = "prova") -> str:
    return entity_id(dominio, oggetto, nome)


async def _accendi(hass: HomeAssistant, lampadina: str, nome: str = "prova") -> None:
    await _scegli_doppione(hass, _della("select", OGGETTO_LAMPADINA, nome), lampadina)
    await _servizio(hass, "switch", "turn_on", _della("switch", OGGETTO_INVIO, nome))


async def _ora_fine(hass: HomeAssistant, ora: str) -> None:
    """Ora Fine della «prova»: 10:00 (la fascia finisce adesso) o 21:00 (riparte)."""
    await _servizio(hass, "time", "set_value", _della("time", OGGETTO_FINE), time=ora)
    await hass.async_block_till_done()


def _seconda_rossa(hass: HomeAssistant) -> None:
    hass.states.async_set(
        "sensor.vmc_seconda_status_ventola_lettura_codice_interpretato_interfaccia", "Velocità 1"
    )
    hass.states.async_set("sensor.vmc_seconda_stato_led_interfaccia", "rosso")


def _testo_seconda(hass: HomeAssistant) -> str:
    return hass.states.get(_della("sensor", OGGETTO_IN_CORSO, "seconda")).state


def _com_e(hass: HomeAssistant, lampadina: str) -> tuple[str, Any]:
    stato = hass.states.get(lampadina)
    colore = stato.attributes.get("hs_color") if stato.state == STATE_ON else None
    return stato.state, tuple(colore) if colore else None


# ------------------------------------------------- lampadina del gruppo senza corrente
async def test_lampadina_del_gruppo_senza_corrente_accesa_dopo_la_fine(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Beta (dentro il gruppo) senza corrente per tutto il segnale; dopo la fine torna la
    corrente e beta si riaccende da sola: resta accesa."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    _alfa, beta = await _casa(hass, beta_acceso=True)
    beta.disponibile(False)
    await hass.async_block_till_done()
    _vmc(hass, "bianco", "Velocità 1")
    await banco()
    await _accendi(hass, GRUPPO)
    await _ora_fine(hass, "10:00:00")
    fatte = len(beta.chiamate)
    beta._attr_is_on = True  # noqa: SLF001
    beta.disponibile(True)
    await hass.async_block_till_done()
    assert hass.states.get(BETA).state == STATE_ON, beta.chiamate[fatte:]


async def test_lampadina_del_gruppo_accesa_durante_il_segnale(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Come sopra, ma la corrente di beta torna durante il segnale: a fine segnale beta resta
    accesa com'era tornata (non spenta da una fotografia presa mentre non c'era)."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    _alfa, beta = await _casa(hass, beta_acceso=True)
    beta.disponibile(False)
    await hass.async_block_till_done()
    _vmc(hass, "bianco", "Velocità 1")
    await banco()
    await _accendi(hass, GRUPPO)
    beta._attr_is_on = True  # noqa: SLF001
    beta.disponibile(True)
    await hass.async_block_till_done()
    fatte = len(beta.chiamate)
    await _ora_fine(hass, "10:00:00")
    assert hass.states.get(BETA).state == STATE_ON, beta.chiamate[fatte:]


async def test_lampadina_mai_toccata_non_blocca_l_altra_vmc(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Beta senza corrente per tutto il segnale della «prova» sul gruppo (il segnale non l'ha
    mai toccata). Finito il segnale, la «seconda» sceglie lo stesso gruppo: lo usa subito."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    _alfa, beta = await _casa(hass, beta_acceso=True)
    beta.disponibile(False)
    await hass.async_block_till_done()
    _vmc(hass, "bianco", "Velocità 1")
    _seconda_rossa(hass)
    await banco()
    await banco("seconda")
    await _accendi(hass, GRUPPO)
    await _ora_fine(hass, "10:00:00")
    await _avanza(hass, freezer, 5)
    await _accendi(hass, GRUPPO, "seconda")
    await _avanza(hass, freezer, 120)
    assert _testo_seconda(hass) == "Rosso fisso"


# ------------------------------------- fotografia in attesa di una lampadina del gruppo
async def _beta_in_attesa_e_segnale_ripartito(
    hass: HomeAssistant, banco, freezer
) -> tuple[Any, LampadinaVera]:
    """Il verde sul gruppo; a fine fascia beta non è disponibile (la sua fotografia, accesa,
    resta in attesa); la fascia riparte con beta ancora non disponibile, poi beta torna."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    _alfa, beta = await _casa(hass, beta_acceso=True)
    _vmc(hass, "bianco", "Velocità 1")
    segnale = await banco()
    await _accendi(hass, GRUPPO)
    beta.disponibile(False)
    await hass.async_block_till_done()
    await _ora_fine(hass, "10:00:00")
    assert list(segnale.in_attesa) == [BETA]
    await _ora_fine(hass, "21:00:00")
    assert segnale.fotografia is not None
    beta.disponibile(True)
    await hass.async_block_till_done()
    return segnale, beta


async def test_gruppo_spento_a_mano_resta_tutto_spento(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Con la fotografia di beta in attesa l'utente spegne il gruppo: pausa, alfa e beta
    restano spente (prima beta si riaccendeva con la sua fotografia in attesa)."""
    segnale, beta = await _beta_in_attesa_e_segnale_ripartito(hass, banco, freezer)
    await hass.services.async_call("light", "turn_off", {"entity_id": GRUPPO}, blocking=True)
    await hass.async_block_till_done()
    assert segnale.pausa is not None
    assert hass.states.get(ALFA).state == STATE_OFF
    assert hass.states.get(BETA).state == STATE_OFF, beta.chiamate[-2:]


async def test_invio_spento_spegne_tutto_il_gruppo(hass: HomeAssistant, banco, freezer) -> None:
    """Come sopra, con Invio Segnale Luminoso su OFF (anche dal Panic Button): il gruppo si
    spegne tutto (prima beta si riaccendeva)."""
    _segnale, beta = await _beta_in_attesa_e_segnale_ripartito(hass, banco, freezer)
    await _servizio(hass, "switch", "turn_off", _della("switch", OGGETTO_INVIO))
    await hass.async_block_till_done()
    assert hass.states.get(ALFA).state == STATE_OFF
    assert hass.states.get(BETA).state == STATE_OFF, beta.chiamate[-2:]


# ----------------------------------------------------------- gruppo eliminato o cambiato
async def test_gruppo_eliminato_non_blocca_le_sue_lampadine(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Il verde sul gruppo; alfa e beta senza corrente (anche il gruppo non è disponibile) e
    la «prova» sceglie gamma: la fotografia del gruppo resta in attesa. Il gruppo viene
    eliminato, alfa torna: alfa torna com'era e la «seconda» può usarla (prima la fotografia
    restava in attesa per sempre, alfa restava verde e di nessun'altra VMC)."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    alfa, beta = await _casa(hass)
    await (await aggiungi_con_piattaforme(hass))("light", [LampadinaVera("gamma", False)])
    await hass.async_block_till_done()
    _vmc(hass, "bianco", "Velocità 1")
    _seconda_rossa(hass)
    segnale = await banco()
    await banco("seconda")
    await _accendi(hass, GRUPPO)
    alfa.disponibile(False)
    beta.disponibile(False)
    await hass.async_block_till_done()
    assert hass.states.get(GRUPPO).state == STATE_UNAVAILABLE
    await _scegli(hass, _della("select", OGGETTO_LAMPADINA), GAMMA)
    assert list(segnale.in_attesa) == [GRUPPO]
    er.async_get(hass).async_remove(GRUPPO)
    await hass.async_block_till_done()
    assert hass.states.get(GRUPPO) is None
    alfa.disponibile(True)
    await hass.async_block_till_done()
    assert _com_e(hass, ALFA) == (STATE_ON, (30.0, 50.0))
    assert list(segnale.in_attesa) == [BETA]
    await _accendi(hass, ALFA, "seconda")
    await _avanza(hass, freezer, 5)
    assert _testo_seconda(hass) == "Rosso fisso"


async def test_gruppo_con_una_lampadina_che_non_c_e_piu(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Il gruppo ha ancora nel suo elenco una lampadina eliminata da Home Assistant: la
    «prova» mostra il verde sul gruppo e a fine fascia lo rimette; poi la «seconda» sceglie
    lo stesso gruppo e lo usa."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    await _casa(hass, membri=[ALFA, BETA, "light.rotta"])
    _vmc(hass, "bianco", "Velocità 1")
    _seconda_rossa(hass)
    await banco()
    await banco("seconda")
    await _accendi(hass, GRUPPO)
    await _ora_fine(hass, "10:00:00")
    await _avanza(hass, freezer, 5)
    await _accendi(hass, GRUPPO, "seconda")
    await _avanza(hass, freezer, 600)
    assert _testo_seconda(hass) == "Rosso fisso"


# ------------------------------------------------ dopo l'aggiornamento dalla 10.3.2
async def test_fotografia_del_gruppo_della_10_3_2_dopo_l_aggiornamento(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Aggiornamento dalla 10.3.2 con il rosso in corso sul gruppo: la fotografia salvata
    dalla 10.3.2 non ha le lampadine del gruppo (il gruppo acceso arancio tenue). Dopo il
    riavvio le lampadine arrivano ancora rosse: a fine fascia il gruppo torna arancio tenue
    come con la 10.3.2 (prima le lampadine, fotografate rosse al loro arrivo, restavano
    rosse)."""
    freezer.move_to(_ora(10))
    _ricorda_impostazioni(hass)
    vecchia = {
        "entity_id": GRUPPO,
        "acceso": True,
        "brightness": 128,
        "color_mode": "hs",
        "hs_color": [30.0, 50.0],
    }
    _ricorda(hass, State(IN_CORSO, "Rosso fisso"), {"fotografia": vecchia})
    _ricorda(hass, State(_della("select", OGGETTO_LAMPADINA), GRUPPO), None)
    assert await async_setup_component(
        hass,
        "light",
        {"light": [{"platform": "group", "name": "gruppo", "unique_id": "g", "entities": [ALFA, BETA]}]},
    )
    await hass.async_block_till_done()
    _vmc(hass, "rosso")
    segnale = await banco()
    assert segnale.fotografia == vecchia
    alfa, beta = LampadinaVera("alfa", True), LampadinaVera("beta", True)
    for vera in (alfa, beta):  # ancora rosse: il segnale della 10.3.2 prima del riavvio
        vera._attr_hs_color = ROSSO_HS  # noqa: SLF001
        vera._attr_brightness = 89  # noqa: SLF001
    await (await aggiungi_con_piattaforme(hass))("light", [alfa, beta])
    await hass.async_block_till_done()
    assert segnale.fotografia == vecchia
    await _ora_fine(hass, "10:00:00")
    assert _com_e(hass, ALFA) == _com_e(hass, BETA) == (STATE_ON, (30.0, 50.0))


# --------------------------------------------- gruppo di un'integrazione (group_entities)
class GruppoIntegrazione(LightEntity):
    """Un gruppo di un'integrazione (come ZHA o MQTT): ``group_entities``, i comandi alle
    sue lampadine, lo stato ricalcolato dalle lampadine senza il loro Context."""

    _attr_should_poll = False
    _attr_supported_color_modes = {ColorMode.HS}
    _attr_color_mode = ColorMode.HS

    def __init__(self, membri: list[LampadinaVera]) -> None:
        self._membri = membri
        self.entity_id = "light.zgruppo"
        self._attr_unique_id = "zgruppo"
        self._attr_name = "zgruppo"
        self.group = GenericGroup(self, [membro.entity_id for membro in membri])

    @property
    def is_on(self) -> bool:
        return any(membro.is_on for membro in self._membri)

    async def async_added_to_hass(self) -> None:
        @callback
        def membro_cambiato(_evento: Any) -> None:
            self.async_write_ha_state()

        self.async_on_remove(
            async_track_state_change_event(
                self.hass, [membro.entity_id for membro in self._membri], membro_cambiato
            )
        )

    async def async_turn_on(self, **kwargs: Any) -> None:
        for membro in self._membri:
            await membro.async_turn_on(**kwargs)

    async def async_turn_off(self, **kwargs: Any) -> None:
        for membro in self._membri:
            await membro.async_turn_off(**kwargs)


async def test_gruppo_di_un_integrazione_rimesso_e_subito_di_nuovo_nel_segnale(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Alfa e beta spente; verde fisso sul gruppo dell'integrazione; il segnale finisce e
    riparte nello stesso istante (Solo Allerte e subito Tutti gli Stati): lo spegnimento
    del gruppo che viene dalla rimessa non è «spento a mano», il segnale continua (prima
    andava in pausa lasciando il verde). Un gruppo spento a mano va invece in pausa."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    alfa, beta = LampadinaVera("alfa", False), LampadinaVera("beta", False)
    gruppo = GruppoIntegrazione([alfa, beta])
    await (await aggiungi_con_piattaforme(hass))("light", [alfa, beta, gruppo])
    await hass.async_block_till_done()
    assert hass.states.get("light.zgruppo").attributes["group_entities"] == [ALFA, BETA]
    _vmc(hass, "bianco", "Velocità 1")
    segnale = await banco()
    await _accendi(hass, "light.zgruppo")
    assert hass.states.get(ALFA).state == STATE_ON
    await _avanza(hass, freezer, 10)
    segnale.imposta({OGGETTO_STATI: SOLO_ALLERTE})
    segnale.imposta({OGGETTO_STATI: TUTTI_GLI_STATI})
    await hass.async_block_till_done()
    assert segnale.pausa is None
    assert segnale.fotografia is not None
    await _avanza(hass, freezer, 10)
    await hass.services.async_call(
        "light", "turn_off", {"entity_id": "light.zgruppo"}, blocking=True
    )
    await hass.async_block_till_done()
    assert segnale.pausa is not None
    assert hass.states.get(ALFA).state == hass.states.get(BETA).state == STATE_OFF
