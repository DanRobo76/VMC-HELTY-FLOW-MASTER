"""10.3.15, giro 21 (agente g21-r2): fine di un'allerta con un comando dell'allerta ancora in viaggio verso la VMC e
la velocità scelta già letta (R2 di g20-v, §4.3 del suo rapporto).

Scenario che sbagliava (famiglia R2 di g20-v, 3 scenari su 112 con la VMC lenta, sulla base 1b0d89b):
``R2|UMIDA|N|L|card|116.5|119``. Umidità partita da Velocità 0 (Velocità 2 di avvio dal 44,05 s); Δ Temp. da 110 s con
il comando 1 d'avvio a 114,0 s (VMC lenta: eseguito a 120,0 s); tasto 2 della finestra Telecomando a 116,5 s (eseguito
a 122,5 s); il ciclo di conferma dell'avvio ripete il comando 1 a 118,05 s (la VMC non l'ha ancora eseguito: arriva a
124,05 s); la Velocità 1 del comando d'avvio è letta a 120,05 s, la Velocità 2 del tasto a 123,0 s; la fine del Δ Temp.
(123,0 s, condizione finita a 119,0 s) trova la VMC alla Velocità 2 (la sua memoria) e non manda nulla, perché la
rilettura allo scadere crede eseguito il comando 1 del 118,05 s: la sua velocità è stata letta dopo l'invio (120,05 s),
ma quella lettura è l'arrivo del comando del 114,0 s, e il Registro tiene ancora in viaggio la ripetizione. A 124,05 s
arriva il comando 1, nessuno rimanda la Velocità 2, l'Umidità memorizza la Velocità 1 (128,05 s) e a fine Umidità la
VMC resta a 1 invece di tornare a 0 (Foglio Logiche A27 N.B. «SE L'ULTIMO COMANDO MANDATO ALLA VMC NON E' ANCORA STATO
ESEGUITO, SI ASPETTA CHE LA VMC LO ESEGUA (MAX 12 SECONDI)», «UNA VELOCITA' SCELTA MENTRE UN COMANDO DELL'AUTOMAZIONE
E' ANCORA IN VIAGGIO VERSO LA VMC NON VIENE CANCELLATA», A21 «LA STESSA VELOCITA' DI AVVIO NON CAMBIA NULLA», D6).

Correzione (package, passo «Rilettura della velocità allo scadere di un'attesa», ciclo «Ultimo comando mandato alla
VMC»): il ciclo aspetta anche l'ultimo comando che il Registro tiene ancora in viaggio (non in dubbio) quando la sua
velocità è già stata letta dopo l'invio (lettura che è l'arrivo di un comando uguale mandato prima: la VMC esegue i
comandi nell'ordine in cui arrivano). Dopo il suo arrivo la guardia rivaluta il trigger e la fine dell'allerta rimanda
la velocità scelta. Il ciclo è lo stesso per tutti gli eventi allo scadere di un'attesa: fine del Δ Temp., del Lim. Δ
PdR, dell'Umidità, degli Inquinanti (le gemelle); un comando in dubbio («@» in fondo: il Registro non sa se la VMC lo
ha già eseguito, per esempio dopo una scelta dall'App) o già tolto dal viaggio non si aspetta, come prima.

Le prove con «rilievo» nel nome falliscono sulla base 1b0d89b e passano dopo; le «regola» passano su tutte e due. I
modelli sono resi da Home Assistant e dal codice tradotto della modalità nativa (``_rendi``: stesso risultato).
"""

from __future__ import annotations

import time
from datetime import timedelta

import pytest
from homeassistant.core import HomeAssistant

from tests.test_v10312_rimando import _rendi
from tests.test_v10313_osservazioni import _passo
from tests.test_v10315_delta_ritorno_memoria import _rilettura
from tests.test_v10315_rilettura_comando_eseguito import _variabile
from tests.test_v10315_qc2_qc5 import COMANDI, IN_VIAGGIO, IP, LETTURE, SCELTA, VENTOLA, _metti

# fine di ogni allerta con un'attesa, con la velocità dell'allerta (il comando ripetuto dal ciclo di conferma) e la
# velocità scelta dall'utente (tasto della finestra Telecomando, già letta)
FINI = {
    "delta_temp_OFF": (1, 2),                     # Δ Temp.: Velocità 1, scelta la velocità di avvio dell'Umidità
    "Rip. Vel. 2 No PdR": (0, 2),                 # Lim. Δ PdR: Velocità 0, scelta la Velocità 2
    "spia_umidita_off": (2, 0),                   # Umidità partita da 0: velocità di avvio, scelta la Velocità 0
    "inquinanti_co2_voc_off": (1, 0),             # Inquinanti partiti da 0: Velocità 1, scelta la Velocità 0
}


