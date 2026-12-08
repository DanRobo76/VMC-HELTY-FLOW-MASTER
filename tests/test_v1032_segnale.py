"""10.3.2: le correzioni del Segnale Luminoso dall'audit 1:1 della 10.3.1.

1. Ripristino dopo un Black-Out (C1): con la VMC di nuovo ON-Line e una delle 8 spie velocità
   accesa la scheda mostra la gif ferma_off_line («VMC di nuovo ON-Line, ripristino della
   velocità in uso prima del Black-Out in corso...»): la lampadina il lampeggio della VMC OFF-Line
   (viola dalla 10.3.5, prima bianco)
   (prima il colore dello Stato LED Interfaccia, per 3-48 s); la stessa gif con lo Status VMC
   OFF-Line anche nell'istante in cui il LED non è ancora «grigio». La gif attesa viene qui
   dalle condizioni delle card della scheda nativa (``scheda_nativa.txt``), non dal codice
   provato.
2. Qualsiasi errore della lampadina (C2): non solo HomeAssistantError e dati non validi; anche
   TimeoutError o ConnectionError di un'integrazione si riprovano dopo ``RIPROVA_SECONDI`` e la
   chiamata che rimette la lampadina finisce sempre (prima la VMC la teneva per sempre).
3. Una lampadina, una VMC (C3): la VMC ricorda tutte le lampadine che tiene; l'altra VMC che
   ha scelto la stessa lampadina la prende ``RILASCIO_SECONDI`` dopo la chiamata che la rimette
   com'era (anche quando la prima sceglie un'altra lampadina o viene tolta), subito se non c'è
   una chiamata (la prima tolta mentre è in pausa); prima aspettava il minuto dopo (40 s).
4. Lampadina lasciata mentre non è disponibile (C4): la sua fotografia resta in attesa (anche
   nei dati di ripristino) e la lampadina torna com'era quando torna disponibile (prima Home
   Assistant saltava la chiamata e la fotografia si perdeva). Un segnale che riparte prima
   che la chiamata che rimette la lampadina com'era arrivi usa la fotografia di quella
   chiamata (prima fotografava il colore del segnale appena finito).
5. Lampadina rinominata nel registro delle entità (C5): resta quella scelta, con la sua
   fotografia, la sua pausa e la sua fotografia in attesa.
6. La notifica senza lampadine a colori dice la finestra esatta: «Opzioni - Segnale Luminoso».
7. La prova da capo a fondo del simulatore (``segnale_e2e.py``) non prende l'atteso dal
   codice provato.

Ogni prova qui sotto non passa con il codice della 10.3.1 (tag v10.3.1) e passa con la 10.3.2
(il controllo di classe ``test_lampadina_come_la_gif_in_ogni_combinazione``, sulla 10.3.1, per
le combinazioni con una spia accesa e con la VMC OFF-Line e il LED non «grigio»).
"""

from __future__ import annotations

import functools
import re
from datetime import timedelta
from pathlib import Path
from typing import Any

import pytest
import yaml
from homeassistant.components.light import (
    ATTR_BRIGHTNESS,
    ATTR_COLOR_TEMP_KELVIN,
    ATTR_EFFECT,
    ATTR_HS_COLOR,
    ColorMode,
    LightEntity,
    LightEntityFeature,
)
from homeassistant.const import STATE_OFF, STATE_ON, STATE_UNAVAILABLE
from homeassistant.core import Context, HomeAssistant, ServiceCall, State
from homeassistant.exceptions import HomeAssistantError
from homeassistant.helpers import entity_registry as er
from pytest_homeassistant_custom_component.common import async_fire_time_changed_exact

import custom_components.vmc_master  # noqa: F401  # prima delle fixture (vedi conftest)
from custom_components.vmc_master.nativa.assemblaggio import aggiungi_con_piattaforme
from custom_components.vmc_master.nativa.segnale import (
    DATI_SEGNALI,
    GIALLO,
    IN_ATTESA,
    IN_PAUSA,
    NOME_LAMPADINA,
    NOTIFICA_NESSUNA,
    OGGETTO_IN_CORSO,
    OGGETTO_INVIO,
    OGGETTO_LAMPADINA,
    RILASCIO_SECONDI,
    RIPROVA_SECONDI,
    SITUAZIONI,
    SOLO_ALLERTE,
    USATA,
    VERDE,
    VIOLA,
    SegnaleLuminoso,
    entity_id,
    fotografia,
)
from tests.test_v101_voce_notifiche import _ricorda
from tests.test_v103_segnale_luminoso import (  # noqa: F401  (banco: fixture)
    CUCINA,
    FINE,
    IN_CORSO,
    INVIO,
    IP,
    LAMPADINA,
    RIMETTI_SALOTTO,
    SALOTTO,
    SALOTTO_ACCESO,
    STATI,
    _avanza,
    _colore,
    _dati,
    _lampadina,
    _ora,
    _ricorda_impostazioni,
    _scegli,
    _scegli_doppione,
    _segnale_acceso,
    _servizi_luce,
    _servizio,
    _testo,
    _vmc,
    banco,
)

