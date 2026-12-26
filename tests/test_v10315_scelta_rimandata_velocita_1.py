"""10.3.15, giro 25 (agente g25-d): la velocità scelta cancellata da un comando in viaggio e rimandata dal Rimando della
Scelta.

1. Velocità 1 (la velocità del Δ Temp.) scelta prima dell'inizio del Δ Temp. con un comando dell'Umidità in viaggio
   (26 casi di g24-u, ``Q|UMID|DELTA|s3|a6|L3.7|press|1|38.0..40.5|delta44e``, e i gemelli con la VMC ferma ``s0``):
   la Velocità 3 portata dal comando in viaggio arriva, il Δ Temp. la memorizza al suo inizio e il Rimando della Scelta
   rimandava la Velocità 1 come una scelta normale (VMC non ancora alla Velocità 1: nessuna allerta riconosciuta), e
   nessun trigger di memoria del Δ Temp. prende la Velocità 1: a fine Δ Temp. la VMC tornava alla Velocità 3 invece
   che alla Velocità 1 in uso all'inizio dell'allerta (Foglio Logiche D6 «A FINE ALLERTA: RIPRISTINO DELLA VELOCITA' IN
   USO», A27 N.B. «QUANDO IL COMANDO E' ARRIVATO LA SCELTA VIENE RIMANDATA»). Ora il Rimando riconosce il Δ Temp. anche
   con la Velocità 1 scelta prima del suo inizio e la VMC non ancora alla Velocità 1, e la Velocità 1 diventa subito la
   memoria del Δ Temp. (passo nuovo); scelta nello stesso decimo dell'inizio o dopo non cambia la memoria (D6
   «SCEGLIERE VELOCITA' 1 NON CAMBIA LA MEMORIA»).
2. QC2 (``C|UMID|s0|a6|L3.7|press|1|38.5|card_u|6|46.0``, ``…|press|3|…``): la Velocità 1 dall'App con il comando
   d'avvio dell'Umidità in viaggio, rimandata dal Rimando della Scelta (comando a 45,95 s, dopo la lettura a 38,95 s),
   poi la velocità di avvio: la prova di S1 (giro 19) «velocità letta prima di un comando della stessa velocità mandato
   dopo la lettura» la prendeva per una velocità portata da un comando dell'automazione (fine VMC 0 invece di 1). Il
   Rimando ripete l'ultima scelta dell'utente: il Registro Comandi e Scelte segna 0 nell'ora della decisione
   dell'automazione (campi 8-15). Ora la prova guarda l'ora della decisione in tutti i 6 punti di S1 (QC2, fine del Δ
   Temp., fine dell'Umidità, QC6 due cicli, G5).

Prove con i modelli resi da Home Assistant e dal codice tradotto della modalità nativa (devono dare lo stesso
risultato). Le prove «rilievo» falliscono sulla base b169b1d e passano dopo; le prove «regola» passano su tutte e due.
"""

from __future__ import annotations

import time

import pytest
from homeassistant.core import HomeAssistant

from .test_v10312_rimando import SPIA_DELTA, _allerta_in_corso, _rendi, _rimando
from .test_v10313_osservazioni import _automazione, _comuni, _letture, _passo
from .test_v10315_qc2_velocita_imposta import (COMANDI, IN_VIAGGIO, LETTURE, SCELTA, SENSORE_DELTA, _fine_umidita,
                                               _metti, _umidita_s1)

MEMORIA_1 = "input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore"
ALIAS_PASSO = "Velocità 1 (la velocità del Δ Temp.) scelta prima dell'inizio del Δ Temp."


# ------------------------------------------------------------------------------------------------------------------
# 1. Rimando della Scelta: Velocità 1 scelta prima dell'inizio del Δ Temp. con la VMC non ancora alla Velocità 1
# ------------------------------------------------------------------------------------------------------------------

def _valori_rimando(hass: HomeAssistant, indice: int, ts_scelta: float) -> dict:
    blocchi = [p["variables"] for p in _rimando()["actions"] if "variables" in p]
    (prima,) = [b for b in blocchi if "chiave" in b]
    (variabili,) = [b for b in blocchi if "allerta" in b]
    valori = {"indice": indice, "segna_subito": False, "allerta_ora": "", "allerta_scelta": "", "ts_scelta": ts_scelta}
    valori["chiave"] = _rendi(hass, prima["chiave"], valori).strip()
    for nome in ("allerta", "memoria"):
        valori[nome] = _rendi(hass, variabili[nome], valori).strip()
    return valori


