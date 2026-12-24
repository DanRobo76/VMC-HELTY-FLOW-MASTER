"""10.3.15, giro 13 (Classe F del controllo completo, Black-Out): le allerte reagiscono alla scelta fatta nell'attesa
dei 32 s del ripristino con il loro TIMING contato dalla scelta (punto QF2 = A, modello_scelte.SCELTE).

Casi (rapporto g12-f par. 3b, g13-f2): F|C|DELTA|s0|L3.7|D60|V1|card_u|0|160.2 (Black-Out 60,0-120,0 s rilevato,
Δ Temp. in corso, tasto Velocità 0 della finestra Telecomando a 160,2 s, 0,85 s prima dello scadere dei 32 s a
161,05 s, VMC lenta: la lettura cambia a 163,95 s). Prima la scelta di una velocità diversa dalla 1 si riconosceva
solo allo scadere dei 32 s (rami «Black-Out Off», dalla lettura cambiata): con la VMC lenta il ripristino partiva,
le spie del Black-Out si spegnevano a 165,05 s e il Δ Temp., i cui trigger chiedono le spie spente, reagiva 4 s dopo
(169,05 s) invece che 4 s dopo la scelta; con una scelta fatta prima (F|C|DELTA|s0|L0.5|D60|V1|card_u|2|140.0, App
F|C|PDR|s6|L0.5|D60|V1|press|3|120.5) l'allerta reagiva dallo scadere dei 32 s (lettura B di QF2). Foglio A23 «UNA
VELOCITA' SCELTA PRIMA DEL RIPRISTINO RESTA E IL RIPRISTINO NON AVVIENE»; QF2 = A: «CON UN'ALLERTA IN CORSO LA SCELTA E'
GESTITA SUBITO DALL'ALLERTA, CON IL SUO TIMING DALLA SCELTA».

Dalla 10.3.15 il ramo «Velocità scelta prima del Ripristino» (prima solo per la Velocità 1) riconosce subito ogni
velocità: il tasto della finestra Telecomando di ogni velocità (trigger evento con l'utente) e il cambio della velocità
letta interpretata in una velocità diversa dalla 1 (anche alla prima lettura dopo la riaccensione: la lettura
interpretata conserva la velocità di prima del Black-Out), salvo il comando ripetuto di un'allerta (punto QF6, come nei
rami «Black-Out Off»). Le spie del Black-Out si spengono subito e i trigger delle allerte, che le chiedono spente,
contano il loro TIMING dalla scelta.

Le prove con «rilievo» nel nome falliscono sulla base 6c7d9be e passano dopo; le «regola» passano su tutte e due.
"""

from __future__ import annotations

import time
from typing import Any

import pytest
from homeassistant.core import Context, Event, HomeAssistant, State

from tests.test_b35_allerte import BLACK_OUT, FASE, IP, LETTURA, _automazione, _ramo, _spente
from tests.test_b36_allerte import CALENDARIO
from tests.test_v10312_rimando import _imposta, _rendi

TID_V1 = "Black-Out Scelta Vel. 1"
TID_LETTURA = "Black-Out Scelta Lettura"
GREZZA = "sensor.vmc_master_status_ventola"
SPIA_BO_CAL = "input_boolean.vmc_master_spia_calendario_black_out"
SPIA_CO2 = "input_boolean.vmc_master_spia_co2_o_voc"
COMANDI = "input_text.vmc_master_ultimi_comandi_automazione"
MEMORIZZATA = "sensor.vmc_master_status_ventola_memorizzata"
DELTA = "input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia"
# id del tasto, servizio, codice, suffisso della spia del Black-Out della stessa velocità
TASTI = [("Black-Out Scelta Vel. 0", "vmc_master_velocita_0", "00000", "0"),
         ("Black-Out Scelta Vel. 2", "vmc_master_velocita_2", "00002", "2"),
         ("Black-Out Scelta Vel. 3", "vmc_master_velocita_3", "00003", "3"),
         ("Black-Out Scelta Vel. 4", "vmc_master_velocita_4", "00004", "4"),
         ("Black-Out Scelta Iperventilazione", "vmc_master_iperventilazione", "00005", "iperventilazione"),
         ("Black-Out Scelta Notturna", "vmc_master_notturna", "00006", "notturna")]
STOP = "Velocità scelta dall'utente prima del ripristino mantenuta (nessun ripristino, QF2 = A)"


def _condizione() -> str:
    (condizione,) = _ramo(TID_V1)["sequence"][0]["if"]
    assert condizione["condition"] == "template"
    return condizione["value_template"]


def _evento(tid: str, servizio: str, utente: str | None) -> dict[str, Any]:
    evento = Event("call_service", {"domain": "shell_command", "service": servizio, "service_data": {}},
                   context=Context(user_id=utente))
    return {"trigger": {"platform": "event", "id": tid, "event": evento}}


def _lettura(da: str, a: str, quando: float | None = None) -> dict[str, Any]:
    ora = time.time() if quando is None else quando
    return {"trigger": {"platform": "state", "id": TID_LETTURA, "entity_id": LETTURA,
                        "from_state": State(LETTURA, da, last_changed=None),
                        "to_state": State(LETTURA, a, last_changed=_dt(ora))}}


