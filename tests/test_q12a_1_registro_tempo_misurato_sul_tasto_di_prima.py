"""Quattro scelte Q12 (Q12A-1, regressione dell'unione Q11): Registro Comandi e Scelte, parte A della regola Q9U-1
(variabile «spiegata») con il tempo noto misurato sul tasto di prima della stessa velocità.

Q11B-2 ha tolto dalla parte A l'altra velocità letta proprio al tempo noto meno 1 secondo dall'invio del tasto («>»):
con il tempo misurato su un comando dell'automazione, con le letture ogni secondo, il tempo vero è più lungo del tempo
noto meno 1 secondo e la VMC non può ancora aver eseguito il tasto. Il tempo misurato sull'arrivo di un tasto della
stessa velocità mandato prima del tasto, letto dopo il suo invio (il Registro lo conosce senza la «t»: il tasto letto
non è l'ultima scelta), può invece essere più lungo del vero di più di 1 secondo (prima di quella lettura non ci sono le
letture ogni secondo): allo stesso bordo la VMC può aver già eseguito il tasto ripetuto e la scelta dall'App letta
proprio allora può averlo nascosto («>=», come prima di Q11B-2).

Caso dell'unione: X|PDR|s0|a2|L4.0|card_u|1|23.0|card_u|1|24.9|press|2|28.9|press|1|29.5 (atteso [1]): tempo 5,0
misurato sul tasto 1 delle 23,0 letto alle 28,0, tasto 1 ripetuto alle 24,9 (annotato 25,0 nelle prove), Velocità 2
dall'App letta alle 28,95 (29,0), 4,0 s dopo, e Velocità 1 dall'App vera letta alle 30,0. Su bc1925f la lettura delle
30,0 era l'arrivo del tasto ripetuto e la scelta restava 2 (giusto sul ramo t13/q11a con «>=»; il gemello con le stesse
letture X|PDR|s0|a2|L5.0|card_u|1|23.0|card_u|1|24.9|press|2|28.3 ammette 1 e 2, Q11A-5 del modello).

Prova «rilievo»: fallisce su bc1925f, passa dopo. Prove «controllo» (il tasto ripetuto un decimo dopo, fuori dalla parte
A; il tempo misurato su un comando dell'automazione della stessa velocità, dove vale Q11B-2): passano prima e dopo.
"""

from __future__ import annotations

import pytest
from homeassistant.core import HomeAssistant

from .test_v10313_registro import INIZIO, SCELTA, _sequenza

pytestmark = pytest.mark.usefixtures("ora_ferma")

I = INIZIO


def _pdr(primo: str, ripetuto: float) -> list[tuple]:
    """``primo`` («tasto» o «comando») Velocità 1 alle 23,0, tasto 1 ripetuto a ``ripetuto``, Velocità 1 letta alle 28,0
    (tempo 5,0), comando 0 dell'avvio del Lim. Δ PdR alle 28,0, Velocità 2 letta alle 29,0 e Velocità 1 alle 30,0."""
    return [("lettura", 0.0, 0), (primo, 23.0, 1), ("tasto", ripetuto, 1), ("lettura", 28.0, 1), ("comando", 28.0, 0),
            ("lettura", 29.0, 2), ("lettura", 30.0, 1)]


async def test_rilievo_q12a1_tempo_misurato_sul_tasto_di_prima(hass: HomeAssistant, freezer) -> None:
    """Velocità 2 letta proprio 4,0 s dopo il tasto ripetuto (tempo 5,0 misurato sul tasto di prima): può averlo
    nascosto, la Velocità 1 delle 30,0 è una scelta."""
    dopo = _sequenza(hass, freezer, _pdr("tasto", 25.0))
    assert dopo[-2][SCELTA] == f"00002|{I + 29.0}|lettura"
    assert dopo[-1][SCELTA] == f"00001|{I + 30.0}|lettura"


async def test_controllo_q12a1_tasto_ripetuto_un_decimo_dopo(hass: HomeAssistant, freezer) -> None:
    """Tasto ripetuto alle 25,1 (Velocità 2 letta 3,9 s dopo, prima dell'ultimo secondo): la Velocità 1 delle 30,0 è il
    suo arrivo, prima e dopo."""
    dopo = _sequenza(hass, freezer, _pdr("tasto", 25.1))
    assert dopo[-1][SCELTA] == f"00002|{I + 29.0}|lettura"


async def test_controllo_q12a1_tempo_misurato_su_un_comando(hass: HomeAssistant, freezer) -> None:
    """Tempo 5,0 misurato sul comando 1 dell'automazione delle 23,0 (con le letture ogni secondo, Q11B-2): la Velocità 2
    letta proprio 4,0 s dopo il tasto non può averlo nascosto, la Velocità 1 delle 30,0 è il suo arrivo, prima e dopo."""
    dopo = _sequenza(hass, freezer, _pdr("comando", 25.0))
    assert dopo[-1][SCELTA] == f"00002|{I + 29.0}|lettura"
