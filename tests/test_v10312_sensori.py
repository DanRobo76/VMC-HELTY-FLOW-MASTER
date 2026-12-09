"""10.3.12 (audit A4-R1, A4-R2): «Pulisci cronologia Entità» ed «Entità escluse dal Recorder».

- A4-R1: «Pulisci cronologia Entità» cancella lo storico di tutte le 379 entità della VMC, ognuna
  una volta sola: lo script del package nomina con il loro entity_id 307 entità; le altre 72
  (i 25 pulsanti, nel package script e comandi di shell; i 34 sensori con l'istante di fine dei
  timer, nel package timer; le 2 scelte della voce delle Notifiche Audio e le 10 entità del
  Segnale Luminoso, solo native; «Entità escluse dal Recorder», nel package esclusa dal
  Recorder) le cancella l'aggancio nativo. Sulla 10.3.11 62 entità restavano. Il riquadro di
  conferma elenca le stesse 379 entità (prima 363). Le statistiche delle medie restano: si
  cancellano solo quelle dei due totali dell'aria scambiata (decisione del proprietario).
- A4-R2: «Entità escluse dal Recorder» dice quante e quali entità della VMC il Recorder di Home
  Assistant non registra (prima: stato e 424 opzioni del package, 338 inesistenti nella
  versione nativa). La prova con il Recorder vero e un'esclusione è in
  ``test_v10312_recorder.py``.

Il file non importa nomi nuovi della 10.3.12 a livello di modulo: sulla 10.3.11 ogni test si
raccoglie e fallisce sul suo controllo.
"""

from __future__ import annotations

import re
from collections import Counter
from pathlib import Path
from unittest.mock import MagicMock

from homeassistant.core import HomeAssistant, ServiceCall
from homeassistant.helpers import entity_registry as er
from homeassistant.helpers.recorder import DATA_INSTANCE

import custom_components.vmc_master  # noqa: F401  # prima delle fixture (vedi conftest)
from custom_components.vmc_master.nativa.stato import StatoVMC
from tests.test_v101_voce_notifiche import (
    TIMER_RIMASTI,
    _avvia,
    rete_finta,  # noqa: F401  # la fixture automatica (VMC finta, nessuna rete)
)

RADICE = Path(__file__).resolve().parents[1]
SCHEDA = RADICE / "custom_components/vmc_master/nativa/scheda_nativa.txt"
PULISCI = "button.vmc_master_pulisci_cronologia_entita"
TOTALE = "sensor.vmc_master_status_calcolo_aria_scambiata_totale"
CICLI = "sensor.vmc_master_cicli_ricambio_aria"
ESCLUSE = "sensor.vmc_master_entita_escluse_recorder"
CHIAVE = "input_select.entita_escluse_recorder"


def _elenco_della_scheda() -> list[str]:
    """Le voci dell'elenco del riquadro di conferma di «Pulisci cronologia Entità»."""
    testo = SCHEDA.read_text(encoding="utf-8")
    inizio = testo.index("{%- set elenco = [")
    return re.findall(
        r"'([a-z_]+\.vmc_master_[a-z0-9_]+)'", testo[inizio : testo.index("] -%}", inizio)]
    )


def _della_vmc(hass: HomeAssistant, nome: str) -> set[str]:
    registro = er.async_get(hass)
    return {e.entity_id for e in er.async_entries_for_config_entry(registro, f"voce_{nome}")}


# ------------------------------------------------------------------------------- A4-R1
@TIMER_RIMASTI
async def test_pulisci_cronologia_tutte_le_entita_una_volta(hass: HomeAssistant) -> None:
    """Il pulsante «Pulisci cronologia Entità» chiede la cancellazione dello storico di tutte
    le 379 entità della VMC, ognuna una volta sola, e di nessuna entità dell'altra VMC; le
    statistiche cancellate sono solo quelle dei due totali (le medie restano)."""
    master, sala = await _avvia(hass, "master", "sala")
    chiamate: list[list[str]] = []

    async def pulisci(chiamata: ServiceCall) -> None:
        assert chiamata.data["keep_days"] == 0
        chiamate.append(list(chiamata.data["entity_id"]))

    hass.services.async_register("recorder", "purge_entities", pulisci)
    istanza = MagicMock()
    hass.config.components.add("recorder")
    hass.data[DATA_INSTANCE] = istanza
    try:
        await hass.services.async_call(
            "button", "press", {"entity_id": PULISCI}, blocking=True
        )
        await hass.async_block_till_done()
    finally:
        hass.data.pop(DATA_INSTANCE)
        hass.config.components.remove("recorder")
    della_vmc = _della_vmc(hass, "master")
    assert len(della_vmc) == 379
    cancellate = Counter(e for chiamata in chiamate for e in chiamata)
    # sulla 10.3.11: 62 entità mai cancellate (46 elencate nel riquadro)
    assert sorted(e for e in della_vmc if cancellate[e] != 1) == []
    assert not cancellate.keys() & _della_vmc(hass, "sala")
    assert set(master.entita_registrate()) == della_vmc
    # l'aggancio nativo (prima) e il passo dello script del package (dopo)
    assert len(chiamate) == 2
    nativi = {e.entity_id for e in master._fuori_dalla_pulizia_del_package()}
    assert set(chiamate[0]) == nativi and len(nativi) == 72
    assert len(set(chiamate[1]) & della_vmc) == 307
    istanza.async_clear_statistics.assert_called_once_with([TOTALE, CICLI])
    # l'altra VMC: le sue entità, con la sua pressione
    chiamate.clear()
    hass.config.components.add("recorder")
    hass.data[DATA_INSTANCE] = istanza
    try:
        await hass.services.async_call(
            "button",
            "press",
            {"entity_id": "button.vmc_sala_pulisci_cronologia_entita"},
            blocking=True,
        )
        await hass.async_block_till_done()
    finally:
        hass.data.pop(DATA_INSTANCE)
        hass.config.components.remove("recorder")
    cancellate = Counter(e for chiamata in chiamate for e in chiamata)
    assert sorted(e for e in _della_vmc(hass, "sala") if cancellate[e] != 1) == []
    assert not cancellate.keys() & della_vmc
    assert sala.escluse_recorder.entity_id == "sensor.vmc_sala_entita_escluse_recorder"


