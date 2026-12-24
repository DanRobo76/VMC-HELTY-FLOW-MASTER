"""10.3.15, giro 9 del controllo completo (agente g9-c2): proposte QC2 A e QC5 A, G4 nell'attesa della fine dell'Umidità.

QC2 (proposta A, 3.782 casi del controllo completo di 8f13875, per esempio C|DELTA|s0|a2|L0.5|card_u|3|14.5|card_u|1|14.6):
Δ Temp. (o Umidità partita da Velocità 0), un'altra velocità scelta durante l'allerta e, prima che sia memorizzata
(TIMING della memoria), la velocità dell'allerta (Velocità 1 del Δ Temp., velocità di avvio dell'Umidità). Foglio Logiche
D6 «SCEGLIERE VELOCITA' 1 NON CAMBIA LA MEMORIA», A21 «LA STESSA VELOCITA' DI AVVIO NON CAMBIA NULLA»: la prima scelta
viene memorizzata lo stesso (sulla base la memorizzazione si annullava e a fine allerta tornava la velocità di prima).
Variabile «qc2» in un posto (passo «Punto QC2 (si sceglie QUI»), usata dalla variabile ``qc2_velocita_scelta_prima``
(evento della memoria della velocità dell'allerta) e dalle fini del Δ Temp. e dell'Umidità.

QC5 (proposta A, 1.395 casi, per esempio C|DELTA|s0|a2|L3.7|card_u|6|37.0|card_u|1|41.7): tasto della finestra Telecomando
premuto prima dello scadere di un'attesa e ancora in viaggio, poi un altro tasto premuto dopo lo scadere: la rilettura
allo scadere aspetta solo l'ultimo comando o tasto mandato fino allo scadere; il tasto premuto dopo conta nella fase dopo
(variabile ``qc5_ora_dello_scadere``, scelta «qc5» in un posto).

G4 nell'attesa della fine (21 casi, per esempio C|UMID|s3|a6|L3.7|press|0|57.0|press|6|63.0): Umidità partita in moto,
Velocità 0 scelta e memorizzata (Spia Umidità Velocità 0 e Velocità 0 mantenuta accese dopo l'avvio), Notturna (velocità
di avvio) dall'App nell'attesa della fine cancellata dal comando della memoria della Velocità 0 ancora in viaggio: il
Rimando della Scelta la prendeva per la velocità di avvio dell'Umidità partita da 0 («non cambia nulla») e non la
rimandava. Ora la Spia Velocità 0 accesa dopo l'avvio con la Velocità 0 mantenuta non vale «partita da Velocità 0».

Prove con i modelli resi da Home Assistant e dal codice tradotto della modalità nativa (devono dare lo stesso risultato).
Sulla base f89cd5b le variabili non esistono: falliscono le prove.
"""

from __future__ import annotations

import time

import pytest
from homeassistant.core import HomeAssistant

from .test_v10312_rimando import _rendi
from .test_v10313_osservazioni import _automazione, _passo

CHIAVI = ["0", "1", "2", "3", "4", "iperventilazione", "notturna", "freecooling"]
NOMI = ["Velocità 0", "Velocità 1", "Velocità 2", "Velocità 3", "Velocità 4", "Iperventilazione", "Notturna", "Free Cooling"]
SPIA_DELTA = "input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia"
SPIA_UMIDITA = "input_boolean.vmc_master_umidita_verifica_soglia_valore_spia"
AVVIO = "input_select.vmc_master_speed_umidita"
LETTURE = "input_text.vmc_master_ultime_letture_velocita"
COMANDI = "input_text.vmc_master_ultimi_comandi_automazione"
SCELTA = "input_text.vmc_master_ultima_scelta_utente"
IN_VIAGGIO = "input_text.vmc_master_comandi_in_viaggio"
VENTOLA = "sensor.vmc_master_status_ventola"
IP = "sensor.vmc_master_status_ip_interfaccia"


