"""10.3.11: letture e Ping con due blocchi di Home Assistant vicini (audit della 10.3.9, a1: N1).

Dalla 10.3.7 una lettura non riuscita si ripete solo se il blocco di Home Assistant può aver
fatto perdere la risposta (``Sentinella.coperta``, per il Ping anche ``LetturaPing.ritardato``).
La 10.3.7 contava la «seconda metà» dall'inizio della lettura e rifaceva il ping della VMC
accesa solo sui blocchi visti dalla Sentinella. Due casi restavano fuori:

- lettura TCP: Home Assistant fermo durante il collegamento, libero un attimo (la richiesta
  parte lì), di nuovo fermo fino alla fine dell'attesa della risposta: la VMC accesa risponde
  durante il secondo blocco, l'attesa scade prima che Home Assistant legga la risposta, il
  tratto libero cade nella seconda metà della lettura e la lettura non si ripeteva: «Error
  fetching» e sensore non disponibile con la VMC accesa. Dalla 10.3.11 la seconda metà si conta
  dall'inizio dell'attesa scaduta: la lettura TCP segna il collegamento e l'invio della
  richiesta (``client.INIZIO_ATTESA`` → ``Sentinella.attesa``);
- Ping: un blocco di circa 0,26 s fra due battiti (la Sentinella non lo vede) vicino a un
  blocco visto e al tetto di 5 s: il terzo ping della VMC accesa finiva dopo il tetto anche se il
  ping rifatto sui blocchi visti finiva in tempo: OFF-Line falso. Dalla 10.3.11 il ping si rifà
  anche con un blocco non visto (al più ``BLOCCO_NON_VISTO`` s) in uno qualsiasi dei 3 ping.

Le prove con «FALLISCE sulla 10.3.10» falliscono sulla base 161236c (10.3.10 con le altre correzioni
della 10.3.11; letture.py e client.py uguali alla 10.3.7) e passano dalla 10.3.11 (``-p no:cacheprovider``; in tests/nativa la rete
delle prove è vera). Home Assistant fermo è vero (``time.sleep`` dentro il ciclo degli eventi);
le prove di classe usano i modelli e l'orologio finto di test_v1037_letture.py con la
Sentinella vera; il modello della lettura TCP segna le attese come ``ClientVMC.interroga``
(``client._inizio_attesa``: sulla 10.3.10 non c'è e il modello misura come allora).

In fondo la riga del «Timer Lettura Dati VMC» dei due README (IT ed EN), che spiega la
ripetizione come la voce 1 della scheda (nota T2-README dell'audit a1).
"""

from __future__ import annotations

import asyncio
import logging
import random
import time
from pathlib import Path
from unittest.mock import patch

import pytest
from homeassistant.core import HomeAssistant

import custom_components.vmc_master  # noqa: F401  # prima delle fixture (vedi conftest)
from custom_components.vmc_master.nativa import client as modulo_client
from custom_components.vmc_master.nativa import letture
from custom_components.vmc_master.nativa.client import ClientVMC
from tests.nativa.test_v1034_letture_fermo import VMGH
from tests.nativa.test_v1037_letture import (
    EPS_RISPOSTE,
    LATENZE_TCP,
    _blocchi_a_caso,
    _occupato,
    _Orologio,
    _ping_acceso,
    _ripete_ping,
    _sentinella,
    _sentinella_finta,
    _VmcInUnAltroThread,
)

pytestmark = pytest.mark.usefixtures("socket_enabled")


# ------------------------------------------------------------------- modelli (10.3.11)
def _segna_attesa() -> None:
    """Come ``ClientVMC.interroga``: parte un'attesa della lettura (sulla 10.3.10: niente)."""
    getattr(modulo_client, "_inizio_attesa", lambda: None)()


def _sentinella_tcp(
    blocchi: list[tuple[float, float]], fine: float, invio: float
) -> letture.Sentinella:
    """La Sentinella vera di una lettura TCP con Home Assistant fermo nei ``blocchi``: il
    collegamento parte all'inizio, la richiesta a ``invio`` (0: mai, il collegamento non è
    riuscito), la lettura finisce a ``fine`` (o alla fine del blocco che la copre)."""
    orologio = _Orologio(blocchi)
    sentinella = letture.Sentinella(orologio)  # type: ignore[arg-type]
    with sentinella:
        _segna_attesa()
        if invio:
            orologio.gira(invio)
            _segna_attesa()
        orologio.gira(fine)
    return sentinella


