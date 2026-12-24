"""10.3.15 giro 7 (difetti D-G1 e D-G2 della Classe G del controllo completo, interruttori; proposta A di QG4).

Foglio Logiche: A27 «LA DISATTIVAZIONE DI UN INTERRUTTORE PORTA LA VMC A VELOCITA' 0 SE IN QUEL MOMENTO LA SUA FUNZIONE
STA COMANDANDO LA VMC (ALLERTA IN CORSO O VELOCITA' IMPOSTATA DA QUELL'ALLERTA) - TIMING 0 SECONDI», A27 «SALVO
INQUINANTI ... PASSA A VELOCITA' 1 E SI ARRESTA QUANDO GLI INQUINANTI RIENTRANO», voce 17 del Pannello Informazioni
(«... la VMC si ferma subito (Velocità 0, in 0 Secondi) ... la funzione semplicemente non interverrà più finché
l'interruttore resta spento»), E7 (Inquinanti dalla VMC ferma: Velocità 1, a fine Inquinanti Velocità 0).

- D-G1 (`G|SI_PI|s3|a2|L3.7|-|42.0`, 12 casi = tutto il dominio): interruttore del Lim. Δ PdR spento nello stesso istante
  dell'avvio degli Inquinanti nel Lim. Δ PdR. I due trigger dello spegnimento (Spia Inquinanti spenta / accesa) restavano
  in coda dietro all'avvio degli Inquinanti: il primo trovava la Spia Inquinanti già accesa e non partiva, il secondo era
  scattato per la Spia Inquinanti (non per l'interruttore) e il suo ramo non partiva; l'avvio degli Inquinanti, con
  l'interruttore già spento, spegneva la memoria del Lim. Δ PdR ma teneva la velocità di prima del Lim. Δ PdR: la VMC
  tornava a quella velocità e a fine Inquinanti restava lì (invece della Velocità 0). Dalla correzione l'avvio degli
  Inquinanti azzera prima le memorie del Lim. Δ PdR (come lo spegnimento dell'interruttore) e parte dalla VMC ferma.
- D-G2 (`G|PDR|s2|a2|L3.7|c3|40.1`, `G|PDR|s2|a2|L0.5|c3|33.0`, 12 + 157 casi): scelta fatta durante il Lim. Δ PdR con il
  comando 0 dell'allerta ancora in viaggio, poi interruttore del Lim. Δ PdR spento: il Rimando della Scelta non si
  fermava e rimandava la scelta (subito, o dopo averla segnata per il Lim. Δ PdR, quando l'allerta finiva per lo
  spegnimento). Dalla correzione: interruttore di una funzione che comandava la VMC alla scelta (o del Lim. Δ PdR per cui
  la scelta era segnata) spento più di 0,1 secondi dopo la scelta -> la scelta non si rimanda (anche già riacceso).
- QG4 (proposta A, 17 + 40 casi): lo stesso con il tasto della finestra Telecomando ancora in viaggio quando si spegne
  l'interruttore: vale l'arresto, memorie e scelta azzerate. Nello stesso decimo di secondo il tasto vale come premuto
  dopo lo spegnimento (decisioni 2 e 7, conferma C1) e si rimanda come prima.

Sulla 529411f falliscono le prove con «dg1», «dg2» o «qg4» nel nome e passano quelle con «controllo».
"""

from __future__ import annotations

import pytest
from homeassistant.core import HomeAssistant

from tests.test_b35_allerte import INT_CO2, MEMORIE_CO2, MEMORIE_PDR, PARTENZA, SPIA_CO2
from tests.test_v10312_rimando import (
    COMANDI,
    CONFRONTO_PDR,
    INTERRUTTORE_PDR,
    SCELTA,
    _avanza,
    _comandi,
    _imposta,
    _ora,
    _prepara_rimando,
    _scelta_cancellata,
)
from tests.test_v10313_osservazioni import INT_UMIDITA, _comuni, _esegui_trigger

SCONSIGLIATO = "Se ne sconsiglia l'impiego"
SPIA_UMIDITA = "input_boolean.vmc_master_umidita_verifica_soglia_valore_spia"
NOMI = {"1": "Velocità 1", "2": "Velocità 2", "3": "Velocità 3", "4": "Velocità 4", "notturna": "Notturna",
        "iperventilazione": "Iperventilazione"}


