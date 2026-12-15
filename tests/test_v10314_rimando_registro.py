"""10.3.14, audit 1:1 della 10.3.13 pubblicata: Registro Comandi e Scelte e Rimando della Scelta.

C2-N3 (basso): il Registro confrontava in virgola mobile il tempo passato dall'invio di una copia di un ciclo di conferma
con il tempo impiegato dalla VMC per l'ultimo comando eseguito (latenza) più 1 secondo: le ore sono di circa 1,8·10⁹
secondi arrotondate al decimo, e per esempio 1797000003.0 − 1797000001.2 dà 1,7999999 < 1,8. Così una copia mandata
ESATTAMENTE da latenza + 1 s non era tolta dal viaggio: restava «in dubbio» per altri latenza + 10 s e una scelta dall'App
Air Guard (o dal telecomando della VMC) di quella velocità fatta in quei secondi non era registrata. Lo stesso alla
scadenza delle copie in dubbio («fino a latenza + 10 s»): al bordo esatto la copia restava in viaggio. Dalla 10.3.14 tutti
i confronti di tempi del Registro e del Rimando della Scelta si fanno al decimo di secondo (le differenze sono arrotondate
al decimo prima del confronto); con le soglie intere (20 s, 8 s, 13 s, 1 s) il risultato non cambia.

C1-N5 (basso, resto di B1-N5): un comando dell'automazione eseguito dalla VMC ma non ancora letto (l'utente sceglie
un'altra velocità dall'App prima della lettura) restava in viaggio 20 s: se l'utente tornava a quella velocità dall'App
in quei 20 s la scelta non era registrata (Ultima Scelta = la scelta di prima). Dalla 10.3.14, a una velocità letta senza
un comando o un tasto in viaggio con quella velocità, dopo una lettura valida, tutti i comandi e i tasti in viaggio restano
in viaggio in dubbio, solo fino alla latenza più 10 secondi (come le copie dei cicli di conferma dalla 10.3.13); dopo
letture fallite restano 20 s come prima.

Le prove fanno girare il Registro del package passo per passo nei due modi, Home Assistant e nativo (stessi aiutanti dopo
ogni evento: ``tests/test_v10313_registro.py``). Sulla 10.3.13 (1db8d7d, con questo file copiato nella sua cartella
tests) falliscono le prove con «rilievo» nel nome e passano quelle con «controllo».
"""

from __future__ import annotations

import pytest
from homeassistant.core import HomeAssistant

from .test_v10313_registro import IN_VIAGGIO, INIZIO, SCELTA, _scelta, _scelte_lette, _sequenza

# ------------------------------------------------------------------------------------------------ C2-N3
# VMC a 3; comando 1 dell'automazione eseguito in 0,8 s (latenza 0,8); la copia del ciclo di conferma a 1,2 s, eseguita
# senza cambiare la velocità; Velocità 2 dall'App letta ESATTAMENTE 1,8 s dopo la copia (la copia è eseguita e tolta),
# poi di nuovo Velocità 1 dall'App: è una scelta dell'utente
C2_N3_A = [("lettura", 0.0, 3), ("comando", 0.2, 1), ("lettura", 1.0, 1), ("comando", 1.2, 1), ("lettura", 3.0, 2),
           ("lettura", 5.0, 1)]
# altri valori: latenza 1,3 s, copia a 1,9 s, Velocità 4 dall'App 2,3 s dopo la copia, ritorno a 1 dall'App 11,1 s dopo
C2_N3_B = [("lettura", 0.0, 3), ("comando", 0.4, 1), ("lettura", 1.7, 1), ("comando", 1.9, 1), ("lettura", 4.2, 4),
           ("lettura", 13.0, 1)]
# copia in dubbio (Velocità 2 dall'App 0,8 s dopo la copia), poi Velocità 1 dall'App ESATTAMENTE latenza + 10 s dopo la
# copia: la copia in dubbio è scaduta, la Velocità 1 è una scelta
C2_N3_SCADENZA = [("lettura", 0.0, 3), ("comando", 0.2, 1), ("lettura", 1.0, 1), ("comando", 1.2, 1),
                  ("lettura", 2.0, 2), ("lettura", 12.0, 1)]


@pytest.mark.parametrize(("nome", "eventi", "in_viaggio"), [
    ("latenza 0,8", C2_N3_A, "0.8"),
    ("latenza 1,3", C2_N3_B, "1.3"),
])
async def test_rilievo_c2_n3_copia_al_bordo_eseguita(hass: HomeAssistant, freezer, nome: str, eventi: list[tuple],
                                                     in_viaggio: str) -> None:
    """C2-N3: la copia mandata da latenza + 1 s esatti è eseguita (tolta dal viaggio) alla scelta dall'App; il ritorno
    dall'App alla velocità della copia è una scelta dell'utente (sulla 10.3.13: copia «in dubbio», scelta persa)."""
    dopo = _sequenza(hass, freezer, eventi)
    assert dopo[-2][IN_VIAGGIO] == in_viaggio, nome
    assert _scelte_lette(dopo) == [f"0000{eventi[-2][2]}", "00001"], nome
    assert _scelta(dopo[-1][SCELTA]) == ("00001", "lettura"), nome


async def test_rilievo_c2_n3_copia_in_dubbio_scaduta_al_bordo(hass: HomeAssistant, freezer) -> None:
    """C2-N3, scadenza: la copia in dubbio resta in viaggio fino a latenza + 10 s (escluso); la lettura della sua
    velocità a latenza + 10 s esatti è una scelta (sulla 10.3.13: la copia la spiegava ancora)."""
    dopo = _sequenza(hass, freezer, C2_N3_SCADENZA)
    assert dopo[-2][IN_VIAGGIO] == f"0.8|1@{INIZIO + 1.2}@"
    assert _scelte_lette(dopo) == ["00002", "00001"]
    assert dopo[-1][IN_VIAGGIO] == "0.8"


