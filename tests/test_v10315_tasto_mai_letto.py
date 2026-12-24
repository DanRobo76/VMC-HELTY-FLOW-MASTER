"""10.3.15, punto 13 dei punti ambigui del Foglio Logiche (decisione del proprietario del 16-12-2026: «la stessa regola
per tutte le allerte»): tasto della finestra Telecomando premuto durante un'allerta Umidità o Inquinanti partita da una
velocità diversa da 0 e mai letto.

La VMC è già in moto a 2 quando sale l'umidità (l'Umidità memorizza subito la velocità in uso e la tiene a 2); durante
l'allerta (o nell'attesa della fine) si preme 4 nella finestra Telecomando; la VMC lo esegue, ma prima che Home Assistant
lo legga il telecomando della VMC la riporta a 2 (Home Assistant legge la velocità ogni 5 secondi e i tasti della
finestra Telecomando non fanno partire le Letture Ravvicinate). Nessuna lettura mostra il 4 e la memoria dell'Umidità
resta la Velocità 2: a fine Umidità il ripristino rimandava la Velocità 2. Il tasto è un comando che Home Assistant
conosce (Foglio A21 «SE DURANTE L'ALLERTA SI CAMBIA VELOCITA', LA NUOVA VELOCITA' VIENE MEMORIZZATA DOPO 4 SECONDI E
MANTENUTA A FINE UMIDITA' (SE L'UMIDITA' FINISCE PRIMA CHE SIA MEMORIZZATA, RESTA LA VELOCITA' SCELTA)»; A27 N.B.): dalla
10.3.14 valeva solo con l'Umidità partita da Velocità 0 (e con Δ Temp., Lim. Δ PdR e Inquinanti partiti da Velocità 0,
release 10.3.14 «Tasto della finestra Telecomando premuto durante un'allerta»). Dalla 10.3.15:

- Umidità (ramo B1-X4 «Fine di un'allerta con un'attesa»): la velocità che l'Umidità tiene è la sua memoria (la velocità
  in uso all'avvio, una velocità scelta e memorizzata, o la Velocità 0 memorizzata); con la VMC letta lì, il tasto di
  un'altra velocità premuto dopo la memoria e mai letto va alla VMC prima del ripristino, che la trova in uso e la tiene.
  Anche la Velocità 0 (con l'Umidità partita da Velocità 0 e non memorizzata la fine porta comunque a 0). La velocità di
  avvio dell'Umidità partita da Velocità 0 non cambia nulla nell'attesa della fine, né con la Velocità 0 memorizzata
  (A21 «LA STESSA VELOCITA' DI AVVIO NON CAMBIA NULLA», come una scelta letta).
- Inquinanti (variabile ``tasto_mai_letto_inquinanti``, Foglio E8-E13 e E6 «SCELTA MEMORIZZATA ... E MANTENUTA ANCHE A
  FINE ALLERTA»): con l'allerta partita da una velocità diversa da 0 (o con una velocità scelta e memorizzata) la velocità
  tenuta è la memoria; il tasto di ogni altra velocità, anche 0 e 1, mai letto, diventa la memoria degli Inquinanti e il
  ripristino la manda. Non con la Velocità 1 o la Free Cool./Heat. della Free sospesa o con la Velocità 1 imposta da un
  altro ramo (memoria Velocità 1 Inquinanti/PdR): lì il ripristino non è dell'allerta Inquinanti.
- Tutte le allerte con la regola del tasto mai letto (Umidità, Inquinanti, Δ Temp., Lim. Δ PdR): «mai letto» vale anche
  con il registro delle letture vuoto (``input_text.vmc_master_ultime_letture_velocita`` riparte vuoto a ogni avvio di
  Home Assistant e si riempie solo quando la lettura cambia velocità o fallisce: con la VMC sempre alla stessa velocità
  dall'avvio, come la VMC già a 2 del punto 13, nessuna lettura ha mai mostrato il tasto). Su 35a8213 la regola chiedeva
  il registro pieno e con il registro vuoto il tasto non valeva (anche il Δ Temp. con la VMC già a Velocità 1: scenari
  DTV del rapporto).

Prove con i passi veri dell'automazione eseguiti da Home Assistant (comandi di velocità finti, aiuti di
``tests/test_v10313_osservazioni.py``) e con i modelli resi da Home Assistant e dal codice tradotto della modalità nativa
(devono dare lo stesso risultato). Su 35a8213 (10.3.14 pubblicata) falliscono le prove con «rilievo» nel nome e quelle
dei modelli nei casi nuovi (risultato nuovo, o passo nuovo per gli Inquinanti); passano quelle con «controllo» (su
35a8213: 32 fallite, 18 passate). Scenari del simulatore (Home Assistant vero, integrazione nativa): 2.702 costruiti,
2.160 sbagliati su 35a8213, 0 dopo (rapporto dell'agente p13).
"""

