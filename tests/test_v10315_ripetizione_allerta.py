"""10.3.15, giro 4 (g4-rip): la memoria dell'Umidità già uguale non ripete il comando e non fa aspettare un altro giro di
conferma all'allerta più importante partita nel frattempo.

Caso della Classe B del controllo completo ``B|UMID|CONG|s3|a1|L3.7|42.1`` (gruppo G1 di g3-b): VMC a Velocità 3, VMC
lenta (3,7 s), sale l'umidità (10,0 s); a 38,0 s l'avvio dell'Umidità (trigger ``spia_umidita_on``, VMC già in moto)
memorizza la Velocità 3 (Spia Umidità Velocità 3) e manda il comando 3 con il suo giro di conferma (fino a 43,05 s).
Dalla stessa ora la condizione della memoria della Velocità 3 (trigger ``umidita_velocita_3``, 4 s) è vera: scatta a
42,0 s e resta in coda (l'automazione esegue un evento alla volta); a 42,1 s il Congelamento va oltre soglia (TIMING 0)
e il suo evento si mette in coda dietro. A 43,05 s, finito il giro del comando d'avvio, toccava alla memoria: la memoria
era già la Velocità 3 e la VMC già a 3, ma il ramo riaccendeva la stessa spia e rimandava il comando 3 con un altro giro
di conferma intero (43,05-48,1 s); il comando 0 del Congelamento partiva solo a 48,1 s, 6,0 s dopo il suo TIMING.

Foglio Logiche A27 N.B. (decisione approvata del 16-12): «UN COMANDO DOVUTO A UN NUOVO EVENTO ... ASPETTA LA FINE DEL GIRO
DI CONFERMA DEL COMANDO GIA' PARTITO: PUO' PARTIRE FINO A CIRCA 4 SECONDI DOPO IL SUO TIMING»; A27 «FANNO ECCEZIONE
CONGELAMENTO E Δ TEMP., CHE IMPONGONO COMUNQUE LA LORO VELOCITA'»; A21 «SE DURANTE L'ALLERTA SI CAMBIA VELOCITA', LA
NUOVA VELOCITA' VIENE MEMORIZZATA DOPO 4 SECONDI»: con la memoria già uguale non c'è nessuna velocità nuova da memorizzare
né da comandare. Finestra mirata di g3-b (UMID+CONG / UMID+DELTA / UMID+PDR, 2.184 casi): su 5101b2e 216 sbagliati
(ritardo 5,5-6,1 s) + 136 da decidere QB12 con la stessa ripetizione in mezzo (5,10-5,40 s): 352 casi con il comando
dell'Umidità ripetuto DOPO il TIMING dell'allerta; dopo la correzione 0 sbagliati, 0 ripetizioni.

Correzione (tutti gli 8 rami «Umidità ON Vel. X»: Velocità 0 mantenuta, 1, 2, 3, 4, Notturna, Iperventilazione, Free
Cooling): una variabile ``memoria_umidita_gia_uguale`` letta prima di accendere la memoria; con la memoria già uguale
(per la Velocità 0: Spia Velocità 0 e Velocità 0 mantenuta già accese) le spie si riaccendono come prima ma il comando e
il suo giro di conferma non partono. La gemella è la stessa memoria dopo il ripristino di fine allerta (es. fine del
Congelamento che rimanda la Velocità 3 dell'Umidità: la memoria scattava 4 s dopo e ripeteva il 3). Con una memoria che
cambia (velocità scelta durante l'Umidità) il comando parte come prima.

Prove con i passi veri dell'Automazione VMC Master eseguiti da Home Assistant (comandi finti): su 5101b2e falliscono le
prove con «rilievo» nel nome; quelle «come_prima» passano su tutti e due.
"""

from __future__ import annotations

import time
from typing import Any

import pytest
from homeassistant.core import HomeAssistant

from tests.test_b35_allerte import SPIA_U0, _automazione
from tests.test_v10313_osservazioni import _esegui_trigger
from tests.test_v10315_umidita_rimando import (
    CHIAVI,
    COMANDO,
    LETTURA,
    MANTENUTA,
    TRIGGER,
    ULTIMI_COMANDI,
    _comandi,
    _memoria,
    _stati,
)

LETTURA_I = "sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia"
FREE = "input_boolean.vmc_master_spia_umidita_velocita_freecooling"
VARIABILE = "memoria_umidita_gia_uguale"
NUMERICHE = [1, 2, 3, 4, 5, 6]   # 5 = Iperventilazione, 6 = Notturna (codici della VMC)


def _gia_uguale(hass: HomeAssistant, v: int, avvio: int = 1) -> dict[str, str]:
    """Umidità partita da una velocità diversa da 0: la memoria è già la velocità ``v`` e la VMC è letta a ``v`` da 30 s;
    il comando ``v`` dell'avvio è partito 5 s fa (ultimo comando dell'automazione), nessuna scelta dell'utente."""
    return _stati(hass, v, v, None, invio=-5.0, lettura=-30.0, avvio=avvio)


