"""10.3.13 (audit della 10.3.12, osservazioni B1-X2 e B1-X4 di B1): prove con i passi veri dell'automazione eseguiti da
Home Assistant (comandi di velocità finti) e con l'automazione vera del Rimando della Scelta.

- B1-X2 (Foglio A27, E6, E7): con gli Inquinanti in corso, a fine Congelamento o Δ Temp. il ripristino scrive la memoria
  Inquinanti della velocità ripristinata (regola del 03-11-2026). Se poi l'utente sceglie una velocità (anche con il
  ripristino ancora in viaggio verso la VMC: la scelta non viene cancellata, A27), 8 secondi dopo la fine dell'allerta
  la ripartenza degli Inquinanti («inquinanti_co2_voc_on») rimandava la memoria scritta dal ripristino e cancellava la
  scelta. Ora la memoria scritta prima della scelta si spegne e la logica Inquinanti riparte dalla velocità in uso: con
  la Velocità 0 la VMC riparte a Velocità 1 e al rientro degli Inquinanti torna a Velocità 0 (A27, E7).
- B1-X4 (Foglio D6 «SCEGLIERE VELOCITA' 1 NON CAMBIA LA MEMORIA», F6 «SE DURANTE L'ALLERTA SI SCEGLIE VELOCITA' 0
  NON CAMBIA NULLA», E6 «NELL'ATTESA DELLA FINE ALLERTA», A21 Umidità «LA STESSA VELOCITA' DI AVVIO NON CAMBIA
  NULLA»): l'attesa della fine fa parte dell'allerta. La velocità dell'allerta scelta nell'attesa (Velocità 1 del Δ
  Temp., Velocità 0 del Lim. Δ PdR, Velocità 1 degli Inquinanti partiti da Velocità 0, velocità di avvio dell'Umidità
  partita da Velocità 0) non cambia nulla: non cambia la memoria e non cancella la velocità scelta durante l'allerta (o
  nell'attesa) e non ancora memorizzata, che a fine allerta resta. Prima a fine allerta tornava la memoria (Δ Temp.,
  PdR) o la Velocità 0 (Inquinanti, Umidità), e il Rimando della Scelta poteva rimandare la velocità dell'allerta
  (scenario RPR|744 di B1: Velocità 2 dall'App durante il Δ Temp. e tasto Velocità 1 nell'attesa, finale 5 invece di 2).
  Con nient'altro in sospeso (la VMC era alla velocità dell'allerta) a fine allerta torna la memoria, come prima.
"""

from __future__ import annotations

import time
from typing import Any

import pytest
from homeassistant.core import HomeAssistant

from tests.test_b35_allerte import (
    BLACK_OUT,
    CONFRONTO,
    FASE,
    FREE_C,
    FREE_H,
    INT_CO2,
    INT_PDR,
    IP,
    LETTURA,
    LETTURA_I,
    MEMORIE_CO2,
    MEMORIE_DELTA,
    MEMORIE_PDR,
    PARTENZA,
    SCONSIGLIATO,
    SPIA_CO2,
    SPIA_DELTA,
    SPIA_U0,
    SPIA_UMIDITA,
    V1_PDR,
    _automazione,
    _spente,
)
from tests.test_b36_allerte import _esegui, _stato
from tests.test_v10312_rimando import (
    COMANDI,
    DELTA,
    GREZZA,
    MEMORIZZATA,
    SCELTA,
    _avanza,
    _comandi,
    _ora,
    _prepara_rimando,
    _rendi,
    _rimando,
    _ventola,
)

