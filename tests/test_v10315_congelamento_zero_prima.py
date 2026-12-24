"""10.3.15, giro 2 del controllo completo, punto 7 (domanda Q5 del modello del Foglio Logiche, proposta A): Congelamento con
la Velocità 0 premuta nella finestra Telecomando poco prima dell'inizio, mai letta prima dell'inizio ed eseguita dalla VMC
poco prima del comando del Congelamento o durante l'allerta.

Casi (Classe A del controllo completo): A|CONG|s1|a2|L0.5|card_u|0|9.7 (VMC a Velocità 1, tasto 0 a 9,7 s, eseguito dalla
VMC a 10,2 s, durante il Congelamento partito a 10,0 s) e A|CONG|s3|a2|L3.7|card_u|0|6.3 (VMC lenta: eseguito a 10,0 s):
da decidere Q5 sul codice unito del giro 1 (1481996), 252 casi; A|CONG|s1|a2|L0.5|card_u|0|8.5 (eseguito a 9,0 s, prima
dell'inizio, mai letto: Home Assistant legge la velocità ogni 5 secondi): sbagliato, 120 casi. A fine Congelamento il
ripristino rimandava la velocità memorizzata all'inizio (la velocità letta, quella di prima del tasto): Velocità 1.

Foglio Logiche C6 «A FINE ALLERTA: RIPRISTINO DELLA VELOCITA' IN USO» (il tasto della finestra Telecomando è un comando che
Home Assistant vede subito, voce 17: la velocità in uso all'inizio è quella del tasto) e la proposta A del punto 7 (giro 2):
il tasto premuto prima del Congelamento (al massimo 12 secondi prima e mai letto prima dell'inizio, conferma C2) è la
velocità in uso anche se è la Velocità 0 e la VMC lo esegue durante l'allerta: a fine allerta la VMC resta ferma.

Correzione (variabile ``scelta_fine_congelamento`` della fine del Congelamento, regola del giro 1 per i tasti 1-6): vale
anche la Velocità 0, salvo il tasto premuto nello stesso decimo di secondo dell'inizio (ora del tasto al decimo, ora
dell'inizio esatta: confronto al decimo, come le altre regole dello «stesso istante», decisioni 2 e 7), che è una scelta
durante l'allerta e con la Velocità 0 non cambia nulla (C6).

Prove con i passi veri dell'automazione eseguiti da Home Assistant (comandi di velocità finti) e con il modello reso da
Home Assistant e dal codice tradotto della modalità nativa. Sul codice unito del giro 1 (1481996) falliscono le prove con
«rilievo» nel nome e quelle del modello nei casi nuovi; passano quelle con «controllo».
"""

from __future__ import annotations

import math
import time

import pytest
from homeassistant.core import HomeAssistant

from .test_v10312_rimando import Contesto, TimerDelMotore, _rendi, modelli_nativi
from .test_v10313_osservazioni import LETTURE, SPIA_GELO, _comuni, _esegui_trigger, _letture, _passo
from .test_v10313_registro import SCELTA
from .test_v10315_congelamento_tasto_prima import COMANDO, DURATA, SOGLIA_GELO, _memoria


def _fine_congelamento(hass: HomeAssistant, memoria: int, codice: int, anticipo: float, fonte: str = "scheda",
                       resto: float = 0.04, **letture: float) -> dict[str, str]:
    """Fine Congelamento (temperatura risalita adesso), iniziato circa 16 s fa con la memoria ``memoria`` accesa all'inizio
    e la VMC letta a Velocità 0. L'ora dell'inizio ha ``resto`` secondi oltre un decimo esatto (0,04: il decimo
    dell'inizio è quel decimo; 0,06: il decimo dopo). Ultima scelta ``codice`` (fonte ``fonte``) registrata al decimo
    ``anticipo`` secondi prima di quel decimo esatto (negativo: dopo). Registro delle letture: ``memoria`` letta 100 s
    fa, Velocità 0 letta 1 s dopo l'inizio (il comando del Congelamento), più ``letture`` (secondi rispetto all'inizio)."""
    adesso = time.time()
    decimo = math.floor((adesso - DURATA) * 10) / 10
    inizio = decimo + resto
    for entita in (SPIA_GELO, _memoria(memoria)):
        # la modalità nativa legge le spie come binary_sensor (stesso nome)
        hass.states.async_set(entita, "on", timestamp=inizio)
        hass.states.async_set(entita.replace("input_boolean.", "binary_sensor."), "on", timestamp=inizio)
    hass.states.async_set(SOGLIA_GELO, "No", timestamp=adesso)
    ore = {f"v{memoria}": adesso - 100}
    if memoria != 0:
        ore["v0"] = inizio + 1
    ore.update({k: inizio + v for k, v in letture.items()})
    return {**_comuni("Velocità 0"), SPIA_GELO: "on", _memoria(memoria): "on", SOGLIA_GELO: "No",
            SCELTA: f"0000{codice}|{decimo - anticipo:.1f}|{fonte}", LETTURE: _letture(**ore)}


