"""L'avvio di Home Assistant con la VMC nativa e chi guarda gli state_reported nel canale del
motore, come il simulatore (``strumenti/simulatore/varianti/nativa4.py``: la traccia guarda
state_changed, state_reported e call_service prima di chi li segue).

All'avvio, con l'orologio fermo (nel simulatore l'orologio virtuale), a
``homeassistant_started`` sette entità si riscrivono senza cambio nello stesso istante della
scrittura di prima, durante una consegna del canale: le medie
(``sensor.vmc_master_{temp,hum}_interna_media_{4,8,12}w``, ricalcolate dal ``_avviato`` della
VMC) e ``binary_sensor.vmc_master_black_out_rilevato`` (il suo ritardo legge l'Attesa
Rilevazione Black-Out, che la logica «Inizializza Tempi di Attesa» porta da 1 a 32 s); qui
anche tre scelte (``select.vmc_master_selected_*``), che nel simulatore cambiano. Home
Assistant manda uno state_reported, che aspetta nella coda del bus: con un solo bus arriva
prima degli annunci che il motore fa dopo (stati delle logiche, timer, valori interni).
Fino al 31-12-2026 il canale riconosceva il rapporto dall'istante
(``last_reported_timestamp``), uguale a quello di prima: niente segnaposto, e il rapporto
arrivava quando il bus lo consegnava. Qui quelli di black_out_rilevato e di due scelte
arrivavano dopo 6 e 7 annunci fatti dopo di loro (quelli delle medie no: gli annunci fatti
dopo di loro aspettavano il segnaposto di un'altra scrittura).
"""

from __future__ import annotations

import asyncio
import itertools
from collections import Counter
from typing import Any

import pytest
from homeassistant.const import (
    EVENT_CORE_CONFIG_UPDATE,
    EVENT_HOMEASSISTANT_START,
    EVENT_HOMEASSISTANT_STARTED,
    EVENT_STATE_REPORTED,
)
from homeassistant.core import (
    CoreState,
    Event,
    HomeAssistant,
    ServiceCall,
    SupportsResponse,
    callback,
)
from homeassistant.helpers.entity import Entity

from custom_components.vmc_master.nativa.motore import seguire
from custom_components.vmc_master.nativa.motore.seguire import (
    CambiInterni,
    cambi_interni,
)

from .banco import ClientFinto, aggiungi_e_avvia, senza_rete, voce

RISCRITTE = {
    *(
        f"sensor.vmc_master_{misura}_interna_media_{settimane}w"
        for misura in ("temp", "hum")
        for settimane in (4, 8, 12)
    ),
    "binary_sensor.vmc_master_black_out_rilevato",
}


async def _gira(hass: HomeAssistant) -> None:
    """Il ciclo lavora un po' (``async_block_till_done`` aspetterebbe anche le logiche
    ferme in un'attesa, con l'orologio fermo)."""
    for _ in range(200):
        await asyncio.sleep(0)


@pytest.fixture(autouse=True)
def rete_finta():
    ClientFinto.istanze.clear()
    with senza_rete():
        yield


