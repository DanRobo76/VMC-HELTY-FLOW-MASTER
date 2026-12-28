"""Quattro scelte Q5b (F1, 19 casi del primo giro a quattro scelte di GitHub ancora sbagliati sul codice 80543a3): un
tasto della finestra Telecomando (o una scelta) nello stesso decimo della memoria dell'Umidità conta come dopo la
memoria (Automazione VMC Master, variabili ``velocita_tenuta`` e ``scelta_prima_della_velocita_1``: confronti con
``ns.da``, l'ora da cui conta la memoria, arrotondati al decimo; prima ``0 < ns.da < ts``, ``ns.da < p[1]`` e
``ns.t > ns.da`` in virgola mobile).

Caso tipo ``T4|UMID|s0|a6|L0.5|press|6|44.0|card_u|1|50.9|card_u|0|58.0|press|6|58.9``. Foglio Logiche A21 (Umidità
da Velocità 0: «LA NUOVA VELOCITA' VIENE MEMORIZZATA DOPO 4 SECONDI»; un tasto conta anche se non letto) e conferma C1
(stesso istante = stesso decimo). La copia di ``qc2_velocita_scelta_prima`` non cambia (avviso del giro Q4b). La prova è
sul testo del package; fallisce sul codice 80543a3 e passa dopo.
"""

from __future__ import annotations

from pathlib import Path

PKG = Path(__file__).parent.parent / "custom_components" / "vmc_master" / "package"


def test_rilievo_confronti_al_decimo() -> None:
    testo = (PKG / "vmc_master_automazione.txt").read_text(encoding="utf-8")
    assert testo.count("(ts >= fine or ns.da > 0 and (ts - ns.da) | round(1) >= 0)") == 2
    assert testo.count("0 < ns.da < ts)") == 0
    assert testo.count("((p[1] | float(0)) - ns.da) | round(1) >= 0") == 2
    assert testo.count("ns.da < p[1] | float(0)") == 1          # qc2_velocita_scelta_prima, non cambiata
    assert testo.count("ns.mem > 0 and (ns.t - ns.da) | round(1) >= 0)") == 1
    assert testo.count("ns.mem > 0 and ns.t > ns.da)") == 0
