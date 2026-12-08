"""10.3.11: correzioni dell'audit della 10.3.9 (agente a4) sull'elenco «Seleziona Lampadina Segnale
Luminoso» e sulle lampadine ricordate dei gruppi (``segnale.py``).

- B1: un gruppo non disponibile di cui il motore non aveva mai letto le lampadine (primo riavvio
  dopo l'aggiornamento dalla 10.3.8, gruppo creato o cambiato a Home Assistant avviato e senza
  corrente prima che il motore lo guardi, gruppo dentro un gruppo) lasciava le sue lampadine
  negli elenchi delle altre VMC. Dalla 10.3.11 per i gruppi di Home Assistant (aiutante «Gruppo»
  e gruppi YAML) valgono le lampadine configurate e per tutti i gruppi quelle dell'ultimo stato
  prima di diventare non disponibili. Limite (detto nella voce 23 e nei README): un gruppo di
  un'altra integrazione mai visto con le sue lampadine non nasconde nulla finché non torna.
- B2: un gruppo scelto altrove rinominato mentre è non disponibile perdeva le sue lampadine.
- B3: un gruppo eliminato dentro un altro gruppo teneva le sue vecchie lampadine (nascoste negli
  elenchi, il gruppo che lo conteneva nascosto, colorate dal segnale, «Lampadina usata da
  un'altra VMC» per chi ne aveva una) fino al riavvio.
- N1: con N VMC gli elenchi si rifacevano 2N-1 volte per un cambio che conta invece di N.
- N2: ogni VMC rifaceva il giro su tutte le luci per ogni cambio che conta.

Lampadine vere (``LampadinaVera``), gruppi veri di Home Assistant (piattaforma ``group`` YAML con
unique_id, o aiutante da voce di configurazione), VMC con la fixture ``banco`` (motore + 10
entità). Il risultato atteso è scritto a mano per ogni caso (copertura con i membri configurati
dei gruppi), nessuna funzione di ``segnale.py`` per l'atteso.

Come si lancia:

    timeout 600 /home/user/venv314/bin/python -m pytest tests/test_v10311_elenco.py -q

Sulla 10.3.10 (36c3ba9) falliscono tutte le prove ``test_b*`` e ``test_n*`` (il messaggio dice
che cosa) e ``test_regole_*`` (le funzioni nuove non ci sono); ``test_controllo_*`` passa anche
lì. Dalla 10.3.11 passano tutte.
"""

from __future__ import annotations

from datetime import timedelta
from typing import Any

import pytest
from homeassistant.components.light import ColorMode, LightEntity
from homeassistant.const import STATE_UNAVAILABLE
from homeassistant.core import CoreState, HomeAssistant, State
from homeassistant.exceptions import ServiceValidationError
from homeassistant.helpers import entity_registry as er
from homeassistant.helpers import restore_state as rs
from homeassistant.setup import async_setup_component
from homeassistant.util import dt as dt_util
from pytest_homeassistant_custom_component.common import (
    MockConfigEntry,
    async_fire_time_changed,
)

import custom_components.vmc_master  # noqa: F401  # prima delle fixture (vedi conftest)
from custom_components.vmc_master.nativa import segnale as modulo
from custom_components.vmc_master.nativa.assemblaggio import aggiungi_con_piattaforme
from custom_components.vmc_master.nativa.segnale import (
    CHIAVE_MEMBRI_SALVATI,
    DATI_MEMBRI,
    DATI_MEMBRI_SALVATI,
    DATI_SEGNALI,
    OGGETTO_LAMPADINA,
    USATA,
    SegnaleLuminoso,
    membri_diretti,
    membri_per_elenco,
)
from tests.test_v103_segnale_luminoso import _ora, banco  # noqa: F401  (banco: fixture)
from tests.test_v1032_segnale import LampadinaVera

AGG = "Aggiorna Elenco Lampadine"
VERDE_HS = (110.588, 100.0)  # il verde del segnale come lo mostra la lampadina
COM_ERA = ("on", (30.0, 50.0))  # LampadinaVera prima del segnale


def _sel(nome: str) -> str:
    return f"select.vmc_{nome}_selected_light_entity"


def _elenco(hass: HomeAssistant, nome: str) -> list[str]:
    opzioni = list(hass.states.get(_sel(nome)).attributes["options"])
    assert opzioni[0] == AGG
    return opzioni[1:]


async def _scegli(hass: HomeAssistant, nome: str, luce: str) -> None:
    await hass.services.async_call(
        "select", "select_option", {"entity_id": _sel(nome), "option": luce}, blocking=True
    )
    await hass.async_block_till_done()


async def _accettata(hass: HomeAssistant, nome: str, luce: str) -> bool:
    try:
        await _scegli(hass, nome, luce)
    except ServiceValidationError:
        return False
    return True


async def _gruppi_yaml(hass: HomeAssistant, gruppi: dict[str, list[str]]) -> None:
    assert await async_setup_component(hass, "light", {"light": [
        {"platform": "group", "name": nome, "unique_id": f"g_{nome}", "entities": membri}
        for nome, membri in gruppi.items()
    ]})
    await hass.async_block_till_done()


