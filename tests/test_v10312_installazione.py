"""10.3.12: installazione e ciclo di vita della voce (audit A5 della 10.3.11).

Le prove dell'audit (``a5-scratch/prove``) diventate test permanenti: falliscono sulla
10.3.11 e passano dalla 10.3.12 (tranne i controlli, che passano sempre, e R10).

- R1: il Profilo Inizializzazione automatico di una VMC nuova non si perde scaricando la voce
  (Ricarica, Cambia IP, Disattiva) con la VMC OFF-Line dopo i 140 s, senza errori nel registro;
  «Status VMC» non passa per «ON-Line» con la VMC spenta mentre la voce si scarica.
- R3: «Password della rete VMC» con la regola della VMC (da 8 a 32 caratteri ASCII; 10.3.12,
  audit 10.3.12, A5-R3b: tra lettere senza accenti, numeri e $ @ ! % ? &).
- R4: Prima Installazione, collegamento non riuscito a finestra chiusa: una notifica.
- R6: VMC aggiunta spenta: il titolo diventa il nome della VMC quando torna ON-Line (10.3.12,
  audit 10.3.12, A5-N5: si rilegge finché il nome non si legge).
- R8: nessun nome di entità con spazi in testa o in coda.
- R10 (rilievo non confermato, nessuna correzione): aperto il Pannello Informazioni la scheda
  controlla le release (al massimo una volta al minuto), come dicono i README.
- R11: l'avviso «package della VMC ‹nome› ancora presente» sparisce dopo i due passi che chiede.
"""

from __future__ import annotations

import asyncio
import json
import re
import shutil
import subprocess
import threading
from contextlib import ExitStack
from datetime import timedelta
from pathlib import Path
from unittest.mock import AsyncMock, patch

import pytest
from homeassistant import config_entries
from homeassistant.components.persistent_notification import (
    _async_get_or_create_notifications,
)
from homeassistant.config_entries import ConfigEntryDisabler
from homeassistant.const import EVENT_STATE_CHANGED
from homeassistant.core import HomeAssistant, callback
from homeassistant.helpers import entity_registry as er
from homeassistant.helpers import issue_registry as ir
from homeassistant.setup import async_setup_component
from homeassistant.util import dt as dt_util
from pytest_homeassistant_custom_component.common import async_fire_time_changed

from custom_components.vmc_master import config_flow as cf
from custom_components.vmc_master import motore_installa_vmc as motore
from custom_components.vmc_master import prima_installazione as pi
from custom_components.vmc_master.const import DOMAIN
from custom_components.vmc_master.nativa.letture import LetturaPing, LetturaVersione
from custom_components.vmc_master.nativa.lettore import Lettore
from custom_components.vmc_master.nativa.modelli import MODELLI, Calcolo, Modello
from custom_components.vmc_master.passaggio import cartella_package
from tests.nativa.passaggio.banco import (
    IP_BASE,
    _da_json,
    aggiungi_e_avvia,
    entity_id_attesi,
    riavvio,
    scrivi_package_beta,
    voce,
)

INVIO = "switch.vmc_master_segnale_luminoso"
STATUS_VMC = "sensor.vmc_master_status_ip_interfaccia"


async def _base(hass: HomeAssistant) -> None:
    """Come in Home Assistant: le azioni homeassistant.* e le notifiche ci sono."""
    for componente in ("homeassistant", "persistent_notification"):
        assert await async_setup_component(hass, componente, {})


async def _avanza(hass: HomeAssistant, giri: int = 25) -> None:
    """Il tempo dei timer passa a passi di 150 s (l'orologio resta quello vero)."""
    for _ in range(giri):
        async_fire_time_changed(hass, dt_util.utcnow() + timedelta(seconds=150))
        for _ in range(30):
            await asyncio.sleep(0)
    await hass.async_block_till_done()


def _vmc_accesa() -> ExitStack:
    pila = ExitStack()
    pila.enter_context(
        patch.object(LetturaPing, "_async_update_data", AsyncMock(return_value="ON-Line"))
    )
    return pila


# --- R1: Profilo Inizializzazione automatico e «Status VMC» scaricando la voce -------------


async def _scarica(hass: HomeAssistant, entry, come: str) -> None:
    if come == "ricarica":
        assert await hass.config_entries.async_reload(entry.entry_id)
    elif come == "cambia_ip":
        r = await hass.config_entries.options.async_init(entry.entry_id)
        r = await hass.config_entries.options.async_configure(
            r["flow_id"], {"next_step_id": "cambia_ip"}
        )
        r = await hass.config_entries.options.async_configure(
            r["flow_id"], {"host": "192.168.1.99"}
        )
        # la VMC è spenta: avviso «non risponde», un secondo Invia salva (README)
        r = await hass.config_entries.options.async_configure(
            r["flow_id"], {"host": "192.168.1.99"}
        )
        assert r["type"].value == "create_entry"
    else:
        await hass.config_entries.async_set_disabled_by(
            entry.entry_id, ConfigEntryDisabler.USER
        )
        await hass.async_block_till_done()
        await hass.config_entries.async_set_disabled_by(entry.entry_id, None)
    await hass.async_block_till_done()


