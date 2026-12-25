"""Tre scelte T3 (s4-3): con il tempo di risposta della VMC noto, un tasto (o comando) in viaggio seguito nella lista da
uno con la velocità letta prima, mandato da almeno quel tempo, non spiega la lettura della sua velocità: la VMC li
esegue in ordine e li ha eseguiti tutti e due (il tempo è misurato dall'invio alla lettura, che arriva dopo
l'esecuzione). Prima ci voleva quel tempo più 1 secondo (regola del gruppo G, giro T1).

Foglio Logiche A27 N.B. «CONTA L'ULTIMO TASTO PREMUTO»; «UNA VELOCITA' SCELTA DALL'APP AIR GUARD O DAL TELECOMANDO
DELLA VMC CONTA DAL MOMENTO IN CUI E' SCELTA, ANCHE SE HOME ASSISTANT LA LEGGE DOPO»; «VA PERSA SOLO SE ... O LA STESSA
VELOCITA' DI UN COMANDO DELL'AUTOMAZIONE O DI UN TASTO DELLA FINESTRA TELECOMANDO ANCORA IN VIAGGIO» (QC13 = B).
E6: «CON LA VMC A UN'ALTRA VELOCITA' O FERMA LA VELOCITA' 1 E' UNA VELOCITA' CAMBIATA».

Casi del controllo completo (gruppo g1i di s2, sbagliati già su 91fcca6 e sul codice unito e485c7a):
``T|CO2|s0|a2|L3.7|card_u|0|24.0|card_u|1|24.1|press|0|28.7`` (e ``...|24.1|press|0|28.2``, ``...|24.6|press|0|28.7``).
Comando d'avvio 1 a 18,0 s letto a 22,0 s (tempo 4 s); tasto 0 a 24,0 s e tasto 1 a 24,1 s (annotato 24,2), eseguiti a
27,7 e 27,8 s; Velocità 0 dall'App a 28,7 s, letta a 28,95 s, 4,8 s dopo il tasto 1: la lettura era presa per l'arrivo
del tasto 0 (il tasto 1 non ancora mandato da 4 + 1 s), la Velocità 0 si perdeva, la Velocità 1 del riavvio (36,95 s)
era presa per l'arrivo del tasto 1 (16,8 s dopo) e la memoria degli 8 secondi la teneva come velocità cambiata (finale
1, atteso 0).

Correzione (``vmc_master.yaml``, Registro Comandi e Scelte, variabile ``spiegata``, regola del gruppo G): ``latenza``
invece di ``latenza + 1``. Le sequenze passano per il Registro nei due modi (``_sequenza``). Le prove «rilievo»
falliscono sul codice e485c7a e passano dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

import pytest
from homeassistant.core import HomeAssistant

from .test_v10313_registro import INIZIO, SCELTA, _sequenza

I = INIZIO
# lettura 0; comando 1 a 1,0 letto a 5,0 (tempo 4 s); tasto 0 a 7,0; tasto 1 a 7,2
PRIMA = [("lettura", 0.0, 0), ("comando", 1.0, 1), ("lettura", 5.0, 1), ("tasto", 7.0, 0), ("tasto", 7.2, 1)]


@pytest.mark.parametrize("letta", [11.2, 11.6, 12.1])
async def test_rilievo_velocita_0_dopo_i_due_tasti(hass: HomeAssistant, freezer, letta: float) -> None:
    """Il caso in piccolo: la Velocità 0 letta 4-4,9 s dopo il tasto 1 è una scelta (su e485c7a l'arrivo del tasto 0, e
    l'ultima scelta restava il tasto 1)."""
    assert _sequenza(hass, freezer, [*PRIMA, ("lettura", letta, 0)])[-1][SCELTA] == f"00000|{I + letta}|lettura"


async def test_rilievo_comando_dopo_il_tasto(hass: HomeAssistant, freezer) -> None:
    """Lo stesso con un comando dell'automazione della velocità letta prima dopo il tasto (per esempio una memoria)."""
    eventi = [("lettura", 0.0, 0), ("comando", 1.0, 1), ("lettura", 5.0, 1), ("tasto", 7.0, 3), ("comando", 8.0, 1),
              ("lettura", 12.5, 3)]
    assert _sequenza(hass, freezer, eventi)[-1][SCELTA] == f"00003|{I + 12.5}|lettura"


@pytest.mark.parametrize("letta", [10.0, 11.1])
async def test_controllo_prima_del_tempo(hass: HomeAssistant, freezer, letta: float) -> None:
    """Letta meno di 4 s dopo il tasto 1, la Velocità 0 è l'arrivo del tasto 0 (il tasto 1 può essere ancora in
    viaggio), come prima: l'ultima scelta resta il tasto 1."""
    assert _sequenza(hass, freezer, [*PRIMA, ("lettura", letta, 0)])[-1][SCELTA] == f"00001|{I + 7.2}|scheda"


async def test_controllo_tempo_con_la_t(hass: HomeAssistant, freezer) -> None:
    """Con il tempo misurato su un tasto (la «t») la regola non vale, come prima."""
    eventi = [("lettura", 0.0, 0), ("tasto", 1.0, 1), ("lettura", 3.0, 1), ("tasto", 7.0, 0), ("tasto", 7.2, 1),
              ("lettura", 12.0, 0)]
    assert _sequenza(hass, freezer, eventi)[-1][SCELTA] == f"00001|{I + 7.2}|scheda"
