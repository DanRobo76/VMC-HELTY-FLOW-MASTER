"""Quattro scelte Q2 (Q4B-1): riavvio degli Inquinanti contato dalla Velocità 0 nuova anche con il tasto di mezzo della
finestra Telecomando premuto poco prima della lettura della Velocità 0 ma eseguito dopo (mandato meno del tempo della
VMC meno 1 secondo prima della lettura; evento ``spia_velocita_0_inquinanti_co2_voc``, variabile
``attesa_nuova_velocita_0``, ramo di Quattro scelte Q1 F3).

Foglio Logiche E6 «UN TASTO DELLA FINESTRA TELECOMANDO PREMUTO DURANTE L'ALLERTA ... VALE COME SCELTA ANCHE SE HOME
ASSISTANT NON L'HA LETTO», «UNA VELOCITA' 0 SCELTA DI NUOVO CON LA VMC GIA' FERMA, PRIMA DEL RIAVVIO, NON CAMBIA NULLA»
(qui la VMC non era già ferma: era passata alla velocità del tasto dopo la lettura), F6 «GLI INQUINANTI LA RIAVVIANO A
VELOCITA' 1 DOPO 8 SECONDI».

Caso del secondo campione a quattro scelte (codice d7242df), finale 0 atteso 1:
``X|CO2|s0|a2|L3.7|card_u|0|24.0|card_u|3|27.9|card_u|0|29.6|card_u|1|37.6``: tasto 0 eseguito a 27,7 s e letto a
28,95 s, tasto 3 a 27,9 s (eseguito a 31,6 s, mai letto), tasto 0 a 29,6 s; il riavvio partiva 8 s dopo la lettura
della Velocità 0 (il tasto 3 era «prima della lettura») e il tasto 1 a 37,6 s trovava la VMC già a 1.

Le prove «rilievo» falliscono sul codice d7242df (riavvio subito) e passano dopo; le prove «controllo» passano su tutti
e due.
"""

from __future__ import annotations

import pytest
from homeassistant.core import HomeAssistant

from .test_q2_d3_velocita_0_alla_rilettura import attesa_al_riavvio


def _attesa(hass: HomeAssistant, freezer, prima: str = "00003|27.9|scheda", tempo: str = "3.7t") -> float:
    """Il caso in piccolo all'evento della Velocità 0 (36,95 s, 8 s dopo la lettura a 28,95 s)."""
    return attesa_al_riavvio(hass, freezer, scelta="00000|29.6|scheda", prima=prima, letture={0: 28.95}, tempo=tempo,
                             adesso=36.95, scadere=None)


@pytest.mark.parametrize(("tempo", "risposta"), [("3.7t", 5.0), ("3.7", 3.7)])
async def test_rilievo_tasto_eseguito_dopo_la_lettura(hass: HomeAssistant, freezer, tempo: str,
                                                     risposta: float) -> None:
    """Tasto 3 mandato 1,05 s prima della lettura con il tempo della VMC di 3,7 s: eseguito dopo; riavvio 8 s dal tasto
    0 più il tempo della VMC (5 s con la «t»)."""
    assert _attesa(hass, freezer, tempo=tempo) == pytest.approx(29.6 + 0.05 + 8 + risposta - 36.95, abs=0.01)


@pytest.mark.parametrize(("nome", "prima", "tempo"), [
    ("tasto eseguito prima della lettura", "00003|25.0|scheda", "3.7t"),
    ("VMC veloce", "00003|27.9|scheda", "0.5"),
    ("tempo non noto", "00003|27.9|scheda", ""),
])
async def test_controllo_riavvio_subito(hass: HomeAssistant, freezer, nome: str, prima: str, tempo: str) -> None:
    assert _attesa(hass, freezer, prima=prima, tempo=tempo) == 0, nome
