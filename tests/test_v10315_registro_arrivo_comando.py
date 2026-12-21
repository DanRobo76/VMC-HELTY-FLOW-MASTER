"""10.3.15, giro 9 (g9-c1, Classe C del controllo completo): G1b «App, App» con la VMC lenta.

Foglio Logiche A27 N.B. «UNA VELOCITA' SCELTA MENTRE UN COMANDO DELL'AUTOMAZIONE E' ANCORA IN VIAGGIO ... NON VIENE
CANCELLATA: QUANDO IL COMANDO E' ARRIVATO LA SCELTA VIENE RIMANDATA», «VA PERSA ... SE E' ... LA VELOCITA' DI UN COMANDO
DELL'AUTOMAZIONE ANCORA IN VIAGGIO» (decisione 3).

Caso (es. C|DELTA|s0|a2|L3.7|press|1|14.5|press|3|15.1): comando 1 del Δ Temp. a 14,0 s verso una VMC lenta (3,7 s);
Velocità 1 dall'App a 14,5 s, letta a 15,0 s: con la latenza non ancora nota il Registro Comandi e Scelte la prende per
l'esecuzione del comando (latenza 1,0 s); Velocità 3 dall'App a 15,1 s, letta a 16,0 s (Ultima Scelta, il Rimando
aspetta il comando 1); il comando 1 arriva a 17,7 s e la lettura della Velocità 1 a 18,0 s diventava una scelta nuova:
il Rimando ripartiva con la Velocità 1 e la Velocità 3 si perdeva (a fine allerta la VMC tornava a Velocità 0).
Correzione (Registro, variabile ``arrivo_comando_gia_letto``): una velocità letta di nuovo entro 6 secondi dal comando
dell'automazione con quella velocità, già letta dopo il comando e prima di un'altra scelta annotata dopo quella lettura
(con il comando nella finestra del Rimando, 13 secondi), è l'arrivo del comando ancora in viaggio, non una scelta.

Su f89cd5b (base del giro 9) falliscono le prove con «rilievo» nel nome; passano quelle con «controllo».
"""

from __future__ import annotations

import pytest
from homeassistant.core import HomeAssistant

from .test_v10312_rimando import _registro
from .test_v10313_registro import B1_N5, SCELTA, _scelta, _scelte_lette, _sequenza

# VMC ferma; comando 1 dell'allerta a 14,0 s; App 1 letta a 15,0 s; App 3 letta a 16,0 s; arrivo del comando a 18,0 s
G1B = [("lettura", 0.0, 0), ("comando", 14.0, 1), ("lettura", 15.0, 1), ("lettura", 16.0, 3), ("lettura", 18.0, 1)]


async def test_rilievo_variabile_nel_registro() -> None:
    """La regola è in un posto solo: la variabile ``arrivo_comando_gia_letto`` del Registro Comandi e Scelte."""
    assert "arrivo_comando_gia_letto" in _registro()["variables"]


@pytest.mark.parametrize(("nome", "eventi", "attesa"), [
    ("App 3", G1B, ("00003", "lettura")),
    ("App 6 letta dopo 2 s", [*G1B[:3], ("lettura", 17.0, 6), ("lettura", 18.0, 1)], ("00006", "lettura")),
    ("App 0 con la VMC in moto", [("lettura", 0.0, 3), ("comando", 14.0, 1), ("lettura", 15.0, 1),
                                  ("lettura", 16.0, 0), ("lettura", 18.0, 1)], ("00000", "lettura")),
])
async def test_rilievo_arrivo_del_comando_gia_letto(hass: HomeAssistant, freezer, nome: str, eventi: list[tuple],
                                                   attesa: tuple[str, str]) -> None:
    """La lettura della velocità del comando dopo l'altra scelta è l'arrivo del comando: l'Ultima Scelta resta l'altra
    (su f89cd5b diventava una scelta nuova e l'altra si perdeva)."""
    dopo = _sequenza(hass, freezer, eventi)
    assert _scelta(dopo[-1][SCELTA]) == attesa, nome
    assert "00001" not in _scelte_lette(dopo), nome


@pytest.mark.parametrize(("nome", "eventi", "attesa"), [
    # B1-N5 della 10.3.13: Velocità 1 dall'App 11 s dopo il comando 1 già letto: è una scelta (oltre i 6 secondi)
    ("B1-N5", B1_N5, ("00001", "lettura")),
    # oltre i 6 secondi dal comando: scelta come prima
    ("dopo 6 s", [*G1B[:4], ("lettura", 20.5, 1)], ("00001", "lettura")),
    # comando mai letto prima dell'altra scelta: lo spiega il comando in viaggio (regola di sempre), niente scelta
    ("comando non ancora letto", [("lettura", 0.0, 0), ("comando", 14.0, 1), ("lettura", 16.0, 3),
                                  ("lettura", 18.0, 1)], ("00003", "lettura")),
])
async def test_controllo_come_prima(hass: HomeAssistant, freezer, nome: str, eventi: list[tuple],
                                   attesa: tuple[str, str]) -> None:
    dopo = _sequenza(hass, freezer, eventi)
    assert _scelta(dopo[-1][SCELTA]) == attesa, nome
