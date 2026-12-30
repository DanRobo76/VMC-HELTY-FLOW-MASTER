"""Quattro scelte Q7 (FZ): Rimando della Scelta, regola QC1 del Lim. Δ PdR («Velocità 0 scelta durante l'allerta dopo
un'altra scelta non memorizzata»). La regola (una sola copia, ``qc1_scelta_prima_dello_zero``) è in un ciclo: al primo
giro con la scelta di prima (lo stato precedente dell'Ultima Scelta), poi con ogni velocità letta mentre il tasto della
Velocità 0 è ancora in viaggio, che il Registro Comandi e Scelte annota come scelta di prima (ramo R2-B). Per Home
Assistant quella velocità può essere scelta prima o dopo lo 0, e il Foglio dà la stessa memoria nei due ordini (F6:
prima dello 0 vale «l'ultima scelta fatta prima dello 0», dopo «la nuova velocità memorizzata»).

Caso: ``X|PDR|s3|a2|L3.7|press|1|30.4|card_u|6|50.6|card_u|0|51.1|press|1|52.0``. Al tasto 0 (51,1) la regola rendeva
memoria la Notturna del tasto 6; la Velocità 1 dall'App letta a 52,0, con il tasto 0 ancora in viaggio, diventava solo
la scelta di prima del Registro e a fine allerta tornava la Notturna (atteso 1).

Caso W4 (stesso istante): ``X|PDR|s3|a2|L3.7|card_u|1|29.7|card_u|3|30.8|press|6|31.5|card_u|0|32.0``, il Rimando partito
prima che il Registro annoti il tasto 0 in viaggio (finiva a 3, atteso 6).

Modelli resi da Home Assistant e dal codice tradotto della modalità nativa (``_rendi``). Le prove «rilievo» falliscono
su c8edf66 e passano dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

import time

import pytest
from homeassistant.core import HomeAssistant

from .test_v10312_rimando import IN_VIAGGIO, _rendi, _rimando, _Stato
from .test_v10315_pdr_zero_dopo_scelta import INQ_PDR, INQ_ZERO, PDR, SCONSIGLIA, _memoria_pdr
from .test_v10315_scelta_dopo_scelta import _imposta, _modello_qc1

# Unione Q9U: il tempo fermo (tests/conftest.py, ora_ferma): gli stati con l'ora di adesso e le condizioni con
# now() resi subito dopo si guardano nello stesso istante, su ogni macchina (con now() 0,5 s avanti, come su una
# macchina lenta, test_rilievo_attesa_dell_annotazione_del_tasto[3.7|1@1.0|3@2.0-True-0.0-scheda-pdr-True] falliva)
pytestmark = pytest.mark.usefixtures("ora_ferma")

SCELTA_DI_PRIMA = "input_text.vmc_master_scelta_di_prima"


def _passi_rimando() -> list:
    """I passi del Rimando della Scelta, con quelli dentro un ciclo."""
    passi = []
    for p in _rimando()["actions"]:
        passi.append(p)
        if "repeat" in p:
            passi.extend(p["repeat"]["sequence"])
    return passi


def _variabile(nome: str) -> str:
    trovati = [p["variables"][nome] for p in _passi_rimando() if nome in (p.get("variables") or {})]
    assert len(trovati) == 1, f"manca la variabile {nome} del Rimando della Scelta"
    return trovati[0]


def _pdr(hass: HomeAssistant, adesso: float, memoria: int, t_memoria: float) -> None:
    """Lim. Δ PdR iniziato 25 s fa, memoria ``memoria`` accesa a ``t_memoria``."""
    inizio = adesso - 25
    for k in range(8):
        _imposta(hass, _memoria_pdr(k), "on" if k == memoria else "off", t_memoria if k == memoria else inizio)
    _imposta(hass, "input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia", "off", inizio - 100)
    for spia in (INQ_PDR, INQ_ZERO):
        _imposta(hass, spia, "off", inizio - 100)
    hass.states.async_set(PDR, SCONSIGLIA, timestamp=inizio)
    hass.states.async_set("input_number.vmc_master_attesa_pdr_ripristino", "16.0")


def _qc1_secondo_giro(hass: HomeAssistant, letta: str, memoria: int = 6, t_memoria: float = 0.04) -> str:
    """Tasto 0 premuto 1 s fa durante il Lim. Δ PdR dopo il tasto 6 (scelta di prima), memoria ``memoria`` accesa al
    tasto 0 (``t_memoria`` secondi dopo); al secondo giro la scelta di prima è la velocità letta ``letta``
    («1|0.9|lettura»: codice e secondi dopo il tasto 0)."""
    adesso = time.time()
    ts = round(adesso - 1.0, 1)
    _pdr(hass, adesso, memoria, ts + t_memoria)
    v, dopo, fonte = letta.split("|")
    lettura = f"0000{v}|{round(ts + float(dopo), 1)}|{fonte}"
    variabili = {"trigger": {"from_state": _Stato(f"00006|{round(ts - 0.5, 1)}|scheda"),
                             "to_state": _Stato(f"00000|{ts}|scheda")},
                 "codice": "00000", "ts_scelta": ts, "allerta_scelta": "pdr",
                 "repeat": {"first": False, "index": 2}, "qc1_lettura_in_viaggio": lettura}
    return _rendi(hass, _modello_qc1(), variabili).strip()


async def test_rilievo_velocita_letta_con_lo_zero_in_viaggio(hass: HomeAssistant) -> None:
    """Secondo giro: la Velocità 1 letta 0,9 s dopo il tasto 0 diventa la memoria (c8edf66: la regola guardava solo il
    tasto 6, già memorizzato, '')."""
    assert _qc1_secondo_giro(hass, "1|0.9|lettura") == "1"


async def test_rilievo_velocita_letta_nello_stesso_istante_della_memoria(hass: HomeAssistant) -> None:
    """Quattro scelte Q7 (FZ, stesso istante): la Notturna letta nello stesso decimo del tasto 0, con la memoria della
    Velocità 2 accesa dal primo giro nello stesso istante, diventa la memoria
    (``X|PDR|s3|a2|L3.7|card_u|1|29.7|card_u|2|30.8|press|6|31.5|card_u|0|32.0``; c8edf66: '', non era dopo la memoria)."""
    assert _qc1_secondo_giro(hass, "6|0.0|lettura", memoria=2) == "notturna"


async def test_controllo_memoria_accesa_dopo_la_velocita_letta(hass: HomeAssistant) -> None:
    """Memoria accesa 0,5 s dopo il tasto 0, dopo la velocità letta (0,1 s): la velocità letta non la cambia ('')."""
    assert _qc1_secondo_giro(hass, "1|0.1|lettura", memoria=2, t_memoria=0.5) == ""


async def test_controllo_velocita_letta_uguale_alla_memoria(hass: HomeAssistant) -> None:
    """La velocità letta è già la memoria: niente da cambiare ('')."""
    assert _qc1_secondo_giro(hass, "6|0.9|lettura") == ""


def _attesa(hass: HomeAssistant, in_viaggio: str, codice: str = "00000", fonte: str = "scheda",
            allerta: str = "pdr") -> str:
    """``in_viaggio``: i Comandi in Viaggio, con «T» al posto dell'ora del tasto 0 (premuto 1 s fa)."""
    adesso = time.time()
    ts = round(adesso - 1.0, 1)
    hass.states.async_set(IN_VIAGGIO, in_viaggio.replace("T", str(ts)))
    variabili = {"trigger": {"to_state": _Stato(f"{codice}|{ts}|{fonte}")}, "codice": codice, "ts_scelta": ts,
                 "allerta_scelta": allerta, "repeat": {"first": True, "index": 1}}
    return _rendi(hass, _variabile("qc1_attesa_lettura"), variabili).strip()


