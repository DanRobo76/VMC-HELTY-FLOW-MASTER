"""10.3.15, giro 12 (Classe F del controllo completo, Black-Out, scelte vicino al ripristino).

1. Tasto Velocità 1 della finestra Telecomando premuto subito dopo il ritorno della corrente (es.
   F|C|NESSUNA|s0|L0.5|D60|V1|card_u|1|120.5: Black-Out 60,0-120,0 s rilevato, tasto a 120,5 s, VMC già a Velocità 1
   dalla ripartenza, Home Assistant la vede ancora OFF-Line fino a 129,05 s e non la legge fino a 123,95 s): il ramo
   «Velocità 1 scelta prima del Ripristino» chiedeva la VMC ON-Line o già letta anche per il tasto, quindi il tasto
   non contava e il ripristino a 161,05 s riportava la VMC alla velocità di prima (o dell'allerta). Foglio A23 «UNA
   VELOCITA' SCELTA PRIMA DEL RIPRISTINO RESTA E IL RIPRISTINO NON AVVIENE» (l'ultimo capoverso di A23 esclude solo la
   Velocità 1 dall'App o dal telecomando della VMC, che non si distingue dalla ripartenza: il tasto della finestra
   Telecomando Home Assistant lo vede subito). Dalla 10.3.15 il tasto della finestra Telecomando (comando con un
   utente) vale anche con la VMC OFF-Line per Home Assistant e non ancora letta; il cambio della lettura resta com'era.
2. Gemella della condizione del giro 11 (QF4 = A) nel ritorno della Fascia del Calendario dopo un Black-Out: con
   un'allerta ancora attiva, la velocità di un comando dell'automazione mandato dopo l'ultima lettura riuscita prima
   dell'interruzione e arrivato alla VMC dopo la riaccensione è il comando ripetuto (A27), non una scelta: la Fascia
   riparte. Ora la condizione del ritorno della Fascia ha lo stesso testo di quella degli 8 rami «Black-Out Off»
   (test_b36_scelta_v1.test_scelta_nel_ritorno_della_fascia_come_negli_8_rami, che falliva sulla base cfce72d).

Le prove con «rilievo» nel nome falliscono sulla base cfce72d e passano dopo; le «regola» passano su tutte e due.
"""

from __future__ import annotations

import time
from typing import Any

import pytest
from homeassistant.core import Context, Event, HomeAssistant

from tests.test_b35_allerte import BLACK_OUT, FASE, IP, LETTURA, _ramo, _render, _spente
from tests.test_b36_allerte import CALENDARIO
from tests.test_v10312_rimando import _imposta, _rendi

TID = "Black-Out Scelta Vel. 1"
GREZZA = "sensor.vmc_master_status_ventola"
SPIA_BO_CAL = "input_boolean.vmc_master_spia_calendario_black_out"
SPIA_UMIDITA = "input_boolean.vmc_master_umidita_verifica_soglia_valore_spia"
SPIA_CO2 = "input_boolean.vmc_master_spia_co2_o_voc"
COMANDI = "input_text.vmc_master_ultimi_comandi_automazione"
MEMORIZZATA = "sensor.vmc_master_status_ventola_memorizzata"
STOP_CAL = "Velocità scelta dall'utente dopo il ritorno della corrente mantenuta (la Fascia non riparte)"
ALLERTE = ["input_boolean.vmc_master_umidita_verifica_soglia_valore_spia", SPIA_CO2,
           "input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia",
           "input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia"] + [
    f"input_boolean.vmc_master_spia_velocita_{s}_un_solo_avvio"
    for s in ("0", "1", "2", "3", "4", "notturna", "iperventilazione", "freecooling")]


# 1. Tasto Velocità 1 della finestra Telecomando con la VMC OFF-Line per Home Assistant ---------------------------------

def _condizione_v1() -> str:
    (condizione,) = _ramo(TID)["sequence"][0]["if"]
    assert condizione["condition"] == "template"
    return condizione["value_template"]


def _evento(utente: str | None) -> dict[str, Any]:
    evento = Event("call_service", {"domain": "shell_command", "service": "vmc_master_velocita_1", "service_data": {}},
                   context=Context(user_id=utente))
    return {"trigger": {"platform": "event", "id": TID, "event": evento}}


def _stati_v1(hass: HomeAssistant, memoria: str | None = "3", **altri: str) -> None:
    """Subito dopo il ritorno della corrente: Home Assistant vede ancora la VMC OFF-Line e non la legge."""
    stati = {IP: "OFF-Line", GREZZA: "unavailable", LETTURA: "Non disponibile", FASE: "0", **_spente(BLACK_OUT),
             **_spente(CALENDARIO), SPIA_BO_CAL: "off", SPIA_CO2: "off"}
    if memoria is not None:
        stati[f"input_boolean.vmc_master_spia_velocita_{memoria}"] = "on"
    stati.update(altri)
    for e, s in stati.items():
        hass.states.async_set(e, s)


@pytest.mark.parametrize("memoria", ["0", "2", "3", "4", "notturna", "iperventilazione", "freecooling"])
async def test_rilievo_tasto_velocita_1_con_la_vmc_off_line_vale(hass: HomeAssistant, memoria: str) -> None:
    """Ripristino di un'altra velocità in attesa, tasto Velocità 1 della finestra Telecomando (comando con un utente)
    con la VMC OFF-Line per Home Assistant e la velocità non ancora letta: la scelta resta (prima: non contava)."""
    _stati_v1(hass, memoria)
    assert _render(hass, _condizione_v1(), _evento("utente")) is True


