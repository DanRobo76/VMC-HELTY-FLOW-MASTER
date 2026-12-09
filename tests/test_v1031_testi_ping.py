"""10.3.1: testi del Ping e della finestra «Timer Lettura Dati VMC» (il comportamento non cambia).

- Le durate del controllo Ping scritte nella scheda e nel README sono quelle del codice:
  icmplib manda i tentativi uno dopo l'altro (risposta attesa al massimo ``timeout``, poi
  ``interval`` di pausa), quindi con la VMC che risponde il controllo finisce dopo
  (tentativi - 1) x interval = 2 s, senza risposte dopo tentativi x timeout + (tentativi - 1)
  x interval = 5 s, al tetto di ``PING_DURATA + 1`` = 5 s (non «al massimo 4 secondi», che
  vale solo per il comando ping di riserva ``-w 4``).
- Le stesse durate misurate davvero: ``raggiungibile`` dell'integrazione con l'``async_ping``
  vero di icmplib e una presa finta (VMC che risponde subito, o che non risponde mai).
- La finestra «Timer Lettura Dati VMC»: come si legge il tempo, che cosa legge ogni voce,
  che cosa è la riga sotto ogni voce (da quanto tempo quel conto è ripartito, non sempre
  l'ultima lettura) e che cosa segna il conto del Ping.
"""

from __future__ import annotations

import asyncio
import re
import time
from pathlib import Path
from unittest.mock import patch

import pytest

import custom_components.vmc_master  # noqa: F401  (si prova anche da solo)

RADICE = Path(__file__).resolve().parents[1]
SCHEDA = RADICE / "custom_components/vmc_master/nativa/scheda_nativa.txt"
LETTURE = RADICE / "custom_components/vmc_master/nativa/letture.py"
README = (RADICE / "README.md", RADICE / ".github/README.md")


def _testo(percorso: Path) -> str:
    return " ".join(percorso.read_text(encoding="utf-8").split())


def _durate() -> tuple[int, int, int, int]:
    """Tentativi e durate del controllo Ping dal codice: con risposta, senza risposta (al
    tetto del ping con icmplib) e con il comando ping di riserva."""
    codice = LETTURE.read_text(encoding="utf-8")
    tentativi = int(re.search(r"^PING_TENTATIVI = (\d+)", codice, re.MULTILINE).group(1))
    durata = int(re.search(r"^PING_DURATA = (\d+)", codice, re.MULTILINE).group(1))
    chiamata = re.search(
        r"async_ping\(\s*host, count=PING_TENTATIVI, interval=(\d+), timeout=(\d+),"
        r" privileged=False\s*\)",
        codice,
    )
    assert chiamata, "la chiamata ad async_ping è cambiata"
    pausa, attesa = int(chiamata.group(1)), int(chiamata.group(2))
    tetto = re.search(r"asyncio\.timeout\(PING_DURATA \+ (\d+)\)", codice)
    assert tetto, "il tetto del ping con icmplib è cambiato"
    acceso = (tentativi - 1) * pausa
    spento = min(tentativi * attesa + (tentativi - 1) * pausa, durata + int(tetto.group(1)))
    return tentativi, acceso, spento, durata


def test_durate_del_codice() -> None:
    assert _durate() == (3, 2, 5, 4)


class _Presa:
    """Al posto di ICMPv4Socket: nessuna presa vera (non servono permessi)."""

    def __init__(self, source=None, privileged=True) -> None:
        pass


def _presa_asincrona(risponde: bool):
    from icmplib.exceptions import TimeoutExceeded
    from icmplib.models import ICMPReply

    class _PresaAsincrona:
        """Al posto di AsyncSocket: la VMC risponde subito a ogni ping, o mai."""

        def __init__(self, presa) -> None:
            pass

        def __enter__(self):
            return self

        def __exit__(self, *_dati) -> None:
            pass

        def send(self, richiesta) -> None:
            richiesta._time = time.time()

        async def receive(self, richiesta=None, timeout=2):
            if risponde:
                return ICMPReply(
                    richiesta.destination, 4, richiesta.id, richiesta.sequence, 0, 0,
                    64, time.time(),
                )
            await asyncio.sleep(timeout)
            raise TimeoutExceeded(timeout)

    return _PresaAsincrona