@pytest.mark.parametrize(("in_viaggio", "codice", "fonte", "allerta", "atteso"), [
    ("3.7|6@1.0|0@T", "00000", "scheda", "pdr", "True"),          # tasto 0 in viaggio da 1 s, tempo della VMC 3,7 s
    ("3.7t|0@T", "00000", "scheda", "pdr", "True"),               # tempo misurato su un tasto (come il ramo R2-B)
    ("0.5|0@T", "00000", "scheda", "pdr", "False"),               # mandato da più del tempo della VMC: R2-B non scrive più
    ("|0@T", "00000", "scheda", "pdr", "False"),                  # tempo non noto: R2-B non scrive
    ("3.7|6@1.0", "00000", "scheda", "pdr", "False"),             # tasto 0 non più in viaggio (letto)
    ("3.7|0@T", "00000", "lettura", "pdr", "False"),              # Velocità 0 dall'App: niente in viaggio
    ("3.7|0@T", "00000", "scheda", "congelamento", "False"),      # Congelamento: R2-B non scrive con il tasto 0
    ("3.7|0@T", "00000", "scheda", "", "False"),
])
async def test_rilievo_attesa_della_velocita_letta(hass: HomeAssistant, in_viaggio: str, codice: str, fonte: str,
                                                   allerta: str, atteso: str) -> None:
    """Si aspetta una velocità letta come scelta di prima solo con il tasto della Velocità 0 durante il Lim. Δ PdR
    ancora in viaggio e mandato da meno del tempo della VMC (c8edf66: la variabile non c'è)."""
    assert _attesa(hass, in_viaggio, codice, fonte, allerta) == atteso


async def test_rilievo_ciclo_della_regola() -> None:
    """La regola QC1 e i suoi due passi sono nel ciclo, che si ripete solo con una velocità letta nuova; l'attesa
    guarda la scelta di prima del Registro e i Comandi in Viaggio."""
    (ciclo,) = [p for p in _passi_rimando() if "repeat" in p
                and any("qc1_scelta_prima_dello_zero" in (q.get("variables") or {}) for q in p["repeat"]["sequence"])]
    passi = ciclo["repeat"]["sequence"]
    assert "qc1_scelta_prima_dello_zero" in passi[0]["variables"]
    assert sum("qc1_scelta_prima_dello_zero != ''" in str(p.get("if", "")) for p in passi) == 2
    assert ciclo["repeat"]["until"][0]["value_template"].startswith("{{ qc1_lettura_in_viaggio == '' }}")
    (attesa,) = [p for p in passi if SCELTA_DI_PRIMA in str(p.get("then", "")) and "wait_template" in str(p["then"])]
    testo = attesa["then"][0]["wait_template"]
    assert SCELTA_DI_PRIMA in testo and IN_VIAGGIO in testo
    assert attesa["then"][0]["continue_on_timeout"] is True


