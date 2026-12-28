"""Quattro scelte Q6a (Q6A-4): Registro Comandi e Scelte, variabile «spiegata», con la latenza non ancora nota: un tasto
della finestra Telecomando con la sua velocità letta nello stesso decimo dell'invio non spiega più la lettura della sua
velocità dopo la lettura di un'altra velocità.

Caso: ``T4|CO2|s3|a2|L0.5|press|0|24.0|card_u|0|25.9|press|3|27.1|press|0|29.0``. Velocità 0 dall'App a 24,0 letta a 26,0,
tasto 0 a 25,9 (annotati tutti e due a 937,0: la lettura non lo esegue, può essere di prima), Velocità 3 dall'App letta a
28,95, Velocità 0 dall'App a 29,0 letta a 33,95 (8 secondi dopo il tasto). Prima il tasto spiegava la lettura fino a
13 secondi (S1-TASTO): la Velocità 0 era presa per il suo arrivo e il Rimando della Scelta rimandava la Velocità 3
(finale 3, atteso 0). La prova «rilievo» fallisce su fa35a8f e passa dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

from homeassistant.core import HomeAssistant

from .test_v10313_registro import INIZIO, SCELTA, _sequenza

I = INIZIO
PRIMA = [("lettura", 0.0, 3), ("tasto", 26.0, 0), ("lettura", 26.04, 0), ("lettura", 29.0, 3)]


async def test_rilievo_lettura_dopo_un_altra_velocita(hass: HomeAssistant, freezer) -> None:
    """La Velocità 0 letta a 34,0 è una scelta (fa35a8f: «00003 ... lettura», presa per l'arrivo del tasto)."""
    dopo = _sequenza(hass, freezer, [*PRIMA, ("lettura", 34.0, 0)])
    assert dopo[-1][SCELTA] == f"00000|{I + 34.0}|lettura"


async def test_controllo_tasto_prima_della_lettura_di_prima(hass: HomeAssistant, freezer) -> None:
    """La Velocità 0 letta prima del tasto (25,0): il tasto resta in viaggio e spiega la lettura delle 34,0 (8 s dopo
    l'invio, l'altra velocità letta prima degli 8 s, S1-TASTO), come prima."""
    dopo = _sequenza(hass, freezer, [("lettura", 0.0, 3), ("lettura", 25.0, 0), ("tasto", 26.0, 0), ("lettura", 29.0, 3),
                                     ("lettura", 34.0, 0)])
    assert dopo[-1][SCELTA] == f"00003|{I + 29.0}|lettura"


async def test_controllo_tasto_senza_lettura_nello_stesso_decimo(hass: HomeAssistant, freezer) -> None:
    """Senza la lettura della Velocità 0 nello stesso decimo del tasto (Velocità 1 dall'App letta a 27,0): come prima, il
    tasto spiega la lettura delle 34,0 e l'ultima scelta resta la Velocità 1."""
    dopo = _sequenza(hass, freezer, [("lettura", 0.0, 3), ("tasto", 26.0, 0), ("lettura", 27.0, 1), ("lettura", 34.0, 0)])
    assert dopo[-1][SCELTA] == f"00001|{I + 27.0}|lettura"