def _metti(hass: HomeAssistant, entita: str, stato: str, ora: float | None = None) -> None:
    hass.states.async_set(entita, stato, timestamp=ora)
    if entita.startswith("input_boolean."):
        # la modalità nativa legge le spie come binary_sensor (stesso nome)
        hass.states.async_set(entita.replace("input_boolean.", "binary_sensor."), stato, timestamp=ora)


def _ore(t0: float, ore: dict[str, float]) -> str:
    return "|".join(str(round(t0 + ore[f"v{i}"], 1)) if f"v{i}" in ore else "0" for i in range(8))


def _memoria(allerta: str, i: int) -> str:
    if allerta == "delta":
        return f"input_boolean.vmc_master_spia_velocita_{CHIAVI[i]}_delta_temp_verifica_soglia_valore"
    return f"input_boolean.vmc_master_spia_umidita_velocita_{CHIAVI[i]}"


def _allerta(hass: HomeAssistant, allerta: str, memorie: dict[int, float], scelta: tuple[str, float, str],
             letture: dict[str, float], comandi: dict[str, float]) -> None:
    """Allerta partita 60 s fa (ora ``t0``); ``memorie``: memoria accesa -> secondi dall'avvio (le altre spente da 100 s
    prima); ``scelta``: (codice, secondi dall'avvio, fonte); passaggi letti e comandi in secondi dall'avvio."""
    t0 = round(time.time() - 60, 1)
    _metti(hass, SPIA_DELTA if allerta == "delta" else SPIA_UMIDITA, "on", t0)
    _metti(hass, AVVIO, "Notturna")
    for i in range(8):
        _metti(hass, _memoria(allerta, i), "on" if i in memorie else "off", t0 + memorie.get(i, -100.0))
    _metti(hass, SCELTA, f"{scelta[0]}|{t0 + scelta[1]:.1f}|{scelta[2]}")
    _metti(hass, LETTURE, _ore(t0, letture))
    _metti(hass, COMANDI, _ore(t0, comandi))


