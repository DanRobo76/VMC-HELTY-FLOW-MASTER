"""10.3: il Segnale Luminoso (nativa/segnale.py).

Una lampadina smart a colori scelta dall'utente mostra lo stato della VMC con il colore e il
ritmo del LED della gif di intestazione della scheda:

- le 10 entità per VMC (nomi, icone, valori predefiniti, ripristino dopo un riavvio) e
  l'elenco delle sole lampadine a colori, che si aggiorna da solo;
- colore e ritmo delle 8 situazioni (fisso, respiro, lampeggio), «Solo Allerte», fascia
  oraria (anche oltre la mezzanotte), lampadina non disponibile o cambiata;
- la fotografia della lampadina quando il segnale parte e la lampadina com'era quando
  finisce, anche dopo un riavvio; la pausa con la lampadina spenta a mano;
- la Prova e il Profilo (pulsanti), la notifica persistente, gli agganci agli script del
  motore (Booleans Off, Profilo Inizializzazione, Pulisci Cronologia, Agg. Sensori) e
  l'esclusività della finestra con le altre finestre di Opzioni.

Il motore si prova da solo (``SegnaleLuminoso`` con le sue entità in Home Assistant e i
sensori della VMC scritti dalla prova) e dentro una VMC nativa intera (VMC finta, fuori
linea: «grigio»). Le lampadine sono stati con ``supported_color_modes`` e i servizi
``light.turn_on``/``turn_off`` sono finti: annotano la chiamata e cambiano lo stato della
lampadina con il contesto della chiamata, come una lampadina vera.
"""

from __future__ import annotations

import datetime as dt
from datetime import timedelta
from typing import Any
from unittest.mock import MagicMock

import pytest
from homeassistant.components.persistent_notification.helpers import (
    _async_get_or_create_notifications,
)
from homeassistant.const import EVENT_HOMEASSISTANT_STARTED, STATE_OFF, STATE_ON
from homeassistant.core import Context, CoreState, HomeAssistant, ServiceCall, State
from homeassistant.helpers import entity_registry as er
from homeassistant.helpers import restore_state as rs
from homeassistant.helpers.recorder import DATA_INSTANCE
from homeassistant.util import dt as dt_util
from pytest_homeassistant_custom_component.common import async_fire_time_changed

import custom_components.vmc_master  # noqa: F401  # prima delle fixture (vedi conftest)
from custom_components.vmc_master.nativa import segnale as modulo
from custom_components.vmc_master.nativa.assemblaggio import aggiungi_con_piattaforme
from custom_components.vmc_master.nativa.comandi import ScritturaComandi
from custom_components.vmc_master.nativa.segnale import (
    AGGIORNA_ELENCO,
    DA_SCEGLIERE,
    ENTITA,
    FUORI_FASCIA,
    GIALLO,
    IN_ATTESA,
    IN_PAUSA,
    NON_DISPONIBILE,
    NOTIFICA_DA_SCEGLIERE,
    NOTIFICA_NESSUNA,
    OGGETTO_FINE,
    OGGETTO_FINESTRA,
    OGGETTO_IN_CORSO,
    OGGETTO_INIZIO,
    OGGETTO_INVIO,
    OGGETTO_LAMPADINA,
    OGGETTO_LUMINOSITA,
    OGGETTO_PROFILO,
    OGGETTO_PROVA,
    OGGETTO_STATI,
    PROVA_SECONDI,
    SITUAZIONI,
    SOLO_ALLERTE,
    SPENTO,
    TUTTI_GLI_STATI,
    VERDE,
    VIOLA,
    SegnaleLuminoso,
    chiave_situazione,
    entita_della_vmc,
    entity_id,
    fotografia,
    fotografia_valida,
    in_fascia,
    luminosita_alta,
    luminosita_bassa,
    passo_prova,
    ripristino,
)
from tests.test_v101_voce_notifiche import (
    TIMER_RIMASTI,
    _avvia,
    _ricorda,
    rete_finta,  # noqa: F401  # la fixture automatica (VMC finta, nessuna rete)
)

NOME = "prova"
FINESTRA = entity_id("switch", OGGETTO_FINESTRA, NOME)
INVIO = entity_id("switch", OGGETTO_INVIO, NOME)
LAMPADINA = entity_id("select", OGGETTO_LAMPADINA, NOME)
STATI = entity_id("select", OGGETTO_STATI, NOME)
LUMINOSITA = entity_id("number", OGGETTO_LUMINOSITA, NOME)
INIZIO = entity_id("time", OGGETTO_INIZIO, NOME)
FINE = entity_id("time", OGGETTO_FINE, NOME)
IN_CORSO = entity_id("sensor", OGGETTO_IN_CORSO, NOME)
PROVA = entity_id("button", OGGETTO_PROVA, NOME)
PROFILO = entity_id("button", OGGETTO_PROFILO, NOME)
LED = f"sensor.vmc_{NOME}_stato_led_interfaccia"
VELOCITA = f"sensor.vmc_{NOME}_status_ventola_lettura_codice_interpretato_interfaccia"
IP = f"sensor.vmc_{NOME}_status_ip_interfaccia"
NOME_STATUS = f"sensor.vmc_{NOME}_nome_status"
SALOTTO = "light.salotto"
CUCINA = "light.cucina"
NOTIFICA = f"vmc_{NOME}_aggiorna_entita_lampadina_segnale_luminoso"
# com'è il salotto prima del segnale: acceso, colore hs, metà luminosità, un effetto
SALOTTO_ACCESO = {
    "color_mode": "hs",
    "hs_color": (30.0, 50.0),
    "brightness": 128,
    "effect": "notte",
    "effect_list": ["notte", "giorno"],
}
RIMETTI_SALOTTO = (
    "turn_on",
    {"entity_id": SALOTTO, "brightness": 128, "hs_color": [30.0, 50.0], "effect": "notte"},
)


# ------------------------------------------------------------------------ banco di prova
def _ora(ore: int, minuti: int = 0) -> dt.datetime:
    return dt.datetime(2026, 12, 1, ore, minuti, tzinfo=dt_util.get_default_time_zone())


@pytest.fixture
async def banco(hass: HomeAssistant):
    """Il motore di una VMC «prova» da solo, con le sue 10 entità in Home Assistant; alla
    fine si ferma (niente ritmi, prove e ascolti rimasti)."""
    creati: list[SegnaleLuminoso] = []

    async def crea(nome: str = NOME) -> SegnaleLuminoso:
        segnale = SegnaleLuminoso(hass, nome, ScritturaComandi(hass, []))
        aggiungi = await aggiungi_con_piattaforme(hass)
        for dominio, gruppo in segnale.entita().items():
            await aggiungi(dominio, gruppo)
        segnale.avvia()
        await hass.async_block_till_done()
        creati.append(segnale)
        return segnale

    yield crea
    for segnale in creati:
        segnale.ferma()
    await hass.async_block_till_done()


def _servizi_luce(hass: HomeAssistant) -> list[ServiceCall]:
    """``light.turn_on`` e ``light.turn_off`` finti: annotano la chiamata e accendono o
    spengono la lampadina con il contesto della chiamata."""
    chiamate: list[ServiceCall] = []

    async def luce(chiamata: ServiceCall) -> None:
        chiamate.append(chiamata)
        lampadina = chiamata.data["entity_id"]
        attuale = hass.states.get(lampadina)
        hass.states.async_set(
            lampadina,
            STATE_ON if chiamata.service == "turn_on" else STATE_OFF,
            dict(attuale.attributes) if attuale is not None else {},
            context=chiamata.context,
        )

    for servizio in ("turn_on", "turn_off"):
        hass.services.async_register("light", servizio, luce)
    return chiamate


def _lampadina(
    hass: HomeAssistant,
    lampadina: str = SALOTTO,
    stato: str = STATE_ON,
    modi: tuple[str, ...] = ("hs", "color_temp"),
    **attributi: Any,
) -> None:
    hass.states.async_set(lampadina, stato, {"supported_color_modes": list(modi), **attributi})


def _vmc(hass: HomeAssistant, led: str | None, velocita: str = "Velocità 1") -> None:
    """Velocità per l'interfaccia e Stato LED Interfaccia della VMC «prova» (prima la
    velocità: il LED è quello che la scheda mostra dopo)."""
    hass.states.async_set(VELOCITA, velocita)
    if led is None:
        hass.states.async_remove(LED)
    else:
        hass.states.async_set(LED, led)