LETTURE = "input_text.vmc_master_ultime_letture_velocita"
SPIA_GELO = "input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia"
INT_UMIDITA = "input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita"
SET_UMIDITA = "input_select.vmc_master_speed_umidita"
ALLERTA_UMIDITA = "sensor.vmc_master_alert_monitoraggio_umidita"
ALLERTA_CO2 = "sensor.vmc_master_alert_monitoraggio_co2"
ALLERTA_VOC = "sensor.vmc_master_alert_monitoraggio_voc"
MEMORIE_UMIDITA = [SPIA_U0, "input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0"] + [
    f"input_boolean.vmc_master_spia_umidita_velocita_{s}"
    for s in ("1", "2", "3", "4", "notturna", "iperventilazione", "freecooling")]
CALENDARIO = [f"input_boolean.vmc_master_spia_calendario_{g}_{n}"
              for g in ("lunedi", "martedi", "mercoledi", "giovedi", "venerdi", "sabato", "domenica") for n in (1, 2)]
NOMI = ["Velocità 0", "Velocità 1", "Velocità 2", "Velocità 3", "Velocità 4", "Iperventilazione", "Notturna",
        "Free Cooling"]


def _dopo_la_guardia() -> list[dict[str, Any]]:
    """Le azioni dell'automazione dopo la guardia «Evento ancora valido»: il passo nuovo delle attese di fine allerta
    (se c'è) e il «choose» dei trigger, come le esegue Home Assistant per un trigger con quell'id."""
    azioni = _automazione()["actions"]
    (k,) = [i for i, p in enumerate(azioni) if str(p.get("alias", "")).startswith("Evento ancora valido")]
    return azioni[k + 1:]


def _letture(**ore: float) -> str:
    """Ora dell'ultima lettura in cui la VMC è passata a ogni velocità (v0 … v7)."""
    return "|".join(str(ore.get(f"v{i}", 0.0)) for i in range(8))


def _comuni(letta: str) -> dict[str, str]:
    """VMC ON-Line e leggibile alla velocità ``letta``, nessun Black-Out, nessuna Fascia, nessuna allerta."""
    return {IP: "ON-Line", LETTURA: letta, LETTURA_I: letta, FASE: "0", **_spente(BLACK_OUT), **_spente(CALENDARIO),
            "binary_sensor.vmc_master_black_out_rilevato": "off", "input_text.vmc_master_comando_non_eseguito": "",
            "input_boolean.vmc_master_spia_calendario_comando_non_eseguito": "off",
            "input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario": "off",
            SPIA_GELO: "off", SPIA_DELTA: "off", **_spente(MEMORIE_DELTA), SPIA_CO2: "off", PARTENZA: "off",
            V1_PDR: "off", **_spente(MEMORIE_CO2), **_spente(MEMORIE_PDR), FREE_C: "off", FREE_H: "off",
            INT_PDR: "on", INT_CO2: "on", CONFRONTO: "Si può impiegare", SPIA_UMIDITA: "off",
            **_spente(MEMORIE_UMIDITA), ALLERTA_CO2: "Nessuna Allerta", ALLERTA_VOC: "Nessuna Allerta",
            ALLERTA_UMIDITA: "Nessuna Allerta", "input_text.vmc_master_ultimi_comandi_automazione": _letture(),
            DELTA: "No"}


async def _esegui_trigger(hass: HomeAssistant, tid: str, stati: dict[str, str]) -> list[str]:
    return await _esegui(hass, _dopo_la_guardia(), stati, variabili={"trigger": {"id": tid, "platform": "template"}})


# ------------------------------------------------------------------------------------------------ B1-X2
# Gli eventi che fanno ripartire la logica Inquinanti in corso (trigger «inquinanti_co2_voc_on», 8 s): fine del
# Congelamento o del Δ Temp., ritorno della VMC ON-Line (anche dopo un Black-Out: le spie del Black-Out si spengono dopo
# il ciclo del ripristino, la scelta fatta dopo il ritorno resta), ritorno della Fascia dopo un Black-Out (Spia
# Black-Out del Calendario)
EVENTI_INQUINANTI = [SPIA_GELO, SPIA_DELTA, "input_boolean.vmc_master_spia_calendario_black_out", IP]