def _delta_iniziato(hass: HomeAssistant, letta: int, inizio: float) -> None:
    """Δ Temp. in corso dall'istante ``inizio`` (spia accesa allora), VMC letta a ``letta``."""
    _allerta_in_corso(hass, "delta", letta)
    for entita in (SPIA_DELTA, SPIA_DELTA.replace("input_boolean.", "binary_sensor.")):
        hass.states.async_set(entita, "off")
        hass.states.async_set(entita, "on", timestamp=inizio)


def _passo_nuovo() -> dict:
    trovati = [p for p in _rimando()["actions"] if str(p.get("alias", "")).startswith(ALIAS_PASSO)]
    assert len(trovati) == 1, "manca il passo della Velocità 1 scelta prima dell'inizio del Δ Temp."
    return trovati[0]


CASI_RIMANDO = {
    # rilievo: Q|UMID|DELTA|s3|a6|L3.7|press|1|39.0|delta44e: Velocità 1 dall'App a 39,0 s, Δ Temp. iniziato a 44,0 s
    # con la Velocità 3 portata dal comando in viaggio, Rimando a 46,0 s con la VMC ancora alla Velocità 3 (base: '')
    "rilievo_velocita_1_prima_dell_inizio": (1, 3, -5.0, False, "delta", True),
    "rilievo_velocita_1_un_decimo_prima": (1, 3, -0.1, False, "delta", True),
    # rilievo: lo stesso con la memoria della Velocità 1 già accesa: segnata per il Δ Temp., il passo nuovo non serve
    "rilievo_memoria_gia_accesa": (1, 3, -5.0, True, "delta", False),
    # regola: nello stesso decimo dell'inizio o dopo vale come scelta durante l'allerta (D6: non cambia la memoria)
    "regola_stesso_decimo_dell_inizio": (1, 3, 0.0, False, "", False),
    "regola_dopo_l_inizio": (1, 3, 1.0, False, "", False),
    # regola: un'altra velocità con la VMC non alla Velocità 1 non è del Δ Temp. (si rimanda come prima)
    "regola_altra_velocita": (3, 2, -5.0, False, "", False),
    # regola: VMC già alla Velocità 1: come prima (segnata per il Δ Temp.), il passo nuovo no (scelta dopo l'inizio)
    "regola_vmc_alla_velocita_1": (1, 1, 1.0, False, "delta", False),
}


def _caso_rimando(hass: HomeAssistant, caso: str) -> dict:
    indice, letta, scelta_meno_inizio, memoria_accesa, _, _ = CASI_RIMANDO[caso]
    inizio = round(time.time() - 2.0, 1)
    _delta_iniziato(hass, letta, inizio)
    if memoria_accesa:
        hass.states.async_set(MEMORIA_1, "on")
        hass.states.async_set(MEMORIA_1.replace("input_boolean.", "binary_sensor."), "on")
    return _valori_rimando(hass, indice, round(inizio + scelta_meno_inizio, 1))


@pytest.mark.parametrize("caso", list(CASI_RIMANDO))
async def test_rimando_allerta_velocita_1_prima_dell_inizio_del_delta(hass: HomeAssistant, caso: str) -> None:
    """Variabile ``allerta`` del Rimando: il Δ Temp. anche con la Velocità 1 scelta prima del suo inizio e la VMC non
    ancora alla Velocità 1."""
    assert _caso_rimando(hass, caso)["allerta"] == CASI_RIMANDO[caso][4], caso


@pytest.mark.parametrize("caso", list(CASI_RIMANDO))
async def test_rilievo_condizione_del_passo_nuovo(hass: HomeAssistant, caso: str) -> None:
    """Condizione del passo nuovo che accende subito la memoria della Velocità 1 del Δ Temp. (sulla base il passo non
    c'è)."""
    valori = _caso_rimando(hass, caso)
    passo = _passo_nuovo()
    reso = _rendi(hass, passo["if"][0]["value_template"], valori).strip()
    assert reso == str(CASI_RIMANDO[caso][5]), caso


