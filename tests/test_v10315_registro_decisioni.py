"""10.3.15, giro 22 (agente g22-r): il Registro delle decisioni dell'automazione (g21-r2 §3.1 e §6 punti 1 e 2).

1. Classe del Registro (g21-r2 §3.1, 16 scenari ``R2X|DU|L|card_u|{118.5,119.5}|X``, X = 115 ... 122, finale 1 invece
   di 0). Umidità partita da Velocità 0 (Velocità 2 di avvio), Δ Temp. da 110 s con il comando 1 d'avvio a 114,0 s e la
   ripetizione del ciclo di conferma a 118,05 s (VMC lenta, 6 s: arrivano a 120,0 e 124,05 s), tasto 2 della finestra
   Telecomando a 118,5 s (dopo la ripetizione, eseguito a 124,5 s). La Velocità 1 è letta a 120,05 s, dopo il tasto: è
   l'arrivo del comando del Δ Temp. Alla fine dell'Umidità (338,0 s) ``velocita_tenuta`` la prendeva per una «velocità
   scelta prima» (QC2 A) e la VMC tornava a 1: il Registro annotava solo l'ora dell'ultimo comando di ogni velocità
   (118,05 s, prima del tasto) e non distingueva una decisione dell'automazione (il comando del Δ Temp.) dalla
   ripetizione di una scelta dell'utente (il tasto ripetuto dall'automazione, che deve restare una scelta:
   C|UMID|s0|a6|L3.7|card_u|3|44.0|card_u|6|46.5). Prima dal giro 20 la prova era solo «comando dopo la lettura o dopo
   la scelta» (g20-v §5 punto 3: il caso «comando mandato prima della scelta e letto dopo» restava scoperto).
   Correzione: il Registro annota dopo le 8 ore degli ultimi comandi le 8 ore delle decisioni dell'automazione (comando
   senza utente di una velocità diversa dall'ultima scelta dell'utente; 0 se il comando ripete l'ultima scelta); le due
   fini che cercano la velocità scelta prima (Umidità / Lim. Δ PdR: ``velocita_tenuta``; Δ Temp.:
   ``scelta_prima_della_velocita_1``) non prendono una velocità letta dopo la scelta come primo cambio di velocità dopo
   una decisione dell'automazione di quella velocità mandata prima della scelta, al massimo 20 s prima della lettura.
   Tutti gli altri lettori del Registro leggono le prime 8 ore come prima (``c[:8]``, ``c | length >= 8``).
   Foglio Logiche A21 «LA STESSA VELOCITA' DI AVVIO NON CAMBIA NULLA», A27 «FANNO ECCEZIONE CONGELAMENTO E Δ TEMP., CHE
   IMPONGONO COMUNQUE LA LORO VELOCITA'», D6.
2. Ciclo della rilettura allo scadere di un'attesa (g21-r2 §6 punto 2, strada a): l'ultimo comando che il Registro
   tiene ancora in viaggio non in dubbio si aspetta con la sua velocità già letta dopo l'invio solo se letta almeno un
   decimo di secondo dopo l'invio (una lettura nello stesso decimo dell'invio può essere di prima, come per il
   Registro): un comando mandato con la VMC già alla sua velocità dopo un avvio di Home Assistant non si aspetta più
   fino a 12 s (6 casi C, per esempio C|UMID|s0|a6|L0.5|press|1|37.0|press|0|39.5). Stessa riga nella gemella
   ``qc5_velocita_allo_scadere``.

Le prove «rilievo» falliscono sulla base b0b7e38 e passano dopo; le «regola» passano su tutte e due. I modelli sono resi
da Home Assistant e dal codice tradotto della modalità nativa (``_rendi``: stesso risultato).
"""

from __future__ import annotations

import time
from datetime import timedelta

import pytest
from homeassistant.core import HomeAssistant

from .test_v10312_rimando import _rendi
from .test_v10313_osservazioni import _automazione, _comuni, _letture, _passo
from .test_v10313_registro import SCELTA, _sequenza
from .test_v10315_comando_in_viaggio_alla_fine import FINI, _aspetta, _stato
from .test_v10315_qc2_velocita_imposta import COMANDI, IN_VIAGGIO, LETTURE, SENSORE_DELTA, SPIA_DELTA, _fine_umidita, \
    _metti, _umidita_s1
from .test_v10315_rilettura_comando_eseguito import _variabile
from .test_v10315_delta_ritorno_memoria import _rilettura


def _registro(t0: float, comandi: dict[str, float], decisioni: dict[str, float] | None) -> str:
    """Registro dei comandi: 8 ore degli ultimi comandi e, se ``decisioni`` non è None, le 8 ore delle decisioni."""
    testo = _letture(**{k: round(t0 + v, 2) for k, v in comandi.items()})
    if decisioni is None:
        return testo
    return testo + "|" + _letture(**{k: (round(t0 + v, 2) if v else 0.0) for k, v in decisioni.items()})


