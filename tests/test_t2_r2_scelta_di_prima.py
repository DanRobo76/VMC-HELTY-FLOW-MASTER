"""Tre scelte T2 (r2, gruppi B1 e B2 dell'Umidità, QC2 = A): la scelta di prima del Registro Comandi e Scelte.

Foglio Logiche A21 «LA STESSA VELOCITA' DI AVVIO NON CAMBIA NULLA», D6 «SCEGLIERE VELOCITA' 1 NON CAMBIA LA MEMORIA»;
QC2 proposta A (decisioni.md): la velocità dell'allerta scelta meno di 4 s dopo un'altra scelta non ancora memorizzata
non cambia nulla, la scelta di prima viene memorizzata lo stesso; A21 «UN TASTO DELLA FINESTRA TELECOMANDO PREMUTO
DURANTE L'UMIDITA' (PARTITA DA QUALSIASI VELOCITA') VALE COME SCELTA ANCHE SE HOME ASSISTANT NON L'HA LETTO».

Casi (Umidità partita da 0, velocità di avvio Notturna):
- T|UMID|s0|a6|L0.5|card_u|0|44.0|card_u|3|45.0|card_u|6|45.2 (B1): il tasto 3, eseguito senza essere letto, era tolto
  dal viaggio dalla lettura del tasto 6 e la variabile ``qc2_velocita_scelta_prima`` non lo vedeva più: a fine Umidità
  la VMC tornava a 0 (atteso 3);
- T|UMID|s0|a6|L0.5|card_u|1|44.0|card_u|0|48.6|card_u|6|49.5 (B1): il tasto 0 mai letto dopo la Velocità 1 letta: la
  Velocità 1 diventava la memoria (QC2) e tornava a fine Umidità anche dalla variabile ``velocita_tenuta`` (atteso 0);
- T|UMID|s0|a6|L3.7|card_u|1|44.0|card_u|0|46.0|card_u|6|47.1 (B2): la lettura della Velocità 1 era l'arrivo del tasto
  1, mandato prima del tasto 0: sembrava una scelta e diventava la memoria (atteso 0);
- T|UMID|s0|a6|L3.7|card_u|1|44.0|press|0|46.3|card_u|6|53.4 (C2): la Velocità 0 dall'App cancellata dall'arrivo del
  tasto 1 mandato prima: a fine Umidità ``velocita_tenuta`` prendeva la Velocità 1 letta (l'arrivo del tasto) per la
  velocità scelta prima (atteso 0).
Correzione: nuovo aiutante interno «Scelta di Velocità dell'Utente di Prima» (``input_text.vmc_master_scelta_di_prima``):
il Registro, prima di annotare una scelta con un'altra velocità (tasto o lettura), vi copia l'ultima scelta di prima;
``qc2_velocita_scelta_prima`` e, a fine Umidità, ``velocita_tenuta`` prendono quella scelta, se fatta dopo l'ultima
memoria, come velocità scelta prima (le letture dopo di lei non sono scelte: sono arrivi di comandi o di tasti; in
``velocita_tenuta`` non vale prima di un comando o di un tasto in viaggio trovato dopo di lei). La velocità letta
scelta prima di un tasto ancora in viaggio, che resta l'ultima scelta (variabile ``tasto_non_eseguito`` del Registro),
diventa la scelta di prima (caso
X|UMID|s0|a6|L3.7|press|1|44.0|press|0|44.2|card_u|6|44.4: senza, la scelta di prima restava l'App 1 e a fine Umidità
la VMC andava a 1, atteso 0). Gemello del Δ Temp.: ``scelta_prima_della_velocita_1`` prende la scelta di prima allo
stesso modo (X|DELTA|s0|a2|L0.5|card_u|3|20.0|card_u|0|21.0|card_u|1|21.2: il tasto 0 eseguito senza essere letto si
perdeva e a fine Δ Temp. la VMC tornava a 3, atteso 0).

Sul codice di 914db38 falliscono le prove «rilievo»; passano le prove «controllo».
"""

from __future__ import annotations

from typing import Any

import pytest
from homeassistant.core import HomeAssistant
from homeassistant.helpers.template import Template

from .test_v10312_rimando import _automazione, _package
from .test_v10313_registro import INIZIO, SCELTA, _sequenza

PRIMA = "input_text.vmc_master_scelta_di_prima"
I = INIZIO


