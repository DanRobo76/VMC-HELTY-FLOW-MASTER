"""Tre scelte T3 (s2-1): Umidità partita da Velocità 0, riavvio alla velocità di avvio dopo la Velocità 0 scelta di
nuovo, con il tasto della finestra Telecomando della velocità di avvio eseguito e mai letto.

Foglio Logiche A21 (note): «SE L'UMIDITA' HA AVVIATO LA VMC DA VELOCITA' 0 E SI SCEGLIE VELOCITA' 0 (ANCHE DURANTE
UN'ALTRA ALLERTA CHE LA RIPORTA ALLA SUA FINE), LA VMC RIPARTE ALLA [Set Velocità Umidità di Avvio] - TIMING 4 SECONDI
(...) E A FINE UMIDITA' TORNA A VELOCITA' 0; UNA VELOCITA' 0 SCELTA DI NUOVO CON LA VMC GIA' FERMA, PRIMA DEL RIAVVIO,
NON CAMBIA NULLA: IL RIAVVIO SI CONTA DALLA PRIMA VELOCITA' 0» e «LA STESSA VELOCITA' DI AVVIO NON CAMBIA NULLA, ANCHE
SUBITO DOPO UN'ALTRA SCELTA».

Caso della Classe T del controllo completo (simulatore, base 91fcca6):
``T|UMID|s0|a6|L0.5|press|0|44.0|card_u|6|44.6|press|0|45.4``: VMC a 0, l'Umidità parte a 38,0 s e la avvia a
Notturna (6); Velocità 0 dall'App a 44,0 s (letta a 44,0 s); tasto 6 della finestra Telecomando a 44,6 s, eseguito a
45,1 s e mai letto, perché a 45,4 s di nuovo la Velocità 0 dall'App riporta la VMC a 0. Allo scadere dei 4 secondi
della Velocità 0 (48,0 s, trigger ``umidita_velocita_0``) il primo passo dell'automazione principale («Rilettura della
velocità allo scadere di un'attesa») aspettava il tasto 6, ancora in viaggio nel Registro e mai letto, fino a 12 s
dal suo invio (56,7 s; ultima rilettura a 58,0 s); intanto l'Umidità rientrava (58,0 s), la guardia «Evento ancora
valido» scartava l'evento e la VMC restava ferma a 0 fino alla fine invece di ripartire a Notturna a 48,0 s.

Correzione (``vmc_master_automazione.txt``, condizione del ciclo di rilettura, ``tasto_avvio_al_riavvio``): allo
scadere dell'attesa ``umidita_velocita_0`` con l'Umidità partita da Velocità 0 (spia accesa) e la memoria della
Velocità 0 non mantenuta, il tasto della finestra Telecomando con la velocità di avvio dell'Umidità (Free
Cool./Heat.: 7 o 1) non si aspetta: la stessa velocità di avvio non cambia nulla e l'evento riavvia la VMC alla
velocità di avvio. Un tasto con un'altra velocità, la memoria della Velocità 0 mantenuta e gli altri eventi
(Inquinanti compresi) aspettano come prima.

La condizione è resa da Home Assistant e dal motore nativo (``_rendi``: stesso risultato). Le prove «rilievo»
falliscono sulla base 91fcca6 e passano dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

import time
from datetime import datetime, timedelta, timezone

import pytest
from homeassistant.core import HomeAssistant

from tests.test_v10312_rimando import COMANDI, GREZZA, IN_VIAGGIO, SCELTA, _rendi
from tests.test_v10315_delta_ritorno_memoria import IP_INTERFACCIA, LETTURE, _rilettura

SPIA_DA_0 = "input_boolean.vmc_master_spia_umidita_velocita_0"
MANTENUTA_0 = "input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0"
AVVIO = "input_select.vmc_master_speed_umidita"
# [Set Velocità Umidità di Avvio] e codice del comando d'avvio (Free Cool./Heat.: 7)
AVVII = [("Velocità 1", 1), ("Velocità 2", 2), ("Velocità 3", 3), ("Velocità 4", 4), ("Iperventilazione", 5),
         ("Notturna", 6), ("Free Cool./Heat.", 7)]


def _aspetta(hass: HomeAssistant, freezer, *, avvio: str = "Notturna", comando_avvio: int = 6, tasto: int = 6,
             tasto_fa: float = 3.3, evento: str = "umidita_velocita_0", spia: str = "on", mantenuta: str = "off",
             in_viaggio: bool = True) -> bool:
    """Prima rilettura allo scadere di ``evento`` (4 s), ora. Comando d'avvio dell'Umidità ``comando_avvio`` mandato
    10 s fa e letto 1 s dopo; VMC letta a Velocità 0 4 s fa (scelta dall'App); tasto ``tasto`` della finestra
    Telecomando premuto ``tasto_fa`` s fa, mai letto (``in_viaggio``: ancora nel Registro, non in dubbio).
    Vero = la rilettura aspetta il tasto (2 s)."""
    adesso = int(time.time()) + 0.33
    freezer.move_to(datetime.fromtimestamp(adesso, tz=timezone.utc))
    hass.states.async_set(IP_INTERFACCIA, "ON-Line")
    hass.states.async_set(AVVIO, avvio)
    hass.states.async_set(AVVIO.replace("input_select.", "select."), avvio)   # come la legge la modalità nativa
    for spia_, stato in ((SPIA_DA_0, spia), (MANTENUTA_0, mantenuta)):
        hass.states.async_set(spia_, stato)
        # la modalità nativa legge le spie come binary_sensor (stesso nome)
        hass.states.async_set(spia_.replace("input_boolean.", "binary_sensor."), stato)
    hass.states.async_set(GREZZA, "VMGH,00000,0")
    invio = round(adesso - 10, 1)
    hass.states.async_set(COMANDI, "|".join(str(invio if i == comando_avvio else 0.0) for i in range(8)))
    letture = [0.0] * 8
    letture[comando_avvio] = round(invio + 1, 1)
    letture[0] = round(adesso - 4, 1)
    hass.states.async_set(LETTURE, "|".join(str(x) for x in letture))
    ts_tasto = round(adesso - tasto_fa, 1)
    hass.states.async_set(SCELTA, f"0000{tasto}|{ts_tasto}|scheda")
    hass.states.async_set(IN_VIAGGIO, f"0.5|{tasto}@{ts_tasto}" if in_viaggio else "0.5")
    trigger = {"platform": "template", "id": evento, "for": timedelta(seconds=4)}
    return _rendi(hass, _rilettura(), {"trigger": trigger, "repeat": {"index": 1},
                                       "qc5_ora_dello_scadere": 0}).strip().lower() == "true"


# ------------------------------------------------------------------------------------------------------- rilievo
@pytest.mark.parametrize(("avvio", "codice"), AVVII)
async def test_rilievo_tasto_della_velocita_di_avvio_non_si_aspetta(hass: HomeAssistant, freezer, avvio: str,
                                                                      codice: int) -> None:
    """Il caso in piccolo, con ogni velocità di avvio: il tasto della velocità di avvio, eseguito e mai letto, non si
    aspetta allo scadere della Velocità 0 (sulla base 91fcca6 si aspettava fino a 12 s dal suo invio)."""
    assert _aspetta(hass, freezer, avvio=avvio, comando_avvio=codice, tasto=codice) is False


async def test_rilievo_free_cooling_tasto_velocita_1(hass: HomeAssistant, freezer) -> None:
    """Free Cool./Heat. come velocità di avvio: anche il tasto della Velocità 1 (la velocità della Free con le
    condizioni non adatte) vale come la velocità di avvio."""
    assert _aspetta(hass, freezer, avvio="Free Cool./Heat.", comando_avvio=1, tasto=1) is False


@pytest.mark.parametrize("tasto_fa", [0.5, 3.3, 3.9])
async def test_rilievo_vmc_lenta_o_veloce(hass: HomeAssistant, freezer, tasto_fa: float) -> None:
    """Tasto premuto subito dopo la Velocità 0 o quasi allo scadere: non si aspetta."""
    assert _aspetta(hass, freezer, tasto_fa=tasto_fa) is False


# ------------------------------------------------------------------------------------------------------ controllo
@pytest.mark.parametrize("tasto", [1, 2, 3, 4, 5, 7])
async def test_controllo_tasto_di_un_altra_velocita(hass: HomeAssistant, freezer, tasto: int) -> None:
    """Un tasto con un'altra velocità è una scelta nuova: si aspetta come prima."""
    assert _aspetta(hass, freezer, tasto=tasto) is True


async def test_controllo_memoria_velocita_0_mantenuta(hass: HomeAssistant, freezer) -> None:
    """Con la memoria della Velocità 0 mantenuta (la VMC resta ferma fino alla fine) si aspetta come prima."""
    assert _aspetta(hass, freezer, mantenuta="on") is True


async def test_controllo_umidita_non_partita_da_0(hass: HomeAssistant, freezer) -> None:
    """Senza la spia dell'Umidità partita da Velocità 0 si aspetta come prima."""
    assert _aspetta(hass, freezer, spia="off") is True


@pytest.mark.parametrize("evento", ["spia_velocita_0_inquinanti_co2_voc", "umidita_velocita_notturna",
                                    "spia_velocita_0_delta_temp"])
async def test_controllo_altri_eventi(hass: HomeAssistant, freezer, evento: str) -> None:
    """Gli altri eventi con un'attesa (Inquinanti compresi) aspettano il tasto come prima."""
    assert _aspetta(hass, freezer, evento=evento) is True
