"""10.3.13: Rimando della Scelta e ripristino di fine allerta mandati nello stesso istante (audit della 10.3.12
pubblicata, osservazione B1-X1).

Una velocità scelta dal telecomando della VMC (o dall'App) mentre il comando di un'allerta che impone la velocità è in
viaggio viene cancellata da quel comando; se l'allerta finisce prima di memorizzarla, il Rimando della Scelta la
rimanda quando il comando è arrivato (Foglio Logiche A27 N.B. «UNA VELOCITA' SCELTA MENTRE UN COMANDO DELL'AUTOMAZIONE
E' ANCORA IN VIAGGIO VERSO LA VMC NON VIENE CANCELLATA: QUANDO IL COMANDO E' ARRIVATO LA SCELTA VIENE RIMANDATA», D6 e
F6 «SE L'ALLERTA FINISCE PRIMA CHE SIA MEMORIZZATA, RESTA LA VELOCITA' SCELTA»). Il Rimando e il ripristino di fine
allerta guardano i comandi dell'altro negli Ultimi Comandi dell'Automazione, che scrive una terza automazione (il
Registro Comandi e Scelte) dopo l'invio: se il ripristino parte nello stesso istante in cui il Rimando manda la scelta
(scenario RFA|3599 con la fine del Δ Temp. 4,00 s esatti dopo il comando dell'allerta), nessuno dei due vede il comando
dell'altro, il ripristino arriva dopo e la scelta era persa (la VMC restava alla velocità memorizzata dall'allerta).

Ora il Rimando, 1 secondo dopo il primo rimando, guarda i comandi dell'automazione con un'altra velocità annotati dopo
la sua decisione e fino a 1 secondo dopo il primo rimando (con un'allerta che impone la velocità memorizzata alla
scelta): sono stati mandati nello stesso istante senza vederlo. Aspetta il loro arrivo (8 secondi dall'ultimo invio:
il ciclo di conferma del ripristino può ripeterlo) e, se la VMC è alla loro velocità, rimanda di nuovo la scelta, come
quando il ripristino parte prima della sua decisione. Le ripetizioni di quei comandi non fermano più il ciclo dei
rimandi. Vale nei due ordini dello stesso istante (ripristino dopo il rimando, o dopo la decisione e prima del
rimando).

Le prove «automazione_vera» fanno girare il Rimando del package in Home Assistant con l'orologio finto, una VMC finta
lenta (esegue i comandi in ordine 5,36 s dopo l'invio) e il Registro finto (annota l'ora di ogni comando all'invio); il
motore della modalità nativa esegue gli stessi modelli (stessi risultati, controllati qui con ``_rendi``).
Sulla 796ed3b falliscono le due prove della corsa (VMC finale alla velocità del ripristino) e le prove dei modelli
(non esistono); passano i due controlli.
"""

from __future__ import annotations

import asyncio
from datetime import timedelta
from typing import Any

import pytest
from homeassistant.core import HomeAssistant, ServiceCall, callback
from homeassistant.helpers.event import async_call_later
from homeassistant.setup import async_setup_component
from pytest_homeassistant_custom_component.common import async_fire_time_changed

from tests.test_v10312_rimando import (
    COMANDI,
    GREZZA,
    MEMORIE,
    MEMORIZZATA,
    SCELTA,
    SERVIZI,
    _allerta_in_corso,
    _avanza,
    _comandi,
    _imposta,
    _ora,
    _rendi,
    _rimando,
    _ventola,
)
from tests.test_v10314_ripetizione_cadenza import registra_comando

LATENZA = 5.36
SCELTA_UTENTE = 5          # Iperventilazione dal telecomando della VMC
RIPRISTINO = 7             # velocità memorizzata dal Δ Temp. (Free Cool./Heat.), ripristinata a fine allerta


def _ciclo_dei_rimandi() -> dict:
    (ciclo,) = [p for p in _rimando()["actions"] if str(p.get("alias", "")).startswith("Rimanda la scelta")]
    return ciclo["repeat"]


