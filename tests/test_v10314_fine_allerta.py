"""10.3.14 (audit della 10.3.13 pubblicata, rilievi C1-N3, C1-N1 e C1-N4): fine delle allerte con un'attesa e velocità
dell'allerta scelta nell'attesa della fine. Prove con i passi veri dell'Automazione VMC Master eseguiti da Home Assistant
(comandi di velocità finti), come in test_v10313_osservazioni.

- C1-N3 (Foglio D6 «SCEGLIERE VELOCITA' 1 NON CAMBIA LA MEMORIA», F6 «SE DURANTE L'ALLERTA SI SCEGLIE VELOCITA' 0 NON
  CAMBIA NULLA», D6/F6 «SE L'ALLERTA FINISCE PRIMA CHE SIA MEMORIZZATA, RESTA LA VELOCITA' SCELTA», A27 N.B.): la
  velocità dell'allerta scelta nell'attesa della fine (Velocità 1 del Δ Temp., Velocità 0 del Lim. Δ PdR, velocità di
  avvio dell'Umidità partita da Velocità 0) non cambia nulla anche quando la velocità scelta prima non è ancora stata
  letta: tasto della finestra Telecomando ancora in viaggio verso la VMC (nel Registro Comandi e Scelte), velocità letta
  solo dopo la scelta dell'allerta, oppure letta e riportata alla velocità dell'allerta da un comando dell'allerta in
  viaggio prima di essere memorizzata. Nella 10.3.13 la velocità scelta prima si cercava solo tra le letture fatte prima
  della scelta: a fine allerta tornava la velocità di prima dell'allerta.
- C1-N1 (Foglio A21 «LA STESSA VELOCITA' DI AVVIO NON CAMBIA NULLA»): Umidità partita da Velocità 0 con una velocità
  scelta durante l'Umidità e già memorizzata (la memoria spegne la Spia Velocità 0): la velocità di avvio scelta
  nell'attesa della fine non diventa la memoria e a fine Umidità torna la velocità scelta prima. Nella 10.3.13 il ramo
  valeva solo con la Spia Velocità 0 accesa e la velocità di avvio veniva memorizzata dopo 4 secondi.
- C1-N4 (Foglio A28 N.B. «UNA VELOCITA' SCELTA DURANTE L'ATTESA DELLA RIPRESA (8 SECONDI) RESTA E LA RIPRESA NON
  AVVIENE», decisione del proprietario: si segue il Foglio alla lettera): Inquinanti partiti da Velocità 0, la Velocità 1
  scelta nell'attesa della ripresa resta (anche se è la velocità dell'allerta). Nella 10.3.13 la ripresa portava la VMC a
  Velocità 0 o rimandava la velocità scelta prima.
Tutte le prove di questo file falliscono su 1db8d7d (10.3.13) salvo i controlli (``come_prima``).
"""

from __future__ import annotations

import time

import pytest
from homeassistant.core import HomeAssistant

from tests.test_b35_allerte import LETTURA, MEMORIE_DELTA, SPIA_U0, SPIA_UMIDITA
from tests.test_b36_allerte import _stato
from tests.test_v10312_rimando import SCELTA
from tests.test_v10313_osservazioni import (
    ALLERTA_UMIDITA,
    _comuni,
    _esegui_trigger,
    _letture,
    _stati_delta,
    _stati_inquinanti,
    _stati_pdr,
    _stati_umidita,
)

IN_VIAGGIO = "input_text.vmc_master_comandi_in_viaggio"
LETTURE = "input_text.vmc_master_ultime_letture_velocita"
MANTENUTA = "input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0"
U4 = "input_boolean.vmc_master_spia_umidita_velocita_4"
U2 = "input_boolean.vmc_master_spia_umidita_velocita_2"


def _viaggio(*voci: tuple[int, float]) -> str:
    """Registro dei comandi e tasti in viaggio: latenza ignota, poi «velocità@ora» nell'ordine di invio."""
    return "".join(f"|{v}@{round(t, 1)}" for v, t in voci)


