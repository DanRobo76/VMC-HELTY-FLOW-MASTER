"""10.3.7: letture e Ping con Home Assistant fermo (audit della 10.3.5, a4: M1, B9, T1, R4).

Dalla 10.3.4 una lettura (o un controllo del Ping) non riuscita con Home Assistant fermo si
ripeteva sempre, anche quando il blocco non c'entrava: con la VMC spenta davvero l'errore e
OFF-Line arrivavano 5 s dopo (Ping) o 3 s dopo (TCP) a ogni blocco, il giro arrivato durante
la ripetizione saltava (ritorno della VMC visto un giro dopo) e con Home Assistant occupato a
tratti le letture si ripetevano a catena (M1). Dalla 10.3.7 si ripete solo la lettura che il
blocco può aver fatto fallire (``Sentinella.coperta``, per il Ping anche
``LetturaPing.ritardato``), il giro arrivato durante la ripetizione si rimanda, e fermando il
giro (VMC scaricata o tolta) si ferma anche la lettura in corso con la sua Sentinella (B9).

Le prove con «FALLISCE sulla 10.3.6» nel docstring falliscono su main d86a356 e passano
dalla 10.3.7 (``-p no:cacheprovider``, in tests/nativa la rete delle prove è vera). Home
Assistant fermo è vero (``time.sleep`` o un ciclo che occupa il processore dentro il ciclo
degli eventi); le prove deterministiche usano un orologio finto (``_Orologio``) con la
Sentinella vera.
"""

from __future__ import annotations

import asyncio
import logging
import random
import threading
import time
from pathlib import Path
from unittest.mock import patch

import pytest
from homeassistant.core import HomeAssistant
from homeassistant.setup import async_setup_component

import custom_components.vmc_master  # noqa: F401  # prima delle fixture (vedi conftest)
from custom_components.vmc_master.nativa import letture
from custom_components.vmc_master.nativa.client import ClientVMC, ErroreVMC
from tests.nativa.test_v1034_letture_fermo import VMGH, VmcFinta, _ferma_home_assistant

pytestmark = pytest.mark.usefixtures("socket_enabled")

RADICE = Path(__file__).resolve().parents[2]
ORIGINALE = letture.LetturaPing.__dict__["_async_update_data"]  # prima di senza_rete


# ------------------------------------------------------------------ orologio finto
class _Battito:
    def __init__(self, quando: float, richiamo) -> None:
        self.quando = quando
        self.richiamo = richiamo
        self.annullato = False

    def cancel(self) -> None:
        self.annullato = True


class _Orologio:
    """Un ciclo degli eventi finto per la Sentinella: il tempo avanza con ``gira``; un
    battito che scade durante un blocco di Home Assistant gira alla fine del blocco."""

    def __init__(self, blocchi: list[tuple[float, float]]) -> None:
        self.ora = 0.0
        self.blocchi = blocchi
        self.battiti: list[_Battito] = []

    def time(self) -> float:
        return self.ora

    def call_at(self, quando: float, richiamo) -> _Battito:
        battito = _Battito(quando, richiamo)
        self.battiti.append(battito)
        return battito

    def libero(self, istante: float) -> float:
        """Il primo istante, da ``istante``, con Home Assistant che gira."""
        for inizio, fine in self.blocchi:
            if inizio <= istante < fine:
                return fine
        return istante

    def gira(self, fino: float) -> None:
        fine = self.libero(fino)
        while vivi := [b for b in self.battiti if not b.annullato]:
            self.battiti = vivi
            battito = min(vivi, key=lambda b: b.quando)
            quando = self.libero(max(battito.quando, self.ora))
            if quando > fine:
                break
            self.ora = quando
            battito.annullato = True
            battito.richiamo()
        self.ora = fine


def _sentinella(blocchi: list[tuple[float, float]], fine: float) -> letture.Sentinella:
    """La Sentinella vera di una lettura che finirebbe a ``fine`` (o alla fine del blocco
    che la copre), con Home Assistant fermo nei ``blocchi``."""
    orologio = _Orologio(blocchi)
    sentinella = letture.Sentinella(orologio)  # type: ignore[arg-type]
    with sentinella:
        orologio.gira(fine)
    return sentinella


def _ripete_ping(sentinella: letture.Sentinella) -> bool:
    ping = letture.LetturaPing.__new__(letture.LetturaPing)
    return sentinella.coperta or ping.ritardato(sentinella)


# ------------------------------------------------------------- Sentinella (10.3.7)
def test_costanti_10_3_7() -> None:
    """Soglia del blocco, passo dopo un battito in ritardo, risposta al ping concessa."""
    assert (letture.SOGLIA_FERMO, letture.PASSO_SENTINELLA) == (0.25, 0.25)
    assert (letture.PASSO_RIPARTENZA, letture.PING_PAUSA, letture.RISPOSTA_PING) == (
        0.05,
        1,
        0.1,
    )


