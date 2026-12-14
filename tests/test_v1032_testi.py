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
from typing import Any
from unittest.mock import AsyncMock, patch

import pytest
from homeassistant.components import persistent_notification
from homeassistant.components.persistent_notification.helpers import (
    _async_get_or_create_notifications,
)
from homeassistant.const import STATE_OFF, STATE_ON
from homeassistant.core import Context, HomeAssistant
from homeassistant.setup import async_setup_component

import custom_components.vmc_master  # noqa: F401  # prima delle fixture (vedi conftest)
from custom_components.vmc_master.nativa import letture
from custom_components.vmc_master.nativa import segnale as modulo
from custom_components.vmc_master.nativa.tabelle import DOMANI
from tests.nativa.scheda.traduci_scheda import QUANDO_SEGNALE, _breve
from tests.test_v101_voce_notifiche import (
    TIMER_RIMASTI,
    _avvia,
    rete_finta,  # noqa: F401  # la fixture automatica (VMC finta, nessuna rete)
)
from tests.test_v103_segnale_luminoso import (  # noqa: F401  (banco è una fixture)
    FINE,
    FINESTRA,
    IN_CORSO,
    INIZIO,
    INVIO,
    IP,
    LAMPADINA,
    LUMINOSITA,
    NOME_STATUS,
    NOTIFICA,
    SALOTTO,
    STATI,
    _avanza,
    _lampadina,
    _ora,
    _scegli,
    _servizi_luce,
    _servizio,
    _vmc,
    banco,
)
from tests.test_v1031_segnale_correzioni import _della, _due_vmc_sul_salotto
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
# il Ping vero: tests/conftest.py (senza_rete) sostituisce _async_update_data durante le prove
PING_VERO = letture.LetturaPing.__dict__["_async_update_data"]


@pytest.mark.parametrize("expected_lingering_timers", [True])
async def test_finestra_timer_appena_aperta(hass: HomeAssistant, freezer) -> None:
    """Voce 1 e README (10.3.1): sotto Ping e Sensori Ventilazione c'è «l'ultima lettura».
    Appena aperta la finestra «Timer Lettura Dati VMC» i loro sensori scrivono l'istante di
    fine di quel momento: la riga sotto (``last-updated``) è l'apertura; dopo la lettura
    successiva è l'ultima lettura. 10.3.7 (audit a4, T10): il Ping passa dal codice vero
    (``_async_update_data``, ``con_sentinella`` e ``Sentinella``), finta solo la rete
    (``_ping_icmp``)."""
    from tests.nativa.passaggio.banco import ClientFinto, aggiungi_e_avvia, voce
    from tests.test_v1031_notifica_media_player import _avanza as avanza

    ClientFinto.istanze.clear()
    chiamate: list[str] = []

    async def ping_icmp(host: str) -> bool:
        chiamate.append(host)
        return True

    with (
        patch.object(letture, "_ping_icmp", ping_icmp),
        patch.object(letture.LetturaPing, "_async_update_data", PING_VERO),
    ):
        assert await async_setup_component(hass, "homeassistant", {})
        await aggiungi_e_avvia(hass, [voce("master")])
        await avanza(hass, freezer, 60, 1)
        assert chiamate, "il Ping non è passato dal codice vero"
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
        prima = len(chiamate)
        await avanza(hass, freezer, 11, 1)
        assert len(chiamate) > prima
        assert hass.states.get("sensor.vmc_master_status_ip").state == "ON-Line"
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