def test_rilievo_passo_nuovo_accende_la_memoria_della_velocita_1() -> None:
    """Il passo nuovo accende la memoria della Velocità 1 del Δ Temp. prima di spegnere le altre 7, e viene prima del
    passo che segna la scelta per l'allerta (con la memoria accesa non si segna e non si rimanda)."""
    passo = _passo_nuovo()
    accendi, spegni = passo["then"]
    assert accendi == {"action": "input_boolean.turn_on", "target": {"entity_id": MEMORIA_1}}
    assert spegni["action"] == "input_boolean.turn_off"
    altre = [f"input_boolean.vmc_master_spia_velocita_{k}_delta_temp_verifica_soglia_valore"
             for k in ("0", "2", "3", "4", "iperventilazione", "notturna", "freecooling")]
    assert spegni["target"]["entity_id"] == altre
    alias = [str(p.get("alias", "")) for p in _rimando()["actions"]]
    i = [n for n, a in enumerate(alias) if a.startswith(ALIAS_PASSO)][0]
    assert alias[i + 1].startswith("Congelamento in corso, o Δ Temp. o Lim. Δ Punto di Rugiada in corso")
    testo = " ".join(alias) + " " + str(_rimando().get("description", ""))
    assert "SCEGLIERE VELOCITA' 1 NON CAMBIA LA MEMORIA" in testo
    assert "diventa subito la memoria del Δ Temp." in testo


# ------------------------------------------------------------------------------------------------------------------
# 2. QC2 e gli altri punti di S1: il comando del Rimando della Scelta non è una decisione dell'automazione
# ------------------------------------------------------------------------------------------------------------------

def _registro16(t0: float, comandi: dict[str, float], decisioni: dict[str, float]) -> str:
    """Registro dei comandi con 16 campi: ora dell'ultimo comando di ogni velocità (0-7) e ora dell'ultima decisione
    dell'automazione (8-15; 0 = il comando ripete l'ultima scelta dell'utente)."""
    ore = [round(t0 + comandi[f"v{i}"], 2) if f"v{i}" in comandi else 0.0 for i in range(8)]
    ore += [(round(t0 + decisioni[f"v{i}"], 2) if decisioni[f"v{i}"] else 0) if f"v{i}" in decisioni else 0.0
            for i in range(8)]
    return "|".join(str(x) for x in ore)


# C|UMID|s0|a6|L3.7|press|1|38.5|card_u|6|46.0 con la velocità di avvio 2 al posto della Notturna: comando d'avvio a
# 38,0 s, Velocità 1 dall'App a 38,5 s letta a 38,95 s, comando d'avvio arrivato (letto a 42,0 s), Rimando della
# Velocità 1 a 45,95 s (decisione 0: ripete la scelta), tasto della velocità di avvio a 46,0 s
LETTURE_QC2 = {"v0": 0.0, "v1": 38.95, "v2": 42.0}
COMANDI_QC2 = {"v2": 38.0, "v1": 45.95}

CASI_QC2 = {
    # rilievo: la Velocità 1 rimandata dopo la lettura resta la velocità scelta prima (QC2 A; base: «-1», fine VMC 0)
    "rilievo_velocita_rimandata": ({"v2": 38.0, "v1": 0}, "1"),
    # regola: la Velocità 1 mandata dopo la lettura da una decisione dell'automazione (per esempio il Δ Temp.): niente
    "regola_decisione_dell_automazione": ({"v2": 38.0, "v1": 45.95}, "-1"),
}


@pytest.mark.parametrize("caso", list(CASI_QC2))
async def test_qc2_velocita_rimandata(hass: HomeAssistant, caso: str) -> None:
    """Evento della memoria della velocità di avvio (``qc2_velocita_scelta_prima``) con il Registro a 16 campi."""
    decisioni, atteso = CASI_QC2[caso]
    t0 = _umidita_s1(hass, 54.0, 2, "00002|46.0|scheda", LETTURE_QC2, {})
    hass.states.async_set("select.vmc_master_speed_umidita", "Velocità 2")   # la velocità di avvio nella modalità nativa
    _metti(hass, COMANDI, _registro16(t0, COMANDI_QC2, decisioni))
    testo = _passo("Punto QC2 (variabile")["variables"]["qc2_velocita_scelta_prima"]
    reso = _rendi(hass, testo, {"trigger": {"id": "umidita_velocita_2"}, "umidita_velocita_di_avvio": "avvio_da_0",
                                "qc2": "A", "lettura_ripartenza_black_out": 0}).strip()
    assert reso == atteso, caso


