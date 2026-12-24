"""10.3.15, giro 1 del controllo completo (Classe A, allerta Umidità): memoria dell'Umidità della velocità portata da un
comando dell'automazione ancora in viaggio quando l'utente ha scelto un'altra velocità.

Caso del controllo completo ``A|UMID|s6|a3|L3.7|press|0|39.0`` (differenza D4 del modello): VMC a Notturna, VMC lenta
(3,7 s), sale l'umidità; il comando d'avvio dell'Umidità (Notturna, la velocità in uso) parte a 38,0 s; a 39,0 s si
sceglie la Velocità 0 dall'App (letta subito), a 41,7 s la VMC esegue il comando d'avvio e torna a Notturna (letta a
42,0 s). A 46,0 s partono insieme il Rimando della Scelta (8 s dall'invio del comando in viaggio: rimanda lo 0) e la
memoria dell'Umidità della Notturna letta da 4 s (trigger ``umidita_velocita_notturna``), che manda di nuovo la Notturna:
la VMC esegue lo 0 e subito dopo la Notturna (49,7 s) e resta a Notturna fino alla ripetizione del Rimando (53,75 s).
Con una VMC lenta i due istanti coincidono sempre (lettura del comando arrivato 4 s dopo l'invio + memoria di 4 s =
attesa del Rimando di 8 s).

Foglio Logiche A27 N.B. «UNA VELOCITA' SCELTA MENTRE UN COMANDO DELL'AUTOMAZIONE E' ANCORA IN VIAGGIO VERSO LA VMC NON
VIENE CANCELLATA: QUANDO IL COMANDO E' ARRIVATO LA SCELTA VIENE RIMANDATA»; A21 «SE DURANTE L'ALLERTA SI CAMBIA
VELOCITA', LA NUOVA VELOCITA' VIENE MEMORIZZATA DOPO 4 SECONDI»: la velocità del comando arrivato non è una velocità
cambiata. Dalla 10.3.15 la memoria dell'Umidità (tutti gli 8 rami «Umidità ON Vel. X») non scatta se la velocità letta
è quella di un comando dell'automazione che era in viaggio quando l'utente ha scelto un'altra velocità (l'ultima scelta
del Registro Comandi e Scelte, con la stessa finestra del Rimando: 8 secondi per il tasto della finestra Telecomando, 13
per l'App) e la VMC è tornata a quella velocità dopo la scelta: la memoria resta, nessun comando, la scelta la rimanda
il Rimando.

Seconda causa (30 casi ``A|UMID|s0|a{1,3,6}|L3.7|press|0|42.1`` .. ``|43.0``): Umidità partita da Velocità 0, il
comando di avvio arriva a 41,7 s (letto a 42,0 s); a 42,0 s scatta anche l'evento della Velocità 0 letta dall'avvio (4 s),
che resta in coda dietro al ciclo del comando di avvio (l'automazione esegue un evento alla volta); l'utente sceglie la
Velocità 0 dall'App (letta a 43,0 s) e quando arriva il turno dell'evento vecchio (43,05 s) la guardia «Evento ancora
valido» lo trova di nuovo vero e il ramo riavviava subito la VMC alla velocità di avvio (A21 vuole il TIMING di 4 secondi
dalla scelta); il Rimando della Scelta poi prendeva quel comando per il comando in viaggio e rimandava lo 0: VMC a 0 fino
a fine Umidità. Dalla 10.3.15 un evento della memoria dell'Umidità vale solo se la velocità letta dura da almeno il TIMING
della memoria quando arriva il suo turno; la lettura nuova ha il suo evento dopo 4 secondi.

Prove con i passi veri dell'Automazione VMC Master eseguiti da Home Assistant (comandi di velocità finti) e con le
condizioni nuove rese anche dal codice tradotto della modalità nativa. Su 6483abf (codice unito della 10.3.15 prima del
giro 1) falliscono le prove con «rilievo» nel nome e quelle della condizione nativa; passano quelle con «come_prima».
"""

from __future__ import annotations

import time
from typing import Any

import pytest
from homeassistant.core import HomeAssistant

from tests.test_b35_allerte import SPIA_U0, SPIA_UMIDITA, _automazione
from tests.test_v10312_rimando import SCELTA, _rendi
from tests.test_v10313_osservazioni import ALLERTA_UMIDITA, INT_UMIDITA, SET_UMIDITA, _comuni, _esegui_trigger

NOMI = {0: "Velocità 0", 1: "Velocità 1", 2: "Velocità 2", 3: "Velocità 3", 4: "Velocità 4", 5: "Iperventilazione",
        6: "Notturna"}
