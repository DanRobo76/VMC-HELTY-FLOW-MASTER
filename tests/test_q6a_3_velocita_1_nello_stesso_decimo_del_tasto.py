"""Quattro scelte Q6a (Q6A-3): memoria della Velocità 1 degli Inquinanti partiti da 0 (variabile
«qc6_velocita_1_cambiata» e le copie gemelle «velocita_1_cambiata_non_memorizzata» e «velocita_1_scelta_nell_attesa»,
regola «uno_dopo_il_tasto»), con la Velocità 1 dall'App letta nello stesso decimo dell'invio del tasto.

Caso: ``T4|CO2|s0|a2|L0.5|card_u|3|24.0|press|1|25.8|card_u|3|28.9|press|1|30.7``. Tasto 3 a 24,0 (letto a 25,0),
Velocità 1 dall'App a 25,8, tasto 3 di nuovo a 28,9 (annotato a 940,0), Velocità 1 letta a 28,95 (940,0): il Registro
la annota come scelta di prima e il tasto resta in viaggio in dubbio; Velocità 1 dall'App a 30,7 mai vista come cambio,
VMC riletta a Velocità 1 fino alla memoria delle 36,95. Prima la regola voleva la scelta di prima letta almeno un decimo
dopo il tasto: la memoria prendeva la Velocità 1 per il ritorno alla velocità dell'allerta e a fine allerta la VMC si
fermava (finale 0, atteso 1 o 3). Le prove «rilievo» falliscono su fa35a8f e passano dopo; le prove «controllo» passano
su tutti e due.
"""

from __future__ import annotations

from datetime import datetime, timezone

from homeassistant.core import HomeAssistant

from .test_q3_c23_qc6_tasto_prima_della_lettura import (COMANDI, LETTURE, SCELTA, V0, VENTOLA, VIAGGIO, I, _comandi,
                                                        _letture, _qc6)
from .test_t2_r2_scelta_di_prima import PRIMA
from .test_v10312_rimando import _ventola

CASO = {V0: ("on", I + 18.0), SCELTA: f"00003|{I + 24.0}|scheda", PRIMA: f"00001|{I + 29.0}|lettura",
        LETTURE: _letture(v0=-6.0, v1=29.0, v3=25.0), COMANDI: _comandi(18.0), VIAGGIO: f"1.0|3@{I + 29.0}@",
        VENTOLA: (_ventola(1), I + 37.0)}


async def test_rilievo_velocita_1_nello_stesso_decimo(hass: HomeAssistant, freezer) -> None:
    """La Velocità 1 è di nuovo scelta dopo il tasto: cambiata (fa35a8f: ultima scelta il tasto 3, False)."""
    freezer.move_to(datetime.fromtimestamp(I + 37.0, timezone.utc))
    assert _qc6(hass, CASO)


async def test_controllo_velocita_1_letta_prima_del_tasto(hass: HomeAssistant, freezer) -> None:
    """La Velocità 1 letta un decimo prima dell'invio del tasto (28,9): la regola non vale, come prima."""
    freezer.move_to(datetime.fromtimestamp(I + 37.0, timezone.utc))
    stati = {**CASO, PRIMA: f"00001|{I + 28.9}|lettura", LETTURE: _letture(v0=-6.0, v1=28.9, v3=25.0)}
    assert not _qc6(hass, stati)


async def test_controllo_rilettura_prima_del_tempo(hass: HomeAssistant, freezer) -> None:
    """La VMC riletta a Velocità 1 meno del tempo della VMC dopo il tasto (29,5, tempo 1,0): come prima, False."""
    freezer.move_to(datetime.fromtimestamp(I + 29.5, timezone.utc))
    assert not _qc6(hass, {**CASO, VENTOLA: (_ventola(1), I + 29.5)})
