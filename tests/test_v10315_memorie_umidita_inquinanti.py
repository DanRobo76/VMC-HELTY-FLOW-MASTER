"""10.3.15, giro 8 del controllo completo (agente g8-c2): memorie dell'Umidità e degli Inquinanti scelte durante l'allerta.

G4 (Classe C, 370 casi del controllo completo, per esempio C|UMID|s3|a6|L0.5|press|0|44.0|press|6|52.0): Umidità partita
in moto (VMC a Velocità 3), Velocità 0 scelta e memorizzata, poi la velocità di avvio dell'Umidità (Notturna). Il ramo
«Umidità ON Vel. X» con la Spia Umidità Velocità 0 accesa trattava la velocità di avvio come «non cambia nulla» (eccezione
che vale solo con l'Umidità partita da 0) e a fine Umidità la VMC si fermava. Foglio Logiche A21 «SE DURANTE L'ALLERTA SI
CAMBIA VELOCITA', LA NUOVA VELOCITA' VIENE MEMORIZZATA ... E MANTENUTA»: a fine Umidità Notturna.

QC3 (proposta A, 542 casi, per esempio C|UMID|s0|a6|L0.5|press|3|44.0|press|6|52.0): Umidità partita da 0, Velocità 3
scelta e memorizzata, poi la velocità di avvio: A21 «LA STESSA VELOCITA' DI AVVIO NON CAMBIA NULLA»: a fine Umidità
torna la Velocità 3 (sulla base era una velocità cambiata e memorizzata: Notturna).

Segno dell'avvio in moto, senza aiutanti nuovi (variabile ``umidita_velocita_di_avvio`` in cima alle azioni): una memoria
dell'Umidità diversa da 0 cambiata dall'avvio in poi senza che la VMC sia passata dopo l'avvio a quella velocità (la
memoria della velocità in uso, accesa all'avvio in moto), o la memoria della velocità di avvio cambiata dall'avvio in poi
(con l'Umidità partita da 0 non si accende mai).

QC6 (proposta A, 3.109 casi) e G3 (16 casi, per esempio C|CO2|s0|a2|L3.7|card_u|3|24.0|card_u|1|36.0): Inquinanti partiti
da Velocità 0, Velocità 1 scelta con la VMC a un'altra velocità (scelta non ancora memorizzata, o memorizzata ma il suo
evento in coda scartato perché la lettura era già cambiata): Foglio Logiche E6, l'eccezione «non cambia nulla» vale solo
con la VMC già a Velocità 1: è una velocità cambiata, memorizzata e mantenuta (a fine allerta Velocità 1; sulla base 0).
Variabile ``qc6_velocita_1_cambiata``: l'ultimo passaggio letto o l'ultimo comando dell'automazione prima della scelta non
è la Velocità 1 (con il comando di avvio degli Inquinanti ancora in viaggio la VMC è già a Velocità 1).

Prove con i modelli resi da Home Assistant e dal codice tradotto della modalità nativa (devono dare lo stesso risultato).
Sulla base 8f13875 le variabili non esistono: falliscono tutte le prove.
"""

from __future__ import annotations

import time

import pytest
from homeassistant.core import HomeAssistant

from .test_v10312_rimando import _rendi
from .test_v10313_osservazioni import _automazione, _passo

SOGLIA = "input_boolean.vmc_master_umidita_verifica_soglia_valore_spia"
AVVIO = "input_select.vmc_master_speed_umidita"
LETTA = "sensor.vmc_master_status_ventola_lettura_codice_interpretato"
LETTA_I = "sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia"
LETTURE = "input_text.vmc_master_ultime_letture_velocita"
COMANDI = "input_text.vmc_master_ultimi_comandi_automazione"
SCELTA = "input_text.vmc_master_ultima_scelta_utente"
PARTENZA = "input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0"
CHIAVI = ["0", "1", "2", "3", "4", "iperventilazione", "notturna", "freecooling"]
NOMI = ["Velocità 0", "Velocità 1", "Velocità 2", "Velocità 3", "Velocità 4", "Iperventilazione", "Notturna", "Free Cooling"]


def _spia(i: int) -> str:
    return f"input_boolean.vmc_master_spia_umidita_velocita_{CHIAVI[i]}"


def _metti(hass: HomeAssistant, entita: str, stato: str, ora: float | None = None) -> None:
    hass.states.async_set(entita, stato, timestamp=ora)
    if entita.startswith("input_boolean."):
        # la modalità nativa legge le spie come binary_sensor (stesso nome)
        hass.states.async_set(entita.replace("input_boolean.", "binary_sensor."), stato, timestamp=ora)


