"""10.3.14: il Segnale Luminoso, correzioni dell'audit 1:1 della 10.3.13 pubblicata (agente C3).

1. C3-N1: il gamut «imparato» della lampadina (``SegnaleLuminoso._gamut``, nato con B3-N1 nella
   10.3.13) mancava in tre casi, perché si imparava solo da un cambio di stato con il Context di
   una chiamata del segnale ancora riconosciuta:

   - dopo un riavvio di Home Assistant (il gamut riparte vuoto e la lampadina mostra già il
     colore: il comando del segnale non cambia il suo stato): il primo colore vicino messo da
     altri su una Hue «gamut B» si rimetteva. Ora il gamut si impara anche dallo stato che la
     lampadina mostra a chiamata finita (``_impara_a_fine``);
   - con un gruppo di un'integrazione (Hue, ZHA, MQTT) le lampadine scrivono il loro stato dopo
     la fine della chiamata al gruppo, senza il suo Context: a ogni colore la Hue «gamut B»
     riceveva un comando in più. Ora vale come del segnale la resa esatta del colore della
     chiamata al gruppo finita da poco (``_resa_dal_gruppo``);
   - con un'integrazione «ottimista» (prima il colore chiesto, poi quello vero con lo stesso
     Context) la resa vera sembrava cambiata dalla sua app: 1 comando più le 3 correzioni a ogni
     colore, poi un colore messo da un'app restava. Ora il colore chiesto non vale come «già
     mostrato» (``_chiesto``).

   Riferimenti: release 10.3.12 («sulle Hue più vecchie il verde e l'azzurro del segnale non
   ricevono più comandi in più»), release 10.3.13 («Un azzurro vicino che tende al blu resta
   com'è»), voce 23 («la VMC rimette il colore del segnale (al massimo 3 volte per colore); un
   colore vicino resta»).
2. C3-N2: il limite «gamut B» scritto nella voce 23 e nei due README (IT ed EN) non era esatto:
   «sotto i 1300 K» e «da 11300 K» (restano fino a 1293 K e da 11296 K) e «un azzurro vicino che
   tende al verde ... non resta» (resta fino a 5 gradi, meno se è poco saturo). Ora il testo dice
   i numeri del motore.

Ogni prova ``test_*`` qui sotto fallisce sulla 10.3.13 pubblicata (1db8d7d) e passa con la
correzione, tranne quelle con «controllo» nel nome, che passano su tutte e due.
"""

from __future__ import annotations

from typing import Any

import pytest
from homeassistant.components.light import (
    ATTR_BRIGHTNESS,
    ATTR_XY_COLOR,
    ColorMode,
    LightEntity,
)
from homeassistant.core import Context, HomeAssistant, State
from homeassistant.util import color as color_util

import custom_components.vmc_master  # noqa: F401  # prima delle fixture (vedi conftest)
from custom_components.vmc_master.nativa import segnale
from custom_components.vmc_master.nativa.segnale import (
    AZZURRO,
    ROSSO,
    SegnaleLuminoso,
    fotografia_valida,
)
from tests.test_v101_voce_notifiche import (
    rete_finta,  # noqa: F401  # la fixture automatica (VMC finta, nessuna rete)
)
from tests.test_v1032_testi import _voce
from tests.test_v10312_audit2_segnale import (
    FISSI,
    LampadinaAColori,
    _fisso,
    _hs,
    _turn_on,
    resa_hue,
)
from tests.test_v10313_segnale import README, _it_en
from tests.test_v103_segnale_luminoso import (  # noqa: F401  (banco: fixture)
    _avanza,
    _servizio,
    _testo,
    _vmc,
    banco,
)

B = 1
"""L'indice della «gamut B» in ``segnale.GAMUT_HUE`` (A, B, C)."""


def _tinta(fisso: str) -> float:
    return color_util.color_RGB_to_hs(*FISSI[fisso][3])[0]