@pytest.mark.parametrize(("nome", "allerta", "tid", "memorie", "scelta", "letture", "comandi", "avvio", "atteso"), [
    # QC2 Δ Temp.: partito da 0 (memoria 0), Velocità 3 letta a 1,0 s, Velocità 1 scelta a 0,6 s e letta a 2,0 s
    ("delta_tre", "delta", "spia_velocita_1_delta_temp", {0: 0.0}, ("00001", 0.6, "scheda"),
     {"v0": -50.0, "v1": 2.0, "v3": 1.0}, {"v1": 0.0}, "diversa", "3"),
    # QC2 Δ Temp. partito da 3 (memoria 3): Velocità 0 letta e non memorizzata, poi Velocità 1 dall'App
    ("delta_zero", "delta", "spia_velocita_1_delta_temp", {3: 0.0}, ("00001", 7.0, "lettura"),
     {"v3": -50.0, "v1": 7.0, "v0": 4.0}, {"v1": 0.0}, "diversa", "0"),
    # la velocità scelta prima già memorizzata (memoria 3 accesa dopo il suo passaggio): niente
    ("delta_gia_memorizzata", "delta", "spia_velocita_1_delta_temp", {3: 5.0}, ("00001", 9.0, "scheda"),
     {"v0": -50.0, "v1": 9.5, "v3": 1.0}, {"v1": 0.0}, "diversa", "-1"),
    # velocità scelta prima mai letta: niente (decide la fine del Δ Temp.)
    ("delta_mai_letta", "delta", "spia_velocita_1_delta_temp", {0: 0.0}, ("00001", 0.6, "scheda"),
     {"v0": -50.0, "v1": 0.5}, {"v1": 0.0}, "diversa", "-1"),
    # passaggio portato da un comando dell'automazione: niente
    ("delta_comando", "delta", "spia_velocita_1_delta_temp", {0: 0.0}, ("00001", 6.0, "scheda"),
     {"v0": -50.0, "v1": 6.5, "v3": 4.0}, {"v1": 0.0, "v3": 3.0}, "diversa", "-1"),
    # ultima scelta diversa dalla velocità dell'allerta: niente
    ("delta_ultima_tre", "delta", "spia_velocita_1_delta_temp", {0: 0.0}, ("00003", 0.6, "scheda"),
     {"v0": -50.0, "v1": 2.0, "v3": 1.0}, {"v1": 0.0}, "diversa", "-1"),
    # QC2 Umidità partita da 0 (memoria 0), Velocità 3 letta, poi la velocità di avvio (Notturna)
    ("umidita_tre", "umidita", "umidita_velocita_notturna", {0: 0.0}, ("00006", 8.0, "lettura"),
     {"v0": -50.0, "v6": 8.0, "v3": 5.0}, {"v6": 0.0}, "avvio_da_0", "3"),
    # Umidità partita in moto (non «avvio_da_0»): niente (G4, velocità cambiata)
    ("umidita_in_moto", "umidita", "umidita_velocita_notturna", {0: 0.0}, ("00006", 8.0, "lettura"),
     {"v0": -50.0, "v6": 8.0, "v3": 5.0}, {"v6": 0.0}, "cambiata", "-1"),
    # altro evento: niente
    ("altro_evento", "delta", "spia_velocita_3_delta_temp", {0: 0.0}, ("00001", 0.6, "scheda"),
     {"v0": -50.0, "v1": 2.0, "v3": 1.0}, {"v1": 0.0}, "diversa", "-1"),
])
@pytest.mark.parametrize("qc2", ["A", "B"])
async def test_qc2_velocita_scelta_prima(hass: HomeAssistant, nome: str, allerta: str, tid: str, memorie: dict[int, float],
                                        scelta: tuple[str, float, str], letture: dict[str, float],
                                        comandi: dict[str, float], avvio: str, atteso: str, qc2: str) -> None:
    _allerta(hass, allerta, memorie, scelta, letture, comandi)
    testo = _passo("Punto QC2 (variabile")["variables"]["qc2_velocita_scelta_prima"]
    reso = _rendi(hass, testo, {"trigger": {"id": tid}, "umidita_velocita_di_avvio": avvio, "qc2": qc2}).strip()
    assert reso == (atteso if qc2 == "A" else "-1"), nome


def test_qc2_in_un_posto() -> None:
    """La lettera della scelta QC2 è in un passo solo (variabile «qc2»), prima delle fini del Δ Temp. e dell'Umidità e della
    variabile della memoria; le due fini e il ramo «Velocità 1» del Δ Temp. la usano, i 7 rami «Umidità ON Vel. X» (1-4,
    Notturna, Iperventilazione, Free Cooling) accendono la memoria della velocità scelta prima al posto della Velocità 0."""
    azioni = _automazione()["actions"]
    posti = [i for i, p in enumerate(azioni) if "qc2" in p.get("variables", {})]
    assert len(posti) == 1 and azioni[posti[0]]["variables"]["qc2"] == "A"
    fine_delta = [i for i, p in enumerate(azioni) if str(p.get("alias", "")).startswith("Fine dell'allerta Δ Temp. con la Velocità 1")]
    memoria = [i for i, p in enumerate(azioni) if "qc2_velocita_scelta_prima" in p.get("variables", {})]
    assert posti[0] < fine_delta[0] < memoria[0]
    testo = str(azioni)
    assert testo.count("(ts >= fine or (qc2 == 'A' and ts > ns.da))") == 1
    assert testo.count("(ts >= fine or (qc2 == 'A' and evento == 'spia_umidita_off' and ts > ns.da > 0))") == 1
    assert testo.count("[[qc2_velocita_scelta_prima | int(-1), 0] | max]") == 14
    passo = _passo("Velocità 1 scelta dall'utente (tenuta il TIMING della memoria)")
    assert "qc2_velocita_scelta_prima" in passo["if"][0]["value_template"]