@pytest.mark.parametrize(("memoria", "anticipo", "letture"), [
    (1, 1.5, {}),                     # A|CONG|s1|a2|L0.5|card_u|0|8.5: eseguito prima dell'inizio, mai letto (sbagliato)
    (1, 0.3, {}),                     # A|CONG|s1|a2|L0.5|card_u|0|9.7: eseguito durante (Q5)
    (3, 3.7, {}),                     # A|CONG|s3|a2|L3.7|card_u|0|6.3: VMC lenta, eseguito all'inizio (Q5)
    (6, 4.7, {}),                     # A|CONG|s6|a2|L3.7|card_u|0|5.3: VMC lenta, eseguito prima, mai letto (sbagliato)
    (4, 0.1, {}),                     # tasto nel decimo prima di quello dell'inizio
    (5, 2.0, {"v5": -6.0}),           # Iperventilazione letta prima del tasto (non fra il tasto e l'inizio)
])
async def test_rilievo_velocita_0_premuta_prima_del_congelamento(hass: HomeAssistant, memoria: int, anticipo: float,
                                                                 letture: dict[str, float]) -> None:
    """A fine Congelamento la VMC resta a Velocità 0 (sulla base: il ripristino rimandava la velocità memorizzata)."""
    stati = _fine_congelamento(hass, memoria, 0, anticipo, **letture)
    assert (await _esegui_trigger(hass, "Congelamento OFF", stati))[:1] == [COMANDO[0]]


async def test_rilievo_inizio_nel_decimo_dopo(hass: HomeAssistant) -> None:
    """Tasto registrato al decimo X, inizio a X + 0,06 s (decimo X + 0,1): non è lo stesso decimo, vale come velocità in
    uso."""
    stati = _fine_congelamento(hass, 2, 0, 0.0, resto=0.06)
    assert (await _esegui_trigger(hass, "Congelamento OFF", stati))[:1] == [COMANDO[0]]


async def test_rilievo_registro_delle_letture_vuoto(hass: HomeAssistant) -> None:
    """«Mai letto» anche con il registro delle letture vuoto (riparte vuoto a ogni avvio di Home Assistant)."""
    stati = {**_fine_congelamento(hass, 2, 0, 1.0), LETTURE: ""}
    assert (await _esegui_trigger(hass, "Congelamento OFF", stati))[:1] == [COMANDO[0]]


@pytest.mark.parametrize(("nome", "memoria", "anticipo", "fonte", "letture", "atteso"), [
    # tasto nello stesso decimo di secondo dell'inizio (decisioni 2 e 7): scelta durante l'allerta, nessun effetto (C6)
    ("stesso_decimo", 1, 0.0, "scheda", {}, 1),
    # un'altra velocità letta fra il tasto e l'inizio: è la velocità in uso, memorizzata all'inizio
    ("cambio_letto", 3, 3.0, "scheda", {"v3": -1.0}, 3),
    # tasto premuto più di 12 secondi prima dell'inizio e mai letto: non è un tasto degli ultimi secondi
    ("tasto_vecchio", 2, 12.5, "scheda", {}, 2),
    # App Air Guard / telecomando della VMC (fonte «lettura»): è già una lettura (conferma C3), nessuna regola nuova
    ("app_prima", 2, 1.0, "lettura", {}, 2),
    # Velocità 0 scelta durante l'allerta: non cambia nulla (C6), regola di prima invariata
    ("scelta_durante", 4, -3.0, "scheda", {}, 4),
])
async def test_controllo_fine_congelamento(hass: HomeAssistant, nome: str, memoria: int, anticipo: float, fonte: str,
                                           letture: dict[str, float], atteso: int) -> None:
    stati = _fine_congelamento(hass, memoria, 0, anticipo, fonte, **letture)
    assert (await _esegui_trigger(hass, "Congelamento OFF", stati))[:1] == [COMANDO[atteso]], nome


@pytest.mark.parametrize(("caso", "atteso"), [
    ("prima", "0"), ("durante_l37", "0"), ("decimo_dopo", "0"), ("registro_vuoto", "0"), ("stesso_decimo", ""),
    ("tasto_vecchio", ""), ("cambio_letto", ""), ("app_prima", ""), ("scelta_durante", "")])
async def test_modello_uguale_nel_motore_nativo(hass: HomeAssistant, caso: str, atteso: str) -> None:
    """La variabile ``scelta_fine_congelamento`` resa da Home Assistant e dal codice tradotto della modalità nativa."""
    tabella = {"prima": (1, 1.5, "scheda", {}, 0.04), "durante_l37": (3, 3.7, "scheda", {}, 0.04),
               "decimo_dopo": (2, 0.0, "scheda", {}, 0.06), "registro_vuoto": (2, 1.0, "scheda", {}, 0.04),
               "stesso_decimo": (1, 0.0, "scheda", {}, 0.04), "tasto_vecchio": (2, 12.5, "scheda", {}, 0.04),
               "cambio_letto": (3, 3.0, "scheda", {"v3": -1.0}, 0.04), "app_prima": (2, 1.0, "lettura", {}, 0.04),
               "scelta_durante": (4, -3.0, "scheda", {}, 0.04)}
    memoria, anticipo, fonte, letture, resto = tabella[caso]
    stati = _fine_congelamento(hass, memoria, 0, anticipo, fonte, resto, **letture)
    if caso == "registro_vuoto":
        stati[LETTURE] = ""
    for entita, stato in stati.items():
        hass.states.async_set(entita, stato)
        if entita.startswith("input_boolean."):
            hass.states.async_set(entita.replace("input_boolean.", "binary_sensor."), stato)
    testo = _passo("Ultima Scelta di Velocità dell'Utente registrata dopo l'inizio del Congelamento")["variables"][
        "scelta_fine_congelamento"]
    assert _rendi(hass, testo, {}).strip() == atteso
    # confronto esatto del testo (_rendi confronta esatti solo i risultati vero/falso)
    (funzione,) = [f for f in vars(modelli_nativi).values() if (getattr(f, "sorgente", None) or "").strip() == testo.strip()]
    contesto = Contesto(hass)
    contesto.timer = TimerDelMotore(contesto, {})
    try:
        assert funzione(contesto, {}).strip() == atteso
    finally:
        contesto.timer.ferma()
