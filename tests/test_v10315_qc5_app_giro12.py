"""10.3.15, giro 12 del controllo completo (agente g12-c5): QC5 = A anche per la scelta dall'App fatta dopo lo scadere
di un'attesa («la scelta conta nella fase in cui è fatta»).

1. Avvio del Δ Temp., del Lim. Δ Punto di Rugiada, degli Inquinanti e dell'Umidità (259 casi della lista C_QC5, per
   esempio C|DELTA|s0|a2|L3.7|card_u|3|13.0|press|1|14.0, e i 35 «l'evento decide con la lettura», per esempio
   C|DELTA|s0|a2|L3.7|card_u|3|13.0|card_u|1|14.1): tasto 3 nell'attesa dell'avvio (VMC lenta, ancora in viaggio allo
   scadere) e Velocità 1 scelta dall'App dopo lo scadere. Con QC5 = A la Velocità 1 conta dopo l'avvio (la velocità
   dell'allerta non cambia nulla): il Δ Temp. memorizza la velocità allo scadere (3) e a fine allerta torna 3. Sulla base
   cfce72d l'avvio decideva con la lettura finale della rilettura (la Velocità 1 dell'App) e memorizzava 1. Ora la
   rilettura annota la «velocità allo scadere» (``qc5_velocita_allo_scadere``: ultimo tasto o comando mandato fino allo
   scadere e non ancora letto, altrimenti la velocità letta) e, con l'ultima scelta fatta dopo lo scadere con la velocità
   dell'allerta (o con la Velocità 0 all'avvio dell'Umidità in moto), o con il tasto di prima mai letto e la VMC ancora
   alla velocità letta allo scadere, la passa ai rami d'avvio (``qc5_lettura_dell_evento``). Gemelle: i rami d'avvio delle
   quattro allerte (8 + 8 + 8 + 14 condizioni).
2. Umidità: la scelta dall'App letta dopo lo scadere dell'attesa della fine (velocità di avvio, Umidità partita da 0; 22
   casi, per esempio C|UMID|s0|a6|L3.7|card_u|1|85.0|press|6|89.0) e dell'avvio (Velocità 0; 57 casi, per esempio
   C|UMID|s3|a6|L3.7|card_u|1|37.0|press|0|38.0) si rimanda come il tasto (variabile ``qc5_dopo_lo_scadere`` del Rimando).

Prove con i modelli resi da Home Assistant e dal codice tradotto della modalità nativa (devono dare lo stesso risultato).
Sulla base cfce72d i «rilievo» falliscono (le variabili della rilettura non ci sono; la scelta letta non si rimanda).
"""

from __future__ import annotations

import time

import pytest
from homeassistant.core import HomeAssistant

from .test_v10312_rimando import _rendi, _rimando, _Stato
from .test_v10313_osservazioni import _automazione, _passo
from .test_v10315_qc2_qc5 import AVVIO, COMANDI, IN_VIAGGIO, IP, LETTURE, SCELTA, SPIA_UMIDITA, VENTOLA, _metti, _ore

ALLERTA_UMIDITA = "sensor.vmc_master_alert_monitoraggio_umidita"
UMIDITA_DA_0 = "input_boolean.vmc_master_spia_umidita_velocita_0"
INQUINANTI = "input_boolean.vmc_master_spia_co2_o_voc"
OPZIONE_UMIDITA = "input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita"
SENSORE = "states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')"
LETTURA_DELL_EVENTO = "(qc5_lettura_dell_evento or " + SENSORE + ")"
PDR_AVVIO = "PdR Avvio -> Imposta Velocità 0"


def _variabile(nome: str) -> str:
    passo = _passo("Rilettura della velocità allo scadere di un'attesa")
    trovati = [p["variables"][nome] for p in passo["then"] if nome in p.get("variables", {})]
    assert len(trovati) == 1, f"manca la variabile {nome} della rilettura allo scadere"
    return trovati[0]


def _scadere(hass: HomeAssistant, evento: str, tasto: str, letto: bool, letta: str, qc5: str = "A") -> str:
    """``qc5_velocita_allo_scadere`` allo scadere (ora): tasto ``tasto`` premuto 1 s prima (letto o no), VMC letta a
    ``letta``."""
    ora = round(time.time(), 1)
    _metti(hass, SCELTA, f"0000{tasto}|{ora - 1.0:.1f}|scheda", ora - 1.0)
    _metti(hass, LETTURE, _ore(ora, {f"v{letta}": -60.0} | ({f"v{tasto}": -0.5} if letto else {})))
    _metti(hass, COMANDI, _ore(ora, {"v1": -300.0}))
    _metti(hass, IN_VIAGGIO, "3.7" if letto else f"3.7|{tasto}@{ora - 1.0:.1f}")
    _metti(hass, VENTOLA, f"0,0000{tasto if letto else letta}")
    _metti(hass, IP, "ON-Line")
    return _rendi(hass, _variabile("qc5_velocita_allo_scadere"),
                  {"trigger": {"id": evento}, "qc5_ora_dello_scadere": ora if qc5 == "A" else 0}).strip()