@pytest.mark.parametrize("come", ["nessuno", "ricarica", "cambia_ip", "disattiva"])
async def test_r1_profilo_inizializzazione_non_si_perde(
    hass: HomeAssistant, come: str, caplog
) -> None:
    """VMC nuova aggiunta spenta, voce scaricata dopo i 140 s con la VMC ancora OFF-Line: la
    voce chiede ancora il Profilo, che parte quando la VMC si accende («nessuno» è il
    controllo, senza scaricare la voce)."""
    await _base(hass)
    entry = voce("master", da_inizializzare=True)
    with patch.object(cf, "async_nome_vmc", AsyncMock(return_value=None)):
        await aggiungi_e_avvia(hass, [entry])
        try:
            await _avanza(hass)  # passano i 140 s dell'avvio: la VMC è ancora OFF-Line
            assert hass.states.get(STATUS_VMC).state == "OFF-Line"
            assert entry.data.get("da_inizializzare") is True
            if come != "nessuno":
                await _scarica(hass, entry, come)
            errori = [
                r.getMessage()
                for r in caplog.records
                if "after it has been unloaded" in r.getMessage()
                or "after it has been unloaded" in str(r.exc_info)
            ]
            assert not errori, errori
            assert entry.data.get("da_inizializzare") is True, (
                f"{come}: la VMC non è mai stata ON-Line ma la voce non chiede più il "
                "Profilo Inizializzazione automatico"
            )
            # la VMC si accende: dopo i 140 s il Profilo accende Invio Segnale Luminoso
            with _vmc_accesa():
                await _avanza(hass)
                assert hass.states.get(STATUS_VMC).state == "ON-Line"
                assert hass.states.get(INVIO).state == "on"
                assert "da_inizializzare" not in entry.data
        finally:
            await hass.config_entries.async_unload(entry.entry_id)
            await hass.async_block_till_done()


@pytest.mark.parametrize("come", ["ricarica", "cambia_ip", "disattiva"])
async def test_r1_status_vmc_non_passa_on_line_scaricando(
    hass: HomeAssistant, come: str
) -> None:
    """Scaricando la voce con la VMC OFF-Line, «Status VMC» non passa per «ON-Line» (lo
    vedrebbero la cronologia e le automazioni dell'utente): diventa non disponibile."""
    await _base(hass)
    entry = voce("master")
    with patch.object(cf, "async_nome_vmc", AsyncMock(return_value=None)):
        await aggiungi_e_avvia(hass, [entry])
        try:
            await _avanza(hass, 3)
            assert hass.states.get(STATUS_VMC).state == "OFF-Line"
            visti: list[str] = []

            # @callback: nel ciclo, quando il bus consegna il cambio; una funzione normale
            # girerebbe in un thread dell'esecutore e i cambi arriverebbero in ordine qualsiasi
            @callback
            def _annota(evento) -> None:
                if evento.data["entity_id"] == STATUS_VMC and evento.data["new_state"]:
                    visti.append(evento.data["new_state"].state)

            annulla = hass.bus.async_listen(EVENT_STATE_CHANGED, _annota)
            await _scarica(hass, entry, come)
            annulla()
            assert "ON-Line" not in visti, f"{come}: Status VMC con la VMC spenta: {visti}"
            assert visti[0] == "unavailable", visti
            assert hass.states.get(STATUS_VMC).state == "OFF-Line"
        finally:
            await hass.config_entries.async_unload(entry.entry_id)
            await hass.async_block_till_done()


@pytest.mark.parametrize(
    ("ping", "disponibile", "stato"),
    [
        ("ON-Line", True, "ON-Line"),
        ("OFF-Line", True, "OFF-Line"),
        ("unavailable", False, None),
        ("unknown", False, None),
    ],
)
def test_r1_modello_status_vmc(ping: str, disponibile: bool, stato: str | None) -> None:
    """La copia Python del modello del package: «Status VMC» non disponibile senza un ping
    (come la sua ``availability`` nel package e nel codice generato)."""
    lettore = Lettore(
        "master",
        lambda chiave: ping if chiave == "sensor.status_ip" else None,
        lambda _e: None,
        dt_util.utcnow,
        lambda _c, _n: None,
        lambda _e, _n: None,
    )
    modello = MODELLI["sensor.status_ip_interfaccia"]
    assert modello.disponibile is not None
    assert modello.disponibile(lettore) is disponibile
    if stato is not None:
        assert modello.stato(lettore) == stato


def test_r1_icona_status_vmc_non_disponibile() -> None:
    """Come Home Assistant con la ``availability`` del package: mentre «Status VMC» non è
    disponibile l'icona resta quella di prima (la prima volta si rende); tornato
    disponibile si rende di nuovo."""
    memoria: dict = {}
    ping = {"valore": "unavailable"}

    def calcolo() -> Calcolo:
        nuovo = Calcolo(lambda chiave: ping["valore"] if chiave == "sensor.status_ip" else None)
        nuovo.lettore = Lettore(
            "master",
            nuovo.valore,
            lambda _e: None,
            dt_util.utcnow,
            lambda _c, _n: None,
            lambda _e, _n: None,
            memoria=memoria,
        )
        return nuovo

    chiave = "sensor.status_ip_interfaccia"
    assert calcolo().icona(chiave) == "mdi:fan-chevron-down"  # prima volta: si rende
    ping["valore"] = "OFF-Line"
    assert calcolo().valore(chiave) == "OFF-Line"
    assert calcolo().icona(chiave) == "mdi:fan-alert"
    ping["valore"] = "unavailable"
    assert calcolo().valore(chiave) == "unavailable"
    assert calcolo().icona(chiave) == "mdi:fan-alert"  # resta quella di prima
    ping["valore"] = "ON-Line"
    assert calcolo().icona(chiave) == "mdi:fan-chevron-down"


