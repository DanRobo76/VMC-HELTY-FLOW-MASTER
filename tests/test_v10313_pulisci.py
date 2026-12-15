"""10.3.13 (audit della 10.3.12 pubblicata, B4-N1): il riquadro di conferma di «Pulisci cronologia
Entità» con le entità a cui l'utente ha cambiato l'entity_id.

La release 10.3.12 dice «il riquadro di conferma le elenca tutte» e «Se cambi l'ID di un'entità della
VMC, «Pulisci cronologia Entità» … cancella anche la sua cronologia»: le cancellazioni usavano già
l'entity_id di adesso (A4-X4), ma l'elenco del riquadro della scheda nativa nominava ogni entità con
l'entity_id di fabbrica: per un'entità rinominata la riga era «– sensor.vmc_‹nome›_…» (ID di fabbrica,
senza nome). Ora l'interruttore della conferma (``comandi.InterruttoreConfermaPulizia``) ha
l'attributo ``entita_rinominate`` (di fabbrica → di adesso, solo se qualche entità ha l'entity_id
cambiato), riscritto a ogni rinomina (``VMCAssemblata._rinominata``), e la scheda passa ogni voce
dell'elenco per l'entity_id di adesso (``traduci_scheda.CICLO_ID_DI_ADESSO``).

Due VMC native vere («zeta» e «kappa», VMC finta che non risponde), riquadro preso dalla scheda che
l'integrazione serve per la VMC (``_configurazione_scheda``) e reso dal motore dei modelli vero.

Su 97ea01e falliscono ``test_riquadro_con_gli_entity_id_cambiati`` (riga «– sensor.vmc_zeta_…») e
``test_rinomina_della_conferma_e_ritorno`` (nessun attributo); ``test_riquadro_senza_rinomine`` e
``test_entity_id_di_fabbrica`` (le premesse: niente cambia senza rinomine, entity_id di fabbrica =
dominio e unique_id per tutte le 379 entità dell'elenco) passano su tutte e due.
"""

from __future__ import annotations

import logging
import re
from datetime import datetime

import pytest
from homeassistant.core import HomeAssistant
from homeassistant.helpers import entity_registry as er
from homeassistant.helpers.template import Template
from homeassistant.util import dt as dt_util

import custom_components.vmc_master  # noqa: F401  # prima delle fixture (vedi conftest)
from custom_components.vmc_master import _configurazione_scheda
from custom_components.vmc_master.const import DOMAIN
from tests.nativa.passaggio.banco import (
    IP_BASE,
    aggiungi_e_avvia,
    logiche_spente,
    senza_rete,
    voce,
)

pytestmark = pytest.mark.parametrize("expected_lingering_timers", [True])

CONFERMA = "switch.vmc_{}_conferma_pulizia_cronologia"
# i due cicli delle righe dell'elenco: quello della 10.3.12 e quello di adesso
CICLO_10312 = "{%- for e in elenco -%}"
_RIGA = re.compile(
    r"<tr><td[^>]*>(?P<nome>[^<]*)</td><td[^>]*><small>(?P<id>[^<]*)</small></td></tr>"
)


@pytest.fixture(autouse=True)
def auto_enable_custom_integrations(enable_custom_integrations):
    yield


@pytest.fixture(autouse=True)
def rete_finta(hass: HomeAssistant, tmp_path):
    hass.config.config_dir = str(tmp_path)
    with senza_rete(), logiche_spente():
        yield


def _modello(nome: str, numero: int) -> str:
    """Il modello del riquadro di conferma nella scheda servita per la VMC ``nome``."""
    trovati = []

    def visita(nodo) -> None:
        if isinstance(nodo, dict):
            for valore in nodo.values():
                visita(valore)
        elif isinstance(nodo, list):
            for valore in nodo:
                visita(valore)
        elif isinstance(nodo, str) and "{%- set elenco = [" in nodo:
            trovati.append(nodo)

    visita(_configurazione_scheda(nome, f"{IP_BASE}{numero}"))
    assert len(trovati) == 1
    return trovati[0]


