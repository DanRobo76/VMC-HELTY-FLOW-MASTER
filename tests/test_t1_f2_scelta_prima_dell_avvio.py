"""Giro «tre scelte» T1 (agente F2): la velocità scelta prima della velocità di avvio dell'Umidità (punto QC2), e i
gemelli del Δ Temp. e della Velocità 0 dell'Umidità.

Gruppi A e B1 di g1-umid (Classe T, tre scelte): Umidità partita da Velocità 0 con la Notturna di avvio, una
velocità X già memorizzata (gruppo A) o la memoria ancora 0 (B1), poi una scelta Z non ancora memorizzata, poi la
velocità di avvio. Il Foglio (A21, Nota) vuole Z: «LA STESSA VELOCITA' DI AVVIO NON CAMBIA NULLA, ANCHE SUBITO DOPO
UN'ALTRA SCELTA: QUELLA VIENE MEMORIZZATA LO STESSO; ANCHE DOPO CHE UN'ALTRA VELOCITA' E' STATA MEMORIZZATA: A FINE
UMIDITA' RESTA LA VELOCITA' MEMORIZZATA», «LA VELOCITA' 0 SCELTA DOPO VIENE MEMORIZZATA E LA VMC RESTA FERMA ANCHE A FINE
UMIDITA'», «UN TASTO DELLA FINESTRA TELECOMANDO PREMUTO DURANTE L'UMIDITA' (PARTITA DA QUALSIASI VELOCITA') VALE COME
SCELTA ANCHE SE HOME ASSISTANT NON L'HA LETTO»; punto QC2 = A (deciso il 23-12-2026). Sulla base cca51da:

1. ``qc2_velocita_scelta_prima`` si calcolava solo con la memoria a 0 («avvio_da_0»): con un'altra velocità già
   memorizzata («nulla») l'evento della velocità di avvio si fermava (condizioni k0764 e k0765) e a fine Umidità
   tornava X;
2. la lettura fino a 13 s dopo il Rimando della Scelta della stessa velocità era «portata dal comando» anche senza
   un'altra velocità letta in mezzo, quando è la scelta rimandata (gruppo A); ora solo con un'altra velocità letta in
   mezzo, che può essere l'arrivo di un tasto più vecchio di una scelta dall'App (gruppo B2, non corretto: con l'ora
   della decisione la Velocità X letta all'arrivo del tasto X dopo una scelta dall'App diventava la velocità scelta
   prima, 9 casi giusti della Classe T sbagliati, e i registri di oggi non separano i due casi); il gemello G5 della
   Velocità 0 dell'Umidità resta come sulla base;
3. l'arrivo della copia della memoria (comando della velocità memorizzata mandato nell'istante della memoria) dopo una
   scelta dall'App letta in mezzo era preso per la velocità scelta prima;
4. il tasto della finestra Telecomando ancora nel registro dei comandi in viaggio «in dubbio» (mai letto) non contava
   né per QC2 né alla fine dell'Umidità e del Δ Temp.;
5. alla fine dell'Umidità partita da 0 con un'altra velocità memorizzata il tasto mai letto contava solo con la VMC
   alla velocità memorizzata, non alla velocità di avvio scelta dopo il tasto (che non cambia nulla).

Prove con i modelli resi da Home Assistant e dal codice tradotto della modalità nativa (devono dare lo stesso
risultato). Le prove «rilievo» falliscono sulla base cca51da e passano dopo; le prove «regola» passano su tutte e due.
"""

from __future__ import annotations

import time

import pytest
from homeassistant.core import HomeAssistant
from homeassistant.helpers.template import result_as_boolean

from .test_v10312_rimando import _rendi
from .test_v10313_osservazioni import _automazione, _comuni, _letture, _passo
from .test_v10315_qc2_velocita_imposta import (COMANDI, IN_VIAGGIO, LETTURE, MANTENUTA, SCELTA, SENSORE_DELTA,
                                               SPIA_DELTA, _fine_umidita, _metti, _umidita_s1)
from .test_v10315_scelta_rimandata_velocita_1 import _registro16

MEMORIA_U = "input_boolean.vmc_master_spia_umidita_velocita_{}"
CHIAVI = ["0", "1", "2", "3", "4", "iperventilazione", "notturna", "freecooling"]


