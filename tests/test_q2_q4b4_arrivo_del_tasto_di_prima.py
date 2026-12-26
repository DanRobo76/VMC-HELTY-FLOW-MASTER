"""Quattro scelte Q2 (Q4B-4): all'evento della memoria della velocità di avvio dell'Umidità (Punto QC2,
``qc2_velocita_scelta_prima``) e alla fine dell'Umidità (``velocita_tenuta``) la lettura della velocità della scelta di
prima del Registro fatta con un tasto della finestra Telecomando, fino a 13 secondi dopo il tasto, è l'arrivo di quel
tasto (l'ultima scelta prima della velocità di avvio), anche con un'altra velocità letta in mezzo (l'arrivo di un tasto
più vecchio) e con la copia della memoria della stessa velocità mandata prima: non è portata dal comando né annullata
dalla lettura in mezzo.

Foglio Logiche A21 «LA STESSA VELOCITA' DI AVVIO NON CAMBIA NULLA, ANCHE SUBITO DOPO UN'ALTRA SCELTA: QUELLA VIENE
MEMORIZZATA LO STESSO» (QC3 A) ed E6 «UN TASTO DELLA FINESTRA TELECOMANDO PREMUTO DURANTE L'ALLERTA ... VALE COME
SCELTA ANCHE SE HOME ASSISTANT NON L'HA LETTO»; A27 N.B.: la VMC esegue i tasti nell'ordine in cui arrivano.

Casi del secondo campione a quattro scelte (codice d7242df), finale 0 atteso 1 (QC3 A):
``X|UMID|s0|a6|L3.7|press|1|44.0|card_u|0|44.9|card_u|1|46.1|press|6|54.1`` (memoria della velocità di avvio: si
memorizzava la Velocità 0 letta in mezzo) e ``X|UMID|s0|a6|L3.7|press|1|44.0|card_u|0|46.4|card_u|1|47.7|card_u|6|55.7``
(fine dell'Umidità: la Velocità 1 letta dopo la copia della memoria della Velocità 1 era annullata dalla Velocità 0 letta
in mezzo e restava la Velocità 0). Qui con la velocità di avvio Velocità 2 (``_scenario``).

Q4B-4b (gemelli del giro Q2, codice prima di questa correzione):
``X|UMID|s0|a6|L3.7|press|1|44.0|card_u|0|44.9|card_u|1|47.7|press|6|52.0`` finiva a 0, atteso 1: la lettura di
un'altra velocità dopo la scelta di prima del Registro fatta con un tasto e prima dell'ultima scelta non è una scelta (il
Registro non l'ha presa per una scelta: è l'arrivo di un tasto più vecchio), anche con il tasto premuto prima della
memoria della stessa velocità.

Modelli resi da Home Assistant e dal codice tradotto della modalità nativa. Le prove «rilievo» falliscono sul codice
d7242df e passano dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

import pytest
from homeassistant.core import HomeAssistant

from .test_t1_f2_scelta_prima_dell_avvio import _qc2, _scenario, _tenuta
from .test_v10315_qc2_velocita_imposta import _metti

PRIMA = "input_text.vmc_master_scelta_di_prima"


def _memoria(hass: HomeAssistant, prima: str) -> str:
    """Il primo caso all'evento della memoria della velocità di avvio (59,0 s): memoria della Velocità 1 a 48,0 s con
    la sua copia (comando 1, decisione 0), Velocità 0 letta a 49,0 s (tasto 0 di 44,9 s), Velocità 1 letta a 50,0 s,
    velocità di avvio dall'App letta a 55,0 s; ``prima`` = scelta di prima del Registro."""
    t0 = _scenario(hass, 59.0, 2, "00002|55.0|lettura", {"v0": 49.0, "v1": 50.0, "v2": 55.0},
                   {"v1": 48.0, "v2": 38.0}, {"v1": 0, "v2": 38.0}, (1, 48.0), "3.8")
    c, s, f = prima.split("|")
    _metti(hass, PRIMA, f"{c}|{round(t0 + float(s), 2)}|{f}")
    return _qc2(hass, "avvio_da_0")


def _fine(hass: HomeAssistant, prima: str) -> str:
    """Il secondo caso alla fine dell'Umidità (86,0 s, condizione finita a 58,0 s): memoria della Velocità 1 a 48,0 s con
    la sua copia, Velocità 0 letta a 51,0 s (tasto 0 di 46,4 s), Velocità 1 letta a 52,0 s, tasto della velocità di avvio
    a 55,7 s ripetuto dal Rimando a 56,8 s e letto a 59,8 s."""
    t0 = _scenario(hass, 86.0, 2, "00002|55.7|scheda", {"v0": 51.0, "v1": 52.0, "v2": 59.8}, {"v1": 48.0, "v2": 56.8},
                   {"v1": 0, "v2": 0}, (1, 48.0), "4.0|2@56.8", fine=58.0)
    c, s, f = prima.split("|")
    _metti(hass, PRIMA, f"{c}|{round(t0 + float(s), 2)}|{f}")
    return _tenuta(hass)