# ------------------------------------------------------------------------------------------------ D-G1
def _pdr_in_corso_e_avvio_inquinanti(chiave: str, interruttore: str) -> dict[str, str]:
    """Lim. Δ PdR in corso, partito dalla velocità ``chiave`` (memoria accesa), VMC ferma; gli Inquinanti partono ora;
    interruttore del Lim. Δ PdR ``interruttore`` (spento nello stesso istante: lo spegnimento è ancora in coda)."""
    return {**_comuni("Velocità 0"), CONFRONTO_PDR: SCONSIGLIATO, INTERRUTTORE_PDR: interruttore,
            f"input_boolean.vmc_master_spia_velocita_{chiave}_un_solo_avvio": "on",
            "sensor.vmc_master_alert_monitoraggio_co2": "Allerta"}


@pytest.mark.parametrize("chiave", list(NOMI))
async def test_dg1_pdr_spento_nello_stesso_istante_inquinanti_dalla_vmc_ferma(hass: HomeAssistant, chiave: str) -> None:
    """D-G1: Velocità 1 con la Partenza e Ritorno a Velocità 0 (a fine Inquinanti Velocità 0), memorie del Lim. Δ PdR e
    degli Inquinanti delle altre velocità spente; prima la VMC tornava alla velocità di prima del Lim. Δ PdR (o, dalla
    Velocità 1, a fine Inquinanti restava a Velocità 1)."""
    stati = _pdr_in_corso_e_avvio_inquinanti(chiave, "off")
    assert (await _esegui_trigger(hass, "inquinanti_co2_voc_on", stati))[:1] == ["vmc_master_velocita_1"]
    assert hass.states.get(SPIA_CO2).state == "on"
    assert hass.states.get(PARTENZA).state == "on"
    assert all(hass.states.get(m).state == "off" for m in MEMORIE_PDR)
    assert all(hass.states.get(m).state == "off" for m in MEMORIE_CO2)


@pytest.mark.parametrize("chiave", ["2", "3", "notturna"])
async def test_controllo_pdr_acceso_inquinanti_nel_pdr_come_prima(hass: HomeAssistant, chiave: str) -> None:
    """Controllo: con l'interruttore del Lim. Δ PdR acceso gli Inquinanti nel Lim. Δ PdR riportano la velocità di prima
    del Lim. Δ PdR, con le memorie dei due, come prima."""
    stati = _pdr_in_corso_e_avvio_inquinanti(chiave, "on")
    assert (await _esegui_trigger(hass, "inquinanti_co2_voc_on", stati))[:1] == [
        "vmc_master_" + ("velocita_" + chiave if chiave.isdigit() else chiave)]
    assert hass.states.get(f"input_boolean.vmc_master_spia_velocita_{chiave}_un_solo_avvio").state == "on"
    assert hass.states.get(f"input_boolean.vmc_master_spia_velocita_{chiave}_co2_o_voc").state == "on"
    assert hass.states.get(PARTENZA).state == "off"


# ------------------------------------------------------------------------------------------------ D-G2, QG4
async def test_dg2_scelta_segnata_per_il_pdr_spento_niente_rimando(hass: HomeAssistant, freezer) -> None:
    """D-G2 (VMC lenta): scelta segnata per il Lim. Δ PdR, poi l'interruttore del Lim. Δ PdR si spegne (memorie
    azzerate, Velocità 0) prima che l'allerta la memorizzi: niente rimando. Prima l'allerta finita per lo spegnimento
    era presa per una fine normale e la scelta si rimandava."""
    chiamati = await _prepara_rimando(hass, "pdr")
    scelta = await _scelta_cancellata(hass, freezer, "pdr")
    assert hass.states.get(SCELTA).state == f"{scelta}|pdr"
    await _avanza(hass, freezer, 2)
    _imposta(hass, INTERRUTTORE_PDR, "off")
    for memoria in MEMORIE_PDR:
        _imposta(hass, memoria, "off")
    await _avanza(hass, freezer, 40)
    assert chiamati == []
    assert hass.states.get(SCELTA).state == f"{scelta}|memorizzata"


