"""Tre scelte, giro T2 (agente r1), gemello F nelle fini del Δ Temp., del Lim. Δ PdR e dell'Umidità (rapporto
/home/user/w/fix/f1-lavoro/rapporto.md §5.2 e §6 punto 2: 44 casi costruiti, Δ Temp. 28 e Umidità 16).

Il Registro Comandi e Scelte annota i tasti della finestra Telecomando con l'ora al decimo, nell'ordine in cui
arrivano: due tasti premuti a 0,1 s l'uno dall'altro possono avere lo stesso decimo (per esempio
``X|DELTA|s0|a2|L0.5|card_u|3|16.1|card_u|1|16.2``: tasto 3 e tasto 1 tutti e due a 16,2 s). A fine allerta le
variabili ``scelta_prima_della_velocita_1`` (Δ Temp.) e ``velocita_tenuta`` (Lim. Δ PdR e Umidità) cercano il tasto
ancora in viaggio «prima» della velocità dell'allerta scelta con ``ts > x[1]`` (stretto) e scartavano il tasto con
lo stesso decimo: a fine allerta tornava la velocità di prima invece della velocità scelta prima (Foglio Logiche D6
«SCEGLIERE VELOCITA' 1 NON CAMBIA LA MEMORIA, NEMMENO PER UN'ALLERTA UMIDITA' IN CORSO, ANCHE SUBITO DOPO UN'ALTRA
SCELTA: QUELLA VIENE MEMORIZZATA LO STESSO»; A21 «LA STESSA VELOCITA' DI AVVIO NON CAMBIA NULLA, ANCHE SUBITO DOPO
UN'ALTRA SCELTA: QUELLA VIENE MEMORIZZATA LO STESSO»).

Correzione: ``ts >= x[1]``, come nella classe F degli Inquinanti del giro T1: un tasto di un'altra velocità annotato
con l'ora della scelta è prima di lei (se fosse dopo sarebbe l'ultima scelta); il tasto della velocità dell'allerta
resta fuori (Velocità 1 esclusa, ``nomi[x[0]] not in allerta``).

Le prove «rilievo» falliscono sul codice di prima (914db38) e passano dopo; le prove «regola» passano su tutti e due.
"""

from __future__ import annotations

import pytest
from homeassistant.core import HomeAssistant

from .test_t1_f2_scelta_prima_dell_avvio import _scenario, _tenuta
from .test_t2_r1_registro_vuoto import _fine_delta

CASI_DELTA = {
    # rilievo: tasto 3 e tasto 1 annotati tutti e due a 36,2 s nell'attesa della fine, mai letti: la velocità scelta
    # prima è la 3 (prima «-1»: a fine allerta la Velocità 1)
    "rilievo_tasto_3_nello_stesso_decimo": ("00001|36.2|scheda", {"v1": 14.5}, "0.5|3@36.2|1@36.2", "3"),
    # rilievo: lo stesso durante l'allerta (QC2 A), tasti a 20,4 s
    "rilievo_durante_l_allerta": ("00001|20.4|scheda", {"v1": 14.5}, "0.5|3@20.4|1@20.4", "3"),
    # regola: tasto 3 nel decimo prima del tasto 1: come prima
    "regola_tasto_3_nel_decimo_prima": ("00001|36.2|scheda", {"v1": 14.5}, "0.5|3@36.1|1@36.2", "3"),
    # regola: un tasto annotato dopo la scelta non è prima di lei (non succede: sarebbe l'ultima scelta)
    "regola_tasto_dopo_la_scelta": ("00001|36.2|scheda", {"v1": 14.5}, "0.5|1@36.2|3@36.3", "-1"),
    # regola: solo il tasto 1: niente
    "regola_solo_il_tasto_1": ("00001|36.2|scheda", {"v1": 14.5}, "0.5|1@36.2", "-1"),
}


@pytest.mark.parametrize("caso", list(CASI_DELTA))
async def test_fine_del_delta_temp(hass: HomeAssistant, caso: str) -> None:
    """Fine del Δ Temp. (``scelta_prima_della_velocita_1``): Δ Temp. partito a 14 s con la VMC a Velocità 1."""
    scelta, letture, viaggio, atteso = CASI_DELTA[caso]
    assert _fine_delta(hass, scelta, letture, viaggio) == atteso, caso


CASI_UMIDITA = {
    # rilievo: Umidità partita da 0 (avvio Velocità 2), tasto 3 e tasto della velocità di avvio annotati tutti e due a
    # 60,0 s nell'attesa della fine (condizione finita a 58,0 s), mai letti: la velocità tenuta è la 3 (prima «»)
    "rilievo_tasto_3_nello_stesso_decimo": ("00002|60.0|scheda", "1.0|3@60.0|2@60.0", "Velocità 3"),
    # regola: tasto 3 nel decimo prima: come prima
    "regola_tasto_3_nel_decimo_prima": ("00002|60.0|scheda", "1.0|3@59.9|2@60.0", "Velocità 3"),
    # regola: un tasto annotato dopo la scelta non è prima di lei
    "regola_tasto_dopo_la_scelta": ("00002|60.0|scheda", "1.0|2@60.0|3@60.1", ""),
}


@pytest.mark.parametrize("caso", list(CASI_UMIDITA))
async def test_fine_dell_umidita(hass: HomeAssistant, caso: str) -> None:
    """Fine dell'Umidità (``velocita_tenuta``, evento «Spia Umidità OFF»), VMC alla velocità di avvio (Velocità 2)."""
    scelta, viaggio, atteso = CASI_UMIDITA[caso]
    _scenario(hass, 64.0, 2, scelta, {"v0": 2.0, "v2": 38.5}, {"v2": 38.0}, {"v2": 38.0}, None, viaggio, fine=58.0)
    assert _tenuta(hass) == atteso, caso
