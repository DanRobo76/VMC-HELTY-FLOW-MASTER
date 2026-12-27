"""Quattro scelte Q4a (U1, 229 casi della Classe T di GitHub ancora sbagliati sul codice 079dff6): il segno «Umidità
partita in moto» dopo il Rimando della velocità di avvio.

Caso: ``T|UMID|s3|a6|L3.7|press|0|44.0|press|3|50.5|press|6|58.5``. Umidità partita a 38,0 s con la VMC a Velocità 3
(in moto: memoria 3 accesa all'avvio), Velocità 0 dall'App a 44,0 s memorizzata e mantenuta (memoria 3 spenta), App 3
a 50,5 s (letta dopo l'avvio) cancellata dalla copia della Velocità 0 e rimandata dal Rimando della Scelta (comando 3
a 58,0 s), App della velocità di avvio (Notturna) a 58,5 s cancellata dal comando 3 e rimandata (comando della
Notturna a 65,95 s). Alla memoria della Notturna (73,95 s) memorie, letture e Registro dei comandi sono come in
un'Umidità partita da 0 (memoria 3 cambiata dopo l'avvio, Velocità 3 letta dopo l'avvio, comando della velocità di
avvio dopo l'avvio): ``umidita_partita_in_moto`` era falso, la velocità di avvio «non cambiava nulla» (A21, solo «SE
L'UMIDITA' HA AVVIATO LA VMC DA VELOCITA' 0») e la memoria QC2 tornava alla Velocità 3 (finale 3, attesa la Notturna).
Foglio Logiche A21 «LA LOGICA UMIDITA' MEMORIZZA SUBITO LA VELOCITA' IN USO»; «SE DURANTE L'ALLERTA SI CAMBIA
VELOCITA', LA NUOVA VELOCITA' VIENE MEMORIZZATA DOPO 4 SECONDI E MANTENUTA A FINE UMIDITA'».

Il caso di controllo con le stesse memorie e lo stesso Registro dei comandi a 73,95 s (letture di Home Assistant diverse
all'avvio): ``X|UMID|s0|a6|L3.7|press|1|44.0|press|0|52.0|card_u|6|58.5``, Umidità partita da 0, finale 0 (giusto sul
codice di prima e dopo). Il dato che mancava è quello dell'avvio: correzione con un aiutante nuovo,
``input_text.vmc_master_avvio_umidita_in_moto`` (ora dell'avvio dell'Umidità partita in moto, 0 se partita da 0), scritto
all'avvio dell'Umidità e letto da ``umidita_partita_in_moto`` e dal TIMING degli 8 trigger delle memorie.

Modelli resi da Home Assistant e dal codice tradotto della modalità nativa. Le prove «rilievo» falliscono sul codice
079dff6 e passano dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

import time
from typing import Any

import pytest
from homeassistant.core import HomeAssistant

from tests.test_b35_allerte import _automazione
from tests.test_t2_r1_partita_in_moto import _gruppo_d, _segno, _velocita_di_avvio
from tests.test_v10312_rimando import _imposta, _rendi
from tests.test_v10315_umidita_in_moto_black_out import SOGLIA

SEGNO = "input_text.vmc_master_avvio_umidita_in_moto"
SCELTA = "input_text.vmc_master_ultima_scelta_utente"
LETTA = "sensor.vmc_master_status_ventola_lettura_codice_interpretato"
# gruppo D di T2 con il Rimando della velocità di avvio (comando della Velocità 3 24 s dopo l'avvio): il caso del
# Registro dei comandi che T2 non separava («il dato non separa i due casi»)
COMANDI_CON_RIMANDO = {"v0": 10.0, "v2": 18.0, "v3": 24.0}


def _t0(hass: HomeAssistant) -> float:
    return hass.states.get(SOGLIA).last_changed.timestamp()


def _scrittura_all_avvio() -> dict[str, Any]:
    """Il passo dell'avvio dell'Umidità che scrive l'aiutante nuovo."""
    trovati = []

    def visita(nodo: Any) -> None:
        if isinstance(nodo, dict):
            if nodo.get("action") == "input_text.set_value" and (nodo.get("target") or {}).get("entity_id") == SEGNO:
                trovati.append(nodo)
            for v in nodo.values():
                visita(v)
        elif isinstance(nodo, list):
            for v in nodo:
                visita(v)

    visita(_automazione()["actions"])
    assert len(trovati) == 1
    return trovati[0]


# ------------------------------------------------------------------------- il segno nelle memorie e alla fine
async def test_rilievo_in_moto_dopo_il_rimando_della_velocita_di_avvio(hass: HomeAssistant) -> None:
    """Con l'ora dell'avvio in moto annotata all'avvio: in moto, «cambiata» (079dff6: falso, «nulla»)."""
    _gruppo_d(hass, COMANDI_CON_RIMANDO)
    _imposta(hass, SEGNO, str(_t0(hass)))
    assert _segno(hass) is True
    assert _velocita_di_avvio(hass) == "cambiata"


async def test_rilievo_alla_fine_dell_umidita(hass: HomeAssistant) -> None:
    """Lo stesso alla fine dell'Umidità: in moto (079dff6: falso)."""
    _gruppo_d(hass, COMANDI_CON_RIMANDO)
    _imposta(hass, SEGNO, str(_t0(hass)))
    assert _segno(hass, "spia_umidita_off") is True