# R2X|DU|L|card_u|118.5|118 alla fine dell'Umidità (338,0 s; condizione finita a 310,0 s): tasto 2 a 118,5 s, Velocità 1
# letta a 120,05 s (comando 1 d'avvio del Δ Temp. del 114,0 s), Velocità 2 letta a 124,55 s (il tasto); ultimi comandi:
# Velocità 2 d'avvio dell'Umidità a 38,0 s, Velocità 1 ripetuta dal ciclo di conferma a 118,05 s
R2X = ("00002|118.5|scheda", {"v0": 0.0, "v2": 124.55, "v1": 120.05}, {"v2": 38.0, "v1": 118.05})

CASI_FINE = {
    # rilievo: la Velocità 1 del Δ Temp. mandata prima del tasto e letta dopo è l'arrivo di quel comando (base:
    # «Velocità 1»)
    "rilievo_r2x_118_5": (338.0, *R2X, {"v2": 38.0, "v1": 118.05}, 310.0, ""),
    # rilievo: lo stesso con il tasto a 119,5 s (R2X|DU|L|card_u|119.5|X)
    "rilievo_r2x_119_5": (338.0, "00002|119.5|scheda", R2X[1], R2X[2], {"v2": 38.0, "v1": 118.05}, 310.0, ""),
    # rilievo: lo stesso con il solo comando d'avvio (decisione a 114,0 s, nessuna ripetizione)
    "rilievo_solo_comando_d_avvio": (338.0, *R2X[:2], {"v2": 38.0, "v1": 114.0}, {"v2": 38.0, "v1": 114.0}, 310.0, ""),
    # regola: il comando della Velocità 1 ripeteva l'ultima scelta dell'utente (decisione 0): resta come prima
    "regola_comando_che_ripete_la_scelta": (338.0, *R2X, {"v2": 38.0, "v1": 0}, 310.0, "Velocità 1"),
    # regola: tasto della Velocità 3 ripetuto dall'automazione (decisione 0) prima della scelta della velocità di avvio
    # e letto dopo la scelta: resta la Velocità 3 (QC2 A, C|UMID|s0|a6|L3.7|card_u|3|44.0|card_u|6|46.5)
    "regola_tasto_ripetuto_letto_dopo_la_scelta": (86.0, "00002|47.0|scheda", {"v0": 0.0, "v2": 53.95, "v3": 48.0},
                                                   {"v2": 38.0, "v3": 46.0}, {"v2": 38.0, "v3": 0}, 58.0, "Velocità 3"),
    # regola: decisione mandata più di 20 s prima della lettura: non è il suo arrivo, resta come prima
    "regola_decisione_oltre_20_secondi": (338.0, *R2X[:2], {"v2": 38.0, "v1": 99.0}, {"v2": 38.0, "v1": 99.0}, 310.0,
                                          "Velocità 1"),
    # regola: un'altra velocità letta fra la decisione e la lettura (la VMC ha cambiato velocità prima): resta come prima
    "regola_altra_velocita_letta_prima": (338.0, "00002|118.5|scheda", {"v0": 0.0, "v2": 124.55, "v1": 120.05,
                                                                        "v3": 116.0},
                                          R2X[2], {"v2": 38.0, "v1": 114.0}, 310.0, "Velocità 1"),
    # regola: Registro di prima (8 ore, per esempio subito dopo l'aggiornamento): resta come prima
    "regola_registro_di_prima": (338.0, *R2X, None, 310.0, "Velocità 1"),
}


@pytest.mark.parametrize("caso", list(CASI_FINE))
async def test_fine_dell_umidita(hass: HomeAssistant, caso: str) -> None:
    """Fine dell'Umidità partita da Velocità 0 (``velocita_tenuta``, evento «Spia Umidità OFF»), VMC alla Velocità 2."""
    adesso, scelta, letture, comandi, decisioni, fine, atteso = CASI_FINE[caso]
    t0 = _umidita_s1(hass, adesso, 2, scelta, letture, comandi, fine=fine)
    _metti(hass, COMANDI, _registro(t0, comandi, decisioni))
    reso = _rendi(hass, _fine_umidita(), {"trigger": {"id": "spia_umidita_off", "platform": "template"},
                                          "qc2": "A", "lettura_ripartenza_black_out": 0}).strip()
    assert reso == atteso, caso


