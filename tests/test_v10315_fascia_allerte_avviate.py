"""10.3.15 giro 7 (g7-e, Classe E del controllo completo, Calendario): lo script di una Fascia, dopo l'attesa di 5 s,
guarda le allerte AVVIATE (allo scadere del loro TIMING), non i sensori oltre soglia.

1. Difetto (148 casi esatti della Classe E, es. ``E|PDR|ON|SI|s2|f3|L0.5|127.7``): con il Punto di Rugiada sfavorevole da
   prima della Fascia e il comando d'avvio del Lim. Δ PdR (TIMING 16 s, Foglio F7) 0,1-3,7 s DOPO il comando d'entrata,
   la 10.3.15 fino a 529411f sceglieva con il sensore del confronto del Punto di Rugiada e mandava la Velocità 0 invece
   della velocità della Fascia. Ora i rami «CASO PDR ON/OFF» degli script delle due Fasce leggono ``pdr_avviata``
   (memoria del PdR accesa, oppure Punto di Rugiada sfavorevole con l'interruttore acceso da almeno 16 s, 12 s con gli
   Inquinanti in corso): all'entrata la velocità della Fascia, poi lo 0 del PdR al suo avvio.
2. Gemella, Inquinanti: i rami «INQUINANTI ON/OFF» leggono ``inquinanti_avviati`` (CO₂ o VOC oltre soglia con l'allerta
   in corso, oppure da almeno 8 s, Foglio E7): con la Fascia a Velocità 0 e CO₂ oltre soglia da 2 s l'entrata manda la
   Velocità 0 (la Velocità 1 la manda l'allerta Inquinanti al suo avvio), non subito la Velocità 1.
3. QE7 = A (proposta del giro 6): Congelamento (TIMING 0 s) o Δ Temp. (TIMING 4 s) partiti durante l'attesa di 5 s dello
   script (allerta non ancora gestita dall'Automazione, che aspetta la fine dello script): nessun comando, Spia Comando
   non eseguito del Calendario ON (l'entrata aspetta la fine dell'allerta, Foglio A25 N.B.; alla fine dell'allerta la
   Fascia riparte con la sua velocità). Fino a 529411f il comando della Fascia arrivava alla VMC durante l'allerta (492
   casi esatti della finestra ``giro_qe7`` del giro 6, es. ``E|CONG|ON|SI|s2|f1|L0.5|122.5``).

Prove con i passi veri degli script resi da Home Assistant (piccolo esecutore di test_b35_calendario, l'attesa di 5 s non
si fa: gli stati sono quelli allo scadere). Le prove «nuovo» falliscono su 529411f; i controlli («come_prima») passano su
tutte e due.
"""

from __future__ import annotations

import time

import pytest

import tests.test_b35_calendario as calendario
from tests.test_b35_calendario import DELTA, GELO, LETTURA, SPIA_CNE, _esegui, _nuovo_esito, _pacchetto, _stato_base

PDR = "sensor.vmc_master_punto_di_rugiada_verifica_confronto"
INT_PDR = "input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr"
CO2 = "sensor.vmc_master_alert_monitoraggio_co2"
SENS_GELO = "sensor.vmc_master_congelamento_verifica_soglia"
SENS_DELTA = "sensor.vmc_master_delta_temp_verifica_soglia"
SFAVOREVOLE = "Se ne sconsiglia l'impiego"


class _Logico(str):
    """Esito «True»/«False» di un template: come una variabile di Home Assistant (resa con il suo tipo, un booleano)."""

    def __bool__(self) -> bool:
        return self != "False"


@pytest.fixture(autouse=True)
def _variabili_con_il_tipo(monkeypatch):
    """Il piccolo esecutore rende le variabili come testo; Home Assistant le rende con il loro tipo: «not pdr_avviata»
    con pdr_avviata = False deve essere vero."""
    originale = calendario._render

    def render(hass, modello, variabili=None):
        reso = originale(hass, modello, variabili)
        return _Logico(reso) if reso in ("True", "False") else reso

    monkeypatch.setattr(calendario, "_render", render)


def _fascia(hass, n: int, velocita: str, **stati: tuple[str, float]) -> dict:
    """Esegue lo script della Fascia n (1 o 2) con la Fascia a ``velocita``, VMC a Velocità 2; ``stati``: entità ->
    (stato, da quanti secondi)."""
    _stato_base(hass)
    ora = time.time()
    hass.states.async_set(LETTURA, "Velocità 2", timestamp=ora - 600)
    hass.states.async_set(INT_PDR, "on", timestamp=ora - 600)
    hass.states.async_set(PDR, "Si consiglia l'impiego", timestamp=ora - 600)
    hass.states.async_set(SENS_GELO, "No", timestamp=ora - 600)
    hass.states.async_set(SENS_DELTA, "No", timestamp=ora - 600)
    hass.states.async_set(f"sensor.vmc_master_speed_{n}_fascia_calendario", velocita, timestamp=ora - 600)
    for entita, (stato, fa) in stati.items():
        hass.states.async_set(entita.replace("__", "."), "prima", timestamp=ora - fa - 1)  # cambio vero (last_changed)
        hass.states.async_set(entita.replace("__", "."), stato, timestamp=ora - fa)
    esito = _nuovo_esito()
    _esegui(hass, _pacchetto()["script"][f"vmc_master_calendario_fascia_{n}_on"]["sequence"], {}, esito)
    return esito


# ------------------------------------------------------------------------------------------------ 1. Lim. Δ PdR
@pytest.mark.parametrize("n", [1, 2])
async def test_nuovo_pdr_non_ancora_avviato_velocita_della_fascia(hass, n) -> None:
    """Punto di Rugiada sfavorevole da 2 s (TIMING 16 s non ancora scaduto): la velocità della Fascia."""
    esito = _fascia(hass, n, "Velocità 3", **{PDR.replace(".", "__"): (SFAVOREVOLE, 2)})
    assert esito["comandi"] == ["velocita_3"]
    assert hass.states.get("input_boolean.vmc_master_spia_velocita_3_un_solo_avvio").state == "off"