# ------------------------------- T8. notifica della lampadina: solo con Invio acceso
async def test_notifica_lampadina_solo_con_invio(hass: HomeAssistant, banco) -> None:
    """Voce 23 (10.3.1): «Senza una lampadina scelta compare una sola notifica, che sparisce
    appena la si sceglie.» Con Invio spento e nessuna lampadina la notifica non compare (VMC
    ON-Line, di nuovo ON-Line, Agg. Sensori); compare accendendo Invio e sparisce scegliendo
    la lampadina o spegnendo Invio."""
    notifiche = _async_get_or_create_notifications(hass)
    hass.states.async_set(NOME_STATUS, "Nome")
    hass.states.async_set(IP, "OFF-Line")
    _lampadina(hass)
    segnale = await banco()
    hass.states.async_set(IP, "ON-Line")
    await hass.async_block_till_done()
    segnale._agg_sensori({})
    await hass.async_block_till_done()
    assert hass.states.get(INVIO).state == STATE_OFF and NOTIFICA not in notifiche
    await _servizio(hass, "switch", "turn_on", INVIO)
    assert list(notifiche).count(NOTIFICA) == 1
    await _scegli(hass, LAMPADINA, SALOTTO)
    assert NOTIFICA not in notifiche
    segnale._ferma_ritmo()
    await _scegli(hass, LAMPADINA, modulo.AGGIORNA_ELENCO)
    await _servizio(hass, "switch", "turn_off", INVIO)
    await _servizio(hass, "switch", "turn_on", INVIO)
    assert NOTIFICA in notifiche
    await _servizio(hass, "switch", "turn_off", INVIO)
    assert NOTIFICA not in notifiche
    voce = _voce(23)
    assert "Senza una lampadina scelta compare una sola notifica" not in voce
    assert voce.count(
        "Con [Invio Segnale Luminoso] su ON, la VMC ON-Line e nessuna lampadina scelta"
        " compare una sola notifica, che sparisce scegliendo la lampadina o spegnendo [Invio"
        " Segnale Luminoso]."
    ) == 1


# ------------------------------ T9. 7° Profilo: la notifica solo se Invio era spento
async def test_profilo_notifica_solo_se_invio_era_spento(hass: HomeAssistant, banco) -> None:
    """Voce 15 (10.3.1), 7° Profilo: «se manca, una sola notifica chiede di sceglierla».
    Senza lampadina il Profilo fa comparire la notifica solo se Invio era spento: con Invio
    già acceso (notifica tolta a mano) non la rimette."""
    notifiche = _async_get_or_create_notifications(hass)
    hass.states.async_set(NOME_STATUS, "Nome")
    hass.states.async_set(IP, "ON-Line")
    segnale = await banco()
    assert hass.states.get(INVIO).state == STATE_OFF
    segnale.profilo()
    await hass.async_block_till_done()
    assert NOTIFICA in notifiche and hass.states.get(INVIO).state == STATE_ON
    persistent_notification.async_dismiss(hass, NOTIFICA)
    segnale.profilo()
    await hass.async_block_till_done()
    assert NOTIFICA not in notifiche
    voce = _voce(15)
    assert "se manca, una sola notifica chiede di sceglierla" not in voce
    assert voce.count(
        "Non cambia la lampadina scelta. Se la lampadina manca e l'Invio era spento, con la"
        " VMC ON-Line una notifica chiede di sceglierla."
    ) == 1