from __future__ import annotations

import time

import pytest
from homeassistant.core import HomeAssistant

from .test_b35_allerte import FREE_C, PARTENZA, SPIA_CO2, SPIA_U0, SPIA_UMIDITA, V1_PDR
from .test_b36_allerte import _stato
from .test_v10312_rimando import _rendi
from .test_v10313_osservazioni import (
    ALLERTA_UMIDITA,
    INT_UMIDITA,
    LETTURE,
    SET_UMIDITA,
    _comuni,
    _esegui_trigger,
    _letture,
    _passo,
    _stati_delta,
    _stati_pdr,
)
from .test_v10313_registro import SCELTA

NOMI = {0: "Velocità 0", 1: "Velocità 1", 2: "Velocità 2", 3: "Velocità 3", 4: "Velocità 4", 5: "Iperventilazione",
        6: "Notturna"}
CHIAVI = {0: "0", 1: "1", 2: "2", 3: "3", 4: "4", 5: "iperventilazione", 6: "notturna"}
COMANDO = {0: "vmc_master_velocita_0", 1: "vmc_master_velocita_1", 2: "vmc_master_velocita_2",
           3: "vmc_master_velocita_3", 4: "vmc_master_velocita_4", 5: "vmc_master_iperventilazione",
           6: "vmc_master_notturna"}
MANTENUTA = "input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0"
DURANTE, ATTESA, PRIMA = -20.0, 2.0, -70.0   # ora del tasto rispetto alla fine della condizione (memoria a -60 s)


# ------------------------------------------------------------------------------------------------ Umidità
def _memoria_umidita(v: int) -> str:
    return SPIA_U0 if v == 0 else f"input_boolean.vmc_master_spia_umidita_velocita_{CHIAVI[v]}"


def _fine_umidita(hass: HomeAssistant, memoria: int, letta: int, codice: int, quando: float, avvio: int = 3,
                  da_zero: bool = False, mantenuta: bool = False, **letture: float) -> dict[str, str]:
    """Fine Umidità (umidità rientrata adesso) con la memoria dell'Umidità ``memoria`` accesa 60 s fa e la VMC letta a
    ``letta``; tasto ``codice`` della finestra Telecomando premuto ``quando`` secondi dopo la fine della condizione (mai
    letto, salvo ``letture``). ``da_zero``: l'Umidità era partita da Velocità 0 (Spia Velocità 0 spenta dopo l'avvio,
    alla memoria della velocità scelta); ``mantenuta``: Velocità 0 memorizzata dopo una velocità scelta (A21)."""
    adesso = time.time()
    hass.states.async_set(SPIA_UMIDITA, "on", timestamp=adesso - 100)
    hass.states.async_set(MANTENUTA, "on" if mantenuta else "off", timestamp=adesso - (60 if mantenuta else 200))
    if memoria == 0:
        hass.states.async_set(SPIA_U0, "on", timestamp=adesso - 60)
    else:
        hass.states.async_set(SPIA_U0, "off", timestamp=adesso - (60 if da_zero else 200))
        hass.states.async_set(_memoria_umidita(memoria), "on", timestamp=adesso - 60)
    return {**_comuni(NOMI[letta]), SPIA_UMIDITA: "on", INT_UMIDITA: "on", SET_UMIDITA: NOMI[avvio],
            SPIA_U0: "on" if memoria == 0 else "off", MANTENUTA: "on" if mantenuta else "off",
            _memoria_umidita(memoria): "on",
            ALLERTA_UMIDITA: "Nessuna Allerta", SCELTA: f"0000{codice}|{adesso + quando}|scheda",
            LETTURE: _letture(**{f"v{letta}": adesso - 90}, **{k: adesso + v for k, v in letture.items()})}