def _dati(chiamate: list[ServiceCall]) -> list[tuple[str, dict[str, Any]]]:
    return [(c.service, dict(c.data)) for c in chiamate]


def _colore(
    colore: tuple[int, int, int],
    luminosita: int,
    transizione: float | None = None,
    lampadina: str = SALOTTO,
) -> tuple[str, dict[str, Any]]:
    """La chiamata del segnale: colore e luminosità (%), con la transizione del respiro."""
    dati: dict[str, Any] = {
        "entity_id": lampadina,
        "rgb_color": list(colore),
        "brightness_pct": luminosita,
    }
    if transizione is not None:
        dati["transition"] = transizione
    return "turn_on", dati


async def _servizio(
    hass: HomeAssistant, dominio: str, servizio: str, bersaglio: str, **dati: Any
) -> None:
    await hass.services.async_call(
        dominio, servizio, {"entity_id": bersaglio, **dati}, blocking=True
    )
    await hass.async_block_till_done()


async def _scegli(hass: HomeAssistant, bersaglio: str, opzione: str) -> None:
    await _servizio(hass, "select", "select_option", bersaglio, option=opzione)


async def _scegli_doppione(hass: HomeAssistant, bersaglio: str, opzione: str) -> None:
    """Come ``_scegli``. 10.3.9: se l'elenco non offre ``opzione`` perché ha qualcosa in
    comune con la lampadina scelta in un'altra VMC, la scelta arriva al motore come una
    scelta doppia di prima della 10.3.9 (ripristinata all'avvio) o come una lampadina
    aggiunta dopo a un gruppo già scelto altrove: per questi casi resta il blocco «Lampadina
    usata da un'altra VMC», che le prove delle due VMC sulla stessa lampadina controllano."""
    if opzione in hass.states.get(bersaglio).attributes["options"]:
        await _scegli(hass, bersaglio, opzione)
        return
    segnale = next(
        s
        for s in hass.data[modulo.DATI_SEGNALI]
        if entity_id("select", modulo.OGGETTO_LAMPADINA, s.nome) == bersaglio
    )
    segnale.imposta({modulo.OGGETTO_LAMPADINA: opzione})
    await hass.async_block_till_done()


async def _avanza(hass: HomeAssistant, freezer, secondi: float) -> None:
    freezer.tick(timedelta(seconds=secondi))
    async_fire_time_changed(hass)
    await hass.async_block_till_done()


def _testo(hass: HomeAssistant) -> str:
    return hass.states.get(IN_CORSO).state


async def _segnale_acceso(
    hass: HomeAssistant, banco, freezer, led: str = "bianco", velocita: str = "Velocità 1"
) -> tuple[SegnaleLuminoso, list[ServiceCall]]:
    """Alle 10:00 il salotto acceso (hs), la VMC con ``led``, il segnale acceso sul
    salotto."""
    freezer.move_to(_ora(10))
    chiamate = _servizi_luce(hass)
    _lampadina(hass, **SALOTTO_ACCESO)
    _vmc(hass, led, velocita)
    segnale = await banco()
    await _scegli(hass, LAMPADINA, SALOTTO)
    await _servizio(hass, "switch", "turn_on", INVIO)
    return segnale, chiamate


# ------------------------------------------------------------------------- le regole
@pytest.mark.parametrize(
    ("led", "velocita", "chiave"),
    [
        ("bianco", "Velocità 1", "bianco"),
        ("bianco", "Velocità 0", "bianco_ferma"),
        ("giallo", "Velocità 3", "giallo"),
        ("giallo", "Velocità 0", "giallo_ferma"),
        ("giallo lento", "Velocità 0", "giallo lento"),
        ("rosso", "Velocità 0", "rosso"),
        ("blu", "Velocità 2", "blu"),
        ("grigio", "Velocità 0", "grigio"),
        ("unavailable", "Velocità 1", "grigio"),
        (None, None, "grigio"),
    ],
)
def test_chiave_della_situazione(led, velocita, chiave) -> None:
    """Lo Stato LED Interfaccia, con «_ferma» per bianco e giallo a «Velocità 0»; uno stato
    sconosciuto vale «grigio»."""
    assert chiave_situazione(led, velocita) == chiave


def test_otto_situazioni() -> None:
    """Le 8 situazioni della specifica: le verdi non sono allerte."""
    assert len(SITUAZIONI) == 8
    assert [k for k, s in SITUAZIONI.items() if not s.allerta] == ["bianco", "bianco_ferma"]
    assert len(ENTITA) == len(entita_della_vmc("x")) == 10


@pytest.mark.parametrize(
    ("ora", "inizio", "fine", "dentro"),
    [
        ((7, 59), (8, 0), (21, 0), False),
        ((8, 0), (8, 0), (21, 0), True),
        ((20, 59), (8, 0), (21, 0), True),
        ((21, 0), (8, 0), (21, 0), False),
        ((23, 0), (22, 0), (6, 0), True),  # oltre la mezzanotte
        ((5, 59), (22, 0), (6, 0), True),
        ((6, 0), (22, 0), (6, 0), False),
        ((12, 0), (22, 0), (6, 0), False),
        ((3, 0), (9, 0), (9, 0), True),  # tutto il giorno
    ],
)
def test_fascia_oraria(ora, inizio, fine, dentro) -> None:
    """Inizio <= ora < Fine; oltre la mezzanotte con Inizio dopo Fine; Inizio uguale a Fine
    tutto il giorno."""
    assert in_fascia(dt.time(*ora), dt.time(*inizio), dt.time(*fine)) is dentro


def test_luminosita() -> None:
    """Punto alto: la Luminosità Lampadina per tutte le situazioni (10.3.1: anche il lampeggio
    della VMC OFF-Line, viola dalla 10.3.5, prima al 40 %; almeno 1); punto basso: il 10 % (almeno 1)."""
    assert not hasattr(SITUAZIONI["grigio"], "frazione")
    assert luminosita_alta(60) == 60 and luminosita_alta(5) == 5
    assert luminosita_alta(62.4) == 62 and luminosita_alta(0.2) == 1
    assert luminosita_bassa(60) == 6 and luminosita_bassa(5) == 1
    assert luminosita_bassa(100) == 10 and luminosita_bassa(2) == 1


@pytest.mark.parametrize(
    ("valore", "vero"),
    [(True, True), ("true", True), ("on", True), (1, True), (False, False), ("x", False)],
)
def test_variabile_booleana(valore, vero) -> None:
    """``mantieni_pannelli`` letto come il filtro bool dei modelli."""
    assert modulo._vero(valore) is vero


def test_fotografia_e_ripristino() -> None:
    """Spenta (o senza stato): solo spenta. Accesa: luminosità, modo, colore del modo,
    effetto se è fra i suoi; la chiamata che la rimette com'era."""
    assert fotografia(SALOTTO, None) == {"entity_id": SALOTTO, "acceso": False}
    spenta = fotografia(SALOTTO, State(SALOTTO, STATE_OFF, SALOTTO_ACCESO))
    assert ripristino(spenta) == ("turn_off", {"entity_id": SALOTTO})
    foto = fotografia(SALOTTO, State(SALOTTO, STATE_ON, SALOTTO_ACCESO))
    assert foto == {
        "entity_id": SALOTTO,
        "acceso": True,
        "brightness": 128,
        "color_mode": "hs",
        "hs_color": [30.0, 50.0],
        "effect": "notte",
    }
    assert ripristino(foto) == RIMETTI_SALOTTO
    bianca = fotografia(
        SALOTTO,
        State(
            SALOTTO,
            STATE_ON,
            {"color_mode": "color_temp", "color_temp_kelvin": 2700, "effect": "x"},
        ),
    )
    assert ripristino(bianca) == ("turn_on", {"entity_id": SALOTTO, "color_temp_kelvin": 2700})
    # modo senza il suo colore, nessun modo
    assert fotografia(SALOTTO, State(SALOTTO, STATE_ON, {"color_mode": "xy"})) == {
        "entity_id": SALOTTO,
        "acceso": True,
        "color_mode": "xy",
    }
    assert fotografia(SALOTTO, State(SALOTTO, STATE_ON)) == {
        "entity_id": SALOTTO,
        "acceso": True,
    }


