"""Quattro scelte Q8 (giro Q8b, Q8B-1): tasto della Velocità 0 nello stesso decimo della fine del Congelamento, con il
ripristino partito dopo [Foglio C6, A27 N.B.].

Casi (16, trovati nei gemelli del giro Q7b; per esempio X|CONG|s0|a2|L0.5|press|2|20.0|card_u|0|26.0): Velocità 2
scelta durante il Congelamento e letta a 23,95 s (memoria del Congelamento = 2, copia 0 mandata a 23,95 s con il suo
giro di conferma fino a 28,0 s); a 26,0 s, nello stesso decimo della fine del Congelamento, il tasto della Velocità 0
della finestra Telecomando. Il ripristino di fine allerta aspetta la fine del giro di conferma e parte a 28,0 s (A27
N.B. «PUO' PARTIRE FINO A CIRCA 5 SECONDI DOPO IL SUO TIMING»); il Rimando della Scelta, 1 s dopo il tasto, non vede
nessun comando in viaggio (la copia 0 è già arrivata) e si ferma. La variabile ``scelta_fine_congelamento`` del ramo
«Congelamento OFF» prendeva la Velocità 0 solo scelta dopo l'ora esatta della fine: il tasto dello stesso decimo
restava fuori e il ripristino rimetteva la velocità memorizzata (finale 2, atteso 0: A27 N.B. «UN TASTO DELLA FINESTRA
TELECOMANDO PREMUTO NELLO STESSO ISTANTE IN CUI PARTE IL RIPRISTINO DI FINE ALLERTA INVECE VALE, PER TUTTE LE ALLERTE E
ANCHE CON LA VELOCITA' DELL'ALLERTA (CONTA L'ULTIMO TASTO PREMUTO)»). Con il ripristino nello stesso istante il Rimando
lo vedeva in viaggio e rimandava la Velocità 0 (finale 0). Dalla Q8 la Velocità 0 del tasto dello stesso decimo della
fine diventa la memoria e il ripristino la rimette lui.

Le prove con «rilievo» nel nome falliscono sulla 8ab3937 (codice prima della Q8, con questo file copiato nella sua
cartella tests) e passano dopo; quelle con «regola» passano prima e dopo.
"""

from __future__ import annotations

import math
import time

import pytest
from homeassistant.core import HomeAssistant

from .test_v10312_rimando import Contesto, TimerDelMotore, _rendi, modelli_nativi
from .test_v10313_osservazioni import _esegui_trigger, _passo
from .test_v10315_congelamento_tasto_prima import COMANDO, DURATA, SOGLIA_GELO, _fine_congelamento

PASSO = "Ultima Scelta di Velocità dell'Utente registrata dopo l'inizio del Congelamento"


def _fine_con_scelta(hass: HomeAssistant, memoria: int, codice: int, dopo: float, fonte: str = "scheda",
                     centesimi: float = 0.04) -> dict[str, str]:
    """Fine del Congelamento (aiuto di ``test_v10315_congelamento_tasto_prima``) con l'ora esatta della fine
    ``centesimi`` secondi dopo un decimo tondo (al massimo 0,04: arrotondata, è lo stesso decimo) e l'Ultima Scelta ``codice`` (fonte ``fonte``) ``dopo`` secondi
    dopo il decimo della fine (0: nello stesso decimo, che l'Ultima Scelta scrive arrotondato, quindi prima dell'ora
    esatta della fine)."""
    decimo = math.floor(time.time() * 10) / 10 - 1.0
    stati = _fine_congelamento(hass, memoria, codice, -DURATA, fonte)
    hass.states.async_set(SOGLIA_GELO, "Si")
    hass.states.async_set(SOGLIA_GELO, "No", timestamp=decimo + centesimi)
    stati[SOGLIA_GELO] = "No"
    stati["input_text.vmc_master_ultima_scelta_utente"] = f"0000{codice}|{round(decimo + dopo, 1)}|{fonte}"
    return stati


