"""10.3.15, giro 20 (agente g20-v): punto 1 del §6 del rapporto di g19-s1 (fini del Δ Temp. e dell'Umidità).

Dal giro 19 le fini del Δ Temp. (variabile ``scelta_prima_della_velocita_1``) e dell'Umidità / Lim. Δ PdR (variabile
``velocita_tenuta``) non prendono per «velocità scelta prima» una velocità letta prima di un comando dell'automazione
della stessa velocità mandato DOPO la lettura (comando ripetuto). Non guardano il comando mandato prima della lettura
(la prova intera «letta fino a 13 secondi dopo il comando» del punto QC2), perché il Registro Comandi e Scelte segna
come comando dell'automazione anche la ripetizione di un tasto della finestra Telecomando ancora in viaggio (Rimando
della Scelta: C|UMID|s0|a6|L3.7|card_u|3|44.0|card_u|6|50.0, tasto 3 a 44,0 s, ripetuto a 46,0 s, letto a 48,0 s).

Scenario che sbagliava (famiglia R1 di g20-v, 120 scenari su 720 sulla base ad45ef2): VMC ferma, Umidità partita da
Velocità 0 con la Velocità 2 di avvio (UMIDA o UMIDS, schema N: Umidità 10-310 s; schema O: 10-130 s), Δ Temp. da
110 s, Velocità 2 dall'App a 150 s (letta a 153,95 s), il Δ Temp. impone di nuovo la Velocità 1 (comando a 157,95 s,
letta a 158,95 s con la VMC veloce) e la sua condizione finisce prima della memoria della Velocità 1 (162,95 s), che
avrebbe ripetuto il comando: R1|UMIDA|N|F|press|158.0, fine del Δ Temp. a 162,0 s con la Velocità 2, fine
dell'Umidità a 338,0 s con la Velocità 1 invece che 0 (Foglio Logiche A21 «LA STESSA VELOCITA' DI AVVIO NON CAMBIA
NULLA», A27 «FANNO ECCEZIONE CONGELAMENTO E Δ TEMP., CHE IMPONGONO COMUNQUE LA LORO VELOCITA'»).

Correzione (nessun cambio del Registro): nelle due fini una velocità letta DOPO la scelta, con un comando
dell'automazione della stessa velocità mandato DOPO la scelta, è portata da quel comando anche se il comando non si
ripete dopo la lettura: prova «comando > min(lettura, scelta)» al posto di «comando > lettura». Un comando mandato dopo
la scelta è una decisione dell'automazione: il Rimando della Scelta riparte a ogni scelta (mode: restart) e non ripete
dopo una scelta quelle di prima; un tasto della finestra Telecomando ripetuto prima della scelta resta una scelta.

Prove con i modelli resi da Home Assistant e dal codice tradotto della modalità nativa (devono dare lo stesso
risultato). Le prove «rilievo» falliscono sulla base ad45ef2 e passano dopo; le prove «regola» passano su tutte e due.
"""

from __future__ import annotations

import time

import pytest
from homeassistant.core import HomeAssistant

from .test_v10312_rimando import _rendi
from .test_v10313_osservazioni import _automazione, _comuni, _letture
from .test_v10313_registro import SCELTA
from .test_v10315_qc2_velocita_imposta import (COMANDI, IN_VIAGGIO, LETTURE, SENSORE_DELTA, SPIA_DELTA, _fine_umidita,
                                               _metti, _umidita_s1)

# Registro dello scenario R1|UMIDA|N|F|press|158.0 alla fine dell'Umidità (338,0 s; condizione finita a 310,0 s):
# Velocità 2 dall'App letta a 153,95 s, comando 1 del Δ Temp. a 157,95 s letto a 158,95 s (mai ripetuto: la condizione
# del Δ Temp. è finita a 158,0 s, prima della memoria della Velocità 1), ripristino della Velocità 2 a 162,0 s, letto a
# 163,0 s. Schema O (R1|UMIDA|O|F|press|158.0): stesso Registro, condizione dell'Umidità finita a 130,0 s, fine a 190,0 s.
R1_F = ("00002|153.95|lettura", {"v0": 0.0, "v2": 163.0, "v1": 158.95}, {"v2": 162.0, "v1": 157.95})