RADICE = Path(__file__).resolve().parents[1]
SCHEDA = RADICE / "custom_components/vmc_master/nativa/scheda_nativa.txt"
SPIE = ("0", "1", "2", "3", "4", "notturna", "iperventilazione", "freecooling")
"""Le 8 spie velocità delle condizioni della scheda (prima card dell'intestazione)."""
VELOCITA_TUTTE = (
    "Velocità 0", "Velocità 1", "Velocità 2", "Velocità 3", "Velocità 4", "Notturna",
    "Iperventilazione", "Free Heating", "Free Cooling", "Free Cool./Heat.", "Non disponibile",
)
LED_TUTTI = ("grigio", "bianco", "giallo", "giallo lento", "rosso", "blu")
# che cosa mostra la lampadina con ogni gif di intestazione: la voce 22 del Pannello
# Informazioni (LED fisso, che respira o lampeggiante; il colore del flusso) e il README
# («verde: nessuna allerta; azzurro: Umidità; rosso: CO₂/VOC; giallo...; viola lampeggiante»,
# bianco lampeggiante fino alla 10.3.4)
GIF_SITUAZIONE = {
    "ferma_off_line": "Viola, lampeggio veloce",
    "ferma_normale": "Verde, respiro lento",
    "ferma_allerta": "Giallo, lampeggio veloce",
    "ferma_allerta_lenta": "Giallo, respiro lento",
    "normale": "Verde fisso",
    "umidita": "Azzurro fisso",
    "inquinanti": "Rosso fisso",
    "allerta": "Giallo fisso",
}
PER_SITUAZIONE = {situazione.nome: chiave for chiave, situazione in SITUAZIONI.items()}


def _spia(spia: str, nome: str = "prova") -> str:
    return f"binary_sensor.vmc_{nome}_spia_velocita_{spia}"


def _spie_spente(hass: HomeAssistant, nome: str = "prova") -> None:
    for spia in SPIE:
        hass.states.async_set(_spia(spia, nome), STATE_OFF)


def _della(dominio: str, oggetto: str, nome: str = "seconda") -> str:
    return entity_id(dominio, oggetto, nome)


def _seconda(hass: HomeAssistant) -> str:
    return hass.states.get(_della("sensor", OGGETTO_IN_CORSO)).state


def _segnale(hass: HomeAssistant, nome: str) -> SegnaleLuminoso:
    return next(s for s in hass.data[DATI_SEGNALI] if s.nome == nome)


async def _avanza_esatto(hass: HomeAssistant, freezer, secondi: float) -> None:
    """Come ``_avanza`` ma senza i 0,5 s in più di ``async_fire_time_changed``: i conti
    alla rovescia scattano all'istante esatto."""
    freezer.tick(timedelta(seconds=secondi))
    async_fire_time_changed_exact(hass)
    await hass.async_block_till_done()
    await hass.async_block_till_done()  # la prima chiamata di un ritmo appena partito


# ------------------------------------------------------- la gif della scheda (indipendente)
@functools.cache
def _intestazioni(nome: str = "prova") -> tuple[tuple[str, tuple[Any, ...]], ...]:
    """Le gif di intestazione della scheda nativa con le condizioni di tutte le card
    «conditional» che le contengono (nell'ordine della scheda), per la VMC ``nome``."""

    class Caricatore(yaml.SafeLoader):
        pass

    def qualsiasi(loader: yaml.SafeLoader, _suffisso: str, nodo: yaml.Node) -> Any:
        if isinstance(nodo, yaml.ScalarNode):
            return loader.construct_scalar(nodo)
        if isinstance(nodo, yaml.SequenceNode):
            return loader.construct_sequence(nodo)
        return loader.construct_mapping(nodo)  # type: ignore[arg-type]

    Caricatore.add_multi_constructor("!", qualsiasi)
    testo = SCHEDA.read_text(encoding="utf-8").replace("vmc_master_", f"vmc_{nome}_")
    voci: list[tuple[str, tuple[Any, ...]]] = []

    def cammina(nodo: Any, condizioni: tuple[Any, ...]) -> None:
        if isinstance(nodo, dict):
            if nodo.get("type") == "conditional":
                condizioni = (*condizioni, *(nodo.get("conditions") or ()))
            testata = nodo.get("header")
            if isinstance(testata, dict) and "Intestazione/" in str(testata.get("image", "")):
                gif = testata["image"].split("/")[-1].split("?")[0].removesuffix(".webp")
                voci.append((gif, condizioni))
            for chiave, valore in nodo.items():
                if chiave != "conditions":
                    cammina(valore, condizioni)
        elif isinstance(nodo, list):
            for valore in nodo:
                cammina(valore, condizioni)

    cammina(yaml.load(testo, Loader=Caricatore), ())  # noqa: S506  (SafeLoader)
    assert len(voci) == 25, len(voci)
    return tuple(voci)


def _vale(condizione: dict[str, Any], hass: HomeAssistant) -> bool:
    tipo = condizione.get("condition", "state")
    if tipo in ("and", "or"):
        esiti = [_vale(c, hass) for c in condizione["conditions"]]
        return all(esiti) if tipo == "and" else any(esiti)
    assert tipo == "state", condizione
    stato = hass.states.get(condizione["entity"])
    attuale = STATE_UNAVAILABLE if stato is None else stato.state  # come il frontend
    voluto = condizione.get("state", condizione.get("state_not"))
    voluti = [str(v) for v in (voluto if isinstance(voluto, list) else [voluto])]
    return (attuale in voluti) == ("state" in condizione)


def _gif(hass: HomeAssistant) -> list[str]:
    """Le gif di intestazione che la scheda mostra adesso."""
    return [
        gif for gif, condizioni in _intestazioni() if all(_vale(c, hass) for c in condizioni)
    ]