def _tcp_acceso(
    blocchi: list[tuple[float, float]], latenza: float
) -> tuple[float, float] | None:
    """La lettura TCP vera (ClientVMC, attesa di 3 s per fase) di una VMC accesa che
    risponde dopo ``latenza`` s: l'istante in cui finisce senza risposta e l'invio della
    richiesta (0 se scade l'attesa del collegamento), o None se la risposta si legge."""
    orologio = _Orologio(blocchi)
    collegata = orologio.libero(0.005)
    if orologio.libero(3.0) <= collegata:
        return orologio.libero(3.0), 0.0
    risposta = orologio.libero(collegata + latenza)
    scaduta = orologio.libero(collegata + 3.0)
    return (scaduta, collegata) if scaduta <= risposta else None


def _unisci(grezzi: list[tuple[float, float]], cifre: int = 3) -> list[tuple[float, float]]:
    uniti: list[tuple[float, float]] = []
    for inizio, fine in sorted(grezzi):
        if uniti and inizio <= uniti[-1][1]:
            uniti[-1] = (uniti[-1][0], max(fine, uniti[-1][1]))
        else:
            uniti.append((inizio, fine))
    return [(round(a, cifre) or 10**-cifre, round(b, cifre)) for a, b in uniti]


def _due_blocchi(caso: random.Random) -> list[tuple[float, float]]:
    """Home Assistant fermo a lungo, libero un attimo, di nuovo fermo a lungo (prova a1)."""
    a0 = round(caso.uniform(0.0, 0.004), 3)
    a1 = round(caso.uniform(0.5, 4.5), 3)
    libero = round(caso.uniform(0.06, 0.6), 3)
    b1 = round(a1 + libero + caso.uniform(0.5, 4.5), 3)
    return [(a0 or 0.001, a1), (round(a1 + libero, 3), b1)]


def _con_blocchi_brevi(caso: random.Random) -> list[tuple[float, float]]:
    """Da 1 a 3 blocchi lunghi (visti) e da 1 a 6 blocchi di 0,2-0,3 s, che la Sentinella
    può non vedere se cadono fra due battiti."""
    grezzi = []
    for _ in range(caso.choice([1, 2, 3])):
        inizio = caso.uniform(0, 5)
        grezzi.append((inizio, inizio + caso.uniform(0.5, 3.5)))
    for _ in range(caso.choice([1, 2, 3, 4, 6])):
        inizio = caso.uniform(0, 5.5)
        grezzi.append((inizio, inizio + caso.uniform(0.2, 0.3)))
    return _unisci(grezzi)


def _fitti(caso: random.Random) -> list[tuple[float, float]]:
    """Da 0 a 2 blocchi lunghi e blocchi brevi (0,15-0,3 s) fitti fino alla fine del
    controllo, con tratti liberi di 1-60 millesimi o di 0,2-0,9 s."""
    grezzi = []
    for _ in range(caso.choice([0, 1, 2])):
        inizio = caso.uniform(0, 4.5)
        grezzi.append((inizio, inizio + caso.uniform(0.5, 2.5)))
    inizio = caso.uniform(0, 1.5)
    while inizio < 5.5:
        lungo = caso.uniform(0.15, 0.3)
        grezzi.append((inizio, inizio + lungo))
        inizio += lungo + caso.choice([caso.uniform(0.001, 0.06), caso.uniform(0.2, 0.9)])
    return _unisci(grezzi, 4)


