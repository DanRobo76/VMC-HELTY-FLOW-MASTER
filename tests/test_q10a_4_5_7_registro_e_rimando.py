"""Quattro scelte Q10 (giro Q10a), Registro Comandi e Scelte (variabili «spiegata» e passo dei comandi in viaggio) e
Rimando della Scelta (tasto di prima arrivato): Q10A-4, Q10A-5 e Q10A-7.

Q10A-4 (``T4|UMID|s3|a6|L3.7|press|0|44.0|card_u|1|50.5|press|1|52.8|card_u|1|52.9``, finiva a 0, atteso 1): il tempo
della VMC misurato sul tasto 1 delle 50,5 ripetuto con la velocità dell'ultima scelta (il tasto 1 delle 52,9) e
mandato prima di lei non aveva la «t»: la Velocità 1 dall'App delle 52,8, letta alle 53,0, era presa per l'arrivo
del tasto con un tempo di 2,5 s, il comando 0 delle 50,0 usciva dai comandi in viaggio e il suo arrivo (53,95) era
una scelta. Foglio 25-12 A27 N.B. «... O DI UN TASTO DELLA FINESTRA TELECOMANDO ANCORA IN VIAGGIO»: la lettura della
velocità di un tasto può essere una scelta dall'App uguale, e il tempo misurato solo su tasti vale come non noto.

Q10A-5 (``X|UMID|s0|a6|L6.0|press|6|41.7|press|0|44.0|card_u|1|51.1|press|6|51.7|press|3|52.5``, finiva a 1, atteso
3, e la variante con la Velocità 0 dall'App alle 52,5, finiva a 1, atteso 0): il tempo noto di 4 s, misurato sulla
Velocità 6 dall'App delle 41,7 (vero 6,0), e la rilettura della velocità di prima almeno 5 s dopo l'invio facevano
eseguire il tasto 1 in dubbio (regola S4-2): il suo arrivo era una scelta nuova. Ora un tasto in dubbio è eseguito
solo con la velocità di prima letta più di quel tempo meno 1 s dopo l'invio (prima di quel tempo la VMC esegue il
tasto dopo quella lettura) e riletta da una lettura ravvicinata (A27 N.B. «DOPO OGNI COMANDO DELL'AUTOMAZIONE LA
VELOCITA' SI LEGGE OGNI SECONDO PER 7 SECONDI»). I gemelli col tempo vero di 4 s (stesse letture, comandi e trigger
fino alla decisione) ammettono le due velocità, l'originale solo quella di prima.

Q10A-7 (``T4|UMID|s0|a6|L3.7|press|0|44.0|card_u|1|50.3|press|3|52.3|press|0|53.5``, finiva a 1, atteso 0 o 3):
l'arrivo del tasto 1 (letto alle 54,0) nello stesso decimo della Velocità 0 dall'App letta alle 53,95 era una scelta
(regola Q6A-5) anche con la Velocità 3 dall'App letta dopo l'invio, prima di lei (scelta di prima): ora la regola vale
solo senza quella (A27 N.B. «VA PERSA SOLO SE DURA MENO DI UN SECONDO»: persa la Velocità 0, resta la Velocità 3, non
la velocità del tasto). Nel Rimando della Scelta il tasto di prima è arrivato anche con la sua velocità letta nello
stesso decimo dopo la scelta (prima solo più di mezzo secondo dopo: si aspettavano 8 s dall'invio).

Le prove «rilievo» falliscono sulla base 5df06b4 e passano dopo (la prova rilievo della variante con la Velocità 0
fallisce anche con la prima stesura di Q10A-5); le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

import time

import pytest
from homeassistant.core import HomeAssistant

from .test_v10312_rimando import _rendi, _rimando, _Stato
from .test_v10313_registro import IN_VIAGGIO, INIZIO, SCELTA, _scelta, _sequenza
from .test_v10315_qc2_qc5 import COMANDI, _metti, _ore

LETTA = "sensor.vmc_master_status_ventola_lettura_codice_interpretato"
NOMI = ["Velocità 0", "Velocità 1", "Velocità 2", "Velocità 3", "Velocità 4", "Iperventilazione", "Notturna",
        "Free Cooling"]


def _tempo(testo: str) -> str:
    """Il tempo della VMC dei Comandi in Viaggio (primo campo)."""
    return testo.split("|")[0]


# ------------------------------------------------------------------------------------------------ Q10A-4
# comando 3 dell'Umidità alle 38,0 (VMC già a 3), Velocità 0 dall'App alle 44,0, comando 0 alle 50,0, tasto 1 alle
# 50,5 e di nuovo alle 52,9 (l'ultima scelta), Velocità 1 dall'App letta alle 53,0, arrivo del comando 0 alle 53,95
def _a1(primo: str) -> list[tuple]:
    return [("lettura", 0.0, 3), ("comando", 38.0, 3), ("lettura", 39.0, 3), ("lettura", 42.0, 3), ("lettura", 44.0, 0),
            ("comando", 50.0, 0), (primo, 50.5, 1), ("lettura", 51.0, 0), ("lettura", 52.0, 0), ("tasto", 52.9, 1),
            ("lettura", 53.0, 1), ("lettura", 53.95, 0)]


async def test_rilievo_q10a4_tempo_sul_tasto_ripetuto(hass: HomeAssistant, freezer) -> None:
    """La Velocità 1 letta alle 53,0 spiega il tasto delle 50,5: il tempo (2,5 s) ha la «t» e il comando 0 resta in
    viaggio in dubbio; il suo arrivo non è una scelta e l'ultima scelta resta il tasto (sulla base «2.5», il comando 0
    usciva dal viaggio e la Velocità 0 diventava l'ultima scelta)."""
    dopo = _sequenza(hass, freezer, _a1("tasto"))
    assert _tempo(dopo[-2][IN_VIAGGIO]) == "2.5t"
    assert f"|0@{INIZIO + 50.0}@" in dopo[-2][IN_VIAGGIO]
    assert _scelta(dopo[-1][SCELTA]) == ("00001", "scheda")


