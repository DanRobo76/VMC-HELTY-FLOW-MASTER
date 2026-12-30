"""Quattro scelte Q5a (Q5A-7): il Registro Comandi e Scelte non misura il tempo della VMC su un comando o tasto con
un'altra velocità letta fra il suo invio e la lettura della sua velocità.

Casi: ``T4|CO2|s3|a2|L3.7|press|1|24.0|press|0|34.3|press|1|36.4|card_u|1|42.7`` (copia 1 della memoria a 34,0 con la
VMC già a 1) e ``T4|CO2|s3|a2|L3.7|press|0|24.0|press|6|34.5|press|1|36.6|card_u|1|42.5`` (riavvio a Velocità 1 a
34,0): una scelta dall'App letta a 35,0, la Velocità 1 dall'App letta a 37,0 presa per l'arrivo del comando (3,0 s,
vero 3,7). Con quel tempo l'arrivo del Rimando della scelta (4,0 s dopo l'invio) dopo il tasto 1 era una scelta nuova
dall'App e cancellava il tasto (finale 0 o 6, atteso 1). Foglio Logiche A27 N.B. «... PUO' ESSERE PRESA PER L'ARRIVO DI
QUEL COMANDO»: la lettura può essere una scelta dall'App fatta prima dell'arrivo e il tempo troppo corto.
"""

from __future__ import annotations

import pytest
from homeassistant.core import HomeAssistant

from .test_v10313_registro import IN_VIAGGIO, INIZIO, _sequenza

I = INIZIO


@pytest.mark.parametrize(("nome", "prima"), [
    ("copia con la VMC già a 1", [("lettura", 0.0, 3), ("lettura", 26.0, 1), ("comando", 34.0, 1),
                                  ("lettura", 35.0, 0)]),
    ("riavvio a Velocità 1", [("lettura", 0.0, 3), ("lettura", 26.0, 0), ("comando", 34.0, 1), ("lettura", 35.0, 6)]),
])
async def test_rilievo_tempo_non_misurato(hass: HomeAssistant, freezer, nome: str, prima: list) -> None:
    """Il comando è tolto dal viaggio senza misurare il tempo (80543a3: «3.0»)."""
    dopo = _sequenza(hass, freezer, [*prima, ("lettura", 37.0, 1)])
    assert dopo[-1][IN_VIAGGIO] == "", nome


async def test_controllo_senza_altre_letture(hass: HomeAssistant, freezer) -> None:
    """Senza un'altra velocità letta in mezzo il tempo si misura (come prima)."""
    dopo = _sequenza(hass, freezer, [("lettura", 0.0, 3), ("lettura", 26.0, 0), ("comando", 34.0, 1),
                                     ("lettura", 37.0, 1)])
    assert dopo[-1][IN_VIAGGIO] == "3.0"


async def test_controllo_arrivo_di_un_tasto_piu_vecchio(hass: HomeAssistant, freezer) -> None:
    """La Velocità 0 letta fra l'invio del tasto 1 e la sua lettura è l'arrivo del tasto 0 premuto prima (non una scelta
    dall'App): il tempo si misura sul tasto 1, come sulla base 80543a3. Regressione della prima versione di Q5A-7 nella
    non regressione: X|CO2|s0|a2|L3.7|card_u|0|24.0|card_u|1|27.1|card_u|3|28.9|press|1|33.9 (senza la misura, 5,0 s
    invece di 6,8, a fine allerta il tasto 3 mai letto sembrava portato dalla memoria e la VMC si fermava; atteso 1 o 3).
    Quattro scelte Q9 (Q9A-3): con il tempo già noto (4,0) la lettura dell'arrivo di un tasto non lo allunga, lo può
    solo accorciare: resta 4,0 e il caso resta giusto (finale 1, giro Q9a); prima 6,8."""
    dopo = _sequenza(hass, freezer, [("lettura", 0.0, 0), ("comando", 18.0, 1), ("lettura", 22.0, 1), ("tasto", 24.0, 0),
                                     ("tasto", 27.2, 1), ("lettura", 29.0, 0), ("tasto", 29.0, 3), ("lettura", 34.0, 1)])
    assert dopo[-1][IN_VIAGGIO].split("|")[0] == "4.0"
