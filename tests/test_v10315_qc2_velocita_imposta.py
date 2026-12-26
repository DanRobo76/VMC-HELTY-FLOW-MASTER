"""10.3.15, giro 19 (agente g19-s1): difetto S1 della simulazione completa (Umidità partita da Velocità 0 + Δ Temp.).

Scenari P|UMIDA+DELTA|{O,N}|0|{F,L}|A2 e P|UMIDS+DELTA|{O,N}|0|{F,L}|A2 (8 dei 17.264 di gen.py): VMC ferma, Umidità
partita da Velocità 0 con la Velocità 2 di avvio (38,0 s), Δ Temp. che impone la Velocità 1 (114,0 s), Velocità 2
dall'App durante il Δ Temp. (150,0 s, letta a 153,95 s), il Δ Temp. impone di nuovo la Velocità 1 (comando a 157,95 s,
letta a 158,95 s, comando ripetuto a 162,95 s dalla memoria della Velocità 1 del Δ Temp.), fine del Δ Temp. con la
Velocità 2 (314,0 s, letta a 315,0 s), memoria della Velocità 2 dell'Umidità (319,0 s), fine dell'Umidità (342,0 s).
Sulla base 2f1c081 a fine Umidità la VMC andava alla Velocità 1 del Δ Temp. invece che a 0.

Causa: la velocità «scelta prima» del punto QC2 (variabile ``qc2_velocita_scelta_prima`` dell'evento della memoria
della velocità di avvio, e la fine dell'Umidità, variabile ``velocita_tenuta``) prendeva la Velocità 1 letta a 158,95 s
per una velocità scelta dall'utente: il Registro Comandi e Scelte tiene solo l'ultimo comando di ogni velocità, e la
ripetizione del comando della Velocità 1 a 162,95 s (dopo la lettura) aveva riscritto l'ora del comando che l'aveva
portata (157,95 s); la prova «letta fino a 13 secondi dopo un comando della stessa velocità» non la riconosceva più
(e la fine dell'Umidità non aveva nessuna prova). Foglio Logiche A21 «LA STESSA VELOCITA' DI AVVIO NON CAMBIA NULLA»,
A27 «FANNO ECCEZIONE CONGELAMENTO E Δ TEMP., CHE IMPONGONO COMUNQUE LA LORO VELOCITA'».

Correzione (la classe intera): una velocità letta prima di un comando della stessa velocità mandato dopo la lettura è
portata da un comando dell'automazione (come quella letta fino a 13 s dopo il comando) in tutti i punti che deducono
dal Registro una velocità scelta dall'utente: punto QC2 (evento della memoria, fine del Δ Temp., fine dell'Umidità),
QC6 (Velocità 1 degli Inquinanti partiti da 0) e G5 (Velocità 0 dopo un'altra velocità tenuta 4 s durante l'Umidità).

Prove con i modelli resi da Home Assistant e dal codice tradotto della modalità nativa (devono dare lo stesso
risultato). Le prove «rilievo» falliscono sulla base 2f1c081 e passano dopo; le prove «regola» passano su tutte e due.
"""

from __future__ import annotations

import time

import pytest
from homeassistant.core import HomeAssistant

from .test_b35_allerte import SPIA_U0, SPIA_UMIDITA
from .test_v10312_rimando import _rendi
from .test_v10313_osservazioni import ALLERTA_UMIDITA, SET_UMIDITA, _automazione, _comuni, _letture, _passo
from .test_v10313_registro import SCELTA

LETTURE = "input_text.vmc_master_ultime_letture_velocita"
COMANDI = "input_text.vmc_master_ultimi_comandi_automazione"
IN_VIAGGIO = "input_text.vmc_master_comandi_in_viaggio"
SPIA_DELTA = "input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia"
SENSORE_DELTA = "sensor.vmc_master_delta_temp_verifica_soglia"
MANTENUTA = "input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0"
NOMI = ["Velocità 0", "Velocità 1", "Velocità 2", "Velocità 3", "Velocità 4", "Iperventilazione", "Notturna", "Free Cooling"]