def _eventi(hass: HomeAssistant, adesso: float, recente: str | None = None, eta: float = 10.0) -> None:
    """Gli eventi che fanno ripartire gli Inquinanti avvenuti 1000 s fa; ``recente`` ``eta`` secondi fa (stesso stato
    che poi imposta la prova: l'ora dell'ultimo cambio resta questa)."""
    for entita in EVENTI_INQUINANTI + ([recente] if recente and recente not in EVENTI_INQUINANTI else []):
        stato = "ON-Line" if entita == IP else "off"
        hass.states.async_set(entita, stato, timestamp=adesso - (eta if entita == recente else 1000.0))


def _stati_x2(scelta: float) -> dict[str, str]:
    """Ripartenza degli Inquinanti 8 s dopo la fine del Δ Temp.: il ripristino ha mandato la Velocità 3 e acceso la
    memoria Inquinanti della Velocità 3 (Spia Inquinanti accesa da prima del Δ Temp.); la VMC è a Velocità 0 per la
    scelta dell'utente fatta all'ora ``scelta``."""
    return {**_comuni("Velocità 0"), SPIA_CO2: "on", "input_boolean.vmc_master_spia_velocita_3_co2_o_voc": "on",
            ALLERTA_CO2: "Allerta", SCELTA: f"00000|{scelta}|scheda"}


@pytest.mark.parametrize("evento", [SPIA_DELTA, SPIA_GELO, "input_boolean.vmc_master_spia_calendario_black_out", IP])
async def test_b1x2_scelta_dopo_il_ripristino_gli_inquinanti_ripartono_dalla_velocita_in_uso(
        hass: HomeAssistant, evento: str) -> None:
    """Velocità 0 scelta dopo il ripristino di fine Δ Temp. (Spia Δ Temp. spenta 10 s fa, scelta 5 s fa), e lo stesso
    dopo la fine del Congelamento, il ritorno della Fascia o della VMC ON-Line (anche dopo un Black-Out): la memoria
    Inquinanti di prima si spegne e gli Inquinanti riavviano a Velocità 1 la VMC ferma (prima: Velocità 3, la memoria di
    prima, e la scelta era persa)."""
    adesso = time.time()
    _eventi(hass, adesso, evento)
    comandi = await _esegui_trigger(hass, "inquinanti_co2_voc_on", _stati_x2(adesso - 5))
    assert comandi[:1] == ["vmc_master_velocita_1"]
    assert _stato(hass, "input_boolean.vmc_master_spia_velocita_3_co2_o_voc") == "off"
    assert _stato(hass, PARTENZA) == "on"


@pytest.mark.parametrize(("evento", "eta", "scelta"), [
    (SPIA_DELTA, 10.0, 100.0),  # scelta più vecchia della fine del Δ Temp.
    (IP, 10.0, 100.0),  # per esempio la Velocità 0 scelta prima degli Inquinanti e poi un Black-Out
    (SPIA_DELTA, 200.0, 100.0),  # evento di più di 120 s fa: non è la sua ripartenza
    (BLACK_OUT[3], 10.0, 5.0),  # spia del Black-Out spenta dopo il ciclo del ripristino: non è l'evento
])
async def test_b1x2_scelta_prima_dell_evento_come_prima(hass: HomeAssistant, evento: str, eta: float,
                                                        scelta: float) -> None:
    """Scelta più vecchia dell'evento che fa ripartire gli Inquinanti, o evento lontano: la memoria Inquinanti di prima
    vale (come prima)."""
    adesso = time.time()
    _eventi(hass, adesso, evento, eta)
    comandi = await _esegui_trigger(hass, "inquinanti_co2_voc_on", _stati_x2(adesso - scelta))
    assert comandi[:1] == ["vmc_master_velocita_3"]
    assert _stato(hass, "input_boolean.vmc_master_spia_velocita_3_co2_o_voc") == "on"


