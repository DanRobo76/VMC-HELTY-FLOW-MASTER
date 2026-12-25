"""Tre scelte T3 (s1, caso T|CO2|s3|a2|L3.7|press|1|24.0|card_u|3|25.6|card_u|0|31.8): con la latenza non nota l'arrivo
di un tasto della finestra Telecomando letto fino a 13 secondi dopo l'invio non è una scelta.

Foglio Logiche A27 N.B. «CONTA L'ULTIMO TASTO PREMUTO»; «HOME ASSISTANT LEGGE LA VELOCITA' DELLA VMC OGNI 5 SECONDI» e
«DOPO OGNI COMANDO DELL'AUTOMAZIONE LA VELOCITA' SI LEGGE OGNI SECONDO PER 7 SECONDI» (dopo un tasto no); «VA PERSA SOLO
SE ... O LA STESSA VELOCITA' DI UN COMANDO DELL'AUTOMAZIONE O DI UN TASTO DELLA FINESTRA TELECOMANDO ANCORA IN VIAGGIO»
(QC13 = B).

Inquinanti partiti in moto a 3 (nessun comando d'avvio: latenza mai misurata), Velocità 1 dall'App a 24,0 s, tasto 3 a
25,6 s, Velocità 1 letta a 26,0 s, tasto 0 a 31,8 s; la VMC (3,7 s) esegue il tasto 3 a 29,3 s, letto a 33,95 s (8,3 s
dopo l'invio), e il tasto 0 a 35,5 s, letto a 38,95 s. Alla lettura della Velocità 3 la variabile «spiegata» del Registro
Comandi e Scelte diceva il tasto 3 già eseguito (8 secondi dall'invio e un'altra velocità letta dopo l'invio, la
Velocità 1 dall'App scelta prima del tasto): la lettura diventava una scelta dall'App dopo il tasto 0 e all'arrivo del
tasto 0 il Rimando della Scelta rimandava la Velocità 3 (atteso 0). Correzione: con la latenza non nota un tasto (non
un comando dell'automazione) spiega la lettura della sua velocità fino a 13 secondi dall'invio (8 per l'arrivo più 5
fra due letture), salvo un'altra velocità letta almeno 8 secondi dopo l'invio.

Sul codice di 91fcca6 falliscono le prove «rilievo»; passano le prove «controllo».
"""

from __future__ import annotations

from homeassistant.core import HomeAssistant

from .test_v10313_registro import INIZIO, SCELTA, _sequenza

I = INIZIO
# lettura 3 a 0,0; tasto 3 a 10,0; Velocità 1 dall'App letta a 10,4; tasto 0 a 16,2; lettura 3 a 18,35 (8,4 s dopo il
# tasto 3: il suo arrivo); lettura 0 a 23,35 (arrivo del tasto 0)
CASO_3 = [("lettura", 0.0, 3), ("tasto", 10.0, 3), ("lettura", 10.4, 1), ("tasto", 16.2, 0), ("lettura", 18.4, 3),
          ("lettura", 23.4, 0)]


async def test_rilievo_arrivo_del_tasto_letto_dopo_8_secondi(hass: HomeAssistant, freezer) -> None:
    """La lettura della Velocità 3 è l'arrivo del tasto 3: l'ultima scelta resta il tasto 0 (su 91fcca6 diventava
    00003|lettura)."""
    dopo = _sequenza(hass, freezer, CASO_3)
    assert dopo[-2][SCELTA] == f"00000|{I + 16.2}|scheda"
    assert dopo[-1][SCELTA] == f"00000|{I + 16.2}|scheda"


async def test_rilievo_fino_a_13_secondi(hass: HomeAssistant, freezer) -> None:
    """Anche letto 12,5 s dopo l'invio (su 91fcca6 una scelta)."""
    eventi = [("lettura", 0.0, 3), ("tasto", 10.0, 3), ("lettura", 10.4, 1), ("tasto", 16.2, 0), ("lettura", 22.5, 3)]
    assert _sequenza(hass, freezer, eventi)[-1][SCELTA] == f"00000|{I + 16.2}|scheda"


async def test_controllo_dopo_13_secondi(hass: HomeAssistant, freezer) -> None:
    """Letta 13 s o più dopo l'invio la velocità del tasto è una scelta, come prima."""
    eventi = [("lettura", 0.0, 3), ("tasto", 10.0, 3), ("lettura", 10.4, 1), ("tasto", 16.2, 0), ("lettura", 23.0, 3)]
    assert _sequenza(hass, freezer, eventi)[-1][SCELTA] == f"00003|{I + 23.0}|lettura"


async def test_controllo_altra_velocita_letta_dopo_8_secondi(hass: HomeAssistant, freezer) -> None:
    """Un'altra velocità letta almeno 8 s dopo l'invio: la VMC aveva già eseguito il tasto e la lettura della sua
    velocità è una scelta, come prima."""
    eventi = [("lettura", 0.0, 3), ("tasto", 10.0, 3), ("lettura", 10.4, 1), ("lettura", 18.2, 6), ("lettura", 20.0, 3)]
    assert _sequenza(hass, freezer, eventi)[-1][SCELTA] == f"00003|{I + 20.0}|lettura"


async def test_controllo_comando_dell_automazione(hass: HomeAssistant, freezer) -> None:
    """Un comando dell'automazione (dopo il quale Home Assistant legge ogni secondo) resta a 8 secondi, come prima."""
    eventi = [("lettura", 0.0, 0), ("comando", 10.0, 3), ("lettura", 10.4, 1), ("lettura", 18.4, 3)]
    assert _sequenza(hass, freezer, eventi)[-1][SCELTA] == f"00003|{I + 18.4}|lettura"


async def test_controllo_latenza_nota(hass: HomeAssistant, freezer) -> None:
    """Con la latenza nota (comando letto 1 s dopo l'invio) il tasto segue le regole di prima: tasto 3 a 10,0 con la
    Velocità 1 letta 4,4 s dopo (latenza 1 s: già eseguito), poi la Velocità 3 letta a 18,35 è una scelta."""
    eventi = [("lettura", 0.0, 3), ("comando", 1.0, 6), ("lettura", 2.0, 6), ("tasto", 10.0, 3), ("lettura", 11.5, 3),
              ("lettura", 14.4, 1), ("lettura", 18.4, 3)]
    assert _sequenza(hass, freezer, eventi)[-1][SCELTA] == f"00003|{I + 18.4}|lettura"
