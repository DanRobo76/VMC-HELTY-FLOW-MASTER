"""10.3.12, audit della 10.3.12: Registro Comandi e Scelte (rilievo A2-R1b).

A2-R1b (resto di A2-R1): dopo ogni avvio di Home Assistant «Ultime Letture di Velocità della VMC» riparte vuota (aiutante
con ``initial: ""``; nella modalità nativa la memoria interna non ripristina questi valori) e la prima lettura dopo
l'avvio arriva prima che l'automazione ascolti. Finché la velocità letta non cambiava, il Registro non aveva nessuna
velocità letta (``ultima`` = -1) e una velocità scelta con il telecomando della VMC (o con l'App Air Guard) mentre le
letture fallivano non era una scelta: non fermava i cicli di comando, non veniva rimandata, le allerte non la
memorizzavano (simulatore: scenari SRH «interr_dopo» 64 e SRV «muta» con la VMC a Velocità 1 dall'avvio 40, tutti
falliti; prova ``p_r1_nuova.py`` casi A e C).

Ora il Registro ascolta anche la lettura fallita dopo una lettura valida: se non ha nessuna velocità letta annota quella
dell'ultima lettura valida, con l'ora in cui era iniziata (non è una scelta). La prima velocità letta dopo le letture
fallite si confronta con questa, con le regole di sempre (salvo la Velocità 1 e salvo le letture fallite iniziate prima
della fine del riallineamento: la prima lettura dopo un taglio della corrente o dopo l'avvio non è una scelta).

Le prove «automazione_vera» fanno girare l'automazione del package in Home Assistant con l'orologio finto; i modelli si
rendono anche con il codice tradotto della modalità nativa (``generato_fase4``, stesso risultato). Ogni prova fallisce
su 544baef e passa dopo, tranne quelle con «controllo» nel nome, che passano su tutte e due.
"""

from __future__ import annotations

from datetime import timedelta

import pytest
from homeassistant.core import HomeAssistant, State
from homeassistant.setup import async_setup_component
from homeassistant.util import dt as dt_util

from .test_v10312_rimando import (
    COMANDI,
    FASE,
    FASE_NATIVA,
    GREZZA,
    LETTURE,
    SCELTA,
    _lettura_fallita_poi,
    _ora,
    _registro,
    _rendi,
    _ventola,
    _vero,
)


def _azione_lettura_fallita() -> dict:
    """L'azione del Registro per la lettura fallita (la sola che guarda il trigger «lettura_fallita»)."""
    (azione,) = [a for a in _registro()["actions"]
                 if "if" in a and "lettura_fallita" in a["if"][0]["value_template"]]
    return azione


def _variabili(trigger: dict, letture: list[float]) -> dict:
    ultima, ts = -1, 0.0
    for i, t in enumerate(letture):
        if t > ts:
            ultima, ts = i, t
    return {"trigger": trigger, "ora": _ora(), "comandi": [0.0] * 8, "scelta": ["", "0", ""], "letture": letture,
            "ultima": ultima}


# ------------------------------------------------------------------------------------------------ A2-R1b
def test_r1b_trigger_della_lettura_fallita() -> None:
    """Il Registro ascolta la lettura fallita dopo una lettura valida (come l'Ultima Lettura Valida Stato Ventola) e la
    lettura di sempre (cambi verso una lettura valida, anche da «non disponibile»)."""
    stati = {t["id"]: t for t in _registro()["triggers"] if t["trigger"] == "state"}
    assert set(stati) == {"lettura", "lettura_fallita"}
    assert stati["lettura_fallita"]["entity_id"] == GREZZA and stati["lettura_fallita"]["to"] == "unavailable"
    assert stati["lettura_fallita"]["not_from"] == ["unavailable", "unknown"]
    assert stati["lettura"]["not_to"] == ["unavailable", "unknown"] and "not_from" not in stati["lettura"]


@pytest.mark.parametrize(("trigger_id", "prima", "letture", "annota"), [
    ("lettura_fallita", 3, {}, True),             # Registro vuoto (dopo l'avvio): annotata
    ("lettura_fallita", 1, {}, True),             # anche la Velocità 1 (VMC a Velocità 1 dall'avvio)
    ("lettura_fallita", 7, {}, True),
    ("lettura_fallita", 3, {2: 100.0}, False),    # il Registro ha già una velocità letta: niente da annotare
    ("lettura_fallita", 2, {2: 100.0}, False),
    ("lettura_fallita", None, {}, False),         # nessuno stato prima
    ("lettura", 3, {}, False),                    # la lettura di sempre ha la sua azione
])
async def test_r1b_annota_l_ultima_lettura_se_il_registro_e_vuoto(hass: HomeAssistant, trigger_id: str,
                                                                    prima: int | None, letture: dict[int, float],
                                                                    annota: bool) -> None:
    """Lettura fallita dopo una lettura valida: se il Registro non ha nessuna velocità letta annota la velocità
    dell'ultima lettura valida con l'ora in cui era iniziata (Home Assistant e motore nativo: stesso risultato)."""
    azione = _azione_lettura_fallita()
    iniziata = dt_util.utcnow() - timedelta(seconds=37)
    da = None if prima is None else State(GREZZA, _ventola(prima), last_changed=iniziata)
    trigger = {"id": trigger_id, "from_state": da, "to_state": State(GREZZA, "unavailable")}
    variabili = _variabili(trigger, [letture.get(i, 0.0) for i in range(8)])
    assert _vero(hass, azione["if"][0]["value_template"], variabili) is annota
    if annota:
        valore = [float(v) for v in _rendi(hass, azione["then"][0]["data"]["value"], variabili).split("|")]
        attese = [0.0] * 8
        attese[prima] = round(iniziata.timestamp(), 1)
        assert valore == attese
        assert azione["then"][0]["target"]["entity_id"] == LETTURE


