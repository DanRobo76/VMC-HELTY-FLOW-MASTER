"""10.3.15, giro 14 (g14-c, Classe C del controllo completo): Rimando della Scelta con il tasto della finestra
Telecomando di prima ancora in viaggio (G1a/G1b del giro 8): l'attesa del suo arrivo finisce appena Home Assistant legge
la velocità del tasto.

Foglio Logiche A27 N.B. «UNA VELOCITA' SCELTA MENTRE UN COMANDO ... E' ANCORA IN VIAGGIO ... NON VIENE CANCELLATA:
QUANDO IL COMANDO E' ARRIVATO LA SCELTA VIENE RIMANDATA»; F6 «SE DURANTE L'ALLERTA SI CAMBIA VELOCITA', LA VMC VIENE
RIPORTATA A VELOCITA' 0 E LA NUOVA VELOCITA' VIENE MEMORIZZATA» (16 s); E6 e A27 «GLI INQUINANTI ANCORA PRESENTI, CHE
RIAVVIANO A VELOCITA' 1 (TIMING 8 SECONDI) LA VMC FERMATA A VELOCITA' 0».

Gruppi COMB (144 id, es. C|PDR|s0|a2|L3.7|press|1|26.5|card_u|3|27.1) e DUR (36 id ancora sbagliati sulla base a430692,
es. C|CO2|s3|a2|L3.7|card_u|1|18.5|press|0|18.6): una velocità scelta dall'App letta mentre il tasto della finestra
Telecomando (altra velocità, premuto prima o subito dopo) è ancora in viaggio. Il Rimando aspettava sempre 8 secondi
dall'invio del tasto, anche con il tasto già arrivato e letto: la VMC restava alla velocità del tasto per altri 2-7
secondi, e ogni lettura nuova faceva ripartire l'attesa dell'allerta (memoria del Lim. Δ PdR 16 s, riavvio degli
Inquinanti 8 s), che finiva dopo il rientro del sensore (VMC ancora alla velocità scelta invece che a 0, o ancora a 0
invece che a Velocità 1). Correzione (Rimando della Scelta, `vmc_master.yaml`): l'invio del tasto di prima esce da
``invio_in_viaggio`` (variabile nuova ``invio_tasto_di_prima``); nell'attesa (``until``) e nella condizione dopo
l'attesa (variabile ``ultimo``) conta solo finché Home Assistant non legge la velocità del tasto dopo la scelta
(``tasto_arrivato``). Gli altri comandi in viaggio si aspettano come prima (8 secondi dall'ultimo invio: il loro ciclo
di conferma li può ripetere; il tasto della finestra Telecomando no).

Prove con i modelli resi da Home Assistant e dal codice tradotto della modalità nativa (devono dare lo stesso
risultato). Sulla base a430692 falliscono le prove «rilievo» (l'attesa continua fino a 8 secondi dall'invio del tasto);
passano le prove «controllo».
"""

from __future__ import annotations

import time

import pytest
from homeassistant.core import HomeAssistant

from .test_v10312_rimando import _rendi, _rimando, _Stato
from .test_v10315_qc2_qc5 import COMANDI, _metti, _ore

# Unione Q9U: il tempo fermo (tests/conftest.py, ora_ferma): gli stati con l'ora di adesso e le condizioni con
# now() resi subito dopo si guardano nello stesso istante, su ogni macchina (con now() 0,5 s avanti, come su una
# macchina lenta, l'aiutante _caso, usato anche da test_q5b_fc, faceva fallire là il controllo a 0,5 s dagli
# 8 s; qui i bordi sono a 0,2 s)
pytestmark = pytest.mark.usefixtures("ora_ferma")

LETTA = "sensor.vmc_master_status_ventola_lettura_codice_interpretato"
NOMI = ["Velocità 0", "Velocità 1", "Velocità 2", "Velocità 3", "Velocità 4", "Iperventilazione", "Notturna",
        "Free Cooling"]


def _attesa() -> dict:
    (passo,) = [p for p in _rimando()["actions"] if "Attesa dell'arrivo del comando in viaggio" in p.get("alias", "")]
    return passo


