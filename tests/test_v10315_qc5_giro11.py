"""10.3.15, giro 11 del controllo completo (agente g11-c5): QC5 = A anche nell'attesa della fine e per la Velocità 0
dell'Umidità («la scelta conta nella fase in cui è fatta»).

1. Attesa della fine (583 casi della lista C_QC5, per esempio C|DELTA|s0|a2|L3.7|card_u|0|37.0|card_u|1|38.1): tasto 0
   nell'attesa della fine del Δ Temp. (VMC lenta, ancora in viaggio allo scadere) e tasto Velocità 1 dopo lo scadere.
   Con QC5 = A il tasto 1 conta dopo il ripristino: a fine allerta Velocità 1. Sulla base a7df234 la rilettura aspettava
   anche il tasto 1, il ripristino partiva dopo il tasto e lo cancellava (finale 0). Ora la rilettura non aspetta il tasto
   con la velocità dell'allerta premuto dopo lo scadere dell'attesa della fine (anche nello stesso decimo), il ripristino
   parte con la velocità letta senza il tasto e il Rimando della Scelta tratta il comando del ripristino (deciso allo
   scadere, prima del tasto) come in viaggio prima della scelta: arrivato il ripristino, rimanda il tasto. Gemelle: Lim. Δ
   Punto di Rugiada senza Inquinanti (Velocità 0), Umidità partita da Velocità 0 (velocità di avvio).
2. Umidità con la Velocità 0 dopo lo scadere dell'attesa dell'avvio (per esempio C|UMID|s0|a6|L3.7|card_u|1|37.0|card_u|0|38.1):
   lo 0 conta dopo l'avvio (velocità cambiata e mantenuta, A21); la rilettura non lo aspetta, l'Umidità parte con la
   velocità del tasto di prima e il Rimando rimanda lo 0 quando il comando d'avvio è arrivato.

Prove con i modelli resi da Home Assistant e dal codice tradotto della modalità nativa (devono dare lo stesso risultato).
Sulla base a7df234 i «rilievo» falliscono (la rilettura aspetta il tasto; la variabile ``qc5_dopo_lo_scadere`` del Rimando
non c'è).
"""

from __future__ import annotations

import time

import pytest
from homeassistant.core import HomeAssistant

from .test_v10312_rimando import _rendi, _rimando, _Stato
from .test_v10313_osservazioni import _passo
from .test_v10315_qc2_qc5 import AVVIO, COMANDI, IN_VIAGGIO, IP, LETTURE, SCELTA, SPIA_UMIDITA, VENTOLA, _metti, _ore

DELTA = "sensor.vmc_master_delta_temp_verifica_soglia"
PDR = "sensor.vmc_master_punto_di_rugiada_verifica_confronto"
ALLERTA_UMIDITA = "sensor.vmc_master_alert_monitoraggio_umidita"
SPIA_DELTA = "input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia"
UMIDITA_DA_0 = "input_boolean.vmc_master_spia_umidita_velocita_0"
INQUINANTI = "input_boolean.vmc_master_spia_co2_o_voc"
OPZIONE_UMIDITA = "input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita"


def _rilettura(hass: HomeAssistant, evento: str, prima: str, dopo: str, qc5: str = "A") -> bool:
    """Rilettura allo scadere (ora): tasto ``prima`` premuto 1 s prima e già letto (la VMC è a quella velocità), tasto
    ``dopo`` 0,5 s dopo lo scadere, ancora in viaggio; True = la rilettura aspetta ancora il tasto ``dopo`` (stesso schema
    di test_v10315_qc5_qc6_giro10)."""
    ora = round(time.time(), 1)
    letta = prima
    # Ultima Scelta scritta 1 s fa: la regola della Velocità 0 nello stesso istante dell'avvio (``zero_all_avvio``) non
    # entra (dipende dall'ora della prova)
    _metti(hass, SCELTA, f"0000{dopo}|{ora + 0.5:.1f}|scheda", ora - 1.0)
    _metti(hass, LETTURE, _ore(ora, {f"v{prima}": 0.2} | ({"v0": -60.0} if prima != "0" else {})))
    _metti(hass, COMANDI, _ore(ora, {"v1": -30.0}))
    _metti(hass, IN_VIAGGIO, f"3.7|{prima}@{ora - 1.0:.1f}|{dopo}@{ora + 0.5:.1f}")
    _metti(hass, VENTOLA, f"0,0000{letta}")
    _metti(hass, IP, "ON-Line")
    _metti(hass, AVVIO, "Notturna")
    hass.states.async_set("select.vmc_master_speed_umidita", "Notturna")  # l'aiutante della modalità nativa
    _metti(hass, UMIDITA_DA_0, "on")
    passo = _passo("Rilettura della velocità allo scadere di un'attesa")
    (ciclo,) = [p for p in passo["then"] if "repeat" in p]
    testo = ciclo["repeat"]["while"][0]["value_template"]
    reso = _rendi(hass, testo, {"repeat": {"index": 1}, "trigger": {"id": evento},
                                "qc5_ora_dello_scadere": ora if qc5 == "A" else 0})
    return reso.strip() == "True"


