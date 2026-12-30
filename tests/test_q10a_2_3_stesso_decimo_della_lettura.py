"""Quattro scelte Q10 (giro Q10a): velocità lette nello stesso decimo di secondo della velocità che conta, nell'Automazione
VMC Master (Q10A-2 e Q10A-3).

Q10A-2 (``T4|UMID|s0|a6|L3.7|press|0|44.0|card_u|0|50.2|card_u|6|53.9|press|1|54.0``, finiva a 0, atteso 1): la
Velocità 1 dall'App (scelta di prima del Registro Comandi e Scelte, letta alle 54,0) e il tasto della velocità di avvio
(ultima scelta, 53,9) hanno la stessa ora al decimo; ``qc2_velocita_scelta_prima`` contava la scelta di prima letta
solo prima o dopo quel decimo e la Velocità 1 non si memorizzava. Foglio 25-12 A21 «LA STESSA VELOCITA' DI AVVIO NON
CAMBIA NULLA, ANCHE SUBITO DOPO UN'ALTRA SCELTA: QUELLA VIENE MEMORIZZATA LO STESSO» (QC2 A).

Q10A-3 (``T4|UMID|s0|a6|L0.5|press|1|44.0|press|0|46.4|press|0|53.1|card_u|6|53.5``, finiva a 1, atteso 0): la Velocità
0 dall'App letta alle 53,95 e la velocità di avvio letta alle 54,0 (stessa ora al decimo, 965,0); a fine Umidità
``velocita_tenuta`` contava solo le velocità lette prima del decimo della lettura di adesso e tornava la Velocità 1
scelta prima. Stessa correzione nella copia gemella del Δ Temp. (``scelta_prima_della_velocita_1``).

Prove con i modelli resi da Home Assistant (gli aiuti di ``test_t1_f2_scelta_prima_dell_avvio``: Umidità partita da
Velocità 0 con la Velocità 2 di avvio). Le prove «rilievo» falliscono sulla base 5df06b4 e passano dopo; le prove
«controllo» passano su tutti e due.
"""

from __future__ import annotations

import time

import pytest
from homeassistant.core import HomeAssistant

from .test_t1_f2_scelta_prima_dell_avvio import _qc2, _scenario, _tenuta
from .test_v10312_rimando import _rendi
from .test_v10313_osservazioni import _automazione, _comuni, _letture
from .test_v10315_qc2_velocita_imposta import (COMANDI, IN_VIAGGIO, LETTURE, SCELTA, SENSORE_DELTA, SPIA_DELTA,
                                               _metti)

PRIMA = "input_text.vmc_master_scelta_di_prima"


def _prima(hass: HomeAssistant, t0: float, prima: str) -> None:
    """Scelta di prima del Registro («codice|secondi|fonte», secondi dello scenario)."""
    codice, secondi, fonte = prima.split("|")
    _metti(hass, PRIMA, f"{codice}|{round(t0 + float(secondi), 2)}|{fonte}")


# ------------------------------------------------------------------------------------------------ Q10A-2
@pytest.mark.parametrize(("caso", "lettura_0", "lettura_1", "atteso"), [
    # rilievo (come A3): Velocità 0 dall'App letta alle 53,95 e Velocità 1 alle 54,0, tutte e due annotate alle 54,0,
    # nello stesso decimo del tasto della velocità di avvio (base: «-1»)
    ("rilievo_stesso_decimo", 54.0, 54.0, "1"),
    # controllo: Velocità 0 letta alle 53,0 e Velocità 1 un decimo prima o dopo il tasto (come prima)
    ("controllo_decimo_prima", 53.0, 53.9, "1"),
    ("controllo_decimo_dopo", 53.0, 54.1, "1"),
])
async def test_q10a2_scelta_di_prima_nello_stesso_decimo(hass: HomeAssistant, caso: str, lettura_0: float,
                                                         lettura_1: float, atteso: str) -> None:
    """Evento della memoria della velocità di avvio (avvio da 0): tasto della velocità di avvio alle 54,0 (ultima
    scelta), Velocità 1 dall'App (scelta di prima del Registro, lettura), velocità di avvio letta alle 58,0."""
    t0 = _scenario(hass, 62.0, 2, "00002|54.0|scheda", {"v0": lettura_0, "v1": lettura_1, "v2": 58.0}, {"v2": 38.0},
                   {"v2": 38.0}, None, "4.0")
    _prima(hass, t0, f"00001|{lettura_1}|lettura")
    assert _qc2(hass, "avvio_da_0") == atteso, caso


