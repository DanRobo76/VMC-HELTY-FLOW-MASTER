"""10.3.7: il rilancio «Save Selected … Entity» resta senza avvisi solo per la finestra Opzioni.

Dalla 10.3.2 (C6) i 7 elenchi delle entità aggiornati aprendo la finestra Opzioni non avvisano
neanche quando l'elenco cambia: il trigger «Save Selected … Entity» rilancia lo script e il
rilancio resta senza avvisi se l'elenco l'ha cambiato la corsa partita aprendo la finestra.
Fino alla 10.3.6 lo riconosceva confrontando il genitore del contesto del cambio con il
contesto ATTUALE dell'interruttore della finestra, e sbagliava in due casi:

- N1, avviso perso: il Profilo Inizializzazione riapre la finestra Opzioni e 10 s dopo accende
  Invio Notifica NELLO STESSO CONTESTO. Se in quei 10 s arriva in Home Assistant un apparecchio
  nuovo, l'elenco lo cambia la corsa di Invio Notifica, il rilancio viene preso per «della
  finestra Opzioni» e la notifica «Aggiornare Manualmente l'Entità…» non compare (una VMC nuova
  fa il Profilo Inizializzazione da sola, proprio quando Invio Notifica si accende);
- P1, avviso di troppo: con l'Automazione VMC Master occupata (modo queued) la finestra si apre
  e, prima che tocchi al rilancio, si apre un'altra finestra (che chiude Opzioni) o Opzioni si
  chiude e si riapre: il contesto della finestra non è più quello dell'apertura e il rilancio
  avvisa, anche se l'elenco l'ha cambiato la finestra Opzioni.

Ora la corsa partita aprendo la finestra Opzioni scrive il suo contesto fra le ultime 9
aperture (``input_text.vmc_master_ultime_aperture_finestra_opzioni``, nuovo aiutante; nella
VMC nativa un valore interno del motore) prima di lanciare gli script, e il rilancio resta
senza avvisi solo se il contesto del cambio è uno di quelli.

N2 (testi): le voci 23 e 15 (7° Profilo) della scheda nativa promettevano la notifica della
lampadina del Segnale Luminoso senza dire che serve la VMC ON-Line (con la VMC OFF-Line arriva
al ritorno ON-Line, segnale._controlla_notifica).

VMC nativa vera (motore tradotto dal package) e package YAML con Home Assistant vero. Sulla
10.3.6 falliscono le prove N1 e P1 (nativa e package), le due prove della classe nel package e
quella dei testi; i controlli passano anche lì.
"""

from __future__ import annotations

import asyncio
from datetime import timedelta
from pathlib import Path
from typing import Any
from unittest.mock import patch

import pytest
import yaml
from freezegun.api import FrozenDateTimeFactory
from homeassistant.components import persistent_notification as pn
from homeassistant.core import HomeAssistant, ServiceCall
from homeassistant.util.yaml.loader import parse_yaml

from custom_components.vmc_master.nativa.motore.memoria_interna import INTERNI
from tests.nativa.passaggio.banco import carica_package
from tests.test_v1031_notifica_media_player import (  # noqa: F401  (ping: fixture)
    _avanza,
    _lascia_girare,
    _togli_tutte,
    ping,
)
from tests.test_v1032_notifiche import (
    ELENCHI,
    PKG,
    _aggiungi,
    _automazione,
    _Caricatore,
    _nativa,
    _notifiche,
    _opzioni_di,
    _package,
    _rami,
)
from tests.test_v1032_testi import _voce
from tests.test_v10314_ripetizione_cadenza import registra_comando

ULTIME = "input_text.vmc_master_ultime_aperture_finestra_opzioni"
NID = {elenco: nid for elenco, (_s, nid, _n, _a) in ELENCHI.items()}
MEDIA_PLAYER = NID["media_player"]
# i 6 elenchi che avvisano con Invio Notifica (il Media Player con Invio Notifica Audio)
SEI = [nid for elenco, nid in NID.items() if elenco != "media_player"]


