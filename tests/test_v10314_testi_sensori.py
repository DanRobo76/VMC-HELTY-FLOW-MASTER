"""10.3.14: correzioni dell'audit 1:1 della 10.3.13 pubblicata (F4): sensori del clima, Pulisci, finestre
dell'IP, testi del Black-Out e del Calendario.

- N-C4-1 (basso): Punto di Rugiada Int./Ext. e Indice di Benessere mostravano «[Non Disponibile]», valore che il
  Pannello non conosce. Ora, come l'Umidità Assoluta: «Non disponibile» se l'Umidità o la Temperatura sono «Non
  disponibile» (Nota «Entità Scelte non Disponibili»), altrimenti «[Non Calcolabile]» (UR + Offset ≤ 0 %, voci 6 e
  18). Package (vmc_master.yaml), motore tradotto e copia scritta a mano (nativa/modelli/clima.py); l'Indice di
  Benessere ricopia il Punto di Rugiada Int.; la Verifica Lim. Δ PdR (logica) resta come con UR = 0 dalla sonda.
  Stessa classe: Livello CO₂, Livello VOC, Congelamento e Δ Temp. con il dato mancante mostrano «Non disponibile»
  (nessuna logica legge quel valore); la Verifica Lim. Δ PdR anche, insieme a chi la legge (Superamento Lim. Δ PdR,
  che ricopia il valore, e Msg 24 della scheda nativa, che compare come prima): le allerte non cambiano.
- N-C4-2 (nota, gemella di B4-N1): il riquadro di conferma di «Pulisci cronologia Entità» usava gli ID di fabbrica
  (interruttore della conferma, pulsante, Nome): ora la scheda servita usa gli entity_id di adesso.
- C5-N1 (nota): nelle finestre «VMC già sul Wi-Fi», «IP fisso» (senza MAC) e «Cambia IP» una VMC che risponde «VMNM»
  ancora senza il nome (appena accesa) era detta «non è una VMC (per esempio il router)»: ora errore dedicato.
- C2-N1 (nota): due nomi del package (uno copiato nel motore) dicevano che la ripartenza / riaccensione della VMC dopo
  un Black-Out «arriva da una lettura fallita» accanto alla lettura «passata a Velocità 1».
- C2-N2 (nota): la Ripartenza della VMC guarda solo l'ultimo tasto della finestra Telecomando; descrizione, voce 17 e
  Nota VMC di nuovo ON-Line ora lo dicono.
- C2-N4 (nota): «Telecomando» da solo nei nomi e nelle descrizioni del package: ora «finestra Telecomando» o
  «telecomando della VMC».

Su 1db8d7d (10.3.13) falliscono tutti i test salvo i controlli segnati «controllo».
"""

from __future__ import annotations

import asyncio
import json
import re
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

import pytest
import yaml
from homeassistant import config_entries
from homeassistant.core import HomeAssistant
from homeassistant.data_entry_flow import FlowResultType
from homeassistant.helpers import entity_registry as er
from homeassistant.helpers.template import Template
from pytest_homeassistant_custom_component.common import MockConfigEntry

import custom_components.vmc_master as integrazione
from custom_components.vmc_master import config_flow as cf
from custom_components.vmc_master import passaggio
from custom_components.vmc_master.const import CONF_HOST, CONF_NOME, CONF_TITOLO, DOMAIN
from tests.nativa.passaggio.banco import aggiungi_e_avvia, logiche_spente, senza_rete, voce

RADICE = Path(__file__).resolve().parent.parent
CC = RADICE / "custom_components" / "vmc_master"
PKG = CC / "package"
MOTORE = CC / "nativa" / "motore" / "generato_fase4" / "motore.py"
SCHEDA_NATIVA = CC / "nativa" / "scheda_nativa.txt"


class _Carica(yaml.SafeLoader):
    """YAML del package: i tag («!secret», «!include»…) non servono qui."""


_Carica.add_multi_constructor("!", lambda carica, tag, nodo: None)


def _yaml(percorso: Path) -> object:
    return yaml.load(percorso.read_text(encoding="utf-8"), Loader=_Carica)  # noqa: S506 - SafeLoader


def _norm(testo: str) -> str:
    return " ".join(testo.split())


# ============================================================================ N-C4-1: sensori del clima
P = "sensor.vmc_zeta_"
SEL = {"temperatura_interna": "21.5", "umidita_interna": "55.0", "temperatura_esterna": "4.0",
       "umidita_esterna": "80.0"}
SONDE = {"temp_interna": "20.5", "umidita_interna": "52.0", "temp_esterna": "3.5"}


@pytest.fixture
def rete_finta(hass, tmp_path):
    hass.config.config_dir = str(tmp_path)
    with senza_rete(), logiche_spente():
        yield


async def _clima(hass: HomeAssistant, sel: dict, offset: dict, sonde: dict) -> dict[str, str]:
    """VMC nativa vera «zeta» con le entità scelte, gli Offset e le sonde della VMC dati; rende gli stati del clima."""
    z = voce("zeta", 0)
    await aggiungi_e_avvia(hass, [z])
    try:
        hass.states.async_set(f"{P}sensori_memorizzata", "F4,presente")
        await hass.async_block_till_done()
        offset = {"temp_interna": 0, "temp_esterna": 0, "umidita_interna": 0, "umidita_esterna": 0, **offset}
        for k, v in offset.items():
            await hass.services.async_call("number", "set_value",
                                           {"entity_id": f"number.vmc_zeta_offset_{k}", "value": v}, blocking=True)
        for k, v in sonde.items():
            hass.states.async_set(f"{P}{k}_status_senza_offset", v)
        await hass.async_block_till_done()
        for k, v in sel.items():
            hass.states.async_set(f"{P}{k}_selezionata", v)
        await hass.async_block_till_done()
        return {k: hass.states.get(P + k).state.strip() for k in (
            "temp_interna_status", "umidita_interna_status", "temp_esterna_status", "umidita_esterna_status",
            "umidita_assoluta_interna", "umidita_assoluta_esterna", "punto_di_rugiada_interno",
            "punto_di_rugiada_esterno", "calcolo_confort_interno", "punto_di_rugiada_interno_esterno_non_calcolabile",
            "punto_di_rugiada_verifica_confronto")}
    finally:
        await hass.config_entries.async_unload(z.entry_id)