def test_r1_icona_in_errore_di_un_modello_con_disponibilita() -> None:
    """Un'icona che va in errore manca (None), anche ricordata per quando il modello non è
    disponibile."""
    disponibile = {"si": True}

    def _rotta(_l: Lettore) -> str:
        raise ValueError("icona rotta")

    prova = Modello(
        "sensor.prova_icona", lambda _l: "x", _rotta, lambda _l: disponibile["si"]
    )
    memoria: dict = {}
    with patch.dict(MODELLI, {prova.chiave: prova}):
        for si in (True, False):
            disponibile["si"] = si
            calcolo = Calcolo(lambda _c: None)
            calcolo.lettore = Lettore(
                "master",
                calcolo.valore,
                lambda _e: None,
                dt_util.utcnow,
                lambda _c, _n: None,
                lambda _e, _n: None,
                memoria=memoria,
            )
            assert calcolo.icona(prova.chiave) is None
    assert memoria["sensor.prova_icona|icona"] is None


# --- R3: «Password della rete VMC» con la regola della VMC --------------------------------


def _richiesta(password_vmc: str) -> dict[str, str]:
    return {
        "ap_ssid": "VMC_00AA11BB",
        "ap_password": password_vmc,
        "home_ssid": "CasaWiFi",
        "home_password": "passwordcasa",
        "final_ip": "",
    }


@pytest.mark.parametrize(
    ("password_vmc", "codice"),
    [
        ("a" * 33, "invalid_ap_password"),
        ("b" * 40, "invalid_ap_password"),
        ("c" * 63, "invalid_ap_password"),
        ("0123456789abcdef" * 4, "invalid_ap_password"),  # 64 cifre esadecimali
        ("1234567", "invalid_ap_password"),
        ("", "invalid_ap_password"),
        # 10.3.12 (audit 10.3.12, A5-R3b): prima «unsupported_encoding» e «ambiguous_padding»
        # (come la password del Wi-Fi di casa); ora la regola dei caratteri della VMC, con il
        # suo errore
        ("pässwörd", "invalid_ap_password"),
        ("12345678*", "invalid_ap_password"),
        ("A1$@!%?&-_ .,;:#", "invalid_ap_password"),  # prima fra le accettate
    ],
)
def test_r3_password_rete_vmc_rifiutata(password_vmc: str, codice: str) -> None:
    """Il testo dice «da 8 a 32 caratteri»: fuori dalla regola della VMC, errore."""
    with pytest.raises(motore.Failure) as errore:
        motore.normalize_request(_richiesta(password_vmc))
    assert errore.value.code == codice


def test_r3_messaggio_della_lunghezza() -> None:
    """Il messaggio del motore (mostrato in italiano) dice i limiti, come la traduzione.
    10.3.12 (audit 10.3.12, A5-R3b): anche i caratteri ammessi."""
    with pytest.raises(motore.Failure) as errore:
        motore.normalize_request(_richiesta("a" * 40))
    assert errore.value.message == (
        "La password della rete VMC deve avere da 8 a 32 caratteri tra lettere senza "
        "accenti, numeri e $ @ ! % ? & (quella di fabbrica è 12345678)."
    )


# 10.3.12 (audit 10.3.12, A5-R3b): «A1$@!%?&-_ .,;:#» passa fra le rifiutate (- _ spazio
# . , ; : # non sono fra i caratteri della VMC)
@pytest.mark.parametrize("password_vmc", ["12345678", "x" * 32, "A1$@!%?&zZ9"])
def test_r3_password_rete_vmc_accettata(password_vmc: str) -> None:
    motore.normalize_request(_richiesta(password_vmc))


# --- R4: Prima Installazione, collegamento non riuscito a finestra chiusa ------------------


class MotoreFinto:
    """Il motore: la ricerca trova la rete VMC; il collegamento (o la verifica) aspetta
    ``via`` e non riesce (la VMC torna in Access Point: password di casa sbagliata), oppure
    riesce con ``riesce``."""

    def __init__(self, riesce: bool = False) -> None:
        self.via = threading.Event()
        self.finito = threading.Event()
        self.riesce = riesce

    def esegui(self, config_dir, azione, dati=None, avanzamento=None):
        if azione == "scan":
            return {}
        self.via.wait(10)
        try:
            if self.riesce:
                return {"ip": "192.168.1.50"}
            raise pi.Failure(
                "back_to_access_point", "La VMC è tornata in Access Point."
            )
        finally:
            self.finito.set()

    def stato(self, config_dir):
        return {
            "vmc_networks": [{"ssid": "VMC_00AA11BB", "signal": 70, "band": "2.4 GHz"}],
            "wifi_networks": [{"ssid": "CasaWiFi", "signal": 50}],
        }

    def rete_del_server(self, config_dir):
        return "CasaWiFi"

    def rete_da_ripristinare(self, config_dir):
        return "CasaWiFi"

    def ultima_vmc(self, config_dir):
        return {}


