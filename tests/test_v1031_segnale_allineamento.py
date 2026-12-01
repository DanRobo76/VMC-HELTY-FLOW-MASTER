"""10.3.1: la lampadina segue la gif dell'intestazione a ogni cambio (prove del proprietario,
01-12-2026: «se disattivo l'interruttore per esempio Free Heating la lampadina continua ad
andare»).

Il colore della lampadina viene solo dallo Stato LED Interfaccia e dalla velocità per
l'interfaccia, le stesse due entità che scelgono la gif della scheda. Qui ogni cambio fra le
8 situazioni (56 cambi, a metà del ritmo di prima), con «Tutti gli Stati» e con «Solo
Allerte»: subito dopo il cambio il sensore e l'ultima chiamata sono della situazione nuova e
il ritmo di prima non manda più nulla. Su Home Assistant vero, con la VMC finta, lo stesso
controllo gira negli scenari del simulatore con gli interruttori delle allerte spenti e
riaccesi durante l'allerta e con il Panic Button (strumenti/simulatore/segnale_e2e.py,
«famiglie:^(W|K)\\|»).
"""

from __future__ import annotations

import pytest
from homeassistant.core import HomeAssistant

from custom_components.vmc_master.nativa.segnale import (
    FISSO,
    IN_ATTESA,
    RESPIRO,
    SITUAZIONI,
    SOLO_ALLERTE,
    TUTTI_GLI_STATI,
    chiave_situazione,
)
from tests.test_v103_segnale_luminoso import (  # noqa: F401  (banco: fixture)
    LED,
    RIMETTI_SALOTTO,
    STATI,
    VELOCITA,
    _avanza,
    _colore,
    _dati,
    _scegli,
    _segnale_acceso,
    _testo,
    banco,
)

# Stato LED Interfaccia e velocità per l'interfaccia di ogni situazione
DOVE = {
    "bianco": ("bianco", "Velocità 1"),
    "bianco_ferma": ("bianco", "Velocità 0"),
    "blu": ("blu", "Velocità 2"),
    "rosso": ("rosso", "Velocità 1"),
    "giallo": ("giallo", "Velocità 3"),
    "giallo_ferma": ("giallo", "Velocità 0"),
    "giallo lento": ("giallo lento", "Velocità 0"),
    "grigio": ("grigio", "Velocità 1"),
}
CAMBI = [(prima, dopo) for prima in DOVE for dopo in DOVE if prima != dopo]


def test_ogni_situazione_ha_il_suo_posto() -> None:
    assert set(DOVE) == set(SITUAZIONI)
    for chiave, (led, velocita) in DOVE.items():
        assert chiave_situazione(led, velocita) == chiave


def _chiamata_alta(chiave: str) -> tuple[str, dict]:
    """La prima chiamata di una situazione: il colore alla Luminosità Lampadina (60 %), con
    la transizione nel respiro."""
    situazione = SITUAZIONI[chiave]
    return _colore(
        situazione.colore, 60, 2.0 if situazione.ritmo == RESPIRO else None
    )


@pytest.mark.parametrize("stati", [TUTTI_GLI_STATI, SOLO_ALLERTE])
@pytest.mark.parametrize(("prima", "dopo"), CAMBI)
async def test_ogni_cambio_di_situazione(
    hass: HomeAssistant, banco, freezer, prima: str, dopo: str, stati: str
) -> None:
    led, velocita = DOVE[prima]
    _segnale, chiamate = await _segnale_acceso(hass, banco, freezer, led, velocita)
    await _scegli(hass, STATI, stati)
    await _avanza(hass, freezer, 0.5)  # a metà del ritmo di prima
    led, velocita = DOVE[dopo]
    hass.states.async_set(VELOCITA, velocita)
    hass.states.async_set(LED, led)
    await hass.async_block_till_done()
    situazione = SITUAZIONI[dopo]
    mostra = stati == TUTTI_GLI_STATI or situazione.allerta
    gia_in_attesa = not mostra and not SITUAZIONI[prima].allerta
    if mostra:
        assert _testo(hass) == situazione.nome
        assert _dati(chiamate)[-1] == _chiamata_alta(dopo)
    else:
        assert _testo(hass) == IN_ATTESA
        if not gia_in_attesa:
            assert _dati(chiamate)[-1] == RIMETTI_SALOTTO
    fatte = len(chiamate)
    for _ in range(6):
        await _avanza(hass, freezer, 0.5)
    nuove = _dati(chiamate)[fatte:]
    if not mostra:
        assert nuove == []
    else:
        # solo il colore della situazione nuova (nel fisso nessuna chiamata in più)
        assert all(dati["rgb_color"] == list(situazione.colore) for _s, dati in nuove)
        assert bool(nuove) == (situazione.ritmo != FISSO)
