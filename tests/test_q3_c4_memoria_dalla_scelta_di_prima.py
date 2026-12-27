"""Quattro scelte Q3 (C4, QC2 = A): Umidità partita da Velocità 0, una velocità X scelta dall'utente e la velocità di
avvio scelta meno di 4 secondi dopo. La velocità di avvio non cambia nulla e X viene memorizzata lo stesso; il TIMING
della memoria (4 secondi) si conta da X: il trigger della memoria della velocità di avvio (``for``) scatta 4 secondi
dopo X (subito se sono già passati), non 4 secondi dopo la lettura della velocità di avvio, e la memoria memorizza X
(``qc2_velocita_scelta_prima``); la condizione «Evento in coda» del ramo della memoria vuole la lettura ferma da almeno
il TIMING del trigger, non sempre da 4 secondi.

Foglio Logiche A21 «LA STESSA VELOCITA' DI AVVIO NON CAMBIA NULLA, ANCHE SUBITO DOPO UN'ALTRA SCELTA: QUELLA VIENE
MEMORIZZATA LO STESSO» e «SE DURANTE L'ALLERTA SI CAMBIA VELOCITA', LA NUOVA VELOCITA' VIENE MEMORIZZATA (LA SI TIENE
ALMENO 4 SECONDI) E MANTENUTA»; A27 N.B. «UNA VELOCITA' SCELTA DALL'APP AIR GUARD O DAL TELECOMANDO DELLA VMC CONTA DAL
MOMENTO IN CUI E' SCELTA, ANCHE SE HOME ASSISTANT LA LEGGE DOPO».

Caso del terzo campione a quattro scelte (codice e2b5fa7):
``X|UMID|s0|a6|L0.5|press|1|44.0|press|6|45.3|press|1|50.0|press|0|50.6``: avvio a Notturna a 38,0 s, App 1 a 44,0 s
letta a 44,0 s, App 6 (Notturna, velocità di avvio) a 45,3 s letta a 46,0 s. La memoria della velocità di avvio
scattava a 50,0 s (4 s dopo la sua lettura); la rilettura allo scadere leggeva la Velocità 1 dall'App delle 50,0 s, la
memoria era annullata e la Velocità 0 dall'App delle 50,6 s faceva ripartire l'Umidità alla velocità di avvio (atteso:
Velocità 1 memorizzata a 48,0 s, poi la Velocità 0 memorizzata).

Modelli resi da Home Assistant e dal codice tradotto della modalità nativa (``_rendi``: stesso risultato). Le prove
«rilievo» falliscono sul codice e2b5fa7 e passano dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

from datetime import datetime, timedelta, timezone

import pytest
from homeassistant.core import HomeAssistant

from .test_b35_allerte import _automazione, _ramo
from .test_v10312_rimando import _rendi
from .test_v10313_registro import INIZIO

I = INIZIO
SCELTA = "input_text.vmc_master_ultima_scelta_utente"
PRIMA = "input_text.vmc_master_scelta_di_prima"
VIAGGIO = "input_text.vmc_master_comandi_in_viaggio"
LETTURE = "input_text.vmc_master_ultime_letture_velocita"
COMANDI = "input_text.vmc_master_ultimi_comandi_automazione"
MEMORIA = "input_boolean.vmc_master_spia_umidita_velocita_{}"
LETTA = "sensor.vmc_master_status_ventola_lettura_codice_interpretato"
NOMI = ["0", "1", "2", "3", "4", "iperventilazione", "notturna", "freecooling"]


def _letture(**v: float) -> str:
    r = ["0.0"] * 8
    for k, t in v.items():
        r[int(k[1:])] = str(I + t)
    return "|".join(r)


def _comandi(**v: float) -> str:
    c = ["0.0"] * 16
    for k, t in v.items():
        c[int(k[1:])] = c[8 + int(k[1:])] = str(I + t)
    return "|".join(c)


# Umidità partita da 0 a 38,0 (memoria Velocità 0 accesa), comando d'avvio Notturna a 38,0 letto a 39,0 (tempo 1 s);
# App 1 letta a 44,0; App 6 (Notturna) letta a 46,0: il trigger della Notturna diventa vero a 46,0
CASO = {
    "input_select.vmc_master_speed_umidita": ("Notturna", I + 1.0),
    "input_number.vmc_master_attesa_umidita_memoria": ("4", I + 1.0),
    LETTA: ("Notturna", I + 46.0),
    "input_boolean.vmc_master_umidita_verifica_soglia_valore_spia": ("on", I + 38.0),
    "input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0": ("off", I + 17.0),
    **{MEMORIA.format(n): ("on" if n == "0" else "off", I + 38.0 if n == "0" else I + 17.0) for n in NOMI},
    SCELTA: (f"00001|{I + 44.0}|lettura", I + 44.0),
    PRIMA: (f"00000|{I + 5.0}|lettura", I + 44.0),
    VIAGGIO: ("1.0", I + 39.0),
    LETTURE: (_letture(v0=5.0, v6=39.0, v1=44.0), I + 44.0),
    COMANDI: (_comandi(v6=38.0), I + 38.0),
}


def _stati(hass: HomeAssistant, stati: dict[str, tuple[str, float]]) -> None:
    """Stati di Home Assistant con l'ora del cambio; le spie anche come binary_sensor, come le legge la modalità
    nativa."""
    for entita, (stato, ora) in stati.items():
        hass.states.async_set(entita, stato, timestamp=ora)
        if entita.startswith("input_boolean."):
            hass.states.async_set(entita.replace("input_boolean.", "binary_sensor."), stato, timestamp=ora)


def _attesa(hass: HomeAssistant, freezer, stati: dict, tid: str = "umidita_velocita_notturna",
            adesso: float = 46.0) -> float:
    """Il TIMING (secondi) del trigger ``tid`` reso all'istante ``adesso`` (secondi dello scenario)."""
    (trigger,) = [t for t in _automazione()["triggers"] if t.get("id") == tid]
    _stati(hass, stati)
    freezer.move_to(datetime.fromtimestamp(I + adesso, timezone.utc))
    return float(_rendi(hass, trigger["for"]["seconds"], {}))