# ------------------------------------------------------------------------------------------------ C1-N3 Δ Temp.
async def test_c1n3_delta_tasto_in_viaggio_resta(hass: HomeAssistant) -> None:
    """XAT|35: tasto Velocità 2 e tasto Velocità 1 nell'attesa della fine, tutti e due ancora in viaggio verso la VMC
    lenta: la memoria del Δ Temp. diventa la Velocità 2 e il ripristino la manda (10.3.13: Iperventilazione, la velocità
    di prima dell'allerta)."""
    adesso = time.time()
    stati = {**_stati_delta(adesso), SCELTA: f"00001|{adesso + 12}|scheda",
             IN_VIAGGIO: _viaggio((2, adesso + 10), (1, adesso + 12))}
    comandi = await _esegui_trigger(hass, "delta_temp_OFF", stati)
    assert comandi[:1] == ["vmc_master_velocita_2"]
    assert all(_stato(hass, m) == "off" for m in MEMORIE_DELTA)


async def test_c1n3_delta_velocita_letta_dopo_la_scelta_resta(hass: HomeAssistant) -> None:
    """XAT|57: la Notturna (tasto premuto prima) è letta solo dopo il tasto Velocità 1, prima che la VMC esegua la
    Velocità 1: resta la Notturna (10.3.13: Iperventilazione)."""
    adesso = time.time()
    stati = {**_stati_delta(adesso), SCELTA: f"00001|{adesso + 12}|scheda",
             LETTURE: _letture(v6=adesso + 13, v1=adesso + 14)}
    comandi = await _esegui_trigger(hass, "delta_temp_OFF", stati)
    assert comandi[:1] == ["vmc_master_notturna"]


async def test_c1n3_delta_velocita_letta_e_riportata_a_1_resta(hass: HomeAssistant) -> None:
    """XAT|376: Velocità 2 dall'App letta durante l'allerta e riportata a Velocità 1 dal comando del Δ Temp. in viaggio
    prima di essere memorizzata, poi tasto Velocità 1 nell'attesa: resta la Velocità 2 (10.3.13: Iperventilazione)."""
    adesso = time.time()
    stati = {**_stati_delta(adesso), SCELTA: f"00001|{adesso + 12}|scheda",
             LETTURE: _letture(v2=adesso + 5, v1=adesso + 6)}
    comandi = await _esegui_trigger(hass, "delta_temp_OFF", stati)
    assert comandi[:1] == ["vmc_master_velocita_2"]


async def test_c1n3_delta_tasto_di_prima_dell_allerta_come_prima(hass: HomeAssistant) -> None:
    """Controllo: un tasto mandato prima della memoria del Δ Temp. (di prima dell'allerta) non è una scelta fatta
    durante l'allerta: torna la memoria."""
    adesso = time.time()
    stati = {**_stati_delta(adesso), SCELTA: f"00001|{adesso + 12}|scheda",
             IN_VIAGGIO: _viaggio((2, adesso - 10), (1, adesso + 12))}
    comandi = await _esegui_trigger(hass, "delta_temp_OFF", stati)
    assert comandi[:1] == ["vmc_master_iperventilazione"]


# ------------------------------------------------------------------------------------------------ C1-N3 Lim. Δ PdR
async def test_c1n3_pdr_tasto_in_viaggio_resta(hass: HomeAssistant) -> None:
    """XAT|150: tasto Notturna e tasto Velocità 0 nell'attesa della fine del Lim. Δ PdR, ancora in viaggio: la VMC
    torna alla Notturna e il ripristino la tiene (10.3.13: Velocità 3, la memoria)."""
    adesso = time.time()
    stati = {**_stati_pdr(adesso), SCELTA: f"00000|{adesso + 12}|scheda",
             IN_VIAGGIO: _viaggio((6, adesso + 10), (0, adesso + 12))}
    comandi = await _esegui_trigger(hass, "Rip. Vel. 3 No PdR", stati)
    assert comandi[:1] == ["vmc_master_notturna"]


# ------------------------------------------------------------------------------------------------ C1-N3 Umidità
async def test_c1n3_umidita_tasto_in_viaggio_resta(hass: HomeAssistant) -> None:
    """Umidità partita da Velocità 0: tasto Velocità 3 e tasto della velocità di avvio nell'attesa della fine, ancora in
    viaggio: resta la Velocità 3 (10.3.13: Velocità 0, il ritorno dell'Umidità)."""
    adesso = time.time()
    stati = {**_stati_umidita(adesso), SCELTA: f"00002|{adesso + 12}|scheda",
             IN_VIAGGIO: _viaggio((3, adesso + 10), (2, adesso + 12))}
    comandi = await _esegui_trigger(hass, "spia_umidita_off", stati)
    assert comandi[:1] == ["vmc_master_velocita_3"]