async def test_b1x2_velocita_dell_allerta_inquinanti_partiti_da_velocita_0_come_prima(hass: HomeAssistant) -> None:
    """Velocità 1 (la velocità dell'allerta) scelta dopo il ritorno della VMC ON-Line con gli Inquinanti partiti da
    Velocità 0: non cambia nulla, la Spia Partenza da Velocità 0 resta (a fine Inquinanti la VMC torna a Velocità 0)."""
    adesso = time.time()
    _eventi(hass, adesso, IP)
    stati = {**_comuni("Velocità 1"), SPIA_CO2: "on", PARTENZA: "on", V1_PDR: "on",
             "input_boolean.vmc_master_spia_velocita_1_co2_o_voc": "on", ALLERTA_CO2: "Allerta",
             SCELTA: f"00001|{adesso - 5}|scheda"}
    await _esegui_trigger(hass, "inquinanti_co2_voc_on", stati)
    assert _stato(hass, PARTENZA) == "on"


# ------------------------------------------------------------------------------------------------ B1-X4 Δ Temp.
def _stati_delta(adesso: float, **letture: float) -> dict[str, str]:
    """Fine Δ Temp. (condizione finita adesso, Spia accesa adesso: la prova vede solo l'ordine delle ore), memoria
    Iperventilazione (la velocità di prima), tasto Velocità 1 della finestra Telecomando premuto nell'attesa della fine
    (2 s dopo), VMC letta a Velocità 1."""
    return {**_comuni("Velocità 1"), SPIA_DELTA: "on",
            "input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore": "on",
            DELTA: "No", SCELTA: f"00001|{adesso + 2}|scheda", LETTURE: _letture(v1=adesso - 30, **letture)}


async def test_b1x4_delta_velocita_1_nell_attesa_resta_la_velocita_scelta(hass: HomeAssistant) -> None:
    """RPR|744: Velocità 2 scelta durante l'allerta e non memorizzata (letta 1 s dopo l'inizio, prima della fine), poi
    Velocità 1 nell'attesa della fine: la memoria del Δ Temp. diventa la Velocità 2 e il ripristino la rimanda (prima:
    Iperventilazione, la memoria)."""
    adesso = time.time()
    comandi = await _esegui_trigger(hass, "delta_temp_OFF", _stati_delta(adesso, v2=adesso + 1))
    assert comandi[:1] == ["vmc_master_velocita_2"]
    assert all(_stato(hass, m) == "off" for m in MEMORIE_DELTA)


async def test_b1x4_delta_comando_del_rimando_in_viaggio(hass: HomeAssistant) -> None:
    """RPR|744 con il tasto Velocità 1 premuto mentre il Rimando della Scelta rimanda la Velocità 2 (comando
    dell'automazione dopo la fine, ancora in viaggio): resta la Velocità 2."""
    adesso = time.time()
    stati = {**_stati_delta(adesso), "input_text.vmc_master_ultimi_comandi_automazione": _letture(v2=adesso + 1)}
    comandi = await _esegui_trigger(hass, "delta_temp_OFF", stati)
    assert comandi[:1] == ["vmc_master_velocita_2"]


@pytest.mark.parametrize("letture", [{}, {"v2": -50.0}], ids=["nessuna_scelta", "scelta_prima_dell_allerta"])
async def test_b1x4_delta_niente_in_sospeso_torna_la_memoria(hass: HomeAssistant, letture: dict[str, float]) -> None:
    """Velocità 1 nell'attesa con la VMC già alla Velocità 1 dell'allerta (nessuna velocità scelta durante l'allerta,
    o l'ultima scelta è di prima dell'allerta): torna la memoria, come prima (correzione 3 dell'oracolo di B1)."""
    adesso = time.time()
    comandi = await _esegui_trigger(hass, "delta_temp_OFF",
                                    _stati_delta(adesso, **{k: adesso + v for k, v in letture.items()}))
    assert comandi[:1] == ["vmc_master_iperventilazione"]


