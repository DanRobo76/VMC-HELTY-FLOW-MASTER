"""10.3.15, giro 1 dopo il controllo completo (Classe A, gruppo «g1-delta»): Δ Temp., velocità scelta durante l'allerta
mandata alla VMC al rientro del sensore invece che a fine allerta (differenza nota D3 di mod-scratch/differenze.md).

Foglio Logiche D6: «A FINE ALLERTA: RIPRISTINO DELLA VELOCITA' IN USO - TIMING 4 SECONDI» e «LA NUOVA VELOCITA' VIENE
MEMORIZZATA ... E IMPOSTATA A FINE ALLERTA ... INTANTO LA VMC TORNA A VELOCITA' 1». Fra il rientro del sensore e il
comando di fine (TIMING 4 s) il Δ Temp. è nell'attesa della fine: la VMC resta alla Velocità 1.

Causa (simulatore, Home Assistant 2026.11.2, codice unito 6483abf): il Rimando della Scelta (package vmc_master.yaml)
riconosce il Δ Temp. «in corso» solo con il sensore oltre soglia; nell'attesa della fine lo prende per finito e:
1. (VMC veloce, 437 casi «durante+ritorno», es. A|DELTA|s5|a2|L0.5|card_u|4|15.6) scelta fatta con il comando d'avvio
   del Δ ancora «in viaggio» (mandato da meno di 8 s), memorizzata dal Δ dopo 4 s con il ritorno alla Velocità 1: il
   Rimando aspetta 8 s dall'ultimo comando del Δ e poi, visto il Δ «finito» e la VMC alla Velocità 1, rimanda la
   scelta (34,0 s + i decimi della scelta) invece di lasciarla al ripristino di fine allerta (38,0 s);
2. (VMC lenta, 414 casi «durante», es. A|DELTA|s3|a2|L3.7|press|0|22.1) scelta dall'App cancellata dal comando del Δ in
   viaggio: il Rimando la segna per il Δ («CODICE|ORA|FONTE|delta») 8 s dopo il comando, e il trigger di memoria del Δ
   la memorizzerebbe 4 s dopo; se nel frattempo il sensore rientra il trigger non scatta più e il Rimando la manda alla
   VMC subito (allerta «finita prima della memoria»). Per il Foglio la scelta è memorizzata 4 s dopo la scelta (prima del
   rientro) e va impostata a fine allerta: il ritardo della memoria è solo del codice (attesa del comando in viaggio).

Correzione (Rimando della Scelta):
1. ``fine_con_la_scelta``: Δ Temp. nell'attesa della fine (sensore rientrato, spia del Δ accesa) con la velocità scelta
   già memorizzata -> niente da rimandare (la manda il ripristino di fine allerta); la gemella del Lim. Δ PdR (allerta
   alla scelta, condizione rientrata, memoria della velocità scelta accesa) uguale. Vale solo per il ramo della velocità
   nuova mandata dopo la scelta (il ritorno alla velocità dell'allerta): senza comandi nuovi il Rimando rilegge la VMC
   come prima (la lettura conferma nel registro il comando della scelta: famiglia XAT);
2. scelta segnata per il Δ Temp. e non ancora memorizzata quando il sensore rientra (attesa della fine): il Rimando la
   memorizza (accende la memoria del Δ di quella velocità e spegne le altre, come il trigger di memoria; con la Velocità
   0 annulla la ripresa della Free sospesa) senza mandarla alla VMC: il ripristino di fine allerta la manda dopo il
   TIMING 4 s.
Il Δ finito del tutto (spia spenta) prima della memoria, o gli Inquinanti in corso (famiglia XIQ: la scelta rimandata
è quella che gli Inquinanti memorizzano): la scelta si rimanda come prima.

Le prove «rilievo» falliscono sul codice unito 6483abf e passano dopo; le prove «regola» passano su tutte e due. Le
prove «automazione_vera» fanno girare il Rimando della Scelta del package in Home Assistant con l'orologio finto; le
condizioni nuove sono rese anche dal motore nativo (``_rendi``: stesso risultato).
"""

from __future__ import annotations

import pytest
from homeassistant.core import HomeAssistant, ServiceCall

from tests.test_v10312_rimando import (
    COMANDI,
    CONFRONTO_PDR,
    DELTA,
    GREZZA,
    INTERFACCIA,
    LETTA,
    MEMORIE,
    MEMORIZZATA,
    NOMI,
    SCELTA,
    SPIA_DELTA,
    _avanza,
    _comandi,
    _imposta,
    _ora,
    _prepara_rimando,
    _rendi,
    _rimando,
    _scelta_cancellata,
    _ventola,
)
from tests.test_v10314_rimando_registro import _cerca