# ================================================= 1. C3-N1: dopo un riavvio di Home Assistant
async def _riavvia(hass: HomeAssistant, vecchio: SegnaleLuminoso) -> SegnaleLuminoso:
    """Riavvio di Home Assistant per il motore ``vecchio``: si ferma (la lampadina resta com'è)
    e uno nuovo riparte con le impostazioni e i dati di ripristino del sensore (la fotografia)."""
    salvati = vecchio._entita[7].extra_restore_state_data.as_dict()  # noqa: SLF001
    vecchio.ferma()
    nuovo = SegnaleLuminoso(hass, vecchio.nome, vecchio.scrittura)
    nuovo.valori.update(vecchio.valori)
    nuovo.fotografia = fotografia_valida(salvati["fotografia"])
    nuovo.avvia()
    nuovo._partito(hass)  # noqa: SLF001
    await hass.async_block_till_done()
    return nuovo


@pytest.mark.parametrize(
    ("fisso", "spostamento"), [("azzurro", 8), ("azzurro", 15), ("rosso", -10)]
)
async def test_dopo_il_riavvio_colore_vicino_d_altri_resta(
    hass: HomeAssistant, banco, freezer, fisso: str, spostamento: int
) -> None:
    """Hue «gamut B» sola con un colore fisso; riavvio di Home Assistant (il segnale rimanda il
    colore, la lampadina lo mostra già); un'altra automazione mette un colore vicino (l'azzurro
    verso il blu, il rosso verso il viola): resta, nessuna correzione. Prima, dopo il riavvio,
    il gamut non c'era e il colore si rimetteva."""
    alfa = LampadinaAColori("alfa", ColorMode.XY, "B")
    vecchio = await _fisso(hass, banco, freezer, [alfa], alfa.entity_id, fisso)
    await _avanza(hass, freezer, 10)
    assert vecchio._gamut == {alfa.entity_id: B}  # noqa: SLF001
    nuovo = await _riavvia(hass, vecchio)
    try:
        assert _turn_on(alfa) == 2  # il colore rimandato dopo il riavvio
        tinta = (_tinta(fisso) + spostamento) % 360
        await _servizio(hass, "light", "turn_on", alfa.entity_id, hs_color=[tinta, 100])
        await _avanza(hass, freezer, 3)
        assert _turn_on(alfa) == 3  # solo l'altra automazione
        assert nuovo._correzioni == {}  # noqa: SLF001
        assert nuovo._gamut == {alfa.entity_id: B}  # noqa: SLF001
        assert _testo(hass) == FISSI[fisso][2]
    finally:
        nuovo.ferma()


