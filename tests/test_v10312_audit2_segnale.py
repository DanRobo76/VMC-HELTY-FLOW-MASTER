"""10.3.12, seconda tornata dell'audit della 10.3.12 (agente A3): il Segnale Luminoso.

1. A3-N1 (resto di A3-R3): un bianco caldo chiesto da un'altra automazione (2000-2400 K) a una
   lampadina solo a colori (hs, xy, rgb, rgbw, rgbww: Home Assistant le manda il bianco
   convertito in colore, hs (29-31, 76-95)), o il solo canale bianco caldo di una rgbww, valeva
   ancora come il rosso o il giallo del segnale e il colore non si rimetteva (release 10.3.12:
   «Se un'altra automazione rende bianca la lampadina, la VMC ora rimette il colore del
   segnale»). Ora fra le ``TINTE_DEI_BIANCHI`` (20-40 gradi) nessun colore vale come un colore
   del segnale, a qualunque saturazione (seguito: con 20-45, la prima correzione, un giallo
   appena più arancio chiesto da un'altra automazione, che una Hue «gamut B» o «gamut C»
   mostra fra 42 e 45 gradi, valeva come un colore cambiato: un comando in più; i bianchi con
   la saturazione da 60 in su stanno fra 16 e 36 gradi). I controlli con le lampadine Hue «gamut A», «gamut B»
   e «gamut C» (il colore reso è il punto più vicino che la lampadina sa fare, come lo dice il
   bridge) provano che il rosso e il giallo resi dalle lampadine vere valgono ancora come il
   colore del segnale (nessuna correzione), come gli altri colori di «gamut A» (per loro la
   soglia di saturazione 60 della 10.3.12 resta).
2. A3-N2: una lampadina Hue «gamut B» (le prime Hue) mostra il verde del segnale come hs
   (66.4, 73.7) e l'azzurro come (241.7, 27.8) (il punto più vicino che sa fare, come lo dice
   il bridge): valevano come colori cambiati da altri, il colore si rimandava subito (un
   comando in più) e si consumavano le correzioni (3 per colore: dopo il primo bianco di
   un'altra automazione gli altri non si correggevano più). Ora per una lampadina in xy vale
   come il colore del segnale anche il colore come lo mostra una lampadina Hue dei gamut A, B e
   C (``rese_hue``, entro ``TOLLERANZA_RESA``). I controlli: lo stesso colore su una lampadina
   in hs (che lo mostrerebbe pieno) e i bianchi su una «gamut B» si correggono. Seguito: vale
   anche un azzurro vicino chiesto da un'altra automazione (fino a 5 gradi), che una «gamut B»
   mostra fino a 8 dal suo azzurro (``TOLLERANZA_RESA`` 8,5, prima 5: un comando in più).
3. A3-N3: la chiamata che rimette com'era una lampadina rgb (``ripristino``: ``rgb_color`` e
   ``brightness`` della fotografia, senza ``brightness_pct``) era presa per un colore del
   segnale da ``Chiamata.coerente``: se lo stato che ne veniva aveva la tinta vicina alla
   fotografia e la luminosità cambiata, mentre un segnale nuovo era già partito, ``coerente``
   leggeva ``brightness_pct``: KeyError nell'ascolto dei cambi (errore nel log di Home
   Assistant, cambio della lampadina non gestito). Ora la chiamata senza ``brightness_pct`` è
   una lampadina rimessa com'era (come quelle senza ``rgb_color``). Dopo A3-N1 il caso
   trovato dall'audit (fotografia arancio, un bianco caldo di 2100 K) non arriva più alla riga
   sbagliata: le prove usano fotografie con un colore saturo fuori dalle tinte dei bianchi.
4. A3-N5 (testo): nella voce delle Spie (16) del Pannello Informazioni il Panic Button spegne
   la lampadina di [Invio Segnale Luminoso] «se mostra il segnale», ma dalla 10.3.12 (A3-R2)
   la spegne anche se mostra la Prova (come dice la voce 23): ora «se mostra il segnale o la
   Prova».

Ogni prova ``test_*`` qui sotto non passava sulla 10.3.12 di prima (544baef) e passava con la
correzione, tranne quelle con «controllo» nel nome e le 12 di ``test_giallo_vicino_reso_da_una_hue``
(10 casi) e ``test_giallo_vicino_d_altri_su_una_hue`` (2 casi), che passano su tutte e due: queste
provano che la prima correzione di A3-N1 (tinte dei bianchi 20-45) era sbagliata (non regressione),
non un difetto di 544baef (10.3.13, audit della 10.3.12 pubblicata, B3-N4: prima il commento le
lasciava fuori).

10.3.13 (audit della 10.3.12 pubblicata, B3-N1): il colore reso da una Hue vale solo per la
lampadina che lo mostra (il gamut che il motore riconosce dal colore scritto dopo un suo comando,
``gamut_riconosciuto``, e ricorda per lampadina): le prove di ``come_mandata`` con le rese lo
passano (vedi ``test_v10313_segnale.py``).
"""

from __future__ import annotations

from datetime import timedelta
from typing import Any

import pytest
from homeassistant.components.light import (
    ATTR_BRIGHTNESS,
    ATTR_HS_COLOR,
    ATTR_RGB_COLOR,
    ATTR_RGBW_COLOR,
    ATTR_RGBWW_COLOR,
    ATTR_XY_COLOR,
    ColorMode,
    LightEntity,
)
from homeassistant.const import STATE_ON
from homeassistant.core import Event, EventStateChangedData, HomeAssistant, State, callback
from homeassistant.helpers.event import async_track_state_change_event
from homeassistant.setup import async_setup_component
from homeassistant.util import color as color_util