def _metti(hass: HomeAssistant, entita: str, stato: str, ora: float | None = None) -> None:
    hass.states.async_set(entita, stato, timestamp=ora)
    if entita.startswith("input_boolean."):
        # la modalità nativa legge le spie come binary_sensor (stesso nome)
        hass.states.async_set(entita.replace("input_boolean.", "binary_sensor."), stato, timestamp=ora)


def _umidita_s1(hass: HomeAssistant, adesso: float, letta: int, scelta: str, letture: dict[str, float],
                comandi: dict[str, float], fine: float | None = None) -> float:
    """Umidità partita da Velocità 0 (Spia Umidità e memoria della Velocità 0 accese a 38,0 s) con la Velocità 2 di
    avvio; ``adesso`` = ora dell'evento in secondi dello scenario; ``scelta`` = «codice|secondi|fonte»; letture e comandi
    del Registro in secondi dello scenario; ``fine`` = fine della condizione dell'Umidità. Ritorna l'ora 0 dello scenario."""
    t0 = round(time.time() - adesso, 1)
    for entita, stato in _comuni(NOMI[letta]).items():
        if entita not in (ALLERTA_UMIDITA, SPIA_UMIDITA, SPIA_U0):
            _metti(hass, entita, stato, t0)
    _metti(hass, SPIA_UMIDITA, "on", t0 + 38.0)
    _metti(hass, SPIA_U0, "on", t0 + 38.0)
    _metti(hass, MANTENUTA, "off", t0)
    for chiave in ["1", "2", "3", "4", "iperventilazione", "notturna", "freecooling"]:
        _metti(hass, f"input_boolean.vmc_master_spia_umidita_velocita_{chiave}", "off", t0)
    _metti(hass, SET_UMIDITA, "Velocità 2")
    _metti(hass, "input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita", "on")
    _metti(hass, ALLERTA_UMIDITA, "Allerta" if fine is None else "Nessuna Allerta", t0 + (fine or 38.0))
    codice, secondi, fonte = scelta.split("|")
    _metti(hass, SCELTA, f"{codice}|{round(t0 + float(secondi), 2)}|{fonte}")
    _metti(hass, LETTURE, _letture(**{k: round(t0 + v, 2) for k, v in letture.items()}))
    _metti(hass, COMANDI, _letture(**{k: round(t0 + v, 2) for k, v in comandi.items()}))
    _metti(hass, IN_VIAGGIO, "1.0")
    return t0


# Registro dello scenario P|UMIDA+DELTA|O|0|F|A2 all'evento della memoria della Velocità 2 (319,0 s) e alla fine
# dell'Umidità (342,0 s); con la VMC lenta (L) letture a 44,05 / 163,95 / 320,05 s e comandi a 167,95 / 318,05 s
S1_F = ("00002|153.95|lettura", {"v0": 0.0, "v2": 315.0, "v1": 158.95}, {"v2": 314.0, "v1": 162.95})
S1_L = ("00002|153.95|lettura", {"v0": 0.0, "v2": 320.05, "v1": 163.95}, {"v2": 318.05, "v1": 167.95})

