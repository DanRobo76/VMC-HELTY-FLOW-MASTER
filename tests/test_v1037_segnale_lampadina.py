"""10.3.7: il Segnale Luminoso, correzioni dell'audit della 10.3.5 (una lampadina e più VMC).

1. «Sì, viola come la gif» (decisione del proprietario): con la spia «Comando non eseguito
   all'interno del Calendario» accesa e la VMC ON-Line la scheda mostra in cima la gif
   ferma_off_line e la lampadina lampeggia viola («Viola, lampeggio veloce»); prima restava del
   colore dell'ultimo Stato LED letto. Controllo di classe su tutte le 2.376 combinazioni delle
   condizioni delle gif di intestazione (dalla scheda nativa, non dal codice provato).
2. Lampadina rinominata nel registro delle entità con due VMC che la usano (B2): lo scambio
   fra le VMC, la pausa e la fotografia non dipendono più dall'ordine di avvio delle VMC.
3. VMC eliminata mentre la lampadina non si può rimettere com'era (B3): la VMC eliminata la
   tiene finché la lampadina torna (o finché la chiamata riesce, ogni 10 s), poi la rimette
   com'era (prima restava viola per sempre).
4. Chiamata alla lampadina che non finisce mai (B4): dopo 10 s vale come non riuscita e si
   ripete ogni 10 s (prima la lampadina restava della VMC per sempre, anche tornata a
   rispondere). Controllo di classe sul sorgente: ogni chiamata ``light.*`` ha il tempo massimo.
5. La Prova (scelta del proprietario del 04-12-2026): il sensore «Segnale Luminoso in Corso»
   scrive a ogni passo «Prova in corso · » e il nome del passo («Prova in corso · Verde fisso»,
   … «Prova in corso · Viola, lampeggio veloce»), 3 s ciascuno; prima solo «Prova in corso».

Lampadine vere (``LampadinaVera``), registro delle entità vero, VMC nativa vera dove serve.
Ogni prova ``test_*`` non passa sulla 10.3.6 (main d86a356) e passa con la 10.3.7, tranne
quelle con «controllo» nel nome (passano su tutte e due).
"""

from __future__ import annotations

import ast
import asyncio
from datetime import timedelta
from pathlib import Path
from typing import Any

import pytest
from homeassistant.const import STATE_OFF, STATE_ON
from homeassistant.core import Event, EventStateChangedData, HomeAssistant, ServiceCall, callback
from homeassistant.exceptions import HomeAssistantError
from homeassistant.helpers import entity_registry as er
from homeassistant.helpers.event import async_track_state_change_event
from homeassistant.util import dt as dt_util
from pytest_homeassistant_custom_component.common import async_fire_time_changed_exact

import custom_components.vmc_master  # noqa: F401  # prima delle fixture (vedi conftest)
from custom_components.vmc_master.nativa import segnale as segnale_modulo
from custom_components.vmc_master.nativa.assemblaggio import aggiungi_con_piattaforme
from custom_components.vmc_master.nativa.segnale import (
    DATI_SEGNALI,
    IN_PAUSA,
    OGGETTO_IN_CORSO,
    OGGETTO_INVIO,
    OGGETTO_LAMPADINA,
    PROVA_SECONDI,
    RIPROVA_SECONDI,
    SITUAZIONI,
    SPENTO,
    USATA,
    VIOLA,
    entity_id,
)
from tests.nativa.passaggio.banco import aggiungi_e_avvia, voce
from tests.test_v103_segnale_luminoso import (  # noqa: F401  (banco: fixture)
    CUCINA,
    IN_CORSO,
    INVIO,
    IP,
    LAMPADINA,
    PROVA,
    SALOTTO,
    SALOTTO_ACCESO,
    _avanza,
    _colore,
    _dati,
    _lampadina,
    _ora,
    _scegli,
    _scegli_doppione,
    _segnale_acceso,
    _servizio,
    _testo,
    _vmc,
    banco,
)
from tests.test_v1032_segnale import (
    LED_TUTTI,
    SPIE,
    VELOCITA_TUTTE,
    LampadinaVera,
    _avanza_esatto,
    _gif,
    _situazione_della_gif,
    _spia,
)

