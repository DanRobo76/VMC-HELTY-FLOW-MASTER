"""Quattro scelte Q6a (Q6A-5, ALTRO 1 e W-5): Registro Comandi e Scelte, variabile «spiegata», con la latenza nota (senza
la «t»): un tasto della finestra Telecomando in dubbio non spiega la lettura della sua velocità arrivata nello stesso
decimo della lettura di un'altra velocità arrivata più della latenza dopo l'invio e annotata come l'ultima scelta (non
l'arrivo di un comando in viaggio), anche prima della latenza più 1 s.

Caso: ``T4|CO2|s0|a2|L0.5|press|0|24.0|card_u|0|32.4|press|3|33.6|press|0|34.0``. Latenza 1,0 s (misurata sull'avvio),
Velocità 0 dall'App a 24,0, tasto 0 a 32,4 con la VMC già a 0 (in dubbio), Velocità 3 dall'App letta a 945,0 e
Velocità 0 dall'App letta a 945,0 (1,5 s dopo l'invio: meno della latenza più 1 s, W-5). Prima la lettura della
Velocità 0 era l'arrivo del tasto e il Rimando della Scelta rimandava la Velocità 3 (finale 3, atteso 0). Come arrivo del
tasto la Velocità 3 sarebbe durata meno di 1,15 s e sarebbe persa: il gemello con le stesse letture
``X|CO2|s0|a2|L1.6|press|1|18.5|press|0|24.0|card_u|0|32.4|press|3|33.7`` ammette 0 e 3, quindi 0 vale sempre.
La prova «rilievo» fallisce su fa35a8f (e su 7100789) e passa dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

from homeassistant.core import HomeAssistant

from .test_v10313_registro import INIZIO, SCELTA, _sequenza

I = INIZIO
# latenza 1,0 s misurata su un comando dell'automazione, Velocità 0 scelta (letta a 4,0), tasto 0 a 10,0 in dubbio
PRIMA = [("lettura", 0.0, 1), ("comando", 1.0, 2), ("lettura", 2.0, 2), ("lettura", 4.0, 0), ("tasto", 10.0, 0)]


async def test_rilievo_lettura_nello_stesso_decimo_dell_altra_velocita(hass: HomeAssistant, freezer) -> None:
    """Velocità 3 letta 1,5 s dopo il tasto e Velocità 0 letta nello stesso decimo: la Velocità 0 è una scelta
    (fa35a8f: resta «00003 ... lettura», la Velocità 0 presa per l'arrivo del tasto)."""
    dopo = _sequenza(hass, freezer, [*PRIMA, ("lettura", 11.5, 3), ("lettura", 11.54, 0)])
    assert dopo[-1][SCELTA] == f"00000|{I + 11.5}|lettura"


async def test_controllo_altra_velocita_letta_alla_latenza(hass: HomeAssistant, freezer) -> None:
    """L'altra velocità letta esattamente alla latenza dopo l'invio (al decimo) e la Velocità 0 nello stesso decimo.
    Quattro scelte Q7 (Q8A-2): anche prima della latenza la Velocità 0 è una scelta (come arrivo del tasto la Velocità 3
    sarebbe persa); il bordo W-5 (RZD|1866) resta per l'ultimo comando dell'automazione della sua velocità
    (test_v10314_registro_tasti.py). Prima «00003 ... lettura»: la Velocità 0 era l'arrivo del tasto."""
    dopo = _sequenza(hass, freezer, [*PRIMA, ("lettura", 11.0, 3), ("lettura", 11.04, 0)])
    assert dopo[-1][SCELTA] == f"00000|{I + 11.0}|lettura"


async def test_lettura_mezzo_secondo_dopo(hass: HomeAssistant, freezer) -> None:
    """Quattro scelte Q9 (Q9B-2): la Velocità 0 letta 0,5 s dopo l'altra velocità (non nello stesso decimo) e prima della
    latenza più 1 s, con la Velocità 3 letta una volta fuori dalle letture ravvicinate: come arrivo del tasto la
    Velocità 3 sarebbe persa, la Velocità 0 è una scelta. PRIMA era l'arrivo del tasto e l'ultima scelta restava la
    Velocità 3 (prova «controllo» del giro Q6a)."""
    dopo = _sequenza(hass, freezer, [*PRIMA, ("lettura", 11.2, 3), ("lettura", 11.7, 0)])
    assert dopo[-1][SCELTA] == f"00000|{I + 11.7}|lettura"


async def test_controllo_altra_velocita_arrivo_di_un_comando(hass: HomeAssistant, freezer) -> None:
    """L'altra velocità letta nello stesso decimo è l'arrivo del comando 1 mandato prima del tasto (non una scelta): la
    Velocità 0 è l'arrivo del tasto 0 e l'ultima scelta resta il tasto 3 mandato dopo, come prima (gemello
    X|CO2|s0|a2|L1.6|press|1|18.5|press|0|24.0|card_u|0|32.4|card_u|3|33.7, atteso 3)."""
    dopo = _sequenza(hass, freezer, [*PRIMA[:4], ("comando", 9.6, 1), ("tasto", 10.0, 0), ("tasto", 11.3, 3),
                                     ("lettura", 11.5, 1), ("lettura", 11.54, 0)])
    assert dopo[-1][SCELTA] == f"00003|{I + 11.3}|scheda"