# Quattro scelte Q7 (FZ, W4): il Registro Comandi e Scelte scrive l'Ultima Scelta e poi, nello stesso giro, il tasto nei
# Comandi in Viaggio; il Rimando, avviato dall'Ultima Scelta, può partire prima della seconda scrittura. Caso:
# ``X|PDR|s3|a2|L3.7|card_u|1|29.7|card_u|3|30.8|press|6|31.5|card_u|0|32.0``: il tasto 0 (32,0) e la lettura della
# Notturna (32,0) nello stesso istante; il Rimando partiva senza il tasto 0 in viaggio, non aspettava la lettura e a fine
# allerta tornava la Velocità 3 di prima dell'allerta (atteso 6).


def _passo_annotazione() -> dict:
    (passo,) = [p for p in _passi_rimando() if "if" in p and "repeat.first" in str(p["if"]) and "wait_template" in str(p.get("then", ""))]
    return passo


def _annotazione(hass: HomeAssistant, in_viaggio: str, primo: bool = True, secondi: float = 0.0,
                 fonte: str = "scheda", allerta: str = "pdr") -> str:
    """``in_viaggio``: i Comandi in Viaggio, con «T» al posto dell'ora del tasto 0 (premuto ``secondi`` fa)."""
    ts = round(time.time() - secondi, 1)
    hass.states.async_set(IN_VIAGGIO, in_viaggio.replace("T", str(ts)))
    variabili = {"trigger": {"to_state": _Stato(f"00000|{ts}|{fonte}")}, "codice": "00000", "ts_scelta": ts,
                 "allerta_scelta": allerta, "repeat": {"first": primo, "index": 1 if primo else 2}}
    return _rendi(hass, _passo_annotazione()["if"][0]["value_template"], variabili).strip()


@pytest.mark.parametrize(("in_viaggio", "primo", "secondi", "fonte", "allerta", "atteso"), [
    ("3.7|1@1.0|3@2.0", True, 0.0, "scheda", "pdr", "True"),      # W4: tasto 0 non ancora annotato dal Registro
    ("3.7|1@1.0|0@T", True, 0.0, "scheda", "pdr", "False"),       # già annotato
    ("3.7|1@1.0", False, 0.0, "scheda", "pdr", "False"),          # dal secondo giro no
    ("3.7|1@1.0", True, 1.0, "scheda", "pdr", "False"),           # scelta di 1 s fa: il Registro ha già finito
    ("3.7|1@1.0", True, 0.0, "lettura", "pdr", "False"),          # Velocità 0 dall'App: niente in viaggio
    ("3.7|1@1.0", True, 0.0, "scheda", "congelamento", "False"),
])
async def test_rilievo_attesa_dell_annotazione_del_tasto(hass: HomeAssistant, in_viaggio: str, primo: bool,
                                                         secondi: float, fonte: str, allerta: str, atteso: str) -> None:
    """Al primo giro, nello stesso istante del tasto della Velocità 0 durante il Lim. Δ PdR, si aspetta che il Registro
    lo annoti in viaggio (c8edf66: il passo non c'è)."""
    assert _annotazione(hass, in_viaggio, primo, secondi, fonte, allerta) == atteso


async def test_rilievo_attesa_dell_annotazione_prima_dell_attesa_della_lettura(hass: HomeAssistant) -> None:
    """Il passo è nel ciclo prima di «qc1_attesa_lettura», aspetta il tasto 0 nei Comandi in Viaggio al massimo 1 s e poi
    va avanti."""
    (ciclo,) = [p for p in _passi_rimando() if "repeat" in p
                and any("qc1_scelta_prima_dello_zero" in (q.get("variables") or {}) for q in p["repeat"]["sequence"])]
    passi = ciclo["repeat"]["sequence"]
    i = passi.index(_passo_annotazione())
    assert "qc1_attesa_lettura" in passi[i + 1]["variables"]
    attesa = _passo_annotazione()["then"][0]
    assert attesa["timeout"] == "00:00:01" and attesa["continue_on_timeout"] is True
    ts = round(time.time(), 1)
    variabili = {"ts_scelta": ts}
    hass.states.async_set(IN_VIAGGIO, f"3.7|1@1.0|0@{ts}")
    assert _rendi(hass, attesa["wait_template"], variabili).strip() == "True"
    hass.states.async_set(IN_VIAGGIO, "3.7|1@1.0")
    assert _rendi(hass, attesa["wait_template"], variabili).strip() == "False"