def _motore_finto(m: MotoreFinto) -> ExitStack:
    pila = ExitStack()
    pila.enter_context(patch.object(cf, "is_hassio", lambda _h: True))
    for nome in ("esegui", "stato", "rete_del_server", "rete_da_ripristinare", "ultima_vmc"):
        pila.enter_context(patch.object(pi, nome, getattr(m, nome)))
    return pila


async def _fino_al_collegamento(hass: HomeAssistant) -> str:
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
            "rete_vmc": "VMC_00AA11BB",
            "password_vmc": "12345678",
            "rete_casa": "CasaWiFi",
            "password_casa": "sbagliata1",
        },
    )
    assert r["type"].value == "progress" and r["step_id"] == "collega", r
    return fid


def _notifiche_vmc(hass: HomeAssistant) -> dict[str, dict]:
    return {
        k: v
        for k, v in _async_get_or_create_notifications(hass).items()
        if k.startswith(DOMAIN)
    }


async def _motore_finito(hass: HomeAssistant, m: MotoreFinto) -> None:
    m.via.set()
    await hass.async_add_executor_job(m.finito.wait, 10)
    for _ in range(5):
        await hass.async_block_till_done(wait_background_tasks=True)
        await asyncio.sleep(0.01)


async def test_r4_collegamento_non_riuscito_a_finestra_aperta_si_vede(
    hass: HomeAssistant,
) -> None:
    """Controllo: con la finestra aperta l'errore compare nella finestra «errore», nessuna
    notifica."""
    m = MotoreFinto()
    with _motore_finto(m):
        fid = await _fino_al_collegamento(hass)
        await _motore_finito(hass, m)
        r = await hass.config_entries.flow.async_configure(fid)
        assert r["type"].value == "menu" and r["step_id"] == "errore", r
        assert "Access Point" in r["description_placeholders"]["errore"]
        hass.config_entries.flow.async_abort(fid)
        await hass.async_block_till_done()
    assert not _notifiche_vmc(hass)


@pytest.mark.parametrize(
    ("lingua", "titolo", "pezzi"),
    [
        (
            "en",
            "VMC Master: Connection failed",
            ("Filter alarm LED", "To try again: *Settings → Devices & services"),
        ),
        (
            "it",
            "VMC Master: Collegamento non riuscito",
            (
                "La VMC è tornata in Access Point.",
                "LED Allarme filtri",
                "Per riprovare: *Impostazioni → Dispositivi e servizi",
            ),
        ),
    ],
)
async def test_r4_collegamento_non_riuscito_a_finestra_chiusa_si_segnala(
    hass: HomeAssistant, caplog, lingua: str, titolo: str, pezzi: tuple[str, ...]
) -> None:
    """Finestra chiusa durante il collegamento, collegamento non riuscito: una notifica
    con il messaggio del motore e la tabella dei lampeggi (come l'Access Point
    dell'ingranaggio), niente errori nel registro."""
    hass.config.language = lingua
    m = MotoreFinto()
    with _motore_finto(m):
        fid = await _fino_al_collegamento(hass)
        hass.config_entries.flow.async_abort(fid)  # l'utente chiude la finestra
        await hass.async_block_till_done()
        await _motore_finito(hass, m)
    notifiche = _notifiche_vmc(hass)
    assert list(notifiche) == [f"{DOMAIN}_collegamento"], notifiche
    notifica = notifiche[f"{DOMAIN}_collegamento"]
    assert notifica["title"] == titolo
    for pezzo in pezzi:
        assert pezzo in notifica["message"], notifica["message"]
    assert "{errore}" not in notifica["message"]
    assert not [r for r in caplog.records if r.levelname == "ERROR"]


async def test_r4_nuovo_collegamento_toglie_la_notifica(hass: HomeAssistant) -> None:
    """Un nuovo collegamento toglie la notifica del collegamento non riuscito di prima."""
    m = MotoreFinto()
    with _motore_finto(m):
        fid = await _fino_al_collegamento(hass)
        hass.config_entries.flow.async_abort(fid)
        await hass.async_block_till_done()
        await _motore_finito(hass, m)
        assert _notifiche_vmc(hass)
        m2 = MotoreFinto(riesce=True)
        with _motore_finto(m2):
            fid = await _fino_al_collegamento(hass)
            assert not _notifiche_vmc(hass)
            hass.config_entries.flow.async_abort(fid)
            await hass.async_block_till_done()
            await _motore_finito(hass, m2)
    # collegamento riuscito a finestra chiusa: nessuna notifica (si riprende con
    # «Continua con la VMC appena collegata»)
    assert not _notifiche_vmc(hass)


async def test_r4_errore_gia_arrivato_e_finestra_chiusa(hass: HomeAssistant) -> None:
    """Il collegamento è finito con un errore che la finestra non ha ancora mostrato e la
    finestra si chiude: la notifica arriva lo stesso.

    10.3.12 (audit 10.3.12, A5-N1): riscritto con il flusso vero. Prima metteva a mano un
    compito finito in ``_task``, stato che Home Assistant non crea (legge subito l'errore e
    porta la finestra a «progress_done»); quello vero non dava la notifica. Il controllo
    «lavoro finito senza errore da notificare» (collegamento riuscito, verifica) è in
    test_v10312_audit2_installazione.py."""
    m = MotoreFinto()
    with _motore_finto(m):
        fid = await _fino_al_collegamento(hass)
        await _motore_finito(hass, m)
        passo = hass.config_entries.flow._progress[fid].cur_step
        assert passo["type"].value == "progress_done" and passo["step_id"] == "errore"
        hass.config_entries.flow.async_abort(fid)
        await hass.async_block_till_done()
    assert list(_notifiche_vmc(hass)) == [f"{DOMAIN}_collegamento"]


