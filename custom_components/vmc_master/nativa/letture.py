"""Letture periodiche della VMC, del ping e della versione su GitHub.

Ogni lettura del Package diventa un coordinatore di Home Assistant con lo stesso
intervallo e gli stessi istanti (``LetturaPeriodica``):

==========================  =============  ===========================================
Sensore del Package          Intervallo     Lettura
==========================  =============  ===========================================
sensor.status_ventola        5 s            VMGH? (stato di ventilazione)
sensor.sensori               1227 s         VMGI? (sensori della VMC)
sensor.nome                  43227 s        VMNM? (nome della VMC)
sensor.lan                   57641 s        VMSL? (dati di rete, password coperta)
sensor.status_ip             10 s           ping: 3 ping (1 s + 1 s), 2 s (5 s a vuoto)
sensor.versione_repository   86400 s        ultima release su GitHub
==========================  =============  ===========================================

Come nel Package, una lettura TCP non riuscita rende il sensore «non disponibile»,
il ping dà sempre ON-Line o OFF-Line, e la versione dà «Errore Connessione» quando
GitHub risponde senza tag_name (non disponibile se GitHub non risponde affatto); un
sensore non disponibile si riscrive a ogni lettura, come oggi.

Il ping manda i 3 tentativi uno dopo l'altro: icmplib aspetta ogni risposta al massimo 1 s
e fa 1 s di pausa prima del tentativo dopo. Con la VMC che risponde il ping finisce dopo
circa 2 s (ON-Line); senza risposte dopo circa 5 s (OFF-Line, al tetto di PING_DURATA + 1),
4 s con il comando ping di riserva (``-w 4``). OFF-Line arriva quindi circa 5 s dopo
l'inizio del ping, e il conto alla rovescia della scheda (ultima lettura + 10 s) arriva a 0
circa 2 s dopo l'inizio del ping successivo.

Gli istanti sono quelli delle piattaforme di oggi, non quelli di ``DataUpdateCoordinator``
(che riparte dalla fine di ogni lettura, al secondo intero più uno scarto a caso): il
sensore tcp e il sensore rest si aggiornano col giro della loro piattaforma
(``EntityPlatform._async_handle_interval_callback``), il sensore command_line del ping
con ``async_track_time_interval``; in tutti e due il giro parte dopo la prima lettura
(l'aggiornamento prima dell'aggiunta, o quello in ``async_added_to_hass``), il prossimo
giro si programma all'inizio di quello attuale (``loop.call_at(loop.time() +
intervallo)``) e la lettura va in un compito in background, saltata (con un avviso) se
quella di prima non è finita. Ogni lettura riscrive il sensore (``LetturaPeriodica`` non
filtra i dati uguali), come l'aggiornamento di oggi.

10.3.4, Home Assistant fermo per qualche secondo (per esempio con la memoria del computer
piena): le attese della lettura in corso scadono tutte insieme appena riparte, anche se la
risposta della VMC è già arrivata (l'attesa scaduta passa prima della risposta). Durante
ogni lettura (TCP o ping) una ``Sentinella`` batte ogni ``PASSO_SENTINELLA`` s: se un
battito arriva in ritardo di più di ``SOGLIA_FERMO`` s, Home Assistant è rimasto fermo.

10.3.7: la lettura non riuscita (errore o ping senza risposte) si ripete subito solo se il
blocco può averla fatta fallire:

- Home Assistant fermo fino alla fine dell'attesa (la lettura è finita durante il blocco o
  appena ripartito), con un blocco solo nella lettura o fermo per tutta la sua seconda metà
  (``Sentinella.coperta``): la risposta può essere arrivata mentre era fermo;
- per il ping, anche blocchi a metà controllo che avrebbero fatto finire i 3 ping di una VMC
  accesa (circa 2 s, rifatti sui blocchi visti: ``LetturaPing.ritardato``) dopo il tetto di
  ``PING_DURATA`` + 1 s, che scade anche con le risposte già arrivate.

Un blocco a metà lettura che finisce prima della fine dell'attesa non fa perdere niente (la
risposta si legge appena Home Assistant riparte, prima che l'attesa scada; le attese della
lettura TCP partono ognuna con la sua fase); con Home Assistant occupato a tratti (più
blocchi, e libero anche nella seconda metà della lettura) la risposta della VMC accesa
arriva in un tratto libero: in tutti e due i casi la lettura non riuscita è un'interruzione
vera, segnalata con gli stessi tempi della 10.3.3. La VMC accesa risponde nella prima metà
(la risposta TCP in pochi decimi di secondo dei 3 dell'attesa, il ping della VMC accesa
finisce dopo circa 2 s dei 5). La ripetizione si ripete con la stessa regola, al massimo
``RIPETIZIONI_FERMO`` volte: niente sensore non disponibile, niente errore nel registro e
niente OFF-Line falso (che farebbe partire l'Allerta Black-Out). ``SOGLIA_FERMO`` è 0,25 s:
ogni blocco di più di 0,5 s si vede, comunque cada fra due battiti. Il giro che arriva in
ritardo per lo stesso motivo, o durante una lettura che ha visto Home Assistant fermo, la
salta senza l'avviso «più lunga dell'intervallo»; il giro che arriva durante una
ripetizione non si perde: se la ripetizione non riesce, la lettura riparte subito. Fermando
il giro (VMC scaricata o tolta) si ferma anche la lettura del giro in corso, con la sua
Sentinella.

10.3.11: la seconda metà si conta dall'inizio dell'attesa scaduta (``Sentinella.attesa``:
per le letture TCP l'invio della richiesta, o il collegamento), non dall'inizio della
lettura: con due blocchi lunghi e un tratto libero breve fra i due (la richiesta parte nel
tratto libero, la risposta arriva durante il secondo blocco) la lettura si ripete. Il ping
rifatto sui blocchi (``LetturaPing.ritardato``) conta anche un blocco breve che la Sentinella
può non vedere (al più ``BLOCCO_NON_VISTO``, fra due battiti) in uno qualsiasi dei 3 ping,
finito prima del blocco visto che segue: un blocco lungo a metà controllo che, con un blocco
non visto, avrebbe fatto finire il ping della VMC accesa dopo il tetto fa ripetere il
controllo (con la VMC spenta davvero OFF-Line arriva dopo la ripetizione); con Home Assistant
che gira, o occupato a tratti, i tempi restano quelli della 10.3.3.
"""

