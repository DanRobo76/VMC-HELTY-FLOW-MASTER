"""Quattro scelte Q5b (FA-T, 2 casi della famiglia FA con il tasto durante l'attesa): nella velocità tenuta e nella
scelta prima della Velocità 1 (Automazione VMC Master, variabili ``velocita_tenuta`` e
``scelta_prima_della_velocita_1``) la scelta di prima letta nello stesso decimo dell'ultima scelta conta come letta
dopo di lei (``((pl[1] | float(0)) - ts) | round(1) >= 0``; prima ``pl[1] | float(0) > ts``, in virgola mobile).

Caso ``T4|UMID|s0|a6|L3.7|press|0|44.0|press|1|50.2|press|0|56.3|card_u|6|56.9`` (e il gemello con il tasto a 57,0).
Conferma C1: «stesso istante» = stesso decimo di secondo. La prova è sul testo del package (2 copie); fallisce sul
codice 80543a3 e passa dopo.
"""

from __future__ import annotations

from pathlib import Path

PKG = Path(__file__).parent.parent / "custom_components" / "vmc_master" / "package"


def test_rilievo_stesso_decimo_nelle_due_copie() -> None:
    testo = (PKG / "vmc_master_automazione.txt").read_text(encoding="utf-8")
    assert testo.count("((pl[1] | float(0)) - ts) | round(1) >= 0 and ts > 0") == 2
    assert testo.count("pl[1] | float(0) > ts > 0") == 0