def _variabile(nome: str) -> str:
    """Il testo della variabile ``nome`` dell'automazione (una sola definizione)."""
    trovati: list[str] = []

    def cerca(x: Any) -> None:
        if isinstance(x, dict):
            for k, v in x.items():
                if k == nome and isinstance(v, str):
                    trovati.append(v)
                cerca(v)
        elif isinstance(x, list):
            for v in x:
                cerca(v)

    cerca(_automazione())
    (testo,) = trovati
    return testo


def _stati(hass: HomeAssistant, stati: dict[str, tuple[str, float] | str]) -> None:
    for entita, valore in stati.items():
        if isinstance(valore, tuple):
            hass.states.async_set(entita, valore[0], timestamp=valore[1])
        else:
            hass.states.async_set(entita, valore)


def _umidita(scelta: str, prima: str, letture: str, viaggio: str) -> dict:
    return {
        "input_select.vmc_master_speed_umidita": "Notturna",
        "input_boolean.vmc_master_umidita_verifica_soglia_valore_spia": ("on", I + 38.0),
        "input_boolean.vmc_master_spia_umidita_velocita_0": ("on", I + 38.0),
        "input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0": ("off", I + 30.0),
        "input_text.vmc_master_ultima_scelta_utente": scelta,
        PRIMA: prima,
        "input_text.vmc_master_ultime_letture_velocita": letture,
        "input_text.vmc_master_ultimi_comandi_automazione": "|".join(
            ["0.0"] * 6 + [str(I + 38.0), "0.0"] + ["0.0"] * 6 + [str(I + 38.0), "0.0"]),
        "input_text.vmc_master_comandi_in_viaggio": viaggio,
    }


# B1: tasto 0 a 44,0 (letto 45,0), tasto 3 a 45,0 (eseguito senza lettura), tasto 6 a 45,2 (letto 49,0)
B1_TRE = _umidita(f"00006|{I + 45.2}|scheda", f"00003|{I + 45.0}|scheda",
                  f"{I + 45.0}|0.0|0.0|0.0|0.0|0.0|{I + 49.0}|0.0", "3.8")


def _qc2(hass: HomeAssistant, stati: dict) -> int:
    _stati(hass, stati)
    variabili = {"trigger": {"id": "umidita_velocita_notturna"}, "qc2": "A", "umidita_velocita_di_avvio": "avvio_da_0",
                 "lettura_ripartenza_black_out": 0}
    return int(Template(_variabile("qc2_velocita_scelta_prima"), hass).async_render(variabili, parse_result=False))


def test_rilievo_aiutante_nel_package() -> None:
    """L'aiutante è nel blocco del Registro, escluso dal Recorder e nell'elenco di «Pulisci cronologia»."""
    package = _package()
    assert package["input_text"]["vmc_master_scelta_di_prima"]["max"] == 255
    assert PRIMA in package["recorder"]["exclude"]["entities"]


@pytest.mark.parametrize(("nome", "eventi", "attesa"), [
    ("tasto 3, tasto 6", [("lettura", 0.0, 0), ("tasto", 1.0, 3), ("tasto", 1.2, 6)], f"00003|{I + 1.0}|scheda"),
    # stessa velocità di nuovo: resta la scelta di prima che c'era
    ("tasto 3, tasto 6, tasto 6", [("lettura", 0.0, 0), ("tasto", 1.0, 3), ("tasto", 1.2, 6), ("tasto", 2.0, 6)],
     f"00003|{I + 1.0}|scheda"),
    # scelta dall'App dopo il tasto
    ("tasto 3, App 1", [("lettura", 0.0, 0), ("tasto", 1.0, 3), ("lettura", 2.0, 3), ("lettura", 4.0, 1)],
     f"00003|{I + 1.0}|scheda"),
    # X|UMID|s0|a6|L3.7|press|1|44.0|press|0|44.2|card_u|6|44.4: App 1, App 0 e tasto 6 subito dopo; la Velocità 0 letta
    # con il tasto ancora in viaggio (mandato da meno della latenza) è stata scelta prima del tasto, che resta l'ultima
    # scelta: è la scelta di prima, con l'ora della lettura
    ("App 1, App 0 letta dopo il tasto 6", [("lettura", 0.0, 0), ("comando", 0.5, 6), ("lettura", 4.5, 6),
                                            ("lettura", 6.0, 1), ("tasto", 6.5, 6), ("lettura", 7.0, 0)],
     f"00000|{I + 7.0}|lettura"),
])
async def test_rilievo_registro_scrive_la_scelta_di_prima(hass: HomeAssistant, freezer, nome: str,
                                                         eventi: list[tuple], attesa: str) -> None:
    """Il Registro copia l'ultima scelta di prima con un'altra velocità (Home Assistant e motore nativo uguali)."""
    dopo = _sequenza(hass, freezer, eventi)
    assert dopo[-1].get(PRIMA) == attesa, nome


