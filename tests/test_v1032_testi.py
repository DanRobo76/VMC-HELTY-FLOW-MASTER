"""10.3.2: i testi per l'utente confrontati con quello che il codice fa davvero (audit a3).

Ogni prova mette a confronto una frase della scheda nativa (e della sua sorgente, il
traduttore) e dei due README, in italiano e in inglese, con il comportamento misurato: con i
testi della 10.3.1 non passa, con quelli della 10.3.2 sì. I controlli di classe (IT = EN,
guide gemelle, frasi vecchie sparite ovunque) bloccano una copia rimasta indietro.
"""

from __future__ import annotations

import asyncio
import re
import time
from datetime import timedelta
from pathlib import Path
from unittest.mock import AsyncMock, patch

import pytest
from homeassistant.const import STATE_OFF, STATE_ON
from homeassistant.core import Context, HomeAssistant
from homeassistant.setup import async_setup_component

import custom_components.vmc_master  # noqa: F401  # prima delle fixture (vedi conftest)
from custom_components.vmc_master.nativa.tabelle import DOMANI
from tests.test_v101_voce_notifiche import (
    TIMER_RIMASTI,
    _avvia,
    rete_finta,  # noqa: F401  # la fixture automatica (VMC finta, nessuna rete)
)
from tests.test_v103_segnale_luminoso import _servizio
from tests.test_v1031_testi_ping import _Presa

RADICE = Path(__file__).resolve().parents[1]
SCHEDA = RADICE / "custom_components/vmc_master/nativa/scheda_nativa.txt"
TRADUTTORE = RADICE / "tests/nativa/scheda/traduci_scheda.py"
PACKAGE = RADICE / "custom_components/vmc_master/package/vmc_master.yaml"
README = (RADICE / "README.md", RADICE / ".github/README.md")


def _testo(percorso: Path) -> str:
    """Il file con ogni gruppo di spazi e a capo ridotto a uno spazio; del traduttore solo
    le stringhe (senza le righe di commento), con i pezzi uniti («"uno al" " secondo"»)."""
    righe = percorso.read_text(encoding="utf-8").splitlines()
    if percorso == TRADUTTORE:
        righe = [r for r in righe if not r.lstrip().startswith("#")]
    testo = " ".join(" ".join(righe).split())
    if percorso == TRADUTTORE:
        testo = testo.replace('" "', "").replace('" f"', "")
    return testo


def _voce(numero: int) -> str:
    """La voce ``numero`` del Pannello Informazioni della scheda nativa (spazi ridotti)."""
    testo = _testo(SCHEDA)
    inizio = testo.index(f"<summary><b>{numero} ")
    fine = testo.find("<summary><b>", inizio + 1)
    return testo[inizio : fine if fine > 0 else len(testo)]


def _italiano(percorso: Path) -> str:
    """La parte italiana di un README (prima del video in inglese)."""
    testo = _testo(percorso)
    return testo[: testo.index("anteprima_scene_EN.webp")]


def _inglese(percorso: Path) -> str:
    testo = _testo(percorso)
    return testo[testo.index("anteprima_scene_EN.webp") :]


# ------------------------------------------------------------- T1. Ping: gli istanti dei ping
def _presa_che_annota(risponde: bool, invii: list[float]):
    """Al posto di AsyncSocket di icmplib: annota l'istante di ogni ping; la VMC risponde
    subito o mai (la risposta si aspetta per il ``timeout`` di icmplib)."""
    from icmplib.exceptions import TimeoutExceeded
    from icmplib.models import ICMPReply

    class _PresaAsincrona:
        def __init__(self, presa) -> None:
            pass

        def __enter__(self):
            return self

        def __exit__(self, *_dati) -> None:
            pass

        def send(self, richiesta) -> None:
            richiesta._time = time.time()
            invii.append(time.monotonic())

        async def receive(self, richiesta=None, timeout=2):
            if risponde:
                return ICMPReply(
                    richiesta.destination, 4, richiesta.id, richiesta.sequence, 0, 0,
                    64, time.time(),
                )
            await asyncio.sleep(timeout)
            raise TimeoutExceeded(timeout)

    return _PresaAsincrona


async def _istanti_dei_ping(risponde: bool) -> list[float]:
    """Gli istanti (s dal primo) dei ping di un controllo vero (``raggiungibile`` con
    ``async_ping`` di icmplib), con la VMC che risponde o no."""
    from custom_components.vmc_master.nativa.letture import raggiungibile

    invii: list[float] = []
    with (
        patch("icmplib.ping.ICMPv4Socket", _Presa),
        patch("icmplib.ping.AsyncSocket", _presa_che_annota(risponde, invii)),
    ):
        await raggiungibile("192.0.2.10")
    return [round(t - invii[0], 1) for t in invii]