# ------------------------------------------ T5. Invio su OFF: si spegne solo se segnala
async def test_invio_off_spegne_solo_la_lampadina_del_segnale(
    hass: HomeAssistant, banco, freezer
) -> None:
    """README e voce 23 (10.3.1): spegnendo Invio Segnale Luminoso «la lampadina si spegne».
    Fuori dalla fascia oraria (lampadina accesa dall'utente) nessuna chiamata: resta accesa;
    nella fascia, mentre mostra il segnale, si spegne."""
    freezer.move_to(_ora(22))  # fuori dalla fascia 08:00-21:00 di partenza
    chiamate = _servizi_luce(hass)
    _lampadina(hass)
    _vmc(hass, "bianco")
    segnale = await banco()
    await _scegli(hass, LAMPADINA, SALOTTO)
    await _servizio(hass, "switch", "turn_on", INVIO)
    await _servizio(hass, "switch", "turn_off", INVIO)
    await _avanza(hass, freezer, 1)
    assert chiamate == [] and hass.states.get(SALOTTO).state == STATE_ON
    freezer.move_to(_ora(10))
    await _servizio(hass, "switch", "turn_on", INVIO)
    await _avanza(hass, freezer, 1)
    assert hass.states.get(IN_CORSO).state == "Verde fisso"
    await _servizio(hass, "switch", "turn_off", INVIO)
    assert chiamate[-1].service == "turn_off" and hass.states.get(SALOTTO).state == STATE_OFF
    segnale._ferma_ritmo()
    voce = _voce(23)
    assert "su OFF (anche dal Panic Button) si spegne." not in voce
    assert voce.count(
        "Con [Invio Segnale Luminoso] su OFF (anche dal Panic Button) la lampadina si spegne"
        " se in quel momento mostra il segnale o la Prova (se non risponde, appena torna; con"
        " un gruppo ogni sua lampadina); altrimenti resta com'è."  # 10.3.7
    ) == 1
    # 10.3.12 (audit della 10.3.12, A3-N5): il Panic Button spegne la lampadina anche se
    # mostra la Prova, la voce delle Spie lo dice
    assert _voce(16).count(
        "[Invio Segnale Luminoso] (dalla 10.3.1 anche la sua lampadina, se mostra il segnale o"
        " la Prova)"
    ) == 1
    for percorso in README:
        it, en = _italiano(percorso), _inglese(percorso)
        assert "Spegnendo **Invio Segnale Luminoso** la lampadina si spegne" not in it
        assert "spegnendo **Invio Segnale Luminoso** si spegne" not in it
        assert "Turning off **Invio Segnale Luminoso** turns the bulb off" not in en
        assert "turning off **Invio Segnale Luminoso** turns it off" not in en
        assert it.count(  # 10.3.11 (N1): anche durante la Prova
            "Spegnendo **Invio Segnale Luminoso** mentre la lampadina mostra il segnale o la"
            " Prova, la lampadina si spegne."
        ) == 1
        assert it.count(  # 10.3.13 (audit della 10.3.12 pubblicata, B3-N5): e la Prova
            "spegnendo **Invio Segnale Luminoso** mentre mostra il segnale o la Prova si spegne"
        ) == 1
        assert en.count(  # 10.3.11 (N1): also during the test
            "Turning off **Invio Segnale Luminoso** while the bulb shows the signal or the test"
            " turns the bulb off."
        ) == 1
        assert en.count(  # 10.3.13 (B3-N5): and the test
            "turning off **Invio Segnale Luminoso** while it shows the signal or the test turns"
            " it off"
        ) == 1


# ------------------------------------------- T3. Prova: 8 segnali, 3 s ciascuno, 24 s
async def test_prova_otto_segnali(hass: HomeAssistant, banco, freezer) -> None:
    """Voce 23 e conferma del pulsante (10.3.1): «tutti i colori, 3 s ciascuno» / «i colori
    del Segnale Luminoso (3 s ciascuno)». La Prova mostra le 8 situazioni della tabella
    (colore e ritmo, con 5 colori diversi) per 3 s ciascuna: 24 s."""
    freezer.move_to(_ora(10))
    _servizi_luce(hass)
    _lampadina(hass)
    _vmc(hass, "bianco")
    segnale = await banco()
    await _scegli(hass, LAMPADINA, SALOTTO)
    mostrate: list[Any] = []
    pause: list[float] = []
    originale = segnale._mostra

    def annota(lampadina, situazione):
        mostrate.append(situazione)
        return originale(lampadina, situazione)

    async def pausa(secondi):
        pause.append(secondi)

    with (
        patch.object(segnale, "_mostra", annota),
        patch.object(modulo.asyncio, "sleep", pausa),
    ):
        segnale.prova()
        await hass.async_block_till_done(wait_background_tasks=True)
    segnale._ferma_ritmo()
    # le pause della Prova (le altre sono di 0 s)
    pause = [p for p in pause if p]
    quante, secondi = len(mostrate), sum(pause)
    assert [s.nome for s in mostrate] == [s.nome for s in modulo.SITUAZIONI.values()]
    assert (quante, pause, secondi, len({s.colore for s in mostrate})) == (8, [3] * 8, 24, 5)
    assert len(modulo.SITUAZIONI) * modulo.PROVA_SECONDI == secondi
    voce, scheda = _voce(23), _testo(SCHEDA)
    assert "tutti i colori" not in voce and "i colori del Segnale Luminoso" not in scheda
    assert voce.count(
        f"[Prova Segnale Luminoso] mostra in fila gli {quante} segnali della tabella, 3 s"
        f" ciascuno ({secondi} s in tutto); intanto [Segnale Luminoso in Corso] scrive il segnale"
        " del momento, per esempio «Prova in corso · Verde fisso»."  # 10.3.7
    ) == 1
    assert scheda.count(
        f'text: "Vuoi Procedere? La lampadina mostra in fila gli {quante} segnali del Segnale'
        f" Luminoso (3 s ciascuno, {secondi} s in tutto) e poi torna com'era.\""
    ) == 1
    # la tabella ha una riga per segnale
    assert len(re.findall(r"<tr><td[^>]*>[^<]+</td><td[^>]*>[^<]+</td></tr>", voce)) == quante