def _passo(alias_inizio: str) -> dict:
    (passo,) = [p for p in _ciclo_dei_rimandi()["sequence"] if str(p.get("alias", "")).startswith(alias_inizio)]
    return passo


def _rilevazione() -> str:
    return _passo("Comandi dell'automazione con un'altra velocità")["variables"]["contemporanei"]


def _fine_attesa() -> str:
    (attesa,) = _passo("Ripristino di fine allerta mandato nello stesso istante")["then"]
    return attesa["repeat"]["until"][0]["value_template"]


def _fine_ciclo() -> str:
    return _ciclo_dei_rimandi()["until"][0]["value_template"]


async def _corsa(hass: HomeAssistant, freezer, ordine: str, memoria: bool = True) -> list[int]:
    """Δ Temp. con la velocità 7 memorizzata (``memoria``), finito; il suo comando a Velocità 1 è stato mandato 3 s
    prima della scelta della Velocità 5 dal telecomando della VMC e l'ha cancellata. Il Rimando decide 5 s dopo la
    scelta (8 s dal comando). ``ordine``: «dopo» = il ripristino della 7 parte nello stesso istante, dopo il rimando;
    «prima» = dopo la decisione del Rimando e prima del suo invio (alla rilettura); «nessuno» = nessun ripristino (o
    un ripristino che ha visto il rimando e lascia la scelta). Il ciclo di conferma del ripristino lo ripete 4 s dopo
    (la VMC lenta non l'ha ancora eseguito), mezzo secondo dopo la ripetizione del rimando (ordine fisso). Restituisce i
    comandi mandati."""
    # Unione 10.3.14 (giro del Rimando nella forma 2 di C2-N5, 4,05 s dall'invio): l'orologio parte a un secondo
    # intero, così il Rimando decide sempre 5 s dopo la scelta (con l'ora vera i decimi arrotondati lo spostavano a
    # volte al secondo dopo e la ripetizione del rimando, a 4,05 s, cadeva dopo la ripetizione del ripristino)
    freezer.move_to("2026-12-15 10:00:00+00:00")
    inviati: list[int] = []
    coda: list[int] = []
    resta = {"ripristino": ordine in ("dopo", "prima")}

    # @callback: nel ciclo all'istante del timer (una funzione normale girerebbe in un thread
    # dell'esecutore, che scriverebbe gli stati fuori dal ciclo e in un ordine qualsiasi)
    @callback
    def esegui(_ora_vmc: Any) -> None:     # la VMC esegue i comandi nell'ordine in cui arrivano
        v = coda.pop(0)
        hass.states.async_set(GREZZA, _ventola(v))
        hass.states.async_set(MEMORIZZATA, _ventola(v))

    def manda(v: int) -> None:            # comando dell'automazione: il Registro ne annota l'ora, la VMC lo esegue dopo
        inviati.append(v)
        ore = hass.states.get(COMANDI).state.split("|")
        ore[v] = str(_ora())
        hass.states.async_set(COMANDI, "|".join(ore))
        coda.append(v)
        async_call_later(hass, LATENZA, esegui)

    def ripristino() -> None:
        if resta.pop("ripristino", False):
            _imposta(hass, MEMORIE["delta"].format("freecooling"), "off")
            manda(RIPRISTINO)

    async def comando(chiamata: ServiceCall) -> None:
        manda(SERVIZI.index(chiamata.service))
        if ordine == "dopo":
            ripristino()

    async def lettura(chiamata: ServiceCall) -> None:
        if ordine == "prima":
            ripristino()

    for servizio in SERVIZI:
        registra_comando(hass, servizio, comando)  # 10.3.14 (C2-N5): risponde come lo shell_command
    hass.services.async_register("homeassistant", "update_entity", lettura)
    testi = {e.split(".", 1)[1]: {"initial": "", "max": 255} for e in (SCELTA, COMANDI)}
    assert await async_setup_component(hass, "input_text", {"input_text": testi})
    _allerta_in_corso(hass, None, 1)                       # Δ Temp. finito, VMC a Velocità 1
    if memoria:
        _imposta(hass, MEMORIE["delta"].format("freecooling"), "on")
    assert await async_setup_component(hass, "automation", {"automation": [_rimando()]})
    await hass.async_block_till_done()
    await hass.services.async_call("input_text", "set_value",
                                   {"entity_id": COMANDI, "value": _comandi(v1=round(_ora() - 3, 1))}, blocking=True)
    await hass.services.async_call("input_text", "set_value",
                                   {"entity_id": SCELTA, "value": f"0000{SCELTA_UTENTE}|{_ora()}|lettura"},
                                   blocking=True)
    await _avanza(hass, freezer, 9)                        # rimando a +5 s, sua ripetizione a +9 s
    freezer.tick(timedelta(milliseconds=500))              # mezzo secondo dopo: la ripetizione del rimando è partita
    async_fire_time_changed(hass)
    for _ in range(200):
        await asyncio.sleep(0)
    if ordine in ("dopo", "prima"):
        assert hass.states.get(GREZZA).state == _ventola(1)   # la VMC lenta non ha ancora eseguito il ripristino
        manda(RIPRISTINO)                                  # ripetizione del ciclo di conferma del ripristino
    await _avanza(hass, freezer, 40)
    return inviati


