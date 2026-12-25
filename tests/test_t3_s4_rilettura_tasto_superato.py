"""Tre scelte T3 (s4-1): allo scadere di un'attesa la rilettura non aspetta un tasto della finestra Telecomando mai letto
se, con il tempo di risposta della VMC noto, la VMC è stata riletta a un'altra velocità almeno quel tempo dopo l'invio
del tasto e il tasto è stato mandato da almeno quel tempo più 1 secondo, e da almeno 8 secondi come nel Rimando della
Scelta (la VMC l'ha già eseguito e una scelta dall'App o dal telecomando della VMC l'ha cambiato senza una lettura, o non
lo esegue più). Gli 8 secondi servono perché il tempo noto può essere troppo corto: nel caso
``C|CO2|s0|a2|L3.7|press|1|18.5|card_u|6|25.0`` (campione C_K208_O0) la lettura della Velocità 1 dall'App a 18,95 s era
presa per l'arrivo del comando d'avvio 1 (18,0 s), tempo 0,95 s; con il solo tempo noto la memoria della Velocità 1
(26,95 s) non aspettava il tasto 6 (25,0 s, eseguito a 28,7 s) e il suo comando 1 lo cancellava: finale 1, atteso 6.

Foglio Logiche A27 N.B. «HOME ASSISTANT LEGGE LA VELOCITA' DELLA VMC OGNI 5 SECONDI»; «CONTA L'ULTIMO TASTO PREMUTO»;
A21 (note) «SE L'UMIDITA' HA AVVIATO LA VMC DA VELOCITA' 0 E SI SCEGLIE VELOCITA' 0 (...), LA VMC RIPARTE ALLA [Set
Velocità Umidità di Avvio] - TIMING 4 SECONDI (...) E A FINE UMIDITA' TORNA A VELOCITA' 0»; E6 «SCEGLIERE VELOCITA'
(...) LA VMC SI PORTA ALLA VELOCITA' SCELTA (...) MEMORIZZATA E MANTENUTA ANCHE A FINE ALLERTA».

Casi del controllo completo sul codice unito di s1 e s2 (e485c7a, simulatore):
- ``X|UMID|s0|a1|L0.5|press|0|44.0|card_u|1|44.6|press|0|45.1`` (e i 39 vicini, tasti 1-5, con l'avvio Notturna della
  sonda): l'Umidità
  avvia la VMC da 0 a Notturna; Velocità 0 dall'App a 44,0 s; tasto 1 a 44,6 s, eseguito a 45,1 s e mai letto perché
  la Velocità 0 dall'App lo cambia subito. Allo scadere dei 4 secondi della Velocità 0 (48,0 s) la rilettura aspettava
  il tasto 1 fino a 12 s dall'invio (rilettura ogni 2 s, con la VMC sempre letta a 0 e il tempo di risposta di 1 s già
  noto): l'Umidità rientrava (58,0 s), l'evento cadeva e la VMC restava ferma fino alla fine invece di ripartire a
  Notturna (atteso Notturna prima del rientro).
- ``T|CO2|s0|a2|L3.7|card_u|3|24.0|press|1|28.5|press|3|36.5`` (e ``card_u|6|...|press|6|36.5``): il tasto 3, eseguito
  e cambiato dalla Velocità 1 dall'App senza lettura, faceva aspettare la memoria della Velocità 1 (30,0 s) fino a
  36,0 s; il suo comando 1 partiva subito prima della Velocità 3 dall'App (36,5 s), che il Registro prendeva per
  l'arrivo del tasto: finale 0, atteso 3.

Correzione (``vmc_master_automazione.txt``, condizione del ciclo di rilettura e la sua copia nel Punto QC5,
``tasto_gia_superato``). Restano come prima: il tempo di risposta non noto o misurato su un tasto (con la «t»), un tasto
mandato da meno di quel tempo più 1 secondo o da meno di 8 secondi o riletto troppo presto, un comando
dell'automazione.

La condizione è resa da Home Assistant e dal motore nativo (``_rendi``: stesso risultato). Le prove «rilievo»
falliscono sul codice e485c7a e passano dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

import time
from datetime import datetime, timedelta, timezone

import pytest
from homeassistant.core import HomeAssistant

from tests.test_v10312_rimando import COMANDI, GREZZA, IN_VIAGGIO, SCELTA, _automazione, _rendi
from tests.test_v10314_rimando_registro import _cerca
from tests.test_v10315_delta_ritorno_memoria import IP_INTERFACCIA, LETTURE, _rilettura

SPIA_DA_0 = "input_boolean.vmc_master_spia_umidita_velocita_0"
MANTENUTA_0 = "input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0"
AVVIO = "input_select.vmc_master_speed_umidita"


def _stato(hass: HomeAssistant, freezer, *, comando_avvio: int, letta: int, tasto: int | None, tasto_fa: float,
           latenza: str, riletta_fa: float, comando: int | None = None, comando_fa: float = 0.0) -> float:
    """Stato allo scadere di un'attesa, ora: comando d'avvio ``comando_avvio`` mandato 10 s fa e letto 1 s dopo; VMC
    letta a ``letta`` 4 s fa (una scelta dall'App) e riletta ``riletta_fa`` s fa (stessa velocità); tasto ``tasto``
    della finestra Telecomando premuto ``tasto_fa`` s fa e mai letto (nel Registro, non in dubbio), o un comando
    dell'automazione ``comando`` mandato ``comando_fa`` s fa; tempo di risposta della VMC nel Registro ``latenza``."""
    adesso = int(time.time()) + 0.33
    freezer.move_to(datetime.fromtimestamp(adesso, tz=timezone.utc))
    hass.states.async_set(IP_INTERFACCIA, "ON-Line")
    hass.states.async_set(AVVIO, "Notturna")
    hass.states.async_set(AVVIO.replace("input_select.", "select."), "Notturna")   # come la legge la modalità nativa
    for spia_, stato in ((SPIA_DA_0, "on"), (MANTENUTA_0, "off")):
        hass.states.async_set(spia_, stato)
        hass.states.async_set(spia_.replace("input_boolean.", "binary_sensor."), stato)
    riletta = datetime.fromtimestamp(adesso - riletta_fa, tz=timezone.utc)
    hass.states.async_set(GREZZA, f"VMGH,0000{letta},0", timestamp=(adesso - riletta_fa))
    assert abs(hass.states.get(GREZZA).last_reported.timestamp() - riletta.timestamp()) < 0.01
    invio = round(adesso - 10, 1)
    comandi = [0.0] * 8
    comandi[comando_avvio] = invio
    viaggio = []
    if comando is not None:
        comandi[comando] = round(adesso - comando_fa, 1)
        viaggio.append(f"{comando}@{comandi[comando]}")
    hass.states.async_set(COMANDI, "|".join(str(x) for x in comandi))
    letture = [0.0] * 8
    letture[comando_avvio] = round(invio + 1, 1)
    letture[letta] = round(adesso - 4, 1)
    hass.states.async_set(LETTURE, "|".join(str(x) for x in letture))
    if tasto is not None:
        ts_tasto = round(adesso - tasto_fa, 1)
        hass.states.async_set(SCELTA, f"0000{tasto}|{ts_tasto}|scheda")
        viaggio.append(f"{tasto}@{ts_tasto}")
    else:
        hass.states.async_set(SCELTA, f"0000{letta}|{round(adesso - 4, 1)}|lettura")
    hass.states.async_set(IN_VIAGGIO, "|".join([latenza, *viaggio]))
    return adesso


def _aspetta(hass: HomeAssistant, freezer, *, evento: str = "umidita_velocita_0", comando_avvio: int = 6,
             letta: int = 0, tasto: int | None = 1, tasto_fa: float = 8.4, latenza: str = "1.0",
             riletta_fa: float = 0.0, comando: int | None = None, comando_fa: float = 0.0) -> bool:
    """Vero = la rilettura allo scadere di ``evento`` aspetta l'ultimo comando o tasto (2 s)."""
    _stato(hass, freezer, comando_avvio=comando_avvio, letta=letta, tasto=tasto, tasto_fa=tasto_fa, latenza=latenza,
           riletta_fa=riletta_fa, comando=comando, comando_fa=comando_fa)
    trigger = {"platform": "template", "id": evento, "for": timedelta(seconds=4)}
    return _rendi(hass, _rilettura(), {"trigger": trigger, "repeat": {"index": 1},
                                       "qc5_ora_dello_scadere": 0}).strip().lower() == "true"


def _qc5() -> str:
    """La variabile «qc5_velocita_allo_scadere» (Punto QC5: velocità allo scadere dell'attesa di un avvio)."""
    trovato = _cerca(_automazione()["actions"], lambda d: "qc5_velocita_allo_scadere" in d)
    assert trovato is not None
    return str(trovato["qc5_velocita_allo_scadere"])


def _allo_scadere(hass: HomeAssistant, freezer, **kw) -> str:
    """Velocità allo scadere dell'attesa dell'avvio degli Inquinanti (QC5 A), ora."""
    adesso = _stato(hass, freezer, **kw)
    trigger = {"platform": "template", "id": "inquinanti_co2_voc_on", "for": timedelta(seconds=8)}
    return _rendi(hass, _qc5(), {"trigger": trigger, "qc5_ora_dello_scadere": round(adesso, 1)}).strip()


# ------------------------------------------------------------------------------------------------------- rilievo
@pytest.mark.parametrize("tasto", [1, 2, 3, 4, 5, 7])
async def test_rilievo_tasto_superato_non_si_aspetta(hass: HomeAssistant, freezer, tasto: int) -> None:
    """Il caso in piccolo: Umidità partita da 0 a Notturna, Velocità 0, tasto di un'altra velocità mandato 8,4 s fa e
    mai letto, VMC riletta ora a 0 con il tempo di risposta di 1 s già noto: non si aspetta (su e485c7a si aspettava
    fino a 12 s dall'invio)."""
    assert _aspetta(hass, freezer, tasto=tasto) is False


async def test_rilievo_vmc_lenta(hass: HomeAssistant, freezer) -> None:
    """VMC lenta (tempo 4 s): il tasto mandato 8 s fa, riletto 2 s fa a un'altra velocità, non si aspetta."""
    assert _aspetta(hass, freezer, tasto=3, tasto_fa=8.0, latenza="4.0", riletta_fa=2.0) is False


@pytest.mark.parametrize("evento", ["spia_velocita_1_inquinanti_co2_voc", "spia_velocita_0_inquinanti_co2_voc",
                                    "umidita_velocita_notturna", "spia_velocita_0_delta_temp"])
async def test_rilievo_altri_eventi(hass: HomeAssistant, freezer, evento: str) -> None:
    """La stessa regola per ogni evento con un'attesa (memoria della Velocità 1 degli Inquinanti del secondo caso)."""
    assert _aspetta(hass, freezer, evento=evento, tasto=3, tasto_fa=8.0, latenza="4.0", letta=1) is False


async def test_rilievo_qc5_velocita_allo_scadere(hass: HomeAssistant, freezer) -> None:
    """La copia del Punto QC5: allo scadere dell'attesa dell'avvio il tasto superato non è la velocità allo scadere,
    vale la velocità letta (su e485c7a il tasto)."""
    assert _allo_scadere(hass, freezer, comando_avvio=1, letta=0, tasto=3, tasto_fa=8.0, latenza="4.0",
                         riletta_fa=0.0) == "00000"


# ------------------------------------------------------------------------------------------------------ controllo
async def test_controllo_tempo_non_noto(hass: HomeAssistant, freezer) -> None:
    """Con il tempo di risposta della VMC non ancora noto si aspetta come prima."""
    assert _aspetta(hass, freezer, latenza="") is True


async def test_controllo_tempo_misurato_su_un_tasto(hass: HomeAssistant, freezer) -> None:
    """Con il tempo misurato su un tasto (la «t»: può essere troppo corto) si aspetta come prima."""
    assert _aspetta(hass, freezer, latenza="1.0t") is True


@pytest.mark.parametrize(("tasto_fa", "latenza"), [(1.9, "1.0"), (4.9, "4.0"), (1.95, "0.95"), (7.9, "1.0")])
async def test_controllo_tasto_recente(hass: HomeAssistant, freezer, tasto_fa: float, latenza: str) -> None:
    """Il tasto mandato da meno del tempo della VMC più 1 secondo, o da meno di 8 secondi, può essere ancora in viaggio:
    si aspetta. (1,95 s, 0,95) è il caso del campione C_K208_O0: il tempo noto era troppo corto."""
    assert _aspetta(hass, freezer, tasto_fa=tasto_fa, latenza=latenza) is True


async def test_controllo_riletta_troppo_presto(hass: HomeAssistant, freezer) -> None:
    """La VMC riletta l'ultima volta meno del tempo della VMC dopo l'invio del tasto: si aspetta."""
    assert _aspetta(hass, freezer, tasto_fa=8.0, latenza="4.0", riletta_fa=5.0) is True


async def test_controllo_comando_dell_automazione(hass: HomeAssistant, freezer) -> None:
    """Un comando dell'automazione mai letto (non un tasto) si aspetta come prima."""
    assert _aspetta(hass, freezer, evento="spia_velocita_0_delta_temp", tasto=None, comando=3, comando_fa=3.4,
                    letta=1) is True


async def test_controllo_qc5_tasto_recente(hass: HomeAssistant, freezer) -> None:
    """Punto QC5: il tasto mandato da poco resta la velocità allo scadere."""
    assert _allo_scadere(hass, freezer, comando_avvio=1, letta=0, tasto=3, tasto_fa=2.0, latenza="4.0",
                         riletta_fa=0.0) == "00003"