async def test_controllo_dopo_il_riavvio_lime_d_altri_su_una_gamut_c(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Controllo: Hue «gamut C» con il verde fisso; dopo il riavvio la VMC non impara nessun
    gamut (il verde «gamut C» vale già come il verde) e un verde-lime d'altri (la resa «gamut
    B») si rimette (B3-N1)."""
    alfa = LampadinaAColori("alfa", ColorMode.XY, "C")
    vecchio = await _fisso(hass, banco, freezer, [alfa], alfa.entity_id, "verde")
    nuovo = await _riavvia(hass, vecchio)
    try:
        assert nuovo._gamut == {}  # noqa: SLF001
        await _servizio(hass, "light", "turn_on", alfa.entity_id, hs_color=[66.4, 73.7])
        await _avanza(hass, freezer, 3)
        assert _turn_on(alfa) == 4  # segnale, riavvio, altra automazione, colore rimesso
        assert nuovo._correzioni == {alfa.entity_id: 1}  # noqa: SLF001
    finally:
        nuovo.ferma()


# ====================================== 2. C3-N1: gruppo di un'integrazione, stati dopo la chiamata
class GruppoHue(LightEntity):
    """Un gruppo di un'integrazione (una stanza Hue: voce nel registro delle entità, le sue
    lampadine nell'attributo ``entity_id``): un comando al gruppo; le sue lampadine scrivono il
    loro stato dopo la fine della chiamata (``bridge``: gli eventi del bridge, senza il Context
    della chiamata)."""

    _attr_should_poll = False
    _attr_supported_color_modes = {ColorMode.XY}
    _attr_color_mode = ColorMode.XY

    def __init__(self, membri: list[LampadinaAColori]) -> None:
        self.entity_id = "light.stanza"
        self._attr_unique_id = "v10314_stanza"
        self._attr_name = "stanza"
        self._attr_is_on = True
        self._attr_brightness = 128
        self._attr_xy_color = (0.4, 0.4)
        self.membri = membri
        self.chiamate: list[tuple[str, dict[str, Any]]] = []
        self._da_scrivere: dict[str, Any] | None = None

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        return {"entity_id": [m.entity_id for m in self.membri]}

    async def async_turn_on(self, **kwargs: Any) -> None:
        self.chiamate.append(("turn_on", kwargs))
        self._attr_brightness = kwargs.get(ATTR_BRIGHTNESS, self._attr_brightness)
        self._attr_xy_color = kwargs.get(ATTR_XY_COLOR, self._attr_xy_color)
        self.async_write_ha_state()
        self._da_scrivere = {
            k: v for k, v in kwargs.items() if k in (ATTR_BRIGHTNESS, ATTR_XY_COLOR)
        }

    def bridge(self) -> None:
        """Le lampadine scrivono adesso l'ultimo comando del gruppo (ognuna come lo mostra)."""
        if (dati := self._da_scrivere) is not None:
            self._da_scrivere = None
            for membro in self.membri:
                membro.dalla_sua_app(**dati)


@pytest.mark.parametrize("ordine", [("rosso", "verde", "azzurro"), ("azzurro", "rosso", "verde")])
async def test_gruppo_di_un_integrazione_stati_dopo_la_chiamata(
    hass: HomeAssistant, banco, freezer, ordine: tuple[str, str, str]
) -> None:
    """Stanza Hue con una «gamut B», una «gamut C» e una lampadina xy di un'altra marca: tre
    colori fissi; le lampadine scrivono il loro stato dopo la fine della chiamata al gruppo. Un
    solo comando al gruppo per colore, nessun comando alle lampadine (release 10.3.12), e la
    «gamut B» riconosciuta. Prima la «gamut B» riceveva un comando in più a ogni colore."""
    membri = [
        LampadinaAColori("m_b", ColorMode.XY, "B"),
        LampadinaAColori("m_c", ColorMode.XY, "C"),
        LampadinaAColori("m_x", ColorMode.XY),
    ]
    gruppo = GruppoHue(membri)
    primo, *altri = ordine
    segnale_ = await _fisso(hass, banco, freezer, [*membri, gruppo], gruppo.entity_id, primo)
    gruppo.bridge()
    await hass.async_block_till_done()
    for fisso in altri:
        led, velocita, _testo_, _colore = FISSI[fisso]
        _vmc(hass, led, velocita)
        await hass.async_block_till_done()
        gruppo.bridge()
        await hass.async_block_till_done()
        await _avanza(hass, freezer, 10)
        assert _testo(hass) == FISSI[fisso][2]
    assert len(gruppo.chiamate) == 3
    assert [_turn_on(m) for m in membri] == [0, 0, 0]
    assert segnale_._correzioni == {}  # noqa: SLF001
    assert segnale_._gamut == {"light.m_b": B}  # noqa: SLF001
    assert _hs(hass, "light.m_b") == pytest.approx(resa_hue(FISSI[altri[-1]][3], "B"), abs=0.1)


