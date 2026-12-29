"""10.3.15, giro 8 (Classe C del controllo completo: una allerta e due scelte): proposta A del punto QC1 anche per il
Lim. Δ Punto di Rugiada.

Foglio Logiche F6 «SE DURANTE L'ALLERTA SI SCEGLIE VELOCITA' 0 NON CAMBIA NULLA (VMC GIA' FERMA) E A FINE ALLERTA TORNA LA
VELOCITA' DI PRIMA», «LA NUOVA VELOCITA' VIENE MEMORIZZATA E RIPRISTINATA A FINE ALLERTA ..., ANCHE AL POSTO DELLA RIPRESA
IN FREE COOL./HEAT.»; QC1 proposta A: la Velocità 0 scelta durante l'allerta DOPO un'altra scelta non cambia nulla e a
fine allerta torna la scelta di prima. Caso C|PDR|s3|a2|L3.7|press|1|32.0|press|0|47.1: VMC a Velocità 3, Lim. Δ PdR
dall'inizio a 10,0 s (memoria Velocità 3), Velocità 1 dall'App a 32,0 s (segnata per il Lim. Δ PdR: la memorizza dopo
16 secondi), Velocità 0 dall'App a 47,1 s, prima della memorizzazione: lo 0 fermava l'attesa dei 16 secondi e a fine
allerta tornava la Velocità 3 (atteso 1). Correzione nel Rimando della Scelta, nella stessa variabile del Congelamento
(``qc1_scelta_prima_dello_zero``, un solo posto per QC1): alla Velocità 0 scelta durante il Lim. Δ PdR o nell'attesa
della sua fine, la scelta di prima (lo stato precedente dell'Ultima Scelta) non ancora memorizzata dall'allerta (fatta
dopo l'ultima memorizzazione o segnata per il Lim. Δ PdR) diventa subito la memoria del Lim. Δ PdR. Non con gli
Inquinanti in corso (Classe P: la Velocità 0 vale per gli Inquinanti) né con la memoria degli Inquinanti finiti durante
l'allerta, e non dopo il ripristino di fine allerta.

Sul codice della base (8f13875) falliscono le prove «rilievo» (la variabile per il Lim. Δ PdR dà sempre la stringa
vuota) e le prove dei due passi; passano le prove «controllo».
"""

from __future__ import annotations

import time

import pytest
from homeassistant.core import HomeAssistant
from homeassistant.helpers.template import Template

from .test_v10312_rimando import Contesto, TimerDelMotore, _rendi, _Stato, modelli_nativi
from .test_v10315_scelta_dopo_scelta import CHIAVI, _imposta, _modello_qc1, _passi_rimando

PDR = "sensor.vmc_master_punto_di_rugiada_verifica_confronto"
SCONSIGLIA = "Se ne sconsiglia l'impiego"
INQ_PDR = "input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr"
INQ_ZERO = "input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0"


def _memoria_pdr(k: int) -> str:
    return f"input_boolean.vmc_master_spia_velocita_{CHIAVI[k]}_un_solo_avvio"


def _qc1_pdr(hass: HomeAssistant, memoria: int, prima: str, codice: str = "00000", allerta: str = "pdr",
             rientro: float | None = None, inquinanti: str = "") -> str:
    """Velocità 0 (``codice``) scelta adesso, Lim. Δ PdR iniziato 40 s fa con la memoria ``memoria`` accesa all'inizio;
    ``prima`` = lo stato precedente dell'Ultima Scelta, con l'ora in secondi rispetto all'inizio («1|6.0|lettura»,
    «2|-3.0|scheda|pdr»); ``rientro`` = secondi fa in cui la condizione è rientrata (None: allerta in corso);
    ``inquinanti`` = spia degli Inquinanti accesa (INQ_PDR o INQ_ZERO)."""
    adesso = time.time()
    inizio = adesso - 40
    for k in range(8):
        _imposta(hass, _memoria_pdr(k), "on" if k == memoria else "off", inizio)
        _imposta(hass, f"input_boolean.vmc_master_spia_velocita_{CHIAVI[k]}_congelamento", "off", inizio - 100)
    _imposta(hass, "input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia", "off", inizio - 100)
    for spia in (INQ_PDR, INQ_ZERO):
        _imposta(hass, spia, "on" if spia == inquinanti else "off", inizio - 100)
    if rientro is None:
        hass.states.async_set(PDR, SCONSIGLIA, timestamp=inizio)
    else:
        hass.states.async_set(PDR, "Nessun problema", timestamp=adesso - rientro)
    hass.states.async_set("input_number.vmc_master_attesa_pdr_ripristino", "16.0")
    v, ora, *resto = prima.split("|")
    da = f"0000{v}|{round(inizio + float(ora), 1)}|" + "|".join(resto)
    variabili = {"trigger": {"from_state": _Stato(da), "to_state": _Stato(f"{codice}|{round(adesso, 1)}|scheda")},
                 "codice": codice, "ts_scelta": round(adesso, 1), "allerta_scelta": allerta,
                 "repeat": {"first": True, "index": 1}}   # quattro scelte Q7 (FZ): il primo giro del ciclo della regola QC1
    reso = _rendi(hass, _modello_qc1(), variabili).strip()
    # confronto esatto con il codice tradotto della modalità nativa (_rendi confronta esatti solo i risultati vero/falso)
    (funzione,) = [f for f in vars(modelli_nativi).values()
                   if (getattr(f, "sorgente", None) or "").strip() == _modello_qc1().strip()]
    contesto = Contesto(hass)
    contesto.timer = TimerDelMotore(contesto, {})
    try:
        assert funzione(contesto, variabili).strip() == reso
    finally:
        contesto.timer.ferma()
    return reso


