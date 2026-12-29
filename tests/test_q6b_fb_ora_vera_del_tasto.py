"""Quattro scelte Q6 (FB, FT): il Registro Comandi e Scelte confronta le letture con l'ora vera del tasto della
finestra Telecomando che è l'ultima scelta (``last_changed`` dell'Ultima Scelta di Velocità dell'Utente, scritta
nell'istante del tasto, al centesimo), non con la sua ora arrotondata al decimo.

Foglio Logiche A27 N.B.: «CONTA L'ULTIMO TASTO PREMUTO», «UNA VELOCITA' SCELTA ... CONTA PER LA FASE IN CUI E' SCELTA»
(conta dal momento in cui è scelta: il Registro deve sapere se la rilettura è prima o dopo il tasto vero). Decisione
del coordinatore sul giro Q5b (FB, proposta C): l'ora vera dell'evento del tasto al posto di «ora» arrotondata.

FB (``tasto_non_eseguito``, ``riportata_dopo``): la rilettura della velocità di prima nello stesso istante del tasto o
0,05 secondi dopo non è dopo il tasto, quella da 0,1 secondi in su lo è. Caso:
``T4|UMID|s0|a6|L3.7|card_u|1|44.0|press|0|44.6|press|0|47.7|press|1|48.3`` (il tasto delle 44,0 annotato a 955,0 e
riletto a 955,05 sembrava scelto 0,05 secondi prima della rilettura: la Velocità 0 dall'App letta dopo era una scelta
fatta dopo il tasto).

FT (``spiegata``, regola S4-3 del gruppo G): il tasto che è l'ultima scelta, con la velocità letta per ultima, è già
eseguito solo se mandato da almeno la latenza contando dalla sua ora vera all'ora vera della lettura (decisione Q1 F2:
«mandato da esattamente la latenza non è ancora eseguito»). Caso:
``T4|UMID|s0|a6|L3.7|card_u|1|44.0|card_u|3|50.3|card_u|0|54.5|card_u|3|55.3`` (il tasto 3 delle 55,3, 966,35
annotato 966,3, sembrava mandato 3,7 secondi prima della lettura delle 58,95: 3,65 secondi veri).

Il Registro gira nei due modi (Home Assistant e motore nativo) con gli aiutanti scritti negli stati all'ora della loro
scrittura (``registro_ore_q6b``). Le prove «rilievo» falliscono sul codice fa35a8f e passano dopo; le prove
«controllo» passano su tutti e due.
"""

from __future__ import annotations

from homeassistant.core import HomeAssistant

from .registro_ore_q6b import sequenza_ore
from .test_v10313_registro import INIZIO, SCELTA

# latenza nota 3,7 secondi (comando 2 mandato a 1,0 e letto a 4,7), VMC a Velocità 2
LATENZA_37 = [("lettura", 0.0, 1), ("comando", 1.0, 2), ("lettura", 4.7, 2)]


def _ultima(dopo: list[dict[str, str]]) -> str:
    c, o, f = dopo[-1][SCELTA].split("|")
    return f"{c}|{round(float(o) - INIZIO, 2)}|{f}"


# ------------------------------------------------------------------------------------------------ FB
async def test_rilievo_fb_rilettura_0_05_dopo_il_tasto(hass: HomeAssistant, freezer) -> None:
    """Tasto 3 a 10,0 s, rilettura della Velocità 2 a 10,05 s (stesso istante del tasto), Velocità 0 letta a 11,0 s,
    tasto ancora in viaggio da meno della latenza: la Velocità 0 è stata scelta prima del tasto, che resta l'ultima
    scelta (base: la rilettura sembrava dopo il tasto e la Velocità 0 diventava l'ultima scelta, «00000|11.0»)."""
    dopo, _ = sequenza_ore(hass, freezer, LATENZA_37 + [("tasto", 10.0, 3), ("lettura", 10.05, 2),
                                                        ("lettura", 11.0, 0)])
    assert _ultima(dopo) == "00003|10.0|scheda"


async def test_controllo_fb_rilettura_0_1_dopo_il_tasto(hass: HomeAssistant, freezer) -> None:
    """Rilettura a 10,15 s (0,15 secondi dopo il tasto vero): è dopo il tasto e la Velocità 0 letta dopo è una scelta
    (come prima)."""
    dopo, _ = sequenza_ore(hass, freezer, LATENZA_37 + [("tasto", 10.0, 3), ("lettura", 10.15, 2),
                                                        ("lettura", 11.0, 0)])
    assert _ultima(dopo) == "00000|11.0|lettura"


async def test_controllo_fb_tasto_a_x_9(hass: HomeAssistant, freezer) -> None:
    """Tasto vero a 9,96 s (annotato a 10,0), rilettura a 10,05 s: 0,09 secondi dopo il tasto vero, è dopo il tasto
    (come prima)."""
    dopo, _ = sequenza_ore(hass, freezer, LATENZA_37 + [("tasto", 9.96, 3), ("lettura", 10.05, 2),
                                                        ("lettura", 11.0, 0)])
    assert _ultima(dopo) == "00000|11.0|lettura"


async def test_controllo_fb_senza_rilettura(hass: HomeAssistant, freezer) -> None:
    """Senza rilettura dopo il tasto la Velocità 0 letta con il tasto in viaggio è scelta prima del tasto (come
    prima)."""
    dopo, _ = sequenza_ore(hass, freezer, LATENZA_37 + [("tasto", 10.0, 3), ("lettura", 11.0, 0)])
    assert _ultima(dopo) == "00003|10.0|scheda"


# ------------------------------------------------------------------------------------------------ FT
async def test_rilievo_ft_tasto_mandato_3_65_secondi_veri_prima(hass: HomeAssistant, freezer) -> None:
    """VMC a Velocità 2, tasto 0 a 9,2 s, tasto 2 (la velocità letta prima) vero a 10,04 s (annotato a 10,0), Velocità
    0 letta a 13,69 s (13,7 al decimo): il tasto 2 è mandato da 3,65 secondi veri, meno della latenza di 3,7, non è
    ancora eseguito e la lettura è l'arrivo del tasto 0 (regola S4-3); il tasto 2 resta l'ultima scelta (base: 3,7
    secondi al decimo, i due tasti erano eseguiti e la Velocità 0 una scelta dall'App, «00000|13.7|lettura»)."""
    dopo, registro = sequenza_ore(hass, freezer, LATENZA_37 + [("tasto", 9.2, 0), ("tasto", 10.04, 2),
                                                               ("lettura", 13.69, 0)])
    assert _ultima(dopo) == "00002|10.0|scheda"
    assert registro.variabili["spiegata"] == 0


async def test_controllo_ft_tasto_mandato_3_73_secondi_veri_prima(hass: HomeAssistant, freezer) -> None:
    """Tasto 2 vero a 9,96 s (annotato a 10,0): mandato da 3,73 secondi veri, i due tasti sono eseguiti e la Velocità 0
    letta è una scelta dall'App (come prima)."""
    dopo, registro = sequenza_ore(hass, freezer, LATENZA_37 + [("tasto", 9.2, 0), ("tasto", 9.96, 2),
                                                               ("lettura", 13.69, 0)])
    assert _ultima(dopo) == "00000|13.7|lettura"
    assert registro.variabili["spiegata"] == -1
