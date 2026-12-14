"""10.3.13 (audit della 10.3.12 pubblicata, area B5): titolo della VMC e avviso «package ancora presente».

- B5-N1: la release 10.3.12 dice «Se appena accesa la VMC non risponde ancora con il nome,
  l'integrazione riprova a ogni controllo del ping (ogni 10 secondi) finché lo legge»; una VMC che
  rispondeva sulla porta del nome SENZA un nome (risposta vuota) e restava ON-Line non si rileggeva
  più ai ping (solo al ritorno ON-Line dopo, a una ricarica o a un riavvio): la riga restava «VMC
  ‹nome›». Ora la risposta vuota conta come la porta muta (``_aggiorna_titolo_dopo_avvio``:
  ``lettura["muta"] = not nome_vmc``): si rilegge a ogni ping ON-Line finché il nome si legge, poi
  l'ascolto si ferma (nessuna lettura in più).
- B5-N2: con le VMC rimaste tutte disattivate Home Assistant non avvia l'integrazione e l'avviso
  «package della VMC ‹nome› ancora presente» resta anche dopo aver eliminato la cartella e
  riavviato; il testo diceva di premere «Ignora» solo «se non ci sono più VMC». Ora il testo (IT ed
  EN, strings.json = en.json) lo dice anche per le VMC tutte disattivate.

VMC nativa vera (sensore del ping e Status VMC veri), lettura del nome finta (banco ``rete`` di
``test_v10312_audit2_installazione.py``). Su 97ea01e falliscono i test B5-N1
(``test_risponde_senza_nome_poi_con_nome``, ``test_riavvio_con_risposta_senza_nome``,
``test_risposte_diverse_poi_il_nome``) e i test B5-N2 (``test_testo_avviso_vmc_disattivate``,
``test_avviso_con_le_vmc_tutte_disattivate``); i «controlli» passano su tutte e due.
"""

from __future__ import annotations

import json
import shutil
from pathlib import Path
from unittest.mock import AsyncMock, patch

import pytest
from homeassistant import bootstrap
from homeassistant.config_entries import ConfigEntryDisabler
from homeassistant.core import HomeAssistant
from homeassistant.helpers import issue_registry as ir
from homeassistant.helpers.translation import async_get_translations
from homeassistant.setup import async_setup_component
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.vmc_master import config_flow as cf
from custom_components.vmc_master.const import CONF_TITOLO, DOMAIN
from custom_components.vmc_master.passaggio import cartella_package
from tests.nativa.passaggio.banco import (
    IP_BASE,
    _da_json,
    aggiungi_e_avvia,
    riavvio,
    scrivi_package_beta,
    voce,
)
from tests.test_v10312_audit2_installazione import (  # noqa: F401  # fixture
    PING_VMC,
    STATUS_VMC,
    _giri_del_ping,
    _scarica,
    _vmc_est_aggiunta_spenta,
    rete,
)

CARTELLA = Path(__file__).parent.parent / "custom_components" / "vmc_master"


# --- B5-N1: VMC che risponde senza il nome, poi con il nome, sempre ON-Line -----------------


async def test_risponde_senza_nome_poi_con_nome(hass: HomeAssistant, rete) -> None:
    """Accesa: per 3 ping la porta del nome risponde senza il nome, poi con il nome; la VMC resta
    ON-Line. Atteso: una lettura per ping finché manca il nome, titolo al primo ping con il nome,
    poi nessuna lettura (né ai ping né ai ritorni ON-Line)."""
    entry = await _vmc_est_aggiunta_spenta(hass)
    try:
        rete.nome = ""
        rete.ping = "ON-Line"
        await _giri_del_ping(hass, 1)  # ritorno ON-Line: risposta senza nome
        assert hass.states.get(STATUS_VMC).state == "ON-Line"
        letture = rete.letture
        await _giri_del_ping(hass, 3)
        assert entry.title == "VMC est"
        assert rete.letture == letture + 3, (letture, rete.letture)
        rete.nome = "VMC Soffitta"
        await _giri_del_ping(hass, 1)
        assert entry.title == "VMC Soffitta", f"VMC accesa, nome leggibile: riga {entry.title!r}"
        assert entry.data[CONF_TITOLO] == "VMC Soffitta"
        letture = rete.letture
        await _giri_del_ping(hass, 3)
        rete.ping = "OFF-Line"
        await _giri_del_ping(hass, 2)
        rete.ping = "ON-Line"
        await _giri_del_ping(hass, 2)
        assert rete.letture == letture, "nome letto: letture ancora in corso"
    finally:
        await _scarica(hass, entry)