@pytest.mark.parametrize(
    ("salvata", "valida"),
    [
        (
            {"entity_id": SALOTTO, "acceso": True, "brightness": 5, "altro": 1},
            {"entity_id": SALOTTO, "acceso": True, "brightness": 5},
        ),
        ({"entity_id": SALOTTO, "acceso": False}, {"entity_id": SALOTTO, "acceso": False}),
        ({"entity_id": "switch.x", "acceso": True}, None),
        ({"entity_id": SALOTTO, "acceso": "si"}, None),
        ({"acceso": True}, None),
        (["x"], None),
        (None, None),
    ],
)
def test_fotografia_valida(salvata, valida) -> None:
    """Dopo un riavvio vale solo una fotografia di una lampadina, con le sue chiavi."""
    assert fotografia_valida(salvata) == valida


# ------------------------------------------------------------------------- le entità
@TIMER_RIMASTI
async def test_entita_di_ogni_vmc(hass: HomeAssistant) -> None:
    """10 entità per VMC (379 in tutto), con unique_id stabile, nome, icona e i valori
    predefiniti: interruttori spenti, nessuna lampadina, «Tutti gli Stati», 60 %, dalle
    08:00 alle 21:00; il sensore dice che il segnale è spento."""
    master, nord = await _avvia(hass, "master", "nord")
    registro = er.async_get(hass)
    attesi = {
        "switch.vmc_master_opzione_finestra_segnale_luminoso": (
            "off",
            "Finestra Segnale Luminoso",
            "mdi:lightbulb-on",
        ),
        "switch.vmc_master_segnale_luminoso": (
            "off",
            "Invio Segnale Luminoso",
            "mdi:light-switch-off",
        ),
        "select.vmc_master_selected_light_entity": (
            AGGIORNA_ELENCO,
            "Seleziona Lampadina Segnale Luminoso",
            "mdi:form-textbox",
        ),
        "select.vmc_master_segnale_luminoso_stati": (
            TUTTI_GLI_STATI,
            "Segnale Luminoso - Stati Segnalati",
            "mdi:format-list-checks",
        ),
        "number.vmc_master_segnale_luminoso_luminosita": (
            "60.0",
            "Luminosità Lampadina",
            "mdi:brightness-6",
        ),
        "time.vmc_master_segnale_luminoso_start_time": (
            "08:00:00",
            "Segnale Luminoso - Ora Inizio",
            None,
        ),
        "time.vmc_master_segnale_luminoso_end_time": (
            "21:00:00",
            "Segnale Luminoso - Ora Fine",
            None,
        ),
        "sensor.vmc_master_segnale_luminoso_in_corso": (
            SPENTO,
            "Segnale Luminoso in Corso",
            "mdi:lightbulb-on-outline",
        ),
        "button.vmc_master_segnale_luminoso_prova": (
            "unknown",
            "VMC Master - Prova Segnale Luminoso",
            "mdi:cursor-pointer",
        ),
        "button.vmc_master_segnale_luminoso_profilo": (
            "unknown",
            "VMC Master - Profilo Segnale Luminoso",
            "mdi:cursor-pointer",
        ),
    }
    assert list(attesi) == entita_della_vmc("master")
    for eid, (stato, nome, icona) in attesi.items():
        s = hass.states.get(eid)
        assert (s.state, s.attributes["friendly_name"], s.attributes.get("icon")) == (
            stato,
            nome,
            icona,
        ), eid
        voce = registro.async_get(eid)
        assert voce.unique_id == eid.split(".", 1)[1]
        assert voce.platform == "vmc_master" and voce.config_entry_id == "voce_master"
    assert hass.states.get("select.vmc_master_selected_light_entity").attributes[
        "options"
    ] == [AGGIORNA_ELENCO]
    numero = hass.states.get("number.vmc_master_segnale_luminoso_luminosita").attributes
    assert (numero["min"], numero["max"], numero["step"], numero["mode"]) == (
        5,
        100,
        5,
        "slider",
    )
    assert numero["unit_of_measurement"] == "%"
    assert hass.states.get("button.vmc_nord_segnale_luminoso_prova").attributes[
        "friendly_name"
    ] == "VMC nord - Prova Segnale Luminoso"
    for vmc in (master, nord):
        assert sum(len(gruppo) for gruppo in vmc.entita().values()) == 379
        assert all(hass.states.get(e) is not None for e in entita_della_vmc(vmc.nome))
    assert master.segnale is not nord.segnale


async def test_elenco_delle_lampadine(hass: HomeAssistant, banco) -> None:
    """Solo le lampadine a colori, in ordine, aggiornate da sole; la scelta resta fra le
    opzioni anche quando la lampadina manca; lo stato si riscrive solo se l'elenco
    cambia."""
    await banco()
    assert hass.states.get(LAMPADINA).attributes["options"] == [AGGIORNA_ELENCO]
    _lampadina(hass, SALOTTO, modi=("xy",))
    _lampadina(hass, CUCINA, modi=("color_temp", "rgbww"))
    _lampadina(hass, "light.bagno", modi=("brightness",))
    hass.states.async_set("light.garage", STATE_ON)
    await hass.async_block_till_done()
    assert hass.states.get(LAMPADINA).attributes["options"] == [
        AGGIORNA_ELENCO,
        CUCINA,
        SALOTTO,
    ]
    await _scegli(hass, LAMPADINA, SALOTTO)
    assert hass.states.get(LAMPADINA).state == SALOTTO
    prima = hass.states.get(LAMPADINA).last_reported
    hass.states.async_set("light.bagno", STATE_OFF, {"supported_color_modes": ["onoff"]})
    await hass.async_block_till_done()
    assert hass.states.get(LAMPADINA).last_reported == prima
    hass.states.async_remove(SALOTTO)
    await hass.async_block_till_done()
    assert hass.states.get(LAMPADINA).state == SALOTTO
    assert hass.states.get(LAMPADINA).attributes["options"] == [
        AGGIORNA_ELENCO,
        CUCINA,
        SALOTTO,
    ]
    await _scegli(hass, LAMPADINA, AGGIORNA_ELENCO)
    assert hass.states.get(LAMPADINA).attributes["options"] == [AGGIORNA_ELENCO, CUCINA]


# ------------------------------------------------------------------- colori e ritmi
@pytest.mark.parametrize(
    ("led", "velocita", "colore", "luminosita"),
    [
        ("bianco", "Velocità 1", VERDE, 60),
        ("blu", "Velocità 2", (0, 230, 255), 60),
        ("rosso", "Velocità 4", (255, 0, 0), 60),
        ("giallo", "Velocità 1", GIALLO, 60),
    ],
)
async def test_situazioni_fisse(
    hass: HomeAssistant, banco, freezer, led, velocita, colore, luminosita
) -> None:
    """Con la VMC in funzione una sola chiamata, a ogni cambio: il colore della situazione
    alla «Luminosità Lampadina»; il sensore dice l'effetto."""
    segnale, chiamate = await _segnale_acceso(hass, banco, freezer, led, velocita)
    assert _dati(chiamate) == [_colore(colore, luminosita)]
    assert _testo(hass) == SITUAZIONI[led].nome
    # il sensore cambia con il contesto di chi ha acceso Invio
    assert hass.states.get(IN_CORSO).context is hass.states.get(INVIO).context
    assert segnale.fotografia["hs_color"] == [30.0, 50.0]
    await _avanza(hass, freezer, 5)
    assert len(chiamate) == 1