@pytest.mark.usefixtures("rete_finta")
@pytest.mark.parametrize("expected_lingering_timers", [True])
async def test_rugiada_e_benessere_con_umidita_interna_a_zero(hass: HomeAssistant) -> None:
    """UR Int. 12 % con Offset −12 % (= 0 %): «[Non Calcolabile]» come l'Umidità; la verifica del Lim. Δ PdR come con
    UR = 0 % dalla sonda della VMC (nessun cambio delle logiche)."""
    st = await _clima(hass, {**SEL, "umidita_interna": "12.0"}, {"umidita_interna": -12}, SONDE)
    assert st["umidita_interna_status"] == "[Non Calcolabile]"
    assert st["punto_di_rugiada_interno"] == "[Non Calcolabile]"
    assert st["calcolo_confort_interno"] == "[Non Calcolabile]"
    assert st["punto_di_rugiada_interno_esterno_non_calcolabile"] == "[Non Calcolabile]"
    assert st["punto_di_rugiada_verifica_confronto"] == "[Non Calcolabile]"


@pytest.mark.usefixtures("rete_finta")
@pytest.mark.parametrize("expected_lingering_timers", [True])
async def test_controllo_umidita_zero_dalla_sonda(hass: HomeAssistant) -> None:
    """Controllo (passa anche su 1db8d7d): la sonda della VMC a 0 % (entità scelta non disponibile) dà gli stessi stati
    del test qui sopra, anche nella verifica del Lim. Δ PdR."""
    st = await _clima(hass, {**SEL, "umidita_interna": "unavailable"}, {}, {**SONDE, "umidita_interna": "0"})
    for k in ("punto_di_rugiada_interno", "calcolo_confort_interno",
              "punto_di_rugiada_interno_esterno_non_calcolabile", "punto_di_rugiada_verifica_confronto"):
        assert st[k] == "[Non Calcolabile]", k


@pytest.mark.usefixtures("rete_finta")
@pytest.mark.parametrize("expected_lingering_timers", [True])
async def test_rugiada_esterna_con_umidita_sotto_zero(hass: HomeAssistant) -> None:
    st = await _clima(hass, {**SEL, "umidita_esterna": "3.0"}, {"umidita_esterna": -8}, SONDE)
    assert st["umidita_esterna_status"] == "[Non Calcolabile]"
    assert st["punto_di_rugiada_esterno"] == "[Non Calcolabile]"


@pytest.mark.usefixtures("rete_finta")
@pytest.mark.parametrize("expected_lingering_timers", [True])
async def test_rugiada_esterna_con_umidita_non_disponibile(hass: HomeAssistant) -> None:
    """Umidità Ext. senza sonda nella VMC: «Non disponibile», come l'Umidità Assoluta Ext."""
    st = await _clima(hass, {**SEL, "umidita_esterna": "unknown"}, {}, SONDE)
    assert st["umidita_esterna_status"] == st["umidita_assoluta_esterna"] == "Non disponibile"
    assert st["punto_di_rugiada_esterno"] == "Non disponibile"
    assert st["punto_di_rugiada_interno_esterno_non_calcolabile"] == "Non disponibile"


@pytest.mark.usefixtures("rete_finta")
@pytest.mark.parametrize("expected_lingering_timers", [True])
async def test_rugiada_e_benessere_con_temperatura_interna_assente(hass: HomeAssistant) -> None:
    """Temperatura Int. scelta e sonda della VMC non disponibili: «Non disponibile» come l'Umidità Assoluta Int."""
    st = await _clima(hass, {**SEL, "temperatura_interna": "unavailable"}, {},
                      {**SONDE, "temp_interna": "unavailable"})
    assert st["temp_interna_status"] == st["umidita_assoluta_interna"] == "Non disponibile"
    assert st["punto_di_rugiada_interno"] == "Non disponibile"
    assert st["calcolo_confort_interno"] == "Non disponibile"


async def test_rugiada_del_package_e_mai_non_disponibile_tra_parentesi(hass: HomeAssistant) -> None:
    """Il modello del package (sorgente del motore tradotto), reso da Home Assistant: «[Non Disponibile]» non c'è più
    nei Punti di Rugiada; «Non disponibile» / «[Non Calcolabile]» come l'Umidità Assoluta."""
    sensori = {s["unique_id"]: s["state"] for b in _yaml(PKG / "vmc_master.yaml")["template"]
               for s in (b.get("sensor") or []) if isinstance(s, dict) and "unique_id" in s}
    hass.states.async_set("sensor.vmc_master_sensori_memorizzata", "F4,presente")
    casi = (("[Non Calcolabile]", "20.0", "[Non Calcolabile]"), ("Non disponibile", "20.0", "Non disponibile"),
            ("40.0", "Non disponibile", "Non disponibile"), ("unknown", "20.0", "[Non Calcolabile]"))
    for lato in ("interna", "esterna"):
        modello = sensori[f"vmc_master_punto_di_rugiada_{lato[:-1]}o"]
        assert "[Non Disponibile]" not in modello
        for umidita, temperatura, atteso in casi:
            hass.states.async_set(f"sensor.vmc_master_umidita_{lato}_status", umidita)
            hass.states.async_set(f"sensor.vmc_master_temp_{lato}_status", temperatura)
            assert Template(modello, hass).async_render(parse_result=False).strip() == atteso, (lato, umidita)
            uguale = sensori[f"vmc_master_umidita_assoluta_{lato}"]
            assert Template(uguale, hass).async_render(parse_result=False).strip() == atteso, (lato, umidita)


# Classe di N-C4-1 (turno 2): Livello CO₂, Livello VOC, Congelamento e Δ Temp. con i dati mancanti
VERIFICHE = ("co2_status_verifica_soglia", "voc_status_verifica_soglia", "congelamento_verifica_soglia",
             "delta_temp_verifica_soglia")
ALLERTE = ("alert_monitoraggio_co2", "alert_monitoraggio_voc", "alert_monitoraggio_congelamento",
           "alert_monitoraggio_delta")


