"""10.3.12: scelta letta dopo letture fallite (Registro Comandi e Scelte), Letture Ravvicinate.

2. A2-R1: il Registro Comandi e Scelte non guardava i cambi della lettura che arrivano da «non disponibile»: una
   velocità scelta dall'App Air Guard o dal telecomando della VMC mentre la lettura falliva non era una scelta (e la
   sua ora non era annotata). Adesso la prima velocità letta dopo letture fallite, diversa dall'ultima letta prima,
   è una scelta, salvo la Velocità 1 (la VMC riparte da sola a Velocità 1 dopo un taglio della corrente, A23) e
   salvo le letture fallite iniziate prima della fine del riallineamento delle allerte dopo un avvio di Home
   Assistant (la prima lettura dopo l'avvio non è una scelta).
3. A2-N1: le Letture Ravvicinate (ogni secondo per 7 secondi dopo un comando dell'automazione) non partivano con la
   VMC vista OFF-Line dal controllo Ping anche con la velocità già leggibile. Adesso partono e continuano con la VMC
   ON-Line o con la velocità leggibile; i tempi non cambiano.

Ogni prova qui sotto non passa sulla 10.3.11 (15ba182) e passa con la 10.3.12, tranne quelle con «controllo» nel
nome, che passano su tutte e due. Le prove «automazione_vera» fanno girare l'automazione del package in Home
Assistant con l'orologio finto; il motore della modalità nativa esegue gli stessi modelli (il codice generato è
controllato da tests/nativa/motore/test_traduzione_fase4.py).
"""

from __future__ import annotations

import asyncio
from datetime import timedelta
from functools import lru_cache
from pathlib import Path

import pytest
from homeassistant.core import HomeAssistant, ServiceCall, State
from homeassistant.helpers.template import Template, result_as_boolean
from homeassistant.setup import async_setup_component
from homeassistant.util import dt as dt_util
from homeassistant.util import yaml as hay
from pytest_homeassistant_custom_component.common import async_fire_time_changed

from custom_components.vmc_master.nativa.motore.contesto import Contesto
from custom_components.vmc_master.nativa.motore.generato_fase4 import modelli as modelli_nativi

PKG = Path(__file__).resolve().parents[1] / "custom_components" / "vmc_master" / "package"
GREZZA = "sensor.vmc_master_status_ventola"
MEMORIZZATA = "sensor.vmc_master_status_ventola_memorizzata"
IP = "sensor.vmc_master_status_ip_interfaccia"
BLACK_OUT = "binary_sensor.vmc_master_black_out_rilevato"
SCELTA = "input_text.vmc_master_ultima_scelta_utente"
COMANDI = "input_text.vmc_master_ultimi_comandi_automazione"
LETTURE = "input_text.vmc_master_ultime_letture_velocita"
FASE = "input_number.vmc_master_fase_riallineamento_al_riavvio"
FASE_NATIVA = "sensor.vmc_master_fase_riallineamento_al_riavvio"   # la stessa fase nella modalità nativa
CHIAVI = ["0", "1", "2", "3", "4", "iperventilazione", "notturna", "freecooling"]
SERVIZI = ["vmc_master_velocita_0", "vmc_master_velocita_1", "vmc_master_velocita_2", "vmc_master_velocita_3",
           "vmc_master_velocita_4", "vmc_master_iperventilazione", "vmc_master_notturna", "vmc_master_freecooling"]


@lru_cache
def _package() -> dict:
    return hay.load_yaml(str(PKG / "vmc_master.yaml"))


def _auto(alias: str) -> dict:
    return next(a for a in _package()["automation"] if a["alias"] == alias)


def _rimando() -> dict:
    return _auto("VMC Master - Rimando della Scelta")


def _registro() -> dict:
    return _auto("VMC Master - Registro Comandi e Scelte")


def _letture_ravvicinate() -> dict:
    return _auto("VMC Master - Letture Ravvicinate")


def _ventola(codice: int) -> str:
    return f"VMGO,0000{codice},00000,00000,00000,00000,00000,00000,00000,00000,00000,00000,00000,00000,00000"


def _ora() -> float:
    return round(dt_util.utcnow().timestamp(), 1)


def _rendi(hass: HomeAssistant, testo: str, variabili: dict) -> str:
    """Il modello reso da Home Assistant e dal codice tradotto della modalità nativa (``generato_fase4``, la funzione
    con lo stesso testo): devono dare lo stesso risultato."""
    (funzione,) = [f for f in vars(modelli_nativi).values() if getattr(f, "sorgente", None) == testo]
    reso = Template(testo, hass).async_render(variabili, parse_result=False)
    assert result_as_boolean(funzione(Contesto(hass), variabili)) is result_as_boolean(reso) or (
        funzione(Contesto(hass), variabili).strip() == reso.strip())
    return reso