async def test_risposte_diverse_poi_il_nome(hass: HomeAssistant, rete) -> None:
    """Accesa: porta del nome muta, poi un errore, poi una risposta senza nome, poi di nuovo muta,
    infine il nome; la VMC sempre ON-Line. Atteso: si rilegge a ogni ping (al massimo due prove per
    ping) e il titolo arriva al primo ping con il nome."""
    entry = await _vmc_est_aggiunta_spenta(hass)
    try:
        rete.ping = "ON-Line"
        for risposta in (None, OSError("connessione rifiutata"), "", "", None):
            rete.nome = risposta
            prima = rete.letture
            await _giri_del_ping(hass, 1)
            assert 1 <= rete.letture - prima <= 2, (risposta, rete.letture - prima)
            assert entry.title == "VMC est"
        rete.nome = "Nord-Est"
        await _giri_del_ping(hass, 1)
        assert entry.title == "VMC Nord-Est"
    finally:
        await _scarica(hass, entry)


async def test_riavvio_con_risposta_senza_nome(hass: HomeAssistant, rete) -> None:
    """Home Assistant riparte con la VMC già ON-Line (nessun ritorno ON-Line) che risponde senza il
    nome: solo il ping può far rileggere. Atteso: titolo appena il nome si legge."""
    for componente in ("homeassistant", "persistent_notification"):
        assert await async_setup_component(hass, componente, {})
    entry = voce("est", 9)
    rete.ping = "ON-Line"
    rete.nome = ""
    await aggiungi_e_avvia(hass, [entry])
    await _giri_del_ping(hass, 2)
    async with riavvio(hass, [entry], hass.config.config_dir) as nuovo:
        for componente in ("homeassistant", "persistent_notification"):
            assert await async_setup_component(nuovo, componente, {})
        await aggiungi_e_avvia(nuovo, [])
        voce_nuova = nuovo.config_entries.async_get_entry(entry.entry_id)
        try:
            await _giri_del_ping(nuovo, 2)
            assert nuovo.states.get(STATUS_VMC).state == "ON-Line"
            assert voce_nuova.title == "VMC est"
            rete.nome = "Est Due"
            await _giri_del_ping(nuovo, 1)
            assert voce_nuova.title == "VMC Est Due", voce_nuova.title
        finally:
            await _scarica(nuovo, voce_nuova)


async def test_controllo_nome_letto_all_avvio(hass: HomeAssistant, rete) -> None:
    """Controllo: VMC accesa con il nome già all'avvio: nessuna lettura ai ping dopo."""
    for componente in ("homeassistant", "persistent_notification"):
        assert await async_setup_component(hass, componente, {})
    entry = voce("est", 9)
    rete.ping = "ON-Line"
    rete.nome = "VMC Ingresso"
    await aggiungi_e_avvia(hass, [entry])
    try:
        await _giri_del_ping(hass, 1)
        assert entry.title == "VMC Ingresso"
        letture = rete.letture
        await _giri_del_ping(hass, 4)
        assert rete.letture == letture
    finally:
        await _scarica(hass, entry)


async def test_controllo_spenta_nessuna_lettura(hass: HomeAssistant, rete) -> None:
    """Controllo: risposta senza nome, poi la VMC si spegne: nessuna lettura con la VMC OFF-Line."""
    entry = await _vmc_est_aggiunta_spenta(hass)
    try:
        rete.nome = ""
        rete.ping = "ON-Line"
        await _giri_del_ping(hass, 1)
        rete.ping = "OFF-Line"
        await _giri_del_ping(hass, 1)
        letture = rete.letture
        await _giri_del_ping(hass, 3)
        assert hass.states.get(PING_VMC).state == "OFF-Line"
        assert rete.letture == letture
    finally:
        await _scarica(hass, entry)


# --- B5-N2: avviso «package ancora presente» con le VMC tutte disattivate --------------------

FRASE = {
    "it": "\n\nSe non ci sono più VMC attive (eliminate o tutte disattivate), dopo aver eliminato"
    " la cartella premere **Ignora**.",
    "en": "\n\nIf there are no active units left (deleted or all disabled), after deleting the"
    " folder press **Ignore**.",
}


