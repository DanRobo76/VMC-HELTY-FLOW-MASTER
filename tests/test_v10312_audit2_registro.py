"""10.3.12, audit della 10.3.12: Registro Comandi e Scelte (rilievi A2-R1b e A1-N2, in fondo).

A2-R1b (resto di A2-R1): dopo ogni avvio di Home Assistant «Ultime Letture di Velocità della VMC» riparte vuota (aiutante
con ``initial: ""``; nella modalità nativa la memoria interna non ripristina questi valori) e la prima lettura dopo
l'avvio arriva prima che l'automazione ascolti. Finché la velocità letta non cambiava, il Registro non aveva nessuna
velocità letta (``ultima`` = -1) e una velocità scelta con il telecomando della VMC (o con l'App Air Guard) mentre le
letture fallivano non era una scelta: non fermava i cicli di comando, non veniva rimandata, le allerte non la
memorizzavano (simulatore: scenari SRH «interr_dopo» 64 e SRV «muta» con la VMC a Velocità 1 dall'avvio 40, tutti
falliti; prova ``p_r1_nuova.py`` casi A e C).

Ora il Registro ascolta anche la lettura fallita dopo una lettura valida: se non ha nessuna velocità letta annota quella
dell'ultima lettura valida, con l'ora in cui era iniziata (non è una scelta). La prima velocità letta dopo le letture
fallite si confronta con questa, con le regole di sempre (salvo la Velocità 1 e salvo le letture fallite iniziate prima
della fine del riallineamento: la prima lettura dopo un taglio della corrente o dopo l'avvio non è una scelta).

Le prove «automazione_vera» fanno girare l'automazione del package in Home Assistant con l'orologio finto; i modelli si
rendono anche con il codice tradotto della modalità nativa (``generato_fase4``, stesso risultato). Ogni prova fallisce
su 544baef e passa dopo, tranne quelle con «controllo» nel nome, che passano su tutte e due.
"""

from __future__ import annotations

from datetime import timedelta

import pytest
from homeassistant.core import HomeAssistant, State
from homeassistant.setup import async_setup_component
from homeassistant.util import dt as dt_util

from .test_v10312_rimando import (
    COMANDI,
    FASE,
    FASE_NATIVA,
    GREZZA,
    IN_VIAGGIO,
    LETTURE,
    SCELTA,
    _lettura_fallita_poi,
    _ora,
    _registro,
    _rendi,
    _ventola,
    _vero,
)
from .test_v10313_registro import _scelta, _sequenza


def _azione_lettura_fallita() -> dict:
    """L'azione del Registro per la lettura fallita (la sola che guarda il trigger «lettura_fallita»)."""
    (azione,) = [a for a in _registro()["actions"]
                 if "if" in a and "lettura_fallita" in a["if"][0]["value_template"]]
    return azione


def _variabili(trigger: dict, letture: list[float]) -> dict:
    ultima, ts = -1, 0.0
    for i, t in enumerate(letture):
        if t > ts:
            ultima, ts = i, t
    return {"trigger": trigger, "ora": _ora(), "comandi": [0.0] * 8, "scelta": ["", "0", ""], "letture": letture,
            "ultima": ultima}


# ------------------------------------------------------------------------------------------------ A2-R1b
def test_r1b_trigger_della_lettura_fallita() -> None:
    """Il Registro ascolta la lettura fallita dopo una lettura valida (come l'Ultima Lettura Valida Stato Ventola) e la
    lettura di sempre (cambi verso una lettura valida, anche da «non disponibile»)."""
    stati = {t["id"]: t for t in _registro()["triggers"] if t["trigger"] == "state"}
    assert set(stati) == {"lettura", "lettura_fallita"}
    assert stati["lettura_fallita"]["entity_id"] == GREZZA and stati["lettura_fallita"]["to"] == "unavailable"
    assert stati["lettura_fallita"]["not_from"] == ["unavailable", "unknown"]
    assert stati["lettura"]["not_to"] == ["unavailable", "unknown"] and "not_from" not in stati["lettura"]


