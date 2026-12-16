"""10.3.13: il Segnale Luminoso, correzioni dell'audit della 10.3.12 pubblicata (agente B3).

1. B3-N1 (nata dalla correzione di A3-N2): per OGNI lampadina in xy valevano come il colore del
   segnale anche le rese delle Hue dei tre gamut (``rese_hue``, entro ``TOLLERANZA_RESA``): su una
   Hue «gamut A» o «gamut C», o su una lampadina xy di un'altra marca, un verde-lime (hs (66.4,
   73.7), il verde come lo mostra una «gamut B») o un lavanda pallido ((241.7, 27.8), l'azzurro
   «gamut B») messi da altri valevano come il verde e l'azzurro del segnale e il colore non si
   rimetteva (release 10.3.11: «Se un'altra automazione cambia il colore, la VMC lo rimette»).
   Le tre sedi: la lampadina sola (``come_mandata`` in ``_luce_cambiata``), la lampadina di un
   gruppo (``_rimanda``) e un cambio con il Context di una chiamata del segnale
   (``Chiamata.coerente``). Ora il motore riconosce il gamut dal colore che la lampadina scrive
   dopo un suo comando (``gamut_riconosciuto``, la resa esatta entro
   ``TOLLERANZA_RICONOSCIMENTO``) e lo ricorda per lampadina (``SegnaleLuminoso._gamut``,
   ``_impara``; lo dimentica se la lampadina mostra il colore pieno): vale solo la resa di quel
   gamut.
2. B3-N2: su una Hue «gamut B» un azzurro vicino messo da altri da 6 gradi in su si rimetteva
   (su una lampadina che mostra i colori pieni vale fino a 30 gradi; release 10.3.12: «Un colore
   vicino a quello del segnale resta com'è, anche come lo mostrano le Hue che non arrivano al
   colore pieno»). Ora, con il gamut ricordato, vale anche un colore vicino che il bridge ha
   portato sul bordo del triangolo della lampadina (``vicino_tagliato``) e che la lampadina
   mostra come il colore del segnale (tinta entro 30 gradi, almeno la stessa saturazione). Un
   azzurro vicino verso il verde (da 6 gradi) una «gamut B» lo mostra come un bianco freddo
   (-6 gradi come 11000 K, -10 come 8250 K: lo stesso punto xy) e si rimette ancora, come quei
   bianchi (i controlli).
3. B3-N3: i bianchi sotto 1200 K (tinta 15,5-19,8, saturazione 98-100) valevano come il rosso
   (``TINTE_DEI_BIANCHI`` da 20 gradi): ora da 15. Il rosso di una Hue «gamut B» (16.5, 100) vale
   come colore della «gamut B» ricordata; lì i bianchi mandati come colore sotto 1300 K restano
   (non si distinguono dal rosso), come quelli da 11300 K in su per l'azzurro: il limite è
   scritto nella voce 23 e nei due README (IT ed EN), con i numeri del motore.
4. B3-N5: la sintesi del Segnale Luminoso nei due README (IT ed EN) dice che spegnendo Invio la
   lampadina si spegne se mostra il segnale «o la Prova» (come il dettaglio e le voci 16 e 23).
5. B3-N4: il commento in testa a ``test_v10312_audit2_segnale.py`` nomina le 12 prove senza
   «controllo» nel nome che passano anche su 544baef.

Ogni prova ``test_*`` qui sotto non passa sulla 10.3.12 pubblicata (97ea01e) e passa con la
correzione, tranne quelle con «controllo» nel nome, che passano su tutte e due.
"""

from __future__ import annotations

import ast
import math
from pathlib import Path
from typing import Any

import pytest
from homeassistant.components.light import ColorMode
from homeassistant.const import STATE_ON
from homeassistant.core import HomeAssistant, State
from homeassistant.setup import async_setup_component
from homeassistant.util import color as color_util

import custom_components.vmc_master  # noqa: F401  # prima delle fixture (vedi conftest)
from custom_components.vmc_master.nativa import segnale
from custom_components.vmc_master.nativa.segnale import AZZURRO, ROSSO, VERDE, come_mandata
from tests.test_v101_voce_notifiche import (
    rete_finta,  # noqa: F401  # la fixture automatica (VMC finta, nessuna rete)
)
from tests.test_v1032_testi import _inglese, _italiano, _voce
from tests.test_v10312_audit2_segnale import (
    FISSI,
    GAMUT_HUE,
    MODI,
    LampadinaAColori,
    _fisso,
    _hs,
    _turn_on,
    _vicino,
    resa_hue,
)
from tests.test_v103_segnale_luminoso import (  # noqa: F401  (banco: fixture)
    _avanza,
    _servizio,
    _testo,
    _vmc,
    banco,
)