from __future__ import annotations

import asyncio
import json
import logging
from collections.abc import Awaitable, Callable
from contextvars import Token
from dataclasses import dataclass
from datetime import datetime, timedelta
from typing import Any, Self

import aiohttp
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import CALLBACK_TYPE, HomeAssistant, callback
from homeassistant.exceptions import HomeAssistantError
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.debounce import Debouncer
from homeassistant.helpers.event import async_call_later, async_track_time_change
from homeassistant.helpers.script import CONFIGURATION_ERRORS
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed
from homeassistant.util import dt as dt_util

from .client import INIZIO_ATTESA, ClientVMC, ErroreVMC, maschera_lan, motivo_errore
from .memoria import (
    GIORNI_STATISTICHE,
    STATISTICA_TEMPERATURA,
    STATISTICA_UMIDITA,
    calcola_medie,
)

_LOGGER = logging.getLogger(__name__)

ON_LINE = "ON-Line"
OFF_LINE = "OFF-Line"
ERRORE_CONNESSIONE = "Errore Connessione"
URL_VERSIONE = (
    "https://api.github.com/repos/DanRobo76/VMC-HELTY-FLOW-MASTER/releases/latest"
)
INTESTAZIONI_VERSIONE = {
    "Accept": "application/vnd.github.v3+json",
    "Content-Type": "application/json",
    "User-Agent": "Home Assistant REST sensor",
}
ATTESA_VERSIONE = 30  # secondi, come timeout: 30 del sensore rest
# 10.3.12: secondi dall'inizio di una lettura della versione in cui l'apertura del pannello
# «Informazioni» non la rilegge (README: «al massimo una volta al minuto»)
ATTESA_PANNELLO_INFORMAZIONI = 60
PING_TENTATIVI = 3
PING_DURATA = 4  # secondi, come ping -w 4
# 10.3.4, Home Assistant fermo durante una lettura (vedi in alto)
SOGLIA_FERMO = 0.25  # secondi di ritardo di un battito (o di un giro): Home Assistant fermo
PASSO_SENTINELLA = 0.25  # secondi tra due battiti della sentinella durante una lettura
RIPETIZIONI_FERMO = 3  # ripetizioni al massimo di una lettura non riuscita
# 10.3.7: secondi tra due battiti dopo un battito in ritardo, e ritardo massimo di un battito
# puntuale in quel momento (Home Assistant di nuovo libero)
PASSO_RIPARTENZA = 0.05
PING_PAUSA = 1  # secondi di pausa dopo ogni risposta (interval=1 di async_ping)
# 10.3.7: secondi concessi alla risposta della VMC accesa a un ping, nel ping rifatto sui
# blocchi (``LetturaPing.ritardato``): in una rete di casa arriva in pochi millesimi
RISPOSTA_PING = 0.1
# 10.3.11: il blocco più lungo che la Sentinella può non vedere (fra due battiti puntuali,
# finito entro ``PASSO_RIPARTENZA`` dal battito che doveva arrivare)
BLOCCO_NON_VISTO = PASSO_SENTINELLA + PASSO_RIPARTENZA