async def _scelta_e_interruttore(hass: HomeAssistant, freezer, interruttore: str, dopo: int,
                                 memorie: list[str]) -> None:
    """Comando 0 dell'automazione 3 s prima, tasto Velocità 3 della finestra Telecomando ora (cancellato dal comando
    in viaggio: la VMC finta resta a Velocità 0); ``dopo`` secondi dopo il tasto si spegne ``interruttore`` (0: nello
    stesso istante) e le ``memorie`` della funzione si azzerano; poi 15 s."""
    await hass.services.async_call("input_text", "set_value",
                                   {"entity_id": COMANDI, "value": _comandi(v0=_ora() - 3)}, blocking=True)
    await hass.services.async_call("input_text", "set_value", {"entity_id": SCELTA, "value": f"00003|{_ora()}|scheda"},
                                   blocking=True)
    if dopo:
        await _avanza(hass, freezer, dopo)
    _imposta(hass, interruttore, "off")
    for memoria in memorie:
        _imposta(hass, memoria, "off")
    await _avanza(hass, freezer, 15)


async def test_dg2_pdr_spento_prima_della_rilettura_niente_rimando(hass: HomeAssistant, freezer) -> None:
    """D-G2 (VMC veloce): interruttore del Lim. Δ PdR spento 1 s dopo il tasto, prima che il Rimando rilegga la VMC
    (8 s dal comando 0 in viaggio): niente rimando. Prima il Rimando, senza più l'allerta, rimandava la Velocità 3."""
    chiamati = await _prepara_rimando(hass, "pdr")
    await _scelta_e_interruttore(hass, freezer, INTERRUTTORE_PDR, 1, MEMORIE_PDR)
    assert chiamati == []


def _umidita_in_corso(hass: HomeAssistant) -> None:
    """Umidità in corso (partita con la Velocità 0), interruttore dell'Umidità acceso."""
    _imposta(hass, SPIA_UMIDITA, "on")
    _imposta(hass, INT_UMIDITA, "on")


async def test_qg4_umidita_spenta_con_il_tasto_in_viaggio_niente_rimando(hass: HomeAssistant, freezer) -> None:
    """QG4 (proposta A): interruttore dell'Umidità spento 1 s dopo il tasto (ancora in viaggio): l'arresto azzera anche
    la scelta, niente rimando. Prima la Velocità 3 si rimandava dopo l'arresto."""
    chiamati = await _prepara_rimando(hass, None)
    _umidita_in_corso(hass)
    await _scelta_e_interruttore(hass, freezer, INT_UMIDITA, 1, [SPIA_UMIDITA])
    assert chiamati == []


async def test_controllo_spento_nello_stesso_decimo_del_tasto_si_rimanda(hass: HomeAssistant, freezer) -> None:
    """Controllo (decisioni 2 e 7, conferma C1): interruttore dell'Umidità spento nello stesso decimo di secondo del
    tasto: il tasto vale come premuto dopo lo spegnimento e si rimanda, come prima."""
    chiamati = await _prepara_rimando(hass, None)
    _umidita_in_corso(hass)
    await _scelta_e_interruttore(hass, freezer, INT_UMIDITA, 0, [SPIA_UMIDITA])
    assert chiamati == ["vmc_master_velocita_3"]


async def test_controllo_interruttore_di_una_funzione_che_non_comandava(hass: HomeAssistant, freezer) -> None:
    """Controllo: si spegne l'interruttore degli Inquinanti, che alla scelta non comandavano la VMC (Spia Inquinanti
    spenta): la scelta si rimanda come prima."""
    chiamati = await _prepara_rimando(hass, None)
    _imposta(hass, INT_CO2, "on")
    _imposta(hass, SPIA_CO2, "off")
    await _scelta_e_interruttore(hass, freezer, INT_CO2, 1, [])
    assert chiamati == ["vmc_master_velocita_3"]


async def test_controllo_umidita_senza_spegnimento_si_rimanda(hass: HomeAssistant, freezer) -> None:
    """Controllo: Umidità in corso e interruttore sempre acceso: la scelta cancellata dal comando in viaggio si rimanda
    come prima."""
    chiamati = await _prepara_rimando(hass, None)
    _umidita_in_corso(hass)
    await hass.services.async_call("input_text", "set_value",
                                   {"entity_id": COMANDI, "value": _comandi(v0=_ora() - 3)}, blocking=True)
    await hass.services.async_call("input_text", "set_value", {"entity_id": SCELTA, "value": f"00003|{_ora()}|scheda"},
                                   blocking=True)
    await _avanza(hass, freezer, 16)
    assert chiamati == ["vmc_master_velocita_3"]
