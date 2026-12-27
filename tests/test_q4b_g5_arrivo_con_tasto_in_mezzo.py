"""Quattro scelte Q4 (G5): la velocità letta di nuovo dopo un comando dell'automazione non è l'arrivo del comando se
la scelta di prima è un tasto della finestra Telecomando mandato dopo il comando, anche non ancora eseguito, o se la
scelta di prima è la lettura della velocità del comando dopo il comando, annotata come scelta (Registro Comandi e
Scelte, variabile ``arrivo_comando_gia_letto``).

Foglio Logiche A27 N.B. «UNA VELOCITA' SCELTA DALL'APP AIR GUARD O DAL TELECOMANDO DELLA VMC UGUALE A QUELLA DI UN
COMANDO DELL'AUTOMAZIONE MANDATO PRIMA DI UN'ALTRA SCELTA DALL'APP PUO' ESSERE PRESA PER L'ARRIVO DI QUEL COMANDO»
(QC11 = C, deciso il 24-12-2026: solo con un'altra scelta dall'App in mezzo, senza tasti); A27 N.B. «UNA VELOCITA'
SCELTA DALL'APP ... CONTA DAL MOMENTO IN CUI E' SCELTA».

Casi (codice 079dff6, Umidità partita in moto a Velocità 3, avvio Notturna, tempo della VMC 3,7 s, copia della memoria
Velocità 0 a 50,0 s):
- ``X|UMID|s3|a6|L3.7|press|0|44.0|card_u|1|50.7|press|1|51.0|card_u|6|52.2|press|0|56.0`` (e 8 gemelli del giro Q3):
  tasto 1 a 50,7, App 1 letta a 51,0, tasto 6 a 52,2 (scelta di prima), copia letta a 53,95, tasto 1 letto a 55,0, App
  0 letta a 56,0 (6,0 s dopo la copia): la Velocità 0 era presa per un secondo arrivo della copia e il Rimando della
  Scelta rimandava la Velocità 1 (finale 1, atteso 0);
- ``X|UMID|s3|a6|L3.7|press|0|44.0|card_u|3|50.7|press|3|51.3|card_u|3|51.8|press|0|56.0`` (gemello, 12 casi): la
  copia tolta dal viaggio dalla lettura del tasto 3 mandato dopo di lei, la sua lettura a 53,95 annotata come scelta
  (scelta di prima), lettura 3 a 55,0, App 0 a 56,0: lo stesso (finale 3, atteso 0).

Le sequenze passano per il Registro nei due modi (Home Assistant e motore nativo, ``_sequenza``). Le prove «rilievo»
falliscono sul codice 079dff6 e passano dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

from homeassistant.core import HomeAssistant

from .test_v10313_registro import INIZIO, SCELTA, _sequenza

I = INIZIO
# VMC letta a 0; copia della memoria Velocità 0 a 1,0 (VMC già a 0, come la copia delle 50,0 s)
PRIMA = [("lettura", 0.0, 0), ("comando", 1.0, 0)]


async def test_rilievo_tasto_di_prima_non_ancora_eseguito(hass: HomeAssistant, freezer) -> None:
    """Il primo caso in piccolo (ore meno 49 s): la Velocità 0 letta a 7,0 è una scelta."""
    eventi = [*PRIMA, ("tasto", 1.7, 1), ("lettura", 2.0, 1), ("tasto", 3.2, 6), ("lettura", 4.95, 0),
              ("lettura", 6.0, 1), ("lettura", 7.0, 0)]
    assert _sequenza(hass, freezer, eventi)[-1][SCELTA] == f"00000|{I + 7.0}|lettura"


async def test_rilievo_lettura_annotata_come_scelta(hass: HomeAssistant, freezer) -> None:
    """Il gemello in piccolo (ore meno 49 s; Velocità 0 già scelta, così la copia ripete l'ultima scelta: decisione 0):
    tasti 3 a 1,8 e 2,8, la lettura della Velocità 0 a 4,95 è già una scelta (scelta di prima a 6,0), la Velocità 0
    letta a 7,0 pure (079dff6: secondo arrivo della copia, resta la Velocità 3)."""
    eventi = [("lettura", -6.0, 3), *PRIMA, ("tasto", 1.8, 3), ("tasto", 2.8, 3), ("lettura", 3.0, 3), ("lettura", 4.95, 0),
              ("lettura", 6.0, 3), ("lettura", 7.0, 0)]
    assert _sequenza(hass, freezer, eventi)[-1][SCELTA] == f"00000|{I + 7.0}|lettura"


async def test_controllo_scelta_di_prima_dall_app(hass: HomeAssistant, freezer) -> None:
    """Senza tasti in mezzo (comando 1 letto a 2,0, App 3 letta a 5,0) la Velocità 1 letta di nuovo a 6,0 è l'arrivo
    del comando (QC11), come prima."""
    eventi = [("lettura", 0.0, 0), ("comando", 1.0, 1), ("lettura", 1.5, 1), ("lettura", 3.0, 0),
              ("lettura", 5.0, 3), ("lettura", 6.0, 1)]
    assert _sequenza(hass, freezer, eventi)[-1][SCELTA] == f"00003|{I + 5.0}|lettura"