async def test_controllo_q10a4_comando_dell_automazione(hass: HomeAssistant, freezer) -> None:
    """Lo stesso con un comando 1 dell'automazione alle 50,5 invece del tasto: il tempo misurato su un comando
    dell'automazione non ha la «t» (come prima)."""
    dopo = _sequenza(hass, freezer, _a1("comando"))
    assert _tempo(dopo[-2][IN_VIAGGIO]) == "2.5"


# ------------------------------------------------------------------------------------------------ Q10A-5
# tempo di 4 s misurato sul comando 6 delle 38,0 (letto alle 42,0), Velocità 0 dall'App alle 44,0, comando 6 alle
# 48,0 (letto alle 52,0), tasto 1 alle 51,2
INIZIO_L6 = [("lettura", 0.0, 0), ("comando", 38.0, 6), ("lettura", 39.0, 0), ("lettura", 42.0, 6), ("lettura", 44.0, 0),
             ("comando", 48.0, 6), ("lettura", 49.0, 0), ("lettura", 51.0, 0), ("tasto", 51.2, 1), ("lettura", 52.0, 6)]
# Velocità 3 dall'App letta alle 53,0, Velocità 6 alle 54,0, riletta alle 55,0 (ultima lettura ravvicinata del comando
# delle 48,0) e alle 56,95 (rilettura allo scadere di un'attesa), arrivo del tasto letto alle 58,95
L6 = [*INIZIO_L6, ("lettura", 53.0, 3), ("lettura", 54.0, 6), ("lettura", 55.0, 6), ("lettura", 56.95, 6),
      ("lettura", 58.95, 1)]
# Velocità 0 dall'App letta alle 53,0, comando 6 dell'automazione alle 53,05, Velocità 6 letta alle 54,0 e riletta
# dalle letture ravvicinate del comando delle 53,05 (fino alle 57,05), arrivo del tasto letto alle 58,05
L6_ZERO = [*INIZIO_L6, ("lettura", 53.0, 0), ("comando", 53.05, 6), ("lettura", 54.0, 6), ("lettura", 55.05, 6),
           ("lettura", 56.05, 6), ("lettura", 57.05, 6), ("lettura", 58.05, 1)]