def _situazione_della_gif(gif: str) -> str:
    return GIF_SITUAZIONE.get(gif) or GIF_SITUAZIONE[gif.split("_")[0]]


# ------------------------------------------------------------ 1. ripristino dopo il Black-Out
@pytest.mark.parametrize("spia", SPIE)
async def test_ripristino_dopo_black_out_come_la_gif(
    hass: HomeAssistant, banco, freezer, spia: str
) -> None:
    """VMC di nuovo ON-Line, ripristino della velocità in uso prima del Black-Out (una spia
    velocità accesa, Stato LED «bianco», velocità leggibile): la scheda mostra la gif
    ferma_off_line e la lampadina il viola lampeggiante (60 %, 6 %; bianco fino alla 10.3.4); finito il ripristino
    (spia spenta) la gif normale e il verde fisso. 10.3.1: verde fisso per tutto il
    ripristino."""
    hass.states.async_set(IP, "ON-Line")
    _spie_spente(hass)
    _segnale, chiamate = await _segnale_acceso(hass, banco, freezer, "bianco", "Velocità 1")
    assert [_situazione_della_gif(g) for g in _gif(hass)] == [_testo(hass)] == ["Verde fisso"]
    hass.states.async_set(_spia(spia), STATE_ON)
    await hass.async_block_till_done()
    assert _gif(hass) == ["ferma_off_line"]
    assert _testo(hass) == "Viola, lampeggio veloce"
    assert _dati(chiamate)[-1] == _colore(VIOLA, 60)
    await _avanza(hass, freezer, 0.5)
    assert _dati(chiamate)[-1] == _colore(VIOLA, 6)
    hass.states.async_set(_spia(spia), STATE_OFF)
    await hass.async_block_till_done()
    assert [_situazione_della_gif(g) for g in _gif(hass)] == [_testo(hass)] == ["Verde fisso"]
    assert _dati(chiamate)[-1] == _colore(VERDE, 60)