@pytest.mark.parametrize(
    ("blocchi", "fine", "visti", "fermo", "coperta"),
    [
        ([], 2.0, [], False, False),
        # un blocco a metà lettura: visto, ma la lettura finisce con Home Assistant libero
        ([(0.6, 1.4)], 2.0, [(0.5, 1.45)], True, False),
        # un blocco che copre la fine: la risposta può essere andata persa
        ([(1.5, 2.6)], 2.0, [(1.25, 2.6)], True, True),
        # due blocchi, libero anche nella seconda metà della lettura (occupato a tratti)
        ([(0.3, 0.9), (1.6, 2.6)], 2.0, [(0.25, 0.95), (1.45, 2.6)], True, False),
        # due blocchi, libero solo nella prima metà: fermo per tutta la seconda metà
        ([(0.3, 0.9), (1.0, 3.0)], 2.0, [(0.25, 0.95), (0.95, 3.0)], True, True),
        # un ritardo piccolo (0,1 s): un tratto per il ping rifatto, Home Assistant non fermo
        ([(0.45, 0.6)], 2.0, [(0.25, 0.65)], False, False),
        # un battito dopo il blocco ancora in ritardo di 0,1 s: il blocco continua
        ([(0.3, 0.9), (0.92, 1.05)], 2.0, [(0.25, 1.1)], True, False),
        # un ritardo piccolo alla fine: tratto fino alla fine, ma non coperta
        ([(1.9, 2.08)], 2.0, [(1.75, 2.08)], False, False),
        # 0,51 s subito dopo un battito (la fase peggiore): visto (prima della 10.3.7 no)
        ([(0.5001, 1.0101)], 1.0, [(0.5, 1.01)], True, True),
    ],
)
def test_sentinella_blocchi_e_coperta(
    blocchi: list[tuple[float, float]],
    fine: float,
    visti: list[tuple[float, float]],
    fermo: bool,
    coperta: bool,
) -> None:
    """I tratti visti (dall'ultimo istante libero al primo dopo) e ``coperta``."""
    sentinella = _sentinella(blocchi, fine)
    assert [(round(a, 2), round(b, 2)) for a, b in sentinella.blocchi] == visti
    assert (sentinella.fermo, sentinella.coperta) == (fermo, coperta)
    assert sentinella._battito is None
    assert all(b.annullato for b in sentinella._loop.battiti)


def test_sentinella_lettura_finita_appena_ripartito() -> None:
    """La lettura finisce subito dopo il blocco, prima del battito in ritardo (il blocco era
    dentro la lettura stessa): vista dall'uscita, coperta."""
    orologio = _Orologio([])
    with letture.Sentinella(orologio) as sentinella:  # type: ignore[arg-type]
        orologio.gira(0.3)
        orologio.ora = 1.3  # fermo da 0,3 a 1,3 s, il battito di 0,5 s non è girato
    assert sentinella.fermo and sentinella.coperta
    assert sentinella.blocchi == [(0.25, 1.3)]


def _sentinella_finta(
    inizio: float, fine: float, blocchi: list[tuple[float, float]]
) -> letture.Sentinella:
    sentinella = letture.Sentinella(_Orologio([]))  # type: ignore[arg-type]
    sentinella.inizio, sentinella.fine, sentinella.blocchi = inizio, fine, blocchi
    return sentinella


@pytest.mark.parametrize(
    ("blocchi", "fine", "ripete"),
    [
        ([], 5.0, False),
        # un blocco di 1 s a metà controllo: la VMC accesa finisce dopo circa 3 s
        ([(1.0, 2.05)], 5.0, False),
        # due blocchi: il terzo ping della VMC accesa cade nel secondo, che copre il tetto
        ([(0.75, 2.0), (2.75, 5.05)], 5.05, True),
        # il secondo ping della VMC accesa finisce dopo il tetto di 5 s (blocco fino a 4,1 s)
        ([(0.9, 4.1)], 5.0, True),
        # occupato a tratti (0,6 s fermo, 0,15 s libero): ogni ping finisce in un tratto
        # libero, il terzo verso 3,9 s
        (
            [(0.0, 0.8), (0.8, 1.55), (1.55, 2.3), (2.3, 3.05), (3.05, 3.8), (3.8, 4.55)]
            + [(4.55, 5.3)],
            5.3,
            False,
        ),
    ],
)
def test_ping_rifatto_sui_blocchi(
    blocchi: list[tuple[float, float]], fine: float, ripete: bool
) -> None:
    """``LetturaPing.ritardato``: il ping di una VMC accesa rifatto sui blocchi visti."""
    ping = letture.LetturaPing.__new__(letture.LetturaPing)
    assert ping.ritardato(_sentinella_finta(0.0, fine, blocchi)) is ripete
    assert not letture.LetturaPeriodica.ritardato(ping, _sentinella_finta(0.0, fine, blocchi))


# --------------------------------------------------- classe intera: modello del ping
EPS_RISPOSTE = (0.005, 0.05)  # secondi della risposta della VMC accesa
LATENZE_TCP = (0.005, 0.05, 0.3, 1.0)


def _ping_acceso(blocchi: list[tuple[float, float]], risposta: float) -> bool:
    """Il ping vero (icmplib sotto il tetto di ``raggiungibile``) di una VMC accesa con
    Home Assistant fermo nei ``blocchi``: True se il tetto scade prima della fine (risposte
    perse, OFF-Line falso). Un passo che cade in un blocco gira alla fine del blocco; alla
    fine di un blocco il tetto scaduto passa prima del ping."""
    orologio = _Orologio(blocchi)
    tetto = orologio.libero(letture.PING_DURATA + 1)
    invio = 0.0
    for tentativo in range(letture.PING_TENTATIVI):
        if tentativo:
            invio = orologio.libero(fine_passo + letture.PING_PAUSA)
        fine_passo = orologio.libero(invio + risposta)
    return fine_passo >= tetto


def _tcp_acceso(blocchi: list[tuple[float, float]], latenza: float) -> float | None:
    """La lettura TCP vera (ClientVMC, attesa di 3 s per fase) di una VMC accesa che
    risponde dopo ``latenza`` s: l'istante in cui finisce senza risposta, o None."""
    orologio = _Orologio(blocchi)
    collegata = orologio.libero(0.005)
    if orologio.libero(3.0) <= collegata:
        return orologio.libero(3.0)
    risposta = orologio.libero(collegata + latenza)
    scaduta = orologio.libero(collegata + 3.0)
    return scaduta if scaduta <= risposta else None