# ------------------------------------------------------------------------------------------------ C1-N1 Umidità
def _umidita_memorizzata(hass: HomeAssistant, adesso: float, allerta: str = "Nessuna Allerta",
                         da_zero: bool = True) -> dict[str, str]:
    """Umidità iniziata 100 s fa ([Set Velocità Umidità di Avvio] su Velocità 2); ``da_zero``: partita da Velocità 0
    (Spia Velocità 0 accesa all'inizio e spenta 60 s fa dalla memoria della Velocità 4 scelta durante l'Umidità, Velocità
    0 mai mantenuta), altrimenti partita a Velocità 4 (memoria della velocità in uso all'inizio). VMC a Velocità 2 per il
    tasto della velocità di avvio premuto nell'attesa della fine (12 s dopo la fine), letta da 5 s come quando scatta la
    memoria dell'Umidità (10.3.15: l'evento in coda vale solo con la lettura ferma da almeno il TIMING della memoria)."""
    stati = {**_comuni("Velocità 2"), "input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita": "on",
             "input_select.vmc_master_speed_umidita": "Velocità 2", ALLERTA_UMIDITA: allerta,
             SCELTA: f"00002|{adesso + 12}|scheda", LETTURE: _letture(v0=adesso - 200, v4=adesso - 64, v2=adesso + 13)}
    for entita in (SPIA_UMIDITA, SPIA_U0, MANTENUTA, U4, U2, LETTURA):
        stati.pop(entita, None)
    hass.states.async_set(LETTURA, "Velocità 2", timestamp=adesso - 5)
    hass.states.async_set(MANTENUTA, "off", timestamp=adesso - 1000)
    hass.states.async_set(SPIA_UMIDITA, "on", timestamp=adesso - 100)
    hass.states.async_set(SPIA_U0, "off", timestamp=(adesso - 60) if da_zero else (adesso - 1000))
    hass.states.async_set(U4, "on", timestamp=(adesso - 60) if da_zero else (adesso - 100))
    hass.states.async_set(U2, "off", timestamp=adesso - 1000)
    return stati


async def test_c1n1_umidita_avvio_nell_attesa_resta_la_memoria(hass: HomeAssistant) -> None:
    """XAT|23 (Umidità «mem»): Velocità 4 memorizzata durante l'Umidità partita da Velocità 0, poi la velocità di avvio
    nell'attesa della fine: la VMC torna alla Velocità 4, che resta (10.3.13: restava la velocità di avvio)."""
    adesso = time.time()
    stati = _umidita_memorizzata(hass, adesso)
    comandi = await _esegui_trigger(hass, "spia_umidita_off", stati)
    assert comandi[:1] == ["vmc_master_velocita_4"]


async def test_c1n1_umidita_avvio_nell_attesa_non_cambia_la_memoria(hass: HomeAssistant) -> None:
    """La velocità di avvio letta per 4 secondi nell'attesa della fine (umidità già rientrata) non diventa la memoria
    dell'Umidità partita da Velocità 0: resta la memoria della Velocità 4, nessun comando (10.3.13: memoria Velocità 2)."""
    adesso = time.time()
    stati = _umidita_memorizzata(hass, adesso)
    comandi = await _esegui_trigger(hass, "umidita_velocita_2", stati)
    assert comandi == []
    assert (_stato(hass, U4), _stato(hass, U2), _stato(hass, SPIA_U0)) == ("on", "off", "off")


# giro «tre scelte» T1 (f2, gruppo D di g1-umid): con l'Umidità partita da Velocità 0 e la Velocità 4 memorizzata la
# velocità di avvio scelta durante l'Umidità non cambia nulla, resta la memoria della Velocità 4 (Foglio Logiche A21
# «LA STESSA VELOCITA' DI AVVIO NON CAMBIA NULLA, ANCHE SUBITO DOPO UN'ALTRA SCELTA: QUELLA VIENE MEMORIZZATA LO STESSO;
# ANCHE DOPO CHE UN'ALTRA VELOCITA' E' STATA MEMORIZZATA: A FINE UMIDITA' RESTA LA VELOCITA' MEMORIZZATA», QC3 A);
# prima la memoria della velocità di avvio scattava perché le memorie create dalla prova (spente, lette mai) facevano
# «Umidità partita in moto»
@pytest.mark.parametrize(("allerta", "da_zero", "atteso"), [("Allerta", True, ("off", "on")),
                                                             ("Nessuna Allerta", False, ("on", "off"))],
                         ids=["durante_l_umidita", "umidita_partita_a_velocita_4"])