@dataclass(frozen=True)
class Lettura:
    """Una lettura TCP periodica: chiave del sensore, richiesta, intervallo."""

    chiave: str
    richiesta: str
    intervallo: int
    trasforma: Callable[[str], str] | None = None


LETTURE_TCP: tuple[Lettura, ...] = (
    Lettura("sensor.status_ventola", "VMGH?", 5),
    Lettura("sensor.sensori", "VMGI?", 1227),
    Lettura("sensor.nome", "VMNM?", 43227),
    Lettura("sensor.lan", "VMSL?", 57641, maschera_lan),
)


def _rimbalzo(hass: HomeAssistant) -> Debouncer:
    """Nessuna pausa tra due richieste di lettura: le letture ravvicinate sono a 1 s."""
    return Debouncer(hass, _LOGGER, cooldown=0, immediate=True)


class Sentinella:
    """Durante una lettura batte ogni ``PASSO_SENTINELLA`` s (10.3.4): un battito che arriva
    più di ``SOGLIA_FERMO`` s dopo il suo istante vuol dire che Home Assistant è rimasto fermo,
    e le attese della lettura possono essere scadute anche con la risposta già arrivata.

    10.3.7: dopo un battito in ritardo di più di ``PASSO_RIPARTENZA`` s il battito dopo
    arriva dopo ``PASSO_RIPARTENZA`` s, finché uno arriva entro ``PASSO_RIPARTENZA`` s dal
    suo istante: Home Assistant di nuovo libero, anche fra due blocchi vicini. L'ultimo
    istante libero è l'inizio della lettura o l'ultimo battito puntuale. ``blocchi`` (istanti
    di ``loop.time``) sono i tratti in cui Home Assistant può essere rimasto fermo: ognuno va
    dall'ultimo istante libero prima del primo battito in ritardo al primo istante libero
    dopo, o alla fine della lettura. All'uscita ``coperta`` dice se la risposta può essere
    andata persa per il blocco: alla fine della lettura Home Assistant ancora fermo, o non
    ancora libero dopo un ritardo di più di ``SOGLIA_FERMO`` s, con un blocco solo di quelli
    o nessun istante libero nella seconda metà dell'attesa scaduta.

    10.3.11: l'attesa scaduta è l'ultima partita (``attesa``: la lettura TCP la segna al
    collegamento e all'invio della richiesta, attraverso ``client.INIZIO_ATTESA``); senza,
    l'inizio della lettura. La VMC accesa risponde nella prima metà dell'attesa, contata da
    quando la richiesta è partita."""

    def __init__(self, loop: asyncio.AbstractEventLoop) -> None:
        """Una sentinella ferma: batte dentro ``with``."""
        self._loop = loop
        self._atteso = 0.0  # istante (loop.time) del prossimo battito
        self._battito: asyncio.TimerHandle | None = None
        self._libero = 0.0  # ultimo istante con Home Assistant libero
        self._inizio_blocco = 0.0  # ultimo istante libero prima del blocco in corso
        self._ripartenza = False  # blocco in corso: Home Assistant non ancora libero
        self._grande = False  # nel blocco in corso un ritardo di più di SOGLIA_FERMO
        self._fermi = 0  # blocchi con un ritardo di più di SOGLIA_FERMO
        self.inizio = 0.0  # inizio e fine della lettura
        self.fine = 0.0
        self._attesa = 0.0  # inizio dell'ultima attesa partita (10.3.11)
        self._segno: Token[Callable[[], None] | None] | None = None
        self.blocchi: list[tuple[float, float]] = []
        self.fermo = False
        self.coperta = False

    def __enter__(self) -> Self:
        self.inizio = self._libero = self._attesa = self._loop.time()
        self._segno = INIZIO_ATTESA.set(self.attesa)
        self._programma(PASSO_SENTINELLA)
        return self

    def __exit__(self, *_: object) -> None:
        INIZIO_ATTESA.reset(self._segno)
        self._segno = None
        self.fine = fine = self._loop.time()
        self._ritardo(fine - self._atteso)
        if self._ripartenza:
            self.blocchi.append((self._inizio_blocco, fine))
            self.coperta = self._grande and (
                self._fermi == 1
                or 2 * (self._libero - self._attesa) <= fine - self._attesa
            )
        self._battito.cancel()  # dentro ``with`` c'è sempre il prossimo battito
        self._battito = None

    def attesa(self) -> None:
        """10.3.11: da adesso parte un'altra attesa della lettura (il collegamento, l'invio
        della richiesta): ``coperta`` conta la seconda metà da qui."""
        self._attesa = self._loop.time()

    def _programma(self, passo: float) -> None:
        self._atteso = self._loop.time() + passo
        self._battito = self._loop.call_at(self._atteso, self._batte)

    def _ritardo(self, ritardo: float) -> None:
        """Un battito (o la fine della lettura) ``ritardo`` s dopo il suo istante."""
        if ritardo > PASSO_RIPARTENZA and not self._ripartenza:
            self._ripartenza = True
            self._grande = False
            self._inizio_blocco = self._libero
        if ritardo > SOGLIA_FERMO and not self._grande:
            self._grande = self.fermo = True
            self._fermi += 1

    def _batte(self) -> None:
        ora = self._loop.time()
        ritardo = ora - self._atteso
        self._ritardo(ritardo)
        if ritardo <= PASSO_RIPARTENZA:
            if self._ripartenza:
                self.blocchi.append((self._inizio_blocco, ora))
                self._ripartenza = False
            self._libero = ora
        self._programma(PASSO_RIPARTENZA if self._ripartenza else PASSO_SENTINELLA)

    def controlla(self) -> bool:
        """True se Home Assistant è rimasto fermo mentre la sentinella batteva, anche se il
        battito in ritardo non è ancora arrivato (Home Assistant appena ripartito)."""
        if (
            self._battito is not None
            and self._loop.time() - self._atteso > SOGLIA_FERMO
        ):
            self.fermo = True
        return self.fermo