async def test_r4_ricerca_non_riuscita_dopo_la_chiusura_nessuna_notifica(
    hass: HomeAssistant,
) -> None:
    """Un altro lavoro del motore (ricerca, verifica) non riuscito a finestra chiusa: nessuna
    notifica (riaprendo si rifà), niente errori non letti."""
    assert await async_setup_component(hass, "persistent_notification", {})
    with patch.object(pi, "ultima_vmc", lambda _c: {}):
        r = await hass.config_entries.flow.async_init(
            DOMAIN, context={"source": config_entries.SOURCE_USER}
        )
    flusso = hass.config_entries.flow._progress[r["flow_id"]]
    via = threading.Event()

    def esegui(*_args, **_kwargs):
        via.wait(10)
        raise pi.Failure("verification_timeout", "Nessuna risposta.")

    with patch.object(pi, "esegui", esegui):
        compito = flusso._avvia("verify", {"ip": "192.168.1.50"})
        hass.config_entries.flow.async_abort(r["flow_id"])
        via.set()
        assert await compito == {}
    await hass.async_block_till_done()
    assert not _notifiche_vmc(hass)


# --- R6: VMC aggiunta spenta, titolo quando si accende -------------------------------------


async def _vmc_spenta(hass: HomeAssistant):
    await _base(hass)
    entry = voce("master")  # come la crea «Aggiungi comunque»: titolo «VMC master»
    await aggiungi_e_avvia(hass, [entry])
    await hass.async_block_till_done()
    assert entry.title == "VMC master"
    return entry


async def test_r6_titolo_quando_la_vmc_si_accende(hass: HomeAssistant) -> None:
    nome_letto = AsyncMock(return_value=None)
    with patch.object(cf, "async_nome_vmc", nome_letto):
        entry = await _vmc_spenta(hass)
        try:
            nome_letto.return_value = "VMC Principale"  # la VMC si accende
            with _vmc_accesa():
                await _avanza(hass, 10)
                assert hass.states.get(STATUS_VMC).state == "ON-Line"
                assert entry.title == "VMC Principale", (
                    f"riga ancora {entry.title!r} con la VMC accesa"
                )
                assert entry.data["titolo"] == "VMC Principale"
        finally:
            await hass.config_entries.async_unload(entry.entry_id)
            await hass.async_block_till_done()


async def test_r6_titolo_dopo_ricarica(hass: HomeAssistant) -> None:
    """Controllo: dopo una Ricarica la riga mostra il nome della VMC."""
    nome_letto = AsyncMock(return_value=None)
    with patch.object(cf, "async_nome_vmc", nome_letto):
        entry = await _vmc_spenta(hass)
        try:
            nome_letto.return_value = "VMC Principale"
            assert await hass.config_entries.async_reload(entry.entry_id)
            await hass.async_block_till_done()
            assert entry.title == "VMC Principale"
        finally:
            await hass.config_entries.async_unload(entry.entry_id)
            await hass.async_block_till_done()


async def test_r6_si_rilegge_finche_non_si_legge(hass: HomeAssistant) -> None:
    """10.3.12 (audit 10.3.12, A5-N5): prima diceva «una volta sola» (il nome si rileggeva
    solo al primo ritorno ON-Line, poi l'ascolto si fermava): era il difetto. Ora ogni
    lettura fa due prove e, finché il nome non si legge, si riprova ai ping ON-Line (la
    porta del nome non risponde) e al ritorno ON-Line dopo."""
    nome_letto = AsyncMock(return_value=None)
    with patch.object(cf, "async_nome_vmc", nome_letto):
        entry = await _vmc_spenta(hass)
        try:
            letture = nome_letto.await_count
            with _vmc_accesa():
                await _avanza(hass, 3)
            assert nome_letto.await_count > letture + 2  # due prove al ritorno, poi ai ping
            await _avanza(hass, 3)  # di nuovo OFF-Line
            assert hass.states.get(STATUS_VMC).state == "OFF-Line"
            letture = nome_letto.await_count
            await _avanza(hass, 3)  # spenta: nessuna lettura
            assert nome_letto.await_count == letture
            nome_letto.return_value = "VMC Principale"
            with _vmc_accesa():
                await _avanza(hass, 3)
            assert nome_letto.await_count == letture + 1
            assert entry.title == "VMC Principale"
        finally:
            await hass.config_entries.async_unload(entry.entry_id)
            await hass.async_block_till_done()


