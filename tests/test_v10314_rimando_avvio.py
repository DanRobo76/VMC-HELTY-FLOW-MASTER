"""10.3.14 (correzioni R2, dopo l'audit 1:1 della 10.3.13 pubblicata): Rimando della Scelta e velocità di avvio
dell'Umidità partita da Velocità 0.

R2-U (6 scenari XAT di C1, per esempio XAT|663; prova ``f1-scratch/prove/prova_f1_registro_rimando_umidita.py``):
Umidità partita da Velocità 0; l'utente sceglie una velocità Y durante l'Umidità, l'Umidità la memorizza (4 s) e la manda
(comando dell'automazione); nell'attesa della fine (umidità già rientrata) l'utente sceglie dall'App o dal telecomando
della VMC la velocità di avvio mentre il comando Y è ancora in viaggio. A fine Umidità il ripristino manda Y (Foglio A21
«LA STESSA VELOCITA' DI AVVIO NON CAMBIA NULLA»), ma il Rimando della Scelta, partito dalla lettura della velocità di
avvio, la rimandava dopo il ripristino: la VMC finiva alla velocità di avvio. La condizione del Rimando «velocità
dell'allerta scelta nell'attesa della fine allerta -> niente da rimandare» valeva solo per la Velocità 1 del Δ Temp. e la
Velocità 0 del Lim. Δ PdR. Dalla 10.3.14 vale anche per la velocità di avvio dell'Umidità partita da Velocità 0 (Spia
Velocità 0 accesa, o spenta dalla memoria di una velocità scelta durante l'Umidità con la Velocità 0 mai mantenuta: la
stessa regola del ripristino di fine Umidità), scelta nell'attesa della fine; con [Set Velocità Umidità di Avvio] su Free
Cool./Heat. la Velocità 1 o Free Cooling.

La condizione è resa da Home Assistant e dal motore nativo (``_rendi``: stesso risultato). Sulla 101feae (codice unito
prima di R2, con questo file copiato nella sua cartella tests) falliscono le prove con «rilievo» nel nome e passano
quelle con «regola» (la condizione di prima rimanda sempre la velocità di avvio).
"""

from __future__ import annotations

import time

import pytest
from homeassistant.core import HomeAssistant

from tests.test_v10312_rimando import _rendi, _rimando
from tests.test_v10314_rimando_registro import _cerca

SPIA_UMIDITA = "input_boolean.vmc_master_umidita_verifica_soglia_valore_spia"
SPIA_U0 = "input_boolean.vmc_master_spia_umidita_velocita_0"
MANTENUTA = "input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0"
AVVIO = "input_select.vmc_master_speed_umidita"
ALLERTA_UMIDITA = "sensor.vmc_master_alert_monitoraggio_umidita"
DELTA = "sensor.vmc_master_delta_temp_verifica_soglia"
CONFRONTO_PDR = "sensor.vmc_master_punto_di_rugiada_verifica_confronto"
# lo stesso aiutante nella modalità nativa (il codice tradotto legge quello)
NATIVE = {SPIA_UMIDITA: "binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia",
          SPIA_U0: "binary_sensor.vmc_master_spia_umidita_velocita_0",
          AVVIO: "select.vmc_master_speed_umidita"}


def _condizione() -> str:
    """La condizione «velocità dell'allerta scelta nell'attesa della fine allerta -> niente da rimandare» del Rimando."""
    trovato = _cerca(_rimando(), lambda d: "allerta_scelta == 'delta' and codice == '00001'"
                     in str(d.get("value_template", "")) and d.get("condition") == "template")
    assert trovato is not None
    return str(trovato["value_template"])


def _imposta(hass: HomeAssistant, entity_id: str, stato: str, ora: float) -> None:
    """Stato con l'ora dell'ultimo cambio (last_changed), anche nell'aiutante della modalità nativa."""
    hass.states.async_set(entity_id, stato, timestamp=ora)
    if entity_id in NATIVE:
        hass.states.async_set(NATIVE[entity_id], stato, timestamp=ora)


