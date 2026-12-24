"""Tre scelte, giro T1 (agente f1), gruppo F del rapporto g1-inq (1 caso della Classe T) e la sua classe: un tasto o
una lettura di un'altra velocità nello stesso decimo della Velocità 1 scelta (o letta) con gli Inquinanti partiti da
Velocità 0 (punto QC6, scelta A).

Caso guida: ``T|CO2|s0|a2|L0.5|press|1|24.0|card_u|0|26.1|card_u|1|26.2``. VMC ferma, Inquinanti partiti da Velocità 0
(comando d'avvio della Velocità 1 a 18,0 s, letto a 18,95 s); Velocità 1 dall'App a 24,0 s con la VMC già a 1 (persa);
Velocità 0 e Velocità 1 dalla finestra Telecomando a 26,1 e 26,2 s: il Registro Comandi e Scelte e i comandi in viaggio
li annotano con l'ora al decimo dopo il ritardo di esecuzione, tutti e due a 26,2 s, nell'ordine (prima il tasto 0). La
VMC va a 0 e torna a 1 fra due letture. Alla memoria degli 8 secondi (26,95 s) la variabile ``qc6_velocita_1_cambiata``
cercava un tasto di un'altra velocità in viaggio «prima» della scelta con ``x[1] < ts``: 26,2 < 26,2 è falso, la
Velocità 1 risultava «VMC già a 1» e a fine allerta la VMC si fermava. Il Foglio vuole la Velocità 1 (Logiche E6: «CON
LA VMC A UN'ALTRA VELOCITA' O FERMA LA VELOCITA' 1 E' UNA VELOCITA' CAMBIATA, MEMORIZZATA E MANTENUTA ANCHE A FINE
ALLERTA»).

Correzione (``vmc_master_automazione.txt``, variabile ``qc6_velocita_1_cambiata``, la sua copia nella variabile
``velocita_1_cambiata_non_memorizzata`` della fine degli Inquinanti e la copia gemella in ``tasto_mai_letto_inquinanti``):
il tasto di un'altra velocità in viaggio con l'ora della Velocità 1 scelta è prima di lei (``x[1] <= ts``: se fosse dopo
sarebbe l'ultima scelta). La stessa classe nelle letture: una lettura di un'altra velocità nello stesso decimo del tasto
della Velocità 1 (fonte scheda) è prima del tasto (la VMC non può averlo già eseguito; non la lettura della Velocità 1,
che nello stesso decimo è la Velocità 1 scelta prima, QC12), e una lettura di un'altra
velocità nello stesso decimo della lettura della Velocità 1 è prima di lei (la VMC è letta a Velocità 1): i confronti
stretti le escludevano (due casi della Classe T sbagliati con la prima versione della correzione:
``T|CO2|s3|a2|L3.7|press|0|24.0|card_u|3|34.6|card_u|1|35.3``, letture 3 e 1 tutte e due a 39,0 s, e
``T|CO2|s0|a2|L3.7|press|0|24.0|card_u|0|35.9|card_u|1|41.0``, lettura 0 a 41,0 s come il tasto 1).

Prove con il modello reso da Home Assistant e dal codice tradotto della modalità nativa (devono dare lo stesso
risultato). Sulla base cca51da le prove «rilievo» falliscono e le prove «regola» passano.
"""

from __future__ import annotations

import time

import pytest
from homeassistant.core import HomeAssistant

from .test_b35_allerte import PARTENZA
from .test_v10312_rimando import _rendi
from .test_v10313_osservazioni import _passo
from .test_v10315_giro12_qc6_conferma import _metti, _stati_qc6
from .test_v10315_qc5_avvio_ripetuto import _stati