async def test_rapporti_dell_avvio_al_loro_posto(
    hass: HomeAssistant, freezer: Any, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Ogni state_reported di una riscrittura fatta durante una consegna del canale arriva a
    chi lo guarda prima degli annunci fatti dopo la riscrittura (e dopo quelli fatti prima),
    anche nello stesso istante del rapporto di prima: l'ordine di un solo bus."""
    freezer.move_to("2026-01-15 09:00:00+00:00")
    hass.set_state(CoreState.not_running)

    async def statistiche(_chiamata: ServiceCall) -> dict[str, Any]:
        return {}  # come il simulatore (simlib): nessun registro

    hass.services.async_register(
        "recorder",
        "get_statistics",
        statistiche,
        supports_response=SupportsResponse.ONLY,
    )
    # quando Home Assistant manda un rapporto (alla scrittura) e quando il motore fa un
    # annuncio: un numero d'ordine per evento
    passo = itertools.count()
    fatti: dict[int, int] = {}
    tenuti: list[Any] = []  # gli id restano loro fino alla fine
    nomi: dict[int, str] = {}
    stesso_istante: Counter[str] = Counter()
    scrivi = CambiInterni.scrivi
    nel_canale = CambiInterni._nel_canale

    def scrivi_e_annota(canale: CambiInterni, entita: Entity) -> None:
        prima = hass.states.get(entita.entity_id)
        riportato = prima.last_reported if prima is not None else None
        in_consegna = bool(canale._dal_bus_in_corso)
        scrivi(canale, entita)
        dopo = hass.states.get(entita.entity_id)
        # Home Assistant ha mandato il rapporto: stessa riga, last_reported nuovo
        if (
            in_consegna
            and dopo is not None
            and dopo is prima
            and dopo.last_reported is not riportato
        ):
            fatti[id(dopo.last_reported)] = numero = next(passo)
            tenuti.append(dopo.last_reported)
            nomi[numero] = f"rapporto di {entita.entity_id}"
            if dopo.last_reported == riportato:
                stesso_istante[entita.entity_id] += 1

    def annuncio_e_annota(
        canale: CambiInterni, consegna: Any, evento: Event[Any]
    ) -> None:
        fatti[id(evento)] = numero = next(passo)
        tenuti.append(evento)
        nomi[numero] = f"{evento.event_type} {next(iter(evento.data), '')}"
        nel_canale(canale, consegna, evento)

    monkeypatch.setattr(CambiInterni, "scrivi", scrivi_e_annota)
    monkeypatch.setattr(CambiInterni, "_nel_canale", annuncio_e_annota)
    visti: list[tuple[str, int]] = []
    canale = cambi_interni(hass)
    canale.osserva(
        EVENT_STATE_REPORTED,
        callback(lambda e: visti.append(("rapporto", id(e.data["last_reported"])))),
        prima_di_chi_segue=True,
    )
    canale.osserva(
        seguire._ANNUNCIO,
        callback(lambda e: visti.append(("annuncio", id(e)))),
        prima_di_chi_segue=True,
    )

    await aggiungi_e_avvia(hass, [voce("master")])
    # come HomeAssistant.async_start, senza aspettare i lavori che vanno avanti con
    # l'orologio (le attese delle logiche): start, i lavori d'avvio (i trigger delle
    # logiche), started
    hass.set_state(CoreState.starting)
    hass.bus.async_fire_internal(EVENT_CORE_CONFIG_UPDATE)
    hass.bus.async_fire_internal(EVENT_HOMEASSISTANT_START)
    await _gira(hass)
    for lavoro in hass._startup_jobs:
        hass.async_run_hass_job(lavoro.job, *lavoro.args)
    hass._startup_jobs.clear()
    await _gira(hass)
    hass.set_state(CoreState.running)
    hass.bus.async_fire_internal(EVENT_CORE_CONFIG_UPDATE)
    hass.bus.async_fire_internal(EVENT_HOMEASSISTANT_STARTED)
    await _gira(hass)
    # il caso del simulatore: le sue 7 entità riscritte nello stesso istante, con un
    # rapporto (qui anche tre scelte, che nel simulatore cambiano)
    assert set(stesso_istante) >= RISCRITTE
    rapporti = [i for tipo, i in visti if tipo == "rapporto" and i in fatti]
    assert len(rapporti) >= len(RISCRITTE)
    # l'ordine in cui il canale li consegna è quello in cui sono stati fatti
    ordine = [fatti[i] for _, i in visti if i in fatti]
    assert len(ordine) == len(set(ordine))
    # per ogni evento, quanti fatti dopo di lui arrivano prima
    sorpassati = {
        dopo: sum(1 for prima in ordine[:posto] if prima > dopo)
        for posto, dopo in enumerate(ordine)
    }
    fuori_posto = {nomi[numero]: n for numero, n in sorpassati.items() if n}
    assert not fuori_posto, f"sorpassati da quelli fatti dopo: {fuori_posto}"