async def test_gruppo_di_un_integrazione_colore_di_partenza_vicino(
    hass: HomeAssistant, banco, freezer
) -> None:
    """La Hue «gamut B» della stanza, prima del segnale, mostra un rosso un po' meno saturo
    (vicino al rosso del segnale); il rosso fisso arriva al gruppo e la lampadina scrive la sua
    resa dopo la chiamata: un solo comando, al gruppo (il colore di prima del segnale non conta
    come «già mostrato»). Prima la «gamut B» riceveva un comando in più."""
    membri = [LampadinaAColori("m_b", ColorMode.XY, "B"), LampadinaAColori("m_x", ColorMode.XY)]
    membri[0]._applica({ATTR_XY_COLOR: color_util.color_hs_to_xy(354.0, 68.3)})  # noqa: SLF001
    gruppo = GruppoHue(membri)
    segnale_ = await _fisso(hass, banco, freezer, [*membri, gruppo], gruppo.entity_id, "rosso")
    gruppo.bridge()
    await hass.async_block_till_done()
    await _avanza(hass, freezer, 3)
    assert len(gruppo.chiamate) == 1
    assert [_turn_on(m) for m in membri] == [0, 0]
    assert segnale_._correzioni == {}  # noqa: SLF001
    assert segnale_._gamut == {"light.m_b": B}  # noqa: SLF001


