"""10.3.15 giro 5 (punto QP, proposta A, e difetto G2 del controllo completo, Classe P): Velocità 0 scelta durante il
Lim. Δ PdR o nella sua attesa della fine con gli Inquinanti in corso.

Foglio Logiche: F6 «LIVELLO INQUINANTI ... (SE SUPERATO: MANTIENE LA VELOCITA' IN USO - TIMING 12 SECONDI)» (con gli
Inquinanti il Lim. Δ PdR non ferma la VMC, quindi la frase «SE DURANTE L'ALLERTA SI SCEGLIE VELOCITA' 0 NON CAMBIA NULLA
(VMC GIA' FERMA)» non vale), E6 «LA NUOVA VELOCITA' VIENE MEMORIZZATA ... E MANTENUTA ANCHE A FINE ALLERTA», A27 «GLI
INQUINANTI ANCORA PRESENTI, CHE RIAVVIANO A VELOCITA' 1 (TIMING 8 SECONDI) LA VMC FERMATA A VELOCITA' 0», decisione 1
(a fine Inquinanti torna la Velocità 0 scelta). Proposta A di QP (frase nuova per F6): «CON GLI INQUINANTI IN CORSO LA
VELOCITA' 0 SCELTA DURANTE L'ALLERTA O NELL'ATTESA DELLA FINE VALE PER GLI INQUINANTI: LA VMC SI FERMA, GLI INQUINANTI LA
RIAVVIANO A VELOCITA' 1 DOPO 8 SECONDI E A FINE INQUINANTI TORNA LA VELOCITA' 0».

Cause sulla f749c8c (simulatore, Classe P del controllo completo):
- QP2 (attesa della fine) e QP3 (App durante, VMC lenta, Velocità 0 rimandata): il ripristino di fine Lim. Δ PdR con gli
  Inquinanti («Rip. Vel. N No PdR se Spia Inquinanti ON», 12 s) arriva prima del riavvio degli Inquinanti (8 s dalla
  lettura della Velocità 0) e riporta la velocità di prima del Lim. Δ PdR, che poi resta anche a fine Inquinanti;
- G2 (tasto 0 della finestra Telecomando subito dopo l'arrivo degli Inquinanti nel Lim. Δ PdR, comando non ancora letto):
  il Rimando della Scelta contava il Lim. Δ PdR (memoria accesa) come un'allerta che impone la velocità e prendeva il
  riavvio degli Inquinanti per il ripristino di fine allerta: rimandava la Velocità 0 e la VMC si fermava due volte;
- G1 (Lim. Δ PdR partito da Velocità 1, Inquinanti arrivati durante l'allerta): la memoria Inquinanti resta spenta
  (Velocità 1 è anche la velocità degli Inquinanti), il riavvio dopo la Velocità 0 passava dal ramo «nessun ramo
  riconosciuto», che non accende la Partenza e Ritorno a Velocità 0: a fine Inquinanti la VMC restava a Velocità 1.

Dalla correzione: il Rimando non lega al Lim. Δ PdR la Velocità 0 scelta con gli Inquinanti in corso (variabile
``qp_zero_per_gli_inquinanti``); il ripristino di fine Lim. Δ PdR con gli Inquinanti non riporta la velocità di prima se
l'ultima scelta è la Velocità 0, fatta con gli Inquinanti in corso durante l'allerta o nell'attesa della fine e ancora
l'ultimo comando (stessa variabile nei 6 rami gemelli: Velocità 2, 3, 4, Notturna, Iperventilazione, Free Cool./Heat.;
quello della Velocità 1 non manda comandi); il riavvio della VMC ferma con il Lim. Δ PdR della Velocità 1 vale anche
senza memorie Inquinanti di un'altra velocità. Sulla f749c8c falliscono le prove con «qp» o «g1» o «g2» nel nome e
passano quelle con «controllo».
"""

from __future__ import annotations

import time
from typing import Any

import pytest
from homeassistant.core import HomeAssistant

from tests.test_b35_allerte import MEMORIE_CO2, MEMORIE_PDR, PARTENZA, SPIA_CO2, V1_PDR
from tests.test_v10312_rimando import (
    COMANDI as COMANDI_AUTOMAZIONE,
    CONFRONTO_PDR,
    GREZZA,
    INTERRUTTORE_PDR,
    LETTA,
    INTERFACCIA,
    MEMORIZZATA,
    SCELTA,
    _avanza,
    _comandi,
    _imposta,
    _ora,
    _prepara_rimando,
    _rendi,
    _rimando,
    _ventola,
)
from tests.test_v10313_osservazioni import _comuni, _esegui_trigger, _letture

ULTIMI = "input_text.vmc_master_ultimi_comandi_automazione"
SCONSIGLIATO = "Se ne sconsiglia l'impiego"

