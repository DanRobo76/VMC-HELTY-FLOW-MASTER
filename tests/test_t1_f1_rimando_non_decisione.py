"""Tre scelte, giro T1 (agente f1): la copia gemella, nel punto QC6 degli Inquinanti, del gruppo B2 del rapporto
g1-umid (Umidità: la lettura di una velocità scelta esclusa perché il Rimando della Scelta della stessa velocità l'aveva
ripetuta meno di 13 secondi prima).

Nella variabile ``qc6_velocita_1_cambiata`` (e nella sua copia ``velocita_1_cambiata_non_memorizzata`` della fine degli
Inquinanti) una lettura di un'altra velocità dopo la scelta della Velocità 1, o dopo il comando della Velocità 1, conta
come un passaggio della VMC a un'altra velocità (Velocità 1 cambiata, Foglio Logiche E6), salvo se è portata da un
comando dell'automazione della sua velocità: la prima parte dell'esclusione usava le ore 0-7 del Registro Comandi e
Scelte (l'ultimo comando di ogni velocità, Rimando della Scelta compreso), la seconda parte già le ore 8-15 (le decisioni
dell'automazione, 0 quando il comando ripete l'ultima scelta: 10.3.15 giro 25, g25-d). Il Rimando della Scelta ripete
una velocità scelta dall'utente e non è una decisione dell'automazione (Foglio Logiche A27 N.B.: «UNA VELOCITA' SCELTA
MENTRE UN COMANDO DELL'AUTOMAZIONE E' ANCORA IN VIAGGIO VERSO LA VMC NON VIENE CANCELLATA: QUANDO IL COMANDO E' ARRIVATO
LA SCELTA VIENE RIMANDATA»): la velocità che porta è una velocità scelta.

Correzione (``vmc_master_automazione.txt``, le due esclusioni di ``qc6_velocita_1_cambiata`` e della sua copia): anche
la prima parte usa le ore 8-15 del Registro (``c[8 + i]``). Nel campione della Classe T la correzione rende giusti 2
casi del gruppo B del rapporto g1-inq (QC12): ``T|CO2|s0|a2|L3.7|card_u|0|24.0|press|1|30.4|card_u|1|32.4`` e
``T|CO2|s0|a2|L3.7|card_u|6|24.0|press|1|30.1|card_u|1|32.0``. Inquinanti partiti da Velocità 0 (comando d'avvio a
18,0 s); tasto 0 (o 6) a 24,0 s, ripetuto dal Rimando della Scelta a 26,0 s e letto a 28,0 s; Velocità 1 dall'App a 30,4
s, letta a 31,0 s, con la VMC ferma (o a 6): velocità cambiata; di nuovo tasto 1 a 32,4 s con la VMC già a 1 (QC12 A:
non cambia nulla, la Velocità 1 scelta prima è memorizzata lo stesso). Alla memoria della Velocità 1 (39,0 s) la lettura
dello 0 (o del 6) fra il comando d'avvio e la lettura della Velocità 1 era esclusa come «portata dal comando» del Rimando
(26,0 s, 2 s prima): la Velocità 1 risultava «VMC già a 1» e a fine allerta la VMC si fermava (fine 0, il modello vuole 1).

Prove con il modello reso da Home Assistant e dal codice tradotto della modalità nativa (devono dare lo stesso
risultato). Sulla base cca51da la prova «rilievo» fallisce e le prove «regola» passano.
"""

from __future__ import annotations

import time

import pytest
from homeassistant.core import HomeAssistant

from .test_b35_allerte import PARTENZA
from .test_v10312_rimando import _rendi
from .test_v10313_osservazioni import _passo
from .test_v10315_giro12_qc6_conferma import _metti
from .test_v10315_qc5_avvio_ripetuto import COMANDI, _stati
from .test_t1_f1_velocita_1_letta_tardi import _comandi