async def test_r6_nome_non_letto_con_la_vmc_accesa(hass: HomeAssistant) -> None:
    """VMC accesa ma nome non letto all'avvio (errore di rete): il nome si rilegge al
    prossimo ritorno ON-Line, non a un cambio che lascia «ON-Line»."""
    nome_letto = AsyncMock(side_effect=OSError("rete"))
    with patch.object(cf, "async_nome_vmc", nome_letto), _vmc_accesa():
        await _base(hass)
        entry = voce("master")
        await aggiungi_e_avvia(hass, [entry])
        try:
            await hass.async_block_till_done()
            assert hass.states.get(STATUS_VMC).state == "ON-Line"
            assert entry.title == "VMC master"
            letture = nome_letto.await_count
            nome_letto.side_effect, nome_letto.return_value = None, "VMC Principale"
            stato = hass.states.get(STATUS_VMC)
            hass.states.async_set(
                STATUS_VMC, "ON-Line", {**stato.attributes, "prova": 1}
            )  # resta ON-Line: nessuna lettura
            await hass.async_block_till_done()
            assert nome_letto.await_count == letture
            hass.states.async_set(STATUS_VMC, "OFF-Line", stato.attributes)
            hass.states.async_set(STATUS_VMC, "ON-Line", stato.attributes)
            await hass.async_block_till_done()
            assert nome_letto.await_count == letture + 1
            assert entry.title == "VMC Principale"
        finally:
            await hass.config_entries.async_unload(entry.entry_id)
            await hass.async_block_till_done()


async def test_r6_voce_rinominata_dall_utente(hass: HomeAssistant) -> None:
    """La voce rinominata dall'utente mentre la VMC è spenta tiene il suo nome."""
    nome_letto = AsyncMock(return_value=None)
    with patch.object(cf, "async_nome_vmc", nome_letto):
        entry = await _vmc_spenta(hass)
        try:
            hass.config_entries.async_update_entry(entry, title="Ventilazione")
            nome_letto.return_value = "VMC Principale"
            letture = nome_letto.await_count
            with _vmc_accesa():
                await _avanza(hass, 3)
            assert entry.title == "Ventilazione"
            assert nome_letto.await_count == letture
        finally:
            await hass.config_entries.async_unload(entry.entry_id)
            await hass.async_block_till_done()


# --- R8: nomi delle entità ------------------------------------------------------------------


async def test_r8_nomi_senza_spazi_in_testa_o_in_coda(hass: HomeAssistant) -> None:
    """Nessuna delle 379 entità di una VMC ha un nome con spazi in testa o in coda
    (10.3.11: «Spia di Richiamo Vel. 0 CO₂ e/o VOC␠»); l'entity_id non cambia."""
    await _base(hass)
    entry = voce("master")
    with patch.object(cf, "async_nome_vmc", AsyncMock(return_value=None)):
        await aggiungi_e_avvia(hass, [entry])
    try:
        voci = er.async_entries_for_config_entry(er.async_get(hass), entry.entry_id)
        assert {v.entity_id for v in voci} == entity_id_attesi("master")
        con_spazi = [
            (v.entity_id, nome)
            for v in voci
            if (nome := hass.states.get(v.entity_id).attributes["friendly_name"])
            != nome.strip()
        ]
        assert not con_spazi, con_spazi
        assert (
            hass.states.get(
                "binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0"
            ).attributes["friendly_name"]
            == "Spia di Richiamo Vel. 0 CO₂ e/o VOC"
        )
    finally:
        await hass.config_entries.async_unload(entry.entry_id)
        await hass.async_block_till_done()


# --- R10: release controllate all'apertura del Pannello Informazioni ----------------------
#
# Rilievo dell'audit non confermato: il controllo all'apertura del Pannello Informazioni c'è
# già, nella scheda (vmc-master-card.js, ``_clicInformazioni`` → ``_controllaAggiornamenti``,
# dalla 9.0.0b19, lo stesso commit della frase dei README). La prova dell'audit apriva la
# finestra «Informazioni» (interruttore ``opzioni_lettura_sensori``), non il pannello
# ``<details>`` «Informazioni» al suo interno (quello delle 23 voci). Questi test tengono vera la
# frase dei README: passano sulla 10.3.11 e dopo (nessuna correzione).


def _letture_versione() -> int:
    return LetturaVersione._async_update_data.await_count  # AsyncMock del banco


async def test_r10_controllo_all_avvio(hass: HomeAssistant) -> None:
    """Prova dell'audit: «controllate all'avvio di Home Assistant»."""
    prima = _letture_versione()
    await _base(hass)
    with patch.object(cf, "async_nome_vmc", AsyncMock(return_value=None)):
        await aggiungi_e_avvia(hass, [voce("master")])
    assert _letture_versione() - prima == 1


async def test_r10_agg_sensori_una_lettura(hass: HomeAssistant) -> None:
    """Prova dell'audit: «con «Agg. Sensori»», una lettura in più."""
    await _base(hass)
    with patch.object(cf, "async_nome_vmc", AsyncMock(return_value=None)):
        await aggiungi_e_avvia(hass, [voce("master")])
    prima = _letture_versione()
    await hass.services.async_call(
        "button", "press", {"entity_id": "button.vmc_master_upgrade_sensors"}, blocking=True
    )
    for _ in range(30):  # le pause di 2 s dello script
        async_fire_time_changed(hass, dt_util.utcnow() + timedelta(seconds=2.5))
        await hass.async_block_till_done()
    assert _letture_versione() - prima == 1


SCHEDA_JS = (
    Path(__file__).parent.parent
    / "custom_components"
    / "vmc_master"
    / "frontend"
    / "vmc-master-card.js"
)