async def test_ping_istanti_come_li_dice_il_testo() -> None:
    """Con la risposta i ping partono a 0, 1 e 2 s, senza a 0, 2 e 4 s: «uno al secondo» non
    è vero proprio senza risposta, il caso che il testo spiega. Dagli istanti misurati: la
    pausa è lo scarto con la risposta (1 s), l'attesa della risposta lo scarto in più senza
    (1 s); le frasi della scheda e dei README sono scritte con questi numeri."""
    accesa = await _istanti_dei_ping(True)
    spenta = await _istanti_dei_ping(False)
    assert accesa == [0.0, 1.0, 2.0] and spenta == [0.0, 2.0, 4.0]
    quanti = len(accesa)
    pausa = round(accesa[1] - accesa[0])
    attesa = round(spenta[1] - spenta[0]) - pausa
    assert (quanti, attesa, pausa) == (3, 1, 1)
    scheda = _voce(1)
    assert scheda.count(
        f"Home Assistant la controlla ogni 10 secondi. Ogni controllo invia {quanti} ping uno"
        f" dopo l'altro: per ognuno aspetta la risposta al massimo {attesa} secondo, poi fa"
        f" {pausa} secondo di pausa; basta una risposta perché la VMC risulti ON-Line."
    ) == 1
    for percorso in README:
        assert _italiano(percorso).count(
            f"Ogni controllo Ping invia {quanti} ping uno dopo l'altro: per ognuno aspetta la"
            f" risposta al massimo {attesa} secondo, poi fa {pausa} secondo di pausa. Basta"
            " una risposta perché la VMC risulti ON-Line"
        ) == 1, percorso
        assert _inglese(percorso).count(
            f"Each Ping check sends {quanti} pings one after the other: for each it waits at"
            f" most {attesa} second for the reply, then pauses {pausa} second. One reply is"
            " enough for the unit to be ON-Line"
        ) == 1, percorso


def test_ping_nessun_uno_al_secondo() -> None:
    """Controllo di classe: nessun testo dice più «uno al secondo» / «one per second» (scheda,
    traduttore, README IT ed EN); le frasi «Ogni controllo Ping invia» / «Each Ping check
    sends» sono 4 (2 per README)."""
    for percorso in (SCHEDA, TRADUTTORE, *README):
        testo = _testo(percorso)
        for vecchia in ("uno al secondo", "one per second"):
            assert vecchia not in testo, (percorso.name, vecchia)
    frasi = []
    for percorso in README:
        testo = _testo(percorso)
        frasi += re.findall(r"Ogni controllo Ping invia[^.]*\.", testo)
        frasi += re.findall(r"Each Ping check sends[^.]*\.", testo)
    assert len(frasi) == 4


# --------------------- T10. finestra Timer: appena aperta, sotto Ping c'è l'apertura
@pytest.mark.parametrize("expected_lingering_timers", [True])
async def test_finestra_timer_appena_aperta(hass: HomeAssistant, freezer) -> None:
    """Voce 1 e README (10.3.1): sotto Ping e Sensori Ventilazione c'è «l'ultima lettura».
    Appena aperta la finestra «Timer Lettura Dati VMC» i loro sensori scrivono l'istante di
    fine di quel momento: la riga sotto (``last-updated``) è l'apertura; dopo la lettura
    successiva è l'ultima lettura."""
    from custom_components.vmc_master.nativa.letture import LetturaPing
    from tests.nativa.passaggio.banco import ClientFinto, aggiungi_e_avvia, voce
    from tests.test_v1031_notifica_media_player import _avanza as avanza

    ClientFinto.istanze.clear()
    with patch.object(LetturaPing, "_async_update_data", AsyncMock(return_value="ON-Line")):
        assert await async_setup_component(hass, "homeassistant", {})
        await aggiungi_e_avvia(hass, [voce("master")])
        await avanza(hass, freezer, 60, 1)
        freezer.tick(timedelta(seconds=0.4))  # fra due letture del Ping
        await _servizio(
            hass, "switch", "turn_on", "switch.vmc_master_opzione_finestra_prossime_letture"
        )
        apertura = hass.states.get("switch.vmc_master_opzione_finestra_prossime_letture")
        righe = {
            nome: hass.states.get(f"sensor.vmc_master_lettura_{nome}")
            for nome in ("ping", "ventilazione")
        }
        assert {n: s.last_updated for n, s in righe.items()} == {
            n: apertura.last_changed for n in righe
        }
        await avanza(hass, freezer, 11, 1)
        dopo = hass.states.get("sensor.vmc_master_lettura_ping")
        assert dopo.last_updated > apertura.last_changed
    voce_1 = _voce(1)
    assert voce_1.count(
        "per Ping e Sensori Ventilazione è l'ultima lettura (appena aperta la finestra,"
        " l'apertura), per le altre"
    ) == 1
    for percorso in README:
        assert _italiano(percorso).count(
            "per Ping e Sensori Ventilazione è l'ultima lettura (appena aperta la finestra,"
            " l'apertura), per le altre"
        ) == 1
        assert _inglese(percorso).count(
            "for Ping and Sensori Ventilazione it is the last read (right after the window"
            " opens, the opening), for the others"
        ) == 1