def _vero(hass: HomeAssistant, testo: str, variabili: dict) -> bool:
    return result_as_boolean(_rendi(hass, testo, variabili))


class _Stato:
    def __init__(self, s: str) -> None:
        self.state = s


def _comandi(**ore: float) -> str:
    return "|".join(str(ore.get(f"v{i}", 0)) for i in range(8))


async def _avanza(hass: HomeAssistant, freezer, secondi: int) -> None:
    """Avanza l'orologio finto di un secondo alla volta; dopo ogni passo lascia girare il ciclo degli eventi senza
    ``async_block_till_done``, che aspetterebbe per sempre le automazioni ferme in una pausa."""
    for passo in range(secondi + 1):
        if passo:
            freezer.tick(timedelta(seconds=1))
            async_fire_time_changed(hass)
        for _ in range(200):
            await asyncio.sleep(0)



# ------------------------------------------------------------------ 2. A2-R1: Registro Comandi e Scelte
def test_registro_guarda_anche_le_letture_dopo_letture_fallite() -> None:
    """Il trigger della lettura non scarta più i cambi da «non disponibile» o «sconosciuto» (scarta ancora quelli
    verso)."""
    (lettura,) = [t for t in _registro()["triggers"] if t["trigger"] == "state"]
    assert lettura["entity_id"] == GREZZA and lettura["id"] == "lettura"
    assert "not_from" not in lettura and lettura["not_to"] == ["unavailable", "unknown"]


def _variabili_registro(hass: HomeAssistant, trigger: dict, letture: list[float]) -> dict:
    variabili = {"trigger": trigger, "ora": _ora(), "comandi": [0.0] * 8, "scelta": ["", "0", ""],
                 "letture": letture}
    if "ultima" in _registro()["variables"]:   # sulla 10.3.11 la variabile non c'è (le prove «controllo» girano anche lì)
        variabili["ultima"] = int(_rendi(hass, _registro()["variables"]["ultima"], variabili))
    return variabili


@pytest.mark.parametrize(("prima", "letta", "letture", "annota"), [
    ("unavailable", 3, {2: 100.0}, True),          # dopo letture fallite, diversa dall'ultima letta
    ("unknown", 3, {2: 100.0}, True),
    (None, 3, {2: 100.0}, True),                   # all'avvio (nessuno stato prima)
    (None, 3, {}, True),                           # all'avvio, nessuna lettura annotata
    ("unavailable", 2, {2: 100.0, 4: 50.0}, False),  # uguale all'ultima letta: niente da annotare
    ("unavailable", 1, {2: 100.0}, True),          # anche la Velocità 1 (l'ora della lettura serve)
])
async def test_registro_ora_delle_letture_dopo_letture_fallite(hass: HomeAssistant, prima: str | None, letta: int,
                                                               letture: dict[int, float], annota: bool) -> None:
    """L'ora della lettura si annota anche per la prima velocità letta dopo letture fallite o all'avvio, se diversa
    dall'ultima velocità letta (quella con l'ora più recente)."""
    passo = _registro()["actions"][0]
    trigger = {"id": "lettura", "from_state": None if prima is None else _Stato(prima),
               "to_state": _Stato(_ventola(letta))}
    variabili = _variabili_registro(hass, trigger, [letture.get(i, 0.0) for i in range(8)])
    assert _vero(hass, passo["if"][0]["value_template"], variabili) is annota


def _condizione_scelta_dall_app() -> str:
    return _registro()["actions"][1]["choose"][2]["conditions"][0]["value_template"]