def _variabili_della_scelta() -> dict:
    """Le variabili del Rimando calcolate alla scelta (il passo con ``invio_in_viaggio``)."""
    (passo,) = [p for p in _rimando()["actions"] if "variables" in p and "invio_in_viaggio" in p["variables"]]
    return passo["variables"]


def _caso(hass: HomeAssistant, tasto: int, invio_tasto: float, scelta: int, letta: int, letta_da: float,
          comandi: dict[str, float] | None = None, in_viaggio: list[int] | None = None,
          giro: int = 5) -> tuple[bool, float]:
    """Scelta dall'App ``scelta`` letta ora - 5 s dopo il tasto ``tasto`` premuto ``invio_tasto`` s prima della
    lettura (mai letto); la VMC è letta ``letta`` da ``letta_da`` s rispetto a ora; ``comandi``: ultimi comandi
    dell'automazione (secondi rispetto a ora). Ritorna (fine dell'attesa, ``ultimo`` dopo l'attesa) con le variabili
    del Rimando calcolate dal package (``invio_in_viaggio`` e, se c'è, ``invio_tasto_di_prima``)."""
    ora = round(time.time(), 1)
    ts = round(ora - 5.0, 1)
    _metti(hass, COMANDI, _ore(ora, comandi or {}))
    _metti(hass, LETTA, NOMI[letta], ora + letta_da)
    trigger = {"from_state": _Stato(f"0000{tasto}|{ts - invio_tasto:.1f}|scheda"),
               "to_state": _Stato(f"0000{scelta}|{ts:.1f}|lettura")}
    valori = {"trigger": trigger, "codice": f"0000{scelta}", "indice": scelta, "ts_scelta": ts,
              "tasto_prima_in_viaggio": str(tasto), "in_viaggio": in_viaggio or [], "pari_alla_scelta": [],
              "nuovi": [], "nuovi_in_viaggio": [], "repeat": {"index": giro}}
    # tre scelte T1 (f3, gruppo B): ``invio_tasto_ripetuto`` (variabile del Rimando: invio del tasto ripetuto con la
    # velocità della scelta di prima ancora in viaggio; qui nessuno: 0) serve a ``invio_tasto_di_prima``
    valori["invio_tasto_ripetuto"] = float(_rendi(hass, _rimando()["variables"]["invio_tasto_ripetuto"], valori).strip())
    alla_scelta = _variabili_della_scelta()
    for nome in ("invio_in_viaggio", "invio_tasto_di_prima"):
        if nome in alla_scelta:
            valori[nome] = float(_rendi(hass, alla_scelta[nome], valori).strip())
    attesa = _attesa()
    fine = _rendi(hass, attesa["repeat"]["until"][0]["value_template"], valori).strip() == "True"
    (dopo,) = [p for p in _rimando()["actions"] if "variables" in p and "ultimo" in p["variables"]
               and "attesi" in p["variables"]]
    ultimo = float(_rendi(hass, dopo["variables"]["ultimo"], valori).strip())
    return fine, ora - ultimo


@pytest.mark.parametrize(("nome", "tasto", "scelta", "invio_tasto", "letta_da"), [
    # C|PDR|s0|a2|L3.7|press|1|26.5|card_u|3|27.1: App 1 letta a 28,95 s, tasto 3 inviato a 27,1 s e letto a 33,95 s
    ("PdR, tasto 3 letto 5 s dopo la scelta", 3, 1, 1.9, 0.0),
    # C|CO2|s3|a2|L3.7|card_u|1|18.5|press|0|18.6: App 0 letta a 18,95 s, tasto 1 inviato a 18,5 s, letto a 23,95 s
    ("Inquinanti, tasto 1 letto 5 s dopo la scelta", 1, 0, 0.5, 0.0),
    # C|CO2|s3|a2|L0.5|press|0|24.0|card_u|1|25.6: tasto letto 1 s dopo la scelta
    ("VMC veloce, tasto letto 1 s dopo la scelta", 1, 0, 0.4, -4.0),
])
async def test_rilievo_attesa_finita_con_il_tasto_letto(hass: HomeAssistant, nome: str, tasto: int, scelta: int,
                                                        invio_tasto: float, letta_da: float) -> None:
    """Il tasto di prima è arrivato (la sua velocità è letta dopo la scelta): l'attesa finisce e la condizione dopo
    l'attesa non aspetta più l'invio del tasto (sulla base a430692 aspettava 8 s dall'invio)."""
    fine, da_ultimo = _caso(hass, tasto, invio_tasto, scelta, tasto, letta_da)
    assert fine, nome
    assert da_ultimo >= 8, nome


