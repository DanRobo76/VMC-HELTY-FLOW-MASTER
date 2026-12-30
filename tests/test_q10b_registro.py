"""Quattro scelte Q10 (giro Q10b, gemelli larghi «X|PDR|» del giro Q9b, QC1 scelta A): Registro Comandi e Scelte,
correzioni Q10B-1 e Q10B-4 (variabile «spiegata») e Q10B-2 (passo nuovo: la memoria dell'allerta per l'ultima scelta).

- Q10B-1: con il tempo della VMC non noto (o con la «t») un tasto della finestra Telecomando non spiega la lettura della
  sua velocita' nemmeno se la velocita' di prima, un'altra, e' stata riletta (last_reported della lettura di prima)
  almeno 8 secondi dopo l'invio: il Rimando della Scelta dopo 8 secondi considera arrivato il tasto di prima e rilegge la
  velocita', e la regola S1-TASTO tiene il tasto in viaggio fino a 13 secondi solo «a meno che un'altra velocita' sia
  letta almeno 8 secondi dopo l'invio». Caso: ``X|PDR|s0|a2|L3.7|card_u|0|32.2|press|1|35.9|press|0|41.9`` (tasto 0 con
  la VMC gia' ferma, Velocita' 1 dall'App letta a 38,95 s e riletta dal Rimando a 40,95 s, Velocita' 0 dall'App letta a
  43,95 s presa per l'arrivo del tasto: la regola QC1 non partiva e a fine allerta tornava la Velocita' 0, atteso 1).
- Q10B-2: durante il Lim. Δ PdR (o nell'attesa della sua fine, senza Inquinanti) e il Δ Temp. la lettura della velocita'
  dell'allerta presa per l'arrivo di un tasto di quella velocita' mandato prima dell'ultima scelta, con la VMC letta prima
  all'ultima scelta (un'altra velocita' non ancora memorizzata), fa memorizzare subito l'ultima scelta: la lettura puo'
  essere l'arrivo del tasto (la scelta, cancellata, si memorizza come una scelta cancellata da un comando in viaggio) o
  una scelta dall'App della velocita' dell'allerta (non cambia nulla e la scelta di prima si memorizza lo stesso, QC1 A,
  QC2 A). Casi: ``X|PDR|s0|a2|L3.7|card_u|0|32.2|card_u|1|33.0|press|0|39.5`` (finiva a 0, atteso 1) e
  ``X|DELTA|s1|a2|L0.5|card_u|1|24.2|card_u|0|26.2|press|1|30.2`` (finiva a 1, atteso 0). Foglio Logiche F6 «SE DURANTE
  L'ALLERTA SI SCEGLIE VELOCITA' 0 NON CAMBIA NULLA (VMC GIA' FERMA) E A FINE ALLERTA TORNA LA VELOCITA' DI PRIMA, CIOE'
  L'ULTIMA SCELTA FATTA PRIMA DELLO 0», D6 «SCEGLIERE VELOCITA' 1 NON CAMBIA LA MEMORIA, ... ANCHE SUBITO DOPO UN'ALTRA
  SCELTA: QUELLA VIENE MEMORIZZATA LO STESSO».

- Q10B-4: con il tempo della VMC noto (senza la «t») un tasto della finestra Telecomando non spiega la lettura della sua
  velocita', almeno quel tempo piu' 1 secondo dopo l'invio, nemmeno se la velocita' di prima e' stata riletta almeno
  quel tempo piu' 1 secondo e almeno 8 secondi dopo l'invio da una lettura che non e' ravvicinata (regola S4-2; prima
  solo una lettura ravvicinata, Q9A-9): e' la rilettura allo scadere di un'attesa che dopo 8 secondi non aspetta piu' il
  tasto (la VMC l'ha gia' eseguito e una scelta dall'App l'ha cambiato senza una lettura). Caso:
  ``X|CO2|s0|a2|L3.7|card_u|1|24.2|card_u|3|28.0|press|1|32.0|press|3|37.0`` (tempo noto 4,0; Velocita' 1 riletta a
  32, 34 e 36 s dalla rilettura allo scadere della memoria degli Inquinanti; la Velocita' 3 dall'App letta a 37,0 era
  presa per l'arrivo del tasto 3 e il comando 1 della memoria la cancellava: finiva a 0, atteso 3 o 1; Foglio A27 N.B.
  «UNA VELOCITA' SCELTA MENTRE UN COMANDO DELL'AUTOMAZIONE E' ANCORA IN VIAGGIO VERSO LA VMC NON VIENE CANCELLATA»).

Le prove «rilievo» falliscono su 0ddd7f6 (codice del giro Q9a) e passano dopo; le prove «controllo» passano su tutti e
due. Il Registro gira passo per passo nei due modi (Home Assistant e nativo) con l'orologio finto (``freezer``).
"""

