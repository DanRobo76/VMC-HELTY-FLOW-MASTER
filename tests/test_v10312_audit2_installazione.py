"""10.3.12, audit della 10.3.12 (seconda tornata): installazione e ciclo di vita (area A5).

Le prove dell'audit (``audit-v10.3.12/a5/prove/nuove``) diventate test permanenti: ogni
sezione fallisce su 544baef e passa dopo la sua correzione (i «controlli» passano sempre).

- A5-N2: l'avviso «package della VMC ‹nome› ancora presente» resta dopo il riavvio anche
  quando non c'è più nessuna VMC (persistente); si toglie all'avvio dell'integrazione se la
  cartella non c'è più; senza VMC il testo dice di premere «Ignora».
- A5-N1: collegamento della VMC nuova (e «Elimina la VMC» → «Anche dalla rete»), errore
  arrivato alla finestra ma non mostrato (pagina senza connessione) e finestra chiusa: arriva
  la notifica, come quando la finestra si chiude durante il lavoro.
"""

from __future__ import annotations

import json
import shutil
import threading
from contextlib import ExitStack
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import AsyncMock, patch

import pytest
from homeassistant import config_entries
from homeassistant.components.persistent_notification import (
    _async_get_or_create_notifications,
)
from homeassistant.core import HomeAssistant
from homeassistant.helpers import issue_registry as ir
from homeassistant.setup import async_setup_component
from pytest_homeassistant_custom_component.common import MockConfigEntry

import custom_components.vmc_master as vm
from custom_components.vmc_master import config_flow as cf
from custom_components.vmc_master import prima_installazione as pi
from custom_components.vmc_master.const import CONF_HOST, CONF_NOME, CONF_TITOLO, DOMAIN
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


# --- A5-N1: errore arrivato alla finestra ma non mostrato, finestra chiusa ------------------

RETE_VMC = "VMC_7F00AA11"
COLLEGATA = {"ip": "192.168.1.77", "name": "Bagno", "mac": "AA:BB:CC:DD:EE:01", "ap_ssid": RETE_VMC}


class Motore:
    """Il motore finto: ricerca subito; il lavoro ``lento`` aspetta ``via`` e poi non riesce
    con ``esito`` (codice) o riesce (None)."""

    def __init__(self, esito: str | None, lento: str = "configure") -> None:
        self.esito, self.lento = esito, lento
        self.via, self.finito = threading.Event(), threading.Event()

    def esegui(self, config_dir, azione, dati=None, avanzamento=None):
        if azione == "scan":
            return {}
        if azione != self.lento:
            return {}
        self.via.wait(10)
        self.finito.set()
        if self.esito:
            raise pi.Failure(self.esito, f"Messaggio del motore per {self.esito}.")
        return dict(COLLEGATA)

    def stato(self, config_dir):
        return {
            "vmc_networks": [{"ssid": RETE_VMC, "signal": 61, "band": "2.4 GHz"}],
            "wifi_networks": [{"ssid": "ReteDiProva", "signal": 40}],
        }

    def rete_del_server(self, config_dir):
        return "ReteDiProva"

    def rete_da_ripristinare(self, config_dir):
        return "ReteDiProva"

    def ultima_vmc(self, config_dir):
        return dict(COLLEGATA)


def _motore(m: Motore) -> ExitStack:
    pila = ExitStack()
    pila.enter_context(patch.object(cf, "is_hassio", lambda _h: True))
    for nome in ("esegui", "stato", "rete_del_server", "rete_da_ripristinare", "ultima_vmc"):
        pila.enter_context(patch.object(pi, nome, getattr(m, nome)))
    return pila