# La scheda vera caricata in node; i clic arrivano come dal browser (evento «click» sulla
# scheda, con il percorso <b> → <summary> → <details>). Per ogni passo: ora (ms), testo del
# titolo, pannello già aperto?, la chiamata va in errore?; esce l'elenco delle chiamate.
PROVA_PANNELLO = r"""
const classi = {};
globalThis.window = globalThis;
globalThis.document = {};
globalThis.HTMLElement = class extends EventTarget {};
globalThis.customElements = { get: (n) => classi[n], define: (n, c) => { classi[n] = c; } };
await import(new URL("./scheda.mjs?v=prova", import.meta.url).href);
console.info = () => {};
console.warn = () => {};
const [stati, passi] = [JSON.parse(process.argv[2]), JSON.parse(process.argv[3])];
const scheda = new (classi["vmc-master-card"])();
const chiamate = [];
let errore = false;
scheda._hass = {
  states: Object.fromEntries(stati.map((id) => [id, { state: "v.10.3.11" }])),
  callService: (dominio, azione, dati) => {
    chiamate.push([dominio, azione, dati]);
    return errore ? Promise.reject(new Error("rete assente")) : Promise.resolve();
  },
};
let adesso = 0;
Date.now = () => adesso;
const esiti = [];
for (const [ora, titolo, aperto, inErrore] of passi) {
  adesso = ora;
  errore = inErrore;
  const pannello = { tagName: "DETAILS", open: aperto };
  const sommario = { tagName: "SUMMARY", textContent: titolo, parentElement: pannello,
                     getRootNode: () => ({}) };
  const evento = new Event("click");
  evento.composedPath = () => [{ tagName: "B" }, sommario, pannello];
  const prima = chiamate.length;
  scheda.dispatchEvent(evento);
  await new Promise((fatto) => setTimeout(fatto, 0));
  esiti.push(chiamate.slice(prima));
}
console.log(JSON.stringify(esiti));
"""

SENSORI = ["sensor.vmc_master_versione_repository", "sensor.vmc_zona_versione_repository"]


def _clic_sul_pannello(
    tmp_path: Path, stati: list[str], passi: list[tuple[int, str, bool, bool]]
) -> list[list[list]]:
    node = shutil.which("node")
    if node is None:
        pytest.skip("node non installato")
    shutil.copyfile(SCHEDA_JS, tmp_path / "scheda.mjs")
    (tmp_path / "prova.mjs").write_text(PROVA_PANNELLO, encoding="utf-8")
    uscita = subprocess.run(
        [node, str(tmp_path / "prova.mjs"), json.dumps(stati), json.dumps(passi)],
        capture_output=True,
        text=True,
        check=True,
        timeout=60,
    )
    return json.loads(uscita.stdout)


def test_r10_scheda_controlla_all_apertura_del_pannello_informazioni(
    tmp_path: Path,
) -> None:
    """README: «controllate … all'apertura del pannello «Informazioni» (in questo caso al
    massimo una volta al minuto)». Aprendo il pannello la scheda aggiorna «Versione
    Repository» di tutte le VMC (come «Agg. Sensori»); non chiudendolo, non per gli altri
    pannelli, non due volte nello stesso minuto; dopo un controllo non riuscito, subito."""
    controllo = [["homeassistant", "update_entity", {"entity_id": SENSORI}]]
    passi = [
        (1_000_000, " Informazioni ", False, False),  # aperto: un controllo
        (1_030_000, "Informazioni", True, False),  # chiuso: nessuno
        (1_040_000, "Informazioni", False, False),  # riaperto entro il minuto: nessuno
        (1_061_000, "Informazioni", False, False),  # dopo il minuto: uno
        (1_200_000, "Schemi", False, False),  # un altro pannello: nessuno
        (1_300_000, "Informazioni", False, True),  # controllo non riuscito
        (1_301_000, "Informazioni", False, False),  # si riprova subito
    ]
    esiti = _clic_sul_pannello(tmp_path, SENSORI, passi)
    assert esiti == [controllo, [], [], controllo, [], controllo, controllo]


def test_r10_scheda_senza_sensore_della_versione(tmp_path: Path) -> None:
    """Senza nessun sensore «Versione Repository» la scheda non chiama niente."""
    assert _clic_sul_pannello(tmp_path, [], [(1_000_000, "Informazioni", False, False)]) == [
        []
    ]


@pytest.mark.parametrize(
    "scheda",
    [
        "custom_components/vmc_master/nativa/scheda_nativa.txt",
        "custom_components/vmc_master/package/vmc_master_scheda_manuale_interfaccia.txt",
    ],
)
def test_r10_pannello_informazioni_nella_scheda(scheda: str) -> None:
    """Il titolo che la scheda segue è quello del Pannello Informazioni (testo del titolo
    «Informazioni»), nella finestra «Informazioni» della scheda."""
    testo = (Path(__file__).parent.parent / scheda).read_text(encoding="utf-8")
    titoli = re.findall(r"<details><summary>(.*?)</summary>", testo)
    informazioni = [t for t in titoli if re.sub(r"<[^>]+>", "", t).strip() == "Informazioni"]
    assert informazioni == ["<b>Informazioni</b>"]
    finestra = testo.rindex("opzioni_lettura_sensori", 0, testo.index("<summary><b>Informazioni"))
    assert testo.index("<summary><b>Informazioni") - finestra < 5000


# --- R11: avviso «package della VMC ‹nome› ancora presente» --------------------------------

AVVISO = "package_della_beta_rimasto_zona"