def _scenario(hass: HomeAssistant, adesso: float, letta: int, scelta: str, letture: dict[str, float],
              comandi: dict[str, float], decisioni: dict[str, float], memoria: tuple[int, float] | None = None,
              in_viaggio: str = "1.0", fine: float | None = None) -> float:
    """Umidità partita da Velocità 0 a 38,0 s con la Velocità 2 di avvio (``_umidita_s1``); ``memoria`` = (velocità,
    secondi): un'altra velocità memorizzata dall'Umidità (memoria della Velocità 0 spenta allora); Registro dei
    comandi a 16 campi; ``in_viaggio``: registro dei comandi in viaggio con i secondi dello scenario («v@s», «v@s@»)."""
    t0 = _umidita_s1(hass, adesso, letta, scelta, letture, {}, fine=fine)
    hass.states.async_set("select.vmc_master_speed_umidita", "Velocità 2")   # la velocità di avvio nella modalità nativa
    if memoria is not None:
        k, ora = memoria
        _metti(hass, MEMORIA_U.format("0"), "off", t0 + ora)
        _metti(hass, MEMORIA_U.format(CHIAVI[k]), "on", t0 + ora)
    _metti(hass, COMANDI, _registro16(t0, comandi, decisioni))
    parti = in_viaggio.split("|")
    for n, p in enumerate(parti[1:], 1):
        x = p.split("@")
        x[1] = str(round(t0 + float(x[1]), 2))
        parti[n] = "@".join(x)
    _metti(hass, IN_VIAGGIO, "|".join(parti))
    return t0


def _qc2(hass: HomeAssistant, avvio: str) -> str:
    testo = _passo("Punto QC2 (variabile")["variables"]["qc2_velocita_scelta_prima"]
    return _rendi(hass, testo, {"trigger": {"id": "umidita_velocita_2"}, "umidita_velocita_di_avvio": avvio,
                                "qc2": "A", "lettura_ripartenza_black_out": 0}).strip()


def _tenuta(hass: HomeAssistant) -> str:
    return _rendi(hass, _fine_umidita(), {"trigger": {"id": "spia_umidita_off", "platform": "template"},
                                          "qc2": "A", "lettura_ripartenza_black_out": 0}).strip()


# ------------------------------------------------------------------------------------------------------------------
# 1. Punto QC2: la velocità scelta prima della velocità di avvio
# ------------------------------------------------------------------------------------------------------------------