async def test_b1x4_delta_velocita_1_durante_l_allerta_come_prima(hass: HomeAssistant) -> None:
    """Velocità 1 scelta prima della fine della condizione (durante l'allerta, non nell'attesa): non è una scelta
    nell'attesa, torna la memoria come prima."""
    adesso = time.time()
    stati = {**_stati_delta(adesso, v2=adesso - 5), SCELTA: f"00001|{adesso - 2}|scheda"}
    comandi = await _esegui_trigger(hass, "delta_temp_OFF", stati)
    assert comandi[:1] == ["vmc_master_iperventilazione"]


# ------------------------------------------------------------------------------------------------ B1-X4 Lim. Δ PdR
def _stati_pdr(adesso: float, **letture: float) -> dict[str, str]:
    """Fine Lim. Δ PdR (Punto di Rugiada tornato favorevole adesso) con la memoria PdR della Velocità 3, VMC a Velocità 0
    per il tasto Velocità 0 premuto nell'attesa (2 s dopo)."""
    return {**_comuni("Velocità 0"), "input_boolean.vmc_master_spia_velocita_3_un_solo_avvio": "on",
            SCELTA: f"00000|{adesso + 2}|scheda", LETTURE: _letture(v0=adesso - 30, **letture)}


async def test_b1x4_pdr_velocita_0_nell_attesa_resta_la_velocita_scelta(hass: HomeAssistant) -> None:
    """Velocità 2 scelta durante l'allerta PdR e non memorizzata, poi Velocità 0 nell'attesa: la VMC torna alla Velocità
    2 e il ripristino la tiene (prima: Velocità 3, la memoria)."""
    adesso = time.time()
    comandi = await _esegui_trigger(hass, "Rip. Vel. 3 No PdR", _stati_pdr(adesso, v2=adesso + 1))
    assert comandi[:1] == ["vmc_master_velocita_2"]


async def test_b1x4_pdr_niente_in_sospeso_torna_la_memoria(hass: HomeAssistant) -> None:
    adesso = time.time()
    comandi = await _esegui_trigger(hass, "Rip. Vel. 3 No PdR", _stati_pdr(adesso))
    assert comandi[:1] == ["vmc_master_velocita_3"]


# ------------------------------------------------------------------------------------------------ B1-X4 Inquinanti
def _stati_inquinanti(adesso: float, **letture: float) -> dict[str, str]:
    """Fine Inquinanti partiti da Velocità 0 (Partenza e Ritorno a Velocità 0 accesa), VMC a Velocità 1 per il tasto
    Velocità 1 premuto nell'attesa (2 s dopo la fine)."""
    return {**_comuni("Velocità 1"), SPIA_CO2: "on", PARTENZA: "on", V1_PDR: "on",
            "input_boolean.vmc_master_spia_velocita_1_co2_o_voc": "on", SCELTA: f"00001|{adesso + 2}|scheda",
            LETTURE: _letture(v0=adesso - 60, v1=adesso - 30, **letture)}


async def test_b1x4_inquinanti_velocita_1_nell_attesa_resta_la_velocita_1(hass: HomeAssistant) -> None:
    """Velocità 3 scelta nell'attesa della fine e non memorizzata, poi Velocità 1: 10.3.14 (audit della 10.3.13
    pubblicata, C1-N4, decisione del proprietario: Foglio A28 N.B. alla lettera) la Velocità 1 scelta nell'attesa della
    ripresa resta e la ripresa non avviene (10.3.13: la VMC tornava alla Velocità 3; 10.3.12: Velocità 0)."""
    adesso = time.time()
    comandi = await _esegui_trigger(hass, "inquinanti_co2_voc_off", _stati_inquinanti(adesso, v3=adesso + 1))
    assert comandi == []