RADICE = Path(__file__).resolve().parents[1]
README = (RADICE / "README.md", RADICE / ".github" / "README.md")
B = 1
"""L'indice della «gamut B» in ``segnale.GAMUT_HUE`` (A, B, C)."""
GAMUT = {"A": "A", "C": "C", "xy pieno": None}
LIME, LAVANDA = (66.4, 73.7), (241.7, 27.8)
ESTRANEI = [
    ("verde", LIME),  # il verde come lo mostra una «gamut B»
    ("verde", (62.0, 70.0)),
    ("verde", (70.0, 78.0)),
    ("azzurro", LAVANDA),  # l'azzurro come lo mostra una «gamut B»
    ("azzurro", (236.0, 24.0)),
    ("azzurro", (247.0, 33.0)),
]
H_AZZURRO = color_util.color_RGB_to_hs(*AZZURRO)[0]


def _mostra(lampadina: LampadinaAColori, fisso: str) -> bool:
    """La lampadina mostra il colore fisso ``fisso`` come la sua resa (Hue) o pieno."""
    hs, colore = _hs(lampadina.hass, lampadina.entity_id), FISSI[fisso][3]
    if lampadina.gamut is None:
        return _vicino(hs, colore)
    gamut = next(nome for nome, g in GAMUT_HUE.items() if g is lampadina.gamut)
    return hs == pytest.approx(resa_hue(colore, gamut), abs=1)


def _nel_triangolo(hs: tuple[float, float], gamut: str) -> tuple[float, float]:
    """Il colore ``hs`` chiesto da altri come lo scrive una Hue del ``gamut`` (xy, 4 decimali)."""
    xy = color_util.color_hs_to_xy(*hs)
    if not color_util.check_point_in_lamps_reach(xy, GAMUT_HUE[gamut]):
        xy = color_util.get_closest_point_to_point(xy, GAMUT_HUE[gamut])
    return round(xy[0], 4), round(xy[1], 4)


# ============================ 1. B3-N1: le rese «gamut B» non valgono su ogni lampadina xy
@pytest.mark.parametrize("tipo", list(GAMUT))
@pytest.mark.parametrize(("fisso", "estraneo"), ESTRANEI)
async def test_colore_estraneo_su_una_lampadina_xy_si_rimette(
    hass: HomeAssistant, banco, freezer, tipo: str, fisso: str, estraneo: tuple[float, float]
) -> None:
    """Lampadina sola in xy (Hue «gamut A» o «gamut C», xy di un'altra marca), colore fisso; 10 s
    dopo un'altra automazione mette un verde-lime o un lavanda pallido, vicini alle rese «gamut
    B» del verde (66.4, 73.7) e dell'azzurro (241.7, 27.8): la lampadina li mostra così (stanno
    nel suo triangolo), lontani dal colore del segnale, e la VMC rimette il colore (una
    correzione). Prima valevano come il colore e la lampadina restava così."""
    alfa = LampadinaAColori("alfa", ColorMode.XY, GAMUT[tipo])
    segnale_ = await _fisso(hass, banco, freezer, [alfa], alfa.entity_id, fisso)
    await _avanza(hass, freezer, 10)
    assert _turn_on(alfa) == 1
    await _servizio(hass, "light", "turn_on", alfa.entity_id, hs_color=list(estraneo))
    await _avanza(hass, freezer, 3)
    assert _turn_on(alfa) == 3  # il segnale, l'altra automazione, il colore rimesso
    assert segnale_._correzioni == {alfa.entity_id: 1}  # noqa: SLF001
    assert _mostra(alfa, fisso)
    assert _testo(hass) == FISSI[fisso][2]