def _stato(hass: HomeAssistant, *, comando: int, scelta: int, viaggio: str,
           letta_comando: float = 2.0, letta_scelta: float = 4.95, tasto: float = 1.55) -> tuple[float, float]:
    """R2|UMIDA|N|L|card|116.5|119 in piccolo, con l'ora dello scadere = ora: ripetizione del comando ``comando``
    dell'allerta mandata ``letta_scelta`` s fa (negli ultimi comandi dell'automazione c'è solo lei), tasto ``scelta``
    della finestra Telecomando premuto ``tasto`` s prima della ripetizione, velocità ``comando`` letta ``letta_comando``
    s dopo la ripetizione (l'arrivo del comando d'avvio, mandato prima), velocità ``scelta`` letta ora; Comandi in
    Viaggio ``viaggio`` ({rip} = ora della ripetizione), scritti alla lettura del tasto. Restituisce (ora, ora della ripetizione)."""
    ora = round(time.time(), 1)
    rip = round(ora - letta_scelta, 2)
    _metti(hass, IP, "ON-Line")
    _metti(hass, VENTOLA, f"VMGO,0000{scelta},00000,00000")
    comandi = [0.0] * 8
    comandi[comando] = rip
    _metti(hass, COMANDI, "|".join(str(x) for x in comandi))
    letture = [0.0] * 8
    letture[comando] = round(rip + letta_comando, 2)
    letture[scelta] = ora
    _metti(hass, LETTURE, "|".join(str(x) for x in letture))
    _metti(hass, SCELTA, f"0000{scelta}|{round(rip - tasto, 2)}|scheda", rip - tasto)
    _metti(hass, IN_VIAGGIO, viaggio.format(rip=rip), ora)
    return ora, rip


def _aspetta(hass: HomeAssistant, evento: str, *, viaggio: str, **altri) -> bool:
    """Vero = la rilettura allo scadere dell'attesa di ``evento`` (ora) aspetta il comando (rilettura fra 2 s)."""
    comando, scelta = FINI[evento]
    ora, _rip = _stato(hass, comando=comando, scelta=scelta, viaggio=viaggio.replace("{c}", str(comando)), **altri)
    trigger = {"platform": "template", "id": evento, "for": timedelta(seconds=4)}
    reso = _rendi(hass, _rilettura(), {"trigger": trigger, "repeat": {"index": 1}, "qc5_ora_dello_scadere": ora})
    return reso.strip().lower() == "true"


# 1. La ripetizione ancora in viaggio si aspetta --------------------------------------------------------------------

@pytest.mark.parametrize("evento", list(FINI))
async def test_rilievo_ripetizione_ancora_in_viaggio_si_aspetta(hass: HomeAssistant, evento: str) -> None:
    """R2|UMIDA|N|L|card|116.5|119 (e le gemelle): la ripetizione del comando dell'allerta è ancora in viaggio (il
    Registro la tiene, non in dubbio) e la sua velocità è stata letta dopo l'invio per l'arrivo del comando d'avvio:
    la rilettura la aspetta (sulla base 1b0d89b no: la fine non mandava nulla e la ripetizione cancellava la scelta)."""
    assert _aspetta(hass, evento, viaggio="6.5|{c}@{rip}") is True


@pytest.mark.parametrize("letta_scelta", [0.5, 3.0, 5.95, 11.0])
async def test_rilievo_ogni_istante_della_fine(hass: HomeAssistant, letta_scelta: float) -> None:
    """Fine del Δ Temp. a ogni istante fra la lettura della scelta e l'arrivo della ripetizione (fino a 12 s dall'invio):
    la rilettura aspetta."""
    assert _aspetta(hass, "delta_temp_OFF", viaggio="6.5|{c}@{rip}", letta_comando=min(2.0, letta_scelta - 0.3),
                    letta_scelta=letta_scelta) is True


# 2. I bordi: come prima ----------------------------------------------------------------------------------------------

@pytest.mark.parametrize("evento", list(FINI))
async def test_regola_ripetizione_in_dubbio_non_si_aspetta(hass: HomeAssistant, evento: str) -> None:
    """La ripetizione in dubbio («@» in fondo: il Registro non sa se la VMC l'ha già eseguita, per esempio dopo una
    scelta dall'App): non si aspetta, come prima."""
    assert _aspetta(hass, evento, viaggio="6.5|{c}@{rip}@") is False


