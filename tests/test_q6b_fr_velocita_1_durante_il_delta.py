"""Quattro scelte Q6 (FR): il Rimando della Scelta non tiene vivo l'evento generico scaduto (``qc5_dopo_lo_scadere`` =
'evento') per il tasto della Velocità 1 premuto durante il Δ Temp. in corso (condizione non ancora rientrata): la
Velocità 1 durante il Δ Temp. non cambia la memoria e non c'è niente da rimandare dopo l'evento.

Foglio Logiche D6 (Δ Temp.) «SCEGLIERE VELOCITA' 1 NON CAMBIA LA MEMORIA ... ANCHE SUBITO DOPO UN'ALTRA SCELTA: QUELLA
VIENE MEMORIZZATA LO STESSO», «INTANTO LA VMC TORNA A VELOCITA' 1»; A27 N.B. «UNA VELOCITA' SCELTA DOPO LO SCADERE DI
UN'ATTESA CONTA PER LA FASE IN CUI E' SCELTA». Prima, con la memoria scaduta e non ancora decisa, il tasto 1 teneva vivo
l'evento; alla fine del Δ Temp. l'evento nuovo (``delta_temp_OFF``) prendeva il posto di quello scaduto, il suo comando
di ripristino era «dell'evento» e dopo il suo arrivo il Rimando mandava di nuovo la Velocità 1 (finale 1 al posto della
velocità di prima): ``X|DELTA|s0|a2|L3.7|card_u|0|16.0|card_u|1|22.1|card_u|0|27.5|card_u|1|28.3`` e i 7 gemelli Δ
Temp. del giro (FG-b e FT) che restavano sbagliati con il modello di q6a.

Modelli resi da Home Assistant e dal codice tradotto della modalità nativa (``_rendi``). Le prove «rilievo» falliscono
sul codice fa35a8f e passano dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

import time

import pytest
from homeassistant.core import HomeAssistant

from .test_v10312_rimando import _rendi, _rimando, _Stato
from .test_v10315_qc2_qc5 import _metti

EVENTO = "input_text.vmc_master_evento_allo_scadere"
DELTA = "sensor.vmc_master_delta_temp_verifica_soglia"


def _qc5(hass: HomeAssistant, codice: str, allerta: str, delta: str, evento: str = "spia_velocita_notturna_delta_temp",
         fonte: str = "scheda") -> str:
    """``qc5_dopo_lo_scadere`` per il tasto ``codice`` premuto 1,1 s dopo lo scadere dell'evento ``evento`` (non ancora
    deciso), con ``allerta_scelta`` = ``allerta`` e il sensore del Δ Temp. a ``delta`` da 10 s."""
    ts = round(time.time(), 1)
    scadere = round(ts - 1.1, 1)
    _metti(hass, EVENTO, f"{scadere}|0|{evento}")
    hass.states.async_set(DELTA, delta, timestamp=ts - 10.0)
    variabili = {"trigger": {"to_state": _Stato(f"{codice}|{ts}|{fonte}"),
                             "from_state": _Stato(f"00006|{ts - 6.0}|scheda")},
                 "codice": codice, "indice": int(codice), "ts_scelta": ts, "allerta_scelta": allerta}
    return _rendi(hass, _rimando()["variables"]["qc5_dopo_lo_scadere"], variabili).strip()


async def test_rilievo_velocita_1_durante_il_delta_in_corso(hass: HomeAssistant) -> None:
    """Tasto 1 durante il Δ Temp. in corso dopo lo scadere della memoria: nessun evento (base 'evento')."""
    assert _qc5(hass, "00001", "delta", "Si") == ""


@pytest.mark.parametrize(("nome", "codice", "allerta", "delta", "atteso"), [
    # un'altra velocità durante il Δ Temp. in corso: l'evento resta (cambia la memoria)
    ("velocita_3_durante_il_delta", "00003", "delta", "Si", "evento"),
    ("velocita_0_durante_il_delta", "00000", "delta", "Si", "evento"),
    # la Velocità 1 senza il Δ Temp.: l'evento resta
    ("velocita_1_senza_allerta", "00001", "", "No", "evento"),
])
async def test_controllo_altri_tasti(hass: HomeAssistant, nome: str, codice: str, allerta: str, delta: str,
                                     atteso: str) -> None:
    assert _qc5(hass, codice, allerta, delta) == atteso, nome


async def test_controllo_velocita_1_nell_attesa_della_fine(hass: HomeAssistant) -> None:
    """Tasto 1 nell'attesa della fine del Δ Temp. (condizione rientrata): l'evento della fine del Δ Temp., come
    prima."""
    assert _qc5(hass, "00001", "delta", "No") == "delta"