async def test_rilievo_timing_dalla_velocita_scelta_prima(hass: HomeAssistant, freezer) -> None:
    """Lettura della Notturna a 46,0, App 1 a 44,0: la memoria della Notturna scatta a 48,0 (su e2b5fa7 dopo 4 s)."""
    assert _attesa(hass, freezer, CASO) == pytest.approx(2.0)


async def test_rilievo_registro_gia_aggiornato(hass: HomeAssistant, freezer) -> None:
    """Con il Registro già aggiornato (ultima scelta la Notturna, scelta di prima la Velocità 1) vale lo stesso; anche
    con un tasto della finestra Telecomando per la Velocità 1 (su e2b5fa7 4 s)."""
    stati = {**CASO, SCELTA: (f"00006|{I + 46.0}|lettura", I + 46.0), PRIMA: (f"00001|{I + 44.0}|lettura", I + 46.0)}
    assert _attesa(hass, freezer, stati) == pytest.approx(2.0)
    stati = {**CASO, SCELTA: (f"00001|{I + 43.5}|scheda", I + 43.5)}
    assert _attesa(hass, freezer, stati) == pytest.approx(1.5)


async def test_rilievo_timing_gia_passato(hass: HomeAssistant, freezer) -> None:
    """Il TIMING di X già passato senza la sua memoria: la memoria della velocità di avvio scatta subito (su e2b5fa7
    dopo 4 s). Al bordo la lettura della Notturna arriva nello stesso istante in cui scade la memoria di X (a 48,0), che
    la rilettura allo scadere annulla (gemello X|UMID|s0|a6|L0.5|press|1|44.0|press|6|46.5|press|1|48.4|press|0|49.0:
    l'App 1 delle 48,4 e l'App 0 delle 49,0 arrivavano prima dei 4 s e l'Umidità ripartiva alla velocità di avvio)."""
    assert _attesa(hass, freezer, {**CASO, LETTA: ("Notturna", I + 48.0)}, adesso=48.0) == pytest.approx(0.0)
    stati = {**CASO, SCELTA: (f"00001|{I + 41.5}|lettura", I + 41.5)}
    assert _attesa(hass, freezer, stati) == pytest.approx(0.0)


async def test_controllo_stesso_testo_negli_8_trigger() -> None:
    """Lo stesso TIMING negli 8 trigger «Umidità ON Vel. X» (la velocità di avvio si riconosce dalla lettura)."""
    ids = ["umidita_velocita_0", "umidita_velocita_1", "umidita_velocita_2", "umidita_velocita_3", "umidita_velocita_4",
           "umidita_velocita_notturna", "umidita_velocita_iperventilazione", "umidita_velocita_free_cooling"]
    testi = {t["for"]["seconds"] for t in _automazione()["triggers"] if t.get("id") in ids}
    assert len(testi) == 1