CHIAVI = ["0", "1", "2", "3", "4", "iperventilazione", "notturna", "freecooling"]
INQUINANTI = "input_boolean.vmc_master_spia_co2_o_voc"
FREE = ["input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling",
        "input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating"]


def _memorie_accese(hass: HomeAssistant, allerta: str) -> list[str]:
    return [k for k in CHIAVI if (s := hass.states.get(MEMORIE[allerta].format(k))) is not None and s.state == "on"]


def _servizi_input_boolean(hass: HomeAssistant) -> None:
    """input_boolean.turn_on / turn_off finti (le memorie delle allerte sono stati scritti dalla prova): accendono e
    spengono lo stato, anche con gli entity_id separati da virgole."""
    def servizio(stato: str):
        async def chiama(chiamata: ServiceCall) -> None:
            ids = chiamata.data["entity_id"]
            for e in ([ids] if isinstance(ids, str) else ids):
                for x in str(e).split(","):
                    if x.strip():
                        _imposta(hass, x.strip(), stato)
        return chiama
    hass.services.async_register("input_boolean", "turn_on", servizio("on"))
    hass.services.async_register("input_boolean", "turn_off", servizio("off"))


def _letta(hass: HomeAssistant, codice: int) -> None:
    """La VMC (finta) è alla velocità ``codice`` e Home Assistant l'ha letta."""
    hass.states.async_set(GREZZA, _ventola(codice))
    hass.states.async_set(MEMORIZZATA, _ventola(codice))
    _imposta(hass, LETTA, NOMI[codice])
    _imposta(hass, INTERFACCIA, NOMI[codice])


# ------------------------------------------------------------------ 1. scelta memorizzata dal Δ, rientro del sensore
async def _scelta_memorizzata_poi_rientro(hass: HomeAssistant, freezer, *, spia_alla_fine: str,
                                          inquinanti: str = "off") -> list[str]:
    """A|DELTA|s5|a2|L0.5|card_u|4|15.6 in piccolo: Δ in corso con la memoria della velocità di prima (2), VMC a 1; tasto
    della Velocità 3 1,6 s dopo il comando d'avvio del Δ (ancora «in viaggio» per il Rimando: meno di 8 s); 5 s dopo il
    Δ memorizza il 3 e riporta la VMC a 1 (comando nuovo); 3 s dopo il sensore rientra e la spia del Δ è ``spia_alla_fine``
    (on: attesa della fine; off: Δ già finito). Restituisce i comandi mandati dal Rimando."""
    chiamati = await _prepara_rimando(hass, "delta")
    _servizi_input_boolean(hass)
    _imposta(hass, INQUINANTI, inquinanti)
    _imposta(hass, MEMORIE["delta"].format("2"), "on")
    await hass.services.async_call("input_text", "set_value",
                                   {"entity_id": COMANDI, "value": _comandi(v1=_ora() - 1.6)}, blocking=True)
    _letta(hass, 3)
    await hass.services.async_call("input_text", "set_value",
                                   {"entity_id": SCELTA, "value": f"00003|{_ora()}|scheda"}, blocking=True)
    await _avanza(hass, freezer, 5)
    _imposta(hass, MEMORIE["delta"].format("3"), "on")              # memoria del Δ: Velocità 3
    _imposta(hass, MEMORIE["delta"].format("2"), "off")
    await hass.services.async_call("input_text", "set_value",
                                   {"entity_id": COMANDI, "value": _comandi(v1=_ora())}, blocking=True)
    hass.states.async_set(GREZZA, _ventola(1))                      # la VMC esegue il ritorno alla Velocità 1
    hass.states.async_set(MEMORIZZATA, _ventola(1))
    await _avanza(hass, freezer, 1)
    _letta(hass, 1)
    await _avanza(hass, freezer, 2)
    _imposta(hass, DELTA, "No")                                     # rientro del sensore
    _imposta(hass, SPIA_DELTA, spia_alla_fine)
    await _avanza(hass, freezer, 12)
    return chiamati


async def test_rilievo_automazione_vera_scelta_memorizzata_non_si_rimanda_nell_attesa_della_fine(
        hass: HomeAssistant, freezer) -> None:
    """Nell'attesa della fine del Δ la scelta memorizzata non si manda: la manda il ripristino di fine allerta (prima il
    Rimando mandava la Velocità 3 8 s dopo il ritorno alla Velocità 1, prima della fine)."""
    chiamati = await _scelta_memorizzata_poi_rientro(hass, freezer, spia_alla_fine="on")
    assert chiamati == []
    assert _memorie_accese(hass, "delta") == ["3"]