@pytest.mark.parametrize(("nome", "eventi", "attesa", "lette"), [
    # 0,1 s prima del bordo: la copia resta in dubbio e spiega il ritorno a 1 (regola della 10.3.13, invariata)
    ("copia 1,7 s prima", [*C2_N3_A[:4], ("lettura", 2.9, 2), ("lettura", 5.0, 1)], ("00002", "lettura"), ["00002"]),
    # 0,1 s prima della scadenza: la copia in dubbio spiega ancora la lettura della sua velocità
    ("scadenza 10,7 s", [*C2_N3_SCADENZA[:5], ("lettura", 11.9, 1)], ("00002", "lettura"), ["00002"]),
    # 20 s esatti dopo un comando non eseguito: non è più in viaggio, la sua velocità letta è una scelta
    ("20 s esatti", [("lettura", 0.0, 2), ("comando", 1.3, 4), ("lettura", 21.3, 4)], ("00004", "lettura"), ["00004"]),
    ("19,9 s", [("lettura", 0.0, 2), ("comando", 1.3, 4), ("lettura", 21.2, 4)], None, []),
])
async def test_controllo_c2_n3_bordi(hass: HomeAssistant, freezer, nome: str, eventi: list[tuple],
                                     attesa: tuple[str, str] | None, lette: list[str]) -> None:
    """Controlli (anche sulla 10.3.13): un decimo prima dei bordi e le soglie intere restano come prima."""
    dopo = _sequenza(hass, freezer, eventi)
    assert _scelta(dopo[-1][SCELTA]) == attesa, nome
    assert _scelte_lette(dopo) == lette, nome


# ------------------------------------------------------------------------------------------------ C1-N5
# come QRG|1098 (fine del CO2 partito da 0, VMC lenta 3,6 s): comando 1 e copia, poi la Velocità 0 di fine allerta a 34,2 s,
# eseguita a 37,8 s ma prima della lettura l'utente sceglie 2 dall'App (letta a 38,2 s); a 48,2 s torna a 0 dall'App (letta
# a 49,0 s, 14,8 s dopo il comando): è una scelta
C1_N5_QRG_1098 = [("lettura", 0.0, 0), ("comando", 11.2, 1), ("lettura", 15.2, 1), ("comando", 23.2, 1),
                  ("comando", 34.2, 0), ("lettura", 38.2, 2), ("lettura", 49.0, 0)]
# altri valori: latenza 2,5 s; ripristino 4 a fine allerta eseguito, Velocità 2 dall'App letta 3 s dopo, ritorno a 4
# dall'App letto 12,6 s dopo l'invio del comando 4
C1_N5_NUOVA = [("lettura", 0.0, 3), ("comando", 2.0, 1), ("lettura", 4.5, 1), ("comando", 10.0, 4), ("lettura", 13.0, 2),
               ("lettura", 22.6, 4)]


@pytest.mark.parametrize(("nome", "eventi", "lette"), [
    ("QRG|1098", C1_N5_QRG_1098, ["00002", "00000"]),
    ("latenza 2,5", C1_N5_NUOVA, ["00002", "00004"]),
])
async def test_rilievo_c1_n5_comando_eseguito_non_letto(hass: HomeAssistant, freezer, nome: str, eventi: list[tuple],
                                                       lette: list[str]) -> None:
    """C1-N5: il comando eseguito ma non letto prima della scelta dall'App resta in viaggio in dubbio, fino alla latenza
    più 10 s: il ritorno dell'utente alla sua velocità dopo quel tempo è una scelta (sulla 10.3.13: in viaggio 20 s,
    scelta persa)."""
    dopo = _sequenza(hass, freezer, eventi)
    assert _scelte_lette(dopo) == lette, nome
    assert _scelta(dopo[-1][SCELTA]) == (lette[-1], "lettura"), nome


@pytest.mark.parametrize(("nome", "eventi", "attesa", "lette"), [
    # il comando 4 è ancora in viaggio alla scelta dall'App e arriva 2,6 s dopo l'invio: non è una scelta (Foglio A27 N.B.:
    # la scelta 2 resta e il Rimando della Scelta la rimanda)
    ("comando arrivato dopo la scelta", [*C1_N5_NUOVA[:5], ("lettura", 12.6, 4)], ("00002", "lettura"), ["00002"]),
    # ritorno dall'App prima della latenza più 10 s: il comando in dubbio lo spiega ancora (come le copie della 10.3.13)
    ("ritorno entro latenza + 10 s", [*C1_N5_NUOVA[:5], ("lettura", 22.4, 4)], ("00002", "lettura"), ["00002"]),
    # scelta letta dopo letture fallite: i comandi in viaggio restano 20 s (correzione 9d5bed7 della 10.3.13)
    ("dopo letture fallite", [*C1_N5_NUOVA[:4], ("lettura", 11.0, "unavailable"), ("lettura", 13.0, 2),
                              ("lettura", 25.0, 4)], ("00002", "lettura"), ["00002"]),
])
async def test_controllo_c1_n5(hass: HomeAssistant, freezer, nome: str, eventi: list[tuple],
                               attesa: tuple[str, str], lette: list[str]) -> None:
    """Controlli (anche sulla 10.3.13): il comando ancora in viaggio alla scelta la spiega quando arriva."""
    dopo = _sequenza(hass, freezer, eventi)
    assert _scelta(dopo[-1][SCELTA]) == attesa, nome
    assert _scelte_lette(dopo) == lette, nome