# stato alla memoria della Velocità 1 (secondi dopo l'avvio degli Inquinanti partiti da 0, «Partenza e Ritorno a
# Velocità 0» accesa allora): scelta («codice|secondi|fonte»), ultime letture, ultimo comando della Velocità 1 nel
# Registro, comandi in viaggio, atteso
CASI = {
    # rilievo (caso guida, memoria a 8,95 s): tasto 0 e tasto 1 annotati tutti e due a 8,2 s, mai letti
    "rilievo_tasto_0_in_viaggio_nello_stesso_decimo": ("00001|8.2|scheda", {"v0": -6.0, "v1": 1.0}, 0.0,
                                                        "0.5|0@8.2|1@8.2", "True"),
    # regola: tasto 0 nel decimo prima del tasto 1: velocità cambiata, come prima
    "regola_tasto_0_nel_decimo_prima": ("00001|8.2|scheda", {"v0": -6.0, "v1": 1.0}, 0.0, "0.5|0@8.1|1@8.2", "True"),
    # regola: nessun altro tasto, VMC già a 1: non cambia nulla, come prima
    "regola_solo_il_tasto_1": ("00001|8.2|scheda", {"v0": -6.0, "v1": 1.0}, 0.0, "0.5|1@8.2", "False"),
    # rilievo: Velocità 0 (un tasto di prima) letta nello stesso decimo del tasto 1, Velocità 1 letta dopo, più di 13 s
    # dopo il comando della Velocità 1 (il controllo delle letture dopo quel comando non vale)
    "rilievo_lettura_nello_stesso_decimo_del_tasto": ("00001|14.0|scheda", {"v0": 14.0, "v1": 15.0}, 0.0, "0.5",
                                                       "True"),
    # regola: Velocità 0 letta nel decimo prima del tasto 1: velocità cambiata, come prima
    "regola_lettura_nel_decimo_prima_del_tasto": ("00001|14.0|scheda", {"v0": 13.9, "v1": 15.0}, 0.0, "0.5", "True"),
    # regola: la lettura della Velocità 1 nello stesso decimo del tasto 1 non è prima del tasto: è la Velocità 1 scelta
    # prima (T|CO2|s0|a2|L0.5|card_u|3|24.0|card_u|1|30.8|card_u|1|32.9: tasto 1 a 30,8 con la VMC a 3, letto a 33,0,
    # e di nuovo tasto 1 a 32,9 annotato a 33,0, QC12): velocità cambiata, come prima
    "regola_lettura_della_velocita_1_nello_stesso_decimo_del_tasto": ("00001|15.0|scheda",
                                                                      {"v0": -6.0, "v3": 7.0, "v1": 15.0}, 0.0, "0.5",
                                                                      "True"),
    # regola: scelta dall'App (fonte lettura, ora della lettura della Velocità 1) e Velocità 0 letta nello stesso decimo
    # di un passaggio di prima: la lettura dello 0 non è prima della scelta, come prima
    "regola_app_lettura_nello_stesso_decimo": ("00001|15.0|lettura", {"v0": 15.0, "v1": 15.0}, 0.0, "0.5", "False"),
    # rilievo: Velocità 0 scelta (VMC ferma, riavvio della Velocità 1 a 0,0 s), tasto 3 e tasto 1 dopo il riavvio
    # (VMC lenta): la VMC esegue il 3 e poi l'1, letti tutti e due a 7,0 s (letture 3 e 1 nello stesso decimo)
    "rilievo_altra_velocita_letta_con_la_velocita_1": ("00001|3.3|scheda", {"v0": -8.0, "v3": 7.0, "v1": 7.0}, 0.0,
                                                        "3.7", "True"),
    # regola: Velocità 3 letta nel decimo prima della Velocità 1: velocità cambiata, come prima
    "regola_altra_velocita_letta_prima": ("00001|3.3|scheda", {"v0": -8.0, "v3": 6.9, "v1": 7.0}, 0.0, "3.7", "True"),
    # regola: Velocità 3 letta prima della scelta e poi la Velocità 1 dal riavvio: la scelta trova la VMC a 3 (già così)
    "regola_altra_velocita_letta_prima_della_scelta": ("00001|3.3|scheda", {"v0": -8.0, "v3": 2.0, "v1": 7.0}, 0.0,
                                                        "3.7", "True"),
}


@pytest.mark.parametrize("caso", list(CASI))
async def test_qc6_stesso_decimo(hass: HomeAssistant, caso: str) -> None:
    scelta, letture, comando_1, viaggio, atteso = CASI[caso]
    adesso = round(time.time(), 1) - 40
    _metti(hass, PARTENZA, "on", adesso)     # prima: lo stato «on» rimesso dopo non cambia l'ora del cambio
    for entita, stato in _stati(adesso, scelta, letture, comando_1, viaggio).items():
        _metti(hass, entita, stato)
    passo = _passo("Punto QC6")
    assert _rendi(hass, passo["variables"]["qc6_velocita_1_cambiata"], {"qc6": "A"}).strip() == atteso, caso


# tasto della Velocità 1 ``tasto`` s dopo adesso (prima del rientro), altri tasti in viaggio, letture, comandi, atteso
CASI_MAI_LETTO = {
    # rilievo (copia gemella): tasto 0 e tasto 1 annotati nello stesso decimo, mai letti (lettura Velocità 1)
    "rilievo_tasto_0_nello_stesso_decimo": (-0.8, "0@-0.8", {"v0": -200.0, "v1": -49.5}, {"v1": -50.0}, "1"),
    # regola: tasto 0 nel decimo prima, come prima
    "regola_tasto_0_nel_decimo_prima": (-0.8, "0@-0.9", {"v0": -200.0, "v1": -49.5}, {"v1": -50.0}, "1"),
    # regola: l'altro comando in viaggio nello stesso decimo è un comando dell'automazione (non un tasto), come prima
    "regola_comando_automazione_nello_stesso_decimo": (-0.8, "0@-0.8", {"v0": -200.0, "v1": -49.5},
                                                       {"v0": -0.8, "v1": -50.0}, ""),
}


@pytest.mark.parametrize("caso", list(CASI_MAI_LETTO))
async def test_tasto_mai_letto_stesso_decimo(hass: HomeAssistant, caso: str) -> None:
    tasto, prima, letture, comandi, atteso = CASI_MAI_LETTO[caso]
    adesso = round(time.time(), 1)
    _metti(hass, PARTENZA, "on", adesso - 60)
    for entita, stato in _stati_qc6(adesso, tasto, prima, letture, comandi).items():
        _metti(hass, entita, stato)
    passo = _passo("Tasto della finestra Telecomando premuto durante l'allerta Inquinanti")
    assert _rendi(hass, passo["variables"]["tasto_mai_letto_inquinanti"], {}).strip() == atteso, caso