async def _lampadine(
    hass: HomeAssistant, *nomi: str, disponibili: bool = True
) -> dict[str, LampadinaVera]:
    vere = {f"light.{n}": LampadinaVera(n, True) for n in nomi}
    for vera in vere.values():
        vera._attr_available = disponibili  # noqa: SLF001
    await (await aggiungi_con_piattaforme(hass))("light", list(vere.values()))
    await hass.async_block_till_done()
    return vere


async def _aiutante(hass: HomeAssistant, nome: str, membri: list[str]) -> MockConfigEntry:
    voce = MockConfigEntry(domain="group", title=nome, options={
        "group_type": "light", "name": nome, "entities": membri, "hide_members": False,
        "all": False})
    voce.add_to_hass(hass)
    assert await hass.config_entries.async_setup(voce.entry_id)
    await hass.async_block_till_done()
    return voce


class StanzaIntegrazione(LightEntity):
    """Un gruppo di un'altra integrazione (per esempio una stanza Hue): scrive le sue lampadine
    in «entity_id» solo da disponibile (come i gruppi di Home Assistant), ma non è della
    piattaforma ``group``: di lui si sanno solo le lampadine viste."""

    _attr_should_poll = False
    _attr_supported_color_modes = {ColorMode.HS}
    _attr_color_mode = ColorMode.HS
    _attr_is_on = True

    def __init__(self, oggetto: str, membri: list[str], disponibile: bool = True) -> None:
        self.entity_id = f"light.{oggetto}"
        self._attr_unique_id = f"stanza_{oggetto}"
        self._attr_name = oggetto
        self._attr_available = disponibile
        self._attr_extra_state_attributes = {"entity_id": membri}

    def disponibile(self, si: bool) -> None:
        self._attr_available = si
        self.async_write_ha_state()


async def _stanza(hass: HomeAssistant, oggetto: str, membri: list[str], **kw: Any) -> StanzaIntegrazione:
    stanza = StanzaIntegrazione(oggetto, membri, **kw)
    await (await aggiungi_con_piattaforme(hass))("light", [stanza])
    await hass.async_block_till_done()
    return stanza


def _segnale(hass: HomeAssistant, nome: str) -> SegnaleLuminoso:
    return next(s for s in hass.data[DATI_SEGNALI] if s.nome == nome)


def _ripristina_scelta(hass: HomeAssistant, nome: str, scelta: str, membri: dict | None = None) -> None:
    """La scelta salvata della VMC ``nome`` (``membri``: le lampadine dei gruppi salvate, None:
    nessun dato in più, come una scelta salvata dalla 10.3.8)."""
    extra = None if membri is None else rs.RestoredExtraData({CHIAVE_MEMBRI_SALVATI: membri})
    rs.async_get(hass).last_states_by_entity_id[_sel(nome)] = rs.StoredState(
        State(_sel(nome), scelta), extra, dt_util.utcnow())


def _vmc_in_funzione(hass: HomeAssistant, nome: str) -> None:
    hass.states.async_set(
        f"sensor.vmc_{nome}_status_ventola_lettura_codice_interpretato_interfaccia", "Velocità 1"
    )
    hass.states.async_set(f"sensor.vmc_{nome}_stato_led_interfaccia", "bianco")


async def _invio(hass: HomeAssistant, nome: str, acceso: bool = True) -> None:
    await hass.services.async_call(
        "switch", "turn_on" if acceso else "turn_off",
        {"entity_id": f"switch.vmc_{nome}_segnale_luminoso"}, blocking=True,
    )
    await hass.async_block_till_done()


def _colore(hass: HomeAssistant, luce: str) -> tuple[str, Any]:
    stato = hass.states.get(luce)
    return stato.state, stato.attributes.get("hs_color")


# =========================================================================== B1
async def test_b1_aiutante_creato_senza_corrente(hass: HomeAssistant, banco, freezer) -> None:
    """B1: l'aiutante «stanza» (b1, b2) creato da Impostazioni → Aiutanti con b1 e b2 già senza
    corrente (il gruppo nasce non disponibile e Home Assistant non scrive mai «entity_id»);
    «bvmc» sceglie «stanza»: nell'elenco di «avmc» solo b3 e b1 rifiutata (le lampadine delle
    opzioni dell'aiutante). Sulla 10.3.10 b1 e b2 restano nell'elenco e b1 si sceglie."""
    freezer.move_to(_ora(10))
    await _lampadine(hass, "b1", "b2", disponibili=False)
    await _lampadine(hass, "b3")
    await banco("avmc")
    await banco("bvmc")
    await _aiutante(hass, "stanza", ["light.b1", "light.b2"])
    assert hass.states.get("light.stanza").state == STATE_UNAVAILABLE
    assert "entity_id" not in hass.states.get("light.stanza").attributes
    await _scegli(hass, "bvmc", "light.stanza")
    elenco = _elenco(hass, "avmc")
    accettata = await _accettata(hass, "avmc", "light.b1")
    assert (elenco, accettata) == (["light.b3"], False), f"elenco {elenco}; b1 accettata={accettata}"


