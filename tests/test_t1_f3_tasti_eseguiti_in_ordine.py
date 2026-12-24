"""Tre scelte T1 (f3, gruppo G di g1-inq): tasto mai letto seguito da un tasto con la velocità letta, già eseguiti.

Foglio Logiche A27 N.B. «UNA VELOCITA' SCELTA MENTRE UN COMANDO DELL'AUTOMAZIONE E' ANCORA IN VIAGGIO VERSO LA VMC NON
VIENE CANCELLATA: QUANDO IL COMANDO E' ARRIVATO LA SCELTA VIENE RIMANDATA» (QC8 = A); «UNA VELOCITA' SCELTA DALL'APP AIR
GUARD O DAL TELECOMANDO DELLA VMC CONTA DAL MOMENTO IN CUI E' SCELTA».

Caso T|CO2|s0|a2|L3.7|card_u|6|24.0|card_u|1|24.2|press|6|30.7: latenza nota 4,0 s; tasti 6 a 24,0 s e 1 a 24,2 s, la
VMC li esegue a 27,7 e 27,9 s e la lettura resta 1 (il 6 non è mai letto); copia del comando 1 a 30,0 s; Velocità 6
dall'App a 30,7 s, letta a 31,0 s: il Registro la spiegava con il tasto 6 di 7 s prima, ancora «in viaggio», e non la
annotava; la copia riportava la VMC a 1 (atteso 6, rimandata). Correzione (variabile ``spiegata``): con la latenza nota un
comando o tasto in viaggio seguito da uno con la velocità letta prima, mandato da almeno la latenza più 1 secondo, è già
eseguito (la VMC li esegue in ordine) e non spiega la lettura.

Sul codice di cca51da falliscono le prove «rilievo»; passano le prove «controllo».
"""

from __future__ import annotations

import pytest
from homeassistant.core import HomeAssistant

from .test_v10313_registro import IN_VIAGGIO, SCELTA, _scelta, _sequenza

# VMC ferma, comando d'avvio 1 a 18,0 s letto a 22,0 s (latenza 4,0), tasti 6 e 1, copia del comando 1 a 30,0 s
PRIMA = [("lettura", 0.0, 0), ("comando", 18.0, 1), ("lettura", 22.0, 1), ("tasto", 24.0, 6), ("tasto", 24.2, 1),
         ("comando", 30.0, 1)]


@pytest.mark.parametrize(("nome", "eventi", "attesa"), [
    ("App 6 dopo i due tasti", [*PRIMA, ("lettura", 31.0, 6)], "00006"),
    ("App 6 senza la copia", [*PRIMA[:5], ("lettura", 31.0, 6)], "00006"),
    ("App 3 dopo i tasti 3 e 1", [*PRIMA[:3], ("tasto", 24.0, 3), ("tasto", 24.2, 1), ("lettura", 31.0, 3)], "00003"),
])
async def test_rilievo_tasto_superato_non_spiega_la_lettura(hass: HomeAssistant, freezer, nome: str,
                                                           eventi: list[tuple], attesa: str) -> None:
    """La lettura della velocità del primo tasto è una scelta dall'App (su cca51da la spiegava il tasto ancora «in
    viaggio» e l'ultima scelta restava il tasto 1)."""
    dopo = _sequenza(hass, freezer, eventi)
    assert _scelta(dopo[-1][SCELTA]) == (attesa, "lettura"), nome


@pytest.mark.parametrize(("nome", "eventi"), [
    # il tasto 1 mandato da meno della latenza più 1 secondo: può essere ancora in viaggio, lo spiega il tasto 6
    ("tasto 1 ancora in viaggio", [*PRIMA[:5], ("lettura", 27.5, 6)]),
    # latenza non nota: come prima
    ("latenza non nota", [("lettura", 0.0, 1), ("tasto", 24.0, 6), ("tasto", 24.2, 1), ("lettura", 31.0, 6)]),
])
async def test_controllo_tasto_spiega_come_prima(hass: HomeAssistant, freezer, nome: str,
                                                eventi: list[tuple]) -> None:
    dopo = _sequenza(hass, freezer, eventi)
    assert _scelta(dopo[-1][SCELTA]) == ("00001", "scheda"), nome
    assert "|1@" in dopo[-1][IN_VIAGGIO], nome