@pytest.mark.parametrize("memoria", [1, 2, 3, 6])
@pytest.mark.parametrize("centesimi", [0.0, 0.02, 0.04])   # ora esatta della fine nello stesso decimo (arrotondato)
async def test_rilievo_q8b1_tasto_0_nello_stesso_decimo_della_fine(hass: HomeAssistant, memoria: int,
                                                                    centesimi: float) -> None:
    """Tasto della Velocità 0 nello stesso decimo della fine: il ripristino manda la Velocità 0 (sulla base: la
    velocità memorizzata)."""
    stati = _fine_con_scelta(hass, memoria, 0, 0.0, centesimi=centesimi)
    assert (await _esegui_trigger(hass, "Congelamento OFF", stati))[:1] == [COMANDO[0]]


@pytest.mark.parametrize(("nome", "codice", "dopo", "fonte", "atteso"), [
    # tasto della Velocità 0 nel decimo prima della fine: scelta durante il Congelamento, non cambia nulla
    ("tasto_0_prima", 0, -0.1, "scheda", 2),
    # tasto della Velocità 0 dopo il decimo della fine: la Velocità 0 (come prima)
    ("tasto_0_dopo", 0, 0.1, "scheda", 0),
    # Velocità 0 dall'App letta nello stesso decimo della fine: scelta nell'allerta, non cambia nulla
    ("app_0_stesso_decimo", 0, 0.0, "lettura", 2),
    # Velocità 0 dall'App letta dopo il decimo della fine: la Velocità 0 (come prima)
    ("app_0_dopo", 0, 0.1, "lettura", 0),
    # tasto di un'altra velocità nello stesso decimo della fine: la sua velocità (come prima)
    ("tasto_3_stesso_decimo", 3, 0.0, "scheda", 3),
])
async def test_regola_q8b1_altre_scelte_alla_fine(hass: HomeAssistant, nome: str, codice: int, dopo: float, fonte: str,
                                                  atteso: int) -> None:
    stati = _fine_con_scelta(hass, 2, codice, dopo, fonte)
    assert (await _esegui_trigger(hass, "Congelamento OFF", stati))[:1] == [COMANDO[atteso]], nome


@pytest.mark.parametrize(("caso", "codice", "dopo", "fonte", "atteso"), [
    ("rilievo_tasto_0_stesso_decimo", 0, 0.0, "scheda", "0"),
    ("regola_tasto_0_prima", 0, -0.1, "scheda", ""),
    ("regola_app_0_stesso_decimo", 0, 0.0, "lettura", ""),
    ("regola_tasto_0_dopo", 0, 0.1, "scheda", "0"),
])
async def test_q8b1_variabile_uguale_nel_motore_nativo(hass: HomeAssistant, caso: str, codice: int, dopo: float,
                                                       fonte: str, atteso: str) -> None:
    """La variabile ``scelta_fine_congelamento`` resa da Home Assistant e dal codice tradotto della modalità nativa
    (sulla base il «rilievo» dà «»)."""
    stati = _fine_con_scelta(hass, 2, codice, dopo, fonte)
    for entita, stato in stati.items():
        if entita != SOGLIA_GELO:
            hass.states.async_set(entita, stato)
        if entita.startswith("input_boolean."):
            hass.states.async_set(entita.replace("input_boolean.", "binary_sensor."), stato)
    testo = _passo(PASSO)["variables"]["scelta_fine_congelamento"]
    assert _rendi(hass, testo, {}).strip() == atteso, caso
    (funzione,) = [f for f in vars(modelli_nativi).values() if (getattr(f, "sorgente", None) or "").strip() == testo.strip()]
    contesto = Contesto(hass)
    contesto.timer = TimerDelMotore(contesto, {})
    try:
        assert funzione(contesto, {}).strip() == atteso, caso
    finally:
        contesto.timer.ferma()


def test_rilievo_q8b1_testi() -> None:
    """La regola nella descrizione del passo e nel commento della variabile; nessun entity_id nella descrizione."""
    passo = _passo(PASSO)
    assert "s[2] == 'scheda' and (ora - (as_timestamp(fine.last_changed, 0) | round(1))) | round(1) >= 0" in \
        passo["variables"]["scelta_fine_congelamento"]
    alias = " ".join(passo["alias"].split())
    assert "anche premuto nello stesso decimo di secondo della fine: vale come premuto dopo" in alias
    assert "input_boolean." not in alias and "vmc_master_" not in alias