async def test_cambi_di_situazione_e_luminosita(hass: HomeAssistant, banco, freezer) -> None:
    """Un cambio di situazione cambia il colore (la fotografia resta quella di prima del
    segnale); la luminosità cambiata si vede subito; lo stesso stato non richiama la
    lampadina; Invio spento spegne la lampadina (10.3.1: prima la rimetteva com'era)."""
    segnale, chiamate = await _segnale_acceso(hass, banco, freezer)
    _vmc(hass, "rosso")
    await hass.async_block_till_done()
    await _servizio(hass, "number", "set_value", LUMINOSITA, value=35)
    hass.states.async_set(VELOCITA, "Velocità 2")  # stessa situazione
    await hass.async_block_till_done()
    assert _dati(chiamate) == [
        _colore(VERDE, 60),
        _colore((255, 0, 0), 60),
        _colore((255, 0, 0), 35),
    ]
    assert hass.states.get(LUMINOSITA).state == "35.0"
    assert segnale.fotografia["brightness"] == 128
    await _servizio(hass, "switch", "turn_off", INVIO)
    assert _dati(chiamate)[-1] == ("turn_off", {"entity_id": SALOTTO})
    assert hass.states.get(SALOTTO).state == STATE_OFF
    assert _testo(hass) == SPENTO and segnale.fotografia is None
    # ancora spento: nulla da rimettere
    await _servizio(hass, "number", "set_value", LUMINOSITA, value=40)
    assert len(chiamate) == 4


async def test_respiro(hass: HomeAssistant, banco, freezer) -> None:
    """VMC ferma senza allerte: verde, respiro lento (2 s a salire con la transizione, 2 s
    a scendere al 10 %)."""
    _segnale, chiamate = await _segnale_acceso(hass, banco, freezer, "bianco", "Velocità 0")
    assert _testo(hass) == "Verde, respiro lento"
    await _avanza(hass, freezer, 2)
    await _avanza(hass, freezer, 2)
    assert _dati(chiamate) == [
        _colore(VERDE, 60, 2.0),
        _colore(VERDE, 6, 2.0),
        _colore(VERDE, 60, 2.0),
    ]


async def test_lampeggio_e_cambio_di_ritmo(hass: HomeAssistant, banco, freezer) -> None:
    """VMC fuori linea (stato sconosciuto): viola (10.3.5, prima bianco) alla Luminosità Lampadina (10.3.1: 60 %
    con il Profilo, non più il 40 % cioè 24 %), lampeggio veloce (0,5 s alto, 0,5 s basso al
    10 %); un cambio ferma il ritmo di prima."""
    _segnale, chiamate = await _segnale_acceso(hass, banco, freezer, None, "Velocità 1")
    assert _testo(hass) == "Viola, lampeggio veloce"
    await _avanza(hass, freezer, 0.5)
    await _avanza(hass, freezer, 0.5)
    assert _dati(chiamate) == [
        _colore(VIOLA, 60),
        _colore(VIOLA, 6),
        _colore(VIOLA, 60),
    ]
    _vmc(hass, "giallo", "Velocità 0")
    await hass.async_block_till_done()
    await _avanza(hass, freezer, 0.5)
    await _avanza(hass, freezer, 0.5)
    assert _dati(chiamate)[3:] == [
        _colore(GIALLO, 60),
        _colore(GIALLO, 6),
        _colore(GIALLO, 60),
    ]
    assert _testo(hass) == "Giallo, lampeggio veloce"
    # al minimo: punto alto 5 %, punto basso 1 %
    _vmc(hass, "grigio")
    await _servizio(hass, "number", "set_value", LUMINOSITA, value=5)
    await _avanza(hass, freezer, 0.5)
    assert _dati(chiamate)[-2:] == [_colore(VIOLA, 5), _colore(VIOLA, 1)]


async def test_solo_allerte(hass: HomeAssistant, banco, freezer) -> None:
    """«Solo Allerte»: il verde non accende il segnale (la lampadina torna com'era, il
    sensore aspetta un'allerta); un'allerta lo riaccende con una fotografia nuova."""
    segnale, chiamate = await _segnale_acceso(hass, banco, freezer)
    await _scegli(hass, STATI, SOLO_ALLERTE)
    assert _dati(chiamate) == [_colore(VERDE, 60), RIMETTI_SALOTTO]
    assert _testo(hass) == IN_ATTESA and segnale.fotografia is None
    _vmc(hass, "giallo lento", "Velocità 0")
    await hass.async_block_till_done()
    assert _dati(chiamate)[2] == _colore(GIALLO, 60, 2.0)
    assert segnale.fotografia["acceso"] is True


async def test_fascia_e_ricontrollo_a_ogni_minuto(hass: HomeAssistant, banco, freezer) -> None:
    """Fuori fascia nessun segnale; il ricontrollo a ogni minuto lo accende all'Ora Inizio
    e lo spegne all'Ora Fine (la lampadina torna com'era); oltre la mezzanotte."""
    freezer.move_to(_ora(10))
    chiamate = _servizi_luce(hass)
    _lampadina(hass, stato=STATE_OFF)
    _vmc(hass, "blu")
    segnale = await banco()
    await _servizio(hass, "time", "set_value", INIZIO, time="10:02:00")
    await _servizio(hass, "time", "set_value", FINE, time="10:04:00")
    await _scegli(hass, LAMPADINA, SALOTTO)
    await _servizio(hass, "switch", "turn_on", INVIO)
    assert _testo(hass) == FUORI_FASCIA and chiamate == []
    await _avanza(hass, freezer, 60)
    assert _testo(hass) == FUORI_FASCIA
    await _avanza(hass, freezer, 60)
    assert _testo(hass) == "Azzurro fisso"
    assert segnale.fotografia == {"entity_id": SALOTTO, "acceso": False}
    await _avanza(hass, freezer, 120)
    assert _testo(hass) == FUORI_FASCIA
    assert _dati(chiamate) == [
        _colore((0, 230, 255), 60),
        ("turn_off", {"entity_id": SALOTTO}),
    ]
    # oltre la mezzanotte: dalle 22:00 alle 10:05 (adesso sono le 10:04)
    await _servizio(hass, "time", "set_value", INIZIO, time="22:00:00")
    await _servizio(hass, "time", "set_value", FINE, time="10:05:00")
    assert _testo(hass) == "Azzurro fisso"
    # Inizio uguale a Fine: tutto il giorno
    await _servizio(hass, "time", "set_value", FINE, time="22:00:00")
    await _avanza(hass, freezer, 3600)
    assert _testo(hass) == "Azzurro fisso"


async def test_lampadina_che_manca(hass: HomeAssistant, banco, freezer) -> None:
    """Lampadina non disponibile: il segnale aspetta e tiene la fotografia (non la rifà con
    i colori del segnale); quando torna riprende; senza stato è non disponibile."""
    segnale, chiamate = await _segnale_acceso(hass, banco, freezer, "rosso")
    hass.states.async_set(SALOTTO, "unavailable", {"supported_color_modes": ["hs"]})
    await hass.async_block_till_done()
    assert _testo(hass) == NON_DISPONIBILE
    assert segnale.fotografia["brightness"] == 128
    _lampadina(hass, rgb_color=(255, 0, 0), color_mode="hs", hs_color=(0.0, 100.0))
    await hass.async_block_till_done()
    assert _testo(hass) == "Rosso fisso"
    assert segnale.fotografia["hs_color"] == [30.0, 50.0]
    assert _dati(chiamate) == [_colore((255, 0, 0), 60), _colore((255, 0, 0), 60)]
    hass.states.async_remove(SALOTTO)
    await hass.async_block_till_done()
    assert _testo(hass) == NON_DISPONIBILE
    # torna spenta, senza uno stato di prima (come all'avvio): non è spenta a mano
    _lampadina(hass, stato=STATE_OFF)
    await hass.async_block_till_done()
    assert _testo(hass) == "Rosso fisso" and len(chiamate) == 3
    assert segnale.fotografia["hs_color"] == [30.0, 50.0]
    # spento mentre manca: la lampadina si spegne quando c'è di nuovo (10.3.1: Invio su OFF
    # spegne la lampadina)
    hass.states.async_remove(SALOTTO)
    await _servizio(hass, "switch", "turn_off", INVIO)
    assert segnale.fotografia == {"entity_id": SALOTTO, "acceso": False}
    assert len(chiamate) == 3
    _lampadina(hass)
    await hass.async_block_till_done()
    assert _dati(chiamate)[-1] == ("turn_off", {"entity_id": SALOTTO})
    assert _testo(hass) == SPENTO and segnale.fotografia is None