def _blocchi_a_caso(caso: random.Random) -> list[tuple[float, float]]:
    grezzi = []
    for _ in range(caso.choice([1, 1, 2, 2, 3, 4, 6, 10])):
        inizio = caso.uniform(0, 7)
        lungo = caso.choice(
            [caso.uniform(0.3, 1.0), caso.uniform(0.5, 4.0), caso.uniform(0.05, 0.6)]
        )
        grezzi.append((inizio, inizio + lungo))
    uniti: list[tuple[float, float]] = []
    for inizio, fine in sorted(grezzi):
        if uniti and inizio <= uniti[-1][1]:
            uniti[-1] = (uniti[-1][0], max(fine, uniti[-1][1]))
        else:
            uniti.append((inizio, fine))
    return [(round(a, 3), round(b, 3)) for a, b in uniti]


def _occupato(fase: float, fermo: float = 0.6, libero: float = 0.15):
    blocchi, inizio = [], -fase
    while inizio < 12:
        if inizio + fermo > 0:
            blocchi.append((max(inizio, 0.001), inizio + fermo))
        inizio += fermo + libero
    return blocchi


def test_classe_mai_off_line_falso_ne_errore_falso() -> None:
    """Classe intera (vista nella 10.3.4 e di nuovo nella 10.3.7): con qualsiasi blocco di
    Home Assistant che fa perdere la risposta di una VMC accesa (ping con risposte in 5 o 50
    millesimi, TCP con risposte da 5 millesimi a 1 s), la lettura si ripete: mai OFF-Line
    falso, mai errore falso. 3000 serie di blocchi a caso (seme fisso) più occupato a tratti
    e blocchi singoli. E con la VMC spenta: un blocco solo a metà lettura o Home Assistant
    occupato a tratti non fanno ripetere niente (stessi tempi della 10.3.3).
    FALLISCE sulla 10.3.6 (la Sentinella non ha ``blocchi`` né ``coperta``)."""
    caso = random.Random(1037)
    serie = [_blocchi_a_caso(caso) for _ in range(3000)]
    serie += [_occupato(f * 0.75 / 20) for f in range(20)]
    serie += [[(a / 10, a / 10 + lungo)] for a in range(70) for lungo in (0.6, 1.0, 3.0)]
    perse = {"ping": 0, "tcp": 0}
    for blocchi in serie:
        ripete_ping = _ripete_ping(_sentinella(blocchi, letture.PING_DURATA + 1))
        for risposta in EPS_RISPOSTE:
            if _ping_acceso(blocchi, risposta):
                perse["ping"] += 1
                assert ripete_ping, ("ping", risposta, blocchi)
        for latenza in LATENZE_TCP:
            fine = _tcp_acceso(blocchi, latenza)
            if fine is not None:
                perse["tcp"] += 1
                assert _sentinella(blocchi, fine).coperta, ("tcp", latenza, blocchi)
    assert perse == {"ping": 786, "tcp": 404}  # casi con la risposta persa, tutti ripetuti

    spenta = [[(a / 10, a / 10 + lungo)] for a in range(3, 36) for lungo in (0.6, 1.0)]
    spenta += [_occupato(f * 0.75 / 40) for f in range(40)]
    for blocchi in spenta:
        assert not _ripete_ping(_sentinella(blocchi, letture.PING_DURATA + 1)), blocchi
    for blocchi in [[(a / 10, a / 10 + 1.0)] for a in range(3, 18)] + spenta[66:]:
        orologio = _Orologio(blocchi)
        fine_tcp = orologio.libero(orologio.libero(0.005) + 3.0)
        assert not _sentinella(blocchi, fine_tcp).coperta, blocchi


# ------------------------------------------------ M1: interruzione vera con un blocco
def _prova_e_interroga(loop: asyncio.AbstractEventLoop, accesa):
    """Ping e lettura TCP finti con i tempi veri misurati (a4): ping senza risposte
    invii a 0, 2, 4 s e fine a 5 s, con risposta 2 s; TCP senza risposta 3 s, con 0,05 s."""
    chiamate: list[float] = []

    async def prova(_host: str) -> bool:
        t0 = loop.time()
        chiamate.append(t0)
        if accesa():
            await asyncio.sleep(2.0)
            return True
        for k in (2.0, 4.0):
            await asyncio.sleep(max(0.0, t0 + k - loop.time()))
            if accesa():
                await asyncio.sleep(0.05)
                return True
        await asyncio.sleep(max(0.0, t0 + 5.0 - loop.time()))
        return False

    async def interroga(_richiesta: str) -> str:
        chiamate.append(loop.time())
        if accesa():
            await asyncio.sleep(0.05)
            return VMGH
        await asyncio.sleep(3.0)
        raise ErroreVMC("VMC 127.0.0.1:5001 non raggiungibile: nessuna risposta entro 3 secondi")

    return prova, interroga, chiamate


async def _giro_con_storia(
    hass: HomeAssistant,
    tipo: str,
    spegni: float,
    accendi: float,
    fermi: list[tuple[float, float]],
    fine: float,
) -> tuple[list[tuple[float, bool]], list[float]]:
    """Il giro vero (``avvia_periodica``) con la VMC spenta da ``spegni`` ad ``accendi`` s
    e Home Assistant fermo nei ``fermi`` (istante, secondi), tutti dall'avvio del giro.
    Restituisce la storia (istante, VMC vista in linea) e gli istanti delle letture."""
    loop = hass.loop
    base: dict[str, float] = {}

    def accesa() -> bool:
        return "T1" not in base or not spegni <= loop.time() - base["T1"] < accendi

    prova, interroga, chiamate = _prova_e_interroga(loop, accesa)
    client = ClientVMC("127.0.0.1")
    with patch.object(client, "interroga", interroga):
        if tipo == "ping":
            coord = letture.LetturaPing(hass, None, "192.0.2.1", prova)
        else:
            coord = letture.LetturaTCP(hass, None, client, letture.LETTURE_TCP[0])
        await coord.async_refresh()
        assert coord.last_update_success
        storia: list[tuple[float, bool]] = []

        def ascolta() -> None:
            in_linea = (
                coord.data == letture.ON_LINE if tipo == "ping" else coord.last_update_success
            )
            storia.append((loop.time() - base["T1"], in_linea))

        togli = coord.async_add_listener(ascolta)
        ferma = coord.avvia_periodica()
        base["T1"] = loop.time()
        chiamate.clear()
        for istante, secondi in fermi:
            loop.call_at(base["T1"] + istante, time.sleep, secondi)
        await asyncio.sleep(fine)
        ferma()
        togli()
    return storia, [round(c - base["T1"], 2) for c in chiamate]