@pytest.mark.parametrize("risponde", [True, False], ids=["accesa", "spenta"])
async def test_durata_misurata(risponde: bool) -> None:
    """``raggiungibile`` vero, ``async_ping`` vero di icmplib, presa finta."""
    from custom_components.vmc_master.nativa.letture import raggiungibile

    _tentativi, acceso, spento, _durata = _durate()
    with (
        patch("icmplib.ping.ICMPv4Socket", _Presa),
        patch("icmplib.ping.AsyncSocket", _presa_asincrona(risponde)),
    ):
        inizio = time.monotonic()
        esito = await raggiungibile("192.0.2.10")
        durata = time.monotonic() - inizio
    assert esito is risponde
    atteso = acceso if risponde else spento
    assert atteso - 0.05 <= durata <= atteso + 0.6, durata


def test_scheda_controllo_ping() -> None:
    testo = _testo(SCHEDA)
    tentativi, acceso, spento, durata = _durate()
    assert f"al massimo {durata} secondi" not in testo
    # 10.3.2: i ping partono uno dopo l'altro (1 s di attesa al massimo, poi 1 s di pausa),
    # non «uno al secondo» (tests/test_v1032_testi.py)
    assert testo.count(
        f"Home Assistant la controlla ogni 10 secondi. Ogni controllo invia {tentativi} ping"
        " uno dopo l'altro: per ognuno aspetta la risposta al massimo 1 secondo, poi fa 1"
        " secondo di pausa; basta una risposta perché la VMC risulti ON-Line. Con la VMC"
        " accesa il controllo dura circa"
        f" {acceso} secondi. Con la VMC spenta nessun ping riceve risposta: OFF-Line compare"
        f" quando anche il terzo resta senza risposta, circa {spento} secondi dopo l'inizio"
        f" del controllo, quindi da circa {spento} a circa {spento + 10} secondi dopo lo"
        " spegnimento (dipende da quando parte il controllo). OFF-Line compare già al primo"
        " controllo senza risposta; i 32 secondi di «Rilevazione Black-Out tra» servono solo"
        " a considerare la VMC in Black-Out."
    ) == 1


def test_scheda_finestra_timer() -> None:
    testo = _testo(SCHEDA)
    _tentativi, acceso, spento, _durata = _durate()
    inizio = testo.index("<b>Timer Lettura Dati VMC.</b>")
    voce = testo[inizio : testo.index("</td></tr></table>", inizio)]
    assert "sotto ogni voce da quanto tempo è avvenuta l'ultima lettura" not in voce
    for parte in (
        "calcolato dall'ultima lettura registrata. Il tempo si legge come un timer: «9»"
        " sono 9 secondi, «13:38» sono 13 minuti e 38 secondi, «15:33:25» sono 15 ore, 33"
        " minuti e 25 secondi.",
        "Sensori Ventilazione (comando VMGH?) legge velocità, LED del pannello, sensori"
        " accesi o spenti e portata; Sensori Ambientali (comando VMGI?) legge temperature,"
        " umidità, CO₂ e VOC delle sonde della VMC; Sensori Lan (VMSL?) legge i dati di rete"
        " e Sensore Nome (VMNM?) il nome della VMC.",
        "Sotto ogni voce c'è da quanto tempo quel conto è ripartito: per Ping e Sensori"
        " Ventilazione è l'ultima lettura (appena aperta la finestra, l'apertura), per le"
        " altre può essere anche un riallineamento del conto o l'apertura della finestra;"
        " l'ultima lettura vera è l'intervallo meno"
        " il tempo che manca (es. Sensori Ambientali a 13:38: 20:27 meno 13:38, cioè 6"
        " minuti e 49 secondi fa).",
        "Per il Ping l'ultima lettura registrata è la fine del controllo precedente: il"
        f" controllo successivo parte di solito quando il conto segna circa {acceso}-{acceso + 1}"
        f" secondi e, con la VMC spenta, OFF-Line compare circa {spento} secondi dopo, quando"
        " il conto è già ripartito.",
        "Il conto è solo un'indicazione, riallineata una volta al minuto se è spostata di"
        " più di 2 secondi: non è lui a far partire le letture.",
    ):
        assert voce.count(parte) == 1, parte
    # l'esempio: 1227 s (Sensori Ambientali) sono 20:27, e 20:27 - 13:38 = 6:49
    assert divmod(1227, 60) == (20, 27)
    assert divmod(1227 - (13 * 60 + 38), 60) == (6, 49)