CASI_DELTA = {
    # rilievo (gemella nella fine del Δ Temp.): Velocità 1 scelta con un tasto durante il Δ Temp., poi la Velocità 3
    # letta dopo il tasto come arrivo di una decisione dell'automazione mandata prima: niente (base: 3)
    "rilievo_decisione_prima_della_scelta": ("00001|61.0|scheda", {"v0": 0.0, "v1": 66.0, "v3": 63.0},
                                             {"v1": 30.0, "v3": 60.0}, {"v1": 30.0, "v3": 60.0}, "-1"),
    # regola: la stessa Velocità 3 ripetuta dall'automazione come ultima scelta dell'utente (decisione 0): resta 3
    "regola_comando_che_ripete_la_scelta": ("00001|61.0|scheda", {"v0": 0.0, "v1": 66.0, "v3": 63.0},
                                            {"v1": 30.0, "v3": 60.0}, {"v1": 30.0, "v3": 0}, "3"),
    # regola: Velocità 3 scelta dall'App e, meno del TIMING dopo, la Velocità 1: la Velocità 3 resta (QC2 A)
    "regola_qc2_velocita_scelta": ("00001|60.0|lettura", {"v0": 0.0, "v1": 60.0, "v3": 57.0}, {"v1": 30.0},
                                   {"v1": 30.0}, "3"),
}


@pytest.mark.parametrize("caso", list(CASI_DELTA))
async def test_fine_del_delta_temp(hass: HomeAssistant, caso: str) -> None:
    """Fine del Δ Temp. (``scelta_prima_della_velocita_1``): Δ Temp. partito a 28 s da VMC ferma (memoria della Velocità
    0 accesa), condizione finita a 100 s, evento a 104 s, VMC letta a Velocità 1."""
    scelta, letture, comandi, decisioni, atteso = CASI_DELTA[caso]
    t0 = round(time.time() - 104.0, 1)
    for entita, stato in _comuni("Velocità 1").items():
        if entita not in (SPIA_DELTA, SENSORE_DELTA, "input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore"):
            _metti(hass, entita, stato, t0)
    _metti(hass, SPIA_DELTA, "on", t0 + 28.0)
    _metti(hass, "input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore", "on", t0 + 28.0)
    _metti(hass, SENSORE_DELTA, "No", t0 + 100.0)
    codice, secondi, fonte = scelta.split("|")
    _metti(hass, SCELTA, f"{codice}|{round(t0 + float(secondi), 2)}|{fonte}")
    _metti(hass, LETTURE, _letture(**{k: round(t0 + v, 2) for k, v in letture.items()}))
    _metti(hass, COMANDI, _registro(t0, comandi, decisioni))
    _metti(hass, IN_VIAGGIO, "1.0")
    (passo,) = [b for b in _automazione()["actions"]
                if str(b.get("alias", "")).startswith("Fine dell'allerta Δ Temp. con la Velocità 1")]
    testo = passo["then"][0]["variables"]["scelta_prima_della_velocita_1"]
    reso = _rendi(hass, testo, {"trigger": {"id": "delta_temp_OFF", "platform": "template"}, "qc2": "A",
                                "lettura_ripartenza_black_out": 0}).strip()
    assert reso == atteso, caso


# Il Registro scrive le decisioni ---------------------------------------------------------------------------------------

def _ore(testo: str) -> list[float]:
    return [float(x) for x in testo.split("|")]


async def test_rilievo_registro_annota_le_decisioni(hass: HomeAssistant, freezer) -> None:
    """Comando 1 dell'automazione con l'ultima scelta 2 (decisione), poi il tasto 2 e la ripetizione del comando 1
    (ancora decisione), poi un comando 2 senza utente con l'ultima scelta 2 (ripete la scelta: decisione 0). Nei due
    modi (package e codice tradotto) dopo ogni evento gli aiutanti sono uguali (``_sequenza``)."""
    dopo = _sequenza(hass, freezer, [("lettura", 0.0, 0), ("tasto", 0.5, 2), ("lettura", 1.5, 2),
                                     ("comando", 4.0, 1), ("comando", 8.05, 1), ("tasto", 8.5, 2),
                                     ("comando", 12.0, 2)])
    ore = [_ore(d[COMANDI]) for d in dopo[3:]]
    assert all(len(x) == 16 for x in ore)
    inizio = ore[0][1] - 4.0
    assert ore[0][1] == ore[0][9] == round(inizio + 4.0, 1)          # comando 1: ultimo comando e decisione
    assert ore[1][1] == ore[1][9] == round(inizio + 8.05, 1)         # ripetizione del comando 1: ancora decisione
    assert ore[3][2] == round(inizio + 12.0, 1) and ore[3][10] == 0  # comando 2 con l'ultima scelta 2: decisione 0
    assert ore[3][1] == ore[3][9] == round(inizio + 8.05, 1)         # le altre ore non cambiano


async def test_rilievo_registro_di_prima_si_allunga(hass: HomeAssistant, freezer) -> None:
    """Un Registro di prima (8 ore) si allunga al primo comando (decisioni 0 per le altre velocità)."""
    dopo = _sequenza(hass, freezer, [("lettura", 0.0, 0), ("comando", 1.0, 3)])
    ore = _ore(dopo[-1][COMANDI])
    assert len(ore) == 16 and ore[3] == ore[11] > 0 and ore[8:11] == [0.0, 0.0, 0.0] and ore[12:] == [0.0] * 4


