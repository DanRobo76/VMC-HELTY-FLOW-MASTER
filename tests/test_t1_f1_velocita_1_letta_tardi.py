"""Tre scelte, giro T1 (agente f1), gruppo C del rapporto g1-inq (63 casi della Classe T): la Velocità 1 cambiata
(punto QC6, scelta A) letta tardi, non ancora memorizzata al comando di fine degli Inquinanti.

Caso guida: ``T|CO2|s0|a2|L0.5|press|0|24.0|card_u|3|36.0|card_u|1|40.3``. VMC ferma, Inquinanti partiti da Velocità 0
(comando d'avvio della Velocità 1 a 18,0 s), Velocità 0 dall'App a 24,0 s (gli Inquinanti la riavviano a Velocità 1 a
32,0 s, Foglio Logiche F6), Velocità 3 dalla finestra Telecomando a 36,0 s (letta a 37,0 s), Velocità 1 dalla finestra
Telecomando a 40,3 s, prima del rientro (42,0 s): la VMC è a Velocità 3, la Velocità 1 è una velocità cambiata
(Foglio Logiche E6: «CON LA VMC A UN'ALTRA VELOCITA' O FERMA LA VELOCITA' 1 E' UNA VELOCITA' CAMBIATA, MEMORIZZATA E
MANTENUTA ANCHE A FINE ALLERTA»). Home Assistant legge la Velocità 1 solo a 43,95 s: la memoria degli 8 secondi
(trigger «spia_velocita_1_inquinanti_co2_voc», 8 s dopo la lettura) scatterebbe a 51,95 s, dopo il comando di fine
(50,0 s). Alla fine degli Inquinanti la Velocità 1 risultava la velocità degli Inquinanti partiti da Velocità 0
(«Partenza e Ritorno a Velocità 0» accesa) e la VMC tornava a Velocità 0; il Foglio vuole la Velocità 1 (E6, e A27 N.B.
«UNA VELOCITA' SCELTA DALL'APP AIR GUARD O DAL TELECOMANDO DELLA VMC CONTA DAL MOMENTO IN CUI E' SCELTA, ANCHE SE HOME
ASSISTANT LA LEGGE DOPO»). Lo stesso con la scelta dall'App (fonte lettura) letta tardi.

Correzione (``vmc_master_automazione.txt``, fine degli Inquinanti): la variabile nuova
``velocita_1_cambiata_non_memorizzata`` (lo stesso controllo di ``qc6_velocita_1_cambiata`` della memoria della
Velocità 1, con la scelta prima del rientro e la Velocità 1 letta da non più del TIMING della memoria) e la condizione
del ramo «Velocità cambiata dall'utente durante l'attesa della fine» che la tiene come una scelta: resta la Velocità 1,
nessun ripristino, memorie Inquinanti spente.

Prove con il modello reso da Home Assistant e dal codice tradotto della modalità nativa (devono dare lo stesso
risultato). Sulla base cca51da le prove della variabile falliscono tutte (la variabile non c'è) e quella «rilievo» della
condizione fallisce; le prove «regola» della condizione passano prima e dopo.
"""

from __future__ import annotations

import time

import pytest
from homeassistant.core import HomeAssistant

from .test_b35_allerte import LETTURA, PARTENZA, SPIA_CO2, V1_PDR
from .test_v10312_rimando import _automazione, _rendi
from .test_v10313_osservazioni import ALLERTA_CO2, ALLERTA_VOC, _comuni, _letture, _passo
from .test_v10313_registro import SCELTA
from .test_v10314_rimando_registro import _cerca
from .test_v10315_giro12_qc6_conferma import _metti

LETTURE = "input_text.vmc_master_ultime_letture_velocita"
COMANDI = "input_text.vmc_master_ultimi_comandi_automazione"
IN_VIAGGIO = "input_text.vmc_master_comandi_in_viaggio"
RAMO = "Velocità cambiata dall'utente durante l'attesa della fine dell'allerta Inquinanti"


def _comandi(comandi: dict[str, float], decisioni: dict[str, float]) -> str:
    """Registro Comandi e Scelte a 16 campi: l'ultimo comando dell'automazione di ogni velocità (v0 … v7, Rimando della
    Scelta compreso) e l'ora della decisione dell'automazione (0 quando il comando ripete l'ultima scelta)."""
    return "|".join([str(comandi.get(f"v{i}", 0.0)) for i in range(8)]
                    + [str(decisioni.get(f"v{i}", 0.0)) for i in range(8)])


