"""10.3.12, audit della 10.3.12 (seconda tornata): installazione e ciclo di vita (area A5).

Le prove dell'audit (``audit-v10.3.12/a5/prove/nuove``) diventate test permanenti: ogni
sezione fallisce su 544baef e passa dopo la sua correzione (i «controlli» passano sempre).

- A5-N2: l'avviso «package della VMC ‹nome› ancora presente» resta dopo il riavvio anche
  quando non c'è più nessuna VMC (persistente); si toglie all'avvio dell'integrazione se la
  cartella non c'è più; senza VMC (dalla 10.3.13 anche con le VMC tutte disattivate) il
  testo dice di premere «Ignora».
- A5-N1: collegamento della VMC nuova (e «Elimina la VMC» → «Anche dalla rete»), errore
  arrivato alla finestra ma non mostrato (pagina senza connessione) e finestra chiusa: arriva
  la notifica, come quando la finestra si chiude durante il lavoro.
- A5-N5: VMC aggiunta spenta: se al ritorno «ON-Line» il nome non si legge, si rilegge
  (due prove ogni volta; ai ping ON-Line seguenti se la porta del nome non risponde e,
  dalla 10.3.13 (B5-N1, test_v10313_installazione.py), anche se risponde senza nome);
  l'ascolto si ferma solo col nome letto.
- A5-N6: nella finestra dei quattro campi gli errori «solo ASCII» e «asterisco in fondo»
  dicono quale campo è sbagliato in tutte le lingue (prima solo in italiano).
- A5-R3b: la password della rete VMC ha la regola della nuova password della VMC (da 8 a
  32 caratteri tra lettere senza accenti, numeri e $ @ ! % ? &) e l'errore lo dice.
"""

from __future__ import annotations

import asyncio
import json
import shutil
import threading
from contextlib import ExitStack
from datetime import timedelta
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
from homeassistant.util import dt as dt_util
from pytest_homeassistant_custom_component.common import (
    MockConfigEntry,
    async_fire_time_changed,
)