async def test_rilievo_memoria_della_velocita_di_avvio(hass: HomeAssistant) -> None:
    """Scelta di prima il tasto 1 di 46,1 s: la Velocità 1 letta a 50,0 s è il suo arrivo, già memorizzata («-1», su
    d7242df «0»: la Velocità 0 letta in mezzo)."""
    assert _memoria(hass, "00001|46.1|scheda") == "-1"


async def test_rilievo_fine_dell_umidita(hass: HomeAssistant) -> None:
    """Scelta di prima il tasto 1 di 47,7 s: a fine Umidità la Velocità 1 (su d7242df «Velocità 0»)."""
    assert _fine(hass, "00001|47.7|scheda") == "Velocità 1"


def _memoria_b(hass: HomeAssistant, prima: str, x: int = 0) -> str:
    """Q4B-4b (gemelli di q2b): App 1 a 44,0 s, tasto ``x`` a 44,9 s letto a 48,95 s, memoria della Velocità 1 a 48,0 s
    con la sua copia, tasto 1 a 47,7 s mai letto (eseguito a 51,4 s), velocità di avvio dall'App letta a 52,0 s;
    evento della memoria a 56,0 s."""
    t0 = _scenario(hass, 56.0, 2, "00002|52.0|lettura", {f"v{x}": 48.95, "v1": 44.0, "v2": 52.0},
                   {"v1": 48.0, "v2": 38.0}, {"v1": 0, "v2": 38.0}, (1, 48.0), "4.0|1@47.7@|1@48.0@")
    c, s, f = prima.split("|")
    _metti(hass, PRIMA, f"{c}|{round(t0 + float(s), 2)}|{f}")
    return _qc2(hass, "avvio_da_0")


def _fine_b(hass: HomeAssistant, prima: str, x: int = 0) -> str:
    """Lo stesso alla fine dell'Umidità (86,0 s, condizione finita a 58,0 s)."""
    t0 = _scenario(hass, 86.0, 2, "00002|52.0|lettura", {f"v{x}": 48.95, "v1": 44.0, "v2": 52.0},
                   {"v1": 48.0, "v2": 38.0}, {"v1": 0, "v2": 38.0}, (1, 48.0), "4.0", fine=58.0)
    c, s, f = prima.split("|")
    _metti(hass, PRIMA, f"{c}|{round(t0 + float(s), 2)}|{f}")
    return _tenuta(hass)


@pytest.mark.parametrize("x", [0, 3])
async def test_rilievo_lettura_dopo_il_tasto_di_prima(hass: HomeAssistant, x: int) -> None:
    """``X|UMID|s0|a6|L3.7|press|1|44.0|card_u|0|44.9|card_u|1|47.7|press|6|52.0`` (e il tasto 3): la lettura della
    velocità del primo tasto dopo il tasto 1 (scelta di prima del Registro, premuto prima della memoria della Velocità 1)
    non è la velocità scelta prima: resta la memoria («-1»; su d7242df la velocità del primo tasto, finale 0 o 3, atteso
    1)."""
    assert _memoria_b(hass, "00001|47.7|scheda", x) == "-1"


@pytest.mark.parametrize("x", [0, 3])
async def test_rilievo_fine_dopo_il_tasto_di_prima(hass: HomeAssistant, x: int) -> None:
    """Alla fine dell'Umidità la stessa lettura non è la velocità tenuta (niente: resta la memoria della Velocità 1)."""
    assert _fine_b(hass, "00001|47.7|scheda", x) == ""


@pytest.mark.parametrize(("nome", "prima", "atteso"), [
    ("tasto di un'altra velocità", "00003|46.1|scheda", "-1"),
    ("tasto della memoria più di 13 secondi prima della sua lettura", "00001|36.5|scheda", "-1"),
])
async def test_rilievo_memoria_dopo_un_tasto_di_prima(hass: HomeAssistant, nome: str, prima: str, atteso: str) -> None:
    """Q4B-4b anche nel primo caso: con la scelta di prima del Registro un tasto premuto prima della Velocità 0 letta a
    49,0 s (un'altra velocità, o la stessa della memoria ma più di 13 secondi prima della sua lettura), quella lettura
    non è la velocità scelta prima (il Registro non l'ha presa per una scelta): resta la memoria («-1»; su d7242df «0»)."""
    assert _memoria(hass, prima) == atteso, nome


async def test_rilievo_fine_dopo_un_tasto_di_prima(hass: HomeAssistant) -> None:
    """Lo stesso alla fine dell'Umidità nel secondo caso, con il tasto 1 più di 13 secondi prima della sua lettura: la
    Velocità 0 letta a 51,0 s non è la velocità tenuta (niente; su d7242df «Velocità 0»)."""
    assert _fine(hass, "00001|38.5|scheda") == ""


async def test_controllo_memoria_b(hass: HomeAssistant) -> None:
    """Con la scelta di prima dall'App la lettura del tasto 0 resta la velocità scelta prima (0): il Registro l'ha presa
    per una scelta."""
    assert _memoria_b(hass, "00001|47.7|lettura") == "0"


async def test_controllo_memoria(hass: HomeAssistant) -> None:
    assert _memoria(hass, "00001|46.1|lettura") == "0"


async def test_controllo_fine(hass: HomeAssistant) -> None:
    assert _fine(hass, "00001|47.7|lettura") == "Velocità 0"