async def test_b1_aiutante_mai_visto(hass: HomeAssistant, banco, freezer) -> None:
    """B1 (prova dell'audit): «stanza» (aiutante: b1, b2) creata con Home Assistant avviato,
    nessuna VMC con una lampadina; b1 e b2 senza corrente; poi «bvmc» sceglie b1: «stanza» non è
    nell'elenco di «avmc» e non si sceglie. Sulla 10.3.10 c'è e si sceglie (scelta doppia)."""
    freezer.move_to(_ora(10))
    vere = await _lampadine(hass, "b1", "b2", "b3")
    await banco("avmc")
    await banco("bvmc")
    await _aiutante(hass, "stanza", ["light.b1", "light.b2"])
    assert "light.stanza" in _elenco(hass, "avmc")
    vere["light.b1"].disponibile(False)
    vere["light.b2"].disponibile(False)
    await hass.async_block_till_done()
    assert hass.states.get("light.stanza").state == STATE_UNAVAILABLE
    await _scegli(hass, "bvmc", "light.b1")
    elenco = _elenco(hass, "avmc")
    accettata = await _accettata(hass, "avmc", "light.stanza")
    assert ("light.stanza" in elenco, accettata) == (False, False), (
        f"elenco di avmc {elenco}; «stanza» accettata={accettata}")


async def test_b1_gruppo_di_un_integrazione_visto_prima(hass: HomeAssistant, banco, freezer) -> None:
    """B1: un gruppo di un'altra integrazione (stanza: b1, b2) visto disponibile da Home Assistant
    dopo l'avvio dei motori, poi non disponibile prima di ogni scelta: le lampadine del suo
    ultimo stato valgono. «bvmc» sceglie la stanza: b1 e b2 spariscono dall'elenco di «avmc».
    Sulla 10.3.10 restano (nessuno le aveva chieste con la stanza disponibile)."""
    freezer.move_to(_ora(10))
    await _lampadine(hass, "b1", "b2", "b3")
    await banco("avmc")
    await banco("bvmc")
    stanza = await _stanza(hass, "stanza", ["light.b1", "light.b2"])
    stanza.disponibile(False)
    await hass.async_block_till_done()
    await _scegli(hass, "bvmc", "light.stanza")
    elenco = _elenco(hass, "avmc")
    accettata = await _accettata(hass, "avmc", "light.b2")
    assert (elenco, accettata) == (["light.b3"], False), f"elenco {elenco}; b2 accettata={accettata}"


@pytest.mark.parametrize("tipo", ["aiutante", "yaml"])
async def test_b1_primo_riavvio_dopo_l_aggiornamento(
    hass: HomeAssistant, banco, freezer, tipo: str
) -> None:
    """B1 (prova dell'audit con gruppi veri): primo avvio dopo la 10.3.8, la scelta di «bvmc»
    (gruppo «stanza»: b1, b2) ripristinata SENZA le lampadine dei gruppi (la 10.3.8 non le
    salvava), Invio spento; b1 e b2 senza corrente: «stanza» non disponibile e senza «entity_id»
    dall'avvio. Release 10.3.9: «Anche se dopo un riavvio... le sue lampadine restano fuori dagli
    elenchi delle altre VMC». Elenco di «avmc» = [b3], b1 rifiutata. Sulla 10.3.10 b1 e b2 sono
    nell'elenco e b1 si sceglie."""
    freezer.move_to(_ora(10))
    if tipo == "yaml":  # la piattaforma YAML si avvia con l'integrazione delle luci
        await _gruppi_yaml(hass, {"stanza": ["light.b1", "light.b2"]})
    await _lampadine(hass, "b1", "b2", disponibili=False)
    await _lampadine(hass, "b3")
    if tipo == "aiutante":
        await _aiutante(hass, "stanza", ["light.b1", "light.b2"])
    assert "entity_id" not in hass.states.get("light.stanza").attributes
    _ripristina_scelta(hass, "bvmc", "light.stanza")
    await banco("avmc")
    await banco("bvmc")
    assert hass.states.get(_sel("bvmc")).state == "light.stanza"
    elenco = _elenco(hass, "avmc")
    accettata = await _accettata(hass, "avmc", "light.b1")
    assert (elenco, accettata) == (["light.b3"], False), f"elenco {elenco}; b1 accettata={accettata}"


async def test_b1_aiutante_non_ancora_creato_dopo_il_riavvio(hass: HomeAssistant, banco, freezer) -> None:
    """B1: dopo un riavvio l'aiutante scelto in «bvmc» non è ancora creato (la sua voce di
    configurazione c'è, l'entità no: per esempio Home Assistant che sta ancora partendo) e non
    ci sono lampadine salvate: valgono quelle delle opzioni dell'aiutante. Sulla 10.3.10 b1 e b2
    restano nell'elenco di «avmc»."""
    freezer.move_to(_ora(10))
    await _lampadine(hass, "b1", "b2", "b3")
    voce = MockConfigEntry(domain="group", title="stanza", options={
        "group_type": "light", "name": "stanza", "entities": ["light.b1", "light.b2"],
        "hide_members": False, "all": False})
    voce.add_to_hass(hass)
    er.async_get(hass).async_get_or_create(
        "light", "group", voce.entry_id, suggested_object_id="stanza", config_entry=voce
    )
    _ripristina_scelta(hass, "bvmc", "light.stanza")
    await banco("avmc")
    await banco("bvmc")
    assert hass.states.get("light.stanza") is None
    assert _elenco(hass, "avmc") == ["light.b3"]