import custom_components.vmc_master  # noqa: F401  # prima delle fixture (vedi conftest)
from custom_components.vmc_master.nativa import segnale
from custom_components.vmc_master.nativa.assemblaggio import aggiungi_con_piattaforme
from custom_components.vmc_master.nativa.segnale import (
    AZZURRO,
    GIALLO,
    ROSSO,
    SOLO_ALLERTE,
    VERDE,
    VIOLA,
    Chiamata,
    come_mandata,
    ripristino,
)
from tests.test_v101_voce_notifiche import (
    rete_finta,  # noqa: F401  # la fixture automatica (VMC finta, nessuna rete)
)
from tests.test_v1032_testi import _voce
from tests.test_v1037_segnale_lampadina import CNE
from tests.test_v103_segnale_luminoso import (  # noqa: F401  (banco: fixture)
    INVIO,
    IP,
    LAMPADINA,
    LUMINOSITA,
    STATI,
    _avanza,
    _ora,
    _scegli,
    _servizio,
    _testo,
    _vmc,
    banco,
)

GAMUT_HUE = {
    # i triangoli dei colori delle lampadine Hue, come li dice il bridge
    "A": color_util.GamutType(
        color_util.XYPoint(0.704, 0.296),
        color_util.XYPoint(0.2151, 0.7106),
        color_util.XYPoint(0.138, 0.08),
    ),
    "B": color_util.GamutType(
        color_util.XYPoint(0.675, 0.322),
        color_util.XYPoint(0.409, 0.518),
        color_util.XYPoint(0.167, 0.04),
    ),
    "C": color_util.GamutType(
        color_util.XYPoint(0.6915, 0.3083),
        color_util.XYPoint(0.17, 0.7),
        color_util.XYPoint(0.1532, 0.0475),
    ),
}

INDICE_GAMUT = {"A": 0, "B": 1, "C": 2}
"""10.3.13: l'indice del gamut in ``segnale.GAMUT_HUE`` (il gamut ricordato per la lampadina)."""

FISSI = {
    # colore fisso: Stato LED Interfaccia, velocità, testo del sensore, colore mandato
    "verde": ("bianco", "Velocità 1", "Verde fisso", VERDE),
    "azzurro": ("blu", "Velocità 2", "Azzurro fisso", AZZURRO),
    "rosso": ("rosso", "Velocità 2", "Rosso fisso", ROSSO),
    "giallo": ("giallo", "Velocità 1", "Giallo fisso", GIALLO),
}

MODI = {
    "hs": ColorMode.HS,
    "xy": ColorMode.XY,
    "rgb": ColorMode.RGB,
    "rgbw": ColorMode.RGBW,
    "rgbww": ColorMode.RGBWW,
}


class LampadinaAColori(LightEntity):
    """Una lampadina solo a colori, con un solo modo colore (``modo``), come quelle delle
    integrazioni: i servizi light.* passano dal livello di Home Assistant, che le converte il
    colore nel suo modo e le manda come colore anche il bianco chiesto in temperatura di colore
    (``color_temp_kelvin``: la lampadina non ha il modo temperatura). Con ``gamut`` (modo xy)
    rende il colore come un bridge Hue: il punto più vicino del suo triangolo dei colori, detto
    con 4 decimali. Di partenza accesa, arancio tenue (hs (30, 50)) a luminosità 128."""

    _attr_should_poll = False
    _attr_min_color_temp_kelvin = 2000
    _attr_max_color_temp_kelvin = 6535

    def __init__(self, oggetto: str, modo: ColorMode, gamut: str | None = None) -> None:
        self._attr_unique_id = f"audit2_{oggetto}"
        self.entity_id = f"light.{oggetto}"
        self._attr_name = oggetto
        self._attr_supported_color_modes = {modo}
        self._attr_color_mode = modo
        self._attr_is_on = True
        self._attr_brightness = 128
        self.gamut = None if gamut is None else GAMUT_HUE[gamut]
        self.chiamate: list[tuple[str, dict[str, Any]]] = []
        self._applica(nel_modo(modo, (30.0, 50.0)))

    def _applica(self, dati: dict[str, Any]) -> None:
        if ATTR_BRIGHTNESS in dati:
            self._attr_brightness = dati[ATTR_BRIGHTNESS]
        if ATTR_HS_COLOR in dati:
            self._attr_hs_color = tuple(dati[ATTR_HS_COLOR])
        if ATTR_XY_COLOR in dati:
            xy = tuple(dati[ATTR_XY_COLOR])
            if self.gamut is not None and not color_util.check_point_in_lamps_reach(
                xy, self.gamut
            ):
                xy = color_util.get_closest_point_to_point(xy, self.gamut)
            self._attr_xy_color = (round(xy[0], 4), round(xy[1], 4))
        if ATTR_RGB_COLOR in dati:
            self._attr_rgb_color = tuple(dati[ATTR_RGB_COLOR])
        if ATTR_RGBW_COLOR in dati:
            self._attr_rgbw_color = tuple(dati[ATTR_RGBW_COLOR])
        if ATTR_RGBWW_COLOR in dati:
            self._attr_rgbww_color = tuple(dati[ATTR_RGBWW_COLOR])
        self._attr_is_on = True

    async def async_turn_on(self, **kwargs: Any) -> None:
        self.chiamate.append(("turn_on", kwargs))
        self._applica(kwargs)
        self.async_write_ha_state()

    async def async_turn_off(self, **kwargs: Any) -> None:
        self.chiamate.append(("turn_off", kwargs))
        self._attr_is_on = False
        self.async_write_ha_state()

    def dalla_sua_app(self, **dati: Any) -> None:
        """Cambiata fuori da Home Assistant (la sua app, una breve mancanza di corrente):
        l'integrazione scrive lo stato nuovo, senza una chiamata (entro 5 s dall'ultima
        chiamata Home Assistant gli dà il Context di quella)."""
        self._applica(dati)
        self.async_write_ha_state()