async def test_rilievo_q10a5_rilettura_allo_scadere(hass: HomeAssistant, freezer) -> None:
    """La Velocità 6 riletta alle 56,95 da una rilettura allo scadere: il tasto in dubbio può essere ancora in
    viaggio, la Velocità 1 letta alle 58,95 è il suo arrivo e l'ultima scelta resta la Velocità 6 (sulla base la
    Velocità 1 era una scelta)."""
    dopo = _sequenza(hass, freezer, L6)
    assert _scelta(dopo[-1][SCELTA]) == ("00006", "lettura")


async def test_rilievo_q10a5_velocita_di_prima_letta_presto(hass: HomeAssistant, freezer) -> None:
    """La Velocità 6 letta alle 54,0 (2,8 s dopo l'invio, meno del tempo meno 1 s) e riletta dalle letture
    ravvicinate fino alle 57,05: la VMC può eseguire il tasto dopo quella lettura, la Velocità 1 letta alle 58,05 è il
    suo arrivo e l'ultima scelta resta la Velocità 0 (sulla base e con la prima stesura di Q10A-5, che contava la
    rilettura ravvicinata, la Velocità 1 era una scelta)."""
    dopo = _sequenza(hass, freezer, L6_ZERO)
    assert _scelta(dopo[-1][SCELTA]) == ("00000", "lettura")


async def test_controllo_q10a5_velocita_di_prima_letta_tardi(hass: HomeAssistant, freezer) -> None:
    """Tasto 1 alle 49,8, Velocità 3 dall'App letta alle 53,0 (3,2 s dopo l'invio, più del tempo meno 1 s) e riletta
    dall'ultima lettura ravvicinata del comando delle 48,0 (55,0, più del tempo più 1 s dopo l'invio): la VMC aveva già
    eseguito il tasto e la Velocità 1 letta alle 56,95 è una scelta (come prima)."""
    dopo = _sequenza(hass, freezer, [
        ("lettura", 0.0, 0), ("comando", 38.0, 6), ("lettura", 39.0, 0), ("lettura", 42.0, 6), ("lettura", 44.0, 0),
        ("comando", 48.0, 6), ("lettura", 49.0, 0), ("tasto", 49.8, 1), ("lettura", 51.0, 0), ("lettura", 52.0, 6),
        ("lettura", 53.0, 3), ("lettura", 54.0, 3), ("lettura", 55.0, 3), ("lettura", 56.95, 1)])
    assert dopo[-3][IN_VIAGGIO].endswith("@")
    assert _scelta(dopo[-1][SCELTA]) == ("00001", "lettura")


# ------------------------------------------------------------------------------------------------ Q10A-7 (Registro)
# tasto 1 alle 50,3, Velocità 3 dall'App letta alle 53,0, Velocità 0 dall'App letta alle 53,95, arrivo del tasto 1
# letto alle 54,0 (stesso decimo)
def _a8(seconda: int) -> list[tuple]:
    return [("lettura", 0.0, 0), ("comando", 38.0, 6), ("lettura", 39.0, 0), ("lettura", 42.0, 6), ("lettura", 44.0, 0),
            ("comando", 48.0, 6), ("lettura", 49.0, 0), ("lettura", 50.0, 0), ("tasto", 50.3, 1), ("lettura", 51.0, 0),
            ("lettura", 52.0, 6), ("lettura", 53.0, seconda), ("lettura", 53.95, 0), ("lettura", 54.0, 1)]


