"""Quattro scelte Q5b (FI, 34 casi del primo giro a quattro scelte di GitHub ancora sbagliati sul codice 80543a3):
l'Umidità partita in moto (aiutante ``input_text.vmc_master_avvio_umidita_in_moto`` con l'ora dell'avvio) non è «da
Velocità 0» per la sola memoria QC2 della velocità scelta prima (Automazione VMC Master: ``da_0`` nell'attesa dei
trigger «Umidità ON a Vel. X», 8 copie, e nella variabile ``umidita_partita_in_moto``).

Caso tipo ``T4|UMID|s3|a6|L0.5|press|0|44.0|press|1|50.8|press|0|56.9|card_u|6|59.9``: Umidità partita in moto a
Velocità 3, Velocità 0 memorizzata, la memoria QC2 faceva valere la regola dell'Umidità partita da 0 («la velocità di
avvio non cambia nulla», A21 solo «SE L'UMIDITA' HA AVVIATO LA VMC DA VELOCITA' 0»). La prova è sul testo del package
(9 copie); fallisce sul codice 80543a3 e passa dopo.
"""

from __future__ import annotations

from pathlib import Path

PKG = Path(__file__).parent.parent / "custom_components" / "vmc_master" / "package"


def test_rilievo_nove_copie() -> None:
    testo = (PKG / "vmc_master_automazione.txt").read_text(encoding="utf-8")
    nuova = ("or nq.qc2 and not (t0 > 0 and (states('input_text.vmc_master_avvio_umidita_in_moto') | float(0) - t0)"
             " | abs <= 1))")
    assert testo.count(nuova) == 9
    assert testo.count("(t_m0 < t0 + 1 or nq.qc2) -%}") == 0