async def test_b1x4_inquinanti_solo_velocita_1_nell_attesa_resta(hass: HomeAssistant) -> None:
    """10.3.14 (C1-N4, Foglio A28 N.B.): anche senza altre scelte, la Velocità 1 scelta nell'attesa della ripresa resta
    (prima la ripresa portava la VMC a Velocità 0)."""
    adesso = time.time()
    comandi = await _esegui_trigger(hass, "inquinanti_co2_voc_off", _stati_inquinanti(adesso))
    assert comandi == []


# ------------------------------------------------------------------------------------------------ B1-X4 Umidità
def _stati_umidita(adesso: float, **letture: float) -> dict[str, str]:
    """Fine Umidità partita da Velocità 0 ([Set Velocità Umidità di Avvio] su Velocità 2), VMC a Velocità 2 per il
    tasto Velocità 2 premuto nell'attesa (2 s dopo la fine)."""
    return {**_comuni("Velocità 2"), SPIA_UMIDITA: "on", SPIA_U0: "on", INT_UMIDITA: "on",
            SET_UMIDITA: "Velocità 2", SCELTA: f"00002|{adesso + 2}|scheda",
            LETTURE: _letture(v0=adesso - 60, v2=adesso - 30, **letture)}


async def test_b1x4_umidita_velocita_di_avvio_nell_attesa_resta_la_velocita_scelta(hass: HomeAssistant) -> None:
    """Velocità 3 scelta nell'attesa e non memorizzata, poi la velocità di avvio: resta la Velocità 3 (prima: Velocità 0,
    il ritorno dell'Umidità)."""
    adesso = time.time()
    comandi = await _esegui_trigger(hass, "spia_umidita_off", _stati_umidita(adesso, v3=adesso + 1))
    assert comandi[:1] == ["vmc_master_velocita_3"]


async def test_b1x4_umidita_niente_in_sospeso_torna_a_velocita_0(hass: HomeAssistant) -> None:
    adesso = time.time()
    comandi = await _esegui_trigger(hass, "spia_umidita_off", _stati_umidita(adesso))
    assert comandi[:1] == ["vmc_master_velocita_0"]


# ------------------------------------------------------------------------------------------------ B1-X4 Rimando
async def test_b1x4_rimando_non_rimanda_la_velocita_dell_allerta_nell_attesa(hass: HomeAssistant, freezer) -> None:
    """RPR|744: Δ Temp. finito (memoria accesa, attesa della fine), Velocità 2 del Rimando in viaggio e tasto Velocità 1:
    il comando arriva dopo e la VMC resta a Velocità 2; il Rimando non rimanda la Velocità 1 (prima la rimandava dopo 8
    secondi e cancellava la Velocità 2 che resta)."""
    chiamati = await _prepara_rimando(hass, None)
    hass.states.async_set("input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore",
                          "on")
    hass.states.async_set(SPIA_DELTA, "on")
    hass.states.async_set(GREZZA, _ventola(2))
    hass.states.async_set(MEMORIZZATA, _ventola(2))
    await hass.services.async_call("input_text", "set_value",
                                   {"entity_id": COMANDI, "value": _comandi(v2=_ora() - 3)}, blocking=True)
    await hass.services.async_call("input_text", "set_value",
                                   {"entity_id": SCELTA, "value": f"00001|{_ora()}|scheda"}, blocking=True)
    await _avanza(hass, freezer, 30)
    assert chiamati == []


async def test_b1x4_rimando_altra_velocita_nell_attesa_come_prima(hass: HomeAssistant, freezer) -> None:
    """Controllo: una velocità diversa da quella dell'allerta scelta nell'attesa e cancellata dal comando in viaggio si
    rimanda come prima."""
    chiamati = await _prepara_rimando(hass, None)
    hass.states.async_set("input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore",
                          "on")
    hass.states.async_set(SPIA_DELTA, "on")
    hass.states.async_set(GREZZA, _ventola(2))
    hass.states.async_set(MEMORIZZATA, _ventola(2))
    await hass.services.async_call("input_text", "set_value",
                                   {"entity_id": COMANDI, "value": _comandi(v2=_ora() - 3)}, blocking=True)
    await hass.services.async_call("input_text", "set_value",
                                   {"entity_id": SCELTA, "value": f"00003|{_ora()}|scheda"}, blocking=True)
    await _avanza(hass, freezer, 30)
    assert chiamati[:1] == ["vmc_master_velocita_3"]