async def _dati_mancanti(hass: HomeAssistant) -> dict[str, str]:
    """VMC nativa vera «zeta»: Temperatura Ext. e CO₂ Int. scelte non disponibili, sonde della VMC senza dato (VOC
    compreso); rende gli stati dei sensori di ingresso, delle quattro verifiche e delle loro allerte."""
    z = voce("zeta", 0)
    await aggiungi_e_avvia(hass, [z])
    try:
        hass.states.async_set(f"{P}sensori_memorizzata", "F4,presente")
        await hass.async_block_till_done()
        for k, v in (("temp_esterna_status_senza_offset", "Non disponibile"), ("temp_interna_status_senza_offset",
                     "20.5"), ("co2_status_senza_offset", "Non disponibile"),
                     ("temperatura_esterna_selezionata", "unavailable"), ("temperatura_interna_selezionata", "21.5"),
                     ("co2_interna_selezionata", "unavailable")):
            hass.states.async_set(P + k, v)
        await hass.async_block_till_done()
        return {k: hass.states.get(P + k).state.strip() for k in (
            "temp_esterna_status", "co2_status", "voc_status", *VERIFICHE, *ALLERTE, "punto_di_rugiada_esterno",
            "punto_di_rugiada_verifica_confronto", "alert_monitoraggio_pdr")}
    finally:
        await hass.config_entries.async_unload(z.entry_id)


@pytest.mark.usefixtures("rete_finta")
@pytest.mark.parametrize("expected_lingering_timers", [True])
async def test_livelli_e_verifiche_con_i_dati_mancanti(hass: HomeAssistant) -> None:
    """I quattro sensori mostrano «Non disponibile» (Nota «Entità Scelte non Disponibili»), mai «[Non Disponibile]»;
    turno 3: anche la Verifica Lim. Δ PdR e il Superamento Lim. Δ PdR, che ricopia il suo valore."""
    st = await _dati_mancanti(hass)
    assert st["temp_esterna_status"] == st["co2_status"] == st["voc_status"] == "Non disponibile"
    for k in VERIFICHE:
        assert st[k] == "Non disponibile", k
    assert st["punto_di_rugiada_esterno"] == "Non disponibile"
    assert st["punto_di_rugiada_verifica_confronto"] == st["alert_monitoraggio_pdr"] == "Non disponibile"


@pytest.mark.usefixtures("rete_finta")
@pytest.mark.parametrize("expected_lingering_timers", [True])
async def test_allerte_con_i_dati_mancanti(hass: HomeAssistant) -> None:
    """Controllo (passa anche su 1db8d7d): con gli stessi dati le quattro allerte restano «Nessuna Allerta» (le logiche
    leggono solo «Si», «[No ma Prossimo]», «No», le fasce di concentrazione e «-»)."""
    st = await _dati_mancanti(hass)
    for k in ALLERTE:
        assert st[k] == "Nessuna Allerta", k
    # Superamento Lim. Δ PdR né «Allerta» né «Nessuna Allerta» (prima «[Non Disponibile]», ora «Non disponibile»):
    # l'audio (trigger «to: Allerta / Nessuna Allerta») e lo Status Monitoraggio (== 'Allerta') lo trattano uguale;
    # la Verifica non è «Se ne sconsiglia l'impiego», l'unico valore che le logiche leggono
    assert st["alert_monitoraggio_pdr"] not in ("Allerta", "Nessuna Allerta")
    assert st["punto_di_rugiada_verifica_confronto"] != "Se ne sconsiglia l'impiego"


async def test_livelli_e_verifiche_del_package(hass: HomeAssistant) -> None:
    """Il modello del package (sorgente del motore tradotto), reso da Home Assistant: con il dato mancante
    «Non disponibile»; gli altri valori non cambiano. La Verifica Lim. Δ PdR: vedi
    test_verifica_e_superamento_lim_delta_pdr_del_package."""
    sensori = {s["unique_id"]: s["state"] for b in _yaml(PKG / "vmc_master.yaml")["template"]
               for s in (b.get("sensor") or []) if isinstance(s, dict) and "unique_id" in s}
    for k in VERIFICHE:
        assert "[Non Disponibile]" not in sensori[f"vmc_master_{k}"], k
    hass.states.async_set("sensor.vmc_master_sensori_memorizzata", "F4,presente")

    def rendi(k: str, stati: dict[str, str]) -> str:
        for e, v in stati.items():
            hass.states.async_set(f"sensor.vmc_master_{e}", v)
        return Template(sensori[f"vmc_master_{k}"], hass).async_render(parse_result=False).strip()

    for grezzo, atteso in (("Non disponibile", "Non disponibile"), ("unknown", "Non disponibile"), ("-", "-"),
                           ("0", "-"), ("900", "Moderata Concentrazione"), ("1500", "Pessima Concentrazione")):
        assert rendi("co2_status_verifica_soglia", {"co2_status": grezzo}) == atteso, grezzo
    for grezzo, atteso in (("Non disponibile", "Non disponibile"), ("-", "-"), ("450", "Moderata Concentrazione")):
        assert rendi("voc_status_verifica_soglia", {"voc_status": grezzo}) == atteso, grezzo
    temperature = (({"temp_esterna_status": "Non disponibile", "temp_esterna_status_senza_offset": "Non disponibile",
                     "temp_interna_status": "21.0", "temp_interna_status_senza_offset": "20.0"},
                    "Non disponibile", "Non disponibile"),
                   ({"temp_esterna_status": "[Non Calcolabile]", "temp_esterna_status_senza_offset": "Non disponibile",
                     "temp_interna_status": "Non disponibile", "temp_interna_status_senza_offset": "Non disponibile"},
                    "Non disponibile", "Non disponibile"),
                   ({"temp_esterna_status": "Non disponibile", "temp_esterna_status_senza_offset": "-19.0",
                     "temp_interna_status": "21.0", "temp_interna_status_senza_offset": "20.0"}, "Si", "-"),
                   ({"temp_esterna_status": "-2.0", "temp_esterna_status_senza_offset": "Non disponibile",
                     "temp_interna_status": "22.5", "temp_interna_status_senza_offset": "Non disponibile"},
                    "No", "Si"))
    for stati, congelamento, delta in temperature:
        assert rendi("congelamento_verifica_soglia", stati) == congelamento, stati
        assert rendi("delta_temp_verifica_soglia", stati) == delta, stati


