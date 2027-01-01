"""Quattro scelte Q11 (giro Q11a, Q11A-4): TIMING della memoria del Lim. Δ PdR (trigger «PdR Vel. X -> Imposta
Velocità 0», 16 secondi) con la scelta rimandata dal Rimando della Scelta: si conta dalla scelta (o dall'ultimo cambio
delle condizioni del PdR, se dopo), non dalla lettura del rimando; subito se è già passato. Quattro scelte Q14 (Q14A-1):
solo con il Rimando della Scelta in corso (qui sempre in corso).

Foglio Logiche F6 «SE DURANTE L'ALLERTA SI CAMBIA VELOCITA', LA VMC VIENE RIPORTATA A VELOCITA' 0 (SUBITO O AL PIU'
TARDI QUANDO LA NUOVA VELOCITA' E' MEMORIZZATA, 16 SECONDI) E LA NUOVA VELOCITA' VIENE MEMORIZZATA E RIPRISTINATA A FINE
ALLERTA»; A27 N.B. «UNA VELOCITA' SCELTA DALL'APP AIR GUARD O DAL TELECOMANDO DELLA VMC CONTA DAL MOMENTO IN CUI E'
SCELTA, ANCHE SE HOME ASSISTANT LA LEGGE DOPO» e «UNA VELOCITA' SCELTA MENTRE UN COMANDO DELL'AUTOMAZIONE E' ANCORA IN
VIAGGIO VERSO LA VMC NON VIENE CANCELLATA: QUANDO IL COMANDO E' ARRIVATO LA SCELTA VIENE RIMANDATA».

Casi (famiglia PM del rapporto del giro Q10b, §4; sbagliati su 7b22f81, q10a, q10b e q9u):
``X|PDR|s0|a2|L0.5|card_u|6|32.2|press|1|33.0|press|6|39.7``: Velocità 1 dall'App letta a 33,95, App 6 letta a 40,95
come l'arrivo del tasto 6 ancora in viaggio, il Rimando rimanda la Velocità 1 (40,95, letta a 41,95) e il trigger
ripartiva da capo: memoria a 57,95, la VMC a 1 fino al rientro (58,0; atteso 0). Con il «for» dalla scelta: 8 s dalla
lettura del rimando, memoria a 49,95. Lo stesso ``X|PDR|s0|a2|L4.5|card_u|1|23.0|card_u|1|23.8|press|2|27.9|press|1|33.0``
(rimando della Velocità 2) e la variante con il 3.
Modelli resi da Home Assistant e dal codice tradotto della modalità nativa (``_rendi``). Le prove «rilievo» falliscono su
7b22f81 (16 secondi) e passano dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

from datetime import datetime, timezone

import pytest
from homeassistant.core import HomeAssistant

from .test_b35_allerte import _automazione
from .test_q3_c23_qc6_tasto_prima_della_lettura import _stati
from .test_v10312_rimando import _rendi
from .test_v10313_registro import INIZIO

pytestmark = pytest.mark.usefixtures("ora_ferma")

I = INIZIO
SCELTA = "input_text.vmc_master_ultima_scelta_utente"
COMANDI = "input_text.vmc_master_ultimi_comandi_automazione"
CONDIZIONI = ["sensor.vmc_master_punto_di_rugiada_verifica_confronto", "input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr",
              "input_boolean.vmc_master_spia_co2_o_voc", "input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia",
              "input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia", "sensor.vmc_master_status_ip_interfaccia",
              "input_number.vmc_master_fase_riallineamento_al_riavvio"]
VALORI = ["Se ne sconsiglia l'impiego", "on", "off", "off", "off", "ON-Line", "0"]
TRIGGER = {1: "PdR Vel. 1-> Imposta Velocità 0", 2: "PdR Vel. 2-> Imposta Velocità 0", 3: "PdR Vel. 3-> Imposta Velocità 0",
           4: "PdR Vel. 4-> Imposta Velocità 0", 5: "PdR Iperventilazione -> Imposta Velocità 0",
           6: "PdR Notturna -> Imposta Velocità 0", 7: "PdR Free-Cooling -> Imposta Velocità 0"}


def _comandi(k: int, comando: float, decisione: float | None = None) -> str:
    c = ["0.0"] * 16
    c[k] = str(I + comando)
    c[8 + k] = str(I + decisione) if decisione is not None else "0"
    return "|".join(c)


def _attesa(hass: HomeAssistant, freezer, k: int = 1, *, scelta: str | None = None, comandi: str | None = None,
            adesso: float = 53.0, condizioni: float = 10.0) -> float:
    """TIMING (secondi) del trigger della Velocità ``k`` reso ad ``adesso``: scelta k dall'App letta a 45,0, rimando a
    52,0 (comando della Velocità k che non è una decisione), condizioni del PdR ferme da ``condizioni``."""
    (trigger,) = [t for t in _automazione()["triggers"] if t.get("id") == TRIGGER[k]]
    _stati(hass, {**{e: (v, I + condizioni) for e, v in zip(CONDIZIONI, VALORI)},
                  SCELTA: (scelta or f"0000{k}|{I + 45.0}|lettura", I + 45.0),
                  COMANDI: (comandi or _comandi(k, 52.0), I + 52.0)})
    # quattro scelte Q14 (Q14A-1): il rimando è il comando del Rimando della Scelta, in corso alla lettura (senza il
    # Rimando in corso 16 s: tests/test_q14a_1_timing_pdr_solo_rimando.py)
    hass.states.async_set("automation.vmc_master_rimando_della_scelta", "on", {"current": 1})
    freezer.move_to(datetime.fromtimestamp(I + adesso, timezone.utc))
    return float(_rendi(hass, trigger["for"]["seconds"], {}))


@pytest.mark.parametrize("k", sorted(TRIGGER))
async def test_rilievo_timing_dalla_scelta(hass: HomeAssistant, freezer, k: int) -> None:
    """Lettura del rimando a 53,0: 16 - (53,0 - 45,0) = 8 s (7b22f81: 16)."""
    assert _attesa(hass, freezer, k) == pytest.approx(8.0)


@pytest.mark.parametrize(("nome", "argomenti", "attesa"), [
    # TIMING già passato (lettura del rimando a 62,0): subito
    ("già passato", {"adesso": 62.0}, 0.0),
    # un tasto della finestra Telecomando rimandato: lo stesso
    ("tasto", {"scelta": f"00001|{I + 45.0}|scheda"}, 8.0),
    # condizioni del PdR cambiate dopo la scelta (50,0): dal cambio, 16 - 3 = 13
    ("condizioni cambiate dopo", {"condizioni": 50.0}, 13.0),
])
async def test_rilievo_varianti(hass: HomeAssistant, freezer, nome: str, argomenti: dict, attesa: float) -> None:
    assert _attesa(hass, freezer, **argomenti) == pytest.approx(attesa), nome


@pytest.mark.parametrize(("nome", "argomenti"), [
    # il comando dopo la scelta è una decisione dell'automazione: 16 s, come prima
    ("decisione", {"comandi": _comandi(1, 52.0, 52.0)}),
    # nessun comando dopo la scelta (44,0): come prima
    ("comando prima della scelta", {"comandi": _comandi(1, 44.0)}),
    # l'ultima scelta è un'altra velocità: come prima
    ("altra velocità", {"scelta": f"00002|{I + 45.0}|lettura"}),
    # la scelta segnata per il PdR dal Rimando (quattro campi): come prima
    ("scelta segnata", {"scelta": f"00001|{I + 45.0}|scheda|pdr"}),
    # condizioni cambiate adesso: 16 s, come prima
    ("condizioni cambiate adesso", {"condizioni": 53.0}),
])
async def test_controllo_16_secondi(hass: HomeAssistant, freezer, nome: str, argomenti: dict) -> None:
    assert _attesa(hass, freezer, **argomenti) == pytest.approx(16.0), nome