@pytest.mark.parametrize("n", [1, 2])
async def test_nuovo_interruttore_pdr_acceso_da_poco_velocita_della_fascia(hass, n) -> None:
    """Punto di Rugiada sfavorevole da 10 minuti ma interruttore del PdR acceso da 3 s: l'allerta non è ancora partita."""
    esito = _fascia(hass, n, "Velocità 3", **{PDR.replace(".", "__"): (SFAVOREVOLE, 600),
                                               INT_PDR.replace(".", "__"): ("on", 3)})
    assert esito["comandi"] == ["velocita_3"]


@pytest.mark.parametrize("n", [1, 2])
@pytest.mark.parametrize(("da", "memoria"), [(30, None), (16.5, None), (2, "input_boolean.vmc_master_spia_velocita_2_un_solo_avvio")])
async def test_come_prima_pdr_avviato_velocita_0(hass, n, da, memoria) -> None:
    """Lim. Δ PdR avviato (TIMING scaduto, o memoria del PdR già accesa): Velocità 0 e memoria della Fascia."""
    stati = {PDR.replace(".", "__"): (SFAVOREVOLE, da)}
    if memoria:
        stati[memoria.replace(".", "__")] = ("on", da)
    esito = _fascia(hass, n, "Velocità 3", **stati)
    assert esito["comandi"] == ["velocita_0"]
    assert hass.states.get("input_boolean.vmc_master_spia_velocita_3_un_solo_avvio").state == "on"


# ------------------------------------------------------------------------------------------------ 2. Inquinanti
@pytest.mark.parametrize("n", [1, 2])
async def test_nuovo_inquinanti_non_ancora_avviati_fascia_a_velocita_0(hass, n) -> None:
    esito = _fascia(hass, n, "Velocità 0", **{CO2.replace(".", "__"): ("Allerta", 2)})
    assert esito["comandi"] == ["velocita_0"]
    assert hass.states.get("input_boolean.vmc_master_spia_co2_o_voc").state == "off"


@pytest.mark.parametrize("n", [1, 2])
@pytest.mark.parametrize("spia", [False, True])
async def test_come_prima_inquinanti_avviati_velocita_1(hass, n, spia) -> None:
    stati = {CO2.replace(".", "__"): ("Allerta", 2 if spia else 20)}
    if spia:
        stati["input_boolean__vmc_master_spia_co2_o_voc"] = ("on", 2)
    esito = _fascia(hass, n, "Velocità 0", **stati)
    assert esito["comandi"] == ["velocita_1"]
    assert hass.states.get("input_boolean.vmc_master_spia_co2_o_voc").state == "on"


@pytest.mark.parametrize("n", [1, 2])
async def test_come_prima_inquinanti_rientrati_con_la_spia_accesa(hass, n) -> None:
    """Sensori rientrati e spia degli Inquinanti ancora accesa (attesa della fine): nessuna allerta Inquinanti."""
    esito = _fascia(hass, n, "Velocità 0", input_boolean__vmc_master_spia_co2_o_voc=("on", 30))
    assert esito["comandi"] == ["velocita_0"]


# ------------------------------------------------------------------------------------------------ 3. QE7 = A
@pytest.mark.parametrize("n", [1, 2])
@pytest.mark.parametrize(("sensore", "da"), [(SENS_GELO, 1), (SENS_GELO, 4.5), (SENS_DELTA, 4.5), (SENS_DELTA, 8)])
async def test_nuovo_qe7_allerta_partita_nell_attesa_nessun_comando(hass, n, sensore, da) -> None:
    esito = _fascia(hass, n, "Velocità 3", **{sensore.replace(".", "__"): ("Si", da)})
    assert esito["comandi"] == []
    assert hass.states.get(SPIA_CNE).state == "on"


@pytest.mark.parametrize("n", [1, 2])
async def test_come_prima_delta_non_ancora_partito(hass, n) -> None:
    """Δ Temp. oltre soglia da 2 s (TIMING 4 s non scaduto): la velocità della Fascia, poi il Δ Temp. al suo avvio."""
    esito = _fascia(hass, n, "Velocità 3", **{SENS_DELTA.replace(".", "__"): ("Si", 2)})
    assert esito["comandi"] == ["velocita_3"]
    assert hass.states.get(SPIA_CNE).state == "off"


@pytest.mark.parametrize("n", [1, 2])
@pytest.mark.parametrize("spia", [GELO, DELTA])
async def test_come_prima_allerta_gia_in_corso_nessun_comando(hass, n, spia) -> None:
    """Allerta già gestita dall'Automazione (spia accesa): nessun comando e nessuna Spia (come prima)."""
    sensore = SENS_GELO if spia == GELO else SENS_DELTA
    esito = _fascia(hass, n, "Velocità 3", **{spia.replace(".", "__"): ("on", 30), sensore.replace(".", "__"): ("Si", 30)})
    assert esito["comandi"] == []
    assert hass.states.get(SPIA_CNE).state == "off"


def test_un_solo_passo_qe7_per_script() -> None:
    """La scelta QE7 = A sta in un passo per script (alias con «[QE7 = A]»), uguale nelle due Fasce."""
    script = _pacchetto()["script"]
    passi = [[p for p in script[f"vmc_master_calendario_fascia_{n}_on"]["sequence"] if "[QE7 = A]" in p.get("alias", "")]
             for n in (1, 2)]
    assert len(passi[0]) == 1 and passi[0] == passi[1]
