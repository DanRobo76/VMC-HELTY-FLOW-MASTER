"""10.3.15, giro 1 del controllo completo (differenza D1 del modello del Foglio Logiche): Congelamento con il tasto della
finestra Telecomando premuto poco prima dell'inizio e mai letto prima dell'inizio.

Caso (Classe A del controllo completo, per esempio A|CONG|s0|a2|L0.5|card_u|1|8.5): VMC a Velocità 0, tasto Velocità 1
della finestra Telecomando a 8,5 s; la VMC lo esegue a 9,0 s; la temperatura esterna scende a -19 °C a 10,0 s e il
Congelamento parte subito (TIMING 0) con il comando Velocità 0. Home Assistant legge la velocità ogni 5 secondi: fra il
tasto e il comando del Congelamento nessuna lettura ha mostrato la Velocità 1, quindi all'inizio dell'allerta la velocità
letta (e memorizzata dal Congelamento) era ancora la Velocità 0 di prima del tasto. A fine Congelamento il ripristino
rimandava la Velocità 0. Lo stesso con la VMC lenta (tasto eseguito durante il Congelamento, letto dopo l'inizio:
A|CONG|s0|a2|L3.7|card_u|4|7.0) e da ogni velocità di partenza (A|CONG|s1|a2|L0.5|card_u|2|9.0: ripristino 1, atteso 2).

Foglio Logiche C6 «A FINE ALLERTA: RIPRISTINO DELLA VELOCITA' IN USO»: il tasto della finestra Telecomando è un comando
che Home Assistant vede subito (voce 17), quindi la velocità in uso all'inizio del Congelamento è quella del tasto; A27
N.B. «UNA VELOCITA' SCELTA NEGLI ULTIMI SECONDI DI UN'ATTESA VALE ANCHE SE NON E' ANCORA STATA LETTA». Se la VMC esegue il
tasto durante il Congelamento (domanda Q5: scelta prima o durante?) la risposta per le velocità diverse da 0 è la stessa
(C6 «A FINE ALLERTA VA ALLA VELOCITA' SCELTA»).

Correzione (variabile ``scelta_fine_congelamento`` della fine del Congelamento, la stessa regola del tasto mai letto delle
altre allerte, punto 13): l'ultima scelta dell'utente è un tasto della finestra Telecomando (non la Velocità 0) premuto nei
12 secondi prima dell'inizio del Congelamento (A27 N.B. «MAX 12 SECONDI» per un comando in viaggio), diverso dalla
velocità memorizzata all'inizio, e fra il tasto e l'inizio non c'è nessuna lettura della velocità nel registro delle
letture (con il registro vuoto, dopo un avvio di Home Assistant, vale come «mai letto») -> diventa la memoria del
Congelamento e il ripristino la manda. La Velocità 0 premuta prima resta come nella 10.3.15 unita (domanda Q5 aperta: il
codice non può sapere se la VMC l'ha eseguita prima o durante l'allerta).

Prove con i passi veri dell'automazione eseguiti da Home Assistant (comandi di velocità finti, aiuti di
``tests/test_v10313_osservazioni.py``) e con il modello reso da Home Assistant e dal codice tradotto della modalità
nativa. Sul codice unito della 10.3.15 (6483abf) falliscono le prove con «rilievo» nel nome e quelle del modello nei casi
nuovi; passano quelle con «controllo».
"""

from __future__ import annotations

import time

import pytest
from homeassistant.core import HomeAssistant

from .test_v10312_rimando import Contesto, TimerDelMotore, _rendi, modelli_nativi
from .test_v10313_osservazioni import LETTURE, SPIA_GELO, _comuni, _esegui_trigger, _letture, _passo
from .test_v10313_registro import SCELTA

NOMI = {0: "Velocità 0", 1: "Velocità 1", 2: "Velocità 2", 3: "Velocità 3", 4: "Velocità 4", 5: "Iperventilazione",
        6: "Notturna"}
CHIAVI = {0: "0", 1: "1", 2: "2", 3: "3", 4: "4", 5: "iperventilazione", 6: "notturna"}
COMANDO = {0: "vmc_master_velocita_0", 1: "vmc_master_velocita_1", 2: "vmc_master_velocita_2",
           3: "vmc_master_velocita_3", 4: "vmc_master_velocita_4", 5: "vmc_master_iperventilazione",
           6: "vmc_master_notturna"}
SOGLIA_GELO = "sensor.vmc_master_congelamento_verifica_soglia"
DURATA = 16.0     # il Congelamento è iniziato 16 s fa (Spia Congelamento accesa), la temperatura è risalita adesso


def _memoria(v: int) -> str:
    return f"input_boolean.vmc_master_spia_velocita_{CHIAVI[v]}_congelamento"


def _fine_congelamento(hass: HomeAssistant, memoria: int, codice: int, anticipo: float, fonte: str = "scheda",
                       **letture: float) -> dict[str, str]:
    """Fine Congelamento (temperatura risalita adesso) con la memoria del Congelamento ``memoria`` accesa all'inizio
    (16 s fa) e la VMC letta a Velocità 0; ultima scelta ``codice`` (fonte ``fonte``) ``anticipo`` secondi prima
    dell'inizio (negativo: dopo l'inizio). Registro delle letture: ``memoria`` letta 100 s fa, Velocità 0 letta 1 s
    dopo l'inizio (il comando del Congelamento), più ``letture`` (secondi rispetto all'inizio)."""
    adesso = time.time()
    inizio = adesso - DURATA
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
            SCELTA: f"0000{codice}|{round(inizio - anticipo, 1)}|{fonte}", LETTURE: _letture(**ore)}


