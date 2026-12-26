"""Quattro scelte Q1 (F2): con il tempo di risposta della VMC noto (non misurato su un tasto), un comando o un tasto in
viaggio non spiega la lettura della sua velocità se dopo di lui è stato mandato, da più di quel tempo, un comando o un
tasto di un'altra velocità, anche mai letto e non in dubbio (Registro Comandi e Scelte, variabile ``spiegata``, regola
F3-G estesa).

Foglio Logiche E6 «UN TASTO DELLA FINESTRA TELECOMANDO PREMUTO DURANTE L'ALLERTA ... VALE COME SCELTA ANCHE SE HOME
ASSISTANT NON L'HA LETTO» e «SCEGLIERE VELOCITA' 1 CON LA VMC GIA' A VELOCITA' 1 (ALLERTA PARTITA DA VELOCITA' 0) NON
CAMBIA NULLA ...; CON LA VMC A UN'ALTRA VELOCITA' O FERMA LA VELOCITA' 1 E' UNA VELOCITA' CAMBIATA» (QC6 = A): la VMC
esegue i comandi nell'ordine in cui arrivano, quindi il primo tasto è già eseguito quando il secondo è arrivato.

Caso del primo campione a quattro scelte (codice 97403c4):
``X|CO2|s0|a2|L0.5|press|0|24.0|card_u|1|30.7|card_u|6|30.8|press|1|31.3``: tempo della VMC 1 s (comando d'avvio),
tasto 1 a 30,7 s e tasto 6 a 30,8 s mai letti, Velocità 1 dall'App a 31,3 s letta a 32,0 s: la lettura era presa per
l'arrivo del tasto 1 e l'ultima scelta restava il tasto 6 (la Velocità 1 con la VMC a 6 non era cambiata: finale 0,
atteso 1). Prima la regola valeva solo per un tasto seguito da uno con la velocità letta prima.

Le prove «rilievo» falliscono sul codice 97403c4 e passano dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

from homeassistant.core import HomeAssistant

from .test_v10313_registro import INIZIO, SCELTA, _sequenza

I = INIZIO
# lettura 0; comando 1 a 1,0 letto a 2,0 (tempo della VMC 1 s); Velocità 0 dall'App letta a 3,0
PRIMA = [("lettura", 0.0, 0), ("comando", 1.0, 1), ("lettura", 2.0, 1), ("lettura", 3.0, 0)]


async def test_rilievo_tasto_1_seguito_dal_tasto_6(hass: HomeAssistant, freezer) -> None:
    """Il caso in piccolo: tasto 1 a 6,7, tasto 6 a 6,8, Velocità 1 letta a 8,0 (1,2 s dopo il tasto 6): è una
    scelta."""
    eventi = [*PRIMA, ("tasto", 6.7, 1), ("tasto", 6.8, 6), ("lettura", 8.0, 1)]
    assert _sequenza(hass, freezer, eventi)[-1][SCELTA] == f"00001|{I + 8.0}|lettura"


async def test_rilievo_seguito_da_un_comando(hass: HomeAssistant, freezer) -> None:
    """Lo stesso con un comando dell'automazione della Velocità 3 dopo il tasto 1."""
    eventi = [*PRIMA, ("tasto", 6.7, 1), ("comando", 6.8, 3), ("lettura", 8.0, 1)]
    assert _sequenza(hass, freezer, eventi)[-1][SCELTA] == f"00001|{I + 8.0}|lettura"


async def test_controllo_secondo_tasto_da_meno_del_tempo(hass: HomeAssistant, freezer) -> None:
    """Il tasto 6 mandato 0,5 s prima della lettura (meno del tempo della VMC): la lettura è l'arrivo del tasto 1."""
    eventi = [*PRIMA, ("tasto", 6.7, 1), ("tasto", 7.5, 6), ("lettura", 8.0, 1)]
    assert _sequenza(hass, freezer, eventi)[-1][SCELTA] == f"00006|{I + 7.5}|scheda"


async def test_controllo_secondo_tasto_da_esattamente_il_tempo(hass: HomeAssistant, freezer) -> None:
    """Il tasto 6 mandato esattamente il tempo della VMC prima della lettura (1,0 s): non è ancora eseguito (la lettura
    arriva poco dopo l'esecuzione e l'ora è arrotondata al decimo), la lettura è l'arrivo del tasto 1. Come nel caso
    ``X|CO2|s3|a2|L3.7|card_u|1|24.0|card_u|3|34.3|card_u|0|35.1|card_u|1|35.3`` (tasto 0 a 35,1 s, tasto 1 a 35,3 s,
    Velocità 0 letta a 38,95 s con il tempo di 3,7 s), giusto sul codice 97403c4."""
    eventi = [*PRIMA, ("tasto", 6.7, 1), ("tasto", 7.0, 6), ("lettura", 8.0, 1)]
    assert _sequenza(hass, freezer, eventi)[-1][SCELTA] == f"00006|{I + 7.0}|scheda"


async def test_controllo_secondo_comando_in_dubbio(hass: HomeAssistant, freezer) -> None:
    """Il comando 3 mandato dopo il comando 1 e in viaggio alla scelta dall'App della Velocità 5 (in dubbio, «@»): può
    arrivare fino al tempo della VMC più 10 secondi e non conta, la lettura è l'arrivo del comando 1, come su 97403c4
    (``tests/test_v10313_registro.py``, copie in dubbio)."""
    eventi = [*PRIMA, ("comando", 6.0, 1), ("comando", 6.5, 3), ("lettura", 6.6, 5), ("lettura", 9.0, 1)]
    dopo = _sequenza(hass, freezer, eventi)
    assert dopo[-1][SCELTA] == f"00005|{I + 6.6}|lettura"


async def test_controllo_tempo_non_noto(hass: HomeAssistant, freezer) -> None:
    """Senza il tempo della VMC noto la lettura è l'arrivo del tasto 1, come prima."""
    eventi = [("lettura", 0.0, 0), ("tasto", 6.7, 1), ("tasto", 6.8, 6), ("lettura", 8.0, 1)]
    assert _sequenza(hass, freezer, eventi)[-1][SCELTA] == f"00006|{I + 6.8}|scheda"