async def _registro_dopo_l_avvio(hass: HomeAssistant, freezer, velocita: int, fase_prima: bool = True) -> None:
    """Automazione Registro Comandi e Scelte vera dopo un avvio di Home Assistant: aiutanti vuoti, prima lettura
    (``velocita``) arrivata prima che l'automazione ascolti, riallineamento finito (o in corso)."""
    testi = {e.split(".", 1)[1]: {"initial": "", "max": 255} for e in (SCELTA, COMANDI, LETTURE)}
    assert await async_setup_component(hass, "input_text", {"input_text": testi})
    hass.states.async_set(GREZZA, _ventola(velocita))
    freezer.tick(timedelta(seconds=1))
    # riallineamento delle allerte finito (0) o ancora in corso (1)
    hass.states.async_set(FASE, "0" if fase_prima else "1")
    hass.states.async_set(FASE_NATIVA, "0" if fase_prima else "1")
    freezer.tick(timedelta(seconds=1))
    assert await async_setup_component(hass, "automation", {"automation": [_registro()]})
    await hass.async_block_till_done()
    freezer.tick(timedelta(seconds=20))
    assert hass.states.get(LETTURE).state == "" and hass.states.get(SCELTA).state == ""


@pytest.mark.parametrize(("prima", "scelta"), [
    (3, 5),    # caso A della prova: VMC a Velocità 3 da prima del riavvio, Iperventilazione dal telecomando della VMC
    (1, 4),    # caso C: VMC a Velocità 1 dall'avvio, Velocità 4
    (2, 0),
])
async def test_r1b_automazione_vera_scelta_dopo_l_avvio(hass: HomeAssistant, freezer, prima: int,
                                                        scelta: int) -> None:
    """Dopo l'avvio (Registro vuoto), la velocità scelta dal telecomando della VMC mentre le letture falliscono è la
    scelta dell'utente alla prima lettura buona; l'ultima velocità letta prima delle letture fallite è annotata con
    l'ora della sua lettura."""
    await _registro_dopo_l_avvio(hass, freezer, prima)
    letta = hass.states.get(GREZZA).last_changed
    await _lettura_fallita_poi(hass, freezer, scelta)
    codice, ora, origine = hass.states.get(SCELTA).state.split("|")
    assert (codice, origine) == (f"0000{scelta}", "lettura") and float(ora) == _ora()
    letture = [float(t) for t in hass.states.get(LETTURE).state.split("|")]
    assert letture[prima] == round(letta.timestamp(), 1) and letture[scelta] == _ora()


@pytest.mark.parametrize("ritorno", [3, 1])
async def test_r1b_automazione_vera_stessa_velocita_o_velocita_1_controllo(hass: HomeAssistant, freezer,
                                                                            ritorno: int) -> None:
    """Controllo: dopo l'avvio, la VMC torna leggibile alla velocità di prima (taglio della corrente: velocità
    memorizzata e ripristinata) o a Velocità 1: nessuna scelta."""
    await _registro_dopo_l_avvio(hass, freezer, 3)
    await _lettura_fallita_poi(hass, freezer, ritorno)
    assert hass.states.get(SCELTA).state == ""


async def test_r1b_automazione_vera_letture_fallite_prima_del_riallineamento_controllo(hass: HomeAssistant,
                                                                                        freezer) -> None:
    """Controllo: letture fallite iniziate prima della fine del riallineamento delle allerte dopo l'avvio: la prima
    lettura buona non è una scelta (anche con l'ultima velocità letta ora annotata)."""
    await _registro_dopo_l_avvio(hass, freezer, 3, fase_prima=False)
    hass.states.async_set(GREZZA, "unavailable")
    await hass.async_block_till_done()
    freezer.tick(timedelta(seconds=5))
    hass.states.async_set(FASE, "0")
    hass.states.async_set(FASE_NATIVA, "0")
    freezer.tick(timedelta(seconds=20))
    hass.states.async_set(GREZZA, _ventola(5))
    await hass.async_block_till_done()
    assert hass.states.get(SCELTA).state == ""
