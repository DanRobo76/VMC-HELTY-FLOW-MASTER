"""Quattro scelte Q4a (C1, 3 casi della Classe T di GitHub ancora sbagliati sul codice 079dff6, e i loro gemelli): il
Registro Comandi e Scelte con il tempo di risposta della VMC misurato troppo corto.

Caso: ``T|CO2|s3|a2|L3.7|press|0|24.0|press|1|35.0|press|3|43.0``. Inquinanti in moto (nessun tempo noto), Velocità 0
dall'App a 24,0 s, riavvio a Velocità 1 a 34,0 s, Velocità 1 dall'App a 35,0 s letta subito: Home Assistant la prende
per l'arrivo del comando (tempo misurato 1,0 s, vero 3,7 s). Memoria della Velocità 1 a 43,0 s: la sua copia parte
nello stesso istante della Velocità 3 dall'App, letta a 44,0 s (la copia resta in viaggio in dubbio); la copia arriva a
46,7 s e la Velocità 1 si legge a 47,0 s. La regola R3 (un'altra velocità letta almeno il tempo dopo l'invio: la copia
era già eseguita) faceva della lettura una scelta nuova della Velocità 1 e la Velocità 3 si perdeva (finale 1, atteso 3).
Con la Velocità 3 letta da 2 secondi dopo la copia (tempo più 1 secondo) la copia era tolta come eseguita senza cambiare
la velocità (lo stesso risultato). Gemello: il comando 1 del riavvio dopo una Velocità 0 nuova, con una scelta dall'App
subito dopo (``X|CO2|s3|a2|L3.7|press|0|24.0|press|1|35.0|press|0|38.0|press|3|46.5``).

Foglio Logiche A27 N.B. «UNA VELOCITA' SCELTA MENTRE UN COMANDO DELL'AUTOMAZIONE E' ANCORA IN VIAGGIO VERSO LA VMC NON
VIENE CANCELLATA: QUANDO IL COMANDO E' ARRIVATO LA SCELTA VIENE RIMANDATA» (QC8 A); «UNA VELOCITA' SCELTA DALL'APP AIR
GUARD O DAL TELECOMANDO DELLA VMC UGUALE A QUELLA DI UN COMANDO DELL'AUTOMAZIONE MANDATO PRIMA DI UN'ALTRA SCELTA
DALL'APP PUO' ESSERE PRESA PER L'ARRIVO DI QUEL COMANDO: PUO' RESTARE LA SCELTA O ESSERE RIMANDATA LA SCELTA DI PRIMA»
(QC11 C). Correzione: per un comando dell'automazione (l'ultimo della sua velocità nel Registro dei comandi) il tempo
misurato non basta per dirlo già eseguito: in dubbio vale la regola degli 8 secondi del tempo non noto (non la R3), e la
copia in testa resta in viaggio fino a 8 secondi. I tasti della finestra Telecomando restano come prima.

Le sequenze passano per il Registro nei due modi (Home Assistant e motore nativo, ``_sequenza``: stessi aiutanti). Le
prove «rilievo» falliscono sul codice 079dff6 e passano dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

import pytest
from homeassistant.core import HomeAssistant

from .test_v10313_registro import IN_VIAGGIO, INIZIO, SCELTA, _sequenza

I = INIZIO
# Velocità 0 letta; comando 1 del riavvio a 10,0, Velocità 1 dall'App letta a 11,0 (presa per il suo arrivo: 1,0 s);
# copia 1 della memoria a 19,0
PRIMA = [("lettura", 0.0, 0), ("comando", 10.0, 1), ("lettura", 11.0, 1), ("comando", 19.0, 1)]


@pytest.mark.parametrize(("nome", "letta_3"), [
    ("Velocità 3 letta 1,0 s dopo la copia (la copia in dubbio)", 20.0),
    ("Velocità 3 letta 2,0 s dopo la copia (prima la copia era tolta come eseguita)", 21.0),
    ("Velocità 3 letta 2,5 s dopo la copia", 21.5),
])
async def test_rilievo_arrivo_della_copia(hass: HomeAssistant, freezer, nome: str, letta_3: float) -> None:
    """La copia arriva e la Velocità 1 si legge 4,0 s dopo l'invio: è il suo arrivo, l'ultima scelta resta la Velocità 3
    (079dff6: «00001», scelta nuova)."""
    dopo = _sequenza(hass, freezer, [*PRIMA, ("lettura", letta_3, 3), ("lettura", 23.0, 1)])
    assert dopo[-1][SCELTA] == f"00003|{I + letta_3}|lettura", nome


async def test_rilievo_copia_resta_in_viaggio(hass: HomeAssistant, freezer) -> None:
    """Con la Velocità 3 letta 2,0 s dopo la copia la copia resta in viaggio in dubbio (079dff6: tolta, «1.0»)."""
    dopo = _sequenza(hass, freezer, [*PRIMA, ("lettura", 21.0, 3)])
    assert dopo[-1][IN_VIAGGIO] == f"1.0|1@{I + 19.0}@"


async def test_rilievo_comando_del_riavvio_in_dubbio(hass: HomeAssistant, freezer) -> None:
    """Il gemello con un comando che cambia la velocità: Velocità 0 dall'App a 13,0, riavvio a Velocità 1 a 21,0,
    Velocità 3 dall'App letta a 22,0 (il comando in dubbio), arrivo del comando letto a 25,0: l'ultima scelta resta la
    Velocità 3 (079dff6: «00001»)."""
    dopo = _sequenza(hass, freezer, [*PRIMA[:3], ("lettura", 13.0, 0), ("comando", 21.0, 1), ("lettura", 22.0, 3),
                                     ("lettura", 25.0, 1)])
    assert dopo[-1][SCELTA] == f"00003|{I + 22.0}|lettura"


@pytest.mark.parametrize(("nome", "letta_1"), [("8,0 s dopo la copia", 27.0), ("9,0 s dopo la copia", 28.0)])
async def test_controllo_scelta_dopo_8_secondi(hass: HomeAssistant, freezer, nome: str, letta_1: float) -> None:
    """La Velocità 1 letta almeno 8 secondi dopo la copia è una scelta nuova (regola degli 8 secondi, come prima)."""
    dopo = _sequenza(hass, freezer, [*PRIMA, ("lettura", 20.0, 3), ("lettura", letta_1, 1)])
    assert dopo[-1][SCELTA] == f"00001|{I + letta_1}|lettura", nome


async def test_controllo_copia_tolta_dopo_8_secondi(hass: HomeAssistant, freezer) -> None:
    """La Velocità 3 letta 8 secondi dopo la copia: la copia è tolta come eseguita (come prima)."""
    dopo = _sequenza(hass, freezer, [*PRIMA, ("lettura", 27.0, 3)])
    assert dopo[-1][IN_VIAGGIO] == "1.0"


async def test_controllo_tasto_in_dubbio(hass: HomeAssistant, freezer) -> None:
    """Un tasto della finestra Telecomando in dubbio con il tempo noto: la regola R3 resta (come prima): la Velocità 4
    letta 3,0 s dopo il tasto, dopo la Velocità 3 letta 1,0 s dopo, è una scelta."""
    dopo = _sequenza(hass, freezer, [*PRIMA[:3], ("tasto", 19.0, 4), ("lettura", 20.0, 3), ("lettura", 22.0, 4)])
    assert dopo[-1][SCELTA] == f"00004|{I + 22.0}|lettura"


async def test_controllo_arrivo_del_comando_non_in_dubbio(hass: HomeAssistant, freezer) -> None:
    """Il comando del riavvio non in dubbio (nessuna altra lettura): la sua lettura è il suo arrivo (come prima)."""
    dopo = _sequenza(hass, freezer, [*PRIMA[:3], ("lettura", 13.0, 0), ("comando", 21.0, 1), ("lettura", 25.0, 1)])
    assert dopo[-1][SCELTA] == f"00000|{I + 13.0}|lettura"
