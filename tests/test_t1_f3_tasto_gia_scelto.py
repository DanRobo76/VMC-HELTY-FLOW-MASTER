"""Tre scelte T1 (f3, gruppo B di g1-inq, domanda QC12 = A): tasto con la velocità dell'ultima scelta già letta.

Foglio Logiche E6: «SCEGLIERE VELOCITA' 1 CON LA VMC GIA' A VELOCITA' 1 (ALLERTA PARTITA DA VELOCITA' 0) NON CAMBIA
NULLA»; QC12 proposta A: la Velocità 1 cambiata scelta prima (QC6 A) viene memorizzata lo stesso e resta a fine allerta,
come QC2 = A per Δ Temp. e Umidità (D6, A21 «... ANCHE SUBITO DOPO UN'ALTRA SCELTA: QUELLA VIENE MEMORIZZATA LO STESSO»).

Caso T|CO2|s0|a2|L0.5|card_u|3|24.0|card_u|1|28.7|card_u|1|34.9: Velocità 1 dei tasti a 28,7 s con la VMC a 3 (QC6 A,
velocità cambiata), letta a 33,0 s; tasto 1 di nuovo a 34,9 s con la VMC già a 1: il Registro Comandi e Scelte lo
annotava come ultima scelta e alla memoria della Velocità 1 (41,0 s) il punto QC6 vedeva «VMC già a Velocità 1»: a fine
Inquinanti la VMC tornava a Velocità 0 (atteso 1). Correzione (Registro, variabile ``tasto_gia_scelto``): un tasto con la
velocità dell'ultima scelta, premuto con la VMC già letta a quella velocità dopo quella scelta (o con la scelta già
ripetuta dopo da un comando dell'automazione di quella velocità, Rimando della Scelta), da non più di 8 secondi e senza un
comando dell'automazione con un'altra velocità mandato dopo la scelta, non sostituisce l'ultima scelta, che tiene la sua
ora. Il tasto resta in viaggio come prima e non è un comando dell'automazione. Vale solo durante l'allerta Inquinanti
(spia accesa e CO2 o VOC in allerta): nell'attesa della fine il tasto è una scelta da memorizzare (caso
T|CO2|s3|a2|L3.7|press|0|24.0|card_u|1|35.4|card_u|1|42.4) e il Δ Temp. e l'Umidità gestiscono da soli la loro velocità
scelta di nuovo (QC2 A).

Sul codice di cca51da falliscono le prove «rilievo»; passano le prove «controllo».
"""

from __future__ import annotations

import pytest
from homeassistant.core import HomeAssistant

from .test_v10312_rimando import COMANDI, SPIA_INQUINANTI, _imposta, _registro
from .test_v10313_registro import INIZIO, IN_VIAGGIO, SCELTA, _sequenza

ALLERTA_CO2 = "sensor.vmc_master_alert_monitoraggio_co2"


def _inquinanti(hass: HomeAssistant, allerta: str = "Allerta") -> None:
    """Allerta Inquinanti in corso (spia accesa, CO2 in allerta; ``allerta`` «Nessuna Allerta» = attesa della fine), con
    gli stessi aiutanti nella nativa."""
    _imposta(hass, SPIA_INQUINANTI, "on")
    _imposta(hass, ALLERTA_CO2, allerta)

# Inquinanti partiti da 0: comando d'avvio 1 a 18,0 s (letto 19,0), tasto 3 a 24,0 (letto 25,0), tasto 1 a 28,7 (letto
# 33,0)
PRIMA = [("lettura", 0.0, 0), ("comando", 18.0, 1), ("lettura", 19.0, 1), ("tasto", 24.0, 3), ("lettura", 25.0, 3),
         ("tasto", 28.7, 1), ("lettura", 33.0, 1)]


def test_rilievo_variabile_nel_registro() -> None:
    """La regola è in un posto solo: la variabile ``tasto_gia_scelto`` del Registro, usata dal ramo del tasto."""
    registro = _registro()
    assert "tasto_gia_scelto" in registro["variables"]
    rami = [a for a in registro["actions"] if "choose" in a][0]["choose"]
    assert "not tasto_gia_scelto" in rami[0]["conditions"][0]["value_template"]
    assert "user_id is none" in rami[1]["conditions"][0]["value_template"]


