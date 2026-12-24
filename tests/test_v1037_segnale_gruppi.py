"""10.3.7: il Segnale Luminoso con i GRUPPI di lampadine, correzioni dell'audit della 10.3.5.

Gruppi veri di Home Assistant (piattaforma ``group``, anche come aiutante con la sua voce di
configurazione), lampadine vere (``LampadinaVera``: i servizi ``light.*`` passano dal livello di
Home Assistant) e gruppi «di un'integrazione» (``group_entities``).

1. Colore fisso lampadina per lampadina (M2): una lampadina del gruppo che torna spenta o con il
   suo bianco dopo la corrente, o che un'altra automazione mette di un altro colore, torna al
   colore del segnale (prima si guardava solo il colore medio del gruppo).
2. Ritmo lampadina per lampadina (M3): una lampadina lenta o che non risponde non rallenta né
   ferma il lampeggio delle altre (prima il battito era una chiamata al gruppo intero).
3. Decisione del proprietario «Resta spenta, le altre vanno»: una lampadina del gruppo spenta a
   mano resta spenta fino alla fine del segnale e alla fine resta come l'ha lasciata l'utente;
   le altre continuano e tornano com'erano. Spegnere tutto il gruppo è la pausa di prima. Vale
   anche per il gruppo «Tutte le entità» (B8) e dopo un riavvio vero.
4. Lampadina aggiunta al gruppo durante il segnale (B5), gruppo eliminato durante il segnale
   (B6), Invio su OFF con una lampadina del gruppo senza corrente (B7), rimessa con una
   lampadina che non risponde mai (B4, rilascio lampadina per lampadina).

Ogni prova ``test_*`` qui sotto non passa sulla 10.3.6 (main d86a356) e passa con la 10.3.7,
tranne quelle con «controllo» nel nome, che passano su tutte e due.
"""

from __future__ import annotations

import asyncio
from datetime import timedelta
from pathlib import Path
from typing import Any

import pytest
from homeassistant.components.light import ColorMode, LightEntity
from homeassistant.const import STATE_OFF, STATE_ON
from homeassistant.core import HomeAssistant, State, callback
from homeassistant.helpers import entity_registry as er
from homeassistant.helpers.event import async_track_state_change_event
from homeassistant.helpers.group import GenericGroup
from homeassistant.setup import async_setup_component
from pytest_homeassistant_custom_component.common import (
    MockConfigEntry,
    async_fire_time_changed,
    async_fire_time_changed_exact,
)

import custom_components.vmc_master  # noqa: F401  # prima delle fixture (vedi conftest)
from custom_components.vmc_master.nativa.assemblaggio import aggiungi_con_piattaforme
from custom_components.vmc_master.nativa.segnale import (
    DATI_SEGNALI,
    IN_PAUSA,
    MEMBRI,
    OGGETTO_FINE,
    OGGETTO_IN_CORSO,
    OGGETTO_INVIO,
    OGGETTO_LAMPADINA,
    RIPROVA_SECONDI,
    USATA,
    entity_id,
)
from tests.nativa.passaggio.banco import aggiungi_e_avvia, riavvio, voce
from tests.test_v101_voce_notifiche import _ricorda
from tests.test_v103_segnale_luminoso import (  # noqa: F401  (banco: fixture)
    IN_CORSO,
    _avanza,
    _ora,
    _ricorda_impostazioni,
    _scegli,
    _scegli_doppione,
    _servizio,
    _vmc,
    banco,
)
from tests.test_v1032_segnale import LampadinaVera

ALFA, BETA, GAMMA, DELTA = "light.alfa", "light.beta", "light.gamma", "light.delta"
GRUPPO = "light.gruppo"
VERDE_HS = (110.588, 100.0)
GIALLO_HS = (51.765, 100.0)
ROSSO_HS = (0.0, 100.0)
ARANCIO = (30.0, 50.0)
GIALLO_LAMPEGGIO = "Giallo, lampeggio veloce"
SPENTE = "spente_a_mano"  # 10.3.7: nella fotografia di un gruppo (segnale.SPENTE)


# ------------------------------------------------------------------------------- banco
def _della(dominio: str, oggetto: str, nome: str = "prova") -> str:
    return entity_id(dominio, oggetto, nome)


def _testo_di(hass: HomeAssistant, nome: str = "prova") -> str:
    return hass.states.get(_della("sensor", OGGETTO_IN_CORSO, nome)).state


async def _accendi(hass: HomeAssistant, lampadina: str, nome: str = "prova") -> None:
    await _scegli_doppione(hass, _della("select", OGGETTO_LAMPADINA, nome), lampadina)
    await _servizio(hass, "switch", "turn_on", _della("switch", OGGETTO_INVIO, nome))


async def _ora_fine(hass: HomeAssistant, nome: str = "prova", ora: str = "10:00:00") -> None:
    await _servizio(hass, "time", "set_value", _della("time", OGGETTO_FINE, nome), time=ora)
    await hass.async_block_till_done()


def _vmc_di(hass: HomeAssistant, nome: str, led: str, velocita: str) -> None:
    hass.states.async_set(
        f"sensor.vmc_{nome}_status_ventola_lettura_codice_interpretato_interfaccia", velocita
    )
    hass.states.async_set(f"sensor.vmc_{nome}_stato_led_interfaccia", led)


def _com_e(hass: HomeAssistant, lampadina: str) -> tuple[Any, ...]:
    """(stato,) se spenta; (on, modo, tinta e saturazione, luminosità) se accesa."""
    stato = hass.states.get(lampadina)
    if stato.state != STATE_ON:
        return (stato.state,)
    a = stato.attributes
    return (STATE_ON, a.get("color_mode"), tuple(a["hs_color"]) if a.get("hs_color") else None,
            a.get("brightness"))