def nel_modo(modo: ColorMode, hs: tuple[float, float]) -> dict[str, Any]:
    """Il colore ``hs`` come lo riceve una lampadina con il solo ``modo`` (le conversioni di
    Home Assistant)."""
    rgb = color_util.color_hs_to_RGB(*hs)
    return {
        ColorMode.HS: {ATTR_HS_COLOR: hs},
        ColorMode.XY: {ATTR_XY_COLOR: color_util.color_hs_to_xy(*hs)},
        ColorMode.RGB: {ATTR_RGB_COLOR: rgb},
        ColorMode.RGBW: {ATTR_RGBW_COLOR: color_util.color_rgb_to_rgbw(*rgb)},
        ColorMode.RGBWW: {ATTR_RGBWW_COLOR: color_util.color_rgb_to_rgbww(*rgb, 2000, 6535)},
    }[modo]


def resa_hue(colore: tuple[int, int, int], gamut: str) -> tuple[float, float]:
    """Il colore ``colore`` del segnale come lo mostra una lampadina Hue del ``gamut``: Home
    Assistant lo manda in xy (3 decimali), il bridge lo porta al punto più vicino che la
    lampadina sa fare."""
    xy = color_util.color_RGB_to_xy(*colore)
    if not color_util.check_point_in_lamps_reach(xy, GAMUT_HUE[gamut]):
        xy = color_util.get_closest_point_to_point(xy, GAMUT_HUE[gamut])
    return color_util.color_xy_to_hs(round(xy[0], 4), round(xy[1], 4))


def _hs(hass: HomeAssistant, lampadina: str) -> tuple[float, float]:
    return tuple(hass.states.get(lampadina).attributes["hs_color"])


def _storia(hass: HomeAssistant, lampadina: str) -> list[tuple[float, float] | None]:
    """I colori (hs) di ogni stato nuovo di ``lampadina`` da adesso (il colore rimesso dal
    segnale arriva subito dopo quello scritto da altri)."""
    storia: list[tuple[float, float] | None] = []

    @callback
    def annota(evento: Event[EventStateChangedData]) -> None:
        if (nuovo := evento.data["new_state"]) is not None:
            hs = nuovo.attributes.get("hs_color")
            storia.append(None if hs is None else tuple(hs))

    async_track_state_change_event(hass, [lampadina], annota)
    return storia


def _turn_on(lampadina: LampadinaAColori) -> int:
    return sum(servizio == "turn_on" for servizio, _dati in lampadina.chiamate)