async def test_gruppo_di_un_integrazione_colore_d_altri_dopo_si_rimette(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Dopo la chiamata al gruppo (entro 5 s) la sua app mette su una lampadina del gruppo un
    colore lontano (magenta, sulla «gamut B») o, sulla lampadina xy di un'altra marca che mostra
    già l'azzurro pieno, il lavanda (l'azzurro come lo mostra una «gamut B», ``_resa_dal_gruppo``:
    non è la sua resa): la VMC rimette il colore su quella lampadina (una correzione ciascuna).
    Prima la «gamut B» aveva già ricevuto un comando in più (2 comandi, 2 correzioni)."""
    membri = [LampadinaAColori("m_b", ColorMode.XY, "B"), LampadinaAColori("m_x", ColorMode.XY)]
    gruppo = GruppoHue(membri)
    segnale_ = await _fisso(hass, banco, freezer, [*membri, gruppo], gruppo.entity_id, "azzurro")
    gruppo.bridge()
    await hass.async_block_till_done()
    membri[0].dalla_sua_app(xy_color=color_util.color_hs_to_xy(300.0, 100.0))
    membri[1].dalla_sua_app(xy_color=color_util.color_hs_to_xy(*resa_hue(AZZURRO, "B")))
    await hass.async_block_till_done()
    await _avanza(hass, freezer, 3)
    assert [_turn_on(m) for m in membri] == [1, 1]
    assert segnale_._correzioni == {"light.m_b": 1, "light.m_x": 1}  # noqa: SLF001


# ====================================================== 3. C3-N1: integrazione «ottimista»
class LampadinaOttimista(LampadinaAColori):
    """Una lampadina di un'integrazione «ottimista» (ZHA, MQTT): scrive subito il colore chiesto
    (l'xy che manda Home Assistant) e poi (``vero``: la lampadina risponde, entro 5 s, con lo
    stesso Context) il colore che mostra davvero, portato nel suo triangolo."""

    _vero: dict[str, Any] | None = None

    async def async_turn_on(self, **kwargs: Any) -> None:
        self.chiamate.append(("turn_on", kwargs))
        gamut, self.gamut = self.gamut, None
        self._applica(kwargs)
        self.gamut = gamut
        self.async_write_ha_state()
        self._vero = dict(kwargs)

    def vero(self) -> None:
        if (dati := self._vero) is not None:
            self._vero = None
            self._applica(dati)
            self.async_write_ha_state()


@pytest.mark.parametrize("fisso", ["verde", "azzurro", "rosso"])
async def test_integrazione_ottimista_un_comando_e_correzioni_intatte(
    hass: HomeAssistant, banco, freezer, fisso: str
) -> None:
    """Hue «gamut B» di un'integrazione ottimista con un colore fisso: un solo comando e il gamut
    riconosciuto; un magenta messo da un'app si rimette (una correzione) e la lampadina torna al
    colore del segnale. Prima la resa vera sembrava cambiata dalla sua app: 1 comando più le 3
    correzioni, poi il magenta restava."""
    alfa = LampadinaOttimista("alfa", ColorMode.XY, "B")
    segnale_ = await _fisso(hass, banco, freezer, [alfa], alfa.entity_id, fisso)
    alfa.vero()
    await hass.async_block_till_done()
    await _avanza(hass, freezer, 3)
    assert _turn_on(alfa) == 1
    assert segnale_._gamut == {alfa.entity_id: B}  # noqa: SLF001
    assert segnale_._correzioni == {}  # noqa: SLF001
    await _servizio(hass, "light", "turn_on", alfa.entity_id, hs_color=[300.0, 100.0])
    alfa.vero()
    await hass.async_block_till_done()
    await _avanza(hass, freezer, 3)
    assert _turn_on(alfa) == 3  # il segnale, l'app, il colore rimesso
    assert segnale_._correzioni == {alfa.entity_id: 1}  # noqa: SLF001
    assert _hs(hass, alfa.entity_id) == pytest.approx(resa_hue(FISSI[fisso][3], "B"), abs=0.1)


def test_colore_chiesto_non_ancora_mostrato() -> None:
    """``_chiesto`` (il colore chiesto, non portato nel triangolo: 3 decimali) e
    ``_gia_mostrato``: una Hue «gamut C» che mostra il verde nel suo triangolo l'ha già
    mostrato (un lime dopo, con lo stesso Context, viene dalla sua app); il verde chiesto
    scritto da un'integrazione ottimista no. Prima ``_chiesto`` non c'era e il verde chiesto
    valeva come già mostrato."""
    verde = list(FISSI["verde"][3])
    chiesto = color_util.color_RGB_to_xy(*verde)
    assert segnale._chiesto(chiesto, verde)  # noqa: SLF001
    assert segnale._chiesto((chiesto[0] + 0.0004, chiesto[1]), verde)  # noqa: SLF001
    assert not segnale._chiesto(None, verde)  # noqa: SLF001
    assert not segnale._chiesto((chiesto[0] + 0.001, chiesto[1]), verde)  # noqa: SLF001

    def stato(xy: tuple[float, float], contesto: Any) -> State:
        return State(
            "light.alfa", "on",
            {"color_mode": "xy", "xy_color": xy, "hs_color": color_util.color_xy_to_hs(*xy)},
            context=contesto,
        )

    contesto = Context()
    lime = stato(color_util.color_hs_to_xy(66.4, 73.7), contesto)
    resa_c = color_util.get_closest_point_to_point(chiesto, segnale.GAMUT_HUE[2])
    assert segnale._gia_mostrato(stato(resa_c, contesto), lime, verde, None)  # noqa: SLF001
    assert not segnale._gia_mostrato(stato(chiesto, contesto), lime, verde, None)  # noqa: SLF001


# ================================================= 4. C3-N2: i numeri del limite «gamut B»
def _mostrato_gamut_b(hs: tuple[float, float]) -> tuple[tuple[float, float], tuple[float, float]]:
    """Il colore ``hs`` chiesto da altri come lo scrive una Hue «gamut B» (Home Assistant lo
    manda in xy, il bridge lo porta nel triangolo, 4 decimali; Home Assistant scrive hs con 3)."""
    xy = color_util.color_hs_to_xy(*hs)
    if not color_util.check_point_in_lamps_reach(xy, segnale.GAMUT_HUE[B]):
        xy = color_util.get_closest_point_to_point(xy, segnale.GAMUT_HUE[B])
    xy = (round(xy[0], 4), round(xy[1], 4))
    tinta = color_util.color_xy_to_hs(*xy)
    return (round(tinta[0], 3), round(tinta[1], 3)), xy


def _resta(hs: tuple[float, float], colore: tuple[int, int, int]) -> bool:
    tinta, xy = _mostrato_gamut_b(hs)
    return segnale.colore_vicino(tinta, colore, B, xy)


def _gradi_che_restano(saturazione: int) -> list[int]:
    """I gradi interi (1-29) di un azzurro vicino verso il verde che restano su una «gamut B»."""
    tinta = color_util.color_RGB_to_hs(*AZZURRO)[0]
    return [g for g in range(1, 30) if _resta(((tinta - g) % 360, saturazione), AZZURRO)]


def test_limite_gamut_b_numeri_del_motore_nei_testi() -> None:
    """I numeri del limite «gamut B» (voce 23, README IT ed EN) sono quelli del motore: i bianchi
    mandati come colore restano sul rosso fino a 1293 K e sull'azzurro da 11296 K in su; un
    azzurro vicino verso il verde resta fino a 5 gradi con saturazione da 80 in su, fino a 2
    con saturazione 60 e mai da 6 gradi. Prima il testo diceva «sotto i 1300 K», «da 11300 K»
    e «non resta»."""
    rossi = [k for k in range(1000, 2001) if _resta(color_util.color_temperature_to_hs(k), ROSSO)]
    azzurri = [
        k for k in range(9000, 40001) if _resta(color_util.color_temperature_to_hs(k), AZZURRO)
    ]
    assert rossi == list(range(1000, 1294))
    assert azzurri == list(range(11296, 40001))
    for saturazione in range(80, 101):
        assert _gradi_che_restano(saturazione) == [1, 2, 3, 4, 5]
    assert _gradi_che_restano(60) == [1, 2]
    for saturazione in range(60, 101):
        assert max(_gradi_che_restano(saturazione)) < 6
    numeri_it = ("fino a 1293 K", "da 11296 K in su", "resta fino a 5 gradi di tinta con"
                 " saturazione da 80 in su (con saturazione 60 fino a 2 gradi); da 6 gradi")
    numeri_en = ("up to 1293 K", "from 11296 K up", "it stays up to 5 degrees of hue with"
                 " saturation 80 or more (with saturation 60 up to 2 degrees); from 6 degrees")
    voce = _voce(23)
    assert all(voce.count(n) == 1 for n in numeri_it)
    for percorso in README:
        it, en = _it_en(percorso)
        assert all(it.count(n) == 1 for n in numeri_it), percorso
        assert all(en.count(n) == 1 for n in numeri_en), percorso
    for testo in (voce, *(t for p in README for t in _it_en(p))):
        assert "1300 K" not in testo and "11300 K" not in testo
        assert "tende al verde lì appare biancastro e non resta" not in testo
        assert "leaning towards green looks whitish there and does not stay" not in testo


@pytest.mark.parametrize(
    ("fisso", "hs", "correzioni"),
    [
        ("rosso", color_util.color_temperature_to_hs(1293), 0),
        ("rosso", color_util.color_temperature_to_hs(1294), 1),
        ("azzurro", color_util.color_temperature_to_hs(11295), 1),
        ("azzurro", color_util.color_temperature_to_hs(11296), 0),
        ("azzurro", ((color_util.color_RGB_to_hs(*AZZURRO)[0] - 5) % 360, 80), 0),
        ("azzurro", ((color_util.color_RGB_to_hs(*AZZURRO)[0] - 6) % 360, 100), 1),
        ("azzurro", ((color_util.color_RGB_to_hs(*AZZURRO)[0] - 2) % 360, 60), 0),
        ("azzurro", ((color_util.color_RGB_to_hs(*AZZURRO)[0] - 3) % 360, 60), 1),
    ],
)
async def test_controllo_limite_gamut_b_sulla_lampadina(
    hass: HomeAssistant, banco, freezer, fisso: str, hs: tuple[float, float], correzioni: int
) -> None:
    """Controllo, con Home Assistant e il motore: sui bordi dei numeri del testo un colore messo
    da un'altra automazione su una Hue «gamut B» resta (0 correzioni) o si rimette (1)."""
    alfa = LampadinaAColori("alfa", ColorMode.XY, "B")
    segnale_ = await _fisso(hass, banco, freezer, [alfa], alfa.entity_id, fisso)
    await _servizio(hass, "light", "turn_on", alfa.entity_id, hs_color=list(hs))
    await _avanza(hass, freezer, 3)
    assert segnale_._correzioni.get(alfa.entity_id, 0) == correzioni  # noqa: SLF001