@pytest.mark.parametrize("estraneo", [LIME, (62.0, 70.0)])
async def test_lampadina_di_un_gruppo_colore_estraneo_si_rimette(
    hass: HomeAssistant, banco, freezer, estraneo: tuple[float, float]
) -> None:
    """Gruppo di Home Assistant [alfa (Hue «gamut C»), beta (rgb)] (``_rimanda``), verde fisso;
    un'altra automazione mette un verde-lime su alfa: il verde si rimette su alfa, beta nessun
    comando in più."""
    assert await async_setup_component(
        hass,
        "light",
        {"light": [{"platform": "group", "name": "gruppo", "entities": ["light.alfa",
                                                                          "light.beta"]}]},
    )
    alfa = LampadinaAColori("alfa", ColorMode.XY, "C")
    beta = LampadinaAColori("beta", ColorMode.RGB)
    segnale_ = await _fisso(hass, banco, freezer, [alfa, beta], "light.gruppo", "verde")
    await _avanza(hass, freezer, 10)
    assert (_turn_on(alfa), _turn_on(beta)) == (1, 1)
    await _servizio(hass, "light", "turn_on", alfa.entity_id, hs_color=list(estraneo))
    await _avanza(hass, freezer, 3)
    assert (_turn_on(alfa), _turn_on(beta)) == (3, 1)
    assert segnale_._correzioni == {alfa.entity_id: 1}  # noqa: SLF001
    assert _mostra(alfa, "verde") and _vicino(_hs(hass, beta.entity_id), VERDE)


@pytest.mark.parametrize(
    ("fisso", "estraneo"),
    [("verde", (63.5, 71.5)), ("azzurro", (238.5, 25.0)), ("verde", LIME), ("azzurro", LAVANDA)],
)
async def test_colore_estraneo_dalla_sua_app_entro_5_s(
    hass: HomeAssistant, banco, freezer, fisso: str, estraneo: tuple[float, float]
) -> None:
    """``Chiamata.coerente``: 1 s dopo il comando del segnale una Hue «gamut C», che mostra già
    il colore mandato, scrive da sola (la sua app) un colore vicino alla resa «gamut B» (a 3-5
    da (66.4, 73.7) o da (241.7, 27.8)) o proprio quella: lo stato porta il Context della
    chiamata del segnale ma non è il colore mandato (``_gia_mostrato``), il colore si rimette.
    Prima valeva come «nostro» (entro ``TOLLERANZA_RESA`` dalla resa di un gamut qualsiasi) e
    la lampadina restava così."""
    alfa = LampadinaAColori("alfa", ColorMode.XY, "C")
    segnale_ = await _fisso(hass, banco, freezer, [alfa], alfa.entity_id, fisso)
    await _avanza(hass, freezer, 1)
    alfa.dalla_sua_app(xy_color=color_util.color_hs_to_xy(*estraneo))
    await hass.async_block_till_done()
    await _avanza(hass, freezer, 1)
    assert _turn_on(alfa) == 2  # il segnale e il colore rimesso
    assert segnale_._correzioni == {alfa.entity_id: 1}  # noqa: SLF001
    assert _mostra(alfa, fisso)


async def test_gamut_ricordato_e_dimenticato(hass: HomeAssistant, banco, freezer) -> None:
    """La lampadina alfa mostra il verde come una «gamut B»: il motore lo ricorda e un verde-lime
    d'altri vale come il verde. La lampadina cambia (un'altra lampadina con lo stesso entity_id,
    una «gamut C»): al prossimo colore (azzurro, mostrato pieno di «gamut C») il motore la
    dimentica e il lavanda d'altri si rimette. Di nuovo una «gamut B»: il prossimo colore la fa
    riconoscere (verde) e un azzurro vicino verso il blu resta. Prima il lavanda valeva come
    l'azzurro anche sulla «gamut C»."""
    alfa = LampadinaAColori("alfa", ColorMode.XY, "B")
    segnale_ = await _fisso(hass, banco, freezer, [alfa], alfa.entity_id, "verde")
    await _avanza(hass, freezer, 10)
    assert segnale_._gamut == {alfa.entity_id: B}  # noqa: SLF001
    await _servizio(hass, "light", "turn_on", alfa.entity_id, hs_color=[66.0, 90.0])
    await _avanza(hass, freezer, 3)
    assert _turn_on(alfa) == 2 and segnale_._correzioni == {}  # noqa: SLF001
    alfa.gamut = GAMUT_HUE["C"]
    _vmc(hass, "blu", "Velocità 2")
    await _avanza(hass, freezer, 10)
    assert _turn_on(alfa) == 3 and _mostra(alfa, "azzurro")
    assert segnale_._gamut == {}  # noqa: SLF001
    await _servizio(hass, "light", "turn_on", alfa.entity_id, hs_color=list(LAVANDA))
    await _avanza(hass, freezer, 3)
    assert _turn_on(alfa) == 5 and segnale_._correzioni == {alfa.entity_id: 1}  # noqa: SLF001
    alfa.gamut = GAMUT_HUE["B"]
    _vmc(hass, "bianco", "Velocità 1")
    await _avanza(hass, freezer, 10)
    _vmc(hass, "blu", "Velocità 2")
    await _avanza(hass, freezer, 10)
    assert _turn_on(alfa) == 7 and _mostra(alfa, "azzurro")
    assert segnale_._gamut == {alfa.entity_id: B}  # noqa: SLF001
    await _servizio(hass, "light", "turn_on", alfa.entity_id, hs_color=[H_AZZURRO + 15, 100])
    await _avanza(hass, freezer, 3)
    assert _turn_on(alfa) == 8 and segnale_._correzioni == {}  # noqa: SLF001
    assert _testo(hass) == "Azzurro fisso"


