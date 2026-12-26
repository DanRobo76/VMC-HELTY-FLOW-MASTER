"""Quattro scelte Q2 (D2): un tasto della finestra Telecomando premuto dopo lo scadere dell'attesa di un evento conta per
la fase dopo, di ogni evento e con ogni velocità: la rilettura allo scadere non lo aspetta (ciclo della rilettura,
``tasto_dopo_lo_scadere``), l'Automazione VMC Master annota l'evento allo scadere e la sua decisione
(``input_text.vmc_master_evento_allo_scadere``, «ORA DELLO SCADERE|ORA DELLA DECISIONE|EVENTO») e il Rimando della
Scelta tiene in viaggio i comandi che l'evento manda dopo il tasto, anche la copia di una memoria con la VMC già alla sua
velocità, fino al loro arrivo (``qc5_dopo_lo_scadere`` = 'evento', ``qc5_ora_dell_evento``, attesa del comando in
viaggio).

Foglio Logiche A27 N.B. «UNA VELOCITA' SCELTA DOPO LO SCADERE DI UN'ATTESA CONTA PER LA FASE IN CUI E' SCELTA, ANCHE SE
L'AUTOMAZIONE ASPETTA ANCORA CHE LA VMC ESEGUA UN TASTO PREMUTO PRIMA» e «UNA VELOCITA' SCELTA MENTRE UN COMANDO
DELL'AUTOMAZIONE E' ANCORA IN VIAGGIO VERSO LA VMC NON VIENE CANCELLATA: QUANDO IL COMANDO E' ARRIVATO LA SCELTA VIENE
RIMANDATA»; «DOPO LA RIPARTENZA LA VELOCITA' 0 NON VIENE PIU' RIMANDATA» (la Velocità 0 dopo lo scadere dell'avvio degli
Inquinanti resta fuori).

Gemelli del giro Q1 (codice d7242df), finale = velocità dell'evento, atteso = l'ultimo tasto:
``X|UMID|s3|a6|L3.7|press|0|44.0|card_u|3|49.1|press|0|53.1|card_u|1|57.0`` (la memoria della Velocità 0 scaduta a
48,0 s aspettava i tasti 3 e 1 e a 60,0 s mandava la Velocità 0 dopo il tasto 1) e
``X|UMID|s3|a6|L3.7|press|0|44.0|card_u|3|49.1|press|0|53.1|card_u|6|57.0`` (copia della Velocità 0 con la VMC già a 0,
arrivata dopo il tasto 6).

Modelli resi da Home Assistant e dal codice tradotto della modalità nativa (``_rendi``: stesso risultato). Le prove
«rilievo» falliscono sul codice d7242df e passano dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

import time

import pytest
from homeassistant.core import HomeAssistant

from .test_v10312_rimando import _rendi, _rimando, _Stato
from .test_v10315_qc2_qc5 import COMANDI, _metti, _ore
from .test_v10315_qc5_giro11 import _passo_qc5, _rilettura

EVENTO = "input_text.vmc_master_evento_allo_scadere"
LETTA = "sensor.vmc_master_status_ventola_lettura_codice_interpretato"


# --------------------------------------------------------------------------------------- rilettura allo scadere
@pytest.mark.parametrize(("nome", "evento", "prima", "dopo"), [
    # memoria della Velocità 0 dell'Umidità (il primo gemello), tasto 3 dopo lo scadere
    ("umidita_memoria_tre", "umidita_velocita_0", "0", "3"),
    # un'altra velocità nell'attesa della fine del Δ Temp.: conta dopo il ripristino
    ("delta_fine_tre", "delta_temp_OFF", "0", "3"),
    # Lim. Δ PdR con gli Inquinanti in corso: la Velocità 0 conta dopo il ripristino
    ("pdr_inquinanti_zero", "Rip. Vel. 3 No PdR se Spia Inquinanti ON", "3", "0"),
    # Velocità 0 dopo lo scadere della memoria del Δ Temp.
    ("delta_memoria_zero", "spia_velocita_notturna_delta_temp", "6", "0"),
    # memoria della Velocità 1 degli Inquinanti, tasto 3
    ("inquinanti_memoria_tre", "spia_velocita_1_inquinanti_co2_voc", "1", "3"),
])
async def test_rilievo_rilettura_non_aspetta_il_tasto(hass: HomeAssistant, nome: str, evento: str, prima: str,
                                                      dopo: str) -> None:
    """Il tasto premuto 0,5 s dopo lo scadere non si aspetta (su d7242df si aspettava, salvo la velocità dell'allerta)."""
    assert _rilettura(hass, evento, prima, dopo) is False, nome


@pytest.mark.parametrize(("nome", "evento", "prima", "dopo"), [
    ("umidita_memoria_tre_b", "umidita_velocita_0", "0", "3"),
    ("delta_fine_tre_b", "delta_temp_OFF", "0", "3"),
])
async def test_controllo_qc5_b(hass: HomeAssistant, nome: str, evento: str, prima: str, dopo: str) -> None:
    """Con «qc5» = 'B' (ora dello scadere 0) si aspetta come prima."""
    assert _rilettura(hass, evento, prima, dopo, "B") is True, nome


# ------------------------------------------------------------------------------- Rimando: l'evento allo scadere
def _qc5(hass: HomeAssistant, evento: str, codice: str = "00003", fonte: str = "scheda", dopo: float = 1.1) -> str:
    """``qc5_dopo_lo_scadere`` del Rimando per la scelta (ora) fatta ``dopo`` secondi dopo lo scadere annotato in
    ``evento`` («ORA DELLA DECISIONE|EVENTO», l'ora della decisione in secondi dallo scadere, 0 = non ancora)."""
    ts = round(time.time(), 1)
    scadere = round(ts - dopo, 1)
    decisione, nome = evento.split("|")
    _metti(hass, EVENTO, f"{scadere}|{round(scadere + float(decisione), 2) if float(decisione) else 0}|{nome}")
    variabili = {"trigger": {"to_state": _Stato(f"{codice}|{ts}|{fonte}"),
                             "from_state": _Stato(f"00006|{ts - 6.0}|scheda")},
                 "codice": codice, "indice": int(codice), "ts_scelta": ts, "allerta_scelta": ""}
    return _rendi(hass, _rimando()["variables"]["qc5_dopo_lo_scadere"], variabili).strip()


@pytest.mark.parametrize(("nome", "evento", "codice"), [
    ("memoria dell'Umidità, tasto 3", "0|umidita_velocita_0", "00003"),
    ("memoria dell'Umidità, tasto 6", "0|umidita_velocita_0", "00006"),
    ("memoria del Δ Temp., tasto 0", "0|spia_velocita_notturna_delta_temp", "00000"),
    ("avvio degli Inquinanti, tasto 3", "0|inquinanti_co2_voc_on", "00003"),
])
async def test_rilievo_evento_non_ancora_deciso(hass: HomeAssistant, nome: str, evento: str, codice: str) -> None:
    """Tasto dopo lo scadere di un evento che non ha ancora deciso: 'evento' (su d7242df '')."""
    assert _qc5(hass, evento, codice) == "evento", nome


@pytest.mark.parametrize(("nome", "argomenti"), [
    ("decisione già presa prima del tasto", {"evento": "0.5|umidita_velocita_0"}),
    ("scelta dall'App", {"evento": "0|umidita_velocita_0", "fonte": "lettura"}),
    ("oltre 13 secondi dallo scadere", {"evento": "0|umidita_velocita_0", "dopo": 13.5}),
    ("prima dello scadere", {"evento": "0|umidita_velocita_0", "dopo": -0.5}),
    ("nello stesso decimo dello scadere", {"evento": "0|umidita_velocita_0", "dopo": 0.0}),
    # dopo la ripartenza la Velocità 0 non viene più rimandata (A27 N.B.)
    ("Velocità 0 all'avvio degli Inquinanti", {"evento": "0|inquinanti_co2_voc_on", "codice": "00000"}),
])
async def test_controllo_nessun_evento(hass: HomeAssistant, nome: str, argomenti: dict) -> None:
    assert _qc5(hass, **argomenti) == "", nome


def _ora_dell_evento(hass: HomeAssistant, decisione: float, nuovo: bool) -> float:
    """``qc5_ora_dell_evento`` con l'evento generico, in secondi dalla scelta (0 = non ancora partito)."""
    ts = round(time.time(), 1) - 6.0
    scadere = ts + 3.0 if nuovo else ts - 1.0
    _metti(hass, EVENTO, f"{scadere}|{ts + decisione if decisione else 0}|umidita_velocita_0")
    base = {"qc5_dopo_lo_scadere": "evento", "ts_scelta": ts, "indice": 3, "in_viaggio": [],
            "pari_alla_scelta": [], "invio_in_viaggio": 0, "repeat": {"index": 2}}
    ora = float(_rendi(hass, _passo_qc5()["qc5_ora_dell_evento"], base).strip())
    return round(ora - ts, 1) if ora else 0.0


@pytest.mark.parametrize(("nome", "decisione", "nuovo", "atteso"), [
    ("decisa 2 s dopo la scelta", 2.0, False, 2.0),
    # un evento nuovo, scaduto dopo la scelta: quello di prima aveva già deciso
    ("evento nuovo dopo la scelta", 0.0, True, 3.0),
])
async def test_rilievo_ora_dell_evento(hass: HomeAssistant, nome: str, decisione: float, nuovo: bool,
                                       atteso: float) -> None:
    """L'ora della decisione dell'evento (su d7242df 0: l'evento non partiva mai)."""
    assert _ora_dell_evento(hass, decisione, nuovo) == atteso, nome


async def test_controllo_evento_non_ancora_deciso(hass: HomeAssistant) -> None:
    """Decisione non ancora presa: 0, l'attesa continua."""
    assert _ora_dell_evento(hass, 0.0, False) == 0.0


def _comandi_dell_evento(hass: HomeAssistant, comando: float) -> str:
    """``qc5_comandi_dell_evento`` con il tasto 3 6 s fa, l'evento scaduto 1 s prima e la decisione 2 s dopo il tasto;
    comando 0 mandato ``comando`` s dopo il tasto."""
    ts = round(time.time(), 1) - 6.0
    _metti(hass, EVENTO, f"{ts - 1.0}|{ts + 2.0}|umidita_velocita_0")
    _metti(hass, COMANDI, _ore(ts, {"v0": comando}))
    base = {"qc5_dopo_lo_scadere": "evento", "ts_scelta": ts, "indice": 3, "in_viaggio": [],
            "pari_alla_scelta": [], "invio_in_viaggio": 0, "repeat": {"index": 2}}
    base["qc5_ora_dell_evento"] = float(_rendi(hass, _passo_qc5()["qc5_ora_dell_evento"], base).strip())
    return _rendi(hass, _passo_qc5()["qc5_comandi_dell_evento"], base).strip()


async def test_rilievo_comando_dopo_la_decisione(hass: HomeAssistant) -> None:
    """Il comando 0 mandato 4 s dopo il tasto, dopo la decisione: non è dell'evento (su d7242df l'evento non partiva mai
    e ogni comando dopo la scelta era dell'evento)."""
    assert _comandi_dell_evento(hass, 4.0) == "[]"


async def test_controllo_comando_prima_della_decisione(hass: HomeAssistant) -> None:
    """Il comando 0 della memoria mandato 2 s dopo il tasto, alla decisione: è dell'evento."""
    assert _comandi_dell_evento(hass, 2.0) == "[0]"


# ------------------------------------------------------------------- Rimando: la copia con la VMC già a quella velocità
def _fine_attesa(hass: HomeAssistant, qc5: str, comando: float) -> bool:
    """Condizione di fine dell'attesa del comando in viaggio del Rimando (ora): tasto 3 6 s fa, VMC letta a Velocità 0
    da 20 s, comando 0 dell'evento mandato ``comando`` s dopo il tasto e in viaggio (copia della memoria della
    Velocità 0). Vero = l'attesa finisce (il comando vale come arrivato)."""
    ts = round(time.time(), 1) - 6.0
    _metti(hass, LETTA, "Velocità 0", ts - 14.0)
    _metti(hass, COMANDI, _ore(ts, {"v0": comando}))
    azioni = _rimando()["actions"]
    (attesa,) = [p for p in azioni if "Attesa dell'arrivo del comando in viaggio" in p.get("alias", "")]
    testo = attesa["repeat"]["until"][0]["value_template"]
    variabili = {"qc5_dopo_lo_scadere": qc5, "ts_scelta": ts, "indice": 3, "in_viaggio": [0], "pari_alla_scelta": [0],
                 "invio_in_viaggio": ts - 9.0, "tasto_prima_in_viaggio": -1, "invio_tasto_di_prima": 0,
                 "repeat": {"index": 3}}
    return _rendi(hass, testo, variabili).strip() == "True"


async def test_rilievo_copia_con_la_vmc_gia_a_quella_velocita(hass: HomeAssistant) -> None:
    """Il secondo gemello: la copia della Velocità 0 mandata 2 s dopo il tasto con la VMC già a 0 è in viaggio fino al
    suo arrivo (su d7242df valeva come arrivata e il tasto si rimandava subito, prima della copia)."""
    assert _fine_attesa(hass, "evento", 2.0) is False


@pytest.mark.parametrize(("nome", "qc5", "comando"), [
    # gli altri eventi del Punto QC5: come prima
    ("fine del Δ Temp.", "delta", 2.0),
    # comando mandato prima del tasto: è di prima, già arrivato
    ("comando prima del tasto", "evento", -0.5),
])
async def test_controllo_copia_arrivata(hass: HomeAssistant, nome: str, qc5: str, comando: float) -> None:
    assert _fine_attesa(hass, qc5, comando) is True, nome
