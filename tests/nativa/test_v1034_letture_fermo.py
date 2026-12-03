"""10.3.4: letture con Home Assistant fermo per qualche secondo (registro del 2-3 dicembre 2026).

Il proprietario ha trovato nel registro, la notte fra il 2 e il 3 dicembre 2026, righe
«Error fetching VMC VMGH? … non raggiungibile: nessuna risposta entro 3 secondi» e «Lettura VMC
… più lunga dell'intervallo» su tutte e 3 le VMC nello stesso millesimo di secondo (19:09, 02:07,
04:03, 06:02). Il registro del sistema mostra la causa: il computer di Home Assistant senza
memoria (swap pieno, un componente aggiuntivo chiuso dal kernel) e Home Assistant fermo per
qualche secondo. Le VMC rispondevano, ma le attese della lettura in corso scadevano tutte
insieme appena Home Assistant ripartiva; il ping dava un OFF-Line falso e l'Allerta Black-Out
risultava «Rilevato» per 3-13 secondi.

In tests/nativa, dove la rete delle prove è vera (fuori da lì il ping è sempre OFF-Line,
tests/conftest.py). Qui il blocco di Home Assistant è vero: un ciclo che occupa il processore senza mai cedere il
passo (``_ferma_home_assistant``), come un Home Assistant fermo, con le attese e i margini
ridotti a frazioni di secondo. Le prove controllano che:

- un'attesa scaduta in ritardo si riconosce (``AttesaInRitardo``, ``ErroreVMC.fermo``), una
  scaduta in tempo no;
- la lettura TCP non riuscita solo per il blocco si ripete subito e riesce: niente errore,
  niente sensore non disponibile; un errore vero resta un errore, senza ripetizione;
- il giro arrivato in ritardo che trova la lettura in corso non scrive «più lunga»;
- il ping con il tetto scaduto in ritardo si ripete invece di dare OFF-Line; un ping senza
  risposte nel tempo normale resta OFF-Line, senza ripetizione.
"""

from __future__ import annotations

import asyncio
import logging
import time
from typing import Self
from unittest.mock import patch

import pytest
from homeassistant.core import HomeAssistant

from custom_components.vmc_master.nativa import client as modulo_client
from custom_components.vmc_master.nativa import letture as modulo_letture
from custom_components.vmc_master.nativa.client import (
    AttesaInRitardo,
    ClientVMC,
    ErroreVMC,
    entro,
)
from custom_components.vmc_master.nativa.letture import (
    LETTURE_TCP,
    OFF_LINE,
    ON_LINE,
    Lettura,
    LetturaPing,
    LetturaTCP,
)

pytestmark = pytest.mark.usefixtures("socket_enabled")

VMGH = "VMGO,00002" + ",00000" * 13
MARGINE = 0.2  # secondi, al posto di MARGINE_FERMO (1 s) per prove brevi
ATTESA = 0.3  # secondi, al posto dell'attesa di 3 s della VMC
FERMO = 0.8  # secondi di Home Assistant fermo
MARGINE_FERMO = modulo_client.MARGINE_FERMO  # il valore vero, prima del patch delle prove
DURATA_PING_MASSIMA = modulo_letture.DURATA_PING_MASSIMA


def _ferma_home_assistant(secondi: float = FERMO) -> None:
    """Home Assistant fermo: il ciclo degli eventi non gira per ``secondi`` (nessun timer,
    nessuna risposta letta), come con la memoria del computer piena."""
    fine = time.monotonic() + secondi
    while time.monotonic() < fine:
        pass


@pytest.fixture(autouse=True)
def margine_breve():
    """Margine del blocco ridotto in tutti e due i moduli (letture lo importa)."""
    with (
        patch.object(modulo_client, "MARGINE_FERMO", MARGINE),
        patch.object(modulo_letture, "MARGINE_FERMO", MARGINE),
    ):
        yield