async def test_cambio_di_lampadina(hass: HomeAssistant, banco, freezer) -> None:
    """Un'altra lampadina scelta: quella di prima torna com'era, la nuova si fotografa e
    mostra il segnale; nessuna lampadina: si sceglie."""
    segnale, chiamate = await _segnale_acceso(hass, banco, freezer)
    _lampadina(hass, CUCINA, stato=STATE_OFF)
    await hass.async_block_till_done()
    await _scegli(hass, LAMPADINA, CUCINA)
    assert _dati(chiamate) == [
        _colore(VERDE, 60),
        RIMETTI_SALOTTO,
        _colore(VERDE, 60, lampadina=CUCINA),
    ]
    assert segnale.fotografia == {"entity_id": CUCINA, "acceso": False}
    await _scegli(hass, LAMPADINA, AGGIORNA_ELENCO)
    assert _dati(chiamate)[-1] == ("turn_off", {"entity_id": CUCINA})
    assert _testo(hass) == DA_SCEGLIERE


# ------------------------------------------------------------------------ la pausa
async def test_pausa_con_la_lampadina_spenta_a_mano(hass: HomeAssistant, banco, freezer) -> None:
    """Spenta da altri durante il segnale: pausa, il ritmo si ferma e la lampadina resta
    spenta (la fotografia si scarta); alla prossima situazione il segnale riparte con una
    fotografia nuova (spenta)."""
    segnale, chiamate = await _segnale_acceso(hass, banco, freezer, None)
    utente = Context()
    hass.states.async_set(SALOTTO, STATE_OFF, {"supported_color_modes": ["hs"]}, context=utente)
    await hass.async_block_till_done()
    assert _testo(hass) == IN_PAUSA and segnale.fotografia is None
    fatte = len(chiamate)
    await _avanza(hass, freezer, 0.5)
    await _avanza(hass, freezer, 60)
    assert len(chiamate) == fatte
    # altre lampadine e altri cambi non contano
    hass.states.async_set(SALOTTO, STATE_OFF, {"supported_color_modes": ["hs"], "x": 1})
    _lampadina(hass, CUCINA, stato=STATE_OFF)
    await hass.async_block_till_done()
    assert _testo(hass) == IN_PAUSA and len(chiamate) == fatte
    _vmc(hass, "blu")
    await hass.async_block_till_done()
    assert _testo(hass) == "Azzurro fisso"
    assert segnale.fotografia == {"entity_id": SALOTTO, "acceso": False}
    await _servizio(hass, "switch", "turn_off", INVIO)
    assert _dati(chiamate)[-1] == ("turn_off", {"entity_id": SALOTTO})


async def test_pausa_finita_da_invio(hass: HomeAssistant, banco, freezer) -> None:
    """La pausa finisce anche spegnendo e riaccendendo Invio (stessa situazione); le
    chiamate del segnale (anche lo spegnimento per rimettere la lampadina) non sono
    «a mano»."""
    segnale, chiamate = await _segnale_acceso(hass, banco, freezer)
    hass.states.async_set(SALOTTO, STATE_OFF, {"supported_color_modes": ["hs"]})
    await hass.async_block_till_done()
    assert _testo(hass) == IN_PAUSA
    await _servizio(hass, "switch", "turn_off", INVIO)
    await _servizio(hass, "switch", "turn_on", INVIO)
    assert _testo(hass) == "Verde fisso"
    await _servizio(hass, "switch", "turn_off", INVIO)
    assert _dati(chiamate)[-1] == ("turn_off", {"entity_id": SALOTTO})
    assert _testo(hass) == SPENTO and segnale.fotografia is None


# ------------------------------------------------------------------------- la Prova
async def test_prova_con_invio_spento(hass: HomeAssistant, banco, freezer) -> None:
    """Senza lampadina (o con la lampadina che manca) nulla; con la lampadina le 8
    situazioni in ordine, 3 s ciascuna, anche con Invio spento; poi la lampadina com'era."""
    freezer.move_to(_ora(23))  # fuori fascia
    chiamate = _servizi_luce(hass)
    segnale = await banco()
    await _servizio(hass, "button", "press", PROVA)
    assert _testo(hass) == SPENTO and chiamate == []
    _lampadina(hass, stato="unavailable")
    await hass.async_block_till_done()
    await _scegli(hass, LAMPADINA, SALOTTO)  # scelta, ma non disponibile
    await _servizio(hass, "button", "press", PROVA)
    assert chiamate == [] and segnale.fotografia is None
    _lampadina(hass, **SALOTTO_ACCESO)
    await hass.async_block_till_done()
    await _servizio(hass, "button", "press", PROVA)
    # 10.3.7: «Prova in corso · » e il nome del passo (prima solo «Prova in corso»)
    assert _testo(hass) == passo_prova(SITUAZIONI["bianco"])
    prime: list[tuple[str, dict[str, Any]]] = []
    for situazione in SITUAZIONI.values():
        prime.append(
            _colore(
                situazione.colore,
                luminosita_alta(60),
                2.0 if situazione.ritmo == "respiro" else None,
            )
        )
        await _avanza(hass, freezer, PROVA_SECONDI)
    assert [d for d in _dati(chiamate) if d in prime] == prime
    assert _dati(chiamate)[-1] == RIMETTI_SALOTTO
    assert _testo(hass) == SPENTO and segnale.fotografia is None


async def test_prova_durante_il_segnale(hass: HomeAssistant, banco, freezer) -> None:
    """La Prova durante il segnale tiene la fotografia di prima e alla fine torna al
    segnale; premuta di nuovo ricomincia; una lampadina cambiata la ferma."""
    segnale, chiamate = await _segnale_acceso(hass, banco, freezer, "rosso")
    await _servizio(hass, "button", "press", PROVA)
    await _avanza(hass, freezer, PROVA_SECONDI)
    await _servizio(hass, "button", "press", PROVA)  # ricomincia
    assert _dati(chiamate)[-1] == _colore(VERDE, 60)
    _vmc(hass, "blu")  # durante la Prova il segnale aspetta
    await hass.async_block_till_done()
    assert _testo(hass) == passo_prova(SITUAZIONI["bianco"])  # 10.3.7: ricominciata
    for _ in SITUAZIONI:
        await _avanza(hass, freezer, PROVA_SECONDI)
    assert _testo(hass) == "Azzurro fisso"
    assert _dati(chiamate)[-1] == _colore((0, 230, 255), 60)
    assert segnale.fotografia["hs_color"] == [30.0, 50.0]
    # la lampadina cambiata ferma la Prova
    _lampadina(hass, CUCINA, stato=STATE_OFF)
    await _servizio(hass, "button", "press", PROVA)
    await _scegli(hass, LAMPADINA, CUCINA)
    assert _dati(chiamate)[-2:] == [
        RIMETTI_SALOTTO,
        _colore((0, 230, 255), 60, lampadina=CUCINA),
    ]
    assert _testo(hass) == "Azzurro fisso"
    fatte = len(chiamate)
    await _avanza(hass, freezer, PROVA_SECONDI)
    assert len(chiamate) == fatte


async def test_prova_fermata_a_mano(hass: HomeAssistant, banco, freezer) -> None:
    """La lampadina spenta a mano durante la Prova la ferma: pausa, nulla da rimettere."""
    freezer.move_to(_ora(10))
    chiamate = _servizi_luce(hass)
    _lampadina(hass, **SALOTTO_ACCESO)
    _vmc(hass, "bianco")
    segnale = await banco()
    await _scegli(hass, LAMPADINA, SALOTTO)
    await _servizio(hass, "button", "press", PROVA)
    hass.states.async_set(SALOTTO, STATE_OFF, {"supported_color_modes": ["hs"]})
    await hass.async_block_till_done()
    assert _testo(hass) == SPENTO and segnale.fotografia is None
    fatte = len(chiamate)
    await _avanza(hass, freezer, PROVA_SECONDI)
    assert len(chiamate) == fatte
    # con Invio spento il segnale non era attivo: la pausa è già finita
    await _servizio(hass, "switch", "turn_on", INVIO)
    assert _testo(hass) == "Verde fisso"


async def test_prova_durante_la_pausa(hass: HomeAssistant, banco, freezer) -> None:
    """La Prova durante la pausa si vede; alla fine la lampadina torna spenta e la pausa
    resta."""
    _segnale, chiamate = await _segnale_acceso(hass, banco, freezer)
    hass.states.async_set(SALOTTO, STATE_OFF, {"supported_color_modes": ["hs"]})
    await hass.async_block_till_done()
    await _servizio(hass, "button", "press", PROVA)
    for _ in SITUAZIONI:
        await _avanza(hass, freezer, PROVA_SECONDI)
    assert _dati(chiamate)[-1] == ("turn_off", {"entity_id": SALOTTO})
    assert _testo(hass) == IN_PAUSA


