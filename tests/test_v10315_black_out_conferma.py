"""10.3.15, giro 13 (Classe F del controllo completo, Black-Out): il ripristino finisce quando la VMC lo conferma.

Caso F|C|UMID|s0|L0.5|D10|V1|card_u|0|112.8 (e altri 41 della Classe F con l'Umidità partita da Velocità 0): rimando
della Velocità 3 a 111,05 s nel ciclo del ripristino dopo il Black-Out (ramo «Black-Out Off Vel. 3»), VMC a 3 a 111,55,
conferma letta con la rilettura a 112,05; Velocità 0 scelta dalla finestra a 112,8. Il ciclo di conferma controllava
la condizione di uscita (until) solo alla fine del giro di 4,05 s: la memoria del Black-Out (le spie delle velocità)
restava accesa fino a 115,1 s anche con la conferma già letta a 112,05, e il riavvio dell'Umidità dalla Velocità 0
(A27 «L'UMIDITA' CHE HA AVVIATO LA VMC DA VELOCITA' 0, CHE LA RIPORTA ALLA VELOCITA' DI AVVIO», 4 s), che chiede le spie
spente, partiva a 119,1 invece che 4 s dopo la Velocità 0. Foglio A23: il ripristino finisce quando la VMC lo
conferma; nessuna cella dà alle allerte il resto del giro di 4,05 s come attesa in più.

Dalla 10.3.15 (giro 13) nei 30 cicli «Ripristino dopo il Black-Out: ripete il comando...» degli 8 rami l'attesa finale
del giro è un «wait_template» con la stessa condizione dell'until e come timeout il tempo che manca a 4,05 s dall'invio
(continue_on_timeout): il giro finisce appena la VMC conferma il ripristino (o l'utente sceglie un'altra velocità, o un
nuovo Black-Out è rilevato) e le spie si spengono subito; senza conferma il comando si ripete ogni 4,05 s come prima.
Stesso cambio nei 30 corpi del motore nativo (generato_fase4: ``r.attendi`` con il modello dell'until).

Le prove con «rilievo» nel nome falliscono sulla base 6c7d9be e passano dopo; le «regola» passano su tutte e due.
"""

from __future__ import annotations

import asyncio
import re
from datetime import timedelta
from pathlib import Path
from typing import Any

import pytest
from homeassistant.core import HomeAssistant, ServiceCall, SupportsResponse, callback
from homeassistant.helpers.event import async_call_later
from homeassistant.setup import async_setup_component
from homeassistant.util import dt as dt_util
from pytest_homeassistant_custom_component.common import async_fire_time_changed_exact

from custom_components.vmc_master.nativa.motore.generato_fase4 import modelli as modelli_nativi
from tests.test_v10314_ripetizione_cadenza import SERVIZI, _attesa_nuova, _file

RADICE = Path(__file__).resolve().parents[1]
GENERATO = RADICE / "custom_components" / "vmc_master" / "nativa" / "motore" / "generato_fase4"
ALIAS_CICLO = "Ripristino dopo il Black-Out: ripete il comando finché la VMC non lo esegue e solo dopo spegne le spie"
ALIAS_CONFERMA = "Attesa del resto del giro (fino a 4,05 Secondi dall'invio), che finisce appena la VMC conferma"
LETTURA = "sensor.vmc_master_status_ventola_lettura_codice_interpretato"
GREZZA = "sensor.vmc_master_status_ventola"
BLACK_OUT = "binary_sensor.vmc_master_black_out_rilevato"
SCELTA = "input_text.vmc_master_ultima_scelta_utente"
FINE = "vmc_master_prova_fine_del_ripristino"
CICLI = 30
OBIETTIVO = re.compile(rf"^\{{\{{ states\('{LETTURA}'\) == ('([^']+)'|nome_fine_allerta) and ")


def _cicli_del_ripristino(nodo: Any):
    """I passi ``repeat`` dei cicli del ripristino dopo il Black-Out (alias del ciclo), nell'ordine del file."""
    if isinstance(nodo, dict):
        if str(nodo.get("alias", "")).startswith(ALIAS_CICLO) and isinstance(nodo.get("repeat"), dict):
            yield nodo["repeat"]
        for valore in nodo.values():
            yield from _cicli_del_ripristino(valore)
    elif isinstance(nodo, list):
        for valore in nodo:
            yield from _cicli_del_ripristino(valore)


def _tutti() -> list[dict]:
    return list(_cicli_del_ripristino(_file("vmc_master_automazione.txt")))