@pytest.mark.parametrize(("memoria", "codice", "quando"), [
    (2, 4, DURANTE),    # come lo scenario del punto 13 (UMS|2|4|dur)
    (2, 4, ATTESA),     # UMS|2|4|att
    (2, 0, DURANTE),    # anche la Velocità 0 (UMS|2|0|dur)
    (1, 3, DURANTE),    # la velocità di avvio vale: l'Umidità non è partita da 0 (UMS|1|3|dur)
    (5, 6, ATTESA),     # Iperventilazione, tasto Notturna (UMS|5|6|att)
    (6, 1, DURANTE),    # Notturna, tasto Velocità 1 (UMS|6|1|dur)
])
async def test_rilievo_umidita_partita_da_una_velocita_diversa_da_0(hass: HomeAssistant, memoria: int, codice: int,
                                                                    quando: float) -> None:
    """A fine Umidità la VMC va alla velocità del tasto (su 35a8213: il ripristino rimandava la memoria)."""
    stati = _fine_umidita(hass, memoria, memoria, codice, quando)
    assert (await _esegui_trigger(hass, "spia_umidita_off", stati))[:1] == [COMANDO[codice]]


@pytest.mark.parametrize(("memoria", "codice", "quando", "atteso"), [
    (4, 5, DURANTE, 5),   # Umidità partita da 0, Velocità 4 scelta e memorizzata (UMZ|4|5|dur)
    (4, 0, ATTESA, 0),    # UMZ|4|0|att
    (4, 3, DURANTE, 3),   # la velocità di avvio scelta durante l'allerta e non memorizzata resta (UMZ|4|3|dur)
])
async def test_rilievo_gemella_umidita_partita_da_0_con_velocita_memorizzata(hass: HomeAssistant, memoria: int,
                                                                            codice: int, quando: float,
                                                                            atteso: int) -> None:
    stati = _fine_umidita(hass, memoria, memoria, codice, quando, da_zero=True)
    assert (await _esegui_trigger(hass, "spia_umidita_off", stati))[:1] == [COMANDO[atteso]]


async def test_rilievo_gemella_umidita_velocita_0_memorizzata(hass: HomeAssistant) -> None:
    """Velocità 0 memorizzata dopo una velocità scelta (A21: la VMC resta ferma anche a fine Umidità), poi il tasto 2 mai
    letto (UM0|5|2|dur): a fine Umidità Velocità 2 (su 35a8213: Velocità 0)."""
    stati = _fine_umidita(hass, 0, 0, 2, DURANTE, mantenuta=True)
    assert (await _esegui_trigger(hass, "spia_umidita_off", stati))[:1] == [COMANDO[2]]


@pytest.mark.parametrize(("nome", "memoria", "letta", "codice", "quando", "opzioni", "atteso"), [
    # tasto letto dopo l'invio (la lettura l'ha visto): regole di prima, torna la memoria
    ("tasto letto", 2, 2, 4, DURANTE, {"v4": DURANTE + 1}, 2),
    # tasto premuto prima della memoria dell'Umidità (prima dell'avvio): non vale
    ("tasto prima della memoria", 2, 2, 4, PRIMA, {}, 2),
    # tasto della velocità tenuta: nessun cambio
    ("tasto uguale alla memoria", 2, 2, 2, DURANTE, {}, 2),
    # VMC letta a un'altra velocità (scelta letta e non memorizzata): resta quella, nessun comando dal ramo nuovo
    ("VMC letta a un'altra velocità", 2, 6, 4, DURANTE, {}, None),
])
async def test_controllo_umidita(hass: HomeAssistant, nome: str, memoria: int, letta: int, codice: int,
                                 quando: float, opzioni: dict, atteso: int | None) -> None:
    """Controlli (anche su 35a8213)."""
    stati = _fine_umidita(hass, memoria, letta, codice, quando, **opzioni)
    comandi = await _esegui_trigger(hass, "spia_umidita_off", stati)
    assert comandi[:1] == ([COMANDO[atteso]] if atteso is not None else []), nome