# ------------------------------------------------------------- TCP, due blocchi vicini
@pytest.mark.parametrize(("a", "b"), [(2.97, 6.00), (2.98, 6.02), (2.99, 6.04)])
async def test_tcp_due_blocchi_vmc_accesa_si_ripete(
    hass: HomeAssistant, caplog: pytest.LogCaptureFixture, a: float, b: float
) -> None:
    """VMC vera in un altro thread che risponde dopo 0,3 s, ClientVMC vero (3 s per fase).
    Home Assistant fermo da 0 ad ``a`` s (il collegamento finisce alla fine del blocco, prima
    che scada la sua attesa), libero 0,12 s (la richiesta parte lì), fermo fino a ``b`` s,
    oltre la fine dell'attesa della risposta: la risposta arriva durante il secondo blocco e
    l'attesa scade prima che Home Assistant la legga. La Sentinella vede 2 blocchi e un
    istante libero dopo l'invio, ma nella prima metà dell'attesa partita con l'invio:
    ``coperta``, la lettura si ripete e riesce (prova a1, test_a1_due_blocchi).
    FALLISCE sulla 10.3.10: tratto libero nella seconda metà della lettura (contata
    dall'inizio), nessuna ripetizione, «Error fetching» con la VMC accesa."""
    caplog.set_level(logging.DEBUG, logger=letture.__name__)
    loop = hass.loop
    sentinelle: list[letture.Sentinella] = []
    vera_uscita = letture.Sentinella.__exit__

    def uscita(self, *argomenti):
        vera_uscita(self, *argomenti)
        sentinelle.append(self)

    with _VmcInUnAltroThread(0.3) as vmc:
        client = ClientVMC("127.0.0.1", vmc.porta)
        coord = letture.LetturaTCP(hass, None, client, letture.LETTURE_TCP[0])
        await coord.async_refresh()
        assert coord.last_update_success
        vmc.richieste = 0
        vero = client._collega
        collegamenti: list[float] = []

        async def collega():
            t = loop.time()
            collegamenti.append(t)
            if len(collegamenti) == 1:  # i due blocchi solo nel primo tentativo
                loop.call_soon(time.sleep, a)
                loop.call_at(t + a + 0.12, time.sleep, b - a - 0.12)
            return await vero()

        with (
            patch.object(client, "_collega", collega),
            patch.object(letture.Sentinella, "__exit__", uscita),
        ):
            await coord.async_refresh()
        await asyncio.sleep(0.5)
    prima = sentinelle[0]
    attesa = getattr(prima, "_attesa", prima.inizio) - prima.inizio
    print(
        f"\nA={a} B={b}: riuscita {coord.last_update_success}, richieste {vmc.richieste},"
        f" blocchi {[(round(x - prima.inizio, 2), round(y - prima.inizio, 2)) for x, y in prima.blocchi]},"
        f" attesa da {round(attesa, 2)} s, coperta {prima.coperta}"
    )
    assert coord.last_update_success, "errore falso: VMC accesa, solo Home Assistant fermo"
    assert vmc.richieste == 2
    assert prima.coperta and len(prima.blocchi) == 2
    assert a - 0.01 <= attesa <= a + 0.1  # l'invio, dopo il primo blocco
    assert "Error fetching" not in caplog.text


# ------------------------------------------------- Ping, blocco breve non visto vicino al tetto
async def test_ping_blocco_breve_non_visto_si_ripete(hass: HomeAssistant) -> None:
    """Il caso trovato con i modelli del repository (prova a1, cerca_classe.py, seme 2), con
    il ciclo vero: Home Assistant fermo 0,604-3,722 s, 4,386-4,7 s e 4,765-5,029 s dall'inizio
    del controllo; VMC accesa che risponde in 50 ms (tempi di icmplib: 3 ping, 1 s di pausa)
    sotto il tetto vero di 5 s di ``raggiungibile``. Il terzo ping cade nel blocco breve, che la
    Sentinella non vede (finisce entro ``PASSO_RIPARTENZA`` dal battito): il tetto scade prima
    della fine del ping. Rifatto sui blocchi visti con il terzo ping che aspetta anche
    ``BLOCCO_NON_VISTO``, il ping della VMC accesa non finisce entro il tetto: si ripete, ON-Line.
    FALLISCE sulla 10.3.10: il ping rifatto finisce a 4,975 s, entro il tetto: OFF-Line falso."""
    loop = hass.loop
    controlli: list[float] = []
    sentinelle: list[letture.Sentinella] = []
    vera_uscita = letture.Sentinella.__exit__
    vero_ingresso = letture.Sentinella.__enter__

    def ingresso(self):
        t = loop.time()
        risultato = vero_ingresso(self)
        if not sentinelle and not controlli:
            for inizio, fine in ((0.604, 3.722), (4.386, 4.7), (4.765, 5.029)):
                loop.call_at(t + inizio, time.sleep, fine - inizio)
        return risultato

    def uscita(self, *argomenti):
        vera_uscita(self, *argomenti)
        sentinelle.append(self)

    async def ping_icmp(_host: str) -> bool:  # i tempi di icmplib.async_ping(count=3, interval=1)
        controlli.append(loop.time())
        for n in range(letture.PING_TENTATIVI):
            if n:
                await asyncio.sleep(letture.PING_PAUSA)
            await asyncio.sleep(0.05)  # risposta della VMC accesa
        return True

    with (
        patch.object(letture, "_ping_icmp", ping_icmp),
        patch.object(letture.Sentinella, "__enter__", ingresso),
        patch.object(letture.Sentinella, "__exit__", uscita),
    ):
        coord = letture.LetturaPing(hass, None, "192.0.2.1")
        coord.data = letture.ON_LINE
        await coord.async_refresh()
    prima = sentinelle[0]
    visti = [(round(x - prima.inizio, 2), round(y - prima.inizio, 2)) for x, y in prima.blocchi]
    print(f"\nesito {coord.data}, controlli {len(controlli)}, blocchi visti {visti}")
    assert coord.data == letture.ON_LINE, "OFF-Line falso: VMC accesa, solo Home Assistant fermo"
    assert len(controlli) == 2
    assert not prima.coperta  # libero anche nella seconda metà: è il ping rifatto
    assert len(prima.blocchi) == 2  # il blocco breve non si vede


