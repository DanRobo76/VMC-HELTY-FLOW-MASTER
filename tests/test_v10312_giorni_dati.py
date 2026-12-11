"""10.3.12 (audit A4-R3): «Rischio Muffa: Giorni di Dati» e il riquadro «Rischio Muffa: Status
Medie» in ogni periodo dell'anno.

Le statistiche delle medie si chiedono da «adesso − 84 giorni» in UTC, nella nativa
(``letture.leggi_statistiche``) e nel package (``recorder.get_statistics`` del sensore a
trigger delle medie), come già i filtri delle 6 medie. Sulla 10.3.11 «84 giorni fa» era in ora
locale: dal passaggio all'ora legale e per 84 giorni la richiesta partiva da 84 giorni meno
un'ora, «Giorni di Dati» restava 83,9 e il riquadro non spariva mai (voce 19: «Quando sono
complete tutte e tre, dopo 84 giorni, il riquadro sparisce»; decisione del proprietario:
Status Medie nascosto da 84 giorni in su).

10.3.12 (audit della 10.3.12, A4-X7): le prove guardano i giorni, non il testo dell'istante
chiesto: «Giorni di Dati» e la finestra della richiesta (da «adesso − 84 giorni» ad adesso)
misurata in giorni; prima tre casi fallivano sulla 10.3.11 solo perché lo stesso istante era
scritto con un altro fuso. Sulla 10.3.11 falliscono 5 casi su 7, tutti per i giorni: «ora_legale»
e «ora_legale_fine» (83,9 giorni, finestra di 83 giorni e 23 ore), «ora_solare_dopo» (finestra
di 84 giorni e 1 ora) e i due casi del package di maggio e novembre (finestra di 83 giorni e 23
ore, di 84 giorni e 1 ora). «inverno» e il package di febbraio sono controlli: passano anche
sulla 10.3.11 (84 giorni prima era ancora ora solare, la finestra era già giusta).
"""

from __future__ import annotations

import re
from datetime import datetime, timedelta
from pathlib import Path

import pytest
import yaml
from homeassistant.core import HomeAssistant, ServiceCall, SupportsResponse
from homeassistant.helpers.template import Template
from homeassistant.util import dt as dt_util
from pytest_homeassistant_custom_component.common import async_fire_time_changed

import custom_components.vmc_master  # noqa: F401  # prima delle fixture (vedi conftest)
from tests.nativa.passaggio.banco import logiche_spente
from tests.test_v101_voce_notifiche import (
    TIMER_RIMASTI,
    _avvia,
    rete_finta,  # noqa: F401  # la fixture automatica (VMC finta, nessuna rete)
)

RADICE = Path(__file__).resolve().parents[1]
SCHEDA = RADICE / "custom_components/vmc_master/nativa/scheda_nativa.txt"
PACKAGE = RADICE / "custom_components/vmc_master/package/vmc_master.yaml"
GIORNI = "sensor.vmc_master_rischio_muffa_giorni_dati"


def _status_medie() -> str:
    trovati: list[str] = []

    def visita(nodo) -> None:
        if isinstance(nodo, dict):
            if nodo.get("type") == "markdown" and "STATUS MEDIE" in nodo.get("content", ""):
                trovati.append(nodo["content"])
            for valore in nodo.values():
                visita(valore)
        elif isinstance(nodo, list):
            for valore in nodo:
                visita(valore)

    visita(yaml.safe_load(SCHEDA.read_text(encoding="utf-8")))
    assert len(trovati) == 1
    return trovati[0]