@pytest.mark.parametrize(("nome", "codice", "quando", "opzioni", "atteso"), [
    # Umidità partita da 0 (VMC alla velocità di avvio 3), tasto 0 mai letto: la fine porta comunque a 0, un solo ramo
    ("partita da 0, tasto 0", 0, DURANTE, {}, 0),
    # Umidità partita da 0 con la Velocità 4 memorizzata, velocità di avvio nell'attesa: non cambia nulla, torna la 4
    ("partita da 0, avvio nell'attesa", 3, ATTESA, {"memoria": 4, "da_zero": True}, 4),
    # Velocità 0 memorizzata, tasto della velocità di avvio: non cambia nulla, resta la Velocità 0
    ("0 memorizzata, tasto di avvio", 3, DURANTE, {"memoria": 0, "mantenuta": True}, 0),
])
async def test_controllo_umidita_velocita_di_avvio(hass: HomeAssistant, nome: str, codice: int, quando: float,
                                                   opzioni: dict, atteso: int) -> None:
    """Controlli (anche su 35a8213): la velocità di avvio dell'Umidità partita da Velocità 0 non cambia nulla (A21)."""
    memoria = opzioni.pop("memoria", 0)
    letta = 3 if memoria == 0 and not opzioni.get("mantenuta") else memoria
    stati = _fine_umidita(hass, memoria, letta, codice, quando, **opzioni)
    assert (await _esegui_trigger(hass, "spia_umidita_off", stati))[:1] == [COMANDO[atteso]], nome


# ------------------------------------------------------------------------------------------------ Inquinanti
def _memoria_inquinanti(v: int) -> str:
    return f"input_boolean.vmc_master_spia_velocita_{CHIAVI[v]}_co2_o_voc"


def _fine_inquinanti(hass: HomeAssistant, memoria: int, codice: int, quando: float, letta: int | None = None,
                     free: bool = False, v1_pdr: bool = False, **letture: float) -> dict[str, str]:
    """Fine Inquinanti (CO2 rientrato adesso) con la memoria Inquinanti ``memoria`` accesa 60 s fa (allerta partita da
    quella velocità, o velocità scelta e memorizzata), VMC letta lì; tasto ``codice`` premuto ``quando`` s dopo la fine."""
    adesso = time.time()
    hass.states.async_set(_memoria_inquinanti(memoria), "on", timestamp=adesso - 60)
    letta = memoria if letta is None else letta
    return {**_comuni(NOMI[letta]), SPIA_CO2: "on", PARTENZA: "off", V1_PDR: "on" if v1_pdr else "off",
            _memoria_inquinanti(memoria): "on", FREE_C: "on" if free else "off",
            SCELTA: f"0000{codice}|{adesso + quando}|scheda",
            LETTURE: _letture(**{f"v{letta}": adesso - 90}, **{k: adesso + v for k, v in letture.items()})}


@pytest.mark.parametrize(("memoria", "codice", "quando"), [
    (2, 4, DURANTE),    # INS|2|4|dur (E9)
    (2, 4, ATTESA),     # INS|2|4|att
    (2, 0, DURANTE),    # anche la Velocità 0 (INS|2|0|dur)
    (3, 1, ATTESA),     # anche la Velocità 1 (INS|3|1|att)
    (1, 6, DURANTE),    # allerta partita da Velocità 1 (E8, INS|1|6|dur)
    (6, 5, DURANTE),    # Notturna, tasto Iperventilazione (INS|6|5|dur)
])
async def test_rilievo_inquinanti_partiti_da_una_velocita_diversa_da_0(hass: HomeAssistant, memoria: int, codice: int,
                                                                       quando: float) -> None:
    """Il tasto mai letto diventa la memoria degli Inquinanti e il ripristino la manda (su 35a8213: la memoria)."""
    stati = _fine_inquinanti(hass, memoria, codice, quando)
    assert (await _esegui_trigger(hass, "inquinanti_co2_voc_off", stati))[:1] == [COMANDO[codice]]


@pytest.mark.parametrize(("nome", "memoria", "codice", "quando", "opzioni", "atteso"), [
    ("tasto letto", 2, 4, DURANTE, {"v4": DURANTE + 1}, 2),
    ("tasto prima della memoria", 2, 4, PRIMA, {}, 2),
    ("tasto uguale alla memoria", 2, 2, DURANTE, {}, 2),
])
async def test_controllo_inquinanti(hass: HomeAssistant, nome: str, memoria: int, codice: int, quando: float,
                                    opzioni: dict, atteso: int) -> None:
    """Controlli (anche su 35a8213): torna la memoria."""
    stati = _fine_inquinanti(hass, memoria, codice, quando, **opzioni)
    assert (await _esegui_trigger(hass, "inquinanti_co2_voc_off", stati))[:1] == [COMANDO[atteso]], nome


