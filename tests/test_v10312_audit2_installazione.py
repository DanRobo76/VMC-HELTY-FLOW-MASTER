"""10.3.12, audit della 10.3.12 (seconda tornata): installazione e ciclo di vita (area A5).

Le prove dell'audit (``audit-v10.3.12/a5/prove/nuove``) diventate test permanenti: ogni
sezione fallisce su 544baef e passa dopo la sua correzione (i «controlli» passano sempre).

- A5-N2: l'avviso «package della VMC ‹nome› ancora presente» resta dopo il riavvio anche
  quando non c'è più nessuna VMC (persistente); si toglie all'avvio dell'integrazione se la
  cartella non c'è più; senza VMC il testo dice di premere «Ignora».
"""

from __future__ import annotations

import json
import shutil
from pathlib import Path
from unittest.mock import AsyncMock, patch

import pytest
from homeassistant.core import HomeAssistant
from homeassistant.helpers import issue_registry as ir

from custom_components.vmc_master import config_flow as cf
from custom_components.vmc_master.const import DOMAIN
from custom_components.vmc_master.passaggio import cartella_package
from tests.nativa.passaggio.banco import (
    IP_BASE,
    _da_json,
    aggiungi_e_avvia,
    riavvio,
    scrivi_package_beta,
    voce,
)

CARTELLA = Path(__file__).parent.parent / "custom_components" / "vmc_master"


def _traduzioni(lingua: str) -> dict:
    return json.loads(
        (CARTELLA / "translations" / f"{lingua}.json").read_text(encoding="utf-8")
    )


# --- A5-N2: avviso «package della VMC ‹nome› ancora presente» -------------------------------


@pytest.fixture
def nome_non_letto():
    with patch.object(cf, "async_nome_vmc", AsyncMock(return_value=None)):
        yield


async def _carica_avvisi_salvati(nuovo: HomeAssistant, hass_storage: dict) -> None:
    """Il file delle Riparazioni letto dalla nuova istanza, con il caricamento di HA."""
    salvato = _da_json(hass_storage["repairs.issue_registry"]["data"])
    registro = ir.async_get(nuovo)
    with patch.object(registro._store, "async_load", AsyncMock(return_value=salvato)):
        await registro._async_load()


def _avviso(h: HomeAssistant, nome: str) -> ir.IssueEntry | None:
    avviso = ir.async_get(h).async_get_issue(DOMAIN, f"package_della_beta_rimasto_{nome}")
    return avviso if avviso is not None and avviso.active else None


async def _elimina_unica_vmc(hass: HomeAssistant, nome: str = "sud") -> None:
    scrivi_package_beta(hass.config.config_dir, nome, f"{IP_BASE}3")
    unica = voce(nome, 3)
    await aggiungi_e_avvia(hass, [unica])
    assert await hass.config_entries.async_remove(unica.entry_id)
    await hass.async_block_till_done()
    assert _avviso(hass, nome) is not None


@pytest.mark.usefixtures("nome_non_letto")
async def test_n2_avviso_resta_dopo_il_riavvio_senza_vmc(
    hass: HomeAssistant, hass_storage
) -> None:
    """L'unica VMC eliminata con la cartella della beta ancora lì; la cartella NON si
    elimina; riavvio: Home Assistant carica ancora il package, l'avviso c'è ancora (anche se
    l'integrazione, senza voci, non parte). 544baef: l'avviso spariva al primo riavvio."""
    d = hass.config.config_dir
    await _elimina_unica_vmc(hass)
    async with riavvio(hass, [], d) as nuovo:
        await _carica_avvisi_salvati(nuovo, hass_storage)
        await nuovo.async_block_till_done()  # nessuna voce: l'integrazione non parte
        assert cartella_package(d, "sud").exists()
        avviso = _avviso(nuovo, "sud")
        assert avviso is not None, (
            "cartella della beta ancora presente (Home Assistant la carica a ogni avvio), "
            "ma dopo il riavvio l'avviso «package della VMC sud ancora presente» non c'è più"
        )
        assert avviso.translation_key == "package_della_beta_rimasto"
        assert avviso.translation_placeholders == {"nome": "sud"}


