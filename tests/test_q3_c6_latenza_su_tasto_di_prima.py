"""Quattro scelte Q3 (C6): il tempo di risposta della VMC misurato sulla lettura della velocità di un tasto della
finestra Telecomando, senza un tempo già noto, ha la «t» (può essere troppo corto) anche quando quel tasto non è più
l'ultima scelta del Registro Comandi e Scelte (un altro tasto premuto dopo, o una copia del Rimando della Scelta).

Foglio Logiche A27 N.B. «UNA VELOCITA' SCELTA DALL'APP AIR GUARD O DAL TELECOMANDO DELLA VMC UGUALE A QUELLA DI UN
TASTO DELLA FINESTRA TELECOMANDO ANCORA IN VIAGGIO ... VA PERSA» (QC13 B): la lettura può essere quella scelta,
arrivata prima del tasto, e il tempo misurato dall'invio del tasto più corto di quello vero.

Caso del terzo campione a quattro scelte (codice e2b5fa7):
``X|UMID|s3|a6|L3.7|card_u|1|44.0|press|1|46.2|card_u|6|46.8|card_u|1|48.3``: tasto 1 a 44,0 s (e la sua copia del
Rimando a 46,0 s), App 1 a 46,2 s, tasto 6 a 46,8 s, Velocità 1 letta a 47,0 s: il tempo diventava 3,0 s senza la «t»
(il tasto 1 non era più l'ultima scelta); alla lettura della Velocità 6 a 51,0 s (arrivo vero del tasto 6) la rilettura
della Velocità 1 a 50,0 s, 3,2 s dopo il tasto, lo faceva sembrare già eseguito (regola S4-2): la lettura diventava una
scelta nuova dall'App, che il Rimando della Scelta rimandava dopo il tasto 1 (finale 6, atteso 1).

Le sequenze passano per il Registro nei due modi (Home Assistant e motore nativo, ``_sequenza``: stessi aiutanti). Le
prove «rilievo» falliscono sul codice e2b5fa7 e passano dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

from homeassistant.core import HomeAssistant

from .test_v10313_registro import IN_VIAGGIO, INIZIO, SCELTA, _sequenza

I = INIZIO
# lettura 3; tasto 1 a 1,0; tasto 6 a 3,8; Velocità 1 (App) letta a 4,0, presa per l'arrivo del tasto 1 (3,0 s)
PRIMA = [("lettura", 0.0, 3), ("tasto", 1.0, 1), ("tasto", 3.8, 6), ("lettura", 4.0, 1)]


def _tempo(testi: dict[str, str]) -> str:
    return testi[IN_VIAGGIO].split("|")[0]


async def test_rilievo_tempo_con_la_t(hass: HomeAssistant, freezer) -> None:
    """Il tempo misurato sul tasto 1, che non è più l'ultima scelta, ha la «t» (su e2b5fa7 «3.0»)."""
    assert _tempo(_sequenza(hass, freezer, PRIMA)[-1]) == "3.0t"


async def test_rilievo_caso_del_campione(hass: HomeAssistant, freezer) -> None:
    """Il caso in piccolo: tasto 1 a 5,3, rilettura della Velocità 1 a 7,0, Velocità 6 letta a 8,0 (arrivo del tasto 6):
    l'ultima scelta resta il tasto 1 (su e2b5fa7 la Velocità 6 diventava una scelta dall'App)."""
    dopo = _sequenza(hass, freezer, [*PRIMA, ("tasto", 5.3, 1), ("lettura", 7.0, 1), ("lettura", 8.0, 6)])
    assert dopo[-1][SCELTA] == f"00001|{I + 5.3}|scheda"


async def test_rilievo_copia_del_rimando(hass: HomeAssistant, freezer) -> None:
    """Con la copia del tasto 1 mandata dal Rimando della Scelta a 3,0 (comando dell'automazione della stessa velocità)
    il tasto 1 resta un tasto: la «t» (su e2b5fa7 «3.0»)."""
    dopo = _sequenza(hass, freezer, [*PRIMA[:2], ("comando", 3.0, 1), *PRIMA[2:]])
    assert _tempo(dopo[-1]) == "3.0t"


async def test_controllo_tasto_ultima_scelta(hass: HomeAssistant, freezer) -> None:
    """Senza il tasto 6 il tasto 1 è l'ultima scelta: la «t», come prima."""
    assert _tempo(_sequenza(hass, freezer, [*PRIMA[:2], PRIMA[3]])[-1]) == "3.0t"


async def test_controllo_tempo_gia_noto(hass: HomeAssistant, freezer) -> None:
    """Con il tempo già noto (comando 0 a 1,0 letto a 4,0) il tempo dopo la lettura del tasto 1 resta senza la «t», come
    prima. Quattro scelte Q9 (Q9A-3): con il tempo già noto la lettura dell'arrivo di un tasto (letta ogni 5 secondi)
    non lo allunga, lo può solo accorciare: resta 3,0; prima 3,5 s, la misura nuova."""
    eventi = [("lettura", 0.0, 3), ("comando", 1.0, 0), ("lettura", 4.0, 0), ("tasto", 5.0, 1), ("tasto", 7.8, 6),
              ("lettura", 8.5, 1)]
    assert _tempo(_sequenza(hass, freezer, eventi)[-1]) == "3.0"


async def test_controllo_comando_dell_automazione(hass: HomeAssistant, freezer) -> None:
    """La lettura spiegata da un comando dell'automazione (non un tasto) misura il tempo senza la «t», come prima."""
    eventi = [("lettura", 0.0, 3), ("comando", 1.0, 1), ("tasto", 3.8, 6), ("lettura", 4.0, 1)]
    assert _tempo(_sequenza(hass, freezer, eventi)[-1]) == "3.0"
