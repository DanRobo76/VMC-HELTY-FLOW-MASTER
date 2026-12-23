"""10.3.15, giro 22 (agente g22-d): DQ5 di g21-q (rapporto del giro 21, par. 6 punto 1), la Velocità 1 del riavvio
degli Inquinanti ripristinata a fine Δ Temp. presa per una VMC in moto.

Caso guida (sintetico di g21-q, ``Q|CO2|DELTA|s3|a2|L0.5|press|0|18.5``; nella Classe Q allargata del giro 22
``Q|CO2|DELTA|s3|a2|L0.5|press|0|26.0|prima2``): Inquinanti da Velocità 3 (VMC in moto), Velocità 0 dall'App durante gli
Inquinanti; 8 secondi dopo gli Inquinanti riavviano la VMC a Velocità 1 e accendono «Partenza e Ritorno a Velocità 0»
(Foglio Logiche A27 «GLI INQUINANTI ANCORA PRESENTI, CHE RIAVVIANO A VELOCITA' 1 (TIMING 8 SECONDI) LA VMC FERMATA A
VELOCITA' 0»; decisione del proprietario 1: a fine Inquinanti torna la Velocità 0 scelta). Il Δ Temp. parte prima che la
memoria degli 8 secondi registri la Velocità 1 del riavvio e a fine allerta ripristina la Velocità 1 in uso (D6 «A FINE
ALLERTA: RIPRISTINO DELLA VELOCITA' IN USO»). 8 secondi dopo la fine del Δ Temp. la ripresa degli Inquinanti (trigger
«inquinanti_co2_voc_on») trovava la VMC a Velocità 1 senza memoria degli Inquinanti e passava per il ramo «Velocità
diversa da 0 ...» (partenza con la VMC in moto), che spegne «Partenza e Ritorno a Velocità 0»; nello stesso istante la
memoria della Velocità 1 (trigger «spia_velocita_1_inquinanti_co2_voc», ramo senza «partiti da Velocità 0») registrava
la Velocità 1 e a fine Inquinanti la VMC restava a 1 invece di tornare a 0.

Correzione: la variabile «ritorno_a_0_da_tenere» del primo passo della ripresa (Inquinanti già in corso, «Partenza e
Ritorno a Velocità 0» accesa, VMC a Velocità 1, letta allo scadere) e, nei quattro rami «Velocità diversa da 0 ...», lo
spegnimento di «Partenza e Ritorno a Velocità 0» solo senza di essa.

Prove con i modelli resi da Home Assistant e dal codice tradotto della modalità nativa (devono dare lo stesso
risultato). Le prove «rilievo» falliscono sulla base b0b7e38 e passano dopo; le prove «regola» passano dopo (sulla base
non c'è la variabile).
"""

from __future__ import annotations

import pytest
from homeassistant.core import HomeAssistant

from .test_b35_allerte import LETTURA, PARTENZA, SPIA_CO2, _automazione
from .test_v10312_rimando import _rendi
from .test_v10315_allerta_sopra_scelta_non_letta import _cerca
from .test_v10315_qc2_velocita_imposta import _metti


def _ramo_inquinanti_on() -> dict:
    """La sequenza del trigger «inquinanti_co2_voc_on» (avvio e ripresa degli Inquinanti) dell'automazione principale."""
    (ramo,) = _cerca(_automazione()["actions"], lambda d: "sequence" in d and any(
        c.get("condition") == "trigger" and c.get("id") in ("inquinanti_co2_voc_on", ["inquinanti_co2_voc_on"])
        for c in d.get("conditions", []) if isinstance(c, dict)))
    return ramo


def _variabile() -> str:
    (passo,) = _cerca(_ramo_inquinanti_on()["sequence"], lambda d: "ritorno_a_0_da_tenere" in d)
    return passo["ritorno_a_0_da_tenere"]


def _rami_in_moto() -> list[dict]:
    """I quattro rami «Velocità diversa da 0 ...» della scelta dopo la ripresa (VMC in moto, nessuna memoria)."""
    return _cerca(_ramo_inquinanti_on()["sequence"], lambda d: "sequence" in d and str(d.get("alias", "")).startswith(
        "Velocità diversa da 0"))


