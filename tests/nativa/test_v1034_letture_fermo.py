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
tests/conftest.py). Qui il blocco di Home Assistant è vero: un ciclo che occupa il processore
senza mai cedere il passo (``_ferma_home_assistant``), come un Home Assistant fermo, con le
attese della VMC ridotte a frazioni di secondo. Le prove controllano che:

- la ``Sentinella`` vede Home Assistant fermo durante una lettura (anche appena ripartito,
  con il battito in ritardo non ancora arrivato) e non lo vede quando gira;
- la lettura TCP non riuscita con Home Assistant fermo fino alla fine dell'attesa (10.3.7:
  solo così, tests/nativa/test_v1037_letture.py) si ripete subito e riesce: niente
  errore, niente sensore non disponibile; un errore con Home Assistant che gira resta un
  errore, senza ripetizione; le ripetizioni sono al massimo ``RIPETIZIONI_FERMO``;
- il giro che trova in corso una lettura che ha visto Home Assistant fermo, o arrivato in
  ritardo, non scrive «più lunga»; il giro puntuale con una lettura lenta sì, come prima;
- il ping rimasto senza risposte con Home Assistant fermo si ripete invece di dare OFF-Line;
  un ping senza risposte con Home Assistant che gira resta OFF-Line, senza ripetizione.
