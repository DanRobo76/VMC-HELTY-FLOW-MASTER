"""10.3.15, giro 11 (Classe F del controllo completo, Black-Out): allerta partita a cavallo del taglio della corrente e
finita prima del ripristino (punto QF4 = A, modello_scelte). Gli Inquinanti partiti nello stesso istante del taglio
(F|S|CO2|s0|...|18.0-21.6) restano da fare: la stessa regola per loro cambiava anche i casi con il taglio prima
dell'avvio (QF5 = B, F|S|CO2|s0|L0.5|D60|V1|9.1-16.3), vedi il rapporto g11-f.

Foglio A23 «LA VELOCITA' MEMORIZZATA TORNA A FINE ALLERTA», «SE IL BLACK-OUT ARRIVA MENTRE UN'ALLERTA STA FINENDO,
TORNA ALLA VELOCITA' DI FINE ALLERTA»; QF4 = A: «AL RIPRISTINO LA VMC VA ALLA VELOCITA' DI FINE ALLERTA».

Umidità con il comando d'avvio eseguito dalla VMC ma il taglio prima della memoria (es.
   F|S|UMID|s0|L3.7|D30|V1|41.9): (a) senza la memoria dell'Umidità vale la velocità memorizzata dal Black-Out (letta
   prima del taglio) se non è la [Set Velocità Umidità di Avvio]; (b) la Velocità 3 letta dopo la riaccensione era
   l'arrivo del comando d'avvio ripetuto (A27) e il ramo «Velocità scelta dall'utente prima del ripristino» la prendeva
   per una scelta (il ripristino non avveniva e l'Umidità finiva 28 s dopo): dalla 10.3.15, con un'allerta ancora
   attiva, la velocità di un comando dell'automazione mandato dopo l'ultima lettura riuscita prima dell'interruzione e
   arrivato dopo la riaccensione non è una scelta (senza allerte attive resta come prima: QF6 = B).

Le prove con «rilievo» nel nome falliscono sulla base a7df234 e passano dopo. I modelli sono resi da Home Assistant e
dal codice tradotto della modalità nativa (``_rendi``: stesso risultato).
"""

from __future__ import annotations

import time

import pytest
from homeassistant.core import HomeAssistant

from tests.test_b35_allerte import BLACK_OUT, SPIA_UMIDITA
from tests.test_v10312_rimando import _imposta, _rendi
from tests.test_v10315_black_out_fine_allerta import LETTURA, MEMORIE_UMIDITA, RAMI, _passi, _stati, _template_fine

AVVIO_UMIDITA = "input_select.vmc_master_speed_umidita"
COMANDI = "input_text.vmc_master_ultimi_comandi_automazione"
MEMORIZZATA = "sensor.vmc_master_status_ventola_memorizzata"
IP = "sensor.vmc_master_status_ip_interfaccia"
FASE = "input_number.vmc_master_fase_riallineamento_al_riavvio"


def _rendi_ramo(hass: HomeAssistant, tid: str) -> str:
    """La variabile resa nel ramo ``tid``: accesa solo la spia del Black-Out della sua velocità."""
    for i, e in enumerate(BLACK_OUT):
        _imposta(hass, e, "on" if i == RAMI.index(tid) else "off")
    return _rendi(hass, _template_fine(), {}).strip()


# 2a. Umidità senza la memoria --------------------------------------------------------------------------------------

@pytest.mark.parametrize(("tid", "atteso"), [(RAMI[0], "velocita_0"), (RAMI[2], "velocita_2"),
                                             (RAMI[5], "notturna")])
async def test_rilievo_umidita_senza_memoria_velocita_del_black_out(hass: HomeAssistant, tid: str,
                                                                     atteso: str) -> None:
    """Umidità finita, nessuna memoria dell'Umidità: vale la velocità memorizzata dal Black-Out (il ramo del
    ripristino) se non è la velocità di avvio dell'Umidità (Velocità 3)."""
    _stati(hass)
    _imposta(hass, AVVIO_UMIDITA, "Velocità 3")
    _imposta(hass, SPIA_UMIDITA, "on")
    assert _rendi_ramo(hass, tid) == atteso