class VmcFinta:
    """Una VMC che risponde a VMGH? dopo ``ritardo`` secondi e conta le richieste."""

    def __init__(self, ritardo: float = 0.1) -> None:
        """Prepara la VMC finta."""
        self.ritardo = ritardo
        self.muta = False
        self.ricevuti: list[bytes] = []
        self.server: asyncio.Server | None = None
        self.porta = 0

    async def _gestisci(self, lettore, scrittore) -> None:
        try:
            dati = await lettore.read(1024)
            self.ricevuti.append(dati)
            await asyncio.sleep(self.ritardo)
            if self.muta:
                await asyncio.sleep(5)
            else:
                scrittore.write(VMGH.encode())
                await scrittore.drain()
        except (ConnectionError, asyncio.CancelledError):
            pass
        finally:
            scrittore.close()

    async def __aenter__(self) -> Self:
        self.server = await asyncio.start_server(self._gestisci, "127.0.0.1", 0)
        self.porta = self.server.sockets[0].getsockname()[1]
        return self

    async def __aexit__(self, *_argomenti) -> None:
        assert self.server is not None
        self.server.close()
        await self.server.wait_closed()


def test_costanti() -> None:
    """Il margine del blocco e la durata massima del ping."""
    assert MARGINE_FERMO == 1.0
    assert modulo_letture.PING_DURATA == 4
    # il tetto del ping è PING_DURATA + 1 = 5 s; oltre 6 s era fermo Home Assistant
    assert DURATA_PING_MASSIMA == 6.0


async def test_attesa_scaduta_in_ritardo_si_riconosce() -> None:
    """Un'attesa scaduta mentre Home Assistant era fermo diventa AttesaInRitardo (con il
    ritardo); una scaduta in tempo resta un TimeoutError normale; senza scadenza, il valore."""
    loop = asyncio.get_running_loop()

    async def valore() -> str:
        return "ok"

    assert await entro(valore(), ATTESA) == "ok"

    with pytest.raises(TimeoutError) as normale:
        await entro(asyncio.sleep(5), ATTESA)
    assert not isinstance(normale.value, AttesaInRitardo)

    loop.call_later(0.05, _ferma_home_assistant)
    with pytest.raises(AttesaInRitardo) as in_ritardo:
        await entro(asyncio.sleep(5), ATTESA)
    assert in_ritardo.value.ritardo > MARGINE
    assert str(in_ritardo.value) == ""  # stesso testo vuoto di TimeoutError


async def test_errore_vmc_dice_se_era_fermo_home_assistant() -> None:
    """La VMC risponde, ma Home Assistant è fermo mentre aspetta la risposta: l'errore ha
    lo stesso testo di oggi e ``fermo`` vero. VMC muta con Home Assistant che gira:
    ``fermo`` falso. Connessione scaduta in ritardo: ``fermo`` vero anche lì."""
    loop = asyncio.get_running_loop()
    async with VmcFinta(ritardo=0.1) as vmc:
        client = ClientVMC("127.0.0.1", vmc.porta, attesa=ATTESA)
        assert await client.interroga("VMGH?") == VMGH

        loop.call_later(0.03, _ferma_home_assistant)
        with pytest.raises(ErroreVMC) as fermo:
            await client.interroga("VMGH?")
        assert fermo.value.fermo
        assert str(fermo.value) == (
            f"nessuna risposta a 'VMGH?': nessuna risposta entro {ATTESA:g} secondi"
        )

        vmc.muta = True
        with pytest.raises(ErroreVMC) as muta:
            await client.interroga("VMGH?")
        assert not muta.value.fermo

    async def apri_senza_fine(*_argomenti, **_kwargs):
        await asyncio.sleep(5)

    with patch("asyncio.open_connection", apri_senza_fine):
        client = ClientVMC("192.168.33.67", attesa=ATTESA)
        with pytest.raises(ErroreVMC) as collegamento:
            await client.interroga("VMGH?")
        assert not collegamento.value.fermo
        loop.call_later(0.03, _ferma_home_assistant)
        with pytest.raises(ErroreVMC) as collegamento_fermo:
            await client.interroga("VMGH?")
        assert collegamento_fermo.value.fermo
        assert str(collegamento_fermo.value) == (
            f"VMC 192.168.33.67:5001 non raggiungibile: nessuna risposta entro {ATTESA:g} secondi"
        )
    assert ErroreVMC("testo").fermo is False