CHIAVI = {0: "0", 1: "1", 2: "2", 3: "3", 4: "4", 5: "iperventilazione", 6: "notturna"}
TRIGGER = {0: "umidita_velocita_0", 1: "umidita_velocita_1", 2: "umidita_velocita_2", 3: "umidita_velocita_3",
           4: "umidita_velocita_4", 5: "umidita_velocita_iperventilazione", 6: "umidita_velocita_notturna"}
COMANDO = {0: "vmc_master_velocita_0", 1: "vmc_master_velocita_1", 2: "vmc_master_velocita_2",
           3: "vmc_master_velocita_3", 4: "vmc_master_velocita_4", 5: "vmc_master_iperventilazione",
           6: "vmc_master_notturna"}
MANTENUTA = "input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0"
ULTIMI_COMANDI = "input_text.vmc_master_ultimi_comandi_automazione"
LETTURA = "sensor.vmc_master_status_ventola_lettura_codice_interpretato"
ALIAS = "Velocità letta portata da un comando dell'automazione ancora in viaggio"


def _memoria(v: int) -> str:
    return SPIA_U0 if v == 0 else f"input_boolean.vmc_master_spia_umidita_velocita_{CHIAVI[v]}"


def _comandi(ore: dict[int, float]) -> str:
    return "|".join(str(ore.get(i, 0.0)) for i in range(8))


def _stati(hass: HomeAssistant, letta: int, memoria: int, scelta: str | None, invio: float, lettura: float,
           avvio: int = 3, mantenuta: bool = False) -> dict[str, str]:
    """Umidità in corso (allerta accesa da 60 s) con la memoria ``memoria``; la VMC è letta a ``letta`` da ``lettura``
    secondi (negativi: nel passato) dopo adesso; l'automazione ha mandato ``letta`` ``invio`` secondi dopo adesso;
    ``scelta`` = «codice|secondi da adesso|fonte» (ultima scelta del Registro Comandi e Scelte) o None (nessuna)."""
    adesso = time.time()
    hass.states.async_set(SPIA_UMIDITA, "on", timestamp=adesso - 60)
    hass.states.async_set(MANTENUTA, "on" if mantenuta else "off", timestamp=adesso - (40 if mantenuta else 200))
    hass.states.async_set(SPIA_U0, "on" if memoria == 0 else "off", timestamp=adesso - 60)
    hass.states.async_set(LETTURA, NOMI[letta], timestamp=adesso + lettura)
    if scelta is None:
        ultima = f"0000{letta}|{round(adesso - 500, 1)}|lettura"
    else:
        codice, quando, fonte = scelta.split("|")
        ultima = f"0000{codice}|{round(adesso + float(quando), 1)}|{fonte}"
    stati = {**_comuni(NOMI[letta]), SPIA_UMIDITA: "on", INT_UMIDITA: "on", SET_UMIDITA: NOMI[avvio],
             ALLERTA_UMIDITA: "Allerta", SPIA_U0: "on" if memoria == 0 else "off",
             MANTENUTA: "on" if mantenuta else "off", _memoria(memoria): "on", SCELTA: ultima,
             ULTIMI_COMANDI: _comandi({letta: round(adesso + invio, 1)})}
    stati.pop(LETTURA)
    return stati


# ------------------------------------------------------------------------------------------------ rilievo
@pytest.mark.parametrize(("letta", "scelta", "avvio"), [
    (6, "0|-7.0|lettura", 3),     # A|UMID|s6|a3|L3.7|press|0|39.0: Notturna in moto, Velocità 0 dall'App
    (1, "4|-5.9|lettura", 1),     # A|UMID|s1|a1|L3.7|press|4|40.1: velocità in uso = velocità di avvio
    (2, "5|-6.0|lettura", 3),     # velocità numerica, Iperventilazione dall'App
    (5, "3|-6.5|lettura", 1),     # Iperventilazione in moto
    (4, "2|-7.9|scheda", 3),      # tasto della finestra Telecomando: finestra di 8 secondi
])
async def test_rilievo_memoria_della_velocita_del_comando_in_viaggio(hass: HomeAssistant, letta: int, scelta: str,
                                                                    avvio: int) -> None:
    """Comando dell'Umidità (velocità ``letta``) mandato 8 s fa, scelta di un'altra velocità fatta mentre era in
    viaggio, VMC tornata a ``letta`` (letta da 4 s): la memoria dell'Umidità non scatta, nessun comando (su 6483abf
    rimandava ``letta`` nello stesso istante del Rimando della Scelta)."""
    stati = _stati(hass, letta, letta, scelta, invio=-8.0, lettura=-4.0, avvio=avvio)
    assert await _esegui_trigger(hass, TRIGGER[letta], stati) == []
    assert hass.states.get(_memoria(letta)).state == "on"