# ripristini di fine Lim. Δ PdR con gli Inquinanti in corso che mandano un comando: (id del trigger, chiave della
# memoria del Lim. Δ PdR, comando, velocità letta prima del ripristino, campo delle ore dei comandi)
RIPRISTINI = [
    ("Rip. Vel. 2 No PdR se Spia Inquinanti ON", "2", "vmc_master_velocita_2", "v2"),
    ("Rip. Vel. 3 No PdR  se Spia Inquinanti ON", "3", "vmc_master_velocita_3", "v3"),
    ("Rip. Vel. 4 No PdR se Spia Inquinanti ON", "4", "vmc_master_velocita_4", "v4"),
    ("Rip. Notturno No PdR se Spia Inquinanti ON", "notturna", "vmc_master_notturna", "v6"),
    ("Rip. Iperventilazione No PdR se Spia Inquinanti ON", "iperventilazione", "vmc_master_iperventilazione", "v5"),
]
NOMI_LETTI = {"2": "Velocità 2", "3": "Velocità 3", "4": "Velocità 4", "notturna": "Notturna",
              "iperventilazione": "Iperventilazione"}


def _fine_pdr(adesso: float, chiave: str, campo: str, letta: str, scelta: str, **ore: float) -> dict[str, str]:
    """Fine del Lim. Δ PdR (12 s dopo il rientro) con gli Inquinanti in corso e la memoria del Lim. Δ PdR ``chiave``
    accesa adesso (Spia Inquinanti accesa adesso); l'ultimo comando dell'automazione con quella velocità 20 s fa (avvio
    del Lim. Δ PdR con gli Inquinanti); la VMC legge ``letta``; ultima scelta ``scelta`` («codice|ora|fonte»)."""
    comandi = {campo: adesso - 20, **ore}
    return {**_comuni(letta), SPIA_CO2: "on", f"input_boolean.vmc_master_spia_velocita_{chiave}_un_solo_avvio": "on",
            SCELTA: scelta, ULTIMI: _letture(**comandi), CONFRONTO_PDR: "Si può impiegare"}


@pytest.mark.parametrize(("tid", "chiave", "comando", "campo"), RIPRISTINI)
async def test_qp_attesa_della_fine_velocita_0_letta_vale_per_gli_inquinanti(
        hass: HomeAssistant, tid: str, chiave: str, comando: str, campo: str) -> None:
    """QP2: Velocità 0 scelta nell'attesa della fine (dopo l'avvio del Lim. Δ PdR e degli Inquinanti) e letta: nessun
    ripristino, le memorie del Lim. Δ PdR si spengono (gli Inquinanti riavvieranno la VMC a Velocità 1); prima tornava
    la velocità di prima del Lim. Δ PdR."""
    adesso = time.time()
    stati = _fine_pdr(adesso, chiave, campo, "Velocità 0", f"00000|{round(adesso + 2, 1)}|lettura")
    assert await _esegui_trigger(hass, tid, stati) == []
    assert all(hass.states.get(m).state == "off" for m in MEMORIE_PDR)


@pytest.mark.parametrize(("tid", "chiave", "comando", "campo"), RIPRISTINI)
async def test_qp_attesa_della_fine_tasto_0_in_viaggio_vale_per_gli_inquinanti(
        hass: HomeAssistant, tid: str, chiave: str, comando: str, campo: str) -> None:
    """QP2: tasto Velocità 0 della finestra Telecomando premuto nell'attesa della fine e non ancora eseguito da una VMC
    lenta (la VMC legge ancora la velocità di prima): nessun ripristino (prima il ripristino la riportava subito dopo lo
    0)."""
    adesso = time.time()
    stati = _fine_pdr(adesso, chiave, campo, NOMI_LETTI[chiave], f"00000|{round(adesso + 2, 1)}|scheda")
    assert await _esegui_trigger(hass, tid, stati) == []


@pytest.mark.parametrize(("tid", "chiave", "comando", "campo"), RIPRISTINI)
async def test_controllo_velocita_0_scelta_prima_del_pdr_torna_la_memoria(
        hass: HomeAssistant, tid: str, chiave: str, comando: str, campo: str) -> None:
    """Controllo: la Velocità 0 scelta prima dell'avvio del Lim. Δ PdR (memoria accesa dopo) non vale per il ripristino:
    torna la memoria come prima."""
    adesso = time.time()
    stati = _fine_pdr(adesso, chiave, campo, "Velocità 0", f"00000|{round(adesso - 60, 1)}|scheda")
    assert (await _esegui_trigger(hass, tid, stati))[:1] == [comando]