CNE = "binary_sensor.vmc_prova_spia_calendario_comando_non_eseguito"
VIOLA_LAMPEGGIO = "Viola, lampeggio veloce"
COM_ERA = (STATE_ON, 128, (30.0, 50.0))


def _della(dominio: str, oggetto: str, nome: str = "seconda") -> str:
    return entity_id(dominio, oggetto, nome)


def _testo_di(hass: HomeAssistant, nome: str) -> str:
    return hass.states.get(_della("sensor", OGGETTO_IN_CORSO, nome)).state


def _com_e(hass: HomeAssistant, lampadina: str = SALOTTO) -> tuple[Any, ...]:
    stato = hass.states.get(lampadina)
    if stato.state != STATE_ON:
        return (stato.state,)
    return stato.state, stato.attributes["brightness"], tuple(stato.attributes["hs_color"])


def _spie(hass: HomeAssistant, cne: str = STATE_OFF, accesa: str | None = None) -> None:
    for spia in SPIE:
        hass.states.async_set(_spia(spia), STATE_ON if spia == accesa else STATE_OFF)
    hass.states.async_set(CNE, cne)


# ======================================= 1. «Comando non eseguito nel Calendario»: viola
async def test_lampadina_come_la_gif_in_cima_in_ogni_combinazione(
    hass: HomeAssistant, banco
) -> None:
    """Controllo di classe: Status VMC (ON-Line, OFF-Line) × spie velocità (tutte spente o una
    accesa) × spia «Comando non eseguito» (spenta, accesa) × 6 Stati LED × 11 velocità = 2.376
    combinazioni. Dove la scheda mostra almeno una gif la lampadina è quella in cima. Sulla
    10.3.6: 55 diverse, tutte con la spia accesa e la VMC ON-Line (audit 10.3.5, N4)."""
    segnale = await banco()
    uguali, diverse, senza_gif = 0, [], 0
    for ip in ("ON-Line", "OFF-Line"):
        for accesa in (None, *SPIE):
            for cne in (STATE_OFF, STATE_ON):
                for led in LED_TUTTI:
                    for velocita in VELOCITA_TUTTE:
                        hass.states.async_set(IP, ip)
                        _spie(hass, cne, accesa)
                        _vmc(hass, led, velocita)
                        if not (gif := _gif(hass)):
                            senza_gif += 1
                            continue
                        motore = SITUAZIONI[segnale._chiave()].nome  # noqa: SLF001
                        if motore == _situazione_della_gif(gif[0]):
                            uguali += 1
                        else:
                            diverse.append((ip, accesa, cne, led, velocita, gif, motore))
    assert diverse == []
    assert (uguali, senza_gif) == (2 * 9 * 2 * 6 * 11 - 16, 16)


@pytest.mark.parametrize(
    ("led", "velocita", "prima"),
    [("giallo", "Velocità 2", "Giallo fisso"), ("giallo", "Velocità 0", "Giallo, lampeggio veloce"),
     ("bianco", "Velocità 1", "Verde fisso")],
)
async def test_comando_non_eseguito_lampadina_viola(
    hass: HomeAssistant, banco, freezer, led: str, velocita: str, prima: str
) -> None:
    """La spia «Comando non eseguito all'interno del Calendario» si accende con la VMC ON-Line
    (la VMC risponde al Ping ma la velocità non si legge; Stato LED e velocità restano gli
    ultimi letti): la scheda mostra in cima ferma_off_line e la lampadina lampeggia viola dal
    60 % al 6 %, «Viola, lampeggio veloce»; spenta la spia torna il colore di prima."""
    hass.states.async_set(IP, "ON-Line")
    _spie(hass)
    _segnale_, chiamate = await _segnale_acceso(hass, banco, freezer, led, velocita)
    assert _testo(hass) == prima
    _spie(hass, cne=STATE_ON)
    await hass.async_block_till_done()
    assert _gif(hass)[0] == "ferma_off_line"
    assert _testo(hass) == VIOLA_LAMPEGGIO
    await _avanza(hass, freezer, 0.5)
    assert _dati(chiamate)[-2:] == [_colore(VIOLA, 60), _colore(VIOLA, 6)]
    _spie(hass)
    await hass.async_block_till_done()
    assert _testo(hass) == prima


