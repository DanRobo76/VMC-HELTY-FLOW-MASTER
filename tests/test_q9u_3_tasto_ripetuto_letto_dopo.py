"""Quattro scelte Q9 (Q9U-3, unione del giro Q9): Registro Comandi e Scelte, tasto_scelto della scrittura dei comandi in
viaggio alla lettura. L'estensione di Q9A-7 (tasto_scelto anche per il primo di due tasti uguali, quello ripetuto è
l'ultima scelta) vale solo con la lettura entro 1,15 secondi dal tasto ripetuto (il tempo di una lettura ravvicinata,
come Q9B-2): lì può essere la scelta dall'App uguale fatta subito dopo di lui. Più tardi la lettura è l'arrivo del primo
tasto (la VMC esegue in ordine), il tempo misurato è vero e resta senza la «t», così la regola R3 toglie dal viaggio il
tasto ripetuto con l'arrivo nascosto (come prima di Q9A-7, ramo t11/q9b).

Trovato nel controllo dell'unione: X|UMID|s3|a6|L3.7|card_u|0|43.0|card_u|0|44.2|press|1|47.9|press|0|53.9 (e i suoi 23
gemelli con le velocità 0/1/6 e l'avvio a1) finiva a 1, atteso 0: il tempo 4,1 misurato sul primo tasto delle 43,0 aveva
la «t», il tasto ripetuto delle 44,2 (arrivo nascosto dalla Velocità 1 dall'App delle 47,9) restava in viaggio e spiegava
lo 0 dall'App delle 53,95, che non era una scelta (niente rimando). Giusto su 5d70857 e sul ramo t11/q9b, sbagliato sul
ramo t11/q9a e sull'unione (3232639, 358ec6c).

Prova «rilievo»: fallisce sul ramo t11/q9a e sull'unione 3232639/358ec6c, passa sul ramo t11/q9b e dopo.
Prova «controllo»: la lettura 1,1 s dopo il tasto ripetuto tiene la «t» di Q9A-7 (passa sul ramo t11/q9a, sull'unione e
dopo; fallisce su 5d70857 e sul ramo t11/q9b, senza Q9A-7). Il caso di Q9A-7 (lettura 0,7 s dopo il tasto ripetuto) è
test_q9a_registro.py::test_rilievo_q9a7_tasto_superato_dal_tasto_ripetuto.
"""

from __future__ import annotations

from homeassistant.core import HomeAssistant

from .test_v10313_registro import INIZIO, IN_VIAGGIO, SCELTA, _sequenza

I = INIZIO

# Velocità 3 letta, comando 3 dell'automazione a 10,0 (VMC già a 3), tasto 0 a 15,0 e di nuovo a 16,2
DUE_TASTI = [("lettura", 0.0, 3), ("comando", 10.0, 3), ("tasto", 15.0, 0), ("tasto", 16.2, 0)]


async def test_rilievo_arrivo_del_primo_tasto_letto_dopo_il_tasto_ripetuto(hass: HomeAssistant, freezer) -> None:
    """Velocità 0 letta a 19,0 (2,8 s dopo il tasto ripetuto: è l'arrivo del primo tasto, tempo 4,0 senza la «t»),
    Velocità 1 dall'App a 21,0 (nasconde l'arrivo del tasto ripetuto), comando 1 a 25,0, Velocità 0 dall'App a 26,0: è
    una scelta (sull'unione 358ec6c il tempo aveva la «t» e lo 0 era spiegato dal tasto ripetuto)."""
    dopo = _sequenza(hass, freezer, [*DUE_TASTI, ("lettura", 19.0, 0), ("lettura", 21.0, 1), ("comando", 25.0, 1),
                                     ("lettura", 26.0, 0)])
    assert dopo[4][IN_VIAGGIO].startswith("4.0|")
    assert dopo[-1][SCELTA] == f"00000|{I + 26.0}|lettura"


async def test_controllo_lettura_entro_1_15_secondi_dal_tasto_ripetuto(hass: HomeAssistant, freezer) -> None:
    """Velocità 0 letta a 17,3 (1,1 s dopo il tasto ripetuto): può essere la scelta dall'App uguale, il tempo 2,3 ha la
    «t» di Q9A-7."""
    dopo = _sequenza(hass, freezer, [*DUE_TASTI, ("lettura", 17.3, 0)])
    assert dopo[-1][IN_VIAGGIO].startswith("2.3t")