CASI_QC2 = {
    # rilievo (A0, T|UMID|s0|a6|L0.5|card_u|1|44.0|press|0|51.2|press|6|53.0): memoria 1 a 49,0 s con la sua copia
    # (comando 1 a 49,0 s, decisione 0), App 0 letta a 52,0 s, App della velocità di avvio letta a 53,0 s: con «nulla»
    # la velocità scelta prima è lo 0 (base: «-1», il calcolo era solo per «avvio_da_0»)
    "rilievo_nulla_velocita_0": (57.0, "00002|53.0|lettura", {"v0": 52.0, "v1": 45.0, "v2": 53.0},
                                 {"v1": 49.0, "v2": 38.0}, {"v1": 0, "v2": 38.0}, (1, 49.0), "1.0", "nulla", "0"),
    # rilievo (A1): lo stesso con la Velocità 3 dopo la memoria 1
    "rilievo_nulla_velocita_3": (57.0, "00002|53.0|lettura", {"v0": 0.0, "v1": 45.0, "v2": 53.0, "v3": 52.0},
                                 {"v1": 49.0, "v2": 38.0}, {"v1": 0, "v2": 38.0}, (1, 49.0), "1.0", "nulla", "3"),
    # rilievo (A0 con la copia in viaggio, T|UMID|s0|a6|L3.7|press|3|44.0|press|0|48.2|card_u|6|49.0): memoria 3 a
    # 48,0 s con la copia (arriva a 51,7 s, letta a 52,0 s), App 0 letta a 49,0 s, tasto di avvio a 49,0 s (letto a
    # 53,0 s): la lettura della Velocità 3 è l'arrivo della copia, la scelta è lo 0 letto in mezzo (base: «-1»)
    "rilievo_arrivo_della_copia": (57.0, "00002|49.0|scheda", {"v0": 49.0, "v2": 53.0, "v3": 52.0},
                                   {"v3": 48.0, "v2": 38.0}, {"v3": 0, "v2": 38.0}, (3, 48.0), "4.0", "nulla", "0"),
    # rilievo (A0, T|UMID|s0|a6|L3.7|press|3|44.0|press|0|48.3|press|6|56.1 con la Velocità 1): memoria a 0, App 1
    # cancellata dall'arrivo di un comando e rimandata a 52,0 s (Rimando: decisione 0), letta all'arrivo a 55,0 s senza
    # un'altra velocità letta in mezzo, App della velocità di avvio letta a 56,0 s: la Velocità 1 è la scelta rimandata
    # (base: «-1», il Rimando la faceva «portata da un comando»)
    "rilievo_rimando_senza_lettura_in_mezzo": (60.0, "00002|56.0|lettura", {"v0": 0.0, "v1": 55.0, "v2": 56.0},
                                               {"v1": 52.0, "v2": 38.0}, {"v1": 0, "v2": 38.0}, None, "4.0",
                                               "avvio_da_0", "1"),
    # regola (T|UMID|s0|a6|L3.7|card_u|3|44.0|press|1|46.3|press|6|52.6): memoria a 0, tasto 3 a 44,0 s e il suo
    # Rimando a 46,0 s (decisione 0), App 1 letta a 47,0 s, arrivo del tasto 3 letto a 48,0 s, App della velocità di
    # avvio letta a 53,0 s: la Velocità 3 letta fino a 13 secondi dopo il Rimando è l'arrivo del tasto, la scelta è
    # l'App 1 (come sulla base; con l'ora della decisione, correzione B2 provata e tolta, dava 3)
    "regola_arrivo_del_tasto_dopo_l_app": (57.0, "00002|53.0|lettura", {"v0": 0.0, "v1": 47.0, "v2": 53.0, "v3": 48.0},
                                           {"v3": 46.0, "v2": 38.0}, {"v3": 0, "v2": 38.0}, None, "4.0",
                                           "avvio_da_0", "1"),
    # rilievo (B1): memoria a 0, App 1 letta a 44,0 s, tasto 3 a 45,0 s mai letto («in dubbio» nel registro dei
    # comandi in viaggio), App della velocità di avvio letta a 46,0 s: la velocità scelta prima è il tasto 3
    # (base: «1», solo le letture)
    "rilievo_tasto_in_dubbio": (50.0, "00002|46.0|lettura", {"v0": 0.0, "v1": 44.0, "v2": 46.0},
                                {"v2": 38.0}, {"v2": 38.0}, None, "1.0|3@45.0@", "avvio_da_0", "3"),
    # regola: un comando della Velocità 3 deciso dall'automazione (decisione = invio) 1 s prima della lettura la porta
    "regola_decisione_dell_automazione": (57.0, "00002|53.0|lettura", {"v0": 0.0, "v1": 45.0, "v2": 53.0, "v3": 52.0},
                                          {"v1": 49.0, "v2": 38.0, "v3": 51.0}, {"v1": 0, "v2": 38.0, "v3": 51.0},
                                          (1, 49.0), "1.0", "nulla", "-1"),
    # regola: nessuna scelta dopo la memoria 1 (la velocità di avvio subito dopo la memoria): niente
    "regola_nessuna_scelta_dopo_la_memoria": (57.0, "00002|53.0|lettura", {"v0": 0.0, "v1": 45.0, "v2": 53.0},
                                              {"v1": 49.0, "v2": 38.0}, {"v1": 0, "v2": 38.0}, (1, 49.0), "1.0",
                                              "nulla", "-1"),
    # regola: con la memoria a 0 e lo 0 scelto prima, niente da memorizzare
    "regola_memoria_gia_uguale": (57.0, "00002|53.0|lettura", {"v0": 52.0, "v1": 45.0, "v2": 53.0},
                                  {"v2": 38.0}, {"v2": 38.0}, None, "1.0", "avvio_da_0", "-1"),
}


@pytest.mark.parametrize("caso", list(CASI_QC2))
async def test_qc2_velocita_scelta_prima(hass: HomeAssistant, caso: str) -> None:
    """Evento della memoria della velocità di avvio (``qc2_velocita_scelta_prima``)."""
    adesso, scelta, letture, comandi, decisioni, memoria, viaggio, avvio, atteso = CASI_QC2[caso]
    _scenario(hass, adesso, 2, scelta, letture, comandi, decisioni, memoria, viaggio)
    assert _qc2(hass, avvio) == atteso, caso


# ------------------------------------------------------------------------------------------------------------------
# 2. Evento della velocità di avvio: con «nulla» la velocità scelta prima si memorizza (la Velocità 0 mantenuta)
# ------------------------------------------------------------------------------------------------------------------

