"""Quattro scelte Q10 (giro Q10a), Registro Comandi e Scelte, variabile «spiegata»: Q10A-9, regressione di Q10A-4
trovata dal controllo finale sul codice 772bc1e (12 casi giusti sulla base 5df06b4).

``X|UMID|s3|a6|L3.7|card_u|1|43.0|card_u|1|44.2|press|0|47.9|press|1|53.9`` (finiva a 0, atteso 1): tasto 1 alle 43,0
e di nuovo alle 44,2 (l'ultima scelta), Velocità 1 letta alle 47,05 (arrivo del primo tasto), Velocità 0 dall'App
letta alle 48,95, comando 0 dell'automazione alle 52,95, Velocità 1 dall'App letta alle 53,95. Con Q10A-4 il tempo
misurato sul primo tasto ha la «t» (vale come non noto) e il tasto ripetuto, con la sua velocità già letta dopo l'invio,
restava in viaggio: spiegava la Velocità 1 letta alle 53,95 (regola dei 13 secondi del tempo non noto), che non era una
scelta e non si rimandava dopo l'arrivo del comando 0. Per il modello (``modello_c._tasti_in_viaggio``) un tasto con la
sua velocità letta dopo l'invio non è più in viaggio per Home Assistant: la VMC esegue in ordine (Foglio 25-12 A27
N.B.) e può aver eseguito anche lui. Ora con la «t» un tasto della finestra Telecomando con la sua velocità già letta
dopo l'invio, almeno 8 secondi dopo l'ultimo comando dell'automazione della sua velocità, non spiega più la lettura della
sua velocità dopo la lettura di un'altra velocità.

Q10A-9 (seconda stesura), ``X|UMID|s3|a6|L3.7|press|0|44.0|press|6|52.4|card_u|0|53.2|press|1|54.2`` (finiva a 0,
atteso 1, giusto sulla base), regressione della prima stesura trovata dal controllo finale sul codice e97d5a8: la
regola valeva anche con il tempo non noto e con la lettura presa per l'arrivo della copia di un comando
dell'automazione (comando 0 delle 50,0, letto alle 53,95): il tasto 0 delle 53,2 usciva dal viaggio e il suo arrivo,
letto alle 57,0 dopo la Velocità 1 dall'App, diventava una scelta. Per il modello la lettura delle 53,95 è l'arrivo del
comando 0 e il tasto 0 resta in viaggio (Q8B-3).

Q10A-4 (seconda stesura), ``X|CO2|s0|a2|L4.5|card_u|1|23.0|card_u|1|23.8|press|2|28.5|press|1|33.0`` (finiva a 0,
atteso 1 o 2, giusto sulla base): la prima stesura dava la «t» anche al tempo misurato sul comando 1 dell'automazione
delle 18,0, ripetuto alle 22,05 (non è l'ultimo comando dell'automazione della sua velocità, come un tasto) e letto alle
23,0 con il tasto 1 delle 23,0 come ultima scelta. Ora la «t» del tasto ripetuto vale solo per un tasto mandato dopo
l'ultimo comando dell'automazione della sua velocità; così anche Q10A-9.

Le prove «rilievo» di Q10A-9 e Q10A-4 falliscono sul codice 1647edc (prima stesura del giro, con Q10A-4, non più sul
ramo) e passano dopo; quella della seconda stesura di Q10A-9 fallisce sul codice e97d5a8 (prima stesura di Q10A-9, non
più sul ramo) e passa dopo. Sulla base 5df06b4 passano tutte (la regola non c'era e il tempo misurato non aveva la
«t»). La prova «controllo» passa su tutti.
"""

from __future__ import annotations

from homeassistant.core import HomeAssistant

from .test_v10313_registro import IN_VIAGGIO, INIZIO, SCELTA, _scelta, _sequenza


def _tempo(testo: str) -> str:
    """Il tempo della VMC dei Comandi in Viaggio (primo campo)."""
    return testo.split("|")[0]