# ------------------------------------- T4. voce 23: i passi dei README, Invio per ultimo
def _passi_voce_23() -> list[str]:
    """I passi numerati di «Come si imposta» della voce 23, nel loro ordine."""
    voce = _voce(23)
    imposta = voce[voce.index("<b>Come si imposta.</b>") : voce.index("<b>Note.</b>")]
    passi = [p for p in imposta.split("<br>") if re.match(r"\d+\. ", p)]
    assert [int(p.split(".", 1)[0]) for p in passi] == list(range(1, len(passi) + 1))
    return [p.split(". ", 1)[1] for p in passi]


def _passi_readme(testo: str, inizio: str) -> list[str]:
    """I passi numerati della Configurazione del Segnale Luminoso di un README."""
    blocco = testo[testo.index(inizio) :]
    blocco = blocco[: blocco.index("\n\n", blocco.index("\n1. "))]
    return re.findall(r"\n\d+\. (.*)", blocco)


NOMI_DEI_PASSI = (
    modulo.NOME_FINESTRA,
    modulo.NOME_LAMPADINA,
    modulo.NOME_INIZIO,
    modulo.NOME_FINE,
    modulo.NOME_STATI,
    modulo.NOME_LUMINOSITA,
    modulo.NOME_INVIO,
)


def _nome_del_passo(passo: str) -> str:
    """Il nome dell'entità di un passo ([Nome] nella scheda, **Nome** nei README): una sola
    per passo (una azione per riga)."""
    nomi = [
        n
        for coppia in re.findall(r"\[([^\]]+)\]|\*\*([^*]+)\*\*", passo)
        for n in coppia
        if n and n != "Opzioni - Segnale Luminoso"
    ]
    assert len(nomi) == 1, passo
    (completo,) = [n for n in NOMI_DEI_PASSI if n == nomi[0] or _breve(n) == nomi[0]]
    return completo


def test_passi_voce_23_come_nei_readme() -> None:
    """Voce 23 (10.3.1): 1. Invio su ON, 2. lampadina, ...; README IT/EN: 1. finestra, ...,
    7. Invio. Le tre guide danno gli stessi 7 passi, nello stesso ordine, una entità per
    passo, l'Invio per ultimo."""
    scheda = [_nome_del_passo(p) for p in _passi_voce_23()]
    assert scheda == list(NOMI_DEI_PASSI)
    for percorso in README:
        testo = percorso.read_text(encoding="utf-8")
        for inizio in ("**Segnale Luminoso** (", "**Light signal** ("):
            passi = [_nome_del_passo(p) for p in _passi_readme(testo, inizio)]
            assert passi == scheda, (percorso, inizio)


async def test_passi_voce_23_senza_notifica(hass: HomeAssistant, banco, freezer) -> None:
    """Seguendo i passi della voce 23 nel loro ordine non compare la notifica «Aggiornare
    Manualmente l'Entità Lampadina Segnale Luminoso» (con l'ordine della 10.3.1, Invio per
    primo, compariva subito) e alla fine la lampadina mostra il segnale."""
    notifiche = _async_get_or_create_notifications(hass)
    freezer.move_to(_ora(10))
    _servizi_luce(hass)
    _lampadina(hass)
    _vmc(hass, "bianco")
    hass.states.async_set(NOME_STATUS, "Nome")
    hass.states.async_set(IP, "ON-Line")
    segnale = await banco()
    azioni = {
        modulo.NOME_FINESTRA: ("switch", "turn_on", FINESTRA, {}),
        modulo.NOME_LAMPADINA: ("select", "select_option", LAMPADINA, {"option": SALOTTO}),
        modulo.NOME_INIZIO: ("time", "set_value", INIZIO, {"time": "08:00:00"}),
        modulo.NOME_FINE: ("time", "set_value", FINE, {"time": "21:00:00"}),
        modulo.NOME_STATI: ("select", "select_option", STATI, {"option": "Tutti gli Stati"}),
        modulo.NOME_LUMINOSITA: ("number", "set_value", LUMINOSITA, {"value": 60}),
        modulo.NOME_INVIO: ("switch", "turn_on", INVIO, {}),
    }
    comparse = []
    for passo in _passi_voce_23():
        dominio, servizio, entita, dati = azioni[_nome_del_passo(passo)]
        await _servizio(hass, dominio, servizio, entita, **dati)
        comparse.append(NOTIFICA in notifiche)
    await _avanza(hass, freezer, 1)
    assert hass.states.get(IN_CORSO).state == "Verde fisso"
    segnale._ferma_ritmo()
    assert comparse == [False] * 7