"""

from __future__ import annotations

import asyncio
import logging
import time
from typing import Self
from unittest.mock import patch

import pytest
from homeassistant.core import HomeAssistant

from custom_components.vmc_master.nativa import letture as modulo_letture
from custom_components.vmc_master.nativa.client import ClientVMC, ErroreVMC
from custom_components.vmc_master.nativa.letture import (
    LETTURE_TCP,
    OFF_LINE,
    ON_LINE,
    PASSO_SENTINELLA,
    RIPETIZIONI_FERMO,
    SOGLIA_FERMO,
    Lettura,
    LetturaPing,
    LetturaTCP,
    Sentinella,
)

pytestmark = pytest.mark.usefixtures("socket_enabled")

VMGH = "VMGO,00002" + ",00000" * 13
ATTESA = 0.3  # secondi, al posto dell'attesa di 3 s della VMC
FERMO = 0.8  # secondi di Home Assistant fermo, più di SOGLIA_FERMO


def _ferma_home_assistant(secondi: float = FERMO) -> None:
    """Home Assistant fermo: il ciclo degli eventi non gira per ``secondi`` (nessun timer,
    nessuna risposta letta), come con la memoria del computer piena."""
    fine = time.monotonic() + secondi
    while time.monotonic() < fine:
        pass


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
    """La soglia del blocco (0,25 s dalla 10.3.7: ogni blocco di più di 0,5 s si vede), il
    passo della sentinella e le ripetizioni al massimo."""
    assert (SOGLIA_FERMO, PASSO_SENTINELLA, RIPETIZIONI_FERMO) == (0.25, 0.25, 3)
    assert FERMO > SOGLIA_FERMO


async def test_sentinella() -> None:
    """Con Home Assistant che gira la sentinella batte e non vede blocchi; con Home Assistant
    fermo lo vede, sia appena ripartito (battito in ritardo non ancora arrivato, controllo
    all'uscita) sia dal battito in ritardo; fuori da ``with`` non batte più."""
    loop = asyncio.get_running_loop()
    with Sentinella(loop) as gira:
        await asyncio.sleep(3 * PASSO_SENTINELLA)
    assert not gira.fermo
    assert gira._battito is None
    assert not gira.controlla()

    with Sentinella(loop) as appena_ripartito:
        await asyncio.sleep(0.01)
        _ferma_home_assistant()
    assert appena_ripartito.fermo

    with Sentinella(loop) as dal_battito:
        loop.call_soon(_ferma_home_assistant)
        await asyncio.sleep(0.01)  # dopo il blocco, il battito in ritardo
        await asyncio.sleep(0.01)
        assert dal_battito.fermo
        await asyncio.sleep(2 * PASSO_SENTINELLA)
    assert dal_battito.fermo


async def test_lettura_tcp_si_ripete_dopo_home_assistant_fermo(
    hass: HomeAssistant, caplog: pytest.LogCaptureFixture
) -> None:
    """Come alle 02:07 del 3 dicembre: Home Assistant fermo durante la lettura VMGH? e oltre
    l'istante del giro seguente. La VMC risponde durante il blocco, ma l'attesa scade prima
    che la risposta si legga; la lettura si ripete subito e riesce (2 richieste alla VMC);
    il giro la trova in corso e la salta senza «più lunga»; nessun «Error fetching»,
    sensore sempre disponibile."""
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
        assert "si ripete subito (1)" in caplog.text
        assert "saltata: Home Assistant è rimasto fermo" in caplog.text
        assert coordinatore._sentinella is None


async def test_lettura_tcp_errore_vero_resta_errore(
    hass: HomeAssistant, caplog: pytest.LogCaptureFixture
) -> None:
    """Con Home Assistant che gira una VMC che non risponde dà l'errore di oggi, senza
    ripetizione (1 richiesta). Con Home Assistant fermo la lettura si ripete finché non va
    a vuoto con Home Assistant che gira (errore di quella) e al massimo RIPETIZIONI_FERMO
    volte (errore dell'ultima). Una lettura riuscita durante un blocco non si ripete."""
    esiti: list[tuple[bool, ErroreVMC | str]] = []
    chiamate: list[str] = []

    async def interroga(richiesta: str) -> str:
        chiamate.append(richiesta)
        fermo, esito = esiti.pop(0)
        await asyncio.sleep(0.01)
        if fermo:
            _ferma_home_assistant()
        if isinstance(esito, ErroreVMC):
            raise esito
        return esito

    client = ClientVMC("127.0.0.1")
    coordinatore = LetturaTCP(hass, None, client, LETTURE_TCP[0])
    with patch.object(client, "interroga", interroga):
        esiti[:] = [(False, ErroreVMC("vera"))]
        await coordinatore.async_refresh()
        assert not coordinatore.last_update_success
        assert chiamate == ["VMGH?"]
        assert str(coordinatore.last_exception) == "vera"
        assert "Error fetching VMC VMGH? 127.0.0.1 data: vera" in caplog.text

        esiti[:] = [(True, ErroreVMC("prima")), (False, ErroreVMC("ripetizione"))]
        chiamate.clear()
        await coordinatore.async_refresh()
        assert chiamate == ["VMGH?"] * 2
        assert str(coordinatore.last_exception) == "ripetizione"

        esiti[:] = [(True, ErroreVMC(f"fermo {n}")) for n in range(RIPETIZIONI_FERMO + 1)]
        chiamate.clear()
        await coordinatore.async_refresh()
        assert chiamate == ["VMGH?"] * (RIPETIZIONI_FERMO + 1)
        assert str(coordinatore.last_exception) == f"fermo {RIPETIZIONI_FERMO}"

        esiti[:] = [(True, VMGH)]
        chiamate.clear()
        await coordinatore.async_refresh()
        assert coordinatore.last_update_success
        assert coordinatore.data == VMGH
        assert chiamate == ["VMGH?"]
    assert not coordinatore._ripetendo
    assert coordinatore._sentinella is None


async def test_giro_senza_avviso_con_home_assistant_fermo(
    hass: HomeAssistant, caplog: pytest.LogCaptureFixture
) -> None:
    """Il giro che arriva più di SOGLIA_FERMO dopo il suo istante, o che trova in corso una
    lettura che si ripete o che ha visto Home Assistant fermo, salta la lettura senza «più
    lunga»; il giro puntuale che trova una lettura lenta in corso scrive ancora l'avviso,
    come prima."""
    coordinatore = LetturaTCP(hass, None, ClientVMC("127.0.0.1"), LETTURE_TCP[0])
    coordinatore._in_corso = asyncio.Lock()
    async with coordinatore._in_corso:
        coordinatore._atteso = hass.loop.time() - 2 * SOGLIA_FERMO  # giro in ritardo
        coordinatore._scatta()
        await asyncio.sleep(0)
        assert "più lunga" not in caplog.text

        coordinatore._ripetendo = True
        await coordinatore.lettura_con_blocco()
        assert "più lunga" not in caplog.text
        coordinatore._ripetendo = False

        with Sentinella(hass.loop) as sentinella:
            coordinatore._sentinella = sentinella
            await coordinatore.lettura_con_blocco()  # sentinella che gira: avviso
            assert caplog.text.count("più lunga dell'intervallo di 5 s") == 1
            _ferma_home_assistant()  # battito in ritardo: niente avviso
            await coordinatore.lettura_con_blocco()
            assert caplog.text.count("più lunga dell'intervallo di 5 s") == 1
        coordinatore._sentinella = None

        await coordinatore.lettura_con_blocco()  # giro puntuale, lettura lenta
        assert caplog.text.count("più lunga dell'intervallo di 5 s") == 2
    coordinatore.ferma_periodica()


async def test_ping_si_ripete_invece_di_off_line_falso(hass: HomeAssistant) -> None:
    """Come alle 19:09 del 2 dicembre e alle 06:02 del 3: il ping rimasto senza risposte
    con Home Assistant fermo si ripete subito: ON-Line se la VMC risponde, OFF-Line solo se
    va a vuoto con Home Assistant che gira o dopo RIPETIZIONI_FERMO ripetizioni. Senza
    blocco, o con la risposta arrivata, nessuna ripetizione."""
    esiti: list[tuple[bool, bool]] = []
    chiamate: list[str] = []

    async def prova(host: str) -> bool:
        chiamate.append(host)
        fermo, esito = esiti.pop(0)
        await asyncio.sleep(0.01)
        if fermo:
            _ferma_home_assistant()
        return esito

    coordinatore = LetturaPing(hass, None, "192.168.1.160", prova)
    for passi, risultato in (
        ([(True, False), (False, True)], ON_LINE),
        ([(True, False), (False, False)], OFF_LINE),
        ([(True, False)] * (RIPETIZIONI_FERMO + 1), OFF_LINE),
        ([(False, False)], OFF_LINE),
        ([(True, True)], ON_LINE),
        ([(False, True)], ON_LINE),
    ):
        esiti[:] = passi
        chiamate.clear()
        await coordinatore.async_refresh()
        assert coordinatore.data == risultato, passi
        assert len(chiamate) == len(passi), passi
    assert not coordinatore._ripetendo


async def test_ping_vero_con_home_assistant_fermo(hass: HomeAssistant) -> None:
    """Il ping vero (``raggiungibile``) con Home Assistant fermo oltre il suo tetto: il tetto
    scade in ritardo e il primo ping dà False anche se la VMC risponderebbe; la sentinella
    ha visto il blocco e il ping si ripete: ON-Line, non OFF-Line."""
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
        patch.object(modulo_letture, "_ping_icmp", ping_icmp),
    ):
        assert not await modulo_letture.raggiungibile("192.168.1.160")
        assert await modulo_letture.raggiungibile("192.168.1.160")
        tentativi.clear()
        coordinatore = LetturaPing(hass, None, "192.168.1.160")
        await coordinatore.async_refresh()
    assert coordinatore.data == ON_LINE
    assert tentativi == ["192.168.1.160", "192.168.1.160"]