async def _al_collegamento(hass: HomeAssistant) -> str:
    assert await async_setup_component(hass, "persistent_notification", {})
    r = await hass.config_entries.flow.async_init(
        DOMAIN, context={"source": config_entries.SOURCE_USER}
    )
    fid = r["flow_id"]
    r = await hass.config_entries.flow.async_configure(fid, {"next_step_id": "da_installare"})
    for _ in range(5):  # ricerca delle reti
        if r["type"].value != "progress":
            break
        await hass.async_block_till_done()
        r = await hass.config_entries.flow.async_configure(fid)
    assert r["type"].value == "form" and r["step_id"] == "rete_vmc", r
    r = await hass.config_entries.flow.async_configure(
        fid,
        {
            "rete_vmc": RETE_VMC,
            "password_vmc": "12345678",
            "rete_casa": "ReteDiProva",
            "password_casa": "pwd-di-casa-1",
        },
    )
    assert r["type"].value == "progress" and r["step_id"] == "collega", r
    return fid


def _notifiche(hass: HomeAssistant) -> dict[str, dict]:
    return {
        k: v
        for k, v in _async_get_or_create_notifications(hass).items()
        if k.startswith(DOMAIN)
    }


def _errori_nel_registro(caplog) -> list[str]:
    return [r.getMessage()[:160] for r in caplog.records if r.levelname == "ERROR"]


async def _lavoro_finito(hass: HomeAssistant, m: Motore) -> None:
    """Il motore finisce; Home Assistant fa avanzare da solo la finestra (call_configure)."""
    m.via.set()
    await hass.async_add_executor_job(m.finito.wait, 10)
    for _ in range(2):
        await hass.async_block_till_done(wait_background_tasks=True)


def _passo(hass: HomeAssistant, fid: str, opzioni: bool = False) -> dict:
    gestore = hass.config_entries.options if opzioni else hass.config_entries.flow
    return gestore._progress[fid].cur_step


@pytest.mark.parametrize(
    ("lingua", "titolo", "motivo", "riprova"),
    [
        (
            "it",
            "VMC Master: Collegamento non riuscito",
            "Messaggio del motore per back_to_access_point.",
            "Per riprovare: *Impostazioni → Dispositivi e servizi",
        ),
        (
            "en",
            "VMC Master: Connection failed",
            "The unit could not connect and went back to Access Point mode",
            "To try again: *Settings → Devices & services",
        ),
    ],
)
async def test_n1_errore_arrivato_non_mostrato_e_finestra_chiusa(
    hass: HomeAssistant, caplog, lingua: str, titolo: str, motivo: str, riprova: str
) -> None:
    """La pagina ha perso la connessione durante il collegamento («questa pagina può perdere
    la connessione»): il motore finisce con un errore, Home Assistant porta la finestra a
    «progress_done» (passo dopo: «errore»), la pagina non lo chiede e la finestra si chiude.
    L'errore non è mai stato mostrato: arriva la notifica. 544baef: nessuna notifica."""
    hass.config.language = lingua
    m = Motore("back_to_access_point")
    with _motore(m):
        fid = await _al_collegamento(hass)
        await _lavoro_finito(hass, m)
        passo = _passo(hass, fid)  # «progress_done» col passo dopo: «errore»
        assert passo["type"].value == "progress_done" and passo["step_id"] == "errore"
        hass.config_entries.flow.async_abort(fid)  # finestra chiusa: errore mai mostrato
        await hass.async_block_till_done(wait_background_tasks=True)
    notifiche = _notifiche(hass)
    assert list(notifiche) == [f"{DOMAIN}_collegamento"], (
        "collegamento non riuscito, errore mai mostrato e finestra chiusa: nessuna notifica"
    )
    notifica = notifiche[f"{DOMAIN}_collegamento"]
    assert notifica["title"] == titolo
    assert motivo in notifica["message"] and riprova in notifica["message"]
    assert "{" not in notifica["message"]
    assert _errori_nel_registro(caplog) == []


