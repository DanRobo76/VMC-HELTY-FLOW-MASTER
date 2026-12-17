"""10.3.15, giro 7 (Classe F del controllo completo, Black-Out): difetti D-F3 e D-F4.

D-F3 (Foglio A23 «UNA VELOCITA' SCELTA PRIMA DEL RIPRISTINO RESTA E IL RIPRISTINO NON AVVIENE»; la Velocità 1 «non
distinta» dalla ripartenza è solo quella dell'App o del telecomando della VMC): il tasto Velocità 1 della finestra
Telecomando premuto prima del ripristino con la VMC a un'altra velocità valeva solo quando la lettura arrivava a
Velocità 1; con la VMC lenta o la lettura ogni 5 s la lettura arrivava dopo il ripristino, che partiva comunque (es.
F|C|PDR|s5|L3.7|D60|V1|card_u|1|159.9: a fine Lim. Δ PdR la Velocità 5 invece della 1). Dalla 10.3.15 il tasto vale
subito, qualunque sia la velocità letta (ramo «Black-Out Scelta Vel. 1»).

D-F4 (A23 ultimo capoverso: la ripartenza della VMC a Velocità 1 dopo un'interruzione «VALE COME UN BLACK-OUT», non
come una scelta): la Velocità 1 letta durante il Congelamento o il Lim. Δ PdR subito dopo una lettura fallita, con
un'altra velocità letta prima dell'interruzione (attributo «lettura prima dell'interruzione» della velocità
memorizzata) e senza una Velocità 1 scelta dall'utente, era presa per una velocità scelta durante l'allerta: la memoria
dell'allerta passava a Velocità 1 e a fine allerta la VMC restava a Velocità 1 (F|S|CONG|s3|L3.7|D10|V1|9.8,
F|S|PDR|s5|L0.5|D10|V1|20.5). Dalla 10.3.15 la memoria dell'allerta resta e la VMC torna a Velocità 0 (variabile
``ripartenza_vmc`` dei due rami).

Le prove con «rilievo» nel nome falliscono su 529411f e passano dopo. I modelli sono resi da Home Assistant e dal codice
tradotto della modalità nativa (``_rendi``: stesso risultato; la condizione del tasto, con l'evento di Home Assistant,
solo da Home Assistant come in ``test_b36_scelta_v1``).
"""

from __future__ import annotations

from typing import Any

import pytest
from homeassistant.core import Context, Event, HomeAssistant

from tests.test_b35_allerte import BLACK_OUT, FASE, IP, LETTURA, _rami, _ramo, _render, _spente
from tests.test_b36_allerte import CALENDARIO
from tests.test_v10312_rimando import _imposta as _imposta_una
from tests.test_v10312_rimando import _rendi

MEMORIZZATA = "sensor.vmc_master_status_ventola_memorizzata"
SCELTA = "input_text.vmc_master_ultima_scelta_utente"
SPIA_CONG = "input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia"
MEMORIE_PDR = [f"input_boolean.vmc_master_spia_velocita_{s}_un_solo_avvio" for s in
               ("0", "1", "2", "3", "4", "notturna", "iperventilazione", "freecooling")]


def _passo_variabili(sequenza: list[dict[str, Any]], nome: str) -> dict[str, Any]:
    trovati = [p for p in sequenza if nome in (p.get("variables") or {})]
    assert len(trovati) == 1, nome
    return trovati[0]


def _imposta(hass: HomeAssistant, stati: dict[str, str], prima: str) -> None:
    """Gli stati (anche con il nome della modalità nativa) e la velocità memorizzata a Velocità 1 con la lettura di
    prima dell'interruzione ``prima`` («codice|ora», vuota: nessuna interruzione)."""
    for e, s in stati.items():
        _imposta_una(hass, e, s)
    hass.states.async_set(MEMORIZZATA, "VMGO,00001" + ",00000" * 14, {"lettura_prima_dell_interruzione": prima})


# D-F3 -------------------------------------------------------------------------------------------------------------

def _condizione_scelta_v1() -> str:
    (passo,) = [p for p in _ramo("Black-Out Scelta Vel. 1")["sequence"] if "if" in p]
    return passo["if"][0]["value_template"]


def _evento() -> dict[str, Any]:
    evento = Event("call_service", {"domain": "shell_command", "service": "vmc_master_velocita_1", "service_data": {}},
                   context=Context(user_id="utente"))
    return {"trigger": {"platform": "event", "id": "Black-Out Scelta Vel. 1", "event": evento}}