@pytest.mark.parametrize(("nome", "scelta_dopo", "in_viaggio", "qc5", "atteso"), [
    # tasto 6 premuto 1 s prima dello scadere dell'avvio del Δ Temp. e in viaggio, tasto 1 (velocità dell'allerta) premuto
    # 0,5 s dopo: si aspetta il 6 (A; giro 10: solo con la velocità che l'allerta impone, vedi test_v10315_qc5_qc6_giro10)
    ("qc5_a", 0.5, "6@-1.0|1@0.5", "A", True),
    # con «qc5» = 'B' conta il tasto 1, con la VMC già letta a Velocità 1: niente attesa (come prima)
    ("qc5_b", 0.5, "6@-1.0|1@0.5", "B", False),
    # nessun tasto in viaggio prima dello scadere: niente attesa per il tasto premuto dopo
    ("dopo_senza_prima", 0.5, "1@0.5", "A", False),
    # tasto premuto prima dello scadere (in viaggio): si aspetta come prima
    ("tasto_prima", -1.0, "6@-1.0", "A", True),
])
async def test_qc5_rilettura_allo_scadere(hass: HomeAssistant, nome: str, scelta_dopo: float, in_viaggio: str, qc5: str,
                                         atteso: bool) -> None:
    ora = round(time.time(), 1)
    ultima = "00001" if scelta_dopo > 0 else "00006"
    _metti(hass, SCELTA, f"{ultima}|{ora + scelta_dopo:.1f}|scheda")
    _metti(hass, LETTURE, _ore(ora, {"v1": -30.0, "v0": -60.0}))
    _metti(hass, COMANDI, _ore(ora, {"v1": -30.0}))
    _metti(hass, IN_VIAGGIO, "3.7|" + "|".join(f"{e.split('@')[0]}@{ora + float(e.split('@')[1]):.1f}"
                                                for e in in_viaggio.split("|")))
    _metti(hass, VENTOLA, "0,00001")
    _metti(hass, IP, "ON-Line")
    passo = _passo("Rilettura della velocità allo scadere di un'attesa")
    (variabili,) = [p for p in passo["then"] if "qc5_ora_dello_scadere" in p.get("variables", {})]
    testo_ora = variabili["variables"]["qc5_ora_dello_scadere"]
    assert "{%- set qc5 = 'A' -%}" in testo_ora  # giro 10: QC5 = A (prima 'B')
    assert float(_rendi(hass, testo_ora, {}).strip()) > 0  # 'A': ora dello scadere
    (ciclo,) = [p for p in passo["then"] if "repeat" in p]
    testo = ciclo["repeat"]["while"][0]["value_template"]
    reso = _rendi(hass, testo, {"repeat": {"index": 1}, "trigger": {"id": "delta_temp_ON"},
                                "qc5_ora_dello_scadere": ora if qc5 == "A" else 0})
    assert (reso.strip() == "True") is atteso, nome


def test_g4_rimando_umidita_partita_in_moto() -> None:
    """Rimando della Scelta: la velocità di avvio dell'Umidità «partita da Velocità 0» non vale con la Spia Velocità 0 accesa
    dopo l'avvio insieme alla Velocità 0 mantenuta (Velocità 0 scelta e memorizzata con l'Umidità partita in moto)."""
    from pathlib import Path
    testo = (Path(__file__).parents[1] / "custom_components/vmc_master/package/vmc_master.yaml").read_text(encoding="utf-8")
    nuovo = ("is_state('input_boolean.vmc_master_spia_umidita_velocita_0', 'on') and not "
             "(is_state('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0', 'on') and "
             "as_timestamp(states.input_boolean.vmc_master_spia_umidita_velocita_0.last_changed, 0) > "
             "as_timestamp(states.input_boolean.vmc_master_umidita_verifica_soglia_valore_spia.last_changed, 0) + 1)")
    assert testo.count(nuovo) == 2