@pytest.mark.parametrize(("nome", "evento", "prima", "dopo"), [
    # come C|DELTA|s0|a2|L3.7|card_u|0|37.0|card_u|1|38.1: tasto 1 dopo lo scadere dell'attesa della fine del Δ Temp.
    ("delta_fine_uno", "delta_temp_OFF", "0", "1"),
    # come C|PDR|s0|a2|L3.7|card_u|1|73.0|card_u|0|74.0: tasto 0 dopo lo scadere dell'attesa della fine del Lim. Δ PdR
    ("pdr_fine_zero", "Rip. Vel. 3 No PdR", "1", "0"),
    # come C|UMID|s0|a6|L3.7|card_u|0|85.0|card_u|6|86.1: velocità di avvio (Notturna) dopo lo scadere della fine
    ("umidita_fine_avvio", "spia_umidita_off", "0", "6"),
    # come C|UMID|s0|a6|L3.7|card_u|1|37.0|card_u|0|38.1: Velocità 0 dopo lo scadere dell'avvio dell'Umidità
    ("umidita_avvio_zero", "spia_umidita_on", "1", "0"),
])
async def test_rilievo_rilettura_non_aspetta_il_tasto(hass: HomeAssistant, nome: str, evento: str, prima: str,
                                                      dopo: str) -> None:
    """La rilettura non aspetta il tasto premuto dopo lo scadere (sulla base a7df234 lo aspettava)."""
    assert _rilettura(hass, evento, prima, dopo) is False, nome


@pytest.mark.parametrize(("nome", "evento", "prima", "dopo", "qc5"), [
    # quattro scelte Q2 (D2): un'altra velocità nell'attesa della fine, la Velocità 0 del Lim. Δ PdR con gli Inquinanti
    # in corso e la Velocità 0 dopo lo scadere della memoria del Δ Temp. non si aspettano più (contano nella fase dopo:
    # tests/test_q2_d2_tasto_dopo_lo_scadere.py); prima si aspettavano
    # con «qc5» = 'B' si aspetta tutto come prima
    ("delta_fine_uno_b", "delta_temp_OFF", "0", "1", "B"),
    ("umidita_avvio_zero_b", "spia_umidita_on", "1", "0", "B"),
])
async def test_controllo_rilettura_come_prima(hass: HomeAssistant, nome: str, evento: str, prima: str, dopo: str,
                                             qc5: str) -> None:
    assert _rilettura(hass, evento, prima, dopo, qc5) is True, nome


def _modello(nome: str) -> str:
    variabili = _rimando()["variables"]
    assert nome in variabili, f"manca la variabile {nome} del Rimando della Scelta"
    return variabili[nome]