# ------------------------------- T6. README: giallo anche con la Free arrestata (codice)
def test_readme_giallo_anche_free_arrestato() -> None:
    """Lo Stato LED Interfaccia è «giallo» anche con la Free arrestata (``free_bloccata``),
    come dice la voce 23; i README IT/EN lo dicono (prima: «Congelamento, Δ Temp. o P. di
    Rugiada»)."""
    pacchetto = PACKAGE.read_text(encoding="utf-8")
    assert "{%- if congelamento or delta or pdr or free_bloccata -%} giallo" in pacchetto
    assert QUANDO_SEGNALE["giallo_ferma"].endswith("P. di Rugiada o Free arrestato")
    for percorso in README:
        it, en = _italiano(percorso), _inglese(percorso)
        assert "giallo: Congelamento, Δ Temp. o P. di Rugiada;" not in it
        assert "yellow: freezing, Δ Temp. or dew point;" not in en
        assert it.count("giallo: Congelamento, Δ Temp., P. di Rugiada o Free arrestato;") == 1
        assert en.count("yellow: freezing, Δ Temp., dew point or Free stopped;") == 1


# ------------------------- colore della lampadina: dalla 10.3.5 quello del LED della gif
def test_colore_del_led_della_gif() -> None:
    """10.3.2: la voce 22 chiamava il LED «Bianco» (nessuna allerta) e «Grigio» (OFF-Line) e la
    lampadina era verde e bianca, così voce 23 e README dicevano «il colore dell'allerta».
    10.3.5 (decisione del proprietario del 03-12-2026): il LED della gif è verde e viola, come
    la lampadina; voce 23 e README dicono di nuovo «il colore e il ritmo del LED»."""
    voce_22 = _voce(22)
    assert "</font> Verde</td>" in voce_22 and "</font> Viola</td>" in voce_22
    assert "</font> Bianco</td>" not in voce_22 and "</font> Grigio</td>" not in voce_22
    assert "il LED bianco" not in voce_22 and "il LED grigio" not in voce_22
    colore = {k: s.nome.split(",")[0].split(" ")[0].lower() for k, s in modulo.SITUAZIONI.items()}
    assert (colore["bianco"], colore["bianco_ferma"], colore["grigio"]) == (
        "verde", "verde", "viola"
    )
    voce = _voce(23)
    assert "colore dell'allerta" not in voce and "bianco" not in voce.lower()
    # 10.3.5: la lampadina ha il colore e il ritmo del LED (i colori sono nella tabella sotto)
    assert voce.count(
        "con il colore e il ritmo del LED dell'immagine in cima alla scheda (voce 22)."
    ) == 1
    assert "anche del viola della VMC OFF-Line" not in voce
    for percorso in README:
        it, en = _italiano(percorso), _inglese(percorso)
        assert "con il colore dell'allerta e il ritmo del LED" not in it
        assert "with the colour of the alert and the rhythm of the LED" not in en
        assert it.count("con il colore e il ritmo del LED della gif") == 1
        assert en.count("with the colour and rhythm of the LED in the header gif") == 1
        assert it.count("(verde: nessuna allerta;") == 1 and en.count("(green: no alert;") == 1
        assert it.count("viola lampeggiante: VMC OFF-Line") == 1
        assert en.count("purple blinking: unit OFF-Line") == 1
        assert "bianco lampeggiante" not in it and "white blinking" not in en