# --------------------------------------------------------- Sentinella.attesa (10.3.11)
def test_costante_blocco_non_visto() -> None:
    """Il blocco più lungo che la Sentinella può non vedere: un passo più il ritardo di un
    battito puntuale."""
    assert letture.BLOCCO_NON_VISTO == pytest.approx(0.3)
    # un blocco di 0,3 s subito dopo un battito non si vede, uno di poco più lungo sì
    assert _sentinella([(0.2501, 0.5499)], 2.0).blocchi == []
    assert _sentinella([(0.2501, 0.56)], 2.0).blocchi != []


@pytest.mark.parametrize(
    ("invio", "coperta"),
    [
        (0.0, False),  # nessun invio: dal collegamento, libero a 3,2 s, oltre la metà (3,0)
        (2.9, True),  # dall'invio a 2,9 s: libero a 3,2 s, nella prima metà (fino a 4,45)
    ],
)
def test_coperta_dall_inizio_dell_attesa(invio: float, coperta: bool) -> None:
    """Due blocchi lunghi (0,1-2,9 s e 3,3-6 s) e un tratto libero fra i due: ``coperta``
    conta la seconda metà dall'ultima attesa partita (il collegamento, poi l'invio della
    richiesta), non dall'inizio della lettura.
    FALLISCE sulla 10.3.10 (caso con l'invio: seconda metà dall'inizio della lettura)."""
    sentinella = _sentinella_tcp([(0.1, 2.9), (3.3, 6.0)], 6.0, invio)
    assert [(round(x, 2), round(y, 2)) for x, y in sentinella.blocchi] == [
        (0.0, 2.95),
        (3.2, 6.0),
    ]
    assert sentinella.fermo
    assert sentinella.coperta is coperta


def test_inizio_attesa_solo_dentro_la_sentinella() -> None:
    """``client.INIZIO_ATTESA`` vale la Sentinella solo dentro ``with``: fuori (comandi,
    letture senza Sentinella) non segna niente; due Sentinelle una dentro l'altra si
    ritrovano ognuna la sua."""
    assert modulo_client.INIZIO_ATTESA.get() is None
    modulo_client._inizio_attesa()  # nessuno la misura: niente
    orologio = _Orologio([])
    esterna = letture.Sentinella(orologio)  # type: ignore[arg-type]
    interna = letture.Sentinella(orologio)  # type: ignore[arg-type]
    with esterna:
        orologio.gira(0.3)
        with interna:
            orologio.gira(0.6)
            modulo_client._inizio_attesa()
        orologio.gira(0.9)
        modulo_client._inizio_attesa()
    assert modulo_client.INIZIO_ATTESA.get() is None
    assert (interna._attesa, esterna._attesa) == (0.6, 0.9)


