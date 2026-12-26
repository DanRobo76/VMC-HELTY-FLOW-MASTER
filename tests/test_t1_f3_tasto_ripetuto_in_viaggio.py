"""Tre scelte T1 (f3, gruppo B di g1-inq): tasto ripetuto con la velocità dell'ultima scelta ancora in viaggio.

Con la correzione del gruppo B (variabile ``tasto_gia_scelto`` del Registro Comandi e Scelte) un tasto della finestra
Telecomando con la velocità dell'ultima scelta, premuto durante gli Inquinanti con la VMC già letta a quella velocità, non
sostituisce l'ultima scelta; ma la VMC lo riceve ed esegue lo stesso, in ordine. Foglio Logiche A27 N.B. «CONTA
L'ULTIMO TASTO PREMUTO» e «QUANDO IL COMANDO E' ARRIVATO LA SCELTA VIENE RIMANDATA»: una scelta dall'App letta prima che
il tasto ripetuto arrivi va rimandata dopo il suo arrivo, come con il tasto di prima ancora in viaggio.

Caso T|CO2|s0|a2|L3.7|card_u|0|24.0|card_u|0|31.3|press|3|32.5 (giusto su cca51da, sbagliato con la sola correzione B):
tasto 0 a 24,0 s, letto a 28,0 s; tasto 0 di nuovo a 31,3 s (non sostituisce la scelta); Velocità 3 dall'App a 32,5 s,
letta a 33,0 s (ultima scelta); il tasto 0 arriva a 35,0 s e la VMC resta a 0 (atteso 3): il Rimando della Scelta
guardava solo la scelta di prima (tasto 0 di 24,0 s, già letto). Correzione (Rimando, variabile nuova
``invio_tasto_ripetuto``): anche il tasto ripetuto con la velocità della scelta di prima ancora in viaggio, mai letto
dopo il suo invio, è un tasto di prima in viaggio (``tasto_prima_in_viaggio``), con la sua ora di invio. Nel Registro la
regola R2 (``tasto_non_eseguito``) guarda anche il tasto ripetuto (variabile nuova ``tasto_ripetuto``), con la sua ora:
come quando ogni tasto era l'ultima scelta.

Sul codice di cca51da falliscono le prove «rilievo»; passano le prove «controllo».
"""

from __future__ import annotations

import ast
import time

import pytest
from homeassistant.core import HomeAssistant

from .test_t1_f3_tasto_gia_scelto import _inquinanti
from .test_v10312_rimando import COMANDI, IN_VIAGGIO, LETTURE, _rendi, _rimando, _Stato
from .test_v10313_registro import INIZIO, SCELTA, _sequenza

# ------------------------------------------------------------------------------- 1. Registro (regola R2)
# Inquinanti in corso; comando 1 a 18,0 s letto a 22,0 s (latenza 4,0); tasto 0 a 24,0 s letto a 28,0 s; tasto 0 di
# nuovo a 31,3 s (non sostituisce la scelta)
PRIMA = [("lettura", 0.0, 0), ("comando", 18.0, 1), ("lettura", 22.0, 1), ("tasto", 24.0, 0), ("lettura", 28.0, 0),
         ("tasto", 31.3, 0)]


async def test_rilievo_r2_con_il_tasto_ripetuto(hass: HomeAssistant, freezer) -> None:
    """Velocità 3 letta 1,7 s dopo il tasto ripetuto (meno della latenza), senza una rilettura della Velocità 0 dopo il
    tasto: regola R2, è stata scelta prima del tasto e non è una scelta; l'ultima scelta resta il tasto 0 di 24,0 s
    (su cca51da il tasto di 31,3 s era l'ultima scelta)."""
    _inquinanti(hass)
    dopo = _sequenza(hass, freezer, [*PRIMA, ("lettura", 33.0, 3)])
    assert dopo[-2][SCELTA] == f"00000|{INIZIO + 24.0}|scheda"
    assert dopo[-1][SCELTA] == f"00000|{INIZIO + 24.0}|scheda"


async def test_controllo_scelta_dopo_la_rilettura(hass: HomeAssistant, freezer) -> None:
    """Con la Velocità 0 riletta dopo il tasto ripetuto la Velocità 3 è stata scelta dopo il tasto: è l'ultima scelta
    (come su cca51da, dove il tasto ripetuto era l'ultima scelta)."""
    _inquinanti(hass)
    dopo = _sequenza(hass, freezer, [*PRIMA, ("lettura", 32.0, 0), ("lettura", 33.0, 3)])
    assert dopo[-1][SCELTA] == f"00003|{INIZIO + 33.0}|lettura"


