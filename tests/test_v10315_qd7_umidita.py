"""10.3.15 giro 8 (g8-test): passo QD7 (proposta A) senza la Spia VMC Umidità, regola b41.

La regola b41 (decisione del proprietario del 25-11-2026, tests/test_b40_free.py) vuole che nessun passo chieda spenta la
Spia VMC Umidità: con un'allerta più importante in corso insieme all'Umidità valgono le sue regole. Il passo QD7 del
giro 7 (g7-d) la chiedeva spenta all'avvio degli Inquinanti, per non prendere per una scelta la Velocità 1 che l'Umidità
dà con la Free sospesa [Nota 3] (QD4, lettura principale E6 «NON CAMBIA NULLA»). Ora l'esclusione dice proprio quel
caso, con le memorie dell'Umidità come il trigger «Cambio Velocità ... Spia FreeHeating o FreeCooling è ON» (regola
21-11-2026):
- memoria Free Cooling dell'Umidità (Umidità partita con la Free sospesa o in Free), oppure memoria Velocità 0 con
  [Set Velocità Umidità di Avvio] su Free Cool./Heat.: la VMC è già a Velocità 1 [Nota 3], niente QD7;
- con [Set Velocità Umidità di Avvio] su Velocità 0 (A21: la VMC resta ferma) la Velocità 1 è una scelta dell'utente:
  QD7 vale anche con l'Umidità in corso (prima no: es. Umidità partita con la Free sospesa e il Set su Velocità 0,
  Velocità 1 scelta dopo, poi l'avvio degli Inquinanti: la ripresa restava in attesa);
- senza Umidità in corso e all'avvio dell'Umidità: come prima (tests/test_v10315_free_sospesa_scelte.py).
Su 8f13875 falliscono la prova del testo (Spia VMC Umidità chiesta spenta) e il caso con il Set su Velocità 0.
"""

from __future__ import annotations

import time

import pytest
from homeassistant.core import HomeAssistant
from homeassistant.helpers import config_validation as cv

from tests.test_b35_allerte import FREE_C, FREE_H, LETTURA, PARTENZA, SPIA_DELTA, SPIA_U0, SPIA_UMIDITA, _render
from tests.test_v10315_free_sospesa_scelte import (
    AVVIO_UMIDITA,
    CONGELAMENTO,
    MEMORIA_FREE_UMIDITA,
    SCELTA,
    SPIA_CO2,
    _imposta,
    _passo,
)

MEMORIA_1_UMIDITA = "input_boolean.vmc_master_spia_umidita_velocita_1"


def test_qd7_senza_la_spia_vmc_umidita() -> None:
    passo = _passo("QD7 (proposta A")
    modello = passo["if"][1]["value_template"]
    assert SPIA_UMIDITA not in modello
    assert MEMORIA_FREE_UMIDITA in modello and SPIA_U0 in modello
    assert "Velocità 1 data dall'Umidità con la Free sospesa [Nota 3]" in " ".join(passo["alias"].split())
    cv.SCRIPT_SCHEMA([passo])


def _stati(**altri: str) -> dict[str, str]:
    ora = time.time() + 0.5  # Velocità 1 scelta dopo la sospensione della Free
    stati = {FREE_C: "off", FREE_H: "on", LETTURA: "Velocità 1", AVVIO_UMIDITA: "Velocità 2", CONGELAMENTO: "off",
             SPIA_DELTA: "off", SPIA_CO2: "off", PARTENZA: "off", SPIA_UMIDITA: "off", MEMORIA_FREE_UMIDITA: "off",
             SPIA_U0: "off", MEMORIA_1_UMIDITA: "off", SCELTA: f"00001|{ora:.1f}|scheda",
             "input_number.vmc_master_attesa_inquinanti_avvio": "8", "input_number.vmc_master_attesa_umidita_avvio": "28"}
    stati.update(altri)
    return stati


@pytest.mark.parametrize(
    ("evento", "altri", "atteso"),
    [
        # senza Umidità in corso: come il giro 7
        ("inquinanti_co2_voc_on", {}, True),
        # Umidità in corso con la memoria Free Cooling: la VMC è a Velocità 1 [Nota 3], non cambia nulla (QD4, E6)
        ("inquinanti_co2_voc_on", {SPIA_UMIDITA: "on", MEMORIA_FREE_UMIDITA: "on"}, False),
        ("inquinanti_co2_voc_on", {SPIA_UMIDITA: "on", SPIA_U0: "on", AVVIO_UMIDITA: "Free Cool./Heat."}, False),
        # Set su Velocità 0 (A21, regola 21-11-2026): la Velocità 1 è una scelta, QD7 vale (su 8f13875 no)
        ("inquinanti_co2_voc_on", {SPIA_UMIDITA: "on", SPIA_U0: "on", AVVIO_UMIDITA: "Velocità 0"}, True),
        ("inquinanti_co2_voc_on", {SPIA_UMIDITA: "on", MEMORIA_FREE_UMIDITA: "on", AVVIO_UMIDITA: "Velocità 0"}, True),
        # Umidità partita dalla Velocità 1 in uso (memoria Velocità 1): la Velocità 1 non è quella dell'Umidità
        ("inquinanti_co2_voc_on", {SPIA_UMIDITA: "on", MEMORIA_1_UMIDITA: "on"}, True),
        # avvio dell'Umidità: le memorie dell'Umidità non contano (come prima)
        ("spia_umidita_on", {}, True),
        ("spia_umidita_on", {AVVIO_UMIDITA: "Velocità 0"}, False),
        # nessuna Velocità 1 scelta o Free non sospesa: niente QD7, con o senza Umidità
        ("inquinanti_co2_voc_on", {SPIA_UMIDITA: "on", AVVIO_UMIDITA: "Velocità 0", SCELTA: "00002|1.0|scheda"}, False),
        ("inquinanti_co2_voc_on", {SPIA_UMIDITA: "on", AVVIO_UMIDITA: "Velocità 0", FREE_H: "off"}, False),
    ],
)
async def test_qd7_con_l_umidita_in_corso(hass: HomeAssistant, evento: str, altri: dict[str, str],
                                          atteso: bool) -> None:
    modello = _passo("QD7 (proposta A")["if"][1]["value_template"]
    _imposta(hass, _stati(**altri))
    assert _render(hass, modello, {"trigger": {"id": evento}}) is atteso
