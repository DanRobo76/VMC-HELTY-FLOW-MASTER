"""10.3.14, audit 1:1 della 10.3.13 pubblicata: Registro Comandi e Scelte e Rimando della Scelta.

C2-N3 (basso): il Registro confrontava in virgola mobile il tempo passato dall'invio di una copia di un ciclo di conferma
con il tempo impiegato dalla VMC per l'ultimo comando eseguito (latenza) più 1 secondo: le ore sono di circa 1,8·10⁹
secondi arrotondate al decimo, e per esempio 1797000003.0 − 1797000001.2 dà 1,7999999 < 1,8. Così una copia mandata
ESATTAMENTE da latenza + 1 s non era tolta dal viaggio: restava «in dubbio» per altri latenza + 10 s e una scelta dall'App
Air Guard (o dal telecomando della VMC) di quella velocità fatta in quei secondi non era registrata. Lo stesso alla
scadenza delle copie in dubbio («fino a latenza + 10 s»): al bordo esatto la copia restava in viaggio. Dalla 10.3.14 tutti
i confronti di tempi del Registro e del Rimando della Scelta si fanno al decimo di secondo (le differenze sono arrotondate
al decimo prima del confronto); con le soglie intere (20 s, 8 s, 13 s, 1 s) il risultato non cambia.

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