# ------------------------------ «Solo Allerte»: anche la VMC OFF-Line accende la lampadina
async def test_solo_allerte_anche_off_line(hass: HomeAssistant, banco, freezer) -> None:
    """Voce 23 (10.3.1): «con «Solo Allerte» la lampadina cambia colore solo con un'allerta».
    Con «Solo Allerte» anche la VMC OFF-Line (Stato LED «grigio») accende la lampadina:
    viola, lampeggio veloce (bianco fino alla 10.3.4)."""
    freezer.move_to(_ora(10))
    _servizi_luce(hass)
    _lampadina(hass)
    _vmc(hass, "bianco")
    segnale = await banco()
    await _scegli(hass, LAMPADINA, SALOTTO)
    await _scegli(hass, STATI, modulo.SOLO_ALLERTE)
    await _servizio(hass, "switch", "turn_on", INVIO)
    assert segnale.testo == modulo.IN_ATTESA
    _vmc(hass, "grigio")
    await hass.async_block_till_done()
    assert segnale.testo == modulo.SITUAZIONI["grigio"].nome == "Viola, lampeggio veloce"
    segnale._ferma_ritmo()
    voce = _voce(23)
    assert "con «Solo Allerte» la lampadina cambia colore solo con un'allerta;" not in voce
    assert voce.count(
        "con «Solo Allerte» la lampadina mostra il segnale solo con un'allerta o con il viola"
        " lampeggiante (VMC OFF-Line, anche nel ripristino della velocità dopo un Black-Out, o"
        " Comando non eseguito nel Calendario);"  # 10.3.7: viola come la gif
    ) == 1
    assert "Velocità 1" not in voce


# ------------------------- passaggio a un'altra VMC: 1 s dopo che la prima la lascia
async def test_passaggio_dopo_un_secondo(hass: HomeAssistant, banco, freezer) -> None:
    """Voce 23 e README: la lampadina usata da un'altra VMC «passa all'altra 1 s dopo che
    quella la lascia» (``RILASCIO_SECONDI``): qui la prima la lascia a fine fascia. 10.3.9:
    vale per le scelte doppie di prima della 10.3.9 (o la lampadina aggiunta dopo a un
    gruppo già scelto), l'elenco non offre più una lampadina scelta in un'altra VMC."""
    await _due_vmc_sul_salotto(hass, banco, freezer)
    await _avanza(hass, freezer, 3)
    altra = _della("sensor", modulo.OGGETTO_IN_CORSO)
    assert hass.states.get(altra).state == modulo.USATA
    await _servizio(hass, "time", "set_value", FINE, time="10:00:00")
    assert hass.states.get(altra).state == modulo.USATA
    await _avanza(hass, freezer, modulo.RILASCIO_SECONDI)
    await hass.async_block_till_done()
    assert hass.states.get(altra).state == "Giallo, lampeggio veloce"
    secondi = f"{modulo.RILASCIO_SECONDI:g}"
    assert _voce(23).count(
        "la lampadina resta a quella che la sta usando"
        f" e passa all'altra {secondi} s dopo che quella la lascia."
    ) == 1
    for percorso in README:
        assert _italiano(percorso).count(
            f"resta a quella che la sta usando e passa all'altra {secondi} secondo dopo che"
            " quella la lascia."
        ) == 1
        assert _inglese(percorso).count(
            f"stays with the unit that is using it and passes to the other {secondi} second"
            " after that unit releases it."
        ) == 1


# ------------------------------------------- controlli di classe: IT = EN, guide gemelle
def _sezione(testo: str, inizio: str, fine: str = "</details>") -> str:
    i = testo.index(inizio)
    return testo[i : testo.index(fine, i)]


def _numeri(testo: str) -> list[str]:
    return re.findall(r"\d+(?:[:.,]\d+)?", testo)


@pytest.mark.parametrize("percorso", README, ids=lambda p: p.parent.name or "radice")
def test_readme_numeri_it_uguali_en(percorso: Path) -> None:
    """Nella guida del Segnale Luminoso (Configurazione) e nella riga breve le due lingue
    hanno gli stessi numeri (orari, secondi, percentuali, passi numerati); il controllo vede
    un numero cambiato in una lingua sola."""
    testo = _testo(percorso)
    it = _sezione(testo, "**Segnale Luminoso** (")
    en = _sezione(testo, "**Light signal** (")
    assert _numeri(it) == _numeri(en)
    assert _numeri(it.replace("3 secondi", "4 secondi")) != _numeri(en)
    breve_it = _sezione(testo, "Segnale Luminoso (facoltativo)", "</sub>")
    breve_en = _sezione(testo, "Light signal («Segnale Luminoso», optional)", "</sub>")
    assert _numeri(breve_it) == _numeri(breve_en)