async def test_b1_aiutante_cambiato_mentre_non_disponibile(hass: HomeAssistant, banco, freezer) -> None:
    """B1/N4: l'aiutante «stanza» (b1, b2) scelto in «bvmc», b1 e b2 senza corrente; l'utente lo
    cambia in (b2, b3) mentre è non disponibile: Home Assistant non scrive le lampadine, ma
    valgono le opzioni nuove. Nell'elenco di «avmc» torna b1 e sparisce b3. Sulla 10.3.10
    restano le lampadine viste l'ultima volta (b1 nascosta, b3 libera)."""
    freezer.move_to(_ora(10))
    vere = await _lampadine(hass, "b1", "b2", "b3", "b4")
    voce = await _aiutante(hass, "stanza", ["light.b1", "light.b2"])
    await banco("avmc")
    await banco("bvmc")
    await _scegli(hass, "bvmc", "light.stanza")
    for luce in ("light.b1", "light.b2", "light.b3"):
        vere[luce].disponibile(False)
    await hass.async_block_till_done()
    assert _elenco(hass, "avmc") == ["light.b3", "light.b4"]
    hass.config_entries.async_update_entry(
        voce, options={**voce.options, "entities": ["light.b2", "light.b3"]})
    assert await hass.config_entries.async_reload(voce.entry_id)
    await hass.async_block_till_done()
    assert "entity_id" not in hass.states.get("light.stanza").attributes
    assert _elenco(hass, "avmc") == ["light.b1", "light.b4"]