CASI_FINE = {
    # rilievo: la Velocità 1 imposta di nuovo dal Δ Temp. dopo la scelta della velocità di avvio, mai ripetuta dopo la
    # lettura, non è la velocità scelta prima (base: «Velocità 1»)
    "rilievo_r1_schema_n": (338.0, *R1_F, 310.0, ""),
    "rilievo_r1_schema_o": (190.0, *R1_F, 130.0, ""),
    # rilievo: lo stesso con la velocità di avvio scelta dall'App nell'attesa della fine dell'Umidità (base: «Velocità 1»)
    "rilievo_scelta_nell_attesa_della_fine": (342.0, "00002|315.95|lettura", {"v0": 0.0, "v2": 325.0, "v1": 320.95},
                                              {"v2": 324.0, "v1": 319.95}, 310.0, ""),
    # regola: tasto della Velocità 3 ripetuto dall'automazione (Rimando della Scelta) prima della scelta della velocità
    # di avvio e letto dopo la scelta: resta la Velocità 3 (QC2 A, C|UMID|s0|a6|L3.7|card_u|3|44.0|card_u|6|46.5)
    "regola_tasto_ripetuto_letto_dopo_la_scelta": (86.0, "00002|47.0|scheda", {"v0": 0.0, "v2": 53.95, "v3": 48.0},
                                                   {"v2": 38.0, "v3": 46.0}, 58.0, "Velocità 3"),
    # regola: comando della Velocità 3 nello stesso decimo di secondo della scelta: resta come prima (Velocità 3)
    "regola_comando_nello_stesso_istante_della_scelta": (86.0, "00002|47.0|scheda", {"v0": 0.0, "v2": 53.95, "v3": 48.0},
                                                         {"v2": 38.0, "v3": 47.0}, 58.0, "Velocità 3"),
    # regola: la Velocità 3 letta prima della scelta, con il comando mandato dopo la lettura e prima della scelta: niente
    # (come dal giro 19)
    "regola_comando_dopo_la_lettura": (86.0, "00002|50.0|scheda", {"v0": 0.0, "v2": 53.95, "v3": 48.0},
                                       {"v2": 38.0, "v3": 49.0}, 58.0, ""),
}


@pytest.mark.parametrize("caso", list(CASI_FINE))
async def test_fine_dell_umidita(hass: HomeAssistant, caso: str) -> None:
    """Fine dell'Umidità partita da Velocità 0 (``velocita_tenuta``, evento «Spia Umidità OFF»), VMC alla Velocità 2."""
    adesso, scelta, letture, comandi, fine, atteso = CASI_FINE[caso]
    _umidita_s1(hass, adesso, 2, scelta, letture, comandi, fine=fine)
    reso = _rendi(hass, _fine_umidita(), {"trigger": {"id": "spia_umidita_off", "platform": "template"},
                                          "qc2": "A", "lettura_ripartenza_black_out": 0}).strip()
    assert reso == atteso, caso


CASI_DELTA = {
    # rilievo (gemella nella fine del Δ Temp.): Velocità 1 scelta dall'App durante il Δ Temp., poi una Velocità 0 portata
    # da un comando dell'automazione mandato dopo la scelta e mai ripetuto dopo la lettura (per esempio un'allerta che
    # impone la sua velocità e finisce prima della sua memoria), poi di nuovo la Velocità 1: niente (base: 0)
    "rilievo_comando_dopo_la_scelta": ("00001|60.0|lettura", {"v0": 63.0, "v1": 66.0}, {"v1": 65.0, "v0": 62.0}, "-1"),
    # regola: Velocità 3 scelta dall'App e, meno del TIMING dopo, la Velocità 1: la Velocità 3 resta (QC2 A)
    "regola_qc2_velocita_scelta": ("00001|60.0|lettura", {"v0": 0.0, "v1": 60.0, "v3": 57.0}, {"v1": 30.0}, "3"),
    # regola: tasto della Velocità 3 ripetuto dall'automazione prima della scelta della Velocità 1 e letto dopo: resta la
    # Velocità 3
    "regola_tasto_ripetuto_letto_dopo_la_scelta": ("00001|60.0|scheda", {"v0": 0.0, "v1": 64.0, "v3": 61.0},
                                                   {"v1": 30.0, "v3": 59.0}, "3"),
}