from __future__ import annotations

import pytest
from homeassistant.core import HomeAssistant

from custom_components.vmc_master.nativa.tabelle import DOMANI

from .test_v10313_registro import INIZIO, SCELTA, _sequenza

I = INIZIO
CHIAVI = ["0", "1", "2", "3", "4", "iperventilazione", "notturna", "freecooling"]
FC = ["input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling",
      "input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating"]
PDR = [f"input_boolean.vmc_master_spia_velocita_{k}_un_solo_avvio" for k in CHIAVI]
DELTA = [f"input_boolean.vmc_master_spia_velocita_{k}_delta_temp_verifica_soglia_valore" for k in CHIAVI]
CONFRONTO = "sensor.vmc_master_punto_di_rugiada_verifica_confronto"
SPENTE = ["input_boolean.vmc_master_spia_co2_o_voc", "input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr",
          "input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0",
          "input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia"]


def _metti(hass: HomeAssistant, entity_id: str, stato: str, timestamp: float) -> None:
    """Lo stato dell'entità del package e, se nella modalità nativa cambia dominio, anche della nativa (input_boolean ->
    binary_sensor o switch), con la stessa ora."""
    hass.states.async_set(entity_id, stato, timestamp=timestamp)
    dominio, nome = entity_id.split(".", 1)
    domani = DOMANI.get(f"{dominio}.{nome.removeprefix('vmc_master_')}")
    if domani and domani not in ("interna", dominio):
        hass.states.async_set(f"{domani}.{nome}", stato, timestamp=timestamp)


def _allerta(hass: HomeAssistant, allerta: str, memoria: str, inquinanti: bool = False) -> None:
    """Allerta in corso da prima della sequenza (memoria accesa 100 s prima dell'inizio)."""
    prima = I - 100
    for e in SPENTE:
        _metti(hass, e, "off", prima)
    _metti(hass, "input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr", "on", prima)
    if inquinanti:
        _metti(hass, "input_boolean.vmc_master_spia_co2_o_voc", "on", prima)
    if allerta == "pdr":
        _metti(hass, CONFRONTO, "Se ne sconsiglia l'impiego", prima)
        _metti(hass, "input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia", "off", prima)
        memorie = PDR
    else:
        _metti(hass, CONFRONTO, "Si consiglia l'impiego", prima)
        _metti(hass, "input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia", "on", prima)
        memorie = DELTA
    for e in memorie:
        _metti(hass, e, "on" if e == memorie[CHIAVI.index(memoria)] else "off", prima)


def _memorizzata(memorie: list[str], k: str, fc: bool) -> list[tuple[str, tuple[str, ...]]]:
    """Le azioni attese del passo nuovo: la memoria k accesa, le altre (e le spie della ripresa) spente."""
    acceso = memorie[CHIAVI.index(k)]
    return [("input_boolean.turn_on", (acceso,)),
            ("input_boolean.turn_off", tuple(sorted([e for e in memorie if e != acceso] + (FC if fc else []))))]