async def _fisso(
    hass: HomeAssistant, banco, freezer, lampadine: list[LampadinaAColori], scelta: str,
    fisso: str
):
    """Le lampadine in Home Assistant, il colore fisso ``fisso`` (al 60 %, luminosità 153)
    sulla lampadina (o sul gruppo) ``scelta``."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    await (await aggiungi_con_piattaforme(hass))("light", lampadine)
    await hass.async_block_till_done()
    led, velocita, testo, _colore = FISSI[fisso]
    _vmc(hass, led, velocita)
    segnale = await banco()
    await _scegli(hass, LAMPADINA, scelta)
    await _servizio(hass, "switch", "turn_on", INVIO)
    assert _testo(hass) == testo
    return segnale


def _vicino(hs: tuple[float, float], colore: tuple[int, int, int]) -> bool:
    """Per la prova: la lampadina mostra ``colore`` (tinta entro 1 grado, saturazione da 99)."""
    tinta = color_util.color_RGB_to_hs(*colore)[0]
    distanza = abs(hs[0] - tinta) % 360
    return min(distanza, 360 - distanza) <= 1 and hs[1] >= 99


# ============================================ 1. A3-N1: i bianchi caldi non sono un colore
# (2000 K sul rosso escluso: la sua tinta, 30.6 gradi, era già oltre i 30 della tolleranza)
BIANCHI_CALDI = [
    (kelvin, fisso)
    for kelvin in (2000, 2200, 2400)
    for fisso in ("rosso", "giallo")
    if (kelvin, fisso) != (2000, "rosso")
]


@pytest.mark.parametrize("modo", list(MODI))
@pytest.mark.parametrize(("kelvin", "fisso"), BIANCHI_CALDI)
async def test_bianco_caldo_d_altri_rimette_il_colore(
    hass: HomeAssistant, banco, freezer, modo: str, kelvin: int, fisso: str
) -> None:
    """Lampadina sola (``_luce_cambiata``): 10 s dopo il colore fisso un'altra automazione
    chiede alla lampadina un bianco caldo (``color_temp_kelvin``, la luminosità resta): Home
    Assistant glielo manda come colore (hs (29-31, 76-95)); il colore del segnale si rimette
    (una correzione). Prima valeva come il rosso o il giallo e la lampadina restava bianca."""
    alfa = LampadinaAColori("alfa", MODI[modo])
    segnale = await _fisso(hass, banco, freezer, [alfa], alfa.entity_id, fisso)
    colore = FISSI[fisso][3]
    await _avanza(hass, freezer, 10)
    assert _turn_on(alfa) == 1
    storia = _storia(hass, alfa.entity_id)
    await _servizio(hass, "light", "turn_on", alfa.entity_id, color_temp_kelvin=kelvin)
    await _avanza(hass, freezer, 1)
    bianco = storia[0]  # il bianco come lo scrive Home Assistant: tinta 29-31, saturazione da 75
    assert 29 <= bianco[0] <= 31 and bianco[1] >= 75, bianco
    assert len(storia) == 2 and _vicino(storia[1], colore)
    assert _turn_on(alfa) == 3  # il segnale, l'altra automazione, il colore rimesso
    assert segnale._correzioni == {alfa.entity_id: 1}  # noqa: SLF001
    assert _vicino(_hs(hass, alfa.entity_id), colore)
    assert hass.states.get(alfa.entity_id).attributes["brightness"] == 153


@pytest.mark.parametrize(
    ("rgbww", "fisso"),
    [((0, 0, 0, 0, 255), "giallo"), ((0, 0, 0, 36, 201), "giallo"), ((0, 0, 0, 36, 201), "rosso")],
    ids=["caldo-giallo", "quasi_caldo-giallo", "quasi_caldo-rosso"],
)
async def test_canale_bianco_caldo_di_una_rgbww(
    hass: HomeAssistant, banco, freezer, rgbww: tuple[int, ...], fisso: str
) -> None:
    """Un'altra automazione accende il solo bianco caldo di una rgbww (hs (30.6, 94.5)), o
    quasi (hs (29.8, 83.1)): il colore si rimette. Prima valeva come il giallo e (il quasi
    caldo, entro 30 gradi) come il rosso."""
    alfa = LampadinaAColori("alfa", ColorMode.RGBWW)
    segnale = await _fisso(hass, banco, freezer, [alfa], alfa.entity_id, fisso)
    await _avanza(hass, freezer, 10)
    await _servizio(hass, "light", "turn_on", alfa.entity_id, rgbww_color=list(rgbww))
    await _avanza(hass, freezer, 1)
    assert _turn_on(alfa) == 3
    assert segnale._correzioni == {alfa.entity_id: 1}  # noqa: SLF001
    assert _vicino(_hs(hass, alfa.entity_id), FISSI[fisso][3])


async def test_bianco_caldo_scritto_dalla_lampadina_entro_5_s(
    hass: HomeAssistant, banco, freezer
) -> None:
    """``Chiamata.coerente``: 1 s dopo il giallo del segnale la lampadina rgb scrive da sola un
    bianco caldo di 2200 K (una breve mancanza di corrente che Home Assistant non vede): lo
    stato porta il Context della chiamata del segnale ma non è il giallo mandato, il giallo si
    rimette. Prima valeva come «nostro» e la lampadina restava bianca."""
    alfa = LampadinaAColori("alfa", ColorMode.RGB)
    segnale = await _fisso(hass, banco, freezer, [alfa], alfa.entity_id, "giallo")
    await _avanza(hass, freezer, 1)
    alfa.dalla_sua_app(rgb_color=color_util.color_temperature_to_rgb(2200))
    await hass.async_block_till_done()
    await _avanza(hass, freezer, 1)
    assert _turn_on(alfa) == 2  # il segnale e il giallo rimesso
    assert segnale._correzioni == {alfa.entity_id: 1}  # noqa: SLF001
    assert _vicino(_hs(hass, alfa.entity_id), GIALLO)


async def test_lampadina_del_gruppo_resa_bianco_caldo(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Gruppo di Home Assistant [alfa (rgb), beta (xy)] (``_rimanda``): un'altra automazione
    chiede ad alfa 2400 K: il rosso si rimette su alfa, beta resta rossa."""
    assert await async_setup_component(
        hass,
        "light",
        {"light": [{"platform": "group", "name": "gruppo", "entities": ["light.alfa",
                                                                          "light.beta"]}]},
    )
    alfa = LampadinaAColori("alfa", ColorMode.RGB)
    beta = LampadinaAColori("beta", ColorMode.XY)
    segnale = await _fisso(hass, banco, freezer, [alfa, beta], "light.gruppo", "rosso")
    await _avanza(hass, freezer, 10)
    assert (_turn_on(alfa), _turn_on(beta)) == (1, 1)
    await _servizio(hass, "light", "turn_on", alfa.entity_id, color_temp_kelvin=2400)
    await _avanza(hass, freezer, 1)
    assert (_turn_on(alfa), _turn_on(beta)) == (3, 1)
    assert segnale._correzioni == {alfa.entity_id: 1}  # noqa: SLF001
    assert _vicino(_hs(hass, alfa.entity_id), ROSSO)
    assert _vicino(_hs(hass, beta.entity_id), ROSSO)