# Turno 3: la Verifica Lim. Δ PdR con chi la legge (Superamento Lim. Δ PdR, Msg 24 della scheda nativa)
MEMORIZZATA_NON_VALIDA = ("unknown", "unavailable", "", "Non disponibile", "sconosciuto")


async def test_verifica_e_superamento_lim_delta_pdr_del_package(hass: HomeAssistant) -> None:
    """Modelli del package resi da Home Assistant: con un Punto di Rugiada «Non disponibile» la Verifica Lim. Δ PdR
    dice «Non disponibile» (prima «[Non Disponibile]») e il Superamento Lim. Δ PdR lo ricopia; «Allerta» e «Nessuna
    Allerta» del Superamento restano esattamente quelle di prima (tabella completa dei valori della Verifica)."""
    sensori = {s["unique_id"]: s["state"] for b in _yaml(PKG / "vmc_master.yaml")["template"]
               for s in (b.get("sensor") or []) if isinstance(s, dict) and "unique_id" in s}
    verifica = sensori["vmc_master_punto_di_rugiada_verifica_confronto"]
    superamento = sensori["vmc_master_alert_monitoraggio_pdr"]
    assert "[Non Disponibile]" not in verifica and "[Non Disponibile]" not in superamento

    def rendi(modello: str, stati: dict[str, str]) -> str:
        for e, v in stati.items():
            hass.states.async_set(e if "." in e else f"sensor.vmc_master_{e}", v)
        return Template(modello, hass).async_render(parse_result=False).strip()

    valida = {"sensori_memorizzata": "F4,presente", "input_number.vmc_master_offset_verifica_impiego_vmc": "3"}
    for pdri, pdre, calcolabile, atteso in (
            ("Non disponibile", "11.5", "Non disponibile", "Non disponibile"),
            ("12.25", "Non disponibile", "Non disponibile", "Non disponibile"),
            ("unknown", "9.0", "Si può impiegare", "Non disponibile"),
            ("[Non Calcolabile]", "9.0", "[Non Calcolabile]", "[Non Calcolabile]"),
            ("12.0", "14.99", "Si può impiegare", "Si può impiegare"),
            ("12.0", "15.0", "Si può impiegare", "Se ne sconsiglia l'impiego")):
        stati = {**valida, "punto_di_rugiada_interno": pdri, "punto_di_rugiada_esterno": pdre,
                 "punto_di_rugiada_interno_esterno_non_calcolabile": calcolabile}
        assert rendi(verifica, stati) == atteso, (pdri, pdre)
    for memorizzata in MEMORIZZATA_NON_VALIDA:
        assert rendi(verifica, {"sensori_memorizzata": memorizzata, "punto_di_rugiada_interno": "12.0",
                                "punto_di_rugiada_esterno": "15.0"}) == "Non disponibile", memorizzata
    # Superamento: valore della Verifica -> stato (prima con «[Non Disponibile]» -> «[Non Disponibile]»)
    for valore, atteso in (("Se ne sconsiglia l'impiego", "Allerta"), ("Si può impiegare", "Nessuna Allerta"),
                           ("[Non Calcolabile]", "[Non Calcolabile]"), ("Non disponibile", "Non disponibile"),
                           ("unknown", "Nessuna Allerta")):
        assert rendi(superamento, {"sensori_memorizzata": "F4,presente",
                                   "punto_di_rugiada_verifica_confronto": valore}) == atteso, valore
        for memorizzata in MEMORIZZATA_NON_VALIDA:
            assert rendi(superamento, {"sensori_memorizzata": memorizzata,
                                       "punto_di_rugiada_verifica_confronto": valore}) == "Non disponibile"


def _msg_24() -> str:
    """Il modello markdown della scheda nativa con il Msg 24 (Lim. Δ PdR non calcolabile)."""
    trovati = [n["content"] for n in _nodi(_yaml(SCHEDA_NATIVA)) if isinstance(n, dict)
               and "LIM. Δ PUNTO DI RUGIADA NON CALCOLABILE" in str(n.get("content", ""))]
    assert len(trovati) == 1
    return trovati[0]


async def test_msg_24_della_scheda_nativa_con_la_verifica_non_disponibile(hass: HomeAssistant) -> None:
    """Il Msg 24 compare come prima: con la Verifica Lim. Δ PdR «[Non Calcolabile]» o «Non disponibile» per il dato
    mancante (prima «[Non Disponibile]»), non quando manca la lettura delle sonde della VMC (sensori memorizzata,
    Verifica «Non disponibile» anche prima); i testi della scheda dicono «[NON CALCOLABILE] O NON DISPONIBILE»."""
    msg = _msg_24()
    scheda = SCHEDA_NATIVA.read_text(encoding="utf-8")
    assert "[Non Disponibile]" not in msg and "[NON DISPONIBILE]" not in scheda
    assert scheda.count("DIVENTA [NON CALCOLABILE] O NON DISPONIBILE, L'ALLERTA TERMINA") == 8

    def compare(verifica: str, memorizzata: str, ip: str = "ON-Line") -> bool:
        for e, v in (("sensor.vmc_master_punto_di_rugiada_verifica_confronto", verifica),
                     ("sensor.vmc_master_sensori_memorizzata", memorizzata),
                     ("sensor.vmc_master_status_ip_interfaccia", ip)):
            hass.states.async_set(e, v)
        reso = Template(msg, hass).async_render(parse_result=False)
        return "LIM. Δ PUNTO DI RUGIADA NON CALCOLABILE" in reso

    assert compare("Non disponibile", "F4,presente")
    assert compare("[Non Calcolabile]", "F4,presente") and compare("[Non Calcolabile]", "Non disponibile")
    for memorizzata in MEMORIZZATA_NON_VALIDA:
        assert not compare("Non disponibile", memorizzata), memorizzata
    assert not compare("Non disponibile", "F4,presente", "OFF-Line")
    assert not compare("Si può impiegare", "F4,presente")