# ------------------------------------------------------------------- versione 10.3.4
def test_versione_10_3_4() -> None:
    """Manifest e intestazione della scheda nativa (riga 3) dicono 10.3.4 o una versione
    dopo (la stessa: tests/test_v1035_colori_led.py); il sottomenu «Timer Lettura Dati VMC»
    della voce 1 spiega le letture ripetute con Home Assistant fermo (testo della 10.3.7:
    quando, solo quale lettura, fino a quante volte; tests/nativa/test_v1037_letture.py)."""
    import json
    from pathlib import Path

    from tests.versioni import almeno

    radice = Path(__file__).resolve().parents[2]
    manifest = json.loads(
        (radice / "custom_components/vmc_master/manifest.json").read_text(encoding="utf-8")
    )
    assert almeno(manifest["version"], "10.3.4")
    scheda = (radice / "custom_components/vmc_master/nativa/scheda_nativa.txt").read_text(
        encoding="utf-8"
    )
    terza = scheda.splitlines()[2]
    assert (
        f"SCHEDA MANUALE INTERFACCIA VMC HELTY FLOW PLUS RELEASE [VER. {manifest['version']}]"
        in terza
    )
    testo = " ".join(scheda.split())
    assert (
        "Se Home Assistant resta fermo (per esempio con la memoria del computer piena) fino"
        " alla fine dell'attesa della risposta, o durante un controllo del Ping così a lungo"
        " da non lasciar finire i 3 ping, si ripete subito solo la lettura o il controllo non"
        " riuscito, fino a 3 volte se Home Assistant si ferma ancora (poi OFF-Line o l'errore"
        " compaiono lo stesso); un blocco più breve, a metà attesa, non fa ripetere niente."
        " Così un blocco di Home Assistant da solo non"
        " rende la VMC OFF-Line e non scrive errori nel registro; con la VMC davvero spenta,"
        " OFF-Line e l'errore arrivano dopo la ripetizione."
    ) in testo