def _variabile() -> str:
    trovato = _cerca(_automazione()["actions"], lambda d: "velocita_1_cambiata_non_memorizzata" in d
                     and "vel_fine_inquinanti" in d)
    assert trovato is not None, "manca la variabile «velocita_1_cambiata_non_memorizzata» della fine degli Inquinanti"
    return str(trovato["velocita_1_cambiata_non_memorizzata"])


# stato al comando di fine degli Inquinanti (secondi prima di adesso = 50,0 s del caso): avvio degli Inquinanti
# («Partenza e Ritorno a Velocità 0» accesa), scelta («codice|secondi|fonte»), ultime letture, ultimi comandi e
# decisioni dell'automazione, ultima lettura della Velocità 1 (cambio del sensore), rientro, atteso
GUIDA = dict(inizio=-32.0, scelta="00001|-9.7|scheda", letture={"v0": -26.0, "v3": -13.0, "v1": -6.0},
             comandi={"v1": -18.0}, decisioni={"v1": -18.0}, lettura_1=-6.05, rientro=-8.0, partenza="on")
APP = dict(inizio=-32.0, scelta="00001|-17.0|lettura", letture={"v0": -11.0, "v1": -7.0},
           comandi={"v0": -24.0, "v1": -11.0}, decisioni={"v1": -11.0}, lettura_1=-7.0, rientro=-8.0, partenza="on")
CASI = {
    # rilievo (caso guida): Velocità 1 dalla finestra Telecomando con la VMC a 3, letta 6,05 s prima del comando di fine
    "rilievo_tasto_letto_tardi": (GUIDA, "A", "True"),
    # rilievo: T|CO2|s0|a2|L3.7|card_u|0|24.0|card_u|0|31.0|press|1|32.8 (VMC lenta): Velocità 1 dall'App letta a
    # 33,0 s con la VMC ferma, Velocità 0 di prima letta a 39,0 s, riavvio a 39,0 s letto a 43,0 s
    "rilievo_app_letta_tardi": (APP, "A", "True"),
    # regola: Velocità 1 letta da più del TIMING della memoria (8 s): la memoria è già scattata (ramo QC6)
    "regola_memoria_gia_scattata": ({**GUIDA, "lettura_1": -8.5}, "A", "False"),
    # regola: QC6 B, la Velocità 1 torna alla memoria dell'avvio da 0
    "regola_qc6_b": (GUIDA, "B", "False"),
    # regola: Velocità 1 scelta dopo il rientro: è la Velocità 1 scelta nell'attesa (velocita_1_scelta_nell_attesa)
    "regola_scelta_dopo_il_rientro": ({**GUIDA, "scelta": "00001|-7.5|scheda"}, "A", "False"),
    # regola: tasto nello stesso decimo del rientro: scelto nell'attesa (velocita_1_scelta_nell_attesa, A28 N.B.)
    "regola_tasto_nel_decimo_del_rientro": ({**GUIDA, "scelta": "00001|-8.0|scheda"}, "A", "False"),
    # regola: Velocità 1 scelta col comando di riavvio della Velocità 1 in viaggio (VMC ferma, letta a 0 mezzo
    # secondo prima del riavvio): non cambia nulla, a fine allerta torna la Velocità 0
    "regola_comando_di_riavvio_in_viaggio": (dict(inizio=-32.0, scelta="00001|-10.0|scheda",
                                                  letture={"v0": -11.5, "v1": -7.0}, comandi={"v1": -11.0},
                                                  decisioni={"v1": -11.0}, lettura_1=-7.0, rientro=-8.0,
                                                  partenza="on"), "A", "False"),
    # regola: Inquinanti non partiti da Velocità 0 (nessun ritorno a Velocità 0)
    "regola_partenza_spenta": ({**GUIDA, "partenza": "off"}, "A", "False"),
    # regola: un'altra velocità scelta (3): non è la Velocità 1 cambiata
    "regola_altra_velocita": ({**GUIDA, "scelta": "00003|-9.7|scheda"}, "A", "False"),
}


