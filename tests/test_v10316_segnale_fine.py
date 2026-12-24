"""10.3.16: il Segnale Luminoso alla fine del segnale e della Prova (verifica del 24-12-2026).

Il proprietario ha premuto «Prova Segnale Luminoso» con un gruppo Hue (una stanza di 11
lampadine, spente, Invio Segnale Luminoso su OFF): alla fine della Prova le lampadine sono
tornate spente (una chiamata per lampadina), ma 4 s dopo il bridge Hue ha detto che il
Lampadario era di nuovo acceso, senza nessuna chiamata di Home Assistant: era rimasto
sull'ultimo battito del lampeggio viola (6 %), arrivato dopo lo spegnimento (o lo spegnimento
si era perso). Il motore della 10.3.15, finito il segnale, non guardava più la lampadina, che
restava viola al 6 %. Lo stesso alla fine della fascia oraria, con «Solo Allerte» a fine
allerta, scegliendo un'altra lampadina, con Invio su OFF e con il Panic Button.

1. Un battito ancora in volo non arriva più dopo la chiamata che rimette la lampadina com'era:
   ogni chiamata alla lampadina parte dopo quelle del segnale ancora in corso alla stessa
   lampadina (anche al suo gruppo).
2. Per ``VIGILANZA_SECONDI`` dopo la chiamata che la rimette com'era (o la spegne), la
   lampadina che torna a un colore mandato dal segnale si rimette com'era, al massimo
   ``CORREZIONI_MAX`` volte.

Ogni prova ``test_*`` qui sotto non passa sulla 10.3.15 (86cdc09) e passa con la 10.3.16,
tranne quelle con «controllo» nel nome, che passano su tutte e due.

«Dal bridge» = lo stato che l'integrazione scrive senza un servizio di Home Assistant
(``async_write_ha_state``), come fa Hue quando il bridge dice lo stato vero della lampadina.
"""

from __future__ import annotations

import asyncio
from datetime import timedelta
from typing import Any

import pytest
from homeassistant.const import STATE_OFF, STATE_ON
from homeassistant.core import HomeAssistant, State

import custom_components.vmc_master  # noqa: F401  # prima delle fixture (vedi conftest)
from custom_components.vmc_master.nativa.assemblaggio import aggiungi_con_piattaforme
from custom_components.vmc_master.nativa.segnale import (
    CORREZIONI_MAX,
    OGGETTO_INVIO,
    OGGETTO_LAMPADINA,
    OGGETTO_PROVA,
    OGGETTO_STATI,
    SOLO_ALLERTE,
    VERDE,
    VIGILANZA_SECONDI,
    VIOLA,
    mostra_il_colore,
    rese_hue,
)
from tests.test_v103_segnale_luminoso import (  # noqa: F401  (banco: fixture)
    _ora,
    _vmc,
    banco,
)
from tests.test_v10311_segnale import (
    ALFA,
    ARANCIO,
    BETA,
    ZGRUPPO,
    Lampadina,
    _accendi,
    _com_e,
    _della,
    _fine_fascia,
    _gira,
    _gruppo_zigbee,
    _lampadine,
    _segnale,
    _testo_del_segnale,
)

VIOLA_HS = (275.294, 100.0)
"""Il viola del segnale (150, 0, 255) come lo scrive una lampadina in hs."""
BASSA = 15  # 6 %: il punto basso del lampeggio con la Luminosità 60
VERDE_LIME = (90.0, 80.0)  # un colore che non è del segnale


async def _scegli(hass: HomeAssistant, lampadina: str) -> None:
    await hass.services.async_call(
        "select",
        "select_option",
        {"entity_id": _della("select", OGGETTO_LAMPADINA), "option": lampadina},
        blocking=True,
    )
    for _giro in range(20):
        await asyncio.sleep(0)


async def _prova(hass: HomeAssistant, freezer) -> None:
    """Prova premuta e finita (24 s), più 2 s."""
    await hass.services.async_call(
        "button", "press", {"entity_id": _della("button", OGGETTO_PROVA)}, blocking=False
    )
    await _gira(hass, freezer, 26.0)
    assert _testo_del_segnale(hass) == "Spento"