async def test_lettura_tcp_segna_collegamento_e_invio(hass: HomeAssistant) -> None:
    """La lettura TCP vera segna l'inizio del collegamento e l'invio della richiesta: con un
    comando in corso (il lucchetto della VMC) il collegamento parte dopo il comando. Un
    comando non segna niente."""
    loop = hass.loop
    segnati: list[float] = []
    vera = letture.Sentinella.attesa

    def attesa(self) -> None:
        segnati.append(round(loop.time() - self.inizio, 1))
        vera(self)

    with _VmcInUnAltroThread(0.0) as vmc:
        client = ClientVMC("127.0.0.1", vmc.porta)
        coord = letture.LetturaTCP(hass, None, client, letture.LETTURE_TCP[0])
        with patch.object(letture.Sentinella, "attesa", attesa):
            async with client._lucchetto:  # un comando in corso per 0,4 s
                lettura = hass.async_create_task(coord.async_refresh())
                await asyncio.sleep(0.4)
            await lettura
            assert await client.comanda("VMWH0000002") == VMGH
    assert coord.last_update_success and coord.data == VMGH
    assert segnati == [0.4, 0.4]


# ------------------------------------------------ ping rifatto con un blocco non visto
@pytest.mark.parametrize(
    ("blocchi", "fine", "ripete"),
    [
        # il caso del Ping qui sopra: senza il blocco non visto il terzo ping finiva a 4,975 s
        ([(0.501, 3.775), (4.277, 4.751)], 5.029, True),
        # un blocco non visto dopo il secondo ping (rifatto a 2 s) sposta il terzo ping da 3,1
        # a 3,4 s, dentro il blocco visto 3,25-5,1 s che copre il tetto (libero anche nella
        # seconda metà: non è ``coperta``)
        ([(0.5, 2.0), (3.25, 5.1)], 5.1, True),
        # un blocco di 3 s che comincia 0,44 s dopo l'inizio del controllo (visto dal battito
        # in tempo di 0,25 s): un blocco non visto nel primo ping finisce prima di 0,25 s, la
        # VMC accesa finisce in tempo e il controllo non si ripete (simulatore con rete vera,
        # famiglia «misto», scenario 03: VMC spenta e Home Assistant fermo 3 s; lo scenario 05
        # è in test_misto_05_stessa_vista_di_un_ping_perso)
        ([(0.25, 3.437)], 5.0, False),
        # un blocco di 1 s a metà controllo: la VMC accesa finisce comunque in tempo
        ([(1.0, 2.05)], 5.0, False),
        # un blocco di 1,5 s lontano dal terzo ping (circa 2,2 s): per spostarlo lì servono
        # due blocchi non visti, la VMC accesa finisce in tempo
        ([(3.15, 4.65)], 5.0, False),
        # Home Assistant occupato a tratti (0,6 s fermo, 0,15 s libero): finisce in tempo
        (
            [(0.0, 0.8), (0.8, 1.55), (1.55, 2.3), (2.3, 3.05), (3.05, 3.8), (3.8, 4.55)]
            + [(4.55, 5.3)],
            5.3,
            False,
        ),
    ],
)
def test_ping_rifatto_con_un_blocco_non_visto(
    blocchi: list[tuple[float, float]], fine: float, ripete: bool
) -> None:
    """``LetturaPing.ritardato``: il ping della VMC accesa rifatto sui blocchi visti anche con
    un blocco non visto (``BLOCCO_NON_VISTO``) in uno qualsiasi dei 3 ping, finito prima del
    blocco visto che segue.
    FALLISCE sulla 10.3.10 nei primi due casi."""
    ping = letture.LetturaPing.__new__(letture.LetturaPing)
    assert ping.ritardato(_sentinella_finta(0.0, fine, blocchi)) is ripete


