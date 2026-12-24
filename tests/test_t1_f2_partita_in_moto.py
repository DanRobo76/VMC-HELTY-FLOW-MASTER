"""Giro «tre scelte» T1 (agente F2), gruppo D di g1-umid: il segno «Umidità partita in moto».

Casi tipo T|UMID|s3|a6|L0.5|press|1|44.0|press|3|50.3|press|6|57.2: Umidità partita a 38,0 s con la VMC a Velocità 3
(in moto: la memoria dell'Umidità della Velocità 3 si accende all'avvio), Velocità 1 dall'App memorizzata a 48,0 s,
di nuovo la Velocità 3 dall'App memorizzata a 55,0 s (memoria, lettura e comando della Velocità 3 riscritti dopo
l'avvio), poi la velocità di avvio (Notturna): la variabile ``umidita_partita_in_moto`` ricostruiva il segno dalla
memoria e dal Registro, che la Velocità 3 scelta e memorizzata di nuovo riscrive, e rispondeva falso: «nulla» (la
velocità di avvio non cambia nulla, QC3 A, che vale per l'Umidità partita da 0), a fine Umidità tornava la Velocità 3.
Foglio A21 «SE DURANTE L'ALLERTA SI CAMBIA VELOCITA', LA NUOVA VELOCITA' VIENE MEMORIZZATA DOPO 4 SECONDI E MANTENUTA A
FINE UMIDITA'»: con l'Umidità partita in moto la velocità di avvio è una velocità cambiata.

Ora il segno vale anche con la memoria Velocità 0 dell'Umidità spenta e mai cambiata dall'avvio (l'Umidità partita da
Velocità 0 la accende all'avvio; la Velocità 0 memorizzata dopo la accende con la Velocità 0 mantenuta), e non vale mai
con la memoria Velocità 0 accesa all'avvio e spenta dopo senza la Velocità 0 mantenuta (Umidità partita da 0 con
un'altra velocità memorizzata, anche un tasto mai letto, la cui velocità non è stata letta dopo l'avvio: la regola
del Registro «lettura prima dell'avvio» la prendeva per la velocità in uso all'avvio).

Le prove con «rilievo» nel nome falliscono sulla base cca51da e passano dopo; le «regola» passano su tutte e due.
"""

from __future__ import annotations

import time

import pytest
from homeassistant.core import HomeAssistant
from homeassistant.helpers.template import result_as_boolean

from tests.test_v10312_rimando import _rendi
from tests.test_v10313_osservazioni import _esegui_trigger
from tests.test_v10315_giro11_bordo_qc6 import AVVIO as AVVIO_UMIDITA
from tests.test_v10315_giro11_bordo_qc6 import _metti
from tests.test_v10315_tasto_mai_letto import ATTESA, _fine_umidita
from tests.test_v10315_black_out_scelta_memoria import _imposta_t
from tests.test_v10315_umidita_in_moto_black_out import AVVIO_VAR, MOTO, _blocco, _umidita

MANTENUTA = "input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0"


def _segno(hass: HomeAssistant, evento: str = "umidita_velocita_3") -> bool:
    return result_as_boolean(_rendi(hass, _blocco(MOTO), {"trigger": {"id": evento}}).strip())


def _velocita_di_avvio(hass: HomeAssistant, evento: str = "umidita_velocita_3") -> str:
    variabili: dict = {"trigger": {"id": evento}, MOTO: _segno(hass, evento)}
    return _rendi(hass, _blocco(AVVIO_VAR), variabili).strip()


async def test_rilievo_in_moto_con_la_velocita_dell_avvio_memorizzata_di_nuovo(hass: HomeAssistant) -> None:
    """In moto da Velocità 2 (la velocità di avvio programmata è la Velocità 3): Velocità 1 memorizzata 10 s dopo
    l'avvio, di nuovo la Velocità 2 memorizzata 17 s dopo (lettura e copia della memoria dopo l'avvio), VMC alla
    velocità di avvio: in moto, «cambiata» (base: falso, «nulla»)."""
    ora = time.time()
    t0 = ora - 30
    _umidita(hass, ora, t0, {"2": ("on", t0 + 17), "1": ("off", t0 + 17)},
             letture={"v1": t0 + 6, "v2": t0 + 13, "v3": ora - 5}, comandi={"v1": t0 + 10, "v2": t0 + 17})
    _imposta_t(hass, MANTENUTA, "off", ora - 500)
    assert _segno(hass) is True
    assert _velocita_di_avvio(hass) == "cambiata"