@pytest.mark.parametrize(("memoria", "codice", "anticipo", "letture"), [
    (0, 1, 1.5, {}),                    # A|CONG|s0|a2|L0.5|card_u|1|8.5: tasto eseguito prima, mai letto
    (0, 6, 0.2, {}),                    # A|CONG|s0|a2|L0.5|card_u|6|9.8: tasto eseguito durante, mai letto
    (1, 2, 1.0, {}),                    # A|CONG|s1|a2|L0.5|card_u|2|9.0 (esempio di D1)
    (6, 1, 0.5, {}),                    # A|CONG|s6|a2|L0.5|card_u|1|9.5 (esempio di D1)
    (0, 4, 3.0, {"v4": 1.0, "v0": 4.0}),  # A|CONG|s0|a2|L3.7|card_u|4|7.0: letto solo durante il Congelamento
    (3, 5, 4.7, {}),                    # VMC lenta, tasto Iperventilazione 4,7 s prima (A|CONG|s3|a2|L3.7|card_u|5|5.3)
])
async def test_rilievo_tasto_prima_del_congelamento_mai_letto(hass: HomeAssistant, memoria: int, codice: int,
                                                              anticipo: float, letture: dict[str, float]) -> None:
    """A fine Congelamento la VMC va alla velocità del tasto (sulla base: il ripristino rimandava la memoria)."""
    stati = _fine_congelamento(hass, memoria, codice, anticipo, **letture)
    assert (await _esegui_trigger(hass, "Congelamento OFF", stati))[:1] == [COMANDO[codice]]


async def test_rilievo_registro_delle_letture_vuoto(hass: HomeAssistant) -> None:
    """«Mai letto» anche con il registro delle letture vuoto (riparte vuoto a ogni avvio di Home Assistant)."""
    stati = {**_fine_congelamento(hass, 2, 4, 1.0), LETTURE: ""}
    assert (await _esegui_trigger(hass, "Congelamento OFF", stati))[:1] == [COMANDO[4]]


@pytest.mark.parametrize(("nome", "memoria", "codice", "anticipo", "fonte", "letture", "atteso"), [
    # Velocità 0 premuta prima dell'inizio e mai letta: come oggi (domanda Q5 aperta), torna la velocità di prima
    ("velocita_0", 1, 0, 1.5, "scheda", {}, 1),
    # tasto letto prima dell'inizio e poi cambiato col telecomando della VMC (lettura 3 prima dell'inizio): la memoria
    ("letto_poi_cambiato", 3, 4, 3.0, "scheda", {"v4": -2.0, "v3": -1.0}, 3),
    # tasto letto prima dell'inizio: la memoria del Congelamento è già la sua velocità
    ("letto_prima", 4, 4, 3.0, "scheda", {"v4": -2.0}, 4),
    # un'altra velocità letta fra il tasto e l'inizio: è la velocità in uso, memorizzata all'inizio
    ("cambio_letto", 3, 5, 3.0, "scheda", {"v3": -1.0}, 3),
    # tasto premuto più di 12 secondi prima dell'inizio e mai letto: non è un tasto degli ultimi secondi
    ("tasto_vecchio", 2, 4, 12.5, "scheda", {}, 2),
    # App Air Guard / telecomando della VMC (fonte «lettura»): è già una lettura, nessuna regola nuova
    ("app_prima", 2, 4, 1.0, "lettura", {}, 2),
    # scelta durante l'allerta (regola di prima, invariata)
    ("scelta_durante", 2, 4, -3.0, "scheda", {}, 4),
])
async def test_controllo_fine_congelamento(hass: HomeAssistant, nome: str, memoria: int, codice: int, anticipo: float,
                                           fonte: str, letture: dict[str, float], atteso: int) -> None:
    stati = _fine_congelamento(hass, memoria, codice, anticipo, fonte, **letture)
    assert (await _esegui_trigger(hass, "Congelamento OFF", stati))[:1] == [COMANDO[atteso]], nome


@pytest.mark.parametrize(("caso", "atteso"), [
    ("mai_letto", "1"), ("letto_durante", "4"), ("registro_vuoto", "4"), ("velocita_0", ""), ("tasto_vecchio", ""),
    ("altra_lettura_prima", ""), ("app_prima", "")])
async def test_modello_uguale_nel_motore_nativo(hass: HomeAssistant, caso: str, atteso: str) -> None:
    """La variabile ``scelta_fine_congelamento`` resa da Home Assistant e dal codice tradotto della modalità nativa."""
    tabella = {"mai_letto": (0, 1, 1.5, "scheda", {}), "letto_durante": (0, 4, 3.0, "scheda", {"v4": 1.0}),
               "registro_vuoto": (2, 4, 1.0, "scheda", {}), "velocita_0": (1, 0, 1.5, "scheda", {}),
               "tasto_vecchio": (2, 4, 12.5, "scheda", {}), "altra_lettura_prima": (2, 4, 3.0, "scheda", {"v3": -1.0}),
               "app_prima": (2, 4, 1.0, "lettura", {})}
    memoria, codice, anticipo, fonte, letture = tabella[caso]
    stati = _fine_congelamento(hass, memoria, codice, anticipo, fonte, **letture)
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