@pytest.mark.parametrize("letta", ["Velocità 0", "Velocità 3", "Iperventilazione", "Non disponibile"])
async def test_rilievo_tasto_velocita_1_prima_della_lettura(hass: HomeAssistant, letta: str) -> None:
    """Tasto Velocità 1 della finestra Telecomando con la lettura ancora a un'altra velocità e il ripristino della
    Velocità 0 (Lim. Δ PdR in corso) in attesa: la scelta vale subito."""
    stati = {IP: "ON-Line", LETTURA: letta, FASE: "0", **_spente(BLACK_OUT), **_spente(CALENDARIO),
             "input_boolean.vmc_master_spia_velocita_0": "on", "sensor.vmc_master_status_ventola": "VMGO,00003"}
    for e, s in stati.items():
        hass.states.async_set(e, s)
    assert _render(hass, _condizione_scelta_v1(), _evento()) is True


async def test_regola_tasto_senza_ripristino_in_attesa(hass: HomeAssistant) -> None:
    """Senza un ripristino in attesa il tasto non tocca niente (come prima)."""
    stati = {IP: "ON-Line", LETTURA: "Velocità 3", FASE: "0", **_spente(BLACK_OUT), **_spente(CALENDARIO)}
    for e, s in stati.items():
        hass.states.async_set(e, s)
    assert _render(hass, _condizione_scelta_v1(), _evento()) is False


# D-F4, Congelamento ----------------------------------------------------------------------------------------------

def _ramo_congelamento() -> dict[str, Any]:
    """Il ramo dei trigger «Congelamento ON» e «spia_velocita_<v>_congelamento» (condizione «or» sui trigger)."""
    trovati = [r for r in _rami() if any("arrivo_comando_inquinanti" in (p.get("variables") or {})
                                         for p in r.get("sequence", []))]
    assert len(trovati) == 1
    return trovati[0]


@pytest.mark.parametrize(
    ("tid", "prima", "scelta", "spia", "atteso"),
    [
        ("spia_velocita_1_congelamento", "00003|100.0", "00004|90.0|scheda|congelamento", "on", True),
        ("spia_velocita_1_congelamento", "00000|100.0", "", "on", True),
        ("spia_velocita_1_congelamento", "", "00004|90.0|scheda|congelamento", "on", False),  # nessuna interruzione
        ("spia_velocita_1_congelamento", "00001|100.0", "", "on", False),  # era già a Velocità 1
        ("spia_velocita_1_congelamento", "00003|100.0", "00001|130.0|scheda|congelamento", "on", False),  # scelta
        ("spia_velocita_1_congelamento", "00003|100.0", "", "off", False),  # inizio dell'allerta
        ("spia_velocita_2_congelamento", "00003|100.0", "", "on", False),
    ],
)
async def test_rilievo_ripartenza_nel_congelamento(hass: HomeAssistant, tid: str, prima: str, scelta: str, spia: str,
                                                   atteso: bool) -> None:
    passo = _passo_variabili(_ramo_congelamento()["sequence"], "ripartenza_vmc")
    _imposta(hass, {SPIA_CONG: spia, SCELTA: scelta}, prima)
    reso = _rendi(hass, passo["variables"]["ripartenza_vmc"], {"trigger": {"id": tid}})
    assert reso.strip() == str(atteso)


def test_rilievo_ripartenza_nel_congelamento_come_la_velocita_0() -> None:
    """La ripartenza va nel ramo della Velocità 0 letta (memoria del Congelamento che resta, VMC a Velocità 0) e non
    azzera la memoria degli Inquinanti."""
    testo = str(_ramo_congelamento()["sequence"])
    assert "{{ ripartenza_vmc }}" in testo
    assert "and not arrivo_comando_inquinanti and not ripartenza_vmc and" in testo


# D-F4, Lim. Δ PdR ------------------------------------------------------------------------------------------------

def _ramo_pdr() -> dict[str, Any]:
    return _ramo("PdR Vel. 1-> Imposta Velocità 0")


def _then_pdr() -> list[dict[str, Any]]:
    (passo,) = [p for p in _ramo_pdr()["sequence"] if p.get("alias", "").startswith("Condizioni Sfavorevoli su Velocità 1")]
    return passo["then"]