async def test_controllo_limite_gruppo_di_un_integrazione_mai_visto(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Il limite detto all'utente (voce 23, README): un gruppo di un'altra integrazione non
    disponibile da prima che Home Assistant lo mostri con le sue lampadine (qui: da quando è
    creato) non nasconde nulla; appena torna disponibile le sue lampadine spariscono e, se intanto
    un'altra VMC ne ha scelta una, vale il blocco «Lampadina usata da un'altra VMC» (a chi non la
    sta usando)."""
    freezer.move_to(_ora(10))
    await _lampadine(hass, "b1", "b2", "b3")
    await banco("avmc")
    await banco("bvmc")
    stanza = await _stanza(hass, "stanza", ["light.b1", "light.b2"], disponibile=False)
    await _scegli(hass, "bvmc", "light.stanza")
    assert _elenco(hass, "avmc") == ["light.b1", "light.b2", "light.b3"]
    await _scegli(hass, "avmc", "light.b1")
    _vmc_in_funzione(hass, "avmc")
    _vmc_in_funzione(hass, "bvmc")
    await _invio(hass, "avmc")
    assert hass.states.get("sensor.vmc_avmc_segnale_luminoso_in_corso").state == "Verde fisso"
    stanza.disponibile(True)
    await hass.async_block_till_done()
    assert _elenco(hass, "avmc") == ["light.b1", "light.b3"]  # la propria scelta resta
    await _invio(hass, "bvmc")
    assert hass.states.get("sensor.vmc_bvmc_segnale_luminoso_in_corso").state == USATA


# =========================================================================== B2
async def test_b2_gruppo_yaml_non_disponibile_rinominato(hass: HomeAssistant, banco, freezer) -> None:
    """B2 (prova dell'audit): «stanza» (YAML: b1, b2) scelto in «bvmc»; b1, b2 senza corrente;
    rinominato «salone» dal registro: nell'elenco di «avmc» solo b3, b1 rifiutata. Sulla 10.3.10
    b1 e b2 tornano nell'elenco e b1 si sceglie."""
    freezer.move_to(_ora(10))
    await _gruppi_yaml(hass, {"stanza": ["light.b1", "light.b2"]})
    vere = await _lampadine(hass, "b1", "b2", "b3")
    await banco("avmc")
    await banco("bvmc")
    await _scegli(hass, "bvmc", "light.stanza")
    vere["light.b1"].disponibile(False)
    vere["light.b2"].disponibile(False)
    await hass.async_block_till_done()
    assert _elenco(hass, "avmc") == ["light.b3"]
    er.async_get(hass).async_update_entity("light.stanza", new_entity_id="light.salone")
    await hass.async_block_till_done()
    assert hass.states.get(_sel("bvmc")).state == "light.salone"
    elenco = _elenco(hass, "avmc")
    accettata = await _accettata(hass, "avmc", "light.b1")
    assert (elenco, accettata) == (["light.b3"], False), f"elenco {elenco}; b1 accettata={accettata}"


@pytest.mark.parametrize("salvate", [False, True])
async def test_b2_gruppo_di_un_integrazione_non_disponibile_rinominato(
    hass: HomeAssistant, banco, freezer, salvate: bool
) -> None:
    """B2: la stanza di un'altra integrazione (b1, b2) scelta in «bvmc», non disponibile, con le
    lampadine viste l'ultima volta (``salvate`` False) o salvate prima del riavvio (True, mai
    vista da allora); rinominata dal registro: le lampadine ricordate passano al nome nuovo,
    nell'elenco di «avmc» solo b3. Sulla 10.3.10 b1 e b2 tornano nell'elenco."""
    freezer.move_to(_ora(10))
    await _lampadine(hass, "b1", "b2", "b3")
    stanza = await _stanza(hass, "stanza", ["light.b1", "light.b2"], disponibile=not salvate)
    if salvate:
        _ripristina_scelta(hass, "bvmc", "light.stanza", {"light.stanza": ["light.b1", "light.b2"]})
    await banco("avmc")
    await banco("bvmc")
    if not salvate:
        await _scegli(hass, "bvmc", "light.stanza")
        stanza.disponibile(False)
        await hass.async_block_till_done()
    assert _elenco(hass, "avmc") == ["light.b3"]
    er.async_get(hass).async_update_entity("light.stanza", new_entity_id="light.salone")
    await hass.async_block_till_done()
    assert hass.states.get(_sel("bvmc")).state == "light.salone"
    assert hass.states.get("light.salone").state == STATE_UNAVAILABLE
    assert _elenco(hass, "avmc") == ["light.b3"]
    salvati = next(
        e for e in _segnale(hass, "avmc").entita()["select"] if e.entity_id == _sel("avmc")
    ).extra_restore_state_data.as_dict()[CHIAVE_MEMBRI_SALVATI]
    assert (salvati.get("light.salone"), "light.stanza" in salvati) == (["light.b1", "light.b2"], False)


# =========================================================================== B3
async def _annidato(hass: HomeAssistant, banco, freezer) -> MockConfigEntry:
    """«sotto» (aiutante: b1, b2) dentro «sopra» (YAML: sotto, b4); «bvmc» sceglie «sopra»."""
    freezer.move_to(_ora(10))
    await _gruppi_yaml(hass, {"sopra": ["light.sotto", "light.b4"]})
    await _lampadine(hass, "b1", "b2", "b3", "b4")
    voce = await _aiutante(hass, "sotto", ["light.b1", "light.b2"])
    await banco("avmc")
    await banco("bvmc")
    await _scegli(hass, "bvmc", "light.sopra")
    assert _elenco(hass, "avmc") == ["light.b3"]
    return voce


async def test_b3_gruppo_annidato_eliminato(hass: HomeAssistant, banco, freezer) -> None:
    """B3 (prova dell'audit): «sotto» (dentro «sopra», scelto in «bvmc») eliminato: «sopra» non
    contiene più b1 e b2 (in Home Assistant ha ancora «light.sotto», che non c'è più): b1 e b2
    tornano subito nell'elenco di «avmc». Sulla 10.3.10 restano nascoste fino al riavvio."""
    voce = await _annidato(hass, banco, freezer)
    assert await hass.config_entries.async_remove(voce.entry_id)
    await hass.async_block_till_done()
    assert hass.states.get("light.sotto") is None
    assert hass.states.get("light.sopra").attributes["entity_id"] == ["light.sotto", "light.b4"]
    elenco = _elenco(hass, "avmc")
    assert elenco == ["light.b1", "light.b2", "light.b3"], f"elenco di avmc {elenco}"


async def test_b3_gruppo_annidato_eliminato_contenitore(hass: HomeAssistant, banco, freezer) -> None:
    """B3 (prova dell'audit, salita ai gruppi che contengono): «sotto» (b1, b2) dentro «sopra»
    (sotto, b4) eliminato; poi «bvmc» sceglie b1: «sopra» non contiene più b1 e resta
    nell'elenco di «avmc». Sulla 10.3.10 sparisce."""
    freezer.move_to(_ora(10))
    await _gruppi_yaml(hass, {"sopra": ["light.sotto", "light.b4"]})
    await _lampadine(hass, "b1", "b2", "b3", "b4")
    voce = await _aiutante(hass, "sotto", ["light.b1", "light.b2"])
    await banco("avmc")
    await banco("bvmc")
    await _scegli(hass, "bvmc", "light.b4")  # una scelta qualunque: il motore guarda i gruppi
    await _scegli(hass, "bvmc", AGG)
    assert await hass.config_entries.async_remove(voce.entry_id)
    await hass.async_block_till_done()
    await _scegli(hass, "bvmc", "light.b1")
    elenco = _elenco(hass, "avmc")
    assert elenco == ["light.b2", "light.b3", "light.b4", "light.sopra"], f"elenco di avmc {elenco}"


async def test_b3_segnale_dopo_l_eliminazione(hass: HomeAssistant, banco, freezer) -> None:
    """B3, gemella nel segnale (misura dell'audit): «sotto» eliminato, poi il segnale di «bvmc»
    su «sopra» parte: solo b4 prende il verde, b1 e b2 restano com'erano. Sulla 10.3.10 il
    segnale colorava anche b1 e b2."""
    voce = await _annidato(hass, banco, freezer)
    assert await hass.config_entries.async_remove(voce.entry_id)
    await hass.async_block_till_done()
    _vmc_in_funzione(hass, "bvmc")
    await _invio(hass, "bvmc")
    colori = {luce: _colore(hass, luce) for luce in ("light.b1", "light.b2", "light.b4")}
    assert colori == {
        "light.b1": COM_ERA, "light.b2": COM_ERA, "light.b4": ("on", VERDE_HS)
    }, f"colori {colori}"


async def test_b3_blocco_dopo_l_eliminazione(hass: HomeAssistant, banco, freezer) -> None:
    """B3, gemella nel blocco (misura dell'audit): «avmc» ha b1 (scelta doppia di prima), «sotto»
    eliminato, «bvmc» mostra il segnale su «sopra»: «avmc» mostra il suo segnale su b1 (non è
    più dentro il gruppo di «bvmc»). Sulla 10.3.10 «Lampadina usata da un'altra VMC». Le
    lampadine di «sotto» non si salvano nei dati di ripristino (controllo)."""
    voce = await _annidato(hass, banco, freezer)
    assert await hass.config_entries.async_remove(voce.entry_id)
    await hass.async_block_till_done()
    for nome in ("avmc", "bvmc"):
        _vmc_in_funzione(hass, nome)
    await _invio(hass, "bvmc")
    _segnale(hass, "avmc").imposta({OGGETTO_LAMPADINA: "light.b1"})
    await _invio(hass, "avmc")
    testo = hass.states.get("sensor.vmc_avmc_segnale_luminoso_in_corso").state
    assert testo == "Verde fisso", testo
    salvati = next(
        e for e in _segnale(hass, "avmc").entita()["select"] if e.entity_id == _sel("avmc")
    ).extra_restore_state_data.as_dict()[CHIAVE_MEMBRI_SALVATI]
    assert "light.sotto" not in salvati


@pytest.mark.parametrize("come", ["eliminato", "disattivato", "rinominato"])
async def test_b3_gruppo_annidato_tolto_durante_il_segnale(
    hass: HomeAssistant, banco, freezer, come: str
) -> None:
    """B3, gemella nel segnale in corso: «bvmc» mostra il verde su «sopra» (sotto, b4) con
    «sotto» (b1, b2); «sotto» eliminato, disattivato o rinominato («sopra» ha ancora il nome
    vecchio fra le sue lampadine): b1 e b2 non sono più nel gruppo e tornano subito com'erano
    (come una lampadina tolta dal gruppo, 10.3.10), b4 resta verde; b1 torna nell'elenco di
    «avmc» e alla fine del segnale non cambia più. Sulla 10.3.10 b1 e b2 restavano verdi (e
    nascoste) fino alla fine del segnale."""
    voce = await _annidato(hass, banco, freezer)
    _vmc_in_funzione(hass, "bvmc")
    await _invio(hass, "bvmc")
    assert _colore(hass, "light.b1") == ("on", VERDE_HS)
    registro = er.async_get(hass)
    if come == "eliminato":
        assert await hass.config_entries.async_remove(voce.entry_id)
    elif come == "disattivato":
        registro.async_update_entity("light.sotto", disabled_by=er.RegistryEntryDisabler.USER)
    else:
        registro.async_update_entity("light.sotto", new_entity_id="light.sotto_nuovo")
    await hass.async_block_till_done()
    async_fire_time_changed(hass, dt_util.utcnow() + timedelta(seconds=2))
    await hass.async_block_till_done()
    colori = {luce: _colore(hass, luce) for luce in ("light.b1", "light.b2", "light.b4")}
    assert colori == {
        "light.b1": COM_ERA, "light.b2": COM_ERA, "light.b4": ("on", VERDE_HS)
    }, f"colori {colori}"
    assert "light.b1" in _elenco(hass, "avmc")


async def test_b3_gruppo_eliminato_a_home_assistant_spento(hass: HomeAssistant, banco, freezer) -> None:
    """B3, gemella dopo un riavvio: «sotto» (b1, b2) salvato prima del riavvio ed eliminato a Home
    Assistant spento (nessuno stato e nessuna voce nel registro); «sopra» (YAML) ha ancora
    «light.sotto». «bvmc» sceglie «sopra»: a Home Assistant avviato b1 e b2 sono nell'elenco di
    «avmc». Prima dell'avvio (Home Assistant che parte) le lampadine salvate valgono ancora (il
    gruppo può non essere ancora creato). Sulla 10.3.10 restavano nascoste fino al riavvio dopo."""
    freezer.move_to(_ora(10))
    await _gruppi_yaml(hass, {"sopra": ["light.sotto", "light.b4"]})
    await _lampadine(hass, "b1", "b2", "b3", "b4")
    _ripristina_scelta(hass, "bvmc", "light.sopra", {"light.sotto": ["light.b1", "light.b2"]})
    hass.set_state(CoreState.starting)
    await banco("avmc")
    await banco("bvmc")
    assert _elenco(hass, "avmc") == ["light.b3"]
    hass.set_state(CoreState.running)
    _segnale(hass, "avmc")._avvisa_entita()  # noqa: SLF001  (all'avvio lo fa il primo controllo)
    assert _elenco(hass, "avmc") == ["light.b1", "light.b2", "light.b3"]


async def test_b3_luce_ricreata_con_lo_stesso_nome(hass: HomeAssistant, banco, freezer) -> None:
    """B3: la stanza di un'altra integrazione (b1, b2), vista e poi non disponibile, dentro
    «sopra» (YAML) scelto in «bvmc»; la stanza tolta dal registro delle entità e al suo posto una
    lampadina con lo stesso nome, non disponibile: non è un gruppo, b1 e b2 sono libere
    nell'elenco di «avmc». Sulla 10.3.10 la lampadina nuova «conteneva» b1 e b2."""
    freezer.move_to(_ora(10))
    await _gruppi_yaml(hass, {"sopra": ["light.stanza", "light.b4"]})
    await _lampadine(hass, "b1", "b2", "b3", "b4")
    stanza = await _stanza(hass, "stanza", ["light.b1", "light.b2"])
    await banco("avmc")
    await banco("bvmc")
    await _scegli(hass, "bvmc", "light.sopra")
    stanza.disponibile(False)
    await hass.async_block_till_done()
    assert _elenco(hass, "avmc") == ["light.b3"]
    await stanza.async_remove()
    er.async_get(hass).async_remove("light.stanza")
    await hass.async_block_till_done()
    assert _elenco(hass, "avmc") == ["light.b1", "light.b2", "light.b3"]
    nuova = LampadinaVera("stanza", True)
    nuova._attr_available = False  # noqa: SLF001
    await (await aggiungi_con_piattaforme(hass))("light", [nuova])
    await hass.async_block_till_done()
    assert hass.states.get("light.stanza").state == STATE_UNAVAILABLE
    assert _elenco(hass, "avmc") == ["light.b1", "light.b2", "light.b3"]


# =========================================================================== N1, N2
@pytest.mark.parametrize("vmc", [3, 5])
async def test_n1_elenchi_rifatti_una_volta_per_vmc(hass: HomeAssistant, banco, freezer, vmc: int) -> None:
    """N1 (prova dell'audit con 3 e 5 VMC, una con una lampadina scelta): una lampadina diventa non
    disponibile (cambio che conta): ogni VMC rifà il suo elenco una volta (N volte ``_nascoste``);
    al cambio di luminosità seguente di un'altra lampadina nessun elenco si rifà. Lo stesso per
    un gruppo rinominato nel registro delle entità. Sulla 10.3.10 al cambio dopo se ne rifacevano
    N-1 (2N-1 in tutto)."""
    freezer.move_to(_ora(10))
    for n in range(6):
        hass.states.async_set(f"light.l{n}", "on", {"supported_color_modes": ["hs"], "brightness": 10})
    await hass.async_block_till_done()
    nomi = [f"v{n}" for n in range(vmc)]
    for nome in nomi:
        await banco(nome)
    await _scegli(hass, nomi[-1], "light.l0")
    conti = {"n": 0}
    vera = modulo.SegnaleLuminoso._nascoste  # noqa: SLF001

    def contata(self: SegnaleLuminoso) -> set[str]:
        conti["n"] += 1
        return vera(self)

    modulo.SegnaleLuminoso._nascoste = contata  # type: ignore[method-assign]  # noqa: SLF001
    try:
        hass.states.async_set("light.l1", "unavailable", {"supported_color_modes": ["hs"]})
        await hass.async_block_till_done()
        nel_cambio = conti["n"]
        hass.states.async_set("light.l2", "on", {"supported_color_modes": ["hs"], "brightness": 99})
        await hass.async_block_till_done()
        dopo = conti["n"] - nel_cambio
    finally:
        modulo.SegnaleLuminoso._nascoste = vera  # type: ignore[method-assign]  # noqa: SLF001
    assert (nel_cambio, dopo) == (vmc, 0), f"nel cambio {nel_cambio}, al cambio dopo {dopo}"


async def test_n2_un_giro_sulle_luci_per_cambio(hass: HomeAssistant, banco, freezer) -> None:
    """N2: con 5 VMC (4 con una lampadina scelta) e 20 luci, una lampadina che diventa non
    disponibile: le lampadine di ogni luce fuori dalle scelte (``membri_per_elenco``) si guardano
    una volta sola per tutte le VMC, non una volta per VMC (le luci dentro le scelte si guardano
    anche per le scelte delle altre VMC di ogni VMC). Sulla 10.3.10 ogni VMC rifaceva il giro su
    tutte le luci (5 volte)."""
    freezer.move_to(_ora(10))
    for n in range(16):
        hass.states.async_set(f"light.l{n:02d}", "on", {"supported_color_modes": ["hs"]})
    for g in range(4):
        hass.states.async_set(f"light.g{g}", "on", {
            "supported_color_modes": ["hs"], "entity_id": [f"light.l{g * 4 + k:02d}" for k in range(4)]})
    await hass.async_block_till_done()
    for nome in ("v0", "v1", "v2", "v3", "v4"):
        await banco(nome)
    for nome, luce in zip(("v1", "v2", "v3", "v4"), ("light.g0", "light.l05", "light.g2", "light.l15"), strict=True):
        await _scegli(hass, nome, luce)
    guardate: dict[str, int] = {}
    vera = modulo.membri_per_elenco

    def contata(hass_: HomeAssistant, luce: str) -> tuple[str, ...]:
        guardate[luce] = guardate.get(luce, 0) + 1
        return vera(hass_, luce)

    modulo.membri_per_elenco = contata  # type: ignore[assignment]
    try:
        hass.states.async_set("light.l10", "unavailable", {"supported_color_modes": ["hs"]})
        await hass.async_block_till_done()
    finally:
        modulo.membri_per_elenco = vera  # type: ignore[assignment]
    fuori = {luce: guardate.get(luce) for luce in ("light.g1", "light.g3", "light.l07", "light.l13")}
    assert fuori == dict.fromkeys(fuori, 1), f"volte: {fuori}"


# =========================================================================== regole
async def test_regole_membri_configurati(hass: HomeAssistant) -> None:
    """``membri_configurati``: le lampadine dell'entità di un gruppo di Home Assistant o delle
    opzioni dell'aiutante (anche con gli id del registro al posto degli entity_id); nessuna per
    le altre entità, le voci di altre piattaforme o integrazioni, gli aiutanti che non sono di
    luci o con le opzioni rovinate."""
    registro = er.async_get(hass)
    await _gruppi_yaml(hass, {"stanza": ["light.b1", "light.stanza", "light.b2", "light.b1"]})
    await _lampadine(hass, "b1", "b2")
    assert modulo.membri_configurati(hass, "light.stanza", None) == ("light.b1", "light.b2")
    assert modulo.membri_configurati(hass, "light.b1", registro.async_get("light.b1")) == ()
    altro = registro.async_get_or_create("light", "hue", "h1", suggested_object_id="hue")
    assert modulo.membri_configurati(hass, "light.hue", altro) == ()
    assert modulo.membri_configurati(hass, "light.nessuno", None) == ()
    uuid_b2 = registro.async_get("light.b2").id

    def voce_di(dominio: str, opzioni: dict[str, Any] | None) -> er.RegistryEntry:
        voce = MockConfigEntry(domain=dominio, options=opzioni or {})
        voce.add_to_hass(hass)
        return registro.async_get_or_create(
            "light", "group", f"u_{voce.entry_id}", config_entry=voce)

    assert modulo.membri_configurati(hass, "light.x", voce_di("group", {
        "group_type": "light", "entities": ["light.b1", uuid_b2, "uuid-sconosciuto", 3]})) == (
            "light.b1", "light.b2")
    assert modulo.membri_configurati(hass, "light.x", voce_di("group", {"group_type": "switch",
                                                                  "entities": ["light.b1"]})) == ()
    assert modulo.membri_configurati(hass, "light.x", voce_di("group", {"group_type": "light",
                                                                  "entities": "light.b1"})) == ()
    assert modulo.membri_configurati(hass, "light.x", voce_di("altro", {"group_type": "light",
                                                                  "entities": ["light.b1"]})) == ()
    senza = registro.async_get_or_create("light", "group", "senza_voce")
    assert modulo.membri_configurati(hass, "light.x", senza) == ()
    persa = voce_di("group", None)
    hass.config_entries._entries.pop(persa.config_entry_id)  # noqa: SLF001
    assert modulo.membri_configurati(hass, "light.x", persa) == ()


def test_regole_membri_senza_stato(hass: HomeAssistant) -> None:
    """``membri_diretti``/``membri_per_elenco`` di un gruppo senza stato: con la voce nel registro
    (si ricarica, si rinomina) le lampadine viste l'ultima volta o salvate; senza voce o con la
    voce disattivata (eliminato) nessuna (``eliminata``); salvate e prima che Home Assistant sia
    avviato (il gruppo può non essere ancora creato) valgono."""
    registro = er.async_get(hass)
    hass.data[DATI_MEMBRI] = {"light.ricarica": ("light.a",), "light.via": ("light.b",)}
    hass.data[DATI_MEMBRI_SALVATI] = {"light.via": ("light.b",), "light.spento": ("light.c",)}
    registro.async_get_or_create("light", "prova", "r", suggested_object_id="ricarica")
    spento = registro.async_get_or_create("light", "prova", "s", suggested_object_id="spento")
    assert membri_diretti(hass, "light.ricarica") == ("light.a",)
    assert membri_diretti(hass, "light.via") == ()
    assert modulo.eliminata(hass, "light.via")
    assert membri_per_elenco(hass, "light.via") == ()
    assert membri_per_elenco(hass, "light.spento") == ("light.c",)
    registro.async_update_entity(spento.entity_id, disabled_by=er.RegistryEntryDisabler.USER)
    assert membri_per_elenco(hass, "light.spento") == ()
    hass.set_state(CoreState.starting)
    assert membri_per_elenco(hass, "light.via") == ("light.b",)
    hass.set_state(CoreState.running)
    hass.states.async_set("light.via", "on")
    assert not modulo.eliminata(hass, "light.via")


def test_regole_registro_e_una_volta_per_evento(hass: HomeAssistant) -> None:
    """``membri_nel_registro``: rinominata (le lampadine ricordate e salvate passano al nome nuovo),
    eliminata (si tolgono), disattivata o riattivata (conta), voce nuova o altro cambio (non
    conta). ``conta_per_elenco``: lo stesso evento conta una volta sola."""
    noti = hass.data[DATI_MEMBRI] = {"light.a": ("light.x",), "light.c": ("light.y",)}
    salvati = hass.data[DATI_MEMBRI_SALVATI] = {"light.a": ("light.x",)}
    assert modulo.membri_nel_registro(hass, {"action": "update", "entity_id": "light.b",
                                      "old_entity_id": "light.a", "changes": {}})
    assert (noti, salvati) == ({"light.b": ("light.x",), "light.c": ("light.y",)},
                               {"light.b": ("light.x",)})
    assert modulo.membri_nel_registro(hass, {"action": "remove", "entity_id": "light.b"})
    assert (noti, salvati) == ({"light.c": ("light.y",)}, {})
    assert modulo.membri_nel_registro(hass, {"action": "update", "entity_id": "light.c",
                                      "changes": {"disabled_by": None}})
    assert not modulo.membri_nel_registro(hass, {"action": "update", "entity_id": "light.c",
                                          "changes": {"name": None}})
    assert not modulo.membri_nel_registro(hass, {"action": "create", "entity_id": "light.d"})
    giro = hass.data.setdefault(modulo.DATI_GIRO_ELENCHI, [0])
    evento = modulo.Event(er.EVENT_ENTITY_REGISTRY_UPDATED, {"action": "remove", "entity_id": "light.c"})
    assert modulo.conta_per_elenco(hass, evento) and modulo.conta_per_elenco(hass, evento)
    assert giro == [1]