# ------------------------------------------------------------------------------------------------ Q10A-3 (Umidità)
@pytest.mark.parametrize(("caso", "lettura_0", "atteso"), [
    # rilievo: Velocità 0 letta nello stesso decimo della velocità di avvio: tenuta, nulla da mandare (base: «Velocità 1»)
    ("rilievo_stesso_decimo", 54.0, ""),
    # controllo: letta un decimo prima (tenuta, come prima) o dopo la velocità di avvio (non tenuta, come prima)
    ("controllo_decimo_prima", 53.9, ""),
    ("controllo_decimo_dopo", 54.1, "Velocità 1"),
])
async def test_q10a3_fine_dell_umidita_stesso_decimo(hass: HomeAssistant, caso: str, lettura_0: float,
                                                     atteso: str) -> None:
    """Fine dell'Umidità (condizione finita a 58,0 s), VMC alla velocità di avvio letta alle 54,0, tasto della
    velocità di avvio alle 53,5 (ultima scelta), Velocità 1 dall'App letta alle 44,0, Velocità 0 dall'App (scelta di
    prima del Registro) letta a ``lettura_0``."""
    t0 = _scenario(hass, 86.0, 2, "00002|53.5|scheda", {"v0": lettura_0, "v1": 44.0, "v2": 54.0}, {"v2": 52.0},
                   {"v2": 52.0}, None, "1.0", fine=58.0)
    _prima(hass, t0, f"00000|{lettura_0}|lettura")
    assert _tenuta(hass) == atteso, caso


# ------------------------------------------------------------------------------------------------ Q10A-3 (Δ Temp.)
def _delta(hass: HomeAssistant, scelta: str, letture: dict[str, float]) -> str:
    """Fine del Δ Temp. (``scelta_prima_della_velocita_1``): Δ Temp. partito a 28 s da VMC ferma, condizione finita
    a 100 s, evento a 104 s, VMC letta a Velocità 1, nessun comando in viaggio (come ``test_fine_del_delta_temp``)."""
    t0 = round(time.time() - 104.0, 1)
    m0 = "input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore"
    for entita, stato in _comuni("Velocità 1").items():
        if entita not in (SPIA_DELTA, SENSORE_DELTA, m0):
            _metti(hass, entita, stato, t0)
    _metti(hass, SPIA_DELTA, "on", t0 + 28.0)
    _metti(hass, m0, "on", t0 + 28.0)
    _metti(hass, SENSORE_DELTA, "No", t0 + 100.0)
    codice, secondi, fonte = scelta.split("|")
    _metti(hass, SCELTA, f"{codice}|{round(t0 + float(secondi), 2)}|{fonte}")
    _metti(hass, LETTURE, _letture(**{k: round(t0 + v, 2) for k, v in letture.items()}))
    _metti(hass, COMANDI, _letture(v1=round(t0 + 28.0, 2)))
    _metti(hass, IN_VIAGGIO, "1.0")
    (passo,) = [b for b in _automazione()["actions"]
                if str(b.get("alias", "")).startswith("Fine dell'allerta Δ Temp. con la Velocità 1")]
    testo = passo["then"][0]["variables"]["scelta_prima_della_velocita_1"]
    return _rendi(hass, testo, {"trigger": {"id": "delta_temp_OFF", "platform": "template"}, "qc2": "A",
                                "lettura_ripartenza_black_out": 0}).strip()


@pytest.mark.parametrize(("caso", "lettura_3", "atteso"), [
    # rilievo: Velocità 3 dall'App letta nello stesso decimo della Velocità 1 (base: «-1»)
    ("rilievo_stesso_decimo", 103.0, "3"),
    # controllo: letta un decimo prima (come prima) o dopo la Velocità 1 (non conta, come prima)
    ("controllo_decimo_prima", 102.9, "3"),
    ("controllo_decimo_dopo", 103.1, "-1"),
])
async def test_q10a3_fine_del_delta_temp_stesso_decimo(hass: HomeAssistant, caso: str, lettura_3: float,
                                                       atteso: str) -> None:
    """Tasto della Velocità 1 alle 102,5 (ultima scelta), Velocità 1 letta alle 103,0, Velocità 3 dall'App letta a
    ``lettura_3``."""
    assert _delta(hass, "00001|102.5|scheda", {"v0": 0.0, "v1": 103.0, "v3": lettura_3}) == atteso, caso