@pytest.mark.parametrize(
    ("gamut", "fisso"),
    [
        (gamut, fisso)
        for gamut in ("A", "B", "C")
        for fisso in ("rosso", "giallo", "verde", "azzurro")
        if gamut != "B" or fisso in ("rosso", "giallo")
    ],
)
async def test_controllo_colore_reso_dalle_hue_nessuna_correzione(
    hass: HomeAssistant, banco, freezer, gamut: str, fisso: str
) -> None:
    """Controllo: il colore fisso su una lampadina Hue (xy): la lampadina mostra il colore che
    sa fare (rosso «gamut A» hs (359.3, 100), «gamut B» (16.5, 100), «gamut C» (10.1, 100);
    giallo (51.7, 99.6), (49.1, 78), (49.3, 79); azzurro «gamut A» (188.4, 72.5)...), che vale
    come il colore mandato: un solo comando in 30 s, nessuna correzione."""
    alfa = LampadinaAColori("alfa", ColorMode.XY, gamut)
    segnale = await _fisso(hass, banco, freezer, [alfa], alfa.entity_id, fisso)
    await _avanza(hass, freezer, 30)
    assert hass.states.get(alfa.entity_id).state == STATE_ON
    assert _hs(hass, alfa.entity_id) == pytest.approx(resa_hue(FISSI[fisso][3], gamut), abs=1)
    assert _turn_on(alfa) == 1
    assert segnale._correzioni == {}  # noqa: SLF001


def resa_di(hs: tuple[float, float], gamut: str) -> tuple[float, float]:
    """Il colore ``hs`` chiesto da un'altra automazione come lo mostra una lampadina Hue del
    ``gamut`` (Home Assistant lo manda in xy, il bridge lo porta nel triangolo)."""
    xy = color_util.color_hs_to_xy(*hs)
    if not color_util.check_point_in_lamps_reach(xy, GAMUT_HUE[gamut]):
        xy = color_util.get_closest_point_to_point(xy, GAMUT_HUE[gamut])
    return color_util.color_xy_to_hs(round(xy[0], 4), round(xy[1], 4))


@pytest.mark.parametrize(
    ("gamut", "spostamento", "saturazione"),
    [
        (gamut, dh, s)
        for gamut in ("B", "C")
        for dh, s in ((-6, 95), (-6, 100), (-5, 95), (-5, 100), (-4, 100))
    ],
)
def test_giallo_vicino_reso_da_una_hue(gamut: str, spostamento: int, saturazione: int) -> None:
    """A3-N1, seguito: un giallo appena più arancio (da 4 a 6 gradi meno del giallo del
    segnale) chiesto da un'altra automazione a una Hue «gamut B» o «gamut C» (la più diffusa):
    la lampadina lo mostra fra 42 e 45 gradi (hs (42.3, 81.2)... (44.9, 80.8)), lontano dai
    bianchi, e vale come il giallo (su una lampadina che mostra i colori pieni vale entro 30
    gradi). Con le tinte dei bianchi fino a 45 gradi (prima correzione di A3-N1) valeva come un
    colore cambiato: un comando in più. Passa anche su 544baef (da 75 di saturazione valeva)."""
    tinta = color_util.color_RGB_to_hs(*GIALLO)[0] + spostamento
    resa = resa_di((tinta, saturazione), gamut)
    assert 42 <= resa[0] <= 45 and resa[1] >= 80, resa
    stato = State("light.alfa", STATE_ON, {"color_mode": "xy", "hs_color": resa, "brightness": 153})
    assert come_mandata(stato, GIALLO, 60) is True


@pytest.mark.parametrize("gamut", ["B", "C"])
async def test_giallo_vicino_d_altri_su_una_hue(
    hass: HomeAssistant, banco, freezer, gamut: str
) -> None:
    """A3-N1, seguito: giallo fisso su una Hue; 10 s dopo un'altra automazione chiede un giallo
    appena più arancio (hs (45.8, 98), 6 gradi meno), che la lampadina mostra a 42-43 gradi:
    vale come il giallo, nessuna correzione (il comando del segnale e quello dell'automazione)."""
    alfa = LampadinaAColori("alfa", ColorMode.XY, gamut)
    segnale = await _fisso(hass, banco, freezer, [alfa], alfa.entity_id, "giallo")
    await _avanza(hass, freezer, 10)
    tinta = color_util.color_RGB_to_hs(*GIALLO)[0] - 6
    await _servizio(hass, "light", "turn_on", alfa.entity_id, hs_color=[tinta, 98])
    await _avanza(hass, freezer, 3)
    assert 42 <= _hs(hass, alfa.entity_id)[0] <= 45
    assert _turn_on(alfa) == 2
    assert segnale._correzioni == {}  # noqa: SLF001
    assert _testo(hass) == "Giallo fisso"


# ================================== 2. A3-N2: il colore come lo mostra una Hue «gamut B»
@pytest.mark.parametrize("fisso", ["verde", "azzurro"])
def test_colore_reso_da_una_hue_gamut_b(fisso: str) -> None:
    """``come_mandata`` (e ``colore_vicino``, che usa anche ``Chiamata.coerente``): il verde
    (66.4, 73.7) e l'azzurro (241.7, 27.8) di una Hue «gamut B» in xy valgono come quelli
    mandati. Prima no (44 e 56 gradi dalla tinta mandata, l'azzurro con saturazione 28).
    10.3.13 (B3-N1): il motore riconosce dalla resa il gamut della lampadina e lo ricorda."""
    resa = resa_hue(FISSI[fisso][3], "B")
    stato = State("light.alfa", STATE_ON, {"color_mode": "xy", "hs_color": resa, "brightness": 153})
    gamut = segnale.gamut_riconosciuto(resa, FISSI[fisso][3])
    assert gamut == INDICE_GAMUT["B"]
    assert come_mandata(stato, FISSI[fisso][3], 60, gamut) is True