async def test_rilievo_q10a7_scelta_di_prima_letta_dopo_l_invio(hass: HomeAssistant, freezer) -> None:
    """Con la Velocità 3 dall'App letta dopo l'invio (scelta di prima) la Velocità 1 letta alle 54,0 è l'arrivo del
    tasto e l'ultima scelta resta la Velocità 0 (sulla base la Velocità 1 era una scelta)."""
    dopo = _sequenza(hass, freezer, _a8(3))
    assert _scelta(dopo[-1][SCELTA]) == ("00000", "lettura")


async def test_controllo_q10a7_senza_scelta_di_prima(hass: HomeAssistant, freezer) -> None:
    """Senza la Velocità 3 (la Velocità 6 riletta alle 53,0) la regola Q6A-5 vale come prima: come arrivo del tasto la
    Velocità 0 sarebbe persa, la Velocità 1 è una scelta."""
    dopo = _sequenza(hass, freezer, _a8(6))
    assert _scelta(dopo[-1][SCELTA]) == ("00001", "lettura")


# ------------------------------------------------------------------------------------------------ Q10A-7 (Rimando)
def _attesa_finita(hass: HomeAssistant, letta_da: float) -> bool:
    """Rimando della scelta 0 (letta ora - 5 s) con il tasto 1 di prima mandato 1,9 s prima della scelta e ancora in
    viaggio, la VMC letta a Velocità 1 da ``letta_da`` secondi rispetto a ora: l'attesa dell'arrivo è finita?"""
    ora = round(time.time(), 1)
    ts = round(ora - 5.0, 1)
    _metti(hass, COMANDI, _ore(ora, {}))
    _metti(hass, LETTA, NOMI[1], ora + letta_da)
    valori = {"trigger": {"from_state": _Stato(f"00001|{ts - 1.9:.1f}|scheda"), "to_state": _Stato(f"00000|{ts:.1f}|lettura")},
              "codice": "00000", "indice": 0, "ts_scelta": ts, "tasto_prima_in_viaggio": "1", "in_viaggio": [],
              "pari_alla_scelta": [], "nuovi": [], "nuovi_in_viaggio": [], "repeat": {"index": 5}}
    valori["invio_tasto_ripetuto"] = float(_rendi(hass, _rimando()["variables"]["invio_tasto_ripetuto"], valori).strip())
    (alla_scelta,) = [p["variables"] for p in _rimando()["actions"] if "variables" in p and "invio_in_viaggio" in p["variables"]]
    for nome in ("invio_in_viaggio", "invio_tasto_di_prima"):
        if nome in alla_scelta:
            valori[nome] = float(_rendi(hass, alla_scelta[nome], valori).strip())
    (attesa,) = [p for p in _rimando()["actions"] if "Attesa dell'arrivo del comando in viaggio" in p.get("alias", "")]
    return _rendi(hass, attesa["repeat"]["until"][0]["value_template"], valori).strip() == "True"


# Quattro scelte Q10 (unione del giro Q10): le due prove dell'attesa del Rimando mettono gli stati con l'ora di
# adesso (time.time()) e rendono subito dopo una condizione con now() (gli 8 s dall'invio del tasto, mandato 6,9 s
# prima): con il tempo fermo (tests/conftest.py, ora_ferma, regola dell'unione Q9U) non dipendono più dalla velocità
# della macchina. PRIMA senza: con now() 2 s avanti (macchina lenta finta, LENTA_ORA=2) il controllo falliva.
@pytest.mark.usefixtures("ora_ferma")
async def test_rilievo_q10a7_tasto_letto_nello_stesso_decimo_dopo_la_scelta(hass: HomeAssistant) -> None:
    """La Velocità 1 del tasto letta 0,05 s dopo la scelta: il tasto è arrivato, l'attesa finisce (sulla base si
    aspettavano 8 s dall'invio del tasto: 6,9 s)."""
    assert _attesa_finita(hass, -4.95)


@pytest.mark.usefixtures("ora_ferma")
async def test_controllo_q10a7_tasto_letto_prima_della_scelta(hass: HomeAssistant) -> None:
    """La Velocità 1 letta 0,05 s prima della scelta non è l'arrivo del tasto: si aspetta (come prima)."""
    assert not _attesa_finita(hass, -5.05)