@pytest.mark.parametrize(("trigger_id", "prima", "letture", "annota"), [
    ("lettura_fallita", 3, {}, True),             # Registro vuoto (dopo l'avvio): annotata
    ("lettura_fallita", 1, {}, True),             # anche la Velocità 1 (VMC a Velocità 1 dall'avvio)
    ("lettura_fallita", 7, {}, True),
    ("lettura_fallita", 3, {2: 100.0}, False),    # il Registro ha già una velocità letta: niente da annotare
    ("lettura_fallita", 2, {2: 100.0}, False),
    ("lettura_fallita", None, {}, False),         # nessuno stato prima
    ("lettura", 3, {}, False),                    # la lettura di sempre ha la sua azione
])
async def test_r1b_annota_l_ultima_lettura_se_il_registro_e_vuoto(hass: HomeAssistant, trigger_id: str,
                                                                    prima: int | None, letture: dict[int, float],
                                                                    annota: bool) -> None:
    """Lettura fallita dopo una lettura valida: se il Registro non ha nessuna velocità letta annota la velocità
    dell'ultima lettura valida con l'ora in cui era iniziata (Home Assistant e motore nativo: stesso risultato)."""
    azione = _azione_lettura_fallita()
    iniziata = dt_util.utcnow() - timedelta(seconds=37)
    da = None if prima is None else State(GREZZA, _ventola(prima), last_changed=iniziata)
    trigger = {"id": trigger_id, "from_state": da, "to_state": State(GREZZA, "unavailable")}
    variabili = _variabili(trigger, [letture.get(i, 0.0) for i in range(8)])
    assert _vero(hass, azione["if"][0]["value_template"], variabili) is annota
    if annota:
        valore = [float(v) for v in _rendi(hass, azione["then"][0]["data"]["value"], variabili).split("|")]
        attese = [0.0] * 8
        attese[prima] = round(iniziata.timestamp(), 1)
        assert valore == attese
        assert azione["then"][0]["target"]["entity_id"] == LETTURE


async def _registro_dopo_l_avvio(hass: HomeAssistant, freezer, velocita: int, fase_prima: bool = True) -> None:
    """Automazione Registro Comandi e Scelte vera dopo un avvio di Home Assistant: aiutanti vuoti, prima lettura
    (``velocita``) arrivata prima che l'automazione ascolti, riallineamento finito (o in corso)."""
    testi = {e.split(".", 1)[1]: {"initial": "", "max": 255} for e in (SCELTA, COMANDI, LETTURE, IN_VIAGGIO)}
    assert await async_setup_component(hass, "input_text", {"input_text": testi})
    hass.states.async_set(GREZZA, _ventola(velocita))
    freezer.tick(timedelta(seconds=1))
    # riallineamento delle allerte finito (0) o ancora in corso (1)
    hass.states.async_set(FASE, "0" if fase_prima else "1")
    hass.states.async_set(FASE_NATIVA, "0" if fase_prima else "1")
    freezer.tick(timedelta(seconds=1))
    assert await async_setup_component(hass, "automation", {"automation": [_registro()]})
    await hass.async_block_till_done()
    freezer.tick(timedelta(seconds=20))
    assert hass.states.get(LETTURE).state == "" and hass.states.get(SCELTA).state == ""


@pytest.mark.parametrize(("prima", "scelta"), [
    (3, 5),    # caso A della prova: VMC a Velocità 3 da prima del riavvio, Iperventilazione dal telecomando della VMC
    (1, 4),    # caso C: VMC a Velocità 1 dall'avvio, Velocità 4
    (2, 0),
])
async def test_r1b_automazione_vera_scelta_dopo_l_avvio(hass: HomeAssistant, freezer, prima: int,
                                                        scelta: int) -> None:
    """Dopo l'avvio (Registro vuoto), la velocità scelta dal telecomando della VMC mentre le letture falliscono è la
    scelta dell'utente alla prima lettura buona; l'ultima velocità letta prima delle letture fallite è annotata con
    l'ora della sua lettura."""
    await _registro_dopo_l_avvio(hass, freezer, prima)
    letta = hass.states.get(GREZZA).last_changed
    await _lettura_fallita_poi(hass, freezer, scelta)
    codice, ora, origine = hass.states.get(SCELTA).state.split("|")
    assert (codice, origine) == (f"0000{scelta}", "lettura") and float(ora) == _ora()
    letture = [float(t) for t in hass.states.get(LETTURE).state.split("|")]
    assert letture[prima] == round(letta.timestamp(), 1) and letture[scelta] == _ora()