async def test_gamut_ricordato_con_il_giallo_e_le_altre_lampadine(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Il giallo non dice il gamut (una «gamut B» e una «gamut C» lo mostrano quasi uguale): la
    «gamut B» riconosciuta dal rosso resta ricordata; una lampadina in hs (beta, nel gruppo di
    Home Assistant) non ha gamut. Il rosso «gamut B» (16.5, 100) sta fra le tinte dei bianchi
    15-40: vale come il rosso solo come colore della «gamut B» (un comando per colore, nessuna
    correzione). Prima nessun gamut ricordato."""
    assert await async_setup_component(
        hass,
        "light",
        {"light": [{"platform": "group", "name": "gruppo", "entities": ["light.alfa",
                                                                          "light.beta"]}]},
    )
    alfa = LampadinaAColori("alfa", ColorMode.XY, "B")
    beta = LampadinaAColori("beta", ColorMode.HS)
    segnale_ = await _fisso(hass, banco, freezer, [alfa, beta], "light.gruppo", "rosso")
    await _avanza(hass, freezer, 10)
    assert segnale_._gamut == {alfa.entity_id: B}  # noqa: SLF001
    _vmc(hass, "giallo", "Velocità 1")
    await _avanza(hass, freezer, 10)
    assert (_turn_on(alfa), _turn_on(beta)) == (2, 2)
    assert segnale_._gamut == {alfa.entity_id: B}  # noqa: SLF001
    assert segnale_._correzioni == {}  # noqa: SLF001
    assert _mostra(alfa, "giallo") and _mostra(beta, "giallo")


@pytest.mark.parametrize(
    ("hs", "colore", "gamut"),
    [
        (resa_hue(VERDE, "B"), VERDE, B),
        (resa_hue(AZZURRO, "B"), AZZURRO, B),
        (resa_hue(ROSSO, "B"), ROSSO, B),
        (resa_hue(VERDE, "C"), VERDE, None),  # vale già come il verde
        (resa_hue(AZZURRO, "A"), AZZURRO, None),
        ((62.0, 70.0), VERDE, None),  # vicino alla resa «gamut B», non uguale
        ((236.0, 24.0), AZZURRO, None),
    ],
)
def test_gamut_riconosciuto(hs: tuple[float, float], colore: Any, gamut: int | None) -> None:
    """``gamut_riconosciuto``: la resa esatta (entro 2) di un gamut che non vale già come il
    colore (verde, azzurro e rosso «gamut B»), nient'altro; e ``come_mandata`` dà la resa di
    quel gamut solo con il gamut ricordato."""
    assert segnale.gamut_riconosciuto(hs, colore) == gamut
    stato = State("light.alfa", STATE_ON, {"color_mode": "xy", "hs_color": hs, "brightness": 153})
    if gamut is not None:
        assert come_mandata(stato, colore, 60) is False
        assert come_mandata(stato, colore, 60, gamut) is True


# =================== 2. B3-N2: l'azzurro vicino (verso il blu) su una Hue «gamut B» resta
@pytest.mark.parametrize(
    ("spostamento", "saturazione"),
    [(6, 100), (10, 100), (15, 100), (20, 100), (25, 100), (10, 80), (15, 96)],
)
async def test_azzurro_vicino_su_una_hue_gamut_b_resta(
    hass: HomeAssistant, banco, freezer, spostamento: int, saturazione: int
) -> None:
    """Azzurro fisso su una Hue «gamut B»; 10 s dopo un'altra automazione chiede un azzurro
    vicino (6-25 gradi verso il blu, saturazione 80-100): il bridge lo porta sul bordo del
    triangolo e la lampadina lo mostra più saturo del suo azzurro (hs da (244.5, 36.9) a (251.2,
    67.1); la resa dell'azzurro è (241.7, 27.8)); è un colore vicino: nessuna correzione (il
    comando del segnale e quello dell'automazione). Prima si rimetteva (oltre 8,5 dalla resa)."""
    alfa = LampadinaAColori("alfa", ColorMode.XY, "B")
    segnale_ = await _fisso(hass, banco, freezer, [alfa], alfa.entity_id, "azzurro")
    await _avanza(hass, freezer, 10)
    await _servizio(
        hass, "light", "turn_on", alfa.entity_id,
        hs_color=[H_AZZURRO + spostamento, saturazione],
    )
    await _avanza(hass, freezer, 3)
    assert _turn_on(alfa) == 2
    assert segnale_._correzioni == {}  # noqa: SLF001
    assert _testo(hass) == "Azzurro fisso"
    mostrato, resa = _hs(hass, alfa.entity_id), resa_hue(AZZURRO, "B")
    assert mostrato[1] > resa[1] and math.dist(
        segnale.nel_cerchio(mostrato), segnale.nel_cerchio(resa)
    ) > segnale.TOLLERANZA_RESA


@pytest.mark.parametrize(
    "richiesta",
    [
        {"hs_color": [H_AZZURRO - 6, 100]},  # mostrato come un bianco da 11000 K
        {"hs_color": [H_AZZURRO - 10, 100]},  # come uno da 8250 K
        {"hs_color": list(color_util.color_temperature_to_hs(8000))},
        {"hs_color": list(color_util.color_temperature_to_hs(11000))},
        {"hs_color": [240.0, 100.0]},  # blu: lontano, il bridge lo porta al vertice blu
        {"hs_color": [235.0, 80.0]},
    ],
    ids=["azzurro-6", "azzurro-10", "8000K", "11000K", "blu", "blu80"],
)
async def test_controllo_azzurro_verso_il_verde_bianchi_e_blu_su_una_hue_gamut_b(
    hass: HomeAssistant, banco, freezer, richiesta: dict[str, Any]
) -> None:
    """Controllo: su una Hue «gamut B» un azzurro vicino verso il verde (da 6 gradi) è mostrato
    nello stesso punto di un bianco freddo (11000 K, 8250 K) e si rimette come quei bianchi (un
    bianco non vale come un colore); il blu e un blu meno saturo (oltre 30 gradi) si rimettono."""
    alfa = LampadinaAColori("alfa", ColorMode.XY, "B")
    segnale_ = await _fisso(hass, banco, freezer, [alfa], alfa.entity_id, "azzurro")
    await _avanza(hass, freezer, 10)
    await _servizio(hass, "light", "turn_on", alfa.entity_id, **richiesta)
    await _avanza(hass, freezer, 3)
    assert _turn_on(alfa) == 3
    assert segnale_._correzioni == {alfa.entity_id: 1}  # noqa: SLF001
    assert _mostra(alfa, "azzurro")


@pytest.mark.parametrize(
    ("hs", "tagliato", "vale"),
    [
        ((H_AZZURRO + 10, 100), True, True),
        ((H_AZZURRO + 25, 100), True, True),
        # sul bordo, ma mostrato come un bianco da 11000 K (meno saturo della resa)
        ((H_AZZURRO - 6, 100), True, False),
        ((240.0, 100.0), False, False),  # il vertice blu: nessun azzurro vicino ci arriva
        ((235.0, 80.0), False, False),
    ],
)
def test_vicino_tagliato(hs: tuple[float, float], tagliato: bool, vale: bool) -> None:
    """``vicino_tagliato`` e ``colore_vicino`` con il gamut ricordato e il colore xy: un azzurro
    vicino portato dal bridge sul bordo della «gamut B» vale (senza il colore xy no); il blu,
    che il bridge porta al vertice, no; un punto dentro il triangolo (nessun colore portato lì)
    no."""
    xy = _nel_triangolo(hs, "B")
    mostrato = color_util.color_xy_to_hs(*xy)
    assert segnale.vicino_tagliato(xy, AZZURRO, B) is tagliato
    assert segnale.colore_vicino(mostrato, AZZURRO, B, xy) is vale
    assert segnale.colore_vicino(mostrato, AZZURRO, B) is False
    assert segnale.vicino_tagliato((0.3, 0.3), AZZURRO, B) is False


@pytest.mark.parametrize("ordine", [(0, 1, 2), (0, 2, 1)], ids=["antiorario", "orario"])
def test_uscite_dal_bordo_del_triangolo(ordine: tuple[int, int, int]) -> None:
    """``_uscite``: dal punto di mezzo di un lato la perpendicolare verso fuori, da un vertice 9
    direzioni fra le perpendicolari dei suoi due lati, da un punto dentro nessuna; con i
    vertici in un ordine o nell'altro."""
    vertici = (segnale.GAMUT_HUE[B].red, segnale.GAMUT_HUE[B].green, segnale.GAMUT_HUE[B].blue)
    gamut = color_util.GamutType(*(vertici[k] for k in ordine))
    rosso, verde, blu = vertici
    mezzo = color_util.XYPoint((verde.x + blu.x) / 2, (verde.y + blu.y) / 2)
    (dx, dy), = segnale._uscite(mezzo, gamut)  # noqa: SLF001
    assert math.hypot(dx, dy) == pytest.approx(1)
    assert dx * (rosso.x - mezzo.x) + dy * (rosso.y - mezzo.y) < 0  # lontano dal rosso
    assert dx * (verde.x - blu.x) + dy * (verde.y - blu.y) == pytest.approx(0, abs=1e-12)
    assert len(segnale._uscite(blu, gamut)) == 9  # noqa: SLF001
    assert segnale._uscite(color_util.XYPoint(0.3, 0.3), gamut) == []  # noqa: SLF001


# ===================================== 3. B3-N3: i bianchi sotto 1200 K non sono il rosso
BIANCHI_SOTTO_1200 = [
    *((modo, kelvin) for kelvin in (1000, 1100, 1150)
      for modo in ("hs", "rgb", "rgbw", "xy", "xy-A", "xy-C")),
    # una «gamut C» li mostra meno arancio (tinta sotto 20 fino a 1275 K)
    ("xy-C", 1200), ("xy-C", 1250), ("xy-C", 1275),
]


@pytest.mark.parametrize(("modo", "kelvin"), BIANCHI_SOTTO_1200)
async def test_bianco_sotto_1200_k_si_rimette(
    hass: HomeAssistant, banco, freezer, modo: str, kelvin: int
) -> None:
    """Rosso fisso su una lampadina solo a colori; un'altra automazione chiede un bianco da
    1000-1275 K (Home Assistant glielo manda come colore: la lampadina lo mostra con tinta
    16,0-19,9 e saturazione 94-100): la VMC rimette il rosso. Prima valeva come il rosso (le
    tinte dei bianchi da 20 gradi)."""
    nome, _, gamut = modo.partition("-")
    alfa = LampadinaAColori("alfa", MODI[nome], gamut or None)
    segnale_ = await _fisso(hass, banco, freezer, [alfa], alfa.entity_id, "rosso")
    await _avanza(hass, freezer, 10)
    await _servizio(hass, "light", "turn_on", alfa.entity_id, color_temp_kelvin=kelvin)
    await _avanza(hass, freezer, 3)
    assert _turn_on(alfa) == 3
    assert segnale_._correzioni == {alfa.entity_id: 1}  # noqa: SLF001
    assert _mostra(alfa, "rosso")


@pytest.mark.parametrize(
    ("modo", "kelvin"),
    [("hs", 1190), ("rgb", 1190), ("xy-A", 1200), ("rgbww", 1000), ("xy-C", 1300)],
)
async def test_controllo_altri_bianchi_caldi_si_rimettono(
    hass: HomeAssistant, banco, freezer, modo: str, kelvin: int
) -> None:
    """Controllo: i bianchi caldi mostrati con tinta da 20 (1190 K in hs e in rgb, 1200 K su una
    «gamut A», 1300 K su una «gamut C») e 1000 K su una rgbww (Home Assistant le manda il solo
    bianco caldo) si rimettevano già e si rimettono."""
    nome, _, gamut = modo.partition("-")
    alfa = LampadinaAColori("alfa", MODI[nome], gamut or None)
    segnale_ = await _fisso(hass, banco, freezer, [alfa], alfa.entity_id, "rosso")
    await _avanza(hass, freezer, 10)
    await _servizio(hass, "light", "turn_on", alfa.entity_id, color_temp_kelvin=kelvin)
    await _avanza(hass, freezer, 3)
    assert segnale_._correzioni == {alfa.entity_id: 1}  # noqa: SLF001


def test_tinte_dei_bianchi() -> None:
    """``TINTE_DEI_BIANCHI`` da 15 gradi (i bianchi da 1000 K, tinta 15,6, in hs) e il rosso
    pieno (0) e quello di una Hue «gamut A» (359.3) o «gamut C» (10.1) fuori."""
    assert segnale.TINTE_DEI_BIANCHI == (15.0, 40.0)
    assert color_util.color_temperature_to_hs(1000)[0] >= 15
    for gamut in ("A", "C"):
        assert segnale.colore_vicino(resa_hue(ROSSO, gamut), ROSSO) is True


async def test_controllo_limite_hue_gamut_b_bianco_mandato_come_colore(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Controllo del limite scritto nella voce 23 e nei README: una Hue «gamut B» mostra un
    bianco da 1000 K mandato come colore come il suo rosso: resta (nessuna correzione)."""
    alfa = LampadinaAColori("alfa", ColorMode.XY, "B")
    segnale_ = await _fisso(hass, banco, freezer, [alfa], alfa.entity_id, "rosso")
    await _avanza(hass, freezer, 10)
    await _servizio(hass, "light", "turn_on", alfa.entity_id, color_temp_kelvin=1000)
    await _avanza(hass, freezer, 3)
    assert _turn_on(alfa) == 2
    assert segnale_._correzioni == {}  # noqa: SLF001


def _bianchi_come(colore: Any, gamut: str) -> list[int]:
    """I bianchi (kelvin, a passi di 25) che una Hue del ``gamut`` ricordata, ricevuti come
    colore, mostra come il colore del segnale ``colore``."""
    vale = []
    for kelvin in range(1000, 40001, 25):
        xy = _nel_triangolo(color_util.color_temperature_to_hs(kelvin), gamut)
        indice = list(GAMUT_HUE).index(gamut)
        if segnale.colore_vicino(color_util.color_xy_to_hs(*xy), colore, indice, xy):
            vale.append(kelvin)
    return vale


def test_numeri_del_limite_nei_testi() -> None:
    """I numeri del limite (voce 23, README) sono quelli del motore: su una Hue «gamut B» i
    bianchi mandati come colore valgono come il rosso sotto 1300 K e come l'azzurro da 11300 K
    in su; su una «gamut C» nessuno."""
    rossi, azzurri = _bianchi_come(ROSSO, "B"), _bianchi_come(AZZURRO, "B")
    assert rossi == list(range(1000, 1300, 25))
    assert azzurri == list(range(11300, 40001, 25))
    assert _bianchi_come(ROSSO, "C") == _bianchi_come(AZZURRO, "C") == []
    assert _bianchi_come(VERDE, "B") == []


# ============================================================ 4. testi (B3-N3, B3-N5, B3-N4)
LIMITE_IT = (
    "Se altri (un'app, una scena) cambiano il colore della lampadina o la rendono bianca, la VMC"
    " rimette il colore del segnale (al massimo 3 volte per colore); un colore vicino resta. Una"
    " Hue «gamut B» (le prime Hue, fino al 2015) mostra i bianchi mandati come colore fino a"
    " 1293 K come il rosso e da 11296 K in su come l'azzurro: quei bianchi restano. Lì un azzurro"
    " vicino che tende al verde appare biancastro: resta fino a 5 gradi di tinta con saturazione"
    " da 80 in su (con saturazione 60 fino a 2 gradi); da 6 gradi la VMC rimette il colore del"
    " segnale."
)  # 10.3.14 (C3-N2): i numeri esatti (tests/test_v10314_segnale_gamut.py)
LIMITE_EN = (
    "If something else (an app, a scene) changes the bulb colour or turns it white, the unit"
    " puts the signal colour back (at most 3 times per colour); a close colour stays. A Hue"
    " «gamut B» bulb (the first Hue bulbs, up to 2015) shows whites sent as a colour up to"
    " 1293 K like the red and from 11296 K up like the light blue: those whites stay. There a"
    " close light blue leaning towards green looks whitish: it stays up to 5 degrees of hue with"
    " saturation 80 or more (with saturation 60 up to 2 degrees); from 6 degrees the unit puts"
    " the signal colour back."
)  # 10.3.14 (C3-N2)


def _it_en(percorso: Path) -> tuple[str, str]:
    """La parte italiana e quella inglese di un README (spazi ridotti)."""
    return _italiano(percorso), _inglese(percorso)


def test_voce_23_colore_rimesso_e_limite_hue_gamut_b() -> None:
    """Voce 23 (Note): il colore cambiato da altri si rimette, il colore vicino resta e il
    limite delle Hue «gamut B» (B3-N3), con ``CORREZIONI_MAX``."""
    assert segnale.CORREZIONI_MAX == 3
    assert _voce(23).count(LIMITE_IT) == 1


@pytest.mark.parametrize("percorso", README, ids=["README", ".github"])
def test_readme_colore_rimesso_e_limite_hue_gamut_b(percorso: Path) -> None:
    """Il dettaglio del Segnale Luminoso nei due README, IT ed EN: la stessa nota della voce 23."""
    it, en = _it_en(percorso)
    assert it.count(LIMITE_IT) == 1 and LIMITE_EN not in it
    assert en.count(LIMITE_EN) == 1 and LIMITE_IT not in en


@pytest.mark.parametrize("percorso", README, ids=["README", ".github"])
def test_readme_sintesi_invio_spento_anche_la_prova(percorso: Path) -> None:
    """B3-N5: la sintesi del Segnale Luminoso (IT ed EN) dice «il segnale o la Prova», come il
    dettaglio e le voci 16 e 23. Prima solo «il segnale»."""
    it, en = _it_en(percorso)
    assert it.count(
        "spegnendo **Invio Segnale Luminoso** mentre mostra il segnale o la Prova si spegne"
    ) == 1
    assert "mentre mostra il segnale si spegne" not in it
    assert en.count(
        "turning off **Invio Segnale Luminoso** while it shows the signal or the test turns it"
        " off"
    ) == 1
    assert "while it shows the signal turns it off" not in en


def test_commento_delle_prove_10312_audit2() -> None:
    """B3-N4: il commento in testa a ``test_v10312_audit2_segnale.py`` nomina le 12 prove senza
    «controllo» nel nome che passano anche su 544baef (prima diceva che falliscono tutte)."""
    modulo = ast.parse((RADICE / "tests" / "test_v10312_audit2_segnale.py").read_text("utf-8"))
    commento = " ".join((ast.get_docstring(modulo) or "").split())
    assert "le 12 di ``test_giallo_vicino_reso_da_una_hue`` (10 casi) e" in commento
    assert "``test_giallo_vicino_d_altri_su_una_hue`` (2 casi), che passano su tutte e due" in (
        commento
    )
    nomi = {
        f.name
        for f in modulo.body
        if isinstance(f, ast.AsyncFunctionDef | ast.FunctionDef) and f.name.startswith("test_")
    }
    assert {"test_giallo_vicino_reso_da_una_hue", "test_giallo_vicino_d_altri_su_una_hue"} <= nomi


async def test_controllo_un_comando_per_colore_su_ogni_gamut(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Controllo (A3-N2): verde, azzurro, rosso, giallo e viola di fila su una Hue di ogni gamut
    e su una xy di un'altra marca: un solo comando per colore, nessuna correzione."""
    lampadine = [
        LampadinaAColori(f"l{indice}", ColorMode.XY, gamut)
        for indice, gamut in enumerate(("A", "B", "C", None))
    ]
    assert await async_setup_component(
        hass,
        "light",
        {"light": [{"platform": "group", "name": "gruppo",
                    "entities": [lampadina.entity_id for lampadina in lampadine]}]},
    )
    segnale_ = await _fisso(hass, banco, freezer, lampadine, "light.gruppo", "verde")
    for led, velocita in (("blu", "Velocità 2"), ("rosso", "Velocità 2"),
                          ("giallo", "Velocità 1"), ("bianco", "Velocità 1")):
        await _avanza(hass, freezer, 30)
        _vmc(hass, led, velocita)
    await _avanza(hass, freezer, 30)
    assert [_turn_on(lampadina) for lampadina in lampadine] == [5] * 4
    assert segnale_._correzioni == {}  # noqa: SLF001
