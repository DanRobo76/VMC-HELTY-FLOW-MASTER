"""10.3.15, giro 18 del controllo completo (agente g18-c): QC5 A con il comando d'avvio degli Inquinanti ripetuto.

11 casi C|CO2|s3|a2|L3.7|card_u|0|17.0|press|1|19.0 … |20.0 (sbagliati nel controllo completo del codice 027095c e
sulla base dc0c389, giusti sul codice del giro 13): VMC lenta a Velocità 3, Velocità 0 dalla finestra Telecomando a
17,0 s (1 s prima dello scadere dell'attesa dell'avvio degli Inquinanti), Velocità 1 dal telecomando della VMC fra 19,0
e 20,0 s, letta a 20,0 s: la rilettura allo scadere finisce con questa lettura e gli Inquinanti partono da Velocità 0
(QC5 A: la velocità allo scadere è il tasto 0 ancora in viaggio), comando d'avvio della Velocità 1 a 20,0 s; il tasto 0
arriva a 20,7 s (letto a 21,0 s). Dal giro 14 il Rimando della Scelta considera arrivato il tasto di prima appena se ne
legge la velocità e rimanda la Velocità 1 a 22,0 s: il Registro Comandi e Scelte segna l'ultimo comando della Velocità 1
a 22,0 s e la variabile ``qc6_velocita_1_cambiata`` (giro 13: «la Velocità 0 letta dopo con la Velocità 1 scelta e
registrata nello stesso decimo dell'avvio è la velocità allo scadere») non trovava più il comando d'avvio nello stesso
istante dell'avvio: prendeva la Velocità 0 per un'altra velocità scelta durante l'allerta e la Velocità 1 restava anche
a fine allerta. Con QC5 A la Velocità 1 scelta dopo lo scadere conta dopo l'avvio, dove è la velocità dell'allerta e non
cambia nulla: a fine allerta torna la Velocità 0 (Foglio Logiche A27 N.B., E6).

Prove con il modello reso da Home Assistant e dal codice tradotto della modalità nativa (devono dare lo stesso
risultato). Sulla base dc0c389 le prove «rilievo» falliscono, le prove «controllo» passano.
"""

from __future__ import annotations

import time

import pytest
from homeassistant.core import HomeAssistant

from .test_b35_allerte import PARTENZA, SPIA_CO2, V1_PDR
from .test_v10312_rimando import _rendi
from .test_v10313_osservazioni import _comuni, _letture, _passo
from .test_v10313_registro import SCELTA
from .test_v10315_giro12_qc6_conferma import _metti

LETTURE = "input_text.vmc_master_ultime_letture_velocita"
COMANDI = "input_text.vmc_master_ultimi_comandi_automazione"
IN_VIAGGIO = "input_text.vmc_master_comandi_in_viaggio"


def _stati(adesso: float, scelta: str, letture: dict[str, float], comando_1: float, viaggio: str) -> dict[str, str]:
    """Inquinanti partiti da Velocità 0 ``adesso`` (memoria della ripresa a Velocità 0 accesa allora); ``scelta`` =
    «codice|secondi|fonte»; ``letture`` e ``comando_1`` (ultimo comando della Velocità 1 nel Registro) in secondi dopo
    l'avvio; ``viaggio`` = la lista dei comandi in viaggio (latenza in testa, ``@t`` = secondi dopo l'avvio)."""
    codice, secondi, fonte = scelta.split("|")
    viaggio = "|".join(v if "@" not in v else f"{v.split('@')[0]}@{round(adesso + float(v.split('@')[1]), 1)}"
                       for v in viaggio.split("|"))
    return {**_comuni("Velocità 1"), SPIA_CO2: "on", PARTENZA: "on", V1_PDR: "on",
            SCELTA: f"{codice}|{round(adesso + float(secondi), 1)}|{fonte}",
            LETTURE: _letture(**{k: round(adesso + v, 1) for k, v in letture.items()}),
            COMANDI: _letture(v1=round(adesso + comando_1, 1)), IN_VIAGGIO: viaggio}


CASI = {
    # rilievo (gli 11 casi, stato a 31,95 s): Velocità 1 letta all'avvio (20,0 s), tasto 0 di prima letto 1,0 s dopo,
    # Velocità 1 rimandata dal Rimando della Scelta 2,0 s dopo l'avvio, letta a 3,95 s; la VMC era a Velocità 3
    "rimandata_dopo_lo_zero": ("00001|0.0|lettura", {"v0": 1.0, "v1": 4.0, "v3": -26.0}, 2.0, "4.0|1@2.0", "False"),
    # rilievo: lo stesso con l'ultimo comando della Velocità 1 ripetuto più tardi (ciclo di conferma)
    "ripetuta_piu_tardi": ("00001|0.0|lettura", {"v0": 1.0, "v1": 4.0, "v3": -26.0}, 6.0, "4.0|1@6.0", "False"),
    # controllo: Velocità 0 letta prima dell'avvio (la VMC era ferma prima della scelta della Velocità 1)
    "zero_prima_dell_avvio": ("00001|0.0|lettura", {"v0": -0.5, "v1": 4.0, "v3": -26.0}, 2.0, "4.0", "True"),
    # controllo: tasto 1 premuto dopo l'avvio (non nello stesso decimo), Velocità 0 letta dopo: come il giro 13
    "tasto_1_dopo_l_avvio": ("00001|0.6|scheda", {"v0": 1.0, "v1": 2.0, "v3": -26.0}, 1.5, "1.3", "True"),
    # controllo: un'altra velocità (3) letta dopo l'avvio, prima della Velocità 1: resta una velocità cambiata
    "altra_velocita_dopo_l_avvio": ("00001|0.0|lettura", {"v0": 1.0, "v3": 2.5, "v1": 6.0, "v6": -26.0}, 4.0,
                                    "4.0", "True"),
}


@pytest.mark.parametrize("caso", list(CASI))
async def test_qc6_con_il_comando_d_avvio_ripetuto(hass: HomeAssistant, caso: str) -> None:
    scelta, letture, comando_1, viaggio, atteso = CASI[caso]
    adesso = round(time.time(), 1) - 40
    _metti(hass, PARTENZA, "on", adesso)     # prima: lo stato «on» rimesso dopo non cambia l'ora del cambio
    for entita, stato in _stati(adesso, scelta, letture, comando_1, viaggio).items():
        _metti(hass, entita, stato)
    passo = _passo("Punto QC6")
    assert _rendi(hass, passo["variables"]["qc6_velocita_1_cambiata"], {"qc6": "A"}).strip() == atteso, caso


def test_rilievo_testo_della_variabile() -> None:
    """La frase del giro 18 è nel commento e nella descrizione del passo della QC6."""
    passo = _passo("Punto QC6")
    assert "avvio_ripetuto" in passo["variables"]["qc6_velocita_1_cambiata"]
    assert "anche se poi il Registro segna una sua ripetizione" in passo["alias"]
