"""10.3.11: il Segnale Luminoso, correzioni dell'audit della 10.3.9 (lampadina sola e gruppi).

1. F1, «nostro / non nostro»: Home Assistant scrive lo stato di una lampadina con il Context
   dell'ultima chiamata fatta a lei, se è di meno di 5 s fa. Fino alla 10.3.10 bastava quel
   Context per dire «è un cambio del segnale»: la lampadina spenta o cambiata di colore dalla
   sua app (o dal suo telecomando) subito dopo un battito, o spenta da Home Assistant con un
   battito in volo, sembrava «nostra» e il segnale la riaccendeva o la lasciava del colore
   sbagliato. Adesso il cambio è nostro solo se va d'accordo con quello che la chiamata ha
   mandato (spenta solo per uno spegnimento; colore e luminosità che vanno verso quelli
   mandati) o con una chiamata ancora in corso. Lampadina sola e lampadina di un gruppo.
2. F2, lampadina lenta (risposta fra 0,6 e 0,9 s): riceveva solo il punto alto e restava
   fissa. Adesso, appena risponde, le arriva subito il punto di adesso: lampeggia più piano
   ma alterna, sempre con una sola chiamata alla volta.
3. F3, gruppo di un'integrazione (ZHA, MQTT) con lampadine disattivate in Home Assistant: non
   ricevevano mai il segnale. Adesso il comando va al gruppo e alla fine il gruppo torna
   com'era.
4. F4, ``CORREZIONI_MAX`` contato per lampadina, non per tutto il gruppo.
5. F5 (lampadina aggiunta a un gruppo di un'integrazione col colore fisso): già corretto nella
   10.3.10, qui un controllo con un gruppo come quelli di ZHA e MQTT.
6. Nota: un gruppo di un'integrazione vuoto all'inizio che si riempie durante il segnale:
   alla fine ogni lampadina torna com'era (prima tornava tutto il gruppo, spento).
7. Chiamate per battito: a un gruppo di un'integrazione un comando per battito (prima uno per
   lampadina: con 50 lampadine 100 chiamate al secondo); lampadina per lampadina solo con una
   lampadina spenta a mano. A un gruppo di Home Assistant al massimo una chiamata per
   lampadina a battito.
8. N1: Invio su OFF durante la Prova spegne la lampadina subito (prima la Prova continuava).

Ogni prova ``test_*`` qui sotto non passa sulla 10.3.10 (36c3ba9) e passa con la 10.3.11,
tranne quelle con «controllo» nel nome, che passano su tutte e due. Le prove «tempo_reale»
girano senza orologio finto (attese e risposte delle lampadine sono attese vere).

«Dalla sua app» = la lampadina cambiata fuori da Home Assistant (app del produttore,
telecomando o pulsante della lampadina, scena del bridge): l'integrazione scrive lo stato nuovo
senza un servizio di Home Assistant (``async_write_ha_state``), come fanno Hue, ZHA e MQTT.
"""

from __future__ import annotations

import asyncio
from datetime import timedelta
from itertools import pairwise
from typing import Any

import pytest
from homeassistant.components.light import ColorMode, LightEntity
from homeassistant.const import EVENT_CALL_SERVICE, STATE_OFF, STATE_ON
from homeassistant.core import HomeAssistant, callback
from homeassistant.helpers import entity_registry as er
from homeassistant.helpers.group import IntegrationSpecificGroup
from homeassistant.setup import async_setup_component
from homeassistant.util import dt as dt_util
from pytest_homeassistant_custom_component.common import async_fire_time_changed_exact

import custom_components.vmc_master  # noqa: F401  # prima delle fixture (vedi conftest)
from custom_components.vmc_master.nativa.assemblaggio import aggiungi_con_piattaforme
from custom_components.vmc_master.nativa.segnale import (
    DATI_SEGNALI,
    IN_PAUSA,
    OGGETTO_FINE,
    OGGETTO_IN_CORSO,
    OGGETTO_INVIO,
    OGGETTO_LAMPADINA,
    entity_id,
)
from tests.test_v103_segnale_luminoso import (  # noqa: F401  (banco: fixture)
    INVIO,
    LAMPADINA,
    PROVA,
    SALOTTO,
    SALOTTO_ACCESO,
    _avanza,
    _lampadina,
    _ora,
    _scegli,
    _servizi_luce,
    _servizio,
    _testo,
    _vmc,
    banco,
)
from tests.test_v1032_segnale import LampadinaVera

ALFA, BETA, GAMMA = "light.alfa", "light.beta", "light.gamma"
GRUPPO, ZGRUPPO = "light.gruppo", "light.zgruppo"
VERDE_HS = (110.588, 100.0)
GIALLO_HS = (51.765, 100.0)
ROSSO_HS = (0.0, 100.0)
ARANCIO = (30.0, 50.0)
ALTA, BASSA = 153, 15  # 60 % e 6 % (punto alto e punto basso con la Luminosità 60)
SPENTE = "spente_a_mano"


# ------------------------------------------------------------------------------- banco
def _della(dominio: str, oggetto: str) -> str:
    return entity_id(dominio, oggetto, "prova")


def _testo_del_segnale(hass: HomeAssistant) -> str:
    return hass.states.get(_della("sensor", OGGETTO_IN_CORSO)).state


def _segnale(hass: HomeAssistant) -> Any:
    return next(s for s in hass.data[DATI_SEGNALI] if s.nome == "prova")


async def _accendi(hass: HomeAssistant, lampadina: str) -> None:
    """Lampadina scelta e Invio acceso, senza async_block_till_done (con una lampadina lenta
    aspetterebbe le chiamate in corso)."""
    scelta = _della("select", OGGETTO_LAMPADINA)
    assert lampadina in hass.states.get(scelta).attributes["options"]
    await hass.services.async_call(
        "select", "select_option", {"entity_id": scelta, "option": lampadina}, blocking=True
    )
    await hass.services.async_call(
        "switch", "turn_on", {"entity_id": _della("switch", OGGETTO_INVIO)}, blocking=True
    )
    for _giro in range(20):
        await asyncio.sleep(0)


def _fine_fascia(hass: HomeAssistant) -> None:
    """Ora Fine alle 10:00 (le prove sono dopo le 10:00): il segnale finisce."""
    segnale = _segnale(hass)
    segnale.imposta({OGGETTO_FINE: segnale.valori["segnale_luminoso_start_time"].replace(hour=10)})


