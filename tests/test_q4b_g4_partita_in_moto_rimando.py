"""Quattro scelte Q4 (giro Q4b, gruppo G4): Umidità partita in moto, Velocità 0 scelta e memorizzata (memoria Velocità 0
e Velocità 0 mantenuta), poi un tasto della finestra Telecomando della velocità in uso prima dell'avvio, memorizzato
(memoria Velocità 0 e Velocità 0 mantenuta spente), e la velocità di avvio scelta dall'App mentre la VMC esegue ancora
la copia della memoria e il tasto.

``T|UMID|s3|a6|L3.7|press|0|44.0|card_u|3|50.3|press|6|51.1`` finiva a 3 (atteso 6) sul codice 079dff6 (15 casi della
Classe T, ``press|6`` da 51,1 a 52,5 s): App 0 a 44,0 s (memoria 0 a 48,0 s, copia a 50,0 s), tasto 3 a 50,3 s, App 6
letta a 52,0 s, la VMC esegue la copia (lettura 0 a 53,95 s) e il tasto 3 (lettura 3 a 54,0 s); memoria 3 a 58,0 s con
la sua copia e Rimando della Notturna a 58,0 / 62,05 s (decisione 0 nelle ore 8-15 del Registro: il comando ripete
l'ultima scelta), letta a 66,05 s, memoria della Notturna a 70,05 s. Il Rimando riscriveva l'ora dell'ultimo comando
della velocità di avvio; ``umidita_partita_in_moto`` lo prendeva per il comando d'avvio dell'Umidità partita da
Velocità 0 («senza_avvio» falso), l'Umidità partita in moto sembrava partita da 0 con un'altra velocità memorizzata, la
velocità di avvio «non cambiava nulla» e a fine Umidità tornava la Velocità 3.

Foglio Logiche G12 (memorizzazione della velocità cambiata durante l'Umidità) «VELOCITA' NOTTURNO - TIMING 4
SECONDI»: con l'Umidità partita in moto la Notturna scelta dall'App si memorizza e resta a fine Umidità; A21 «LA STESSA
VELOCITA' DI AVVIO NON CAMBIA NULLA, ANCHE SUBITO DOPO UN'ALTRA SCELTA» vale solo per l'Umidità partita da Velocità 0;
A27 N.B. «UNA VELOCITA' SCELTA MENTRE UN COMANDO DELL'AUTOMAZIONE E' ANCORA IN VIAGGIO VERSO LA VMC NON VIENE
CANCELLATA: QUANDO IL COMANDO E' ARRIVATO LA SCELTA VIENE RIMANDATA» (il Rimando ripete la scelta, non è un comando
d'avvio).

Correzione: con la memoria Velocità 0 spenta dopo la Velocità 0 mantenuta (tutte e due cambiate dopo l'avvio), un
comando della velocità di avvio mandato più di 1 s dopo l'avvio con la decisione 0 (ripete l'ultima scelta) non è il
comando d'avvio; in ``umidita_partita_in_moto`` e nelle 8 copie dei trigger «Umidità ON Vel. X» (attesa ``for``).

Modelli resi da Home Assistant e dal codice tradotto della modalità nativa (``_rendi``: stesso risultato). Le prove
«rilievo» falliscono sul codice 079dff6 e passano dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

from pathlib import Path

import pytest
from homeassistant.core import HomeAssistant
from homeassistant.helpers.template import result_as_boolean

from .test_t1_f2_scelta_prima_dell_avvio import CHIAVI, MEMORIA_U
from .test_v10312_rimando import _rendi
from .test_v10313_osservazioni import SET_UMIDITA, _passo
from .test_v10315_qc2_velocita_imposta import COMANDI, MANTENUTA, _metti, _umidita_s1
from .test_v10315_scelta_rimandata_velocita_1 import _registro16

PACCHETTO = Path(__file__).resolve().parents[1] / "custom_components" / "vmc_master" / "package"

# Registro del caso all'evento della memoria della Notturna (70,05 s): letture 0 a 53,95 s, 3 a 54,0 s, 6 a 66,05 s;
# comandi 0 a 50,0 s (copia della memoria 0), 3 a 58,0 s (copia della memoria 3), 6 a 62,05 s (Rimando dell'App 6)
LETTURE = {"v0": 53.95, "v3": 54.0, "v6": 66.05}
COMANDI_CASO = {"v0": 50.0, "v3": 58.0, "v6": 62.05}


def _caso(hass: HomeAssistant, decisione_6: float = 0, mantenuta: bool = True, zero: str = "off",
          comando_6: float = 62.05) -> bool:
    """Umidità partita in moto alla Velocità 3 a 38,0 s con la Notturna di avvio; memoria Velocità 0 (e Velocità 0
    mantenuta, se ``mantenuta``) accesa a 48,0 s e spenta (``zero``) a 58,0 s con la memoria 3; ``decisione_6`` = ora
    della decisione del comando della Notturna (0 = ripete l'ultima scelta); ``comando_6`` = ora di quel comando."""
    t0 = _umidita_s1(hass, 70.05, 3, "00006|52.0|lettura", LETTURE, {})
    _metti(hass, SET_UMIDITA, "Notturna")
    hass.states.async_set("select.vmc_master_speed_umidita", "Notturna")   # la velocità di avvio nella modalità nativa
    zero_u = MEMORIA_U.format("0")
    _metti(hass, zero_u, "off", t0 + 30.0)         # partita in moto: la memoria Velocità 0 non si accende all'avvio
    _metti(hass, zero_u, "on", t0 + 48.0)
    if mantenuta:
        _metti(hass, MANTENUTA, "on", t0 + 48.0)
    if zero == "off":
        _metti(hass, zero_u, "off", t0 + 58.0)
        if mantenuta:
            _metti(hass, MANTENUTA, "off", t0 + 58.0)
        _metti(hass, MEMORIA_U.format(CHIAVI[3]), "on", t0 + 58.0)
    comandi = {**COMANDI_CASO, "v6": comando_6}
    _metti(hass, COMANDI, _registro16(t0, comandi, {"v0": 50.0, "v3": 58.0, "v6": decisione_6}))
    testo = _passo("Umidità partita in moto")["variables"]["umidita_partita_in_moto"]
    return result_as_boolean(_rendi(hass, testo, {"trigger": {"id": "umidita_velocita_notturna"}}).strip())


async def test_rilievo_rimando_della_velocita_di_avvio(hass: HomeAssistant) -> None:
    """Il Rimando della Notturna scelta dall'App (decisione 0) non è il comando d'avvio: l'Umidità resta partita in moto
    (079dff6: partita da 0)."""
    assert _caso(hass) is True


@pytest.mark.parametrize(("nome", "argomenti"), [
    # comando della Notturna deciso dall'automazione (ora della decisione): il comando d'avvio, come prima
    ("comando deciso dall'automazione", {"decisione_6": 62.05}),
    # memoria Velocità 0 accesa e spenta senza la Velocità 0 mantenuta: l'Umidità partita da 0 con un'altra velocità
    # memorizzata (tre scelte T1 F2-D), come prima
    ("senza la Velocità 0 mantenuta", {"mantenuta": False}),
    # memoria Velocità 0 ancora accesa (Velocità 0 memorizzata e mantenuta): non è partita in moto, come prima
    ("memoria Velocità 0 accesa", {"zero": "on"}),
    # comando della Notturna mandato entro 1 s dall'avvio (il comando d'avvio dell'Umidità partita da 0), come prima
    ("comando all'avvio", {"comando_6": 38.5}),
])
async def test_controllo_comando_d_avvio(hass: HomeAssistant, nome: str, argomenti: dict) -> None:
    assert _caso(hass, **argomenti) is False, nome


def test_rilievo_copie_dei_trigger() -> None:
    """Le 8 copie dell'attesa dei trigger «Umidità ON Vel. X» hanno la stessa regola di ``umidita_partita_in_moto``."""
    testo = (PACCHETTO / "vmc_master_automazione.txt").read_text(encoding="utf-8")
    regola_trigger = ("and not (c | length == 16 and ((c[j] | float(0)) - t0) | round(1) > 1 and (c[8 + j] | float(0)) <= 0\n"
                      "                and z is not none and z.state == 'off' and t_z > t0 + 1 and t_m0 >= t0 + 1)")
    regola_variabile = ("and not (c | length == 16 and ((c[k] | float(0)) - t0) | round(1) > 1 and (c[8 + k] | float(0)) <= 0\n"
                        "                  and z is not none and z.state == 'off' and t_z > t0 + 1 and t_m0 >= t0 + 1)")
    assert testo.count(regola_trigger) == 8
    assert testo.count(regola_variabile) == 1