# ------------------------------------------------------------------------------------------------ Q10B-1
# tempo della VMC non noto; VMC ferma, tasto 0 a 6,2 (VMC gia' ferma), Velocita' 1 dall'App letta a 13,0
RILETTA = [("lettura", 0.0, 0), ("tasto", 6.2, 0), ("lettura", 13.0, 1)]


async def test_rilievo_q10b1_velocita_di_prima_riletta_dopo_8_secondi(hass: HomeAssistant, freezer) -> None:
    """Velocita' 1 riletta a 15,0 (8,8 s dopo il tasto, dal Rimando della Scelta): la Velocita' 0 letta a 18,0 (11,8 s dopo
    il tasto) e' una scelta (0ddd7f6: arrivo del tasto 0, l'ultima scelta restava la Velocita' 1)."""
    dopo = _sequenza(hass, freezer, [*RILETTA, ("lettura", 15.0, 1), ("lettura", 18.0, 0)])
    assert dopo[-1][SCELTA] == f"00000|{I + 18.0}|lettura"


@pytest.mark.parametrize(("nome", "riletture"), [
    ("senza rilettura", []),
    ("riletta 7,8 s dopo il tasto", [("lettura", 14.0, 1)]),
])
async def test_controllo_q10b1_senza_rilettura_dopo_8_secondi(hass: HomeAssistant, freezer, nome: str,
                                                              riletture: list) -> None:
    """Senza una rilettura almeno 8 s dopo il tasto la Velocita' 0 letta 11,8 s dopo e' ancora l'arrivo del tasto (regola
    S1-TASTO, 13 s), come prima."""
    dopo = _sequenza(hass, freezer, [*RILETTA, *riletture, ("lettura", 18.0, 0)])
    assert dopo[-1][SCELTA] == f"00001|{I + 13.0}|lettura", nome


async def test_controllo_q10b1_dopo_13_secondi(hass: HomeAssistant, freezer) -> None:
    """Dopo 13 s il tasto e' eseguito comunque e la lettura e' una scelta, come prima."""
    dopo = _sequenza(hass, freezer, [*RILETTA, ("lettura", 19.3, 0)])
    assert dopo[-1][SCELTA] == f"00000|{I + 19.3}|lettura"


# ------------------------------------------------------------------------------------------------ Q10B-4
# tempo della VMC noto (4,0, misurato sul comando 1 delle 1,0 letto a 5,0); tasto 3 a 10,0 con la VMC a 1, Velocita' 3
# dall'App letta a 19,0 (9 s dopo il tasto)
NOTA = [("lettura", 0.0, 0), ("comando", 1.0, 1), ("lettura", 5.0, 1), ("tasto", 10.0, 3)]


async def test_rilievo_q10b4_tempo_noto_velocita_di_prima_riletta_dopo_8_secondi(hass: HomeAssistant, freezer) -> None:
    """Velocita' 1 riletta a 14,0, 16,0 e 18,0 (non ravvicinate: il comando 1 e' di 13 s prima), l'ultima 8,0 s dopo il
    tasto: la Velocita' 3 letta a 19,0 e' una scelta (0ddd7f6: arrivo del tasto 3, l'ultima scelta restava il tasto)."""
    dopo = _sequenza(hass, freezer, [*NOTA, *[("lettura", t, 1) for t in (14.0, 16.0, 18.0)], ("lettura", 19.0, 3)])
    assert dopo[-1][SCELTA] == f"00003|{I + 19.0}|lettura"


@pytest.mark.parametrize(("nome", "riletture"), [
    ("senza rilettura", []),
    ("riletta 7,9 s dopo il tasto", [14.0, 16.0, 17.9]),
])
async def test_controllo_q10b4_tempo_noto_senza_rilettura_dopo_8_secondi(hass: HomeAssistant, freezer, nome: str,
                                                                         riletture: list) -> None:
    """Senza una rilettura almeno 8 s dopo il tasto (e senza una lettura ravvicinata) la Velocita' 3 letta 9 s dopo e'
    ancora l'arrivo del tasto, come prima."""
    dopo = _sequenza(hass, freezer, [*NOTA, *[("lettura", t, 1) for t in riletture], ("lettura", 19.0, 3)])
    assert dopo[-1][SCELTA] == f"00003|{I + 10.0}|scheda", nome