@pytest.mark.parametrize(("nome", "eventi", "attesa"), [
    ("tasto 1 di nuovo con la VMC già a 1", [*PRIMA, ("tasto", 34.9, 1)], 28.7),
    ("tasto 1 dopo una Velocità 1 dall'App", [("lettura", 0.0, 0), ("comando", 18.0, 1), ("lettura", 19.0, 1),
                                             ("tasto", 24.0, 3), ("lettura", 25.0, 3), ("lettura", 31.0, 1),
                                             ("tasto", 35.9, 1)], 31.0),
    # App 1 cancellata dal comando 0 in viaggio e rimandata (comando 1 che ripete la scelta), tasto 1 con il rimando
    # ancora in viaggio (VMC letta a 0)
    ("tasto 1 con il Rimando della Velocità 1 in viaggio", [("lettura", 0.0, 1), ("tasto", 4.0, 0), ("comando", 6.0, 0),
                                                           ("lettura", 8.0, 0), ("lettura", 9.0, 1), ("lettura", 10.0, 0),
                                                           ("comando", 14.0, 1), ("tasto", 14.5, 1)], 9.0),
])
async def test_rilievo_tasto_non_sostituisce_la_scelta(hass: HomeAssistant, freezer, nome: str, eventi: list[tuple],
                                                     attesa: float) -> None:
    """L'ultima scelta resta quella di prima con la sua ora; il tasto è in viaggio e non è un comando dell'automazione
    (su cca51da diventava l'ultima scelta)."""
    _inquinanti(hass)
    dopo = _sequenza(hass, freezer, eventi)
    codice, ora, _fonte = dopo[-1][SCELTA].split("|")
    assert codice == f"0000{eventi[-1][2]}", nome
    assert float(ora) == pytest.approx(INIZIO + attesa, abs=0.05), nome
    assert dopo[-1][IN_VIAGGIO].endswith(f"|{eventi[-1][2]}@{INIZIO + eventi[-1][1]}"), nome
    assert dopo[-1][COMANDI] == dopo[-2][COMANDI], nome


@pytest.mark.parametrize(("nome", "eventi"), [
    # più di 8 secondi dalla lettura della Velocità 1: una scelta dall'App non ancora letta può averla cambiata
    ("oltre 8 secondi", [*PRIMA, ("tasto", 41.1, 1)]),
    # VMC letta a un'altra velocità dopo la scelta
    ("VMC a un'altra velocità", [*PRIMA, ("lettura", 34.0, 6), ("tasto", 34.9, 1)]),
    # comando dell'automazione con un'altra velocità mandato dopo la scelta (una sua decisione)
    ("decisione dell'automazione dopo", [*PRIMA, ("comando", 34.0, 0), ("tasto", 34.9, 1)]),
    # VMC già a 1 quando è stata fatta la scelta (lettura prima del tasto): come prima
    ("VMC già a 1 alla scelta", [("lettura", 0.0, 0), ("comando", 18.0, 1), ("lettura", 19.0, 1), ("tasto", 24.0, 1),
                                 ("tasto", 26.0, 1)]),
    # un'altra velocità
    ("altra velocità", [*PRIMA, ("tasto", 34.9, 3)]),
])
async def test_controllo_tasto_annotato_come_prima(hass: HomeAssistant, freezer, nome: str,
                                                 eventi: list[tuple]) -> None:
    _inquinanti(hass)
    dopo = _sequenza(hass, freezer, eventi)
    assert dopo[-1][SCELTA] == f"0000{eventi[-1][2]}|{INIZIO + eventi[-1][1]}|scheda", nome


@pytest.mark.parametrize(("nome", "allerta"), [
    ("senza Inquinanti in corso", None),
    # attesa della fine degli Inquinanti (CO2 rientrato, spia ancora accesa): il tasto è una scelta da memorizzare
    ("attesa della fine", "Nessuna Allerta"),
])
async def test_controllo_fuori_dall_allerta_inquinanti(hass: HomeAssistant, freezer, nome: str,
                                                      allerta: str | None) -> None:
    if allerta is not None:
        _inquinanti(hass, allerta)
    eventi = [*PRIMA, ("tasto", 34.9, 1)]
    dopo = _sequenza(hass, freezer, eventi)
    assert dopo[-1][SCELTA] == f"0000{eventi[-1][2]}|{INIZIO + eventi[-1][1]}|scheda", nome