def _ore(**ore: float) -> str:
    return "|".join(str(round(ore.get(f"v{i}", 0.0), 1)) for i in range(8))


def _umidita(hass: HomeAssistant, letta: int, spie: dict[int, tuple[str, float]], letture: dict[str, float] | None,
             avvio: str = "Notturna", comandi: dict[str, float] | None = None) -> None:
    """Umidità partita 60 s fa (ora ``t0``), VMC letta a ``letta``; ``spie``: memoria -> (stato, secondi dall'avvio);
    ``letture``: passaggi della VMC (secondi dall'avvio). Le memorie non nominate sono spente da 100 s prima dell'avvio."""
    t0 = time.time() - 60
    _metti(hass, SOGLIA, "on", t0)
    _metti(hass, AVVIO, avvio)
    _metti(hass, LETTA, NOMI[letta])
    _metti(hass, LETTA_I, NOMI[letta])
    for i in range(8):
        stato, dt = spie.get(i, ("off", -100.0))
        _metti(hass, _spia(i), stato, t0 + dt)
    _metti(hass, LETTURE, "" if letture is None else _ore(**{k: t0 + v for k, v in letture.items()}))
    # comandi dell'automazione: quello dell'avvio (alla velocità in uso se in moto, a quella di avvio se da 0)
    _metti(hass, COMANDI, _ore(**{k: t0 + v for k, v in (comandi or {"v6": 0.0}).items()}))


@pytest.mark.parametrize(("nome", "tid", "letta", "spie", "letture", "atteso"), [
    # G4: Umidità partita in moto da Velocità 3 (memoria 3 accesa all'avvio), Velocità 0 memorizzata a 12 s, Notturna
    ("g4_partita_da_3", "umidita_velocita_notturna", 6, {0: ("on", 12.0), 3: ("off", 12.0)},
     {"v3": -50.0, "v0": 6.0, "v6": 14.0}, "cambiata"),
    # G4 con la VMC in moto già alla velocità di avvio (memoria Notturna accesa all'avvio)
    ("g4_partita_da_avvio", "umidita_velocita_notturna", 6, {0: ("on", 12.0), 6: ("off", 12.0)},
     {"v6": 14.0, "v0": 6.0}, "cambiata"),
    # Umidità partita da 0, velocità di avvio arrivata (memoria 0 accesa all'avvio): non cambia nulla (come prima)
    ("da_0_avvio", "umidita_velocita_notturna", 6, {0: ("on", 0.0)}, {"v0": -50.0, "v6": 29.0}, "avvio_da_0"),
    # Umidità partita da 0, Velocità 0 scelta e mantenuta, poi la velocità di avvio: non cambia nulla (come prima)
    ("da_0_zero_mantenuta", "umidita_velocita_notturna", 6, {0: ("on", 0.0)}, {"v0": 40.0, "v6": 50.0},
     "avvio_da_0"),
    # QC3: Umidità partita da 0, Velocità 3 memorizzata, poi la velocità di avvio: non cambia nulla (proposta A)
    ("qc3_da_0_tre", "umidita_velocita_notturna", 6, {0: ("off", 20.0), 3: ("on", 20.0)},
     {"v0": -50.0, "v6": 50.0, "v3": 16.0}, "nulla"),
    # tre scelte con l'Umidità partita da 0: Velocità 3 memorizzata, poi Velocità 0 memorizzata, poi la velocità di avvio:
    # non cambia nulla (la memoria 3 si è accesa dopo un passaggio a Velocità 3 dopo l'avvio)
    ("da_0_tre_poi_zero", "umidita_velocita_notturna", 6, {0: ("on", 30.0), 3: ("off", 30.0)},
     {"v0": 26.0, "v6": 50.0, "v3": 16.0}, "avvio_da_0"),
    # Umidità partita in moto da 3, Velocità 1 memorizzata, poi la velocità di avvio: velocità cambiata (come prima)
    ("moto_uno", "umidita_velocita_notturna", 6, {1: ("on", 20.0), 3: ("off", 20.0)},
     {"v3": -50.0, "v1": 16.0, "v6": 50.0}, "cambiata"),
    # registro delle letture vuoto (riparte vuoto a ogni avvio di Home Assistant): la memoria della velocità di avvio
    ("g4_registro_vuoto", "umidita_velocita_notturna", 6, {0: ("on", 12.0), 6: ("off", 12.0)}, None, "cambiata"),
    # una velocità diversa da quella di avvio, o un altro evento: niente cambia
    ("altra_velocita", "umidita_velocita_2", 2, {0: ("on", 12.0), 3: ("off", 12.0)}, {"v3": -50.0}, "diversa"),
    ("altro_evento", "umidita_velocita_0", 6, {0: ("on", 12.0), 3: ("off", 12.0)}, {"v3": -50.0}, "diversa"),
    # G4 con la VMC lenta: Velocità 1 scelta subito dopo l'avvio in moto da 3, il comando dell'avvio (Velocità 3) arriva
    # dopo e la VMC ripassa a 3 (il registro delle letture non lo mostra più): vale il comando dell'avvio a quella velocità
    ("g4_avvio_in_viaggio", "umidita_velocita_notturna", 6, {1: ("on", 12.0), 3: ("off", 12.0)},
     {"v3": 4.0, "v1": 8.0, "v6": 14.0}, "cambiata"),
    # QC3 alla fine dell'Umidità: partita da 0, Velocità 3 memorizzata, VMC alla velocità di avvio scelta dopo (che non
    # cambia nulla): non è una scelta degli ultimi secondi, il ripristino rimanda la Velocità 3
    ("qc3_fine", "spia_umidita_off", 6, {0: ("off", 20.0), 3: ("on", 20.0)}, {"v0": -50.0, "v6": 50.0, "v3": 16.0},
     "nulla"),
    ("g4_fine", "spia_umidita_off", 6, {6: ("on", 30.0), 3: ("off", 12.0)}, {"v3": -50.0, "v0": 6.0, "v6": 24.0},
     "cambiata"),
])
async def test_velocita_di_avvio_dell_umidita(hass: HomeAssistant, nome: str, tid: str, letta: int,
                                             spie: dict[int, tuple[str, float]], letture: dict[str, float] | None,
                                             atteso: str) -> None:
    in_moto_da_3 = nome.startswith(("g4", "moto", "altr")) and nome != "g4_partita_da_avvio"
    _umidita(hass, letta, spie, letture, comandi={"v3": 0.0} if in_moto_da_3 else None)
    testo = _passo("Punti G4 e QC3")["variables"]["umidita_velocita_di_avvio"]
    assert _rendi(hass, testo, {"trigger": {"id": tid}}).strip() == atteso, nome