def _tempi(storia, spegni: float, accendi: float) -> tuple[float | None, float | None]:
    giu = next((s for s, ok in storia if not ok and s >= spegni), None)
    su = next((s for s, ok in storia if ok and giu is not None and s > giu), None)
    return (
        None if giu is None else round(giu - spegni, 2),
        None if su is None else round(su - accendi, 2),
    )


@pytest.mark.parametrize(
    ("tipo", "spegni", "fermo", "accendi", "fine", "tetti"),
    [
        ("ping", 9.5, 11.0, 20.5, 34.0, (6.0, 3.0)),
        ("tcp", 9.5, 10.5, 14.5, 22.0, (4.0, 1.0)),
    ],
)
async def test_interruzione_vera_con_un_blocco_stessi_tempi_della_10_3_3(
    hass: HomeAssistant,
    tipo: str,
    spegni: float,
    fermo: float,
    accendi: float,
    fine: float,
    tetti: tuple[float, float],
) -> None:
    """VMC spenta davvero e Home Assistant fermo 1 s a metà del controllo (o della lettura)
    che va a vuoto, poi la VMC torna (prova a4, test_a4_tempi). Come la 10.3.3: OFF-Line 5,5 s
    e ON-Line 1,55 s dopo (Ping), errore 3,5 s e lettura riuscita 0,55 s dopo (TCP).
    FALLISCE sulla 10.3.6: ripetizione inutile (OFF-Line 10,5 s, errore 6,5 s dopo) e giro
    saltato durante la ripetizione (ON-Line 11,55 s, lettura 5,55 s dopo il ritorno)."""
    storia, chiamate = await _giro_con_storia(
        hass, tipo, spegni, accendi, [(fermo, 1.0)], fine
    )
    giu, su = _tempi(storia, spegni, accendi)
    print(f"\n{tipo}: giù {giu} s dopo lo spegnimento, su {su} s dopo il ritorno; {chiamate}")
    tetto_giu, tetto_su = tetti
    assert giu is not None and giu <= tetto_giu, (giu, storia, chiamate)
    assert su is not None and su <= tetto_su, (su, storia, chiamate)


async def test_giro_durante_la_ripetizione_non_si_perde(
    hass: HomeAssistant, caplog: pytest.LogCaptureFixture
) -> None:
    """VMC spenta, Home Assistant fermo 1 s proprio alla fine del controllo (14,6-15,6 s del
    controllo di 10-15 s): il blocco copre la fine, il controllo si ripete (15,6-20,6 s). Il
    giro di 20 s arriva durante la ripetizione e si rimanda; la VMC torna a 20,5 s, la
    ripetizione va a vuoto (OFF-Line, dopo la ripetizione) e la lettura rimandata parte
    subito: ON-Line verso 22,6 s, circa 2 s dopo il ritorno.
    FALLISCE sulla 10.3.6: il giro di 20 s salta, ON-Line solo al giro di 30 s (32 s)."""
    caplog.set_level(logging.DEBUG, logger=letture.__name__)
    storia, chiamate = await _giro_con_storia(
        hass, "ping", 9.5, 20.5, [(14.6, 1.0)], 34.0
    )
    giu, su = _tempi(storia, 9.5, 20.5)
    print(f"\nOFF-Line {giu} s dopo lo spegnimento, ON-Line {su} s dopo il ritorno; {chiamate}")
    assert giu is not None and 10.6 <= giu <= 11.6, (giu, storia, chiamate)
    assert su is not None and su <= 3.0, (su, storia, chiamate)
    assert "rimandata durante la ripetizione: parte adesso" in caplog.text
    assert "più lunga" not in caplog.text


@pytest.mark.parametrize("tipo", ["ping", "tcp"])
@pytest.mark.parametrize("modo", ["blocco", "occupato"])
async def test_vmc_spenta_nessuna_ripetizione_senza_blocco_alla_fine(
    hass: HomeAssistant, caplog: pytest.LogCaptureFixture, tipo: str, modo: str
) -> None:
    """VMC spenta davvero; Home Assistant fermo 1 s a metà lettura (blocco) o occupato a
    tratti (0,6 s fermo, 0,15 s libero) per tutta la lettura: una lettura sola, che va a
    vuoto (OFF-Line o errore), senza ripetizioni.
    FALLISCE sulla 10.3.6: la lettura si ripete (due o più letture)."""
    caplog.set_level(logging.DEBUG, logger=letture.__name__)
    loop = hass.loop
    prova, interroga, chiamate = _prova_e_interroga(loop, lambda: False)
    client = ClientVMC("127.0.0.1")
    if tipo == "ping":
        coord = letture.LetturaPing(hass, None, "192.0.2.1", prova)
        durata = 5.0
    else:
        coord = letture.LetturaTCP(hass, None, client, letture.LETTURE_TCP[0])
        durata = 3.0
    stato = {"occupato": modo == "occupato"}

    def occupa() -> None:
        if stato["occupato"]:
            time.sleep(0.6)
            loop.call_later(0.15, occupa)

    if modo == "blocco":
        loop.call_later(1.0, time.sleep, 1.0)
    else:
        loop.call_later(0.1, occupa)
    with patch.object(client, "interroga", interroga):
        inizio = loop.time()
        await coord.async_refresh()
        dura = loop.time() - inizio
    stato["occupato"] = False
    await asyncio.sleep(0.2)
    print(f"\n{tipo} {modo}: {len(chiamate)} letture, {dura:.2f} s")
    assert len(chiamate) == 1, (chiamate, caplog.text)
    assert "si ripete subito" not in caplog.text
    assert not coord.last_update_success if tipo == "tcp" else coord.data == letture.OFF_LINE
    assert durata <= dura <= durata + 0.8