class _Nativa:
    """VMC nativa: interruttori, scelte e Profili come entità dell'integrazione."""

    dominio = "switch"
    scelta = "select.vmc_master_{}"

    def __init__(self, hass: HomeAssistant, freezer: FrozenDateTimeFactory) -> None:
        self.hass, self.freezer = hass, freezer

    def entita(self, oggetto: str) -> str:
        return f"{self.dominio}.vmc_master_{oggetto}"

    async def prepara(self) -> None:
        """Avviata, ON-Line, Invio Notifica e Invio Notifica Audio accesi, notifiche tolte."""
        await _nativa(self.hass, self.freezer)

    async def interruttore(self, oggetto: str, servizio: str) -> None:
        await self.hass.services.async_call(
            self.dominio, servizio, {"entity_id": self.entita(oggetto)}, blocking=True
        )
        await _lascia_girare()

    def stato(self, oggetto: str) -> str:
        return self.hass.states.get(self.entita(oggetto)).state

    async def profilo_inizializzazione(self) -> None:
        await self.hass.services.async_call(
            "button", "press", {"entity_id": "button.vmc_master_profilo_inizializzazione"}
        )
        await _lascia_girare()


class _Package(_Nativa):
    """Package YAML: aiutanti, script e Automazione VMC Master con Home Assistant vero."""

    dominio = "input_boolean"
    scelta = "input_select.vmc_master_{}"

    async def prepara(self) -> None:
        """Come ``_package`` della 10.3.2, con i comandi di shell del package come servizi
        finti (il Profilo Inizializzazione comanda la velocità): la VMC finta esegue i
        comandi di velocità e la lettura li conferma."""
        hass = self.hass

        async def comando(chiamata: ServiceCall) -> None:
            nome = chiamata.service
            if nome.startswith("vmc_master_velocita_") and nome[-1].isdigit():
                hass.states.async_set("sensor.vmc_master_status_ventola", f"VMGO,0000{nome[-1]}")

        async def carica(hass_: HomeAssistant, cartelle: list[Path]) -> Any:
            config = await carica_package(hass_, cartelle)
            for file in sorted(f for cartella in cartelle for f in cartella.glob("*.yaml")):
                for nome in parse_yaml(file.read_text(encoding="utf-8")).get("shell_command") or {}:
                    registra_comando(hass, nome, comando)  # 10.3.14 (C2-N5): risponde come lo shell_command
            return config

        with patch("tests.test_v1032_notifiche.carica_package", carica):
            await _package(hass, self.freezer)

    async def profilo_inizializzazione(self) -> None:
        await self.hass.services.async_call(
            "script", "turn_on", {"entity_id": "script.vmc_master_profilo_inizializzazione"}
        )
        await _lascia_girare()


BANCHI = {"nativa": _Nativa, "package": _Package}


def _arrivano_tutti(hass: HomeAssistant) -> None:
    """Un apparecchio nuovo per ognuno dei 7 elenchi (termometro, igrometro, sensore di CO₂,
    cellulare con l'app, media player)."""
    for elenco in ELENCHI:
        _aggiungi(hass, elenco)


# --- N1: Invio Notifica acceso dal Profilo Inizializzazione ---------------------------------


