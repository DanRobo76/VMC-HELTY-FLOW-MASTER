"""Quattro scelte Q5b (FC, 12 casi del primo giro a quattro scelte di GitHub ancora sbagliati sul codice 80543a3): nel
Rimando della Scelta, con il tasto della finestra Telecomando di prima già arrivato, i comandi dell'automazione in
viaggio mandati prima del tasto sono arrivati anche se la loro velocità non è mai stata letta (la VMC esegue in
ordine): non allungano l'attesa (``until`` dell'attesa e variabile ``ultimo``, 2 copie ciascuna). Non vale quando un
comando in viaggio ha la stessa velocità del tasto: la lettura può essere l'arrivo del comando, non del tasto
(``X|UMID|s3|a6|L3.7|card_u|0|44.0|card_u|1|46.6|card_u|0|47.9|press|6|48.1``, trovato nella non regressione: copia 0
delle 46,0 letta a 50,0 prima del tasto 0 delle 47,9; finiva a 0, atteso 6).

Caso tipo ``T4|UMID|s0|a6|L3.7|press|1|44.0|press|0|45.1|card_u|1|50.2|press|3|51.3``. Foglio Logiche A27 N.B. «UNA
VELOCITA' SCELTA MENTRE UN COMANDO DELL'AUTOMAZIONE E' ANCORA IN VIAGGIO VERSO LA VMC NON VIENE CANCELLATA: QUANDO IL
COMANDO E' ARRIVATO LA SCELTA VIENE RIMANDATA». Le prove «rilievo» falliscono sul codice 80543a3 e passano dopo; la prova
«controllo» passa sul codice 80543a3 e dopo (falliva sulla prima versione della correzione, 16a86e1).
"""

from __future__ import annotations

from pathlib import Path

import pytest
from homeassistant.core import HomeAssistant

from .test_v10315_giro14_rimando_tasto_arrivato import _caso

# Unione Q9U: il tempo fermo (tests/conftest.py, ora_ferma): gli stati con l'ora di adesso e le condizioni con
# now() resi subito dopo si guardano nello stesso istante, su ogni macchina (con now() 0,5 s avanti, come su una
# macchina lenta, test_controllo_comando_della_stessa_velocita_del_tasto falliva: comando 7,5 s fa contro 8 s)
pytestmark = pytest.mark.usefixtures("ora_ferma")

PKG = Path(__file__).parent.parent / "custom_components" / "vmc_master" / "package"


def test_rilievo_due_copie() -> None:
    testo = (PKG / "vmc_master.yaml").read_text(encoding="utf-8")
    assert testo.count("ultimo=[0 if tasto_arrivato and (tasto_prima_in_viaggio | int) not in in_viaggio and"
                       " invio_in_viaggio | float(0) <= invio_tasto_di_prima | float(0)"
                       " else invio_in_viaggio | float(0), 0 if tasto_arrivato else invio_tasto_di_prima | float(0)] | max") == 2
    assert testo.count("ultimo=[invio_in_viaggio | float(0), 0 if tasto_arrivato else invio_tasto_di_prima | float(0)]"
                       " | max") == 0
    assert testo.count("and not (tasto_arrivato and (tasto_prima_in_viaggio | int) not in in_viaggio and"
                       " (t | float(0)) <= invio_tasto_di_prima | float(0))") == 2


async def test_rilievo_comando_mandato_prima_del_tasto_arrivato(hass: HomeAssistant) -> None:
    """Comando 0 dell'automazione mandato 7,5 s fa, tasto 3 mandato 6,9 s fa e già letto, scelta 1 dall'App: il comando
    è arrivato prima del tasto, l'attesa finisce e ``ultimo`` non conta il comando (80543a3: si aspettavano 8 s dal
    comando)."""
    fine, da_ultimo = _caso(hass, tasto=3, invio_tasto=1.9, scelta=1, letta=3, letta_da=0.0, comandi={"v0": -7.5},
                            in_viaggio=[0])
    assert fine
    assert da_ultimo >= 8


async def test_controllo_comando_della_stessa_velocita_del_tasto(hass: HomeAssistant) -> None:
    """Comando 0 dell'automazione mandato 7,5 s fa, tasto 0 mandato 6,9 s fa, scelta 6 dall'App, VMC letta a 0: la
    lettura può essere l'arrivo del comando, si aspettano 8 s dal comando come prima (16a86e1: attesa finita)."""
    fine, da_ultimo = _caso(hass, tasto=0, invio_tasto=1.9, scelta=6, letta=0, letta_da=0.0, comandi={"v0": -7.5},
                            in_viaggio=[0])
    assert fine is False
    assert 7.4 <= da_ultimo <= 7.6