@pytest.mark.parametrize("evento", list(FINI))
async def test_regola_ripetizione_arrivata_non_si_aspetta(hass: HomeAssistant, evento: str) -> None:
    """La ripetizione già tolta dal viaggio dal Registro (arrivata): non si aspetta, come prima."""
    assert _aspetta(hass, evento, viaggio="6.5") is False


@pytest.mark.parametrize("evento", list(FINI))
async def test_regola_comando_mai_letto_si_aspetta(hass: HomeAssistant, evento: str) -> None:
    """Velocità del comando mai letta dopo l'invio (letta prima): si aspetta, come prima."""
    assert _aspetta(hass, evento, viaggio="6.5|{c}@{rip}", letta_comando=-30.0) is True


async def test_regola_oltre_i_12_secondi_non_si_aspetta(hass: HomeAssistant) -> None:
    """Al massimo 12 s dall'invio (A27 N.B. «MAX 12 SECONDI»): con la ripetizione mandata 12,5 s fa non si aspetta."""
    assert _aspetta(hass, "delta_temp_OFF", viaggio="6.5|{c}@{rip}", letta_scelta=12.5) is False


AVVII = ["delta_temp_ON", "PdR Avvio -> Imposta Velocità 0", "inquinanti_co2_voc_on", "spia_umidita_on"]


def _allo_scadere(hass: HomeAssistant, evento: str, *, viaggio: str) -> str:
    """``qc5_velocita_allo_scadere`` all'avvio ``evento`` (scadere = ora): ripetizione di un comando 3
    dell'automazione ancora in viaggio, tasto 2 premuto prima della ripetizione e letto ora, la Velocità 3 letta dopo
    la ripetizione per l'arrivo del comando di prima."""
    ora, _rip = _stato(hass, comando=3, scelta=2, viaggio=viaggio.replace("{c}", "3"))
    return _rendi(hass, _variabile("qc5_velocita_allo_scadere"),
                  {"trigger": {"id": evento}, "qc5_ora_dello_scadere": ora}).strip()


@pytest.mark.parametrize("evento", AVVII)
async def test_rilievo_gemella_velocita_allo_scadere(hass: HomeAssistant, evento: str) -> None:
    """Gemella nella velocità allo scadere dell'attesa dell'avvio (QC5 A): la ripetizione ancora in viaggio è l'ultimo
    comando mandato fino allo scadere e non ancora eseguito, la VMC ci andrà (sulla base 1b0d89b: la velocità letta)."""
    assert _allo_scadere(hass, evento, viaggio="6.5|{c}@{rip}") == "00003"


@pytest.mark.parametrize("evento", AVVII)
async def test_regola_gemella_in_dubbio(hass: HomeAssistant, evento: str) -> None:
    """La stessa ripetizione in dubbio: la velocità letta, come prima."""
    assert _allo_scadere(hass, evento, viaggio="6.5|{c}@{rip}@") == "00002"


def test_rilievo_testo_del_passo() -> None:
    """La frase nuova è nella descrizione del ciclo della rilettura, con le celle del Foglio; la prova nel ciclo guarda
    il Registro (comando non in dubbio)."""
    passo = _passo("Rilettura della velocità allo scadere di un'attesa")
    testo = " ".join(str(p.get("alias", "")) for p in passo["then"] if isinstance(p, dict))
    assert testo.count("anche con la sua velocità già letta dopo l'invio, se quella lettura è l'arrivo di un comando "
                       "uguale mandato prima e il Registro lo tiene ancora in viaggio, per esempio la ripetizione del "
                       "ciclo di conferma") == 1
    assert "«UNA VELOCITA' SCELTA MENTRE UN COMANDO DELL'AUTOMAZIONE E' ANCORA IN VIAGGIO VERSO LA VMC NON VIENE " \
           "CANCELLATA»" in testo
    ciclo = _rilettura()
    assert "(r[ns.i] < ns.ts or nv.non_in_dubbio and r[ns.i] - ns.ts >= 0.05)" in ciclo
    assert "{%- set nv.non_in_dubbio = nv.non_in_dubbio or x | length == 2 -%}" in ciclo
    # gemella: la velocità allo scadere dell'attesa dell'avvio (QC5 A) ha la stessa prova
    allo_scadere = _variabile("qc5_velocita_allo_scadere")
    assert "(r[ns.i] < ns.ts or nv.non_in_dubbio and r[ns.i] - ns.ts >= 0.05)" in allo_scadere
    assert "{%- set nv.non_in_dubbio = nv.non_in_dubbio or x | length == 2 -%}" in allo_scadere
