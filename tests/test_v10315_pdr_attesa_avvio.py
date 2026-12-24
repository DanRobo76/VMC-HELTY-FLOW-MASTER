"""10.3.15, giro 2 del controllo completo (punto 1 delle proposte, domanda Q10 del modello, proposta A): Lim. Δ PdR, una
velocità scelta nell'attesa d'avvio (16 secondi dal superamento della soglia) non fa ripartire l'attesa.

Caso (Classe A del controllo completo, A|PDR|s1|a2|L0.5|card_u|3|20.0): VMC a Velocità 1, VMC veloce; il punto di
rugiada supera la soglia a 10,0 s (avvio dell'allerta dopo 16 s, a 26,0 s); Velocità 3 dalla finestra Telecomando a
20,0 s, letta a 23,95 s. Prima l'avvio era fatto da un trigger per velocità («PdR Vel. 1-> Imposta Velocità 0», ...,
«PdR Vel. 0 -> Spia PdR Velocità 0») con la velocità letta nella condizione: la scelta rendeva falso il trigger della
Velocità 1 e vero quello della Velocità 3, che ripartiva da 16 secondi; la VMC andava a 0 solo a 39,95 s (= lettura
della scelta + 16 s). Lo stesso con ogni velocità di partenza e ogni scelta, anche con un tasto premuto poco prima del
superamento e letto dopo (25.992 casi «da decidere» Q10 del controllo completo, run 49803082765).

Foglio Logiche F7-F13 «VELOCITA' 0 - TIMING 16 SECONDI»: è l'attesa dell'avvio dal superamento della soglia, come D7-D13
«TIMING 4» del Δ Temp. e E7-E13 «TIMING 8» degli Inquinanti, che una scelta non fa ripartire; A27 N.B. «UNA VELOCITA'
SCELTA NEGLI ULTIMI SECONDI DI UN'ATTESA VALE ANCHE SE NON E' ANCORA STATA LETTA ... ALLO SCADERE DELL'ATTESA LA VELOCITA'
VIENE RILETTA»; proposta A del punto 1 (l'allerta parte al suo TIMING, la scelta è la velocità in uso e torna a fine
allerta).

Correzione (come «delta_temp_ON» e «Congelamento ON»): il trigger «PdR Vel. 0 -> Spia PdR Velocità 0», che valeva solo
all'avvio (tutte le memorie del Lim. Δ PdR spente), diventa il trigger d'avvio «PdR Avvio -> Imposta Velocità 0» per
ogni velocità letta (Velocità 0-4, Notturna, Free Cooling, Iperventilazione): una scelta nell'attesa non lo rende falso;
allo scadere la velocità si rilegge (aspettando un tasto in viaggio, A27 N.B.) e l'azione fa il ramo della velocità
letta (memoria di quella velocità e comando Velocità 0; con la VMC ferma solo la Spia PdR Velocità 0). I 7 trigger per
velocità restano per la memorizzazione della velocità scelta durante l'allerta (16 s, F6) e per i casi in cui l'avvio non
è quello semplice (memoria Inquinanti/PdR, partenza/ritorno da Velocità 0 degli Inquinanti, ripresa della Free in
memoria): valgono solo con una di queste spie accesa, così all'avvio non scatta mai più di un trigger.

Prove: trigger veri del package eseguiti da Home Assistant con l'orologio finto (la scelta nell'attesa non sposta
l'avvio; durante l'allerta la memorizzazione resta a 16 s dalla scelta; senza scelta scatta un trigger solo); condizioni
dei trigger rese da Home Assistant e dal codice tradotto della modalità nativa; rami dell'azione scelti dalla velocità
letta. Sul codice unito del giro 1 (1481996) falliscono tutte le prove salvo quelle con «controllo» nel nome.
"""

from __future__ import annotations

import asyncio
import math
from datetime import timedelta
from functools import lru_cache
from pathlib import Path

import pytest
from homeassistant.core import HomeAssistant
from homeassistant.helpers.template import Template, result_as_boolean
from homeassistant.setup import async_setup_component
from homeassistant.util import dt as dt_util
from homeassistant.util import yaml as hay
from pytest_homeassistant_custom_component.common import async_fire_time_changed

from .test_v10312_rimando import _imposta, _rendi

