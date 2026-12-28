"""Quattro scelte Q5a (Q5A-2, casi della Classe T4 del primo giro a quattro scelte di GitHub ancora sbagliati sul codice
80543a3): il Registro Comandi e Scelte, variabile «spiegata», regola degli 8 secondi per un tasto della finestra
Telecomando con il tempo della VMC non noto o con la «t».

Caso: ``T4|CO2|s3|a2|L3.7|press|1|24.0|card_u|6|26.5|press|1|33.6|press|6|40.1``. Velocità 1 dall'App letta a 26,0 s,
tasto 6 a 26,5 s (eseguito e cambiato dall'App 1 senza una lettura), Velocità 6 dall'App letta a 41,0 s, 14,5 s dopo il
tasto: per Home Assistant un tasto è in viaggio al più 13 secondi (QC13 B, 8 s per l'arrivo più 5 fra due letture), la
lettura è una scelta nuova dall'App. Prima il tasto, senza un'altra velocità letta dopo il suo invio, spiegava la
lettura fino a 20 s e la Velocità 6 si perdeva (finale 1, atteso 6). Con la «t» (``card_u|1|24.0`` al posto dell'App)
la regola valeva solo per i tasti in dubbio.

Foglio Logiche A27 N.B. «UNA VELOCITA' SCELTA DALL'APP AIR GUARD O DAL TELECOMANDO DELLA VMC CONTA DAL MOMENTO IN CUI E'
SCELTA». Le prove «rilievo» falliscono sul codice 80543a3 e passano dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

import pytest
from homeassistant.core import HomeAssistant

from .test_v10313_registro import IN_VIAGGIO, INIZIO, SCELTA, _sequenza

I = INIZIO


@pytest.mark.parametrize(("nome", "prima"), [
    ("tempo non noto (Velocità 1 dall'App)", [("lettura", 0.0, 3), ("lettura", 26.0, 1)]),
    ("tempo con la «t» (tasto 1)", [("lettura", 0.0, 3), ("tasto", 24.0, 1), ("lettura", 28.0, 1)]),
])
async def test_rilievo_app_14_secondi_dopo_il_tasto(hass: HomeAssistant, freezer, nome: str, prima: list) -> None:
    """La Velocità 6 letta 14,5 s dopo il tasto 6 è una scelta dall'App (80543a3: spiegata dal tasto, «scheda»)."""
    dopo = _sequenza(hass, freezer, [*prima, ("tasto", 26.5, 6), ("comando", 40.0, 1), ("lettura", 41.0, 6)])
    assert dopo[-1][SCELTA] == f"00006|{I + 41.0}|lettura", nome


async def test_controllo_tasto_entro_13_secondi(hass: HomeAssistant, freezer) -> None:
    """Letta 12,5 s dopo il tasto senza un'altra velocità letta dopo l'invio: è ancora il suo arrivo (come prima)."""
    dopo = _sequenza(hass, freezer, [("lettura", 0.0, 3), ("lettura", 26.0, 1), ("tasto", 26.5, 6),
                                     ("lettura", 39.0, 6)])
    assert dopo[-1][SCELTA] == f"00006|{I + 26.5}|scheda"


async def test_controllo_comando_oltre_13_secondi(hass: HomeAssistant, freezer) -> None:
    """Un comando dell'automazione (non un tasto) resta come prima: con il tempo non noto spiega la lettura della sua
    velocità anche 14 s dopo l'invio, senza un'altra velocità letta dopo (nessuna scelta; il tempo non si misura oltre
    8 s)."""
    dopo = _sequenza(hass, freezer, [("lettura", 0.0, 3), ("comando", 26.5, 6), ("lettura", 40.5, 6)])
    assert dopo[-1][SCELTA] == ""
    assert dopo[-1][IN_VIAGGIO] == ""