async def test_rilievo_tasto_velocita_1_prima_del_ritorno_della_fascia(hass: HomeAssistant) -> None:
    """Stessa cosa con il ritorno della Fascia del Calendario in attesa (Spia Black-Out del Calendario accesa)."""
    _stati_v1(hass, None, **{SPIA_BO_CAL: "on", "input_boolean.vmc_master_spia_calendario_mercoledi_1": "on"})
    assert _render(hass, _condizione_v1(), _evento("utente")) is True


@pytest.mark.parametrize(("utente", "altri"), [
    (None, {}),                                                            # comando dell'automazione: non è un tasto
    # 10.3.15 giro 14 (g14-fc, QF2 = A): con la memoria della Velocità 1 il tasto con un utente ora vale (prima no:
    # ripristino della Velocità 1), tests/test_v10315_black_out_scelta_memoria.py e test_b36_scelta_v1
    ("utente", {"input_boolean.vmc_master_spia_calendario_lunedi_1": "on"}),  # Fascia in corso senza Black-Out
    ("utente", {FASE: "1"}),                                               # riallineamento al riavvio
])
async def test_regola_tasto_che_non_vale_come_prima(hass: HomeAssistant, utente: str | None,
                                                     altri: dict[str, str]) -> None:
    """Fuori dal caso del punto 1 nulla cambia: senza utente, durante una Fascia senza Black-Out o nel riallineamento
    al riavvio il tasto non è una scelta prima del ripristino."""
    _stati_v1(hass, "3", **altri)
    assert _render(hass, _condizione_v1(), _evento(utente)) is False


async def test_regola_tasto_con_la_vmc_on_line_vale_come_prima(hass: HomeAssistant) -> None:
    _stati_v1(hass, "3", **{IP: "ON-Line", GREZZA: "VMGO,00001" + ",00000" * 14, LETTURA: "Velocità 1"})
    assert _render(hass, _condizione_v1(), _evento("utente")) is True


def test_rilievo_cambio_della_lettura_chiede_ancora_la_vmc_on_line_o_letta() -> None:
    """Il cambio della lettura (App, telecomando della VMC) non cambia: la condizione sulla VMC ON-Line o già letta
    vale per lui; solo il tasto (trigger evento) la salta."""
    testo = " ".join(_condizione_v1().split())
    assert ("and (trigger.platform == 'event' or is_state('sensor.vmc_master_status_ip_interfaccia', 'ON-Line') "
            "or states('sensor.vmc_master_status_ventola') not in ['unavailable', 'unknown', ''])") in testo


# 2. Ritorno della Fascia del Calendario: comando ripetuto arrivato dopo la riaccensione ---------------------------------

def _condizione_fascia() -> str:
    sequenza = _ramo("calendario_ritorno_da_black_out")["sequence"]
    (blocco,) = [p for p in sequenza if "if" in p and "then" in p and p["then"] == [{"stop": STOP_CAL}]]
    return blocco["if"][0]["value_template"]


def _stati_fascia(hass: HomeAssistant, comando: float, inizio: float, allerta: str | None = SPIA_CO2) -> None:
    ora = time.time()
    for e in ALLERTE:
        _imposta(hass, e, "on" if e == allerta else "off")
    for e in (FASE, "sensor.vmc_master_fase_riallineamento_al_riavvio"):   # riallineamento finito da tempo
        hass.states.async_remove(e)
        hass.states.async_set(e, "0", timestamp=ora - 300)
    hass.states.async_set(IP, "ON-Line", timestamp=ora - 32)
    hass.states.async_set(LETTURA, "Velocità 3", timestamp=ora - 10)
    _imposta(hass, COMANDI, "|".join(f"{ora + comando:.1f}" if i == 3 else "0" for i in range(8)))
    hass.states.async_set(MEMORIZZATA, "VMGH?,00003", {"ora_ultima_lettura_riuscita": round(ora + inizio, 1)})


@pytest.mark.parametrize("allerta", ALLERTE)
async def test_rilievo_fascia_comando_ripetuto_non_e_una_scelta(hass: HomeAssistant, allerta: str) -> None:
    """Velocità 3 letta dopo la riaccensione, comando dell'automazione della Velocità 3 mandato dopo l'ultima lettura
    riuscita prima dell'interruzione, un'allerta attiva: non è una scelta, la Fascia riparte (prima: scelta, la
    Fascia non ripartiva)."""
    _stati_fascia(hass, comando=-15, inizio=-60, allerta=allerta)
    assert _rendi(hass, _condizione_fascia(), {}).strip() == "False"


async def test_regola_fascia_scelta_come_prima(hass: HomeAssistant) -> None:
    """Senza allerte attive (punto QF6 = B), senza comando dell'automazione o con un comando di prima dell'ultima
    lettura riuscita: la velocità letta resta una scelta e la Fascia non riparte, come prima."""
    _stati_fascia(hass, comando=-15, inizio=-60, allerta=None)
    assert _rendi(hass, _condizione_fascia(), {}).strip() == "True"
    for comando, inizio in ((-1000, -60), (-80, -60)):
        _stati_fascia(hass, comando=comando, inizio=inizio)
        assert _rendi(hass, _condizione_fascia(), {}).strip() == "True"


def test_rilievo_gemelli_fascia_e_8_rami_stesso_testo() -> None:
    from tests.test_b36_scelta import CONDIZIONE
    assert " ".join(_condizione_fascia().split()) == " ".join(CONDIZIONE.split())