def _com_e(hass: HomeAssistant, lampadina: str) -> tuple[Any, ...]:
    """(stato,) se spenta; (on, modo, tinta e saturazione, luminosità) se accesa."""
    stato = hass.states.get(lampadina)
    if stato.state != STATE_ON:
        return (stato.state,)
    a = stato.attributes
    return (STATE_ON, a.get("color_mode"), tuple(a["hs_color"]) if a.get("hs_color") else None,
            a.get("brightness"))


async def _gira(hass: HomeAssistant, freezer, secondi: float, passo: float = 0.05) -> None:
    """Il tempo passa con i conti alla rovescia all'istante esatto, senza async_block_till_done."""
    for _ in range(round(secondi / passo)):
        freezer.tick(timedelta(seconds=passo))
        async_fire_time_changed_exact(hass)
        for _giro in range(20):
            await asyncio.sleep(0)


class Lampadina(LampadinaVera):
    """Una lampadina vera (servizi light.* dal livello di Home Assistant) che segna l'istante di
    ogni comando, risponde dopo ``ritardo`` s e conta i comandi in corso insieme."""

    def __init__(self, oggetto: str, acceso: bool, ritardo: float = 0.0) -> None:
        super().__init__(oggetto, acceso)
        self.ritardo = ritardo
        self.tempi: list[tuple[Any, str, dict[str, Any]]] = []
        self.in_corso = 0
        self.massimo_in_corso = 0

    async def _comando(self, servizio: str, kwargs: dict[str, Any], esegui: Any) -> None:
        self.tempi.append((dt_util.utcnow(), servizio, kwargs))
        self.in_corso += 1
        self.massimo_in_corso = max(self.massimo_in_corso, self.in_corso)
        try:
            if self.ritardo:
                await asyncio.sleep(self.ritardo)
            await esegui(**kwargs)
        finally:
            self.in_corso -= 1

    async def async_turn_on(self, **kwargs: Any) -> None:
        await self._comando("turn_on", kwargs, super().async_turn_on)

    async def async_turn_off(self, **kwargs: Any) -> None:
        await self._comando("turn_off", kwargs, super().async_turn_off)

    def dalla_sua_app(self, **attributi: Any) -> None:
        """Cambiata fuori da Home Assistant: l'integrazione scrive lo stato nuovo."""
        for chiave, valore in attributi.items():
            setattr(self, f"_attr_{chiave}", valore)
        self.async_write_ha_state()


class LampadinaBianca(Lampadina):
    """Una lampadina solo bianca (temperatura di colore): Home Assistant le manda il colore del
    segnale come una temperatura di bianco."""

    _attr_supported_color_modes = {ColorMode.COLOR_TEMP}

    def __init__(self, oggetto: str, acceso: bool) -> None:
        super().__init__(oggetto, acceso)
        self._attr_color_mode = ColorMode.COLOR_TEMP
        self._attr_color_temp_kelvin = 2700
        self._attr_hs_color = None


class LampadinaCheDiceDopo(Lampadina):
    """Una lampadina che risponde subito alla chiamata e dice il suo stato nuovo 0,3 s dopo
    (come Hue: lo stato arriva dal bridge dopo la risposta, con il Context della chiamata)."""

    async def async_turn_on(self, **kwargs: Any) -> None:
        self.tempi.append((dt_util.utcnow(), "turn_on", kwargs))
        self.hass.loop.call_later(0.3, self._dice, kwargs)

    def _dice(self, kwargs: dict[str, Any]) -> None:
        if "hs_color" in kwargs:
            self._attr_hs_color = tuple(kwargs["hs_color"])
            self._attr_color_mode = ColorMode.HS
        self._attr_brightness = kwargs.get("brightness", self._attr_brightness)
        self._attr_is_on = True
        self.async_write_ha_state()


def _livelli(vera: Lampadina, dal: int = 0) -> list[Any]:
    """Le luminosità dei comandi turn_on alla lampadina dal comando numero ``dal``."""
    return [kw.get("brightness") for _t, servizio, kw in vera.tempi[dal:] if servizio == "turn_on"]


def _alterna(livelli: list[Any]) -> bool:
    return all(prima != dopo for prima, dopo in pairwise(livelli))


async def _lampadine(hass: HomeAssistant, ritardi: dict[str, float] | None = None,
                     **accese: bool) -> dict[str, Lampadina]:
    """Lampadine vere accese (arancio tenue 128) o spente."""
    vere = {
        f"light.{nome}": Lampadina(nome, acceso, (ritardi or {}).get(nome, 0.0))
        for nome, acceso in accese.items()
    }
    await (await aggiungi_con_piattaforme(hass))("light", list(vere.values()))
    await hass.async_block_till_done()
    return vere


async def _gruppo_yaml(hass: HomeAssistant, membri: list[str]) -> None:
    """Un gruppo di luci di Home Assistant «gruppo»."""
    assert await async_setup_component(
        hass,
        "light",
        {"light": [{"platform": "group", "name": "gruppo", "unique_id": "g_gruppo",
                    "entities": membri}]},
    )
    await hass.async_block_till_done()