def test_misto_05_stessa_vista_di_un_ping_perso() -> None:
    """Simulatore con rete vera, famiglia «misto»: VMC spenta, Home Assistant fermo 3 s da 1,44 s
    dopo l'inizio del controllo (scenario 05) o da 0,44 s (scenario 03). Nello scenario 05 la
    Sentinella vede lo stesso blocco (1,25-4,49 s) di un caso in cui la VMC accesa perde il ping:
    un blocco non visto fino a 0,25 s (finisce sul battito, che resta puntuale) sposta la risposta
    del primo ping a 0,25 s, il secondo ping parte a 1,25 s e la sua risposta cade nel blocco vero,
    cominciato subito dopo il battito; il terzo ping parte dopo il tetto: OFF-Line falso. Il
    controllo si ripete (dalla 10.3.11 anche con la VMC spenta: OFF-Line 5 s dopo, perché un
    blocco può averlo fatto fallire); nello scenario 03 una VMC accesa non può perdere il ping e
    il controllo non si ripete, come nella 10.3.10.
    FALLISCE sulla 10.3.10 (il caso con il blocco non visto non si ripete: OFF-Line falso)."""
    spenta_05 = _sentinella([(1.439, 4.439)], letture.PING_DURATA + 1)
    accesa = [(0.0005, 0.25), (1.2501, 4.439)]
    vista_accesa = _sentinella(accesa, letture.PING_DURATA + 1)
    assert spenta_05.blocchi == vista_accesa.blocchi
    assert [(round(a, 3), round(b, 3)) for a, b in spenta_05.blocchi] == [(1.25, 4.489)]
    assert all(_ping_acceso(accesa, risposta) for risposta in EPS_RISPOSTE)
    assert not any(_ping_acceso([(1.439, 4.439)], risposta) for risposta in EPS_RISPOSTE)
    assert _ripete_ping(vista_accesa) and _ripete_ping(spenta_05)
    spenta_03 = _sentinella([(0.439, 3.439)], letture.PING_DURATA + 1)
    assert [(round(a, 3), round(b, 3)) for a, b in spenta_03.blocchi] == [(0.25, 3.489)]
    assert not _ripete_ping(spenta_03)


# ------------------------------------------------------------------- classe intera
def test_classe_due_blocchi_e_blocchi_non_visti() -> None:
    """Classe intera dichiarata dalla 10.3.7 (test_classe_mai_off_line_falso_ne_errore_falso:
    con qualsiasi blocco di Home Assistant che fa perdere la risposta di una VMC accesa la
    lettura si ripete), con il modello TCP che segna le attese come la lettura vera e con le
    serie che la 10.3.7 non provava (seme fisso): 3000 serie a caso come la 10.3.7, 5000 di
    due blocchi lunghi con un tratto libero breve, 10000 di blocchi lunghi con blocchi brevi
    che la Sentinella può non vedere e 5000 di blocchi brevi fitti. Ping con risposte in 5 o 50
    millesimi, TCP con risposte da 5 millesimi a 1 s: ogni risposta persa fa ripetere la
    lettura.
    FALLISCE sulla 10.3.10: 46 letture TCP (tutte nelle serie di due blocchi) e 5 controlli
    del Ping (3 nelle serie con blocchi brevi, 2 in quelle fitte) persi senza ripetizione in
    queste serie."""
    caso = random.Random(10311)
    serie = [_blocchi_a_caso(caso) for _ in range(3000)]
    serie += [_due_blocchi(caso) for _ in range(5000)]
    serie += [_con_blocchi_brevi(caso) for _ in range(10000)]
    serie += [_fitti(caso) for _ in range(5000)]
    perse = {"ping": 0, "tcp": 0}
    mancate: dict[str, list] = {"ping": [], "tcp": []}
    for blocchi in serie:
        ripete_ping = _ripete_ping(_sentinella(blocchi, letture.PING_DURATA + 1))
        for risposta in EPS_RISPOSTE:
            if _ping_acceso(blocchi, risposta):
                perse["ping"] += 1
                if not ripete_ping:
                    mancate["ping"].append((risposta, blocchi))
        for latenza in LATENZE_TCP:
            persa = _tcp_acceso(blocchi, latenza)
            if persa is not None:
                perse["tcp"] += 1
                if not _sentinella_tcp(blocchi, *persa).coperta:
                    mancate["tcp"].append((latenza, blocchi))
    print({tipo: len(casi) for tipo, casi in mancate.items()}, mancate["tcp"][:2])
    assert mancate == {"ping": [], "tcp": []}
    assert perse == {"ping": 13839, "tcp": 12555}  # casi con la risposta persa, tutti ripetuti