@pytest.mark.parametrize(
    ("tid", "prima", "scelta", "memoria", "atteso"),
    [
        ("PdR Vel. 1-> Imposta Velocità 0", "00005|20.0", "", "iperventilazione", True),
        ("PdR Vel. 1-> Imposta Velocità 0", "00003|20.0", "00004|10.0|scheda|pdr", "3", True),
        ("PdR Vel. 1-> Imposta Velocità 0", "", "", "3", False),  # Velocità 1 scelta con l'App: memorizzata
        ("PdR Vel. 1-> Imposta Velocità 0", "00003|20.0", "00001|30.0|scheda|pdr", "3", False),  # scelta
        ("PdR Vel. 1-> Imposta Velocità 0", "00003|20.0", "", None, False),  # nessuna memoria: si memorizza la 1
        ("PdR Avvio -> Imposta Velocità 0", "00003|20.0", "", "3", False),
    ],
)
async def test_rilievo_ripartenza_nel_pdr(hass: HomeAssistant, tid: str, prima: str, scelta: str,
                                          memoria: str | None, atteso: bool) -> None:
    passo = _passo_variabili(_then_pdr(), "ripartenza_vmc")
    stati = {SCELTA: scelta, **_spente(MEMORIE_PDR)}
    if memoria:
        stati[f"input_boolean.vmc_master_spia_velocita_{memoria}_un_solo_avvio"] = "on"
    _imposta(hass, stati, prima)
    reso = _rendi(hass, passo["variables"]["ripartenza_vmc"], {"trigger": {"id": tid}})
    assert reso.strip() == str(atteso)


def test_rilievo_ripartenza_nel_pdr_memoria_resta() -> None:
    """Con la ripartenza il ciclo della Velocità 0 non tocca la memoria del PdR."""
    (ciclo,) = [p for p in _then_pdr() if "repeat" in p]
    (memoria,) = [p for p in ciclo["repeat"]["sequence"] if p.get("alias", "").startswith("Memoria del PdR sulla Velocità 1")]
    assert memoria["if"][0]["value_template"] == "{{ not ripartenza_vmc }}"
    assert memoria["then"][0]["target"]["entity_id"] == "input_boolean.vmc_master_spia_velocita_1_un_solo_avvio"
    assert memoria["then"][0]["action"] == "input_boolean.turn_on"


# D-F2 (caso della scelta letta prima del ritorno ON-Line) --------------------------------------------------------

def _condizione_ripartenza_inquinanti() -> str:
    ramo = _ramo("inquinanti_co2_voc_on")
    (passo,) = [p for p in ramo["sequence"] if "if" in p and "evento" in str(p["if"])]
    return passo["if"][0]["value_template"]


@pytest.mark.parametrize(
    ("scelta_dal_ritorno", "atteso"),
    [
        (-5.0, True),     # scelta letta dopo l'interruzione e prima del ritorno ON-Line: dopo l'evento (rilievo)
        (-30.0, False),   # scelta prima dell'interruzione: non cambia nulla (regola, come prima)
        (3.0, True),      # scelta dopo il ritorno ON-Line (regola, come prima)
    ],
)
async def test_rilievo_inquinanti_scelta_prima_del_ritorno_on_line(hass: HomeAssistant, scelta_dal_ritorno: float,
                                                                   atteso: bool) -> None:
    """F|C|CO2|s1|L0.5|D10|V1|press|3|70.5: Velocità 3 dall'App a 70,5 s (corrente tornata a 70 s), letta a 73,95 s
    mentre Home Assistant vede ancora la VMC OFF-Line (ON-Line a 79,05 s): alla ripartenza degli Inquinanti (8 s dopo il
    ritorno ON-Line) la scelta è dopo l'evento (l'interruzione) e la memoria Inquinanti di prima si spegne (E6: la
    velocità scelta resta a fine allerta). Nella 529411f l'evento era il ritorno ON-Line e la VMC tornava a Velocità 1."""
    for e in ("input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia",
              "input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia",
              "input_boolean.vmc_master_spia_calendario_black_out",
              "input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0"):
        _imposta_una(hass, e, "off")
    _imposta_una(hass, "input_boolean.vmc_master_spia_co2_o_voc", "on")
    hass.states.async_set(IP, "ON-Line")
    ritorno = hass.states.get(IP).last_changed.timestamp()
    hass.states.async_set(MEMORIZZATA, "VMGO,00003" + ",00000" * 14,
                          {"ora_ultima_lettura_riuscita": round(ritorno - 20.0, 1)})
    _imposta_una(hass, SCELTA, f"00003|{ritorno + scelta_dal_ritorno:.1f}|lettura|co2")
    assert _rendi(hass, _condizione_ripartenza_inquinanti(), {}).strip() == str(atteso)