def _condizione(ripeti: dict) -> str:
    (fine,) = ripeti["until"]
    assert fine["condition"] == "template"
    return fine["value_template"]


# ------------------------------------------------------------------ forma: package e motore nativo
def test_regola_trenta_cicli_del_ripristino() -> None:
    """I cicli del ripristino dopo il Black-Out negli 8 rami sono 30, ognuno con un solo until (template)."""
    cicli = _tutti()
    assert len(cicli) == CICLI
    for ripeti in cicli:
        assert OBIETTIVO.match(_condizione(ripeti)), _condizione(ripeti)[:120]
        assert f"is_state('{BLACK_OUT}', 'on')" in _condizione(ripeti)


def test_rilievo_il_giro_finisce_alla_conferma_nel_package() -> None:
    """L'ultimo passo del giro è l'attesa della conferma: stessa condizione dell'until, timeout = il tempo che manca a
    4,05 s dall'invio, poi si continua (il controllo dell'until alla fine del giro resta com'era)."""
    for ripeti in _tutti():
        ultimo = ripeti["sequence"][-1]
        assert isinstance(ultimo, dict) and "delay" not in ultimo, ultimo
        assert set(ultimo) == {"alias", "wait_template", "timeout", "continue_on_timeout"}, ultimo
        assert str(ultimo["alias"]).startswith(ALIAS_CONFERMA)
        assert ultimo["wait_template"] == _condizione(ripeti)
        assert ultimo["timeout"] == {"hours": 0, "minutes": 0, "seconds": _attesa_nuova(3), "milliseconds": 0}
        assert ultimo["continue_on_timeout"] is True
        # nessun testo per l'utente nuovo sul Black-Out che parli della Velocità 1
        assert "Velocità 1" not in str(ultimo["alias"])


def test_rilievo_il_giro_finisce_alla_conferma_nel_motore_nativo() -> None:
    """I 30 corpi tradotti finiscono con ``r.attendi`` sul modello dell'until (stesso testo del package) e con il
    timeout del tempo che manca a 4,05 s."""
    condizioni = {_condizione(r) for r in _tutti()}
    attesa = [f for f in vars(modelli_nativi).values()
              if (getattr(f, "sorgente", None) or "").strip() == _attesa_nuova(3)]
    assert len(attesa) == 1
    righe = [r.strip() for f in sorted(GENERATO.glob("motore*.py")) for r in f.read_text(encoding="utf-8").split("\n")
             if r.strip().startswith("await r.attendi(") and ALIAS_CONFERMA in r]
    assert len(righe) == CICLI
    for riga in righe:
        trovato = re.fullmatch(r"await r\.attendi\(M\.(m\d+), timeout=\{'hours': 0, 'minutes': 0, 'seconds': "
                               r"Modello\(M\.(m\d+)\), 'milliseconds': 0\}, alias=\".*\"\)", riga)
        assert trovato is not None, riga
        assert trovato.group(2) == attesa[0].__name__
        assert getattr(modelli_nativi, trovato.group(1)).sorgente.strip() in condizioni


