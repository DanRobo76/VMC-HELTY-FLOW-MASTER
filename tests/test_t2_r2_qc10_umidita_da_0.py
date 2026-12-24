"""Tre scelte T2 (r2, punto QC10, proposta A): il tasto della Velocità 0 premuto di nuovo durante l'Umidità partita da
Velocità 0, con la VMC già ferma che aspetta il ritorno alla velocità di avvio, non cambia nulla.

Proposta A della QC10 (decisioni.md; modello_c.py ``_durante1``): una Velocità 0 scelta di nuovo con la VMC già ferma
prima del riavvio non cambia nulla e il riavvio conta dalla prima Velocità 0 (Foglio Logiche A21 «SE L'UMIDITA' HA
AVVIATO LA VMC DA VELOCITA' 0 E SI SCEGLIE VELOCITA' 0 (ANCHE DURANTE UN'ALTRA ALLERTA CHE LA RIPORTA ALLA SUA FINE), LA
VMC RIPARTE ALLA [Set Velocità Umidità di Avvio] - TIMING 4 SECONDI»).

Caso X|UMID|s0|a6|L0.5|press|0|44.0|card_u|0|47.9: Velocità 0 dall'App a 44,0 s (letta 45,0), tasto 0 a 47,9 s, nello
stesso decimo del ritorno alla velocità di avvio (48,0): il Registro Comandi e Scelte annotava il tasto come scelta
nuova, il Rimando della Scelta lo prendeva per una scelta cancellata dal ritorno in viaggio e rimandava la Velocità 0
dopo il riavvio (la VMC si fermava di nuovo). Correzione (Registro, variabile ``tasto_gia_scelto``): come durante gli
Inquinanti, anche durante l'Umidità partita da Velocità 0 (spia accesa, Umidità in allerta, memoria Velocità 0 accesa e
non mantenuta) il tasto della Velocità 0 premuto con la VMC già letta a 0 dopo quella scelta, da non più di 8 secondi e
senza un comando dell'automazione con un'altra velocità mandato dopo, non sostituisce l'ultima scelta. Le altre
velocità restano scelte nuove.

Sul codice di 914db38 falliscono le prove «rilievo»; passano le prove «controllo».
"""

from __future__ import annotations

import pytest
from homeassistant.core import HomeAssistant

from .test_v10312_rimando import _imposta, _registro
from .test_v10313_registro import INIZIO, SCELTA, _sequenza

SPIA_UMIDITA = "input_boolean.vmc_master_umidita_verifica_soglia_valore_spia"
ALLERTA_UMIDITA = "sensor.vmc_master_alert_monitoraggio_umidita"
UMIDITA_0 = "input_boolean.vmc_master_spia_umidita_velocita_0"
MANTENUTA_0 = "input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0"


def _umidita_da_0(hass: HomeAssistant, allerta: str = "Allerta", mantenuta: str = "off") -> None:
    """Umidità partita da Velocità 0 in corso (spia accesa, memoria Velocità 0 accesa), con gli stessi aiutanti nella
    nativa."""
    _imposta(hass, SPIA_UMIDITA, "on")
    _imposta(hass, ALLERTA_UMIDITA, allerta)
    _imposta(hass, UMIDITA_0, "on")
    _imposta(hass, MANTENUTA_0, mantenuta)


# Umidità partita da 0: comando d'avvio 6 a 2,0 s (letto 3,0), Velocità 0 dall'App letta a 7,0 s
PRIMA = [("lettura", 0.0, 0), ("comando", 2.0, 6), ("lettura", 3.0, 6), ("lettura", 7.0, 0)]


def test_rilievo_variabile_nel_registro() -> None:
    """La regola è nella variabile ``tasto_gia_scelto`` del Registro (con l'Umidità partita da 0)."""
    registro = _registro()
    assert "umidita_da_0" in registro["variables"]["tasto_gia_scelto"]
    assert "vmc_master_velocita_0" in registro["variables"]["tasto_gia_scelto"]


@pytest.mark.parametrize(("nome", "eventi", "attesa"), [
    ("tasto 0 dopo la Velocità 0 dall'App", [*PRIMA, ("tasto", 10.9, 0)], 7.0),
    ("tasto 0 di nuovo dopo il tasto 0 letto", [("lettura", 0.0, 0), ("comando", 2.0, 6), ("lettura", 3.0, 6),
                                                ("tasto", 6.0, 0), ("lettura", 7.0, 0), ("tasto", 10.9, 0)], 6.0),
])
async def test_rilievo_tasto_0_non_sostituisce_la_scelta(hass: HomeAssistant, freezer, nome: str, eventi: list[tuple],
                                                       attesa: float) -> None:
    """L'ultima scelta resta la Velocità 0 di prima con la sua ora (su 914db38 il tasto diventava l'ultima scelta)."""
    _umidita_da_0(hass)
    dopo = _sequenza(hass, freezer, eventi)
    codice, ora, _fonte = dopo[-1][SCELTA].split("|")
    assert codice == "00000", nome
    assert float(ora) == pytest.approx(INIZIO + attesa, abs=0.05), nome


@pytest.mark.parametrize(("nome", "eventi", "stato"), [
    # un'altra velocità: scelta nuova
    ("tasto 1", [*PRIMA, ("tasto", 10.9, 1)], {}),
    # più di 8 secondi dalla lettura della Velocità 0
    ("oltre 8 secondi", [*PRIMA, ("tasto", 15.1, 0)], {}),
    # Velocità 0 mantenuta (scelta dopo un'altra velocità memorizzata): non è l'attesa del ritorno
    ("Velocità 0 mantenuta", [*PRIMA, ("tasto", 10.9, 0)], {"mantenuta": "on"}),
    # attesa della fine (sensore rientrato): il tasto è una scelta da memorizzare
    ("attesa della fine", [*PRIMA, ("tasto", 10.9, 0)], {"allerta": "Nessuna Allerta"}),
])
async def test_controllo_tasto_annotato_come_prima(hass: HomeAssistant, freezer, nome: str, eventi: list[tuple],
                                                 stato: dict) -> None:
    _umidita_da_0(hass, **stato)
    dopo = _sequenza(hass, freezer, eventi)
    assert dopo[-1][SCELTA] == f"0000{eventi[-1][2]}|{INIZIO + eventi[-1][1]}|scheda", nome


async def test_controllo_senza_umidita(hass: HomeAssistant, freezer) -> None:
    dopo = _sequenza(hass, freezer, [*PRIMA, ("tasto", 10.9, 0)])
    assert dopo[-1][SCELTA] == f"00000|{INIZIO + 10.9}|scheda"