def _dal_bridge(vera: Lampadina, **attributi: Any) -> None:
    """Il bridge dice lo stato vero della lampadina: l'ultimo battito viola al 6 %."""
    vera.dalla_sua_app(
        **{"is_on": True, "hs_color": VIOLA_HS, "brightness": BASSA, **attributi}
    )


async def _banco_prova(hass: HomeAssistant, banco, gruppo: bool, accese: bool = False) -> dict[str, Lampadina]:
    vere = await _lampadine(hass, alfa=accese, beta=accese, gamma=accese)
    if gruppo:
        await _gruppo_zigbee(hass, list(vere.values()))
    _vmc(hass, "bianco", "Velocità 1")
    await banco()
    await _scegli(hass, ZGRUPPO if gruppo else ALFA)
    return vere


# ======================================================================================
# 1. La Prova del proprietario
# ======================================================================================
@pytest.mark.parametrize("gruppo", [True, False], ids=["gruppo", "sola"])
async def test_prova_lampadina_riaccesa_dal_bridge_dopo_la_fine(
    hass: HomeAssistant, banco, freezer, gruppo: bool
) -> None:
    """Lampadine spente, Invio OFF, Prova (con un gruppo di un'integrazione come la stanza Hue
    del proprietario, o con alfa sola): alla fine tutto spento; 4 s dopo il bridge dice alfa
    accesa viola al 6 %: entro 1 s alfa è di nuovo spenta e resta spenta. 10.3.15: restava
    viola al 6 %."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    vere = await _banco_prova(hass, banco, gruppo)
    await _prova(hass, freezer)
    assert all(_com_e(hass, l) == (STATE_OFF,) for l in vere)
    await _gira(hass, freezer, 4.0)
    _dal_bridge(vere[ALFA])
    await _gira(hass, freezer, 1.0)
    assert _com_e(hass, ALFA) == (STATE_OFF,)
    await _gira(hass, freezer, 20.0)
    assert all(_com_e(hass, l) == (STATE_OFF,) for l in vere)
    assert _testo_del_segnale(hass) == "Spento"


async def test_prova_lampadina_accesa_riaccesa_dal_bridge_torna_com_era(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Gemella con le lampadine accese (arancio tenue) prima della Prova: alla fine tornano
    arancio; alfa detta viola al 6 % dal bridge 4 s dopo torna arancio. 10.3.15: restava viola."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    vere = await _banco_prova(hass, banco, gruppo=True, accese=True)
    await _prova(hass, freezer)
    assert all(_com_e(hass, l) == (STATE_ON, "hs", ARANCIO, 128) for l in vere)
    await _gira(hass, freezer, 4.0)
    _dal_bridge(vere[ALFA])
    await _gira(hass, freezer, 1.0)
    assert _com_e(hass, ALFA) == (STATE_ON, "hs", ARANCIO, 128)


class LampadinaColoreLento(Lampadina):
    """Un comando con il colore impiega 0,9 s, uno spegnimento 0,1 s (come le lampadine che
    mandano colore e luminosità in più passi): due comandi in volo insieme si superano."""

    async def async_turn_on(self, **kwargs: Any) -> None:
        self.ritardo = 0.9
        await super().async_turn_on(**kwargs)

    async def async_turn_off(self, **kwargs: Any) -> None:
        self.ritardo = 0.1
        await super().async_turn_off(**kwargs)


async def test_prova_battito_in_volo_non_supera_lo_spegnimento(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Alfa sola, spenta, con i comandi a colori lenti; Invio OFF, Prova: lo spegnimento che la
    rimette com'era parte quando l'ultimo battito viola ha risposto e alfa resta spenta, senza
    passare dal viola dopo la fine. 10.3.15: lo spegnimento partiva subito, arrivava prima del
    battito e alfa restava viola al 6 %."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    vera = LampadinaColoreLento("alfa", False)
    await (await aggiungi_con_piattaforme(hass))("light", [vera])
    await hass.async_block_till_done()
    _vmc(hass, "bianco", "Velocità 1")
    await banco()
    await _scegli(hass, ALFA)
    await hass.services.async_call(
        "button", "press", {"entity_id": _della("button", OGGETTO_PROVA)}, blocking=False
    )
    await _gira(hass, freezer, 24.0)
    while _testo_del_segnale(hass) != "Spento":
        await _gira(hass, freezer, 0.05)
    viste: list[tuple[Any, ...]] = []
    for _ in range(200):
        await _gira(hass, freezer, 0.05)
        viste.append(_com_e(hass, ALFA))
    primo_off = viste.index((STATE_OFF,))
    assert all(v == (STATE_OFF,) for v in viste[primo_off:])  # spenta, e resta spenta
    servizi = [s for _t, s, _kw in vera.tempi]
    fine_battito = vera.tempi[servizi.index("turn_off") - 1][0] + timedelta(seconds=0.9)
    assert vera.tempi[servizi.index("turn_off")][0] >= fine_battito


# ======================================================================================
# 2. Gemelle nel funzionamento normale
# ======================================================================================
@pytest.mark.parametrize(
    "fine", ["fascia", "invio_off", "panico", "solo_allerte", "altra_lampadina"]
)
async def test_segnale_lampadina_riaccesa_dal_bridge_dopo_la_fine(
    hass: HomeAssistant, banco, freezer, fine: str
) -> None:
    """Gruppo di un'integrazione (alfa e beta spente), VMC OFF-Line (viola lampeggio), Invio
    ON; il segnale finisce: fine della fascia, «Solo Allerte» con la VMC di nuovo ON-Line e
    un'altra lampadina scelta (le lampadine tornano com'erano: spente), Invio su OFF o Panic
    Button (si spengono). 4 s dopo il bridge dice alfa accesa viola al 6 %: entro 1 s alfa è
    di nuovo spenta. 10.3.15: restava viola al 6 %."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    vere = await _lampadine(hass, alfa=False, beta=False, gamma=False)
    await _gruppo_zigbee(hass, [vere[ALFA], vere[BETA]])
    _vmc(hass, "grigio", "Velocità 1")
    await banco()
    await _accendi(hass, ZGRUPPO)
    await _gira(hass, freezer, 5.0)
    assert _testo_del_segnale(hass) == "Viola, lampeggio veloce"
    segnale = _segnale(hass)
    if fine == "fascia":
        _fine_fascia(hass)
    elif fine == "invio_off":
        await hass.services.async_call(
            "switch", "turn_off", {"entity_id": _della("switch", OGGETTO_INVIO)}, blocking=False
        )
    elif fine == "panico":
        segnale.agganci()["bottone_panico"]({})
    elif fine == "solo_allerte":
        segnale.imposta({OGGETTO_STATI: SOLO_ALLERTE})
        _vmc(hass, "bianco", "Velocità 1")
    else:
        await _scegli(hass, "light.gamma")
    await _gira(hass, freezer, 2.0)
    assert _com_e(hass, ALFA) == (STATE_OFF,)
    assert _com_e(hass, BETA) == (STATE_OFF,)
    await _gira(hass, freezer, 4.0)
    _dal_bridge(vere[ALFA])
    await _gira(hass, freezer, 1.0)
    assert _com_e(hass, ALFA) == (STATE_OFF,)
    await _gira(hass, freezer, 20.0)
    assert _com_e(hass, ALFA) == (STATE_OFF,)
    assert _com_e(hass, BETA) == (STATE_OFF,)