class GruppoZigbee(LightEntity):
    """Un gruppo di un'integrazione come quelli di ZHA e MQTT (``IntegrationSpecificGroup``:
    membri per unique_id risolti nel registro delle entità, attributo ``group_entities``): un
    comando al gruppo va a tutte le sue lampadine (il coordinatore manda un solo messaggio al
    gruppo), anche a quelle disattivate in Home Assistant. Come i gruppi di ZHA dice acceso,
    colore e luminosità delle sue lampadine (della prima accesa)."""

    _attr_should_poll = False
    _attr_supported_color_modes = {ColorMode.HS}
    _attr_color_mode = ColorMode.HS

    def __init__(self, membri: list[Lampadina]) -> None:
        self._membri = list(membri)
        self.entity_id = ZGRUPPO
        self._attr_unique_id = "zgruppo"
        self._attr_name = "zgruppo"
        self.group = IntegrationSpecificGroup(self, [m.unique_id for m in membri])
        self.comandi: list[tuple[str, dict[str, Any]]] = []

    def cambia_membri(self, membri: list[Lampadina]) -> None:
        self._membri = list(membri)
        self.group.member_unique_ids = [m.unique_id for m in membri]
        self.async_write_ha_state()

    def _accesa(self) -> Lampadina | None:
        return next((m for m in self._membri if m.is_on), None)

    @property
    def is_on(self) -> bool:
        return self._accesa() is not None

    @property
    def hs_color(self) -> tuple[float, float] | None:
        return accesa.hs_color if (accesa := self._accesa()) is not None else None

    @property
    def brightness(self) -> int | None:
        return accesa.brightness if (accesa := self._accesa()) is not None else None

    def _applica(self, membro: Lampadina, acceso: bool, kwargs: dict[str, Any]) -> None:
        """La lampadina cambia (anche se in Home Assistant è disattivata); lo stato si scrive
        solo se l'entità c'è."""
        membro._attr_is_on = acceso  # noqa: SLF001
        if acceso and "hs_color" in kwargs:
            membro._attr_hs_color = tuple(kwargs["hs_color"])  # noqa: SLF001
            membro._attr_color_mode = ColorMode.HS  # noqa: SLF001
        if acceso and "brightness" in kwargs:
            membro._attr_brightness = kwargs["brightness"]  # noqa: SLF001
        if self.hass.states.get(membro.entity_id) is not None:
            membro.async_write_ha_state()

    async def async_turn_on(self, **kwargs: Any) -> None:
        self.comandi.append(("turn_on", kwargs))
        for membro in self._membri:
            self._applica(membro, True, kwargs)
        self.async_write_ha_state()

    async def async_turn_off(self, **kwargs: Any) -> None:
        self.comandi.append(("turn_off", kwargs))
        for membro in self._membri:
            self._applica(membro, False, kwargs)
        self.async_write_ha_state()


async def _gruppo_zigbee(hass: HomeAssistant, membri: list[Lampadina]) -> GruppoZigbee:
    gruppo = GruppoZigbee(membri)
    await (await aggiungi_con_piattaforme(hass))("light", [gruppo])
    await hass.async_block_till_done()
    return gruppo


def _segna_chiamate(hass: HomeAssistant) -> tuple[list[tuple[Any, str]], Any]:
    """Le chiamate light.turn_on (istante, bersaglio) da adesso; restituisce anche come smettere."""
    chiamate: list[tuple[Any, str]] = []

    @callback
    def segna(evento: Any) -> None:
        if evento.data["domain"] == "light" and evento.data["service"] == "turn_on":
            chiamate.append((dt_util.utcnow(), str(evento.data["service_data"]["entity_id"])))

    return chiamate, hass.bus.async_listen(EVENT_CALL_SERVICE, segna)