@pytest.mark.usefixtures("nome_non_letto")
async def test_n2_senza_vmc_si_toglie_con_ignora_o_con_una_vmc_nuova(
    hass: HomeAssistant, hass_storage
) -> None:
    """Senza VMC, cartella eliminata e riavvio: l'integrazione non parte e l'avviso resta
    (il testo dice di premere «Ignora»); «Ignora» lo nasconde. Se poi si aggiunge una VMC,
    all'avvio dell'integrazione l'avviso si toglie perché la cartella non c'è più."""
    d = hass.config.config_dir
    await _elimina_unica_vmc(hass)
    shutil.rmtree(cartella_package(d, "sud"))
    async with riavvio(hass, [], d) as nuovo:
        await _carica_avvisi_salvati(nuovo, hass_storage)
        await nuovo.async_block_till_done()
        assert _avviso(nuovo, "sud") is not None
        ir.async_ignore_issue(nuovo, DOMAIN, "package_della_beta_rimasto_sud", True)
        assert _avviso(nuovo, "sud").dismissed_version is not None
        # una VMC nuova: l'integrazione parte e controlla la cartella
        master = voce("master")
        await aggiungi_e_avvia(nuovo, [master])
        try:
            assert (
                ir.async_get(nuovo).async_get_issue(DOMAIN, "package_della_beta_rimasto_sud")
                is None
            )
        finally:
            await nuovo.config_entries.async_unload(master.entry_id)
            await nuovo.async_block_till_done()


@pytest.mark.usefixtures("nome_non_letto")
async def test_n2_controllo_con_altra_vmc(hass: HomeAssistant, hass_storage) -> None:
    """Controllo: con un'altra VMC l'avviso resta finché c'è la cartella e si toglie dopo i
    due passi che chiede (eliminare la cartella, riavviare)."""
    d = hass.config.config_dir
    scrivi_package_beta(d, "ovest", f"{IP_BASE}2")
    scrivi_package_beta(d, "sud", f"{IP_BASE}3")
    master, ovest, sud = voce("master"), voce("ovest", 2), voce("sud", 3)
    await aggiungi_e_avvia(hass, [master, ovest, sud])
    for una in (ovest, sud):
        assert await hass.config_entries.async_remove(una.entry_id)
    await hass.async_block_till_done()
    shutil.rmtree(cartella_package(d, "sud"))
    async with riavvio(hass, [master], d) as nuovo:
        await _carica_avvisi_salvati(nuovo, hass_storage)
        await aggiungi_e_avvia(nuovo, [])
        esito = (_avviso(nuovo, "ovest") is not None, _avviso(nuovo, "sud") is not None)
        await nuovo.config_entries.async_unload(master.entry_id)
        await nuovo.async_block_till_done()
    assert esito == (True, False), f"(ovest, sud) attivi: {esito}"


def test_n2_testo_dice_ignora_senza_vmc() -> None:
    """IT ed EN (strings.json = en.json): dopo i due passi, cosa fare se non ci sono più
    VMC (l'integrazione allora non parte e l'avviso non si toglie da solo)."""
    frasi = {
        "it": "\n\nSe non ci sono più VMC, dopo aver eliminato la cartella premere **Ignora**.",
        "en": "\n\nIf there are no units left, after deleting the folder press **Ignore**.",
    }
    for lingua, frase in frasi.items():
        testo = _traduzioni(lingua)["issues"]["package_della_beta_rimasto"]["description"]
        assert testo.endswith(frase), (lingua, testo)
    stringhe = json.loads((CARTELLA / "strings.json").read_text(encoding="utf-8"))
    assert stringhe["issues"] == _traduzioni("en")["issues"]