# ======================================================================================
# 3. Limiti
# ======================================================================================
async def test_al_massimo_correzioni_max_volte(hass: HomeAssistant, banco, freezer) -> None:
    """Alfa sola, Prova finita: il bridge la ridice viola al 6 % 5 volte, ogni 1 s; la VMC la
    rispegne le prime ``CORREZIONI_MAX`` (3), poi resta com'è. 10.3.15: nessuna."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    vere = await _banco_prova(hass, banco, gruppo=False)
    await _prova(hass, freezer)
    spente = 0
    for _volta in range(5):
        _dal_bridge(vere[ALFA])
        await _gira(hass, freezer, 1.0)
        spente += _com_e(hass, ALFA) == (STATE_OFF,)
    assert spente == CORREZIONI_MAX
    assert _com_e(hass, ALFA) == (STATE_ON, "hs", VIOLA_HS, BASSA)


async def test_controllo_dopo_la_vigilanza_resta(hass: HomeAssistant, banco, freezer) -> None:
    """Controllo: alfa sola, Prova finita; ``VIGILANZA_SECONDI`` + 1 s dopo qualcuno la accende
    viola al 6 % (la sua app): resta così."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    vere = await _banco_prova(hass, banco, gruppo=False)
    await _prova(hass, freezer)
    await _gira(hass, freezer, VIGILANZA_SECONDI + 1.0)
    _dal_bridge(vere[ALFA])
    await _gira(hass, freezer, 2.0)
    assert _com_e(hass, ALFA) == (STATE_ON, "hs", VIOLA_HS, BASSA)


