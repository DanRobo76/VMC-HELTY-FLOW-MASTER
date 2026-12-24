"""10.3.15, giro 14 (g14-fs; Classe F del controllo completo, gruppo F|QF4_B, sottoclasse S/CO2/D60/durante): Black-Out
arrivato durante gli Inquinanti partiti da VMC ferma (Velocità 0), finiti prima del ripristino.

Foglio A23 «LA VELOCITA' MEMORIZZATA TORNA A FINE ALLERTA», «SE L'ALLERTA E' FINITA DURANTE IL BLACK-OUT, AL RIPRISTINO
LA VMC VA ALLA VELOCITA' DI FINE ALLERTA» (modello_scelte QF4 = A). Il passo del giro 10 negli 8 rami del ripristino
(«comando_fine_allerta») contava gli Inquinanti finiti solo con la spia «Velocità 1 CO₂ e/o VOC Vs PdR» spenta; gli
Inquinanti partiti da VMC ferma la accendono (insieme alla memoria della ripresa a Velocità 0), quindi il ripristino
rimetteva la Velocità 1 degli Inquinanti e la Velocità 0 arrivava solo con la fine contata dal ripristino (QF4 B; es.
F|S|CO2|s0|L0.5|D60|R|24.0: Velocità 1 a 121,55 s, Velocità 0 a 134,65 s invece che subito al ripristino; 760 casi del
controllo completo del codice a7df234, tutti ancora sbagliati sulla base a430692). Dalla 10.3.15 (giro 14) la spia
Vs PdR non esclude gli Inquinanti partiti da VMC ferma (memoria della ripresa a Velocità 0 accesa): il ripristino porta
la VMC alla Velocità 0. Con la sola spia Vs PdR (Inquinanti già finiti, Lim. Δ PdR in attesa) niente cambia.

Le prove con «rilievo» nel nome falliscono sulla base a430692 e passano dopo. I modelli sono resi da Home Assistant e dal
codice tradotto della modalità nativa (``_rendi``: stesso risultato).
"""

from __future__ import annotations

import pytest
from homeassistant.core import HomeAssistant

from tests.test_b35_allerte import MEMORIE_CO2, PARTENZA, SPIA_CO2, V1_PDR
from tests.test_v10312_rimando import _imposta, _rendi
from tests.test_v10315_black_out_fine_allerta import CO2, RAMI, _passo_fine, _stati, _template_fine


@pytest.mark.parametrize("memoria", [None, 1], ids=["senza memoria", "memoria velocita 1"])
async def test_rilievo_inquinanti_da_vmc_ferma_con_la_spia_vs_pdr(hass: HomeAssistant, memoria: int | None) -> None:
    """Inquinanti partiti da Velocità 0 (memoria della ripresa a Velocità 0 e spia Vs PdR accese), finiti durante il
    Black-Out: il ripristino comanda la Velocità 0 (prima: nessuna velocità di fine allerta, ripristino della Velocità 1)."""
    _stati(hass)
    accesi = {SPIA_CO2: "on", PARTENZA: "on", V1_PDR: "on"}
    if memoria is not None:
        accesi[MEMORIE_CO2[memoria]] = "on"
    for e, s in accesi.items():
        _imposta(hass, e, s)
    assert _rendi(hass, _template_fine(), {}).strip() == "velocita_0"


async def test_regola_inquinanti_da_zero_ancora_in_corso(hass: HomeAssistant) -> None:
    """Sensore ancora in Allerta (o attesa della fine non scaduta): ripristino come prima (QF5 = B)."""
    _stati(hass, inquinanti="8")
    for e, s in {SPIA_CO2: "on", PARTENZA: "on", V1_PDR: "on"}.items():
        _imposta(hass, e, s)
    assert _rendi(hass, _template_fine(), {}).strip() == ""
    _stati(hass)
    for e, s in {SPIA_CO2: "on", PARTENZA: "on", V1_PDR: "on", CO2: "Allerta"}.items():
        _imposta(hass, e, s)
    assert _rendi(hass, _template_fine(), {}).strip() == ""


async def test_regola_sola_spia_vs_pdr_niente_cambia(hass: HomeAssistant) -> None:
    """Sola spia Vs PdR (Inquinanti già finiti, ripresa del Lim. Δ PdR in attesa, nessuna memoria della ripresa a
    Velocità 0): come prima, nessuna velocità di fine allerta."""
    _stati(hass)
    for e, s in {V1_PDR: "on"}.items():
        _imposta(hass, e, s)
    assert _rendi(hass, _template_fine(), {}).strip() == ""


def test_rilievo_condizione_negli_8_rami_del_ripristino() -> None:
    """Stessa condizione (gemelli) negli 8 rami del ripristino."""
    attesa = ("(is_state('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr', 'off') or "
              "is_state('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0', 'on'))")
    for tid in RAMI:
        assert attesa in _passo_fine(tid)[0]["variables"]["comando_fine_allerta"], tid