def test_rami_della_velocita_di_avvio() -> None:
    """I 7 rami «Umidità ON Vel. X» (1-4, Notturna, Iperventilazione, Free Cooling) decidono con la variabile: «avvio_da_0»
    è l'unico caso «non cambia nulla» con la memoria 0, «nulla» ferma il ramo (QC3 A) salvo una velocità scelta prima da
    memorizzare (QC2 A)."""
    rami = [r for r in _automazione()["actions"][-1]["choose"]
            if str(r.get("alias", "")).startswith("Umidità ON Vel. ") and not r["alias"].startswith("Umidità ON Vel. 0 ")]
    assert len(rami) == 7
    for ramo in rami:
        passi = ramo["sequence"]
        # giro «tre scelte» T1 (f2, gruppo A di g1-umid): «nulla» ferma il ramo salvo una velocità scelta prima e non
        # ancora memorizzata (QC2 A, la memorizza); prima «nulla» lo fermava sempre
        ferma = [p for p in passi if p.get("value_template", "").strip()
                 == "{{ umidita_velocita_di_avvio != 'nulla' or qc2_velocita_scelta_prima | int(-1) >= 0 }}"]
        assert len(ferma) == 1, ramo["alias"]
        assert "umidita_velocita_di_avvio" in str(passi[passi.index(ferma[0]) + 1]), ramo["alias"]
        assert "is_state('input_boolean.vmc_master_spia_umidita_velocita_0', 'on')}}" not in str(passi), ramo["alias"]
    # i modelli che leggono la variabile sono solo l'espressione (un «#» dentro un blocco «>-» non è un commento YAML:
    # il modello renderebbe un testo, cioè falso)
    modelli = []

    def visita(nodo: object) -> None:
        if isinstance(nodo, dict):
            for k, v in nodo.items():
                if k == "value_template" and "umidita_velocita_di_avvio" in str(v):
                    modelli.append(str(v).strip())
                visita(v)
        elif isinstance(nodo, list):
            for v in nodo:
                visita(v)

    visita(rami)
    assert len(modelli) == 14
    assert all(m.endswith("}}") and "#" not in m for m in modelli), modelli


