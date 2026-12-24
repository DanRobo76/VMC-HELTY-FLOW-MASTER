"""Tre scelte T2 (r2, gemello C1 con la latenza non nota): un tasto della finestra Telecomando mandato prima di quello
che spiega la lettura e mai letto resta in viaggio in dubbio.

Foglio Logiche A27 N.B. «CONTA L'ULTIMO TASTO PREMUTO»; QC13 (proposta B): con la latenza non nota la lettura della
velocità di un tasto può essere una scelta uguale dall'App letta prima dell'arrivo del tasto.

Caso T|UMID|s3|a6|L3.7|card_u|0|44.0|card_u|1|45.5|press|1|47.1 (Umidità partita in moto a 3, latenza mai misurata):
tasto 0 a 44,0 s, tasto 1 a 45,5 s, Velocità 1 dall'App letta a 47,5 s, arrivo del tasto 0 letto a 48,5 s, arrivo del
tasto 1 a 49,5 s. Alla lettura della Velocità 1 il Registro Comandi e Scelte prendeva la lettura per l'arrivo del tasto 1
e toglieva dal viaggio anche il tasto 0 (mandato prima, quindi «eseguito»): l'arrivo del tasto 0 sembrava una scelta
nuova dall'App e il Rimando della Scelta rimandava la Velocità 0 dopo l'ultimo tasto (atteso 1). Correzione (Registro,
scrittura dei comandi in viaggio alla lettura): con la latenza non nota il tasto mandato prima di quello che spiega la
lettura, con un'altra velocità, mai letto dopo il suo invio, non una copia dell'automazione e mandato da meno di 8
secondi, resta in viaggio in dubbio. Con la latenza nota resta come prima.

Sul codice di 914db38 falliscono le prove «rilievo»; passano le prove «controllo».
"""

from __future__ import annotations

from homeassistant.core import HomeAssistant

from .test_v10313_registro import INIZIO, IN_VIAGGIO, SCELTA, _sequenza

# VMC a 3, comando 3 dell'automazione con la VMC già a 3 (latenza non misurata), tasto 0 a 6,0 s, tasto 1 a 7,5 s,
# conferma del tasto 1 a 8,5 s, Velocità 1 letta a 9,5 s, Velocità 0 letta a 10,5 s, Velocità 1 letta a 11,5 s
EVENTI = [("lettura", 0.0, 3), ("comando", 0.0, 3), ("tasto", 6.0, 0), ("tasto", 7.5, 1), ("comando", 8.5, 1),
          ("lettura", 9.5, 1), ("lettura", 10.5, 0)]


async def test_rilievo_tasto_mai_letto_resta_in_dubbio(hass: HomeAssistant, freezer) -> None:
    """Alla lettura della Velocità 1 il tasto 0 resta in viaggio in dubbio; il suo arrivo non è una scelta (su 914db38
    diventava 00000|lettura)."""
    dopo = _sequenza(hass, freezer, EVENTI)
    assert f"|0@{INIZIO + 6.0}@" in dopo[-2][IN_VIAGGIO]
    assert dopo[-1][SCELTA] == f"00001|{INIZIO + 7.5}|scheda"


async def test_controllo_latenza_nota(hass: HomeAssistant, freezer) -> None:
    """Con la latenza nota (comando letto 1 s dopo l'invio) il tasto mandato prima è eseguito e tolto dal viaggio,
    come prima: la Velocità 0 letta dopo è una scelta."""
    eventi = [("lettura", 0.0, 3), ("comando", 0.0, 2), ("lettura", 1.0, 2), ("tasto", 6.0, 0), ("tasto", 7.5, 1),
              ("lettura", 9.5, 1), ("lettura", 10.5, 0)]
    dopo = _sequenza(hass, freezer, eventi)
    assert f"|0@{INIZIO + 6.0}" not in dopo[-2][IN_VIAGGIO]
    assert dopo[-1][SCELTA] == f"00000|{INIZIO + 10.5}|lettura"


async def test_controllo_tasto_gia_letto(hass: HomeAssistant, freezer) -> None:
    """Il tasto 0 già letto dopo il suo invio è eseguito: tolto dal viaggio come prima."""
    eventi = [("lettura", 0.0, 3), ("comando", 0.0, 3), ("tasto", 6.0, 0), ("lettura", 7.0, 0), ("tasto", 7.5, 1),
              ("lettura", 9.5, 1)]
    dopo = _sequenza(hass, freezer, eventi)
    assert f"|0@{INIZIO + 6.0}" not in dopo[-1][IN_VIAGGIO]
