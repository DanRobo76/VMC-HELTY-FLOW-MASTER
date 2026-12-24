"""10.3.15, giro 14 (Classe F del controllo completo, Black-Out con una scelta prima del ripristino, punto QF2 = A):
la scelta della velocità della memoria del Black-Out e la lettura della ripartenza della VMC con l'Umidità.

1. Velocità scelta uguale alla memoria del Black-Out (casi F|C|CO2|s0|L0.5|D60|V1|card_u|0|130.0 e
   F|C|CO2|s0|L0.5|D60|V1|card_u|0|120.5: Inquinanti partiti da Velocità 0, memoria del Black-Out della Velocità 0,
   tasto Velocità 0 della finestra Telecomando). Il ramo «Velocità scelta prima del Ripristino» chiedeva la spia del
   Black-Out della velocità scelta spenta: la scelta della stessa velocità della memoria era riconosciuta solo allo
   scadere dei 32 s e gli Inquinanti ripartivano dallo scadere (lettura B di QF2, 169,05 s) e non dalla scelta. Ora
   il tasto della finestra Telecomando (comando con un utente) e il cambio della lettura interpretata valgono anche con
   la memoria della stessa velocità: il ripristino non è ancora partito (il suo comando confermato arriva al ramo
   in coda, dopo che il ripristino ha spento le spie) e la scelta è dell'utente. Il cambio della lettura grezza a
   Velocità 1 resta com'era (la spia spenta: una lettura che non si distingue dalla ripartenza).
2. Lettura della ripartenza con l'Umidità (casi F|C|UMID|s0|L0.5|D10|V1|card_u|0|80.0, Velocità 0 scelta, e
   F|C|UMID|s0|L0.5|D10|V1|card_u|3|75.0, velocità di avvio scelta): l'Umidità partita da Velocità 0 prendeva la
   prima lettura dopo il ritorno della corrente (la VMC che riparte da sola, annotata nel Registro) per una velocità
   scelta dall'utente e tenuta almeno 4 s: la Velocità 0 scelta dopo restava («mantenuta», la VMC ferma invece di
   tornare alla velocità di avvio dopo 4 s, A21) e la velocità di avvio scelta memorizzava quella lettura (a fine
   Umidità la VMC andava lì invece che a Velocità 0). Ora la variabile «lettura_ripartenza_black_out» riconosce quella
   lettura (arrivata dopo l'ultima lettura riuscita prima delle letture fallite, con la memoria del Black-Out accesa
   o spenta dopo) e i tre modelli dell'Umidità che cercano la velocità in uso prima della scelta la saltano.

Foglio A23 «UNA VELOCITA' SCELTA PRIMA DEL RIPRISTINO RESTA E IL RIPRISTINO NON AVVIENE»; QF2 = A «CON UN'ALLERTA IN
CORSO LA SCELTA E' GESTITA SUBITO DALL'ALLERTA, CON IL SUO TIMING DALLA SCELTA»; A21.

Le prove con «rilievo» nel nome falliscono sulla base a430692 e passano dopo; le «regola» passano su tutte e due.
"""

from __future__ import annotations

import time
from typing import Any

import pytest
from homeassistant.core import HomeAssistant, State

from custom_components.vmc_master.nativa.tabelle import DOMANI
from tests.test_b35_allerte import _automazione, _rami
from tests.test_v10312_rimando import _imposta, _rendi
from tests.test_v10315_black_out_scelta_qf2 import (DELTA, GREZZA, SPIA_CO2, TASTI, TID_LETTURA, TID_V1,
                                                     _evento, _lettura, _stati, _vale)

LETTURE = "input_text.vmc_master_ultime_letture_velocita"
COMANDI = "input_text.vmc_master_ultimi_comandi_automazione"
SCELTA = "input_text.vmc_master_ultima_scelta_utente"
MEMORIZZATA = "sensor.vmc_master_status_ventola_memorizzata"
AVVIO = "input_select.vmc_master_speed_umidita"
SOGLIA = "input_boolean.vmc_master_umidita_verifica_soglia_valore_spia"
UMID_0 = "input_boolean.vmc_master_spia_umidita_velocita_0"
MANTENUTA = "input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0"
SUFFISSI = ["0", "1", "2", "3", "4", "notturna", "iperventilazione", "freecooling"]
VARIABILE = "lettura_ripartenza_black_out"


def _imposta_t(hass: HomeAssistant, entity_id: str, stato: str, ts: float, attributi: dict | None = None) -> None:
    """Lo stato con l'ora del cambio ``ts`` (last_changed), anche nell'entità della modalità nativa."""
    dominio, nome = entity_id.split(".", 1)
    domani = DOMANI.get(f"{dominio}.{nome.removeprefix('vmc_master_')}")
    for e in [entity_id] + ([f"{domani}.{nome}"] if domani and domani not in ("interna", dominio) else []):
        hass.states.async_remove(e)
        hass.states.async_set(e, stato, attributi or {}, timestamp=ts)


def _letture(**ore: float) -> str:
    return "|".join(f"{ore.get(f'v{i}', 0):.2f}" for i in range(8))