# ------------------------------------------------------------------ il giro in Home Assistant, con i cicli veri
async def _giro(hass: HomeAssistant, freezer, ripeti: dict, conferma: float | None, scelta: float | None = None,
                durata: float = 10.0) -> tuple[list[float], float | None]:
    """Il ciclo vero del package dentro uno script con l'orologio finto. La VMC esegue ogni comando in 0,05 s; con
    ``conferma`` la velocità ripristinata si legge ``conferma`` secondi dopo il primo comando (prima della rilettura:
    la rilettura la trova; dopo: arriva con una lettura successiva), altrimenti la lettura resta quella di prima. Con
    ``scelta`` l'utente sceglie un'altra velocità a quell'istante (Ultima Scelta). Restituisce gli istanti dei comandi e
    della fine del ciclo, contati dal primo comando."""
    condizione = _condizione(ripeti)
    trovato = OBIETTIVO.match(condizione)
    obiettivo = trovato.group(2) or "Velocità 3"
    prima = "Velocità 2" if obiettivo != "Velocità 2" else "Velocità 4"
    ore: list[float] = []
    fine: list[float] = []
    annulla: list[Any] = []

    def _alle(secondi: float, azione: Any) -> None:
        @callback
        def _esegui(_ora: Any) -> None:
            azione()

        annulla.append(async_call_later(hass, secondi, _esegui))

    async def comando(chiamata: ServiceCall) -> dict:
        ore.append(dt_util.utcnow().timestamp())
        fatto = hass.loop.create_future()
        _alle(0.05, lambda: fatto.done() or fatto.set_result(None))
        await fatto
        return {"stdout": "", "stderr": "", "returncode": 0}

    async def nulla(chiamata: ServiceCall) -> None:
        return

    for servizio in SERVIZI:
        hass.services.async_register("shell_command", servizio, comando, supports_response=SupportsResponse.OPTIONAL)
    hass.services.async_register("homeassistant", "update_entity", nulla)
    for servizio in ("turn_on", "turn_off"):
        hass.services.async_register("input_boolean", servizio, nulla)
    # @callback: l'ora di quando il bus consegna l'evento, non di quando un thread dell'esecutore
    # farebbe girare una funzione normale
    hass.bus.async_listen(FINE, callback(lambda _evento: fine.append(dt_util.utcnow().timestamp())))
    freezer.move_to("2026-12-15 10:00:00+00:00")
    hass.states.async_set(BLACK_OUT, "off")
    hass.states.async_set(GREZZA, "00002")
    hass.states.async_set(LETTURA, prima)
    hass.states.async_set(SCELTA, "")
    inizio = dt_util.utcnow().timestamp()
    if conferma is not None:
        _alle(conferma, lambda: hass.states.async_set(LETTURA, obiettivo))
    if scelta is not None:
        _alle(scelta, lambda: hass.states.async_set(SCELTA, f"Velocità 4|{inizio + scelta}"))
    variabili = {"vel_prima_del_comando": prima, "ora_prima_del_comando": round(inizio, 1),
                 "comando_fine_allerta": "velocita_3", "nome_fine_allerta": "Velocità 3"}
    sequenza = [{"variables": variabili}, {"repeat": ripeti}, {"event": FINE}]
    assert await async_setup_component(hass, "script", {"script": {"ripristino": {"sequence": sequenza}}})
    await hass.services.async_call("script", "turn_on", {"entity_id": "script.ripristino"})
    for _ in range(round(durata / 0.05)):
        freezer.tick(timedelta(seconds=0.05))
        async_fire_time_changed_exact(hass)
        for _ in range(20):
            await asyncio.sleep(0)
    await hass.services.async_call("script", "turn_off", {"entity_id": "script.ripristino"}, blocking=True)
    for togli in annulla:
        togli()
    assert ore, "nessun comando"
    zero = ore[0]
    return [round(o - zero, 2) for o in ore], (round(fine[0] - zero, 2) if fine else None)


@pytest.mark.parametrize("indice", range(CICLI))
async def test_rilievo_conferma_letta_con_la_rilettura(hass: HomeAssistant, freezer, indice: int) -> None:
    """La VMC esegue il comando (0,05 s) e la rilettura dopo 1 s la conferma: il ciclo finisce a 1,05 s, un comando
    solo (prima: a 4,05 s, con la memoria del Black-Out accesa altri 3 s)."""
    ore, fine = await _giro(hass, freezer, _tutti()[indice], conferma=0.5)
    assert ore == [0.0]
    # 1,05 s (a passi di 0,05 s dell'orologio finto: qualche passo in più con la macchina carica), comunque prima della
    # fine del giro di 4,05 s
    assert fine is not None and 1.0 <= fine < 2.0


@pytest.mark.parametrize("indice", [0, 1, 11, 29])
async def test_rilievo_conferma_letta_dopo_la_rilettura(hass: HomeAssistant, freezer, indice: int) -> None:
    """La conferma arriva con una lettura a 2,5 s (dopo la rilettura): il ciclo finisce allora (prima: a 4,05 s)."""
    ore, fine = await _giro(hass, freezer, _tutti()[indice], conferma=2.5)
    assert ore == [0.0]
    assert fine is not None and 2.5 <= fine < 3.5


@pytest.mark.parametrize("indice", [0, 1, 11, 29])
async def test_rilievo_scelta_dell_utente_nel_giro(hass: HomeAssistant, freezer, indice: int) -> None:
    """Senza conferma, l'utente sceglie un'altra velocità a 2,0 s: il ciclo finisce allora (prima: a 4,05 s)."""
    ore, fine = await _giro(hass, freezer, _tutti()[indice], conferma=None, scelta=2.0)
    assert ore == [0.0]
    assert fine is not None and 2.0 <= fine < 3.0