async def _profilo_inizializzazione(banco: _Nativa, *, arrivano: bool) -> None:
    """Invio Notifica spento (come in una VMC nuova), Profilo Inizializzazione; 3 s dopo che
    il Profilo ha riaperto la finestra Opzioni (con ``arrivano``) un apparecchio nuovo per
    ognuno dei 7 elenchi; il Profilo accende Invio Notifica 10 s dopo la finestra."""
    hass, freezer = banco.hass, banco.freezer
    await banco.prepara()
    await banco.interruttore("notifica_status_vmc", "turn_off")
    await _avanza(hass, freezer, 12, 1)
    _togli_tutte(hass)
    await banco.profilo_inizializzazione()
    aperta = None
    for secondo in range(60):
        if aperta is None and banco.stato("opzioni_offset_sensori") == "on":
            aperta = secondo
        if arrivano and aperta is not None and secondo == aperta + 3:
            assert banco.stato("notifica_status_vmc") == "off"  # non ancora acceso
            _arrivano_tutti(hass)
        await _avanza(hass, freezer, 1, 1)
    assert aperta is not None
    assert banco.stato("notifica_status_vmc") == "on"
    assert banco.stato("notifica_audio") == "on"


@pytest.mark.parametrize("expected_lingering_timers", [True])
@pytest.mark.parametrize("variante", list(BANCHI))
async def test_apparecchi_nuovi_durante_il_profilo_inizializzazione_avvisano(
    hass: HomeAssistant, freezer: FrozenDateTimeFactory, ping, variante: str
) -> None:
    """N1: gli apparecchi nuovi arrivano fra la finestra riaperta dal Profilo e Invio Notifica
    acceso dal Profilo: l'elenco lo cambia la corsa di Invio Notifica, non quella della
    finestra, e le 7 notifiche «Aggiornare Manualmente l'Entità…» compaiono (10.3.6: nessuna)."""
    banco = BANCHI[variante](hass, freezer)
    await _profilo_inizializzazione(banco, arrivano=True)
    for elenco, (scelta, _nid, nuova, _attributi) in ELENCHI.items():
        if elenco != "notifica_dispositivo":
            assert nuova in _opzioni_di(hass, banco.scelta.format(scelta)), elenco
    mancano = [nid for nid in NID.values() if nid not in _notifiche(hass)]
    assert not mancano, f"{len(mancano)} notifiche su 7 mancano: {mancano}"


@pytest.mark.parametrize("expected_lingering_timers", [True])
@pytest.mark.parametrize("variante", list(BANCHI))
async def test_controllo_profilo_inizializzazione_senza_apparecchi_nuovi(
    hass: HomeAssistant, freezer: FrozenDateTimeFactory, ping, variante: str
) -> None:
    """Controllo: lo stesso Profilo senza apparecchi nuovi: avvisano gli elenchi che non
    cambiano (temperature: c'è sempre il sensore della VMC; cellulare e Media Player:
    «Nessun …»), anche sulla 10.3.6."""
    banco = BANCHI[variante](hass, freezer)
    await _profilo_inizializzazione(banco, arrivano=False)
    for elenco in ("temperatura_esterna", "temperatura_interna", "notifica_dispositivo", "media_player"):
        assert NID[elenco] in _notifiche(hass), elenco


@pytest.mark.parametrize("expected_lingering_timers", [True])
@pytest.mark.parametrize("variante", list(BANCHI))
async def test_controllo_finestra_opzioni_poi_invio_notifica_audio(
    hass: HomeAssistant, freezer: FrozenDateTimeFactory, ping, variante: str
) -> None:
    """Controllo: con Invio Notifica Audio spento e un media player nuovo, la finestra Opzioni
    aggiorna l'elenco senza avvisi; accendendo poi Invio Notifica Audio la notifica compare."""
    banco = BANCHI[variante](hass, freezer)
    await banco.prepara()
    await banco.interruttore("notifica_audio", "turn_off")
    await _avanza(hass, freezer, 12, 1)
    _togli_tutte(hass)
    _aggiungi(hass, "media_player")
    await _lascia_girare()
    await banco.interruttore("opzioni_offset_sensori", "turn_on")
    await _avanza(hass, freezer, 20, 1)
    scelta, _nid, nuova, _attributi = ELENCHI["media_player"]
    assert nuova in _opzioni_di(hass, banco.scelta.format(scelta))
    assert MEDIA_PLAYER not in _notifiche(hass)
    await banco.interruttore("notifica_audio", "turn_on")
    await _avanza(hass, freezer, 20, 1)
    assert MEDIA_PLAYER in _notifiche(hass)