@pytest.mark.parametrize("ritorno", [3, 1])
async def test_r1b_automazione_vera_stessa_velocita_o_velocita_1_controllo(hass: HomeAssistant, freezer,
                                                                            ritorno: int) -> None:
    """Controllo: dopo l'avvio, la VMC torna leggibile alla velocità di prima (taglio della corrente: velocità
    memorizzata e ripristinata) o a Velocità 1: nessuna scelta."""
    await _registro_dopo_l_avvio(hass, freezer, 3)
    await _lettura_fallita_poi(hass, freezer, ritorno)
    assert hass.states.get(SCELTA).state == ""


async def test_r1b_automazione_vera_letture_fallite_prima_del_riallineamento_controllo(hass: HomeAssistant,
                                                                                        freezer) -> None:
    """Controllo: letture fallite iniziate prima della fine del riallineamento delle allerte dopo l'avvio: la prima
    lettura buona non è una scelta (anche con l'ultima velocità letta ora annotata)."""
    await _registro_dopo_l_avvio(hass, freezer, 3, fase_prima=False)
    hass.states.async_set(GREZZA, "unavailable")
    await hass.async_block_till_done()
    freezer.tick(timedelta(seconds=5))
    hass.states.async_set(FASE, "0")
    hass.states.async_set(FASE_NATIVA, "0")
    freezer.tick(timedelta(seconds=20))
    hass.states.async_set(GREZZA, _ventola(5))
    await hass.async_block_till_done()
    assert hass.states.get(SCELTA).state == ""


# ------------------------------------------------------------------------------------------------ A1-N2
# A1-N2 (resto di A1-R2): una velocità scelta dal telecomando della VMC (o dall'App) uguale a quella di prima del
# comando non era una scelta se l'automazione aveva mandato quella stessa velocità meno di 20 s prima, anche quando la
# VMC aveva già eseguito un comando mandato dopo: il ciclo di conferma continuava e la scelta andava persa (prova
# ``prova_nuovo_scelta_entro_20s.py`` casi J e K; scenari CSC 116). Ora la finestra dei 20 s di un comando non vale più
# se la VMC ha già eseguito un comando mandato dopo, e quella di un tasto della finestra Telecomando se la VMC ha già
# eseguito il tasto o un comando mandato dopo (variabile ``eseguito`` del Registro: ora dell'ultimo comando la cui
# velocità è stata letta dopo l'invio). Il comando stesso no: i cicli ripetono lo stesso comando ogni 4 s e la velocità
# letta dopo l'invio può essere di una copia mandata prima, mentre l'ultima copia arriva a una VMC lenta dopo la scelta
# (unione delle correzioni: 52 scenari A1 passati su 544baef, scelta dalla finestra Telecomando durante Δ Temp. e Lim.
# Δ PdR persa).
# 10.3.13 (audit della 10.3.12 pubblicata, B1-N4, B1-N5, B1-N2): la finestra dei 20 s e la variabile ``eseguito`` non ci
# sono più: il Registro tiene in ordine i comandi e i tasti in viaggio verso la VMC (tests/test_v10313_registro.py) e la
# scelta è una velocità letta senza un comando o un tasto in viaggio con quella velocità. I casi di sotto erano resi sulle
# variabili della 10.3.12 (ore dell'ultimo comando e dell'ultima lettura per velocità); ora sono sequenze di eventi con
# le stesse ore, fatte passare per il Registro intero (Home Assistant e motore nativo, stessi aiutanti a ogni evento), con
# lo stesso esito di prima, che hanno anche sulla 97ea01e. Il caso «controllo eseguito lui» ora ha la copia del comando
# 1 che il ciclo ripete (la lettura del comando 1 era di una copia mandata prima): senza copia, una Velocità 1 dall'App
# dopo un comando 1 già eseguito e superato dalla Velocità 2 è una scelta (B1-N5).
PRIMA_N2 = ("{{ ora - comandi[a[1] | int] >= 20 and not (scelta[0] == a[1] and scelta[2] == 'scheda' "
            "and ora - (scelta[1] | float(0)) < 20) }}")