async def test_regola_automazione_vera_delta_gia_finito_si_rimanda(hass: HomeAssistant, freezer) -> None:
    """Controllo: con il Δ già finito (spia spenta) il Rimando fa come prima (la VMC è alla velocità del comando nuovo:
    la scelta si rimanda)."""
    chiamati = await _scelta_memorizzata_poi_rientro(hass, freezer, spia_alla_fine="off")
    assert chiamati == ["vmc_master_velocita_3"]


async def test_regola_automazione_vera_con_gli_inquinanti_si_rimanda_come_prima(hass: HomeAssistant, freezer) -> None:
    """Controllo (famiglia XIQ, Inquinanti e Δ Temp. insieme): con gli Inquinanti in corso il Rimando fa come prima (la
    scelta rimandata è quella che gli Inquinanti memorizzano: con il ripristino del Δ al suo posto la fine degli
    Inquinanti tornava alla velocità di prima, 8 scenari XIQ da passato a fallito)."""
    chiamati = await _scelta_memorizzata_poi_rientro(hass, freezer, spia_alla_fine="on", inquinanti="on")
    assert chiamati == ["vmc_master_velocita_3"]


async def test_regola_automazione_vera_scelta_nell_attesa_della_fine_si_rilegge(hass: HomeAssistant, freezer) -> None:
    """Controllo (famiglia XAT, es. XAT|93|DELTA|attesa|3|3): scelta della velocità già memorizzata dal Δ fatta
    nell'attesa della fine, con un comando del Δ ancora «in viaggio» e nessun comando nuovo dopo la scelta: il Rimando
    rilegge la VMC come prima (la lettura conferma il comando della scelta nel registro; senza, il ripristino di fine
    allerta aspettava il comando «in viaggio» fino a 10 s in più). Solo il ramo della velocità nuova (ritorno alla
    velocità dell'allerta) si ferma nell'attesa della fine."""
    chiamati = await _prepara_rimando(hass, "delta")
    _servizi_input_boolean(hass)
    letture: list[float] = []

    async def lettura(chiamata: ServiceCall) -> None:
        letture.append(_ora())

    hass.services.async_register("homeassistant", "update_entity", lettura)
    _imposta(hass, MEMORIE["delta"].format("3"), "on")
    _imposta(hass, DELTA, "No")                                     # attesa della fine: sensore rientrato, spia accesa
    _imposta(hass, SPIA_DELTA, "on")
    await hass.services.async_call("input_text", "set_value",
                                   {"entity_id": COMANDI, "value": _comandi(v1=_ora() - 7.8)}, blocking=True)
    _letta(hass, 3)
    await hass.services.async_call("input_text", "set_value",
                                   {"entity_id": SCELTA, "value": f"00003|{_ora()}|scheda"}, blocking=True)
    await _avanza(hass, freezer, 4)
    assert letture != []
    assert chiamati == []


# ------------------------------------------------------------------ 2. scelta segnata per il Δ, rientro prima della memoria
async def _segnata_poi_rientro(hass: HomeAssistant, freezer, *, spia_alla_fine: str, codice: int = 3,
                               free: str = "off", inquinanti: str = "off") -> tuple[list[str], str]:
    """A|DELTA|s3|a2|L3.7|press|0|22.1 in piccolo: scelta ``codice`` cancellata dal comando del Δ in viaggio, segnata per
    il Δ (memoria della velocità di prima: 2); 1 s dopo il sensore rientra, prima che il trigger di memoria del Δ la
    veda; la spia del Δ è ``spia_alla_fine``."""
    chiamati = await _prepara_rimando(hass, "delta")
    _servizi_input_boolean(hass)
    _imposta(hass, MEMORIE["delta"].format("2"), "on")
    for e in FREE:
        _imposta(hass, e, free)
    _imposta(hass, INQUINANTI, inquinanti)
    imposta = 1
    await hass.services.async_call("input_text", "set_value",
                                   {"entity_id": COMANDI, "value": _comandi(**{f"v{imposta}": _ora() - 3})},
                                   blocking=True)
    scelta = f"0000{codice}|{_ora()}|scheda"
    await hass.services.async_call("input_text", "set_value", {"entity_id": SCELTA, "value": scelta}, blocking=True)
    await _avanza(hass, freezer, 6)
    assert hass.states.get(SCELTA).state == f"{scelta}|delta"
    await _avanza(hass, freezer, 1)
    _imposta(hass, DELTA, "No")
    _imposta(hass, SPIA_DELTA, spia_alla_fine)
    await _avanza(hass, freezer, 10)
    return chiamati, scelta