def _qc5(hass: HomeAssistant, caso: str, secondi: float, codice: str = "", fonte: str = "scheda",
         inquinanti: str = "off", prima: str = "00001") -> str:
    """Variabile ``qc5_dopo_lo_scadere`` resa alla scelta (ora): condizione dell'evento cambiata ``secondi`` fa."""
    ts = round(time.time(), 1)
    da = ts - secondi
    _metti(hass, INQUINANTI, inquinanti)
    _metti(hass, OPZIONE_UMIDITA, "on")
    hass.states.async_set(OPZIONE_UMIDITA.replace("input_boolean.", "switch."), "on")
    _metti(hass, AVVIO, "Notturna")
    hass.states.async_set("select.vmc_master_speed_umidita", "Notturna")
    _metti(hass, UMIDITA_DA_0, "on", ts - 100)
    allerta = ""
    if caso == "delta":
        _metti(hass, DELTA, "No", da)
        allerta = "delta"
    elif caso == "pdr":
        _metti(hass, PDR, "Va bene", da)
        allerta = "pdr"
    elif caso == "umidita_fine":
        _metti(hass, SPIA_UMIDITA, "on", ts - 90)
        _metti(hass, ALLERTA_UMIDITA, "Nessuna Allerta", da)
    elif caso == "umidita_avvio":
        _metti(hass, SPIA_UMIDITA, "off", ts - 90)
        _metti(hass, ALLERTA_UMIDITA, "Allerta", da)
    variabili = {"trigger": {"to_state": _Stato(f"{codice}|{ts}|{fonte}"),
                             "from_state": _Stato(f"{prima}|{ts - 1.0}|scheda")},
                 "codice": codice,
                 "indice": int(codice), "ts_scelta": ts, "allerta_scelta": allerta}
    return _rendi(hass, _modello("qc5_dopo_lo_scadere"), variabili).strip()


@pytest.mark.parametrize(("caso", "secondi", "codice"), [
    ("delta", 4.5, "00001"),          # 0,5 s dopo lo scadere dei 4 s dell'attesa della fine
    ("delta", 4.0, "00001"),          # nello stesso decimo dello scadere (punto 7: vale come premuto dopo)
    ("pdr", 17.0, "00000"),
    ("umidita_fine", 28.1, "00006"),  # velocità di avvio (Notturna) dell'Umidità partita da Velocità 0
    ("umidita_avvio", 28.1, "00000"),
])
async def test_rilievo_scelta_dopo_lo_scadere(hass: HomeAssistant, caso: str, secondi: float, codice: str) -> None:
    assert _qc5(hass, caso, secondi, codice) == caso


@pytest.mark.parametrize(("nome", "caso", "secondi", "argomenti"), [
    ("Δ Temp. prima dello scadere", "delta", 3.9, {"codice": "00001"}),
    ("Δ Temp. un'altra velocità", "delta", 4.5, {"codice": "00003"}),
    ("Δ Temp. scelta dall'App", "delta", 4.5, {"codice": "00001", "fonte": "lettura"}),
    ("Δ Temp. oltre 13 s dallo scadere", "delta", 17.5, {"codice": "00001"}),
    ("Lim. Δ PdR con gli Inquinanti", "pdr", 17.0, {"codice": "00000", "inquinanti": "on"}),
    ("Lim. Δ PdR prima dello scadere", "pdr", 15.0, {"codice": "00000"}),
    ("fine Umidità con un'altra velocità", "umidita_fine", 28.1, {"codice": "00003"}),
    ("avvio Umidità nello stesso decimo (zero all'avvio, regola di prima)", "umidita_avvio", 28.0, {"codice": "00000"}),
    ("avvio Umidità con un'altra velocità", "umidita_avvio", 28.1, {"codice": "00003"}),
    # C|UMID|s3|a6|L3.7|card_u|0|37.0|card_u|0|38.2: tasto 0 dopo un altro tasto 0 premuto prima dello scadere: l'Umidità
    # parte da Velocità 0, che ferma il suo ciclo (il ritorno alla velocità di avvio è una sua decisione): non si rimanda
    ("avvio Umidità dopo un'altra Velocità 0", "umidita_avvio", 28.1, {"codice": "00000", "prima": "00000"}),
])
async def test_controllo_scelta_non_dopo_lo_scadere(hass: HomeAssistant, nome: str, caso: str, secondi: float,
                                                    argomenti: dict) -> None:
    assert _qc5(hass, caso, secondi, **argomenti) == "", nome


def _passo_qc5() -> dict:
    azioni = _rimando()["actions"]
    (attesa,) = [p for p in azioni if "Attesa dell'arrivo del comando in viaggio" in p.get("alias", "")]
    passi = [p for p in attesa["repeat"]["sequence"] if "variables" in p and "qc5_comandi_dell_evento" in p["variables"]]
    assert len(passi) == 1, "manca il passo QC5 nell'attesa del comando in viaggio del Rimando"
    return passi[0]["variables"]


