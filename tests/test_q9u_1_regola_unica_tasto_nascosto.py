"""Quattro scelte Q9 (Q9U-1, unione del giro Q9): Registro Comandi e Scelte, variabile «spiegata», una sola regola per la
classe FA (tasto della finestra Telecomando in dubbio nascosto da una scelta dall'App, poi la lettura della sua
velocità). Con la latenza nota (senza la «t») un tasto in dubbio non spiega la lettura della sua velocità se l'altra
velocità letta dopo il suo invio e annotata come scelta può averlo nascosto:

- parte A (già Q9A-6 del giro Q9a): l'altra velocità è arrivata nell'ultimo secondo prima del tempo noto (ultima scelta o
  scelta di prima) e la lettura di adesso è almeno quel tempo dopo l'invio, senza un comando o un tasto di un'altra
  velocità mandato dopo di lui che sarebbe già arrivato: la VMC può averlo già eseguito, i gemelli col tasto davvero in
  viaggio ammettono anche la scelta (modello Q9A-8);
- parte B (già Q9B-2 del giro Q9b): l'altra velocità è l'ultima lettura, annotata come l'ultima scelta, e come arrivo
  del tasto sarebbe persa (nessuna lettura ravvicinata che la lasci durare 1,15 s, con le eccezioni del comando che la
  cambia senza farsi leggere e di un altro comando o tasto in viaggio dopo di lui).

Allora la lettura è una scelta. La parte A vale anche dove la parte B lascia la lettura al tasto (lettura ravvicinata o
comando mandato prima del tasto che lasciano durare l'altra velocità 1,15 s): lì il modello ammette le due velocità (Q9A-8
e Q9B-1, regola del giro 12), e con la sola parte B 37 dei 225 casi CO2 della classe restavano sbagliati sul ramo q9b
(per esempio T4|CO2|s0|a2|L3.7|press|0|24.0|card_u|1|34.1|press|0|37.9|press|1|39.4: tasto 1 mandato 0,1 s dopo il
riavvio delle 34,0, Velocità 0 dall'App letta 3,9 s dopo il tasto con il tempo noto di 4,0 s).

Prove «rilievo parte A»: falliscono sul ramo t11/q9b (5df06b4) e su 5d70857, passano sul ramo t11/q9a e sull'unione.
Prova «rilievo parte B»: fallisce sul ramo t11/q9a (0ddd7f6) e su 5d70857, passa sul ramo t11/q9b e sull'unione.
Prova «controllo»: né la parte A né la parte B, passa su tutti e quattro.
"""

from __future__ import annotations

from homeassistant.core import HomeAssistant

from .test_v10313_registro import INIZIO, SCELTA, _sequenza

I = INIZIO

# latenza 4,0 s misurata sul comando 6 dell'automazione, Velocità 0 scelta dall'App (letta a 7,0); comando 6 a 17,0
# letto a 21,0 (lettura ravvicinata)
BASE = [("lettura", 0.0, 0), ("comando", 1.0, 6), ("lettura", 5.0, 6), ("lettura", 7.0, 0), ("comando", 17.0, 6)]


async def test_rilievo_parte_a_con_la_lettura_ravvicinata(hass: HomeAssistant, freezer) -> None:
    """Tasto 1 a 20,1, Velocità 3 letta a 24,0 (3,9 s dopo il tasto, ultima lettura ravvicinata del comando delle 17,0:
    con la sola parte B la Velocità 3 può durare 1,15 s e la Velocità 1 delle 28,0 è l'arrivo del tasto). Con la parte A
    la Velocità 1 è una scelta (t11/q9b: test_controllo_lettura_ravvicinata, l'ultima scelta restava la Velocità 3)."""
    dopo = _sequenza(hass, freezer, [*BASE, ("tasto", 20.1, 1), ("lettura", 21.0, 6), ("lettura", 24.0, 3),
                                     ("lettura", 28.0, 1)])
    assert dopo[-1][SCELTA] == f"00001|{I + 28.0}|lettura"


