"""Quattro scelte Q5b (FE, 3 casi del primo giro a quattro scelte di GitHub ancora sbagliati sul codice 80543a3): la
memoria di una velocità mai letta (ora di lettura 0 nel registro delle letture non vuoto) non vale come letta prima
dell'avvio (Automazione VMC Master: nell'attesa dei trigger «Umidità ON a Vel. X», 8 copie, e nella variabile
``umidita_partita_in_moto``; prima ``r[loop.index] | float(0) < t0`` era vero anche con 0). Con il registro tutto vuoto
(dopo un avvio di Home Assistant) resta la regola Tre scelte T2 R1-CS (8 ore a 0, prima dell'avvio:
``tests/test_t2_r1_registro_vuoto.py``).

Caso tipo ``T4|UMID|s0|a6|L3.7|card_u|3|44.0|card_u|6|45.0|press|0|52.1|press|6|58.9``. La prova è sul testo del
package (9 copie); fallisce sul codice 80543a3 e passa dopo.
"""

from __future__ import annotations

from pathlib import Path

PKG = Path(__file__).parent.parent / "custom_components" / "vmc_master" / "package"


def test_rilievo_nove_copie() -> None:
    testo = (PKG / "vmc_master_automazione.txt").read_text(encoding="utf-8")
    nuova = "or r[loop.index] | float(0) < t0 and (r[loop.index] | float(0) > 0 or r | map('float', 0) | max == 0)"
    assert testo.count(nuova) == 9
    assert testo.count("avvio or r[loop.index] | float(0) < t0\n") == 0