@pytest.mark.parametrize(("nome", "modifica", "tid"), [
    # Umidità partita in moto (memoria Velocità 0 mai accesa): la velocità di avvio è una velocità cambiata
    ("Umidità in moto", {MEMORIA.format("0"): ("off", I + 17.0)}, "umidita_velocita_notturna"),
    # comando d'avvio ancora in viaggio: la lettura è il suo arrivo
    ("comando d'avvio in viaggio", {VIAGGIO: (f"1.0|6@{I + 38.0}", I + 38.0)}, "umidita_velocita_notturna"),
    # la Velocità 0 con la memoria Velocità 0 accesa: niente da memorizzare
    ("Velocità 0 già in memoria", {SCELTA: (f"00000|{I + 44.0}|lettura", I + 44.0)}, "umidita_velocita_notturna"),
    # X memorizzata dopo (memoria 1 a 45,0): niente da memorizzare
    ("scelta già memorizzata", {MEMORIA.format("1"): ("on", I + 45.0), MEMORIA.format("0"): ("off", I + 45.0)},
     "umidita_velocita_notturna"),
    # il trigger di un'altra velocità (non quella di avvio), con la sua velocità letta
    ("altra velocità", {LETTA: ("Velocità 3", I + 46.0)}, "umidita_velocita_3"),
])
async def test_controllo_timing_di_4_secondi(hass: HomeAssistant, freezer, nome: str, modifica: dict,
                                             tid: str) -> None:
    assert _attesa(hass, freezer, {**CASO, **modifica}, tid) == pytest.approx(4.0), nome


# La condizione «Evento in coda» del ramo della memoria: vale se la lettura è ferma da almeno il TIMING del trigger
# (più corto con la scelta di prima, qui 1,95 s: la memoria della Notturna letta a 46,0 scatta a 47,95, 4 s dopo l'App 1
# delle 44,0, con l'ora del Registro al decimo); su e2b5fa7 si voleva sempre il TIMING intero (3,5 s) e la memoria
# scattata prima non valeva: la Velocità 1 non veniva memorizzata e la Velocità 0 scelta dopo (App 1 a 48,4 e App 0 a
# 49,0 nel gemello X|UMID|s0|a6|L0.5|press|1|44.0|press|6|45.3|press|1|48.4|press|0|49.0) riavviava l'Umidità
def _in_coda(hass: HomeAssistant, freezer, attesa: float | None, letta: float = 46.0, adesso: float = 47.95,
             tid: str = "umidita_velocita_notturna") -> bool:
    passi = [p for p in _ramo(tid)["sequence"] if str(p.get("alias", "")).startswith("Evento in coda")]
    assert len(passi) == 1
    _stati(hass, {**CASO, LETTA: ("Notturna", I + letta)})
    freezer.move_to(datetime.fromtimestamp(I + adesso, timezone.utc))
    trigger = {"platform": "template", "id": tid}
    if attesa is not None:
        trigger["for"] = timedelta(seconds=attesa)
    return str(_rendi(hass, passi[0]["value_template"], {"trigger": trigger})).strip() == "True"


async def test_rilievo_evento_in_coda_con_il_timing_del_trigger(hass: HomeAssistant, freezer) -> None:
    assert _in_coda(hass, freezer, 1.95)


@pytest.mark.parametrize(("nome", "attesa", "letta"), [
    ("TIMING intero", 4.0, 46.0),                    # come prima: 1,95 s di lettura non bastano
    ("lettura cambiata dopo", 1.95, 47.6),           # la VMC è cambiata ed è tornata: decide l'evento nuovo
    ("senza «for» del trigger", None, 46.0),         # come prima
])
async def test_controllo_evento_in_coda(hass: HomeAssistant, freezer, nome: str, attesa: float | None,
                                        letta: float) -> None:
    assert not _in_coda(hass, freezer, attesa, letta), nome


async def test_controllo_evento_in_coda_dopo_il_timing(hass: HomeAssistant, freezer) -> None:
    assert _in_coda(hass, freezer, 4.0, 46.0, 50.0)