async def test_controllo_comando_non_eseguito_con_la_vmc_off_line(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Controllo: con la VMC OFF-Line la lampadina è viola con la spia spenta e accesa."""
    hass.states.async_set(IP, "OFF-Line")
    _spie(hass, cne=STATE_ON)
    await _segnale_acceso(hass, banco, freezer, "grigio", "Non disponibile")
    assert _testo(hass) == VIOLA_LAMPEGGIO
    _spie(hass)
    await hass.async_block_till_done()
    assert _testo(hass) == VIOLA_LAMPEGGIO


# ============================================== 2. lampadina rinominata con due VMC
async def _due_vmc_salotto_vero(hass: HomeAssistant, banco, freezer, prima: str):
    """Il salotto vero (registro delle entità). Le VMC si avviano nell'ordine ``prima`` poi
    l'altra; la «prova» (verde fisso) tiene il salotto, la «seconda» (giallo, lampeggio) l'ha
    scelto dopo: «Lampadina usata da un'altra VMC»."""
    freezer.move_to(_ora(10) + timedelta(seconds=20))
    salotto, cucina = LampadinaVera("salotto", True), LampadinaVera("cucina", False)
    await (await aggiungi_con_piattaforme(hass))("light", [salotto, cucina])
    await hass.async_block_till_done()
    _vmc(hass, "bianco", "Velocità 1")
    hass.states.async_set(
        "sensor.vmc_seconda_status_ventola_lettura_codice_interpretato_interfaccia", "Velocità 0"
    )
    hass.states.async_set("sensor.vmc_seconda_stato_led_interfaccia", "giallo")
    for nome in (prima, "seconda" if prima == "prova" else "prova"):
        await banco(nome)
    for nome in ("prova", "seconda"):
        await _scegli_doppione(hass, _della("select", OGGETTO_LAMPADINA, nome), SALOTTO)
        await _servizio(hass, "switch", "turn_on", _della("switch", OGGETTO_INVIO, nome))
    assert _testo_di(hass, "prova") == "Verde fisso"
    assert _testo_di(hass, "seconda") == USATA
    return salotto


async def _rinomina(hass: HomeAssistant, freezer) -> None:
    er.async_get(hass).async_update_entity(SALOTTO, new_entity_id="light.salotto_2")
    await hass.async_block_till_done()
    await _avanza(hass, freezer, 2)


@pytest.mark.parametrize("prima", ["prova", "seconda"])
async def test_rinomina_con_due_vmc(hass: HomeAssistant, banco, freezer, prima: str) -> None:
    """Il salotto (della «prova», scelto anche dalla «seconda») rinominato nel registro: la
    «prova» lo tiene (verde), la «seconda» resta «usata», anche con la «seconda» avviata per
    prima (prima se lo scambiavano: la «seconda» lo prendeva e la «prova» diventava «usata»)."""
    await _due_vmc_salotto_vero(hass, banco, freezer, prima)
    await _rinomina(hass, freezer)
    assert (_testo_di(hass, "prova"), _testo_di(hass, "seconda")) == ("Verde fisso", USATA)


@pytest.mark.parametrize("prima", ["prova", "seconda"])
async def test_rinomina_con_due_vmc_fotografia(hass: HomeAssistant, banco, freezer, prima: str) -> None:
    """Dopo la rinomina finisce la fascia oraria di tutte e due le VMC: il salotto_2 torna com'era
    prima di ogni segnale (arancio tenue 128; prima restava verde 153 con la «seconda» avviata
    per prima)."""
    await _due_vmc_salotto_vero(hass, banco, freezer, prima)
    await _rinomina(hass, freezer)
    for nome in ("seconda", "prova"):
        await _servizio(hass, "time", "set_value", _della("time", "segnale_luminoso_end_time", nome),
                        time="10:00:00")
        await _avanza(hass, freezer, 3)
    assert _com_e(hass, "light.salotto_2") == COM_ERA


@pytest.mark.parametrize("prima", ["prova", "seconda"])
async def test_rinomina_in_pausa_con_due_vmc(hass: HomeAssistant, banco, freezer, prima: str) -> None:
    """Il salotto spento a mano (pausa della «prova») e poi rinominato: resta spento, la pausa
    resta della «prova» (prima la «seconda», avviata per prima, lo riaccendeva gialla)."""
    await _due_vmc_salotto_vero(hass, banco, freezer, prima)
    await _servizio(hass, "light", "turn_off", SALOTTO)
    assert _testo_di(hass, "prova") == IN_PAUSA
    await _rinomina(hass, freezer)
    assert hass.states.get("light.salotto_2").state == STATE_OFF
    assert (_testo_di(hass, "prova"), _testo_di(hass, "seconda")) == (IN_PAUSA, USATA)


# ================================================== 3. VMC eliminata: la lampadina torna
SCELTA_M = "select.vmc_master_selected_light_entity"
INVIO_M = "switch.vmc_master_segnale_luminoso"
IN_CORSO_M = "sensor.vmc_master_segnale_luminoso_in_corso"


async def _master_con_salotto(hass: HomeAssistant, freezer):
    """VMC «master» nativa (fuori linea: viola), salotto vero (arancio tenue 128) nel segnale."""
    freezer.move_to(_ora(10))
    master = voce("master")
    await aggiungi_e_avvia(hass, [master])
    salotto, cucina = LampadinaVera("salotto", True), LampadinaVera("cucina", False)
    await (await aggiungi_con_piattaforme(hass))("light", [salotto, cucina])
    await hass.async_block_till_done()
    await _scegli(hass, SCELTA_M, SALOTTO)
    await _servizio(hass, "switch", "turn_on", INVIO_M)
    assert hass.states.get(IN_CORSO_M).state == VIOLA_LAMPEGGIO
    await _avanza(hass, freezer, 0.3)
    return master, salotto


@pytest.mark.parametrize("expected_lingering_timers", [True])
async def test_vmc_eliminata_con_fotografia_in_attesa(hass: HomeAssistant, freezer, socket_enabled) -> None:
    """Il salotto senza corrente (la sua fotografia in attesa, scelta la cucina) e la VMC
    eliminata: la cucina torna com'era subito, il salotto appena torna (prima restava viola) e
    la VMC eliminata esce dall'elenco dei segnali."""
    master, salotto = await _master_con_salotto(hass, freezer)
    salotto.disponibile(False)
    await hass.async_block_till_done()
    await _scegli(hass, SCELTA_M, CUCINA)
    segnale = master.runtime_data.vmc.segnale
    assert set(segnale.in_attesa) == {SALOTTO}
    assert await hass.config_entries.async_remove(master.entry_id)
    await hass.async_block_till_done()
    assert hass.states.get(CUCINA).state == STATE_OFF
    assert segnale in hass.data[DATI_SEGNALI]
    salotto.disponibile(True)
    await hass.async_block_till_done()
    await _avanza(hass, freezer, 2)
    assert _com_e(hass) == COM_ERA
    assert segnale not in hass.data[DATI_SEGNALI]


@pytest.mark.parametrize("expected_lingering_timers", [True])
async def test_vmc_eliminata_con_lampadina_scelta_che_manca(hass: HomeAssistant, freezer, socket_enabled) -> None:
    """VMC eliminata mentre la lampadina scelta (salotto, viola) è senza corrente: quando torna,
    torna com'era (prima la fotografia restava nei dati di ripristino di una VMC che non c'è
    più e il salotto restava viola)."""
    master, salotto = await _master_con_salotto(hass, freezer)
    salotto.disponibile(False)
    await hass.async_block_till_done()
    assert await hass.config_entries.async_remove(master.entry_id)
    await hass.async_block_till_done()
    salotto.disponibile(True)
    await hass.async_block_till_done()
    await _avanza(hass, freezer, 2)
    assert _com_e(hass) == COM_ERA
    assert hass.data[DATI_SEGNALI] == []


@pytest.mark.parametrize("expected_lingering_timers", [True])
async def test_vmc_eliminata_rimessa_non_riuscita(hass: HomeAssistant, freezer, socket_enabled) -> None:
    """VMC eliminata mentre il salotto mostra il segnale, la chiamata che lo rimette non riesce
    una volta: si ripete dopo 10 s e il salotto torna com'era (prima nessun nuovo tentativo:
    restava viola)."""
    master, salotto = await _master_con_salotto(hass, freezer)
    originale, fallite = salotto.async_turn_on, []

    async def una_volta_no(**kwargs: Any) -> None:
        if tuple(kwargs.get("hs_color", ())) == (30.0, 50.0) and not fallite:
            fallite.append(kwargs)
            raise HomeAssistantError("non risponde")
        await originale(**kwargs)

    salotto.async_turn_on = una_volta_no  # type: ignore[method-assign]
    assert await hass.config_entries.async_remove(master.entry_id)
    await hass.async_block_till_done()
    assert fallite and _com_e(hass)[2] != (30.0, 50.0)
    await _avanza(hass, freezer, RIPROVA_SECONDI)
    await _avanza(hass, freezer, 2)
    assert _com_e(hass) == COM_ERA
    assert hass.data[DATI_SEGNALI] == []


@pytest.mark.parametrize("expected_lingering_timers", [True])
async def test_controllo_vmc_ricaricata_con_fotografia_in_attesa(
    hass: HomeAssistant, freezer, socket_enabled
) -> None:
    """Controllo: la VMC ricaricata con la lampadina scelta senza corrente: la VMC ricaricata riprende la
    fotografia (dati di ripristino) e quella di prima la lascia a lei; quando il salotto torna,
    il segnale riprende e a fine fascia il salotto torna com'era (arancio tenue 128)."""
    master, salotto = await _master_con_salotto(hass, freezer)
    salotto.disponibile(False)
    await hass.async_block_till_done()
    vecchio = master.runtime_data.vmc.segnale
    assert await hass.config_entries.async_reload(master.entry_id)
    await hass.async_block_till_done()
    nuovo = master.runtime_data.vmc.segnale
    assert nuovo is not vecchio and vecchio not in hass.data[DATI_SEGNALI]
    salotto.disponibile(True)
    await hass.async_block_till_done()
    await _avanza(hass, freezer, 1)
    assert hass.states.get(IN_CORSO_M).state == VIOLA_LAMPEGGIO
    await _servizio(hass, "time", "set_value", "time.vmc_master_segnale_luminoso_end_time",
                    time="10:00:00")
    await _avanza(hass, freezer, 1)
    assert _com_e(hass) == COM_ERA
    assert await hass.config_entries.async_unload(master.entry_id)
    await hass.async_block_till_done()


# ======================================== 4. una chiamata che non finisce mai (B4)
async def test_chiamata_che_non_finisce_mai_si_ripete(hass: HomeAssistant, banco, freezer) -> None:
    """Due VMC sul salotto; la «prova» spegne Invio e lo spegnimento non risponde mai (la
    chiamata resta in corso senza errore, l'integrazione l'ha persa); la lampadina risponde ai
    comandi dopo. Dopo 10 s la chiamata vale come non riuscita e si ripete 10 s dopo: il salotto
    si spegne e la «seconda» lo prende 1 s dopo. Prima la «prova» lo teneva per sempre e la
    «seconda» restava «Lampadina usata da un'altra VMC»."""
    freezer.move_to(_ora(10) + timedelta(seconds=20))
    persa = asyncio.Event()
    chiamate: list[ServiceCall] = []

    async def luce(chiamata: ServiceCall) -> None:
        chiamate.append(chiamata)
        if chiamata.service == "turn_off" and sum(c.service == "turn_off" for c in chiamate) == 1:
            await persa.wait()  # non arriva mai
        attuale = hass.states.get(chiamata.data["entity_id"])
        hass.states.async_set(
            chiamata.data["entity_id"],
            STATE_ON if chiamata.service == "turn_on" else STATE_OFF,
            dict(attuale.attributes),
            context=chiamata.context,
        )

    for nome in ("turn_on", "turn_off"):
        hass.services.async_register("light", nome, luce)
    _lampadina(hass, **SALOTTO_ACCESO)
    _vmc(hass, "bianco", "Velocità 1")
    hass.states.async_set(
        "sensor.vmc_seconda_status_ventola_lettura_codice_interpretato_interfaccia", "Velocità 0"
    )
    hass.states.async_set("sensor.vmc_seconda_stato_led_interfaccia", "giallo")
    prova = await banco()
    await banco("seconda")
    for nome in ("prova", "seconda"):
        await _scegli_doppione(hass, _della("select", OGGETTO_LAMPADINA, nome), SALOTTO)
        await _servizio(hass, "switch", "turn_on", _della("switch", OGGETTO_INVIO, nome))
    await hass.services.async_call("switch", "turn_off", {"entity_id": INVIO}, blocking=True)
    testi = []
    for _ in range(25):  # niente async_block_till_done: aspetterebbe la chiamata persa
        freezer.tick(timedelta(seconds=1))
        async_fire_time_changed_exact(hass)
        for _giro in range(50):
            await asyncio.sleep(0)
        testi.append(_testo_di(hass, "seconda"))
    persa.set()
    await hass.async_block_till_done()
    assert sum(c.service == "turn_off" for c in chiamate) == 2
    assert testi[:19] == [USATA] * 19
    assert testi[-1] == "Giallo, lampeggio veloce", testi
    assert prova._rimettendo == {} and prova.fotografia is None  # noqa: SLF001


def test_ogni_chiamata_alla_lampadina_ha_un_tempo_massimo() -> None:
    """B4, classe intera (la stessa classe di C2 della 10.3.1: una chiamata che non finisce mai
    tiene la lampadina): in ``nativa/segnale.py`` ogni chiamata ai servizi delle lampadine
    (``light.*``) è dentro ``async with asyncio.timeout(TEMPO_MASSIMO_SECONDI)``. Sulla 10.3.6
    l'unica chiamata (``_una_chiamata``) non aveva un tempo massimo. Le altre 2 chiamate attese
    del modulo (recorder ``purge_entities`` e ``input_boolean.turn_off`` delle finestre) non
    tengono una lampadina e sono di Home Assistant stesso: escluse."""
    albero = ast.parse(Path(segnale_modulo.__file__).read_text(encoding="utf-8"))

    def alla_luce(nodo: ast.AST) -> bool:
        return (
            isinstance(nodo, ast.Call)
            and isinstance(nodo.func, ast.Attribute)
            and nodo.func.attr == "async_call"
            and bool(nodo.args)
            and (
                (isinstance(nodo.args[0], ast.Name) and nodo.args[0].id == "DOMINIO_LUCE")
                or (isinstance(nodo.args[0], ast.Constant) and nodo.args[0].value == "light")
            )
        )

    def con_tempo_massimo(nodo: ast.AST) -> bool:
        return isinstance(nodo, ast.AsyncWith) and any(
            ast.unparse(voce.context_expr) == "asyncio.timeout(TEMPO_MASSIMO_SECONDI)"
            for voce in nodo.items
        )

    tutte = {id(n) for n in ast.walk(albero) if alla_luce(n)}
    coperte = {
        id(n) for blocco in ast.walk(albero) if con_tempo_massimo(blocco)
        for n in ast.walk(blocco) if alla_luce(n)
    }
    assert len(tutte) == 1
    assert coperte == tutte


# ======================================== 5. la Prova: il testo di ogni passo
async def test_prova_scrive_il_passo_nel_sensore(hass: HomeAssistant, banco, freezer) -> None:
    """La Prova con Invio spento: il sensore scrive «Prova in corso · Verde fisso» alla
    pressione del pulsante, poi a ogni passo (ogni ``PROVA_SECONDI`` s, nell'ordine di
    ``SITUAZIONI``) «Prova in corso · » e il nome del passo, gli stessi testi del funzionamento
    normale; dopo 8 passi da 3 s torna «Spento». Prima per tutta la Prova «Prova in corso»."""
    freezer.move_to(_ora(10))
    _lampadina(hass, **SALOTTO_ACCESO)
    await banco()
    await _scegli(hass, LAMPADINA, SALOTTO)
    assert _testo(hass) == SPENTO
    inizio = dt_util.utcnow()
    visti: list[tuple[float, str]] = []

    @callback
    def annota(evento: Event[EventStateChangedData]) -> None:
        if (nuovo := evento.data["new_state"]) is not None:
            visti.append(((dt_util.utcnow() - inizio).total_seconds(), nuovo.state))

    async_track_state_change_event(hass, IN_CORSO, annota)
    await _servizio(hass, "button", "press", PROVA)
    for _ in range(int(len(SITUAZIONI) * PROVA_SECONDI / 0.5) + 2):
        await _avanza_esatto(hass, freezer, 0.5)
    attesi = [
        (k * PROVA_SECONDI, f"Prova in corso · {situazione.nome}")
        for k, situazione in enumerate(SITUAZIONI.values())
    ]
    assert [nome for _t, nome in attesi][-1] == "Prova in corso · Viola, lampeggio veloce"
    assert visti == [*attesi, (len(SITUAZIONI) * PROVA_SECONDI, SPENTO)]