def _elenco(modello: str) -> list[str]:
    return re.findall(r"^\s*'([a-z_]+\.[a-z0-9_]+)',?$", modello, re.MULTILINE)


def _righe(hass: HomeAssistant, modello: str) -> list[tuple[str, str]]:
    testo = Template(modello, hass).async_render(parse_result=False)
    return [(r["nome"], r["id"]) for r in _RIGA.finditer(testo)]


def _rinomina(hass: HomeAssistant, vecchio: str, nuovo: str) -> None:
    er.async_get(hass).async_update_entity(vecchio, new_entity_id=nuovo)


async def _avvia(hass: HomeAssistant, freezer) -> tuple:
    freezer.move_to(datetime(2027, 6, 7, 9, 0, tzinfo=dt_util.UTC))
    zeta, kappa = voce("zeta", 1), voce("kappa", 2)
    await aggiungi_e_avvia(hass, [zeta, kappa])
    await hass.async_block_till_done()
    return zeta, kappa


async def _scarica(hass: HomeAssistant, *voci) -> None:
    for una in voci:
        await hass.config_entries.async_unload(una.entry_id)
    await hass.async_block_till_done()


async def test_entity_id_di_fabbrica(hass: HomeAssistant, freezer) -> None:
    """La premessa della correzione: ogni entità della VMC ha l'entity_id di fabbrica = dominio e
    unique_id, e l'elenco del riquadro è esattamente l'insieme degli entity_id di fabbrica delle 379
    entità della VMC (nessuna dell'altra VMC)."""
    zeta, kappa = await _avvia(hass, freezer)
    try:
        registro = er.async_get(hass)
        voci = er.async_entries_for_config_entry(registro, zeta.entry_id)
        assert len(voci) == 379
        assert all(v.entity_id == f"{v.domain}.{v.unique_id}" for v in voci)
        assert all(v.platform == DOMAIN for v in voci)
        elenco = _elenco(_modello("zeta", 1))
        assert len(elenco) == len(set(elenco)) == 379
        assert set(elenco) == {v.entity_id for v in voci}
    finally:
        await _scarica(hass, zeta, kappa)


async def test_riquadro_senza_rinomine(hass: HomeAssistant, freezer) -> None:
    """Nessuna entità rinominata: nessun attributo in più sull'interruttore e riquadro reso uguale,
    carattere per carattere, a quello della 10.3.12; ogni riga ha nome ed entity_id di fabbrica."""
    zeta, kappa = await _avvia(hass, freezer)
    try:
        for nome, numero in (("zeta", 1), ("kappa", 2)):
            assert "entita_rinominate" not in hass.states.get(CONFERMA.format(nome)).attributes
            modello = _modello(nome, numero)
            righe = _righe(hass, modello)
            assert [i for _n, i in righe] == _elenco(modello)
            assert all(n and n != "–" for n, _i in righe), [r for r in righe if r[0] in ("", "–")]
            vecchio = re.sub(r"\{%- set rinominate = .*? -%\}", "", modello)
            vecchio = re.sub(
                r"\{%- for voce in elenco -%\}\{%- set e = rinominate\.get\(voce, voce\) -%\}",
                lambda _m: CICLO_10312,
                vecchio,
            )
            assert Template(vecchio, hass).async_render(parse_result=False) == Template(
                modello, hass
            ).async_render(parse_result=False)
    finally:
        await _scarica(hass, zeta, kappa)


