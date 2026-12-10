"""10.3.12 (audit della 10.3.12, A4-X1 e A4-X2): aria scambiata, data salvata nel futuro e ricambio completato.

A4-X1. Dalla 10.3.12 l'automazione «Aggiorna Aria Scambiata e Gestisci Countdown» confronta ogni
secondo la data del trigger con la data dei totali salvata (nel package l'aiutante «Data Totali Aria
Scambiata», nella nativa un valore della memoria interna) e azzera i totali quando cambia. Nel
primo commit della 10.3.12 li azzerava solo se la data del secondo era DOPO quella salvata: con una
data salvata nel futuro (orologio di Home Assistant andato avanti e poi corretto) i totali non si
azzeravano più fino a quel giorno. Ora basta che sia diversa: al primo secondo la data torna quella
di oggi e i totali si azzerano. Senza una data valida (prima esecuzione) la data si salva senza
azzerare, come prima.

A4-X2 (c'era già nella 10.3.11). Quando al ricambio manca meno di mezzo secondo (Tempo Mancante «0
secondi») il ricambio si chiude in quel secondo: il ramo che lo chiudeva rimetteva a 0 il conteggio
parziale senza sommare al totale l'incremento di quel secondo, quindi a ogni ricambio completato
così si perdeva un secondo d'aria (per esempio 0,011667 m³ in Iperventilazione). Ora lo somma, come
il ramo del ricambio completato con l'incremento: il conteggio parziale e il countdown non cambiano.

A4-X3 (c'era già nella 10.3.11). Nella versione nativa senza il Recorder lo script «Azzera Totale
Aria Scambiata» si fermava al primo passo (``recorder.purge_entities``, che non c'è) e i totali non si
azzeravano mai, nemmeno a mezzanotte; ora il passo non fa nulla e lo script va avanti (le prove del
pulsante e di «Pulisci cronologia Entità» sono in ``test_v10312_audit2_recorder.py``).

Le prove girano con il package VERO e con la nativa nello stesso hass (il banco di
``test_v10312_mezzanotte_aria.py``: nomi ``vmc_orac_`` per il package, VMC «master» per la nativa,
Iperventilazione 42 m³/h, orologio un secondo alla volta).

Su 544baef falliscono: la data salvata nel futuro resta e i totali crescono anche dopo la mezzanotte
(A4-X1); in 230 secondi il totale ha 229 incrementi invece di 230 (A4-X2); senza il Recorder i
totali della nativa non si azzerano a mezzanotte (A4-X3). La prova della data non
valida è di controllo (passa anche su 544baef: il caso che A4-X1 non cambia).
"""

from __future__ import annotations

from datetime import timedelta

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


def _contatore(hass: HomeAssistant, mondo: str, oggetto: str) -> float:
    """Un contatore dell'aria scambiata (nella nativa un valore interno)."""
    if mondo == "nativa":
        return float(_vmc(hass).memoria.stato(f"input_number.vmc_master_{oggetto}").state)
    return float(hass.states.get(f"input_number.vmc_{ORAC}_{oggetto}").state)


@pytest.mark.parametrize("expected_lingering_timers", [True])
async def test_ricambio_completato_con_0_secondi_conta_il_suo_secondo(
    hass: HomeAssistant, freezer
) -> None:
    """Volume 2,5 m³ in Iperventilazione (214,28 incrementi a ricambio: l'ultimo secondo cade con
    Tempo Mancante «0 secondi»): in 230 secondi il totale ha 230 incrementi; il ricambio si chiude
    come prima (214 incrementi, poi 0, poi il primo del ricambio nuovo). Nativa = package."""
    await hass.config.async_set_time_zone("Europe/Rome")
    await _avvia(hass, freezer, 100_000, 400_000, _roma(4, 12, 0, 0))
    await hass.services.async_call(
        "number", "set_value", {"entity_id": "number.vmc_master_volume_da_inserire", "value": 2.5}
    )
    await hass.services.async_call(
        "input_number",
        "set_value",
        {"entity_id": f"input_number.vmc_{ORAC}_volume_da_inserire", "value": 2.5},
    )
    await _fino_a(hass, freezer, _roma(4, 12, 0, 5))
    inizio = {m: _contatore(hass, m, "aria_scambiata_iperventilazione") for m in ("nativa", "package")}
    parziali: dict[str, list[float]] = {"nativa": [], "package": []}
    for secondo in range(1, 231):
        await _fino_a(hass, freezer, _roma(4, 12, 0, 5) + timedelta(seconds=secondo))
        for mondo in parziali:
            parziali[mondo].append(_contatore(hass, mondo, "aria_scambiata_ricomincio"))
    inc = round(INCREMENTO, 6)
    for mondo in ("nativa", "package"):
        fatto = _contatore(hass, mondo, "aria_scambiata_iperventilazione") - inizio[mondo]
        assert abs(fatto - 230 * inc) < 1e-5, (mondo, fatto, 230 * inc)
        seq = parziali[mondo]
        chiusi = [k for k in range(1, len(seq)) if seq[k] == 0 and seq[k - 1] > 0]
        assert chiusi, (mondo, seq)
        for k in chiusi:
            # il ricambio si chiude dopo 214 incrementi (Tempo Mancante «0 secondi»), poi riparte
            assert abs(seq[k - 1] - 214 * inc) < 1e-5, (mondo, k, seq[k - 1])
            assert k + 1 >= len(seq) or abs(seq[k + 1] - inc) < 1e-6, (mondo, k, seq[k + 1])
    assert parziali["nativa"] == parziali["package"]


@pytest.mark.parametrize("expected_lingering_timers", [True])
async def test_senza_recorder_la_nativa_si_azzera_a_mezzanotte(
    hass: HomeAssistant, freezer
) -> None:
    """A4-X3: senza il Recorder (servizio ``recorder.purge_entities`` assente) i totali della
    nativa si azzerano a mezzanotte e il giorno nuovo conta dalle 00:00:01. Il package ha sempre il
    Recorder (la sua sezione ``recorder:``): qui la sua automazione è spenta."""
    await hass.config.async_set_time_zone("Europe/Rome")
    await _avvia(hass, freezer, 100_000, 400_000, _roma(4, 23, 59, 30))
    hass.services.async_remove("recorder", "purge_entities")
    await hass.services.async_call(
        "automation",
        "turn_off",
        {"entity_id": f"automation.vmc_{ORAC}_aggiorna_aria_scambiata_e_gestisci_countdown"},
        blocking=True,
    )
    await _fino_a(hass, freezer, _roma(4, 23, 59, 55))
    assert float(hass.states.get(TOT_N).state) > 0.2
    await _fino_a(hass, freezer, _roma(5, 0, 0, 5))
    assert _vmc(hass).memoria.stato(DATA_N).state == "2026-12-05"
    assert hass.states.get(TOT_N).state == f"{round(5 * INCREMENTO, 3)}"