async def test_rilievo_qc2_tasto_eseguito_senza_lettura(hass: HomeAssistant) -> None:
    """B1: il tasto 3 tolto dal viaggio è la velocità scelta prima (su 914db38 -1: a fine Umidità la Velocità 0)."""
    assert _qc2(hass, B1_TRE) == 3


async def test_rilievo_qc2_lettura_arrivo_del_tasto_di_prima(hass: HomeAssistant) -> None:
    """B2: tasto 1 a 44,0, tasto 0 a 46,0, comando 0 a 47,0, tasto 6 a 47,2; letture 1 a 48,0 (arrivo del tasto 1), 0 a
    50,0, 6 a 51,0: la scelta di prima è la Velocità 0, già la memoria (su 914db38 la Velocità 1)."""
    stati = _umidita(f"00006|{I + 47.2}|scheda", f"00000|{I + 46.0}|scheda",
                     f"{I + 50.0}|{I + 48.0}|0.0|0.0|0.0|0.0|{I + 51.0}|0.0", "3.8")
    stati["input_text.vmc_master_ultimi_comandi_automazione"] = "|".join(
        [str(I + 47.0)] + ["0.0"] * 5 + [str(I + 38.0), "0.0", "0"] + ["0.0"] * 5 + [str(I + 38.0), "0.0"])
    assert _qc2(hass, stati) == -1


@pytest.mark.parametrize(("nome", "prima", "attesa"), [
    # senza la scelta di prima: come prima (la Velocità 0 letta è la memoria)
    ("senza scelta di prima", "", -1),
    # scelta di prima fatta prima dell'ultima memoria (inizio dell'Umidità): non conta
    ("prima della memoria", f"00003|{I + 30.0}|scheda", -1),
    # scelta di prima annotata (segnata per un'allerta): non conta
    ("annotata", f"00003|{I + 45.0}|scheda|ALLERTA", -1),
    # scelta di prima uguale alla memoria
    ("uguale alla memoria", f"00000|{I + 44.0}|scheda", -1),
])
async def test_controllo_qc2(hass: HomeAssistant, nome: str, prima: str, attesa: int) -> None:
    assert _qc2(hass, {**B1_TRE, PRIMA: prima}) == attesa, nome


def _tenuta(hass: HomeAssistant, prima: str) -> str:
    """B1: tasto 1 a 44,0 (letto 45,0), tasto 0 a 48,7 e tasto 6 a 49,5 (letto 51,0, il tasto 0 mai letto); fine
    Umidità a 86,0."""
    stati = _umidita(f"00006|{I + 49.5}|scheda", prima, f"{I - 6.0}|{I + 45.0}|0.0|0.0|0.0|0.0|{I + 51.0}|0.0", "1.5")
    stati.update({"input_boolean.vmc_master_umidita_verifica_soglia_valore_spia": ("off", I + 86.0),
                  "sensor.vmc_master_alert_monitoraggio_umidita": ("Nessuna Allerta", I + 80.0),
                  "sensor.vmc_master_status_ventola_lettura_codice_interpretato": "Notturna"})
    _stati(hass, stati)
    variabili = {"trigger": {"id": "spia_umidita_off"}, "qc2": "A", "umidita_partita_in_moto": False,
                 "lettura_ripartenza_black_out": 0}
    return Template(_variabile("velocita_tenuta"), hass).async_render(variabili, parse_result=False).strip()


async def test_rilievo_tenuta_tasto_0_mai_letto(hass: HomeAssistant) -> None:
    """A fine Umidità la Velocità 1 letta prima del tasto 0 mai letto non torna (su 914db38 «Velocità 1»)."""
    assert _tenuta(hass, f"00000|{I + 48.7}|scheda") == ""


