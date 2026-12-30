"""Quattro scelte Q9 (Q9U-2, unione del giro Q9): Registro Comandi e Scelte, variabile «spiegata», parte A della regola
Q9U-1 (già Q9A-6). L'altra velocità letta nell'ultimo secondo prima del tempo noto non può aver nascosto il tasto in
dubbio se è la velocità dell'ultimo comando dell'automazione mandato prima del tasto che con quel tempo arriverebbe dopo
l'invio del tasto (al più 8 s prima della lettura, regola degli 8 secondi): la lettura può essere l'arrivo del comando
con il tempo noto troppo corto (Foglio 25-12 A27 N.B. «... PUO' ESSERE PRESA PER L'ARRIVO DI QUEL COMANDO») e la VMC,
che li esegue in ordine, ha il tasto ancora dietro di lui (come il modello, modello_c._scelta_prima_del_tempo).

Trovato nel controllo dell'unione: X|UMID|s0|a6|L6.0|press|6|41.7|press|0|44.0|card_u|1|50.3|press|6|51.7|press|3|52.5
(tempo 4,0 misurato sulla Notturna dall'App uguale al comando 6 delle 38,0, vero 6,0; comando 6 delle 48,0 per Home
Assistant arrivato alle 52,0, vero arrivo letto alle 54,0; tasto 1 delle 50,3 letto alle 56,95) finiva a 1, atteso 3:
giusto su 5d70857 e sul ramo t11/q9b, sbagliato sul ramo t11/q9a e sull'unione 3232639.

Prova «rilievo»: fallisce sul ramo t11/q9a (0ddd7f6) e sull'unione 3232639, passa su 5d70857, sul ramo t11/q9b e dopo.
Prova «controllo parte A»: il comando che con quel tempo arriva prima dell'invio del tasto lascia la parte A
(T4|CO2|s3|a2|L3.7|press|0|24.0|press|1|35.5|press|3|36.2|card_u|0|36.3, atteso 0: una prima stesura della correzione,
con tutti i comandi dei 20 s prima della lettura, lo faceva finire a 1); passa sul ramo t11/q9a, sull'unione 3232639 e
dopo, fallisce su 5d70857 e sul ramo t11/q9b (senza la parte A).
"""

from __future__ import annotations

from homeassistant.core import HomeAssistant

from .test_v10313_registro import INIZIO, SCELTA, _sequenza

I = INIZIO


async def test_rilievo_altra_velocita_arrivo_del_comando_mandato_prima_del_tasto(hass: HomeAssistant, freezer) -> None:
    """Tempo 4,0 misurato sul comando 6 delle 1,0; comando 6 a 11,0 (per Home Assistant arrivato con la Notturna letta a
    15,0), tasto 1 a 13,3, Velocità 3 a 16,0, Notturna di nuovo a 17,0 (3,7 s dopo il tasto: il vero arrivo del comando,
    che con quel tempo arriverebbe dopo l'invio del tasto), Velocità 1 a 19,95: è l'arrivo del tasto, l'ultima scelta
    resta la Notturna (sull'unione 3232639 era una scelta)."""
    dopo = _sequenza(hass, freezer, [("lettura", 0.0, 0), ("comando", 1.0, 6), ("lettura", 5.0, 6), ("lettura", 7.0, 0),
                                     ("comando", 11.0, 6), ("tasto", 13.3, 1), ("lettura", 15.0, 6),
                                     ("lettura", 16.0, 3), ("lettura", 17.0, 6), ("lettura", 19.95, 1)])
    assert dopo[-1][SCELTA] == f"00006|{I + 17.0}|lettura"


async def test_controllo_parte_a_comando_arrivato_prima_del_tasto(hass: HomeAssistant, freezer) -> None:
    """Riavvio 1 a 10,0 letto a 12,0 con la Velocità 1 dall'App (tempo 2,0, vero 3,7), tasto 0 a 12,3, Velocità 3
    dall'App a 13,0, Velocità 1 a 14,0 (1,7 s dopo il tasto, il vero arrivo del riavvio, che con quel tempo era arrivato
    prima dell'invio del tasto), Velocità 0 a 16,0: per la parte A è una scelta, come sull'unione 3232639."""
    dopo = _sequenza(hass, freezer, [("lettura", 0.0, 3), ("lettura", 2.0, 0), ("comando", 10.0, 1),
                                     ("lettura", 12.0, 1), ("tasto", 12.3, 0), ("lettura", 13.0, 3),
                                     ("lettura", 14.0, 1), ("lettura", 16.0, 0)])
    assert dopo[-1][SCELTA] == f"00000|{I + 16.0}|lettura"