CASI_TENUTA = {
    # rilievo: Velocità 3 dall'App durante l'Umidità (letta a 48,0 s) rimandata dal Rimando della Scelta a 49,0 s (dopo la
    # lettura, decisione 0), poi la velocità di avvio a 50,0 s; condizione finita a 58,0 s, prima della memoria: a fine
    # Umidità resta la Velocità 3 (QC2 A; base: '', la Velocità 3 sembrava portata da un comando)
    "rilievo_velocita_rimandata": ({"v2": 38.0, "v3": 0}, "Velocità 3"),
    # regola: la Velocità 3 mandata dopo la lettura da una decisione dell'automazione: niente
    "regola_decisione_dell_automazione": ({"v2": 38.0, "v3": 49.0}, ""),
}


@pytest.mark.parametrize("caso", list(CASI_TENUTA))
async def test_fine_dell_umidita_velocita_rimandata(hass: HomeAssistant, caso: str) -> None:
    """Fine dell'Umidità (``velocita_tenuta``, evento «Spia Umidità OFF») con il Registro a 16 campi (come
    ``regola_tasto_ripetuto_prima_della_lettura`` di tests/test_v10315_qc2_velocita_imposta.py, comando dopo la
    lettura)."""
    decisioni, atteso = CASI_TENUTA[caso]
    t0 = _umidita_s1(hass, 86.0, 2, "00002|50.0|scheda", {"v0": 0.0, "v2": 53.95, "v3": 48.0}, {}, fine=58.0)
    hass.states.async_set("select.vmc_master_speed_umidita", "Velocità 2")
    _metti(hass, COMANDI, _registro16(t0, {"v2": 38.0, "v3": 49.0}, decisioni))
    reso = _rendi(hass, _fine_umidita(), {"trigger": {"id": "spia_umidita_off", "platform": "template"},
                                          "qc2": "A", "lettura_ripartenza_black_out": 0}).strip()
    assert reso == atteso, caso


CASI_FINE_DELTA = {
    # rilievo: Velocità 3 dall'App letta a 57,0 s, rimandata a 59,5 s (decisione 0), poi la Velocità 1: la Velocità 3
    # resta la velocità scelta prima (QC2 A; base «-1»)
    "rilievo_velocita_rimandata": ({"v1": 30.0, "v3": 0}, "3"),
    # regola: la Velocità 3 mandata dopo la lettura da una decisione dell'automazione: niente
    "regola_decisione_dell_automazione": ({"v1": 30.0, "v3": 59.5}, "-1"),
}


@pytest.mark.parametrize("caso", list(CASI_FINE_DELTA))
async def test_fine_del_delta_velocita_rimandata(hass: HomeAssistant, caso: str) -> None:
    """Fine del Δ Temp. (``scelta_prima_della_velocita_1``): Δ Temp. partito a 28 s da VMC ferma, condizione finita a
    100 s, evento a 104 s, VMC letta a Velocità 1, Registro a 16 campi."""
    decisioni, atteso = CASI_FINE_DELTA[caso]
    t0 = round(time.time() - 104.0, 1)
    zero = "input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore"
    for entita, stato in _comuni("Velocità 1").items():
        if entita not in (SPIA_DELTA, SENSORE_DELTA, zero):
            _metti(hass, entita, stato, t0)
    _metti(hass, SPIA_DELTA, "on", t0 + 28.0)
    _metti(hass, zero, "on", t0 + 28.0)
    _metti(hass, SENSORE_DELTA, "No", t0 + 100.0)
    _metti(hass, SCELTA, f"00001|{round(t0 + 60.0, 2)}|lettura")
    _metti(hass, LETTURE, _letture(**{k: round(t0 + v, 2) for k, v in {"v0": 0.0, "v1": 60.0, "v3": 57.0}.items()}))
    _metti(hass, COMANDI, _registro16(t0, {"v1": 30.0, "v3": 59.5}, decisioni))
    _metti(hass, IN_VIAGGIO, "1.0")
    (passo,) = [b for b in _automazione()["actions"]
                if str(b.get("alias", "")).startswith("Fine dell'allerta Δ Temp. con la Velocità 1")]
    testo = passo["then"][0]["variables"]["scelta_prima_della_velocita_1"]
    reso = _rendi(hass, testo, {"trigger": {"id": "delta_temp_OFF", "platform": "template"}, "qc2": "A",
                                "lettura_ripartenza_black_out": 0}).strip()
    assert reso == atteso, caso