# --- P1: finestra Opzioni con l'Automazione VMC Master occupata ------------------------------


def _ferma_la_coda(hass: HomeAssistant, nid: str) -> tuple[asyncio.Event, list[str]]:
    """``persistent_notification.dismiss`` che, per la notifica ``nid``, aspetta l'evento
    restituito: la corsa che la toglie resta ferma e le corse seguenti dell'Automazione VMC
    Master (o del motore, stesso modo queued) restano in coda."""
    via = asyncio.Event()
    fermi: list[str] = []

    async def dismiss(chiamata: ServiceCall) -> None:
        avviso = chiamata.data["notification_id"]
        if avviso == nid and not via.is_set():
            fermi.append(avviso)
            await via.wait()
        pn.async_dismiss(hass, avviso)

    hass.services.async_register("persistent_notification", "dismiss", dismiss)
    return via, fermi


async def _coda_occupata(banco: _Nativa, invio: str, nid: str) -> asyncio.Event:
    """Apparecchi nuovi per i 7 elenchi; spegnendo ``invio`` la corsa che toglie la notifica
    ``nid`` resta ferma (``_ferma_la_coda``)."""
    hass, freezer = banco.hass, banco.freezer
    await banco.prepara()
    await _avanza(hass, freezer, 10, 1)
    _togli_tutte(hass)
    _arrivano_tutti(hass)
    await _lascia_girare()
    via, fermi = _ferma_la_coda(hass, nid)
    await banco.interruttore(invio, "turn_off")
    assert fermi == [nid], "la coda non è occupata"
    return via


async def _finestra_mentre_la_coda_e_occupata(banco: _Nativa, modo: str) -> None:
    """La finestra Opzioni si apre mentre la coda è occupata; poi, sempre in coda, si apre la
    finestra Avvisi (che chiude le finestre aperte prima) o Opzioni si chiude e si riapre."""
    await banco.interruttore("opzioni_offset_sensori", "turn_on")
    if modo == "altra_finestra":
        # un istante dopo: la corsa della finestra Avvisi chiude Opzioni, aperta prima
        banco.freezer.tick(timedelta(seconds=1))
        await banco.interruttore("opzioni_avvisi", "turn_on")
    else:
        await banco.interruttore("opzioni_offset_sensori", "turn_off")
        await banco.interruttore("opzioni_offset_sensori", "turn_on")


MODI = ["altra_finestra", "riaperta"]


@pytest.mark.parametrize("expected_lingering_timers", [True])
@pytest.mark.parametrize("modo", MODI)
@pytest.mark.parametrize("variante", list(BANCHI))
async def test_finestra_opzioni_con_la_coda_occupata_resta_senza_avvisi(
    hass: HomeAssistant, freezer: FrozenDateTimeFactory, ping, variante: str, modo: str
) -> None:
    """P1, 6 elenchi: la coda resta ferma spegnendo Invio Notifica Audio (Invio Notifica
    acceso); gli elenchi li cambia la finestra Opzioni e nessuna notifica «Aggiornare
    Manualmente l'Entità…» compare (10.3.6: compaiono tutte e 6)."""
    banco = BANCHI[variante](hass, freezer)
    via = await _coda_occupata(banco, "notifica_audio", MEDIA_PLAYER)
    await _finestra_mentre_la_coda_e_occupata(banco, modo)
    via.set()
    await _avanza(hass, freezer, 30, 1)
    scelta, _nid, nuova, _attributi = ELENCHI["temperatura_esterna"]
    assert nuova in _opzioni_di(hass, banco.scelta.format(scelta))
    comparse = [nid for nid in SEI if nid in _notifiche(hass)]
    assert not comparse, comparse