@pytest.mark.parametrize(("nome", "evento", "tasto", "letto", "letta", "atteso"), [
    # C|DELTA|s0|a2|L3.7|card_u|3|13.0|press|1|14.0: tasto 3 in viaggio allo scadere dell'avvio del Δ Temp.
    ("delta_tasto_in_viaggio", "delta_temp_ON", "3", False, "0", "00003"),
    ("pdr_tasto_in_viaggio", PDR_AVVIO, "1", False, "0", "00001"),
    ("inquinanti_tasto_in_viaggio", "inquinanti_co2_voc_on", "0", False, "3", "00000"),
    ("umidita_tasto_in_viaggio", "spia_umidita_on", "1", False, "3", "00001"),
    # tasto già letto: la velocità letta
    ("delta_tasto_letto", "delta_temp_ON", "3", True, "0", "00003"),
])
async def test_rilievo_velocita_allo_scadere(hass: HomeAssistant, nome: str, evento: str, tasto: str, letto: bool,
                                             letta: str, atteso: str) -> None:
    assert _scadere(hass, evento, tasto, letto, letta) == atteso, nome


@pytest.mark.parametrize(("nome", "evento", "qc5"), [
    ("fine del Δ Temp. (non è un avvio)", "delta_temp_OFF", "A"),
    ("memoria del Δ Temp. (non è un avvio)", "spia_velocita_3_delta_temp", "A"),
    ("«qc5» = 'B'", "delta_temp_ON", "B"),
])
async def test_controllo_velocita_allo_scadere_vuota(hass: HomeAssistant, nome: str, evento: str, qc5: str) -> None:
    assert _scadere(hass, evento, "3", False, "0", qc5) == "", nome


def _evento(hass: HomeAssistant, evento: str, v: str, scelta: str, dopo: float, fonte: str, letta: str,
            letta_allo_scadere: str = "", avvio: str = "Notturna", letture: dict | None = None) -> str:
    """``qc5_lettura_dell_evento`` alla fine della rilettura: scadere 4 s fa, velocità allo scadere ``v``, ultima scelta
    ``scelta`` (fonte ``fonte``) ``dopo`` secondi dopo lo scadere, VMC letta a ``letta``."""
    ora = round(time.time(), 1)
    scadere = ora - 4.0
    _metti(hass, SCELTA, f"{scelta}|{scadere + dopo:.1f}|{fonte}", scadere + dopo)
    _metti(hass, VENTOLA, f"0,{letta}")
    _metti(hass, LETTURE, _ore(scadere, letture or {}))
    _metti(hass, AVVIO, avvio)
    hass.states.async_set("select.vmc_master_speed_umidita", avvio)
    variabili = {"trigger": {"id": evento}, "qc5_ora_dello_scadere": scadere, "qc5_velocita_allo_scadere": v,
                 "qc5_letta_allo_scadere": letta_allo_scadere or letta}
    return _rendi(hass, _variabile("qc5_lettura_dell_evento"), variabili).strip()


@pytest.mark.parametrize(("nome", "argomenti", "atteso"), [
    # C|DELTA|s0|a2|L3.7|card_u|3|13.0|press|1|14.0: Velocità 1 dall'App letta 2 s dopo lo scadere
    ("delta_app", ("delta_temp_ON", "00003", "00001", 2.0, "lettura", "00001"), "Velocità 3"),
    # C|DELTA|s0|a2|L3.7|card_u|3|13.0|card_u|1|14.1: tasto 1 dopo lo scadere, tasto 3 mai letto
    ("delta_tasto", ("delta_temp_ON", "00003", "00001", 0.1, "scheda", "00001"), "Velocità 3"),
    ("pdr_app", (PDR_AVVIO, "00003", "00000", 2.0, "lettura", "00000"), "Velocità 3"),
    # C|CO2|s3|a2|L3.7|card_u|0|17.0|press|1|20.7: Inquinanti partiti da 0 allo scadere
    ("inquinanti_app", ("inquinanti_co2_voc_on", "00000", "00001", 3.0, "lettura", "00001"), "Velocità 0"),
    # C|UMID|s3|a6|L3.7|card_u|0|37.0|press|6|38.0: velocità di avvio (Notturna) con la VMC ferma allo scadere
    ("umidita_app_avvio", ("spia_umidita_on", "00000", "00006", 2.0, "lettura", "00006"), "Velocità 0"),
    # C|UMID|s3|a6|L3.7|card_u|1|37.0|press|0|38.0: Velocità 0 con la VMC in moto allo scadere
    ("umidita_app_zero", ("spia_umidita_on", "00001", "00000", 2.0, "lettura", "00000"), "Velocità 1"),
])
async def test_rilievo_lettura_dell_evento(hass: HomeAssistant, nome: str, argomenti: tuple, atteso: str) -> None:
    assert _evento(hass, *argomenti) == atteso, nome