@pytest.mark.parametrize(
    ("gamut", "colore"),
    [
        (gamut, colore)
        for gamut in ("A", "B", "C")
        for colore in (VERDE, AZZURRO, ROSSO, GIALLO, VIOLA)
        if gamut != "B" or colore not in (VERDE, AZZURRO)
    ],
)
def test_controllo_colori_resi_dalle_hue(gamut: str, colore: tuple[int, int, int]) -> None:
    """Controllo: gli altri colori del segnale resi dalle Hue valevano già (e valgono ancora)
    come quelli mandati. 10.3.13 (B3-N1, B3-N3): il rosso «gamut B» (16.5, 100), fra le tinte
    dei bianchi 15-40, con il gamut riconosciuto dalla resa (gli altri non lo dicono)."""
    resa = resa_hue(colore, gamut)
    stato = State("light.alfa", STATE_ON, {"color_mode": "xy", "hs_color": resa, "brightness": 153})
    assert come_mandata(stato, colore, 60, segnale.gamut_riconosciuto(resa, colore)) is True


@pytest.mark.parametrize(
    ("modo", "hs", "colore"),
    [
        ("hs", (66.38, 73.72), VERDE),  # il verde «gamut B» su una lampadina in hs
        ("rgb", (241.69, 27.84), AZZURRO),  # l'azzurro «gamut B» su una lampadina rgb
        ("xy", color_util.color_temperature_to_hs(10000), AZZURRO),  # bianchi freddi
        ("xy", color_util.color_temperature_to_hs(12000), AZZURRO),
        ("xy", color_util.color_temperature_to_hs(8000), AZZURRO),
        ("xy", (66.38, 40.0), VERDE),  # un verde chiaro: lontano dal verde «gamut B»
    ],
)
def test_controllo_colore_reso_solo_in_xy_e_mai_un_bianco(
    modo: str, hs: tuple[float, float], colore: tuple[int, int, int]
) -> None:
    """Controllo: il colore reso da una Hue vale solo per una lampadina in xy (una lampadina in
    hs o rgb mostra il colore pieno) e un bianco freddo non vale come l'azzurro «gamut B»
    (10.3.13: anche con la «gamut B» ricordata per la lampadina)."""
    stato = State("light.alfa", STATE_ON, {"color_mode": modo, "hs_color": hs, "brightness": 153})
    assert come_mandata(stato, colore, 60) is False
    assert come_mandata(stato, colore, 60, INDICE_GAMUT["B"]) is False


@pytest.mark.parametrize("fisso", ["verde", "azzurro"])
async def test_hue_gamut_b_un_solo_comando(hass: HomeAssistant, banco, freezer, fisso: str) -> None:
    """Colore fisso su una Hue «gamut B»: la lampadina mostra il colore che sa fare e il segnale
    non lo rimanda (un solo comando in 30 s, nessuna correzione). Prima 2 comandi e una
    correzione consumata."""
    alfa = LampadinaAColori("alfa", ColorMode.XY, "B")
    segnale = await _fisso(hass, banco, freezer, [alfa], alfa.entity_id, fisso)
    await _avanza(hass, freezer, 30)
    assert _hs(hass, alfa.entity_id) == pytest.approx(resa_hue(FISSI[fisso][3], "B"), abs=1)
    assert _turn_on(alfa) == 1
    assert segnale._correzioni == {}  # noqa: SLF001
    assert _testo(hass) == FISSI[fisso][2]


async def test_hue_gamut_b_tre_bianchi_tre_correzioni(hass: HomeAssistant, banco, freezer) -> None:
    """Verde fisso su una Hue «gamut B»; un'altra automazione la mette bianca tre volte (3000,
    4000 e 5000 K, 10 s l'una dall'altra): il verde si rimette ogni volta (correzioni [1, 1, 1],
    release 10.3.11: «al massimo 3 volte»). Prima [2, 0, 0]: il verde reso dalla lampadina
    valeva come un altro colore e consumava le correzioni."""
    alfa = LampadinaAColori("alfa", ColorMode.XY, "B")
    segnale = await _fisso(hass, banco, freezer, [alfa], alfa.entity_id, "verde")
    await _avanza(hass, freezer, 10)
    correzioni = []
    for kelvin in (3000, 4000, 5000):
        prima = _turn_on(alfa)
        await _servizio(hass, "light", "turn_on", alfa.entity_id, color_temp_kelvin=kelvin)
        await _avanza(hass, freezer, 10)
        correzioni.append(_turn_on(alfa) - prima - 1)  # meno quella dell'automazione
    assert correzioni == [1, 1, 1]
    assert segnale._correzioni == {alfa.entity_id: 3}  # noqa: SLF001
    assert _hs(hass, alfa.entity_id) == pytest.approx(resa_hue(VERDE, "B"), abs=1)


async def test_hue_gamut_b_nel_gruppo(hass: HomeAssistant, banco, freezer) -> None:
    """Gruppo di Home Assistant [alfa (Hue «gamut B»), beta (rgb)], azzurro fisso: ogni
    lampadina un solo comando in 30 s, nessuna correzione (``Chiamata.coerente`` e
    ``_rimanda``, lampadina per lampadina). Prima alfa riceveva l'azzurro due volte."""
    assert await async_setup_component(
        hass,
        "light",
        {"light": [{"platform": "group", "name": "gruppo", "entities": ["light.alfa",
                                                                          "light.beta"]}]},
    )
    alfa = LampadinaAColori("alfa", ColorMode.XY, "B")
    beta = LampadinaAColori("beta", ColorMode.RGB)
    segnale = await _fisso(hass, banco, freezer, [alfa, beta], "light.gruppo", "azzurro")
    await _avanza(hass, freezer, 30)
    assert (_turn_on(alfa), _turn_on(beta)) == (1, 1)
    assert segnale._correzioni == {}  # noqa: SLF001
    assert _hs(hass, alfa.entity_id) == pytest.approx(resa_hue(AZZURRO, "B"), abs=1)
    assert _vicino(_hs(hass, beta.entity_id), AZZURRO)