@pytest.mark.parametrize(("tid", "chiave", "comando", "campo"), RIPRISTINI)
async def test_controllo_comando_di_un_altra_velocita_dopo_la_velocita_0(
        hass: HomeAssistant, tid: str, chiave: str, comando: str, campo: str) -> None:
    """Controllo: dopo la Velocità 0 l'automazione ha mandato un'altra velocità (la Velocità 0 non è più l'ultimo
    comando): il ripristino resta come prima."""
    adesso = time.time()
    stati = _fine_pdr(adesso, chiave, campo, "Velocità 0", f"00000|{round(adesso + 2, 1)}|scheda", v1=adesso + 4)
    assert (await _esegui_trigger(hass, tid, stati))[:1] == [comando]


async def test_controllo_altra_velocita_scelta_nell_attesa_resta(hass: HomeAssistant) -> None:
    """Controllo: Velocità 3 scelta nell'attesa della fine del Lim. Δ PdR della Velocità 4 con gli Inquinanti e letta:
    resta la Velocità 3 (nessun comando), come prima."""
    adesso = time.time()
    stati = _fine_pdr(adesso, "4", "v4", "Velocità 3", f"00003|{round(adesso + 2, 1)}|lettura")
    assert await _esegui_trigger(hass, "Rip. Vel. 4 No PdR se Spia Inquinanti ON", stati) == []


def _passi(alias: str) -> list[dict[str, Any]]:
    from tests.test_b35_allerte import _automazione

    trovati: list[dict[str, Any]] = []

    def visita(nodo: Any) -> None:
        if isinstance(nodo, dict):
            if str(nodo.get("alias", "")).startswith(alias):
                trovati.append(nodo)
            for v in nodo.values():
                visita(v)
        elif isinstance(nodo, list):
            for v in nodo:
                visita(v)

    visita(_automazione())
    return trovati


@pytest.mark.parametrize(("scelta", "atteso"), [(2, "True"), (-60, "False")])
async def test_qp_modello_del_ripristino_uguale_nel_motore_nativo(hass: HomeAssistant, scelta: float,
                                                                 atteso: str) -> None:
    """La variabile ``qp_zero_per_gli_inquinanti`` dei 6 ripristini gemelli resa da Home Assistant e dal codice tradotto
    della modalità nativa (Velocità 0 scelta dopo la memoria del Lim. Δ PdR, o prima)."""
    passi = _passi("Velocità 0 scelta con gli Inquinanti in corso durante il Lim. Δ PdR")
    assert len(passi) == 6
    adesso = time.time()
    for passo in passi:
        testo = passo["variables"]["qp_zero_per_gli_inquinanti"]
        chiave = testo.split("spia_velocita_")[-1].split("_un_solo_avvio")[0]
        stati = _fine_pdr(adesso, chiave, "v2", "Velocità 0", f"00000|{round(adesso + scelta, 1)}|scheda")
        for entita, stato in stati.items():
            _imposta(hass, entita, stato)
        assert _rendi(hass, testo, {}).strip() == atteso


# ------------------------------------------------------------------------------------------------ G1
def _vmc_ferma_con_pdr_della_velocita_1(adesso: float) -> dict[str, str]:
    """Lim. Δ PdR partito da Velocità 1 (memoria 1), Inquinanti arrivati durante l'allerta (la VMC era tornata a
    Velocità 1, memoria Inquinanti spenta), poi Velocità 0 scelta: la VMC legge Velocità 0 da 8 s.

    Quattro scelte Q11 (Q11A-2): anche le ultime letture della descrizione (Velocità 1 letta dopo il comando 1 delle
    -20 s, Velocità 0 letta 8 s fa). PRIMA le ultime letture erano vuote, cioè la VMC mai letta. Con Q11A-2 il riavvio
    di una Velocità 0 mai letta dopo il comando 1 si conta dal tasto 0: 8 s più il tempo della VMC."""
    return {**_comuni("Velocità 0"), SPIA_CO2: "on", "input_boolean.vmc_master_spia_velocita_1_un_solo_avvio": "on",
            "sensor.vmc_master_alert_monitoraggio_co2": "Allerta",
            SCELTA: f"00000|{round(adesso - 9, 1)}|scheda", ULTIMI: _letture(v0=adesso - 40, v1=adesso - 20),
            "input_text.vmc_master_ultime_letture_velocita": _letture(v0=adesso - 8, v1=adesso - 19)}


async def test_g1_riavvio_con_il_pdr_della_velocita_1_a_fine_inquinanti_velocita_0(hass: HomeAssistant) -> None:
    """G1: il riavvio degli Inquinanti accende la Partenza e Ritorno a Velocità 0 e spegne la memoria del Lim. Δ PdR
    (a fine Inquinanti torna la Velocità 0 scelta); prima passava dal ramo «nessun ramo riconosciuto» e a fine
    Inquinanti la VMC restava a Velocità 1."""
    stati = _vmc_ferma_con_pdr_della_velocita_1(time.time())
    assert (await _esegui_trigger(hass, "spia_velocita_0_inquinanti_co2_voc", stati))[:1] == ["vmc_master_velocita_1"]
    assert hass.states.get(PARTENZA).state == "on"
    assert hass.states.get(V1_PDR).state == "on"
    assert hass.states.get("input_boolean.vmc_master_spia_velocita_1_un_solo_avvio").state == "off"


