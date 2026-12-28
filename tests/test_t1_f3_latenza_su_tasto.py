"""Tre scelte T1 (f3, gruppo E di g1-umid): latenza misurata su un tasto senza una latenza già nota (QC8 = A).

Foglio Logiche A27 N.B. «UNA VELOCITA' SCELTA MENTRE UN COMANDO DELL'AUTOMAZIONE E' ANCORA IN VIAGGIO VERSO LA VMC NON
VIENE CANCELLATA: QUANDO IL COMANDO E' ARRIVATO LA SCELTA VIENE RIMANDATA»; QC8 = A (23-12-2026): la scelta dall'App fatta
con una copia di un comando dell'automazione in viaggio viene sempre rimandata quando la copia arriva.

Caso T|UMID|s3|a6|L3.7|card_u|0|44.0|press|0|46.0|press|1|51.3: latenza non nota (comando dell'Umidità con la VMC già a
3); tasto 0 a 44,0 s; Velocità 0 dall'App a 46,0 s, letta subito: il Registro la prende per l'arrivo del tasto (QC13 B) e
misura la latenza 2,0 s (vera 3,7); copia del comando 0 a 50,0 s con la VMC già a 0; Velocità 1 dall'App a 51,3 s, letta
a 52,0 s; la copia arriva a 53,7 s, letta a 53,95 s: con la latenza 2,0 la regola R3 di ``spiegata`` diceva la copia già
eseguita prima della lettura della Velocità 1 e la lettura della Velocità 0 diventava una scelta nuova (atteso 1,
rimandata). Correzione: la latenza misurata così si scrive con la «t» in fondo (variabile ``latenza_su_tasto``) e la
regola R3 non vale: un comando in dubbio non spiega la lettura solo dopo 8 secondi, come con la latenza non nota; la
«t» si toglie alla misura su un comando dell'automazione.

Sul codice di cca51da falliscono le prove «rilievo»; passano le prove «controllo».
"""

from __future__ import annotations

import pytest
from homeassistant.core import HomeAssistant

from .test_v10313_registro import IN_VIAGGIO, INIZIO, SCELTA, _scelta, _sequenza

# VMC a 3 (latenza non nota), tasto 0, Velocità 0 dall'App letta 2,0 s dopo, copia del comando 0, Velocità 1 dall'App
PRIMA = [("lettura", 0.0, 3), ("comando", 38.0, 3), ("tasto", 44.0, 0), ("lettura", 46.0, 0), ("comando", 50.0, 0),
         ("lettura", 52.0, 1)]


async def test_rilievo_copia_arrivata_dopo_la_scelta(hass: HomeAssistant, freezer) -> None:
    """La latenza misurata sul tasto senza una latenza già nota ha la «t»; la lettura della Velocità 0 all'arrivo della
    copia la spiega la copia: l'ultima scelta resta la Velocità 1 (su
    cca51da diventava «00000|lettura» e la Velocità 1 si perdeva)."""
    dopo = _sequenza(hass, freezer, [*PRIMA, ("lettura", 54.0, 0)])
    assert dopo[3][IN_VIAGGIO] == "2.0t"
    assert dopo[4][IN_VIAGGIO] == f"2.0t|0@{INIZIO + 50.0}"
    assert _scelta(dopo[-1][SCELTA]) == ("00001", "lettura")
    # quattro scelte Q5 (Q5A-7, Foglio A27 N.B. «... PUO' ESSERE PRESA PER L'ARRIVO DI QUEL COMANDO»): la Velocità 1
    # letta fra l'invio della copia (50,0) e la lettura della Velocità 0 (54,0) dice che quella lettura può essere una
    # scelta dall'App uguale alla copia: il tempo non si misura e la «t» resta; prima la misura dava 4,0
    # quattro scelte Q5 (FH): la copia è mandata con la VMC già letta alla sua velocità (Velocità 0 letta a 46,0): il suo
    # arrivo non misura il tempo (come il tempo di risposta del modello) e resta quello misurato sul tasto, con la «t»;
    # prima la misura sulla copia (un comando dell'automazione) dava 4,0 e toglieva la «t»
    assert dopo[-1][IN_VIAGGIO].split("|")[0] == "2.0t"


@pytest.mark.parametrize(("nome", "eventi", "latenza", "attesa"), [
    # latenza misurata su un comando dell'automazione che cambia la velocità: senza la «t». Quattro scelte Q4 (C1): la
    # R3 non vale più per la copia, ultimo comando dell'automazione della Velocità 0 (anche la misura su un comando che
    # cambia la velocità può essere una scelta dall'App uguale al comando letta prima del suo arrivo, come il riavvio di
    # T|CO2|s3|a2|L3.7|press|0|24.0|press|1|35.0|press|3|43.0, QC8 A): la Velocità 0 letta 4,0 s dopo la copia è il suo
    # arrivo e l'ultima scelta resta la Velocità 1 (A27 N.B. «... PUO' RESTARE LA SCELTA O ESSERE RIMANDATA LA SCELTA DI
    # PRIMA», QC11 C); prima la R3 la faceva una scelta («00000»)
    ("latenza da un comando", [("lettura", 0.0, 3), ("comando", 38.0, 0), ("lettura", 40.0, 0), ("comando", 50.0, 0),
                               ("lettura", 52.0, 1), ("lettura", 54.0, 0)], "2.0", ("00001", "lettura")),
    # quattro scelte Q4 (C1): la stessa Velocità 0 letta 8,0 s dopo la copia è una scelta (regola degli 8 secondi)
    ("latenza da un comando, 8 s", [("lettura", 0.0, 3), ("comando", 38.0, 0), ("lettura", 40.0, 0),
                                    ("comando", 50.0, 0), ("lettura", 52.0, 1), ("lettura", 58.0, 0)], "2.0",
     ("00000", "lettura")),
])
async def test_controllo_r3_come_prima(hass: HomeAssistant, freezer, nome: str, eventi: list[tuple],
                                       latenza: str, attesa: tuple[str, str]) -> None:
    dopo = _sequenza(hass, freezer, eventi)
    assert dopo[2][IN_VIAGGIO].split("|")[0] == latenza, nome
    assert _scelta(dopo[-1][SCELTA]) == attesa, nome
