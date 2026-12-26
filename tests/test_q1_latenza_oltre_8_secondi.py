"""Quattro scelte Q1 (F5): il tempo di risposta della VMC (primo campo dei comandi in viaggio) si misura solo con
l'arrivo letto entro 8 secondi dall'invio; una lettura più tarda non lo cambia (Registro Comandi e Scelte, valore dei
comandi in viaggio dopo una lettura).

Foglio Logiche, Rimando della Scelta: «UNA VMC LENTA PUO' METTERCI CIRCA 6 SECONDI», e il Rimando dopo 8 secondi
considera il comando arrivato; il modello della Classe T misura lo stesso tempo solo con l'arrivo entro 8 s
(``modello_c._latenza_ha``). Una lettura più tarda è una lettura in ritardo (Home Assistant legge la VMC ogni 5 secondi
fuori dalle letture ravvicinate) o l'arrivo di un tasto mandato dopo.

Caso del primo campione a quattro scelte (codice 97403c4):
``X|CO2|s3|a2|L0.5|card_u|3|24.0|press|1|28.4|card_u|3|28.7|press|3|36.7``: tasto 3 a 24,0 s con la VMC già a 3, App 1
letta a 28,95 s, tasto 3 a 28,8 s, Velocità 3 letta solo a 33,95 s: il Registro misurava 10 s dal primo tasto 3; la
Velocità 1 del Rimando della Scelta letta 1 s dopo il suo invio sembrava una scelta («troppo presto»), il tasto 3
restava in viaggio e la Velocità 3 dall'App a 36,7 s si perdeva (finale 1, atteso 3).

Le prove «rilievo» falliscono sul codice 97403c4 e passano dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

from homeassistant.core import HomeAssistant

from .test_v10313_registro import IN_VIAGGIO, _sequenza


def _tempo(dopo: list[dict[str, str]]) -> str:
    return dopo[-1][IN_VIAGGIO].split("|")[0]


async def test_rilievo_comando_letto_dopo_8_5_secondi(hass: HomeAssistant, freezer) -> None:
    """Comando 1 a 1,0 letto a 9,5: il tempo resta non noto (su 97403c4 «8.5»)."""
    assert _tempo(_sequenza(hass, freezer, [("lettura", 0.0, 3), ("comando", 1.0, 1), ("lettura", 9.5, 1)])) == ""


async def test_rilievo_resta_il_tempo_di_prima(hass: HomeAssistant, freezer) -> None:
    """Con il tempo già noto (1 s) un arrivo letto 10 s dopo l'invio lo lascia com'era (su 97403c4 «10.0»)."""
    eventi = [("lettura", 0.0, 3), ("comando", 1.0, 1), ("lettura", 2.0, 1), ("comando", 3.0, 6),
              ("lettura", 13.0, 6)]
    assert _tempo(_sequenza(hass, freezer, eventi)) == "1.0"


async def test_controllo_entro_8_secondi(hass: HomeAssistant, freezer) -> None:
    """Letto 7,5 s dopo l'invio: il tempo è 7,5 s, come prima."""
    assert _tempo(_sequenza(hass, freezer, [("lettura", 0.0, 3), ("comando", 1.0, 1), ("lettura", 8.5, 1)])) == "7.5"


async def test_controllo_8_secondi(hass: HomeAssistant, freezer) -> None:
    """Letto 8,0 s dopo l'invio: il tempo è 8 s, come prima."""
    assert _tempo(_sequenza(hass, freezer, [("lettura", 0.0, 3), ("comando", 1.0, 1), ("lettura", 9.0, 1)])) == "8.0"