@pytest.mark.parametrize(("nome", "opzioni"), [
    ("Velocità 1 della Free sospesa", {"free": True}),
    ("Velocità 1 imposta da un altro ramo", {"v1_pdr": True}),
])
async def test_controllo_inquinanti_velocita_1_non_dell_allerta(hass: HomeAssistant, nome: str, opzioni: dict) -> None:
    """Controlli (anche su 35a8213): con la memoria Velocità 1 della Free sospesa o imposta da un altro ramo il
    ripristino non è dell'allerta Inquinanti e il tasto mai letto non diventa la memoria."""
    stati = _fine_inquinanti(hass, 1, 4, DURANTE, **opzioni)
    comandi = await _esegui_trigger(hass, "inquinanti_co2_voc_off", stati)
    assert COMANDO[4] not in comandi, nome
    assert _stato(hass, _memoria_inquinanti(4)) != "on", nome


# ------------------------------------------------------------------------------------------------ registro vuoto
# Registro delle letture vuoto (avvio di Home Assistant con la VMC sempre alla stessa velocità da allora): il tasto non è
# mai stato letto. Stati e aiutanti del Δ Temp. e del Lim. Δ PdR delle prove della 10.3.13/10.3.14 (memoria
# Iperventilazione del Δ Temp., memoria Velocità 3 del PdR; tasto premuto 2 s dopo la fine della condizione).
def _vuoto_umidita(hass: HomeAssistant) -> dict[str, str]:
    return {**_fine_umidita(hass, 2, 2, 4, DURANTE), LETTURE: ""}


def _vuoto_inquinanti(hass: HomeAssistant) -> dict[str, str]:
    return {**_fine_inquinanti(hass, 1, 6, DURANTE), LETTURE: ""}


def _vuoto_delta(hass: HomeAssistant) -> dict[str, str]:
    adesso = time.time()
    return {**_stati_delta(adesso), SCELTA: f"00003|{adesso + 2}|scheda", LETTURE: ""}


def _vuoto_pdr(hass: HomeAssistant) -> dict[str, str]:
    adesso = time.time()
    return {**_stati_pdr(adesso), SCELTA: f"00005|{adesso + 2}|scheda", LETTURE: ""}


@pytest.mark.parametrize(("trigger_id", "stati", "comando"), [
    ("spia_umidita_off", _vuoto_umidita, COMANDO[4]),              # UMS|1|4|dur (VMC a 1 dall'avvio), qui da 2
    ("inquinanti_co2_voc_off", _vuoto_inquinanti, COMANDO[6]),     # INS|1|6|dur
    ("delta_temp_OFF", _vuoto_delta, COMANDO[3]),                  # DTV|3|att|v
    ("Rip. Vel. 3 No PdR", _vuoto_pdr, COMANDO[5]),                # Lim. Δ PdR con la VMC a 0 dall'avvio
])
async def test_rilievo_registro_delle_letture_vuoto(hass: HomeAssistant, trigger_id: str, stati, comando: str) -> None:
    """Registro delle letture vuoto: il tasto mai letto vale (su 35a8213: la memoria dell'allerta)."""
    assert (await _esegui_trigger(hass, trigger_id, stati(hass)))[:1] == [comando]


@pytest.mark.parametrize(("trigger_id", "stati", "comando"), [
    ("delta_temp_OFF", _stati_delta, "vmc_master_iperventilazione"),   # tasto della Velocità 1 dell'allerta
    ("Rip. Vel. 3 No PdR", _stati_pdr, COMANDO[3]),                    # tasto della Velocità 0 dell'allerta
])
async def test_controllo_registro_vuoto_tasto_della_velocita_dell_allerta(hass: HomeAssistant, trigger_id: str, stati,
                                                                         comando: str) -> None:
    """Controlli (anche su 35a8213): con il registro vuoto il tasto della velocità dell'allerta non cambia nulla, torna
    la memoria."""
    adesso = time.time()
    assert (await _esegui_trigger(hass, trigger_id, {**stati(adesso), LETTURE: ""}))[:1] == [comando]


# ------------------------------------------------------------------------------------------------ modelli nativi
@pytest.mark.parametrize(("caso", "atteso"), [
    ("umidita_da_2", "Velocità 4"), ("umidita_da_2_tasto_0", "Velocità 0"), ("umidita_mantenuta", "Velocità 2"),
    ("umidita_da_0_tasto_0", ""), ("umidita_tasto_letto", ""), ("umidita_registro_vuoto", "Velocità 4")])