class LetturaPeriodica[T](DataUpdateCoordinator[T]):
    """Un coordinatore che si aggiorna agli istanti della piattaforma di oggi.

    Nessun ``update_interval`` di ``DataUpdateCoordinator``: il giro lo fa
    ``avvia_periodica``, da chiamare dopo la prima lettura.
    """

    def __init__(
        self,
        hass: HomeAssistant,
        entry: ConfigEntry | None,
        nome: str,
        intervallo: float,
    ) -> None:
        """Prepara la lettura ``nome`` ogni ``intervallo`` secondi."""
        super().__init__(
            hass,
            _LOGGER,
            config_entry=entry,
            name=nome,
            update_interval=None,
            request_refresh_debouncer=_rimbalzo(hass),
        )
        self.intervallo = intervallo
        self._prossimo: asyncio.TimerHandle | None = None
        self._atteso = 0.0  # istante (loop.time) del prossimo giro
        self._in_corso: asyncio.Lock | None = None
        self._sentinella: Sentinella | None = None  # della lettura in corso
        self._ripetendo = False  # lettura ripetuta dopo Home Assistant fermo
        # 10.3.7: le letture del giro in corso (fermate con il giro), una lettura chiesta
        # durante una ripetizione, l'esito dell'ultima lettura con la sentinella, giro fermato
        self._compiti: set[asyncio.Task[None]] = set()
        self._in_attesa = False
        self._riuscita = False
        self._fermata = False

    @callback
    def avvia_periodica(self) -> CALLBACK_TYPE:
        """Il giro delle letture da adesso (prima lettura già fatta); restituisce come
        fermarlo."""
        self._fermata = False
        self._programma()
        return self.ferma_periodica

    @callback
    def ferma_periodica(self) -> None:
        """Ferma il giro delle letture e (10.3.7) la lettura del giro in corso, con la sua
        Sentinella: scaricando o togliendo la VMC non resta nessuna lettura. Una lettura
        chiesta da fuori (aggiornamento dell'entità) finisce il tentativo in corso senza
        ripetersi."""
        self._fermata = True
        if self._prossimo is not None:
            self._prossimo.cancel()
            self._prossimo = None
        for compito in self._compiti:
            compito.cancel()

    def _programma(self) -> None:
        loop = self.hass.loop
        self._atteso = loop.time() + self.intervallo
        self._prossimo = loop.call_at(self._atteso, self._scatta)

    @callback
    def _scatta(self) -> None:
        """Come ``_async_handle_interval_callback``: prima il prossimo giro, poi la lettura
        in un compito in background che parte subito. Un giro che arriva più di
        ``SOGLIA_FERMO`` secondi dopo il suo istante vuol dire Home Assistant fermo."""
        in_ritardo = self.hass.loop.time() - self._atteso > SOGLIA_FERMO
        self._programma()
        nome = f"{self.name} lettura periodica"
        if self.config_entry is not None:
            compito = self.config_entry.async_create_background_task(
                self.hass, self._periodica(in_ritardo), name=nome, eager_start=True
            )
        else:
            compito = self.hass.async_create_background_task(
                self._periodica(in_ritardo), name=nome, eager_start=True
            )
        self._compiti.add(compito)
        compito.add_done_callback(self._compiti.discard)

    async def async_refresh(self) -> None:
        """Una lettura, come ``DataUpdateCoordinator.async_refresh``; in più una lettura
        non riuscita dopo un'altra non riuscita avvisa comunque le entità, che
        ``DataUpdateCoordinator`` non avvisa: il sensore di oggi si riscrive a ogni
        lettura anche quando resta non disponibile (``state_reported``)."""
        riuscita_prima = self.last_update_success
        await super().async_refresh()
        if not riuscita_prima and not self.last_update_success:
            self.async_update_listeners()

    async def _periodica(self, in_ritardo: bool = False) -> None:
        """Una lettura del giro; saltata se quella di prima non è ancora finita."""
        await self.lettura_con_blocco(in_ritardo)

    async def lettura_con_blocco(self, in_ritardo: bool = False) -> None:
        """Una lettura con il blocco del giro: saltata (con un avviso) se un'altra lettura
        con il blocco non è ancora finita (``_update_entity_state`` del sensore
        command_line di oggi, che fa così anche per ``update_entity``).

        Senza avviso se il giro è arrivato in ritardo (``in_ritardo``) o se la lettura in
        corso ha visto Home Assistant fermo: la lettura non è lenta, era fermo Home
        Assistant. 10.3.7: durante una ripetizione la lettura non si salta ma si rimanda:
        se la ripetizione non riesce, riparte subito (il ritorno della VMC si vede come
        senza ripetizione)."""
        if self._in_corso is None:
            self._in_corso = asyncio.Lock()
        if self._in_corso.locked():
            if self._ripetendo:
                self._in_attesa = True
                _LOGGER.debug(
                    "Lettura %s rimandata: la lettura in corso si ripete dopo Home"
                    " Assistant fermo; se non riesce, riparte subito",
                    self.name,
                )
            elif in_ritardo or (
                self._sentinella is not None and self._sentinella.controlla()
            ):
                _LOGGER.debug(
                    "Lettura %s saltata: Home Assistant è rimasto fermo", self.name
                )
            elif self.last_update_success:
                # VMC già segnalata come non raggiungibile: niente avviso a ogni giro
                _LOGGER.warning(
                    "Lettura %s più lunga dell'intervallo di %s s",
                    self.name,
                    self.intervallo,
                )
            return
        async with self._in_corso:
            await self.async_refresh()
            while self._in_attesa and not self._riuscita and not self._fermata:
                self._in_attesa = False
                _LOGGER.debug(
                    "Lettura %s rimandata durante la ripetizione: parte adesso", self.name
                )
                await self.async_refresh()
            self._in_attesa = False

    async def con_sentinella[R](
        self,
        lettura: Callable[[], Awaitable[R]],
        riuscita: Callable[[R], bool] = lambda _: True,
    ) -> R:
        """La lettura, con la ``Sentinella``. Se non riesce (``ErroreVMC`` o un risultato
        non ``riuscita``) e il blocco di Home Assistant può aver fatto perdere la risposta
        (``Sentinella.coperta``: fermo fino alla fine, con un blocco solo o per tutta la
        seconda metà dell'attesa scaduta; per il ping anche ``LetturaPing.ritardato``), si ripete
        subito, con la stessa regola, al massimo ``RIPETIZIONI_FERMO`` volte (mai con il
        giro fermato); poi l'ultimo risultato o l'ultimo errore. Con Home Assistant che
        gira, fermo solo a metà lettura o occupato a tratti, la lettura non riuscita resta
        così (interruzione vera, stessi tempi della 10.3.3)."""
        ripetizioni = 0
        self._riuscita = False
        try:
            while True:
                sentinella = self._sentinella = Sentinella(self.hass.loop)
                try:
                    with sentinella:
                        risultato = await lettura()
                except ErroreVMC as err:
                    if not self._da_ripetere(sentinella, ripetizioni):
                        raise
                    motivo: object = err
                else:
                    if riuscita(risultato):
                        self._riuscita = True
                        return risultato
                    if not self._da_ripetere(sentinella, ripetizioni):
                        return risultato
                    motivo = "nessuna risposta"
                ripetizioni += 1
                self._ripetendo = True
                _LOGGER.debug(
                    "Lettura %s non riuscita con Home Assistant fermo (%s): si ripete"
                    " subito (%s)",
                    self.name,
                    motivo,
                    ripetizioni,
                )
        finally:
            self._sentinella = None
            self._ripetendo = False

    def _da_ripetere(self, sentinella: Sentinella, ripetizioni: int) -> bool:
        """La lettura non riuscita si ripete (10.3.7): risposta forse persa per il blocco,
        ripetizioni non finite, giro non fermato."""
        return (
            (sentinella.coperta or self.ritardato(sentinella))
            and ripetizioni < RIPETIZIONI_FERMO
            and not self._fermata
        )

    def ritardato(self, sentinella: Sentinella) -> bool:
        """Altri blocchi che possono aver fatto fallire la lettura: nessuno per le letture
        TCP (ogni attesa parte quando inizia la sua fase, un blocco che non la copre fino
        alla fine non la fa scadere)."""
        return False