PKG = Path(__file__).resolve().parents[1] / "custom_components" / "vmc_master" / "package"
AVVIO = "PdR Avvio -> Imposta Velocità 0"
VECCHIO = "PdR Vel. 0 -> Spia PdR Velocità 0"
LETTA = "sensor.vmc_master_status_ventola_lettura_codice_interpretato"
NOMI = ["Velocità 0", "Velocità 1", "Velocità 2", "Velocità 3", "Velocità 4", "Notturna", "Free Cooling",
        "Iperventilazione"]
# trigger per velocità (memorizzazione durante l'allerta) e velocità letta di ognuno
PER_VELOCITA = {"PdR Vel. 1-> Imposta Velocità 0": "Velocità 1", "PdR Vel. 2-> Imposta Velocità 0": "Velocità 2",
                "PdR Vel. 3-> Imposta Velocità 0": "Velocità 3", "PdR Vel. 4-> Imposta Velocità 0": "Velocità 4",
                "PdR Notturna -> Imposta Velocità 0": "Notturna",
                "PdR Free-Cooling -> Imposta Velocità 0": "Free Cooling",
                "PdR Iperventilazione -> Imposta Velocità 0": "Iperventilazione"}
MEMORIE = [f"input_boolean.vmc_master_spia_velocita_{k}_un_solo_avvio"
           for k in ("0", "1", "2", "3", "4", "notturna", "freecooling", "iperventilazione")]
SPECIALI = ["input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0",
            "input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr",
            "input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling",
            "input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating"]
SPENTE = (MEMORIE + SPECIALI + [
    "input_boolean.vmc_master_spia_co2_o_voc", "input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia",
    "input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia",
    "input_boolean.vmc_master_spia_calendario_black_out"]
    + [f"input_boolean.vmc_master_spia_velocita_{k}"
       for k in ("0", "1", "2", "3", "4", "notturna", "freecooling", "iperventilazione")])


@lru_cache
def _automazione() -> dict:
    return hay.load_yaml(str(PKG / "vmc_master_automazione.txt"))


def _trigger(tid: str) -> dict:
    (trovato,) = [t for t in _automazione()["triggers"] if t.get("id") == tid]
    return trovato


def _stato(hass: HomeAssistant, letta: str, memoria: str | None = None) -> None:
    """Lim. Δ PdR oltre soglia, interruttore acceso, VMC ON-Line letta a ``letta``, nessuna altra allerta; ``memoria``
    accesa (allerta già avviata o caso speciale) oppure nessuna (attesa d'avvio)."""
    stati = {"sensor.vmc_master_punto_di_rugiada_verifica_confronto": "Se ne sconsiglia l'impiego",
             "input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr": "on",
             "sensor.vmc_master_status_ip_interfaccia": "ON-Line",
             "input_number.vmc_master_fase_riallineamento_al_riavvio": "0",
             "input_number.vmc_master_attesa_pdr_cambio": "16", "input_text.vmc_master_ultima_scelta_utente": "",
             LETTA: letta, LETTA + "_interfaccia": letta}
    stati.update({e: "on" if e == memoria else "off" for e in SPENTE})
    for entity_id, stato in stati.items():
        _imposta(hass, entity_id, stato)   # anche l'entità della modalità nativa, se cambia dominio


async def _avanza(hass: HomeAssistant, freezer, secondi: float) -> None:
    """Orologio finto a passi di 0,1 s; dopo ogni passo lascia girare il ciclo degli eventi."""
    for _ in range(round(secondi * 10)):
        freezer.tick(timedelta(seconds=0.1))
        async_fire_time_changed(hass)
        for _ in range(20):
            await asyncio.sleep(0)


async def _trigger_veri(hass: HomeAssistant) -> list[tuple[object, str]]:
    """I trigger veri del Lim. Δ PdR senza Inquinanti (avvio e 7 per velocità), con un'azione che annota id e ora."""
    scattati: list[tuple[object, str]] = []
    # il trigger d'avvio (sul codice di prima: quello della sola Velocità 0, per le prove «controllo»)
    trigger = [t for t in _automazione()["triggers"] if t.get("id") in (AVVIO, VECCHIO)]
    trigger += [_trigger(t) for t in PER_VELOCITA]

    async def annota(chiamata) -> None:
        scattati.append((dt_util.utcnow(), chiamata.data["id"]))

    hass.services.async_register("test", "annota", annota)
    automazione = {"id": "prova_pdr", "alias": "prova pdr", "mode": "queued", "triggers": trigger,
                   "actions": [{"action": "test.annota", "data": {"id": "{{ trigger.id }}"}}]}
    assert await async_setup_component(hass, "automation", {"automation": [automazione]})
    await hass.async_block_till_done()
    return scattati