async def test_c1n1_umidita_avvio_memorizzato_come_prima(hass: HomeAssistant, allerta: str, da_zero: bool,
                                                         atteso: tuple[str, str]) -> None:
    """Controlli: la velocità di avvio scelta con l'Umidità partita con la VMC già in moto diventa la memoria come
    prima (A21: nuova velocità memorizzata dopo 4 secondi); con l'Umidità partita da Velocità 0 e un'altra velocità
    memorizzata, anche durante l'Umidità (umidità ancora fuori soglia), non cambia nulla (A21, QC3 A)."""
    adesso = time.time()
    stati = _umidita_memorizzata(hass, adesso, allerta, da_zero)
    await _esegui_trigger(hass, "umidita_velocita_2", stati)
    assert (_stato(hass, U2), _stato(hass, U4)) == atteso


async def test_c1n1_umidita_partita_a_velocita_4_avvio_nell_attesa_come_prima(hass: HomeAssistant) -> None:
    """Controllo: Umidità partita con la VMC a Velocità 4 (memoria della velocità in uso), velocità di avvio scelta
    nell'attesa: è una velocità scelta come le altre, nessun ritorno alla Velocità 4."""
    adesso = time.time()
    stati = _umidita_memorizzata(hass, adesso, da_zero=False)
    comandi = await _esegui_trigger(hass, "spia_umidita_off", stati)
    assert "vmc_master_velocita_4" not in comandi


# ------------------------------------------------------------------------------------------------ C1-N4 Inquinanti
async def test_c1n4_inquinanti_velocita_1_nell_attesa_resta(hass: HomeAssistant) -> None:
    """XAT|34: Inquinanti partiti da Velocità 0, tasto Velocità 1 nell'attesa della ripresa (8 s): la Velocità 1 resta e
    la ripresa non avviene (10.3.13: Velocità 0)."""
    adesso = time.time()
    stati = {**_stati_inquinanti(adesso), SCELTA: f"00001|{adesso + 12}|scheda"}
    comandi = await _esegui_trigger(hass, "inquinanti_co2_voc_off", stati)
    assert comandi == []


async def test_c1n4_inquinanti_altra_velocita_poi_1_nell_attesa_resta_la_1(hass: HomeAssistant) -> None:
    """XAT|82: Iperventilazione scelta durante l'allerta e non memorizzata, poi Velocità 1 nell'attesa: resta la Velocità
    1, l'ultima scelta (10.3.13: tornava l'Iperventilazione)."""
    adesso = time.time()
    stati = {**_stati_inquinanti(adesso, v5=adesso + 5), SCELTA: f"00001|{adesso + 12}|scheda"}
    comandi = await _esegui_trigger(hass, "inquinanti_co2_voc_off", stati)
    assert comandi == []


async def test_c1n4_inquinanti_velocita_1_prima_dell_attesa_come_prima(hass: HomeAssistant) -> None:
    """Controllo: tasto Velocità 1 premuto durante l'allerta (prima della fine, VMC già a Velocità 1): non è una scelta
    nell'attesa della ripresa, la ripresa porta la VMC a Velocità 0 come prima."""
    adesso = time.time()
    stati = {**_stati_inquinanti(adesso), SCELTA: f"00001|{adesso - 5}|scheda"}
    comandi = await _esegui_trigger(hass, "inquinanti_co2_voc_off", stati)
    assert comandi[:1] == ["vmc_master_velocita_0"]