async def test_rilievo_velocita_0_mantenuta_rimandata(hass: HomeAssistant) -> None:
    """A|UMID|s0|a0|L3.7|press|5|44.4: Umidità con [Set Velocità Umidità di Avvio] su Velocità 0, la memoria della
    Velocità 0 ha mandato lo 0 (43,05 s); Iperventilazione dall'App a 44,4 s, cancellata dallo 0 in viaggio (46,75 s):
    a 51,05 s la memoria della Velocità 0 non rimanda lo 0 (su 6483abf sì, insieme al Rimando dell'Iperventilazione)."""
    stati = _stati(hass, 0, 0, "5|-6.6|lettura", invio=-8.0, lettura=-4.0, avvio=0, mantenuta=True)
    assert await _esegui_trigger(hass, TRIGGER[0], stati) == []


# ------------------------------------------------------------------------------------------------ come prima
@pytest.mark.parametrize(("nome", "letta", "scelta", "invio", "lettura"), [
    ("nessuna scelta recente", 6, None, -8.0, -4.0),
    ("scelta della stessa velocità", 6, "6|-7.0|lettura", -8.0, -4.0),
    ("comando mandato dopo la scelta (decisione nuova)", 6, "0|-7.0|lettura", -5.0, -4.0),
    ("scelta oltre la finestra dell'App (13 s)", 6, "0|-5.0|lettura", -18.5, -4.0),
    ("tasto oltre la finestra del tasto (8 s)", 6, "0|-5.0|scheda", -13.5, -4.0),
    ("VMC tornata alla velocità prima della scelta", 6, "0|-3.0|lettura", -8.0, -4.0),
])
async def test_come_prima_la_memoria_rimanda_la_velocita(hass: HomeAssistant, nome: str, letta: int,
                                                        scelta: str | None, invio: float, lettura: float) -> None:
    """Senza una scelta cancellata dal comando in viaggio la memoria dell'Umidità manda la velocità letta, come prima."""
    stati = _stati(hass, letta, 3, scelta, invio=invio, lettura=lettura)
    assert (await _esegui_trigger(hass, TRIGGER[letta], stati))[:1] == [COMANDO[letta]], nome
    assert hass.states.get(_memoria(letta)).state == "on", nome


async def test_come_prima_velocita_0_scelta_dall_utente(hass: HomeAssistant) -> None:
    """Velocità 0 scelta dall'utente con l'Umidità già in moto (nessun comando in viaggio): memorizzata e mandata."""
    stati = _stati(hass, 0, 3, "0|-4.0|lettura", invio=-40.0, lettura=-4.0)
    assert (await _esegui_trigger(hass, TRIGGER[0], stati))[:1] == [COMANDO[0]]
    assert hass.states.get(MANTENUTA).state == "on"


# ------------------------------------------------------------------------------------------------ modalità nativa
def _passi() -> list[dict[str, Any]]:
    trovati: list[dict[str, Any]] = []

    def visita(nodo: Any) -> None:
        if isinstance(nodo, dict):
            if str(nodo.get("alias", "")).startswith(ALIAS):
                trovati.append(nodo)
            for v in nodo.values():
                visita(v)
        elif isinstance(nodo, list):
            for v in nodo:
                visita(v)

    visita(_automazione()["actions"])
    return trovati


def test_rilievo_condizione_in_tutti_gli_8_rami() -> None:
    """La condizione è il primo passo di tutti gli 8 rami «Umidità ON Vel. X», uguale in tutti (la velocità del comando
    è quella letta: i rami restano gemelli, tests/test_controlli_gemelli.py)."""
    passi = _passi()
    assert len(passi) == 8
    rami: dict[str, dict[str, Any]] = {}

    def visita(nodo: Any) -> None:
        if isinstance(nodo, dict):
            condizioni = nodo.get("conditions")
            if isinstance(condizioni, list) and "sequence" in nodo:
                ids = [i for c in condizioni if isinstance(c, dict) and c.get("condition") == "trigger"
                       for i in ([c["id"]] if isinstance(c["id"], str) else c["id"])]
                if len(ids) == 1 and ids[0].startswith("umidita_velocita_"):
                    rami[ids[0]] = nodo["sequence"][0]
            for v in nodo.values():
                visita(v)
        elif isinstance(nodo, list):
            for v in nodo:
                visita(v)

    visita(_automazione()["actions"])
    assert set(rami) == set(TRIGGER.values()) | {"umidita_velocita_free_cooling"}
    assert all(str(p.get("alias", "")).startswith(ALIAS) for p in rami.values())
    assert len({p["value_template"] for p in rami.values()}) == 1
    assert "0 <= (ts - (c[ns.i] | float(0))) | round(1) <= finestra" in passi[0]["value_template"]