async def _prova(hass: HomeAssistant, freezer, partenza: str, scelta: str | None, dopo: float,
                 memoria: str | None = None) -> list[str]:
    """VMC letta a ``partenza``, nessuna memoria del Lim. Δ PdR (attesa d'avvio) o ``memoria`` accesa (allerta avviata
    o caso speciale); il punto di rugiada supera la soglia a 0 s; ``scelta`` letta ``dopo`` secondi; restituisce i
    trigger scattati entro 40 s, con l'ora in secondi dal superamento."""
    _stato(hass, partenza, memoria)
    confronto = "sensor.vmc_master_punto_di_rugiada_verifica_confronto"
    hass.states.async_set(confronto, "Se ne consiglia l'impiego")
    scattati = await _trigger_veri(hass)
    t0 = dt_util.utcnow()
    hass.states.async_set(confronto, "Se ne sconsiglia l'impiego")
    if scelta is not None:
        await _avanza(hass, freezer, dopo)
        hass.states.async_set(LETTA, scelta)
        hass.states.async_set(LETTA + "_interfaccia", scelta)
    await _avanza(hass, freezer, 40 - (dt_util.utcnow() - t0).total_seconds())
    # l'orologio finto fa scattare i timer di Home Assistant fino a mezzo secondo prima: ora arrotondata al secondo per eccesso
    return [f"{math.ceil(round((t - t0).total_seconds(), 1))} {i}" for t, i in scattati]


@pytest.mark.parametrize("partenza", NOMI)
async def test_scelta_nell_attesa_non_fa_ripartire_i_16_secondi(hass: HomeAssistant, freezer, partenza: str) -> None:
    """Velocità scelta (letta) 10 s dopo il superamento della soglia, da ogni velocità di partenza (scelta: la velocità
    seguente dell'elenco): l'allerta parte a 16 s dal superamento con il trigger d'avvio, una volta sola (prima: a 26 s
    con il trigger della velocità scelta)."""
    scelta = NOMI[(NOMI.index(partenza) + 1) % len(NOMI)]
    scattati = await _prova(hass, freezer, partenza, scelta, 10.0)
    assert scattati == [f"16 {AVVIO}"], (partenza, scelta, scattati)


@pytest.mark.parametrize("scelta", NOMI[:4] + NOMI[5:])
async def test_scelta_nell_attesa_da_velocita_1(hass: HomeAssistant, freezer, scelta: str) -> None:
    """Esempio del punto 1 (A|PDR|s1|...|3|20.0) con ogni scelta: VMC a Velocità 1, scelta letta 13,95 s dopo il
    superamento (a 23,95 s della prova): avvio a 16 s, non a 29,95 s."""
    scattati = await _prova(hass, freezer, "Velocità 1", scelta, 13.9)
    assert scattati == [f"16 {AVVIO}"], scattati


async def test_tasto_letto_dopo_il_superamento(hass: HomeAssistant, freezer) -> None:
    """Tasto premuto poco prima del superamento e letto 1 s dopo (2.952 casi del punto 1): avvio a 16 s."""
    scattati = await _prova(hass, freezer, "Velocità 0", "Velocità 4", 1.0)
    assert scattati == [f"16 {AVVIO}"], scattati


@pytest.mark.parametrize("partenza", NOMI)
async def test_senza_scelta_un_trigger_solo_controllo(hass: HomeAssistant, freezer, partenza: str) -> None:
    """Senza scelta: avvio a 16 s, un solo trigger (prima: il trigger della velocità; adesso quello d'avvio)."""
    scattati = await _prova(hass, freezer, partenza, None, 0)
    assert len(scattati) == 1 and scattati[0].startswith("16 "), scattati


@pytest.mark.parametrize("memoria", MEMORIE[:2] + SPECIALI)
async def test_scelta_durante_l_allerta_memorizzata_dopo_16_secondi_controllo(hass: HomeAssistant, freezer,
                                                                             memoria: str) -> None:
    """Allerta già avviata (memoria del Lim. Δ PdR accesa, VMC a Velocità 0) o caso speciale: la Velocità 3 scelta
    è memorizzata 16 s dopo la lettura dal suo trigger (F6), il trigger d'avvio non scatta."""
    scattati = await _prova(hass, freezer, "Velocità 0", "Velocità 3", 5.0, memoria=memoria)
    assert scattati == ["21 PdR Vel. 3-> Imposta Velocità 0"], scattati