async def test_ping_blocchi_a_meta_che_non_lasciano_finire_i_3_ping(
    hass: HomeAssistant, caplog: pytest.LogCaptureFixture
) -> None:
    """VMC accesa, Ping vero fino a ``_ping_icmp`` (tetto di ``raggiungibile``): Home
    Assistant fermo da 0,5 a 2,3 s e da 3,0 a 5,4 s. Il secondo ping parte a 2,3 s, il
    terzo dovrebbe partire a 3,3 s ma resta fermo fino a 5,4 s, quando è già scaduto il
    tetto di 5 s: il controllo dà False anche con le risposte arrivate. La fine non è
    «coperta» (libero anche nella seconda metà), ma il ping rifatto sui blocchi
    (``ritardato``) dice che la VMC accesa non poteva finire in tempo: si ripete, ON-Line.
    Senza ``ritardato`` sarebbe un OFF-Line falso."""
    caplog.set_level(logging.DEBUG, logger=letture.__name__)
    tentativi: list[float] = []
    loop = hass.loop

    async def ping_icmp(_host: str) -> bool:  # come async_ping: risposte subito
        tentativi.append(loop.time())
        if len(tentativi) == 1:
            loop.call_later(0.5, time.sleep, 1.8)
            loop.call_later(3.0, time.sleep, 2.4)
        for passo in range(letture.PING_TENTATIVI):
            if passo:
                await asyncio.sleep(letture.PING_PAUSA)
            await asyncio.sleep(0.002)
        return True

    with patch.object(letture, "_ping_icmp", ping_icmp):
        coord = letture.LetturaPing(hass, None, "192.0.2.1")
        await coord.async_refresh()
        assert coord.data == letture.ON_LINE
        assert len(tentativi) == 2
        assert "non riuscita con Home Assistant fermo (nessuna risposta)" in caplog.text

        tentativi.clear()
        with patch.object(letture.LetturaPing, "ritardato", lambda *_: False):
            await coord.async_refresh()
        assert coord.data == letture.OFF_LINE  # senza il ping rifatto: OFF-Line falso
        assert len(tentativi) == 1


# ------------------------------------------------- R4: blocco fra due battiti
class _VmcInUnAltroThread:
    """Una VMC vera su TCP in un altro thread: risponde anche con Home Assistant fermo."""

    def __init__(self, ritardo: float) -> None:
        self.ritardo = ritardo
        self.loop = asyncio.new_event_loop()
        self.porta = 0
        self.pronto = threading.Event()
        self.richieste = 0

    async def _gestisci(self, lettore, scrittore) -> None:
        await lettore.read(1024)
        self.richieste += 1
        await asyncio.sleep(self.ritardo)
        scrittore.write(VMGH.encode())
        await scrittore.drain()
        scrittore.close()

    def _gira(self) -> None:
        asyncio.set_event_loop(self.loop)

        async def via() -> None:
            server = await asyncio.start_server(self._gestisci, "127.0.0.1", 0)
            self.porta = server.sockets[0].getsockname()[1]
            self.pronto.set()

        self.loop.run_until_complete(via())
        self.loop.run_forever()

    def __enter__(self) -> _VmcInUnAltroThread:
        threading.Thread(target=self._gira, daemon=True).start()
        self.pronto.wait()
        return self

    def __exit__(self, *_argomenti) -> None:
        self.loop.call_soon_threadsafe(self.loop.stop)


@pytest.mark.parametrize("blocco", [0.8, 0.7, 0.55])
async def test_blocco_fra_due_battiti_si_vede(
    hass: HomeAssistant, caplog: pytest.LogCaptureFixture, blocco: float
) -> None:
    """VMC vera (altro thread) che risponde a VMGH? dopo 2,6 s, ClientVMC vero (3 s): da
    2,53 s Home Assistant resta fermo ``blocco`` s, la risposta arriva durante il blocco e
    l'attesa scade durante il blocco (prova a4, test_a4_soglia). Con ``SOGLIA_FERMO`` 0,25 s
    ogni blocco di più di 0,5 s si vede, comunque cada fra due battiti (la fase peggiore è
    in ``test_sentinella_blocchi_e_coperta``): la lettura si ripete e riesce. FALLISCE sulla 10.3.6 con 0,7 e 0,55 s (battito in ritardo meno di 0,5 s:
    «Error fetching» e sensore non disponibile per il solo blocco)."""
    caplog.set_level(logging.DEBUG, logger=letture.__name__)
    with _VmcInUnAltroThread(2.6) as vmc:
        coord = letture.LetturaTCP(
            hass, None, ClientVMC("127.0.0.1", vmc.porta), letture.LETTURE_TCP[0]
        )
        coord.data = VMGH
        hass.loop.call_later(2.53, time.sleep, blocco)
        await coord.async_refresh()
    assert coord.last_update_success
    assert vmc.richieste == 2
    assert "Error fetching" not in caplog.text