async def test_rilievo_partita_da_0_con_un_tasto_mai_letto_memorizzato(hass: HomeAssistant) -> None:
    """Umidità partita da 0 (memoria 0 accesa all'avvio), tasto della Velocità 1 mai letto memorizzato 8 s dopo l'avvio
    (memoria 0 spenta allora, la Velocità 1 non letta dopo l'avvio): non è in moto, «nulla» (base: vero, la regola del
    Registro «lettura prima dell'avvio» lo prendeva per la velocità in uso all'avvio)."""
    ora = time.time()
    t0 = ora - 30
    _umidita(hass, ora, t0, {"0": ("off", t0 + 8), "1": ("on", t0 + 8)},
             letture={"v1": t0 - 40, "v3": ora - 5}, comandi={"v3": t0})
    _imposta_t(hass, MANTENUTA, "off", ora - 500)
    assert _segno(hass) is False
    assert _velocita_di_avvio(hass) == "nulla"


async def test_regola_in_moto_memoria_0_mai_cambiata(hass: HomeAssistant) -> None:
    """In moto da Velocità 2 con la memoria della Velocità 2 accesa all'avvio e mai cambiata: vero (come prima)."""
    ora = time.time()
    t0 = ora - 30
    _umidita(hass, ora, t0, {"2": ("on", t0)}, letture={"v2": t0 - 40, "v3": ora - 5}, comandi={})
    assert _segno(hass) is True


async def test_regola_partita_da_0(hass: HomeAssistant) -> None:
    """Partita da 0 con la memoria 0 ancora accesa: falso; con un'altra velocità memorizzata dopo (letta dopo
    l'avvio): falso (come prima)."""
    ora = time.time()
    t0 = ora - 30
    _umidita(hass, ora, t0, {"0": ("on", t0)}, letture={"v0": t0 - 40, "v3": ora - 5}, comandi={"v3": t0})
    assert _segno(hass) is False
    _umidita(hass, ora, t0, {"0": ("off", t0 + 10), "4": ("on", t0 + 10)},
             letture={"v0": t0 - 40, "v4": t0 + 6, "v3": ora - 5}, comandi={"v3": t0, "v4": t0 + 10})
    _imposta_t(hass, MANTENUTA, "off", ora - 500)
    assert _segno(hass) is False
    assert _velocita_di_avvio(hass) == "nulla"


async def test_regola_in_moto_con_la_velocita_0_memorizzata(hass: HomeAssistant) -> None:
    """In moto da Velocità 2, Velocità 0 memorizzata 10 s dopo l'avvio (memoria 0 e Velocità 0 mantenuta accese): la
    regola di prima (memoria della Velocità 2 cambiata dopo l'avvio, Velocità 2 letta prima dell'avvio): vero."""
    ora = time.time()
    t0 = ora - 30
    _umidita(hass, ora, t0, {"0": ("on", t0 + 10), "2": ("off", t0 + 10)},
             letture={"v2": t0 - 40, "v0": t0 + 6, "v3": ora - 5}, comandi={"v0": t0 + 10})
    _imposta_t(hass, MANTENUTA, "on", t0 + 10)
    assert _segno(hass) is True


async def test_regola_altri_eventi(hass: HomeAssistant) -> None:
    """Altri eventi: falso."""
    ora = time.time()
    t0 = ora - 30
    _umidita(hass, ora, t0, {"2": ("on", t0)}, letture={"v2": t0 - 40}, comandi={})
    assert _segno(hass, "spia_umidita_on") is False


@pytest.mark.parametrize(("nome", "letture"), [
    ("memoria_letta_dopo_l_avvio", {"v3": -80.0}),
    ("memoria_mai_letta", {"v3": -150.0}),
])
async def test_regola_xat967_un_solo_comando_a_fine_umidita(hass: HomeAssistant, nome: str,
                                                          letture: dict[str, float]) -> None:
    """XAT|967 con l'Umidità partita da 0 (avvio Velocità 4), Velocità 3 memorizzata (letta dopo l'avvio, o tasto mai
    letto), tasto della velocità di avvio nell'attesa della fine, VMC a 4: a fine Umidità un solo comando, Velocità 3
    (come prima; ora con il tasto mai letto la manda il ripristino e non il passo «velocità tenuta»)."""
    vecchia = time.time() - 300
    for s in ("1", "2", "4", "notturna", "iperventilazione", "freecooling"):
        _metti(hass, f"input_boolean.vmc_master_spia_umidita_velocita_{s}", "off", vecchia)
    stati = _fine_umidita(hass, 3, 4, 4, ATTESA, avvio=4, da_zero=True, **letture)
    stati["input_text.vmc_master_comandi_in_viaggio"] = "1.0"
    for entita, stato in stati.items():
        _metti(hass, entita, stato) if entita == AVVIO_UMIDITA else hass.states.async_set(entita, stato)
    assert await _esegui_trigger(hass, "spia_umidita_off", stati) == ["vmc_master_velocita_3"], nome