async def test_rilievo_tasto_mai_letto(hass: HomeAssistant) -> None:
    """C|PDR|s0|a2|L3.7|card_u|1|25.0|press|0|28.7: tasto 1 prima dello scadere mai letto (la VMC lo esegue e la
    Velocità 0 dall'App la riporta subito a 0, che Home Assistant non vede): il Lim. Δ PdR memorizza la Velocità 1."""
    reso = _evento(hass, PDR_AVVIO, "00001", "00001", -1.0, "scheda", "00000", "00000")
    assert reso == "Velocità 1"


@pytest.mark.parametrize(("nome", "argomenti"), [
    # scelta dall'App letta allo scadere (rilettura immediata): fatta prima dello scadere
    ("letta allo scadere", ("delta_temp_ON", "00003", "00001", 0.0, "lettura", "00001")),
    # un'altra velocità dopo lo scadere: decide la lettura (come prima)
    ("un'altra velocità", ("delta_temp_ON", "00003", "00002", 2.0, "lettura", "00002")),
    # la VMC è alla velocità allo scadere: niente cambia
    ("velocità allo scadere letta", ("delta_temp_ON", "00003", "00001", 2.0, "lettura", "00003")),
    # Inquinanti con la VMC in moto allo scadere: la Velocità 1 non è la velocità dell'allerta
    ("inquinanti in moto", ("inquinanti_co2_voc_on", "00003", "00001", 2.0, "lettura", "00001")),
    # tasto di prima mai letto, ma la VMC è a un'altra velocità di quella letta allo scadere
    ("tasto mai letto, velocità cambiata", (PDR_AVVIO, "00001", "00001", -1.0, "scheda", "00003", "00000")),
    # tasto di prima mai letto, velocità letta allo scadere non dell'allerta (Δ Temp. con la VMC a 0)
    ("tasto mai letto, Δ Temp. da 0", ("delta_temp_ON", "00003", "00003", -1.0, "scheda", "00000", "00000")),
    # altri eventi: decide la lettura
    ("fine del Δ Temp.", ("delta_temp_OFF", "", "00001", 2.0, "lettura", "00001")),
])
async def test_controllo_lettura_dell_evento_vuota(hass: HomeAssistant, nome: str, argomenti: tuple) -> None:
    assert _evento(hass, *argomenti) == "", nome


def _condizioni() -> list[str]:
    testi = []

    def visita(nodo) -> None:
        if isinstance(nodo, dict):
            for k, v in nodo.items():
                if k == "value_template" and isinstance(v, str) and "qc5_lettura_dell_evento or" in v:
                    testi.append(v)
                visita(v)
        elif isinstance(nodo, list):
            for v in nodo:
                visita(v)

    visita(_automazione()["actions"])
    return testi


async def test_rilievo_rami_d_avvio() -> None:
    """I rami d'avvio delle quattro allerte decidono con la lettura dell'evento (gemelle: Δ Temp. 8, Lim. Δ PdR 8,
    Umidità 1 + 7, Inquinanti 14 condizioni)."""
    testi = _condizioni()
    assert all(LETTURA_DELL_EVENTO in t for t in testi)
    assert sum("trigger.id == 'delta_temp_ON'" in t for t in testi) == 8
    assert sum(PDR_AVVIO in t for t in testi) == 7
    assert sum("_un_solo_avvio" in t or "!= 'Velocità 0'" in t or "!='Velocità" in t or "=='Velocità" in t
               for t in testi) == 14
    assert len(testi) == 8 + 8 + 8 + 14