# ------------------------------------------------------------------------------------------------ C1-N8 Calendario
def _fascia_e_allerta(hass: HomeAssistant, freezer, ramo: str, inizio: tuple[int, int]) -> None:
    """Domenica alle 11:00, 1° Fascia 08:00-10:00 e 2° Fascia 18:00-20:00 (Calendario acceso), VMC a Velocità 0
    dell'allerta e memoria della Velocità 2: l'allerta ``ramo`` è iniziata all'ora ``inizio`` di oggi. La Spia della
    1° Fascia è spenta: la Fascia non parte durante l'allerta."""
    from tests.test_b36_calendario import ALLERTE, _allerta_in_corso, _domenica

    adesso = _domenica(hass, freezer, (11, 0))
    _allerta_in_corso(hass, ramo, adesso)
    spia, _ = ALLERTE[ramo]
    hass.states.async_set(spia, "off")
    hass.states.async_set(spia, "on", timestamp=adesso - ((11 - inizio[0]) * 60 - inizio[1]) * 60)
    hass.states.async_set("input_boolean.vmc_master_spia_calendario_comando_non_eseguito", "off")


def _fine_allerta_c1n8(hass: HomeAssistant, ramo: str) -> tuple[bool, dict[str, list]]:
    """Esegue il ramo di fine allerta con il piccolo esecutore di test_b35_calendario fino al blocco «Calendario in
    transizione» compreso; le Spie delle Fasce da accendere (bersaglio a modello) sono rese prima."""
    from tests.test_b35_calendario import _esegui as _esegui_passi
    from tests.test_b35_calendario import _nuovo_esito, _render
    from tests.test_b36_calendario import _fino_alla_transizione

    passi = _fino_alla_transizione(ramo)
    if "fasce_dentro_l_allerta" in passi[0].get("variables", {}):  # 10.3.14 (su 1db8d7d c'è solo il blocco)
        fasce, accendi = passi[0], passi[1]
        valore = _render(hass, fasce["variables"]["fasce_dentro_l_allerta"], {})
        bersaglio = {"entity_id": valore.split(",") if valore else []}
        passi = [fasce, {**accendi, "then": [{**accendi["then"][0], "target": bersaglio}]}, *passi[2:]]
    esito = _nuovo_esito()
    continua = _esegui_passi(hass, passi, {}, esito)
    return continua, esito


@pytest.mark.parametrize("ramo", ["Congelamento OFF", "delta_temp_OFF"])
async def test_c1n8_fascia_iniziata_e_finita_durante_l_allerta_velocita_0(hass: HomeAssistant, freezer,
                                                                          ramo: str) -> None:
    """Prova CE/DE: allerta dalle 07:30 alle 11:00, 1° Fascia 08:00-10:00 tutta dentro l'allerta. A fine allerta decide
    il Calendario (C6/D6: «VELOCITA' 0 SE LA FASCIA E' FINITA»): nessuna ripresa della Velocità 2, la Spia della Fascia
    si accende e la fine della Fascia (trigger «1° Domenica Off», che aspetta la fine di Congelamento e Δ Temp.) porta la
    VMC a Velocità 0 (10.3.13: ripristino della Velocità 2)."""
    from tests.test_b36_calendario import ALLERTE, _render, _trigger

    _fascia_e_allerta(hass, freezer, ramo, (7, 30))
    continua, esito = _fine_allerta_c1n8(hass, ramo)
    assert not continua and esito["comandi"] == []
    assert _stato(hass, "input_boolean.vmc_master_spia_calendario_domenica_1") == "on"
    assert _stato(hass, "input_boolean.vmc_master_spia_calendario_domenica_2") == "off"
    assert all(_stato(hass, e) == "off" for e in ALLERTE[ramo])
    assert _render(hass, _trigger("1° Domenica Off")["value_template"]) == "True"


@pytest.mark.parametrize("inizio", [(10, 30), (8, 30)], ids=["fascia_prima_dell_allerta", "fascia_gia_iniziata"])
async def test_c1n8_fascia_non_tutta_dentro_l_allerta_come_prima(hass: HomeAssistant, freezer,
                                                                 inizio: tuple[int, int]) -> None:
    """Controlli: Congelamento iniziato alle 10:30 (la 1° Fascia era già finita) o alle 08:30 (Fascia già iniziata
    prima dell'allerta: non è una Fascia iniziata durante l'allerta): nessuna Spia della Fascia accesa e la ripresa
    continua come prima."""
    _fascia_e_allerta(hass, freezer, "Congelamento OFF", inizio)
    continua, esito = _fine_allerta_c1n8(hass, "Congelamento OFF")
    assert continua and esito["comandi"] == []
    assert _stato(hass, "input_boolean.vmc_master_spia_calendario_domenica_1") == "off"
