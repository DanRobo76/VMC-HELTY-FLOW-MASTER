"""10.3.3: il ritmo del Segnale Luminoso con una lampadina lenta o che non risponde.

Respiro e lampeggio mandano una chiamata alla lampadina ogni mezzo periodo (0,5 s il
lampeggio veloce). Fino alla 10.3.2 ogni battito partiva senza aspettare la risposta del
battito di prima: con una lampadina che non risponde (Wi-Fi perso, Home Assistant fermo
qualche secondo) le chiamate si accumulavano senza limite (una ogni 0,5 s, per ore) e,
quando la lampadina tornava a rispondere, arrivavano tutte insieme, vecchie. Dalla 10.3.3
un battito parte solo se la lampadina ha già risposto al battito di prima, se no salta.

La lampadina è un ``light.turn_on`` finto che non risponde finché la prova non lo libera
(come una lampadina vera che non risponde: la chiamata ``blocking`` resta in corso).
"""

from __future__ import annotations

import asyncio
from datetime import timedelta

from homeassistant.const import STATE_ON
from homeassistant.core import HomeAssistant, ServiceCall
from pytest_homeassistant_custom_component.common import async_fire_time_changed

import custom_components.vmc_master  # noqa: F401  # prima delle fixture (vedi conftest)
from custom_components.vmc_master.nativa.segnale import GIALLO, VIOLA
from tests.test_v103_segnale_luminoso import (  # noqa: F401  (banco: fixture)
    LED,
    SALOTTO,
    _avanza,
    _colore,
    _dati,
    _segnale_acceso,
    _testo,
    _vmc,
    banco,
)


async def _avanza_senza_aspettare(hass: HomeAssistant, freezer, secondi: float) -> None:
    """Come ``_avanza`` ma senza ``async_block_till_done``, che aspetterebbe per sempre la
    chiamata alla lampadina che non risponde: solo qualche giro del ciclo degli eventi."""
    freezer.tick(timedelta(seconds=secondi))
    async_fire_time_changed(hass)
    for _ in range(10):
        await asyncio.sleep(0)


def _lampadina_che_non_risponde(hass: HomeAssistant) -> tuple[list[ServiceCall], asyncio.Event]:
    """``light.turn_on``/``turn_off`` che non rispondono finché l'evento non si libera;
    poi cambiano lo stato della lampadina con il contesto della chiamata."""
    arrivate: list[ServiceCall] = []
    libera = asyncio.Event()

    async def luce(chiamata: ServiceCall) -> None:
        arrivate.append(chiamata)
        await libera.wait()
        attuale = hass.states.get(chiamata.data["entity_id"])
        hass.states.async_set(
            chiamata.data["entity_id"],
            STATE_ON,
            dict(attuale.attributes) if attuale is not None else {},
            context=chiamata.context,
        )

    for servizio in ("turn_on", "turn_off"):
        hass.services.async_register("light", servizio, luce)
    return arrivate, libera


async def test_lampeggio_con_la_lampadina_che_non_risponde(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Lampeggio viola (VMC fuori linea; bianco fino alla 10.3.4); la lampadina smette di rispondere per 10 s (20
    battiti): arriva una sola chiamata, non 20; tornata a rispondere, il lampeggio riprende
    da solo, un battito ogni 0,5 s, senza le chiamate vecchie. 10.3.2: 20 chiamate in
    corso, poi tutte insieme."""
    _segnale, chiamate = await _segnale_acceso(hass, banco, freezer, None, "Velocità 1")
    assert _testo(hass) == "Viola, lampeggio veloce"
    assert _dati(chiamate) == [_colore(VIOLA, 60)]
    arrivate, libera = _lampadina_che_non_risponde(hass)
    for _ in range(20):
        await _avanza_senza_aspettare(hass, freezer, 0.5)
    in_corso = _dati(arrivate)
    libera.set()  # prima del controllo: niente chiamate rimaste in corso alla fine
    await hass.async_block_till_done()
    assert in_corso == [_colore(VIOLA, 6)]
    assert len(arrivate) == 1
    await _avanza(hass, freezer, 0.5)
    await _avanza(hass, freezer, 0.5)
    await _avanza(hass, freezer, 0.5)
    assert len(arrivate) == 4
    assert {dati["brightness_pct"] for _servizio, dati in _dati(arrivate)[1:]} == {60, 6}


async def test_cambio_di_situazione_con_la_lampadina_che_non_risponde(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Con la lampadina che non risponde la situazione cambia (viola → giallo
    lampeggiante): il nuovo ritmo prepara subito il suo primo battito (il colore nuovo),
    che dalla 10.3.16 parte dopo il battito viola ancora in volo (fino a
    ``TEMPO_MASSIMO_SECONDI``: prima partiva insieme e poteva arrivare prima di lui);
    tornata la lampadina, solo giallo."""
    _segnale, chiamate = await _segnale_acceso(hass, banco, freezer, None, "Velocità 1")
    arrivate, libera = _lampadina_che_non_risponde(hass)
    for _ in range(6):
        await _avanza_senza_aspettare(hass, freezer, 0.5)
    _vmc(hass, "giallo", "Velocità 0")
    for _ in range(10):
        await asyncio.sleep(0)
    assert hass.states.get(LED).state == "giallo"
    for _ in range(6):
        await _avanza_senza_aspettare(hass, freezer, 0.5)
    in_corso = _dati(arrivate)
    libera.set()  # prima del controllo: niente chiamate rimaste in corso alla fine
    await hass.async_block_till_done()
    assert in_corso == [_colore(VIOLA, 6)]
    assert _dati(arrivate)[:2] == [_colore(VIOLA, 6), _colore(GIALLO, 60)]
    await _avanza(hass, freezer, 0.5)
    await _avanza(hass, freezer, 0.5)
    nuove = _dati(arrivate)[2:]
    assert nuove
    assert all(dati["rgb_color"] == list(GIALLO) for _servizio, dati in nuove)
    assert all(dati["entity_id"] == SALOTTO for _servizio, dati in nuove)