# ----------------------------------- B9: scarico e rimozione fermano lettura e Sentinella
def _timer_sentinella(hass: HomeAssistant) -> list:
    """I battiti della Sentinella in attesa: fra i timer del ciclo o, appena scaduti, fra i
    callback pronti del giro del ciclo in corso (``_ready``): un battito che scade nello
    stesso giro in cui riparte la prova non è più fra i timer, ma non è ancora rifatto."""
    loop = hass.loop
    return [
        h
        for h in (*loop._scheduled, *loop._ready)  # noqa: SLF001
        if not h.cancelled()
        and isinstance(getattr(h._callback, "__self__", None), letture.Sentinella)  # noqa: SLF001
    ]


async def _vmc_con_ping_in_corso(hass: HomeAssistant, *, fermo: bool = False):
    """Integrazione vera (banco del passaggio), Ping vero fino a ``_ping_icmp``; il ping del
    giro resta senza risposta (VMC spenta), con ``fermo`` Home Assistant resta fermo 0,8 s
    durante il primo tentativo. Restituisce i patch, la voce, il Ping, il compito della
    lettura in corso e lo stato dei tentativi (prova a4, test_a4_sentinella)."""
    from tests.nativa.passaggio.banco import ClientFinto, aggiungi_e_avvia, senza_rete, voce

    ClientFinto.istanze.clear()
    stato = {"spenta": False, "tentativi": 0}

    async def ping(_host: str) -> bool:
        if stato["spenta"]:
            stato["tentativi"] += 1
            if fermo and stato["tentativi"] == 1:
                await asyncio.sleep(0.01)
                _ferma_home_assistant(0.8)
            await asyncio.sleep(3600)  # nessuna risposta: scade il tetto di raggiungibile
        return True

    pila = senza_rete()
    pila.enter_context(patch.object(letture, "_ping_icmp", ping))
    pila.enter_context(patch.object(letture.LetturaPing, "_async_update_data", ORIGINALE))
    assert await async_setup_component(hass, "homeassistant", {})
    una = voce("master")
    await aggiungi_e_avvia(hass, [una])
    coord = una.runtime_data.vmc.vmc.ping
    stato["spenta"] = True
    coord._scatta()  # giro del Ping: lettura in background
    await asyncio.sleep(1.0)
    compiti = [t for t in hass._background_tasks if t.get_name().startswith("VMC ping")]  # noqa: SLF001
    assert len(compiti) == 1
    assert coord._sentinella is not None and len(_timer_sentinella(hass)) == 1
    return pila, una, coord, compiti[0], stato


@pytest.mark.parametrize("expected_lingering_timers", [True])
@pytest.mark.parametrize("fermo", [False, True])
@pytest.mark.parametrize("modo", ["scarico", "rimozione"])
async def test_scarico_e_rimozione_fermano_lettura_e_sentinella(
    hass: HomeAssistant, modo: str, fermo: bool
) -> None:
    """Scaricando o togliendo la VMC durante un controllo del Ping (anche dopo un blocco),
    la lettura in corso si annulla subito: nessun battito della Sentinella e nessun ping
    dopo. FALLISCE sulla 10.3.6: la lettura (con la Sentinella che batte ogni 0,25 s)
    continua dopo lo scarico fino alla fine (4 s, 9 s con la ripetizione)."""
    pila, una, coord, compito, stato = await _vmc_con_ping_in_corso(hass, fermo=fermo)
    with pila:
        if modo == "scarico":
            assert await hass.config_entries.async_unload(una.entry_id)
        else:
            await hass.config_entries.async_remove(una.entry_id)
        await asyncio.sleep(0.3)
        assert compito.cancelled()
        assert _timer_sentinella(hass) == []
        assert coord._sentinella is None and not coord._ripetendo
        tentativi = stato["tentativi"]
        await asyncio.sleep(6.0)
        assert stato["tentativi"] == tentativi
        assert _timer_sentinella(hass) == []


@pytest.mark.parametrize("expected_lingering_timers", [True])
async def test_pulizia_annullamento_e_arresto(hass: HomeAssistant) -> None:
    """Annullando il compito della lettura la Sentinella si ferma subito; all'arresto di
    Home Assistant nessun timer resta."""
    pila, _una, coord, compito, _stato = await _vmc_con_ping_in_corso(hass)
    with pila:
        compito.cancel()
        await asyncio.sleep(0.05)
        assert compito.done()
        assert _timer_sentinella(hass) == []
        assert coord._sentinella is None and not coord._ripetendo
        coord._scatta()
        await asyncio.sleep(0.5)
        assert len(_timer_sentinella(hass)) == 1
        await hass.async_stop(force=True)
        assert _timer_sentinella(hass) == []
        assert coord._sentinella is None


async def test_giro_della_voce_fermato_con_la_voce(hass: HomeAssistant) -> None:
    """Un coordinatore con la sua voce: la lettura del giro è un compito della voce, e
    ``ferma_periodica`` la annulla (anche chiamata due volte)."""
    from pytest_homeassistant_custom_component.common import MockConfigEntry

    una = MockConfigEntry(domain="vmc_master", data={})
    una.add_to_hass(hass)

    async def prova(_host: str) -> bool:
        await asyncio.sleep(3600)
        return True

    coord = letture.LetturaPing(hass, una, "192.0.2.1", prova)
    coord._scatta()  # il giro: prossimo giro programmato e lettura in background
    await asyncio.sleep(0.3)
    (compito,) = coord._compiti
    assert compito in una._background_tasks  # noqa: SLF001
    coord.ferma_periodica()
    coord.ferma_periodica()
    await asyncio.sleep(0.05)
    assert compito.cancelled()
    assert not coord._compiti and coord._prossimo is None