@pytest.mark.parametrize("kelvin", [6500, 10000])
async def test_hue_gamut_b_bianco_freddo_sull_azzurro(
    hass: HomeAssistant, banco, freezer, kelvin: int
) -> None:
    """Azzurro fisso su una Hue «gamut B»; un'altra automazione la mette bianca (6500 o
    10000 K): l'azzurro si rimette una volta (il bianco non vale come l'azzurro reso, e
    l'azzurro reso dopo la correzione vale come quello mandato). Prima l'azzurro si rimandava
    fino a esaurire le correzioni."""
    alfa = LampadinaAColori("alfa", ColorMode.XY, "B")
    segnale = await _fisso(hass, banco, freezer, [alfa], alfa.entity_id, "azzurro")
    await _avanza(hass, freezer, 30)
    prima = _turn_on(alfa)
    await _servizio(hass, "light", "turn_on", alfa.entity_id, color_temp_kelvin=kelvin)
    await _avanza(hass, freezer, 10)
    assert _turn_on(alfa) - prima == 2  # l'automazione e l'azzurro rimesso
    assert segnale._correzioni == {alfa.entity_id: 1}  # noqa: SLF001
    assert _hs(hass, alfa.entity_id) == pytest.approx(resa_hue(AZZURRO, "B"), abs=1)


@pytest.mark.parametrize(
    ("spostamento", "saturazione"),
    [(-5, 95), (-5, 100), (-4, 95), (-4, 100), (-3, 95), (4, 95), (4, 100), (5, 95), (5, 100)],
)
def test_azzurro_vicino_reso_da_una_hue_gamut_b(spostamento: int, saturazione: int) -> None:
    """A3-N2, seguito: un azzurro vicino (fino a 5 gradi, saturazione da 95) chiesto da
    un'altra automazione a una Hue «gamut B»: la lampadina lo mostra vicino al suo azzurro
    (hs (238.8, 20.4)... (244.6, 35.7), fino a 8 da (241.7, 27.8)) e vale come l'azzurro (su
    una lampadina che mostra i colori pieni vale entro 30 gradi). Con ``TOLLERANZA_RESA`` 5
    valeva come un colore cambiato: un comando in più e una correzione consumata. 10.3.13
    (B3-N1): con la «gamut B» ricordata per la lampadina."""
    tinta = color_util.color_RGB_to_hs(*AZZURRO)[0] + spostamento
    resa = resa_di((tinta, saturazione), "B")
    stato = State("light.alfa", STATE_ON, {"color_mode": "xy", "hs_color": resa, "brightness": 153})
    assert come_mandata(stato, AZZURRO, 60, INDICE_GAMUT["B"]) is True


@pytest.mark.parametrize("kelvin", [6500, 8000, 9000, 10000, 11000])
def test_controllo_bianco_freddo_su_una_hue_gamut_b(kelvin: int) -> None:
    """Controllo: un bianco freddo fino a 11000 K che una Hue «gamut B» mostra in xy (hs
    (238.8, 18.8) per 11000 K, a 9,1 dal suo azzurro) non vale come l'azzurro (10.3.13: anche
    con la «gamut B» ricordata per la lampadina e il suo colore xy, meno saturo dell'azzurro)."""
    xy = color_util.color_hs_to_xy(*color_util.color_temperature_to_hs(kelvin))
    if not color_util.check_point_in_lamps_reach(xy, GAMUT_HUE["B"]):
        xy = color_util.get_closest_point_to_point(xy, GAMUT_HUE["B"])
    xy = (round(xy[0], 4), round(xy[1], 4))
    resa = color_util.color_xy_to_hs(*xy)
    assert resa == resa_di(color_util.color_temperature_to_hs(kelvin), "B")
    stato = State(
        "light.alfa",
        STATE_ON,
        {"color_mode": "xy", "hs_color": resa, "xy_color": xy, "brightness": 153},
    )
    assert come_mandata(stato, AZZURRO, 60) is False
    assert come_mandata(stato, AZZURRO, 60, INDICE_GAMUT["B"]) is False


async def test_azzurro_vicino_d_altri_su_una_hue_gamut_b(hass: HomeAssistant, banco, freezer) -> None:
    """A3-N2, seguito: azzurro fisso su una Hue «gamut B»; 10 s dopo un'altra automazione chiede
    un azzurro vicino (hs (180.9, 97), 5 gradi meno), che la lampadina mostra (238.8, 20.4):
    vale come l'azzurro, nessuna correzione (il comando del segnale e quello dell'automazione)."""
    alfa = LampadinaAColori("alfa", ColorMode.XY, "B")
    segnale = await _fisso(hass, banco, freezer, [alfa], alfa.entity_id, "azzurro")
    await _avanza(hass, freezer, 10)
    tinta = color_util.color_RGB_to_hs(*AZZURRO)[0] - 5
    await _servizio(hass, "light", "turn_on", alfa.entity_id, hs_color=[tinta, 97])
    await _avanza(hass, freezer, 3)
    assert _hs(hass, alfa.entity_id) == pytest.approx((238.8, 20.4), abs=0.2)
    assert _turn_on(alfa) == 2
    assert segnale._correzioni == {}  # noqa: SLF001
    assert _testo(hass) == "Azzurro fisso"