class LetturaTCP(LetturaPeriodica[str]):
    """Legge periodicamente una risposta della VMC (stato, sensori, nome o rete)."""

    def __init__(
        self,
        hass: HomeAssistant,
        entry: ConfigEntry | None,
        client: ClientVMC,
        lettura: Lettura,
    ) -> None:
        """Prepara la lettura con il suo intervallo."""
        super().__init__(
            hass,
            entry,
            f"VMC {lettura.richiesta} {client.host}",
            lettura.intervallo,
        )
        self.client = client
        self.lettura = lettura

    async def _async_update_data(self) -> str:
        """Una lettura: la risposta della VMC, o non disponibile se non risponde. Ripetuta
        subito se non è riuscita per un blocco di Home Assistant (``con_sentinella``)."""
        try:
            valore = await self.con_sentinella(
                lambda: self.client.interroga(self.lettura.richiesta)
            )
        except ErroreVMC as err:
            raise UpdateFailed(str(err)) from err
        if self.lettura.trasforma is not None:
            return self.lettura.trasforma(valore)
        return valore


async def _ping_icmp(host: str) -> bool:
    """Ping con icmplib senza privilegi: True se arriva almeno una risposta."""
    from icmplib import async_ping

    risultato = await async_ping(
        host, count=PING_TENTATIVI, interval=1, timeout=1, privileged=False
    )
    return risultato.packets_received > 0