def _variabili_del_blocco(nome: str) -> tuple[dict[str, Any], str]:
    (blocco,) = [b for b in _automazione()["actions"] if nome in (b.get("variables") or {})]
    return blocco, blocco["variables"][nome]


# 1. Scelta della velocità della memoria del Black-Out -------------------------------------------------------------

@pytest.mark.parametrize(("tid", "servizio", "codice", "spia"), TASTI)
async def test_rilievo_tasto_della_velocita_della_memoria_vale_subito(hass: HomeAssistant, tid: str, servizio: str,
                                                                      codice: str, spia: str) -> None:
    """Memoria del Black-Out della stessa velocità (es. Velocità 0 con gli Inquinanti partiti da Velocità 0): il tasto
    della finestra Telecomando con un utente è una scelta prima del ripristino (prima: solo allo scadere dei 32 s)."""
    _stati(hass, spia, **{SPIA_CO2: "on"})
    assert _vale(hass, _evento(tid, servizio, "utente")) is True
    _stati(hass, spia)                                                   # anche senza allerte (nessun ripristino)
    assert _vale(hass, _evento(tid, servizio, "utente")) is True


@pytest.mark.parametrize("nuova,spia", [("Velocità 0", "0"), ("Velocità 2", "2"), ("Velocità 3", "3"),
                                        ("Velocità 4", "4"), ("Iperventilazione", "iperventilazione"),
                                        ("Notturna", "notturna"), ("Free Cooling", "freecooling")])
async def test_rilievo_lettura_della_velocita_della_memoria_vale_subito(hass: HomeAssistant, nuova: str,
                                                                        spia: str) -> None:
    """App o telecomando della VMC: la velocità letta cambia nella velocità della memoria prima del ripristino (il
    ripristino non è ancora partito: il cambio della lettura del suo comando arriva al ramo in coda, a spie spente)."""
    _stati(hass, spia, **{DELTA: "on"})
    assert _vale(hass, _lettura("Velocità 1", nuova)) is True
    _stati(hass, spia, **{"sensor.vmc_master_status_ip_interfaccia": "OFF-Line"})   # prima del ritorno ON-Line
    assert _vale(hass, _lettura("Velocità 1", nuova)) is True


@pytest.mark.parametrize(("tid", "servizio", "codice", "spia"), TASTI)
async def test_regola_tasto_senza_utente_o_senza_memoria(hass: HomeAssistant, tid: str, servizio: str, codice: str,
                                                        spia: str) -> None:
    """Il comando dell'automazione (nessun utente) non è una scelta; senza memoria del Black-Out non c'è ripristino
    (a spie spente arriva in coda anche il cambio della lettura del comando del ripristino)."""
    _stati(hass, spia)
    assert _vale(hass, _evento(tid, servizio, None)) is False
    _stati(hass, None)
    assert _vale(hass, _evento(tid, servizio, "utente")) is False
    assert _vale(hass, _lettura("Velocità 1", "Velocità 3")) is False


async def test_regola_lettura_grezza_a_velocita_1_con_la_memoria_della_velocita_1(hass: HomeAssistant) -> None:
    """Il cambio della lettura grezza a Velocità 1 con la memoria della Velocità 1 resta com'era: non vale."""
    _stati(hass, "1")
    cambio = {"trigger": {"platform": "state", "id": TID_V1, "entity_id": GREZZA,
                          "from_state": State(GREZZA, "VMGO,00003" + ",00000" * 14),
                          "to_state": State(GREZZA, "VMGO,00001" + ",00000" * 14)}}
    assert _vale(hass, cambio) is False


def test_rilievo_testo_del_ramo() -> None:
    (ramo,) = [r for r in _rami() if TID_LETTURA in (r["conditions"][0].get("id") or [])]
    alias = " ".join(ramo["sequence"][0]["alias"].split())
    assert "anche il ripristino della stessa velocità" in alias


# 2. Lettura della ripartenza con l'Umidità ------------------------------------------------------------------------

def _black_out(hass: HomeAssistant, ora: float, t1: float, inizio: float, accesa: str | None, fine: float) -> None:
    """Lettura della ripartenza annotata a ``t1``, ultima lettura riuscita prima delle letture fallite a ``inizio``,
    memoria del Black-Out ``accesa`` (suffisso della spia accesa, None = tutte spente) o spenta a ``fine``."""
    _imposta(hass, LETTURE, _letture(v1=t1, v3=inizio - 20))
    _imposta_t(hass, MEMORIZZATA, "VMGO,00001", ora - 400, {"ora_ultima_lettura_riuscita": inizio})
    for k in SUFFISSI:
        stato = "on" if k == accesa else "off"
        _imposta_t(hass, f"input_boolean.vmc_master_spia_velocita_{k}", stato,
                   fine if k == (accesa or "3") else ora - 500)


def _ripartenza(hass: HomeAssistant) -> float:
    _, testo = _variabili_del_blocco(VARIABILE)
    return float(_rendi(hass, testo, {}))