import custom_components.vmc_master as vm
from custom_components.vmc_master import config_flow as cf
from custom_components.vmc_master import prima_installazione as pi
from custom_components.vmc_master.const import CONF_HOST, CONF_NOME, CONF_TITOLO, DOMAIN
from custom_components.vmc_master.nativa.letture import LetturaPing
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
    VMC attive (l'integrazione allora non parte e l'avviso non si toglie da solo); 10.3.13
    (B5-N2, test_v10313_installazione.py): anche con le VMC tutte disattivate."""
    frasi = {
        "it": "\n\nSe non ci sono più VMC attive (eliminate o tutte disattivate), dopo aver"
        " eliminato la cartella premere **Ignora**.",
        "en": "\n\nIf there are no active units left (deleted or all disabled), after deleting"
        " the folder press **Ignore**.",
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


# --- A5-N5: titolo della VMC aggiunta spenta, il nome si rilegge finché non si legge -------
# (prova dell'audit: test_a5n_r1_r6_ciclo.py::test_r6_nome_non_letto_al_ritorno)

STATUS_VMC = "sensor.vmc_est_status_ip_interfaccia"
PING_VMC = "sensor.vmc_est_status_ip"


class ReteFinta:
    """Ping e nome della VMC «est» (IP_BASE + 9) come li vede la VMC nativa vera."""

    def __init__(self) -> None:
        self.ping = "OFF-Line"
        self.nome: object = None  # None: non risponde; "": risponde senza nome
        self.letture = 0
        self.via: asyncio.Event | None = None  # lettura che aspetta (una alla volta)

    async def lettura_ping(self, *_a) -> str:
        return self.ping

    async def lettura_nome(self, host: str, *_a, **_k):
        assert host == f"{IP_BASE}9"
        self.letture += 1
        if self.via is not None:
            await self.via.wait()
        if isinstance(self.nome, list):
            return self.nome.pop(0)
        if isinstance(self.nome, Exception):
            raise self.nome
        return self.nome


@pytest.fixture
def rete() -> ReteFinta:
    finta = ReteFinta()
    with patch.object(LetturaPing, "_async_update_data", finta.lettura_ping), \
            patch.object(cf, "async_nome_vmc", finta.lettura_nome):
        yield finta


async def _giri_del_ping(hass: HomeAssistant, giri: int) -> None:
    """Il tempo passa a passi di 150 s (l'orologio resta quello vero): un ping per passo."""
    for _ in range(giri):
        async_fire_time_changed(hass, dt_util.utcnow() + timedelta(seconds=150))
        for _ in range(30):
            await asyncio.sleep(0)
    await hass.async_block_till_done()


async def _vmc_est_aggiunta_spenta(hass: HomeAssistant) -> MockConfigEntry:
    for componente in ("homeassistant", "persistent_notification"):
        assert await async_setup_component(hass, componente, {})
    entry = voce("est", 9)  # come la crea «Aggiungi comunque»: titolo «VMC est»
    await aggiungi_e_avvia(hass, [entry])
    await _giri_del_ping(hass, 2)
    assert entry.title == "VMC est"
    assert hass.states.get(STATUS_VMC).state == "OFF-Line"
    return entry


async def _scarica(hass: HomeAssistant, entry: MockConfigEntry) -> None:
    await hass.config_entries.async_unload(entry.entry_id)
    await hass.async_block_till_done()


async def test_n5_porta_del_nome_pronta_dopo_il_ping(hass: HomeAssistant, rete) -> None:
    """La VMC si accende e risponde al ping prima che la porta del nome sia pronta: alla
    lettura del ritorno ON-Line il nome non arriva; poi arriva e la VMC resta accesa. Il
    nome si rilegge ai ping ON-Line seguenti (il giro del ping che c'è già).
    544baef: FALLISCE (si legge una volta sola, la riga resta «VMC est»)."""
    entry = await _vmc_est_aggiunta_spenta(hass)
    try:
        rete.nome = TimeoutError("porta 5001 non ancora aperta")
        rete.ping = "ON-Line"
        await _giri_del_ping(hass, 2)
        assert hass.states.get(STATUS_VMC).state == "ON-Line"
        assert entry.title == "VMC est"
        rete.nome = "Est-2"
        await _giri_del_ping(hass, 3)
        assert entry.title == "VMC Est-2", f"VMC accesa, nome leggibile, riga {entry.title!r}"
        assert entry.data[CONF_TITOLO] == "VMC Est-2"
        # nome letto: l'ascolto si ferma (nessuna lettura ai ping e ai ritorni dopo)
        letture = rete.letture
        await _giri_del_ping(hass, 3)
        rete.ping = "OFF-Line"
        await _giri_del_ping(hass, 2)
        rete.ping = "ON-Line"
        await _giri_del_ping(hass, 2)
        assert rete.letture == letture
    finally:
        await _scarica(hass, entry)


async def test_n5_seconda_prova_al_ritorno(hass: HomeAssistant, rete) -> None:
    """Al ritorno ON-Line la prima risposta va persa, la seconda prova legge il nome
    (come nelle finestre). 544baef: FALLISCE (una prova sola)."""
    entry = await _vmc_est_aggiunta_spenta(hass)
    try:
        letture = rete.letture
        rete.nome = [None, "Nord"]
        hass.states.async_set(PING_VMC, "ON-Line")  # il solo ritorno, senza altri ping
        await hass.async_block_till_done()
        assert hass.states.get(STATUS_VMC).state == "ON-Line"
        assert rete.letture == letture + 2
        assert entry.title == "VMC Nord"
    finally:
        await _scarica(hass, entry)


async def test_n5_risponde_senza_nome_si_rilegge_al_ritorno_dopo(
    hass: HomeAssistant, rete
) -> None:
    """Al ritorno ON-Line la VMC risponde senza un nome: il nome si rilegge (10.3.13, B5-N1:
    a ogni ping ON-Line, una lettura per ping; prima solo al ritorno ON-Line dopo), mai con
    la VMC spenta, e al ritorno ON-Line dopo. 544baef: FALLISCE (l'ascolto si fermava alla
    prima lettura)."""
    entry = await _vmc_est_aggiunta_spenta(hass)
    try:
        rete.nome = ""
        rete.ping = "ON-Line"
        await _giri_del_ping(hass, 1)
        letture = rete.letture
        await _giri_del_ping(hass, 3)
        assert rete.letture == letture + 3  # risponde senza nome: una lettura per ping
        assert entry.title == "VMC est"
        rete.ping = "OFF-Line"
        await _giri_del_ping(hass, 2)
        assert rete.letture == letture + 3  # VMC spenta: niente letture
        rete.nome = "VMC Sud"
        rete.ping = "ON-Line"
        await _giri_del_ping(hass, 1)
        assert entry.title == "VMC Sud"
    finally:
        await _scarica(hass, entry)


async def test_n5_una_lettura_alla_volta(hass: HomeAssistant, rete) -> None:
    """Con una lettura ancora in corso, il ping dopo non ne apre un'altra.
    544baef: FALLISCE (nessuna lettura ai ping)."""
    entry = await _vmc_est_aggiunta_spenta(hass)
    try:
        rete.nome = None
        rete.ping = "ON-Line"
        await _giri_del_ping(hass, 1)  # ritorno ON-Line: due prove senza risposta
        letture = rete.letture
        rete.via = asyncio.Event()
        await _giri_del_ping(hass, 1)  # ping ON-Line: la lettura parte e aspetta
        assert rete.letture == letture + 1
        await _giri_del_ping(hass, 2)  # altri ping: nessuna lettura in più
        assert rete.letture == letture + 1
        rete.nome = "Ovest"
        rete.via.set()
        await hass.async_block_till_done()
        assert entry.title == "VMC Ovest"
    finally:
        await _scarica(hass, entry)


async def test_n5_controllo_voce_rinominata(hass: HomeAssistant, rete) -> None:
    """Controllo: la voce rinominata dall'utente tiene il suo nome e l'ascolto si ferma."""
    entry = await _vmc_est_aggiunta_spenta(hass)
    try:
        hass.config_entries.async_update_entry(entry, title="Ventilazione")
        rete.nome = "Nord"
        letture = rete.letture
        rete.ping = "ON-Line"
        await _giri_del_ping(hass, 3)
        assert entry.title == "Ventilazione"
        assert rete.letture == letture
    finally:
        await _scarica(hass, entry)


# --- A5-N6: gli errori «solo ASCII» e «asterisco in fondo» nominano il campo -----------------
# (prova dell'audit: test_a5n_r3_password.py::test_nome_del_campo_en; scenari G1)

QUATTRO_CAMPI = {
    "rete_vmc": "VMC_0C0FFEE1",
    "password_vmc": "12345678",
    "rete_casa": "Casa-Prova",
    "password_casa": "casa-1234",
}


def _finestra_rete_vmc() -> ExitStack:
    pila = ExitStack()
    pila.enter_context(patch.object(cf, "is_hassio", lambda _h: True))
    pila.enter_context(patch.object(pi, "esegui", lambda *a, **k: {}))
    pila.enter_context(
        patch.object(
            pi,
            "stato",
            lambda *_a: {
                "vmc_networks": [{"ssid": "VMC_0C0FFEE1", "signal": 80, "band": "2.4 GHz"}],
                "wifi_networks": [{"ssid": "Casa-Prova", "signal": 66}],
            },
        )
    )
    pila.enter_context(patch.object(pi, "rete_del_server", lambda *_a: "Casa-Prova"))
    return pila


async def _errore_dei_quattro_campi(hass: HomeAssistant, lingua: str, campi: dict) -> str:
    """La finestra vera «rete_vmc» con i quattro campi: il testo dell'errore mostrato."""
    hass.config.language = lingua

    async def _fermo(self, user_input=None):
        return self.async_abort(reason="accettata")

    with _finestra_rete_vmc():
        r = await hass.config_entries.flow.async_init(
            DOMAIN, context={"source": config_entries.SOURCE_USER}
        )
        fid = r["flow_id"]
        r = await hass.config_entries.flow.async_configure(
            fid, {"next_step_id": "da_installare"}
        )
        for _ in range(5):
            if r["type"].value != "progress":
                break
            await hass.async_block_till_done()
            r = await hass.config_entries.flow.async_configure(fid)
        assert r["step_id"] == "rete_vmc", r
        with patch.object(cf.VmcMasterConfigFlow, "async_step_collega", _fermo):
            r = await hass.config_entries.flow.async_configure(
                fid, {**QUATTRO_CAMPI, **campi}
            )
    assert r["type"].value == "form" and r["errors"] == {"base": "motore"}, r
    hass.config_entries.flow.async_abort(fid)
    return r["description_placeholders"]["errore"]


NOMI_DEI_CAMPI = {
    "it": {
        "password_vmc": "password della rete vmc",
        "rete_casa": "rete wi-fi di casa",
        "password_casa": "password del wi-fi di casa",
    },
    "en": {
        "password_vmc": "unit network password",
        "rete_casa": "home wi-fi network",
        "password_casa": "home wi-fi password",
    },
}


@pytest.mark.parametrize("lingua", ["en", "de", "it"])
@pytest.mark.parametrize("campo", ["password_vmc", "rete_casa", "password_casa"])
@pytest.mark.parametrize(
    "valore", ["Pässwörd1", "password*"], ids=["accenti", "asterisco_in_fondo"]
)
async def test_n6_errore_nomina_il_campo(
    hass: HomeAssistant, lingua: str, campo: str, valore: str
) -> None:
    """Il testo dell'errore dice quale dei quattro campi è sbagliato, nella lingua di Home
    Assistant (tedesco: il testo inglese), senza segnaposto rimasti.
    544baef: FALLISCE in inglese e in tedesco («Use ASCII characters only…», «The field
    cannot end with an asterisk…»)."""
    testo = await _errore_dei_quattro_campi(hass, lingua, {campo: valore})
    nome = NOMI_DEI_CAMPI["it" if lingua == "it" else "en"][campo]
    assert nome in testo.lower(), testo
    assert "{" not in testo and "}" not in testo, testo


def test_n6_testi_con_il_campo() -> None:
    """I due testi hanno il segnaposto del campo in tutte le traduzioni e in strings.json.
    544baef: FALLISCE."""
    file = [CARTELLA / "strings.json", *sorted((CARTELLA / "translations").glob("*.json"))]
    for percorso in file:
        errori = json.loads(percorso.read_text(encoding="utf-8"))["exceptions"]
        for codice in ("unsupported_encoding", "ambiguous_padding"):
            assert errori[codice]["message"].startswith("«{campo}»"), (percorso.name, codice)


@pytest.mark.parametrize(
    ("campo", "atteso"),
    [
        ("new_password", "La nuova password: usare solo caratteri ASCII"),
        ("", "Campo: usare solo caratteri ASCII"),
    ],
)
async def test_n6_controllo_campo_fuori_dalla_finestra(
    hass: HomeAssistant, campo: str, atteso: str
) -> None:
    """Un campo che non è nella finestra (o nessun campo) lascia il messaggio del motore,
    mai il segnaposto. 544baef: FALLISCE (l'errore del motore non ha il campo)."""
    hass.config.language = "en"
    errore = pi.Failure(
        "unsupported_encoding",
        f"{atteso.split(':')[0]}: usare solo caratteri ASCII, senza lettere accentate.",
        campo,
    )
    assert (await cf.async_messaggio_errore(hass, errore)).startswith(atteso)


def test_n6_motore_dice_il_campo() -> None:
    """Il motore dice quale campo della richiesta è sbagliato. 544baef: FALLISCE."""
    from custom_components.vmc_master import motore_installa_vmc as motore

    richiesta = {
        "ap_ssid": "VMC_0C0FFEE1",
        "ap_password": "12345678",
        "home_ssid": "Casa-Prova",
        "home_password": "casa-1234",
        "final_ip": "",
    }
    for chiave, valore in (("home_ssid", "Città"), ("home_password", "casa-1234*")):
        with pytest.raises(motore.Failure) as errore:
            motore.normalize_request({**richiesta, chiave: valore})
        assert errore.value.field == chiave
    with pytest.raises(motore.Failure) as errore:
        motore.password_packet("12345678", "nuova-pàss")
    assert errore.value.field == "new_password"
    with pytest.raises(motore.Failure) as errore:
        motore.password_packet("1234567*", "nuovapass")
    assert errore.value.field == "ap_password"


# --- A5-R3b: «Password della rete VMC» con i caratteri della VMC -----------------------------
# (prova dell'audit: test_a5n_r3_password.py::test_fuori_dalla_regola_della_vmc)


def _collegamento(password_vmc: str) -> dict[str, str]:
    return {
        "ap_ssid": "VMC_0C0FFEE1",
        "ap_password": password_vmc,
        "home_ssid": "Casa-Prova",
        "home_password": "casa-1234",
        "final_ip": "",
    }


def _cambio_password(nuova: str) -> dict[str, str]:
    return {
        "ap_ssid": "VMC_0C0FFEE1",
        "ap_password": "12345678",
        "new_password": nuova,
        "home_ssid": "",
        "home_password": "",
    }


FUORI_REGOLA_VMC = ["pass word", "password#1", "pass/word", "pass-word", "pass_word"]


@pytest.mark.parametrize("password_vmc", FUORI_REGOLA_VMC)
def test_r3b_fuori_dalla_regola_della_vmc(password_vmc: str) -> None:
    """Spazio, #, /, - e _ l'integrazione li rifiuta come nuova password della VMC; come
    password attuale della rete VMC vale la stessa regola, con il suo errore (prima il
    collegamento partiva e falliva dopo circa un minuto). 544baef: FALLISCE."""
    from custom_components.vmc_master import motore_installa_vmc as motore

    with pytest.raises(motore.Failure) as nuova:
        motore.normalize_ap_password(_cambio_password(password_vmc))
    assert nuova.value.code == "invalid_new_password"
    with pytest.raises(motore.Failure) as attuale:
        motore.normalize_request(_collegamento(password_vmc))
    assert attuale.value.code == "invalid_ap_password"


def test_r3b_stessa_regola_della_nuova_password() -> None:
    """Su 3.000 password a caso (ASCII stampabili e lettere accentate, da 6 a 34 caratteri,
    più tutti i 95 caratteri ASCII uno per uno) la password della rete VMC è accettata se e
    solo se lo sarebbe come nuova password della VMC. 544baef: FALLISCE."""
    import random
    import string

    from custom_components.vmc_master import motore_installa_vmc as motore

    def accettata(funzione, dati) -> bool:
        try:
            funzione(dati)
        except motore.Failure:
            return False
        return True

    caso = random.Random(31012)
    alfabeto = "".join(chr(c) for c in range(32, 127)) + "àèéìòùÀÈÉçñüöäß€"
    prove = ["".join(caso.choice(alfabeto) for _ in range(caso.randint(6, 34))) for _ in range(3000)]
    prove += [f"Abc12345{c}" for c in string.printable[:95]]
    diverse = []
    for pw in prove:
        come_nuova = pw != "12345678" and accettata(
            motore.normalize_ap_password, _cambio_password(pw)
        )
        come_attuale = accettata(motore.normalize_request, _collegamento(pw))
        if pw != "12345678" and come_nuova != come_attuale:
            diverse.append(pw)
    assert diverse == [], diverse[:10]
    assert accettata(motore.normalize_request, _collegamento("12345678"))


@pytest.mark.parametrize("lingua", ["it", "en", "de"])
async def test_r3b_finestra_dice_quali_caratteri(hass: HomeAssistant, lingua: str) -> None:
    """Nella finestra l'errore dice il campo e quali caratteri ammette la VMC (tedesco: il
    testo inglese). 544baef: FALLISCE (la password con lo spazio era accettata)."""
    testo = await _errore_dei_quattro_campi(hass, lingua, {"password_vmc": "pass word"})
    nome = NOMI_DEI_CAMPI["it" if lingua == "it" else "en"]["password_vmc"]
    assert nome in testo.lower(), testo
    assert "$ @ ! % ? &" in testo and "8" in testo and "32" in testo, testo


@pytest.mark.parametrize("password_vmc", ["12345678", "A" * 32, "Abc$1234", "zz!%?&@$"])
async def test_r3b_controllo_accettate(hass: HomeAssistant, password_vmc: str) -> None:
    """Controllo: le password con i caratteri della VMC passano (la finestra va avanti)."""
    hass.config.language = "en"

    async def _fermo(self, user_input=None):
        return self.async_abort(reason="accettata")

    with _finestra_rete_vmc():
        r = await hass.config_entries.flow.async_init(
            DOMAIN, context={"source": config_entries.SOURCE_USER}
        )
        r = await hass.config_entries.flow.async_configure(
            r["flow_id"], {"next_step_id": "da_installare"}
        )
        for _ in range(5):
            if r["type"].value != "progress":
                break
            await hass.async_block_till_done()
            r = await hass.config_entries.flow.async_configure(r["flow_id"])
        with patch.object(cf.VmcMasterConfigFlow, "async_step_collega", _fermo):
            r = await hass.config_entries.flow.async_configure(
                r["flow_id"], {**QUATTRO_CAMPI, "password_vmc": password_vmc}
            )
    assert r["type"].value == "abort" and r["reason"] == "accettata", r
