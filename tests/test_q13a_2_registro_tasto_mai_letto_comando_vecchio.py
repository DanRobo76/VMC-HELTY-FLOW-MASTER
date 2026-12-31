"""Quattro scelte Q13 (Q13A-2, famiglia C del giro Q12a): Registro Comandi e Scelte, tasti mai letti
(«tasto_mai_letto») con la lettura spiegata da un comando dell'automazione non più l'ultimo della sua velocità.

Con il tempo della VMC non ancora noto restano in viaggio, in dubbio, i tasti mai letti mandati prima di un tasto che
spiega la lettura (la lettura può essere una scelta dall'App uguale al tasto, Q9A-4), non quelli mandati prima
dell'ultimo comando dell'automazione della sua velocità, che non è una scelta e che la VMC esegue dopo di loro. Il
Registro riconosceva il comando dell'automazione solo dall'ora dell'ultimo comando della sua velocità: dopo una copia
della stessa velocità il comando di prima sembrava un tasto. Un tasto mandato dopo la scelta di prima, però, sarebbe
l'ultima scelta: un comando mandato dopo la scelta di prima che non ha la velocità dell'ultima scelta fatta con un tasto
è un comando dell'automazione, e i tasti mandati prima di lui sono eseguiti.

Caso: X|CONG|s3|a2|L4.1|card_u|3|7.0|card_u|3|8.5|press|2|13.1|press|3|15.1 (atteso [3]): tasti 3 alle 7,0 e 8,5 con
la VMC già a 3, comando 0 del Congelamento alle 10,0, Velocità 2 dall'App letta alle 13,95 (14,0 nelle prove), copia 0
alle 14,05 (14,1), Velocità 0 letta alle 15,0 (l'arrivo del comando delle 10,0) e Velocità 3 dall'App alle 15,1 (15,2):
su 637b653 il tasto 3 delle 8,5 restava in viaggio, la Velocità 3 era il suo arrivo e la scelta restava 2.

Prova «rilievo»: fallisce su 637b653, passa dopo. Prova «controllo» (la lettura spiegata da un tasto 0, la scelta di
prima: il tasto 3 resta in viaggio, in dubbio, e la Velocità 3 è il suo arrivo): passa prima e dopo.
"""

from __future__ import annotations

import pytest
from homeassistant.core import HomeAssistant

from .test_v10313_registro import INIZIO, SCELTA, _sequenza

pytestmark = pytest.mark.usefixtures("ora_ferma")

I = INIZIO


def _cong(zero: str) -> list[tuple]:
    """Velocità 3 letta, tasti 3 alle 7,0 e 8,5, ``zero`` («comando» o «tasto») 0 alle 10,0, Velocità 2 letta alle
    14,0, comando 0 alle 14,1, Velocità 0 letta alle 15,0 e Velocità 3 alle 15,2."""
    return [("lettura", 0.0, 3), ("tasto", 7.0, 3), ("tasto", 8.5, 3), (zero, 10.0, 0), ("lettura", 14.0, 2),
            ("comando", 14.1, 0), ("lettura", 15.0, 0), ("lettura", 15.2, 3)]


async def test_rilievo_q13a2_lettura_spiegata_dal_comando_vecchio(hass: HomeAssistant, freezer) -> None:
    """Velocità 0 delle 15,0 spiegata dal comando 0 delle 10,0 (dopo la copia delle 14,1): i tasti 3 mandati prima sono
    eseguiti e la Velocità 3 delle 15,2 è una scelta."""
    dopo = _sequenza(hass, freezer, _cong("comando"))
    assert dopo[-3][SCELTA] == f"00002|{I + 14.0}|lettura"
    assert dopo[-1][SCELTA] == f"00003|{I + 15.2}|lettura"


async def test_controllo_q13a2_lettura_spiegata_da_un_tasto(hass: HomeAssistant, freezer) -> None:
    """Velocità 0 delle 15,0 spiegata dal tasto 0 delle 10,0 (la scelta di prima): il tasto 3 delle 8,5 resta in viaggio,
    in dubbio, e la Velocità 3 delle 15,2 è il suo arrivo, prima e dopo."""
    dopo = _sequenza(hass, freezer, _cong("tasto"))
    assert dopo[-1][SCELTA] == f"00002|{I + 14.0}|lettura"