async def _ping_comando(host: str) -> bool:
    """Ping con il comando di sistema (come il Package), se icmplib non ha i permessi."""
    processo = await asyncio.create_subprocess_exec(
        "ping",
        "-c",
        str(PING_TENTATIVI),
        "-W",
        "1",
        "-w",
        str(PING_DURATA),
        host,
        stdout=asyncio.subprocess.PIPE,
        stderr=asyncio.subprocess.DEVNULL,
    )
    try:
        uscita, _ = await asyncio.wait_for(processo.communicate(), PING_DURATA + 6)
    except TimeoutError:
        processo.kill()
        await processo.wait()
        return False
    return b"bytes from" in uscita


async def raggiungibile(host: str) -> bool:
    """True se la VMC risponde al ping (protocollo ICMP, non la porta 5001)."""
    from icmplib.exceptions import ICMPLibError, SocketPermissionError

    try:
        async with asyncio.timeout(PING_DURATA + 1):
            return await _ping_icmp(host)
    except SocketPermissionError:
        pass
    except (ICMPLibError, OSError, TimeoutError, ValueError):
        return False
    try:
        return await _ping_comando(host)
    except OSError:
        return False


class LetturaPing(LetturaPeriodica[str]):
    """Raggiungibilità della VMC ogni 10 s: ON-Line o OFF-Line, mai non disponibile."""

    def __init__(
        self,
        hass: HomeAssistant,
        entry: ConfigEntry | None,
        host: str,
        prova: Callable[[str], Any] = raggiungibile,
    ) -> None:
        """Prepara il ping verso ``host``."""
        super().__init__(hass, entry, f"VMC ping {host}", 10)
        self.host = host
        self._prova = prova

    async def aggiorna_per_entita(self) -> None:
        """``homeassistant.update_entity`` sul sensore: come il sensore command_line di
        oggi, una lettura con il blocco del giro (saltata se un'altra è in corso, e il giro
        saltato finché questa non finisce) che scrive il sensore; poi Home Assistant lo
        riscrive (due scritture, la seconda senza cambio)."""
        await self.lettura_con_blocco()

    def ritardato(self, sentinella: Sentinella) -> bool:
        """10.3.7: i blocchi del controllo avrebbero fatto finire il ping di una VMC accesa
        dopo il tetto di ``PING_DURATA`` + 1 s, che scade anche con le risposte già
        arrivate. Il ping della VMC accesa rifatto sui blocchi visti: ogni ping aspetta la
        risposta ``RISPOSTA_PING`` s, poi ``PING_PAUSA`` s di pausa; un ping la cui attesa
        tocca un blocco riparte alla fine del blocco, cioè nell'istante libero dopo il
        blocco (non si sposta al blocco che parte da lì).

        10.3.11: rifatto anche con un blocco breve che la Sentinella può non vedere (fra due
        battiti, al più ``BLOCCO_NON_VISTO`` s) in uno qualsiasi dei 3 ping, la cui risposta
        arriva così fino a ``BLOCCO_NON_VISTO`` s più tardi (non oltre l'inizio del blocco
        visto che segue): un blocco breve dopo un blocco visto, o vicino al tetto, poteva far
        finire la VMC accesa dopo il tetto anche con il ping rifatto in tempo."""
        if not sentinella.blocchi:
            return False
        tetto = min(sentinella.fine, sentinella.inizio + PING_DURATA + 1)
        return any(
            self._fine_ping(sentinella, lento) >= tetto
            for lento in range(PING_TENTATIVI)
        )

    @staticmethod
    def _fine_ping(sentinella: Sentinella, lento: int) -> float:
        """La fine del ping della VMC accesa rifatto sui blocchi visti, con il ping
        ``lento`` (10.3.11) la cui risposta arriva fino a ``BLOCCO_NON_VISTO`` s più tardi:
        al più fino all'inizio del blocco visto che segue, perché lì la Sentinella ha
        battuto in tempo (un blocco non visto è finito prima)."""
        invio = sentinella.inizio
        risposta = invio + RISPOSTA_PING
        for tentativo in range(PING_TENTATIVI):
            if tentativo:
                invio = risposta + PING_PAUSA
            libero = False  # invio alla fine di un blocco
            for inizio, fine in sentinella.blocchi:
                if libero and invio == inizio:
                    continue
                if inizio < invio + RISPOSTA_PING and invio < fine:
                    invio = fine
                    libero = True
            risposta = invio + RISPOSTA_PING
            if tentativo == lento:
                risposta = min(
                    [risposta + BLOCCO_NON_VISTO]
                    + [inizio for inizio, _ in sentinella.blocchi if inizio >= risposta]
                )
        return risposta

    async def _async_update_data(self) -> str:
        """Un ping: ON-Line se arriva almeno una risposta, altrimenti OFF-Line. Ripetuto
        subito se è rimasto senza risposte per un blocco di Home Assistant
        (``con_sentinella``), invece di dare un OFF-Line falso."""
        risposta = await self.con_sentinella(lambda: self._prova(self.host), bool)
        return ON_LINE if risposta else OFF_LINE