# ------------------------------------------------------------------------------------------------ rilievo
@pytest.mark.parametrize("v", NUMERICHE)
async def test_rilievo_memoria_gia_uguale_nessun_comando(hass: HomeAssistant, v: int) -> None:
    """B|UMID|CONG|s3|a1|L3.7|42.1 in piccolo (e le altre velocità): turno della memoria della velocità ``v`` con la
    memoria già ``v`` e la VMC già a ``v``: nessun comando ripetuto (su 5101b2e rimandava ``v`` con un altro giro di
    conferma di 5 s, e il Congelamento in coda dietro partiva 6 s dopo il suo TIMING); la memoria resta."""
    avvio = 3 if v == 1 else 1   # con la velocità di avvio uguale alla letta e la Spia Velocità 0 spenta vale lo stesso
    assert await _esegui_trigger(hass, TRIGGER[v], _gia_uguale(hass, v, avvio)) == []
    assert hass.states.get(_memoria(v)).state == "on"
    for altra in NUMERICHE:
        if altra != v:
            assert hass.states.get(_memoria(altra)).state == "off"


async def test_rilievo_memoria_gia_uguale_con_la_velocita_di_avvio(hass: HomeAssistant) -> None:
    """Velocità in uso uguale alla [Set Velocità Umidità di Avvio] (B|UMID|PDR|s1|a1|...): stesso risultato."""
    assert await _esegui_trigger(hass, TRIGGER[1], _gia_uguale(hass, 1, avvio=1)) == []
    assert hass.states.get(_memoria(1)).state == "on"


async def test_rilievo_gemella_velocita_0_gia_mantenuta(hass: HomeAssistant) -> None:
    """Velocità 0 scelta durante l'Umidità già memorizzata e mantenuta (Spia Velocità 0 e Velocità 0 mantenuta accese),
    VMC già a 0 (per esempio dopo il ripristino di fine Congelamento): nessuno 0 ripetuto."""
    stati = _stati(hass, 0, 0, None, invio=-5.0, lettura=-30.0, avvio=3, mantenuta=True)
    assert await _esegui_trigger(hass, TRIGGER[0], stati) == []
    assert hass.states.get(SPIA_U0).state == "on"
    assert hass.states.get(MANTENUTA).state == "on"


async def test_rilievo_gemella_free_cooling_gia_memorizzata(hass: HomeAssistant) -> None:
    """Free Cooling già memorizzata dall'Umidità (VMC già in Free Cooling): nessun comando Free ripetuto."""
    stati = _stati(hass, 3, 3, None, invio=-5.0, lettura=-30.0, avvio=1)
    stati.update({LETTURA_I: "Free Cooling", _memoria(3): "off", FREE: "on", ULTIMI_COMANDI: _comandi({7: 0.0})})
    hass.states.async_set(LETTURA, "Free Cooling", timestamp=time.time() - 30)
    assert await _esegui_trigger(hass, "umidita_velocita_free_cooling", stati) == []
    assert hass.states.get(FREE).state == "on"


# ------------------------------------------------------------------------------------------------ come prima
@pytest.mark.parametrize("v", NUMERICHE)
@pytest.mark.parametrize("memoria", [0, 2, 4])
async def test_come_prima_memoria_che_cambia_manda_il_comando(hass: HomeAssistant, v: int, memoria: int) -> None:
    """Velocità ``v`` scelta durante l'Umidità (memoria di prima ``memoria``, diversa): la memoria passa a ``v`` e il
    comando ``v`` parte con il suo giro di conferma, come prima (A21: «LA NUOVA VELOCITA' VIENE MEMORIZZATA»)."""
    if memoria == v:
        pytest.skip("memoria uguale: caso del rilievo")
    stati = _stati(hass, v, memoria, None, invio=-40.0, lettura=-4.0, avvio=3 if v == 1 else 1)
    assert (await _esegui_trigger(hass, TRIGGER[v], stati))[:1] == [COMANDO[v]]
    assert hass.states.get(_memoria(v)).state == "on"
    assert hass.states.get(_memoria(memoria)).state == "off"


async def test_come_prima_velocita_0_scelta_durante_l_umidita(hass: HomeAssistant) -> None:
    """Velocità 0 scelta con l'Umidità in moto (memoria 3, non mantenuta): memorizzata, mantenuta e mandata."""
    stati = _stati(hass, 0, 3, "0|-4.0|lettura", invio=-40.0, lettura=-4.0)
    assert (await _esegui_trigger(hass, TRIGGER[0], stati))[:1] == [COMANDO[0]]
    assert hass.states.get(MANTENUTA).state == "on"