CASI = {
    # rilievo DQ5: Inquinanti in corso, «Partenza e Ritorno a Velocità 0» accesa (riavvio a Velocità 1 dopo la Velocità
    # 0), VMC a Velocità 1 ripristinata dal Δ Temp. (base: la variabile non c'è)
    "rilievo_riavvio_ripristinato": ("on", "on", "Velocità 1", "", True),
    # rilievo: lo stesso con la velocità letta allo scadere (rilettura dell'evento)
    "rilievo_letta_allo_scadere": ("on", "on", "Velocità 3", "Velocità 1", True),
    # regola: senza «Partenza e Ritorno a Velocità 0» (Inquinanti partiti in moto): la partenza in moto spegne come prima
    "regola_senza_ritorno_a_0": ("on", "off", "Velocità 1", "", False),
    # regola: VMC a un'altra velocità (per esempio una velocità scelta prima dell'allerta e ripristinata): come prima
    "regola_altra_velocita": ("on", "on", "Velocità 3", "", False),
    # regola: lettura allo scadere di un'altra velocità: come prima
    "regola_altra_velocita_allo_scadere": ("on", "on", "Velocità 1", "Velocità 3", False),
    # regola: Inquinanti che partono adesso (Spia Inquinanti spenta prima del passo): come prima
    "regola_partenza_nuova": ("off", "on", "Velocità 1", "", False),
}


@pytest.mark.parametrize("caso", list(CASI))
async def test_ritorno_a_0_da_tenere(hass: HomeAssistant, caso: str) -> None:
    spia, partenza, letta, allo_scadere, atteso = CASI[caso]
    _metti(hass, SPIA_CO2, spia)
    _metti(hass, PARTENZA, partenza)
    _metti(hass, LETTURA, letta)
    reso = _rendi(hass, _variabile(), {"trigger": {"id": "inquinanti_co2_voc_on", "platform": "template"},
                                       "qc5_lettura_dell_evento": allo_scadere})
    assert (reso.strip() == "True") is atteso, (caso, reso)


def test_rilievo_rami_velocita_diversa_da_0() -> None:
    """Nei quattro rami «Velocità diversa da 0 ...» lo spegnimento di «Partenza e Ritorno a Velocità 0» è dentro il passo
    che lo salta con «ritorno_a_0_da_tenere»; nessuno spegnimento diretto."""
    rami = _rami_in_moto()
    assert len(rami) == 4
    for ramo in rami:
        passi = ramo["sequence"]
        diretti = [p for p in passi if p.get("action") == "input_boolean.turn_off"
                   and PARTENZA in str(p.get("target", {}).get("entity_id", ""))]
        assert not diretti, ramo["alias"]
        (passo,) = [p for p in passi if "if" in p and PARTENZA in str(p.get("then"))]
        assert passo["if"][0]["value_template"].strip() == "{{ not ritorno_a_0_da_tenere }}"
        (spegni,) = passo["then"]
        assert spegni["action"] == "input_boolean.turn_off" and spegni["target"]["entity_id"].strip() == PARTENZA


def test_rilievo_testi() -> None:
    """Le frasi nuove (passo della variabile e passi dei quattro rami) con le celle del Foglio; nessun entity_id."""
    ramo = _ramo_inquinanti_on()
    (passo,) = _cerca(ramo["sequence"], lambda d: "ritorno_a_0_da_tenere" in (d.get("variables") or {}))
    assert ("la ripresa non è una partenza con la VMC in moto e il ritorno a Velocità 0 resta") in passo["alias"]
    assert "A27 «GLI INQUINANTI ANCORA PRESENTI, CHE RIAVVIANO A VELOCITA' 1" in passo["alias"]
    testi = [passo["alias"]]
    for r in _rami_in_moto():
        (p,) = [p for p in r["sequence"] if "if" in p and PARTENZA in str(p.get("then"))]
        assert "salvo con gli Inquinanti già in corso e la VMC alla loro Velocità 1" in p["alias"]
        testi.append(p["alias"])
    for testo in testi:
        assert "input_boolean." not in testo and "vmc_master_" not in testo and " master" not in testo
