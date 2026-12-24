"""Tre scelte T1 (f3, gruppo E1 di g1-inq): l'arrivo di un comando dell'automazione non dopo un tasto già eseguito.

Foglio Logiche A27 N.B. «VA PERSA SOLO SE DURA MENO DI UN SECONDO O SE SI SCEGLIE LA VELOCITA' CHE LA VMC HA ANCORA O LA
STESSA VELOCITA' DI UN COMANDO DELL'AUTOMAZIONE ANCORA IN VIAGGIO (ANCHE PARTITO DOPO LA SCELTA, MA PRIMA CHE HOME
ASSISTANT LA LEGGA)»; E6 (QC6 A) «CON LA VMC A UN'ALTRA VELOCITA' O FERMA LA VELOCITA' 1 E' UNA VELOCITA' CAMBIATA».

Caso T|CO2|s0|a2|L0.5|card_u|0|24.0|card_u|6|34.3|press|1|36.8: riavvio degli Inquinanti a Velocità 1 a 33,0 s (letto
33,95), tasto 6 a 34,3 s (letto 35,0), Velocità 1 dall'App a 36,8 s (letta 37,0): la variabile
``arrivo_comando_gia_letto`` (giro 9, «App, App») prendeva la lettura per l'arrivo del riavvio ancora in viaggio, la
scelta non si annotava e il Rimando della Scelta rimandava il tasto 6 (atteso 1). Il tasto, mandato dopo il comando e
già letto dopo il suo invio, è eseguito: la VMC esegue in ordine e il comando non è più in viaggio.

Sul codice di cca51da falliscono le prove «rilievo»; passano le prove «controllo».
"""

from __future__ import annotations

import pytest
from homeassistant.core import HomeAssistant

from .test_v10313_registro import SCELTA, _scelta, _sequenza
from .test_v10315_registro_arrivo_comando import G1B

# comando 1 dell'automazione a 14,0 s (letto 15,0), tasto 6 a 15,3 s (letto 16,0), Velocità 1 dall'App letta a 17,8 s
TASTO_IN_MEZZO = [("lettura", 0.0, 0), ("comando", 14.0, 1), ("lettura", 15.0, 1), ("tasto", 15.3, 6),
                  ("lettura", 16.0, 6), ("lettura", 17.8, 1)]


@pytest.mark.parametrize(("nome", "eventi"), [
    ("tasto 6 eseguito", TASTO_IN_MEZZO),
    ("tasto 0 eseguito", [*TASTO_IN_MEZZO[:3], ("tasto", 15.3, 0), ("lettura", 16.0, 0), ("lettura", 17.8, 1)]),
])
async def test_rilievo_scelta_dopo_un_tasto_eseguito(hass: HomeAssistant, freezer, nome: str,
                                                     eventi: list[tuple]) -> None:
    """La Velocità 1 dall'App dopo il tasto eseguito è una scelta (su cca51da era l'arrivo del comando e restava il
    tasto)."""
    dopo = _sequenza(hass, freezer, eventi)
    assert _scelta(dopo[-1][SCELTA]) == ("00001", "lettura"), nome


@pytest.mark.parametrize(("nome", "eventi", "attesa"), [
    # giro 9 (G1b «App, App»): senza tasti in mezzo resta l'arrivo del comando
    ("App, App", G1B, ("00003", "lettura")),
    # App 6 al posto del tasto 6 (letta a 16,0 s): come «App, App», resta l'arrivo del comando
    ("App 6, App 1", [*TASTO_IN_MEZZO[:3], ("lettura", 16.0, 6), ("lettura", 17.8, 1)], ("00006", "lettura")),
])
async def test_controllo_come_prima(hass: HomeAssistant, freezer, nome: str, eventi: list[tuple],
                                    attesa: tuple[str, str]) -> None:
    dopo = _sequenza(hass, freezer, eventi)
    assert _scelta(dopo[-1][SCELTA]) == attesa, nome