@pytest.mark.parametrize("expected_lingering_timers", [True])
@pytest.mark.parametrize("modo", MODI)
@pytest.mark.parametrize("variante", list(BANCHI))
async def test_finestra_opzioni_con_la_coda_occupata_media_player_senza_avvisi(
    hass: HomeAssistant, freezer: FrozenDateTimeFactory, ping, variante: str, modo: str
) -> None:
    """P1, Media Player: la coda resta ferma spegnendo Invio Notifica (Invio Notifica Audio
    acceso); l'elenco lo cambia la finestra Opzioni e la notifica del Media Player non
    compare (10.3.6: compare)."""
    banco = BANCHI[variante](hass, freezer)
    via = await _coda_occupata(banco, "notifica_status_vmc", NID["temperatura_esterna"])
    await _finestra_mentre_la_coda_e_occupata(banco, modo)
    via.set()
    await _avanza(hass, freezer, 30, 1)
    scelta, _nid, nuova, _attributi = ELENCHI["media_player"]
    assert nuova in _opzioni_di(hass, banco.scelta.format(scelta))
    assert MEDIA_PLAYER not in _notifiche(hass)


@pytest.mark.parametrize("expected_lingering_timers", [True])
@pytest.mark.parametrize("variante", list(BANCHI))
async def test_controllo_coda_occupata_senza_la_finestra_avvisa(
    hass: HomeAssistant, freezer: FrozenDateTimeFactory, ping, variante: str
) -> None:
    """Controllo (stesso banco di P1): con la coda ferma Invio Notifica si spegne e si riaccende
    (in coda); l'elenco lo cambia la corsa di Invio Notifica e le 6 notifiche compaiono."""
    banco = BANCHI[variante](hass, freezer)
    via = await _coda_occupata(banco, "notifica_audio", MEDIA_PLAYER)
    await banco.interruttore("notifica_status_vmc", "turn_off")
    await banco.interruttore("notifica_status_vmc", "turn_on")
    via.set()
    await _avanza(hass, freezer, 30, 1)
    mancano = [nid for nid in SEI if nid not in _notifiche(hass)]
    assert not mancano, mancano


# --- la classe nel package --------------------------------------------------------------------


def _bersagli(passo: dict[str, Any]) -> list[str]:
    bersaglio = (passo.get("target") or {}).get("entity_id") or (passo.get("data") or {}).get("entity_id") or []
    return [bersaglio] if isinstance(bersaglio, str) else list(bersaglio)


def _passi(nodo: Any) -> list[dict[str, Any]]:
    """Tutte le azioni (dizionari con «action») dentro ``nodo``, in ordine."""
    if isinstance(nodo, dict):
        return ([nodo] if "action" in nodo else []) + [p for v in nodo.values() for p in _passi(v)]
    if isinstance(nodo, list):
        return [p for v in nodo for p in _passi(v)]
    return []


def test_solo_la_finestra_opzioni_scrive_le_ultime_aperture_prima_degli_script() -> None:
    """L'aiutante delle ultime aperture lo scrive una sola azione, nel ramo della finestra
    Opzioni accesa, prima del lancio degli script con ``senza_avvisi: true`` (il contesto
    della corsa davanti, al massimo 9: 9 id di 26 caratteri e 8 spazi stanno nei 255 caratteri
    dell'aiutante); i 7 rilanci «Save Selected … Entity» lo leggono, nessun rilancio usa più il
    genitore del contesto."""
    automazione = _automazione()
    scritture = [
        (ramo, passo)
        for ramo in _rami(automazione)
        for passo in _passi(ramo["sequence"])
        if ULTIME in _bersagli(passo)
    ]
    assert len(scritture) == 1
    ramo, scrittura = scritture[0]
    assert scrittura["action"] == "input_text.set_value"
    valore = " ".join(scrittura["data"]["value"].split())
    assert valore == (
        "{{ ([context.id] + states('input_text.vmc_master_ultime_aperture_finestra_opzioni')"
        ".split())[:9] | join(' ') }}"
    )
    passi = _passi(ramo["sequence"])
    lancio = next(
        i
        for i, p in enumerate(passi)
        if p["action"] == "script.turn_on" and (p.get("data") or {}).get("variables") == {"senza_avvisi": True}
    )
    assert passi.index(scrittura) < lancio
    assert ramo["conditions"][0].get("id") is not None
    testo = (PKG / "vmc_master_automazione.txt").read_text(encoding="utf-8")
    assert testo.count(f"trigger.to_state.context.id in states('{ULTIME}').split() }}}}") == 7
    assert "context.parent_id" not in testo
    assert 9 * 26 + 8 <= 255


