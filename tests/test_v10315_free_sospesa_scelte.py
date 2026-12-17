"""10.3.15 giro 7 (g7-d): Classe D del controllo completo (Free Cool./Heat.), gruppi D-G1..D-G4 e proposta QD7 A.

- D-G1/D-G4 (A28 N.B., A29 «UN'ALTRA VELOCITA' SCELTA ... ANNULLA LA RIPRESA», E6): a fine Inquinanti con la Free
  sospesa resta ogni velocita' valida scelta (0, 2, 3, 4, Notturna, Iperventilazione) e la ripresa si annulla; prima
  restava solo la Velocita' 0 (regola del 24-11-2026) e le altre tornavano alla Velocita' 0 [Nota 2] (es.
  D|HP|SS|CO2|a2|L0.5|card_u|4|57.7, D|HP|FS|CO2|a2|L3.7|press|3|40.0). La Velocita' 1 (quella dell'allerta [Nota 3],
  decisione 11) e la Free Cool./Heat. (A29: torna a decidere con le condizioni) restano fuori.
- D-G2 (D6, A29): Velocita' 0 scelta nei primi secondi del Δ Temp. con la Free sospesa (comando della Velocita' 1 in
  viaggio o appena eseguito): il ciclo di conferma non rimanda piu' la Velocita' 1 sopra la scelta e, con lo 0 nello
  stesso decimo del comando, la ripresa si annulla subito (es. D|HP|SF|DELTA|a2|L0.5|card_u|0|15.7, ...|14.0).
- D-G3 (A21, A27 N.B., G14-G18): a fine Umidita' con la VMC in Free per tutta l'allerta la Velocita' 1 scelta
  nell'attesa della fine e' una scelta (non e' la velocita' dell'allerta): resta (es. D|CP|FF|UMID|a2|L0.5|card_u|1|101.2).
- QD7 A (A29): Velocita' 1 scelta con la Free sospesa prima dell'avvio di Inquinanti o Umidita' (anche nell'attesa
  dell'avvio): la ripresa si annulla all'avvio e la Velocita' 1 resta a fine allerta (es. D|HP|SS|CO2|a2|L0.5|card_u|1|16.0).
  Un solo posto: il passo con «QD7» nella descrizione e la variabile «qd7».
Su 529411f falliscono tutti (condizioni vecchie, passi assenti); le simulazioni sono nel rapporto g7-d.
"""

from __future__ import annotations

import time
from typing import Any

import pytest
from homeassistant.core import HomeAssistant

from tests.test_b35_allerte import FREE_C, FREE_H, LETTURA, PARTENZA, SPIA_DELTA, SPIA_UMIDITA, _automazione, _render

SCELTA = "input_text.vmc_master_ultima_scelta_utente"
CONGELAMENTO = "input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia"
SPIA_CO2 = "input_boolean.vmc_master_spia_co2_o_voc"
V0_CO2 = "input_boolean.vmc_master_spia_velocita_0_co2_o_voc"
MEMORIA_FREE_UMIDITA = "input_boolean.vmc_master_spia_umidita_velocita_freecooling"
AVVIO_UMIDITA = "input_select.vmc_master_speed_umidita"
VALIDE = ["Velocità 0", "Velocità 2", "Velocità 3", "Velocità 4", "Notturna", "Iperventilazione"]


def _passi(nodo: Any) -> Any:
    if isinstance(nodo, dict):
        yield nodo
        for v in nodo.values():
            yield from _passi(v)
    elif isinstance(nodo, list):
        for v in nodo:
            yield from _passi(v)


def _passo(inizio: str) -> dict[str, Any]:
    trovati = [p for p in _passi(_automazione()["actions"]) if str(p.get("alias", "")).startswith(inizio)]
    assert len(trovati) == 1, (inizio, len(trovati))
    return trovati[0]


def _imposta(hass: HomeAssistant, stati: dict[str, str]) -> None:
    for entita, stato in stati.items():
        hass.states.async_set(entita, stato)


# ------------------------------------------------------------------------------------------------ D-G1, D-G4
def _fine_inquinanti(hass: HomeAssistant, free: str) -> None:
    _imposta(hass, {CONGELAMENTO: "off", SPIA_DELTA: "off", PARTENZA: "off", V0_CO2: "off", FREE_C: "off",
                    FREE_H: free})


@pytest.mark.parametrize("vel", VALIDE + ["Velocità 1", "Free Cooling"])
async def test_fine_inquinanti_free_sospesa_resta_la_velocita_scelta(hass: HomeAssistant, vel: str) -> None:
    passo = _passo("Velocità cambiata dall'utente durante l'attesa della fine dell'allerta Inquinanti")
    variabili = dict(tasto_mai_letto_inquinanti="", vel_fine_inquinanti=vel, vel_ripristino_inquinanti="",
                     velocita_1_scelta_nell_attesa=False, scelta_nell_attesa="")
    _fine_inquinanti(hass, "on")
    atteso = vel in VALIDE  # la Velocita' 1 dell'allerta [Nota 3] e la Free non sono una scelta da tenere
    assert _render(hass, passo["if"][0]["value_template"], variabili) is atteso
    annulla = [p for p in passo["then"] if str(p.get("alias", "")).startswith("Velocità 0 scelta con la Free")]
    assert len(annulla) == 1
    assert _render(hass, annulla[0]["if"][0]["value_template"], variabili) is atteso
    # senza la Free sospesa la clausola non vale (resta la regola generale con la velocita' del ripristino)
    _fine_inquinanti(hass, "off")
    assert _render(hass, annulla[0]["if"][0]["value_template"], variabili) is False


