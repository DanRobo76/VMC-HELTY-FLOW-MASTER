"""Tre scelte, giro T1 (agente f1), gruppo D del rapporto g1-inq (14 casi della Classe T): la Velocità 1 cambiata
(punto QC6, scelta A) con gli Inquinanti riavviati da Velocità 0 senza la memoria Velocità 1 Inquinanti/PdR.

Caso guida: ``T|CO2|s3|a2|L0.5|card_u|0|24.0|card_u|3|35.3|card_u|1|37.8``. VMC a Velocità 3, Inquinanti partiti da 3
(18,0 s); Velocità 0 dalla finestra Telecomando a 24,0 s, prima della memoria della Velocità 3: la VMC si ferma e gli
Inquinanti la riavviano a Velocità 1 dopo 8 secondi (32,0 s, Foglio Logiche F6) con il ramo «Tutte le Spie
Inquinamento su Off», che accende solo la memoria della ripresa a Velocità 0 («Partenza e Ritorno a Velocità 0») e non
la memoria Velocità 1 Inquinanti/PdR (la accende solo l'avvio da VMC ferma e il ramo del riavvio con una memoria
accesa). Velocità 3 a 35,3 s e Velocità 1 a 37,8 s dalla finestra Telecomando: la Velocità 1 è scelta con la VMC a 3,
una velocità cambiata (Foglio Logiche E6: «CON LA VMC A UN'ALTRA VELOCITA' O FERMA LA VELOCITA' 1 E' UNA VELOCITA'
CAMBIATA, MEMORIZZATA E MANTENUTA ANCHE A FINE ALLERTA»). Alla memoria della Velocità 1 (8 s dopo la lettura) la
variabile ``qc6_velocita_1_cambiata`` era vera, ma il ramo QC6 delle «4 Casistiche» valeva solo con la memoria
Velocità 1 Inquinanti/PdR accesa: l'ultimo ramo accendeva la memoria Velocità 1 e lasciava la ripresa a Velocità 0, e
a fine allerta la VMC si fermava.

Correzione (``vmc_master_automazione.txt``, ramo QC6 delle «4 Casistiche»): la Velocità 1 cambiata vale anche con la
memoria Velocità 1 Inquinanti/PdR spenta, se le spie Free Cool./Heat. («un solo avvio» e «per programmazione») sono
spente (con quelle accese restano i rami della Free di prima).

Prove con il modello reso da Home Assistant e dal codice tradotto della modalità nativa (devono dare lo stesso
risultato). Sulla base cca51da le prove «rilievo» falliscono e le prove «regola» passano.
"""

from __future__ import annotations

import pytest
from homeassistant.core import HomeAssistant

from .test_b35_allerte import FREE_C, FREE_H, V1_PDR
from .test_v10312_rimando import _rendi
from .test_v10313_osservazioni import _passo
from .test_v10315_giro12_qc6_conferma import _metti

FREE_PDR = "input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio"
RAMO_QC6 = "Velocità 1 scelta dall'utente con la VMC a un'altra velocità, Inquinanti partiti da Velocità 0 (punto"

# qc6_velocita_1_cambiata, memoria Velocità 1 Inquinanti/PdR, Free PdR, Free per programmazione Cool., Heat., atteso
CASI = {
    # rilievo (caso guida): riavvio da Velocità 0 senza memorie, spie Free spente
    "rilievo_riavvio_senza_memoria_pdr": (True, "off", "off", "off", "off", True),
    # regola: avvio da VMC ferma (memoria Velocità 1 Inquinanti/PdR accesa), come prima
    "regola_con_la_memoria_pdr": (True, "on", "off", "off", "off", True),
    "regola_con_la_memoria_pdr_e_la_free": (True, "on", "on", "off", "off", True),
    # regola: senza la memoria Velocità 1 Inquinanti/PdR e con una spia Free accesa: i rami della Free, come prima
    "regola_free_pdr": (True, "off", "on", "off", "off", False),
    "regola_free_per_programmazione_cooling": (True, "off", "off", "on", "off", False),
    "regola_free_per_programmazione_heating": (True, "off", "off", "off", "on", False),
    # regola: Velocità 1 non cambiata (VMC già a 1): come prima
    "regola_non_cambiata": (False, "off", "off", "off", "off", False),
    "regola_non_cambiata_con_la_memoria_pdr": (False, "on", "off", "off", "off", False),
}


@pytest.mark.parametrize("caso", list(CASI))
async def test_ramo_qc6_senza_memoria_pdr(hass: HomeAssistant, caso: str) -> None:
    cambiata, pdr, free_pdr, free_c, free_h, atteso = CASI[caso]
    for entita, stato in {V1_PDR: pdr, FREE_PDR: free_pdr, FREE_C: free_c, FREE_H: free_h}.items():
        _metti(hass, entita, stato)
    ramo = _passo(RAMO_QC6)
    condizione = ramo["conditions"][0]["value_template"]
    reso = _rendi(hass, condizione, {"qc6_velocita_1_cambiata": cambiata}).strip()
    assert (reso == "True") is atteso, (caso, reso)


def test_testo_del_ramo() -> None:
    """Il caso nuovo nella descrizione del ramo QC6; nessun entity_id."""
    alias = " ".join(_passo(RAMO_QC6)["alias"].split())
    assert ("anche riavviati da Velocità 0 senza la memoria Velocità 1 Inquinanti/PdR (riavvio con tutte le memorie "
            "Inquinanti spente") in alias
    assert "input_boolean." not in alias and "vmc_master_" not in alias
