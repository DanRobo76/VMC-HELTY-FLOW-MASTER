"""10.3.12 (audit A2-N2): il tetto di 5 s di un comando alla VMC e il motivo nel registro.

``ClientVMC.comanda`` tiene tutto lo scambio entro ``DURATA_COMANDO`` (5 s, come ``timeout 5``
davanti a nc). Con un collegamento lento (dentro i 3 s) e nessuna risposta il tetto scadeva
quando il comando era già partito: ``comanda`` sollevava ``TimeoutError`` e il registro diceva
«non inviato alla VMC: » con il motivo vuoto, anche se la VMC lo aveva ricevuto. Ora un
comando partito senza risposta conta come inviato (docstring di ``comanda``); se il tetto
scade prima dell'invio l'errore dice il motivo, e il registro non ha mai il motivo vuoto.
I tempi restano quelli fissi: qui sono ridotti solo con ``patch`` per non aspettare 5 s.
"""

from __future__ import annotations

import asyncio
import logging
from unittest.mock import patch

import pytest

from custom_components.vmc_master.nativa import client as modulo_client
from custom_components.vmc_master.nativa.client import ClientVMC, ErroreVMC
from custom_components.vmc_master.nativa.motore.interni import ComandiVMC

pytestmark = pytest.mark.usefixtures("socket_enabled")

TETTO = 0.5
ATTESA = 0.3
COLLEGAMENTO = 0.25  # dentro l'attesa del collegamento; con l'attesa della risposta > TETTO


class _VMCMuta:
    """Una VMC finta che riceve il comando e non risponde."""

    def __init__(self) -> None:
        self.ricevuti: list[str] = []
        self.server: asyncio.Server | None = None

    async def _gestisci(self, lettore, scrittore) -> None:
        self.ricevuti.append((await lettore.readline()).decode().strip())
        await lettore.read()  # nessuna risposta: fino alla chiusura del client
        scrittore.close()

    async def avvia(self) -> int:
        self.server = await asyncio.start_server(self._gestisci, "127.0.0.1", 0)
        return self.server.sockets[0].getsockname()[1]

    async def ferma(self) -> None:
        assert self.server is not None
        self.server.close()
        await self.server.wait_closed()


def _collegamento_lento(originale):
    async def apri(*argomenti, **kwargs):
        await asyncio.sleep(COLLEGAMENTO)
        return await originale(*argomenti, **kwargs)

    return apri


class _Minimo:
    """Quanto serve a ``ComandiVMC._invia``: solo ``invia``."""

    def __init__(self, invia) -> None:
        self.invia = invia


async def test_comando_partito_senza_risposta_conta_come_inviato(caplog) -> None:
    """Il tetto scade mentre si aspetta la risposta: il comando è arrivato alla VMC e conta
    come inviato («» e riuscito), niente «non inviato» nel registro (sulla 10.3.11:
    TimeoutError, riuscito=False, «non inviato alla VMC: » senza motivo)."""
    vmc = _VMCMuta()
    porta = await vmc.avvia()
    client = ClientVMC("127.0.0.1", porta, attesa=ATTESA)
    try:
        with (
            patch.object(modulo_client, "DURATA_COMANDO", TETTO),
            patch("asyncio.open_connection", _collegamento_lento(asyncio.open_connection)),
            caplog.at_level(logging.ERROR),
        ):
            inizio = asyncio.get_running_loop().time()
            uscita, riuscito = await ComandiVMC._invia(
                _Minimo(client.comanda), "vmc_master_velocita_2", "VMWH0000002"
            )
            durata = asyncio.get_running_loop().time() - inizio
    finally:
        await vmc.ferma()
    assert vmc.ricevuti == ["VMWH0000002"]
    assert (uscita, riuscito) == ("", True)
    assert "non inviato" not in caplog.text
    # il tetto resta: lo scambio finisce quando scade (più la chiusura)
    assert TETTO <= durata < TETTO + ATTESA


async def test_tetto_scaduto_prima_dell_invio_dice_il_motivo(caplog) -> None:
    """Il tetto scade mentre il comando sta ancora partendo: ErroreVMC con il motivo, e il
    registro non finisce con «:»."""

    class ScrittoreFermo:
        def write(self, _dati) -> None:
            pass

        async def drain(self) -> None:
            await asyncio.sleep(5)

        def close(self) -> None:
            pass

        async def wait_closed(self) -> None:
            pass

    client = ClientVMC("127.0.0.1", 1, attesa=ATTESA)

    async def collega():
        await asyncio.sleep(COLLEGAMENTO)
        return asyncio.StreamReader(), ScrittoreFermo()

    with (
        patch.object(modulo_client, "DURATA_COMANDO", TETTO),
        patch.object(client, "_collega", collega),
    ):
        with pytest.raises(ErroreVMC) as errore:
            await client.comanda("VMWH0000001")
        assert str(errore.value) == (
            f"invio di 'VMWH0000001' non riuscito: nessuna risposta entro {TETTO:g} secondi"
        )
        with caplog.at_level(logging.ERROR):
            assert await ComandiVMC._invia(
                _Minimo(client.comanda), "vmc_master_velocita_1", "VMWH0000001"
            ) == ("", False)
    assert caplog.records[-1].getMessage() == (
        "vmc_master_velocita_1: comando 'VMWH0000001' non inviato alla VMC: invio di "
        f"'VMWH0000001' non riuscito: nessuna risposta entro {TETTO:g} secondi"
    )


@pytest.mark.parametrize(
    ("errore", "motivo"),
    [
        (TimeoutError(), "nessuna risposta in tempo"),
        (ConnectionResetError(), "ConnectionResetError"),
        (ErroreVMC("VMC non raggiungibile"), "VMC non raggiungibile"),
    ],
)
async def test_registro_mai_senza_motivo(caplog, errore, motivo) -> None:
    """Un errore senza testo da chi invia: il registro dice comunque il motivo."""

    async def invia(_testo: str) -> str:
        raise errore

    with caplog.at_level(logging.ERROR):
        assert await ComandiVMC._invia(_Minimo(invia), "vmc_master_velocita_3", "X") == (
            "",
            False,
        )
    assert caplog.records[-1].getMessage() == (
        f"vmc_master_velocita_3: comando 'X' non inviato alla VMC: {motivo}"
    )