# --------------------------------------- T2. fine Fascia: schede e finestre restano aperte
def _pannelli_del_booleans_off() -> list[str]:
    """Gli interruttori dei Pannelli e delle finestre che il Booleans Off chiude solo senza
    ``mantieni_pannelli`` (il primo ramo dello script nel package), con il nome nativo."""
    pacchetto = PACKAGE.read_text(encoding="utf-8")
    inizio = pacchetto.index("# PANNELLI: CHIUSI SOLO SE NON SI CHIEDE DI MANTENERLI")
    ramo = pacchetto[inizio : pacchetto.index("# SPIE E MEMORIE: SEMPRE", inizio)]
    oggetti = re.findall(r"- input_boolean\.vmc_master_(\w+)", ramo)
    assert len(oggetti) == 19
    return [
        f"{DOMANI[f'input_boolean.{o}']}.vmc_master_{o}"
        for o in oggetti
        if f"input_boolean.{o}" in DOMANI
    ]


@TIMER_RIMASTI
async def test_fine_fascia_lascia_aperte_schede_e_finestre(hass: HomeAssistant) -> None:
    """Voce 16 (N.b.) e voce 1 (Timer) della 10.3.1: a fine Fascia «le schede aperte
    dell'interfaccia» tornano su OFF e la finestra Timer «si chiude». Il motore nativo a fine
    Fascia (Calendario Fascia 1 o 2 Off → Booleans Off con mantieni_pannelli) lascia aperti
    tutti i Pannelli e le finestre, anche la Finestra Segnale Luminoso; il Booleans Off
    senza mantieni_pannelli (Panic Button, Profilo Inizializzazione) li chiude."""
    assert await async_setup_component(hass, "homeassistant", {})
    (vmc,) = await _avvia(hass)
    pannelli = [
        *(p for p in _pannelli_del_booleans_off() if hass.states.get(p) is not None),
        "switch.vmc_master_opzione_finestra_segnale_luminoso",
    ]
    assert len(pannelli) == 19
    rimasti, chiusi = [], []
    # aprendo uno si chiudono le finestre esclusive: uno per volta
    for pannello in pannelli:
        await _servizio(hass, "switch", "turn_on", pannello)
        assert hass.states.get(pannello).state == STATE_ON, pannello
        await vmc.c.interni.chiama(
            "vmc_master_calendario_fascia_1_o_2_off", {}, {}, Context()
        )
        await hass.async_block_till_done()
        rimasti.append(hass.states.get(pannello).state == STATE_ON)
        await vmc.c.interni.chiama("vmc_master_azzera_booleans", {}, {}, Context())
        await hass.async_block_till_done()
        chiusi.append(hass.states.get(pannello).state == STATE_OFF)
    assert all(rimasti) and all(chiusi)
    voce_16, voce_1 = _voce(16), _voce(1)
    assert "le spie (e le schede aperte dell'interfaccia) vengono riportate su OFF" not in (
        voce_16
    )
    assert voce_16.count(
        "Alla fine di ogni Fascia del Calendario le spie vengono riportate su OFF, mentre le"
        " schede e le finestre aperte dell'interfaccia, gli interruttori VMC ON/OFF, le"
        " impostazioni Audio e quelle del Segnale Luminoso restano invariati."
    ) == 1
    assert "alla fine di ogni Fascia del Calendario" not in voce_1
    assert voce_1.count(
        "aprendola si chiudono le altre e si chiude con la scheda «Sensori - Selezionati»."
        " Gli intervalli sono fissati dall'integrazione"
    ) == 1