# ----------------------------------------------------------------------- il Profilo
async def test_profilo(hass: HomeAssistant, banco) -> None:
    """Il pulsante accende Invio (10.3.1, come il Profilo Audio) e rimette fascia,
    luminosità e stati; la lampadina scelta resta."""
    _lampadina(hass)
    await banco()
    assert hass.states.get(INVIO).state == STATE_OFF
    await _scegli(hass, LAMPADINA, SALOTTO)
    await _scegli(hass, STATI, SOLO_ALLERTE)
    await _servizio(hass, "number", "set_value", LUMINOSITA, value=25)
    await _servizio(hass, "time", "set_value", INIZIO, time="06:30:00")
    await _servizio(hass, "time", "set_value", FINE, time="23:15:00")
    contesto = Context()
    await hass.services.async_call(
        "button", "press", {"entity_id": PROFILO}, blocking=True, context=contesto
    )
    await hass.async_block_till_done()
    valori = {e: hass.states.get(e) for e in (STATI, LUMINOSITA, INIZIO, FINE, INVIO, LAMPADINA)}
    assert {e: s.state for e, s in valori.items()} == {
        STATI: TUTTI_GLI_STATI,
        LUMINOSITA: "60.0",
        INIZIO: "08:00:00",
        FINE: "21:00:00",
        INVIO: STATE_ON,
        LAMPADINA: SALOTTO,
    }
    assert valori[STATI].context is contesto and valori[INIZIO].context is contesto
    assert valori[INVIO].context is contesto


# ----------------------------------------------------------------- dopo un riavvio
def _ricorda_impostazioni(
    hass: HomeAssistant, luminosita: Any = 35.0, nome: str = NOME
) -> None:
    def eid(dominio: str, oggetto: str) -> str:
        return entity_id(dominio, oggetto, nome)

    _ricorda(hass, State(eid("switch", OGGETTO_INVIO), STATE_ON), None)
    _ricorda(hass, State(eid("switch", OGGETTO_FINESTRA), STATE_ON), None)
    _ricorda(hass, State(eid("select", OGGETTO_LAMPADINA), SALOTTO), None)
    _ricorda(hass, State(eid("select", OGGETTO_STATI), SOLO_ALLERTE), None)
    _ricorda(hass, State(eid("time", OGGETTO_INIZIO), "07:15:00"), None)
    _ricorda(hass, State(eid("time", OGGETTO_FINE), "22:45:00"), None)
    _ricorda(
        hass,
        State(eid("number", OGGETTO_LUMINOSITA), str(luminosita)),
        {
            "native_max_value": 100.0,
            "native_min_value": 5.0,
            "native_step": 5.0,
            "native_unit_of_measurement": "%",
            "native_value": luminosita,
        },
    )


async def test_impostazioni_ripristinate(hass: HomeAssistant, banco, freezer) -> None:
    """Dopo un riavvio ogni impostazione torna com'era (la lampadina anche prima che ci
    sia); la fotografia salvata dal sensore torna: con il segnale da riprendere si usa
    quella (la lampadina mostra ancora i colori del segnale), e alla fine la lampadina
    si spegne con Invio su OFF (10.3.1)."""
    freezer.move_to(_ora(10))
    chiamate = _servizi_luce(hass)
    _ricorda_impostazioni(hass)
    foto = fotografia(SALOTTO, State(SALOTTO, STATE_ON, SALOTTO_ACCESO))
    _ricorda(hass, State(IN_CORSO, "Rosso fisso"), {"fotografia": foto})
    _lampadina(hass, rgb_color=(255, 0, 0), brightness=89)  # i colori del segnale
    _vmc(hass, "rosso")
    segnale = await banco()
    assert segnale.valori == {
        OGGETTO_FINESTRA: True,
        OGGETTO_INVIO: True,
        OGGETTO_LAMPADINA: SALOTTO,
        OGGETTO_STATI: SOLO_ALLERTE,
        OGGETTO_LUMINOSITA: 35.0,
        OGGETTO_INIZIO: dt.time(7, 15),
        OGGETTO_FINE: dt.time(22, 45),
    }
    assert _testo(hass) == "Rosso fisso"
    assert segnale.fotografia == foto
    assert _dati(chiamate) == [_colore((255, 0, 0), 35)]
    # quello che Home Assistant salva per il prossimo riavvio
    salvati = {s.state.entity_id: s for s in rs.async_get(hass).async_get_stored_states()}
    assert salvati[IN_CORSO].extra_data.as_dict() == {
        "fotografia": foto,
        "pausa": None,
        "in_attesa": [],
    }
    await _servizio(hass, "switch", "turn_off", INVIO)
    assert _dati(chiamate)[-1] == ("turn_off", {"entity_id": SALOTTO})
    salvati = {s.state.entity_id: s for s in rs.async_get(hass).async_get_stored_states()}
    assert salvati[IN_CORSO].extra_data.as_dict() == {
        "fotografia": None,
        "pausa": None,
        "in_attesa": [],
    }