async def test_n1_controllo_errore_mostrato_poi_chiusa(hass: HomeAssistant, caplog) -> None:
    """Controllo: l'errore è già nella finestra «Collegamento non riuscito»: chiudendola,
    nessuna notifica; nemmeno dopo un nuovo tentativo dalla stessa finestra riuscito."""
    m = Motore("back_to_access_point")
    with _motore(m):
        fid = await _al_collegamento(hass)
        await _lavoro_finito(hass, m)
        r = await hass.config_entries.flow.async_configure(fid)
        assert r["type"].value == "menu" and r["step_id"] == "errore", r
        hass.config_entries.flow.async_abort(fid)
        await hass.async_block_till_done(wait_background_tasks=True)
    assert _notifiche(hass) == {}
    m2 = Motore("back_to_access_point")
    with _motore(m2):
        fid = await _al_collegamento(hass)
        await _lavoro_finito(hass, m2)
        r = await hass.config_entries.flow.async_configure(fid)
        assert r["step_id"] == "errore", r
        # «Correggi i dati e riprova»: stessa finestra, il collegamento ora riesce
        r = await hass.config_entries.flow.async_configure(fid, {"next_step_id": "rete_vmc"})
        assert r["step_id"] == "rete_vmc", r
        m2.esito = None
        m2.via.clear()
        m2.finito.clear()
        r = await hass.config_entries.flow.async_configure(
            fid,
            {
                "rete_vmc": RETE_VMC,
                "password_vmc": "12345678",
                "rete_casa": "ReteDiProva",
                "password_casa": "pwd-di-casa-1",
            },
        )
        assert r["step_id"] == "collega", r
        await _lavoro_finito(hass, m2)
        assert _passo(hass, fid)["step_id"] == "ip_fisso"  # riuscito, non ancora mostrato
        hass.config_entries.flow.async_abort(fid)
        await hass.async_block_till_done(wait_background_tasks=True)
    assert _notifiche(hass) == {}
    assert _errori_nel_registro(caplog) == []


@pytest.mark.parametrize("lento", ["configure", "verify"], ids=["collegamento_riuscito", "verifica"])
async def test_n1_controllo_lavoro_finito_senza_errore_da_notificare(
    hass: HomeAssistant, lento: str
) -> None:
    """Controllo: collegamento riuscito non ancora mostrato (si riprende con «Continua con la
    VMC appena collegata») o verifica dell'IP non riuscita non ancora mostrata (si rifà
    riaprendo): chiudendo la finestra, nessuna notifica."""
    m = Motore(None if lento == "configure" else "verification_timeout", lento)
    with _motore(m):
        fid = await _al_collegamento(hass)
        if lento == "verify":
            m.via.set()  # il collegamento (non lento) riesce subito
            await hass.async_block_till_done(wait_background_tasks=True)
            r = await hass.config_entries.flow.async_configure(fid)
            assert r["step_id"] == "ip_fisso", r
            m.via.clear()
            r = await hass.config_entries.flow.async_configure(fid, {"host": "192.168.1.78"})
            assert r["type"].value == "progress" and r["step_id"] == "verifica", r
        await _lavoro_finito(hass, m)
        passo = _passo(hass, fid)
        assert passo["type"].value == "progress_done"
        assert passo["step_id"] == ("ip_fisso" if lento == "configure" else "dopo_verifica")
        hass.config_entries.flow.async_abort(fid)
        await hass.async_block_till_done(wait_background_tasks=True)
    assert _notifiche(hass) == {}


class VMCFinta:
    """Al posto della VMC nativa (la voce si carica senza letture)."""

    def __init__(self, hass, nome, ip) -> None:
        self.stato = SimpleNamespace(passati=None)
        self.memoria = SimpleNamespace(async_salva=AsyncMock())
        self.pulsanti = []

    async def avvia(self, aggiungi) -> None:
        return None

    async def ferma(self) -> None:
        return None


