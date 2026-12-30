"""Quattro scelte Q7 (Q8A-2, giro Q8a): Registro Comandi e Scelte, variabile «spiegata», regola Q6A-5 anche con l'altra
velocità letta prima della latenza: con la latenza nota (senza la «t») un tasto della finestra Telecomando in dubbio non
spiega la lettura della sua velocità arrivata nello stesso decimo della lettura di un'altra velocità arrivata dopo
l'invio e annotata come l'ultima scelta.

Caso: ``X|CO2|s0|a2|L1.6|card_u|1|18.5|press|0|24.0|card_u|0|32.4|press|3|33.7`` (e lo stesso con L1.55). Latenza 2,0 s
misurata sull'avvio (vera 1,6: la misura comprende l'attesa della lettura), tasto 0 a 32,4 con la VMC già a 0,
Velocità 3 dall'App letta a 945,0 (1,6 s dopo l'invio: meno della latenza) e Velocità 0 letta nello stesso decimo
(l'arrivo del tasto). Prima la Velocità 0 era l'arrivo del tasto e la Velocità 3 si rimandava solo 8 s dopo il riavvio
mai letto: con la VMC lenta arrivava dopo la fine dell'allerta (finale 3 con la Velocità 0 al rientro, atteso 0, o 3 prima
del rientro). Come arrivo del tasto la Velocità 3 sarebbe durata meno di 1,15 s e sarebbe persa: 0 vale sempre.
La prova «rilievo» fallisce su 8ab3937 e passa dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

from homeassistant.core import HomeAssistant

from .test_v10313_registro import INIZIO, SCELTA, _sequenza

I = INIZIO

# latenza 2,0 s misurata su un comando dell'automazione, Velocità 0 scelta (letta a 5,0), tasto 0 a 10,0 in dubbio e
# Velocità 0 riletta a 11,0 (come la lettura ogni secondo dopo il riavvio nel caso: la velocità letta dopo è una scelta
# fatta dopo il tasto, tasto_non_eseguito non la ferma)
PRIMA = [("lettura", 0.0, 1), ("comando", 1.0, 2), ("lettura", 3.0, 2), ("lettura", 5.0, 0), ("tasto", 10.0, 0),
         ("lettura", 11.0, 0)]


async def test_rilievo_scelta_letta_prima_della_latenza(hass: HomeAssistant, freezer) -> None:
    """Velocità 3 letta 1,5 s dopo il tasto (meno della latenza di 2,0 s) e Velocità 0 nello stesso decimo: la
    Velocità 0 è una scelta (8ab3937: resta «00003 ... lettura», la Velocità 0 presa per l'arrivo del tasto)."""
    dopo = _sequenza(hass, freezer, [*PRIMA, ("lettura", 11.5, 3), ("lettura", 11.54, 0)])
    assert dopo[-1][SCELTA] == f"00000|{I + 11.5}|lettura"


async def test_lettura_mezzo_secondo_dopo(hass: HomeAssistant, freezer) -> None:
    """Quattro scelte Q9 (Q9B-2): la Velocità 0 letta 0,5 s dopo la Velocità 3 (non nello stesso decimo), letta una volta
    fuori dalle letture ravvicinate: come arrivo del tasto la Velocità 3 sarebbe persa, la Velocità 0 è una scelta.
    PRIMA era l'arrivo del tasto e l'ultima scelta restava la Velocità 3 (prova «controllo» del giro Q8a)."""
    dopo = _sequenza(hass, freezer, [*PRIMA, ("lettura", 11.3, 3), ("lettura", 11.8, 0)])
    assert dopo[-1][SCELTA] == f"00000|{I + 11.8}|lettura"


async def test_controllo_altra_velocita_arrivo_di_un_comando(hass: HomeAssistant, freezer) -> None:
    """L'altra velocità letta nello stesso decimo è l'arrivo del comando 1 mandato prima del tasto (non una scelta): la
    Velocità 0 è l'arrivo del tasto 0 e l'ultima scelta resta il tasto 3 mandato dopo, come prima."""
    dopo = _sequenza(hass, freezer, [*PRIMA[:4], ("comando", 9.6, 1), ("tasto", 10.0, 0), ("tasto", 11.0, 3),
                                     ("lettura", 11.5, 1), ("lettura", 11.54, 0)])
    assert dopo[-1][SCELTA] == f"00003|{I + 11.0}|scheda"
