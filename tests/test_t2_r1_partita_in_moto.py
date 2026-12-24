"""Tre scelte, giro T2 (agente r1), gruppo D dell'Umidità che resta dal giro T1 (rapporto
/home/user/w/fix/f2-lavoro/rapporto.md §6.3, 3 casi della Classe T): il segno «Umidità partita in moto».

Casi: ``T|UMID|s3|a6|L0.5|card_u|0|44.0|card_u|3|52.0|card_u|6|60.0``,
``T|UMID|s3|a6|L0.5|press|0|44.0|card_u|3|50.9|press|6|58.0``, ``T|UMID|s3|a6|L0.5|press|0|44.0|press|3|51.1|card_u|6|57.2``.
Umidità partita a 38,0 s con la VMC a Velocità 3 (in moto: memoria della Velocità 3 accesa all'avvio, comando della
Velocità 3 come copia, nessun comando della velocità di avvio), Velocità 0 memorizzata (memoria 0 e Velocità 0
mantenuta accese, memoria 3 spenta), di nuovo la Velocità 3 memorizzata (memoria 3 accesa, memoria 0 e Velocità 0
mantenuta spente: lettura, memoria e comando della Velocità 3 riscritti), poi la velocità di avvio (Notturna). Le
memorie e le letture sono come in un'Umidità partita da 0 con quattro scelte: ``umidita_partita_in_moto`` era falso,
la velocità di avvio «non cambiava nulla» (A21, solo «SE L'UMIDITA' HA AVVIATO LA VMC DA VELOCITA' 0») e a fine
Umidità tornava la Velocità 3. Foglio A21 «SE DURANTE L'ALLERTA SI CAMBIA VELOCITA', LA NUOVA VELOCITA' VIENE
MEMORIZZATA DOPO 4 SECONDI E MANTENUTA A FINE UMIDITA'».

Il dato che c'è già: il Registro dei comandi (``input_text.vmc_master_ultimi_comandi_automazione``, ore 0-7) tiene
l'ora dell'ultimo comando di ogni velocità mandato dall'automazione. L'Umidità partita da 0 manda sempre la VMC alla
velocità di avvio all'avvio, e quell'ora non torna più indietro (un comando dopo la riscrive con un'ora più grande).
Correzione: in moto anche senza nessun comando della velocità di avvio dall'avvio in poi (con la Free Cool./Heat.
anche della Velocità 1), salvo la memoria Velocità 0 accesa all'avvio e spenta dopo senza la Velocità 0 mantenuta
(regola di prima). Con un comando della velocità di avvio dopo l'avvio (per esempio il Rimando della velocità di
avvio scelta dall'App e cancellata da una copia in viaggio) il dato non separa i due casi e la regola resta quella di
prima.

Prove con i modelli resi da Home Assistant e dal codice tradotto della modalità nativa. Le prove «rilievo» falliscono
sul codice di prima (914db38) e passano dopo; le prove «regola» passano su tutti e due.
"""

from __future__ import annotations

import time

import pytest
from homeassistant.core import HomeAssistant
from homeassistant.helpers.template import result_as_boolean

from tests.test_v10312_rimando import _rendi
from tests.test_v10315_black_out_scelta_memoria import _imposta_t
from tests.test_v10315_umidita_in_moto_black_out import AVVIO_VAR, COMANDI, MOTO, _blocco, _imposta, _umidita

MANTENUTA = "input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0"


def _segno(hass: HomeAssistant, evento: str = "umidita_velocita_3") -> bool:
    return result_as_boolean(_rendi(hass, _blocco(MOTO), {"trigger": {"id": evento}}).strip())


def _velocita_di_avvio(hass: HomeAssistant, evento: str = "umidita_velocita_3") -> str:
    variabili: dict = {"trigger": {"id": evento}, MOTO: _segno(hass, evento)}
    return _rendi(hass, _blocco(AVVIO_VAR), variabili).strip()