# ------------------------------------------------------------------------------------------------ Q10B-2
# Lim. Δ PdR con la memoria 0: tasto 0 a 6,2 (VMC gia' ferma, tempo non noto), tasto 1 a 7,0 letto a 13,0 (il tasto 0
# resta in viaggio in dubbio, regola FQ2), Velocita' 0 dall'App letta a 18,0 e presa per l'arrivo del tasto 0
PDR_B = [("lettura", 0.0, 0), ("tasto", 6.2, 0), ("tasto", 7.0, 1), ("lettura", 13.0, 1), ("lettura", 18.0, 0)]
# Δ Temp. con la memoria 1: tasto 1 a 4,2 (VMC gia' a 1), tasto 0 a 6,2 letto a 7,0 (tempo 0,8 con la «t», il tasto 1
# resta in viaggio in dubbio), Velocita' 1 dall'App letta a 11,0 e presa per l'arrivo del tasto 1
DELTA_B = [("lettura", 0.0, 1), ("tasto", 4.2, 1), ("tasto", 6.2, 0), ("lettura", 7.0, 0), ("lettura", 11.0, 1)]


async def test_rilievo_q10b2_lim_pdr_tasto_0_prima_dell_ultima_scelta(hass: HomeAssistant, freezer) -> None:
    """La Velocita' 0 presa per l'arrivo del tasto 0 mandato prima del tasto 1: la Velocita' 1 diventa subito la memoria
    del Lim. Δ PdR, anche al posto della ripresa in Free Cool./Heat. (0ddd7f6: niente, la Velocita' 1 si perdeva)."""
    _allerta(hass, "pdr", "0")
    dopo = _sequenza(hass, freezer, PDR_B)
    assert dopo[-1][SCELTA] == f"00001|{I + 7.0}|scheda"
    assert dopo[-1]["spie"] == _memorizzata(PDR, "1", True)
    assert all(not testi["spie"] for testi in dopo[:-1])


async def test_rilievo_q10b2_lim_pdr_nell_attesa_della_fine(hass: HomeAssistant, freezer) -> None:
    """Condizione rientrata 10 s prima della lettura (nell'attesa della fine, 16 s): la Velocita' 1 diventa la memoria
    (0ddd7f6: niente)."""
    _allerta(hass, "pdr", "0")
    _metti(hass, CONFRONTO, "Si consiglia l'impiego", I + 8.0)
    dopo = _sequenza(hass, freezer, PDR_B)
    assert dopo[-1]["spie"] == _memorizzata(PDR, "1", True)


async def test_rilievo_q10b2_delta_tasto_1_prima_dell_ultima_scelta(hass: HomeAssistant, freezer) -> None:
    """La Velocita' 1 presa per l'arrivo del tasto 1 mandato prima del tasto 0: la Velocita' 0 diventa subito la memoria
    del Δ Temp. e la ripresa in Free Cool./Heat. si annulla (0ddd7f6: niente, a fine allerta la Velocita' 1)."""
    _allerta(hass, "delta", "1")
    dopo = _sequenza(hass, freezer, DELTA_B)
    assert dopo[-1][SCELTA] == f"00000|{I + 6.2}|scheda"
    assert dopo[-1]["spie"] == _memorizzata(DELTA, "0", True)


async def test_rilievo_q10b2_delta_velocita_3(hass: HomeAssistant, freezer) -> None:
    """Lo stesso con la Velocita' 3 (le spie della ripresa in Free Cool./Heat. non si toccano)."""
    _allerta(hass, "delta", "1")
    eventi = [("lettura", 0.0, 1), ("tasto", 4.2, 1), ("tasto", 6.2, 3), ("lettura", 7.0, 3), ("lettura", 11.0, 1)]
    dopo = _sequenza(hass, freezer, eventi)
    assert dopo[-1]["spie"] == _memorizzata(DELTA, "3", False)