async def _lampadine(hass: HomeAssistant, **accese: bool) -> dict[str, LampadinaVera]:
    """Lampadine vere accese (arancio tenue 128) o spente."""
    vere = {}
    for nome, acceso in accese.items():
        vere[f"light.{nome}"] = LampadinaVera(nome, acceso)
    await (await aggiungi_con_piattaforme(hass))("light", list(vere.values()))
    await hass.async_block_till_done()
    return vere


async def _gruppo_yaml(hass: HomeAssistant, membri: list[str]) -> None:
    assert await async_setup_component(
        hass,
        "light",
        {"light": [{"platform": "group", "name": "gruppo", "unique_id": "g_gruppo",
                    "entities": membri}]},
    )
    await hass.async_block_till_done()


async def _gruppo_aiutante(
    hass: HomeAssistant, membri: list[str], tutte: bool = False
) -> MockConfigEntry:
    """Il gruppo di luci creato da Impostazioni → Aiutanti (voce di configurazione «group»;
    ``tutte``: «Tutte le entità», acceso solo se sono accese tutte le sue lampadine)."""
    voce_gruppo = MockConfigEntry(
        domain="group",
        title="gruppo",
        options={"group_type": "light", "name": "gruppo", "entities": membri,
                 "hide_members": False, "all": tutte},
    )
    voce_gruppo.add_to_hass(hass)
    assert await hass.config_entries.async_setup(voce_gruppo.entry_id)
    await hass.async_block_till_done()
    return voce_gruppo


async def _verde_su_gruppo_di(hass: HomeAssistant, banco, freezer, n: int = 2):
    """Verde fisso sul gruppo di ``n`` lampadine accese (alfa, beta, gamma, delta)."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    nomi = ["alfa", "beta", "gamma", "delta"][:n]
    await _gruppo_yaml(hass, [f"light.{nome}" for nome in nomi])
    vere = await _lampadine(hass, **dict.fromkeys(nomi, True))
    _vmc(hass, "bianco", "Velocità 1")
    segnale = await banco()
    await _accendi(hass, GRUPPO)
    assert _testo_di(hass) == "Verde fisso"
    assert all(_com_e(hass, f"light.{nome}")[2] == VERDE_HS for nome in nomi)
    return segnale, vere


class GruppoIntegrazione(LightEntity):
    """Un gruppo di un'integrazione (ZHA, MQTT): ``group_entities``, i comandi alle sue
    lampadine, lo stato ricalcolato dalle lampadine e i membri che possono cambiare senza
    ricaricare l'entità."""

    _attr_should_poll = False
    _attr_supported_color_modes = {ColorMode.HS}
    _attr_color_mode = ColorMode.HS

    def __init__(self, membri: list[LampadinaVera]) -> None:
        self._membri = membri
        self.entity_id = "light.zgruppo"
        self._attr_unique_id = "zgruppo"
        self._attr_name = "zgruppo"
        self.group = GenericGroup(self, [m.entity_id for m in membri])
        self._togli: Any = None

    def cambia_membri(self, membri: list[LampadinaVera]) -> None:
        self._membri = membri
        self.group._member_entity_ids = [m.entity_id for m in membri]  # noqa: SLF001
        self.group.__dict__.pop("member_entity_ids", None)  # cached_property
        self._ascolta()
        self.async_write_ha_state()

    @property
    def is_on(self) -> bool:
        return any(m.is_on for m in self._membri)

    @property
    def hs_color(self) -> tuple[float, float] | None:
        accese = [m.hs_color for m in self._membri if m.is_on]
        return accese[0] if accese else None

    def _ascolta(self) -> None:
        if self._togli:
            self._togli()

        @callback
        def membro_cambiato(_evento: Any) -> None:
            self.async_write_ha_state()

        self._togli = async_track_state_change_event(
            self.hass, [m.entity_id for m in self._membri], membro_cambiato
        )

    async def async_added_to_hass(self) -> None:
        self._ascolta()

    async def async_turn_on(self, **kwargs: Any) -> None:
        for membro in self._membri:
            await membro.async_turn_on(**kwargs)

    async def async_turn_off(self, **kwargs: Any) -> None:
        for membro in self._membri:
            await membro.async_turn_off(**kwargs)


class LampadinaLenta(LampadinaVera):
    """Con ``blocca`` vero non risponde (la chiamata resta in corso senza errore) finché
    ``sblocca`` non si apre; con ``ritardo`` risponde dopo quei secondi."""

    def __init__(self, oggetto: str, acceso: bool, ritardo: float = 0.0) -> None:
        super().__init__(oggetto, acceso)
        self.blocca = False
        self.ritardo = ritardo
        self.sblocca = asyncio.Event()

    async def _aspetta(self) -> None:
        if self.ritardo:
            await asyncio.sleep(self.ritardo)
        if self.blocca:
            await self.sblocca.wait()

    async def async_turn_on(self, **kwargs: Any) -> None:
        await self._aspetta()
        await super().async_turn_on(**kwargs)

    async def async_turn_off(self, **kwargs: Any) -> None:
        await self._aspetta()
        await super().async_turn_off(**kwargs)


async def _gira(hass: HomeAssistant, freezer, secondi: float, passo: float = 0.05) -> None:
    """Il tempo passa senza async_block_till_done (aspetterebbe le chiamate in corso), con i
    conti alla rovescia all'istante esatto: a ogni passo qualche giro del ciclo degli eventi."""
    for _ in range(round(secondi / passo)):
        freezer.tick(timedelta(seconds=passo))
        async_fire_time_changed_exact(hass)
        for _giro in range(20):
            await asyncio.sleep(0)