async def test_ripristino_dopo_black_out_solo_allerte(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Con «Solo Allerte» il viola lampeggiante della gif ferma_off_line è un'allerta: la
    lampadina lampeggia durante il ripristino e poi torna com'era. 10.3.1: «In attesa di
    un'allerta» per tutto il ripristino (la lampadina com'era)."""
    hass.states.async_set(IP, "ON-Line")
    _spie_spente(hass)
    _segnale, chiamate = await _segnale_acceso(hass, banco, freezer, "bianco", "Velocità 1")
    await _scegli(hass, STATI, SOLO_ALLERTE)
    assert _testo(hass) == IN_ATTESA
    assert _dati(chiamate)[-1] == RIMETTI_SALOTTO
    hass.states.async_set(_spia("0"), STATE_ON)
    await hass.async_block_till_done()
    assert _testo(hass) == "Viola, lampeggio veloce"
    assert _dati(chiamate)[-1] == _colore(VIOLA, 60)
    hass.states.async_set(_spia("0"), STATE_OFF)
    await hass.async_block_till_done()
    assert _testo(hass) == IN_ATTESA
    assert _dati(chiamate)[-1] == RIMETTI_SALOTTO


async def test_lampadina_come_la_gif_in_ogni_combinazione(
    hass: HomeAssistant, banco
) -> None:
    """Controllo di classe: per ogni Stato LED × velocità × spie velocità (tutte spente o una
    accesa) con la VMC ON-Line e OFF-Line (anche con il LED non ancora «grigio»: lo stesso
    istante del Black-Out), dove la scheda mostra UNA gif la situazione del motore è quella
    della gif. Le 16 combinazioni senza gif (VMC ON-Line, spie spente) sono quelle che la
    regola del LED non produce. 10.3.1: 935 combinazioni diverse (440 con la VMC ON-Line e
    una spia accesa, 495 con la VMC OFF-Line: i 5 LED diversi da «grigio» × 11 velocità)."""
    segnale = await banco()
    uguali, diverse, senza_gif = 0, [], 0
    for ip in ("ON-Line", "OFF-Line"):
        for accesa in (None, *SPIE):
            for led in LED_TUTTI:
                for velocita in VELOCITA_TUTTE:
                    hass.states.async_set(IP, ip)
                    _spie_spente(hass)
                    if accesa is not None:
                        hass.states.async_set(_spia(accesa), STATE_ON)
                    _vmc(hass, led, velocita)
                    gif = _gif(hass)
                    if not gif:
                        senza_gif += 1
                        continue
                    assert len(gif) == 1, (ip, accesa, led, velocita, gif)
                    motore = SITUAZIONI[segnale._chiave()].nome  # noqa: SLF001
                    if motore == _situazione_della_gif(gif[0]):
                        uguali += 1
                    else:
                        diverse.append((ip, accesa, led, velocita, gif[0], motore))
    assert diverse == []
    assert (uguali, senza_gif) == (50 + 8 * 66 + 9 * 6 * 11, 16)


async def test_vmc_off_line_prima_del_led(hass: HomeAssistant, banco, freezer) -> None:
    """Status VMC OFF-Line con lo Stato LED Interfaccia ancora «bianco» (nello stesso istante
    il LED diventa «grigio»): la scheda mostra già la gif ferma_off_line (prima card: Status
    VMC OFF-Line) e la lampadina il viola lampeggiante. Prima il colore del LED: con «Solo
    Allerte», durante il ripristino dopo un Black-Out, la lampadina tornava com'era e subito
    dopo si fotografava di nuovo (simulatore, scenari N|N3|s3|F|B e N|N3|s4|F|R)."""
    hass.states.async_set(IP, "ON-Line")
    _spie_spente(hass)
    _segnale, chiamate = await _segnale_acceso(hass, banco, freezer, "bianco", "Velocità 4")
    hass.states.async_set(IP, "OFF-Line")
    await hass.async_block_till_done()
    assert _gif(hass) == ["ferma_off_line"]
    assert _testo(hass) == "Viola, lampeggio veloce"
    assert _dati(chiamate)[-1] == _colore(VIOLA, 60)


# ---------------------------------------------------------------- 2. qualsiasi errore
def _luce_che_non_risponde(
    hass: HomeAssistant, errore: type[BaseException], quante: int, servizio: str = ""
) -> list[ServiceCall]:
    """``light.*`` finti: le prime ``quante`` chiamate (del ``servizio``, se dato) non
    riescono con ``errore``; le altre accendono o spengono la lampadina con il contesto della
    chiamata."""
    chiamate: list[ServiceCall] = []
    fallite: list[ServiceCall] = []

    async def luce(chiamata: ServiceCall) -> None:
        chiamate.append(chiamata)
        if (not servizio or chiamata.service == servizio) and len(fallite) < quante:
            fallite.append(chiamata)
            raise errore("la lampadina non risponde")
        attuale = hass.states.get(chiamata.data["entity_id"])
        hass.states.async_set(
            chiamata.data["entity_id"],
            STATE_ON if chiamata.service == "turn_on" else STATE_OFF,
            dict(attuale.attributes) if attuale is not None else {},
            context=chiamata.context,
        )

    for nome in ("turn_on", "turn_off"):
        hass.services.async_register("light", nome, luce)
    return chiamate


@pytest.mark.parametrize("errore", [TimeoutError, ConnectionError, RuntimeError])
async def test_errore_qualsiasi_si_riprova(
    hass: HomeAssistant,
    banco,
    freezer,
    caplog: pytest.LogCaptureFixture,
    errore: type[Exception],
) -> None:
    """La lampadina non risponde con un errore che non è HomeAssistantError: la chiamata si
    ripete dopo ``RIPROVA_SECONDI`` finché riesce, con un solo avviso nel registro (con il
    tipo dell'errore). 10.3.1: nessun nuovo tentativo (l'errore usciva dal task)."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    chiamate = _luce_che_non_risponde(hass, errore, 2)
    _lampadina(hass, stato=STATE_OFF)
    _vmc(hass, "bianco", "Velocità 1")
    await banco()
    await _scegli(hass, LAMPADINA, SALOTTO)
    await _servizio(hass, "switch", "turn_on", INVIO)
    assert len(chiamate) == 1
    await _avanza(hass, freezer, RIPROVA_SECONDI)
    assert len(chiamate) == 2
    await _avanza(hass, freezer, RIPROVA_SECONDI)
    assert _dati(chiamate) == [_colore(VERDE, 60)] * 3
    assert hass.states.get(SALOTTO).state == STATE_ON
    await _avanza(hass, freezer, 3 * RIPROVA_SECONDI)
    assert len(chiamate) == 3
    avvisi = [r.getMessage() for r in caplog.records if "Segnale Luminoso" in r.getMessage()]
    assert avvisi == [
        "VMC prova: Segnale Luminoso, light.turn_on su light.salotto non riuscito: la"
        f" lampadina non risponde ({errore.__name__})"
    ]


async def test_errore_qualsiasi_sulla_rimessa(hass: HomeAssistant, banco, freezer) -> None:
    """Due VMC sul salotto; la «prova» spegne Invio e lo spegnimento non riesce la prima
    volta con un TimeoutError: la chiamata finisce lo stesso (``_rimettendo`` torna vuoto),
    la fotografia «spenta» resta e si riprova dopo ``RIPROVA_SECONDI``; spento il salotto,
    ``RILASCIO_SECONDI`` dopo lo prende la «seconda». 10.3.1: il conto non scendeva più,
    nessun nuovo tentativo, la «seconda» restava «usata da un'altra VMC» per sempre."""
    freezer.move_to(_ora(10) + timedelta(seconds=20))
    chiamate = _luce_che_non_risponde(hass, TimeoutError, 1, "turn_off")
    _lampadina(hass, **SALOTTO_ACCESO)
    _vmc(hass, "bianco", "Velocità 1")
    hass.states.async_set(
        "sensor.vmc_seconda_status_ventola_lettura_codice_interpretato_interfaccia",
        "Velocità 0",
    )
    hass.states.async_set("sensor.vmc_seconda_stato_led_interfaccia", "giallo")
    prova = await banco()
    await banco("seconda")
    for nome in ("prova", "seconda"):
        await _scegli_doppione(hass, _della("select", OGGETTO_LAMPADINA, nome), SALOTTO)
        await _servizio(hass, "switch", "turn_on", _della("switch", OGGETTO_INVIO, nome))
    await _servizio(hass, "switch", "turn_off", INVIO)
    assert _dati(chiamate)[-1] == ("turn_off", {"entity_id": SALOTTO})
    assert prova._rimettendo == {}  # noqa: SLF001
    assert prova.fotografia == {"entity_id": SALOTTO, "acceso": False}
    assert _seconda(hass) == USATA
    await _avanza_esatto(hass, freezer, RIPROVA_SECONDI)
    assert _dati(chiamate)[-2:] == [("turn_off", {"entity_id": SALOTTO})] * 2
    assert hass.states.get(SALOTTO).state == STATE_OFF
    assert _seconda(hass) == USATA
    await _avanza_esatto(hass, freezer, RILASCIO_SECONDI)
    assert _seconda(hass) == "Giallo, lampeggio veloce"
    assert _dati(chiamate)[-1] == _colore(GIALLO, 60)