@pytest.mark.parametrize(("prima", "letta", "fase", "interruzione_dopo_fase", "comando", "tasto", "scelta"), [
    ("unavailable", 3, "0", True, None, None, True),    # App o telecomando della VMC durante le letture fallite
    ("unavailable", 0, "0", True, None, None, True),
    ("unavailable", 7, "0", True, None, None, True),
    ("unavailable", 1, "0", True, None, None, False),   # Velocità 1: ripartenza dopo un taglio della corrente (A23)
    ("unavailable", 2, "0", True, None, None, False),   # uguale all'ultima letta
    ("unknown", 3, "0", True, None, None, False),       # sconosciuto: avvio dell'entità, non una lettura fallita
    ("unavailable", 3, "2", True, None, None, False),   # riallineamento dopo l'avvio in corso
    ("unavailable", 3, "0", False, None, None, False),  # letture fallite iniziate prima della fine del riallineamento
    ("unavailable", 3, "0", True, 15, None, False),     # comando dell'automazione di Velocità 3 15 s prima
    ("unavailable", 3, "0", True, 25, None, True),      # 25 s prima: non è più il suo
    ("unavailable", 3, "0", True, None, 10, False),     # tasto Velocità 3 della finestra Telecomando 10 s prima
])
async def test_registro_scelta_dopo_letture_fallite(hass: HomeAssistant, freezer, prima: str, letta: int, fase: str,
                                                    interruzione_dopo_fase: bool, comando: int | None,
                                                    tasto: int | None, scelta: bool) -> None:
    """Prima velocità letta dopo letture fallite, diversa dall'ultima letta prima (Velocità 2): è una scelta
    dall'App Air Guard o dal telecomando della VMC, con le regole di sempre (niente comando dell'automazione o tasto
    della finestra Telecomando della stessa velocità negli ultimi 20 s), salvo la Velocità 1 e salvo le letture
    fallite iniziate prima della fine del riallineamento delle allerte dopo un avvio di Home Assistant."""
    if not interruzione_dopo_fase:
        interruzione = dt_util.utcnow()
        freezer.tick(timedelta(seconds=5))
    hass.states.async_set(FASE, fase)
    hass.states.async_set(FASE_NATIVA, fase)
    freezer.tick(timedelta(seconds=5))
    if interruzione_dopo_fase:
        interruzione = dt_util.utcnow()
    freezer.tick(timedelta(seconds=30))
    trigger = {"id": "lettura", "from_state": State(GREZZA, prima, last_changed=interruzione),
               "to_state": State(GREZZA, _ventola(letta))}
    variabili = _variabili_registro(hass, trigger, [0.0, 0.0, _ora() - 40, 0.0, 0.0, 0.0, 0.0, 0.0])
    if comando is not None:
        variabili["comandi"][letta] = variabili["ora"] - comando
    if tasto is not None:
        variabili["scelta"] = [f"0000{letta}", str(variabili["ora"] - tasto), "scheda"]
    assert _vero(hass, _condizione_scelta_dall_app(), variabili) is scelta


async def test_registro_scelta_tra_due_letture_valide_controllo(hass: HomeAssistant) -> None:
    """Controllo: tra due letture valide le regole non cambiano (scelta se nessun comando o tasto recente)."""
    hass.states.async_set(FASE, "0")
    trigger = {"id": "lettura", "from_state": State(GREZZA, _ventola(2)), "to_state": State(GREZZA, _ventola(4))}
    variabili = _variabili_registro(hass, trigger, [0.0, 0.0, _ora() - 40, 0.0, 0.0, 0.0, 0.0, 0.0])
    assert _vero(hass, _condizione_scelta_dall_app(), variabili) is True
    variabili["comandi"][4] = variabili["ora"] - 5
    assert _vero(hass, _condizione_scelta_dall_app(), variabili) is False


async def _prepara_registro(hass: HomeAssistant, freezer, fase_prima: bool = True) -> None:
    """Automazione Registro Comandi e Scelte vera; letture valide a Velocità 4 e poi a Velocità 2 (riallineamento
    finito)."""
    testi = {e.split(".", 1)[1]: {"initial": "", "max": 255} for e in (SCELTA, COMANDI, LETTURE)}
    assert await async_setup_component(hass, "input_text", {"input_text": testi})
    if fase_prima:
        hass.states.async_set(FASE, "0")
        freezer.tick(timedelta(seconds=1))
    assert await async_setup_component(hass, "automation", {"automation": [_registro()]})
    await hass.async_block_till_done()
    hass.states.async_set(GREZZA, _ventola(4))
    await hass.async_block_till_done()
    freezer.tick(timedelta(seconds=5))
    # la Velocità 2 è un comando dell'automazione (non una scelta)
    await hass.services.async_call("input_text", "set_value", {"entity_id": COMANDI, "value": _comandi(v2=_ora())},
                                   blocking=True)
    hass.states.async_set(GREZZA, _ventola(2))
    await hass.async_block_till_done()
    assert hass.states.get(LETTURE).state.split("|")[2] != "0.0"
    assert hass.states.get(SCELTA).state == ""


async def _lettura_fallita_poi(hass: HomeAssistant, freezer, codice: int) -> None:
    freezer.tick(timedelta(seconds=5))
    hass.states.async_set(GREZZA, "unavailable")
    await hass.async_block_till_done()
    freezer.tick(timedelta(seconds=30))
    hass.states.async_set(GREZZA, _ventola(codice))
    await hass.async_block_till_done()


async def test_registro_automazione_vera_scelta_durante_le_letture_fallite(hass: HomeAssistant, freezer) -> None:
    """Velocità 3 scelta dall'App mentre la lettura falliva: alla prima lettura buona è la scelta dell'utente (il
    Rimando della Scelta e l'attesa dei comandi in viaggio la conoscono) e la sua ora è annotata."""
    await _prepara_registro(hass, freezer)
    await _lettura_fallita_poi(hass, freezer, 3)
    codice, ora, origine = hass.states.get(SCELTA).state.split("|")
    assert (codice, origine) == ("00003", "lettura") and float(ora) == _ora()
    assert float(hass.states.get(LETTURE).state.split("|")[3]) == _ora()