def _scelta_avvio() -> dict:
    """La scelta «Umidità ON Vel. 2» dell'evento della memoria della velocità di avvio (Velocità 2)."""
    trovati = []

    def visita(nodo) -> None:
        if isinstance(nodo, dict):
            cond = nodo.get("conditions")
            if isinstance(cond, list) and any(isinstance(c, dict) and c.get("id") in ("umidita_velocita_2", ["umidita_velocita_2"])
                                              for c in cond):
                trovati.append(nodo)
            for v in nodo.values():
                visita(v)
        elif isinstance(nodo, list):
            for v in nodo:
                visita(v)

    visita(_automazione()["actions"])
    assert len(trovati) == 1, len(trovati)
    return trovati[0]


def _testi(nodo) -> list[str]:
    out = []
    if isinstance(nodo, dict):
        for v in nodo.values():
            out += _testi(v)
    elif isinstance(nodo, list):
        for v in nodo:
            out += _testi(v)
    elif isinstance(nodo, str):
        out.append(nodo)
    return out


@pytest.mark.parametrize(("avvio", "qc2", "attesa"), [
    ("nulla", "0", True), ("nulla", "3", True),          # rilievo: base False («nulla» fermava l'evento)
    ("nulla", "-1", False), ("avvio_da_0", "-1", True),  # regola: come prima
])
async def test_condizione_k0765_con_la_velocita_scelta_prima(hass: HomeAssistant, avvio: str, qc2: str,
                                                            attesa: bool) -> None:
    """Condizione «velocità di avvio con un'altra velocità memorizzata»: prosegue con una velocità scelta prima."""
    (testo,) = [t for t in _testi(_scelta_avvio()) if t.strip().startswith("{{ umidita_velocita_di_avvio != 'nulla'")]
    _comuni("Velocità 2")
    reso = _rendi(hass, testo, {"umidita_velocita_di_avvio": avvio, "qc2_velocita_scelta_prima": qc2})
    assert result_as_boolean(reso) is attesa


@pytest.mark.parametrize(("avvio", "qc2", "accese"), [
    # rilievo: con «nulla» e lo 0 scelto prima la memoria è «Velocità 0 + mantenuta» (base: solo la Velocità 0)
    ("nulla", "0", ["input_boolean.vmc_master_spia_umidita_velocita_0", MANTENUTA]),
    # regola: un'altra velocità, o lo 0 con la memoria ancora 0 («avvio_da_0»): solo la sua memoria
    ("nulla", "3", ["input_boolean.vmc_master_spia_umidita_velocita_3"]),
    ("avvio_da_0", "0", ["input_boolean.vmc_master_spia_umidita_velocita_0"]),
])
async def test_memoria_della_velocita_scelta_prima(hass: HomeAssistant, avvio: str, qc2: str, accese: list[str]) -> None:
    """Le memorie accese (e quelle spente) dal passo QC2 dell'evento della velocità di avvio."""
    testi = _testi(_scelta_avvio())
    (accendi,) = {t for t in testi if t.startswith("{{ 'input_boolean.vmc_master_spia_umidita_velocita_' ~")
                  and "qc2_velocita_scelta_prima" in t}
    (spegni,) = {t for t in testi if "reject('eq', 'input_boolean.vmc_master_spia_umidita_velocita_' ~" in t
                 and "qc2_velocita_scelta_prima" in t}
    variabili = {"umidita_velocita_di_avvio": avvio, "qc2_velocita_scelta_prima": qc2}
    assert _rendi(hass, accendi, variabili).strip().split(",") == accese
    spente = _rendi(hass, spegni, variabili).strip().split(",")
    assert not set(spente) & set(accese)
    assert MANTENUTA in spente or MANTENUTA in accese


# ------------------------------------------------------------------------------------------------------------------
# 3. Fine dell'Umidità (velocita_tenuta)
# ------------------------------------------------------------------------------------------------------------------