async def test_riquadro_con_gli_entity_id_cambiati(hass: HomeAssistant, freezer) -> None:
    """Zeta: un sensore e un pulsante rinominati, due interruttori con gli entity_id scambiati.
    Subito dopo le rinomine (senza ricaricare la VMC) ogni riga del riquadro di zeta mostra il nome
    e l'entity_id di adesso; kappa resta com'è. Dopo la ricarica di zeta uguale."""
    zeta, kappa = await _avvia(hass, freezer)
    try:
        nuovi = {
            "sensor.vmc_zeta_trend_muffa": "sensor.cucina_trend_muffa",
            "button.vmc_zeta_velocita_1": "button.cucina_velocita_1",
        }
        for vecchio, nuovo in nuovi.items():
            _rinomina(hass, vecchio, nuovo)
            await hass.async_block_till_done()
        audio, segnale = "switch.vmc_zeta_notifica_audio", "switch.vmc_zeta_segnale_luminoso"
        _rinomina(hass, audio, "switch.scambio_zeta")
        await hass.async_block_till_done()
        _rinomina(hass, segnale, audio)
        await hass.async_block_till_done()
        _rinomina(hass, "switch.scambio_zeta", segnale)
        await hass.async_block_till_done()
        nuovi |= {audio: segnale, segnale: audio}

        for ricaricata in (False, True):
            if ricaricata:
                assert await hass.config_entries.async_reload(zeta.entry_id)
                await hass.async_block_till_done()
            modello = _modello("zeta", 1)
            righe = _righe(hass, modello)
            assert len(righe) == 379
            for (nome, entity_id), fabbrica in zip(righe, _elenco(modello), strict=True):
                adesso = nuovi.get(fabbrica, fabbrica)
                assert entity_id == adesso, (ricaricata, fabbrica, nome, entity_id)
                assert nome == hass.states.get(adesso).attributes["friendly_name"], (
                    ricaricata,
                    fabbrica,
                    nome,
                )
            riga = next(r for r in righe if r[1] == "sensor.cucina_trend_muffa")
            assert riga[0] != "–" and "Rischio Muffa" in riga[0], riga
            stato = hass.states.get(CONFERMA.format("zeta"))
            assert stato.attributes.get("entita_rinominate") == nuovi, stato.attributes
            # solo per il riquadro di adesso: il Recorder non lo salva
            assert "entita_rinominate" in stato.state_info["unrecorded_attributes"]
            # kappa: niente cambia
            assert "entita_rinominate" not in hass.states.get(CONFERMA.format("kappa")).attributes
            modello_k = _modello("kappa", 2)
            assert [i for _n, i in _righe(hass, modello_k)] == _elenco(modello_k)
    finally:
        await _scarica(hass, zeta, kappa)


async def test_rinomina_della_conferma_e_ritorno(
    hass: HomeAssistant, freezer, caplog: pytest.LogCaptureFixture
) -> None:
    """L'interruttore della conferma stesso rinominato (10.3.14, audit N-C4-2: la scheda servita
    usa il suo entity_id nuovo, vedi tests/test_v10314_testi_sensori.py): il suo attributo dice
    anche il suo entity_id nuovo, nessun errore. Rimessi gli entity_id di fabbrica l'attributo
    sparisce."""
    zeta, kappa = await _avvia(hass, freezer)
    try:
        caplog.clear()
        _rinomina(hass, "sensor.vmc_zeta_trend_muffa", "sensor.cucina_trend_muffa")
        await hass.async_block_till_done()
        _rinomina(hass, CONFERMA.format("zeta"), "switch.conferma_zeta")
        await hass.async_block_till_done()
        assert hass.states.get(CONFERMA.format("zeta")) is None
        stato = hass.states.get("switch.conferma_zeta")
        assert stato.state == "off"
        assert stato.attributes["entita_rinominate"] == {
            "sensor.vmc_zeta_trend_muffa": "sensor.cucina_trend_muffa",
            CONFERMA.format("zeta"): "switch.conferma_zeta",
        }
        _rinomina(hass, "switch.conferma_zeta", CONFERMA.format("zeta"))
        await hass.async_block_till_done()
        assert hass.states.get(CONFERMA.format("zeta")).attributes["entita_rinominate"] == {
            "sensor.vmc_zeta_trend_muffa": "sensor.cucina_trend_muffa"
        }
        _rinomina(hass, "sensor.cucina_trend_muffa", "sensor.vmc_zeta_trend_muffa")
        await hass.async_block_till_done()
        assert "entita_rinominate" not in hass.states.get(CONFERMA.format("zeta")).attributes
        errori = [
            r.getMessage()
            for r in caplog.records
            if r.levelno >= logging.WARNING and "vmc_master" in r.name and "VMC finta" not in r.getMessage()
        ]
        assert not errori, errori
    finally:
        await _scarica(hass, zeta, kappa)