@pytest.mark.parametrize("scelta", [None, "0|-4.0|lettura"])
async def test_rilievo_gemella_avvio_a_velocita_0_con_la_vmc_ferma(hass: HomeAssistant, scelta: str | None) -> None:
    """10.3.15 giro 5 (resto di G1, 36 casi ``B|UMID|CO2/DELTA/VOC|s0|a0|...``): Umidità partita con la [Set Velocità
    Umidità di Avvio] su Velocità 0 e la VMC ferma (Spia Velocità 0 accesa, non mantenuta): la Velocità 0 letta 4 s dopo
    l'avvio (o scelta di nuovo) è la stessa velocità di avvio e non cambia nulla (A21): le spie come prima (Velocità 0
    mantenuta), ma nessun comando 0 ripetuto. Su aa4c344 il ramo rimandava lo 0 con un altro giro di conferma e il comando
    del Δ Temp. (o degli Inquinanti) in coda dietro partiva 6 s dopo il suo TIMING."""
    stati = _stati(hass, 0, 0, scelta, invio=-5.0, lettura=-30.0, avvio=0, mantenuta=False)
    assert await _esegui_trigger(hass, TRIGGER[0], stati) == []
    assert hass.states.get(SPIA_U0).state == "on"
    assert hass.states.get(MANTENUTA).state == "on"


async def test_come_prima_velocita_0_non_ancora_mantenuta_con_un_altro_avvio(hass: HomeAssistant) -> None:
    """Spia Velocità 0 accesa ma non mantenuta con la [Set Velocità Umidità di Avvio] su un'altra velocità (Umidità
    partita da Velocità 0, VMC alla velocità di avvio, poi letta a 0): ramo B4-4 come prima, rimanda la velocità di
    avvio (nessuna Velocità 0 mantenuta)."""
    stati = _stati(hass, 0, 0, "0|-4.0|lettura", invio=-40.0, lettura=-4.0, avvio=3, mantenuta=False)
    comandi = await _esegui_trigger(hass, TRIGGER[0], stati)
    assert comandi[:1] == [COMANDO[3]]
    assert hass.states.get(MANTENUTA).state == "off"


# ------------------------------------------------------------------------------------------------ struttura
def _rami() -> dict[str, dict[str, Any]]:
    rami: dict[str, dict[str, Any]] = {}

    def visita(nodo: Any) -> None:
        if isinstance(nodo, dict):
            condizioni = nodo.get("conditions")
            if isinstance(condizioni, list) and "sequence" in nodo:
                ids = [i for c in condizioni if isinstance(c, dict) and c.get("condition") == "trigger"
                       for i in ([c["id"]] if isinstance(c["id"], str) else c["id"])]
                if len(ids) == 1 and ids[0].startswith("umidita_velocita_"):
                    rami[ids[0]] = nodo
            for v in nodo.values():
                visita(v)
        elif isinstance(nodo, list):
            for v in nodo:
                visita(v)

    visita(_automazione()["actions"])
    return rami


def _trova(nodo: Any, prova) -> list[Any]:
    out: list[Any] = []
    if isinstance(nodo, dict):
        if prova(nodo):
            out.append(nodo)
        for v in nodo.values():
            out += _trova(v, prova)
    elif isinstance(nodo, list):
        for v in nodo:
            out += _trova(v, prova)
    return out


def test_rilievo_tutti_gli_8_rami_hanno_la_memoria_gia_uguale() -> None:
    """In tutti gli 8 rami «Umidità ON Vel. X» il ciclo del comando della memoria è dentro un «if» con la condizione
    «not memoria_umidita_gia_uguale», e la variabile si legge prima di accendere la memoria (la spia della velocità del
    ramo; per la Velocità 0 anche la Velocità 0 mantenuta)."""
    rami = _rami()
    assert set(rami) == set(TRIGGER.values()) | {"umidita_velocita_free_cooling"}
    for tid, ramo in rami.items():
        se = _trova(ramo, lambda d: "if" in d and "then" in d and VARIABILE in str(d["if"]))
        assert len(se) == 1, tid
        assert se[0]["if"][0]["value_template"].strip() == "{{ not " + VARIABILE + " }}", tid
        cicli = _trova(se[0]["then"], lambda d: "repeat" in d)
        assert len(cicli) == 1 and "shell_command" in str(cicli[0]), tid
        variabili = _trova(ramo, lambda d: isinstance(d.get("variables"), dict) and VARIABILE in d["variables"])
        assert len(variabili) == 1, tid
        testo = variabili[0]["variables"][VARIABILE]
        chiave = "freecooling" if tid.endswith("free_cooling") else tid.removeprefix("umidita_velocita_")
        assert f"input_boolean.vmc_master_spia_umidita_velocita_{chiave}" in testo, tid
        if chiave == "0":
            assert MANTENUTA in testo
    assert len({CHIAVI[v] for v in TRIGGER}) == 7
