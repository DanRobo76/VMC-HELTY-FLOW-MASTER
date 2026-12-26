"""Quattro scelte Q1 (F8): tasto con la velocità dell'ultima scelta, che è un tasto letto nello stesso decimo di secondo
(Registro Comandi e Scelte, variabile ``tasto_gia_scelto``).

Foglio Logiche E6 «SCEGLIERE VELOCITA' 1 CON LA VMC GIA' A VELOCITA' 1 PER UNA VELOCITA' 1 CAMBIATA SCELTA POCO PRIMA
NON CAMBIA NULLA: QUELLA VIENE MEMORIZZATA LO STESSO E MANTENUTA ANCHE A FINE ALLERTA» (QC12 = A, deciso il 24-12-2026).

Gemello del primo campione a quattro scelte (codice 97403c4):
``X|CO2|s0|a2|L0.5|card_u|0|24.0|card_u|1|30.5|card_u|1|32.9|card_u|1|39.2``: tasto 0 a 24,0 s (letto a 25,0), tasto 1
a 30,5 (Velocità 1 cambiata, QC6 A), tasto 1 di nuovo annotato a 33,0 e lettura della Velocità 1 nello stesso decimo,
tasto 1 a 39,2: il Registro voleva la lettura almeno 0,1 s dopo il tasto, annotava il tasto di 39,2 come ultima scelta
e alla memoria della Velocità 1 (41,0 s) il punto QC6 vedeva «VMC già a Velocità 1» (la lettura di 33,0 prima della
scelta): a fine Inquinanti la VMC tornava a 0 (atteso 1). Il punto QC6 non conta la Velocità 1 letta nello stesso
decimo del tasto che è l'ultima scelta; ora nemmeno il Registro: nello stesso decimo la VMC è già a quella velocità e il
tasto di nuovo non cambia nulla (l'ultima scelta resta quella di 33,0 con la sua ora).

Le sequenze passano per il Registro nei due modi (Home Assistant e motore nativo, ``_sequenza``). La prova «rilievo»
fallisce sul codice 97403c4 e passa dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

import pytest
from homeassistant.core import HomeAssistant

from .test_t1_f3_tasto_gia_scelto import _inquinanti
from .test_v10313_registro import INIZIO, SCELTA, _sequenza

# Inquinanti partiti da 0: comando d'avvio 1 a 18,0 s (letto 19,0), tasto 0 a 24,0 (letto 25,0), tasto 1 a 30,5
PRIMA = [("lettura", 0.0, 0), ("comando", 18.0, 1), ("lettura", 19.0, 1), ("tasto", 24.0, 0), ("lettura", 25.0, 0),
         ("tasto", 30.5, 1)]


async def test_rilievo_tasto_di_nuovo_dopo_la_lettura_nello_stesso_decimo(hass: HomeAssistant, freezer) -> None:
    """Tasto 1 a 33,0 e lettura della Velocità 1 nello stesso decimo, tasto 1 a 39,2: l'ultima scelta resta quella di
    33,0 (su 97403c4 diventava quella di 39,2)."""
    _inquinanti(hass)
    dopo = _sequenza(hass, freezer, [*PRIMA, ("tasto", 33.0, 1), ("lettura", 33.0, 1), ("tasto", 39.2, 1)])
    assert dopo[-2][SCELTA] == f"00001|{INIZIO + 33.0}|scheda"
    assert dopo[-1][SCELTA] == f"00001|{INIZIO + 33.0}|scheda"


@pytest.mark.parametrize(("nome", "eventi"), [
    # lettura nello stesso decimo di un'altra velocità: la VMC non è a 1, il tasto è una scelta
    ("lettura di un'altra velocità", [*PRIMA, ("tasto", 33.0, 1), ("lettura", 33.0, 3), ("tasto", 35.0, 1)]),
    # più di 8 secondi dalla lettura della Velocità 1
    ("oltre 8 secondi", [*PRIMA, ("tasto", 33.0, 1), ("lettura", 33.0, 1), ("tasto", 41.1, 1)]),
    # ultima scelta un tasto di un'altra velocità, con la Velocità 1 letta nello stesso decimo: il tasto 3 di nuovo è
    # una scelta (la VMC non è letta a 3)
    ("tasto di un'altra velocità", [*PRIMA, ("tasto", 33.0, 3), ("lettura", 33.0, 1), ("tasto", 35.0, 3)]),
])
async def test_controllo_tasto_annotato(hass: HomeAssistant, freezer, nome: str, eventi: list[tuple]) -> None:
    _inquinanti(hass)
    dopo = _sequenza(hass, freezer, eventi)
    assert dopo[-1][SCELTA] == f"0000{eventi[-1][2]}|{INIZIO + eventi[-1][1]}|scheda", nome