@pytest.mark.parametrize("gruppo", [True, False], ids=["gruppo", "sola"])
async def test_controllo_accesa_con_un_altro_colore_resta(
    hass: HomeAssistant, banco, freezer, gruppo: bool
) -> None:
    """Controllo: Prova finita; 4 s dopo l'utente accende alfa con un colore che non è del
    segnale (verde-lime all'80 %, dalla sua app): resta così."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    vere = await _banco_prova(hass, banco, gruppo)
    await _prova(hass, freezer)
    await _gira(hass, freezer, 4.0)
    _dal_bridge(vere[ALFA], hs_color=VERDE_LIME, brightness=204)
    await _gira(hass, freezer, 2.0)
    assert _com_e(hass, ALFA) == (STATE_ON, "hs", VERDE_LIME, 204)


async def test_controllo_nuovo_segnale_sulla_lampadina(hass: HomeAssistant, banco, freezer) -> None:
    """Controllo: alfa sola, Prova finita, poi Invio su ON con la VMC OFF-Line: il segnale
    riparte (viola lampeggio) e la vigilanza non lo ferma: alfa lampeggia fra 60 % e 6 %."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    await _banco_prova(hass, banco, gruppo=False)
    await _prova(hass, freezer)
    _vmc(hass, "grigio", "Velocità 1")
    await hass.services.async_call(
        "switch", "turn_on", {"entity_id": _della("switch", OGGETTO_INVIO)}, blocking=False
    )
    viste = set()
    for _ in range(40):
        await _gira(hass, freezer, 0.1)
        viste.add(_com_e(hass, ALFA))
    assert _testo_del_segnale(hass) == "Viola, lampeggio veloce"
    assert {(STATE_ON, "hs", VIOLA_HS, 153), (STATE_ON, "hs", VIOLA_HS, BASSA)} <= viste


# ======================================================================================
# 4. Che cosa vale come un colore del segnale dopo la fine (``mostra_il_colore``)
# ======================================================================================
BATTITO_BASSO = {"entity_id": ALFA, "rgb_color": list(VIOLA), "brightness_pct": 6}
VERDE_FISSO = {"entity_id": ALFA, "rgb_color": list(VERDE), "brightness_pct": 60}
RESPIRO = {**VERDE_FISSO, "transition": 1.5}
VERDE_GAMUT_B = rese_hue(VERDE)[1]  # (66.4, 73.7): lontano dal verde, è come lo rende una «B»