CASI_MEMORIA = {
    # rilievo: la Velocità 1 del Δ Temp. (comando ripetuto dopo la lettura) non è la velocità scelta prima (base: «1»)
    "rilievo_s1_vmc_veloce": (319.0, *S1_F, "-1"),
    "rilievo_s1_vmc_lenta": (324.05, *S1_L, "-1"),
    # rilievo: lo stesso con la velocità di avvio scelta poco prima della fine del Δ Temp. (Velocità 1 letta prima
    # della scelta, comando ripetuto dopo la lettura)
    "rilievo_scelta_prima_della_fine_del_delta": (319.0, "00002|312.95|lettura", {"v0": 0.0, "v2": 315.0, "v1": 115.0},
                                                  {"v2": 314.0, "v1": 119.0}, "-1"),
    # regola: Velocità 3 scelta dall'App e, meno di 4 s dopo, la velocità di avvio: la Velocità 3 si memorizza (QC2 A)
    "regola_qc2_velocita_scelta": (156.0, "00002|152.0|lettura", {"v0": 0.0, "v2": 152.0, "v3": 149.0},
                                   {"v2": 38.0}, "3"),
    # regola: Velocità 3 letta 1 s dopo un comando della Velocità 3 (portata da un comando): niente
    "regola_comando_prima_della_lettura": (156.0, "00002|152.0|lettura", {"v0": 0.0, "v2": 152.0, "v3": 149.0},
                                           {"v2": 38.0, "v3": 148.0}, "-1"),
    # regola: un comando della Velocità 3 più vecchio di 13 s non spiega la lettura: resta la velocità scelta
    "regola_comando_vecchio": (156.0, "00002|152.0|lettura", {"v0": 0.0, "v2": 152.0, "v3": 149.0},
                               {"v2": 38.0, "v3": 120.0}, "3"),
}


@pytest.mark.parametrize("caso", list(CASI_MEMORIA))
async def test_memoria_della_velocita_di_avvio(hass: HomeAssistant, caso: str) -> None:
    """Evento della memoria della velocità di avvio dell'Umidità partita da Velocità 0 (``qc2_velocita_scelta_prima``)."""
    adesso, scelta, letture, comandi, atteso = CASI_MEMORIA[caso]
    _umidita_s1(hass, adesso, 2, scelta, letture, comandi)
    testo = _passo("Punto QC2 (variabile")["variables"]["qc2_velocita_scelta_prima"]
    reso = _rendi(hass, testo, {"trigger": {"id": "umidita_velocita_2"}, "umidita_velocita_di_avvio": "avvio_da_0",
                                "qc2": "A", "lettura_ripartenza_black_out": 0}).strip()
    assert reso == atteso, caso


def _fine_umidita() -> str:
    (passo,) = [b for b in _automazione()["actions"]
                if isinstance(b, dict) and "then" in b and isinstance(b["then"], list) and b["then"]
                and "velocita_tenuta" in (b["then"][0].get("variables") or {})]
    return passo["then"][0]["variables"]["velocita_tenuta"]


CASI_FINE = {
    # rilievo: a fine Umidità (condizione finita a 210 s, durante il Δ Temp.) la Velocità 1 del Δ Temp. non è la
    # velocità scelta prima (base: «Velocità 1»)
    "rilievo_s1_vmc_veloce": (342.0, *S1_F, 210.0, ""),
    "rilievo_s1_vmc_lenta": (342.0, *S1_L, 210.0, ""),
    "rilievo_scelta_prima_della_fine_del_delta": (342.0, "00002|312.95|lettura", {"v0": 0.0, "v2": 315.0, "v1": 115.0},
                                                  {"v2": 314.0, "v1": 119.0}, 210.0, ""),
    # rilievo: la velocità di avvio scelta dall'App nell'attesa della fine (dopo la fine della condizione, durante il
    # Δ Temp.), poi la Velocità 1 imposta di nuovo dal Δ Temp. (comando ripetuto dopo la lettura): niente
    "rilievo_scelta_nell_attesa_della_fine": (342.0, "00002|253.95|lettura", {"v0": 0.0, "v2": 315.0, "v1": 258.95},
                                              {"v2": 314.0, "v1": 262.95}, 210.0, ""),
    # regola: Velocità 3 scelta dall'App durante l'Umidità e, meno di 4 s dopo, la velocità di avvio, la cui memoria
    # non è scattata (condizione finita a 154 s): resta la Velocità 3 (QC2 A)
    "regola_qc2_velocita_scelta": (182.0, "00002|152.0|lettura", {"v0": 0.0, "v2": 152.0, "v3": 149.0},
                                   {"v2": 38.0}, 154.0, "Velocità 3"),
    # rilievo: la Velocità 3 portata da un comando ripetuto dopo la lettura (per esempio un'altra allerta): niente
    "rilievo_comando_ripetuto_durante_l_umidita": (182.0, "00002|152.0|lettura", {"v0": 0.0, "v2": 152.0, "v3": 149.0},
                                {"v2": 38.0, "v3": 150.0}, 154.0, ""),
    # regola: tasto della Velocità 3 premuto durante l'Umidità e ripetuto dall'automazione prima della lettura (il
    # Registro lo segna come comando), poi il tasto della velocità di avvio: resta la Velocità 3 (QC2 A; la prova
    # delle fini guarda solo il comando mandato dopo la lettura: C|UMID|s0|a6|L3.7|card_u|3|44.0|card_u|6|50.0)
    "regola_tasto_ripetuto_prima_della_lettura": (86.0, "00002|50.0|scheda", {"v0": 0.0, "v2": 53.95, "v3": 48.0},
                                                  {"v2": 38.0, "v3": 46.0}, 58.0, "Velocità 3"),
    # regola: nell'attesa della fine una Velocità 3 portata da un comando arrivato prima della scelta resta come prima
    # (Rimando della Scelta)
    "regola_attesa_comando_prima_della_scelta": (182.0, "00002|160.0|lettura", {"v0": 0.0, "v2": 160.0, "v3": 157.0},
                                                 {"v2": 38.0, "v3": 156.0}, 154.0, "Velocità 3"),
}