async def test_rilievo_parte_a_tasto_piu_tardi_dopo_il_comando(hass: HomeAssistant, freezer) -> None:
    """Tasto 1 a 18,3 (1,3 s dopo il comando), Velocità 3 letta a 22,0 (3,7 s dopo il tasto), Velocità 1 a 23,0: con la
    parte A è una scelta (t11/q9b: test_controllo_tasto_piu_tardi_dopo_il_comando, restava la Velocità 3)."""
    dopo = _sequenza(hass, freezer, [*BASE, ("tasto", 18.3, 1), ("lettura", 21.0, 6), ("lettura", 22.0, 3),
                                     ("lettura", 23.0, 1)])
    assert dopo[-1][SCELTA] == f"00001|{I + 23.0}|lettura"


async def test_rilievo_parte_a_comando_arrivato_dopo(hass: HomeAssistant, freezer) -> None:
    """Latenza 4,5 s; comando 0 a 19,7 con la VMC già a 0, tasto 1 a 20,0, Velocità 3 dall'App letta a 24,4 (4,4 s dopo
    il tasto) e riletta a 24,7, Velocità 1 a 25,7. Con la sola parte B il comando, arrivato dopo la rilettura, lascia
    durare la Velocità 3 e la Velocità 1 è l'arrivo del tasto; con la parte A è una scelta (t11/q9b:
    test_controllo_comando_arrivato_dopo_la_scelta, restava la Velocità 3). È la forma dei 37 casi CO2 della classe
    (tasto subito dopo il riavvio, scelta dall'App letta nell'ultimo secondo prima del tempo noto)."""
    dopo = _sequenza(hass, freezer, [("lettura", 0.0, 0), ("comando", 1.0, 6), ("lettura", 5.5, 6),
                                     ("lettura", 7.5, 0), ("comando", 19.7, 0), ("tasto", 20.0, 1),
                                     ("lettura", 20.7, 0), ("lettura", 24.4, 3), ("lettura", 24.7, 3),
                                     ("lettura", 25.7, 1)])
    assert dopo[-1][SCELTA] == f"00001|{I + 25.7}|lettura"


async def test_rilievo_parte_b_fuori_dalle_letture_ravvicinate(hass: HomeAssistant, freezer) -> None:
    """Latenza 4,0 s misurata sul comando 1, Velocità 0 dall'App, tasto 1 a 12,2 (Velocità 0 riletta a 13,0), Notturna
    letta una volta a 14,5 (2,3 s dopo il tasto, prima dell'ultimo secondo: niente parte A) fuori dalle letture
    ravvicinate: come arrivo del tasto sarebbe persa, la Velocità 1 delle 17,0 è una scelta (t11/q9a:
    test_controllo_q9a6_scelta_letta_prima di prima, l'ultima scelta restava la Notturna)."""
    dopo = _sequenza(hass, freezer, [("lettura", 0.0, 0), ("comando", 1.0, 1), ("lettura", 5.0, 1),
                                     ("lettura", 7.0, 0), ("tasto", 12.2, 1), ("lettura", 13.0, 0),
                                     ("lettura", 14.5, 6), ("lettura", 17.0, 1)])
    assert dopo[-1][SCELTA] == f"00001|{I + 17.0}|lettura"


async def test_controllo_ne_a_ne_b(hass: HomeAssistant, freezer) -> None:
    """Tasto 1 a 20,1, Velocità 3 letta a 22,0 (1,9 s dopo il tasto: niente parte A) da una lettura ravvicinata che la
    lascia durare 1,15 s (niente parte B): la Velocità 1 delle 28,0 è l'arrivo del tasto e l'ultima scelta resta la
    Velocità 3, su tutti e quattro."""
    dopo = _sequenza(hass, freezer, [*BASE, ("tasto", 20.1, 1), ("lettura", 21.0, 6), ("lettura", 22.0, 3),
                                     ("lettura", 28.0, 1)])
    assert dopo[-1][SCELTA] == f"00003|{I + 22.0}|lettura"