async def test_modello_umidita_uguale_nel_motore_nativo(hass: HomeAssistant, caso: str, atteso: str) -> None:
    """La variabile ``velocita_tenuta`` resa da Home Assistant e dal codice tradotto della modalità nativa."""
    tabella = {"umidita_da_2": (2, 2, 4, DURANTE, {}), "umidita_da_2_tasto_0": (2, 2, 0, ATTESA, {}),
               "umidita_mantenuta": (0, 0, 2, DURANTE, {"mantenuta": True}),
               "umidita_da_0_tasto_0": (0, 3, 0, DURANTE, {}),
               "umidita_tasto_letto": (2, 2, 4, DURANTE, {"v4": DURANTE + 1}),
               "umidita_registro_vuoto": (2, 2, 4, DURANTE, {})}
    memoria, letta, codice, quando, opzioni = tabella[caso]
    stati = _fine_umidita(hass, memoria, letta, codice, quando, **opzioni)
    if caso == "umidita_registro_vuoto":
        stati[LETTURE] = ""
    for entita, stato in stati.items():
        hass.states.async_set(entita, stato)
    passo = _passo("Velocità in uso, o in viaggio verso la VMC, al momento della velocità dell'allerta")
    variabili = {"trigger": {"id": "spia_umidita_off", "platform": "template"}}
    assert _rendi(hass, passo["variables"]["velocita_tenuta"], variabili).strip() == atteso


@pytest.mark.parametrize(("caso", "atteso"), [
    ("da_2", "4"), ("da_2_tasto_0", "0"), ("da_1_tasto_6", "notturna"), ("free", ""), ("v1_pdr", ""),
    ("tasto_letto", ""), ("registro_vuoto", "notturna")])
async def test_modello_inquinanti_uguale_nel_motore_nativo(hass: HomeAssistant, caso: str, atteso: str) -> None:
    """La variabile ``tasto_mai_letto_inquinanti`` resa da Home Assistant e dal codice tradotto della modalità nativa."""
    tabella = {"da_2": (2, 4, DURANTE, {}), "da_2_tasto_0": (2, 0, ATTESA, {}), "da_1_tasto_6": (1, 6, DURANTE, {}),
               "free": (1, 4, DURANTE, {"free": True}), "v1_pdr": (1, 4, DURANTE, {"v1_pdr": True}),
               "tasto_letto": (2, 4, DURANTE, {"v4": DURANTE + 1}), "registro_vuoto": (1, 6, DURANTE, {})}
    memoria, codice, quando, opzioni = tabella[caso]
    stati = _fine_inquinanti(hass, memoria, codice, quando, **opzioni)
    if caso == "registro_vuoto":
        stati[LETTURE] = ""
    for entita, stato in stati.items():
        hass.states.async_set(entita, stato)
    passo = _passo("Tasto della finestra Telecomando premuto durante l'allerta Inquinanti")
    assert _rendi(hass, passo["variables"]["tasto_mai_letto_inquinanti"], {}).strip() == atteso


@pytest.mark.parametrize(("codice", "letture", "atteso"), [("00003", "", "3"), ("00003", None, "3"),
                                                          ("00001", "", "-1")])
async def test_modello_delta_uguale_nel_motore_nativo(hass: HomeAssistant, codice: str, letture: str | None,
                                                      atteso: str) -> None:
    """La variabile ``scelta_prima_della_velocita_1`` del Δ Temp. resa da Home Assistant e dal codice tradotto della
    modalità nativa: tasto mai letto con il registro delle letture vuoto (``""``) o pieno (``None``)."""
    adesso = time.time()
    stati = {**_stati_delta(adesso), SCELTA: f"{codice}|{adesso + 2}|scheda"}
    if letture is not None:
        stati[LETTURE] = letture
    for entita, stato in stati.items():
        hass.states.async_set(entita, stato)
    passo = _passo("Velocità 1 scelta dall'utente nell'attesa della fine allerta Δ Temp.")
    variabili = {"vel_fine_delta": "Velocità 1"}
    assert _rendi(hass, passo["variables"]["scelta_prima_della_velocita_1"], variabili).strip() == atteso