def _rimanda(hass: HomeAssistant, *, avvio: str = "Velocità 1", codice: str = "00001", spia: str = "on",
             allerta: str = "Nessuna Allerta", u0: tuple[str, float] = ("off", -60), mantenuta: float = -1000,
             rientrata: float = -20, scelta: float = -2, allerta_scelta: str = "") -> bool:
    """Umidità iniziata 100 s fa, umidità rientrata ``rientrata`` s fa (sensore non più in «Allerta»); Spia Velocità 0
    ``u0`` (stato, ora del cambio: -60 = spenta 60 s fa dalla memoria di una velocità scelta durante l'Umidità), Velocità
    0 mantenuta cambiata ``mantenuta`` s fa; scelta ``codice`` fatta ``scelta`` s fa. Vero = la condizione lascia
    continuare il Rimando (la scelta si rimanda)."""
    adesso = time.time()
    _imposta(hass, SPIA_UMIDITA, spia, adesso - 100)
    _imposta(hass, ALLERTA_UMIDITA, allerta, adesso + rientrata)
    _imposta(hass, SPIA_U0, u0[0], adesso + u0[1])
    _imposta(hass, MANTENUTA, "off", adesso + mantenuta)
    _imposta(hass, AVVIO, avvio, adesso - 1000)
    _imposta(hass, DELTA, "No", adesso - 1000)
    _imposta(hass, CONFRONTO_PDR, "Se ne consiglia l'impiego", adesso - 1000)
    variabili = {"allerta_scelta": allerta_scelta, "codice": codice, "indice": int(codice),
                 "ts_scelta": round(adesso + scelta, 1)}
    return _rendi(hass, _condizione(), variabili).strip().lower() == "true"


@pytest.mark.parametrize(("avvio", "codice", "u0"), [
    ("Velocità 1", "00001", ("off", -60)),        # XAT|663: Notturna memorizzata, poi la velocità di avvio
    ("Notturna", "00006", ("off", -30)),          # XAT|4234: Velocità 1 memorizzata, poi la Notturna di avvio
    ("Velocità 3", "00003", ("on", -100)),        # partita da 0, nessuna velocità memorizzata (Spia Velocità 0 accesa)
    ("Free Cool./Heat.", "00001", ("off", -60)),  # Free Cool./Heat. con allerte Free: Velocità 1 [Nota 3]
    ("Free Cool./Heat.", "00007", ("off", -60)),
])
async def test_rilievo_r2u_velocita_di_avvio_nell_attesa_della_fine_non_si_rimanda(
        hass: HomeAssistant, avvio: str, codice: str, u0: tuple[str, float]) -> None:
    """R2-U: la velocità di avvio dell'Umidità partita da Velocità 0, scelta nell'attesa della fine, non cambia nulla
    (Foglio A21): il Rimando non la rimanda (sulla 101feae la rimandava dopo il ripristino di fine Umidità)."""
    assert _rimanda(hass, avvio=avvio, codice=codice, u0=u0) is False


@pytest.mark.parametrize(("nome", "argomenti"), [
    ("un'altra velocità", {"codice": "00004"}),
    ("Velocità 0", {"codice": "00000"}),
    ("umidità ancora fuori soglia", {"allerta": "Allerta"}),
    ("scelta fatta prima del rientro", {"scelta": -25}),
    ("Spia Umidità spenta", {"spia": "off"}),
    ("Umidità partita da un'altra velocità", {"u0": ("off", -1000)}),
    ("Velocità 0 mantenuta durante l'Umidità", {"mantenuta": -50}),
    ("Velocità 1 con avvio Velocità 2", {"avvio": "Velocità 2"}),
])
async def test_regola_r2u_le_altre_scelte_si_rimandano_come_prima(hass: HomeAssistant, nome: str,
                                                                  argomenti: dict) -> None:
    """Fuori da quel caso la condizione non cambia: la scelta si rimanda come prima."""
    assert _rimanda(hass, **argomenti) is True, nome


@pytest.mark.parametrize(("allerta_scelta", "codice"), [("delta", "00001"), ("pdr", "00000")])
async def test_regola_r2u_delta_e_pdr_come_prima(hass: HomeAssistant, allerta_scelta: str, codice: str) -> None:
    """La Velocità 1 del Δ Temp. e la Velocità 0 del Lim. Δ PdR scelte nell'attesa della fine: niente da rimandare,
    come prima (anche senza Umidità)."""
    assert _rimanda(hass, spia="off", allerta_scelta=allerta_scelta, codice=codice) is False