DOPO_N2 = ("{{ (ora - comandi[a[1] | int] >= 20 or comandi[a[1] | int] < eseguito) and not (scelta[0] == a[1] "
           "and scelta[2] == 'scheda' and ora - (scelta[1] | float(0)) < 20 and (scelta[1] | float(0)) > eseguito) }}")


def test_n2_le_due_condizioni_della_scelta() -> None:
    """Le due condizioni della scelta del Registro (lettura valida -> valida, prima lettura dopo letture fallite) hanno
    la stessa forma; 10.3.13: nessuna velocità in viaggio con la velocità letta, né la forma di 544baef né quella della
    10.3.12; 10.3.14 (correzione R1 del Registro, classe R2: lettura arrivata dopo un tasto della finestra Telecomando
    non ancora eseguito): anche niente tasto della finestra Telecomando ancora non eseguito (``tasto_non_eseguito``),
    nelle due condizioni."""
    # quattro scelte Q6 (FG-b): il passo con «choose» (prima c'è il ramo nuovo della scelta di prima riscritta)
    condizione = next(a for a in _registro()["actions"] if "choose" in a)["choose"][2]["conditions"][0]["value_template"]
    # 10.3.15 giro 7 (G1b): anche niente comando dell'automazione in viaggio letto troppo presto (``troppo_presto``)
    # 10.3.15 giro 9 (G1b «App, App»): nella condizione lettura valida -> valida anche niente arrivo di un comando
    # dell'automazione già letto dopo un'altra scelta (``arrivo_comando_gia_letto``)
    assert condizione.count("{{ spiegata < 0 and not tasto_non_eseguito and troppo_presto | length == 0 }}") == 1
    assert condizione.count("{{ spiegata < 0 and not tasto_non_eseguito and troppo_presto | length == 0 and not "
                            "arrivo_comando_gia_letto }}") == 1
    assert PRIMA_N2 not in condizione and DOPO_N2 not in condizione
    assert "spiegata" in _registro()["variables"] and "eseguito" not in _registro()["variables"]
    assert "tasto_non_eseguito" in _registro()["variables"]