# secondi dopo l'avvio degli Inquinanti partiti da 0 (comando d'avvio della Velocità 1 a 0,0 s, VMC lenta): Velocità 3
# mandata a -1,0 s (arriva a 2,7 s, letta a 2,7 s), Velocità 1 dalla finestra Telecomando a 1,0 s, Velocità 1 letta a
# 4,0 s; ora della decisione dell'automazione per la Velocità 3 (0: il comando ripete la scelta dell'utente), atteso
CASI = {
    # rilievo (i 2 casi della Classe T, con le letture lontane dal bordo dei 13 s): lo scenario è sotto, in
    # test_qc6_casi_della_classe_t
    # rilievo: la Velocità 3 è il Rimando della Scelta (ripete un tasto 3 dell'utente): la VMC è passata a 3 per una
    # scelta, la Velocità 1 è una velocità cambiata (sulla base cca51da la lettura era esclusa: «VMC già a 1»)
    "rilievo_lettura_portata_dal_rimando": (0.0, "True"),
    # regola: la Velocità 3 è una decisione dell'automazione: la lettura è portata dal comando, come prima
    "regola_lettura_portata_da_una_decisione": (-1.0, "False"),
}


@pytest.mark.parametrize("caso", list(CASI))
async def test_qc6_lettura_portata_dal_rimando(hass: HomeAssistant, caso: str) -> None:
    decisione_3, atteso = CASI[caso]
    adesso = round(time.time(), 1) - 40
    _metti(hass, PARTENZA, "on", adesso)     # prima: lo stato «on» rimesso dopo non cambia l'ora del cambio
    stati = _stati(adesso, "00001|1.0|scheda", {"v0": -8.0, "v3": 2.7, "v1": 4.0}, 0.0, "3.7")
    stati[COMANDI] = _comandi({"v1": adesso, "v3": round(adesso - 1.0, 1)},
                              {"v1": adesso, "v3": round(adesso + decisione_3, 1) if decisione_3 else 0.0})
    for entita, stato in stati.items():
        _metti(hass, entita, stato)
    passo = _passo("Punto QC6")
    assert _rendi(hass, passo["variables"]["qc6_velocita_1_cambiata"], {"qc6": "A"}).strip() == atteso, caso


# secondi dopo il comando d'avvio (18,0 s del caso): Rimando della Velocità 0 (o 6) a 8,0 s, letta a 10,0 s; Velocità 1
# letta a 12,0 s (nel caso 13,0 s); di nuovo tasto 1 a 14,4 s con la VMC già a 1; ora della decisione per la velocità del
# Rimando (0: il Rimando ripete la scelta), atteso
CASI_T = {
    "rilievo_rimando_della_velocita_0": ("v0", 0.0, "True"),
    "rilievo_rimando_della_notturna": ("v6", 0.0, "True"),
    # regola: la velocità letta è una decisione dell'automazione (per esempio il Δ Temp.): portata dal comando, come prima
    "regola_decisione_della_velocita_0": ("v0", 8.0, "False"),
}


@pytest.mark.parametrize("caso", list(CASI_T))
async def test_qc6_casi_della_classe_t(hass: HomeAssistant, caso: str) -> None:
    vel, decisione, atteso = CASI_T[caso]
    adesso = round(time.time(), 1) - 40
    _metti(hass, PARTENZA, "on", adesso)     # prima: lo stato «on» rimesso dopo non cambia l'ora del cambio
    stati = _stati(adesso, "00001|14.4|scheda", {"v0": -6.0, vel: 10.0, "v1": 12.0}, 0.0, "3.7")
    stati[COMANDI] = _comandi({"v1": adesso, vel: round(adesso + 8.0, 1)},
                              {"v1": adesso, vel: round(adesso + decisione, 1) if decisione else 0.0})
    for entita, stato in stati.items():
        _metti(hass, entita, stato)
    passo = _passo("Punto QC6")
    assert _rendi(hass, passo["variables"]["qc6_velocita_1_cambiata"], {"qc6": "A"}).strip() == atteso, caso