def test_copia_scritta_a_mano_senza_non_disponibile_tra_parentesi() -> None:
    """nativa/modelli/clima.py: il Punto di Rugiada non rende più ND_PARENTESI."""
    testo = (CC / "nativa" / "modelli" / "clima.py").read_text(encoding="utf-8")
    funzione = testo[testo.index("def _punto_di_rugiada("):testo.index("@_testo(\"sensor.punto_di_rugiada_interno\")")]
    assert "ND_PARENTESI" not in funzione and "return ND\n" in funzione and "return NC\n" in funzione


# ============================================================================ N-C4-2: Pulisci, ID di adesso
def _nodi(n):
    yield n
    if isinstance(n, dict):
        for v in n.values():
            yield from _nodi(v)
    elif isinstance(n, list):
        for v in n:
            yield from _nodi(v)


def _riquadro(conf):
    return next(n for n in _nodi(conf) if isinstance(n, dict) and n.get("type") == "conditional"
                and isinstance(n.get("card"), dict)
                and any(isinstance(c, dict) and "set elenco" in str(c.get("content", ""))
                        for c in n["card"].get("cards", [])))


def test_id_di_adesso_interi_e_scambiati() -> None:
    testo = ("switch.vmc_zeta_a switch.vmc_zeta_a_grafico sensor.vmc_zeta_a 'switch.vmc_zeta_b' "
             "x.switch.vmc_zeta_a switch.vmc_zeta_b")
    nuovo = integrazione._con_id_di_adesso(testo, {"switch.vmc_zeta_a": "switch.vmc_zeta_b", "switch.vmc_zeta_b": "switch.casa"})
    assert nuovo == ("switch.vmc_zeta_b switch.vmc_zeta_a_grafico sensor.vmc_zeta_a 'switch.casa' "
                     "x.switch.vmc_zeta_a switch.casa")


async def _scheda(client, voce_vmc) -> dict:
    risposta = await client.get(f"/api/vmc_master/scheda/{voce_vmc.entry_id}")
    assert risposta.status == 200
    return await risposta.json()


@pytest.mark.usefixtures("rete_finta")
@pytest.mark.parametrize("expected_lingering_timers", [True])
async def test_riquadro_di_pulisci_con_gli_id_di_adesso(hass: HomeAssistant, hass_client) -> None:
    z = voce("zeta", 0)
    await aggiungi_e_avvia(hass, [z])
    try:
        client = await hass_client()
        prima = await _scheda(client, z)
        assert prima == integrazione._configurazione_scheda("zeta", z.data[CONF_HOST])   # controllo: nessuna rinomina
        reg = er.async_get(hass)
        nuovi = {"switch.vmc_zeta_conferma_pulizia_cronologia": "switch.conferma_casa",
                 "button.vmc_zeta_pulisci_cronologia_entita": "button.pulisci_casa",
                 "sensor.vmc_zeta_nome_status": "sensor.nome_casa"}
        for vecchio, nuovo in nuovi.items():
            reg.async_update_entity(vecchio, new_entity_id=nuovo)
        await hass.async_block_till_done()
        conf = await _scheda(client, z)
        # fuori dall'elenco del riquadro (ID di fabbrica portati a quelli di adesso dall'attributo, B4-N1)
        testo = re.sub(r"\{%- set elenco = \[.*?\] -%\}", "", json.dumps(conf, ensure_ascii=False))
        for vecchio, nuovo in nuovi.items():
            assert not re.search(re.escape(vecchio) + r"(?!\w)", testo), vecchio
            assert nuovo in testo
        riquadro = _riquadro(conf)
        assert riquadro["conditions"][0]["entity"] == "switch.conferma_casa"
        apri = next(n for n in _nodi(conf) if isinstance(n, dict) and n.get("entity") == "button.pulisci_casa"
                    and isinstance(n.get("tap_action"), dict))["tap_action"]
        assert apri["perform_action"] == "switch.turn_on" and apri["target"] == {"entity_id": "switch.conferma_casa"}
        si = next(n for n in _nodi(riquadro) if isinstance(n, dict)
                  and n.get("name") == "Sì, pulisci la cronologia")["tap_action"]
        assert si["target"] == {"entity_id": "button.pulisci_casa"}
        # «Sì» preme davvero il pulsante di adesso
        stato = hass.states.get("button.pulisci_casa").state
        await hass.services.async_call("button", "press", dict(si["target"]), blocking=True)
        await hass.async_block_till_done()
        assert hass.states.get("button.pulisci_casa").state != stato
        md = next(n for n in _nodi(riquadro) if isinstance(n, dict) and n.get("type") == "markdown")["content"]
        hass.states.async_set("sensor.nome_casa", "Zona Est")
        resa = Template(md, hass).async_render_to_info({"config": {}, "user": "prova"}, strict=True).result()
        assert "della VMC «Zona Est»" in resa
    finally:
        await hass.config_entries.async_unload(z.entry_id)


@pytest.mark.usefixtures("rete_finta")
@pytest.mark.parametrize("expected_lingering_timers", [True])
@pytest.mark.parametrize("con_la_conferma", [False, True])
async def test_righe_del_riquadro_con_rinomine_in_catena(hass: HomeAssistant, hass_client, con_la_conferma) -> None:
    """Le righe del riquadro (release 10.3.13: «la mostra con il suo nome e il suo ID nuovo») nella scheda servita con
    rinomine in catena e scambi: l'elenco resta con gli ID di fabbrica (il modello li porta a quelli di adesso con
    l'attributo dell'interruttore della conferma), così una catena non si applica due volte. Su 1db8d7d fallisce il
    caso con l'interruttore della conferma rinominato (attributo letto all'ID di fabbrica)."""
    z = voce("zeta", 0)
    await aggiungi_e_avvia(hass, [z])
    try:
        reg = er.async_get(hass)
        passi = [(P + "ip", "sensor.casa_ip"), (P + "lan", P + "ip"),
                 (P + "co2_status", "sensor.provvisorio"), (P + "voc_status", P + "co2_status"),
                 ("sensor.provvisorio", P + "voc_status")]
        if con_la_conferma:
            passi.insert(0, ("switch.vmc_zeta_conferma_pulizia_cronologia", "switch.conferma_casa"))
        adesso: dict[str, str] = {}
        for vecchio, nuovo in passi:
            reg.async_update_entity(vecchio, new_entity_id=nuovo)
            await hass.async_block_till_done()
            fabbrica = next((f for f, a in adesso.items() if a == vecchio), vecchio)
            adesso[fabbrica] = nuovo
        conf = await _scheda(await hass_client(), z)
        md = next(n for n in _nodi(conf) if isinstance(n, str) and "{%- set elenco = [" in n)
        elenco = re.findall(r"'([a-z_]+\.[a-z0-9_]+)'", md.split("{%- set elenco = [", 1)[1].split("]", 1)[0])
        resa = Template(md, hass).async_render_to_info({"config": {"type": "markdown"}, "user": "prova"},
                                                       strict=True).result()
        righe = re.findall(r"<tr><td[^>]*>([^<]*)</td><td[^>]*><small>([^<]*)</small></td></tr>", resa)
        assert len(elenco) == 379
        attese = [(hass.states.get(adesso.get(f, f)).attributes["friendly_name"], adesso.get(f, f)) for f in elenco]
        assert righe == attese
        assert {"sensor.casa_ip", P + "ip", P + "co2_status", P + "voc_status"} <= {i for _, i in righe}
    finally:
        await hass.config_entries.async_unload(z.entry_id)