# 2. Ciclo della rilettura (strada a) -----------------------------------------------------------------------------------

@pytest.mark.parametrize("evento", list(FINI))
async def test_rilievo_comando_letto_nello_stesso_decimo_non_si_aspetta(hass: HomeAssistant, evento: str) -> None:
    """Ultimo comando ancora in viaggio (non in dubbio) con la sua velocità letta nello stesso decimo dell'invio (la
    lettura può essere di prima: comando mandato con la VMC già a quella velocità): non si aspetta (base: si aspettava
    fino a 12 s dall'invio)."""
    assert _aspetta(hass, evento, viaggio="6.5|{c}@{rip}", letta_comando=0.0) is False


@pytest.mark.parametrize("evento", list(FINI))
async def test_regola_comando_letto_dopo_l_invio_si_aspetta(hass: HomeAssistant, evento: str) -> None:
    """Letta un decimo di secondo dopo l'invio (arrivo di un comando uguale mandato prima): si aspetta, come dal giro 21."""
    assert _aspetta(hass, evento, viaggio="6.5|{c}@{rip}", letta_comando=0.1) is True


AVVII = ["delta_temp_ON", "PdR Avvio -> Imposta Velocità 0", "inquinanti_co2_voc_on", "spia_umidita_on"]


@pytest.mark.parametrize("evento", AVVII)
async def test_rilievo_gemella_velocita_allo_scadere(hass: HomeAssistant, evento: str) -> None:
    """Gemella nella velocità allo scadere dell'attesa dell'avvio (QC5 A): con la velocità del comando letta nello stesso
    decimo dell'invio vale la velocità letta (base: il comando)."""
    ora, _rip = _stato(hass, comando=3, scelta=2, viaggio="6.5|3@{rip}", letta_comando=0.0)
    reso = _rendi(hass, _variabile("qc5_velocita_allo_scadere"),
                  {"trigger": {"id": evento}, "qc5_ora_dello_scadere": ora}).strip()
    assert reso == "00002"


def test_rilievo_testi_e_righe() -> None:
    """Le righe nuove sono nei due punti del ciclo e nelle due fini; i testi dei passi dicono la regola."""
    riga = "(r[ns.i] < ns.ts or nv.non_in_dubbio and r[ns.i] - ns.ts >= 0.05)"
    assert riga in _rilettura() and riga in _variabile("qc5_velocita_allo_scadere")
    passo = _passo("Rilettura della velocità allo scadere di un'attesa")
    testo = " ".join(str(p.get("alias", "")) for p in passo["then"] if isinstance(p, dict))
    assert "purché letta almeno un decimo di secondo dopo l'invio" in testo
    # quattro scelte Q1 (F6): dopo l'esclusione degli arrivi c'è anche quella dell'arrivo di un comando mandato prima
    # della scelta di prima dall'App letta dopo il tasto («pl»); prima la riga finiva con « -%}»
    esclusa = "and loop.index0 not in arrivi.l\n"
    nuova = "and not (c | length >= 8 and pl | length == 3 and pl[2] == 'lettura' and pl[0] != s[0]"
    # giro «tre scelte» T1 (f2, gruppo A di g1-umid): alla fine dell'Umidità è escluso anche l'arrivo della copia della
    # memoria («annullate»); prima solo gli arrivi
    # quattro scelte Q2 (Q4B-4): salvo la lettura della scelta di prima fatta con un tasto fino a 13 secondi dopo il
    # tasto (è il suo arrivo); prima «and loop.index0 not in annullate.l» in fondo alla riga
    assert _fine_umidita().count("and loop.index0 not in arrivi.l and (loop.index0 not in annullate.l or pl | length == 3"
                                 " and pl[2] == 'scheda' and pl[0] == '0000' ~ loop.index0 and 0 <= (t | float(0) - pl[1]"
                                 " | float(0)) | round(1) <= 13)\n") == 1
    assert _fine_umidita().count(nuova) == 1
    (delta,) = [b for b in _automazione()["actions"]
                if str(b.get("alias", "")).startswith("Fine dell'allerta Δ Temp. con la Velocità 1")]
    assert delta["then"][0]["variables"]["scelta_prima_della_velocita_1"].count(esclusa) == 1
    assert delta["then"][0]["variables"]["scelta_prima_della_velocita_1"].count(nuova) == 1
    frase = "che non ripete l'ultima scelta dell'utente: è l'arrivo di quel comando"
    alias = " ".join(str(b.get("alias", "")) for b in _automazione()["actions"] if isinstance(b, dict))
    assert " ".join(alias.split()).count(frase) == 2