CASI_FINE = {
    # rilievo (B1, T|UMID|s0|a6|L3.7|press|1|44.0|card_u|0|46.9|press|6|51.0): memoria a 0, App 1 letta a 44,0 s,
    # tasto 0 a 47,0 s mai letto (in dubbio), App della velocità di avvio letta a 52,0 s, condizione finita a 58,0 s:
    # la velocità scelta prima è lo 0, nulla da mandare, il ripristino riporta la VMC a 0 (base: «Velocità 1»)
    "rilievo_tasto_in_dubbio": (86.0, "00002|52.0|lettura", {"v0": 0.0, "v1": 44.0, "v2": 52.0}, {"v2": 38.0},
                                {"v2": 38.0}, None, "4.0|0@47.0@", ""),
    # rilievo (A1, T|UMID|s0|a6|L0.5|press|1|44.0|card_u|3|51.1|press|6|51.8): memoria 1 a 48,0 s, tasto 3 a 51,1 s
    # mai letto (il Registro lo tiene come ultima scelta), VMC alla velocità di avvio: il tasto vale (base: «»)
    "rilievo_tasto_mai_letto_con_la_vmc_all_avvio": (86.0, "00003|51.1|scheda", {"v0": 0.0, "v1": 44.0, "v2": 52.0},
                                                     {"v1": 48.0, "v2": 38.0}, {"v1": 0, "v2": 38.0}, (1, 48.0), "1.0",
                                                     "Velocità 3"),
    # rilievo (A0 con la copia in viaggio): memoria 3 a 48,0 s con la copia (letta all'arrivo a 52,0 s), App 0 letta a
    # 49,0 s, tasto di avvio a 49,0 s: la Velocità 3 non è la velocità scelta prima (base: «Velocità 3»); tre scelte T3
    # (s2-4): la Velocità 0 letta dopo la memoria e seguita dalla velocità di avvio è la velocità tenuta (prima «»: la
    # Velocità 0 era esclusa e, se la fine arrivava prima della memoria della velocità di avvio, il ripristino rimandava
    # la Velocità 3) [Foglio Logiche A21 «LA STESSA VELOCITA' DI AVVIO NON CAMBIA NULLA, ANCHE SUBITO DOPO UN'ALTRA
    # SCELTA: QUELLA VIENE MEMORIZZATA LO STESSO»]
    "rilievo_arrivo_della_copia": (86.0, "00002|49.0|scheda", {"v0": 49.0, "v2": 53.0, "v3": 52.0},
                                   {"v3": 48.0, "v2": 38.0}, {"v3": 0, "v2": 38.0}, (3, 48.0), "4.0", "Velocità 0"),
    # regola: l'arrivo del Rimando (non una copia) dopo la velocità letta in mezzo resta la velocità scelta prima
    # (T|UMID|s0|a6|L3.7|card_u|0|44.0|card_u|3|45.0|card_u|6|48.5)
    "regola_arrivo_del_rimando": (86.0, "00002|48.5|scheda", {"v0": 48.0, "v2": 53.0, "v3": 49.0},
                                  {"v3": 46.0, "v2": 38.0}, {"v3": 0, "v2": 38.0}, None, "4.0", "Velocità 3"),
    # regola: il tasto in dubbio già letto dopo l'invio (lettura della stessa velocità più recente) non conta
    "regola_tasto_in_dubbio_gia_letto": (86.0, "00002|52.0|lettura", {"v0": 48.0, "v1": 44.0, "v2": 52.0},
                                         {"v2": 38.0}, {"v2": 38.0}, None, "4.0|0@47.0@", ""),
    # regola: con la VMC alla velocità di avvio e la memoria ancora a 0 il tasto già letto non conta (come prima)
    "regola_tasto_letto_memoria_0": (86.0, "00003|51.1|scheda", {"v0": 0.0, "v2": 52.0, "v3": 51.6},
                                     {"v2": 38.0}, {"v2": 38.0}, None, "1.0", ""),
}


@pytest.mark.parametrize("caso", list(CASI_FINE))
async def test_fine_dell_umidita(hass: HomeAssistant, caso: str) -> None:
    """Fine dell'Umidità (``velocita_tenuta``, evento «Spia Umidità OFF»), condizione finita a 58,0 s, VMC alla
    velocità di avvio (Velocità 2)."""
    adesso, scelta, letture, comandi, decisioni, memoria, viaggio, atteso = CASI_FINE[caso]
    _scenario(hass, adesso, 2, scelta, letture, comandi, decisioni, memoria, viaggio, fine=58.0)
    assert _tenuta(hass) == atteso, caso


# ------------------------------------------------------------------------------------------------------------------
# 4. Gemello del Δ Temp. (scelta_prima_della_velocita_1) e gemello G5 (Velocità 0 dell'Umidità)
# ------------------------------------------------------------------------------------------------------------------