def test_vmc_spenta_con_ha_che_gira_occupato_o_fermo_a_meta() -> None:
    """Il rovescio: con la VMC spenta davvero e Home Assistant che gira, occupato a tratti
    (0,6 s fermo, 0,15 s libero, 40 fasi) o fermo 1 s a metà controllo (50 fasi che non
    coprono la fine), né la lettura TCP né il controllo del Ping si ripetono: stessi tempi
    della 10.3.3. Un blocco solo di 0,6, 1 o 1,5 s fa ripetere il controllo del Ping solo se
    copre la fine (il tetto di 5 s), come nella 10.3.10."""
    ping = letture.LetturaPing.__new__(letture.LetturaPing)
    assert not ping.ritardato(_sentinella([], letture.PING_DURATA + 1))
    assert not _sentinella_tcp([], 3.0, 0.0).coperta
    assert not _sentinella_tcp([], 3.005, 0.005).coperta
    for fase in range(40):
        blocchi = _occupato(fase * 0.75 / 40)
        assert not _ripete_ping(_sentinella(blocchi, letture.PING_DURATA + 1)), blocchi
        orologio = _Orologio(blocchi)
        assert not _sentinella_tcp(blocchi, orologio.libero(3.0), 0.0).coperta, blocchi
        invio = orologio.libero(0.005)
        fine = orologio.libero(invio + 3.0)
        assert not _sentinella_tcp(blocchi, fine, invio).coperta, blocchi
    for decimi in range(40):  # blocco di 1 s che finisce entro 4,9 s (prima del tetto)
        blocchi = [(decimi / 10 + 0.001, decimi / 10 + 1.001)]
        assert not _ripete_ping(_sentinella(blocchi, letture.PING_DURATA + 1)), blocchi
    for lungo in (0.6, 1.0, 1.5):
        ripetuti = [
            decimi
            for decimi in range(50)
            if _ripete_ping(
                _sentinella(
                    [(decimi / 10 + 0.001, decimi / 10 + 0.001 + lungo)],
                    letture.PING_DURATA + 1,
                )
            )
        ]
        assert ripetuti == [d for d in range(50) if d / 10 + 0.001 + lungo > 5.0], lungo


# ------------------------------------------------------------------- testi (10.3.11)
RADICE = Path(__file__).resolve().parents[2]
FRASI_IT = (
    "fino alla fine dell'attesa della risposta",
    "così a lungo da non lasciar finire i 3 ping",
    "si ripete subito solo la lettura o il controllo non riuscito, fino a 3 volte",
    "un blocco di Home Assistant da solo non rende la VMC OFF-Line e non scrive errori nel"
    " registro",
    "con la VMC davvero spenta, OFF-Line e l'errore arrivano dopo la ripetizione",
)
FRASI_EN = (
    "until the end of the wait for the reply",
    "long enough not to let the 3 pings finish",
    "only the failed read or check is repeated at once, up to 3 times",
    "a Home Assistant freeze alone does not make the unit OFF-Line or write errors to the log",
    "with the unit really off, OFF-Line and the error come after the repeat",
)


@pytest.mark.parametrize(
    "percorso",
    [RADICE / "README.md", RADICE / ".github" / "README.md"],
    ids=["README", ".github"],
)
def test_readme_spiega_la_ripetizione(percorso: Path) -> None:
    """Release 10.3.7, «Testi»: la voce 1 della scheda (sottomenu «Timer Lettura Dati VMC»)
    spiega quando una lettura si ripete; «README: stesse spiegazioni, in italiano e in
    inglese». Nei due README la riga del «Timer Lettura Dati VMC», IT ed EN, lo dice come la
    voce 1: quando si ripete, fino a 3 volte, e che cosa succede con la VMC davvero spenta.
    FALLISCE sulla 10.3.10 (nota T2-README dell'audit a1: la riga non diceva niente della
    ripetizione)."""
    righe = [
        r
        for r in percorso.read_text(encoding="utf-8").splitlines()
        if "Timer Lettura Dati VMC]" in r
    ]
    assert len(righe) == 2, righe  # IT ed EN
    it, en = righe
    assert [f for f in FRASI_IT if f not in it] == []
    assert [f for f in FRASI_EN if f not in en] == []