async def _libera(hass: HomeAssistant, *lente: LampadinaLenta) -> None:
    for lenta in lente:
        lenta.blocca = False
        lenta.sblocca.set()
    await hass.async_block_till_done()


# ========================================= 1. colore fisso lampadina per lampadina (M2)
async def test_lampadina_del_gruppo_torna_spenta_dopo_la_corrente(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Alfa resta senza corrente e torna SPENTA (il gruppo resta acceso verde con beta): come
    una lampadina sola il verde torna entro 1 s (prima alfa restava spenta per tutto il segnale
    e il sensore diceva «Verde fisso»)."""
    _segnale, vere = await _verde_su_gruppo_di(hass, banco, freezer, 2)
    vere[ALFA].disponibile(False)
    await hass.async_block_till_done()
    vere[ALFA]._attr_is_on = False  # noqa: SLF001
    vere[ALFA].disponibile(True)
    await hass.async_block_till_done()
    await _avanza(hass, freezer, 1)
    assert _com_e(hass, ALFA)[2:] == (VERDE_HS, 153)
    assert _testo_di(hass) == "Verde fisso"


async def test_lampadina_del_gruppo_torna_col_suo_bianco(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Alfa (gruppo di 3) torna dalla mancanza di corrente accesa con il suo bianco caldo
    2700 K entro 5 s dal comando del segnale: il suo stato porta ancora il Context della
    chiamata del segnale e il gruppo lo copia; il verde torna lo stesso (prima il cambio
    sembrava «nostro» e alfa restava bianca)."""
    _segnale, vere = await _verde_su_gruppo_di(hass, banco, freezer, 3)
    vere[ALFA].disponibile(False)
    await hass.async_block_till_done()
    vere[ALFA]._attr_color_mode = ColorMode.COLOR_TEMP  # noqa: SLF001
    vere[ALFA]._attr_color_temp_kelvin = 2700  # noqa: SLF001
    vere[ALFA]._attr_hs_color = (28.0, 64.0)  # noqa: SLF001
    vere[ALFA]._attr_brightness = 255  # noqa: SLF001
    vere[ALFA].disponibile(True)
    await hass.async_block_till_done()
    await _avanza(hass, freezer, 1)
    assert _com_e(hass, ALFA)[1:] == ("hs", VERDE_HS, 153)


@pytest.mark.parametrize(("caso", "quante"), [("spenta", 2), ("rossa", 4)])
async def test_lampadina_del_gruppo_10_s_dopo_il_comando(
    hass: HomeAssistant, banco, freezer, caso: str, quante: int
) -> None:
    """10 s dopo il comando del segnale: alfa torna spenta dalla mancanza di corrente (gruppo di
    2) o un'altra automazione la mette rossa (gruppo di 4: la tinta media del gruppo resta entro
    30° dal verde). Il verde torna su alfa (al massimo ``CORREZIONI_MAX`` volte)."""
    segnale, vere = await _verde_su_gruppo_di(hass, banco, freezer, quante)
    await _avanza(hass, freezer, 10)
    if caso == "rossa":
        await _servizio(hass, "light", "turn_on", ALFA, rgb_color=[255, 0, 0])
    else:
        vere[ALFA].disponibile(False)
        await hass.async_block_till_done()
        vere[ALFA]._attr_is_on = False  # noqa: SLF001
        vere[ALFA].disponibile(True)
        await hass.async_block_till_done()
    await _avanza(hass, freezer, 1)
    assert _com_e(hass, ALFA)[2:] == (VERDE_HS, 153)
    assert segnale._correzioni.get(ALFA, 0) == (1 if caso == "rossa" else 0)  # noqa: SLF001  (10.3.11: per lampadina)
    assert all(_com_e(hass, f"light.{n}")[2] == VERDE_HS for n in ("beta", "gamma", "delta")[: quante - 1])


async def test_controllo_correzioni_max_con_un_gruppo(hass: HomeAssistant, banco, freezer) -> None:
    """Controllo: un'altra automazione rimette alfa a 2700 K 5 volte, ogni 10 s: il verde si
    rimette 3 volte (``CORREZIONI_MAX``), poi alfa resta come la vuole l'automazione."""
    segnale, _vere = await _verde_su_gruppo_di(hass, banco, freezer, 3)
    esiti = []
    for _ in range(5):
        await _avanza(hass, freezer, 10)
        await _servizio(hass, "light", "turn_on", ALFA, color_temp_kelvin=2700, brightness=255)
        await _avanza(hass, freezer, 1)
        esiti.append((segnale._correzioni.get(ALFA, 0), _com_e(hass, ALFA)[2] == VERDE_HS))  # noqa: SLF001
    assert esiti == [(1, True), (2, True), (3, True), (3, False), (3, False)]


# ============================================== 2. ritmo lampadina per lampadina (M3)
async def test_gruppo_con_una_lampadina_che_non_risponde_non_ferma_le_altre(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Giallo lampeggio sul gruppo [alfa, beta]; alfa non risponde più (le chiamate restano in
    corso): beta riceve i suoi 20 battiti in 10 s e alfa al massimo una chiamata alla volta
    (prima beta riceveva 1 comando in 10 s e restava ferma)."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    alfa, beta = LampadinaLenta("alfa", True), LampadinaVera("beta", True)
    await _gruppo_yaml(hass, [ALFA, BETA])
    await (await aggiungi_con_piattaforme(hass))("light", [alfa, beta])
    await hass.async_block_till_done()
    _vmc(hass, "giallo", "Velocità 0")
    await banco()
    await _accendi(hass, GRUPPO)
    await _avanza(hass, freezer, 0.5)
    alfa.blocca = True
    fatte_beta, fatte_alfa = len(beta.chiamate), len(alfa.chiamate)
    await _gira(hass, freezer, 10)
    arrivate = len(beta.chiamate) - fatte_beta
    await _libera(hass, alfa)
    assert 19 <= arrivate <= 21, arrivate
    assert len(alfa.chiamate) - fatte_alfa <= 2


async def test_gruppo_con_una_lampadina_che_risponde_dopo_5_s(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Alfa risponde dopo 5 s a ogni comando (una lampadina lontana): beta riceve 40 comandi in
    20 s, alfa uno ogni 5 s (prima beta 4 su 40: il suo lampeggio seguiva alfa). Dalla 10.3.16
    il verde ad alfa parte dopo le chiamate ancora in volo ad alfa: arriva entro 15 s (finite
    tutte prima della fine della prova)."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    alfa, beta = LampadinaLenta("alfa", True, ritardo=5.0), LampadinaVera("beta", True)
    await _gruppo_yaml(hass, [ALFA, BETA])
    await (await aggiungi_con_piattaforme(hass))("light", [alfa, beta])
    await hass.async_block_till_done()
    _vmc(hass, "giallo", "Velocità 0")
    await banco()
    await _scegli(hass, _della("select", OGGETTO_LAMPADINA), GRUPPO)
    await hass.services.async_call(
        "switch", "turn_on", {"entity_id": _della("switch", OGGETTO_INVIO)}, blocking=True
    )
    fatte = len(beta.chiamate)
    await _gira(hass, freezer, 20)
    arrivate, ad_alfa = len(beta.chiamate) - fatte, len(alfa.chiamate)
    _vmc(hass, "bianco", "Velocità 1")
    await _gira(hass, freezer, 15)
    assert arrivate >= 39, arrivate
    assert 3 <= ad_alfa <= 5, ad_alfa
    assert alfa.hs_color == pytest.approx(VERDE_HS, abs=0.01)  # il verde, per ultimo


# ========================== 3. «Resta spenta, le altre vanno» (decisione del proprietario)
@pytest.mark.parametrize(
    ("led", "velocita", "testo", "colore"),
    [("bianco", "Velocità 1", "Verde fisso", VERDE_HS),
     ("giallo", "Velocità 0", GIALLO_LAMPEGGIO, GIALLO_HS)],
)
async def test_lampadina_del_gruppo_spenta_a_mano_resta_spenta(
    hass: HomeAssistant, banco, freezer, led: str, velocita: str, testo: str, colore: Any
) -> None:
    """Segnale sul gruppo [alfa, beta] (alfa accesa arancio, beta spenta prima del segnale);
    l'utente spegne solo alfa: alfa resta spenta (né il colore fisso né il ritmo la
    riaccendono, anche dopo un cambio di situazione), beta continua; nessuna pausa. A fine
    fascia alfa resta spenta come l'ha lasciata l'utente, beta torna spenta com'era. Prima
    il lampeggio la riaccendeva entro 1 s e a fine fascia tornava accesa."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    await _gruppo_yaml(hass, [ALFA, BETA])
    vere = await _lampadine(hass, alfa=True, beta=False)
    _vmc(hass, led, velocita)
    segnale = await banco()
    await _accendi(hass, GRUPPO)
    await _avanza(hass, freezer, 1)
    await _servizio(hass, "light", "turn_off", ALFA)
    fatte = len(vere[ALFA].chiamate)
    for _ in range(4):
        await _avanza(hass, freezer, 0.5)
    assert _com_e(hass, ALFA) == (STATE_OFF,)
    assert segnale.pausa is None and _testo_di(hass) == testo
    assert _com_e(hass, BETA)[2] == colore
    _vmc(hass, "rosso", "Velocità 1")  # un'altra situazione: alfa resta spenta
    await _avanza(hass, freezer, 1)
    assert _testo_di(hass) == "Rosso fisso"
    assert _com_e(hass, ALFA) == (STATE_OFF,) and _com_e(hass, BETA)[2] == ROSSO_HS
    assert len(vere[ALFA].chiamate) == fatte
    await _ora_fine(hass)
    await _avanza(hass, freezer, 1)
    assert _com_e(hass, ALFA) == (STATE_OFF,)
    assert _com_e(hass, BETA) == (STATE_OFF,)
    assert len(vere[ALFA].chiamate) == fatte


async def test_lampadina_spenta_a_mano_e_riaccesa_resta_come_la_vuole_l_utente(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Alfa spenta a mano e poi riaccesa a mano (bianco caldo) durante il segnale: la VMC non
    la tocca più fino alla fine e alla fine resta come l'ha lasciata l'utente; beta torna
    com'era (accesa arancio)."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    await _gruppo_yaml(hass, [ALFA, BETA])
    await _lampadine(hass, alfa=True, beta=True)
    _vmc(hass, "giallo", "Velocità 0")
    await banco()
    await _accendi(hass, GRUPPO)
    await _servizio(hass, "light", "turn_off", ALFA)
    await _servizio(hass, "light", "turn_on", ALFA, color_temp_kelvin=2700, brightness=200)
    for _ in range(4):
        await _avanza(hass, freezer, 0.5)
    assert _com_e(hass, ALFA)[1] == "color_temp"
    await _ora_fine(hass)
    await _avanza(hass, freezer, 1)
    assert _com_e(hass, ALFA)[1::2] == ("color_temp", 200)
    assert _com_e(hass, BETA) == (STATE_ON, "hs", ARANCIO, 128)


async def test_controllo_tutte_le_lampadine_del_gruppo_spente_a_mano(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Controllo: spegnere tutte le lampadine del gruppo (o il gruppo) è la pausa di sempre:
    «In pausa: lampadina spenta a mano», restano spente."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    await _gruppo_yaml(hass, [ALFA, BETA])
    await _lampadine(hass, alfa=True, beta=True)
    _vmc(hass, "giallo", "Velocità 0")
    segnale = await banco()
    await _accendi(hass, GRUPPO)
    await _avanza(hass, freezer, 1)
    await hass.services.async_call("light", "turn_off", {"entity_id": [ALFA, BETA]}, blocking=True)
    await hass.async_block_till_done()
    await _avanza(hass, freezer, 1)
    assert segnale.pausa == (GRUPPO, "giallo_ferma") and _testo_di(hass) == IN_PAUSA
    assert _com_e(hass, ALFA) == _com_e(hass, BETA) == (STATE_OFF,)


async def test_gruppo_tutte_le_entita_spento_in_parte(
    hass: HomeAssistant, banco, freezer
) -> None:
    """B8: gruppo aiutante «Tutte le entità» (acceso solo con tutte accese), verde fisso;
    l'utente spegne solo alfa: il gruppo risulta spento ma beta è ancora accesa, quindi non è
    la pausa: beta continua (anche col giallo dopo), alfa resta spenta; a fine fascia beta
    torna spenta com'era (prima la pausa e poi la fotografia nuova prendeva beta verde, che a
    fine fascia restava verde)."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    await _lampadine(hass, alfa=True, beta=False)
    await _gruppo_aiutante(hass, [ALFA, BETA], tutte=True)
    _vmc(hass, "bianco", "Velocità 1")
    segnale = await banco()
    await _accendi(hass, GRUPPO)
    assert hass.states.get(GRUPPO).state == STATE_ON
    await _servizio(hass, "light", "turn_off", ALFA)
    assert segnale.pausa is None and _testo_di(hass) == "Verde fisso"
    _vmc(hass, "giallo", "Velocità 1")
    await _avanza(hass, freezer, 1)
    assert _com_e(hass, BETA)[2] == GIALLO_HS and _com_e(hass, ALFA) == (STATE_OFF,)
    await _ora_fine(hass)
    await _avanza(hass, freezer, 1)
    assert _com_e(hass, BETA) == (STATE_OFF,)
    assert _com_e(hass, ALFA) == (STATE_OFF,)


@pytest.mark.parametrize("expected_lingering_timers", [True])
async def test_lampadina_spenta_a_mano_resta_spenta_dopo_un_riavvio_vero(
    hass: HomeAssistant, freezer, tmp_path: Path, socket_enabled
) -> None:
    """VMC «master» nativa (fuori linea: viola, lampeggio veloce) sul gruppo [alfa, beta];
    l'utente spegne alfa; Home Assistant si riavvia (stati da ripristinare e registro salvati):
    dopo il riavvio alfa resta spenta (la lampadina spenta a mano è nella fotografia salvata) e
    beta lampeggia; a fine fascia alfa resta spenta e beta torna com'era."""
    freezer.move_to(_ora(10))
    master = voce("master")
    await _gruppo_yaml(hass, [ALFA, BETA])
    await _lampadine(hass, alfa=True, beta=True)
    await aggiungi_e_avvia(hass, [master])
    await _scegli(hass, "select.vmc_master_selected_light_entity", GRUPPO)
    await _servizio(hass, "switch", "turn_on", "switch.vmc_master_segnale_luminoso")
    await _avanza(hass, freezer, 0.5)
    await _servizio(hass, "light", "turn_off", ALFA)
    await _avanza(hass, freezer, 1)
    assert hass.states.get(ALFA).state == STATE_OFF
    async with riavvio(hass, [master], str(tmp_path)) as nuovo:
        await _gruppo_yaml(nuovo, [ALFA, BETA])
        alfa, beta = LampadinaVera("alfa", False), LampadinaVera("beta", True)
        beta._attr_hs_color, beta._attr_brightness = (275.294, 100.0), 153  # noqa: SLF001  (viola)
        await (await aggiungi_con_piattaforme(nuovo))("light", [alfa, beta])
        await nuovo.async_block_till_done()
        vere = {ALFA: alfa, BETA: beta}
        await aggiungi_e_avvia(nuovo, [])
        await nuovo.async_block_till_done()
        segnale = next(s for s in nuovo.data[DATI_SEGNALI] if s.nome == "master")
        assert segnale.fotografia[SPENTE] == [ALFA]
        for _ in range(4):
            await _avanza(nuovo, freezer, 0.5)
        assert nuovo.states.get("sensor.vmc_master_segnale_luminoso_in_corso").state == (
            "Viola, lampeggio veloce"
        )
        assert vere[ALFA].chiamate == [] and len(vere[BETA].chiamate) >= 3
        await _servizio(nuovo, "time", "set_value", "time.vmc_master_segnale_luminoso_end_time",
                        time="10:00:00")
        await _avanza(nuovo, freezer, 1)
        assert _com_e(nuovo, ALFA) == (STATE_OFF,)
        assert _com_e(nuovo, BETA) == (STATE_ON, "hs", ARANCIO, 128)


async def test_lampadina_spenta_a_mano_e_rinominata_resta_spenta(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Gruppo di un'integrazione [alfa, beta], giallo lampeggio; l'utente spegne alfa e poi la
    rinomina nel registro delle entità (alfa_2, il gruppo la segue): alfa_2 resta spenta (la
    lampadina spenta a mano ha il nome nuovo nella fotografia), beta continua; a fine fascia
    alfa_2 resta spenta e beta torna com'era (accesa arancio)."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    vere = await _lampadine(hass, alfa=True, beta=True)
    gruppo = GruppoIntegrazione([vere[ALFA], vere[BETA]])
    await (await aggiungi_con_piattaforme(hass))("light", [gruppo])
    await hass.async_block_till_done()
    _vmc(hass, "giallo", "Velocità 0")
    segnale = await banco()
    await _accendi(hass, "light.zgruppo")
    await _avanza(hass, freezer, 1)
    await _servizio(hass, "light", "turn_off", ALFA)
    er.async_get(hass).async_update_entity(ALFA, new_entity_id="light.alfa_2")
    await hass.async_block_till_done()
    gruppo.cambia_membri([vere[ALFA], vere[BETA]])
    await hass.async_block_till_done()
    fatte, di_beta = len(vere[ALFA].chiamate), len(vere[BETA].chiamate)
    for _ in range(4):
        await _avanza(hass, freezer, 0.5)
    assert len(vere[ALFA].chiamate) == fatte and len(vere[BETA].chiamate) >= di_beta + 3
    assert _com_e(hass, "light.alfa_2") == (STATE_OFF,)
    assert segnale.fotografia[SPENTE] == ["light.alfa_2"]
    await _ora_fine(hass)
    await _avanza(hass, freezer, 1)
    assert _com_e(hass, "light.alfa_2") == (STATE_OFF,)
    assert _com_e(hass, BETA) == (STATE_ON, "hs", ARANCIO, 128)


async def test_lampadina_spenta_a_mano_con_la_fotografia_della_10_3_2(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Aggiornamento dalla 10.3.2 con il giallo lampeggio in corso sul gruppo [alfa, beta]: la
    fotografia salvata non ha le lampadine del gruppo. L'utente spegne alfa: resta spenta per
    tutto il segnale, beta continua. A fine fascia il gruppo torna com'era tutto insieme, come
    con la 10.3.2 (la fotografia non sa com'erano le singole lampadine: anche alfa torna
    accesa arancio)."""
    freezer.move_to(_ora(10))
    _ricorda_impostazioni(hass)
    vecchia = {"entity_id": GRUPPO, "acceso": True, "brightness": 128, "color_mode": "hs",
               "hs_color": [30.0, 50.0]}
    _ricorda(hass, State(IN_CORSO, GIALLO_LAMPEGGIO), {"fotografia": vecchia})
    _ricorda(hass, State(_della("select", OGGETTO_LAMPADINA), GRUPPO), None)
    await _gruppo_yaml(hass, [ALFA, BETA])
    vere = await _lampadine(hass, alfa=True, beta=True)
    _vmc(hass, "giallo", "Velocità 0")
    segnale = await banco()
    await _avanza(hass, freezer, 1)
    await _servizio(hass, "light", "turn_off", ALFA)
    fatte, di_beta = len(vere[ALFA].chiamate), len(vere[BETA].chiamate)
    for _ in range(4):
        await _avanza(hass, freezer, 0.5)
    assert len(vere[ALFA].chiamate) == fatte and len(vere[BETA].chiamate) >= di_beta + 3
    assert segnale.fotografia == {**vecchia, SPENTE: [ALFA]}
    await _ora_fine(hass)
    await _avanza(hass, freezer, 1)
    assert _com_e(hass, ALFA) == _com_e(hass, BETA) == (STATE_ON, "hs", ARANCIO, 128)


# ================================== 4. membri che cambiano, gruppo eliminato, Invio su OFF
async def test_lampadina_aggiunta_al_gruppo_aiutante_ricaricato(
    hass: HomeAssistant, banco, freezer
) -> None:
    """B5: gruppo aiutante [alfa, beta], verde fisso; l'utente aggiunge gamma (accesa arancio)
    dall'interfaccia (la voce si ricarica): gamma mostra il verde e a fine fascia torna com'era
    (prima restava verde)."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    await _lampadine(hass, alfa=True, beta=False, gamma=True)
    voce_gruppo = await _gruppo_aiutante(hass, [ALFA, BETA])
    _vmc(hass, "bianco", "Velocità 1")
    segnale = await banco()
    alfa_prima, gamma_prima = _com_e(hass, ALFA), _com_e(hass, GAMMA)
    await _accendi(hass, GRUPPO)
    hass.config_entries.async_update_entry(
        voce_gruppo, options={**voce_gruppo.options, "entities": [ALFA, BETA, GAMMA]}
    )
    await hass.config_entries.async_reload(voce_gruppo.entry_id)
    await hass.async_block_till_done()
    await _avanza(hass, freezer, 2)
    assert _com_e(hass, GAMMA)[2] == VERDE_HS
    assert [m["entity_id"] for m in segnale.fotografia[MEMBRI]] == [ALFA, BETA, GAMMA]
    await _ora_fine(hass)
    await _avanza(hass, freezer, 2)
    assert _com_e(hass, ALFA) == alfa_prima
    assert _com_e(hass, BETA) == (STATE_OFF,)
    assert _com_e(hass, GAMMA) == gamma_prima


async def test_lampadina_aggiunta_al_gruppo_di_un_integrazione(
    hass: HomeAssistant, banco, freezer
) -> None:
    """B5: gruppo di un'integrazione (i membri cambiano senza ricaricare l'entità), giallo
    lampeggio: gamma aggiunta lampeggia e a fine fascia torna com'era (prima restava gialla)."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    vere = await _lampadine(hass, alfa=True, beta=False, gamma=True)
    gruppo = GruppoIntegrazione([vere[ALFA], vere[BETA]])
    await (await aggiungi_con_piattaforme(hass))("light", [gruppo])
    await hass.async_block_till_done()
    _vmc(hass, "giallo", "Velocità 0")
    await banco()
    await _accendi(hass, "light.zgruppo")
    gamma_prima = _com_e(hass, GAMMA)
    gruppo.cambia_membri([vere[ALFA], vere[BETA], vere[GAMMA]])
    await hass.async_block_till_done()
    for _ in range(4):
        await _avanza(hass, freezer, 0.5)
    assert len(vere[GAMMA].chiamate) >= 2
    await _ora_fine(hass)
    await _avanza(hass, freezer, 2)
    assert _com_e(hass, GAMMA) == gamma_prima


async def test_gruppo_scelto_eliminato_durante_il_segnale(
    hass: HomeAssistant, banco, freezer
) -> None:
    """B6: verde fisso sul gruppo aiutante [alfa, beta]; la «seconda» ha scelto alfa e aspetta.
    L'utente elimina il gruppo: alfa e beta tornano com'erano e la «seconda» prende alfa (prima
    restavano verdi e la «seconda» restava «usata» per sempre)."""
    freezer.move_to(_ora(10) + timedelta(seconds=20))
    await _lampadine(hass, alfa=True, beta=False)
    voce_gruppo = await _gruppo_aiutante(hass, [ALFA, BETA])
    _vmc(hass, "bianco", "Velocità 1")
    _vmc_di(hass, "seconda", "giallo", "Velocità 0")
    await banco()
    await banco("seconda")
    await _accendi(hass, GRUPPO)
    await _accendi(hass, ALFA, "seconda")
    assert _testo_di(hass, "seconda") == USATA
    assert await hass.config_entries.async_remove(voce_gruppo.entry_id)
    await hass.async_block_till_done()
    assert hass.states.get(GRUPPO) is None
    await _avanza(hass, freezer, 2)
    assert _com_e(hass, BETA) == (STATE_OFF,)
    assert _testo_di(hass) == "Lampadina non disponibile"
    assert _testo_di(hass, "seconda") == GIALLO_LAMPEGGIO
    await _ora_fine(hass, "seconda")
    await _avanza(hass, freezer, 2)
    assert _com_e(hass, ALFA) == (STATE_ON, "hs", ARANCIO, 128)


@pytest.mark.parametrize("expected_lingering_timers", [True])
async def test_gruppo_scelto_disattivato_durante_il_segnale(
    hass: HomeAssistant, banco, freezer
) -> None:
    """B6: verde fisso sul gruppo aiutante [alfa, beta]; l'utente disattiva il gruppo (resta nel
    registro delle entità, senza stato): alfa e beta tornano com'erano subito (prima restavano
    verdi). Controllo nella stessa prova: il gruppo ricaricato (l'aiutante modificato) non le
    rimette com'erano, il segnale continua."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    vere = await _lampadine(hass, alfa=True, beta=False)
    voce_gruppo = await _gruppo_aiutante(hass, [ALFA, BETA])
    _vmc(hass, "bianco", "Velocità 1")
    await banco()
    await _accendi(hass, GRUPPO)
    fatte = len(vere[ALFA].chiamate)
    assert await hass.config_entries.async_reload(voce_gruppo.entry_id)
    await hass.async_block_till_done()
    await _avanza(hass, freezer, 2)
    assert all(  # al massimo di nuovo il verde, nessuna rimessa com'era
        servizio == "turn_on" and tuple(dati["hs_color"]) == VERDE_HS
        for servizio, dati in vere[ALFA].chiamate[fatte:]
    )
    assert _com_e(hass, ALFA)[2] == VERDE_HS
    er.async_get(hass).async_update_entity(GRUPPO, disabled_by=er.RegistryEntryDisabler.USER)
    await hass.async_block_till_done()
    await _avanza(hass, freezer, 2)
    assert hass.states.get(GRUPPO) is None
    assert _com_e(hass, ALFA) == (STATE_ON, "hs", ARANCIO, 128)
    assert _com_e(hass, BETA) == (STATE_OFF,)
    assert _testo_di(hass) == "Lampadina non disponibile"


async def test_gruppo_eliminato_e_poi_vmc_tolta(hass: HomeAssistant, banco, freezer) -> None:
    """B6 in ``lascia``: il gruppo eliminato e poi la VMC tolta: le lampadine tornano com'erano,
    la «seconda» prende alfa e a fine fascia alfa torna arancio (prima beta restava verde e
    alfa, fotografata verde dalla «seconda», tornava verde)."""
    freezer.move_to(_ora(10) + timedelta(seconds=20))
    await _lampadine(hass, alfa=True, beta=False)
    voce_gruppo = await _gruppo_aiutante(hass, [ALFA, BETA])
    _vmc(hass, "bianco", "Velocità 1")
    _vmc_di(hass, "seconda", "giallo", "Velocità 0")
    prova = await banco()
    await banco("seconda")
    await _accendi(hass, GRUPPO)
    await _accendi(hass, ALFA, "seconda")
    assert await hass.config_entries.async_remove(voce_gruppo.entry_id)
    await hass.async_block_till_done()
    prova.lascia()
    await hass.async_block_till_done()
    await _avanza(hass, freezer, 2)
    assert _testo_di(hass, "seconda") == GIALLO_LAMPEGGIO
    await _ora_fine(hass, "seconda")
    await _avanza(hass, freezer, 2)
    assert _com_e(hass, BETA) == (STATE_OFF,)
    assert _com_e(hass, ALFA) == (STATE_ON, "hs", ARANCIO, 128)


async def test_invio_off_con_una_lampadina_del_gruppo_senza_corrente(
    hass: HomeAssistant, banco, freezer
) -> None:
    """B7: verde fisso sul gruppo [alfa, beta]; beta resta senza corrente; Invio su OFF: alfa si
    spegne subito, beta si spegne appena torna (come una lampadina sola). Prima la fotografia
    «spenta» perdeva le lampadine del gruppo e beta restava accesa."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    await _gruppo_yaml(hass, [ALFA, BETA])
    vere = await _lampadine(hass, alfa=True, beta=True)
    _vmc(hass, "bianco", "Velocità 1")
    await banco()
    await _accendi(hass, GRUPPO)
    vere[BETA].disponibile(False)
    await hass.async_block_till_done()
    await _servizio(hass, "switch", "turn_off", _della("switch", OGGETTO_INVIO))
    assert _com_e(hass, ALFA) == (STATE_OFF,)
    vere[BETA].disponibile(True)  # torna accesa, verde come l'ha lasciata il segnale
    await hass.async_block_till_done()
    await _avanza(hass, freezer, 1)
    assert _com_e(hass, BETA) == (STATE_OFF,)


async def test_rimessa_del_gruppo_con_una_lampadina_bloccata_lascia_le_altre(
    hass: HomeAssistant, banco, freezer
) -> None:
    """B4: la «prova» sul gruppo [alfa, beta], la «terza» ha scelto beta. A fine fascia beta
    torna com'era subito; la chiamata di alfa non risponde mai: la «terza» prende beta 1 s dopo
    la sua rimessa (prima la «prova» teneva beta finché alfa non rispondeva); dopo 10 s la
    chiamata di alfa diventa un errore e si ripete ogni 10 s."""
    freezer.move_to(_ora(10) + timedelta(seconds=20))
    alfa, beta = LampadinaLenta("alfa", True), LampadinaVera("beta", False)
    await _gruppo_yaml(hass, [ALFA, BETA])
    await (await aggiungi_con_piattaforme(hass))("light", [alfa, beta])
    await hass.async_block_till_done()
    _vmc(hass, "bianco", "Velocità 1")
    _vmc_di(hass, "terza", "rosso", "Velocità 1")
    prova = await banco()
    await banco("terza")
    await _accendi(hass, GRUPPO)
    await _accendi(hass, BETA, "terza")
    assert _testo_di(hass, "terza") == USATA
    alfa.blocca = True
    prova.imposta({OGGETTO_FINE: prova.valori["segnale_luminoso_start_time"].replace(hour=10)})
    await _gira(hass, freezer, 2)
    beta_dopo, terza, tenute = _com_e(hass, BETA), _testo_di(hass, "terza"), set(prova._rimettendo)  # noqa: SLF001
    await _gira(hass, freezer, 25, passo=0.5)
    await _libera(hass, alfa)  # prima dei controlli: niente chiamate in corso alla fine
    await _avanza(hass, freezer, RIPROVA_SECONDI + 1)
    assert beta_dopo[2] == ROSSO_HS
    assert terza == "Rosso fisso"
    assert tenute == {ALFA}
    assert _com_e(hass, ALFA) == (STATE_ON, "hs", ARANCIO, 128)
    assert prova._rimettendo == {} and prova.in_attesa == {}  # noqa: SLF001


async def test_prova_su_un_gruppo_finisce_com_era(hass: HomeAssistant, banco, freezer) -> None:
    """La Prova sul gruppo [alfa, beta]: alla fine alfa e beta tornano com'erano. Prima, con
    l'orologio finto delle prove, l'ultimo battito (al gruppo, un passaggio in più) arrivava
    dopo la rimessa (lampadina per lampadina) e restavano viola; in tempo reale non succedeva
    (audit 10.3.5, nota N2). Ora battiti e rimessa vanno tutti lampadina per lampadina."""
    freezer.move_to(_ora(10) + timedelta(seconds=20))
    await _gruppo_yaml(hass, [ALFA, BETA])
    await _lampadine(hass, alfa=True, beta=False)
    _vmc(hass, "bianco", "Velocità 1")
    await banco()
    await _scegli(hass, _della("select", OGGETTO_LAMPADINA), GRUPPO)
    await _servizio(hass, "button", "press", "button.vmc_prova_segnale_luminoso_prova")
    for _ in range(26):
        await _avanza(hass, freezer, 1)
    assert _com_e(hass, ALFA) == (STATE_ON, "hs", ARANCIO, 128)
    assert _com_e(hass, BETA) == (STATE_OFF,)


async def test_controllo_ritmo_con_tutte_le_lampadine_pronte(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Controllo: con alfa e beta che rispondono subito, ognuna riceve 40 comandi in 20 s."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    await _gruppo_yaml(hass, [ALFA, BETA])
    vere = await _lampadine(hass, alfa=True, beta=True)
    _vmc(hass, "giallo", "Velocità 0")
    await banco()
    await _accendi(hass, GRUPPO)
    fatte = {lampadina: len(v.chiamate) for lampadina, v in vere.items()}
    await _gira(hass, freezer, 20)
    assert {lampadina: len(v.chiamate) - fatte[lampadina] for lampadina, v in vere.items()} == {
        ALFA: 40, BETA: 40}
    freezer.tick(timedelta(seconds=1))
    async_fire_time_changed(hass)
    await hass.async_block_till_done()