@pytest.mark.parametrize(("valore", "atteso"), [("diversa", True), ("cambiata", True), ("avvio_da_0", False)])
async def test_condizione_dei_rami(hass: HomeAssistant, valore: str, atteso: bool) -> None:
    """La condizione dei 6 rami «Umidità ON Vel. X» (1-4, Notturna, Iperventilazione): memorizza la velocità letta salvo
    la velocità di avvio dell'Umidità partita da 0 con la memoria 0 (sulla base: con la memoria 0 accesa, sempre)."""
    passo = _passo("Umidità ON Vel. 3 [Spia")
    (cond,) = [p for p in passo["sequence"] if "if" in p and "umidita_velocita_di_avvio" in str(p["if"])]
    assert (_rendi(hass, cond["if"][0]["value_template"], {"umidita_velocita_di_avvio": valore}).strip() == "True") is atteso


def _inquinanti(hass: HomeAssistant, partenza: str, scelta: float, letture: dict[str, float],
                comandi: dict[str, float]) -> None:
    """Inquinanti partiti da Velocità 0 60 s fa (ora ``t0``); ultima scelta Velocità 1 dalla finestra Telecomando a
    ``scelta`` secondi dall'avvio; passaggi letti e comandi dell'automazione in secondi dall'avvio."""
    t0 = round(time.time() - 60, 1)
    _metti(hass, PARTENZA, partenza, t0)
    _metti(hass, SCELTA, f"00001|{t0 + scelta:.1f}|scheda")
    _metti(hass, LETTURE, _ore(**{k: t0 + v for k, v in letture.items()}))
    _metti(hass, COMANDI, _ore(**{k: t0 + v for k, v in comandi.items()}))


@pytest.mark.parametrize(("nome", "partenza", "scelta", "letture", "comandi", "atteso"), [
    # G3: Velocità 3 scelta a 6 s e letta a 6,5 s, Velocità 1 a 15 s (dopo la memorizzazione della 3, evento scartato)
    ("g3", "on", 15.0, {"v0": -100.0, "v1": 0.5, "v3": 6.5}, {"v1": 0.0}, True),
    # QC6: Notturna scelta e letta, non ancora memorizzata, poi Velocità 1
    ("qc6_notturna", "on", 10.0, {"v0": -100.0, "v1": 0.5, "v6": 6.5}, {"v1": 0.0}, True),
    # QC6: Velocità 0 scelta (VMC ferma, riavvio non ancora mandato), poi Velocità 1
    ("qc6_zero", "on", 10.0, {"v0": 6.5, "v1": 0.5}, {"v1": 0.0}, True),
    # VMC già a Velocità 1 (comando di avvio arrivato): non cambia nulla
    ("gia_a_uno", "on", 5.0, {"v0": -100.0, "v1": 0.5}, {"v1": 0.0}, False),
    # comando di avvio degli Inquinanti ancora in viaggio (VMC lenta): la VMC è già a Velocità 1, non cambia nulla
    ("avvio_in_viaggio", "on", 0.9, {"v0": -100.0, "v1": 4.0}, {"v1": 0.0}, False),
    # Velocità 0 scelta, poi il riavvio a Velocità 1 mandato dall'automazione, poi Velocità 1: non cambia nulla
    ("dopo_il_riavvio", "on", 16.0, {"v0": 6.5, "v1": 15.5}, {"v1": 15.0}, False),
    # Inquinanti non partiti da Velocità 0: regola di prima
    ("non_da_0", "off", 15.0, {"v1": 0.5, "v3": 6.5}, {"v1": 0.0}, False),
    # scelta fatta prima dell'avvio degli Inquinanti: regola di prima
    ("scelta_prima", "on", -3.0, {"v0": -100.0, "v3": -10.0}, {"v1": 0.0}, False),
])
async def test_velocita_1_cambiata_inquinanti_da_0(hass: HomeAssistant, nome: str, partenza: str, scelta: float,
                                                  letture: dict[str, float], comandi: dict[str, float],
                                                  atteso: bool) -> None:
    _inquinanti(hass, partenza, scelta, letture, comandi)
    passo = _passo("Punto QC6")
    reso = _rendi(hass, passo["variables"]["qc6_velocita_1_cambiata"], {})
    assert (reso.strip() == "True") is atteso, nome