def _blocco(testo: str, inizio: str) -> str:
    """Il blocco della Configurazione che parte da ``inizio``: i passi numerati e il
    paragrafo che li segue."""
    i = testo.index(inizio)
    fine = testo.index("\n\n", testo.index("\n\n", i) + 2)
    return testo[i:fine]


GEMELLI = ("**Segnale Luminoso** (", "**Light signal** (")


def test_configurazione_segnale_uguale_nelle_due_guide() -> None:
    """test_b36 confronta solo le righe «- <sub>»: la Configurazione del Segnale Luminoso
    (7 passi + paragrafo, IT ed EN) è uguale in README.md e .github/README.md; il controllo
    vede una copia cambiata da una parte sola."""
    breve, completo = (p.read_text(encoding="utf-8") for p in README)

    def diversi(a: str, b: str) -> list[str]:
        return [i for i in GEMELLI if _blocco(a, i) != _blocco(b, i)]

    assert all(t.count(i) == 1 for t in (breve, completo) for i in GEMELLI)
    assert diversi(breve, completo) == []
    assert diversi(breve.replace("luminosità 60%", "luminosità 50%", 1), completo) == [
        GEMELLI[0]
    ]


# le frasi che solo il traduttore scriveva (nella sorgente non devono più esserci)
VECCHIE_DEL_TRADUTTORE = (
    "uno al secondo",
    "mostra in fila tutti i colori",
    "in fila i colori del Segnale Luminoso",
    "con lo stesso colore e lo stesso",
    "Senza una lampadina scelta compare",
    "se manca, una sola notifica",
    "la lampadina cambia colore solo",
    "(con la sua lampadina, dalla 10.3.1)",
    "su OFF (anche dal Panic Button) si spegne.",
)
# le frasi vecchie della scheda del package, che il traduttore cambia (restano solo nel
# «prima» dei suoi testi) e quelle dei README
VECCHIE = (
    *VECCHIE_DEL_TRADUTTORE,
    "one per second",
    "e le schede aperte dell'interfaccia",
    "e alla fine di ogni Fascia del Calendario",
    # 10.3.5: «con il colore e il ritmo del LED» torna giusta (LED verde e viola come la
    # lampadina); vecchia è ora la frase della 10.3.2, con il LED bianco
    "con il colore dell'allerta e il ritmo del LED",
    "with the colour of the alert and the rhythm of the LED",
    "o P. di Rugiada;",
    "or dew point;",
    "Invio Segnale Luminoso** si spegne",
    "Invio Segnale Luminoso** la lampadina si spegne",
    "Invio Segnale Luminoso** turns",
)


def test_frasi_vecchie_sparite_ovunque() -> None:
    """Controllo di classe: nessuna delle frasi vecchie corrette nella 10.3.2 resta nella
    scheda nativa o nei README (le copie gemelle, IT ed EN), né, per quelle che scriveva
    solo lui, nel traduttore."""
    for percorso, vecchie in (
        (SCHEDA, VECCHIE),
        *((p, VECCHIE) for p in README),
        (TRADUTTORE, VECCHIE_DEL_TRADUTTORE),
    ):
        testo = _testo(percorso)
        rimaste = [v for v in vecchie if v in testo]
        assert rimaste == [], (percorso.name, rimaste)


# ------------------------------------------------- 9. anteprima del video come nei README
SCHEDA_PACKAGE = (
    RADICE / "custom_components/vmc_master/package/vmc_master_scheda_manuale_interfaccia.txt"
)


def test_anteprima_del_video_come_nei_readme() -> None:
    """L'anteprima del video in Informazioni della scheda nativa ha lo stesso «?v=» dei README
    (il video v13 dell'08-12-2026 della 10.3.11, prima il v12 del 04-12-2026 della 10.3.7): con
    quello di prima il browser può mostrare l'anteprima vecchia dalla sua cache.
    La scheda del package (quella della beta, finché una VMC aspetta il passaggio) resta quella
    della 9.0.0b44 con il «?v=» del video v10 del 01-12-2026."""
    trovate = {
        percorso: re.findall(
            r"anteprima_scene_(IT|EN)\.webp\?v=(\w+)", percorso.read_text(encoding="utf-8")
        )
        for percorso in (SCHEDA, SCHEDA_PACKAGE, *README)
    }
    assert {p: len(t) for p, t in trovate.items()} == {
        SCHEDA: 1, SCHEDA_PACKAGE: 1, README[0]: 2, README[1]: 2
    }
    assert {v for p, t in trovate.items() if p != SCHEDA_PACKAGE for _lingua, v in t} == {
        "20261208"
    }
    assert trovate[SCHEDA_PACKAGE] == [("IT", "20261201")]


