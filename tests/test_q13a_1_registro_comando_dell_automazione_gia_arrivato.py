"""Quattro scelte Q13 (Q13A-1, famiglia C del giro Q12a): Registro Comandi e Scelte, variabile «spiegata», con il
tempo della VMC noto (senza la «t») e un comando dell'automazione di un'altra velocità mandato dopo il tasto.

Il comando dell'automazione è l'ultimo della sua velocità, o è mandato non prima della scelta di prima senza essere il
suo tasto né un tasto con la velocità dell'ultima scelta (un tasto mandato dopo la scelta di prima sarebbe l'ultima
scelta). Due regole:
- parte A della regola Q9U-1: la regola Q9A-6 («nv.dopo», un comando o un tasto mandato dopo il tasto che, con il tasto
  nascosto, sarebbe già arrivato) non la toglie più se quel comando è mandato da almeno quel tempo: è di sicuro arrivato
  dopo il tasto, nascosto o no, e la lettura della velocità del tasto è una scelta fatta dopo di lui;
- regola Q1-F2: non spiega la lettura un comando o un tasto seguito da quel comando nello stesso decimo di secondo,
  anche in dubbio: arrivano insieme e la VMC, che li esegue in ordine, finisce alla velocità del comando.
Un tasto mandato dopo, o un comando mandato più tardi, può arrivare dopo quel tempo se è misurato su una scelta
dall'App: lì le due regole restano come prima (Q9B-2, Q1 F2, Q10A-5).

Casi: X|CONG|s3|a2|L3.5|card_u|1|7.0|card_u|1|9.1|press|2|12.7|press|1|13.7 (atteso [1]): tempo 4,0 misurato sul
tasto 1 delle 7,0 letto alle 11,0, tasto 1 ripetuto alle 9,1 (annotato 9,2), comando 0 del Congelamento alle 10,0,
Velocità 2 dall'App letta alle 13,0 (3,8 s dopo il tasto ripetuto, parte A) e Velocità 1 dall'App letta alle 13,95
(14,0 nelle prove), 4,0 s dopo il comando 0. X|CONG|s3|a2|L4.3|card_u|1|7.5|card_u|1|10.0|press|6|12.5|press|1|14.4 e
X|CONG|s3|a2|L3.7|card_u|1|7.5|card_u|1|10.0|press|2|12.5|press|1|13.8 (atteso [1]): tasto ripetuto nello stesso
istante del comando 0, prima di lui, tempo 4,5, Notturna o Velocità 2 dall'App letta alle 13,0 e Velocità 1 alle 15,0
o alle 13,95. Su 637b653 la lettura era l'arrivo del tasto ripetuto e la scelta restava l'altra velocità.

Prove «rilievo»: falliscono su 637b653, passano dopo. Prove «controllo» (il comando 0 due decimi dopo, che con quel
tempo può essere ancora in viaggio; il comando 0 un decimo dopo il tasto ripetuto, prima di quel tempo; un tasto 0 al
posto del comando 0): passano prima e dopo.
"""

from __future__ import annotations

import pytest
from homeassistant.core import HomeAssistant

from .test_v10313_registro import INIZIO, SCELTA, _sequenza

pytestmark = pytest.mark.usefixtures("ora_ferma")

I = INIZIO


def _cong(comando: float) -> list[tuple]:
    """Velocità 3 letta, tasto 1 alle 7,0 e ripetuto alle 9,2, comando 0 a ``comando``, Velocità 1 letta alle 11,0
    (tempo 4,0), Velocità 2 alle 13,0 e Velocità 1 alle 14,0."""
    return [("lettura", 0.0, 3), ("tasto", 7.0, 1), ("tasto", 9.2, 1), ("comando", comando, 0), ("lettura", 11.0, 1),
            ("lettura", 13.0, 2), ("lettura", 14.0, 1)]


