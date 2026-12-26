"""Quattro scelte Q2 (Q4B-2): con il tempo della VMC misurato su un tasto (la «t», come un tempo non noto) un tasto della
finestra Telecomando in dubbio spiega ancora la lettura della sua velocità arrivata da 8 a 13 secondi dopo l'invio se
l'altra velocità letta dopo l'invio è arrivata meno di 8 secondi dopo (Registro Comandi e Scelte, variabile
``spiegata``, regola S1-TASTO di Tre scelte T3 estesa al tasto in dubbio).

Foglio Logiche A27 N.B. «SE UN TASTO DELLA FINESTRA TELECOMANDO E UNA VELOCITA' SCELTA DALL'APP AIR GUARD O DAL
TELECOMANDO DELLA VMC ARRIVANO A MENO DI 5 SECONDI L'UNO DALL'ALTRA, SENZA CHE HOME ASSISTANT LEGGA LA VELOCITA' FRA I
DUE, HOME ASSISTANT NON PUO' SAPERE QUALE E' STATO SCELTO PER ULTIMO» e «UNA VELOCITA' SCELTA MENTRE UN COMANDO ... E'
ANCORA IN VIAGGIO VERSO LA VMC NON VIENE CANCELLATA»: l'altra velocità letta poco dopo l'invio può essere una scelta
dall'App fatta prima dell'arrivo del tasto, che arriva dopo e non è una scelta nuova.

Caso del secondo campione a quattro scelte (codice d7242df):
``X|CO2|s3|a2|L3.7|card_u|1|24.0|press|1|35.0|card_u|1|40.4|press|0|42.4``: la lettura del tasto 1 arrivato tardi era una
scelta nuova dall'App che cancellava la Velocità 0 dall'App scelta prima (finale 1, atteso 0).

Le prove «rilievo» falliscono sul codice d7242df e passano dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

from homeassistant.core import HomeAssistant

from .test_v10313_registro import INIZIO, SCELTA, _sequenza

I = INIZIO
# lettura 3; tasto 1 a 1,0 letto a 5,0 (tempo della VMC 4 s misurato su un tasto: «4.0t»); tasto 6 a 10,0; Velocità 0
# dall'App letta a 14,5 (almeno il tempo della VMC dopo il tasto: è una scelta, il tasto 6 in viaggio è in dubbio)
PRIMA = [("lettura", 0.0, 3), ("tasto", 1.0, 1), ("lettura", 5.0, 1), ("tasto", 10.0, 6), ("lettura", 14.5, 0)]


async def test_rilievo_tasto_in_dubbio_letto_dopo_8_secondi(hass: HomeAssistant, freezer) -> None:
    """La Velocità 6 letta 9 s dopo il tasto 6: è il suo arrivo, l'ultima scelta resta la Velocità 0 dall'App (su
    d7242df la lettura era una scelta nuova dall'App)."""
    dopo = _sequenza(hass, freezer, [*PRIMA, ("lettura", 19.0, 6)])
    assert dopo[-2][SCELTA] == f"00000|{I + 14.5}|lettura"
    assert dopo[-1][SCELTA] == f"00000|{I + 14.5}|lettura"


async def test_controllo_oltre_13_secondi(hass: HomeAssistant, freezer) -> None:
    """Letta 14 s dopo il tasto: la VMC lo aveva già eseguito, la lettura è una scelta."""
    dopo = _sequenza(hass, freezer, [*PRIMA, ("lettura", 24.0, 6)])
    assert dopo[-1][SCELTA] == f"00006|{I + 24.0}|lettura"


async def test_controllo_altra_velocita_letta_dopo_8_secondi(hass: HomeAssistant, freezer) -> None:
    """L'altra velocità letta 8,5 s dopo il tasto (la VMC lo aveva già eseguito): la lettura del 6 è una scelta."""
    eventi = [("lettura", 0.0, 3), ("tasto", 1.0, 1), ("lettura", 5.0, 1), ("tasto", 10.0, 6), ("lettura", 18.5, 0),
              ("lettura", 20.0, 6)]
    dopo = _sequenza(hass, freezer, eventi)
    assert dopo[-1][SCELTA] == f"00006|{I + 20.0}|lettura"