async def test_regola_umidita_senza_memoria_alla_velocita_di_avvio_o_con_memoria(hass: HomeAssistant) -> None:
    """Velocità del Black-Out uguale alla velocità di avvio (il taglio dopo la lettura dell'avvio: la velocità di prima
    non si sa): vuota, ripristino come prima. Con la memoria dell'Umidità vale la memoria."""
    _stati(hass)
    _imposta(hass, AVVIO_UMIDITA, "Velocità 3")
    _imposta(hass, SPIA_UMIDITA, "on")
    assert _rendi_ramo(hass, RAMI[3]) == ""
    _imposta(hass, MEMORIE_UMIDITA[4], "on")
    assert _rendi_ramo(hass, RAMI[0]) == "velocita_4"


# 2b. Comando dell'automazione ripetuto e arrivato dopo la riaccensione: non è una scelta ---------------------------

def _condizione_scelta(tid: str) -> str:
    (p,) = [p for p in _passi(tid) if "Velocità scelta dall'utente prima del ripristino" in p.get("alias", "")]
    return p["if"][0]["value_template"]


def _stati_scelta(hass: HomeAssistant, comando: float, inizio: float, allerta: bool = True) -> None:
    ora = time.time()
    _imposta(hass, SPIA_UMIDITA, "on" if allerta else "off")
    _imposta(hass, IP, "ON-Line")
    _imposta(hass, FASE, "0")
    _imposta(hass, LETTURA, "Velocità 3")
    _imposta(hass, COMANDI, "|".join(f"{ora + comando:.1f}" if i == 3 else "0" for i in range(8)))
    hass.states.async_set(MEMORIZZATA, "VMGH?,00003", {"ora_ultima_lettura_riuscita": round(ora + inizio, 1)})


@pytest.mark.parametrize("tid", RAMI)
async def test_rilievo_comando_ripetuto_arrivato_dopo_la_riaccensione_non_e_una_scelta(hass: HomeAssistant,
                                                                                       tid: str) -> None:
    """Velocità 3 letta dopo la riaccensione, comando dell'automazione della Velocità 3 mandato dopo l'ultima lettura
    riuscita prima dell'interruzione: non è una scelta (prima: scelta, il ripristino non avveniva)."""
    _stati_scelta(hass, comando=-5, inizio=-40)
    assert _rendi(hass, _condizione_scelta(tid), {}).strip() == "False"


async def test_regola_scelta_senza_comando_o_con_un_comando_di_prima(hass: HomeAssistant) -> None:
    """Nessun comando dell'automazione della velocità letta, o un comando mandato prima dell'ultima lettura riuscita
    (letto prima dell'interruzione): la velocità letta resta una scelta, come prima."""
    for comando, inizio in ((-1000, -40), (-50, -40)):
        _stati_scelta(hass, comando=comando, inizio=inizio)
        assert _rendi(hass, _condizione_scelta(RAMI[0]), {}).strip() == "True"
    _stati_scelta(hass, comando=-5, inizio=0)
    hass.states.async_set(MEMORIZZATA, "VMGH?,00003", {"ora_ultima_lettura_riuscita": 0})
    assert _rendi(hass, _condizione_scelta(RAMI[0]), {}).strip() == "True"


async def test_regola_comando_ripetuto_senza_allerte_attive_resta_qf6_b(hass: HomeAssistant) -> None:
    """Nessuna allerta attiva (per esempio la fine del Congelamento eseguita e non letta prima del taglio, ripetuta e
    arrivata dopo la riaccensione, F|S|CONG|s2|L3.7|D30|V1|29.9): il comando ripetuto resta come una velocità scelta e
    il ripristino non avviene (punto QF6 = B, modello_scelte), come prima."""
    _stati_scelta(hass, comando=-5, inizio=-40, allerta=False)
    assert _rendi(hass, _condizione_scelta(RAMI[0]), {}).strip() == "True"


def test_gemelli_stesso_testo_negli_8_rami() -> None:
    """La condizione e la variabile hanno lo stesso testo negli 8 rami del ripristino (gemelli)."""
    assert len({_condizione_scelta(t) for t in RAMI}) == 1
    assert "ora_ultima_lettura_riuscita" in _condizione_scelta(RAMI[0])
    assert "nomi_bo.get(states('input_select.vmc_master_speed_umidita'), -1)" in _template_fine()