# ------------------------------------------------------------------- versione 10.3.2
def test_versione_10_3_2() -> None:
    """Manifest e intestazione della scheda nativa (riga 3, «RELEASE [VER. …]») dicono
    10.3.2 o una versione dopo (la stessa: tests/test_v1033_segnale_gruppi.py e
    tests/nativa/test_v1034_letture_fermo.py)."""
    import json

    from tests.versioni import almeno

    manifest = json.loads(
        (RADICE / "custom_components/vmc_master/manifest.json").read_text(encoding="utf-8")
    )
    assert almeno(manifest["version"], "10.3.2")
    terza = SCHEDA.read_text(encoding="utf-8").splitlines()[2]
    assert f"SCHEDA MANUALE INTERFACCIA VMC HELTY FLOW PLUS RELEASE [VER. {manifest['version']}]" in terza


# ---------------- decisione 1: una VMC nuova trova Invio Segnale Luminoso acceso dopo 140 s
@pytest.mark.parametrize("expected_lingering_timers", [True])
async def test_vmc_nuova_invio_acceso_dal_profilo_inizializzazione(
    hass: HomeAssistant, freezer
) -> None:
    """Voce 23 e README (10.3.1): il Segnale Luminoso è «spento di partenza» / «off at
    first». Una VMC nuova (Aggiungi integrazione) ha il Profilo Inizializzazione automatico
    dopo 140 s, che dalla 10.3.1 esegue il Profilo Segnale Luminoso: Invio Segnale Luminoso
    si accende e, senza lampadina, compare la notifica per sceglierla. I testi lo dicono."""
    from custom_components.vmc_master.nativa.letture import LetturaPing
    from tests.nativa.passaggio.banco import ClientFinto, aggiungi_e_avvia, voce
    from tests.test_v1031_notifica_media_player import _avanza as avanza

    invio = "switch.vmc_master_segnale_luminoso"
    ClientFinto.istanze.clear()
    with patch.object(LetturaPing, "_async_update_data", AsyncMock(return_value="ON-Line")):
        for componente in ("homeassistant", "persistent_notification"):
            assert await async_setup_component(hass, componente, {})
        await aggiungi_e_avvia(hass, [voce("master", da_inizializzare=True)])
        assert hass.states.get(invio).state == STATE_OFF
        await avanza(hass, freezer, 130, 10)
        assert hass.states.get(invio).state == STATE_OFF
        await avanza(hass, freezer, 70, 10)
        assert hass.states.get(invio).state == STATE_ON
        notifiche = _async_get_or_create_notifications(hass)
        assert "vmc_master_aggiorna_entita_lampadina_segnale_luminoso" in notifiche
    voce_23 = _voce(23)
    assert "spenta di partenza" not in voce_23
    assert voce_23.count(
        "È un'opzione facoltativa; in una VMC nuova il Profilo Inizializzazione automatico"
        " accende [Invio Segnale Luminoso]: chi non lo usa lo spegne."
    ) == 1
    for percorso in README:
        it, en = _italiano(percorso), _inglese(percorso)
        assert "spento di partenza" not in it and "off at first" not in en
        assert it.count(
            "**Segnale Luminoso** (facoltativo; in una VMC nuova il Profilo Inizializzazione"
            " automatico accende **Invio Segnale Luminoso**: chi non lo usa lo spegne), nel"
            " pannello **Opzioni** della scheda:"
        ) == 1
        assert en.count(
            "**Light signal** («Segnale Luminoso», optional; on a new unit the automatic"
            " Profilo Inizializzazione turns on **Invio Segnale Luminoso**: if you do not use"
            " it, turn it off), in the card's **Opzioni** panel:"
        ) == 1