# ------------------------------------------------------------------------------ 2. Rimando della Scelta
def _rimando_scelta(hass: HomeAssistant, viaggio: str, comando_0: float, lettura_0: float) -> tuple[float, int]:
    """``invio_tasto_ripetuto`` e ``tasto_prima_in_viaggio`` del Rimando per la scelta 3 dall'App letta adesso dopo la
    scelta di prima «tasto 0 di 9,0 s fa»; ``viaggio``: comandi e tasti in viaggio (velocità@secondi rispetto a adesso,
    «@» in fondo = in dubbio); ``comando_0`` e ``lettura_0``: secondi (rispetto a adesso) dell'ultimo comando
    dell'automazione e dell'ultima lettura della Velocità 0. Senza la variabile nuova (cca51da): invio 0."""
    ora = round(time.time(), 1)
    letture = ["0.0"] * 8
    letture[0], letture[1] = str(round(ora + lettura_0, 1)), str(round(ora - 11.0, 1))
    hass.states.async_set(LETTURE, "|".join(letture))
    comandi = ["0.0"] * 16
    comandi[0], comandi[1], comandi[8], comandi[9] = (str(round(ora + comando_0, 1)), str(round(ora - 15.0, 1)), "0",
                                                      str(round(ora - 15.0, 1)))
    hass.states.async_set(COMANDI, "|".join(comandi))
    parti = []
    for e in viaggio.split("|") if viaggio else []:
        v, t, *dubbio = e.split("@")
        parti.append(f"{v}@{round(ora + float(t), 1)}" + ("@" if dubbio else ""))
    hass.states.async_set(IN_VIAGGIO, "|".join(["4.0", *parti]))
    prima, nuovo = f"00000|{round(ora - 9.0, 1)}|scheda", f"00003|{ora}|lettura"
    valori = {"trigger": {"from_state": _Stato(prima), "to_state": _Stato(nuovo)}, "codice": "00003", "ts_scelta": ora}
    variabili = _rimando()["variables"]
    invio = 0.0
    if "invio_tasto_ripetuto" in variabili:
        invio = float(_rendi(hass, variabili["invio_tasto_ripetuto"], valori).strip())
        valori["invio_tasto_ripetuto"] = str(invio)
    if "tasto_vecchio_in_viaggio" in variabili:
        # quattro scelte Q1 (F7): il tasto più vecchio ancora nei comandi in viaggio (lista [velocità, invio])
        valori["tasto_vecchio_in_viaggio"] = ast.literal_eval(
            _rendi(hass, variabili["tasto_vecchio_in_viaggio"], valori).strip())
    tasto = int(_rendi(hass, variabili["tasto_prima_in_viaggio"], valori).strip())
    return (round(invio - ora, 1) if invio else 0.0), tasto


async def test_rilievo_rimando_aspetta_il_tasto_ripetuto(hass: HomeAssistant) -> None:
    """Tasto 0 ripetuto 1,7 s fa ancora in viaggio (in dubbio), Velocità 0 letta l'ultima volta 5 s fa, comando 0 del
    Rimando 7 s fa: il Rimando aspetta il tasto ripetuto, con la sua ora (su cca51da: nessun tasto di prima in viaggio,
    il tasto 0 di 9 s fa era già letto)."""
    assert _rimando_scelta(hass, "0@-1.7@", comando_0=-7.0, lettura_0=-5.0) == (-1.7, 0)


@pytest.mark.parametrize(("nome", "viaggio", "comando_0", "lettura_0"), [
    # il solo comando 0 dell'automazione (Rimando) in viaggio: non è un tasto
    ("comando dell'automazione", "0@-7.0", -7.0, -5.0),
    # tasto ripetuto già letto dopo il suo invio (quattro scelte Q1, F7: letto 3,5 s dopo l'invio, almeno il tempo della
    # VMC, 4 s, meno 1 secondo; prima era mandato 1,7 s fa e letto 0,7 s dopo l'invio, che ora è una scelta dall'App
    # uguale al tasto letta troppo presto, come per il Registro: il tasto resta in viaggio)
    ("tasto ripetuto già letto", "0@-4.5@", -7.0, -1.0),
    # tasto in viaggio con un'altra velocità (sarebbe stato l'ultima scelta)
    ("altra velocità", "1@-1.7", -7.0, -5.0),
    # niente in viaggio
    ("niente in viaggio", "", -7.0, -5.0),
    # copia del ciclo di conferma mandata prima dell'ultimo comando 0 dell'automazione: non è un tasto
    ("copia del ciclo di conferma", "0@-5.0@|0@-1.0", -1.0, -6.0),
])
async def test_controllo_nessun_tasto_ripetuto(hass: HomeAssistant, nome: str, viaggio: str, comando_0: float,
                                               lettura_0: float) -> None:
    invio, tasto = _rimando_scelta(hass, viaggio, comando_0, lettura_0)
    assert tasto == -1, nome
    if nome != "tasto ripetuto già letto":   # (il tasto già letto ha il suo invio, ma non è più in viaggio)
        assert invio == 0.0, nome