async def test_controllo_q10b2_tasto_dopo_l_ultima_scelta(hass: HomeAssistant, freezer) -> None:
    """Tasto 0 premuto dopo il tasto 1: e' lui l'ultima scelta e la sua lettura non cambia le memorie, come prima."""
    _allerta(hass, "pdr", "0")
    eventi = [("lettura", 0.0, 0), ("tasto", 6.2, 1), ("lettura", 7.0, 1), ("tasto", 8.0, 0), ("lettura", 13.0, 0)]
    dopo = _sequenza(hass, freezer, eventi)
    assert dopo[-1][SCELTA] == f"00000|{I + 8.0}|scheda"
    assert dopo[-1]["spie"] == []


@pytest.mark.parametrize(("nome", "allerta", "memoria", "inquinanti", "confronto"), [
    ("memoria gia' 1", "pdr", "1", False, None),
    ("Inquinanti in corso", "pdr", "0", True, None),
    ("Lim. Δ PdR rientrato da 20 s", "pdr", "0", False, -2.0),
])
async def test_controllo_q10b2_senza_la_regola(hass: HomeAssistant, freezer, nome: str, allerta: str, memoria: str,
                                               inquinanti: bool, confronto: float | None) -> None:
    """Con la memoria gia' uguale all'ultima scelta, con gli Inquinanti in corso (la Velocita' 0 vale per loro) o dopo
    l'attesa della fine del Lim. Δ PdR le memorie non cambiano, come prima."""
    _allerta(hass, allerta, memoria, inquinanti)
    if confronto is not None:
        _metti(hass, CONFRONTO, "Si consiglia l'impiego", I + confronto)
    dopo = _sequenza(hass, freezer, PDR_B)
    assert dopo[-1]["spie"] == [], nome


async def test_controllo_q10b2_lettura_che_e_una_scelta(hass: HomeAssistant, freezer) -> None:
    """Senza il tasto 0 in viaggio la Velocita' 0 letta e' una scelta (la regola QC1 e' del Rimando della Scelta): il
    Registro non cambia le memorie, come prima."""
    _allerta(hass, "pdr", "0")
    eventi = [("lettura", 0.0, 0), ("tasto", 7.0, 1), ("lettura", 13.0, 1), ("lettura", 18.0, 0)]
    dopo = _sequenza(hass, freezer, eventi)
    assert dopo[-1][SCELTA] == f"00000|{I + 18.0}|lettura"
    assert dopo[-1]["spie"] == []


def test_descrizione_dice_le_regole() -> None:
    """La descrizione del Registro dice le tre regole nuove."""
    from .test_v10312_rimando import _registro

    descrizione = " ".join(_registro()["description"].split())
    assert ("ma non se la velocità di prima è stata riletta almeno 8 secondi dopo l'invio (per esempio dal Rimando della "
            "Scelta: la VMC lo aveva già eseguito)") in descrizione
    assert ("l'ultima scelta diventa subito la velocità memorizzata: la lettura può essere l'arrivo del tasto, che "
            "cancella la scelta, o una scelta dall'App della velocità dell'allerta, che non cambia nulla") in descrizione
    # Quattro scelte Q10 (Q10U-4, unione del giro Q10): nella frase della regola S4-2 fra la lettura ravvicinata e
    # l'altra rilettura c'è la condizione di Q10A-5 per un tasto in dubbio, e l'altra rilettura vale anche per lui;
    # PRIMA il testo del ramo q10b, «... da un comando dell'automazione, o da un'altra rilettura ... il tasto)»
    assert "da una lettura ravvicinata, entro 7 secondi da un comando dell'automazione (un tasto in dubbio solo" in descrizione
    assert ("dopo quella lettura), o da un'altra rilettura almeno 8 secondi dopo l'invio (per esempio la rilettura allo "
            "scadere di un'attesa, che dopo 8 secondi non aspetta più il tasto; anche per un tasto in dubbio)") in descrizione