@pytest.mark.parametrize(("memoria", "prima", "rientro", "attesa"), [
    (3, "1|22.0|lettura", None, "1"),             # C|PDR|s3|...|press|1|32.0|press|0|47.1: App, non ancora memorizzata
    (3, "1|22.0|lettura|pdr", None, "1"),         # la stessa, segnata per il Lim. Δ PdR
    (0, "6|5.0|scheda", None, "notturna"),        # PdR partito da Velocità 0, tasto durante l'allerta
    (3, "2|-3.0|scheda|pdr", None, "2"),          # segnata per il Lim. Δ PdR prima dell'ultima memorizzazione
    (3, "4|30.0|scheda", 5.0, "4"),               # nell'attesa della fine (16 s dal rientro della condizione)
])
async def test_rilievo_zero_durante_il_pdr_dopo_un_altra_scelta(hass: HomeAssistant, memoria: int, prima: str,
                                                                rientro: float | None, attesa: str) -> None:
    """La Velocità 0 scelta durante il Lim. Δ PdR non cambia nulla: la scelta di prima diventa la memoria (F6, QC1 A)."""
    assert _qc1_pdr(hass, memoria, prima, rientro=rientro) == attesa


@pytest.mark.parametrize(("nome", "memoria", "prima", "codice", "allerta", "rientro", "inquinanti"), [
    ("uguale_alla_memoria", 3, "3|22.0|lettura", "00000", "pdr", None, ""),
    ("gia_memorizzata", 3, "1|-2.0|scheda", "00000", "pdr", None, ""),        # prima dell'ultima memorizzazione
    ("zero_prima", 3, "0|22.0|scheda", "00000", "pdr", None, ""),             # anche la scelta di prima è lo 0
    ("dopo_il_ripristino", 3, "1|20.0|scheda", "00000", "pdr", 20.0, ""),     # passati i 16 s dal rientro
    ("inquinanti_nel_pdr", 3, "1|22.0|scheda", "00000", "pdr", None, INQ_PDR),
    ("inquinanti_da_zero", 3, "1|22.0|scheda", "00000", "pdr", None, INQ_ZERO),
    ("scelta_non_zero", 3, "1|22.0|scheda", "00002", "pdr", None, ""),
    ("altra_allerta", 3, "1|22.0|scheda", "00000", "delta", None, ""),
    ("nessuna_allerta", 3, "1|22.0|scheda", "00000", "", None, ""),          # Inquinanti in corso: allerta_scelta ''
])
async def test_controllo_zero_durante_il_pdr_senza_correzione(hass: HomeAssistant, nome: str, memoria: int, prima: str,
                                                              codice: str, allerta: str, rientro: float | None,
                                                              inquinanti: str) -> None:
    """Negli altri casi la memoria del Lim. Δ PdR resta com'è (regole di prima)."""
    assert _qc1_pdr(hass, memoria, prima, codice, allerta, rientro, inquinanti) == "", nome


def _passo_pdr() -> dict:
    passi = [p for p in _passi_rimando() if "if" in p and "then" in p
             and any("allerta_scelta == 'pdr'" in c.get("value_template", "") and "qc1_scelta_prima_dello_zero"
                     in c.get("value_template", "") for c in p["if"])]
    assert len(passi) == 1, "manca il passo QC1 del Lim. Δ PdR nel Rimando della Scelta"
    return passi[0]


async def test_rilievo_passo_memoria_del_pdr(hass: HomeAssistant) -> None:
    """Il passo accende la memoria del Lim. Δ PdR della scelta di prima e poi spegne le altre (anche la ripresa in Free
    Cool./Heat., F6 «ANCHE AL POSTO DELLA RIPRESA IN FREE COOL./HEAT.»)."""
    accendi, spegni = _passo_pdr()["then"]
    assert accendi["action"] == "input_boolean.turn_on" and spegni["action"] == "input_boolean.turn_off"
    variabili = {"qc1_scelta_prima_dello_zero": "notturna"}
    acceso = Template(accendi["target"]["entity_id"], hass).async_render(variabili, parse_result=False)
    spenti = Template(spegni["target"]["entity_id"], hass).async_render(variabili, parse_result=False).split(",")
    assert acceso == "input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio"
    assert acceso not in spenti
    assert set(spenti) >= {_memoria_pdr(k) for k in range(8) if k != 6}
    assert "input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling" in spenti
    assert "input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating" in spenti


async def test_rilievo_passo_del_congelamento_solo_con_il_congelamento(hass: HomeAssistant) -> None:
    """Il passo QC1 del Congelamento (giro 7) non tocca le memorie del Congelamento con il Lim. Δ PdR."""
    passi = [p for p in _passi_rimando() if "if" in p and "then" in p
             and any("qc1_scelta_prima_dello_zero" in c.get("value_template", "") for c in p["if"])]
    gelo = [p for p in passi if "_congelamento" in p["then"][0]["target"]["entity_id"]]
    assert len(gelo) == 1
    assert "allerta_scelta == 'congelamento'" in gelo[0]["if"][0]["value_template"]
