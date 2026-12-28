"""Quattro scelte Q2 (R1, regressione del giro Q2 trovata dalla non regressione finale su q4, con i gemelli): Umidità
partita da Velocità 0, una velocità X scelta e memorizzata, la Velocità 0 dopo (memorizzata e mantenuta), poi un tasto
della finestra Telecomando di un'altra velocità e il tasto della velocità di avvio.

``X|UMID|s0|a6|L3.7|press|3|44.0|press|0|51.8|card_u|3|58.6|card_u|6|58.8`` finiva a 0 (atteso 3) sul codice 4266ac5
(giusto su d7242df): la memoria della Velocità 0, scaduta a 56,0 s e decisa a 60,05 s dopo la rilettura (D2: i tasti
premuti dopo lo scadere non si aspettano), mandava la sua copia, che arrivava dopo i tasti e li cancellava; il Rimando
della Scelta non rimandava il tasto 6 (la velocità di avvio nell'attesa della fine «non cambia nulla»: l'attesa della
fine nascondeva anche l'evento generico) e a fine Umidità restava la Velocità 0. Con il tasto 3 e il tasto 6 premuti
durante l'allerta (56,5 / 56,7 s) la memoria della velocità di avvio, dopo il Rimando, non memorizzava il tasto 3 (punto
QC2 A): l'ora della memoria della Velocità 0 (60,04 s) era dopo i tasti. Gemelli d7242df e 4266ac5 sbagliati (12): la
memoria QC2 della velocità scelta prima spegneva la Velocità 0 mantenuta e l'Umidità diventava «partita in moto», così
a fine Umidità restava la velocità di avvio (``X|UMID|s0|a6|L0.5|press|1|44.0|press|0|51.8|card_u|3|58.6|card_u|6|58.8``
finiva a 6, atteso 3).

Foglio Logiche A27 N.B. «UNA VELOCITA' SCELTA DOPO LO SCADERE DI UN'ATTESA CONTA PER LA FASE IN CUI E' SCELTA, ANCHE SE
L'AUTOMAZIONE ASPETTA ANCORA CHE LA VMC ESEGUA UN TASTO PREMUTO PRIMA», «UNA VELOCITA' SCELTA MENTRE UN COMANDO
DELL'AUTOMAZIONE E' ANCORA IN VIAGGIO VERSO LA VMC NON VIENE CANCELLATA: QUANDO IL COMANDO E' ARRIVATO LA SCELTA VIENE
RIMANDATA»; A21 «LA STESSA VELOCITA' DI AVVIO NON CAMBIA NULLA, ANCHE SUBITO DOPO UN'ALTRA SCELTA: QUELLA VIENE
MEMORIZZATA LO STESSO».

Correzioni: ``umidita_partita_in_moto`` (la Velocità 0 mantenuta spenta dalla memoria QC2, senza comando, non fa
perdere il segno dell'Umidità partita da 0); ``input_text.vmc_master_evento_allo_scadere`` tiene lo scadere e la
decisione dell'evento di prima e ``qc2_velocita_scelta_prima`` conta il tasto premuto fra lo scadere e la decisione della
memoria dopo la memoria; Rimando della Scelta: l'evento generico anche con l'attesa della fine non ancora scaduta e la
velocità di avvio scelta nell'attesa della fine si rimanda dopo la copia di una memoria dell'Umidità di un'altra
velocità (``copia_dopo_lo_scadere``).

Modelli resi da Home Assistant e dal codice tradotto della modalità nativa (``_rendi``: stesso risultato). Le prove
«rilievo» falliscono sul codice 4266ac5 e passano dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

import time

import pytest
from homeassistant.core import HomeAssistant
from homeassistant.helpers.template import result_as_boolean

from .test_t1_f2_scelta_prima_dell_avvio import CHIAVI, MEMORIA_U, _scenario
from .test_v10312_rimando import _rendi, _rimando, _Stato
from .test_v10313_osservazioni import _automazione, _passo
from .test_v10315_qc2_velocita_imposta import MANTENUTA, _metti

EVENTO = "input_text.vmc_master_evento_allo_scadere"
PRIMA = "input_text.vmc_master_scelta_di_prima"


def _storia(hass: HomeAssistant, t0: float, cambi: list[tuple[str | int, str, float]]) -> None:
    """Memorie dell'Umidità cambiate in ordine: (velocità o «m» = Velocità 0 mantenuta, stato, secondi dello scenario);
    un cambio vero dello stato (lo stesso stato non cambia l'ultimo cambio)."""
    for k, stato, ora in cambi:
        _metti(hass, MANTENUTA if k == "m" else MEMORIA_U.format(CHIAVI[k]), stato, t0 + ora)


# ------------------------------------------------------------------------------------- Umidità partita da 0
def _in_moto(hass: HomeAssistant) -> bool:
    testo = _passo("Umidità partita in moto")["variables"]["umidita_partita_in_moto"]
    return result_as_boolean(_rendi(hass, testo, {"trigger": {"id": "spia_umidita_off"}}).strip())


# App 1 a 44,0 s (memoria 1 a 48,0 s con la sua copia), App 0 a 51,8 s (memoria Velocità 0 e Velocità 0 mantenuta a
# 56,0 s con la copia della Velocità 0), tasto 3 mai letto e tasto della velocità di avvio (2) a 58,8 s: memoria QC2 a
# 64,0 s (memoria 3 accesa, memoria Velocità 0 e Velocità 0 mantenuta spente, nessun comando)
STORIA_QC2 = [(1, "on", 48.0), (0, "off", 48.0), (0, "on", 56.0), ("m", "on", 56.0), (1, "off", 56.0),
              (3, "on", 64.0), (0, "off", 64.0), ("m", "off", 64.0)]


async def test_rilievo_partita_da_0_dopo_la_memoria_qc2(hass: HomeAssistant) -> None:
    """Fine Umidità (86,0 s) dopo la memoria QC2 a 64,0 s: l'Umidità resta partita da 0 (4266ac5: in moto, la memoria 3
    del tasto mai letto era la velocità in uso prima dell'avvio)."""
    t0 = _scenario(hass, 86.0, 2, "00002|58.8|scheda", {"v0": 52.0, "v1": 44.0, "v2": 60.0},
                   {"v2": 38.0, "v1": 48.0, "v0": 56.0}, {"v2": 38.0, "v1": 0, "v0": 0})
    _storia(hass, t0, STORIA_QC2)
    assert _in_moto(hass) is False


async def test_controllo_memoria_con_la_sua_copia(hass: HomeAssistant) -> None:
    """Come il rilievo, ma la memoria 3 manda la sua copia nello stesso istante (non è la memoria QC2): in moto come
    prima. Quattro scelte Q5 (FE): con la Velocità 3 letta prima dell'avvio (30,0 s), la velocità in uso all'avvio; prima
    la Velocità 3 mai letta (ora 0 nel registro delle letture, non vuoto) valeva come letta prima dell'avvio."""
    t0 = _scenario(hass, 86.0, 2, "00002|58.8|scheda", {"v0": 52.0, "v1": 44.0, "v2": 60.0, "v3": 30.0},
                   {"v2": 38.0, "v1": 48.0, "v0": 56.0, "v3": 64.0}, {"v2": 38.0, "v1": 0, "v0": 0, "v3": 0})
    _storia(hass, t0, STORIA_QC2)
    assert _in_moto(hass) is True


async def test_controllo_in_moto_con_la_copia_della_memoria(hass: HomeAssistant) -> None:
    """Umidità partita in moto alla Velocità 3 (letta prima dell'avvio, memoria 3 all'avvio), Velocità 0 memorizzata e
    mantenuta a 50,0 s, poi la Velocità 1 memorizzata a 60,0 s con la sua copia: in moto su tutti e due."""
    t0 = _scenario(hass, 86.0, 1, "00001|56.0|lettura", {"v1": 56.0, "v3": 30.0, "v0": 46.0}, {"v1": 60.0, "v3": 38.0},
                   {"v1": 0, "v3": 0})
    _storia(hass, t0, [(0, "off", 38.0), (3, "on", 38.0), (0, "on", 50.0), ("m", "on", 50.0), (3, "off", 50.0),
                       (1, "on", 60.0), (0, "off", 60.0), ("m", "off", 60.0)])
    assert _in_moto(hass) is True


# ------------------------------------------------------------------- QC2: il tasto premuto dopo lo scadere
def _qc2_dopo_il_rimando(hass: HomeAssistant, evento: str) -> str:
    """Memoria della velocità di avvio (2) a 76,7 s: App 1 a 44,0 s (memoria 1 a 48,0 s), App 0 a 51,8 s (memoria
    scaduta a 56,0 s e decisa a 60,05 s, memoria Velocità 0 e Velocità 0 mantenuta a 60,04 s, copia della Velocità 0 a
    60,0 s), tasto 3 a 56,5 s e tasto 2 a 56,7 s dopo lo scadere, Rimando del tasto 2 a 68,7 s, letto a 72,7 s;
    ``evento`` = evento allo scadere in secondi dello scenario («scadere|decisione|evento|...»)."""
    t0 = _scenario(hass, 76.7, 2, "00002|56.7|scheda", {"v0": 63.95, "v1": 44.0, "v2": 72.7},
                   {"v0": 60.0, "v1": 48.0, "v2": 68.7}, {"v0": 60.0, "v1": 0, "v2": 0}, in_viaggio="4.0")
    _storia(hass, t0, [(1, "on", 48.0), (0, "off", 48.0), (0, "on", 60.04), ("m", "on", 60.04), (1, "off", 60.04)])
    _metti(hass, PRIMA, f"00003|{round(t0 + 56.5, 2)}|scheda")
    parti = evento.split("|")
    for k in (0, 1, 3, 4):
        if k < len(parti) and float(parti[k]):
            parti[k] = str(round(t0 + float(parti[k]), 2))
    _metti(hass, EVENTO, "|".join(parti))
    testo = _passo("Punto QC2 (variabile")["variables"]["qc2_velocita_scelta_prima"]
    return _rendi(hass, testo, {"trigger": {"id": "umidita_velocita_2"}, "umidita_velocita_di_avvio": "avvio_da_0",
                                "qc2": "A", "lettura_ripartenza_black_out": 0}).strip()


async def test_rilievo_qc2_tasto_dopo_lo_scadere_della_memoria(hass: HomeAssistant) -> None:
    """Il tasto 3, premuto dopo lo scadere della memoria della Velocità 0 e prima della sua decisione, conta dopo la
    memoria: è la velocità scelta prima (4266ac5: -1)."""
    assert _qc2_dopo_il_rimando(hass, "76.7|76.75|umidita_velocita_2|56.0|60.05") == "3"


@pytest.mark.parametrize(("nome", "evento"), [
    ("senza l'evento di prima", "76.7|76.75|umidita_velocita_2"),
    # memoria decisa allo scadere (nessuna rilettura che aspetta): l'ora della memoria resta quella
    ("memoria decisa allo scadere", "76.7|76.75|umidita_velocita_2|59.95|60.05"),
])
async def test_controllo_qc2_memoria_prima_dei_tasti(hass: HomeAssistant, nome: str, evento: str) -> None:
    assert _qc2_dopo_il_rimando(hass, evento) == "-1", nome


# ------------------------------------------------------------------------- Rimando della Scelta: l'evento
def _attesa_della_fine(hass: HomeAssistant, evento: str, zero: tuple[str, float] = ("off", 48.0)) -> tuple[float, dict]:
    """Tasto della velocità di avvio (2) a 58,8 s nell'attesa della fine (Umidità rientrata a 58,0 s) dell'Umidità
    partita da 0, memoria 1 a 48,0 s; ``evento`` come sopra; ``zero`` = memoria Velocità 0 (stato, secondi)."""
    t0 = _scenario(hass, 58.8, 1, "00002|58.8|scheda", {"v0": 52.0, "v1": 44.0, "v2": 42.0},
                   {"v2": 38.0, "v1": 48.0}, {"v2": 38.0, "v1": 0}, in_viaggio="4.0", fine=58.0)
    _storia(hass, t0, [(1, "on", 48.0), (0, "off", 48.0)] if zero[0] == "off" else [])
    parti = evento.split("|")
    for k in (0, 1):
        if float(parti[k]):
            parti[k] = str(round(t0 + float(parti[k]), 2))
    _metti(hass, EVENTO, "|".join(parti))
    ts = round(t0 + 58.8, 1)
    variabili = {"trigger": {"to_state": _Stato(f"00002|{ts}|scheda"),
                             "from_state": _Stato(f"00003|{round(t0 + 58.6, 1)}|scheda")},
                 "codice": "00002", "indice": 2, "ts_scelta": ts, "allerta_scelta": ""}
    return ts, variabili


def _qc5(hass: HomeAssistant, evento: str) -> str:
    _ts, variabili = _attesa_della_fine(hass, evento)
    return _rendi(hass, _rimando()["variables"]["qc5_dopo_lo_scadere"], variabili).strip()


async def test_rilievo_evento_con_l_attesa_della_fine(hass: HomeAssistant) -> None:
    """Memoria della Velocità 0 scaduta a 56,0 s e non ancora decisa: 'evento' anche se l'attesa della fine non è ancora
    scaduta (4266ac5: '', l'attesa della fine lo nascondeva)."""
    assert _qc5(hass, "56.0|0|umidita_velocita_0") == "evento"


async def test_controllo_evento_gia_deciso(hass: HomeAssistant) -> None:
    assert _qc5(hass, "56.0|56.05|umidita_velocita_0") == ""


def _rimanda(hass: HomeAssistant, evento: str, zero: tuple[str, float] = ("off", 48.0)) -> bool:
    """Condizione «Velocità dell'allerta ... scelta nell'attesa della fine allerta -> niente da rimandare» (vero = si
    va avanti e si rimanda) con l'evento generico."""
    _ts, variabili = _attesa_della_fine(hass, evento, zero)
    (passo,) = [p for p in _rimando()["actions"]
                if str(p.get("alias", "")).startswith("Velocità dell'allerta (Velocità 1 del Δ Temp.")]
    # quattro scelte Q5 (FA): la condizione legge anche i comandi in viaggio («in_viaggio» del Rimando): qui nessuno
    variabili = {**variabili, "qc5_dopo_lo_scadere": "evento", "in_viaggio": []}
    return result_as_boolean(_rendi(hass, passo["value_template"], variabili).strip())


async def test_rilievo_rimanda_dopo_la_copia_di_un_altra_velocita(hass: HomeAssistant) -> None:
    """La memoria della Velocità 0 (copia della Velocità 0) decisa dopo il tasto della velocità di avvio: la copia lo
    cancella e il tasto si rimanda (4266ac5: niente da rimandare)."""
    assert _rimanda(hass, "56.0|0|umidita_velocita_0") is True


@pytest.mark.parametrize(("nome", "evento", "zero"), [
    # la memoria della stessa velocità di avvio: la copia non cancella nulla
    ("memoria della velocità di avvio", "56.0|0|umidita_velocita_2", ("off", 48.0)),
    # Velocità 0 non mantenuta con l'Umidità partita da 0: la memoria riporta la VMC alla velocità di avvio
    ("ritorno alla velocità di avvio", "56.0|0|umidita_velocita_0", ("on", 38.0)),
])
async def test_controllo_niente_da_rimandare(hass: HomeAssistant, nome: str, evento: str, zero: tuple) -> None:
    assert _rimanda(hass, evento, zero) is False, nome


# --------------------------------------------------------------------- l'evento allo scadere di prima
def _annota(hass: HomeAssistant, passo: dict, stato: str, decisione: bool) -> list[str]:
    _metti(hass, EVENTO, stato)
    ora = round(time.time(), 1)
    variabili = {"qc5_ora_dello_scadere": ora, "trigger": {"id": "spia_umidita_off"}}
    valore = _rendi(hass, passo["data"]["value"], variabili).strip().split("|")
    assert valore[0] == str(ora) and valore[2] == "spia_umidita_off"
    assert (float(valore[1]) > 0) is decisione
    return valore[3:]


async def test_rilievo_annota_l_evento_di_prima(hass: HomeAssistant) -> None:
    """Allo scadere dell'evento nuovo resta lo scadere con la decisione dell'evento di prima già deciso, anche alla
    decisione (4266ac5: solo l'evento nuovo)."""
    azioni = _automazione()["actions"]
    assert _annota(hass, azioni[0]["then"][1], "100.0|104.05|umidita_velocita_0", False) == ["100.0", "104.05"]
    assert _annota(hass, azioni[1]["then"][0], "130.0|0|spia_umidita_off|100.0|104.05", True) == ["100.0", "104.05"]


async def test_controllo_evento_di_prima_non_deciso(hass: HomeAssistant) -> None:
    azioni = _automazione()["actions"]
    assert _annota(hass, azioni[0]["then"][1], "100.0|0|umidita_velocita_0", False) == []
    assert _annota(hass, azioni[1]["then"][0], "130.0|0|spia_umidita_off", True) == []