def test_l_aiutante_delle_ultime_aperture() -> None:
    """Definizione (vuoto all'avvio, 255 caratteri), fuori dalla cronologia e nello script
    Pulisci cronologia come gli altri aiutanti interni; nella VMC nativa un valore interno
    del motore."""
    testo = (PKG / "vmc_master.yaml").read_bytes().decode("utf-8")
    pacchetto = yaml.load(testo, Loader=_Caricatore)
    assert pacchetto["input_text"]["vmc_master_ultime_aperture_finestra_opzioni"] == {
        "name": "Ultime Aperture della Finestra Opzioni",
        "initial": "",
        "max": 255,
        "icon": "mdi:history",
    }
    assert ULTIME in pacchetto["recorder"]["exclude"]["entities"]
    assert testo.count(f"- {ULTIME}\r\n") == 2  # cronologia esclusa e script Pulisci cronologia
    assert "input_text.ultime_aperture_finestra_opzioni" in INTERNI


# --- N2: testi della notifica della lampadina -------------------------------------------------

LAMPADINA = "vmc_master_aggiorna_entita_lampadina_segnale_luminoso"
INVIO_SEGNALE = "switch.vmc_master_segnale_luminoso"
STATUS = "sensor.vmc_master_status_ip_interfaccia"


@pytest.mark.parametrize("expected_lingering_timers", [True])
async def test_la_notifica_della_lampadina_solo_con_la_vmc_on_line(
    hass: HomeAssistant, freezer: FrozenDateTimeFactory, ping
) -> None:
    """Voci 23 e 15 (7° Profilo): la notifica della lampadina dice «con la VMC ON-Line» come
    fa il codice: con la VMC OFF-Line, Invio Segnale Luminoso acceso e nessuna lampadina non
    compare; compare al ritorno ON-Line."""
    banco = _Nativa(hass, freezer)
    await banco.prepara()
    assert hass.states.get(INVIO_SEGNALE).state == "off"
    ping.return_value = "OFF-Line"
    await _avanza(hass, freezer, 30, 5)
    assert hass.states.get(STATUS).state == "OFF-Line"
    _togli_tutte(hass)
    await hass.services.async_call("switch", "turn_on", {"entity_id": INVIO_SEGNALE}, blocking=True)
    await _avanza(hass, freezer, 20, 1)
    assert LAMPADINA not in _notifiche(hass)
    ping.return_value = "ON-Line"
    await _avanza(hass, freezer, 20, 5)
    assert hass.states.get(STATUS).state == "ON-Line"
    assert LAMPADINA in _notifiche(hass)
    voce_23 = " ".join(_voce(23).split())
    assert (
        "Con [Invio Segnale Luminoso] su ON, la VMC ON-Line e nessuna lampadina scelta compare una"
        " sola notifica, che sparisce scegliendo la lampadina o spegnendo [Invio Segnale Luminoso]."
    ) in voce_23
    voce_15 = " ".join(_voce(15).split())
    assert (
        "Non cambia la lampadina scelta. Se la lampadina manca e l'Invio era spento, con la VMC"
        " ON-Line una notifica chiede di sceglierla."
    ) in voce_15