@pytest.mark.parametrize(("nome", "argomenti", "fine_attesa"), [
    # tasto non ancora letto: la VMC è ancora alla velocità scelta dall'App, si aspetta (5 + 1,9 < 8 s)
    ("tasto non letto", dict(tasto=3, invio_tasto=1.9, scelta=1, letta=1, letta_da=-5.0), False),
    # 8 secondi dall'invio del tasto senza leggerlo: l'attesa finisce come prima (8,2 s: con 8,0 s esatti la prova
    # dipendeva dai decimi dell'orologio e a volte falliva)
    ("8 s dall'invio del tasto", dict(tasto=3, invio_tasto=3.2, scelta=1, letta=1, letta_da=-5.0), True),
    # tasto letto ma un comando dell'automazione (Velocità 0, mandato 0,5 s prima della scelta) ancora in viaggio: si
    # aspetta il comando (5,5 < 8 s dal suo invio)
    ("comando dell'automazione in viaggio", dict(tasto=3, invio_tasto=1.9, scelta=1, letta=3, letta_da=0.0,
                                                 comandi={"v0": -5.5}, in_viaggio=[0]), False),
    # VMC letta a un'altra velocità (né la scelta né il tasto): il tasto non risulta arrivato, si aspetta
    ("altra velocità letta", dict(tasto=3, invio_tasto=1.9, scelta=1, letta=6, letta_da=0.0), False),
])
async def test_controllo_attesa_come_prima(hass: HomeAssistant, nome: str, argomenti: dict, fine_attesa: bool) -> None:
    fine, _ = _caso(hass, **argomenti)
    assert fine is fine_attesa, nome


async def test_controllo_senza_tasto_di_prima(hass: HomeAssistant) -> None:
    """Nessun tasto di prima in viaggio (-1): l'attesa dipende solo dai comandi dell'automazione, come prima."""
    ora = round(time.time(), 1)
    ts = round(ora - 5.0, 1)
    _metti(hass, COMANDI, _ore(ora, {"v0": -6.0}))
    _metti(hass, LETTA, NOMI[0], ora)
    valori = {"trigger": {"from_state": _Stato(f"00001|{ts - 10:.1f}|lettura"), "to_state": _Stato(f"00001|{ts:.1f}|lettura")},
              "codice": "00001", "indice": 1, "ts_scelta": ts, "tasto_prima_in_viaggio": "-1", "in_viaggio": [0],
              "pari_alla_scelta": [], "nuovi": [], "nuovi_in_viaggio": [], "repeat": {"index": 5}}
    # tre scelte T1 (f3, gruppo B): ``invio_tasto_ripetuto`` (variabile del Rimando: invio del tasto ripetuto con la
    # velocità della scelta di prima ancora in viaggio; qui nessuno: 0) serve a ``invio_tasto_di_prima``
    valori["invio_tasto_ripetuto"] = float(_rendi(hass, _rimando()["variables"]["invio_tasto_ripetuto"], valori).strip())
    alla_scelta = _variabili_della_scelta()
    for nome in ("invio_in_viaggio", "invio_tasto_di_prima"):
        if nome in alla_scelta:
            valori[nome] = float(_rendi(hass, alla_scelta[nome], valori).strip())
    assert round(valori["invio_in_viaggio"], 1) == round(ora - 6.0, 1)
    fine = _rendi(hass, _attesa()["repeat"]["until"][0]["value_template"], valori).strip() == "True"
    assert fine is False