@pytest.mark.parametrize(("nome", "spia", "comandi", "attesi"), [
    # evento non ancora partito: il comando mandato dopo la scelta è dell'evento deciso allo scadere
    ("evento non partito", ("on", 0.0), {"v0": 2.0}, [0]),
    # ripristino partito 3 s dopo la scelta: il suo comando (stesso decimo) è in viaggio, uno mandato 5 s dopo no
    ("ripristino partito", ("off", 3.0), {"v0": 3.0, "v3": 5.0}, [0]),
    # comando della velocità scelta: non conta
    ("stessa velocità", ("off", 3.0), {"v1": 3.0}, []),
])
async def test_rilievo_comandi_dell_evento(hass: HomeAssistant, nome: str, spia: tuple, comandi: dict,
                                           attesi: list) -> None:
    ts = round(time.time(), 1) - 6.0
    _metti(hass, SPIA_DELTA, spia[0], ts + spia[1] if spia[0] == "off" else ts - 60)
    _metti(hass, COMANDI, _ore(ts, comandi))
    variabili = _passo_qc5()
    base = {"qc5_dopo_lo_scadere": "delta", "ts_scelta": ts, "indice": 1, "in_viaggio": [],
            "pari_alla_scelta": [], "invio_in_viaggio": 0, "repeat": {"index": 2}}
    ora = _rendi(hass, variabili["qc5_ora_dell_evento"], base).strip()
    atteso_ora = round(ts + spia[1], 1) if spia[0] == "off" else 0
    assert round(float(ora), 1) == atteso_ora, nome
    base["qc5_ora_dell_evento"] = float(ora)
    reso = _rendi(hass, variabili["qc5_comandi_dell_evento"], base).strip()
    assert reso == str(attesi), nome


async def test_rilievo_condizioni_del_rimando() -> None:
    """Il Rimando non si ferma per «niente in viaggio» né per «velocità dell'allerta nell'attesa della fine» quando la
    scelta è dopo lo scadere (QC5); con l'evento non ancora partito l'attesa continua."""
    azioni = _rimando()["actions"]
    testi = [p.get("value_template", "") for p in azioni if p.get("condition") == "template"]
    assert any("tasto_prima_in_viaggio | int(-1) >= 0 or qc5_dopo_lo_scadere != ''" in t for t in testi)
    # quattro scelte Q2 (D2): l'evento generico ('evento') non basta (la fine è dei quattro eventi del QC5); quattro
    # scelte Q2 (R1): salvo la copia di una memoria dell'Umidità di un'altra velocità decisa dopo lo scadere
    # («copia_dopo_lo_scadere»: la velocità di avvio scelta nell'attesa della fine si rimanda)
    # quattro scelte Q5 (FA): salvo anche la velocità di avvio dell'Umidità con un comando dell'automazione in viaggio
    # («avvio_umidita and in_viaggio | length > 0»: il comando arriva dopo la scelta e la cancella, la scelta si rimanda;
    # quattro scelte Q6, Q6C-10: se il rimando parte prima della fine dell'Umidità; quattro scelte Q7, Q7B-3: il rimando
    # non parte prima del passo, «as_timestamp(now())»; prima «((invio_in_viaggio | float(0)) + 8 - fine_umidita)»)
    assert any(t.strip().startswith("{%- set avvio") and "qc5_dopo_lo_scadere not in ['', 'evento'] or copia_dopo_lo_scadere"
               " or avvio_umidita and in_viaggio | length > 0 and ([(invio_in_viaggio | float(0)) + 8,"
               " as_timestamp(now())] | max - fine_umidita) | round(1) < -1 or not ((allerta_scelta" in t for t in testi)
    variabili = _passo_qc5()
    assert "qc5_ora_dell_evento | float(0) == 0 and repeat.index <= 15" in variabili["invio_in_viaggio"]
    assert variabili["in_viaggio"].strip() == "{{ in_viaggio + qc5_comandi_dell_evento }}"
    # quattro scelte Q7 (Q7B-2): anche i comandi dell'evento con la velocità di un comando già in viaggio alla scelta
    # (il ripristino di fine Umidità della velocità memorizzata con la sua copia in viaggio) sono pari alla scelta, non
    # una velocità nuova (A27 N.B., QC5 A); prima «{{ pari_alla_scelta + qc5_comandi_dell_evento }}»
    assert "namespace(l=pari_alla_scelta + qc5_comandi_dell_evento)" in variabili["pari_alla_scelta"]
    assert "loop.index0 in in_viaggio and loop.index0 not in ns.l" in variabili["pari_alla_scelta"]