async def test_giro_fermato_durante_la_ripetizione(
    hass: HomeAssistant, caplog: pytest.LogCaptureFixture
) -> None:
    """Il giro fermato (VMC scaricata) durante una ripetizione chiesta da fuori: il
    tentativo in corso finisce, nessuna altra ripetizione e la lettura rimandata non parte.
    FALLISCE sulla 10.3.6 (4 tentativi)."""
    caplog.set_level(logging.DEBUG, logger=letture.__name__)
    chiamate: list[int] = []

    async def prova(_host: str) -> bool:
        chiamate.append(1)
        await asyncio.sleep(0.01)
        if len(chiamate) == 2:
            hass.async_create_task(coord.lettura_con_blocco())  # giro: rimandato
            coord.ferma_periodica()  # VMC scaricata
        _ferma_home_assistant()  # fermo fino alla fine di ogni tentativo
        return False

    coord = letture.LetturaPing(hass, None, "192.0.2.1", prova)
    coord.data = letture.ON_LINE
    await coord.lettura_con_blocco()
    await hass.async_block_till_done()
    assert len(chiamate) == 2
    assert coord.data == letture.OFF_LINE
    assert "parte adesso" not in caplog.text


# --------------------------------------------------------- concorrenza e costo
async def test_costo_battiti(hass: HomeAssistant) -> None:
    """Battiti della Sentinella: 7 o 8 per un Ping di 2 s con Home Assistant puntuale,
    nessuno per una lettura di 0,05 s (prova a4). Con il computer carico un battito in
    ritardo di più di ``PASSO_RIPARTENZA`` fa guardare la Sentinella ogni 0,05 s finché un
    battito torna puntuale: allora i battiti possono essere di più."""
    battiti = {"n": 0, "in_ritardo": 0}
    vero = letture.Sentinella._batte
    # la 10.3.6 non ha PASSO_RIPARTENZA: lì un battito in ritardo non aggiunge battiti
    ripartenza = getattr(letture, "PASSO_RIPARTENZA", float("inf"))

    def conta(self) -> None:
        battiti["n"] += 1
        if self._loop.time() - self._atteso > ripartenza:
            battiti["in_ritardo"] += 1
        vero(self)

    async def ping(_host: str) -> bool:
        await asyncio.sleep(2.0)
        return True

    with patch.object(letture.Sentinella, "_batte", conta):
        coord = letture.LetturaPing(hass, None, "127.0.0.1", ping)
        await coord.async_refresh()
        per_ping, in_ritardo = battiti["n"], battiti["in_ritardo"]
        battiti["n"] = 0
        async with VmcFinta(ritardo=0.05) as vmc:
            tcp = letture.LetturaTCP(
                hass, None, ClientVMC("127.0.0.1", vmc.porta), letture.LETTURE_TCP[0]
            )
            await tcp.async_refresh()
    assert per_ping in (7, 8) or in_ritardo, (per_ping, in_ritardo)
    assert battiti["n"] == 0


async def test_concorrenza_durante_la_ripetizione(
    hass: HomeAssistant, caplog: pytest.LogCaptureFixture
) -> None:
    """Durante la ripetizione di VMGH? un aggiornamento manuale aspetta (le letture non si
    sovrappongono mai), il giro si rimanda senza «più lunga» e non riparte (la ripetizione
    riesce), un comando alla VMC passa fra un tentativo e l'altro (prova a4)."""
    caplog.set_level(logging.DEBUG, logger=letture.__name__)
    async with VmcFinta(ritardo=0.05) as vmc:
        client = ClientVMC("127.0.0.1", vmc.porta, attesa=0.3)
        coord = letture.LetturaTCP(hass, None, client, letture.LETTURE_TCP[0])
        await coord.async_refresh()
        vmc.ricevuti.clear()
        vero = client.interroga
        in_volo = {"ora": 0, "max": 0, "n": 0}

        async def interroga(richiesta: str) -> str:
            in_volo["n"] += 1
            in_volo["ora"] += 1
            in_volo["max"] = max(in_volo["max"], in_volo["ora"])
            try:
                if in_volo["n"] == 1:
                    await asyncio.sleep(0.01)
                    _ferma_home_assistant(0.8)
                    raise ErroreVMC("attesa scaduta col blocco")
                await asyncio.sleep(0.4)  # la ripetizione dura 0,4 s
                return await vero(richiesta)
            finally:
                in_volo["ora"] -= 1

        with patch.object(client, "interroga", interroga):
            periodica = hass.async_create_task(coord.lettura_con_blocco())
            await asyncio.sleep(0.9)  # dopo il blocco, ripetizione in corso
            assert coord._ripetendo
            manuale = hass.async_create_task(coord.async_refresh())  # update_entity
            giro = hass.async_create_task(coord.lettura_con_blocco())  # giro puntuale
            comando = hass.async_create_task(client.comanda("VMWH0000002"))
            await asyncio.gather(periodica, manuale, giro, comando)
        assert in_volo["max"] == 1
        assert in_volo["n"] == 3  # 1° tentativo, ripetizione, aggiornamento manuale
        assert "più lunga" not in caplog.text
        assert "Error fetching" not in caplog.text
        assert "rimandata: la lettura in corso si ripete" in caplog.text
        assert coord.last_update_success
        assert vmc.ricevuti[0] == b"VMWH0000002\n"  # il comando passa prima della ripetizione