def _gruppo_d(hass: HomeAssistant, comandi: dict[str, float]) -> None:
    """In moto da Velocità 2 (la velocità di avvio programmata è la Velocità 3, VMC letta a 3): Velocità 0 memorizzata
    10 s dopo l'avvio (memoria 0 e Velocità 0 mantenuta accese, memoria 2 spenta), di nuovo la Velocità 2 memorizzata
    18 s dopo (memoria 2 accesa, memoria 0 e Velocità 0 mantenuta spente), poi la velocità di avvio letta 5 s fa;
    ``comandi`` = ore relative all'avvio del Registro dei comandi (ore 0-7)."""
    ora = time.time()
    t0 = ora - 30
    _umidita(hass, ora, t0, {"2": ("on", t0 + 18), "0": ("off", t0 + 18)},
             letture={"v0": t0 + 6, "v2": t0 + 14, "v3": ora - 5}, comandi={k: t0 + v for k, v in comandi.items()})
    _imposta_t(hass, MANTENUTA, "off", t0 + 18)


async def test_rilievo_in_moto_senza_comando_della_velocita_di_avvio(hass: HomeAssistant) -> None:
    """Le copie della memoria 0 (10 s) e della memoria 2 (18 s), nessun comando della Velocità 3: in moto,
    «cambiata» (prima: falso, «nulla»)."""
    _gruppo_d(hass, {"v0": 10.0, "v2": 18.0})
    assert _segno(hass) is True
    assert _velocita_di_avvio(hass) == "cambiata"


async def test_rilievo_alla_fine_dell_umidita(hass: HomeAssistant) -> None:
    """Lo stesso alla fine dell'Umidità (velocità di avvio scelta nell'attesa della fine): in moto (prima falso)."""
    _gruppo_d(hass, {"v0": 10.0, "v2": 18.0})
    assert _segno(hass, "spia_umidita_off") is True


async def test_regola_partita_da_0_con_il_comando_dell_avvio(hass: HomeAssistant) -> None:
    """Stesse memorie e letture con il comando della velocità di avvio all'avvio (Umidità partita da 0 con quattro
    scelte): falso, «nulla» (come prima)."""
    _gruppo_d(hass, {"v3": 0.0, "v0": 10.0, "v2": 18.0})
    assert _segno(hass) is False
    assert _velocita_di_avvio(hass) == "nulla"


async def test_regola_comando_della_velocita_di_avvio_dopo_l_avvio(hass: HomeAssistant) -> None:
    """Un comando della velocità di avvio dopo l'avvio (per esempio il Rimando della velocità di avvio scelta
    dall'App): il dato non separa i due casi, falso come prima."""
    _gruppo_d(hass, {"v0": 10.0, "v2": 18.0, "v3": 24.0})
    assert _segno(hass) is False


async def test_regola_registro_dei_comandi_vuoto(hass: HomeAssistant) -> None:
    """Registro dei comandi vuoto (dopo un avvio di Home Assistant): falso come prima."""
    _gruppo_d(hass, {"v0": 10.0, "v2": 18.0})
    _imposta(hass, COMANDI, "")
    assert _segno(hass) is False


async def test_regola_partita_da_0_con_un_altra_velocita_memorizzata(hass: HomeAssistant) -> None:
    """Memoria 0 accesa all'avvio e spenta dopo senza la Velocità 0 mantenuta, nessun comando della velocità di avvio
    nel Registro: falso (la regola di prima vince)."""
    ora = time.time()
    t0 = ora - 30
    _umidita(hass, ora, t0, {"0": ("off", t0 + 8), "1": ("on", t0 + 8)},
             letture={"v1": t0 - 40, "v3": ora - 5}, comandi={})
    _imposta_t(hass, MANTENUTA, "off", ora - 500)
    assert _segno(hass) is False


@pytest.mark.parametrize("avvio", ["Velocità 0"])
async def test_regola_velocita_di_avvio_0(hass: HomeAssistant, avvio: str) -> None:
    """[Set Velocità Umidità di Avvio] su Velocità 0 (la VMC resta ferma): nessun segno nuovo, falso come prima."""
    _gruppo_d(hass, {"v0": 10.0, "v2": 18.0})
    _imposta(hass, "input_select.vmc_master_speed_umidita", avvio)
    assert _segno(hass) is False