def _stesso_istante(zero: str, t_zero: float = 10.0, altra: int = 6, t_lettura: float = 15.0) -> list[tuple]:
    """Velocità 3 letta, tasto 1 alle 7,5, tasto 1 ripetuto alle 10,0 e ``zero`` («comando» o «tasto») 0 a ``t_zero``,
    Velocità 1 letta alle 12,0 (tempo 4,5), ``altra`` alle 13,0 e Velocità 1 a ``t_lettura``."""
    return [("lettura", 0.0, 3), ("tasto", 7.5, 1), ("tasto", 10.0, 1), (zero, t_zero, 0), ("lettura", 12.0, 1),
            ("lettura", 13.0, altra), ("lettura", t_lettura, 1)]


async def test_rilievo_q13a1_comando_dopo_il_tasto_gia_arrivato(hass: HomeAssistant, freezer) -> None:
    """Comando 0 delle 10,0 mandato 4,0 s prima della lettura (il tempo noto): di sicuro arrivato dopo il tasto
    ripetuto, la Velocità 1 delle 14,0 è una scelta."""
    dopo = _sequenza(hass, freezer, _cong(10.0))
    assert dopo[-2][SCELTA] == f"00002|{I + 13.0}|lettura"
    assert dopo[-1][SCELTA] == f"00001|{I + 14.0}|lettura"


async def test_controllo_q13a1_comando_forse_ancora_in_viaggio(hass: HomeAssistant, freezer) -> None:
    """Comando 0 alle 10,2 (3,8 s prima della lettura, meno del tempo noto): può essere ancora in viaggio; la
    Velocità 1 delle 14,0 è l'arrivo del tasto, prima e dopo."""
    dopo = _sequenza(hass, freezer, _cong(10.2))
    assert dopo[-1][SCELTA] == f"00002|{I + 13.0}|lettura"


async def test_rilievo_q13a1_comando_nello_stesso_istante_del_tasto(hass: HomeAssistant, freezer) -> None:
    """Comando 0 mandato nello stesso istante del tasto ripetuto, dopo di lui, letto 5,0 s dopo: arrivano insieme e la
    VMC finisce a 0, la Velocità 1 delle 15,0 è una scelta."""
    dopo = _sequenza(hass, freezer, _stesso_istante("comando"))
    assert dopo[-2][SCELTA] == f"00006|{I + 13.0}|lettura"
    assert dopo[-1][SCELTA] == f"00001|{I + 15.0}|lettura"


async def test_rilievo_q13a1_comando_nello_stesso_decimo_prima_del_tempo(hass: HomeAssistant, freezer) -> None:
    """Comando 0 nello stesso istante del tasto ripetuto, dopo di lui, letto 4,0 s dopo (meno del tempo 4,5): arrivano
    insieme e la VMC finisce a 0, la Velocità 1 delle 14,0 è una scelta."""
    dopo = _sequenza(hass, freezer, _stesso_istante("comando", altra=2, t_lettura=14.0))
    assert dopo[-2][SCELTA] == f"00002|{I + 13.0}|lettura"
    assert dopo[-1][SCELTA] == f"00001|{I + 14.0}|lettura"


async def test_controllo_q13a1_comando_un_decimo_dopo_prima_del_tempo(hass: HomeAssistant, freezer) -> None:
    """Comando 0 un decimo dopo il tasto ripetuto, letto 3,9 s dopo (meno del tempo 4,5): il tasto può essere arrivato
    prima di lui, la Velocità 1 delle 14,0 è il suo arrivo, prima e dopo."""
    dopo = _sequenza(hass, freezer, _stesso_istante("comando", t_zero=10.1, altra=2, t_lettura=14.0))
    assert dopo[-1][SCELTA] == f"00002|{I + 13.0}|lettura"


async def test_controllo_q13a1_tasto_al_posto_del_comando(hass: HomeAssistant, freezer) -> None:
    """Tasto 0 al posto del comando 0 (la scelta di prima, in dubbio): resta come prima, la Velocità 1 delle 15,0 è
    l'arrivo del tasto 1, prima e dopo."""
    dopo = _sequenza(hass, freezer, _stesso_istante("tasto"))
    assert dopo[-1][SCELTA] == f"00006|{I + 13.0}|lettura"
