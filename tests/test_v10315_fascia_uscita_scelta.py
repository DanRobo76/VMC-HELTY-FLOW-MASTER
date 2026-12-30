"""10.3.15, giro 14 del controllo completo (agente g14-e): Classe E, QE4 e QE6 con la proposta A.

Controllo completo del codice a7df234 (giro 10): 3.388 casi della Classe E sbagliati, tutti con una scelta dall'App (o
dal telecomando della VMC) e la Fascia del Calendario finita durante un'allerta; sulla base a430692 sono ancora
sbagliati (rapporto g14-e):
- QE4 (1.804, Lim. Δ PdR): scelta nell'ultimo secondo prima dell'uscita dalla Fascia e letta proprio dall'uscita, prima
  della sua Velocità 0 (per esempio E|PDR|ON|F|s0|f1|L0.5|press|3|241.5), o scelta all'avvio del PdR con una VMC lenta,
  cancellata dalla Velocità 0 del PdR in viaggio e segnata per il PdR dal Rimando della Scelta prima dell'uscita
  (E|PDR|ON|F|s0|f1|L3.7|press|3|229.5): il PdR, ripartito dopo l'uscita, la memorizzava e a fine PdR la VMC andava
  alla velocità scelta invece di restare a Velocità 0;
- QE6 (1.584, Congelamento): scelta negli ultimi istanti e letta alla fine (E|CONG|ON|F|s0|f1|L0.5|press|3|278.5): il
  Congelamento la vede, la ferma e a fine allerta la lascia al Calendario (Calendario in transizione), ma il Rimando
  della Scelta la rimandava dopo la Velocità 0 dell'uscita, che con la VMC già a Velocità 0 non contava come una
  decisione nuova (il Δ Temp., che impone la Velocità 1, faceva già A).
Non è una regressione: il codice 8f13875 del giro 7 fa lo stesso (allora questi casi erano giusti con QE4 = C e QE6 =
B); le scelte sono passate ad A nel giro 8.

Correzione (Foglio Logiche A25 «ALL'USCITA DEL PERIODO PROGRAMMATO DEL CALENDARIO LA VMC SI ARRESTA», C6, D6, F6; QE4 =
A, QE6 = A in un posto: variabile ``qe4_qe6`` dell'automazione): nei 14 rami dell'uscita dalla Fascia, prima del
comando della Velocità 0, la scelta già conosciuta e non ancora chiusa (Rimando ancora possibile, o segnata per
un'allerta che non l'ha memorizzata) diventa «CODICE|ORA|FONTE|calendario»: nessuna allerta la memorizza e il Rimando
della Scelta non la rimanda. Prove con i modelli resi da Home Assistant e dal codice tradotto della modalità nativa
(devono dare lo stesso risultato). Sulla base a430692 le prove falliscono (il passo e la condizione non ci sono).
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any

import pytest
from homeassistant.core import HomeAssistant
from homeassistant.helpers.template import result_as_boolean
from homeassistant.util import yaml as hay

from .test_v10312_rimando import _rendi, _rimando, _Stato

PKG = Path(__file__).resolve().parents[1] / "custom_components" / "vmc_master" / "package"
SCELTA = "input_text.vmc_master_ultima_scelta_utente"
PASSO = "[QE4 = A, QE6 = A]"
USCITA = re.compile(r"^[12]° (Lunedì|Martedì|Mercoledì|Giovedì|Venerdì|Sabato|Domenica) Off$")


def _automazione() -> dict:
    return hay.load_yaml(str(PKG / "vmc_master_automazione.txt"))


def _rami_dell_uscita() -> list[tuple[str, list]]:
    """(id del trigger, sequenza) dei rami dell'Automazione VMC Master che finiscono una Fascia del Calendario."""
    rami: list[tuple[str, list]] = []

    def visita(nodo: Any) -> None:
        if isinstance(nodo, dict):
            ids = [c.get("id") for c in nodo.get("conditions") or [] if isinstance(c, dict)
                   and c.get("condition") == "trigger"]
            if "sequence" in nodo and ids and all(isinstance(i, str) and USCITA.match(i) for i in ids):
                rami.append((ids[0], nodo["sequence"]))
            for v in nodo.values():
                visita(v)
        elif isinstance(nodo, list):
            for v in nodo:
                visita(v)

    visita(_automazione().get("actions"))
    return rami


def _passo(sequenza: list) -> dict:
    (passo,) = [p for p in sequenza if str(p.get("alias", "")).startswith(PASSO)]
    return passo


def test_variabile_qe4_qe6_in_un_posto() -> None:
    """La lettera di QE4 e QE6 sta in una sola variabile dell'automazione (proposta A)."""
    assert _automazione()["variables"]["qe4_qe6"] == "A"