async def test_rilievo_tenuta_lettura_dopo_la_scelta_di_prima(hass: HomeAssistant) -> None:
    """La Velocità 1 letta dopo la scelta di prima (Velocità 0 dall'App letta a 44,5 s) è l'arrivo di un tasto mandato
    prima, non una scelta: come T|UMID|s0|a6|L3.7|card_u|1|44.0|press|0|46.3|card_u|6|53.4 (gruppo C2), a fine
    Umidità non torna (su 914db38 «Velocità 1»)."""
    assert _tenuta(hass, f"00000|{I + 44.5}|lettura") == ""


async def test_controllo_tenuta_senza_scelta_di_prima(hass: HomeAssistant) -> None:
    """Senza la scelta di prima (o con una dall'App fatta prima dell'ultima memoria) resta come prima.

    Quattro scelte Q2 (Q4B-4b): con un tasto della finestra Telecomando come scelta di prima, anche fatto prima
    dell'ultima memoria, la Velocità 1 letta dopo non è più la velocità tenuta (il Registro non l'ha presa per una
    scelta: è l'arrivo di un tasto più vecchio); prima qui il tasto 3 delle 30,0 s, che con il tasto 1 delle 44,0 s
    annotato dal Registro non può essere la scelta di prima del tasto 6."""
    assert _tenuta(hass, "") == "Velocità 1"
    assert _tenuta(hass, f"00003|{I + 30.0}|lettura") == "Velocità 1"


def _delta(hass: HomeAssistant, prima: str, viaggio: str = "0.6") -> int:
    """Gemello del Δ Temp. (X|DELTA|s0|a2|L0.5|card_u|3|20.0|card_u|0|21.0|card_u|1|21.2): allerta da 10,0, fine
    della condizione a 15,0; tasto 3 a 20,0 (letto 20,6), tasto 0 a 21,0 (eseguito senza lettura) e tasto 1 a 21,2
    (letto 21,8)."""
    _stati(hass, {
        "input_text.vmc_master_ultima_scelta_utente": f"00001|{I + 21.2}|scheda",
        PRIMA: prima,
        "sensor.vmc_master_delta_temp_verifica_soglia": ("off", I + 15.0),
        "input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia": ("on", I + 10.0),
        "sensor.vmc_master_status_ventola_lettura_codice_interpretato": "Velocità 1",
        "input_text.vmc_master_ultime_letture_velocita": f"{I + 5.0}|{I + 21.8}|0.0|{I + 20.6}|0.0|0.0|0.0|0.0",
        "input_text.vmc_master_ultimi_comandi_automazione": "|".join(
            ["0.0", str(I + 10.0)] + ["0.0"] * 6 + ["0.0", str(I + 10.0)] + ["0.0"] * 6),
        "input_text.vmc_master_comandi_in_viaggio": viaggio,
    })
    variabili = {"trigger": {"id": "delta_temp_OFF"}, "qc2": "A"}
    return int(Template(_variabile("scelta_prima_della_velocita_1"), hass).async_render(variabili, parse_result=False))


async def test_rilievo_delta_tasto_eseguito_senza_lettura(hass: HomeAssistant) -> None:
    """Il tasto 0 tolto dal viaggio dalla lettura del tasto 1 è la velocità scelta prima della Velocità 1 [Foglio Logiche
    D6 «SCEGLIERE VELOCITA' 1 NON CAMBIA LA MEMORIA»] (su 914db38 la Velocità 3: a fine Δ Temp. la VMC tornava a 3)."""
    assert _delta(hass, f"00000|{I + 21.0}|scheda") == 0


@pytest.mark.parametrize(("nome", "prima", "viaggio", "attesa"), [
    # senza la scelta di prima: come prima (la Velocità 3 letta)
    ("senza scelta di prima", "", "0.6", 3),
    # scelta di prima fatta prima dell'inizio dell'allerta: non conta
    ("prima dell'allerta", f"00000|{I + 8.0}|scheda", "0.6", 3),
    # un tasto in viaggio «in dubbio» premuto dopo la scelta di prima: resta lui
    ("tasto in viaggio dopo", f"00000|{I + 21.0}|scheda", f"0.6|6@{I + 21.1}@", 6),
])
async def test_controllo_delta(hass: HomeAssistant, nome: str, prima: str, viaggio: str, attesa: int) -> None:
    assert _delta(hass, prima, viaggio) == attesa, nome