def test_scheda_della_beta_e_voce_senza_vmc_senza_rinomine() -> None:
    """La scheda della beta (VMC in attesa del passaggio) e una voce senza VMC partita non cambiano: i parametri della
    vista restano quelli di prima (nessuna coppia)."""
    vista = integrazione.VmcSchedaView()
    chiamate = []

    async def _esegui(funzione, *argomenti):
        chiamate.append(argomenti)
        return {}

    for dati in (integrazione.DatiVoce(passaggio.IN_ATTESA, "1.2.3.4", vmc=MagicMock()),
                 integrazione.DatiVoce(passaggio.NATIVA, "1.2.3.4"), None):
        voce_vmc = SimpleNamespace(domain=DOMAIN, disabled_by=None, runtime_data=dati,
                                   data={CONF_NOME: "zeta", CONF_HOST: "1.2.3.4"})
        hass = SimpleNamespace(config_entries=SimpleNamespace(async_get_entry=lambda _id, v=voce_vmc: v),
                               async_add_executor_job=_esegui)
        richiesta = SimpleNamespace(app={__import__("homeassistant.helpers.http", fromlist=["KEY_HASS"]).KEY_HASS:
                                         hass})
        asyncio.run(vista.get(richiesta, "x"))
    assert [a[3] for a in chiamate] == [(), (), ()]
    assert [a[2] for a in chiamate] == [False, True, True]


# ============================================================================ C5-N1: VMC che risponde senza il nome
IP_VMC = "192.168.1.77"


class _VMCLocale:
    """Server TCP locale che risponde come la VMC (la connessione all'IP della VMC va qui)."""

    def __init__(self) -> None:
        self.risposta = b""
        self.porta = 0

    async def gestisci(self, lettore, scrittore) -> None:
        try:
            await asyncio.wait_for(lettore.read(16), 2)
            scrittore.write(self.risposta)
            await scrittore.drain()
        finally:
            scrittore.close()


@pytest.fixture
async def vmc_locale(socket_enabled):
    v = _VMCLocale()
    server = await asyncio.start_server(v.gestisci, "127.0.0.1", 0)
    v.porta = server.sockets[0].getsockname()[1]
    vero = asyncio.open_connection

    async def _apri(_ip, _porta, *a, **k):
        return await vero("127.0.0.1", v.porta, *a, **k)

    finto = SimpleNamespace(**{n: getattr(asyncio, n) for n in dir(asyncio) if not n.startswith("__")})
    finto.open_connection = _apri
    with patch.object(cf, "asyncio", finto):
        yield v
    server.close()


@pytest.mark.parametrize("risposta", [b"VMNM ***********", b"VMNM\r\n", b"VMNM      "])
async def test_lettura_del_nome_senza_nome(vmc_locale, risposta: bytes) -> None:
    vmc_locale.risposta = risposta
    assert await cf.async_nome_vmc(IP_VMC) == ""                      # come prima, per il titolo della voce
    assert await cf.async_nome_vmc(IP_VMC, senza_nome=cf.SENZA_NOME) == cf.SENZA_NOME
    assert await cf.async_nome_vmc_due_prove(IP_VMC, senza_nome=cf.SENZA_NOME) == cf.SENZA_NOME
    vmc_locale.risposta = b"VMNMSala"                                  # controllo: non risponde come una VMC
    assert await cf.async_nome_vmc(IP_VMC, senza_nome=cf.SENZA_NOME) == ""


async def test_vmc_gia_sul_wifi_senza_nome(hass: HomeAssistant, vmc_locale) -> None:
    async def _ip(risposta: bytes) -> dict:
        vmc_locale.risposta = risposta
        r = await hass.config_entries.flow.async_init(DOMAIN, context={"source": config_entries.SOURCE_USER})
        r = await hass.config_entries.flow.async_configure(r["flow_id"], {"next_step_id": "in_rete"})
        r = await hass.config_entries.flow.async_configure(r["flow_id"], {CONF_HOST: IP_VMC})
        if r["type"] is FlowResultType.FORM:
            hass.config_entries.flow.async_abort(r["flow_id"])
        return r

    r = await _ip(b"VMNM ************")
    assert r["step_id"] == "in_rete" and r["errors"] == {CONF_HOST: "vmc_senza_nome"}
    r = await _ip(b"HTTP/1.1 400 Bad Request\r\n\r\n")                # controllo: il router
    assert r["errors"] == {CONF_HOST: "non_e_una_vmc"}


