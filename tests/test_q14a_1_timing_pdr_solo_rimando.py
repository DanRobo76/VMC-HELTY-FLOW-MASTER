"""Quattro scelte Q14 (giro Q14a, Q14A-1): il TIMING della memoria del Lim. Δ PdR (trigger «PdR Vel. X -> Imposta
Velocità 0», 16 secondi) si conta dalla scelta (Q11A-4) solo con il Rimando della Scelta in corso, cioè per la scelta
rimandata dell'utente; un comando della stessa velocità dell'ultima scelta mandato senza l'utente (il comando di shell
della scheda senza utente, il ripristino dopo un Black-Out) non è una scelta nuova: 16 secondi dal cambio, come nella
10.3.16 e come con la Velocità 1.

Foglio Logiche F6 «TIMING 16 SECONDI» e «SE DURANTE L'ALLERTA SI CAMBIA VELOCITA', LA VMC VIENE RIPORTATA A VELOCITA' 0
(SUBITO O AL PIU' TARDI QUANDO LA NUOVA VELOCITA' E' MEMORIZZATA, 16 SECONDI)»; A23 «DOPO IL RIPRISTINO PARTONO O
FINISCONO CON IL LORO TIMING CONTATO DAL RIPRISTINO»; A27 N.B. «CONTA DAL MOMENTO IN CUI E' SCELTA» (una scelta, anche
rimandata).

Casi della simulazione completa della 10.3.17 (rapporto simfin §2.3 e §3.5; sul 051669b la VMC si fermava 1 s dopo la
lettura, nella 10.3.16 16 s dopo):
- ``S|PDR|2|F|Q2`` (e s0 da 2 a 7, VMC F e L): Velocità 2 letta alla preparazione (-86,05, «lettura»), Lim. Δ PdR dalle
  10, alle 60 il comando 2 della scheda senza utente (``c[2]`` = 60, ``c[10]`` = 0), letto alle 61,00: comando 0 alle
  77,00 (sul 051669b alle 61,00);
- ``B|PDR|a|2|F|B|-`` (e s0 da 2 a 7): ripristino del Black-Out alle 161,05 con il comando 2 (la velocità memorizzata,
  uguale all'ultima scelta: ``c[10]`` = 0), Status IP ON-Line alle 129,05, spie del Black-Out spente alle 162,10:
  comando 0 alle 178,10 (sul 051669b alle 162,10).
Modelli resi da Home Assistant e dal codice tradotto della modalità nativa (``_rendi``). Le prove «rilievo» falliscono
sul 051669b (0 secondi) e passano dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

from datetime import datetime, timezone

import pytest
from homeassistant.core import HomeAssistant

from .test_b35_allerte import _automazione
from .test_q11a_4_memoria_pdr_dalla_scelta import COMANDI, CONDIZIONI, SCELTA, TRIGGER, VALORI, _comandi
from .test_q3_c23_qc6_tasto_prima_della_lettura import _stati
from .test_v10312_rimando import _rendi
from .test_v10313_registro import INIZIO

pytestmark = pytest.mark.usefixtures("ora_ferma")

I = INIZIO
RIMANDO = "automation.vmc_master_rimando_della_scelta"
STATUS_IP = "sensor.vmc_master_status_ip_interfaccia"


def _attesa(hass: HomeAssistant, freezer, k: int, *, comando: float, adesso: float, rimando: int | None = 0,
            scelta: float = -86.05, condizioni: float = 10.0, status_ip: float | None = None) -> float:
    """TIMING (secondi) del trigger della Velocità ``k`` reso ad ``adesso``: ultima scelta la Velocità ``k`` letta a
    ``scelta``, comando della Velocità ``k`` a ``comando`` che non è una decisione (``c[8 + k]`` = 0), condizioni del
    PdR ferme da ``condizioni`` (Status IP da ``status_ip``), Rimando della Scelta con ``rimando`` esecuzioni in corso
    (``None``: l'automazione non c'è)."""
    (trigger,) = [t for t in _automazione()["triggers"] if t.get("id") == TRIGGER[k]]
    stati = {**{e: (v, I + condizioni) for e, v in zip(CONDIZIONI, VALORI)},
             SCELTA: (f"0000{k}|{I + scelta}|lettura", I + scelta),
             COMANDI: (_comandi(k, comando), I + comando)}
    if status_ip is not None:
        stati[STATUS_IP] = ("ON-Line", I + status_ip)
    _stati(hass, stati)
    if rimando is None:
        hass.states.async_remove(RIMANDO)
    else:
        hass.states.async_set(RIMANDO, "on", {"id": "vmc_master_rimando_della_scelta", "mode": "restart",
                                              "current": rimando})
    freezer.move_to(datetime.fromtimestamp(I + adesso, timezone.utc))
    return float(_rendi(hass, trigger["for"]["seconds"], {}))


@pytest.mark.parametrize("k", sorted(TRIGGER))
async def test_rilievo_comando_senza_utente(hass: HomeAssistant, freezer, k: int) -> None:
    """S|PDR|s0|F|Q{s0}: il comando della scheda senza utente alle 60, letto alle 61,00, Rimando fermo: 16 s (051669b:
    0, dall'ultima scelta vecchia)."""
    assert _attesa(hass, freezer, k, comando=60.0, adesso=61.0) == pytest.approx(16.0)


@pytest.mark.parametrize("k", sorted(TRIGGER))
async def test_rilievo_ripristino_dopo_il_black_out(hass: HomeAssistant, freezer, k: int) -> None:
    """B|PDR|a|s0|F|B|-: il ripristino alle 161,05 con la velocità dell'ultima scelta, Status IP ON-Line alle 129,05,
    reso alle 162,10 (spie del Black-Out spente), Rimando fermo: 16 s dal ripristino (051669b: 0)."""
    assert _attesa(hass, freezer, k, comando=161.05, adesso=162.1, status_ip=129.05) == pytest.approx(16.0)


@pytest.mark.parametrize(("nome", "argomenti"), [
    # la VMC lenta (S|PDR|s0|L|Q{s0}): letto alle 66,00
    ("VMC lenta", {"comando": 60.0, "adesso": 66.0}),
    # senza l'automazione del Rimando (stato mancante): come con il Rimando fermo
    ("Rimando mancante", {"comando": 60.0, "adesso": 61.0, "rimando": None}),
])
async def test_rilievo_varianti(hass: HomeAssistant, freezer, nome: str, argomenti: dict) -> None:
    assert _attesa(hass, freezer, 2, **argomenti) == pytest.approx(16.0), nome


@pytest.mark.parametrize("k", sorted(TRIGGER))
async def test_controllo_scelta_rimandata(hass: HomeAssistant, freezer, k: int) -> None:
    """Famiglia PM (Q11A-4): scelta letta a 45,0, rimando a 52,0 letto a 53,0 con il Rimando in corso: 16 - 8 = 8 s
    (uguale sul 051669b)."""
    assert _attesa(hass, freezer, k, comando=52.0, adesso=53.0, scelta=45.0, rimando=1) == pytest.approx(8.0)


@pytest.mark.parametrize(("nome", "argomenti", "attesa"), [
    # il Rimando in corso con la scelta vecchia: dalla scelta o dal cambio delle condizioni (10), già passato
    ("Rimando in corso, già passato", {"comando": 60.0, "adesso": 61.0, "rimando": 1}, 0.0),
    # il Rimando in corso, condizioni del PdR cambiate dopo la scelta (50,0): dal cambio, 16 - 3 = 13
    ("Rimando in corso, condizioni dopo", {"comando": 52.0, "adesso": 53.0, "scelta": 45.0, "condizioni": 50.0,
                                           "rimando": 1}, 13.0),
])
async def test_controllo_varianti(hass: HomeAssistant, freezer, nome: str, argomenti: dict, attesa: float) -> None:
    assert _attesa(hass, freezer, 2, **argomenti) == pytest.approx(attesa), nome
