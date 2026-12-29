"""Quattro scelte Q6 (FG-b di fine allerta, proposta A del giro Q5b, decisa dal coordinatore): il Registro Comandi e
Scelte riscrive uguale la Scelta di Prima del ramo R2-B (la velocità letta con il tasto che è l'ultima scelta ancora
in viaggio) all'arrivo letto di un tasto della finestra Telecomando mandato prima di quel tasto e prima di lei; il suo
``last_reported`` è l'ora dell'ultimo di questi arrivi, e a fine Umidità (``velocita_tenuta``) e a fine Δ Temp.
(``scelta_prima_della_velocita_1``) le letture fino a quell'ora sono arrivi di tasti, non scelte.

Foglio Logiche A27 N.B. «CONTA L'ULTIMO TASTO PREMUTO» (la VMC esegue i tasti in ordine: la scelta di prima è stata
fatta dopo quei tasti), D6 «SCEGLIERE VELOCITA' 1 NON CAMBIA LA MEMORIA ... QUELLA VIENE MEMORIZZATA LO STESSO».
Casi: ``X|UMID|s0|a6|L3.7|press|0|44.0|card_u|3|51.1|card_u|6|52.2|press|0|52.5`` (finiva a 3, atteso 0) e
``X|DELTA|s0|a2|L3.7|press|3|15.0|card_u|3|17.0|card_u|1|18.1|press|0|18.6`` (finiva a 3, atteso 0).

Il Registro gira nei due modi con gli aiutanti scritti negli stati all'ora della loro scrittura
(``registro_ore_q6b``); le due copie di fine allerta sono rese da Home Assistant e dal codice tradotto della modalità
nativa. Le prove «rilievo» falliscono sul codice fa35a8f e passano dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

import time

from homeassistant.core import HomeAssistant

from .registro_ore_q6b import PRIMA, sequenza_ore
from .test_q6b_fb_ora_vera_del_tasto import LATENZA_37
from .test_t1_f2_scelta_prima_dell_avvio import _scenario, _tenuta
from .test_v10312_rimando import _rendi
from .test_v10313_osservazioni import _automazione, _comuni, _letture
from .test_v10313_registro import INIZIO
from .test_v10315_qc2_velocita_imposta import (COMANDI, IN_VIAGGIO, LETTURE, SCELTA, SENSORE_DELTA, SPIA_DELTA,
                                               _metti)


def _prima(registro) -> list[tuple[str, float]]:
    """Le scritture della Scelta di Prima (anche uguali), con i secondi della sequenza."""
    return [(v.split("|")[0] + "|" + str(round(float(v.split("|")[1]) - INIZIO, 2)) + "|" + v.split("|")[2]
             if v else "", s) for e, v, s in registro.storia if e == PRIMA]


# ------------------------------------------------------------------------------------------------ Registro
async def test_rilievo_registro_riscrive_la_scelta_di_prima(hass: HomeAssistant, freezer) -> None:
    """Tasto 3 a 10,0 s e tasto 6 a 11,1 s (l'ultima scelta), Velocità 0 dall'App letta a 12,0 s (scelta di prima del
    ramo R2-B), arrivo del tasto 3 letto a 13,7 s e del tasto 6 a 14,8 s: la scelta di prima è riscritta uguale
    all'arrivo del tasto 3 (base: non riscritta), non all'arrivo del tasto 6, che è l'ultima scelta."""
    _, registro = sequenza_ore(hass, freezer, LATENZA_37 + [("tasto", 10.0, 3), ("tasto", 11.1, 6),
                                                            ("lettura", 12.0, 0), ("lettura", 13.7, 3),
                                                            ("lettura", 14.8, 6)])
    assert _prima(registro)[-2:] == [("00000|12.0|lettura", 12.0), ("00000|12.0|lettura", 13.7)]


async def test_controllo_registro_senza_tasto_mandato_prima(hass: HomeAssistant, freezer) -> None:
    """Senza il tasto 3 mandato prima: l'arrivo del tasto 6 (l'ultima scelta) non riscrive la scelta di prima (come
    prima)."""
    _, registro = sequenza_ore(hass, freezer, LATENZA_37 + [("tasto", 11.1, 6), ("lettura", 12.0, 0),
                                                            ("lettura", 14.8, 6)])
    assert _prima(registro)[-1] == ("00000|12.0|lettura", 12.0)


# ------------------------------------------------------------------------------------------------ fine Δ Temp.
def _fine_delta(hass: HomeAssistant, tocco: float | None) -> str:
    """Fine del Δ Temp. (evento a 38 s, condizione finita a 34 s, partito a 14 s con la VMC a Velocità 1): tasto 1 a
    36,8 s (l'ultima scelta), Velocità 3 dall'App letta a 37,0 s (scelta di prima del ramo R2-B), arrivo di un tasto
    6 mandato prima letto a 37,5 s, tasto 1 letto a 37,9 s; ``tocco`` = ora della riscrittura uguale della scelta di
    prima (``last_reported``)."""
    t0 = round(time.time() - 38.0, 1)
    m1 = "input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore"
    for entita, stato in _comuni("Velocità 1").items():
        if entita not in (SPIA_DELTA, SENSORE_DELTA, m1):
            _metti(hass, entita, stato, t0)
    _metti(hass, SPIA_DELTA, "on", t0 + 14.0)
    _metti(hass, m1, "on", t0 + 14.0)
    _metti(hass, SENSORE_DELTA, "No", t0 + 34.0)
    _metti(hass, SCELTA, f"00001|{round(t0 + 36.8, 2)}|scheda", t0 + 36.8)
    prima = f"00003|{round(t0 + 37.0, 2)}|lettura"
    _metti(hass, PRIMA, prima, t0 + 37.0)
    if tocco is not None:
        _metti(hass, PRIMA, prima, t0 + tocco)
    _metti(hass, LETTURE, _letture(v1=round(t0 + 37.9, 2), v3=round(t0 + 37.0, 2), v6=round(t0 + 37.5, 2)))
    _metti(hass, COMANDI, _letture(v1=round(t0 + 14.0, 2)))
    _metti(hass, IN_VIAGGIO, "3.7")
    (passo,) = [b for b in _automazione()["actions"]
                if str(b.get("alias", "")).startswith("Fine dell'allerta Δ Temp. con la Velocità 1")]
    testo = passo["then"][0]["variables"]["scelta_prima_della_velocita_1"]
    return _rendi(hass, testo, {"trigger": {"id": "delta_temp_OFF", "platform": "template"}, "qc2": "A",
                                "lettura_ripartenza_black_out": 0}).strip()


async def test_rilievo_fine_delta_arrivo_del_tasto_mandato_prima(hass: HomeAssistant) -> None:
    """La scelta di prima riscritta a 37,5 s: la lettura della Velocità 6 a 37,5 s è l'arrivo del tasto mandato prima,
    la velocità scelta prima del tasto 1 è la 3 (base «6»)."""
    assert _fine_delta(hass, 37.5) == "3"


async def test_controllo_fine_delta_senza_riscrittura(hass: HomeAssistant) -> None:
    """Senza la riscrittura la Velocità 6 letta dopo la scelta di prima è una scelta (come prima)."""
    assert _fine_delta(hass, None) == "6"


async def test_controllo_fine_delta_riscrittura_prima_della_lettura(hass: HomeAssistant) -> None:
    """Riscritta a 37,3 s, prima della lettura della Velocità 6: la 6 resta una scelta (come prima)."""
    assert _fine_delta(hass, 37.3) == "6"


# ------------------------------------------------------------------------------------------------ fine Umidità
def _fine_umidita(hass: HomeAssistant, tocco: float | None) -> str:
    """Fine dell'Umidità partita da 0 a 86,0 s (condizione finita a 58,0 s, ``_scenario``), VMC alla velocità di
    avvio (2): tasto 2 a 56,8 s (l'ultima scelta), Velocità 3 dall'App letta a 57,0 s (scelta di prima del ramo
    R2-B), arrivo di un tasto 6 mandato prima letto a 57,5 s, tasto 2 letto a 57,9 s."""
    t0 = _scenario(hass, 86.0, 2, "00002|56.8|scheda", {"v0": 44.0, "v2": 57.9, "v3": 57.0, "v6": 57.5}, {}, {},
                   None, "3.7", fine=58.0)
    _metti(hass, SCELTA, f"00002|{round(t0 + 56.8, 2)}|scheda", t0 + 56.8)
    prima = f"00003|{round(t0 + 57.0, 2)}|lettura"
    _metti(hass, PRIMA, prima, t0 + 57.0)
    if tocco is not None:
        _metti(hass, PRIMA, prima, t0 + tocco)
    return _tenuta(hass)


async def test_rilievo_fine_umidita_arrivo_del_tasto_mandato_prima(hass: HomeAssistant) -> None:
    """La scelta di prima riscritta a 57,5 s: la Velocità 6 letta a 57,5 s è l'arrivo del tasto mandato prima, la
    velocità tenuta è la 3 (base «Notturna»)."""
    assert _fine_umidita(hass, 57.5) == "Velocità 3"


async def test_controllo_fine_umidita_senza_riscrittura(hass: HomeAssistant) -> None:
    """Senza la riscrittura la Velocità 6 letta dopo la scelta di prima è la velocità tenuta (come prima)."""
    assert _fine_umidita(hass, None) == "Notturna"