@pytest.mark.parametrize("codice", [0, 3, 6])
async def test_rilievo_automazione_vera_scelta_segnata_si_memorizza_nell_attesa_della_fine(
        hass: HomeAssistant, freezer, codice: int) -> None:
    """La scelta segnata per il Δ e non ancora memorizzata al rientro del sensore si memorizza (memoria del Δ di quella
    velocità, le altre spente) e non va alla VMC: il ripristino di fine allerta la manda (prima il Rimando la mandava
    subito, al rientro)."""
    chiamati, scelta = await _segnata_poi_rientro(hass, freezer, spia_alla_fine="on", codice=codice)
    assert chiamati == []
    assert _memorie_accese(hass, "delta") == [CHIAVI[codice]]
    assert hass.states.get(SCELTA).state == f"{scelta}|memorizzata"
    assert hass.states.get(GREZZA).state == _ventola(1)


async def test_rilievo_automazione_vera_velocita_0_segnata_annulla_la_ripresa_della_free(
        hass: HomeAssistant, freezer) -> None:
    """Velocità 0 segnata e memorizzata nell'attesa della fine con la Free Cool./Heat. sospesa: la ripresa si annulla,
    come con la Velocità 0 memorizzata dal trigger di memoria del Δ (Foglio D6, A29)."""
    chiamati, _ = await _segnata_poi_rientro(hass, freezer, spia_alla_fine="on", codice=0, free="on")
    assert chiamati == []
    assert [hass.states.get(e).state for e in FREE] == ["off", "off"]


async def test_rilievo_automazione_vera_altra_velocita_segnata_non_tocca_la_free(hass: HomeAssistant, freezer) -> None:
    """Una velocità diversa dalla 0 segnata e memorizzata nell'attesa della fine non tocca la ripresa della Free sospesa."""
    chiamati, _ = await _segnata_poi_rientro(hass, freezer, spia_alla_fine="on", codice=3, free="on")
    assert chiamati == []
    assert [hass.states.get(e).state for e in FREE] == ["on", "on"]


async def test_regola_automazione_vera_delta_finito_prima_della_memoria_si_rimanda(hass: HomeAssistant,
                                                                                  freezer) -> None:
    """Controllo: Δ finito del tutto (spia spenta) prima della memoria della scelta segnata: si rimanda come prima."""
    chiamati, scelta = await _segnata_poi_rientro(hass, freezer, spia_alla_fine="off")
    assert chiamati == ["vmc_master_velocita_3"]
    assert hass.states.get(SCELTA).state == f"{scelta}|memorizzata"


async def test_regola_automazione_vera_segnata_con_gli_inquinanti_si_rimanda(hass: HomeAssistant, freezer) -> None:
    """Controllo: scelta segnata per il Δ, rientro prima della memoria, Inquinanti in corso: si rimanda come prima."""
    chiamati, _ = await _segnata_poi_rientro(hass, freezer, spia_alla_fine="on", inquinanti="on")
    assert chiamati == ["vmc_master_velocita_3"]
    assert _memorie_accese(hass, "delta") == ["2"]


async def test_regola_automazione_vera_scelta_segnata_memorizzata_dal_delta_come_prima(hass: HomeAssistant,
                                                                                      freezer) -> None:
    """Controllo: con il sensore ancora oltre soglia il trigger di memoria del Δ memorizza la scelta segnata, come prima."""
    chiamati = await _prepara_rimando(hass, "delta")
    scelta = await _scelta_cancellata(hass, freezer, "delta")
    assert hass.states.get(SCELTA).state == f"{scelta}|delta"
    _imposta(hass, MEMORIE["delta"].format("3"), "on")
    await _avanza(hass, freezer, 3)
    assert hass.states.get(SCELTA).state == f"{scelta}|memorizzata"
    await _avanza(hass, freezer, 20)
    assert chiamati == []


# ------------------------------------------------------------------ 3. modelli (Home Assistant e motore nativo)
def _modello_fine() -> str:
    trovato = _cerca(_rimando()["actions"], lambda d: isinstance(d.get("variables"), dict)
                     and "fine_con_la_scelta" in d["variables"])
    assert trovato is not None
    return str(trovato["variables"]["fine_con_la_scelta"])


def _modello_memoria_nell_attesa() -> str:
    trovato = _cerca(_rimando()["actions"], lambda d: d.get("condition") == "template"
                     and "allerta == 'delta' and not is_state(memoria, 'on')" in str(d.get("value_template", ""))
                     and "vmc_master_delta_temp_verifica_soglia_valore_spia" in str(d.get("value_template", "")))
    assert trovato is not None
    return str(trovato["value_template"])