@pytest.mark.parametrize("indice", [0, 1, 11, 29])
async def test_regola_senza_conferma_il_comando_si_ripete_ogni_4_05_s(hass: HomeAssistant, freezer,
                                                                     indice: int) -> None:
    """Senza conferma né scelta il giro resta di 4,05 s (A27: comando ripetuto ogni 4-5 secondi), come prima."""
    ore, fine = await _giro(hass, freezer, _tutti()[indice], conferma=None, durata=10.0)
    assert fine is None
    assert ore == pytest.approx([0.0, 4.05, 8.1], abs=0.2)


@pytest.mark.parametrize("indice", [0, 29])
async def test_regola_conferma_alla_fine_del_giro(hass: HomeAssistant, freezer, indice: int) -> None:
    """Conferma letta a 6,0 s (nel secondo giro): il ciclo finisce a 6,0 s con 2 comandi; sulla base finiva a 8,1 s.
    Controllo dei primi 4,05 s: un comando solo fino alla fine del primo giro, come prima."""
    ore, fine = await _giro(hass, freezer, _tutti()[indice], conferma=6.0)
    assert ore == pytest.approx([0.0, 4.05], abs=0.2)
    assert fine is not None and 6.0 <= fine <= 8.1 + 0.2


# ------------------------------------------------------------------ modello della Classe F (QF5 lettura B)
# F|S|CO2|s0|L0.5|D60|V1|18.0: Inquinanti partiti da Velocità 0, taglio a 18,0 s, CO₂ rientrata a 42,0 s (durante il
# Black-Out), ritorno della corrente a 78,0 s, ripristino a 111,05 s (Velocità 1 degli Inquinanti), conferma letta a
# 112,05 s. Con la lettura B di QF5 (allerte ferme fino al ripristino) la fine degli Inquinanti (TIMING 8 s) conta dallo
# spegnimento della memoria del Black-Out: prima alla fine del giro (115,1 s -> Velocità 0 a 123,1 s), ora alla conferma
# (112,05 s -> Velocità 0 a 120,1 s). Tracce vere del simulatore (base 6c7d9be e ramo g13-f1).
_TAGLIO = [[18.0, "power", "off", "power_off", 0]] + [[t, "cmd", "0000001", "ha", 0] for t in (
    18.0, 22.05, 26.1, 30.15, 34.2, 38.25, 42.3, 46.35, 50.4, 54.45)] + [
    [78.0, "speed", 0, "power_on", 0], [111.05, "cmd", "0000001", "ha", 0], [111.55, "speed", 1, "cmd_ha", 0]]
_IP = [[23.0, "OFF-Line"], [79.05, "ON-Line"]]


def _grezzo_co2(fine: float) -> dict:
    return dict(log=_TAGLIO + [[fine, "cmd", "0000000", "ha", 1], [fine + 0.5, "speed", 0, "cmd_ha", 1]],
                raw=[[18.95, "unavailable"], [78.95, "00000"], [112.05, "00001"], [fine + 1.0, "00000"]], ip=_IP,
                seen=[[0.0, 0], [18.95, 0], [78.95, 0], [112.05, 1], [fine + 1.0, 0]], snaps={"final": [0, True]})


def test_rilievo_modello_f_memoria_spenta_alla_conferma() -> None:
    """Il modello della Classe F (QF5 lettura B) spegne la memoria del Black-Out alla conferma letta del ripristino
    (1 s con la VMC veloce, 4 s con la VMC lenta, al più il giro di 4,05 s), non più sempre alla fine del giro."""
    import sys

    sys.path.insert(0, str(RADICE / "strumenti" / "verifica_completa"))
    import dominio as D  # noqa: PLC0415
    import modello_f as MF  # noqa: PLC0415

    assert (MF._conferma_del_ripristino(0.5), MF._conferma_del_ripristino(3.7)) == (1.0, 4.0)
    assert MF._conferma_del_ripristino(10.0) == MF.GIRO
    caso = D.caso_da_id("F|S|CO2|s0|L0.5|D60|V1|18.0")
    # ramo: fine degli Inquinanti contata dalla conferma (sulla base il modello la dava sbagliata: «VMC a 0, ammesse [1]»
    # a 120,6 s); la fine contata dalla fine del giro (codice della base) resta fra quelle ammesse
    assert D.valuta(caso, _grezzo_co2(120.1))["esito"] == "giusto"
    assert D.valuta(caso, _grezzo_co2(123.1))["esito"] == "giusto"