async def test_lettura_tcp_si_ripete_dopo_home_assistant_fermo(
    hass: HomeAssistant, caplog: pytest.LogCaptureFixture
) -> None:
    """Come alle 02:07 del 3 dicembre: Home Assistant fermo durante la lettura VMGH? e oltre
    l'istante del giro seguente. La lettura si ripete subito e riesce (2 richieste alla VMC);
    il giro in ritardo la trova in corso e la salta senza «più lunga»; nessun «Error
    fetching», sensore sempre disponibile."""
    caplog.set_level(logging.DEBUG, logger=modulo_letture.__name__)
    async with VmcFinta(ritardo=0.1) as vmc:
        client = ClientVMC("127.0.0.1", vmc.porta, attesa=ATTESA)
        coordinatore = LetturaTCP(
            hass, None, client, Lettura("sensor.status_ventola", "VMGH?", 0.5)
        )
        await coordinatore.async_refresh()
        assert coordinatore.last_update_success
        vmc.ricevuti.clear()
        caplog.clear()

        ferma = coordinatore.avvia_periodica()  # giro a +0,5 s
        lettura = hass.async_create_task(coordinatore.lettura_con_blocco())
        hass.loop.call_later(0.03, _ferma_home_assistant)  # fermo da +0,03 a +0,83 s
        await lettura
        ferma()
        await hass.async_block_till_done(wait_background_tasks=True)

        assert coordinatore.last_update_success
        assert coordinatore.data == VMGH
        assert vmc.ricevuti == [b"VMGH?", b"VMGH?"]
        assert "Error fetching" not in caplog.text
        assert "più lunga" not in caplog.text
        assert "si ripete subito" in caplog.text
        assert "saltata: Home Assistant è rimasto fermo" in caplog.text


async def test_lettura_tcp_errore_vero_resta_errore(
    hass: HomeAssistant, caplog: pytest.LogCaptureFixture
) -> None:
    """Senza blocco di Home Assistant, una VMC che non risponde dà l'errore di oggi, senza
    ripetizione (1 richiesta). Con il blocco, se anche la ripetizione non riesce, l'errore
    è quello della ripetizione."""
    errori = [ErroreVMC("vera")]
    chiamate: list[str] = []

    async def interroga(richiesta: str) -> str:
        chiamate.append(richiesta)
        raise errori.pop(0)

    client = ClientVMC("127.0.0.1")
    coordinatore = LetturaTCP(hass, None, client, LETTURE_TCP[0])
    with patch.object(client, "interroga", interroga):
        await coordinatore.async_refresh()
        assert not coordinatore.last_update_success
        assert chiamate == ["VMGH?"]
        assert str(coordinatore.last_exception) == "vera"
        assert "Error fetching VMC VMGH? 127.0.0.1 data: vera" in caplog.text

        errori[:] = [ErroreVMC("prima", fermo=True), ErroreVMC("ripetizione")]
        chiamate.clear()
        await coordinatore.async_refresh()
        assert chiamate == ["VMGH?", "VMGH?"]
        assert str(coordinatore.last_exception) == "ripetizione"
    assert not coordinatore._ripetendo


