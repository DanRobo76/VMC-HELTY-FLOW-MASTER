"""10.3.12: il Segnale Luminoso, correzioni dell'audit 1:1 della 10.3.11 (agente A3).

1. A3-R1: con [Invio Segnale Luminoso] su ON e la VMC ON-Line, scegliendo «Aggiorna Elenco
   Lampadine» (il modo, scritto nella voce 23, per liberare una lampadina) compare la notifica
   che chiede di scegliere la lampadina (voce 23, Note: «Con [Invio Segnale Luminoso] su ON, la
   VMC ON-Line e nessuna lampadina scelta compare una sola notifica...»). Prima compariva solo
   al momento successivo (Invio spento e riacceso, VMC di nuovo ON-Line, avvio, Agg. Sensori).
2. A3-R2: il Panic Button durante la Prova con Invio già su OFF spegne la lampadina (voce 23,
   Note: «Con [Invio Segnale Luminoso] su OFF (anche dal Panic Button) la lampadina si spegne
   se in quel momento mostra il segnale o la Prova»). Prima tornava com'era.
3. A3-R3: una lampadina diventata bianca (o quasi) non vale più come il rosso, il giallo o
   l'azzurro del segnale: si guarda anche la saturazione (``colore_vicino``), e il
   colore si rimette (voce 23, Note: «...rimette il colore se la lampadina si riaccende con il
   suo»; release 10.3.11: «Se un'altra automazione cambia il colore, la VMC lo rimette»). Per
   Home Assistant il bianco ha la tinta del rosso (rgb (255, 255, 255) → hs (0, 0)): prima il
   motore credeva che la lampadina mostrasse già il colore. I tre punti: la lampadina sola
   (``come_mandata`` in ``_luce_cambiata``), la lampadina di un gruppo (``_rimanda``) e un cambio
   entro 5 s da una chiamata del segnale (``Chiamata.coerente``). Il colore vale da
   ``SATURAZIONE_MIN`` (60) in su e mai fra le tinte dei bianchi caldi (``TINTE_DEI_BIANCHI``,
   20-40 gradi, dalla 10.3.13 15-40; 10.3.12, audit della 10.3.12, A3-N1: prima 15-45 e da
   75 in su, vedi ``test_v10312_audit2_segnale.py``; A3-N4: le prove sul bianco con i valori
   che Home Assistant scrive davvero per ogni modo colore, prima scritti a mano): i controlli con
   una lampadina Hue «gamut A» (viola hs (262.3, 67.5), azzurro (188.4, 72.5)) provano che i
   colori che una lampadina non sa fare pieni valgono ancora (con 75 dappertutto il battito
   in volo non si riconosceva più e la lampadina spenta a mano si riaccendeva viola).

Ogni prova ``test_*`` qui sotto non passa sulla 10.3.11 (tag v10.3.11, 15ba182) e passa con
la 10.3.12, tranne quelle con «controllo» nel nome, che passano su tutte e due.
"""

from __future__ import annotations

from datetime import timedelta
from typing import Any

import pytest
from homeassistant.components import persistent_notification
from homeassistant.components.light import ATTR_BRIGHTNESS, ATTR_XY_COLOR, ColorMode
from homeassistant.components.persistent_notification.helpers import (
    _async_get_or_create_notifications,
)
from homeassistant.const import STATE_OFF, STATE_ON
from homeassistant.core import HomeAssistant, State
from homeassistant.util import color as color_util

import custom_components.vmc_master  # noqa: F401  # prima delle fixture (vedi conftest)
from custom_components.vmc_master.nativa import segnale as modulo
from custom_components.vmc_master.nativa.assemblaggio import aggiungi_con_piattaforme
from custom_components.vmc_master.nativa.segnale import (
    AGGIORNA_ELENCO,
    AZZURRO,
    DA_SCEGLIERE,
    GIALLO,
    IN_PAUSA,
    NOTIFICA_DA_SCEGLIERE,
    NOTIFICA_TUTTE_USATE,
    PROVA_SECONDI,
    ROSSO,
    SITUAZIONI,
    SPENTO,
    VERDE,
    VIOLA,
    come_mandata,
    passo_prova,
)
from tests.test_v1032_segnale import _lampadine_vere
from tests.test_v10312_audit2_segnale import MODI, LampadinaAColori
from tests.test_v10311_segnale import Lampadina, _accendi, _fine_fascia, _gira
from tests.test_v1037_segnale_gruppi import (
    ALFA,
    BETA,
    GAMMA,
    GRUPPO,
    _gruppo_yaml,
    _lampadine,
)
from tests.test_v101_voce_notifiche import (
    TIMER_RIMASTI,
    _avvia,
    rete_finta,  # noqa: F401  # la fixture automatica (VMC finta, nessuna rete)
)
from tests.test_v103_segnale_luminoso import (  # noqa: F401  (banco: fixture)
    INVIO,
    IP,
    LAMPADINA,
    NOME_STATUS,
    NOTIFICA,
    PROVA,
    RIMETTI_SALOTTO,
    SALOTTO,
    SALOTTO_ACCESO,
    _avanza,
    _dati,
    _lampadina,
    _ora,
    _parte_e_si_ferma,
    _scegli,
    _scegli_doppione,
    _servizi_luce,
    _servizio,
    _testo,
    _vmc,
    banco,
)