# ------------------------------------------------------ 3. una lampadina, una VMC: il passaggio
async def _due_vmc_sul_salotto(hass: HomeAssistant, banco, freezer) -> list[ServiceCall]:
    """Alle 10:00:20 la «prova» (verde fisso) tiene il salotto, la «seconda» (ferma con
    un'allerta: giallo, lampeggio veloce) l'ha scelto anche lei."""
    freezer.move_to(_ora(10) + timedelta(seconds=20))
    chiamate = _servizi_luce(hass)
    _lampadina(hass, **SALOTTO_ACCESO)
    _vmc(hass, "bianco", "Velocità 1")
    hass.states.async_set(
        "sensor.vmc_seconda_status_ventola_lettura_codice_interpretato_interfaccia",
        "Velocità 0",
    )
    hass.states.async_set("sensor.vmc_seconda_stato_led_interfaccia", "giallo")
    await banco()
    await banco("seconda")
    for nome in ("prova", "seconda"):
        await _scegli_doppione(hass, _della("select", OGGETTO_LAMPADINA, nome), SALOTTO)
        await _servizio(hass, "switch", "turn_on", _della("switch", OGGETTO_INVIO, nome))
    assert _seconda(hass) == USATA
    return chiamate


async def test_passaggio_quando_la_prima_sceglie_un_altra_lampadina(
    hass: HomeAssistant, banco, freezer
) -> None:
    """La «prova» sceglie la cucina: il salotto torna com'era e ``RILASCIO_SECONDI`` dopo lo
    prende la «seconda». 10.3.1: la «prova» ricordava solo la cucina e la «seconda» aspettava
    il ricontrollo del minuto (alle 10:01:00, 40 s dopo)."""
    chiamate = await _due_vmc_sul_salotto(hass, banco, freezer)
    _lampadina(hass, CUCINA, stato=STATE_OFF)
    await hass.async_block_till_done()
    await _scegli(hass, LAMPADINA, CUCINA)
    assert _dati(chiamate)[-2:] == [RIMETTI_SALOTTO, _colore(VERDE, 60, lampadina=CUCINA)]
    await _avanza_esatto(hass, freezer, RILASCIO_SECONDI - 0.1)
    assert _seconda(hass) == USATA
    await _avanza_esatto(hass, freezer, 0.1)
    assert _seconda(hass) == "Giallo, lampeggio veloce"
    assert _dati(chiamate)[-1] == _colore(GIALLO, 60)


async def test_passaggio_quando_la_prima_viene_tolta_in_pausa(
    hass: HomeAssistant, banco, freezer
) -> None:
    """La «prova» in pausa (salotto spento a mano) viene tolta (``lascia``): nessuna chiamata
    (il salotto è già come lo vuole chi l'ha spento), la «seconda» lo prende subito.
    10.3.1: dopo il ricontrollo del minuto (40 s)."""
    chiamate = await _due_vmc_sul_salotto(hass, banco, freezer)
    hass.states.async_set(SALOTTO, STATE_OFF, {"supported_color_modes": ["hs"]}, context=Context())
    await hass.async_block_till_done()
    prova = _segnale(hass, "prova")
    assert prova.pausa == (SALOTTO, "bianco")
    fatte = len(chiamate)
    prova.lascia()
    await _avanza_esatto(hass, freezer, 0)
    assert _seconda(hass) == "Giallo, lampeggio veloce"
    assert _dati(chiamate)[fatte:] == [_colore(GIALLO, 60)]
    assert prova not in hass.data[DATI_SEGNALI]


async def test_vmc_tolta_tiene_la_lampadina_fino_al_rilascio(
    hass: HomeAssistant, banco, freezer
) -> None:
    """La «prova» viene tolta mentre mostra il verde: il salotto torna com'era e la «prova»
    lo tiene ancora ``RILASCIO_SECONDI`` dopo la fine della chiamata (il tempo che la
    lampadina dica il suo stato nuovo), poi lo prende la «seconda» e la «prova» esce
    dall'elenco dei segnali, senza conti alla rovescia rimasti. 10.3.1: la «seconda» lo
    prendeva al primo cambio della lampadina, anche prima che la chiamata finisse."""
    chiamate = await _due_vmc_sul_salotto(hass, banco, freezer)
    prova = _segnale(hass, "prova")
    prova.lascia()
    await hass.async_block_till_done()
    assert _dati(chiamate)[-1] == RIMETTI_SALOTTO
    assert _seconda(hass) == USATA
    assert prova in hass.data[DATI_SEGNALI]
    await _avanza_esatto(hass, freezer, RILASCIO_SECONDI - 0.1)
    assert _seconda(hass) == USATA
    await _avanza_esatto(hass, freezer, 0.1)
    assert _seconda(hass) == "Giallo, lampeggio veloce"
    assert prova not in hass.data[DATI_SEGNALI]
    assert prova._rilasci == set() and prova._rimettendo == {}  # noqa: SLF001
    # tolta due volte (per esempio ricaricata e poi eliminata): niente da fare
    fatte = len(chiamate)
    prova.lascia()
    await _avanza(hass, freezer, 3)
    assert len(chiamate) > fatte  # solo il lampeggio della «seconda»
    assert {tuple(c.data["rgb_color"]) for c in chiamate[fatte:]} == {GIALLO}