def _dt(ts: float):
    from datetime import datetime, timezone
    return datetime.fromtimestamp(ts, tz=timezone.utc)


def _stati(hass: HomeAssistant, memoria: str | None = "1", **altri: str) -> None:
    """Attesa del ripristino: VMC di nuovo ON-Line e letta, memoria del Black-Out della velocità ``memoria``."""
    ora = time.time()
    stati = {IP: "ON-Line", GREZZA: "VMGO,00001" + ",00000" * 14, **_spente(BLACK_OUT), **_spente(CALENDARIO),
             SPIA_BO_CAL: "off", SPIA_CO2: "off"}
    if memoria is not None:
        stati[f"input_boolean.vmc_master_spia_velocita_{memoria}"] = "on"
    stati.update(altri)
    for e, s in stati.items():
        _imposta(hass, e, s)
    for e in (FASE, "sensor.vmc_master_fase_riallineamento_al_riavvio"):   # riallineamento finito da tempo
        hass.states.async_remove(e)
        hass.states.async_set(e, altri.get(FASE, "0"), timestamp=ora - 300)
    hass.states.async_set(LETTURA, "Velocità 1", timestamp=ora - 30)
    _imposta(hass, COMANDI, "|".join("0" for _ in range(8)))
    hass.states.async_set(MEMORIZZATA, "VMGO,00001", {"ora_ultima_lettura_riuscita": round(ora - 100, 1)})


def _vale(hass: HomeAssistant, variabili: dict[str, Any]) -> bool:
    return _rendi(hass, _condizione(), variabili).strip() == "True"


# Trigger --------------------------------------------------------------------------------------------------------------

def test_rilievo_un_tasto_per_ogni_velocita_della_finestra_telecomando() -> None:
    trigger = _automazione()["triggers"]
    for tid, servizio, _, _ in TASTI:
        (t,) = [x for x in trigger if x.get("id") == tid]
        assert t["trigger"] == "event" and t["event_type"] == "call_service" and "for" not in t
        assert t["event_data"] == {"domain": "shell_command", "service": servizio}


def test_rilievo_cambio_della_lettura_interpretata() -> None:
    (t,) = [x for x in _automazione()["triggers"] if x.get("id") == TID_LETTURA]
    assert t["trigger"] == "state" and t["entity_id"] == LETTURA and "for" not in t
    assert set(t["not_from"]) == {"unavailable", "unknown", "Non disponibile"}
    assert set(t["not_to"]) == {"unavailable", "unknown", "Non disponibile", "Velocità 1"}


def test_rilievo_un_solo_ramo_per_tutte_le_scelte() -> None:
    ids = _ramo(TID_V1)["conditions"][0]["id"]
    assert ids == [t[0] for t in TASTI[:1]] + [TID_V1] + [t[0] for t in TASTI[1:]] + [TID_LETTURA]
    assert _ramo(TID_V1)["sequence"][0]["then"][-1] == {"stop": STOP}


# Tasto della finestra Telecomando -------------------------------------------------------------------------------------

@pytest.mark.parametrize(("tid", "servizio", "codice", "spia"), TASTI)
async def test_rilievo_tasto_di_ogni_velocita_vale_subito(hass: HomeAssistant, tid: str, servizio: str, codice: str,
                                                          spia: str) -> None:
    """Ripristino della Velocità 1 in attesa (es. Δ Temp.), tasto di un'altra velocità della finestra Telecomando: la
    scelta vale subito (prima: solo allo scadere dei 32 s, dalla lettura cambiata)."""
    _stati(hass, "1", **{DELTA: "on"})
    assert _vale(hass, _evento(tid, servizio, "utente")) is True
    # con la VMC OFF-Line per Home Assistant e non ancora letta no (a differenza del tasto Velocità 1, giro 12): il
    # tasto premuto mentre la VMC è ancora senza corrente va perso; la scelta la riconosce il cambio della lettura
    _stati(hass, "notturna" if spia != "notturna" else "3", **{IP: "OFF-Line", GREZZA: "unavailable",
                                                              LETTURA: "Non disponibile"})
    assert _vale(hass, _evento(tid, servizio, "utente")) is False
    _stati(hass, "notturna" if spia != "notturna" else "3", **{IP: "OFF-Line"})     # VMC già letta: vale
    assert _vale(hass, _evento(tid, servizio, "utente")) is True


@pytest.mark.parametrize(("tid", "servizio", "codice", "spia"), TASTI)
async def test_rilievo_tasto_che_non_vale(hass: HomeAssistant, tid: str, servizio: str, codice: str,
                                         spia: str) -> None:
    """Senza utente (comando dell'automazione), con il ripristino della stessa velocità, senza Black-Out o nel
    riallineamento al riavvio il tasto non è una scelta prima del ripristino."""
    _stati(hass, "1")
    assert _vale(hass, _evento(tid, servizio, None)) is False
    # 10.3.15 giro 14 (tests/test_v10315_black_out_scelta_memoria.py): con la memoria della stessa velocità il tasto
    # con un utente ora vale (prima no: il ripristino della stessa velocità)
    _stati(hass, spia)
    assert _vale(hass, _evento(tid, servizio, "utente")) is True
    _stati(hass, None)
    assert _vale(hass, _evento(tid, servizio, "utente")) is False
    _stati(hass, "1", **{FASE: "1"})
    assert _vale(hass, _evento(tid, servizio, "utente")) is False