# ======================================================================================
# 1. F1 · «nostro / non nostro» lampadina per lampadina
# ======================================================================================
async def test_f1_gruppo_spenta_dalla_sua_app_durante_il_lampeggio(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Giallo lampeggio sul gruppo [alfa, beta]; 1 s dopo l'utente spegne alfa dalla sua app.
    Alfa resta spenta (nessun comando nei 2 s dopo) e alla fine resta spenta; beta torna
    com'era. 10.3.10: lo stato «off» portava il Context del battito di prima, sembrava
    «nostro» e il battito dopo riaccendeva alfa."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    await _gruppo_yaml(hass, [ALFA, BETA])
    vere = await _lampadine(hass, alfa=True, beta=True)
    _vmc(hass, "giallo", "Velocità 0")
    segnale = await banco()
    await _accendi(hass, GRUPPO)
    await _avanza(hass, freezer, 1)
    vere[ALFA].dalla_sua_app(is_on=False)
    await hass.async_block_till_done()
    adesso = len(vere[ALFA].tempi)
    for _ in range(4):
        await _avanza(hass, freezer, 0.5)
    assert _livelli(vere[ALFA], adesso) == []
    assert _com_e(hass, ALFA) == (STATE_OFF,)
    assert segnale.fotografia[SPENTE] == [ALFA]
    _fine_fascia(hass)
    await _avanza(hass, freezer, 1)
    assert _com_e(hass, ALFA) == (STATE_OFF,)
    assert _com_e(hass, BETA) == (STATE_ON, "hs", ARANCIO, 128)


async def test_f1_gruppo_spenta_dalla_sua_app_col_colore_fisso(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Verde fisso sul gruppo [alfa, beta] (accese arancio); 1 s dopo il comando alfa spenta
    dalla sua app: va fra le spente a mano e alla fine resta spenta (decisione «una lampadina
    del gruppo spenta a mano resta spenta e le altre continuano»). 10.3.10: sembrava «nostra»
    e a fine fascia tornava accesa arancio."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    await _gruppo_yaml(hass, [ALFA, BETA])
    vere = await _lampadine(hass, alfa=True, beta=True)
    _vmc(hass, "bianco", "Velocità 1")
    await banco()
    await _accendi(hass, GRUPPO)
    await _avanza(hass, freezer, 1)
    vere[ALFA].dalla_sua_app(is_on=False)
    await hass.async_block_till_done()
    await _avanza(hass, freezer, 2)
    assert _com_e(hass, BETA)[2] == VERDE_HS
    _fine_fascia(hass)
    await _avanza(hass, freezer, 1)
    assert _com_e(hass, ALFA) == (STATE_OFF,)
    assert _com_e(hass, BETA) == (STATE_ON, "hs", ARANCIO, 128)


async def test_f1_gruppo_colore_dalla_sua_app_col_colore_fisso(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Verde fisso sul gruppo [alfa, beta]; 1 s dopo il comando alfa messa rossa dalla sua app
    (una scena del bridge): il verde si rimette (una correzione). 10.3.10: il cambio sembrava
    «nostro» e alfa restava rossa."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    await _gruppo_yaml(hass, [ALFA, BETA])
    vere = await _lampadine(hass, alfa=True, beta=True)
    _vmc(hass, "bianco", "Velocità 1")
    segnale = await banco()
    await _accendi(hass, GRUPPO)
    await _avanza(hass, freezer, 1)
    vere[ALFA].dalla_sua_app(hs_color=ROSSO_HS)
    await hass.async_block_till_done()
    await _avanza(hass, freezer, 2)
    assert _com_e(hass, ALFA)[2] == VERDE_HS
    assert segnale._correzioni == {ALFA: 1}  # noqa: SLF001


async def _spenta_con_un_battito_in_volo(
    hass: HomeAssistant, banco, freezer, scarto: float, lampadina: str
) -> tuple[tuple[Any, ...], str, tuple[Any, ...], dict[str, Lampadina]]:
    """Giallo lampeggio su ``lampadina`` (alfa sola o il gruppo [alfa, beta]); alfa risponde in
    0,2 s a ogni comando (come una lampadina Zigbee o Wi-Fi). L'utente spegne alfa da Home
    Assistant ``scarto`` s dopo un battito. Restituisce alfa e il testo 3 s dopo, alfa alla
    fine del segnale e le lampadine."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    if lampadina == GRUPPO:
        await _gruppo_yaml(hass, [ALFA, BETA])
        vere = await _lampadine(hass, {"alfa": 0.2}, alfa=True, beta=True)
    else:
        vere = await _lampadine(hass, {"alfa": 0.2}, alfa=True)
    _vmc(hass, "giallo", "Velocità 0")
    await banco()
    await _accendi(hass, lampadina)
    await _gira(hass, freezer, 2.0)
    quanti = len(vere[ALFA].tempi)
    while len(vere[ALFA].tempi) == quanti:  # al prossimo battito
        await _gira(hass, freezer, 0.05)
    await _gira(hass, freezer, scarto)
    await hass.services.async_call("light", "turn_off", {"entity_id": ALFA}, blocking=False)
    await _gira(hass, freezer, 3.0)
    durante, testo = _com_e(hass, ALFA), _testo_del_segnale(hass)
    _fine_fascia(hass)
    await _gira(hass, freezer, 2.0)
    fine = _com_e(hass, ALFA)
    vere[ALFA].ritardo = 0
    await _gira(hass, freezer, 1.0)
    return durante, testo, fine, vere


@pytest.mark.parametrize("scarto", [0.3, 0.4])
async def test_f1_gruppo_spenta_da_home_assistant_con_un_battito_in_volo(
    hass: HomeAssistant, banco, freezer, scarto: float
) -> None:
    """Alfa del gruppo [alfa, beta] (risposta in 0,2 s) spenta da Home Assistant ``scarto`` s
    dopo un battito: resta spenta fino alla fine e dopo; beta torna com'era. 10.3.10: con 0,4 s
    lo stato «off» portava il Context del battito partito prima e sembrava «nostro»; con 0,3 s
    alfa andava fra le spente a mano ma il battito in volo la riaccendeva gialla al 6 %, anche
    dopo la fine del segnale."""
    durante, _, fine, _ = await _spenta_con_un_battito_in_volo(hass, banco, freezer, scarto, GRUPPO)
    assert durante == (STATE_OFF,)
    assert fine == (STATE_OFF,)
    assert _com_e(hass, BETA) == (STATE_ON, "hs", ARANCIO, 128)


@pytest.mark.parametrize("scarto", [0.3, 0.4])
async def test_f1_sola_spenta_da_home_assistant_con_un_battito_in_volo(
    hass: HomeAssistant, banco, freezer, scarto: float
) -> None:
    """Copia gemella con la lampadina sola: alfa (risposta in 0,2 s), giallo lampeggio, spenta
    da Home Assistant ``scarto`` s dopo un battito: «In pausa: lampadina spenta a mano», alfa
    spenta, anche dopo la fine del segnale. 10.3.10: con 0,3 s il battito in volo la
    riaccendeva gialla al 6 % e così restava; con 0,4 s niente pausa, il lampeggio continuava."""
    durante, testo, fine, _ = await _spenta_con_un_battito_in_volo(hass, banco, freezer, scarto, ALFA)
    assert testo == IN_PAUSA
    assert durante == (STATE_OFF,)
    assert fine == (STATE_OFF,)


async def test_f1_sola_spenta_dalla_sua_app_durante_il_lampeggio(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Copia gemella con la lampadina sola: alfa, giallo lampeggio; 1 s dopo spenta dalla sua
    app: «In pausa: lampadina spenta a mano» e resta spenta. 10.3.10: niente pausa, il battito
    dopo la riaccendeva."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    vere = await _lampadine(hass, alfa=True)
    _vmc(hass, "giallo", "Velocità 0")
    await banco()
    await _accendi(hass, ALFA)
    await _avanza(hass, freezer, 1)
    vere[ALFA].dalla_sua_app(is_on=False)
    await hass.async_block_till_done()
    for _ in range(4):
        await _avanza(hass, freezer, 0.5)
    assert _testo_del_segnale(hass) == IN_PAUSA
    assert _com_e(hass, ALFA) == (STATE_OFF,)


async def test_f1_sola_colore_dalla_sua_app_col_colore_fisso(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Copia gemella con la lampadina sola: verde fisso su alfa; 1 s dopo il comando alfa messa
    rossa dalla sua app: il verde si rimette. 10.3.10: sembrava «nostro», alfa restava rossa."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    vere = await _lampadine(hass, alfa=True)
    _vmc(hass, "bianco", "Velocità 1")
    segnale = await banco()
    await _accendi(hass, ALFA)
    await _avanza(hass, freezer, 1)
    vere[ALFA].dalla_sua_app(hs_color=ROSSO_HS)
    await hass.async_block_till_done()
    await _avanza(hass, freezer, 2)
    assert _com_e(hass, ALFA)[2] == VERDE_HS
    assert segnale._correzioni == {ALFA: 1}  # noqa: SLF001


@pytest.mark.parametrize("ritmo", ["fisso", "lampeggio"])
async def test_controllo_f1_lampadina_che_dice_il_suo_stato_dopo_la_risposta(
    hass: HomeAssistant, banco, freezer, ritmo: str
) -> None:
    """Controllo: una lampadina che dice il suo stato 0,3 s dopo aver risposto (come Hue), col
    Context della chiamata: il cambio è del segnale. Col verde fisso un solo comando (nessuna
    correzione); col giallo lampeggio niente pausa e i punti si alternano."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    alfa = LampadinaCheDiceDopo("alfa", True)
    await (await aggiungi_con_piattaforme(hass))("light", [alfa])
    await hass.async_block_till_done()
    _vmc(hass, "bianco" if ritmo == "fisso" else "giallo", "Velocità 1" if ritmo == "fisso" else "Velocità 0")
    await banco()
    await _accendi(hass, ALFA)
    await _gira(hass, freezer, 5)
    livelli = _livelli(alfa)
    if ritmo == "fisso":
        assert livelli == [ALTA]
        assert _testo_del_segnale(hass) == "Verde fisso"
    else:
        assert len(livelli) >= 9 and _alterna(livelli)
        assert _testo_del_segnale(hass) == "Giallo, lampeggio veloce"
    _fine_fascia(hass)
    await _gira(hass, freezer, 1)
    assert _com_e(hass, ALFA) == (STATE_ON, "hs", ARANCIO, 128)


async def test_controllo_f1_lampadina_bianca_nel_gruppo(hass: HomeAssistant, banco, freezer) -> None:
    """Controllo: gruppo [alfa, bianca] con bianca solo bianca (Home Assistant le manda il
    verde come una temperatura di bianco): il cambio di bianca è del segnale, un solo comando
    in 10 s (nessuna correzione); alla fine torna a 2700 K."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    await _gruppo_yaml(hass, [ALFA, "light.bianca"])
    vere = await _lampadine(hass, alfa=True)
    bianca = LampadinaBianca("bianca", True)
    await (await aggiungi_con_piattaforme(hass))("light", [bianca])
    await hass.async_block_till_done()
    _vmc(hass, "bianco", "Velocità 1")
    segnale = await banco()
    await _accendi(hass, GRUPPO)
    await _avanza(hass, freezer, 10)
    assert len(bianca.tempi) == 1 and len(vere[ALFA].tempi) == 1
    assert not segnale._correzioni  # noqa: SLF001  (nessuna correzione)
    _fine_fascia(hass)
    await _avanza(hass, freezer, 1)
    assert hass.states.get("light.bianca").attributes["color_temp_kelvin"] == 2700


# ======================================================================================
# 2. F2 · lampadina lenta: alterna al passo che può, una chiamata alla volta
# ======================================================================================
@pytest.mark.parametrize("ritardo", [0.6, 0.9])
async def test_f2_gruppo_lampadina_lenta_alterna(
    hass: HomeAssistant, banco, freezer, ritardo: float
) -> None:
    """Giallo lampeggio veloce (0,5 s alto, 0,5 s basso) sul gruppo [alfa, beta]; alfa risponde
    in ``ritardo`` s: alfa riceve punto alto e punto basso alternati, mai due chiamate insieme;
    beta lampeggia al suo ritmo (20 battiti in 10 s). 10.3.10: alfa riceveva solo il 60 % e
    restava gialla fissa."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    await _gruppo_yaml(hass, [ALFA, BETA])
    vere = await _lampadine(hass, {"alfa": ritardo}, alfa=True, beta=True)
    _vmc(hass, "giallo", "Velocità 0")
    await banco()
    await _accendi(hass, GRUPPO)
    await _gira(hass, freezer, 0.05)
    da_a, da_b = len(vere[ALFA].tempi), len(vere[BETA].tempi)
    await _gira(hass, freezer, 10)
    alfa, beta = _livelli(vere[ALFA], da_a), _livelli(vere[BETA], da_b)
    vere[ALFA].ritardo = 0
    await _gira(hass, freezer, ritardo + 1)
    assert BASSA in alfa and ALTA in alfa and _alterna(alfa), alfa
    assert len(alfa) >= int(10 / (ritardo + 0.5))  # mai ferma più di mezzo periodo
    assert vere[ALFA].massimo_in_corso == 1
    assert len(beta) == 20 and _alterna(beta)


@pytest.mark.parametrize("ritardo", [0.6, 0.9])
async def test_f2_sola_lampadina_lenta_alterna(
    hass: HomeAssistant, banco, freezer, ritardo: float
) -> None:
    """Copia gemella con la lampadina sola (risposta in ``ritardo`` s): punto alto e punto basso
    alternati, una chiamata alla volta. 10.3.10: solo il punto alto."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    vere = await _lampadine(hass, {"alfa": ritardo}, alfa=True)
    _vmc(hass, "giallo", "Velocità 0")
    await banco()
    await _accendi(hass, ALFA)
    await _gira(hass, freezer, 0.05)
    da_a = len(vere[ALFA].tempi)
    await _gira(hass, freezer, 10)
    alfa = _livelli(vere[ALFA], da_a)
    vere[ALFA].ritardo = 0
    await _gira(hass, freezer, 2)
    assert BASSA in alfa and ALTA in alfa and _alterna(alfa), alfa
    assert vere[ALFA].massimo_in_corso == 1


@pytest.mark.parametrize("ritardo", [0.3, 1.2])
async def test_controllo_f2_lampadina_veloce_o_molto_lenta(
    hass: HomeAssistant, banco, freezer, ritardo: float
) -> None:
    """Controllo: con 0,3 s (risponde entro mezzo periodo) e 1,2 s (oltre un periodo) la
    lampadina sola alterna già, una chiamata alla volta."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    vere = await _lampadine(hass, {"alfa": ritardo}, alfa=True)
    _vmc(hass, "giallo", "Velocità 0")
    await banco()
    await _accendi(hass, ALFA)
    await _gira(hass, freezer, 0.05)
    da_a = len(vere[ALFA].tempi)
    await _gira(hass, freezer, 10)
    alfa = _livelli(vere[ALFA], da_a)
    vere[ALFA].ritardo = 0
    await _gira(hass, freezer, 2)
    assert BASSA in alfa and ALTA in alfa
    assert vere[ALFA].massimo_in_corso == 1


# ======================================================================================
# 3. F3 · gruppo di un'integrazione con lampadine disattivate in Home Assistant
# ======================================================================================
@pytest.mark.parametrize("disattivate", [[BETA], [ALFA, BETA]])
async def test_f3_gruppo_di_un_integrazione_con_lampadine_disattivate(
    hass: HomeAssistant, banco, freezer, disattivate: list[str]
) -> None:
    """Gruppo di un'integrazione [alfa, beta] (ZHA o MQTT) con ``disattivate`` disattivate in
    Home Assistant (l'utente usa solo il gruppo): restano nell'elenco del gruppo ma non hanno
    stato. Col verde fisso tutte verdi (il comando va al gruppo) e alla fine tutte com'erano.
    10.3.10: i comandi andavano solo alle lampadine con uno stato, le disattivate non
    ricevevano mai il verde."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    vere = await _lampadine(hass, alfa=True, beta=True)
    gruppo = await _gruppo_zigbee(hass, [vere[ALFA], vere[BETA]])
    for lampadina in disattivate:
        er.async_get(hass).async_update_entity(lampadina, disabled_by=er.RegistryEntryDisabler.USER)
    await hass.async_block_till_done()
    assert all(hass.states.get(lampadina) is None for lampadina in disattivate)
    _vmc(hass, "bianco", "Velocità 1")
    await banco()
    await _accendi(hass, ZGRUPPO)
    await _avanza(hass, freezer, 2)
    assert _testo_del_segnale(hass) == "Verde fisso"
    assert {l: (v.is_on, v.hs_color, v.brightness) for l, v in vere.items()} == dict.fromkeys(
        vere, (True, VERDE_HS, ALTA)
    )
    assert [servizio for servizio, _dati in gruppo.comandi] == ["turn_on"]
    _fine_fascia(hass)
    await _avanza(hass, freezer, 2)
    assert {l: (v.is_on, v.hs_color, v.brightness) for l, v in vere.items()} == dict.fromkeys(
        vere, (True, ARANCIO, 128)
    )


async def test_f3_invio_off_con_una_disattivata_e_una_spenta_a_mano_e_riaccesa(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Gruppo di un'integrazione [alfa, beta, gamma] con gamma disattivata in Home Assistant;
    verde fisso; l'utente spegne alfa e la riaccende bianco caldo (resta come la vuole lui);
    Invio su OFF: beta e gamma, che mostrano il segnale, si spengono (gamma col comando al
    gruppo), alfa resta bianco caldo. 10.3.10: gamma non riceveva il verde e restava accesa
    arancio."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    vere = await _lampadine(hass, alfa=True, beta=True, gamma=True)
    gruppo = await _gruppo_zigbee(hass, list(vere.values()))
    er.async_get(hass).async_update_entity(GAMMA, disabled_by=er.RegistryEntryDisabler.USER)
    await hass.async_block_till_done()
    _vmc(hass, "bianco", "Velocità 1")
    segnale = await banco()
    await _accendi(hass, ZGRUPPO)
    await _avanza(hass, freezer, 2)
    assert vere[GAMMA].hs_color == VERDE_HS
    await _servizio(hass, "light", "turn_off", ALFA)
    await _avanza(hass, freezer, 2)
    await _servizio(hass, "light", "turn_on", ALFA, hs_color=[28.0, 64.0], brightness=200)
    await _avanza(hass, freezer, 2)
    assert segnale.fotografia[SPENTE] == [ALFA]
    await _servizio(hass, "switch", "turn_off", _della("switch", OGGETTO_INVIO))
    await _avanza(hass, freezer, 2)
    assert gruppo.comandi[-1][0] == "turn_off"
    assert (vere[BETA].is_on, vere[GAMMA].is_on) == (False, False)
    assert _com_e(hass, ALFA) == (STATE_ON, "hs", (28.0, 64.0), 200)


# ======================================================================================
# 4. F4 · CORREZIONI_MAX per lampadina
# ======================================================================================
async def test_f4_un_altro_colore_su_tutto_il_gruppo_di_4(hass: HomeAssistant, banco, freezer) -> None:
    """Verde fisso sul gruppo di 4; 10 s dopo un'altra automazione mette tutto il gruppo bianco
    caldo, una volta: tutte e 4 tornano verdi (una correzione ciascuna). 10.3.10: il conto
    (``CORREZIONI_MAX`` = 3) era uno per tutto il gruppo e la quarta restava bianca."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    nomi = ["alfa", "beta", "gamma", "delta"]
    await _gruppo_yaml(hass, [f"light.{n}" for n in nomi])
    await _lampadine(hass, **dict.fromkeys(nomi, True))
    _vmc(hass, "bianco", "Velocità 1")
    segnale = await banco()
    await _accendi(hass, GRUPPO)
    await _avanza(hass, freezer, 10)
    await _servizio(hass, "light", "turn_on", GRUPPO, color_temp_kelvin=2700, brightness=200)
    await _avanza(hass, freezer, 2)
    assert {n: _com_e(hass, f"light.{n}")[2] for n in nomi} == dict.fromkeys(nomi, VERDE_HS)
    assert segnale._correzioni == {f"light.{n}": 1 for n in nomi}  # noqa: SLF001


# ======================================================================================
# 5. F5 · lampadina aggiunta a un gruppo di un'integrazione (corretto nella 10.3.10)
# ======================================================================================
@pytest.mark.parametrize("led", ["bianco", "giallo"])
async def test_controllo_f5_lampadina_aggiunta_a_un_gruppo_di_un_integrazione(
    hass: HomeAssistant, banco, freezer, led: str
) -> None:
    """Controllo: gruppo di un'integrazione [alfa, beta]; durante il segnale l'utente aggiunge
    gamma (accesa arancio): gamma riceve il segnale (verde fisso o giallo lampeggio) e alla fine
    torna com'era."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    vere = await _lampadine(hass, alfa=True, beta=True, gamma=True)
    gruppo = await _gruppo_zigbee(hass, [vere[ALFA], vere[BETA]])
    _vmc(hass, led, "Velocità 1" if led == "bianco" else "Velocità 0")
    await banco()
    await _accendi(hass, ZGRUPPO)
    await _avanza(hass, freezer, 2)
    gruppo.cambia_membri([vere[ALFA], vere[BETA], vere[GAMMA]])
    await hass.async_block_till_done()
    await _avanza(hass, freezer, 3)
    assert _com_e(hass, GAMMA)[2] == (VERDE_HS if led == "bianco" else GIALLO_HS)
    _fine_fascia(hass)
    await _avanza(hass, freezer, 1)
    for lampadina in (ALFA, BETA, GAMMA):
        assert _com_e(hass, lampadina) == (STATE_ON, "hs", ARANCIO, 128)


# ======================================================================================
# 6. Nota · gruppo di un'integrazione vuoto all'inizio
# ======================================================================================
async def test_nota_gruppo_di_un_integrazione_vuoto_che_si_riempie(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Gruppo di un'integrazione ancora vuoto (l'utente non ci ha messo lampadine); verde fisso;
    durante il segnale entrano alfa (accesa arancio) e beta (spenta): diventano verdi e alla
    fine alfa torna accesa arancio, beta spenta. 10.3.10: la fotografia era del gruppo vuoto
    (spento) e alla fine si spegneva tutto il gruppo, anche alfa."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    vere = await _lampadine(hass, alfa=True, beta=False)
    gruppo = await _gruppo_zigbee(hass, [])
    assert hass.states.get(ZGRUPPO).attributes["group_entities"] == []
    _vmc(hass, "bianco", "Velocità 1")
    await banco()
    await _accendi(hass, ZGRUPPO)
    await _avanza(hass, freezer, 2)
    gruppo.cambia_membri([vere[ALFA], vere[BETA]])
    await hass.async_block_till_done()
    await _avanza(hass, freezer, 2)
    assert _com_e(hass, ALFA)[2] == VERDE_HS and _com_e(hass, BETA)[2] == VERDE_HS
    _fine_fascia(hass)
    await _avanza(hass, freezer, 2)
    assert _com_e(hass, ALFA) == (STATE_ON, "hs", ARANCIO, 128)
    assert _com_e(hass, BETA) == (STATE_OFF,)


# ======================================================================================
# 7. Chiamate per battito
# ======================================================================================
@pytest.mark.parametrize(("led", "battiti"), [("giallo", 20), ("bianco", 5)])
async def test_chiamate_per_battito_gruppo_di_un_integrazione(
    hass: HomeAssistant, banco, freezer, led: str, battiti: int
) -> None:
    """Gruppo di un'integrazione con 10 lampadine, giallo lampeggio (un battito ogni 0,5 s) o
    verde respiro (ogni 2 s): in 10 s un comando al gruppo per battito, nessuno alle
    lampadine; alla fine tutte com'erano. 10.3.10: un comando per lampadina (10 per battito)."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    vere = await _lampadine(hass, **{f"l{i}": True for i in range(10)})
    await _gruppo_zigbee(hass, list(vere.values()))
    _vmc(hass, led, "Velocità 0")
    await banco()
    await _accendi(hass, ZGRUPPO)
    await _gira(hass, freezer, 1.0)
    chiamate, smetti = _segna_chiamate(hass)
    await _gira(hass, freezer, 10.0)
    smetti()
    assert {bersaglio for _t, bersaglio in chiamate} == {ZGRUPPO}
    assert battiti - 1 <= len(chiamate) <= battiti + 1
    _fine_fascia(hass)
    await _gira(hass, freezer, 2.0)
    assert all(_com_e(hass, l) == (STATE_ON, "hs", ARANCIO, 128) for l in vere)


async def test_controllo_chiamate_per_battito_gruppo_di_un_integrazione_con_una_spenta_a_mano(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Controllo (decisione «una lampadina del gruppo spenta a mano resta spenta e le altre
    continuano»): gruppo di un'integrazione con 5 lampadine, giallo lampeggio; l'utente spegne
    l0 da Home Assistant: da lì i battiti vanno lampadina per lampadina alle altre 4 (il
    comando al gruppo riaccenderebbe l0), nessuno a l0 né al gruppo; alla fine l0 resta spenta
    e le altre tornano com'erano."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    vere = await _lampadine(hass, **{f"l{i}": True for i in range(5)})
    await _gruppo_zigbee(hass, list(vere.values()))
    _vmc(hass, "giallo", "Velocità 0")
    await banco()
    await _accendi(hass, ZGRUPPO)
    await _avanza(hass, freezer, 1)
    await _servizio(hass, "light", "turn_off", "light.l0")
    chiamate, smetti = _segna_chiamate(hass)
    await _gira(hass, freezer, 5.0)
    smetti()
    per_bersaglio = {b: sum(1 for _t, x in chiamate if x == b) for _t, b in chiamate}
    assert set(per_bersaglio) == {f"light.l{i}" for i in range(1, 5)}
    assert all(9 <= n <= 11 for n in per_bersaglio.values())
    assert _com_e(hass, "light.l0") == (STATE_OFF,)
    _fine_fascia(hass)
    await _gira(hass, freezer, 2.0)
    assert _com_e(hass, "light.l0") == (STATE_OFF,)
    assert all(_com_e(hass, f"light.l{i}") == (STATE_ON, "hs", ARANCIO, 128) for i in range(1, 5))


async def test_controllo_chiamate_per_battito_gruppo_di_home_assistant(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Controllo: gruppo di luci di Home Assistant con 5 lampadine (una risponde in 0,6 s),
    giallo lampeggio: in ogni mezzo periodo al massimo 5 chiamate (una per lampadina, mai al
    gruppo)."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    nomi = [f"l{i}" for i in range(5)]
    await _gruppo_yaml(hass, [f"light.{n}" for n in nomi])
    vere = await _lampadine(hass, {"l0": 0.6}, **dict.fromkeys(nomi, True))
    _vmc(hass, "giallo", "Velocità 0")
    await banco()
    await _accendi(hass, GRUPPO)
    await _gira(hass, freezer, 1.0)
    inizio = dt_util.utcnow()
    chiamate, smetti = _segna_chiamate(hass)
    await _gira(hass, freezer, 10.0)
    smetti()
    per_mezzo_periodo: dict[int, int] = {}
    for istante, bersaglio in chiamate:
        assert bersaglio != GRUPPO
        mezzo = int((istante - inizio).total_seconds() / 0.5)
        per_mezzo_periodo[mezzo] = per_mezzo_periodo.get(mezzo, 0) + 1
    assert max(per_mezzo_periodo.values()) <= 5
    assert vere["light.l0"].massimo_in_corso == 1
    vere["light.l0"].ritardo = 0
    await _gira(hass, freezer, 1.0)


# ======================================================================================
# 8. N1 · Invio su OFF durante la Prova
# ======================================================================================
@pytest.mark.parametrize("ore", [10, 22])
async def test_n1_invio_off_durante_la_prova_spegne(
    hass: HomeAssistant, banco, freezer, ore: int
) -> None:
    """Invio su ON, Prova premuta (alle 10 durante il verde fisso; alle 22 fuori dalla fascia
    08:00-21:00, nessun segnale prima della Prova); al 4° secondo Invio su OFF: entro 1 s la
    lampadina è spenta e il sensore dice «Spento»; poi nessuna chiamata (voce 23: «Con Invio
    su OFF la lampadina si spegne se in quel momento mostra il segnale o la Prova»). 10.3.10:
    la Prova continuava fino alla fine (20 s dopo) e il sensore diceva «Prova in corso · …»."""
    freezer.move_to(_ora(ore))
    chiamate = _servizi_luce(hass)
    _lampadina(hass, **SALOTTO_ACCESO)
    _vmc(hass, "bianco", "Velocità 1")
    await banco()
    await _scegli(hass, LAMPADINA, SALOTTO)
    await _servizio(hass, "switch", "turn_on", INVIO)
    await _servizio(hass, "button", "press", PROVA)
    await _avanza(hass, freezer, 4)
    assert _testo(hass).startswith("Prova in corso · ")
    await _servizio(hass, "switch", "turn_off", INVIO)
    await _avanza(hass, freezer, 1)
    assert hass.states.get(SALOTTO).state == STATE_OFF
    assert _testo(hass) == "Spento"
    fatte = len(chiamate)
    for _ in range(25):
        await _avanza(hass, freezer, 1)
    assert len(chiamate) == fatte
    assert hass.states.get(SALOTTO).state == STATE_OFF


# ======================================================================================
# Tempo reale (niente orologio finto)
# ======================================================================================
def _tutto_il_giorno(hass: HomeAssistant) -> None:
    """Ora Fine = Ora Inizio: la fascia è tutto il giorno (in tempo reale l'ora è quella vera)."""
    segnale = _segnale(hass)
    segnale.imposta({OGGETTO_FINE: segnale.valori["segnale_luminoso_start_time"]})


def _fine_tempo_reale(hass: HomeAssistant) -> None:
    """Il segnale finisce: una fascia di un minuto che non comprende adesso."""
    adesso = dt_util.now().time()
    inizio = adesso.replace(hour=(adesso.hour + 1) % 24, second=0, microsecond=0)
    _segnale(hass).imposta({
        "segnale_luminoso_start_time": inizio,
        OGGETTO_FINE: inizio.replace(minute=(inizio.minute + 1) % 60),
    })


async def _prossimo_battito(vera: Lampadina, scarto: float) -> None:
    """Aspetta il prossimo comando alla lampadina ``vera``, poi ``scarto`` s."""
    quanti = len(vera.tempi)
    while len(vera.tempi) == quanti:
        await asyncio.sleep(0.005)
    await asyncio.sleep(scarto)


async def test_f1_tempo_reale_gruppo_spenta_dalla_sua_app(hass: HomeAssistant, banco) -> None:
    """In tempo reale: alfa del gruppo [alfa, beta] spenta dalla sua app durante il giallo
    lampeggio: resta spenta. 10.3.10: si riaccendeva."""
    await _gruppo_yaml(hass, [ALFA, BETA])
    vere = await _lampadine(hass, alfa=True, beta=True)
    _vmc(hass, "giallo", "Velocità 0")
    await banco()
    _tutto_il_giorno(hass)
    await _accendi(hass, GRUPPO)
    await asyncio.sleep(1.2)
    vere[ALFA].dalla_sua_app(is_on=False)
    da = len(vere[ALFA].tempi)
    await asyncio.sleep(2.0)
    assert _livelli(vere[ALFA], da) == []
    assert _com_e(hass, ALFA) == (STATE_OFF,)


async def test_f1_tempo_reale_sola_spenta_dalla_sua_app(hass: HomeAssistant, banco) -> None:
    """In tempo reale, lampadina sola: alfa spenta dalla sua app durante il giallo lampeggio:
    «In pausa: lampadina spenta a mano» e resta spenta. 10.3.10: si riaccendeva."""
    vere = await _lampadine(hass, alfa=True)
    _vmc(hass, "giallo", "Velocità 0")
    await banco()
    _tutto_il_giorno(hass)
    await _accendi(hass, ALFA)
    await asyncio.sleep(1.2)
    vere[ALFA].dalla_sua_app(is_on=False)
    await asyncio.sleep(2.0)
    assert _testo_del_segnale(hass) == IN_PAUSA
    assert _com_e(hass, ALFA) == (STATE_OFF,)


async def test_f1_tempo_reale_gruppo_spenta_con_un_battito_in_volo(
    hass: HomeAssistant, banco
) -> None:
    """In tempo reale: alfa del gruppo [alfa, beta] (risposta in 0,2 s) spenta da Home Assistant
    0,4 s dopo un battito: resta spenta e alla fine resta spenta; beta torna com'era. 10.3.10:
    il battito partito prima del suo «off» la riaccendeva."""
    await _gruppo_yaml(hass, [ALFA, BETA])
    vere = await _lampadine(hass, {"alfa": 0.2}, alfa=True, beta=True)
    _vmc(hass, "giallo", "Velocità 0")
    await banco()
    _tutto_il_giorno(hass)
    await _accendi(hass, GRUPPO)
    await asyncio.sleep(1.2)
    await _prossimo_battito(vere[BETA], 0.4)
    await hass.services.async_call("light", "turn_off", {"entity_id": ALFA}, blocking=False)
    await asyncio.sleep(2.0)
    assert _com_e(hass, ALFA) == (STATE_OFF,)
    _fine_tempo_reale(hass)
    await asyncio.sleep(1.5)
    assert _com_e(hass, ALFA) == (STATE_OFF,)
    assert _com_e(hass, BETA) == (STATE_ON, "hs", ARANCIO, 128)


async def test_f2_tempo_reale_gruppo_lampadina_lenta(hass: HomeAssistant, banco) -> None:
    """In tempo reale: giallo lampeggio sul gruppo [alfa, beta], alfa risponde in 0,6 s; in 6 s
    alfa riceve punto alto e punto basso alternati, una chiamata alla volta. 10.3.10: solo il
    punto alto."""
    await _gruppo_yaml(hass, [ALFA, BETA])
    vere = await _lampadine(hass, {"alfa": 0.6}, alfa=True, beta=True)
    _vmc(hass, "giallo", "Velocità 0")
    await banco()
    _tutto_il_giorno(hass)
    await _accendi(hass, GRUPPO)
    await asyncio.sleep(0.2)
    da = len(vere[ALFA].tempi)
    await asyncio.sleep(6)
    alfa = _livelli(vere[ALFA], da)
    vere[ALFA].ritardo = 0
    await asyncio.sleep(0.8)
    assert BASSA in alfa and ALTA in alfa and _alterna(alfa), alfa
    assert vere[ALFA].massimo_in_corso == 1