@pytest.mark.parametrize(("variabili", "atteso"), [
    ({"qc5_lettura_dell_evento": "Velocità 3"}, "True"),
    ({"qc5_lettura_dell_evento": ""}, "False"),
])
async def test_ramo_delta_velocita_3(hass: HomeAssistant, variabili: dict, atteso: str) -> None:
    """Ramo «Velocità 3» dell'avvio del Δ Temp. con la VMC letta a Velocità 1: vale la lettura dell'evento, se c'è."""
    (passo,) = [p for p in _passo("Rilettura della velocità allo scadere di un'attesa")["else"] if "variables" in p]
    assert passo["variables"]["qc5_lettura_dell_evento"] == ""        # senza rilettura la variabile c'è, vuota
    (testo,) = [t for t in _condizioni() if "trigger.id == 'delta_temp_ON'" in t and "== 'Velocità 3'" in t]
    hass.states.async_set("sensor.vmc_master_status_ventola_lettura_codice_interpretato", "Velocità 1")
    assert _rendi(hass, testo, {"trigger": {"id": "delta_temp_ON"}} | variabili).strip() == atteso


def _qc5_letta(hass: HomeAssistant, caso: str, secondi: float, codice: str, spia_da: float | None = None) -> str:
    """``qc5_dopo_lo_scadere`` del Rimando resa alla scelta letta (ora): condizione dell'Umidità cambiata ``secondi``
    fa."""
    ts = round(time.time(), 1)
    da = ts - secondi
    _metti(hass, INQUINANTI, "off")
    _metti(hass, OPZIONE_UMIDITA, "on")
    hass.states.async_set(OPZIONE_UMIDITA.replace("input_boolean.", "switch."), "on")
    _metti(hass, AVVIO, "Notturna")
    hass.states.async_set("select.vmc_master_speed_umidita", "Notturna")
    _metti(hass, UMIDITA_DA_0, "on", ts - 100)
    if caso == "umidita_fine":
        _metti(hass, SPIA_UMIDITA, "on", ts - 90)
        _metti(hass, ALLERTA_UMIDITA, "Nessuna Allerta", da)
    else:
        _metti(hass, SPIA_UMIDITA, "off" if spia_da is None else "on", ts - 90 if spia_da is None else ts + spia_da)
        _metti(hass, ALLERTA_UMIDITA, "Allerta", da)
    variabili = {"trigger": {"to_state": _Stato(f"{codice}|{ts}|lettura"),
                             "from_state": _Stato(f"00001|{ts - 3.0}|scheda")},
                 "codice": codice, "indice": int(codice), "ts_scelta": ts, "allerta_scelta": ""}
    variabili_rimando = _rimando()["variables"]
    assert "qc5_dopo_lo_scadere" in variabili_rimando
    return _rendi(hass, variabili_rimando["qc5_dopo_lo_scadere"], variabili).strip()


@pytest.mark.parametrize(("nome", "caso", "secondi", "codice", "spia_da", "atteso"), [
    # C|UMID|s0|a6|L3.7|card_u|1|85.0|press|6|89.0: velocità di avvio dall'App letta dopo lo scadere della fine
    ("fine Umidità", "umidita_fine", 32.0, "00006", None, "umidita_fine"),
    # C|UMID|s3|a6|L3.7|card_u|1|37.0|press|0|38.0: Velocità 0 dall'App letta dopo lo scadere dell'avvio
    ("avvio Umidità", "umidita_avvio", 30.0, "00000", None, "umidita_avvio"),
    # letta nello stesso istante in cui parte l'Umidità (spia accesa con la lettura)
    ("avvio Umidità, spia accesa con la lettura", "umidita_avvio", 30.0, "00000", 0.0, "umidita_avvio"),
])
async def test_rilievo_scelta_letta_dopo_lo_scadere(hass: HomeAssistant, nome: str, caso: str, secondi: float,
                                                    codice: str, spia_da: float | None, atteso: str) -> None:
    assert _qc5_letta(hass, caso, secondi, codice, spia_da) == atteso, nome


@pytest.mark.parametrize(("nome", "caso", "secondi", "codice", "spia_da"), [
    # letta nello stesso decimo dello scadere: la rilettura allo scadere la vede, è scelta nell'attesa
    ("fine Umidità nello stesso decimo", "umidita_fine", 28.0, "00006", None),
    ("fine Umidità prima dello scadere", "umidita_fine", 27.0, "00006", None),
    ("fine Umidità con un'altra velocità", "umidita_fine", 32.0, "00003", None),
    ("avvio Umidità nello stesso decimo", "umidita_avvio", 28.0, "00000", None),
    # Umidità partita prima della lettura: la Velocità 0 è una scelta durante l'Umidità (regole di prima)
    ("avvio Umidità già partita", "umidita_avvio", 30.0, "00000", -1.0),
])
async def test_controllo_scelta_letta_non_dopo_lo_scadere(hass: HomeAssistant, nome: str, caso: str, secondi: float,
                                                          codice: str, spia_da: float | None) -> None:
    assert _qc5_letta(hass, caso, secondi, codice, spia_da) == "", nome