def _imposta(hass: HomeAssistant, adesso: float, stato: dict) -> None:
    def ora(secondi: float) -> float:
        return round(adesso + secondi, 2)

    codice, secondi, fonte = stato["scelta"].split("|")
    for entita, valore in {**_comuni("Velocità 1"), SPIA_CO2: "on", V1_PDR: "on", IN_VIAGGIO: "0.5",
                           SCELTA: f"{codice}|{round(adesso + float(secondi), 1)}|{fonte}",
                           LETTURE: _letture(**{k: round(adesso + v, 1) for k, v in stato["letture"].items()}),
                           COMANDI: _comandi({k: round(adesso + v, 1) for k, v in stato["comandi"].items()},
                                             {k: round(adesso + v, 1) for k, v in stato["decisioni"].items()})}.items():
        if entita not in (PARTENZA, LETTURA, ALLERTA_CO2, ALLERTA_VOC):
            _metti(hass, entita, valore)
    _metti(hass, PARTENZA, stato["partenza"], ora(stato["inizio"]))
    _metti(hass, LETTURA, "Velocità 1", ora(stato["lettura_1"]))
    _metti(hass, ALLERTA_CO2, "Nessuna Allerta", ora(stato["rientro"]))
    _metti(hass, ALLERTA_VOC, "Nessuna Allerta", ora(-500.0))


@pytest.mark.parametrize("caso", list(CASI))
async def test_velocita_1_cambiata_non_memorizzata(hass: HomeAssistant, caso: str) -> None:
    stato, qc6, atteso = CASI[caso]
    _imposta(hass, round(time.time(), 1), stato)
    assert _rendi(hass, _variabile(), {"qc6": qc6}).strip() == atteso, caso


VARIABILI = dict(tasto_mai_letto_inquinanti="", vel_ripristino_inquinanti="Velocità 0", vel_fine_inquinanti="Velocità 1",
                 velocita_1_scelta_nell_attesa=False, velocita_1_cambiata_non_memorizzata=False, scelta_nell_attesa="")
CONDIZIONE = {
    # rilievo: Velocità 1 cambiata non ancora memorizzata, con la memoria Velocità 1 Inquinanti/PdR accesa (avvio da 0)
    # o spenta (riavvio da 0 senza memorie): resta la Velocità 1 (sulla base cca51da: ripristino della Velocità 0)
    "rilievo_resta_con_la_memoria_pdr": ({"velocita_1_cambiata_non_memorizzata": True}, "on", True),
    "rilievo_resta_senza_la_memoria_pdr": ({"velocita_1_cambiata_non_memorizzata": True}, "off", True),
    # regola: la Velocità 1 degli Inquinanti partiti da Velocità 0 non è una scelta: torna la Velocità 0
    "regola_velocita_degli_inquinanti": ({}, "on", False),
    # regola: la Velocità 1 scelta nell'attesa della fine resta (come prima)
    "regola_scelta_nell_attesa": ({"velocita_1_scelta_nell_attesa": True}, "on", True),
    # regola: con il tasto mai letto diventato la memoria il ramo non vale (come prima)
    "regola_tasto_mai_letto": ({"velocita_1_cambiata_non_memorizzata": True, "tasto_mai_letto_inquinanti": "00001"},
                               "on", False),
}


@pytest.mark.parametrize("caso", list(CONDIZIONE))
async def test_ramo_velocita_cambiata_nell_attesa(hass: HomeAssistant, caso: str) -> None:
    variabili, pdr, atteso = CONDIZIONE[caso]
    _imposta(hass, round(time.time(), 1), GUIDA)
    _metti(hass, V1_PDR, pdr)
    passo = _passo(RAMO)
    assert (_rendi(hass, passo["if"][0]["value_template"], {**VARIABILI, **variabili}).strip() == "True") is atteso, caso


def test_testo_del_ramo() -> None:
    """La variabile nuova nella descrizione del passo delle variabili e del ramo; nessun entity_id."""
    passo = _passo(RAMO)
    alias = " ".join(passo["alias"].split())
    assert ("salvo la Velocità 1 cambiata (punto QC6, scelta A: con la VMC a un'altra velocità o ferma) scelta durante "
            "l'allerta prima del rientro e letta tardi, non ancora memorizzata al comando di fine") in alias
    assert "velocita_1_cambiata_non_memorizzata" in passo["if"][0]["value_template"]
    assert "input_boolean." not in alias and "vmc_master_" not in alias