def _r1(ripetuto: bool) -> list[tuple]:
    """Comando 3 dell'Umidità alle 38,0 (VMC già a 3), tasto 1 alle 43,0 (e di nuovo alle 44,2), Velocità 1 letta alle
    47,05, Velocità 0 dall'App letta alle 48,95, comando 0 alle 52,95, Velocità 1 dall'App letta alle 53,95."""
    tasti = [("tasto", 43.0, 1)] + ([("tasto", 44.2, 1)] if ripetuto else [])
    return [("lettura", 0.0, 3), ("comando", 38.0, 3), ("lettura", 39.0, 3), ("lettura", 42.0, 3), *tasti,
            ("lettura", 47.05, 1), ("lettura", 48.95, 0), ("comando", 52.95, 0), ("lettura", 53.95, 1)]


async def test_rilievo_q10a9_tasto_ripetuto_con_la_velocita_gia_letta(hass: HomeAssistant, freezer) -> None:
    """Il tasto ripetuto delle 44,2 è in viaggio dopo la lettura delle 47,05 (presa per l'arrivo del primo tasto), ma
    non spiega più la Velocità 1 letta alle 53,95: è una scelta (sul codice 1647edc l'ultima scelta restava la
    Velocità 0)."""
    dopo = _sequenza(hass, freezer, _r1(True))
    assert f"|1@{INIZIO + 44.2}" in dopo[-4][IN_VIAGGIO]
    assert _scelta(dopo[-1][SCELTA]) == ("00001", "lettura")


async def test_controllo_q10a9_tasto_solo(hass: HomeAssistant, freezer) -> None:
    """Senza il tasto ripetuto la lettura delle 47,05 è l'arrivo del tasto, che esce dal viaggio, e la Velocità 1 letta
    alle 53,95 è una scelta (come prima)."""
    dopo = _sequenza(hass, freezer, _r1(False))
    assert "|1@" not in dopo[-4][IN_VIAGGIO]
    assert _scelta(dopo[-1][SCELTA]) == ("00001", "lettura")


async def test_rilievo_q10a4_copia_del_comando_dell_automazione(hass: HomeAssistant, freezer) -> None:
    """Comando 1 dell'automazione alle 18,0 e di nuovo alle 22,05, tasto 1 alle 23,0 (l'ultima scelta) e Velocità 1
    letta alle 23,0: la lettura è l'arrivo del comando delle 18,0, il tempo (5,0 s) è misurato su un comando
    dell'automazione e non ha la «t» (sul codice 1647edc «5.0t»)."""
    dopo = _sequenza(hass, freezer, [("lettura", 0.0, 0), ("comando", 18.0, 1), ("comando", 22.05, 1), ("tasto", 23.0, 1),
                                     ("lettura", 23.0, 1), ("tasto", 23.8, 1)])
    assert _tempo(dopo[-2][IN_VIAGGIO]) == "5.0"


async def test_rilievo_q10a9_copia_del_comando_letta_con_il_tempo_non_noto(hass: HomeAssistant, freezer) -> None:
    """Velocità 0 dall'App letta alle 44,0, comando 0 dell'automazione alle 50,0, Velocità 6 dall'App letta alle 53,0,
    tasto 0 alle 53,2, Velocità 0 letta alle 53,95 (arrivo del comando delle 50,0), Velocità 1 dall'App letta alle 55,0,
    Velocità 0 letta alle 57,0 (arrivo del tasto): con il tempo non noto il tasto resta in viaggio e spiega la lettura
    delle 57,0, l'ultima scelta resta la Velocità 1 (sul codice e97d5a8 il tasto usciva dal viaggio e la lettura delle
    57,0 era una scelta 0)."""
    dopo = _sequenza(hass, freezer, [("lettura", 0.0, 3), ("comando", 38.0, 3), ("lettura", 39.0, 3), ("lettura", 42.0, 3),
                                     ("lettura", 44.0, 0), ("comando", 50.0, 0), ("lettura", 53.0, 6), ("tasto", 53.2, 0),
                                     ("lettura", 53.95, 0), ("lettura", 55.0, 1), ("lettura", 57.0, 0)])
    assert f"|0@{INIZIO + 53.2}" in dopo[-2][IN_VIAGGIO]
    assert _scelta(dopo[-2][SCELTA]) == ("00001", "lettura")
    assert _scelta(dopo[-1][SCELTA]) == ("00001", "lettura")
