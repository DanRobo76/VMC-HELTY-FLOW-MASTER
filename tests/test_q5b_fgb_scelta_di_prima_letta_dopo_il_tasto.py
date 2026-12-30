"""Quattro scelte Q5b (FG-b, 2 casi del primo giro a quattro scelte di GitHub ancora sbagliati sul codice 80543a3): la
scelta di prima del Registro letta dopo il tasto della finestra Telecomando che è l'ultima scelta (ramo T2 R2-B del
Registro: velocità letta con il tasto ancora in viaggio, scelta prima del tasto) è la velocità scelta prima anche se la
sua ora viene dopo quella del tasto; le letture dopo di lei sono arrivi di tasti, non scelte. Automazione VMC Master,
variabile ``qc2_velocita_scelta_prima`` (memoria della velocità di avvio, QC2 A). Le due copie della stessa condizione
in ``velocita_tenuta`` e ``scelta_prima_della_velocita_1`` restano come prima: lì una lettura dopo la scelta di prima
fuori dal tempo dei comandi dell'automazione è una scelta (Quattro scelte Q1 F6, ``tests/test_q1_tenuta_arrivo_dopo_app.py``).

Caso ``T4|UMID|s0|a6|L3.7|press|1|44.0|card_u|3|51.1|card_u|6|52.2|press|0|52.7``: tasto 3 a 51,1, tasto 6 (velocità di
avvio) a 52,2, Velocità 0 dall'App letta a 53,0 con i due tasti in viaggio (scelta di prima ``00000|…|lettura``, il
tasto 6 resta l'ultima scelta); il tasto 3 arriva a 54,8 (letto a 55,0), il tasto 6 a 55,9. Alla memoria della
velocità di avvio (QC2 A) si memorizzava la Velocità 3 (l'arrivo del tasto 3) e a fine Umidità la VMC andava a 3,
atteso 0. Foglio Logiche A27 N.B. (la VMC esegue in ordine), T2 R2-B, QC2 A. La prova è sul testo del package; fallisce
sul codice 80543a3 e passa dopo.
"""

from __future__ import annotations

from pathlib import Path

PKG = Path(__file__).parent.parent / "custom_components" / "vmc_master" / "package"
# Quattro scelte Q10 (Q10A-2): anche la scelta di prima letta nello stesso decimo del tasto («>= 0»; prima «> 0», solo
# dopo: T4|UMID|s0|a6|L3.7|press|0|44.0|card_u|0|50.2|card_u|6|53.9|press|1|54.0 finiva a 0, atteso 1)
R2B = "p[2] == 'lettura' and s[2] == 'scheda' and ((p[1] | float(0)) - ts) | round(1) >= 0"


def test_rilievo_memoria_della_velocita_di_avvio() -> None:
    testo = (PKG / "vmc_master_automazione.txt").read_text(encoding="utf-8")
    assert testo.count(R2B) == 1
    assert testo.count("((p[1] | float(0)) - ts) | round(1) == 0 or " + R2B + ") -%}{%- set ns.i = p[0] | int -%}{%- endif -%}") == 1