async def test_ip_fisso_senza_mac_vmc_senza_nome(hass: HomeAssistant, vmc_locale) -> None:
    MockConfigEntry(domain=DOMAIN, unique_id="master",
                    data={CONF_NOME: "master", CONF_HOST: "192.168.1.160"}).add_to_hass(hass)
    collegata = {"ap_ssid": "VMC_12345678", "ip": "192.168.1.50", "name": "VMC Bagno", "mac": ""}
    vmc_locale.risposta = b"VMNM            "
    with (patch.object(cf, "is_hassio", return_value=True),
          patch("custom_components.vmc_master.prima_installazione.esegui", MagicMock()) as motore,
          patch("custom_components.vmc_master.prima_installazione.ultima_vmc", return_value=dict(collegata))):
        r = await hass.config_entries.flow.async_init(DOMAIN, context={"source": config_entries.SOURCE_USER})
        r = await hass.config_entries.flow.async_configure(r["flow_id"], {"next_step_id": "riprendi"})
        assert r["step_id"] == "ip_fisso"
        r = await hass.config_entries.flow.async_configure(r["flow_id"], {CONF_HOST: IP_VMC})
        assert r["step_id"] == "ip_fisso" and r["errors"] == {CONF_HOST: "vmc_senza_nome"}
        hass.config_entries.flow.async_abort(r["flow_id"])
    motore.assert_not_called()


async def test_cambia_ip_vmc_senza_nome(hass: HomeAssistant, vmc_locale) -> None:
    voce_vmc = MockConfigEntry(domain=DOMAIN, title="VMC Soffitta", unique_id="ovest",
                               data={CONF_NOME: "ovest", CONF_HOST: "192.168.1.70", CONF_TITOLO: "VMC Soffitta"})
    voce_vmc.add_to_hass(hass)
    vmc_locale.risposta = b"VMNM ************"
    r = await hass.config_entries.options.async_init(voce_vmc.entry_id)
    r = await hass.config_entries.options.async_configure(r["flow_id"], {"next_step_id": "cambia_ip"})
    for _volta in range(2):                       # non si salva nemmeno premendo di nuovo Invia
        r = await hass.config_entries.options.async_configure(r["flow_id"], {CONF_HOST: IP_VMC})
        assert r["type"] is FlowResultType.FORM and r["errors"] == {CONF_HOST: "vmc_senza_nome"}
    hass.config_entries.options.async_abort(r["flow_id"])
    assert voce_vmc.data[CONF_HOST] == "192.168.1.70"
    assert cf.esito_verifica_ip(cf.SENZA_NOME, "VMC Soffitta") == "senza_nome"


def test_testi_dell_errore_vmc_senza_nome() -> None:
    testi = {n: json.loads((CC / n).read_text(encoding="utf-8")) for n in
             ("strings.json", "translations/en.json", "translations/it.json")}
    for dati in testi.values():
        for sezione in ("config", "options"):
            assert "vmc_senza_nome" in dati[sezione]["error"]
    it = testi["translations/it.json"]["config"]["error"]["vmc_senza_nome"]
    en = testi["translations/en.json"]["config"]["error"]["vmc_senza_nome"]
    assert it == ("La VMC risponde a questo IP ma non ancora con il suo nome (è appena accesa): attendere qualche "
                  "secondo e riprovare.")
    assert en == ("The unit answers at this IP but not with its name yet (it has just been switched on): wait a few "
                  "seconds and try again.")
    assert testi["strings.json"] == testi["translations/en.json"]


# ============================================================================ C2-N1, C2-N2, C2-N4: testi
def _valori(nodo: object, chiavi: tuple[str, ...], chiave: object = None) -> list[str]:
    if isinstance(nodo, dict):
        return [s for k, v in nodo.items() for s in _valori(v, chiavi, k)]
    if isinstance(nodo, list):
        return [s for v in nodo for s in _valori(v, chiavi, chiave)]
    return [nodo] if isinstance(nodo, str) and chiave in chiavi else []


def _testi_package_e_motore() -> list[tuple[str, str]]:
    """(dove, testo) di nomi, descrizioni, «stop» e id con spazi del package, stringhe c.N(...) e 'alias' del motore
    tradotto (anche i nomi dei trigger)."""
    testi = []
    for nome in ("vmc_master.yaml", "vmc_master_automazione.txt"):
        testi += [(nome, _norm(s)) for s in _valori(_yaml(PKG / nome), ("description", "alias", "name", "stop", "id"))]
    for m in re.finditer(r"(?:c\.N\(|'alias': |alias=)(\"(?:[^\"\\]|\\.)*\"|'(?:[^'\\]|\\.)*')",
                         MOTORE.read_text(encoding="utf-8")):
        testi.append(("motore.py", _norm(m.group(1)[1:-1].replace("\\n", " ").replace('\\"', '"')
                                         .replace("\\'", "'"))))
    return testi


# periodi interi (il «;» non li spezza): la ripartenza / riaccensione della VMC e la VMC letta a Velocità 1
_RIPARTE = re.compile(r"ripartenza della VMC dopo (un|il) (Black-?Out|taglio)|riaccension\w* della VMC arriva|"
                      r"VMC riparte da sola|riaccende da sola|torna leggibile a Velocit[àa] 1", re.I)
_LETTA_V1 = re.compile(r"passat[ao] a Velocit[àa] 1|(va|torna|riparte|ripartita|si riaccende|riaccesa) a "
                       r"Velocit[àa] 1", re.I)


def test_nomi_senza_ripartenza_accanto_alla_velocita_1_letta() -> None:
    """C2-N1: nessun periodo (fino al punto, non al «;») dice la lettura passata a Velocità 1 e la ripartenza o la
    riaccensione della VMC dopo un Black-Out; nemmeno nei nomi dei trigger copiati nel motore."""
    cattivi = [f"{dove}: «{p[:200]}»" for dove, t in _testi_package_e_motore()
               for p in re.split(r"(?<!Temp)(?<!Lim)(?<!Cool)(?<!Heat)\.(?=\s|$)", t)
               if _RIPARTE.search(p) and _LETTA_V1.search(p)]
    assert cattivi == []
    nomi = [t for _d, t in _testi_package_e_motore()]
    nuovo = ("Velocità 1 scelta prima del Ripristino [lettura della VMC passata a Velocità 1 da un'altra velocità letta "
             "(telecomando della VMC, finestra Telecomando o App), non dopo una lettura fallita]")
    assert nomi.count(nuovo) == 2                                      # nome del trigger e sua copia nel motore