async def test_rilievo_lettura_della_ripartenza(hass: HomeAssistant) -> None:
    ora = time.time()
    t1 = round(ora - 20, 1)
    _black_out(hass, ora, t1, inizio=round(ora - 35, 1), accesa="3", fine=ora - 30)     # memoria accesa
    assert _ripartenza(hass) == pytest.approx(t1)
    _black_out(hass, ora, t1, inizio=round(ora - 35, 1), accesa=None, fine=ora - 10)    # spenta dopo (scelta)
    assert _ripartenza(hass) == pytest.approx(t1)
    _black_out(hass, ora, t1, inizio=round(ora - 35, 1), accesa=None, fine=t1 + 0.04)   # spenta dalla lettura stessa
    assert _ripartenza(hass) == 0
    _black_out(hass, ora, t1, inizio=round(ora - 35, 1), accesa=None, fine=ora - 300)   # Black-Out finito prima
    assert _ripartenza(hass) == 0
    _black_out(hass, ora, t1, inizio=0, accesa="3", fine=ora - 30)                       # nessuna lettura fallita
    assert _ripartenza(hass) == 0
    _black_out(hass, ora, t1, inizio=round(ora - 10, 1), accesa="3", fine=ora - 30)      # lettura di prima
    assert _ripartenza(hass) == 0


def test_rilievo_testi_senza_velocita_1() -> None:
    """Testo del passo nuovo (Black-Out): nessuna frase sulla VMC che va o riparte a una velocità numerata."""
    blocco, _ = _variabili_del_blocco(VARIABILE)
    alias = " ".join(blocco["alias"].split())
    assert "VMC che riparte da sola" in alias and "Velocità 1" not in alias


def _g5() -> str:
    (ramo,) = [r for r in _rami() if r["conditions"][0].get("id") == ["umidita_velocita_0"]]
    (passo,) = [p for p in ramo["sequence"] if "if" in p and "avviato la VMC da Velocità 0" in p.get("alias", "")]
    return passo["if"][1]["value_template"]


async def _stati_umidita(hass: HomeAssistant, ora: float, t1: float, scelta: str) -> None:
    t0 = ora - 50                                         # avvio dell'Umidità (partita da Velocità 0)
    _imposta(hass, AVVIO, "Velocità 3")
    _imposta_t(hass, SOGLIA, "on", t0)
    _imposta_t(hass, UMID_0, "on", t0)
    _imposta_t(hass, MANTENUTA, "off", t0 - 100)
    _imposta(hass, COMANDI, _letture(v3=t0))
    _imposta(hass, LETTURE, _letture(v1=t1, v3=t0 + 0.95) if scelta == "00000" else _letture(v1=t1, v3=ora - 4))
    _imposta(hass, SCELTA, f"{scelta}|{ora - 4:.1f}|scheda")
    _imposta(hass, "input_number.vmc_master_attesa_umidita_memoria", "4")


async def test_rilievo_velocita_0_dopo_la_ripartenza_non_resta(hass: HomeAssistant) -> None:
    """Velocità 0 scelta 6 s dopo la lettura della ripartenza: con la lettura riconosciuta l'Umidità partita da
    Velocità 0 riporta la VMC alla velocità di avvio (condizione vera); prima la Velocità 0 restava (falsa)."""
    ora = time.time()
    t1 = round(ora - 10, 1)
    await _stati_umidita(hass, ora, t1, "00000")
    assert _rendi(hass, _g5(), {VARIABILE: t1}).strip() == "True"
    # una velocità scelta davvero (nessuna ripartenza) tenuta almeno 4 s: la Velocità 0 resta, come prima
    assert _rendi(hass, _g5(), {VARIABILE: 0}).strip() == "False"


async def test_rilievo_velocita_di_avvio_dopo_la_ripartenza_non_cambia_nulla(hass: HomeAssistant) -> None:
    """Velocità di avvio scelta dopo la lettura della ripartenza (QC2 A): nessuna velocità «scelta prima» da
    memorizzare (-1); con una velocità scelta davvero prima, quella (come prima)."""
    ora = time.time()
    t1 = round(ora - 10, 1)
    await _stati_umidita(hass, ora, t1, "00003")
    _, testo = _variabili_del_blocco("qc2_velocita_scelta_prima")
    variabili = {"trigger": {"id": "umidita_velocita_3"}, "qc2": "A", "umidita_velocita_di_avvio": "avvio_da_0"}
    assert _rendi(hass, testo, {**variabili, VARIABILE: t1}).strip() == "-1"
    assert _rendi(hass, testo, {**variabili, VARIABILE: 0}).strip() == "1"


def test_rilievo_la_fine_dell_umidita_salta_la_lettura_della_ripartenza() -> None:
    """La velocità tenuta a fine Umidità (o del Lim. Δ PdR) non prende la lettura della ripartenza."""
    (blocco,) = [b for b in _automazione()["actions"] if "if" in b and "then" in b
                 and "velocita_tenuta" in (b["then"][0].get("variables") or {})]
    assert VARIABILE in blocco["then"][0]["variables"]["velocita_tenuta"]