async def _carica_avvisi_salvati(nuovo: HomeAssistant, hass_storage: dict) -> None:
    """Il file delle Riparazioni letto dalla nuova istanza, con il caricamento di HA."""
    salvato = _da_json(hass_storage["repairs.issue_registry"]["data"])
    registro = ir.async_get(nuovo)
    with patch.object(registro._store, "async_load", AsyncMock(return_value=salvato)):
        await registro._async_load()


async def _elimina_zona_con_la_cartella_della_beta(
    hass: HomeAssistant, con_altra_vmc: bool
) -> list:
    scrivi_package_beta(hass.config.config_dir, "zona", f"{IP_BASE}1")
    altre = [voce("master")] if con_altra_vmc else []
    zona = voce("zona", 1)
    with patch.object(cf, "async_nome_vmc", AsyncMock(return_value=None)):
        await aggiungi_e_avvia(hass, [*altre, zona])
    assert await hass.config_entries.async_remove(zona.entry_id)
    await hass.async_block_till_done()
    avviso = ir.async_get(hass).async_get_issue(DOMAIN, AVVISO)
    assert avviso is not None and avviso.active
    return altre


async def _dopo_il_riavvio(
    hass: HomeAssistant, hass_storage: dict, altre: list
) -> bool:
    """Riavvio di Home Assistant: True se l'avviso è attivo nella nuova istanza."""
    async with riavvio(hass, altre, hass.config.config_dir) as nuovo:
        await _carica_avvisi_salvati(nuovo, hass_storage)
        if altre:  # senza voci Home Assistant non avvia l'integrazione
            with patch.object(cf, "async_nome_vmc", AsyncMock(return_value=None)):
                await aggiungi_e_avvia(nuovo, [])
        await nuovo.async_block_till_done()
        avviso = ir.async_get(nuovo).async_get_issue(DOMAIN, AVVISO)
        attivo = avviso is not None and avviso.active
        for una in altre:
            await nuovo.config_entries.async_unload(una.entry_id)
        await nuovo.async_block_till_done()
    return attivo


async def test_r11_avviso_resta_se_la_cartella_resta(
    hass: HomeAssistant, hass_storage
) -> None:
    """Controllo: senza eliminare la cartella, dopo il riavvio l'avviso c'è ancora."""
    altre = await _elimina_zona_con_la_cartella_della_beta(hass, True)
    assert await _dopo_il_riavvio(hass, hass_storage, altre)


# 10.3.12 (audit 10.3.12, A5-N2): tolto il caso «unica_vmc». Senza VMC Home Assistant non
# avvia l'integrazione: l'avviso (di nuovo persistente) resta e il testo dice di premere
# «Ignora» dopo aver eliminato la cartella (test_v10312_audit2_installazione.py).
@pytest.mark.parametrize("con_altra_vmc", [True], ids=["con_altra_vmc"])
async def test_r11_avviso_si_toglie_dopo_i_due_passi(
    hass: HomeAssistant, hass_storage, con_altra_vmc: bool
) -> None:
    altre = await _elimina_zona_con_la_cartella_della_beta(hass, con_altra_vmc)
    # 1. Eliminare quella cartella.
    shutil.rmtree(cartella_package(hass.config.config_dir, "zona"))
    # 2. Riavviare Home Assistant.
    assert not await _dopo_il_riavvio(hass, hass_storage, altre), (
        "cartella eliminata e Home Assistant riavviato, ma l'avviso «package della VMC "
        "zona ancora presente» è ancora nelle Riparazioni"
    )


async def test_r11_avviso_salvato_dalla_10_3_11(hass: HomeAssistant) -> None:
    """L'avviso persistente salvato dalla 10.3.11: all'avvio si toglie se la cartella non c'è
    più o se la VMC è di nuovo nell'integrazione, resta se la cartella c'è (10.3.12, audit
    10.3.12, A5-N2: resta persistente)."""
    config_dir = hass.config.config_dir
    scrivi_package_beta(config_dir, "zona", f"{IP_BASE}1")
    ir.async_create_issue(
        hass, "altro_dominio", "package_della_beta_rimasto_zona", is_fixable=False,
        severity=ir.IssueSeverity.WARNING, translation_key="x",
    )  # di un'altra integrazione: non si tocca
    for nome in ("zona", "vecchia", "master"):
        ir.async_create_issue(
            hass,
            DOMAIN,
            f"package_della_beta_rimasto_{nome}",
            is_fixable=False,
            is_persistent=True,
            severity=ir.IssueSeverity.WARNING,
            translation_key="package_della_beta_rimasto",
            translation_placeholders={"nome": nome},
        )
    scrivi_package_beta(config_dir, "master", f"{IP_BASE}0")
    entry = voce("master")
    entry.add_to_hass(hass)
    with patch(
        "custom_components.vmc_master.async_setup_entry", AsyncMock(return_value=True)
    ):
        assert await async_setup_component(hass, DOMAIN, {})
        await hass.async_block_till_done()
    registro = ir.async_get(hass)
    zona = registro.async_get_issue(DOMAIN, "package_della_beta_rimasto_zona")
    assert zona is not None and zona.active and zona.is_persistent
    assert registro.async_get_issue(DOMAIN, "package_della_beta_rimasto_vecchia") is None
    assert registro.async_get_issue(DOMAIN, "package_della_beta_rimasto_master") is None
    assert registro.async_get_issue("altro_dominio", "package_della_beta_rimasto_zona")