CASI_DELTA = {
    # rilievo: Δ Temp. partito da 0, App 3 letta a 101,0 s, tasto 0 a 102,0 s mai letto (in dubbio), App 1 letta a
    # 103,0 s: la velocità scelta prima è lo 0 (base: «3»)
    "rilievo_tasto_in_dubbio": ("00001|103.0|lettura", {"v0": 0.0, "v1": 103.0, "v3": 101.0}, "1.0|0@102.0@", "0"),
    # regola: lo stesso tasto non in dubbio (come prima)
    "regola_tasto_in_viaggio": ("00001|103.0|lettura", {"v0": 0.0, "v1": 103.0, "v3": 101.0}, "1.0|0@102.0", "0"),
    # regola: il tasto in dubbio premuto prima della velocità letta dopo la memoria non è la velocità scelta prima
    "regola_tasto_in_dubbio_prima_della_lettura": ("00001|103.0|lettura", {"v0": 0.0, "v1": 103.0, "v3": 101.0},
                                                   "1.0|0@100.5@", "3"),
}


@pytest.mark.parametrize("caso", list(CASI_DELTA))
async def test_fine_del_delta_temp(hass: HomeAssistant, caso: str) -> None:
    """Fine del Δ Temp. (``scelta_prima_della_velocita_1``): Δ Temp. partito a 28 s da VMC ferma (memoria della
    Velocità 0 accesa), condizione finita a 100 s, evento a 104 s, VMC letta a Velocità 1."""
    scelta, letture, viaggio, atteso = CASI_DELTA[caso]
    t0 = round(time.time() - 104.0, 1)
    m0 = "input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore"
    for entita, stato in _comuni("Velocità 1").items():
        if entita not in (SPIA_DELTA, SENSORE_DELTA, m0):
            _metti(hass, entita, stato, t0)
    _metti(hass, SPIA_DELTA, "on", t0 + 28.0)
    _metti(hass, m0, "on", t0 + 28.0)
    _metti(hass, SENSORE_DELTA, "No", t0 + 100.0)
    codice, secondi, fonte = scelta.split("|")
    _metti(hass, SCELTA, f"{codice}|{round(t0 + float(secondi), 2)}|{fonte}")
    _metti(hass, LETTURE, _letture(**{k: round(t0 + v, 2) for k, v in letture.items()}))
    _metti(hass, COMANDI, _letture(v1=round(t0 + 28.0, 2)))
    parti = viaggio.split("|")
    x = parti[1].split("@")
    x[1] = str(round(t0 + float(x[1]), 2))
    _metti(hass, IN_VIAGGIO, parti[0] + "|" + "@".join(x))
    (passo,) = [b for b in _automazione()["actions"]
                if str(b.get("alias", "")).startswith("Fine dell'allerta Δ Temp. con la Velocità 1")]
    testo = passo["then"][0]["variables"]["scelta_prima_della_velocita_1"]
    reso = _rendi(hass, testo, {"trigger": {"id": "delta_temp_OFF", "platform": "template"}, "qc2": "A",
                                "lettura_ripartenza_black_out": 0}).strip()
    assert reso == atteso, caso


def _condizione_g5() -> str:
    trovati = [t for t in _testi(_automazione()["actions"])
               if "codici_avvio" in t and "states('input_number.vmc_master_attesa_umidita_memoria') | int(4) + (0 if s[2] == 'scheda' else 1)" in t]
    assert len(trovati) == 1, len(trovati)
    return trovati[0]


CASI_G5 = {
    # regola: un comando della Velocità 1 deciso dall'automazione 2 s prima della lettura la porta (vero, come prima)
    "regola_decisione_dell_automazione": ({"v1": 46.0, "v2": 38.0}, {"v1": 46.0, "v2": 38.0}, True),
    # regola: nessun comando della Velocità 1: è una scelta (falso, come prima)
    "regola_senza_comando": ({"v2": 38.0}, {"v2": 38.0}, False),
}


@pytest.mark.parametrize("caso", list(CASI_G5))
async def test_gemello_g5_velocita_0(hass: HomeAssistant, caso: str) -> None:
    """Condizione «Non se prima della Velocità 0 l'utente ha scelto durante l'Umidità un'altra velocità … tenuta il
    TIMING» dell'evento della Velocità 0 dell'Umidità: vero = la VMC torna alla velocità di avvio."""
    comandi, decisioni, atteso = CASI_G5[caso]
    _scenario(hass, 53.0, 0, "00000|52.0|scheda", {"v0": 52.5, "v1": 48.0, "v2": 42.0}, comandi, decisioni)
    reso = _rendi(hass, _condizione_g5(), {"trigger": {"id": "umidita_velocita_0"}, "lettura_ripartenza_black_out": 0})
    assert result_as_boolean(reso) is atteso, caso