async def test_giro_in_ritardo_senza_avviso(
    hass: HomeAssistant, caplog: pytest.LogCaptureFixture
) -> None:
    """Il giro che arriva più del margine dopo il suo istante (Home Assistant fermo) o che
    trova in corso una ripetizione salta la lettura senza «più lunga»; il giro puntuale che
    trova una lettura lenta in corso scrive ancora l'avviso, come prima."""
    coordinatore = LetturaTCP(hass, None, ClientVMC("127.0.0.1"), LETTURE_TCP[0])
    coordinatore._in_corso = asyncio.Lock()
    async with coordinatore._in_corso:
        coordinatore._atteso = hass.loop.time() - 2 * MARGINE  # giro in ritardo
        coordinatore._scatta()
        await asyncio.sleep(0)
        assert "più lunga" not in caplog.text

        coordinatore._ripetendo = True
        await coordinatore.lettura_con_blocco()
        assert "più lunga" not in caplog.text
        coordinatore._ripetendo = False

        await coordinatore.lettura_con_blocco()  # giro puntuale, lettura lenta
        assert caplog.text.count("più lunga dell'intervallo di 5 s") == 1
    coordinatore.ferma_periodica()


async def test_ping_si_ripete_invece_di_off_line_falso(hass: HomeAssistant) -> None:
    """Come alle 19:09 del 2 dicembre e alle 06:02 del 3: il ping senza risposte che dura
    più del suo massimo (Home Assistant fermo) si ripete subito: ON-Line se la VMC risponde,
    OFF-Line solo se non risponde neanche la ripetizione. Un ping senza risposte nel tempo
    normale resta OFF-Line senza ripetizione."""
    esiti: list[tuple[float, bool]] = []
    chiamate: list[str] = []

    async def prova(host: str) -> bool:
        chiamate.append(host)
        durata, esito = esiti.pop(0)
        await asyncio.sleep(durata)
        return esito

    coordinatore = LetturaPing(hass, None, "192.168.1.160", prova)
    with patch.object(modulo_letture, "DURATA_PING_MASSIMA", 0.2):
        esiti[:] = [(0.3, False), (0.0, True)]
        await coordinatore.async_refresh()
        assert coordinatore.data == ON_LINE
        assert len(chiamate) == 2

        esiti[:] = [(0.3, False), (0.0, False)]
        chiamate.clear()
        await coordinatore.async_refresh()
        assert coordinatore.data == OFF_LINE
        assert len(chiamate) == 2

        esiti[:] = [(0.05, False)]
        chiamate.clear()
        await coordinatore.async_refresh()
        assert coordinatore.data == OFF_LINE
        assert len(chiamate) == 1

        esiti[:] = [(0.3, True)]  # ON-Line anche lenta: nessuna ripetizione
        chiamate.clear()
        await coordinatore.async_refresh()
        assert coordinatore.data == ON_LINE
        assert len(chiamate) == 1
    assert not coordinatore._ripetendo


async def test_ping_vero_con_home_assistant_fermo(hass: HomeAssistant) -> None:
    """Il ping vero (``raggiungibile``) con Home Assistant fermo oltre il suo tetto: il tetto
    scade in ritardo e il primo ping dà False; la lettura lo riconosce dalla durata e lo
    ripete: ON-Line, non OFF-Line."""
    tentativi: list[str] = []

    async def ping_icmp(host: str) -> bool:
        tentativi.append(host)
        if len(tentativi) == 1:
            await asyncio.sleep(0.01)
            _ferma_home_assistant(1.5)  # oltre il tetto di 1 s (PING_DURATA 0 + 1)
            await asyncio.sleep(5)
        return True

    with (
        patch.object(modulo_letture, "PING_DURATA", 0),
        patch.object(modulo_letture, "DURATA_PING_MASSIMA", 1.2),
        patch.object(modulo_letture, "_ping_icmp", ping_icmp),
    ):
        assert not await modulo_letture.raggiungibile("192.168.1.160")
        assert await modulo_letture.raggiungibile("192.168.1.160")
        tentativi.clear()
        coordinatore = LetturaPing(hass, None, "192.168.1.160")
        await coordinatore.async_refresh()
    assert coordinatore.data == ON_LINE
    assert tentativi == ["192.168.1.160", "192.168.1.160"]
