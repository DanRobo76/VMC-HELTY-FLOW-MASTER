"""10.3.15, regressione della regola del tasto mai letto (punto 13) trovata dalle famiglie di scenari (XIQ): il tasto
della finestra Telecomando della velocità già in uso quando è stato premuto non cambia nulla (Foglio Logiche C6, D6).

Allerta Inquinanti (o Umidità) in corso dalla Velocità 2; durante l'allerta parte il Congelamento (Velocità 0) o il
Δ Temp. (Velocità 1) e si preme nella finestra Telecomando il tasto della velocità di quell'allerta, già in uso e già letta
(«salvo la velocità dell'allerta ... non cambia nulla»); l'allerta finisce, la VMC torna alla Velocità 2 e la lettura
la mostra. A fine Inquinanti (o Umidità) la regola del tasto mai letto (estesa nella 10.3.15 alle allerte partite da una
velocità diversa da 0) vedeva il tasto «mai letto dopo l'invio» (l'ultima lettura di quella velocità era prima del tasto)
e mandava la velocità del tasto al posto del ripristino. Dalla correzione il tasto vale solo se la VMC, all'ultima lettura
prima del tasto, non era già a quella velocità. Le prove con «rilievo» nel nome e quella del modello con il tasto della
velocità in uso falliscono prima della correzione (su d020fed: 5 fallite), quelle con «controllo» passano anche lì. Famiglia XIQ: 78 casi passato -> fallito su 7e10e32, 0 dopo.
"""

from __future__ import annotations

import time

import pytest
from homeassistant.core import HomeAssistant

from .test_v10312_rimando import _rendi
from .test_v10313_osservazioni import LETTURE, _esegui_trigger, _letture, _passo
from .test_v10315_tasto_mai_letto import COMANDO, DURANTE, _fine_inquinanti, _fine_umidita


def _con_letture(stati: dict[str, str], **ore: float) -> dict[str, str]:
    adesso = time.time()
    return {**stati, LETTURE: _letture(**{k: adesso + v for k, v in ore.items()})}


# velocità dell'allerta più importante in uso (letta 10 s prima del tasto), poi la VMC torna alla memoria (letta 10 s dopo)
IN_USO = [(0, {"v0": DURANTE - 10, "v2": DURANTE + 10}),    # tasto 0 durante il Congelamento
          (1, {"v1": DURANTE - 10, "v2": DURANTE + 10})]    # tasto 1 durante il Δ Temp.


@pytest.mark.parametrize(("codice", "ore"), IN_USO)
async def test_rilievo_inquinanti_tasto_della_velocita_in_uso(hass: HomeAssistant, codice: int, ore: dict) -> None:
    """A fine Inquinanti torna la memoria (Velocità 2); prima della correzione la velocità del tasto."""
    stati = _con_letture(_fine_inquinanti(hass, 2, codice, DURANTE), **ore)
    assert (await _esegui_trigger(hass, "inquinanti_co2_voc_off", stati))[:1] == [COMANDO[2]]


@pytest.mark.parametrize(("codice", "ore"), IN_USO)
async def test_rilievo_umidita_tasto_della_velocita_in_uso(hass: HomeAssistant, codice: int, ore: dict) -> None:
    """A fine Umidità torna la memoria (Velocità 2); prima della correzione la velocità del tasto."""
    stati = _con_letture(_fine_umidita(hass, 2, 2, codice, DURANTE), **ore)
    assert (await _esegui_trigger(hass, "spia_umidita_off", stati))[:1] == [COMANDO[2]]


# la VMC era già tornata alla Velocità 2 quando è stato premuto il tasto: il tasto cambia velocità e vale (punto 13)
CAMBIA = [(0, {"v0": DURANTE - 10, "v2": DURANTE - 5}), (1, {"v1": DURANTE - 10, "v2": DURANTE - 5})]


@pytest.mark.parametrize(("codice", "ore"), CAMBIA)
async def test_controllo_inquinanti_tasto_dopo_il_ritorno(hass: HomeAssistant, codice: int, ore: dict) -> None:
    stati = _con_letture(_fine_inquinanti(hass, 2, codice, DURANTE), **ore)
    assert (await _esegui_trigger(hass, "inquinanti_co2_voc_off", stati))[:1] == [COMANDO[codice]]


@pytest.mark.parametrize(("codice", "ore"), CAMBIA)
async def test_controllo_umidita_tasto_dopo_il_ritorno(hass: HomeAssistant, codice: int, ore: dict) -> None:
    stati = _con_letture(_fine_umidita(hass, 2, 2, codice, DURANTE), **ore)
    assert (await _esegui_trigger(hass, "spia_umidita_off", stati))[:1] == [COMANDO[codice]]


@pytest.mark.parametrize(("ore", "atteso"), [(IN_USO[0][1], ""), (CAMBIA[0][1], "0")])
async def test_modello_inquinanti_uguale_nel_motore_nativo(hass: HomeAssistant, ore: dict, atteso: str) -> None:
    """La variabile ``tasto_mai_letto_inquinanti`` resa da Home Assistant e dal codice tradotto della modalità nativa."""
    stati = _con_letture(_fine_inquinanti(hass, 2, 0, DURANTE), **ore)
    for entita, stato in stati.items():
        hass.states.async_set(entita, stato)
    passo = _passo("Tasto della finestra Telecomando premuto durante l'allerta Inquinanti")
    assert _rendi(hass, passo["variables"]["tasto_mai_letto_inquinanti"], {}).strip() == atteso