@pytest.mark.parametrize("caso", list(CASI_DELTA))
async def test_fine_del_delta_temp(hass: HomeAssistant, caso: str) -> None:
    """Fine del Δ Temp. (``scelta_prima_della_velocita_1``): Δ Temp. partito a 28 s da VMC ferma (memoria della Velocità
    0 accesa), condizione finita a 100 s, evento a 104 s, VMC letta a Velocità 1."""
    scelta, letture, comandi, atteso = CASI_DELTA[caso]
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
    _metti(hass, COMANDI, _letture(**{k: round(t0 + v, 2) for k, v in comandi.items()}))
    _metti(hass, IN_VIAGGIO, "1.0")
    (passo,) = [b for b in _automazione()["actions"]
                if str(b.get("alias", "")).startswith("Fine dell'allerta Δ Temp. con la Velocità 1")]
    testo = passo["then"][0]["variables"]["scelta_prima_della_velocita_1"]
    reso = _rendi(hass, testo, {"trigger": {"id": "delta_temp_OFF", "platform": "template"}, "qc2": "A",
                                "lettura_ripartenza_black_out": 0}).strip()
    assert reso == atteso, caso


def test_rilievo_prova_nelle_due_fini() -> None:
    """Le due fini guardano il comando mandato dopo la lettura o dopo la scelta (``> [lettura, scelta] | min``), in
    tutti e due i punti e solo lì; nessuna copia della prova del giro 19 («> lettura»)."""
    testo = str(_automazione()["actions"])
    # 10.3.15 giro 25 (g25-d): l'ora della decisione dell'automazione (ore 8-15 del Registro), non l'ora del comando: il
    # Rimando della Scelta ripete l'ultima scelta dell'utente (tests/test_v10315_scelta_rimandata_velocita_1.py)
    assert testo.count("and not (c | length >= 8 and (c[8 + loop.index0] if c | length == 16 else c[loop.index0]) "
                       "| float(0) > [t | float(0), ts] | min)") == 2
    assert "and not (c | length >= 8 and c[loop.index0] | float(0) > [t | float(0), ts] | min)" not in testo
    assert "and not (c | length >= 8 and c[loop.index0] | float(0) > t | float(0))" not in testo


def test_rilievo_testo_dei_passi() -> None:
    """La frase nuova è nelle descrizioni della fine del Δ Temp. e della fine dell'Umidità, con la cella del Foglio."""
    azioni = _automazione()["actions"]
    testo = " ".join(str(p.get("alias", "")) for p in azioni if isinstance(p, dict))
    assert testo.count("lo stesso per una velocità letta dopo la scelta con un comando dell'automazione della stessa "
                       "velocità mandato dopo la scelta, anche se il comando non si ripete dopo la lettura") == 2
    # giro 22 (g22-r): dopo la parentesi la frase delle decisioni dell'automazione, poi la cella del Foglio
    assert testo.count("finisce prima della sua memoria); lo stesso per una velocità letta dopo la scelta come primo "
                       "cambio di velocità") == 1
    assert testo.count("finito prima della memoria della Velocità 1); lo stesso per una velocità letta dopo la scelta "
                       "come primo cambio di velocità") == 1
    assert testo.count("quando si sceglie la velocità di avvio dell'Umidità) [Foglio Logiche A27 «FANNO ECCEZIONE "
                       "CONGELAMENTO E Δ TEMP., CHE IMPONGONO COMUNQUE LA LORO VELOCITA'»]") == 2
