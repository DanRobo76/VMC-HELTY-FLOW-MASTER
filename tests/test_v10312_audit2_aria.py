"""10.3.12 (audit della 10.3.12, A4-X1): aria scambiata, i totali con una data salvata nel futuro.

Dalla 10.3.12 l'automazione «Aggiorna Aria Scambiata e Gestisci Countdown» confronta ogni secondo
la data del trigger con la data dei totali salvata (nel package l'aiutante «Data Totali Aria
Scambiata», nella nativa un valore della memoria interna) e azzera i totali quando cambia. Nel
primo commit della 10.3.12 li azzerava solo se la data del secondo era DOPO quella salvata: con una
data salvata nel futuro (orologio di Home Assistant andato avanti e poi corretto) i totali non si
azzeravano più fino a quel giorno (A4-X1). Ora basta che sia diversa: al primo secondo la data torna
quella di oggi e i totali si azzerano. Senza una data valida (prima esecuzione) la data si salva
senza azzerare, come prima.

Le prove girano con il package VERO e con la nativa nello stesso hass (il banco di
``test_v10312_mezzanotte_aria.py``: nomi ``vmc_orac_`` per il package, VMC «master» per la nativa,
Iperventilazione 42 m³/h, orologio un secondo alla volta).

Su 544baef falliscono: la data salvata nel futuro resta e i totali crescono anche dopo la mezzanotte.
"""

from __future__ import annotations

from homeassistant.core import Context, HomeAssistant
import pytest

from tests.test_v10312_mezzanotte_aria import (  # noqa: F401  (rete_finta: fixture automatica)
    INCREMENTO,
    ORAC,
    TOT_N,
    TOT_P,
    _avvia,
    _fino_a,
    _roma,
    rete_finta,
)

DATA_P = f"input_text.vmc_{ORAC}_data_totali_aria_scambiata"
DATA_N = "input_text.vmc_master_data_totali_aria_scambiata"  # valore interno della nativa


def _vmc(hass: HomeAssistant):
    (voce_vmc,) = hass.config_entries.async_entries("vmc_master")
    return voce_vmc.runtime_data.vmc


def _date(hass: HomeAssistant) -> dict[str, str]:
    return {
        "nativa": _vmc(hass).memoria.stato(DATA_N).state,
        "package": hass.states.get(DATA_P).state,
    }


async def _scrivi_data(hass: HomeAssistant, data: str) -> None:
    """La data dei totali scritta nei due mondi (nella nativa come la scrive il motore)."""
    await _vmc(hass).memoria.async_chiama(
        "input_text", "set_value", {"entity_id": DATA_N, "value": data}, Context()
    )
    await hass.services.async_call(
        "input_text", "set_value", {"entity_id": DATA_P, "value": data}, blocking=True
    )


@pytest.mark.parametrize("futura", ["2026-12-05", "2027-06-01", "2099-01-01"])
@pytest.mark.parametrize("expected_lingering_timers", [True])
async def test_data_salvata_nel_futuro_si_azzera_al_primo_secondo(
    hass: HomeAssistant, freezer, futura: str
) -> None:
    """Data salvata nel futuro (orologio corretto): al primo secondo la data torna quella di oggi
    e i totali si azzerano; alla mezzanotte dopo si azzerano di nuovo. Nativa = package."""
    await hass.config.async_set_time_zone("Europe/Rome")
    await _avvia(hass, freezer, 100_000, 400_000, _roma(4, 23, 58, 0))
    await _fino_a(hass, freezer, _roma(4, 23, 58, 30))
    assert _date(hass) == {"nativa": "2026-12-04", "package": "2026-12-04"}
    assert all(float(hass.states.get(e).state) > 0.3 for e in (TOT_N, TOT_P))
    await _scrivi_data(hass, futura)
    await _fino_a(hass, freezer, _roma(4, 23, 58, 35))
    assert _date(hass) == {"nativa": "2026-12-04", "package": "2026-12-04"}
    for entita in (TOT_N, TOT_P):
        # azzerati al primo secondo dopo la scrittura: al più i 5 secondi dopo
        assert float(hass.states.get(entita).state) <= round(5 * INCREMENTO, 3), entita
    # la mezzanotte dopo: un altro azzeramento, il giorno nuovo dalle 00:00:01
    await _fino_a(hass, freezer, _roma(5, 0, 0, 5))
    assert _date(hass) == {"nativa": "2026-12-05", "package": "2026-12-05"}
    for entita in (TOT_N, TOT_P):
        assert hass.states.get(entita).state == f"{round(5 * INCREMENTO, 3)}", entita


@pytest.mark.parametrize("non_valida", ["", "abc", "2026-12-4", "unknown"])
@pytest.mark.parametrize("expected_lingering_timers", [True])
async def test_data_non_valida_si_salva_senza_azzerare(
    hass: HomeAssistant, freezer, non_valida: str
) -> None:
    """Data non valida (come alla prima esecuzione): la data di oggi si salva e i totali restano
    (il caso che A4-X1 non cambia). Nativa = package."""
    await hass.config.async_set_time_zone("Europe/Rome")
    await _avvia(hass, freezer, 100_000, 400_000, _roma(4, 10, 0, 0))
    await _fino_a(hass, freezer, _roma(4, 10, 0, 30))
    prima = {e: float(hass.states.get(e).state) for e in (TOT_N, TOT_P)}
    assert all(v > 0.3 for v in prima.values()), prima
    await _scrivi_data(hass, non_valida)
    await _fino_a(hass, freezer, _roma(4, 10, 0, 35))
    assert _date(hass) == {"nativa": "2026-12-04", "package": "2026-12-04"}
    for entita, valore in prima.items():
        assert float(hass.states.get(entita).state) > valore, entita