@pytest.mark.parametrize(("nome", "valore"), [
    ("Umidità partita da 0", "0"),
    ("aiutante vuoto (avvio di Home Assistant)", ""),
    ("ora dell'avvio di un'Umidità di prima", "ALTRA"),
])
async def test_controllo_senza_il_segno_dell_avvio(hass: HomeAssistant, nome: str, valore: str) -> None:
    """Senza l'ora dell'avvio dell'Umidità in corso il Rimando della velocità di avvio non separa i due casi: falso,
    «nulla» come prima."""
    _gruppo_d(hass, COMANDI_CON_RIMANDO)
    _imposta(hass, SEGNO, str(_t0(hass) - 500) if valore == "ALTRA" else valore)
    assert _segno(hass) is False, nome
    assert _velocita_di_avvio(hass) == "nulla", nome


async def test_controllo_partita_da_0_con_il_comando_dell_avvio(hass: HomeAssistant) -> None:
    """Umidità partita da 0 (comando della velocità di avvio all'avvio, aiutante a 0): falso, «nulla» come prima."""
    _gruppo_d(hass, {"v3": 0.0, "v0": 10.0, "v2": 18.0})
    _imposta(hass, SEGNO, "0")
    assert _segno(hass) is False
    assert _velocita_di_avvio(hass) == "nulla"


async def test_controllo_in_moto_senza_comando_della_velocita_di_avvio(hass: HomeAssistant) -> None:
    """Il caso di T2 (nessun comando della velocità di avvio): in moto con e senza l'aiutante, come prima."""
    for valore in ("", "AVVIO"):
        _gruppo_d(hass, {"v0": 10.0, "v2": 18.0})
        _imposta(hass, SEGNO, str(_t0(hass)) if valore else valore)
        assert _segno(hass) is True


# ------------------------------------------------------------------------------- la scrittura all'avvio
@pytest.mark.parametrize(("letta", "in_moto"), [
    ("Velocità 3", True), ("Notturna", True), ("Free Cooling", True), ("Iperventilazione", True),
    ("Velocità 0", False), ("Non disponibile", False),
])
async def test_rilievo_ora_dell_avvio_scritta_all_avvio(hass: HomeAssistant, letta: str, in_moto: bool) -> None:
    """All'avvio dell'Umidità (subito dopo la Spia Umidità accesa) l'aiutante prende l'ora dell'avvio con la VMC letta a
    una velocità diversa da 0, 0 altrimenti (079dff6: il passo non c'era)."""
    passo = _scrittura_all_avvio()
    t0 = time.time() - 1
    hass.states.async_set(SOGLIA, "on", timestamp=t0)
    _imposta(hass, LETTA, letta)
    valore = float(_rendi(hass, passo["data"]["value"], {"qc5_lettura_dell_evento": ""}).strip())
    assert valore == (pytest.approx(t0, abs=0.01) if in_moto else 0)


async def test_rilievo_ora_dell_avvio_con_la_lettura_dell_evento(hass: HomeAssistant) -> None:
    """Con la lettura dell'evento (punto QC5) vale quella, come per le memorie dell'avvio qui sotto."""
    passo = _scrittura_all_avvio()
    t0 = time.time() - 1
    hass.states.async_set(SOGLIA, "on", timestamp=t0)
    _imposta(hass, LETTA, "Velocità 2")
    assert float(_rendi(hass, passo["data"]["value"], {"qc5_lettura_dell_evento": "Velocità 0"}).strip()) == 0


# --------------------------------------------------------------- il TIMING degli 8 trigger delle memorie
def _timing(trigger_id: str) -> str:
    (t,) = [t for t in _automazione()["triggers"] if t.get("id") == trigger_id]
    return t["for"]["seconds"]


async def test_rilievo_timing_della_memoria_della_velocita_di_avvio(hass: HomeAssistant) -> None:
    """Memoria della velocità di avvio (Velocità 3) letta dopo un'altra scelta non ancora memorizzata (App 1 tre secondi
    fa): con l'Umidità partita in moto il TIMING resta intero, 4 secondi (079dff6: contato dalla scelta di prima, come
    con l'Umidità partita da 0, punto QC2)."""
    _gruppo_d(hass, COMANDI_CON_RIMANDO)
    t0 = _t0(hass)
    _imposta(hass, SCELTA, f"00001|{t0 + 27.0}|lettura")
    _imposta(hass, SEGNO, str(t0))
    assert float(_rendi(hass, _timing("umidita_velocita_3"), {}).strip()) == 4


async def test_controllo_timing_senza_il_segno(hass: HomeAssistant) -> None:
    """Lo stesso senza l'ora dell'avvio in moto: il TIMING si conta dalla scelta di prima, come prima."""
    _gruppo_d(hass, COMANDI_CON_RIMANDO)
    t0 = _t0(hass)
    _imposta(hass, SCELTA, f"00001|{t0 + 27.0}|lettura")
    _imposta(hass, SEGNO, "0")
    assert float(_rendi(hass, _timing("umidita_velocita_3"), {}).strip()) < 4


async def test_rilievo_gli_8_trigger_leggono_l_aiutante() -> None:
    """Lo stesso testo negli 8 trigger delle memorie dell'Umidità, con l'aiutante nuovo (079dff6: senza)."""
    ids = ["umidita_velocita_0", "umidita_velocita_1", "umidita_velocita_2", "umidita_velocita_3", "umidita_velocita_4",
           "umidita_velocita_iperventilazione", "umidita_velocita_notturna", "umidita_velocita_free_cooling"]
    testi = {_timing(i) for i in ids}
    assert len(testi) == 1 and SEGNO in testi.pop()