def _traduzioni(lingua: str) -> dict:
    return json.loads(
        (CARTELLA / "translations" / f"{lingua}.json").read_text(encoding="utf-8")
    )


def test_testo_avviso_vmc_disattivate() -> None:
    """IT ed EN (e strings.json = en.json): il passo «Ignora» vale anche con le VMC tutte
    disattivate (allora Home Assistant non avvia l'integrazione e l'avviso non si toglie da solo).
    Tutte le lingue di translations/ hanno la chiave."""
    lingue = sorted(p.stem for p in (CARTELLA / "translations").glob("*.json"))
    assert lingue == ["en", "it"]
    for lingua in lingue:
        testo = _traduzioni(lingua)["issues"]["package_della_beta_rimasto"]["description"]
        assert testo.endswith(FRASE[lingua]), (lingua, testo)
        assert testo.count("{nome}") == 2
    stringhe = json.loads((CARTELLA / "strings.json").read_text(encoding="utf-8"))
    assert stringhe["issues"] == _traduzioni("en")["issues"]


async def _carica_avvisi_salvati(nuovo: HomeAssistant, hass_storage: dict) -> None:
    salvato = _da_json(hass_storage["repairs.issue_registry"]["data"])
    registro = ir.async_get(nuovo)
    with patch.object(registro._store, "async_load", AsyncMock(return_value=salvato)):
        await registro._async_load()


def _visibile(h: HomeAssistant, nome: str) -> bool:
    a = ir.async_get(h).async_get_issue(DOMAIN, f"package_della_beta_rimasto_{nome}")
    return a is not None and a.active and a.dismissed_version is None


@pytest.mark.parametrize("lingua", ["it", "en"])
async def test_avviso_con_le_vmc_tutte_disattivate(
    hass: HomeAssistant, hass_storage, lingua: str
) -> None:
    """«ovest» eliminata con la cartella della beta; resta solo «sud», disattivata. Cartella di
    ovest eliminata e riavvio: Home Assistant non avvia l'integrazione (bootstrap._get_domains
    vero) e l'avviso resta; il testo che le Riparazioni mostrano (integrazione non avviata) dice di
    premere «Ignora» proprio in questo caso. «Ignora» lo toglie; riattivata «sud» l'avviso non
    torna (cartella tolta)."""
    d = hass.config.config_dir
    with patch.object(cf, "async_nome_vmc", AsyncMock(return_value=None)):
        scrivi_package_beta(d, "ovest", f"{IP_BASE}2")
        ovest, sud = voce("ovest", 2), voce("sud", 3)
        await aggiungi_e_avvia(hass, [ovest, sud])
        assert await hass.config_entries.async_remove(ovest.entry_id)
        await hass.config_entries.async_set_disabled_by(sud.entry_id, ConfigEntryDisabler.USER)
        await hass.async_block_till_done()
        assert _visibile(hass, "ovest")
        shutil.rmtree(cartella_package(d, "ovest"))
        async with riavvio(hass, [], d) as nuovo:
            await _carica_avvisi_salvati(nuovo, hass_storage)
            sud_nuova = MockConfigEntry(
                domain=DOMAIN,
                title="VMC sud",
                unique_id="sud",
                entry_id=sud.entry_id,
                data=dict(sud.data),
                disabled_by=ConfigEntryDisabler.USER,
            )
            sud_nuova.add_to_hass(nuovo)
            assert DOMAIN not in bootstrap._get_domains(nuovo, {})
            await nuovo.async_block_till_done()
            assert _visibile(nuovo, "ovest")
            testi = await async_get_translations(nuovo, lingua, "issues", {DOMAIN})
            chiave = f"component.{DOMAIN}.issues.package_della_beta_rimasto.description"
            assert testi[chiave].endswith(FRASE[lingua]), testi[chiave]
            ir.async_ignore_issue(nuovo, DOMAIN, "package_della_beta_rimasto_ovest", True)
            await nuovo.async_block_till_done()
            assert not _visibile(nuovo, "ovest")
            assert await async_setup_component(nuovo, DOMAIN, {})
            await nuovo.config_entries.async_set_disabled_by(sud_nuova.entry_id, None)
            await nuovo.async_block_till_done()
            assert ir.async_get(nuovo).async_get_issue(
                DOMAIN, "package_della_beta_rimasto_ovest"
            ) is None
            await nuovo.config_entries.async_unload(sud_nuova.entry_id)
            await nuovo.async_block_till_done()