@pytest.mark.parametrize(("caso", "eventi", "atteso"), [
    # J: comando 1 17 s prima (VMC già a 1), comando 0 2 s prima eseguito (letto 1,5 s prima): Velocità 1 è una scelta
    ("J", [("lettura", 0.0, 1), ("comando", 13.0, 1), ("comando", 28.0, 0), ("lettura", 28.5, 0),
           ("lettura", 30.0, 1)], True),
    # K: ripristino 3 eseguito dopo il comando 1 dell'allerta
    ("K", [("lettura", 16.0, 1), ("comando", 21.0, 1), ("comando", 28.0, 3), ("lettura", 28.5, 3),
           ("lettura", 30.0, 1)], True),
    # controllo: il comando 1 e la sua copia (il ciclo lo ripete), la lettura 1 è della prima; poi la VMC passa a 2
    # prima che sia passata la latenza (4,5 s) dalla copia: la lettura 1 è la copia, ancora in viaggio verso una VMC lenta.
    # Quattro scelte Q6 (Q6C-2): la lettura 1 a 29,9 s, 7,9 s dopo la copia: la copia, ultimo comando dell'automazione
    # della Velocità 1, spiega la lettura della sua velocità fino a 8 secondi dall'invio (quattro scelte Q4 C1, regola
    # degli 8 secondi del tempo non noto: la latenza di 4,5 s può essere misurata su una scelta dall'App uguale al
    # comando, letta prima del suo arrivo); prima la lettura 1 era a 30,0 s, che dalla Q4 C1 è una scelta (caso sotto)
    ("controllo eseguito lui", [("lettura", 0.0, 3), ("comando", 18.0, 1), ("comando", 22.0, 1), ("lettura", 22.5, 1),
                                ("lettura", 26.0, 2), ("lettura", 29.9, 1)], False),
    # Quattro scelte Q6 (Q6C-2): la stessa lettura 1 a 30,0 s, 8,0 s dopo la copia, è una scelta (quattro scelte Q4 C1:
    # la copia, ultimo comando dell'automazione della sua velocità, è eseguita da 8 secondi). Home Assistant non distingue
    # una Velocità 1 scelta dopo la Velocità 2 dall'arrivo in ritardo della copia [Foglio Logiche A27 N.B. «UNA VELOCITA'
    # SCELTA DALL'APP AIR GUARD O DAL TELECOMANDO DELLA VMC UGUALE A QUELLA DI UN COMANDO DELL'AUTOMAZIONE MANDATO PRIMA DI
    # UN'ALTRA SCELTA DALL'APP PUO' ESSERE PRESA PER L'ARRIVO DI QUEL COMANDO: PUO' RESTARE LA SCELTA O ESSERE RIMANDATA LA
    # SCELTA DI PRIMA», QC11 C deciso il 24-12-2026: valgono le due]; prima (10.3.13, regola R3) la Velocità 2 letta prima
    # della latenza dalla copia la lasciava in viaggio fino alla latenza più 10 secondi: non era una scelta (False)
    ("eseguito lui da 8 s", [("lettura", 0.0, 3), ("comando", 18.0, 1), ("comando", 22.0, 1), ("lettura", 22.5, 1),
                             ("lettura", 26.0, 2), ("lettura", 30.0, 1)], True),
    # 10.3.14 (correzione R1 del Registro, classe R3 forma b): la VMC passa a 2 quando la latenza dalla copia è già
    # passata (22 + 4,5 <= 27): la copia era già arrivata (senza effetto, la VMC era già a 1), quindi la Velocità 1 a
    # 30 s è una scelta
    ("copia arrivata prima della lettura 2", [("lettura", 0.0, 3), ("comando", 18.0, 1), ("comando", 22.0, 1),
                                              ("lettura", 22.5, 1), ("lettura", 27.0, 2), ("lettura", 30.0, 1)], True),
    # tasto Velocità 1 della finestra Telecomando 8 s prima, poi un comando 3 dell'automazione eseguito
    ("tasto superato", [("lettura", 0.0, 2), ("tasto", 22.0, 1), ("comando", 25.0, 3), ("lettura", 25.5, 3),
                        ("lettura", 30.0, 1)], True),
    # controlli: comando 0 non ancora eseguito: il comando 1 può essere ancora in viaggio
    ("controllo J non eseguito", [("lettura", 0.0, 0), ("comando", 22.0, 1), ("comando", 28.0, 0),
                                  ("lettura", 30.0, 1)], False),
    # comando 1 mandato dopo il comando eseguito: ancora in viaggio
    ("controllo comando dopo", [("lettura", 0.0, 2), ("comando", 25.0, 0), ("lettura", 25.5, 0), ("comando", 29.0, 1),
                                ("lettura", 30.0, 1)], False),
    # tasto Velocità 1 non ancora eseguito: la lettura è il suo comando
    ("controllo tasto", [("lettura", 0.0, 0), ("tasto", 27.0, 1), ("lettura", 30.0, 1)], False),
    # controllo: la lettura 4 nello stesso decimo di secondo del comando 4 (il ripristino che rimanda la scelta 4 appena
    # letta) non dice che il comando 4 è eseguito: la lettura 0 può essere la copia in ritardo del comando 0 di prima
    # (scenari CSC|3025 e CSC|7461 della fine del Congelamento, unione delle correzioni)
    ("controllo stesso decimo", [("lettura", 0.0, 2), ("comando", 20.0, 0), ("comando", 24.0, 0), ("lettura", 26.0, 0),
                                 ("comando", 28.0, 4), ("lettura", 28.0, 4), ("lettura", 30.0, 0)], False),
    # nessun comando eseguito: comando 4 15 s prima in viaggio, 25 s prima non più
    ("controllo 20 s", [("lettura", 0.0, 2), ("comando", 15.0, 4), ("lettura", 30.0, 4)], False),
    ("controllo 25 s", [("lettura", 0.0, 2), ("comando", 5.0, 4), ("lettura", 30.0, 4)], True),
])
async def test_n2_scelta_entro_20s_da_un_comando_gia_eseguito(hass: HomeAssistant, freezer, caso: str,
                                                               eventi: list[tuple], atteso: bool) -> None:
    """Lettura valida che cambia: il comando della stessa velocità non conta più se la VMC ha già eseguito un comando
    mandato dopo (quella di un tasto anche se ha eseguito il tasto); l'ultima lettura è una scelta «lettura» o no."""
    dopo = _sequenza(hass, freezer, eventi)
    letta = f"0000{eventi[-1][2]}"
    assert (_scelta(dopo[-1][SCELTA]) == (letta, "lettura")) is atteso, caso


