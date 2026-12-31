"""Quattro scelte Q11 (Q11B-4): Punto QC5 dell'automazione, avvio degli Inquinanti e dell'Umidità con il tasto
Velocità 0 della finestra Telecomando premuto nello stesso istante dello scadere dell'attesa, mentre il tasto di prima
(un'altra velocità, la «scelta di prima») è ancora in viaggio e la VMC è ancora letta ferma.

Foglio Logiche A27 N.B.: «UNA VELOCITA' SCELTA NEGLI ULTIMI SECONDI DI UN'ATTESA VALE ANCHE SE NON E' ANCORA STATA
LETTA» e «ANCHE LA VELOCITA' 0 SCELTA NELLO STESSO ISTANTE IN CUI PARTONO GLI INQUINANTI O L'UMIDITA' (ANCHE CON LA VMC
GIA' IN MOTO, SENZA COMANDO DI AVVIO) VALE COME SCELTA SUBITO DOPO L'AVVIO: CON L'UMIDITA' E LA VMC GIA' IN MOTO LA
VELOCITA' 0 VIENE MEMORIZZATA E LA VMC RESTA FERMA». La velocità in uso allo scadere è quella del tasto di prima (come
con la VMC già letta a quella velocità, «zero_all_avvio»), e l'evento decide con lei (VMC in moto).

Casi del giro: C01|UMID|s0|a6|L0.5|card_u|1|37.6|card_u|0|38.0 e gli altri 8 con i tasti 1, 3 e 6 alle 37,6-37,8
(finivano con la Notturna: l'Umidità partiva da Velocità 0, la VMC si fermava e ripartiva; atteso la Velocità 0
memorizzata con la VMC ferma).

Prove «rilievo»: falliscono su 7b22f81 (velocità allo scadere «00000», lettura dell'evento vuota), passano dopo.
Prove «controllo»: il tasto di prima già letto, non in viaggio, mandato dopo lo scadere o da più di 12 s, l'avvio del
Δ Temp., la fine dell'Umidità e la velocità allo scadere non del tasto di prima: niente cambia (passano prima e dopo).
"""

from __future__ import annotations

import time

import pytest
from homeassistant.core import HomeAssistant

from .test_v10312_rimando import _rendi
from .test_v10315_qc2_qc5 import COMANDI, IN_VIAGGIO, IP, LETTURE, SCELTA, VENTOLA, _metti, _ore
from .test_v10315_qc5_app_giro12 import _variabile

pytestmark = pytest.mark.usefixtures("ora_ferma")

PRIMA = "input_text.vmc_master_scelta_di_prima"
UMIDITA, INQUINANTI = "spia_umidita_on", "inquinanti_co2_voc_on"
NOMI = ["Velocità 0", "Velocità 1", "Velocità 2", "Velocità 3", "Velocità 4", "Iperventilazione", "Notturna",
        "Free Cooling"]


def _stati(hass: HomeAssistant, ora: float, tasto: int, prima: float, letto: bool = False,
           in_viaggio: bool = True) -> None:
    """Tasto 0 allo scadere (ora, ultima scelta cambiata adesso), tasto ``tasto`` ``prima`` secondi prima (scelta di
    prima, in viaggio se ``in_viaggio``, letto 0,1 s prima dello scadere se ``letto``), VMC letta ferma."""
    _metti(hass, SCELTA, f"00000|{ora:.1f}|scheda", ora)
    _metti(hass, PRIMA, f"0000{tasto}|{ora - prima:.1f}|scheda", ora)
    _metti(hass, LETTURE, _ore(ora, {"v0": -60.0} | ({f"v{tasto}": -0.1} if letto else {})))
    _metti(hass, COMANDI, _ore(ora, {"v1": -300.0}))
    _metti(hass, IN_VIAGGIO, f"|{tasto}@{ora - prima:.1f}|0@{ora:.1f}" if in_viaggio else f"|0@{ora:.1f}")
    _metti(hass, VENTOLA, "0,00000")
    _metti(hass, IP, "ON-Line")


def _scadere(hass: HomeAssistant, evento: str, tasto: int, prima: float = 0.3, **opzioni) -> str:
    ora = round(time.time(), 1)
    _stati(hass, ora, tasto, prima, **opzioni)
    return _rendi(hass, _variabile("qc5_velocita_allo_scadere"),
                  {"trigger": {"id": evento}, "qc5_ora_dello_scadere": ora}).strip()


def _evento(hass: HomeAssistant, evento: str, tasto: int, prima: float = 0.3, allo_scadere: int | None = None) -> str:
    """``qc5_lettura_dell_evento``: tasto 0 allo scadere, tasto di prima ``tasto`` ``prima`` secondi prima, velocità
    allo scadere ``allo_scadere`` (di solito il tasto di prima), VMC letta ferma."""
    ora = round(time.time(), 1)
    _stati(hass, ora, tasto, prima)
    v = tasto if allo_scadere is None else allo_scadere
    variabili = {"trigger": {"id": evento}, "qc5_ora_dello_scadere": ora, "qc5_velocita_allo_scadere": f"0000{v}",
                 "qc5_letta_allo_scadere": "00000"}
    return _rendi(hass, _variabile("qc5_lettura_dell_evento"), variabili).strip()


@pytest.mark.parametrize("evento", [UMIDITA, INQUINANTI])
@pytest.mark.parametrize(("tasto", "prima"), [(1, 0.4), (3, 0.3), (6, 0.2)])
async def test_rilievo_velocita_allo_scadere_e_il_tasto_di_prima(hass: HomeAssistant, evento: str, tasto: int,
                                                                 prima: float) -> None:
    assert _scadere(hass, evento, tasto, prima) == f"0000{tasto}"


@pytest.mark.parametrize("evento", [UMIDITA, INQUINANTI])
@pytest.mark.parametrize("tasto", [1, 3, 6])
async def test_rilievo_lettura_dell_evento_con_la_vmc_in_moto(hass: HomeAssistant, evento: str, tasto: int) -> None:
    assert _evento(hass, evento, tasto) == NOMI[tasto]


@pytest.mark.parametrize(("nome", "evento", "prima", "opzioni"), [
    ("tasto di prima già letto", UMIDITA, 0.3, {"letto": True}),
    ("tasto di prima non in viaggio", UMIDITA, 0.3, {"in_viaggio": False}),
    ("tasto di prima da più di 12 s", UMIDITA, 12.5, {}),
    ("tasto di prima dopo lo scadere", INQUINANTI, -0.5, {}),
    ("avvio del Δ Temp. (non degli Inquinanti o dell'Umidità)", "delta_temp_ON", 0.3, {}),
])
async def test_controllo_velocita_allo_scadere_resta_lo_zero(hass: HomeAssistant, nome: str, evento: str, prima: float,
                                                             opzioni: dict) -> None:
    assert _scadere(hass, evento, 3, prima, **opzioni) == "00000", nome


@pytest.mark.parametrize(("nome", "evento", "prima", "allo_scadere"), [
    ("velocità allo scadere non del tasto di prima", UMIDITA, 0.3, 1),
    ("tasto di prima dopo lo scadere", INQUINANTI, -0.5, None),
    ("fine dell'Umidità (non un avvio)", "spia_umidita_off", 0.3, None),
])
async def test_controllo_lettura_dell_evento_vuota(hass: HomeAssistant, nome: str, evento: str, prima: float,
                                                   allo_scadere: int | None) -> None:
    assert _evento(hass, evento, 3, prima, allo_scadere) == "", nome