async def _elimina_dalla_rete(hass: HomeAssistant, pila: ExitStack, m: Motore):
    from custom_components.vmc_master.nativa import assemblaggio

    assert await async_setup_component(hass, "persistent_notification", {})
    await hass.async_add_import_executor_job(vm._importa_motore)
    entry = MockConfigEntry(
        domain=DOMAIN,
        title="VMC Nord",
        unique_id="nord",
        data={CONF_NOME: "nord", CONF_HOST: "192.168.1.50", CONF_TITOLO: "VMC Nord"},
    )
    entry.add_to_hass(hass)

    def rimanda(config_dir, ip, avanzamento=None):
        m.via.wait(10)
        m.finito.set()
        raise pi.Failure("ap_unconfirmed", "Messaggio del motore: Access Point non confermato.")

    pila.enter_context(patch.object(assemblaggio, "VMCAssemblata", VMCFinta))
    pila.enter_context(patch.object(cf, "async_nome_vmc", AsyncMock(return_value=None)))
    pila.enter_context(patch.object(pi, "rimanda_in_access_point", rimanda))
    assert await hass.config_entries.async_setup(entry.entry_id)
    await hass.async_block_till_done()
    r = await hass.config_entries.options.async_init(entry.entry_id)
    fid = r["flow_id"]
    r = await hass.config_entries.options.async_configure(fid, {"next_step_id": "elimina"})
    r = await hass.config_entries.options.async_configure(
        fid, {"next_step_id": "elimina_dalla_rete"}
    )
    assert r["type"].value == "progress", r
    return entry, fid


@pytest.mark.parametrize(
    ("lingua", "titolo", "pezzi"),
    [
        (
            "it",
            "VMC Master: Access Point non riuscito",
            ("Messaggio del motore: Access Point non confermato.", "VMC Nord non è stata eliminata"),
        ),
        (
            "en",
            "VMC Master: Access Point failed",
            ("The unit no longer answers on the home network", "VMC Nord has not been deleted"),
        ),
    ],
)
async def test_n1_gemella_access_point_errore_non_mostrato(
    hass: HomeAssistant, caplog, lingua: str, titolo: str, pezzi: tuple[str, ...]
) -> None:
    """Copia gemella: ingranaggio → «Elimina la VMC» → «Anche dalla rete»; l'Access Point non
    riesce, la finestra arriva a «progress_done» (passo dopo: errore_rete) senza mostrarlo e
    si chiude: arriva la notifica «Access Point non riuscito», la voce resta. 544baef:
    nessuna notifica."""
    hass.config.language = lingua
    m = Motore("ap_unconfirmed")
    with ExitStack() as pila:
        entry, fid = await _elimina_dalla_rete(hass, pila, m)
        await _lavoro_finito(hass, m)
        passo = _passo(hass, fid, opzioni=True)
        assert passo["type"].value == "progress_done" and passo["step_id"] == "errore_rete"
        hass.config_entries.options.async_abort(fid)
        await hass.async_block_till_done(wait_background_tasks=True)
        notifiche = _notifiche(hass)
        assert list(notifiche) == [f"{DOMAIN}_access_point_{entry.entry_id}"], notifiche
        notifica = notifiche[f"{DOMAIN}_access_point_{entry.entry_id}"]
        assert notifica["title"] == titolo
        for pezzo in pezzi:
            assert pezzo in notifica["message"], notifica["message"]
        assert hass.config_entries.async_get_entry(entry.entry_id) is not None
        assert _errori_nel_registro(caplog) == []
        await hass.config_entries.async_unload(entry.entry_id)


async def test_n1_gemella_controllo_errore_mostrato(hass: HomeAssistant) -> None:
    """Controllo: l'errore dell'Access Point è nella finestra «Access Point non riuscito»:
    chiudendola, nessuna notifica."""
    m = Motore("ap_unconfirmed")
    with ExitStack() as pila:
        entry, fid = await _elimina_dalla_rete(hass, pila, m)
        await _lavoro_finito(hass, m)
        r = await hass.config_entries.options.async_configure(fid)
        assert r["type"].value == "menu" and r["step_id"] == "errore_rete", r
        hass.config_entries.options.async_abort(fid)
        await hass.async_block_till_done(wait_background_tasks=True)
        assert _notifiche(hass) == {}
        await hass.config_entries.async_unload(entry.entry_id)