@pytest.mark.parametrize("ordine", ["dopo", "prima"])
async def test_corsa_automazione_vera_la_scelta_resta(hass: HomeAssistant, freezer, ordine: str) -> None:
    """Ripristino di fine allerta nello stesso istante del rimando, nei due ordini: arrivato il ripristino (e la sua
    ripetizione), la scelta si rimanda di nuovo e la VMC finisce alla velocità scelta [Foglio Logiche A27 N.B., D6].
    Sulla 796ed3b la ripetizione del ripristino fermava il ciclo dei rimandi (velocità nuova) o il ciclo si fermava
    alla velocità scelta letta, e il ripristino arrivato dopo la cancellava: VMC finale a 7."""
    inviati = await _corsa(hass, freezer, ordine)
    assert hass.states.get(GREZZA).state == _ventola(SCELTA_UTENTE), inviati
    assert inviati.count(RIPRISTINO) == 2
    # dopo l'arrivo del ripristino e della sua ripetizione la scelta si rimanda (l'ultimo comando mandato)
    assert inviati[-1] == SCELTA_UTENTE


async def test_corsa_senza_ripristino_controllo(hass: HomeAssistant, freezer) -> None:
    """Controllo: nessun ripristino nello stesso istante (il ripristino ha visto il rimando e lascia la scelta, Foglio
    D6): il Rimando manda la scelta finché la VMC la esegue, senza attese in più (come sulla 796ed3b)."""
    inviati = await _corsa(hass, freezer, "nessuno")
    assert inviati == [SCELTA_UTENTE, SCELTA_UTENTE]
    assert hass.states.get(GREZZA).state == _ventola(SCELTA_UTENTE)


async def test_corsa_senza_allerta_alla_scelta_controllo(hass: HomeAssistant, freezer) -> None:
    """Controllo: senza un'allerta che impone la velocità memorizzata alla scelta un comando dell'automazione mandato
    nello stesso istante non è un ripristino di fine allerta: il Rimando non lo aspetta (come sulla 796ed3b) e la sua
    ripetizione ferma il ciclo dei rimandi (velocità nuova dell'automazione)."""
    inviati = await _corsa(hass, freezer, "dopo", memoria=False)
    assert inviati == [SCELTA_UTENTE, RIPRISTINO, SCELTA_UTENTE, RIPRISTINO]