async def test_n2_prima_lettura_dopo_letture_fallite(hass: HomeAssistant, freezer) -> None:
    """Stessa regola per la prima velocità letta dopo letture fallite (l'altra condizione della scelta): comando 3 10 s
    prima, poi comando 0 eseguito; la VMC torna leggibile a Velocità 3 (scelta dal telecomando della VMC)."""
    prima = [("lettura", 0.0, 2), ("comando", 20.0, 3), ("comando", 25.0, 0)]
    dopo = _sequenza(hass, freezer, [*prima, ("lettura", 25.5, 0), ("lettura", 27.0, "unavailable"),
                                     ("lettura", 30.0, 3)])
    assert _scelta(dopo[-1][SCELTA]) == ("00003", "lettura")
    # controllo: comando 0 non eseguito, il comando 3 può essere ancora in viaggio
    dopo = _sequenza(hass, freezer, [*prima, ("lettura", 27.0, "unavailable"), ("lettura", 30.0, 3)])
    assert dopo[-1][SCELTA] == ""


async def _comando(hass: HomeAssistant, servizio: str) -> None:
    """Comando di velocità dell'automazione (senza utente), come lo vede il Registro."""
    hass.bus.async_fire("call_service", {"domain": "shell_command", "service": servizio, "service_data": {}})
    await hass.async_block_till_done()


async def _lettura(hass: HomeAssistant, freezer, secondi: float, codice: int) -> None:
    freezer.tick(timedelta(seconds=secondi))
    hass.states.async_set(GREZZA, _ventola(codice))
    await hass.async_block_till_done()


@pytest.mark.parametrize("scelta_dopo", [
    2.0,     # caso J: 8,5 s dopo l'ultimo comando 1 (su 544baef non registrata)
    14.0,    # come il caso L della prova: 20,5 s dopo, registrata anche su 544baef
])
async def test_n2_automazione_vera_fine_inquinanti(hass: HomeAssistant, freezer, scelta_dopo: float) -> None:
    """Registro vero: comando 1 dell'automazione eseguito, di nuovo 1 dopo 9 s (VMC già a 1), comando 0 dopo altri 6 s
    eseguito, poi Velocità 1 dal telecomando della VMC: è la scelta dell'utente (ferma il ciclo del comando 0)."""
    await _registro_dopo_l_avvio(hass, freezer, 0)
    await _comando(hass, "vmc_master_velocita_1")
    await _lettura(hass, freezer, 0.5, 1)
    freezer.tick(timedelta(seconds=8.5))
    await _comando(hass, "vmc_master_velocita_1")
    freezer.tick(timedelta(seconds=6))
    await _comando(hass, "vmc_master_velocita_0")
    await _lettura(hass, freezer, 0.5, 0)
    assert hass.states.get(SCELTA).state == ""
    await _lettura(hass, freezer, scelta_dopo, 1)
    stato = hass.states.get(SCELTA).state
    assert (stato.split("|")[0], stato.split("|")[2], float(stato.split("|")[1])) == ("00001", "lettura", _ora())


async def test_n2_automazione_vera_comando_in_viaggio_controllo(hass: HomeAssistant, freezer) -> None:
    """Controllo: VMC lenta, il comando 1 arriva 3 s dopo l'invio (nessun comando eseguito dopo di lui): la lettura
    è il comando, non una scelta."""
    await _registro_dopo_l_avvio(hass, freezer, 0)
    await _comando(hass, "vmc_master_velocita_1")
    await _lettura(hass, freezer, 3, 1)
    assert hass.states.get(SCELTA).state == ""