ROSSO_HS = (0.0, 100.0)


def _notifiche(hass: HomeAssistant) -> dict[str, Any]:
    return _async_get_or_create_notifications(hass)


# ============================================================ 1. A3-R1: la notifica
async def test_notifica_scegliendo_aggiorna_elenco_con_invio_acceso(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Segnale acceso sul salotto, VMC ON-Line: scegliendo «Aggiorna Elenco Lampadine» la
    lampadina torna com'era e compare subito la notifica (una sola); sparisce scegliendo la
    lampadina o spegnendo Invio."""
    freezer.move_to(_ora(10))
    chiamate = _servizi_luce(hass)
    notifiche = _notifiche(hass)
    hass.states.async_set(NOME_STATUS, "Nord")
    hass.states.async_set(IP, "ON-Line")
    _lampadina(hass, **SALOTTO_ACCESO)
    _vmc(hass, "bianco")
    await banco()
    await _scegli(hass, LAMPADINA, SALOTTO)
    await _servizio(hass, "switch", "turn_on", INVIO)
    assert _testo(hass) == "Verde fisso" and NOTIFICA not in notifiche
    await _scegli(hass, LAMPADINA, AGGIORNA_ELENCO)
    assert _testo(hass) == DA_SCEGLIERE
    assert _dati(chiamate)[-1] == RIMETTI_SALOTTO
    assert hass.states.get(INVIO).state == STATE_ON
    assert notifiche[NOTIFICA]["message"] == NOTIFICA_DA_SCEGLIERE
    assert notifiche[NOTIFICA]["title"] == 'VMC "Nord"'
    assert [n for n in notifiche if "segnale_luminoso" in n] == [NOTIFICA]  # una sola
    await _scegli(hass, LAMPADINA, SALOTTO)
    assert NOTIFICA not in notifiche
    await _scegli(hass, LAMPADINA, AGGIORNA_ELENCO)
    assert notifiche[NOTIFICA]["message"] == NOTIFICA_DA_SCEGLIERE
    await _servizio(hass, "switch", "turn_off", INVIO)
    assert NOTIFICA not in notifiche


async def test_notifica_aggiorna_elenco_lampadina_usata_altrove(
    hass: HomeAssistant, banco
) -> None:
    """La stessa lampadina scelta in due VMC (scelta doppia di prima della 10.3.9): la VMC
    «prova» sceglie «Aggiorna Elenco Lampadine» con Invio acceso; l'unica lampadina a colori
    resta all'altra VMC, la notifica lo dice e spiega come liberarla (voce 23)."""
    notifiche = _notifiche(hass)
    hass.states.async_set(IP, "ON-Line")
    _lampadina(hass, **SALOTTO_ACCESO)
    await banco()
    await banco("nord")
    await _scegli_doppione(hass, "select.vmc_nord_selected_light_entity", SALOTTO)
    await _scegli_doppione(hass, LAMPADINA, SALOTTO)
    await _servizio(hass, "switch", "turn_on", INVIO)
    assert NOTIFICA not in notifiche
    await _scegli(hass, LAMPADINA, AGGIORNA_ELENCO)
    assert hass.states.get(LAMPADINA).attributes["options"] == [AGGIORNA_ELENCO]
    assert notifiche[NOTIFICA]["message"] == NOTIFICA_TUTTE_USATE


async def test_aggiorna_elenco_di_nuovo_rimette_la_notifica_tolta(
    hass: HomeAssistant, banco
) -> None:
    """Invio acceso senza lampadina, VMC ON-Line: la notifica tolta dall'utente torna
    scegliendo di nuovo «Aggiorna Elenco Lampadine» (sempre una sola: stesso id)."""
    notifiche = _notifiche(hass)
    hass.states.async_set(IP, "ON-Line")
    _lampadina(hass, **SALOTTO_ACCESO)
    await banco()
    await _servizio(hass, "switch", "turn_on", INVIO)
    assert notifiche[NOTIFICA]["message"] == NOTIFICA_DA_SCEGLIERE
    persistent_notification.async_dismiss(hass, NOTIFICA)
    await hass.async_block_till_done()
    assert NOTIFICA not in notifiche
    await _scegli(hass, LAMPADINA, AGGIORNA_ELENCO)
    assert notifiche[NOTIFICA]["message"] == NOTIFICA_DA_SCEGLIERE


async def test_controllo_aggiorna_elenco_senza_notifica(hass: HomeAssistant, banco) -> None:
    """Controllo: «Aggiorna Elenco Lampadine» con Invio su OFF non fa comparire la notifica;
    con Invio su ON e la VMC OFF-Line nemmeno (arriva quando la VMC torna ON-Line)."""
    notifiche = _notifiche(hass)
    hass.states.async_set(IP, "ON-Line")
    _lampadina(hass, **SALOTTO_ACCESO)
    await banco()
    await _scegli(hass, LAMPADINA, SALOTTO)
    await _scegli(hass, LAMPADINA, AGGIORNA_ELENCO)
    assert NOTIFICA not in notifiche
    await _scegli(hass, LAMPADINA, SALOTTO)
    await _servizio(hass, "switch", "turn_on", INVIO)
    hass.states.async_set(IP, "OFF-Line")
    await hass.async_block_till_done()
    await _scegli(hass, LAMPADINA, AGGIORNA_ELENCO)
    assert NOTIFICA not in notifiche
    hass.states.async_set(IP, "ON-Line")
    await hass.async_block_till_done()
    assert notifiche[NOTIFICA]["message"] == NOTIFICA_DA_SCEGLIERE


# ======================================================= 2. A3-R2: Panic Button e Prova
async def _prova_con_invio(hass: HomeAssistant, banco, freezer, invio: bool):
    """Il salotto acceso (hs, metà luminosità), la VMC in funzione senza allerte; Invio su ON
    o su OFF, poi la Prova fino al secondo passo (verde, respiro lento)."""
    freezer.move_to(_ora(10))
    chiamate = _servizi_luce(hass)
    _lampadina(hass, **SALOTTO_ACCESO)
    _vmc(hass, "bianco")
    segnale = await banco()
    await _scegli(hass, LAMPADINA, SALOTTO)
    if invio:
        await _servizio(hass, "switch", "turn_on", INVIO)
    await _servizio(hass, "button", "press", PROVA)
    await _avanza(hass, freezer, PROVA_SECONDI)
    assert _testo(hass) == passo_prova(list(SITUAZIONI.values())[1])
    assert _dati(chiamate)[-1][1].get("rgb_color") == list(VERDE)  # mostra la Prova
    return segnale, chiamate


async def test_panic_durante_la_prova_con_invio_spento(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Invio già su OFF: il Panic Button durante la Prova ferma la Prova e spegne la
    lampadina (prima la rimetteva com'era, accesa); poi nessun altro comando."""
    segnale, chiamate = await _prova_con_invio(hass, banco, freezer, invio=False)
    prima = len(chiamate)
    segnale.agganci()["bottone_panico"]({})
    await hass.async_block_till_done()
    assert _dati(chiamate[prima:]) == [("turn_off", {"entity_id": SALOTTO})]
    assert hass.states.get(INVIO).state == STATE_OFF
    assert _testo(hass) == SPENTO and segnale.fotografia is None
    await _avanza(hass, freezer, 8 * PROVA_SECONDI)
    assert len(chiamate) == prima + 1


async def test_controllo_panic_durante_la_prova_con_invio_acceso(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Controllo: con Invio su ON lo stesso Panic Button spegne Invio e la lampadina."""
    segnale, chiamate = await _prova_con_invio(hass, banco, freezer, invio=True)
    prima = len(chiamate)
    segnale.agganci()["bottone_panico"]({})
    await hass.async_block_till_done()
    assert _dati(chiamate[prima:]) == [("turn_off", {"entity_id": SALOTTO})]
    assert hass.states.get(INVIO).state == STATE_OFF and segnale.fotografia is None


async def test_controllo_panic_senza_prova_con_invio_spento(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Controllo: senza Prova e con Invio su OFF la lampadina non mostra nulla: il Panic
    Button la lascia com'è (voce 23: «altrimenti resta com'è»)."""
    freezer.move_to(_ora(10))
    chiamate = _servizi_luce(hass)
    _lampadina(hass, **SALOTTO_ACCESO)
    _vmc(hass, "bianco")
    segnale = await banco()
    await _scegli(hass, LAMPADINA, SALOTTO)
    segnale.agganci()["bottone_panico"]({})
    await hass.async_block_till_done()
    assert chiamate == [] and hass.states.get(SALOTTO).state == STATE_ON


@TIMER_RIMASTI
async def test_panic_button_della_vmc_durante_la_prova(hass: HomeAssistant, freezer) -> None:
    """Dentro una VMC nativa intera (fuori linea): lo script Panic Button del motore durante
    la Prova con Invio su OFF spegne la lampadina."""
    freezer.move_to(_ora(10))
    (vmc,) = await _avvia(hass)
    chiamate = _servizi_luce(hass)
    _lampadina(hass, **SALOTTO_ACCESO)
    await hass.async_block_till_done()
    await _scegli(hass, "select.vmc_master_selected_light_entity", SALOTTO)
    assert hass.states.get("switch.vmc_master_segnale_luminoso").state == STATE_OFF
    await _servizio(hass, "button", "press", "button.vmc_master_segnale_luminoso_prova")
    in_corso = "sensor.vmc_master_segnale_luminoso_in_corso"
    assert hass.states.get(in_corso).state.startswith("Prova in corso")
    await _parte_e_si_ferma(vmc, "bottone_panico")
    assert chiamate[-1].service == "turn_off"
    assert chiamate[-1].data == {"entity_id": SALOTTO}
    assert hass.states.get(in_corso).state == SPENTO
    assert vmc.segnale.fotografia is None


async def test_panic_durante_la_prova_di_un_gruppo_con_invio_spento(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Gruppo di Home Assistant [alfa, beta, gamma] accese, Prova con Invio su OFF; gamma
    spenta a mano durante la Prova. Panic Button: alfa e beta si spengono (lampadina per
    lampadina; prima tornavano com'erano), gamma resta come l'ha lasciata l'utente."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    await _gruppo_yaml(hass, [ALFA, BETA, GAMMA])
    vere = await _lampadine(hass, alfa=True, beta=True, gamma=True)
    _vmc(hass, "bianco")
    segnale = await banco()
    await _scegli(hass, LAMPADINA, GRUPPO)
    await _servizio(hass, "button", "press", PROVA)
    await _avanza(hass, freezer, 1)
    assert all(v.hs_color == pytest.approx((110.588, 100.0), abs=0.01) for v in vere.values())
    await _servizio(hass, "light", "turn_off", GAMMA)
    assert segnale.fotografia["spente_a_mano"] == [GAMMA]
    gamma_prima = len(vere[GAMMA].chiamate)
    segnale.agganci()["bottone_panico"]({})
    await hass.async_block_till_done()
    await _avanza(hass, freezer, 1)
    assert [hass.states.get(x).state for x in (ALFA, BETA, GAMMA)] == [STATE_OFF] * 3
    assert [c[0] for c in vere[ALFA].chiamate[-1:] + vere[BETA].chiamate[-1:]] == ["turn_off"] * 2
    assert len(vere[GAMMA].chiamate) == gamma_prima
    assert _testo(hass) == SPENTO and segnale.fotografia is None


# ============================================== 3. A3-R3: il bianco non è un colore
# 10.3.12 (audit della 10.3.12, A3-N4): i bianchi come li scrive davvero Home Assistant. Prima
# la prova usava valori scritti a mano che Home Assistant non scrive per quei modi colore: xy
# (0.5, 0.415) «circa 2200 K» (per 2200 K una lampadina xy riceve xy (0.579, 0.388), hs (29.72,
# 83.92)), xy (0.45, 0.41) «circa 2800 K» (riceve (0.516, 0.386), hs (27.93, 62.35)) e xy
# (0.3127, 0.329) «6500 K» (riceve (0.326, 0.333), hs (48, 1.96)): non vedeva i bianchi caldi
# che valevano ancora come il rosso o il giallo (A3-N1).
BIANCHI_IN_KELVIN = {
    # color_temp_kelvin: hs scritto da Home Assistant per la lampadina hs, xy, rgb o rgbw,
    # rgbww (bianchi 2000-6535 K)
    2000: ((30.601, 94.547), (30.504, 93.333), (30.622, 94.51), (30.621, 94.771)),
    2200: ((29.797, 84.644), (29.72, 83.922), (29.722, 84.706), (29.735, 84.962)),
    2400: ((29.151, 76.27), (29.062, 75.294), (29.072, 76.078), (29.318, 75.862)),
    2450: ((29.009, 74.364), (29.043, 73.725), (29.053, 74.51), (28.916, 74.107)),
    2700: ((28.395, 65.723), (28.554, 65.098), (28.571, 65.882), (28.571, 65.625)),
    2800: ((28.187, 62.618), (27.925, 62.353), (28.125, 62.745), (27.857, 62.222)),
    4000: ((26.812, 34.87), (26.966, 34.902), (26.966, 34.902), (27.692, 35.455)),
    6500: ((49.231, 1.944), (48.0, 1.961), (48.0, 1.961), (60.0, 1.307)),
}
BIANCHI = [
    *[
        (modo, {"color_temp_kelvin": kelvin}, hs[colonna])
        for kelvin, hs in BIANCHI_IN_KELVIN.items()
        for modo, colonna in (("hs", 0), ("xy", 1), ("rgb", 2), ("rgbw", 2), ("rgbww", 3))
    ],
    ("rgbww_2200_4000", {"color_temp_kelvin": 2200}, (29.767, 84.314)),
    ("rgbww_2200_4000", {"color_temp_kelvin": 2700}, (28.475, 65.556)),
    # il bianco della ruota dei colori (rgb (255, 255, 255)): per Home Assistant ha la tinta
    # del rosso
    ("hs", {"rgb_color": [255, 255, 255]}, (0.0, 0.0)),
    ("xy", {"rgb_color": [255, 255, 255]}, (0.0, 0.392)),  # xy (0.323, 0.329)
    ("rgb", {"rgb_color": [255, 255, 255]}, (0.0, 0.0)),
    ("rgbw", {"rgb_color": [255, 255, 255]}, (0.0, 0.0)),  # rgbw (0, 0, 0, 255)
    ("rgbww", {"rgb_color": [255, 255, 255]}, (0.0, 0.0)),  # rgbww (0, 76, 141, 255, 255)
    # i canali bianchi
    ("rgbw", {"rgbw_color": [0, 0, 0, 255]}, (0.0, 0.0)),
    ("rgbww", {"rgbww_color": [0, 0, 0, 255, 255]}, (27.66, 55.294)),
    ("rgbww_2200_4000", {"rgbww_color": [0, 0, 0, 255, 255]}, (28.28, 61.569)),
    ("rgbww", {"rgbww_color": [0, 0, 0, 0, 255]}, (30.622, 94.51)),  # solo il bianco caldo
    ("rgbww", {"rgbww_color": [0, 0, 0, 255, 0]}, (60.0, 1.569)),  # solo il bianco freddo
]


@pytest.mark.parametrize(
    ("modo", "richiesta", "hs"),
    BIANCHI,
    ids=[
        f"{modo}-{next(iter(r.values()))}".replace(" ", "")
        + ("K" if "color_temp_kelvin" in r else "")
        for modo, r, _hs in BIANCHI
    ],
)
async def test_il_bianco_non_vale_come_il_colore(
    hass: HomeAssistant, modo: str, richiesta: dict[str, Any], hs: tuple[float, float]
) -> None:
    """Una lampadina solo a colori (un solo modo colore) diventa bianca per un'altra
    automazione (``light.turn_on`` con il bianco, alla luminosità 153 del segnale al 60 %):
    Home Assistant le manda il bianco nel suo modo e scrive lo stato (``hs_color`` compreso)
    dal colore che la lampadina dice di avere. Quel bianco non vale come nessun colore del
    segnale: né per ``come_mandata`` (lampadina sola) né per ``colore_vicino`` (gruppo,
    ``Chiamata.coerente``). 10.3.12 (audit della 10.3.12, A3-N4): prima i valori erano scritti
    a mano e i bianchi caldi da 2000 a 2400 K, che Home Assistant scrive con la tinta 29-31 e
    la saturazione da 75, mancavano (A3-N1: valevano come il rosso o il giallo)."""
    oggetto = modo.split("_")[0]
    lampadina = LampadinaAColori("alfa", MODI[oggetto])
    if modo == "rgbww_2200_4000":
        lampadina._attr_min_color_temp_kelvin = 2200  # noqa: SLF001
        lampadina._attr_max_color_temp_kelvin = 4000  # noqa: SLF001
    await (await aggiungi_con_piattaforme(hass))("light", [lampadina])
    await hass.async_block_till_done()
    await hass.services.async_call(
        "light", "turn_on", {"entity_id": "light.alfa", "brightness": 153, **richiesta},
        blocking=True,
    )
    stato = hass.states.get("light.alfa")
    assert stato.attributes["color_mode"] == oggetto
    assert stato.attributes["brightness"] == 153
    assert stato.attributes["hs_color"] == pytest.approx(hs, abs=0.002)
    colori = {"rosso": ROSSO, "giallo": GIALLO, "verde": VERDE, "azzurro": AZZURRO,
              "viola": VIOLA}
    vale = [
        nome
        for nome, colore in colori.items()
        if come_mandata(stato, colore, 60)
        or modulo.colore_vicino(stato.attributes["hs_color"], colore)
    ]
    assert vale == []


def test_soglie_del_bianco() -> None:
    """Le soglie di ``colore_vicino``: il colore vale da ``SATURAZIONE_MIN`` (60) in su e mai
    fra le ``TINTE_DEI_BIANCHI`` (20-40 gradi; 10.3.12, audit della 10.3.12, A3-N1: prima 15-45
    con ``SATURAZIONE_MIN_BIANCHI`` = 75, tolta; poi 20-45, ma un giallo vicino che una Hue
    mostra fra 42 e 45 gradi non valeva più come il giallo; 10.3.13, audit della 10.3.12
    pubblicata, B3-N3: 15-40, i bianchi sotto 1200 K hanno la tinta 15,5-19,8, vedi
    ``test_v10313_segnale.py``)."""
    assert modulo.SATURAZIONE_MIN == 60.0
    assert modulo.TINTE_DEI_BIANCHI == (15.0, 40.0)
    assert not hasattr(modulo, "SATURAZIONE_MIN_BIANCHI")


@pytest.mark.parametrize(
    ("hs", "modo", "colore"),
    [
        ((0.0, 100.0), "hs", ROSSO),
        ((5.0, 85.0), "hs", ROSSO),  # arrotondato dalla lampadina
        ((10.1, 100.0), "xy", ROSSO),  # Hue «gamut C»
        ((187.6, 77.3), "xy", AZZURRO),  # Hue «gamut C»
        ((49.3, 79.2), "xy", GIALLO),  # Hue «gamut C»
        ((273.6, 91.8), "xy", VIOLA),  # Hue «gamut C»
        ((262.3, 67.5), "xy", VIOLA),  # Hue «gamut A»
        ((188.4, 72.5), "xy", AZZURRO),  # Hue «gamut A»
        ((359.3, 100.0), "xy", ROSSO),  # Hue «gamut A»
        ((16.5, 100.0), "xy", ROSSO),  # Hue «gamut B», fra le tinte dei bianchi
        ((49.1, 78.0), "xy", GIALLO),  # Hue «gamut B»
        ((106.0, 98.0), "hs", VERDE),
        ((5.0, 61.0), "hs", ROSSO),  # fuori dalle tinte dei bianchi basta 60
        ((44.0, 76.0), "hs", GIALLO),  # appena fuori dalle tinte dei bianchi (20-40)
        ((45.5, 61.0), "hs", GIALLO),  # 10.3.12 (audit della 10.3.12, A3-N1)
    ],
)
def test_controllo_colori_del_segnale_arrotondati(
    hs: tuple[float, float], modo: str, colore: tuple[int, int, int]
) -> None:
    """Controllo: i colori del segnale arrotondati dalla lampadina, o di una lampadina che
    non arriva al colore pieno (Hue «gamut C», la più diffusa, e le più vecchie «gamut A» e
    «gamut B»), valgono come quelli mandati. 10.3.13 (audit della 10.3.12 pubblicata, B3-N1):
    con il gamut che il motore riconosce dal colore che la lampadina scrive dopo il comando
    (``gamut_riconosciuto``, solo in xy; il rosso «gamut B» (16.5, 100) sta fra le tinte dei
    bianchi 15-40 e vale solo per una lampadina che mostra i colori come una «gamut B»)."""
    stato = State(SALOTTO, STATE_ON, {"color_mode": modo, "hs_color": hs, "brightness": 153})
    gamut = modulo.gamut_riconosciuto(hs, colore) if modo == "xy" else None
    assert come_mandata(stato, colore, 60, gamut) is True


def _com_e(hass: HomeAssistant, lampadina: str) -> tuple[Any, ...]:
    stato = hass.states.get(lampadina)
    a = stato.attributes
    return (stato.state, a.get("color_mode"), tuple(a.get("hs_color") or ()), a.get("brightness"))


async def _fisso_sul_salotto(
    hass: HomeAssistant, banco, freezer, led: str, velocita: str, testo: str
):
    """Il salotto vero (hs, i servizi light.* passano da Home Assistant), il colore fisso
    ``testo`` al 60 % (luminosità 153)."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    salotto, _cucina = await _lampadine_vere(hass)
    _vmc(hass, led, velocita)
    segnale = await banco()
    await _scegli(hass, LAMPADINA, SALOTTO)
    await _servizio(hass, "switch", "turn_on", INVIO)
    assert _testo(hass) == testo
    return segnale, salotto


FISSI = {
    "rosso": ("rosso", "Velocità 2", "Rosso fisso", ROSSO_HS),
    "giallo": ("giallo", "Velocità 1", "Giallo fisso", (51.765, 100.0)),
    "azzurro": ("blu", "Velocità 2", "Azzurro fisso", (185.882, 100.0)),
}


@pytest.mark.parametrize(
    ("fisso", "dati"),
    [
        ("rosso", {"rgb_color": [255, 255, 255]}),
        ("rosso", {"xy_color": [0.323, 0.329]}),
        # 10.3.12 (audit della 10.3.12, A3-N4): i bianchi caldi come Home Assistant li manda
        # a una lampadina solo a colori (color_temp_kelvin → hs; prima 2700 K scritto a mano
        # come (28.4, 65.7) e nessun bianco da 2000 a 2400 K, che valeva come il colore: A3-N1)
        ("giallo", {"hs_color": [28.395, 65.723]}),  # 2700 K
        ("giallo", {"hs_color": [29.797, 84.644]}),  # 2200 K
        ("rosso", {"hs_color": [29.797, 84.644]}),  # 2200 K
        ("giallo", {"hs_color": [30.0, 20.0]}),
        ("azzurro", {"hs_color": [210.0, 15.0]}),
    ],
    ids=["rosso_rgb_bianco", "rosso_xy_bianco", "giallo_2700K", "giallo_2200K", "rosso_2200K",
         "giallo_bianco_caldo", "azzurro_bianco_freddo"],
)
async def test_altra_automazione_mette_il_bianco(
    hass: HomeAssistant, banco, freezer, fisso: str, dati: dict[str, Any]
) -> None:
    """Lampadina sola (``_luce_cambiata``): 10 s dopo il comando del segnale un'altra
    automazione mette la lampadina bianca alla stessa luminosità: il colore si rimette (una
    correzione); prima la lampadina restava bianca e il sensore diceva il colore."""
    led, velocita, testo, hs = FISSI[fisso]
    segnale, salotto = await _fisso_sul_salotto(hass, banco, freezer, led, velocita, testo)
    await _avanza(hass, freezer, 10)
    salotto.chiamate.clear()
    await _servizio(hass, "light", "turn_on", SALOTTO, brightness=153, **dati)
    await _avanza(hass, freezer, 1)
    assert _com_e(hass, SALOTTO)[:2] == (STATE_ON, "hs")
    assert _com_e(hass, SALOTTO)[2] == pytest.approx(hs, abs=0.01)
    assert _com_e(hass, SALOTTO)[3] == 153
    assert len(salotto.chiamate) == 2  # quella dell'automazione e il colore rimesso
    assert segnale._correzioni.get(SALOTTO) == 1  # noqa: SLF001
    assert _testo(hass) == testo


@pytest.mark.parametrize(
    "hs", [(5.0, 85.0), (10.1, 100.0)], ids=["arrotondato", "hue_gamut_c"]
)
async def test_controllo_rosso_arrotondato_resta(
    hass: HomeAssistant, banco, freezer, hs: tuple[float, float]
) -> None:
    """Controllo: un rosso arrotondato dalla lampadina (o di una lampadina che non arriva al
    rosso pieno) vale come il rosso del segnale: nessuna correzione."""
    segnale, salotto = await _fisso_sul_salotto(hass, banco, freezer, *FISSI["rosso"][:3])
    await _avanza(hass, freezer, 10)
    salotto.chiamate.clear()
    await _servizio(hass, "light", "turn_on", SALOTTO, brightness=150, hs_color=list(hs))
    await _avanza(hass, freezer, 1)
    assert len(salotto.chiamate) == 1  # solo quella dell'automazione
    assert segnale._correzioni.get(SALOTTO, 0) == 0  # noqa: SLF001
    assert _com_e(hass, SALOTTO)[2] == pytest.approx(hs, abs=0.01)


async def test_lampadina_torna_bianca_entro_5_s_dalla_chiamata(
    hass: HomeAssistant, banco, freezer
) -> None:
    """``Chiamata.coerente``: 1 s dopo il rosso del segnale la lampadina scrive da sola il suo
    bianco alla stessa luminosità (una breve mancanza di corrente che Home Assistant non vede):
    lo stato porta il Context della chiamata del segnale ma non è il rosso mandato, il rosso
    si rimette (prima valeva come «nostro» e la lampadina restava bianca)."""
    segnale, salotto = await _fisso_sul_salotto(hass, banco, freezer, *FISSI["rosso"][:3])
    salotto.chiamate.clear()
    await _avanza(hass, freezer, 1)
    salotto._attr_hs_color = (0.0, 0.0)  # noqa: SLF001
    salotto.async_write_ha_state()
    await hass.async_block_till_done()
    await _avanza(hass, freezer, 1)
    assert _com_e(hass, SALOTTO)[1:] == ("hs", ROSSO_HS, 153)
    assert len(salotto.chiamate) == 1  # il rosso rimesso
    assert segnale._correzioni.get(SALOTTO) == 1  # noqa: SLF001


async def test_lampadina_del_gruppo_messa_bianca(hass: HomeAssistant, banco, freezer) -> None:
    """Gruppo di Home Assistant [alfa, beta] (``_rimanda``): un'altra automazione mette alfa
    bianca alla luminosità del segnale: il rosso si rimette su alfa, beta resta rossa."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    await _gruppo_yaml(hass, [ALFA, BETA])
    await _lampadine(hass, alfa=True, beta=True)
    _vmc(hass, "rosso", "Velocità 2")
    segnale = await banco()
    await _scegli(hass, LAMPADINA, GRUPPO)
    await _servizio(hass, "switch", "turn_on", INVIO)
    assert _testo(hass) == "Rosso fisso"
    await _avanza(hass, freezer, 10)
    await _servizio(hass, "light", "turn_on", ALFA, rgb_color=[255, 255, 255], brightness=153)
    await _avanza(hass, freezer, 1)
    assert _com_e(hass, ALFA)[1:] == ("hs", ROSSO_HS, 153)
    assert _com_e(hass, BETA)[1:] == ("hs", ROSSO_HS, 153)
    assert segnale._correzioni.get(ALFA) == 1  # noqa: SLF001


# ------------------------------------ 3b. controlli con una lampadina Hue «gamut A»
GAMUT_A = color_util.GamutType(
    color_util.XYPoint(0.704, 0.296),
    color_util.XYPoint(0.2151, 0.7106),
    color_util.XYPoint(0.138, 0.08),
)


class LampadinaGamutA(Lampadina):
    """Una lampadina Hue «gamut A» (le prime LivingColors, Bloom, Iris, LightStrip) in xy: il
    bridge porta il colore chiesto al più vicino che la lampadina sa fare e lo dice così, e Home
    Assistant ne fa la tinta e la saturazione (viola hs (262.3, 67.5), azzurro (188.4, 72.5))."""

    _attr_supported_color_modes = {ColorMode.XY}

    def __init__(self, oggetto: str, acceso: bool, ritardo: float = 0.0) -> None:
        super().__init__(oggetto, acceso, ritardo)
        self._attr_color_mode = ColorMode.XY
        self._attr_hs_color = None
        self._attr_xy_color = (0.5, 0.415)

    async def async_turn_on(self, **kwargs: Any) -> None:
        async def esegui(**dati: Any) -> None:
            if (xy := dati.get(ATTR_XY_COLOR)) is not None:
                if not color_util.check_point_in_lamps_reach(xy, GAMUT_A):
                    xy = color_util.get_closest_point_to_point(xy, GAMUT_A)
                self._attr_xy_color = (round(xy[0], 4), round(xy[1], 4))
            self._attr_brightness = dati.get(ATTR_BRIGHTNESS, self._attr_brightness)
            self._attr_is_on = True
            self.async_write_ha_state()

        await self._comando("turn_on", kwargs, esegui)


async def _gamut_a(hass: HomeAssistant, ritardo: float = 0.0) -> LampadinaGamutA:
    alfa = LampadinaGamutA("alfa", True, ritardo)
    await (await aggiungi_con_piattaforme(hass))("light", [alfa])
    await hass.async_block_till_done()
    return alfa


async def test_controllo_azzurro_fisso_su_una_lampadina_gamut_a(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Controllo: «Azzurro fisso» su una lampadina «gamut A»: mostra hs (188.4, 72.5), che vale
    come l'azzurro mandato: un solo comando, nessuna correzione (con 75 dappertutto il cambio
    del segnale stesso sembrava di altri e l'azzurro si rimandava)."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    alfa = await _gamut_a(hass)
    _vmc(hass, "blu", "Velocità 2")
    segnale = await banco()
    await _scegli(hass, LAMPADINA, alfa.entity_id)
    await _servizio(hass, "switch", "turn_on", INVIO)
    await _avanza(hass, freezer, 10)
    assert _testo(hass) == "Azzurro fisso"
    stato = hass.states.get(alfa.entity_id)
    assert stato.attributes["hs_color"] == pytest.approx((188.4, 72.5), abs=0.1)
    assert [s for _t, s, _k in alfa.tempi] == ["turn_on"]
    assert segnale._correzioni == {}  # noqa: SLF001


@pytest.mark.parametrize("scarto", [0.3, 0.4])
async def test_controllo_viola_lampeggio_gamut_a_spenta_con_un_battito_in_volo(
    hass: HomeAssistant, banco, freezer, scarto: float
) -> None:
    """Controllo (copia di ``test_f1_sola_spenta_da_home_assistant_con_un_battito_in_volo``
    della 10.3.11 col viola): lampadina «gamut A» (risposta in 0,2 s), viola lampeggio (LED
    grigio), spenta da Home Assistant ``scarto`` s dopo un battito: in pausa e spenta, anche
    dopo la fine del segnale. Il battito in volo la riaccende col viola hs (262.3, 67.5): è
    del segnale e si rispegne (con 75 dappertutto restava accesa viola)."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    alfa = await _gamut_a(hass, 0.2)
    hass.states.async_set(IP, "ON-Line")
    _vmc(hass, "grigio", "Velocità 1")
    await banco()
    await _accendi(hass, alfa.entity_id)  # senza async_block_till_done: alfa è lenta
    await _gira(hass, freezer, 2.0)
    assert _testo(hass).startswith("Viola")
    quanti = len(alfa.tempi)
    while len(alfa.tempi) == quanti:  # al prossimo battito
        await _gira(hass, freezer, 0.05)
    await _gira(hass, freezer, scarto)
    await hass.services.async_call(
        "light", "turn_off", {"entity_id": alfa.entity_id}, blocking=False
    )
    await _gira(hass, freezer, 3.0)
    assert _testo(hass) == IN_PAUSA
    assert hass.states.get(alfa.entity_id).state == STATE_OFF
    _fine_fascia(hass)
    await _gira(hass, freezer, 2.0)
    assert hass.states.get(alfa.entity_id).state == STATE_OFF
    alfa.ritardo = 0
    await _gira(hass, freezer, 1.0)