@TIMER_RIMASTI
async def test_senza_recorder_nessuna_cancellazione_nativa(hass: HomeAssistant) -> None:
    """Senza il recorder l'aggancio nativo non chiama nulla (come le statistiche): resta solo
    il passo dello script del package, con le sue 307 entità della VMC (come sulla 10.3.11)."""
    await _avvia(hass)
    chiamate: list[list[str]] = []

    async def pulisci(chiamata: ServiceCall) -> None:
        chiamate.append(list(chiamata.data["entity_id"]))

    hass.services.async_register("recorder", "purge_entities", pulisci)
    await hass.services.async_call("button", "press", {"entity_id": PULISCI}, blocking=True)
    await hass.async_block_till_done()
    assert len(chiamate) == 1
    assert len(set(chiamate[0]) & _della_vmc(hass, "master")) == 307


@TIMER_RIMASTI
async def test_elenco_del_riquadro_tutte_le_entita(hass: HomeAssistant) -> None:
    """Il riquadro di conferma elenca tutte e sole le 379 entità della VMC, una volta."""
    await _avvia(hass)
    elenco = _elenco_della_scheda()
    assert len(elenco) == len(set(elenco)) == 379
    assert set(elenco) == _della_vmc(hass, "master")


# ------------------------------------------------------------------------------- A4-R2
@TIMER_RIMASTI
async def test_entita_escluse_senza_recorder(hass: HomeAssistant) -> None:
    """Senza il Recorder: stato sconosciuto ed elenco vuoto; mai un nome del package."""
    (vmc,) = await _avvia(hass)
    stato = hass.states.get(ESCLUSE)
    assert (stato.state, stato.attributes["options"]) == ("unknown", [])
    assert stato.attributes["friendly_name"] == "Entità escluse dal Recorder"
    assert vmc.escluse_recorder.chiave == CHIAVE


@TIMER_RIMASTI
async def test_entita_escluse_con_recorder(hass: HomeAssistant) -> None:
    """Con il Recorder: il numero e gli entity_id delle entità della VMC che il Recorder non
    registra (qui un filtro che esclude due entità della VMC e una di un'altra
    integrazione); nessuna esclusa: 0 e nessuna."""
    escluse = {"button.vmc_master_velocita_0", "sensor.vmc_master_lettura_ping"}
    istanza = MagicMock()
    istanza.entity_filter = lambda entity_id: entity_id not in escluse | {"light.x"}
    hass.config.components.add("recorder")
    hass.data[DATA_INSTANCE] = istanza
    try:
        (vmc,) = await _avvia(hass)
        stato = hass.states.get(ESCLUSE)
        assert stato.state == "2"
        assert sorted(stato.attributes["options"]) == sorted(escluse)
        istanza.entity_filter = None  # nessun filtro: tutte registrate
        vmc.escluse_recorder.aggiorna()
        stato = hass.states.get(ESCLUSE)
        assert (stato.state, stato.attributes["options"]) == ("0", [])
    finally:
        hass.data.pop(DATA_INSTANCE)
        hass.config.components.remove("recorder")


def test_entita_escluse_prima_di_essere_aggiunta() -> None:
    """Prima di entrare in Home Assistant: nessun valore e nessun elenco."""
    from custom_components.vmc_master.nativa.comandi import (
        CHIAVE_ESCLUSE_RECORDER,
        SensoreEscluseRecorder,
    )

    assert CHIAVE_ESCLUSE_RECORDER == CHIAVE
    sensore = SensoreEscluseRecorder(StatoVMC(None, "master"), CHIAVE)  # type: ignore[arg-type]
    assert sensore.native_value is None
    assert sensore.extra_state_attributes == {"options": []}
    assert list(sensore.entita_della_vmc()) == []