@pytest.mark.parametrize(("sensore", "spia", "memoria", "inquinanti", "atteso"), [
    ("No", "on", "on", "off", True),       # attesa della fine con la scelta memorizzata
    ("No", "on", "off", "off", False),     # attesa della fine, scelta non memorizzata
    ("No", "off", "on", "off", False),     # Δ finito
    ("Si", "on", "on", "off", False),      # Δ in corso (decide la condizione di prima)
    ("No", "on", "on", "on", False),       # Inquinanti in corso: come prima
])
async def test_rilievo_modello_fine_con_la_scelta_delta(hass: HomeAssistant, sensore: str, spia: str, memoria: str,
                                                       inquinanti: str, atteso: bool) -> None:
    _imposta(hass, INQUINANTI, inquinanti)
    for k in CHIAVI:
        _imposta(hass, MEMORIE["delta"].format(k), "off")
        _imposta(hass, MEMORIE["pdr"].format(k), "off")
    _imposta(hass, DELTA, sensore)
    _imposta(hass, SPIA_DELTA, spia)
    _imposta(hass, MEMORIE["delta"].format("4"), memoria)
    _imposta(hass, CONFRONTO_PDR, "Se ne consiglia l'impiego")
    v = {"chiave": "4", "allerta_scelta": "delta", "allerta_ora": ""}
    assert (_rendi(hass, _modello_fine(), v).strip().lower() == "true") is atteso


@pytest.mark.parametrize(("confronto", "memoria", "allerta_scelta", "atteso"), [
    ("Se ne consiglia l'impiego", "on", "pdr", True),
    ("Se ne consiglia l'impiego", "off", "pdr", False),
    ("Se ne consiglia l'impiego", "on", "", False),
    ("Se ne sconsiglia l'impiego", "on", "pdr", False),
])
async def test_rilievo_modello_fine_con_la_scelta_pdr(hass: HomeAssistant, confronto: str, memoria: str,
                                                     allerta_scelta: str, atteso: bool) -> None:
    _imposta(hass, INQUINANTI, "off")
    for k in CHIAVI:
        _imposta(hass, MEMORIE["delta"].format(k), "off")
        _imposta(hass, MEMORIE["pdr"].format(k), "off")
    _imposta(hass, DELTA, "No")
    _imposta(hass, SPIA_DELTA, "off")
    _imposta(hass, CONFRONTO_PDR, confronto)
    _imposta(hass, MEMORIE["pdr"].format("2"), memoria)
    v = {"chiave": "2", "allerta_scelta": allerta_scelta, "allerta_ora": ""}
    assert (_rendi(hass, _modello_fine(), v).strip().lower() == "true") is atteso


@pytest.mark.parametrize(("allerta", "memoria", "sensore", "spia", "te", "inquinanti", "atteso"), [
    ("delta", "off", "No", "on", "10.0", "off", True),
    ("delta", "off", "Si", "on", "10.0", "off", False),          # Δ in corso: memorizza il suo trigger
    ("delta", "off", "No", "off", "10.0", "off", False),         # Δ finito: si rimanda
    ("delta", "on", "No", "on", "10.0", "off", False),           # già memorizzata
    ("delta", "off", "No", "on", "-20.0", "off", False),         # Congelamento
    ("pdr", "off", "No", "on", "10.0", "off", False),            # Lim. Δ PdR: non qui
    ("delta", "off", "No", "on", "10.0", "on", False),           # Inquinanti in corso: si rimanda come prima
])
async def test_rilievo_modello_memoria_nell_attesa_della_fine(hass: HomeAssistant, allerta: str, memoria: str,
                                                             sensore: str, spia: str, te: str, inquinanti: str,
                                                             atteso: bool) -> None:
    """La condizione del passo nuovo (nel ramo «segno tolto»: la scelta era ancora segnata)."""
    _imposta(hass, INQUINANTI, inquinanti)
    for k in CHIAVI:
        _imposta(hass, MEMORIE["delta"].format(k), "off")
        _imposta(hass, MEMORIE["pdr"].format(k), "off")
    _imposta(hass, MEMORIE[allerta].format("3"), memoria)
    _imposta(hass, DELTA, sensore)
    _imposta(hass, SPIA_DELTA, spia)
    for e in ("sensor.vmc_master_temp_esterna_status", "sensor.vmc_master_temp_esterna_status_senza_offset"):
        _imposta(hass, e, te)
    v = {"allerta": allerta, "memoria": MEMORIE[allerta].format("3")}
    assert (_rendi(hass, _modello_memoria_nell_attesa(), v).strip().lower() == "true") is atteso