def test_countdown_riallineato_come_dice_il_testo() -> None:
    """Il conto del Ping parte dall'ultima lettura registrata (last_reported) e si
    riallinea una volta al minuto solo se è spostato di più di 2 secondi."""
    pacchetto = (
        RADICE / "custom_components/vmc_master/package/vmc_master.yaml"
    ).read_text(encoding="utf-8")
    inizio = pacchetto.index('- id: "vmc_master_countdown_letture_vmc"')
    automazione = pacchetto[inizio : pacchetto.index("################### Fine", inizio)]
    assert 'minutes: "/1"' in automazione
    assert "last_reported" in automazione
    assert "(scarto | float(9999)) > 2" in automazione
    assert "'ping': ['sensor.vmc_master_status_ip', 10]" in automazione


@pytest.mark.parametrize("percorso", README, ids=lambda p: p.parent.name or "radice")
def test_readme_ping_e_timer(percorso: Path) -> None:
    testo = _testo(percorso)
    tentativi, acceso, spento, durata = _durate()
    assert f"al massimo {durata} secondi" not in testo
    assert f"at most {durata} seconds" not in testo
    assert "da quanto tempo è avvenuta l'ultima lettura" not in testo
    assert "how long ago the last read happened" not in testo
    assert testo.count(
        "[Sensori - Selezionati → Timer Lettura Dati VMC]. Sensori Ventilazione legge"
        " velocità, LED del pannello, sensori accesi o spenti e portata; Sensori Ambientali"
        " legge temperature, umidità, CO₂ e VOC delle sonde della VMC. Il tempo si legge come"
        " un timer: «13:38» sono 13 minuti e 38 secondi. Sotto ogni voce c'è da quanto tempo"
        " quel conto è ripartito: per Ping e Sensori Ventilazione è l'ultima lettura (appena"
        " aperta la finestra, l'apertura), per le altre può essere anche un riallineamento del"
        " conto o l'apertura della finestra. Ogni controllo Ping invia"
        f" {tentativi} ping uno dopo l'altro: per ognuno aspetta la risposta al massimo 1"
        " secondo, poi fa 1 secondo di pausa. Basta una risposta"
        f" perché la VMC risulti ON-Line, e il controllo dura circa {acceso} secondi; se"
        f" nessun ping riceve risposta, OFF-Line compare circa {spento} secondi dopo l'inizio"
        " del controllo. Il conto alla rovescia del Ping parte dalla fine del controllo"
        " precedente: il controllo successivo comincia di solito quando il conto segna circa"
        # 10.3.11: dopo, la frase sulla ripetizione (tests/nativa/test_v10311_letture.py)
        f" {acceso}-{acceso + 1} secondi. Se Home Assistant resta fermo"
    ) == 1
    assert testo.count(
        "[Sensori - Selezionati → Timer Lettura Dati VMC]. Sensori Ventilazione reads"
        " speed, panel LEDs, sensors on or off and airflow; Sensori Ambientali reads"
        " temperatures, humidity, CO₂ and VOC from the unit's probes. The time reads like a"
        " timer: «13:38» is 13 minutes and 38 seconds. Under each item is how long ago that"
        " countdown restarted: for Ping and Sensori Ventilazione it is the last read (right"
        " after the window opens, the opening), for the others it can also be a realignment of"
        " the countdown or the opening of the window. Each Ping check sends"
        f" {tentativi} pings one after the other: for each it waits at most 1 second for the"
        " reply, then pauses 1 second. One reply is enough for"
        f" the unit to be ON-Line, and the check takes about {acceso} seconds; if no ping gets"
        f" a reply, OFF-Line appears about {spento} seconds after the check starts. The Ping"
        " countdown starts from the end of the previous check: the next check usually begins"
        f" when the countdown shows about {acceso}-{acceso + 1} seconds. If Home Assistant"
        " stays stopped"
    ) == 1