# ------------------------------------------------------------------------------------------------ modelli nativi
def _passo(alias: str) -> dict[str, Any]:
    trovati = []

    def visita(nodo: Any) -> None:
        if isinstance(nodo, dict):
            if str(nodo.get("alias", "")).startswith(alias):
                trovati.append(nodo)
            for v in nodo.values():
                visita(v)
        elif isinstance(nodo, list):
            for v in nodo:
                visita(v)

    visita(_automazione()["actions"])
    assert len(trovati) == 1, (alias, len(trovati))
    return trovati[0]


@pytest.mark.parametrize(
    ("tid", "stati", "atteso"),
    [("Rip. Vel. 3 No PdR", "pdr", "Velocità 2"), ("Rip. Vel. 3 No PdR", "pdr_niente", ""),
     ("inquinanti_co2_voc_off", "inquinanti", ""), ("spia_umidita_off", "umidita", "Velocità 3"),
     ("spia_umidita_off", "umidita_niente", "")])
async def test_b1x4_modelli_uguali_nel_motore_nativo(hass: HomeAssistant, tid: str, stati: str, atteso: str) -> None:
    """I modelli nuovi resi da Home Assistant e dal codice tradotto della modalità nativa danno lo stesso risultato.
    10.3.14 (C1-N4): la fine degli Inquinanti non usa più questo passo (la Velocità 1 scelta nell'attesa resta, A28)."""
    adesso = time.time()
    tabella = {"pdr": _stati_pdr(adesso, v2=adesso + 1), "pdr_niente": _stati_pdr(adesso),
               "inquinanti": _stati_inquinanti(adesso, v3=adesso + 1), "umidita": _stati_umidita(adesso, v3=adesso + 1),
               "umidita_niente": _stati_umidita(adesso)}
    for entita, stato in tabella[stati].items():
        hass.states.async_set(entita, stato)
    passo = _passo("Velocità in uso, o in viaggio verso la VMC, al momento della velocità dell'allerta")
    variabili = {"trigger": {"id": tid, "platform": "template"}}
    assert _rendi(hass, passo["variables"]["velocita_tenuta"], variabili).strip() == atteso


@pytest.mark.parametrize(("letture", "atteso"), [({"v2": 1}, "2"), ({}, "-1"), ({"v2": -50}, "-1")])
async def test_b1x4_modello_delta_uguale_nel_motore_nativo(hass: HomeAssistant, letture: dict[str, float],
                                                           atteso: str) -> None:
    adesso = time.time()
    for entita, stato in _stati_delta(adesso, **{k: adesso + v for k, v in letture.items()}).items():
        hass.states.async_set(entita, stato)
    passo = _passo("Velocità 1 scelta dall'utente nell'attesa della fine allerta Δ Temp.")
    variabili = {"vel_fine_delta": "Velocità 1"}
    assert _rendi(hass, passo["variables"]["scelta_prima_della_velocita_1"], variabili).strip() == atteso


def test_b1x4_rimando_condizione_nel_motore_nativo() -> None:
    """La condizione nuova del Rimando della Scelta è nell'automazione vera (anche nella modalità nativa, tradotta da
    qui)."""
    (passo,) = [p for p in _rimando()["actions"] if str(p.get("alias", "")).startswith("Velocità dell'allerta")]
    assert passo["condition"] == "template"
    for pezzo in ("allerta_scelta == 'delta' and codice == '00001'", "allerta_scelta == 'pdr' and codice == '00000'"):
        assert pezzo in passo["value_template"], pezzo
