"""Quattro scelte Q9 (giro Q9a, Q9A-10): tasto della finestra Telecomando premuto nello stesso decimo di secondo dello
scadere di un evento generico, dopo che l'Automazione VMC Master ha annotato l'evento in attesa della decisione
[Foglio A27 N.B.].

Caso: T4|CO2|s0|a2|L3.7|press|1|24.0|press|6|32.0|card_u|1|38.5|card_u|6|42.0 (e i tre simili 1616). La memoria della
Velocità 1 degli Inquinanti scade a 41,95 s (annotata «953,0|0|spia_velocita_1_inquinanti_co2_voc»: la rilettura
aspetta il tasto 1 delle 38,5 ancora in viaggio); il tasto della Notturna delle 42,0 è annotato 953,0, lo stesso
decimo. ``qc5_dopo_lo_scadere`` voleva il tasto almeno un decimo dopo lo scadere: il tasto non contava dopo lo
scadere, il comando 1 della memoria (43,95 s) lo cancellava e il Rimando della Scelta non lo rimandava (fine a 1,
atteso 6). Con il tasto a 42,1 s il Rimando aspettava il comando della memoria e rimandava la Notturna (fine a 6).
Per il Foglio la scelta fatta dopo lo scadere conta nella fase in cui è fatta (A27 N.B. «UNA VELOCITA' SCELTA DOPO LO
SCADERE DI UN'ATTESA CONTA PER LA FASE IN CUI E' SCELTA, ANCHE SE L'AUTOMAZIONE ASPETTA ANCORA CHE LA VMC ESEGUA UN
TASTO PREMUTO PRIMA», «CONTA L'ULTIMO TASTO PREMUTO»). Dalla Q9 nello stesso decimo dello scadere conta dopo lo
scadere anche il tasto annotato dopo l'evento (ora vera dell'annotazione dell'evento prima di quella della scelta); il
tasto premuto prima dell'annotazione resta nell'attesa, come prima.

Modelli resi da Home Assistant e dal codice tradotto della modalità nativa (``_rendi``). Le prove «rilievo»
falliscono sulla 5d70857 e passano dopo; le prove «controllo» passano su tutte e due.
"""

from __future__ import annotations

from datetime import datetime, timezone
import time

from homeassistant.core import HomeAssistant, State

from .test_v10312_rimando import _rendi, _rimando, _Stato

EVENTO = "input_text.vmc_master_evento_allo_scadere"
SCELTA = "input_text.vmc_master_ultima_scelta_utente"
MEMORIA = "spia_velocita_1_inquinanti_co2_voc"


def _qc5(hass: HomeAssistant, *, dopo: float = 0.0, annotato: float = -0.05, vera: bool = True) -> str:
    """``qc5_dopo_lo_scadere`` del Rimando per il tasto della Notturna premuto ``dopo`` secondi dopo lo scadere della
    memoria della Velocità 1 degli Inquinanti (decisione non ancora presa), con l'evento annotato ``annotato`` secondi
    dall'ora vera del tasto (negativo: prima del tasto). ``vera`` = False: la scelta senza l'ora vera (come le prove
    di prima)."""
    adesso = time.time()
    ts = round(adesso, 1)
    scadere = round(ts - dopo, 1)
    hass.states.async_set(EVENTO, f"{scadere}|0|{MEMORIA}", timestamp=adesso + annotato)
    testo = f"00006|{ts}|scheda"
    nuovo = (State(SCELTA, testo, last_changed=datetime.fromtimestamp(adesso, timezone.utc)) if vera
             else _Stato(testo))
    variabili = {"trigger": {"to_state": nuovo, "from_state": _Stato(f"00001|{round(ts - 3.5, 1)}|scheda")},
                 "codice": "00006", "indice": 6, "ts_scelta": ts, "allerta_scelta": ""}
    return _rendi(hass, _rimando()["variables"]["qc5_dopo_lo_scadere"], variabili).strip()


async def test_rilievo_q9a10_tasto_nello_stesso_decimo_dopo_l_annotazione(hass: HomeAssistant) -> None:
    """Tasto nello stesso decimo dello scadere, annotato 0,05 s dopo l'evento: conta dopo lo scadere (5d70857: '')."""
    assert _qc5(hass) == "evento"


async def test_controllo_q9a10_tasto_prima_dell_annotazione(hass: HomeAssistant) -> None:
    """Tasto nello stesso decimo, ma annotato prima dell'evento: resta nell'attesa, come prima."""
    assert _qc5(hass, annotato=0.05) == ""


async def test_controllo_q9a10_tasto_senza_ora_vera(hass: HomeAssistant) -> None:
    """Scelta senza l'ora vera (prove di prima): nello stesso decimo non conta dopo lo scadere, come prima."""
    assert _qc5(hass, vera=False) == ""


async def test_controllo_q9a10_tasto_un_decimo_dopo(hass: HomeAssistant) -> None:
    """Tasto 0,1 s e 0,5 s dopo lo scadere: conta dopo lo scadere, come prima."""
    assert _qc5(hass, dopo=0.1) == "evento"
    assert _qc5(hass, dopo=0.5, vera=False) == "evento"


def test_rilievo_q9a10_testi() -> None:
    """La regola nella descrizione del Rimando della Scelta e nel modello della variabile."""
    descrizione = " ".join(_rimando()["description"].split())
    assert ("anche nello stesso decimo di secondo dello scadere, premuto dopo che l'automazione ha annotato l'evento in "
            "attesa della decisione") in descrizione
    assert ("dopo_evento == 0 and as_timestamp(states.input_text.vmc_master_evento_allo_scadere.last_changed, 0) < "
            "as_timestamp(trigger.to_state.last_changed, 0)") in _rimando()["variables"]["qc5_dopo_lo_scadere"]