@pytest.mark.parametrize(
    ("stato", "attributi", "dati", "gamut", "atteso"),
    [
        # il battito viola al 6 % detto dal bridge (la Prova del 24-12-2026)
        (STATE_ON, {"color_mode": "hs", "hs_color": VIOLA_HS, "brightness": BASSA},
         BATTITO_BASSO, None, True),
        (STATE_ON, {"color_mode": "xy", "hs_color": VIOLA_HS, "brightness": 16},
         BATTITO_BASSO, None, True),
        # il verde come lo rende una Hue «gamut B», con il gamut non ancora ricordato o sì
        (STATE_ON, {"color_mode": "xy", "hs_color": VERDE_GAMUT_B, "brightness": 153},
         VERDE_FISSO, None, True),
        (STATE_ON, {"color_mode": "xy", "hs_color": VERDE_GAMUT_B, "brightness": 153},
         VERDE_FISSO, 1, True),
        (STATE_ON, {"color_mode": "hs", "hs_color": VERDE_GAMUT_B, "brightness": 153},
         VERDE_FISSO, None, False),
        # nel respiro qualsiasi luminosità (di passaggio), senza transizione no
        (STATE_ON, {"color_mode": "hs", "hs_color": (110.6, 100.0), "brightness": 80},
         RESPIRO, None, True),
        (STATE_ON, {"color_mode": "hs", "hs_color": (110.6, 100.0), "brightness": 80},
         VERDE_FISSO, None, False),
        # accesa dalla sua app: con i colori di prima, senza colore, in bianco, un altro colore
        (STATE_ON, {"color_mode": "hs", "hs_color": ARANCIO, "brightness": 128},
         BATTITO_BASSO, None, False),
        (STATE_ON, {"color_mode": "hs", "hs_color": None, "brightness": None},
         BATTITO_BASSO, None, False),
        (STATE_ON, {"color_mode": "hs", "hs_color": VIOLA_HS, "brightness": None},
         BATTITO_BASSO, None, False),
        (STATE_ON, {"color_mode": "color_temp", "hs_color": (27.0, 57.0), "brightness": BASSA},
         BATTITO_BASSO, None, False),
        (STATE_ON, {"color_mode": "hs", "hs_color": VIOLA_HS, "brightness": 128},
         BATTITO_BASSO, None, False),
        (STATE_ON, {}, BATTITO_BASSO, None, False),
        # spenta; la chiamata che la rimette com'era (senza luminosità in %) non è un colore
        (STATE_OFF, {"color_mode": "hs", "hs_color": VIOLA_HS, "brightness": BASSA},
         BATTITO_BASSO, None, False),
        (STATE_ON, {"color_mode": "hs", "hs_color": VIOLA_HS, "brightness": BASSA},
         {"entity_id": ALFA, "rgb_color": list(VIOLA)}, None, False),
        (STATE_ON, {"color_mode": "hs", "hs_color": VIOLA_HS, "brightness": BASSA},
         {"entity_id": ALFA, "brightness_pct": 6}, None, False),
    ],
)
def test_mostra_il_colore(
    stato: str, attributi: dict[str, Any], dati: dict[str, Any], gamut: int | None, atteso: bool
) -> None:
    """La lampadina rimessa com'era si rimette di nuovo solo se mostra davvero un colore del
    segnale: accesa, a colori, con la tinta e la luminosità scritte e vicine (in xy anche come
    la rende una Hue; nel respiro qualsiasi luminosità). Con ``Chiamata.coerente`` (prima
    versione della correzione) valevano anche l'accensione senza colore e i colori di prima
    rimasti negli attributi (test_v1031: Invio su ON dopo averla riaccesa)."""
    assert mostra_il_colore(State(ALFA, stato, attributi), dati, gamut) is atteso


async def test_controllo_accesa_senza_colore_resta(hass: HomeAssistant, banco, freezer) -> None:
    """Controllo: alfa sola, Prova finita; 3 s dopo la sua app la accende e la lampadina dice
    prima solo «accesa» (senza tinta né luminosità), poi l'arancio tenue: resta accesa."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    vere = await _banco_prova(hass, banco, gruppo=False)
    await _prova(hass, freezer)
    await _gira(hass, freezer, 3.0)
    vere[ALFA].dalla_sua_app(is_on=True, hs_color=None, brightness=None)
    await _gira(hass, freezer, 0.5)
    assert _com_e(hass, ALFA) == (STATE_ON, "hs", None, None)
    vere[ALFA].dalla_sua_app(hs_color=ARANCIO, brightness=128)
    await _gira(hass, freezer, 2.0)
    assert _com_e(hass, ALFA) == (STATE_ON, "hs", ARANCIO, 128)