# ----------------------------------------------- 4. lampadina lasciata mentre non è disponibile
class LampadinaVera(LightEntity):
    """Una lampadina a colori come quelle delle integrazioni: i servizi light.* passano dal
    livello di Home Assistant (conversione rgb → hs, entità non disponibili saltate)."""

    _attr_should_poll = False
    _attr_supported_color_modes = {ColorMode.HS, ColorMode.COLOR_TEMP}
    _attr_supported_features = LightEntityFeature.EFFECT | LightEntityFeature.TRANSITION
    _attr_effect_list = ["off", "notte"]
    _attr_min_color_temp_kelvin = 2000
    _attr_max_color_temp_kelvin = 6500

    def __init__(self, oggetto: str, acceso: bool) -> None:
        self._attr_unique_id = f"prova_{oggetto}"
        self.entity_id = f"light.{oggetto}"
        self._attr_name = oggetto
        self._attr_is_on = acceso
        self._attr_color_mode = ColorMode.HS
        self._attr_hs_color = (30.0, 50.0)
        self._attr_brightness = 128
        self._attr_effect = "off"
        self.chiamate: list[tuple[str, dict[str, Any]]] = []

    async def async_turn_on(self, **kwargs: Any) -> None:
        self.chiamate.append(("turn_on", kwargs))
        if ATTR_HS_COLOR in kwargs:
            self._attr_hs_color = tuple(kwargs[ATTR_HS_COLOR])
            self._attr_color_mode = ColorMode.HS
        if ATTR_COLOR_TEMP_KELVIN in kwargs:
            self._attr_color_temp_kelvin = kwargs[ATTR_COLOR_TEMP_KELVIN]
            self._attr_color_mode = ColorMode.COLOR_TEMP
        if ATTR_BRIGHTNESS in kwargs:
            self._attr_brightness = kwargs[ATTR_BRIGHTNESS]
        if ATTR_EFFECT in kwargs:
            self._attr_effect = kwargs[ATTR_EFFECT]
        self._attr_is_on = True
        self.async_write_ha_state()

    async def async_turn_off(self, **kwargs: Any) -> None:
        self.chiamate.append(("turn_off", kwargs))
        self._attr_is_on = False
        self.async_write_ha_state()

    def disponibile(self, si: bool) -> None:
        self._attr_available = si
        self.async_write_ha_state()


async def _lampadine_vere(hass: HomeAssistant) -> tuple[LampadinaVera, LampadinaVera]:
    """Il salotto acceso (arancio tenue al 50 %) e la cucina spenta."""
    salotto, cucina = LampadinaVera("salotto", True), LampadinaVera("cucina", False)
    aggiungi = await aggiungi_con_piattaforme(hass)
    await aggiungi("light", [salotto, cucina])
    await hass.async_block_till_done()
    return salotto, cucina


def _com_era(hass: HomeAssistant, lampadina: str = SALOTTO) -> tuple[Any, ...]:
    stato = hass.states.get(lampadina)
    return stato.state, stato.attributes["brightness"], tuple(stato.attributes["hs_color"])


COM_ERA = (STATE_ON, 128, (30.0, 50.0))


async def _verde_sul_salotto(hass: HomeAssistant, banco, freezer):
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    salotto, cucina = await _lampadine_vere(hass)
    _vmc(hass, "bianco", "Velocità 1")
    segnale = await banco()
    await _scegli(hass, LAMPADINA, SALOTTO)
    await _servizio(hass, "switch", "turn_on", INVIO)
    assert hass.states.get(SALOTTO).attributes["brightness"] == 153
    foto = segnale.fotografia
    assert foto is not None and foto["brightness"] == 128
    return segnale, salotto, cucina, foto