def test_rilievo_ora_della_decisione_in_tutti_i_punti() -> None:
    """La prova «comando della stessa velocità mandato dopo la lettura» guarda l'ora della decisione dell'automazione
    (campi 8-15 del Registro, 0 per il comando che ripete l'ultima scelta dell'utente) in tutti i 6 punti di S1: QC2,
    fine del Δ Temp., fine dell'Umidità, QC6 (due cicli), G5. Nessuna copia della prova sull'ora del comando."""
    testo = str(_automazione()["actions"])
    assert testo.count("(c[8 + loop.index0] if c | length == 16 else c[loop.index0]) | float(0) > t | float(0)") == 1
    assert testo.count("(c[8 + loop.index0] if c | length == 16 else c[loop.index0]) | float(0) > [t | float(0), ts]"
                       " | min") == 2
    # tre scelte T1 (f1): + 2, i due cicli della QC6 copiati nella variabile «velocita_1_cambiata_non_memorizzata» della
    # fine degli Inquinanti
    assert testo.count("(c[8 + loop.index0] if c | length == 16 else c[loop.index0]) | float(0) > x | float(0)") == 4
    assert testo.count("(c[8 + ns.i] if c | length == 16 else c[ns.i]) | float(0) > ns.t") == 1
    # le prove di prima (ora del comando, giro 19) non ci sono più; «letta fino a 13 secondi dopo il comando» resta,
    # sempre con la prova della decisione mandata dopo la lettura
    assert "c[loop.index0] | float(0) > 0 and (t | float(0) - c[loop.index0] | float(0)) <= 13" not in testo
    assert "and not (c | length >= 8 and c[loop.index0] | float(0) > [t | float(0), ts] | min)" not in testo
    assert "not (c[loop.index0] | float(0) > 0 and (x | float(0) - c[loop.index0] | float(0)) <= 13)" not in testo
    assert "not (c[ns.i] | float(0) > 0 and (ns.t - c[ns.i] | float(0)) <= 13)" not in testo
    # giro «tre scelte» T1 (f2, gruppo A di g1-umid): in QC2 («t») fra la prova dei 13 secondi e la decisione c'è
    # «il Rimando o la copia portano la lettura solo con un'altra velocità letta in mezzo»; prima niente
    for variabile, prova, decisione in (
            ("t", "c[loop.index0] | float(0) > 0 and 0 <= (t | float(0) - c[loop.index0] | float(0)) <= 13",
             # quattro scelte Q2 (Q4B-4): «and not tasto_prima» (l'arrivo del tasto della scelta di prima)
             "c | length != 16 or c[8 + loop.index0] | float(0) > 0 or nm.mezzo) and not tasto_prima or (c[8 + loop.index0]"),
            # tre scelte T1 (f1-B2): nei cicli della QC6 anche «letta fino a 13 secondi dopo il comando» guarda l'ora
            # della decisione (prima l'ora del comando, Rimando della Scelta compreso)
            ("x", "(c[8 + loop.index0] if c | length == 16 else c[loop.index0]) | float(0) > 0 and 0 <= (x | float(0) - "
                  "(c[8 + loop.index0] if c | length == 16 else c[loop.index0]) | float(0)) <= 13",
             "c[8 + loop.index0]"),
            ("ns.t", "c[ns.i] | float(0) > 0 and 0 <= (ns.t - c[ns.i] | float(0)) <= 13", "c[8 + ns.i]")):
        seguito = " and (" if variabile == "t" else " or ("
        assert testo.count(prova) == testo.count(prova + seguito + decisione) > 0, variabile