@pytest.mark.parametrize("caso", list(CASI_FINE))
async def test_fine_dell_umidita(hass: HomeAssistant, caso: str) -> None:
    """Fine dell'Umidità (``velocita_tenuta``, evento «Spia Umidità OFF»): VMC alla velocità di avvio."""
    adesso, scelta, letture, comandi, fine, atteso = CASI_FINE[caso]
    _umidita_s1(hass, adesso, 2, scelta, letture, comandi, fine=fine)
    reso = _rendi(hass, _fine_umidita(), {"trigger": {"id": "spia_umidita_off", "platform": "template"},
                                          "qc2": "A", "lettura_ripartenza_black_out": 0}).strip()
    assert reso == atteso, caso


CASI_DELTA = {
    # rilievo (gemella nella fine del Δ Temp.): Velocità 3 portata da un comando dell'automazione e ripetuta dopo la
    # lettura, poi la Velocità 1 dall'App durante il Δ Temp. (memoria della Velocità 1 non scattata): niente (base: 3)
    "rilievo_comando_ripetuto": ("00001|60.0|lettura", {"v0": 0.0, "v1": 60.0, "v3": 57.0}, {"v1": 30.0, "v3": 60.5},
                                 "-1"),
    # regola: Velocità 3 scelta dall'App e, meno del TIMING dopo, la Velocità 1: la Velocità 3 resta (QC2 A)
    "regola_qc2_velocita_scelta": ("00001|60.0|lettura", {"v0": 0.0, "v1": 60.0, "v3": 57.0}, {"v1": 30.0}, "3"),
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


def test_rilievo_prova_del_comando_in_tutti_i_punti() -> None:
    """La prova «portata da un comando dell'automazione» vale anche con un comando della stessa velocità mandato dopo la
    lettura, in tutti i punti che deducono dal Registro una velocità scelta: QC2 (evento della memoria), QC6 (due
    cicli), G5; le fini del Δ Temp. e dell'Umidità (che prima non avevano nessuna prova) guardano solo il comando
    mandato dopo la lettura (un tasto della finestra Telecomando ripetuto prima della lettura resta una scelta). Nessuna
    copia della prova di prima («0 <= lettura - comando <= 13»)."""
    testo = str(_automazione()["actions"])
    # 10.3.15 giro 25 (g25-d): la prova «comando mandato dopo la lettura» guarda l'ora della decisione dell'automazione
    # (ore 8-15 del Registro; il Rimando della Scelta ripete l'ultima scelta dell'utente e non conta), separata dalla
    # prova «letta fino a 13 secondi dopo il comando» (tests/test_v10315_scelta_rimandata_velocita_1.py)
    d = "(c[8 + loop.index0] if c | length == 16 else c[loop.index0]) | float(0)"
    # giro «tre scelte» T1 (f2, gruppo A di g1-umid): in QC2 il Rimando della Scelta o la copia della memoria (decisione
    # 0) portano la lettura solo con un'altra velocità letta in mezzo («nm.mezzo»); prima sempre
    # quattro scelte Q2 (Q4B-4): salvo la lettura della scelta di prima fatta con un tasto fino a 13 secondi dopo il
    # tasto («tasto_prima», è il suo arrivo); prima la prova finiva con «nm.mezzo)»
    assert testo.count("c[loop.index0] | float(0) > 0 and 0 <= (t | float(0) - c[loop.index0] | float(0)) <= 13 and (c "
                       "| length != 16 or c[8 + loop.index0] | float(0) > 0 or nm.mezzo) and not tasto_prima or " + d
                       + " > t | float(0)") == 1
    # giro 20 (g20-v): le due fini guardano il comando mandato dopo la lettura o dopo la scelta
    # (tests/test_v10315_comando_dopo_la_scelta.py)
    assert testo.count("and not (c | length >= 8 and " + d + " > [t | float(0), ts] | min)") == 2
    # tre scelte T1 (f1-B2): nei due cicli della QC6 anche la prima parte della prova («letta fino a 13 secondi dopo il
    # comando») guarda l'ora della decisione dell'automazione (il Rimando della Scelta ripete una scelta dell'utente),
    # anche nella loro copia della fine degli Inquinanti («velocita_1_cambiata_non_memorizzata»): 2 + 2
    assert testo.count("not (c[loop.index0] | float(0) > 0 and 0 <= (x | float(0) - c[loop.index0] | float(0)) <= 13 or "
                       + d + " > x | float(0))") == 0
    assert testo.count("not (" + d + " > 0 and 0 <= (x | float(0) - " + d + ") <= 13 or " + d + " > x | float(0))") == 4
    assert testo.count("not (c[ns.i] | float(0) > 0 and 0 <= (ns.t - c[ns.i] | float(0)) <= 13 or "
                       "(c[8 + ns.i] if c | length == 16 else c[ns.i]) | float(0) > ns.t)") == 1
    # nessuna copia della prova di prima del giro 19 (solo «0 <= lettura - comando <= 13», senza la decisione dopo)
    assert testo.count("0 <= (t | float(0) - c[loop.index0] | float(0)) <= 13") == 1
    assert testo.count("0 <= (x | float(0) - c[loop.index0] | float(0)) <= 13") == 0   # tre scelte T1 (f1-B2): prima 2
    assert testo.count("0 <= (ns.t - c[ns.i] | float(0)) <= 13") == 2   # più la velocità di avvio portata dal comando
    assert "not (0 <= (ns.t - c[ns.i] | float(0)) <= 13)" not in testo


def test_rilievo_testo_dei_passi() -> None:
    """La frase nuova è nelle descrizioni del punto QC2, della fine del Δ Temp. e della fine dell'Umidità."""
    azioni = _automazione()["actions"]
    testo = " ".join(str(p.get("alias", "")) for p in azioni if isinstance(p, dict))
    testo += " " + " ".join(str(b["then"][0].get("alias", "")) for b in azioni
                            if isinstance(b, dict) and isinstance(b.get("then"), list) and b["then"]
                            and isinstance(b["then"][0], dict))
    assert testo.count("o prima di un comando della stessa velocità mandato dopo la lettura") == 1
    assert testo.count("Una velocità letta prima di un comando dell'automazione della stessa velocità mandato dopo la "
                       "lettura") == 2
    assert "IMPONGONO COMUNQUE LA LORO VELOCITA'" in testo