# ================================= 3. A3-N3: la lampadina rgb rimessa com'era, senza errori
@pytest.mark.parametrize(
    ("foto_rgb", "dopo"),
    [
        ((60, 90, 255), {"hs_color": (226.6, 76.5), "brightness": 89}),  # luminosità cambiata
        ((255, 0, 140), {"hs_color": (327.1, 100.0), "brightness": 30}),
        ((60, 90, 255), {"hs_color": (300.0, 76.5), "brightness": 247}),  # tinta lontana
    ],
)
def test_chiamata_che_rimette_una_lampadina_rgb(
    foto_rgb: tuple[int, int, int], dopo: dict[str, Any]
) -> None:
    """``Chiamata.coerente`` con la chiamata che rimette com'era una lampadina rgb (dalla sua
    fotografia: ``rgb_color`` e ``brightness``, niente ``brightness_pct``): lo stato che ne
    viene è della chiamata, qualunque siano tinta e luminosità (come per le fotografie in hs,
    xy, temperatura). Prima: KeyError «brightness_pct» con la tinta vicina alla fotografia e la
    luminosità cambiata, «non del segnale» con la tinta lontana."""
    foto = {"entity_id": "light.alfa", "acceso": True, "brightness": 247, "color_mode": "rgb",
            "rgb_color": list(foto_rgb)}
    servizio, dati = ripristino(foto)
    assert "brightness_pct" not in dati and dati["rgb_color"] == list(foto_rgb)
    chiamata = Chiamata(servizio, dati, frozenset({"light.alfa"}))
    attributi = {"supported_color_modes": ["rgb"], "color_mode": "rgb"}
    vecchio = State("light.alfa", STATE_ON, {**attributi, "hs_color": (0.0, 100.0),
                                             "brightness": 150})
    nuovo = State("light.alfa", STATE_ON, {**attributi, **dopo})
    assert chiamata.coerente(vecchio, nuovo) is True


async def test_lampadina_rgb_rimessa_mentre_parte_un_segnale_nuovo(
    hass: HomeAssistant, banco, freezer, caplog: pytest.LogCaptureFixture
) -> None:
    """Dallo scenario dell'audit sequenze_lunghe-000302, con una fotografia blu (rgb (60, 90,
    255) a luminosità 247): rosso fisso al 35 % con «Solo Allerte»; la VMC scrive il LED
    «bianco» (la lampadina va rimessa com'era) e subito dopo la spia «Comando non eseguito»
    (viola lampeggio, una fotografia nuova). Lo stato della lampadina rimessa arriva con la
    fotografia nuova già presa: nessun errore nel log e la lampadina lampeggia viola. Prima:
    «KeyError: 'brightness_pct'» nell'ascolto dei cambi."""
    hass.states.async_set(IP, "ON-Line")
    hass.states.async_set(CNE, "off")
    alfa = LampadinaAColori("alfa", ColorMode.RGB)
    alfa._applica({ATTR_RGB_COLOR: (60, 90, 255), ATTR_BRIGHTNESS: 247})  # noqa: SLF001
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    await (await aggiungi_con_piattaforme(hass))("light", [alfa])
    await hass.async_block_till_done()
    _vmc(hass, "rosso", "Velocità 3")
    await banco()
    await _servizio(hass, "number", "set_value", LUMINOSITA, value=35)
    await _scegli(hass, STATI, SOLO_ALLERTE)
    await _scegli(hass, LAMPADINA, alfa.entity_id)
    await _servizio(hass, "switch", "turn_on", INVIO)
    await _avanza(hass, freezer, 2)
    assert _testo(hass) == "Rosso fisso"
    caplog.clear()
    _vmc(hass, "bianco", "Velocità 4")
    hass.states.async_set(CNE, "on")
    await hass.async_block_till_done()
    await _avanza(hass, freezer, 2)
    errori = [r.getMessage() for r in caplog.records if r.levelname in ("ERROR", "CRITICAL")]
    assert errori == []
    assert "KeyError" not in caplog.text
    assert _testo(hass) == "Viola, lampeggio veloce"
    assert alfa.chiamate[-1][1].get("rgb_color") == VIOLA


# ======================= 4. A3-N5: la voce delle Spie, il Panic Button spegne anche la Prova
def test_voce_spie_panic_button_spegne_anche_la_prova() -> None:
    """Voce 16 (Spie) della scheda nativa: il Panic Button spegne [Invio Segnale Luminoso] e la
    sua lampadina se mostra il segnale o la Prova (come la voce 23: «Con [Invio Segnale
    Luminoso] su OFF (anche dal Panic Button) la lampadina si spegne se in quel momento mostra
    il segnale o la Prova»). Prima la voce diceva solo «se mostra il segnale»."""
    spie, prova = _voce(16), _voce(23)
    assert spie.count(
        "[Invio Segnale Luminoso] (dalla 10.3.1 anche la sua lampadina, se mostra il segnale o"
        " la Prova) e arresta la VMC."
    ) == 1
    assert "se mostra il segnale)" not in spie
    assert prova.count(
        "su OFF (anche dal Panic Button) la lampadina si spegne se in quel momento mostra il"
        " segnale o la Prova"
    ) == 1