async def test_controllo_riavvio_con_memoria_inquinanti_di_un_altra_velocita(hass: HomeAssistant) -> None:
    """Controllo: con la memoria Inquinanti della Velocità 3 accesa (e il Lim. Δ PdR della Velocità 1) il ramo della
    Velocità 1 non cambia: decide il ramo della Velocità 3 come prima (Velocità 3, memoria del Lim. Δ PdR accesa)."""
    stati = {**_vmc_ferma_con_pdr_della_velocita_1(time.time()), MEMORIE_CO2[3]: "on"}
    assert (await _esegui_trigger(hass, "spia_velocita_0_inquinanti_co2_voc", stati))[:1] == ["vmc_master_velocita_3"]
    assert hass.states.get("input_boolean.vmc_master_spia_velocita_1_un_solo_avvio").state == "on"


# ------------------------------------------------------------------------------------------------ G2 (Rimando)
async def test_qp_rimando_variabili_uguali_nel_motore_nativo(hass: HomeAssistant) -> None:
    """Rimando della Scelta: con gli Inquinanti in corso la Velocità 0 non si lega al Lim. Δ PdR (``allerta_scelta``
    vuota, come senza il Lim. Δ PdR); le altre velocità, o la Velocità 0 senza Inquinanti, restano legate al Lim. Δ PdR
    come prima."""
    variabili = _rimando()["variables"]
    _imposta(hass, "input_boolean.vmc_master_spia_velocita_4_un_solo_avvio", "on")
    for spia, codice, zero, allerta in [("on", "00000", "True", ""), ("on", "00003", "False", "pdr"),
                                        ("off", "00000", "False", "pdr")]:
        _imposta(hass, SPIA_CO2, spia)
        reso = _rendi(hass, variabili["qp_zero_per_gli_inquinanti"], {"codice": codice}).strip()
        assert reso == zero
        assert _rendi(hass, variabili["allerta_scelta"],
                      {"codice": codice, "qp_zero_per_gli_inquinanti": reso == "True"}).strip() == allerta


async def test_g2_rimando_velocita_0_non_si_rimanda_dopo_il_riavvio_degli_inquinanti(hass: HomeAssistant,
                                                                                    freezer) -> None:
    """G2 (P|PI|s4|L0.5|card_u|0|42.3): Lim. Δ PdR partito dalla Velocità 4, arrivo degli Inquinanti (comando 4 in
    viaggio), tasto Velocità 0 0,3 s dopo; poco dopo gli Inquinanti riavviano la VMC a Velocità 1. Il Rimando
    non rimanda la Velocità 0 (prima la rimandava 8 s dopo il riavvio e la VMC si fermava di nuovo)."""
    chiamati = await _prepara_rimando(hass, None)
    for entita, stato in {CONFRONTO_PDR: SCONSIGLIATO, INTERRUTTORE_PDR: "on", SPIA_CO2: "on",
                          "input_boolean.vmc_master_spia_velocita_4_un_solo_avvio": "on",
                          LETTA: "Velocità 0", INTERFACCIA: "Velocità 0"}.items():
        _imposta(hass, entita, stato)
    hass.states.async_set(GREZZA, _ventola(0))
    hass.states.async_set(MEMORIZZATA, _ventola(0))
    arrivo = _ora() - 0.3
    await hass.services.async_call("input_text", "set_value",
                                   {"entity_id": COMANDI_AUTOMAZIONE, "value": _comandi(v4=arrivo)}, blocking=True)
    await hass.services.async_call("input_text", "set_value",
                                   {"entity_id": SCELTA, "value": f"00000|{_ora()}|scheda"}, blocking=True)
    await _avanza(hass, freezer, 7)
    # riavvio degli Inquinanti mentre il Rimando aspetta ancora il comando in viaggio (memoria del Lim. Δ PdR spenta,
    # VMC a Velocità 1)
    _imposta(hass, "input_boolean.vmc_master_spia_velocita_4_un_solo_avvio", "off")
    await hass.services.async_call("input_text", "set_value",
                                   {"entity_id": COMANDI_AUTOMAZIONE, "value": _comandi(v4=arrivo, v1=_ora())},
                                   blocking=True)
    hass.states.async_set(GREZZA, _ventola(1))
    hass.states.async_set(MEMORIZZATA, _ventola(1))
    _imposta(hass, LETTA, "Velocità 1")
    await _avanza(hass, freezer, 30)
    assert "vmc_master_velocita_0" not in chiamati
