"""10.3.12: il Segnale Luminoso, correzioni dell'audit 1:1 della 10.3.11 (agente A3).

1. A3-R1: con [Invio Segnale Luminoso] su ON e la VMC ON-Line, scegliendo «Aggiorna Elenco
   Lampadine» (il modo, scritto nella voce 23, per liberare una lampadina) compare la notifica
   che chiede di scegliere la lampadina (voce 23, Note: «Con [Invio Segnale Luminoso] su ON, la
   VMC ON-Line e nessuna lampadina scelta compare una sola notifica...»). Prima compariva solo
   al momento successivo (Invio spento e riacceso, VMC di nuovo ON-Line, avvio, Agg. Sensori).
2. A3-R2: il Panic Button durante la Prova con Invio già su OFF spegne la lampadina (voce 23,
   Note: «Con [Invio Segnale Luminoso] su OFF (anche dal Panic Button) la lampadina si spegne
   se in quel momento mostra il segnale o la Prova»). Prima tornava com'era.

Ogni prova ``test_*`` qui sotto non passa sulla 10.3.11 (tag v10.3.11, 15ba182) e passa con
la 10.3.12, tranne quelle con «controllo» nel nome, che passano su tutte e due.
"""

from __future__ import annotations

from datetime import timedelta
from typing import Any

import pytest
from homeassistant.components import persistent_notification
from homeassistant.components.persistent_notification.helpers import (
    _async_get_or_create_notifications,
)
from homeassistant.const import STATE_OFF, STATE_ON
from homeassistant.core import HomeAssistant

import custom_components.vmc_master  # noqa: F401  # prima delle fixture (vedi conftest)
from custom_components.vmc_master.nativa.segnale import (
    AGGIORNA_ELENCO,
    DA_SCEGLIERE,
    NOTIFICA_DA_SCEGLIERE,
    NOTIFICA_TUTTE_USATE,
    PROVA_SECONDI,
    SITUAZIONI,
    SPENTO,
    VERDE,
    passo_prova,
)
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