def tag_versione(dati: Any) -> str:
    """Il tag dell'ultima release, o «Errore Connessione», come il value_template del Package."""
    if isinstance(dati, dict) and dati.get("tag_name"):
        return str(dati["tag_name"]).strip()
    return ERRORE_CONNESSIONE


class LetturaVersione(LetturaPeriodica[str]):
    """Versione dell'ultima release pubblicata, una volta al giorno."""

    def __init__(
        self, hass: HomeAssistant, entry: ConfigEntry | None, url: str = URL_VERSIONE
    ) -> None:
        """Prepara la lettura giornaliera della versione."""
        super().__init__(hass, entry, "VMC versione repository", 86400)
        self.url = url
        # 10.3.12: vero per un minuto dall'inizio di ogni lettura (all'avvio, ogni 24 ore,
        # «Agg. Sensori», pannello «Informazioni»): il pannello allora non rilegge (README:
        # «al massimo una volta al minuto»)
        self.recente = False
        self._fine_recente: CALLBACK_TYPE | None = None

    async def async_refresh(self) -> None:
        """Una lettura; ``recente`` per un minuto da adesso."""
        self._annulla_fine_recente()
        self.recente = True
        self._fine_recente = async_call_later(
            self.hass, ATTESA_PANNELLO_INFORMAZIONI, self._non_piu_recente
        )
        await super().async_refresh()

    @callback
    def _non_piu_recente(self, _ora: datetime) -> None:
        self._fine_recente = None
        self.recente = False

    @callback
    def _annulla_fine_recente(self) -> None:
        if self._fine_recente is not None:
            self._fine_recente()
            self._fine_recente = None

    @callback
    def ferma_periodica(self) -> None:
        """Ferma il giro delle letture e (10.3.12) il minuto di ``recente``: scaricando la
        VMC non resta nessun timer."""
        super().ferma_periodica()
        self._annulla_fine_recente()

    async def _async_update_data(self) -> str:
        """Il tag dell'ultima release; non disponibile se GitHub non risponde."""
        sessione = async_get_clientsession(self.hass)
        try:
            async with sessione.get(
                self.url,
                headers=INTESTAZIONI_VERSIONE,
                timeout=aiohttp.ClientTimeout(total=ATTESA_VERSIONE),
            ) as risposta:
                testo = await risposta.text()
        except (aiohttp.ClientError, TimeoutError) as err:
            raise UpdateFailed(
                f"GitHub non risponde: {motivo_errore(err, ATTESA_VERSIONE)}"
            ) from err
        try:
            dati = json.loads(testo)
        except ValueError:
            dati = None
        return tag_versione(dati)