def test_quattordici_rami_dell_uscita_annullano_la_scelta_prima_della_velocita_0() -> None:
    """Ogni ramo dell'uscita (7 giorni x 2 Fasce) segna la scelta prima del ciclo della Velocità 0."""
    rami = _rami_dell_uscita()
    assert len(rami) == 14
    for nome, sequenza in rami:
        aliases = [str(p.get("alias", "")) for p in sequenza]
        i = next(k for k, a in enumerate(aliases) if a.startswith(PASSO))
        j = next(k for k, a in enumerate(aliases) if a.startswith("Lancia il Comando Velocità 0"))
        assert i < j, nome
        assert sequenza[i] == _passo(rami[0][1]), nome            # gemelli identici
        assert "qe4_qe6 == 'A'" in sequenza[i]["if"][0]["value_template"], nome


@pytest.mark.parametrize(("scelta", "qe4_qe6", "segna"), [
    ("00003|1768517823.3|lettura", "A", True),              # scelta letta dall'uscita (QE4, FU) o in attesa del Rimando
    ("00003|1768517811.0|lettura|pdr", "A", True),          # segnata per il PdR, non ancora memorizzata (QE4, AA)
    ("00001|1768517860.0|scheda|congelamento", "A", True),
    ("00002|1768517860.0|lettura|delta", "A", True),
    ("00003|1768517811.0|lettura|memorizzata", "A", False),  # già memorizzata dall'allerta: la azzera l'uscita
    ("00003|1768517811.0|lettura|calendario", "A", False),   # già annullata
    ("", "A", False),                                        # nessuna scelta
    ("00003|1768517823.3|lettura", "B", False),             # con la lettera B la scelta resta come prima
])
async def test_segno_della_scelta_all_uscita(hass: HomeAssistant, scelta: str, qe4_qe6: str, segna: bool) -> None:
    passo = _passo(_rami_dell_uscita()[0][1])
    hass.states.async_set(SCELTA, scelta)
    assert result_as_boolean(_rendi(hass, passo["if"][0]["value_template"], {"qe4_qe6": qe4_qe6})) is segna
    if segna:
        valore = _rendi(hass, passo["then"][0]["data"]["value"], {"qe4_qe6": qe4_qe6})
        assert valore == "|".join(scelta.split("|")[:3]) + "|calendario"


def _condizione_finale_del_rimando() -> str:
    (passo,) = [p for p in _rimando()["actions"] if str(p.get("alias", "")).startswith("Nessuna di queste allerte in corso")]
    return passo["value_template"]


@pytest.mark.parametrize(("stato", "rimanda"), [
    ("00003|1768517860.0|lettura", True),                    # nessuna Fascia finita: si rimanda come prima
    ("00003|1768517860.0|lettura|calendario", False),        # annullata dall'uscita dalla Fascia (QE6, Congelamento)
])
async def test_rimando_non_rimanda_la_scelta_annullata_dalla_fascia(hass: HomeAssistant, stato: str,
                                                                    rimanda: bool) -> None:
    hass.states.async_set(SCELTA, stato)
    # quattro scelte Q10 (Q10B-3): anche la variabile ``velocita_1_durante_il_delta`` dell'automazione (Velocità 3:
    # falsa; tests/test_q10b_rimando.py)
    variabili = {"allerta": "", "memoria": "", "interruttore_spento_dopo_la_scelta": False,
                 "trigger": {"to_state": _Stato("00003|1768517860.0|lettura")}, "velocita_1_durante_il_delta": False}
    assert result_as_boolean(_rendi(hass, _condizione_finale_del_rimando(), variabili)) is rimanda


@pytest.mark.parametrize("allerta", ["congelamento", "pdr"])
async def test_rimando_segnata_per_l_allerta_e_annullata(hass: HomeAssistant, allerta: str) -> None:
    """Scelta segnata per l'allerta, poi annullata dall'uscita: a fine allerta, senza memoria, non si rimanda (prima si
    rimandava: «allerta finita prima di memorizzare la scelta»)."""
    hass.states.async_set(SCELTA, "00003|1768517811.0|lettura|calendario")
    memoria = {"congelamento": "input_boolean.vmc_master_spia_velocita_3_congelamento",
               "pdr": "input_boolean.vmc_master_spia_velocita_3_un_solo_avvio"}[allerta]
    hass.states.async_set(memoria, "off")
    variabili = {"allerta": allerta, "memoria": memoria, "interruttore_spento_dopo_la_scelta": False,
                 "trigger": {"to_state": _Stato("00003|1768517811.0|lettura")}}
    assert result_as_boolean(_rendi(hass, _condizione_finale_del_rimando(), variabili)) is False
    hass.states.async_set(SCELTA, "00003|1768517811.0|lettura|" + allerta)
    assert result_as_boolean(_rendi(hass, _condizione_finale_del_rimando(), variabili)) is True