def test_trigger_d_avvio_nel_package() -> None:
    """Il trigger d'avvio sostituisce quello della sola Velocità 0, con la stessa attesa (16 s) e le stesse condizioni
    salvo la velocità letta (una qualsiasi delle 8); i 7 trigger per velocità chiedono una memoria o un caso speciale."""
    testo = (PKG / "vmc_master_automazione.txt").read_text(encoding="utf-8")
    assert VECCHIO not in testo
    avvio = _trigger(AVVIO)
    assert avvio["for"] == {"seconds": "{{ states('input_number.vmc_master_attesa_pdr_cambio') | int(16) }}"}
    modello = " ".join(avvio["value_template"].split())
    assert f"states('{LETTA}') in {NOMI!r}" in modello
    assert all(f"states('{m}') == 'off'" in modello for m in MEMORIE + SPECIALI)
    for tid in PER_VELOCITA:
        modello = " ".join(_trigger(tid)["value_template"].split())
        assert "and ( " + " or ".join(f"states('{m}') == 'on'" for m in MEMORIE + SPECIALI) + " )" in modello, tid


@pytest.mark.parametrize("letta", NOMI)
async def test_condizioni_rese_come_nella_modalita_nativa(hass: HomeAssistant, letta: str) -> None:
    """Attesa d'avvio (nessuna memoria): vero il trigger d'avvio con ogni velocità letta, falsi i 7 per velocità;
    allerta avviata (memoria accesa): falso il trigger d'avvio, vero solo quello della velocità letta. Stesso esito in
    Home Assistant e nel codice tradotto della modalità nativa."""
    _stato(hass, letta)
    assert result_as_boolean(_rendi(hass, _trigger(AVVIO)["value_template"], {})) is True
    for tid in PER_VELOCITA:
        assert result_as_boolean(_rendi(hass, _trigger(tid)["value_template"], {})) is False, tid
    for memoria in (MEMORIE[1], SPECIALI[1]):
        _stato(hass, letta, memoria)
        assert result_as_boolean(_rendi(hass, _trigger(AVVIO)["value_template"], {})) is False
        for tid, vel in PER_VELOCITA.items():
            assert result_as_boolean(_rendi(hass, _trigger(tid)["value_template"], {})) is (vel == letta), tid


def _rami() -> list[dict]:
    rami = []
    for passo in _automazione()["actions"]:
        if isinstance(passo, dict) and "choose" in passo:
            rami += passo["choose"]
    return rami


def _ramo_vero(hass: HomeAssistant, ramo: dict, variabili: dict) -> bool:
    """Condizioni di un ramo del choose (trigger, template, or) con la variabile trigger."""
    def vera(c: dict) -> bool:
        if c["condition"] == "trigger":
            ids = c["id"] if isinstance(c["id"], list) else [c["id"]]
            return variabili["trigger"]["id"] in [" ".join(str(i).split()) for i in ids]
        if c["condition"] == "template":
            return result_as_boolean(Template(c["value_template"], hass).async_render(variabili, parse_result=False))
        if c["condition"] == "or":
            return any(vera(x) for x in c["conditions"])
        if c["condition"] == "and":
            return all(vera(x) for x in c["conditions"])
        return False   # altre condizioni (stato, ...) non usate dai rami del Lim. Δ PdR
    return all(vera(c) for c in ramo["conditions"])


@pytest.mark.parametrize("letta", NOMI)
async def test_l_avvio_fa_il_ramo_della_velocita_letta(hass: HomeAssistant, letta: str) -> None:
    """Allo scadere dei 16 s il trigger d'avvio fa un solo ramo dell'azione: quello della velocità letta (lo stesso del
    trigger per velocità; con la VMC ferma il ramo della Spia PdR Velocità 0)."""
    _stato(hass, letta)
    scelti = [r.get("alias", "") for r in _rami() if _ramo_vero(hass, r, {"trigger": {"id": AVVIO, "platform": "template"}})]
    assert len(scelti) == 1, scelti
    per_velocita = {v: t for t, v in PER_VELOCITA.items()}
    if letta == "Velocità 0":
        assert "Spia PdR Velocità 0 ON" in " ".join(scelti[0].split())
    else:
        attesi = [r.get("alias", "") for r in _rami()
                  if _ramo_vero(hass, r, {"trigger": {"id": per_velocita[letta], "platform": "template"}})]
        assert scelti == attesi