async def leggi_statistiche(hass: HomeAssistant, nome: str) -> dict[str, Any] | None:
    """Statistiche orarie (media) degli ultimi 84 giorni: la risposta di
    ``recorder.get_statistics``, chiamato come l'azione del Package (stessi dati, stesso
    evento ``call_service``).

    Come ``continue_on_error`` dell'azione: None se il servizio dà un errore di Home
    Assistant che l'azione salterebbe; con un errore che fermerebbe l'azione (registro
    assente, cioè servizio che non c'è, o un errore che non è di Home Assistant)
    ``UpdateFailed``: le medie non si scrivono, come oggi.
    """
    inizio = (dt_util.now() - timedelta(days=GIORNI_STATISTICHE)).replace(microsecond=0)
    dati = {
        "statistic_ids": [
            f"sensor.vmc_{nome}_{statistica}"
            for statistica in (STATISTICA_TEMPERATURA, STATISTICA_UMIDITA)
        ],
        "start_time": inizio.isoformat(),
        "period": "hour",
        "types": ["mean"],
    }
    try:
        return await hass.services.async_call(
            "recorder", "get_statistics", dati, blocking=True, return_response=True
        )
    except HomeAssistantError as err:
        if isinstance(err, CONFIGURATION_ERRORS):
            raise UpdateFailed(
                f"Statistiche per le medie non lette: {motivo_errore(err)}"
            ) from err
        _LOGGER.debug("Statistiche per le medie non lette", exc_info=True)
        return None
    except Exception as err:
        raise UpdateFailed(
            f"Statistiche per le medie non lette: {motivo_errore(err)}"
        ) from err


class LetturaMedie(DataUpdateCoordinator[dict[str, float | int | None]]):
    """Medie interne di 4, 8 e 12 settimane e giorni di dati: all'avvio e ogni ora al minuto 5."""

    def __init__(
        self, hass: HomeAssistant, entry: ConfigEntry | None, nome: str
    ) -> None:
        """Prepara il calcolo delle medie per la VMC ``nome``."""
        super().__init__(
            hass,
            _LOGGER,
            config_entry=entry,
            name=f"VMC medie {nome}",
            update_interval=None,
            request_refresh_debouncer=_rimbalzo(hass),
        )
        self.nome = nome
        self._annulla: Callable[[], None] | None = None

    def avvia_orario(self) -> Callable[[], None]:
        """Ricalcola ogni ora al minuto 5 (time_pattern minutes: 5); restituisce come fermarlo."""

        async def al_minuto_5(_istante: Any) -> None:
            await self.async_refresh()

        self._annulla = async_track_time_change(
            self.hass, al_minuto_5, minute=5, second=0
        )
        return self._annulla

    async def _async_update_data(self) -> dict[str, float | int | None]:
        """Le 7 grandezze calcolate dalle statistiche (senza dati se non si leggono)."""
        risultato = await leggi_statistiche(self.hass, self.nome)
        return calcola_medie(risultato, dt_util.utcnow(), self.nome)