async def test_ping_manuale_durante_la_ripetizione_rimandato(
    hass: HomeAssistant, caplog: pytest.LogCaptureFixture
) -> None:
    """Il Ping chiesto a mano (update_entity) durante una ripetizione si rimanda senza
    avviso; la ripetizione riesce (ON-Line) e la lettura rimandata non serve più.
    FALLISCE sulla 10.3.6 (lettura saltata, «saltata: Home Assistant è rimasto fermo»)."""
    caplog.set_level(logging.DEBUG, logger=letture.__name__)
    chiamate: list[int] = []

    async def prova(_host: str) -> bool:
        chiamate.append(1)
        if len(chiamate) == 1:
            await asyncio.sleep(0.01)
            _ferma_home_assistant(0.8)
            return False
        await asyncio.sleep(0.5)
        return True

    coord = letture.LetturaPing(hass, None, "192.0.2.1", prova)
    coord.data = letture.ON_LINE
    lettura = hass.async_create_task(coord.lettura_con_blocco())
    await asyncio.sleep(0.9)
    assert coord._ripetendo
    await coord.aggiorna_per_entita()  # update_entity sul sensore del Ping
    await lettura
    assert coord.data == letture.ON_LINE
    assert len(chiamate) == 2
    assert "più lunga" not in caplog.text
    assert "rimandata: la lettura in corso si ripete" in caplog.text
    assert "parte adesso" not in caplog.text


async def test_lettura_rimandata_parte_se_la_ripetizione_non_riesce(
    hass: HomeAssistant, caplog: pytest.LogCaptureFixture
) -> None:
    """VMGH?: il primo tentativo va a vuoto con Home Assistant fermo fino alla fine, la
    ripetizione va a vuoto con Home Assistant che gira; il giro arrivato durante la
    ripetizione parte appena questa finisce e legge la VMC tornata.
    FALLISCE sulla 10.3.6 (giro saltato: 2 letture, sensore non disponibile)."""
    caplog.set_level(logging.DEBUG, logger=letture.__name__)
    chiamate: list[int] = []

    async def interroga(_richiesta: str) -> str:
        chiamate.append(1)
        await asyncio.sleep(0.01)
        if len(chiamate) == 1:
            _ferma_home_assistant()
            raise ErroreVMC("attesa scaduta col blocco")
        if len(chiamate) == 2:
            await asyncio.sleep(0.3)
            raise ErroreVMC("VMC spenta")
        return VMGH

    client = ClientVMC("127.0.0.1")
    coord = letture.LetturaTCP(hass, None, client, letture.LETTURE_TCP[0])
    with patch.object(client, "interroga", interroga):
        lettura = hass.async_create_task(coord.lettura_con_blocco())
        await asyncio.sleep(0.9)
        assert coord._ripetendo
        await coord.lettura_con_blocco()  # giro durante la ripetizione: rimandato
        await lettura
    assert len(chiamate) == 3
    assert coord.last_update_success and coord.data == VMGH
    assert "rimandata durante la ripetizione: parte adesso" in caplog.text


# ------------------------------------------------------------------- T1: testi
def _spazi(testo: str) -> str:
    return " ".join(testo.split())


FRASE_10_3_7 = (
    "Se Home Assistant resta fermo (per esempio con la memoria del computer piena) fino alla"
    " fine dell'attesa della risposta, o durante un controllo del Ping così a lungo da non"
    " lasciar finire i 3 ping, si ripete subito solo la lettura o il controllo non riuscito,"
    " fino a 3 volte se Home Assistant si ferma ancora (poi OFF-Line o l'errore compaiono lo"
    " stesso); un blocco più breve, a metà attesa, non fa ripetere niente. Così un blocco di"
    " Home Assistant da solo non rende la VMC"
    " OFF-Line e non scrive errori nel registro; con la VMC davvero spenta, OFF-Line e"
    " l'errore arrivano dopo la ripetizione."
)
FRASE_10_3_4 = (
    "mentre una lettura o un controllo del Ping è in corso, la lettura o il controllo si"
    " ripete subito"
)


def test_testo_timer_lettura_dati_vmc() -> None:
    """Voce 1 del Pannello Informazioni, sottomenu «Timer Lettura Dati VMC»: la frase della
    10.3.7 dice quando si ripete, solo quale lettura, fino a quante volte e che cosa succede
    se Home Assistant si ferma ancora, con i numeri del codice; la frase della 10.3.4 («si ripete subito»
    durante qualsiasi lettura in corso) non c'è più in nessun file. Dalla 10.3.11 i README
    spiegano la ripetizione con una frase sola come la voce 1 (release 10.3.7: «README:
    stesse spiegazioni»; nota T2-README dell'audit a1; la frase sui tempi del Ping vale con
    Home Assistant che gira).
    FALLISCE sulla 10.3.6 (frase della 10.3.4)."""
    assert (letture.RIPETIZIONI_FERMO, letture.PING_TENTATIVI) == (3, 3)
    scheda = _spazi(
        (RADICE / "custom_components/vmc_master/nativa/scheda_nativa.txt").read_text(
            encoding="utf-8"
        )
    )
    assert scheda.count(FRASE_10_3_7) == 1
    sorgenti = [
        RADICE / "custom_components/vmc_master/nativa/scheda_nativa.txt",
        RADICE / "tests/nativa/scheda/traduci_scheda.py",
        RADICE / "tests/nativa/scheda/modifiche_scheda.csv",
        RADICE / "README.md",
        RADICE / ".github/README.md",
    ]
    for percorso in sorgenti:
        testo = _spazi(percorso.read_text(encoding="utf-8").replace('"\n        "', ""))
        assert FRASE_10_3_4 not in testo, percorso.name
    for percorso in sorgenti[3:]:
        testo = percorso.read_text(encoding="utf-8")
        assert testo.count("si ripete subito") == testo.count("repeated at once") == 1
        assert testo.count("si ripete subito solo la lettura o il controllo non riuscito") == 1
        assert testo.count("only the failed read or check is repeated at once") == 1
        for frase in (
            "OFF-Line compare circa 5 secondi dopo l'inizio del controllo",
            "OFF-Line appears about 5 seconds after the check starts",
        ):
            assert testo.count(frase) == 1, (percorso.name, frase)