async def test_dopo_il_riavvio_la_lampadina_torna_com_era(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Con il segnale che non deve ripartire (qui la VMC senza allerte e «Solo Allerte»)
    la fotografia salvata rimette la lampadina e si cancella."""
    freezer.move_to(_ora(10))
    chiamate = _servizi_luce(hass)
    _ricorda_impostazioni(hass)
    _ricorda(
        hass,
        State(IN_CORSO, "Verde fisso"),
        {"fotografia": {"entity_id": SALOTTO, "acceso": False}},
    )
    _lampadina(hass)
    _vmc(hass, "bianco")
    segnale = await banco()
    assert _dati(chiamate) == [("turn_off", {"entity_id": SALOTTO})]
    assert segnale.fotografia is None and _testo(hass) == IN_ATTESA


@pytest.mark.parametrize(
    ("luminosita", "attesa"), [(105.0, 60.0), (None, 60.0), (4.0, 60.0), (5.0, 5.0)]
)
async def test_valori_salvati_non_validi(
    hass: HomeAssistant, banco, luminosita, attesa
) -> None:
    """Valori salvati non validi (fuori misura, opzioni che non ci sono, ore sbagliate,
    una lampadina che non è una lampadina, una fotografia rovinata): i predefiniti."""
    _ricorda_impostazioni(hass, luminosita)
    _ricorda(hass, State(STATI, "Qualche Stato"), None)
    _ricorda(hass, State(LAMPADINA, "switch.salotto"), None)
    _ricorda(hass, State(INIZIO, "25:00"), None)
    _ricorda(hass, State(IN_CORSO, "x"), {"fotografia": {"entity_id": "switch.x"}})
    segnale = await banco()
    assert segnale.valori[OGGETTO_LUMINOSITA] == attesa
    assert segnale.valori[OGGETTO_STATI] == TUTTI_GLI_STATI
    assert segnale.valori[OGGETTO_LAMPADINA] == AGGIORNA_ELENCO
    assert segnale.valori[OGGETTO_INIZIO] == dt.time(8, 0)
    assert segnale.fotografia is None


async def test_avvio_di_home_assistant(hass: HomeAssistant, banco, freezer) -> None:
    """Durante l'avvio di Home Assistant il segnale aspetta (la lampadina può arrivare
    dopo); ad avvio finito il primo controllo e la notifica."""
    freezer.move_to(_ora(10))
    chiamate = _servizi_luce(hass)
    hass.set_state(CoreState.starting)
    _ricorda_impostazioni(hass)
    _ricorda(hass, State(STATI, TUTTI_GLI_STATI), None)
    _vmc(hass, "rosso")
    segnale = await banco()
    _lampadina(hass)
    await hass.async_block_till_done()
    assert chiamate == [] and _testo(hass) == SPENTO
    hass.set_state(CoreState.running)
    hass.bus.async_fire(EVENT_HOMEASSISTANT_STARTED)
    await hass.async_block_till_done()
    assert _dati(chiamate) == [_colore((255, 0, 0), 35)]
    assert segnale.testo == "Rosso fisso"


# ------------------------------------------------------------------------- la notifica
async def test_notifica_per_scegliere_la_lampadina(hass: HomeAssistant, banco) -> None:
    """Con Invio acceso e nessuna lampadina, la VMC ON-Line: l'avviso (con il titolo della
    notifica del cellulare); senza lampadine a colori spiega che cosa fare; si toglie
    scegliendo la lampadina o spegnendo Invio. Con la VMC fuori linea nessun avviso; torna
    quando la VMC è di nuovo ON-Line. 10.3.12 (audit della 10.3.11, A3-R1): compare anche
    scegliendo «Aggiorna Elenco Lampadine» con Invio acceso (voce 23: con Invio su ON, la VMC
    ON-Line e nessuna lampadina scelta compare la notifica); fino alla 10.3.11 la prova
    fissava «nessun avviso finché non è il suo momento»."""
    notifiche = _async_get_or_create_notifications(hass)
    hass.states.async_set(NOME_STATUS, "Sala")
    hass.states.async_set(IP, "OFF-Line")
    await banco()
    await _servizio(hass, "switch", "turn_on", INVIO)
    assert NOTIFICA not in notifiche
    hass.states.async_set(IP, "ON-Line")
    await hass.async_block_till_done()
    assert notifiche[NOTIFICA]["title"] == 'VMC "Sala"'
    assert notifiche[NOTIFICA]["message"] == NOTIFICA_NESSUNA
    del notifiche[NOTIFICA]
    hass.states.async_set(IP, "ON-Line", {"x": 1})  # già in linea: nulla di nuovo
    await hass.async_block_till_done()
    assert NOTIFICA not in notifiche
    await _servizio(hass, "switch", "turn_off", INVIO)
    _lampadina(hass)
    await _servizio(hass, "switch", "turn_on", INVIO)
    assert notifiche[NOTIFICA]["message"] == NOTIFICA_DA_SCEGLIERE
    await _scegli(hass, LAMPADINA, SALOTTO)
    assert NOTIFICA not in notifiche
    # di nuovo «Aggiorna Elenco» con Invio acceso: l'avviso subito (10.3.12; fino alla
    # 10.3.11 nessun avviso finché la VMC non tornava ON-Line, che la riga dopo prova ancora)
    await _scegli(hass, LAMPADINA, AGGIORNA_ELENCO)
    assert notifiche.pop(NOTIFICA)["message"] == NOTIFICA_DA_SCEGLIERE
    hass.states.async_set(IP, "OFF-Line")
    hass.states.async_set(IP, "ON-Line")
    await hass.async_block_till_done()
    assert notifiche[NOTIFICA]["message"] == NOTIFICA_DA_SCEGLIERE
    await _servizio(hass, "switch", "turn_off", INVIO)
    assert NOTIFICA not in notifiche


async def test_lampadina_che_non_risponde(
    hass: HomeAssistant, banco, freezer, caplog: pytest.LogCaptureFixture
) -> None:
    """Senza il servizio della lampadina il segnale non si ferma: un avviso nel registro,
    una volta sola per lampadina e servizio."""
    freezer.move_to(_ora(10))
    _lampadina(hass)
    _vmc(hass, None)
    await banco()
    await _scegli(hass, LAMPADINA, SALOTTO)
    await _servizio(hass, "switch", "turn_on", INVIO)
    await _avanza(hass, freezer, 0.5)
    avvisi = [r.getMessage() for r in caplog.records if "Segnale Luminoso" in r.getMessage()]
    assert len(avvisi) == 1
    assert avvisi[0].startswith(
        "VMC prova: Segnale Luminoso, light.turn_on su light.salotto non riuscito:"
    )
    assert _testo(hass) == "Viola, lampeggio veloce"


# ------------------------------------------------------- dentro una VMC nativa intera
@TIMER_RIMASTI
async def test_segnale_della_vmc_fuori_linea(hass: HomeAssistant, freezer) -> None:
    """Nella VMC nativa (finta, fuori linea: Stato LED «grigio»): viola, lampeggio veloce,
    alla Luminosità Lampadina del Profilo (60 %, dalla 10.3.1; prima il 40 % cioè 24 %)."""
    freezer.move_to(_ora(10))
    (vmc,) = await _avvia(hass)
    chiamate = _servizi_luce(hass)
    _lampadina(hass, stato=STATE_OFF)
    await hass.async_block_till_done()
    await _scegli(hass, "select.vmc_master_selected_light_entity", SALOTTO)
    await _servizio(hass, "switch", "turn_on", "switch.vmc_master_segnale_luminoso")
    assert hass.states.get("sensor.vmc_master_stato_led_interfaccia").state == "grigio"
    assert hass.states.get("sensor.vmc_master_segnale_luminoso_in_corso").state == (
        "Viola, lampeggio veloce"
    )
    await _avanza(hass, freezer, 0.5)
    assert _dati(chiamate)[:2] == [_colore(VIOLA, 60), _colore(VIOLA, 6)]
    vmc.segnale.ferma()
    await hass.async_block_till_done()


def _aggiorna_entita(hass: HomeAssistant) -> None:
    """``homeassistant.update_entity`` finto: lo chiamano gli script «Aggiorna Elenco» del
    motore (pannello Opzioni aperto, VMC di nuovo ON-Line, Agg. Sensori)."""

    async def niente(_chiamata: ServiceCall) -> None:
        return None

    hass.services.async_register("homeassistant", "update_entity", niente)


async def _script(vmc, chiave: str, variabili: dict[str, Any] | None = None) -> None:
    """Uno script del motore chiamato come fa il motore (``script.<chiave>``), attendendo
    la fine."""
    await vmc.c.interni.chiama(f"vmc_master_{chiave}", variabili or {}, {}, Context())
    await vmc.hass.async_block_till_done()


async def _parte_e_si_ferma(vmc, chiave: str) -> None:
    """Uno script lungo del motore: parte (gli agganci sono già passati) e si ferma."""
    bersaglio = {"entity_id": [f"script.vmc_master_{chiave}"]}
    await vmc.c.interni.chiama("turn_on", {}, bersaglio, Context())
    await vmc.c.interni.chiama("turn_off", {}, bersaglio, Context())
    await vmc.hass.async_block_till_done()


@TIMER_RIMASTI
async def test_booleans_off(hass: HomeAssistant) -> None:
    """Booleans Off chiude la Finestra Segnale Luminoso, salvo ``mantieni_pannelli``
    (fine Fascia del Calendario); Invio Segnale Luminoso resta acceso."""
    (vmc,) = await _avvia(hass)
    finestra = "switch.vmc_master_opzione_finestra_segnale_luminoso"
    invio = "switch.vmc_master_segnale_luminoso"
    await _servizio(hass, "switch", "turn_on", finestra)
    await _servizio(hass, "switch", "turn_on", invio)
    await _script(vmc, "azzera_booleans", {"mantieni_pannelli": True})
    assert hass.states.get(finestra).state == STATE_ON
    await _script(vmc, "azzera_booleans")
    assert hass.states.get(finestra).state == STATE_OFF
    assert hass.states.get(invio).state == STATE_ON


@TIMER_RIMASTI
async def test_profilo_inizializzazione_e_agg_sensori(hass: HomeAssistant) -> None:
    """Il Profilo Inizializzazione esegue il Profilo Segnale Luminoso, che accende Invio
    (10.3.1, come il Profilo Audio); senza lampadina, con la VMC ON-Line, la notifica per
    sceglierla. Agg. Sensori controlla la notifica, come per il cellulare."""
    (vmc,) = await _avvia(hass)
    _aggiorna_entita(hass)
    numero = "number.vmc_master_segnale_luminoso_luminosita"
    invio = "switch.vmc_master_segnale_luminoso"
    notifiche = _async_get_or_create_notifications(hass)
    id_notifica = "vmc_master_aggiorna_entita_lampadina_segnale_luminoso"
    await _servizio(hass, "number", "set_value", numero, value=15)
    assert hass.states.get(invio).state == STATE_OFF
    hass.states.async_set("sensor.vmc_master_status_ip_interfaccia", "ON-Line")
    await hass.async_block_till_done()
    assert id_notifica not in notifiche  # Invio spento: nessuna notifica
    await _parte_e_si_ferma(vmc, "profilo_inizializzazione")
    assert hass.states.get(numero).state == "60.0"
    assert hass.states.get(invio).state == STATE_ON
    assert notifiche.pop(id_notifica)["message"] == NOTIFICA_NESSUNA
    # la VMC di nuovo ON-Line: la notifica torna (una sola, sempre con lo stesso id)
    hass.states.async_set("sensor.vmc_master_status_ip_interfaccia", "OFF-Line")
    hass.states.async_set("sensor.vmc_master_status_ip_interfaccia", "ON-Line")
    await hass.async_block_till_done()
    assert notifiche.pop(id_notifica)["message"] == NOTIFICA_NESSUNA
    await _parte_e_si_ferma(vmc, "upgrade_sensors")
    assert notifiche[id_notifica]["title"] == (
        f'VMC "{hass.states.get("sensor.vmc_master_nome_status").state}"'
    )


@TIMER_RIMASTI
async def test_panic_button(hass: HomeAssistant, freezer) -> None:
    """Il Panic Button spegne Invio Segnale Luminoso (come Invio Notifica Audio) e con lui
    la lampadina (10.3.1), anche se prima del segnale era accesa; la lampadina scelta
    resta."""
    freezer.move_to(_ora(10))
    (vmc,) = await _avvia(hass)
    chiamate = _servizi_luce(hass)
    _lampadina(hass, **SALOTTO_ACCESO)
    await hass.async_block_till_done()
    invio = "switch.vmc_master_segnale_luminoso"
    await _scegli(hass, "select.vmc_master_selected_light_entity", SALOTTO)
    await _servizio(hass, "switch", "turn_on", invio)
    assert hass.states.get("sensor.vmc_master_segnale_luminoso_in_corso").state != "Spento"
    await _parte_e_si_ferma(vmc, "bottone_panico")
    assert hass.states.get(invio).state == STATE_OFF
    assert hass.states.get("sensor.vmc_master_segnale_luminoso_in_corso").state == "Spento"
    assert hass.states.get("select.vmc_master_selected_light_entity").state == SALOTTO
    assert vmc.segnale.fotografia is None
    assert chiamate[-1].service == "turn_off"
    assert chiamate[-1].data == {"entity_id": SALOTTO}


@TIMER_RIMASTI
async def test_pulisci_cronologia(hass: HomeAssistant) -> None:
    """Pulisci Cronologia Entità pulisce anche le 10 entità del segnale (keep_days 0), solo
    con il recorder caricato (10.3.12: nella stessa chiamata delle altre entità che lo script
    del package non nomina, tests/test_v10312_sensori.py)."""
    (vmc,) = await _avvia(hass)
    pulizie: list[ServiceCall] = []

    async def pulisci(chiamata: ServiceCall) -> None:
        pulizie.append(chiamata)

    hass.services.async_register("recorder", "purge_entities", pulisci)
    await _script(vmc, "pulisci_cronologia_entita")
    assert len(pulizie) == 1  # solo quella del package (il recorder non c'è)
    hass.config.components.add("recorder")
    # 10.3.8: con il recorder c'è la sua istanza (Pulisci cancella anche le statistiche
    # orarie dei due totali dell'aria scambiata: tests/test_v1038_statistiche_ricambi.py)
    hass.data[DATA_INSTANCE] = MagicMock()
    await _script(vmc, "pulisci_cronologia_entita")
    nostra = pulizie[1]
    assert nostra.data["keep_days"] == 0
    assert set(entita_della_vmc("master")) <= set(nostra.data["entity_id"])
    assert len(pulizie) == 3
    hass.data.pop(DATA_INSTANCE)
    hass.config.components.remove("recorder")


@TIMER_RIMASTI
async def test_agganci_degli_script(hass: HomeAssistant) -> None:
    """Più agganci per script, con le variabili dello script; un aggancio si stacca con la
    funzione che riceve; il Profilo Audio (10.2) resta su ``alla_partenza``."""
    (vmc,) = await _avvia(hass)
    script = vmc.c.interni.script["vmc_master_azzera_booleans"]
    ricevute: list[Any] = []
    stacca = script.aggancia(lambda variabili: ricevute.append(dict(variabili)))
    await _script(vmc, "azzera_booleans", {"mantieni_pannelli": True})
    stacca()
    await _script(vmc, "azzera_booleans")
    assert ricevute == [{"mantieni_pannelli": True}]
    profilo = vmc.c.interni.script["vmc_master_audio_profilo"]
    assert profilo.alla_partenza == vmc.voce.profilo_audio


# ----------------------------------------------------------- esclusività delle finestre
@TIMER_RIMASTI
async def test_finestre_di_opzioni(hass: HomeAssistant) -> None:
    """Resta aperta l'ultima finestra toccata: la Finestra Segnale Luminoso chiude le
    finestre di Opzioni aperte prima di lei (anche Tempi di Attesa, un binary_sensor) e
    una di loro aperta dopo chiude lei; il pannello Opzioni aperto dopo o chiuso la
    chiude."""
    (vmc,) = await _avvia(hass)
    _aggiorna_entita(hass)
    nostra = "switch.vmc_master_opzione_finestra_segnale_luminoso"
    audio = "switch.vmc_master_opzione_finestra_audio"
    conferma = "switch.vmc_master_conferma_pulizia_cronologia"
    tempi = "binary_sensor.vmc_master_opzione_finestra_tempi_attesa"
    pannello = "switch.vmc_master_opzioni_offset_sensori"

    def aperte() -> set[str]:
        return {
            e
            for e in (nostra, audio, conferma, tempi, pannello)
            if hass.states.get(e).state == STATE_ON
        }

    await _servizio(hass, "switch", "turn_on", audio)
    await vmc.scrittura.chiama("input_boolean.turn_on", None, Context(), {"entity_id": [tempi]})
    await hass.async_block_till_done()
    await _servizio(hass, "switch", "turn_on", nostra)
    assert aperte() == {nostra}
    await _servizio(hass, "switch", "turn_on", conferma)
    assert aperte() == {conferma}
    await _servizio(hass, "switch", "turn_off", conferma)
    await _servizio(hass, "switch", "turn_on", nostra)
    await _servizio(hass, "switch", "turn_off", audio)  # una finestra chiusa: nulla
    assert aperte() == {nostra}
    await _servizio(hass, "switch", "turn_on", pannello)
    assert aperte() == {pannello}
    await _servizio(hass, "switch", "turn_on", nostra)
    assert aperte() == {pannello, nostra}
    await _servizio(hass, "switch", "turn_off", nostra)  # chiusa: nulla
    await _servizio(hass, "switch", "turn_on", nostra)
    await _servizio(hass, "switch", "turn_off", pannello)
    assert aperte() == set()


@TIMER_RIMASTI
async def test_finestre_eventi_vecchi(hass: HomeAssistant) -> None:
    """Un evento vecchio (la finestra già cambiata di nuovo, o tolta) non fa nulla; un
    evento di una finestra aperta prima della nostra non la chiude."""
    (vmc,) = await _avvia(hass)
    segnale = vmc.segnale
    nostra = "switch.vmc_master_opzione_finestra_segnale_luminoso"
    audio = "switch.vmc_master_opzione_finestra_audio"
    await _servizio(hass, "switch", "turn_on", audio)
    prima = hass.states.get(audio)
    await _servizio(hass, "switch", "turn_off", audio)
    await segnale._esclusivita(audio, prima)  # vecchio: l'audio è già chiuso
    await segnale._esclusivita(audio, None)
    # senza ascolti (motore fermo) le due finestre aperte insieme, la nostra per ultima
    segnale.ferma()
    await _servizio(hass, "switch", "turn_on", audio)
    await _servizio(hass, "switch", "turn_on", nostra)
    vecchio = State(audio, STATE_ON, last_changed=dt_util.utcnow() - timedelta(hours=1))
    await segnale._esclusivita(audio, vecchio)
    await segnale._esclusivita(audio, hass.states.get(audio))
    assert hass.states.get(nostra).state == STATE_ON
    assert hass.states.get(audio).state == STATE_ON
    hass.states.async_remove(nostra)
    await segnale._esclusivita(audio, hass.states.get(audio))
    assert hass.states.get(nostra) is None