@pytest.mark.parametrize(
    ("caso", "quando"),
    [
        ("inverno", (2027, 2, 15, 10, 4, 59)),
        # 36 giorni dopo il passaggio all'ora legale (28/3/2027): 84 giorni fa era ora solare
        ("ora_legale", (2027, 5, 3, 10, 4, 59)),
        # ultimo giorno del periodo (dal 28/3 al 20/6/2027)
        ("ora_legale_fine", (2027, 6, 20, 2, 4, 59)),
        # ora solare con 84 giorni fa in ora legale (la finestra era un'ora più lunga)
        ("ora_solare_dopo", (2027, 11, 15, 10, 4, 59)),
    ],
)
@TIMER_RIMASTI
async def test_giorni_di_dati_84_con_100_giorni_di_statistiche(
    hass: HomeAssistant, freezer, caso: str, quando: tuple[int, ...]
) -> None:
    """Con 100 giorni di statistiche orarie «Giorni di Dati» vale 84 e il riquadro Status
    Medie è vuoto in ogni periodo dell'anno; la richiesta parte da 84 giorni veri prima
    (finestra di 84 giorni esatti). Il servizio finto fa come quello vero: ``start_time``
    portato in UTC e solo le ore con inizio >= ``start_time``, righe con ``start``/``end`` ISO
    in UTC."""
    await hass.config.async_set_time_zone("Europe/Rome")
    adesso = datetime(*quando, tzinfo=dt_util.get_default_time_zone())
    freezer.move_to(adesso)
    fine = dt_util.as_utc(adesso).replace(minute=0, second=0, microsecond=0) - timedelta(
        hours=1
    )
    righe = []
    ora = fine - timedelta(days=100)
    while ora <= fine:
        righe.append({"start": ora, "end": ora + timedelta(hours=1), "mean": 21.0})
        ora += timedelta(hours=1)
    richieste: list[str] = []

    async def statistiche(chiamata: ServiceCall):
        grezzo = chiamata.data["start_time"]
        inizio = dt_util.as_utc(
            grezzo if isinstance(grezzo, datetime) else dt_util.parse_datetime(grezzo)
        )
        richieste.append(grezzo)
        return {
            "statistics": {
                statistica: [
                    {
                        "start": r["start"].isoformat(),
                        "end": r["end"].isoformat(),
                        "mean": r["mean"],
                    }
                    for r in righe
                    if r["start"] >= inizio
                ]
                for statistica in chiamata.data["statistic_ids"]
            }
        }

    hass.services.async_register(
        "recorder", "get_statistics", statistiche, supports_response=SupportsResponse.ONLY
    )
    with logiche_spente():
        await _avvia(hass)
        await hass.async_block_till_done()
        minuto_5 = adesso + timedelta(seconds=1)
        freezer.move_to(minuto_5)
        async_fire_time_changed(hass, minuto_5)
        await hass.async_block_till_done()
    # sulla 10.3.11, dal passaggio all'ora legale e per 84 giorni: 83,9 e riquadro visibile
    assert float(hass.states.get(GIORNI).state) == 84, caso
    riquadro = Template(_status_medie(), hass).async_render(parse_result=False).strip()
    assert riquadro == "", caso
    # la richiesta: 84 giorni veri prima (sulla 10.3.11 in ora locale: dal passaggio all'ora
    # legale 83 giorni e 23 ore, dal ritorno all'ora solare 84 giorni e 1 ora)
    finestra = dt_util.utcnow().replace(microsecond=0) - dt_util.parse_datetime(richieste[-1])
    assert finestra == timedelta(days=84), caso


def _modello_start_time_del_package() -> str:
    """Il modello ``start_time`` di ``recorder.get_statistics`` delle medie nel package."""
    testo = PACKAGE.read_bytes().decode("utf-8")
    trovati = re.findall(r'start_time: "(\{\{[^"]*\}\})"\r\n', testo)
    assert len(trovati) == 1
    return trovati[0]


@pytest.mark.parametrize(
    "quando",
    [(2027, 2, 15, 10, 4, 59), (2027, 5, 3, 10, 4, 59), (2027, 11, 15, 10, 4, 59)],
)
async def test_package_chiede_84_giorni_veri(
    hass: HomeAssistant, freezer, quando: tuple[int, ...]
) -> None:
    """La copia gemella del package: lo stesso istante della nativa, 84 giorni veri prima, in
    ogni periodo dell'anno (sulla 10.3.11 la finestra era di 83 giorni e 23 ore a maggio, di 84
    giorni e 1 ora a novembre; a febbraio era già giusta)."""
    await hass.config.async_set_time_zone("Europe/Rome")
    freezer.move_to(datetime(*quando, tzinfo=dt_util.get_default_time_zone()))
    reso = Template(_modello_start_time_del_package(), hass).async_render(
        parse_result=False
    )
    finestra = dt_util.utcnow().replace(microsecond=0) - dt_util.parse_datetime(reso)
    assert finestra == timedelta(days=84)