# ------------------------------------------------------------------------------------------------ D-G2
def _ciclo_velocita_0_delta() -> list[dict[str, Any]]:
    passi = [p for p in _passi(_automazione()["actions"]) if p.get("alias") == "Velocità 0" and "sequence" in p
             and any("vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore" in str(x) for x in p["sequence"])]
    assert len(passi) == 1
    return passi[0]["sequence"]


@pytest.mark.parametrize("free", ["on", "off"])
async def test_delta_zero_scelto_ferma_il_ciclo_con_la_free_sospesa(hass: HomeAssistant, free: str) -> None:
    seq = _ciclo_velocita_0_delta()
    (ciclo,) = [p for p in seq if "repeat" in p]
    until = ciclo["repeat"]["until"][0]["value_template"]
    ora = round(time.time(), 1) - 2.0
    _imposta(hass, {LETTURA: "Velocità 0", SCELTA: f"00000|{ora + 1.7:.1f}|scheda", FREE_C: "off", FREE_H: free,
                    "binary_sensor.vmc_master_black_out_rilevato": "off", "sensor.vmc_master_status_ventola": "x"})
    variabili = dict(vel_prima_del_comando="Velocità 0", ora_prima_del_comando=ora)
    # con la Free sospesa la Velocita' 0 scelta dopo il comando ferma il ciclo (niente Velocita' 1 rimandata sopra la
    # scelta); senza Free sospesa resta la regola di prima (la scelta della memoria dell'allerta non conta)
    assert _render(hass, until, variabili) is (free == "on")
    (annulla,) = [p for p in seq if str(p.get("alias", "")).startswith("Velocità 0 scelta dall'utente all'avvio")]
    # nello stesso decimo del comando (la VMC esegue per ultimo la Velocita' 1): la ripresa si annulla subito
    _imposta(hass, {SCELTA: f"00000|{ora:.1f}|scheda"})
    assert _render(hass, annulla["if"][0]["value_template"], {**variabili, "trigger": {"id": "delta_temp_ON"}}) is (
        free == "on")
    assert _render(hass, annulla["if"][0]["value_template"],
                   {**variabili, "trigger": {"id": "spia_velocita_0_delta_temp"}}) is False


# ------------------------------------------------------------------------------------------------ D-G3
async def test_fine_umidita_velocita_1_scelta_con_la_free_mai_sospesa(hass: HomeAssistant) -> None:
    (var,) = [p for p in _passi(_automazione()["actions"]) if "velocita_1_della_free_sospesa" in p.get("variables", {})]
    modello = var["variables"]["velocita_1_della_free_sospesa"]
    _imposta(hass, {FREE_C: "off", FREE_H: "off"})
    _imposta(hass, {MEMORIA_FREE_UMIDITA: "on"})
    assert _render(hass, modello) is False          # VMC in Free per tutta l'Umidita': la Velocita' 1 e' una scelta
    _imposta(hass, {FREE_H: "on"})
    assert _render(hass, modello) is True           # Free sospesa: Velocita' 1 [Nota 3]
    _imposta(hass, {FREE_H: "off"})
    assert _render(hass, modello) is True           # sospesa durante l'Umidita' e ripresa nell'attesa della fine
    cond = [p for p in _passi(_automazione()["actions"]) if "and velocita_1_della_free_sospesa) }}" in str(
        p.get("value_template", ""))]
    assert len(cond) == 1
    _imposta(hass, {AVVIO_UMIDITA: "Velocità 2", FREE_H: "off"})
    for sospesa, atteso in ((False, True), (True, False)):
        assert _render(hass, cond[0]["value_template"], dict(vel_prima_del_comando="Velocità 1",
                                                             velocita_1_della_free_sospesa=sospesa)) is atteso


# ------------------------------------------------------------------------------------------------ QD7
@pytest.mark.parametrize("evento", ["inquinanti_co2_voc_on", "spia_umidita_on"])
async def test_qd7_velocita_1_scelta_con_la_free_sospesa_annulla_la_ripresa(hass: HomeAssistant, evento: str) -> None:
    passo = _passo("QD7 (proposta A")
    assert [c["condition"] for c in passo["if"]] == ["trigger", "template"]
    assert passo["if"][0]["id"] == ["inquinanti_co2_voc_on", "spia_umidita_on"]
    assert "{%- set qd7 = 'A' -%}" in passo["if"][1]["value_template"]
    assert {e for a in passo["then"] for e in a["target"]["entity_id"]} == {FREE_C, FREE_H}
    _imposta(hass, {FREE_C: "off", FREE_H: "on", LETTURA: "Velocità 1", AVVIO_UMIDITA: "Velocità 2", CONGELAMENTO: "off",
                    SPIA_DELTA: "off", SPIA_CO2: "off", PARTENZA: "off", SPIA_UMIDITA: "off",
                    "input_number.vmc_master_attesa_inquinanti_avvio": "8",
                    "input_number.vmc_master_attesa_umidita_avvio": "28"})
    modello = passo["if"][1]["value_template"]
    ora = time.time() + 0.5                         # scelta dopo la sospensione, nell'attesa dell'avvio
    for codice, atteso in (("00001", True), ("00000", False), ("00002", False)):
        _imposta(hass, {SCELTA: f"{codice}|{ora:.1f}|scheda"})
        assert _render(hass, modello, {"trigger": {"id": evento}}) is atteso
    _imposta(hass, {SCELTA: f"00001|{ora:.1f}|scheda", LETTURA: "Velocità 0"})
    assert _render(hass, modello, {"trigger": {"id": evento}}) is False
    _imposta(hass, {LETTURA: "Velocità 1", FREE_H: "off"})
    assert _render(hass, modello, {"trigger": {"id": evento}}) is False
