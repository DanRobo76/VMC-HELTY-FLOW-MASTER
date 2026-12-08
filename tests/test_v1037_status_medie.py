"""10.3.7: il riquadro «Rischio Muffa: Status Medie» sparisce quando le tre medie sono complete.

Prima del 84° giorno di dati il riquadro resta come prima (le righe già complete con
«(completa)»); con 84 giorni (sensor «Rischio Muffa Giorni di Dati», al massimo 84) il
contenuto è vuoto e la scheda markdown, con ``show_empty: false``, non si vede. Se i dati
ripartono da zero il contenuto torna e il riquadro ricompare da solo. La voce 19 e i due
README spiegano il riquadro e le medie mobili dopo il periodo di avvio.

10.3.11 (note A5-2 e A5-3 dell'audit, solo nella scheda nativa: la scheda del package resta
com'è): i giorni del riquadro sono quelli interi già passati (per difetto, «N / N» solo con
«(completa)», test_v10311_testi.py) e l'esempio delle medie mobili è «dopo 85 giorni la media di
12 Settimane non contiene più il 1° giorno».
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import pytest
import yaml
from homeassistant.core import HomeAssistant
from homeassistant.helpers.template import Template

import custom_components.vmc_master  # noqa: F401  # prima delle fixture (vedi conftest)

RADICE = Path(__file__).resolve().parents[1]
SCHEDE = (
    RADICE / "custom_components/vmc_master/nativa/scheda_nativa.txt",
    RADICE / "custom_components/vmc_master/package/vmc_master_scheda_manuale_interfaccia.txt",
)
README = (RADICE / "README.md", RADICE / ".github/README.md")
GIORNI = "sensor.vmc_master_rischio_muffa_giorni_dati"
TITOLO = "RISCHIO MUFFA: STATUS MEDIE"
# 10.3.11: nella scheda nativa i giorni per difetto (nel package arrotondati)
PER_DIFETTO = {
    "55.9": ("28 / 28 giorni (completa)", "55 / 56 giorni", "55 / 84 giorni"),
    "83.9": ("28 / 28 giorni (completa)", "56 / 56 giorni (completa)", "83 / 84 giorni"),
}
# l'esempio delle medie mobili della voce 19: nella scheda nativa quello della 10.3.11
ESEMPIO_85 = {
    SCHEDE[0]: "(per esempio dopo 85 giorni la media di 12 Settimane non contiene più il 1°"
    " giorno).",
    SCHEDE[1]: "(per esempio all'85° giorno la media di 12 Settimane va dal 2° all'85° giorno).",
}


def _carte(nodo: Any) -> list[dict[str, Any]]:
    """Tutte le schede markdown con il titolo del riquadro."""
    trovate: list[dict[str, Any]] = []
    if isinstance(nodo, dict):
        if nodo.get("type") == "markdown" and TITOLO in str(nodo.get("content", "")):
            trovate.append(nodo)
        for valore in nodo.values():
            trovate += _carte(valore)
    elif isinstance(nodo, list):
        for valore in nodo:
            trovate += _carte(valore)
    return trovate


def _carta(percorso: Path) -> dict[str, Any]:
    carte = _carte(yaml.safe_load(percorso.read_text(encoding="utf-8")))
    assert len(carte) == 1, percorso
    return carte[0]


def _piatto(percorso: Path) -> str:
    return " ".join(percorso.read_text(encoding="utf-8").split())


@pytest.mark.parametrize("percorso", SCHEDE, ids=["nativa", "package"])
def test_scheda_nascosta_quando_vuota(percorso: Path) -> None:
    """La scheda markdown non lascia un riquadro vuoto: show_empty è false."""
    assert _carta(percorso)["show_empty"] is False


@pytest.mark.parametrize("percorso", SCHEDE, ids=["nativa", "package"])
@pytest.mark.parametrize(
    ("stato", "righe"),
    [
        ("0", ("0 / 28 giorni", "0 / 56 giorni", "0 / 84 giorni")),
        ("unknown", ("0 / 28 giorni", "0 / 56 giorni", "0 / 84 giorni")),
        ("23", ("23 / 28 giorni", "23 / 56 giorni", "23 / 84 giorni")),
        ("28", ("28 / 28 giorni (completa)", "28 / 56 giorni", "28 / 84 giorni")),
        ("55.9", ("28 / 28 giorni (completa)", "56 / 56 giorni", "56 / 84 giorni")),
        ("56", ("28 / 28 giorni (completa)", "56 / 56 giorni (completa)", "56 / 84 giorni")),
        ("83.9", ("28 / 28 giorni (completa)", "56 / 56 giorni (completa)", "84 / 84 giorni")),
        ("84", None),
    ],
)
async def test_riquadro_fino_a_84_giorni(
    hass: HomeAssistant, percorso: Path, stato: str, righe: tuple[str, ...] | None
) -> None:
    """Fino a 84 giorni il riquadro c'è, con «(completa)» sulle medie complete; a 84 giorni
    il contenuto è vuoto (riquadro nascosto); tornando a 0 ricompare. 10.3.11: nella scheda
    nativa i giorni per difetto (``PER_DIFETTO``)."""
    if percorso == SCHEDE[0]:
        righe = PER_DIFETTO.get(stato, righe)
    contenuto = _carta(percorso)["content"]
    hass.states.async_set(GIORNI, stato)
    testo = Template(contenuto, hass).async_render(parse_result=False)
    if righe is None:
        assert testo == ""
        hass.states.async_set(GIORNI, "0")
        assert TITOLO in Template(contenuto, hass).async_render(parse_result=False)
        return
    assert TITOLO in testo
    assert [r.split(": ", 1)[1] for r in testo.splitlines() if r.startswith("- Media")] == [
        *righe
    ]
    assert "Quando sono complete tutte e tre questo riquadro sparisce." in testo


@pytest.mark.parametrize("percorso", SCHEDE, ids=["nativa", "package"])
def test_voce_19(percorso: Path) -> None:
    """La voce 19 dice che il riquadro sparisce dopo 84 giorni e che le medie diventano mobili
    (l'esempio: ``ESEMPIO_85``)."""
    testo = _piatto(percorso)
    assert "e resta sempre visibile" not in testo
    assert (
        "Quando sono complete tutte e tre, dopo 84 giorni, il riquadro sparisce; ricompare da"
        " solo se i dati ripartono da zero (per esempio con una VMC nuova)."
    ) in testo
    assert (
        "Dopo il periodo di avvio le medie diventano mobili: a ogni ricalcolo le ore più vecchie"
        " escono ed entrano le nuove, così ogni media usa sempre gli ultimi 28, 56 e 84 giorni "
        + ESEMPIO_85[percorso]
    ) in testo


@pytest.mark.parametrize("percorso", README, ids=["README", ".github"])
def test_readme(percorso: Path) -> None:
    """I due README, in italiano e in inglese, spiegano il riquadro e le medie mobili."""
    testo = percorso.read_text(encoding="utf-8")
    assert (
        "- <sub>Indicatore Andamento Rischio Muffa, dalle medie di temperatura e umidità interne"
        " di 4, 8 e 12 Settimane: nei primi giorni sono calcolate sui soli giorni disponibili (il"
        " riquadro «Rischio Muffa: Status Medie» mostra a che punto sono e sparisce quando sono"
        " complete tutte e tre), poi diventano mobili e usano sempre gli ultimi 28, 56 e 84"
        " giorni.</sub>"
    ) in testo
    assert (
        "- <sub>Mould risk trend indicator, from the indoor temperature and humidity averages"
        " over 4, 8 and 12 weeks: in the first days they use only the days available (the"
        " «Rischio Muffa: Status Medie» box shows how far they are and disappears once all three"
        " are complete), then they become rolling and always use the last 28, 56 and 84"
        " days.</sub>"
    ) in testo
    assert "- <sub>Indicatore Andamento Rischio Muffa.</sub>" not in testo
    assert "- <sub>Mould risk trend indicator.</sub>" not in testo