async def test_cambio_lampadina_mentre_quella_di_prima_manca(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Il salotto mostra il verde; la sua presa si spegne (non disponibile) e intanto si
    sceglie la cucina: la fotografia del salotto resta in attesa (anche nei dati di
    ripristino) e, quando il salotto torna (con il verde che ricordava), torna com'era.
    10.3.1: la chiamata al salotto non disponibile (saltata da Home Assistant) cancellava la
    fotografia e il salotto restava verde."""
    segnale, salotto, _cucina, foto = await _verde_sul_salotto(hass, banco, freezer)
    salotto.disponibile(False)
    await hass.async_block_till_done()
    await _scegli(hass, LAMPADINA, CUCINA)
    assert _testo(hass) == "Verde fisso"
    assert segnale.in_attesa == {SALOTTO: foto}
    salvati = segnale._entita[7].extra_restore_state_data.as_dict()  # noqa: SLF001
    assert salvati["in_attesa"] == [foto]
    salotto.disponibile(True)
    await hass.async_block_till_done()
    assert _com_era(hass) == COM_ERA
    assert segnale.in_attesa == {}
    await _avanza(hass, freezer, 15)
    assert _com_era(hass) == COM_ERA


async def test_lampadina_in_attesa_scelta_di_nuovo(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Il salotto non disponibile, scelta la cucina e poi di nuovo il salotto: la sua
    fotografia in attesa torna la fotografia del segnale (non quella del verde che il
    salotto ricorda); a fine fascia il salotto torna com'era. 10.3.1: tornava verde."""
    segnale, salotto, _cucina, foto = await _verde_sul_salotto(hass, banco, freezer)
    salotto.disponibile(False)
    await hass.async_block_till_done()
    await _scegli(hass, LAMPADINA, CUCINA)
    await _scegli(hass, LAMPADINA, SALOTTO)
    assert segnale.fotografia == foto and segnale.in_attesa == {}
    salotto.disponibile(True)
    await hass.async_block_till_done()
    assert _testo(hass) == "Verde fisso"
    await _servizio(hass, "time", "set_value", FINE, time="10:00:00")
    assert _com_era(hass) == COM_ERA


async def test_rimessa_non_riuscita_di_una_lampadina_non_piu_scelta(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Scelta la cucina, la chiamata che rimette il salotto non riesce (due volte: al cambio
    e al nuovo controllo dopo il verde della cucina): la sua fotografia resta in attesa e si
    riprova dopo ``RIPROVA_SECONDI``. 10.3.1: con il segnale già sulla cucina la fotografia
    del salotto si perdeva (nessun nuovo tentativo, il salotto restava verde)."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    chiamate = _luce_che_non_risponde(hass, HomeAssistantError, 2, "turn_off")
    _lampadina(hass, stato=STATE_OFF)
    _lampadina(hass, CUCINA, stato=STATE_OFF)
    _vmc(hass, "bianco", "Velocità 1")
    segnale = await banco()
    await _scegli(hass, LAMPADINA, SALOTTO)
    await _servizio(hass, "switch", "turn_on", INVIO)
    await _scegli(hass, LAMPADINA, CUCINA)
    spegni = ("turn_off", {"entity_id": SALOTTO})
    assert _dati(chiamate)[1:] == [spegni, _colore(VERDE, 60, lampadina=CUCINA), spegni]
    assert segnale.in_attesa == {SALOTTO: {"entity_id": SALOTTO, "acceso": False}}
    assert hass.states.get(SALOTTO).state == STATE_ON
    await _avanza_esatto(hass, freezer, RIPROVA_SECONDI)
    assert _dati(chiamate)[4:] == [spegni]
    assert hass.states.get(SALOTTO).state == STATE_OFF
    assert segnale.in_attesa == {}


async def test_fotografia_in_attesa_dopo_il_riavvio(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Le fotografie in attesa salvate tornano dopo un riavvio (solo quelle valide): la
    cucina, non disponibile all'avvio, torna com'era appena torna disponibile."""
    freezer.move_to(_ora(10))
    chiamate = _servizi_luce(hass)
    _ricorda_impostazioni(hass)
    foto = fotografia(CUCINA, State(CUCINA, STATE_ON, SALOTTO_ACCESO))
    _ricorda(
        hass,
        State(IN_CORSO, "Rosso fisso"),
        {"fotografia": None, "in_attesa": [foto, {"entity_id": "switch.x", "acceso": True}]},
    )
    _lampadina(hass, CUCINA, stato=STATE_UNAVAILABLE)
    _lampadina(hass)
    _vmc(hass, "rosso")
    segnale = await banco()
    assert segnale.in_attesa == {CUCINA: foto}
    assert _dati(chiamate) == [_colore((255, 0, 0), 35)]
    _lampadina(hass, CUCINA, stato=STATE_ON, rgb_color=(255, 0, 0))
    await hass.async_block_till_done()
    assert _dati(chiamate)[-1] == (
        "turn_on",
        {"entity_id": CUCINA, "brightness": 128, "hs_color": [30.0, 50.0], "effect": "notte"},
    )
    assert segnale.in_attesa == {}


# ------------------------------------------------------------ 5. lampadina rinominata
async def test_fotografia_durante_la_rimessa(hass: HomeAssistant, banco, freezer) -> None:
    """«Solo Allerte»: un'allerta finisce e un'altra parte nello stesso istante, prima che la
    chiamata che rimette il salotto com'era arrivi alla lampadina: la fotografia nuova è
    quella che si sta rimettendo (non il colore dell'allerta finita) e, finite le allerte, il
    salotto torna com'era. Prima: la fotografia del rosso e il salotto rimesso rosso."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    await _lampadine_vere(hass)
    _vmc(hass, "bianco", "Velocità 1")
    segnale = await banco()
    await _scegli(hass, STATI, SOLO_ALLERTE)
    await _scegli(hass, LAMPADINA, SALOTTO)
    await _servizio(hass, "switch", "turn_on", INVIO)
    assert _testo(hass) == IN_ATTESA
    assert _com_era(hass) == COM_ERA
    _vmc(hass, "rosso", "Velocità 1")
    await hass.async_block_till_done()
    assert _com_era(hass)[:2] == (STATE_ON, 153)  # il rosso al 60 %
    _vmc(hass, "bianco", "Velocità 1")
    _vmc(hass, "giallo", "Velocità 1")
    await hass.async_block_till_done()
    assert segnale.fotografia is not None
    assert segnale.fotografia["brightness"] == 128
    assert _testo(hass) == "Giallo fisso"
    _vmc(hass, "bianco", "Velocità 1")
    await hass.async_block_till_done()
    assert _com_era(hass) == COM_ERA


def _rinomina(hass: HomeAssistant, vecchio: str, nuovo: str) -> None:
    er.async_get(hass).async_update_entity(vecchio, new_entity_id=nuovo)


async def test_lampadina_rinominata(hass: HomeAssistant, banco, freezer) -> None:
    """Il salotto rinominato nel registro delle entità (light.salotto → light.salotto_2)
    mentre mostra il verde: resta la lampadina scelta, con la sua fotografia, e il verde va
    al nome nuovo; a fine fascia torna com'era. 10.3.1: la scelta restava sul nome vecchio
    («Lampadina non disponibile») e, scelto il nome nuovo, la fotografia si perdeva."""
    segnale, _salotto, _cucina, foto = await _verde_sul_salotto(hass, banco, freezer)
    _rinomina(hass, SALOTTO, "light.salotto_2")
    await hass.async_block_till_done()
    assert hass.states.get(SALOTTO) is None
    assert hass.states.get(LAMPADINA).state == "light.salotto_2"
    assert segnale.fotografia == {**foto, "entity_id": "light.salotto_2"}
    assert _testo(hass) == "Verde fisso"
    await _servizio(hass, "time", "set_value", FINE, time="10:00:00")
    assert _com_era(hass, "light.salotto_2") == COM_ERA


async def test_pausa_rinominata(hass: HomeAssistant, banco, freezer) -> None:
    """Il salotto spento a mano (pausa) e poi rinominato: la pausa resta, sul nome nuovo.
    Un'altra lampadina rinominata non cambia nulla."""
    segnale, _salotto, _cucina, _foto = await _verde_sul_salotto(hass, banco, freezer)
    await _servizio(hass, "light", "turn_off", SALOTTO)
    assert segnale.pausa == (SALOTTO, "bianco") and _testo(hass) == IN_PAUSA
    _rinomina(hass, CUCINA, "light.cucina_2")
    await hass.async_block_till_done()
    assert segnale.pausa == (SALOTTO, "bianco")
    _rinomina(hass, SALOTTO, "light.salotto_2")
    await hass.async_block_till_done()
    assert segnale.pausa == ("light.salotto_2", "bianco")
    assert hass.states.get(LAMPADINA).state == "light.salotto_2"
    assert _testo(hass) == IN_PAUSA
    assert hass.states.get("light.salotto_2").state == STATE_OFF


async def test_fotografia_in_attesa_rinominata(hass: HomeAssistant, banco, freezer) -> None:
    """La fotografia in attesa del salotto (non disponibile, scelta la cucina) segue il nome
    nuovo: quando il salotto rinominato torna disponibile torna com'era."""
    segnale, salotto, _cucina, foto = await _verde_sul_salotto(hass, banco, freezer)
    salotto.disponibile(False)
    await hass.async_block_till_done()
    await _scegli(hass, LAMPADINA, CUCINA)
    _rinomina(hass, SALOTTO, "light.salotto_2")
    await hass.async_block_till_done()
    assert segnale.in_attesa == {"light.salotto_2": {**foto, "entity_id": "light.salotto_2"}}
    assert hass.states.get(LAMPADINA).state == CUCINA
    salotto.disponibile(True)
    await hass.async_block_till_done()
    assert _com_era(hass, "light.salotto_2") == COM_ERA
    assert segnale.in_attesa == {}


# ------------------------------------------------------------------- 6. testo della notifica
def test_testo_della_notifica_senza_lampadine() -> None:
    """La notifica dice dove si sceglie la lampadina: la finestra «Opzioni - Segnale
    Luminoso» (il titolo della finestra nella scheda), riga «Seleziona Lampadina Segnale
    Luminoso». 10.3.1: «sceglierla in Opzioni»."""
    assert NOTIFICA_NESSUNA == (
        "Nessuna lampadina a colori in Home Assistant: aggiungere la lampadina smart a Home"
        " Assistant e poi sceglierla nella finestra «Opzioni - Segnale Luminoso»,"
        " «Seleziona Lampadina Segnale Luminoso»"
    )
    finestra, riga = re.findall(r"«([^»]+)»", NOTIFICA_NESSUNA)
    assert f"title: {finestra}\n" in SCHEDA.read_text(encoding="utf-8")
    assert riga == NOME_LAMPADINA


# ------------------------------------------------- 7. prova da capo a fondo indipendente
E2E = RADICE / "strumenti" / "simulatore" / "segnale_e2e.py"


def test_prova_da_capo_a_fondo_indipendente_dal_codice() -> None:
    """``strumenti/simulatore/segnale_e2e.py`` ricava l'atteso dalla gif della scheda, non dal
    codice provato: non legge ``SITUAZIONI``, ``chiave_situazione`` né il modulo
    ``nativa.segnale`` (la 10.3.1 sì, e dava ragione al codice anche durante il ripristino
    dopo il Black-Out), e la sua tabella gif -> testo è quella di queste prove."""
    sorgente = E2E.read_text(encoding="utf-8")
    assert re.findall(r"SITUAZIONI|chiave_situazione|nativa\.segnale", sorgente) == []
    tabella = dict(re.findall(r"^    '(\w+)': \('\w+', '\w+', '([^']+)'\),$", sorgente, re.MULTILINE))
    assert tabella == GIF_SITUAZIONE
    assert "PASSO = 0.25 " in sorgente
    assert "SOGLIA = 1.0 " in sorgente