# Lettura cambiata (App, telecomando della VMC) ------------------------------------------------------------------------

@pytest.mark.parametrize("nuova", ["Velocità 0", "Velocità 2", "Velocità 3", "Velocità 4", "Iperventilazione",
                                   "Notturna", "Free Cooling"])
async def test_rilievo_lettura_cambiata_vale_subito(hass: HomeAssistant, nuova: str) -> None:
    _stati(hass, "1", **{DELTA: "on"})
    assert _vale(hass, _lettura("Velocità 1", nuova)) is True
    # anche alla prima lettura dopo la riaccensione, con la VMC ancora OFF-Line per Home Assistant
    _stati(hass, "1", **{IP: "OFF-Line"})
    assert _vale(hass, _lettura("Velocità 1", nuova)) is True


async def test_regola_lettura_della_velocita_del_black_out_o_senza_black_out(hass: HomeAssistant) -> None:
    # 10.3.15 giro 14: la lettura della velocità della memoria prima del ripristino ora vale (scelta dall'App della
    # stessa velocità); il cambio della lettura del comando del ripristino arriva al ramo in coda, a spie spente (sotto)
    _stati(hass, "3")
    assert _vale(hass, _lettura("Velocità 1", "Velocità 3")) is True
    _stati(hass, None)
    assert _vale(hass, _lettura("Velocità 1", "Velocità 3")) is False      # nessun Black-Out
    _stati(hass, "1", **{GREZZA: "unavailable", IP: "OFF-Line"})
    assert _vale(hass, _lettura("Velocità 1", "Velocità 3")) is False      # VMC non letta e non ON-Line


async def test_rilievo_comando_ripetuto_di_un_allerta_non_e_una_scelta(hass: HomeAssistant) -> None:
    """Velocità 3 letta, comando dell'automazione della Velocità 3 mandato dopo l'ultima lettura riuscita prima
    dell'interruzione e un'allerta attiva: è il comando ripetuto (A27, QF6), non una scelta; senza allerte è una
    scelta (QF6 = B), come nei rami «Black-Out Off»."""
    ora = time.time()
    _stati(hass, "1", **{DELTA: "on"})
    _imposta(hass, COMANDI, "|".join(f"{ora - 50:.1f}" if i == 3 else "0" for i in range(8)))
    assert _vale(hass, _lettura("Velocità 1", "Velocità 3", ora)) is False
    _stati(hass, "1", **{DELTA: "off"})
    _imposta(hass, COMANDI, "|".join(f"{ora - 50:.1f}" if i == 3 else "0" for i in range(8)))
    assert _vale(hass, _lettura("Velocità 1", "Velocità 3", ora)) is True


# Velocità 1: come prima (giro 12) -------------------------------------------------------------------------------------

async def test_regola_velocita_1_come_prima(hass: HomeAssistant) -> None:
    _stati(hass, "3")
    assert _vale(hass, _evento(TID_V1, "vmc_master_velocita_1", "utente")) is True
    cambio = {"trigger": {"platform": "state", "id": TID_V1, "entity_id": GREZZA,
                          "from_state": State(GREZZA, "VMGO,00003" + ",00000" * 14),
                          "to_state": State(GREZZA, "VMGO,00001" + ",00000" * 14)}}
    assert _vale(hass, cambio) is True
    _stati(hass, "1")
    # 10.3.15 giro 14: il tasto Velocità 1 con un utente vale anche con la memoria della Velocità 1 (prima no); il
    # cambio della lettura grezza a Velocità 1 con quella memoria resta com'era (no)
    assert _vale(hass, _evento(TID_V1, "vmc_master_velocita_1", "utente")) is True
    assert _vale(hass, cambio) is False


def test_rilievo_inquinanti_velocita_0_come_nei_rami_black_out_off() -> None:
    """Inquinanti in corso e Velocità 0 scelta: la memoria degli Inquinanti come per la Velocità 0 scelta durante
    l'allerta, come nei rami «Black-Out Off» (che la riconoscono allo scadere)."""
    (blocco,) = [p for p in _ramo(TID_V1)["sequence"][0]["then"] if "if" in p]
    (zero,) = [p for p in blocco["then"] if "if" in p]
    testo = " ".join(zero["if"][0]["value_template"].split())
    assert testo.startswith("{{ (trigger.id == 'Black-Out Scelta Vel. 0' or (trigger.id == 'Black-Out Scelta Lettura'")
    assert zero["then"][0]["target"]["entity_id"] == [
        "input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr",
        "input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0",
        "input_boolean.vmc_master_spia_velocita_1_co2_o_voc"]
