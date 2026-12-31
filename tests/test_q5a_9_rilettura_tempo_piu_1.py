"""Quattro scelte Q5a (Q5A-9): la regola S4-2 del Registro Comandi e Scelte (variabile «spiegata») e le sue copie
gemelle «tasto_gia_superato» della rilettura allo scadere (Automazione VMC Master) vogliono la VMC riletta almeno il
tempo noto più 1 secondo dopo il tasto.

Caso: ``T4|CO2|s0|a2|L3.7|press|0|24.0|press|1|34.3|card_u|3|34.4|card_u|0|36.7``. Riavvio a Velocità 1 a 32,0 s,
Velocità 1 dall'App letta a 35,0 presa per il suo arrivo (tempo 3,0 s, vero 3,7), tasto 3 a 34,4, tasto 0 a 36,7,
VMC riletta a Velocità 1 a 38,0 (3,6 s dopo il tasto 3), arrivo del tasto 3 letto a 39,0: prima la rilettura bastava per
dire il tasto 3 già eseguito, la lettura era una scelta nuova dall'App e si rimandava dopo il tasto 0 (finale 3, atteso
0). Il tempo noto può essere troppo corto (Foglio Logiche A27 N.B. «... PUO' ESSERE PRESA PER L'ARRIVO DI QUEL
COMANDO»).
"""

from __future__ import annotations

from homeassistant.core import HomeAssistant

from .test_v10313_registro import INIZIO, SCELTA, _sequenza

I = INIZIO
PRIMA = [("lettura", 0.0, 0), ("comando", 18.0, 1), ("lettura", 22.0, 1), ("lettura", 24.0, 0), ("comando", 32.0, 1),
         ("tasto", 34.4, 3), ("lettura", 35.0, 1), ("tasto", 36.7, 0)]


async def test_rilievo_rilettura_meno_del_tempo_piu_1(hass: HomeAssistant, freezer) -> None:
    """Riletta 3,6 s dopo il tasto (tempo 3,0): la lettura è l'arrivo del tasto, l'ultima scelta resta il tasto 0
    (80543a3: «00003 ... lettura»)."""
    dopo = _sequenza(hass, freezer, [*PRIMA, ("lettura", 38.0, 1), ("lettura", 39.0, 3)])
    assert dopo[-1][SCELTA] == f"00000|{I + 36.7}|scheda"


async def test_controllo_rilettura_oltre_il_tempo_piu_1(hass: HomeAssistant, freezer) -> None:
    """Velocità 1 dall'App letta alle 35,1 (3,1 s dopo il riavvio: presa per il suo arrivo, tempo 3,1), riletta 4,1 s
    dopo il tasto (tempo più 1 secondo superato): il tasto era già eseguito e la lettura delle 39,5 è una scelta nuova
    dall'App (S4-2, come prima). Quattro scelte Q11 (Q11B-1): letta alle 35,0, proprio il tempo noto 4,0 meno 1 secondo
    dopo il riavvio, è troppo presto per il suo arrivo e il tempo resta 4,0; PRIMA la prova la leggeva alle 35,0 (tempo
    3,0)."""
    eventi = [*PRIMA[:6], ("lettura", 35.1, 1), PRIMA[7], ("lettura", 38.5, 1), ("lettura", 39.5, 3)]
    dopo = _sequenza(hass, freezer, eventi)
    assert dopo[-1][SCELTA] == f"00003|{I + 39.5}|lettura"