@pytest.mark.parametrize(("scelta", "invio", "lettura", "atteso"), [
    ("0|-7.0|lettura", -8.0, -4.0, False), ("0|-7.0|lettura", -5.0, -4.0, True), (None, -8.0, -4.0, True),
    ("2|-7.0|scheda", -8.0, -4.0, False), ("2|-5.0|scheda", -13.5, -4.0, True)])
async def test_rilievo_condizione_uguale_nel_motore_nativo(hass: HomeAssistant, scelta: str | None, invio: float,
                                                          lettura: float, atteso: bool) -> None:
    """La condizione resa da Home Assistant e dal codice tradotto della modalità nativa dà lo stesso risultato."""
    for entita, stato in _stati(hass, 6, 6, scelta, invio=invio, lettura=lettura).items():
        hass.states.async_set(entita, stato)
    (testo,) = {p["value_template"] for p in _passi()}
    assert _rendi(hass, testo, {}).strip() == str(atteso)


# ------------------------------------------------------------------------------------------------ evento in coda
@pytest.mark.parametrize("avvio", [1, 3, 6])
async def test_rilievo_evento_in_coda_della_lettura_vecchia(hass: HomeAssistant, avvio: int, freezer) -> None:
    """A|UMID|s0|a3|L3.7|press|0|42.5: Umidità partita da Velocità 0, l'evento della Velocità 0 letta dall'avvio (4 s,
    trigger a 42,0 s) resta in coda dietro al ciclo del comando di avvio e arriva il suo turno a 43,05 s, quando la VMC
    è di nuovo letta a 0 da 0,05 s per la Velocità 0 scelta dall'utente (letta a 43,0 s): non vale, nessun comando (su
    6483abf riavviava subito la VMC alla velocità di avvio, e il Rimando della Scelta poi rimandava lo 0).
    Orologio fermo (``freezer``): con la copertura su GitHub la preparazione dell'automazione può durare più dei 3,5 s
    della condizione, e la lettura «da 0,05 s» diventava una lettura vecchia (prova che falliva solo lì)."""
    stati = _stati(hass, 0, 0, "0|-0.05|lettura", invio=-5.05, lettura=-0.05, avvio=avvio)
    assert await _esegui_trigger(hass, TRIGGER[0], stati) == []


@pytest.mark.parametrize("avvio", [1, 3, 6])
async def test_come_prima_riavvio_dopo_il_timing(hass: HomeAssistant, avvio: int) -> None:
    """Velocità 0 letta da 4 s con l'Umidità partita da Velocità 0: la VMC riparte alla velocità di avvio (A21)."""
    stati = _stati(hass, 0, 0, "0|-4.0|lettura", invio=-9.05, lettura=-4.0, avvio=avvio)
    assert (await _esegui_trigger(hass, TRIGGER[0], stati))[:1] == [COMANDO[avvio]]


EVENTO = "Evento in coda (l'automazione esegue un evento alla volta)"


def test_rilievo_evento_in_coda_in_tutti_gli_8_rami() -> None:
    """Il passo dell'evento in coda è in tutti gli 8 rami «Umidità ON Vel. X», subito dopo quello del comando in
    viaggio."""
    trovati: list[dict[str, Any]] = []

    def visita(nodo: Any) -> None:
        if isinstance(nodo, dict):
            seq = nodo.get("sequence")
            if isinstance(seq, list) and len(seq) > 1 and str(seq[0].get("alias", "")).startswith(ALIAS):
                trovati.append(seq[1])
            for v in nodo.values():
                visita(v)
        elif isinstance(nodo, list):
            for v in nodo:
                visita(v)

    visita(_automazione()["actions"])
    assert len(trovati) == 8
    assert all(str(p.get("alias", "")).startswith(EVENTO) and p["condition"] == "template" for p in trovati)


@pytest.mark.parametrize(("lettura", "atteso"), [(-0.05, False), (-4.0, True), (-10.0, True)])
async def test_rilievo_evento_in_coda_uguale_nel_motore_nativo(hass: HomeAssistant, lettura: float,
                                                              atteso: bool) -> None:
    for entita, stato in _stati(hass, 0, 0, None, invio=-20.0, lettura=lettura).items():
        hass.states.async_set(entita, stato)
    testi = set()

    def visita(nodo: Any) -> None:
        if isinstance(nodo, dict):
            if str(nodo.get("alias", "")).startswith(EVENTO):
                testi.add(nodo["value_template"])
            for v in nodo.values():
                visita(v)
        elif isinstance(nodo, list):
            for v in nodo:
                visita(v)

    visita(_automazione()["actions"])
    (testo,) = testi
    assert _rendi(hass, testo, {}).strip() == str(atteso)