def _variabili(**altre: Any) -> dict:
    valori = {"indice": SCELTA_UTENTE, "inizio": 1000.0, "contemporanei": [], "allerta_scelta": "delta",
              "comandi_alla_decisione": ["0"] * 8, "repeat": {"index": 1, "first": True}}
    valori.update(altre)
    return valori


@pytest.mark.parametrize(("ora", "altre", "attesi"), [
    (1000.0, {}, [RIPRISTINO]),                              # stesso decimo di secondo del primo rimando
    (1001.0, {}, [RIPRISTINO]),                              # entro 1 s dal primo rimando
    (1001.1, {}, []),                                        # più di 1 s dopo: decisione nuova dell'automazione
    (1000.0, {"allerta_scelta": ""}, []),                    # nessuna allerta che impone la velocità alla scelta
    (1000.0, {"comandi_alla_decisione": ["0"] * 7 + ["1000.0"]}, []),     # già annotato alla decisione
    (1000.0, {"repeat": {"index": 2, "first": False}}, []),  # solo dopo il primo rimando
    (1000.0, {"contemporanei": [2], "repeat": {"index": 2, "first": False}}, [2]),   # resta quello trovato
])
async def test_rilevazione_dei_comandi_contemporanei(hass: HomeAssistant, ora: float, altre: dict,
                                                     attesi: list[int]) -> None:
    """La variabile ``contemporanei`` del ciclo dei rimandi, resa da Home Assistant e dal motore nativo."""
    ore = ["0"] * 8
    ore[SCELTA_UTENTE] = "1000.0"
    ore[RIPRISTINO] = str(ora)
    hass.states.async_set(COMANDI, "|".join(ore))
    assert _rendi(hass, _rilevazione(), _variabili(**altre)).strip() == str(attesi)


@pytest.mark.parametrize(("ultimo", "attesa_finita"), [(1043.0, False), (1036.1, False), (1036.0, True)])
async def test_attesa_dell_arrivo_dei_comandi_contemporanei(hass: HomeAssistant, freezer, ultimo: float,
                                                            attesa_finita: bool) -> None:
    """L'attesa finisce 8 s dopo l'ultimo invio dei comandi contemporanei (anche ripetuti), resa da Home Assistant e
    dal motore nativo."""
    freezer.move_to("1970-01-01 00:17:24+00:00")             # 1044 s
    ore = ["0"] * 8
    ore[RIPRISTINO] = str(ultimo)
    hass.states.async_set(COMANDI, "|".join(ore))
    variabili = _variabili(contemporanei=[RIPRISTINO], repeat={"index": 3, "first": False})
    assert _rendi(hass, _fine_attesa(), variabili).strip() == str(attesa_finita)


@pytest.mark.parametrize(("contemporanei", "fine"), [([RIPRISTINO], False), ([], True)])
async def test_le_ripetizioni_dei_comandi_contemporanei_non_fermano_i_rimandi(hass: HomeAssistant,
                                                                               contemporanei: list[int],
                                                                               fine: bool) -> None:
    """Fine del ciclo dei rimandi: la ripetizione del ripristino contemporaneo non è una velocità nuova; un altro
    comando dopo il primo rimando lo è ancora. Resa da Home Assistant e dal motore nativo."""
    _allerta_in_corso(hass, None, RIPRISTINO)
    ore = ["0"] * 8
    ore[RIPRISTINO] = "1004.0"
    hass.states.async_set(COMANDI, "|".join(ore))
    variabili = _variabili(contemporanei=contemporanei, codice=f"0000{SCELTA_UTENTE}")
    assert _rendi(hass, _fine_ciclo(), variabili).strip() == str(fine)


def test_descrizione_del_rimando() -> None:
    """La descrizione del Rimando della Scelta dice che il ripristino mandato nello stesso istante non cancella la
    scelta."""
    assert ("Un ripristino di fine allerta mandato nello stesso istante del rimando, senza vederlo, non cancella la "
            "scelta: arrivato il ripristino, la scelta si rimanda di nuovo.") in " ".join(_rimando()["description"].split())
