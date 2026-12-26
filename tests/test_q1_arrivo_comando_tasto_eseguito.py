"""Quattro scelte Q1 (F1): la velocità letta di nuovo dopo un comando dell'automazione non è l'arrivo del comando se
dopo il comando è stato mandato un tasto della finestra Telecomando già eseguito, come ultima scelta o come scelta di
prima (Registro Comandi e Scelte, variabile ``arrivo_comando_gia_letto``).

Foglio Logiche A27 N.B. «UNA VELOCITA' SCELTA DALL'APP AIR GUARD O DAL TELECOMANDO DELLA VMC UGUALE A QUELLA DI UN
COMANDO DELL'AUTOMAZIONE MANDATO PRIMA DI UN'ALTRA SCELTA DALL'APP PUO' ESSERE PRESA PER L'ARRIVO DI QUEL COMANDO»
(QC11 = C, deciso il 24-12-2026): solo con un'altra scelta dall'App in mezzo. La VMC esegue i comandi nell'ordine in
cui arrivano: un tasto mandato dopo il comando ed eseguito (letto dopo il suo invio, o mandato da almeno il tempo di
risposta della VMC già noto e non misurato su un tasto) dice che il comando è già arrivato.

Casi del primo campione a quattro scelte (codice 97403c4):
- ``X|CO2|s0|a2|L0.5|card_u|0|24.0|card_u|0|33.6|press|3|36.9|press|1|37.1``: riavvio 1 degli Inquinanti a 33,0 s
  (letto a 34,0), tasto 0 a 33,7 (letto a 35,0), App 3 (letta a 37,0), App 1 (letta a 38,0): la Velocità 1 era presa
  per l'arrivo del riavvio e il Rimando della Scelta rimandava il 3 (finale 3, atteso 1);
- ``X|CO2|s0|a2|L0.5|press|0|24.0|card_u|3|33.9|press|3|34.0|press|1|34.5``: riavvio 1 a 32,0 s (letto a 33,0), tasto
  3 annotato a 34,0 e letto nello stesso decimo, App 1 letta a 35,0 (1 s dopo il tasto, tempo della VMC 1 s): lo
  stesso (QC6 A: la Velocità 1 cambiata si perdeva).

Le sequenze passano per il Registro nei due modi (Home Assistant e motore nativo, ``_sequenza``). Le prove «rilievo»
falliscono sul codice 97403c4 e passano dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

from homeassistant.core import HomeAssistant

from .test_v10313_registro import INIZIO, SCELTA, _sequenza

I = INIZIO
# lettura 0; comando 1 a 1,0 letto a 2,0 (tempo della VMC 1 s)
PRIMA = [("lettura", 0.0, 0), ("comando", 1.0, 1)]


async def test_rilievo_scelta_di_prima_tasto_eseguito(hass: HomeAssistant, freezer) -> None:
    """Il primo caso in piccolo: tasto 0 a 1,7 (letto a 3,0), App 3 letta a 5,0, App 1 letta a 6,0: è una scelta."""
    eventi = [*PRIMA, ("tasto", 1.7, 0), ("lettura", 2.0, 1), ("lettura", 3.0, 0), ("lettura", 5.0, 3),
              ("lettura", 6.0, 1)]
    assert _sequenza(hass, freezer, eventi)[-1][SCELTA] == f"00001|{I + 6.0}|lettura"


async def test_rilievo_ultima_scelta_tasto_mandato_da_almeno_il_tempo(hass: HomeAssistant, freezer) -> None:
    """Il secondo caso in piccolo: tasto 3 a 3,0 letto nello stesso decimo, App 1 letta a 4,0 (1 s dopo il tasto)."""
    eventi = [*PRIMA, ("lettura", 2.0, 1), ("tasto", 3.0, 3), ("lettura", 3.0, 3), ("lettura", 4.0, 1)]
    assert _sequenza(hass, freezer, eventi)[-1][SCELTA] == f"00001|{I + 4.0}|lettura"


async def test_controllo_scelta_di_prima_dall_app(hass: HomeAssistant, freezer) -> None:
    """Con la scelta dall'App in mezzo (nessun tasto) la Velocità 1 letta di nuovo è l'arrivo del comando (QC11)."""
    eventi = [*PRIMA, ("lettura", 1.5, 1), ("lettura", 3.0, 0), ("lettura", 5.0, 3), ("lettura", 6.0, 1)]
    assert _sequenza(hass, freezer, eventi)[-1][SCELTA] == f"00003|{I + 5.0}|lettura"


async def test_controllo_tasto_non_ancora_eseguito(hass: HomeAssistant, freezer) -> None:
    """Il tasto 6 mandato 0,5 s prima della lettura (meno del tempo della VMC) e mai letto: il comando può essere
    ancora in viaggio, come prima (il tasto resta l'ultima scelta)."""
    eventi = [*PRIMA, ("lettura", 2.0, 1), ("lettura", 3.0, 0), ("lettura", 4.0, 3), ("tasto", 5.5, 6),
              ("lettura", 6.0, 1)]
    assert _sequenza(hass, freezer, eventi)[-1][SCELTA] == f"00006|{I + 5.5}|scheda"