# «Telecomando» da solo: né «finestra Telecomando» né «telecomando della VMC»
_NUDO = re.compile(r"(?<!finestra )(?<!Finestra )(?<!Cliccare su )\b[Tt]elecomando\b(?! della VMC)(?!_)")
# nomi di entità e id dei trigger che sono il nome stesso della finestra (non testi da correggere)
_NOMI_DELLA_FINESTRA = re.compile(r"^(Tasto Telecomando .+|Telecomando|Opzioni Telecomando O(n|ff))$")


def test_telecomando_mai_da_solo_nel_package_e_nel_motore() -> None:
    """C2-N4: in tutto il package (nomi, descrizioni, passi, trigger) e nelle copie del motore «Telecomando» è sempre
    «finestra Telecomando» (tasti di Home Assistant) o «telecomando della VMC» (telecomando fisico)."""
    cattivi = [f"{dove}: «{t[:200]}»" for dove, t in _testi_package_e_motore()
               if _NUDO.search(t) and not _NOMI_DELLA_FINESTRA.match(t)]
    assert cattivi == []
    nomi = [t for _d, t in _testi_package_e_motore()]
    assert sum("prima del ripristino (telecomando della VMC, finestra Telecomando o App)" in t
               for t in nomi) == 8
    assert sum("per esempio con il telecomando della VMC, si rispetta" in t for t in nomi) >= 4


# Regola del proprietario: i tasti delle velocità in Home Assistant sono solo la «finestra Telecomando», mai «scheda o
# Telecomando»; il telecomando fisico è il «telecomando della VMC»
_SCHEDA_COME_FONTE = re.compile(r"(?i)telecomando,? (o )?(dalla )?scheda\b|\bscheda,? o (dall')?app\b|"
                                r"\bscheda o (il |dal )?telecomando")
_FONTI = "(finestra Telecomando, telecomando della VMC o App)"


def test_scelta_della_velocita_mai_dalla_scheda() -> None:
    """Voce 17 (Black-Out e cambio manuale della velocità) e nomi del Black-Out: la scelta dell'utente arriva dalla
    finestra Telecomando, dal telecomando della VMC o dall'App (Registro Comandi e Scelte: un tasto della finestra
    Telecomando, o una velocità letta che cambia senza un comando); «scheda» non è una fonte. Package, motore, scheda
    nativa e README (IT/EN): anche l'eccezione della velocità uguale vale per l'App e il telecomando della VMC."""
    registro = next(a for a in _yaml(PKG / "vmc_master.yaml")["automation"]
                    if a.get("id") == "vmc_master_registro_comandi_e_scelte")
    assert "(App Air Guard o telecomando della VMC)" in _norm(registro["description"])
    testi = [*_testi_package_e_motore(), ("scheda nativa", re.sub(r"<[^>]*>", " ",
                                                                   SCHEDA_NATIVA.read_text(encoding="utf-8")))]
    testi += [(f, (RADICE / f).read_text(encoding="utf-8")) for f in ("README.md", ".github/README.md")]
    cattivi = [f"{dove}: «{t[max(0, m.start() - 80):m.end() + 40]}»" for dove, t in testi
               for m in _SCHEDA_COME_FONTE.finditer(t)]
    assert cattivi == []
    voce = _norm(next(t for d, t in _testi_package_e_motore() if t.startswith("Automazione VMC Master:")))
    assert voce.count(_FONTI) == 2
    assert ("(tranne una Velocità scelta dal telecomando della VMC o dall'App uguale a quella che la VMC ha già: la "
            "lettura non cambia e Home Assistant non la vede)") in voce
    assert _norm(MOTORE.read_text(encoding="utf-8").replace("\\n", " ")).count(_FONTI) == 2
    scheda = _norm(testi[-3][1])
    assert scheda.count(_FONTI) == 2 and "scelta dal telecomando della VMC o dall'App uguale" in scheda
    for f in ("README.md", ".github/README.md"):
        testo = (RADICE / f).read_text(encoding="utf-8")
        assert "(tranne una Velocità scelta dall'App o dal telecomando della VMC uguale a quella che la VMC ha già)" in testo
        assert "(except a speed picked from the App or the unit's own remote equal to the one the unit already has)" in testo


_ULTIMO_TASTO = "dei tasti della finestra Telecomando conta solo l'ultimo premuto"


def test_ripartenza_della_vmc_solo_l_ultimo_tasto() -> None:
    """C2-N2: la Ripartenza della VMC guarda solo l'ultimo tasto della finestra Telecomando (scelta dell'utente); la
    descrizione, la voce 17 (descrizione dell'Automazione VMC Master, motore, scheda) e la Nota VMC di nuovo ON-Line
    lo dicono."""
    automazione = next(a for a in _yaml(PKG / "vmc_master.yaml")["automation"]
                       if a.get("id") == "vmc_master_ripartenza_della_vmc")
    descrizione = _norm(automazione["description"])
    assert ("nessun tasto di un'altra velocità come ultimo tasto premuto nella finestra Telecomando: dei tasti conta "
            "solo l'ultimo, così con un tasto di un'altra velocità e poi il tasto della velocità di prima il rimando "
            "scatta e la VMC va alla velocità dell'ultimo tasto premuto") in descrizione
    # il codice guarda davvero solo l'ultima scelta (della finestra Telecomando: «scheda»)
    condizione = _norm(automazione["conditions"][2]["value_template"])
    assert "scelta[2] == 'scheda'" in condizione
    motore = MOTORE.read_text(encoding="utf-8")
    assert _norm(motore.replace("\\n", " ")).count(descrizione) == 1
    voce_17 = ("(la velocità della VMC torna leggibile senza un comando di un'altra Velocità mandato dopo l'ultima "
               f"lettura; {_ULTIMO_TASTO}) vale come un Black-Out")
    scheda = _norm(re.sub(r"<[^>]*>", " ", SCHEDA_NATIVA.read_text(encoding="utf-8")))
    for testo in (_norm(_yaml(PKG / "vmc_master_automazione.txt")["description"]), _norm(motore.replace("\\n", " ")),
                  scheda):
        assert testo.count(voce_17) == 1
    assert scheda.count(f"(la velocità della VMC torna leggibile senza un comando; {_ULTIMO_TASTO})") == 1