@pytest.mark.parametrize("codice", [1, 2])
async def test_registro_automazione_vera_ripartenza_o_stessa_velocita_controllo(hass: HomeAssistant, freezer,
                                                                                codice: int) -> None:
    """Controllo: Velocità 1 dopo letture fallite (la VMC riparte da sola dopo un taglio della corrente) o la stessa
    velocità di prima: nessuna scelta."""
    await _prepara_registro(hass, freezer)
    await _lettura_fallita_poi(hass, freezer, codice)
    assert hass.states.get(SCELTA).state == ""


async def test_registro_automazione_vera_avvio_di_home_assistant_controllo(hass: HomeAssistant, freezer) -> None:
    """Controllo: lettura fallita già all'avvio (prima della fine del riallineamento delle allerte): la prima lettura
    buona non è una scelta."""
    await _prepara_registro(hass, freezer, fase_prima=False)
    freezer.tick(timedelta(seconds=5))
    hass.states.async_set(GREZZA, "unavailable")
    await hass.async_block_till_done()
    freezer.tick(timedelta(seconds=5))
    hass.states.async_set(FASE, "1")
    freezer.tick(timedelta(seconds=5))
    hass.states.async_set(FASE, "0")
    freezer.tick(timedelta(seconds=5))
    hass.states.async_set(GREZZA, _ventola(3))
    await hass.async_block_till_done()
    assert hass.states.get(SCELTA).state == ""


# ------------------------------------------------------------------ 3. A2-N1: Letture Ravvicinate
@pytest.mark.parametrize(("ping", "lettura", "utente", "parte"), [
    ("OFF-Line", _ventola(2), None, True),       # VMC tornata: velocità leggibile prima del Ping
    ("ON-Line", _ventola(2), None, True),
    ("ON-Line", "unavailable", None, True),
    ("OFF-Line", "unavailable", None, False),
    ("OFF-Line", "unknown", None, False),
    ("OFF-Line", _ventola(2), "utente", False),  # tasto della finestra Telecomando: Home Assistant lo vede subito
])
async def test_letture_ravvicinate_con_la_velocita_leggibile(hass: HomeAssistant, ping: str, lettura: str,
                                                            utente: str | None, parte: bool) -> None:
    """Le letture partono e continuano con la VMC ON-Line o con la velocità leggibile; si fermano con la VMC
    OFF-Line e la velocità non leggibile, o dopo 7 letture."""
    letture = _letture_ravvicinate()
    hass.states.async_set(IP, ping)
    hass.states.async_set(GREZZA, lettura)
    trigger = {"event": {"context": {"user_id": utente}}}
    assert _vero(hass, letture["conditions"][0]["value_template"], {"trigger": trigger}) is parte
    ciclo = letture["actions"][0]["repeat"]["while"][0]["value_template"]
    assert _vero(hass, ciclo, {"repeat": {"index": 7}}) is (utente is not None or parte)
    assert _vero(hass, ciclo, {"repeat": {"index": 8}}) is False


async def test_letture_ravvicinate_automazione_vera_vmc_vista_off_line(hass: HomeAssistant, freezer) -> None:
    """Comando dell'automazione con la VMC vista OFF-Line dal Ping ma la velocità già leggibile: 7 letture, una al
    secondo (prima nessuna)."""
    lette: list[float] = []

    async def comando(chiamata: ServiceCall) -> None:
        return

    async def lettura(chiamata: ServiceCall) -> None:
        lette.append(dt_util.utcnow().timestamp())

    for servizio in SERVIZI:
        hass.services.async_register("shell_command", servizio, comando)
    hass.services.async_register("homeassistant", "update_entity", lettura)
    hass.states.async_set(IP, "OFF-Line")
    hass.states.async_set(GREZZA, _ventola(2))
    assert await async_setup_component(hass, "automation", {"automation": [_letture_ravvicinate()]})
    await hass.async_block_till_done()
    inizio = dt_util.utcnow().timestamp()
    await hass.services.async_call("shell_command", "vmc_master_velocita_3", {}, blocking=True)
    await _avanza(hass, freezer, 10)
    assert [round(t - inizio) for t in lette] == [1, 2, 3, 4, 5, 6, 7]


# ------------------------------------------------------------------ testi
def test_descrizioni_aggiornate() -> None:
    """Le descrizioni delle automazioni dicono il comportamento nuovo."""
    assert "la prima velocità letta dopo letture fallite" in _registro()["description"]
    assert "salvo la Velocità 1" in _registro()["description"]
    assert "con la sua velocità leggibile" in _letture_ravvicinate()["description"]
