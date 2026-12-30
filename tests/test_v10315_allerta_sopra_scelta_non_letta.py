"""10.3.15, giro 21 (agente g21-q): difetti DQ1-DQ4 della Classe Q del controllo completo (rapporto di g20-q, par. 8).

Un'allerta sopra (Congelamento, Δ Temp.) parte con un'allerta sotto in corso (Inquinanti, Umidità) e una scelta
dell'utente con il suo comando non ancora letto.

- DQ1 (Inquinanti in moto, Velocità 0 scelta prima dell'inizio dell'allerta sopra e letta solo all'inizio o dopo,
  per esempio ``Q|CO2|CONG|s3|a2|L0.5|card_u|0|23.5`` e ``Q|CO2|DELTA|s3|a2|L0.5|card_u|0|27.0``): l'allerta tiene la
  Velocità 0 come velocità in uso e la riporta alla sua fine, ma la memoria degli Inquinanti resta quella di prima
  (Velocità 3, accesa all'inizio del Congelamento dalla lettura di quel momento o dagli Inquinanti 8 secondi dopo il
  loro avvio): 8 secondi dopo la fine dell'allerta gli Inquinanti ripartivano a 3 invece di 1 e a fine Inquinanti la VMC
  restava a 3 invece di tornare a 0 (Foglio Logiche A27 «GLI INQUINANTI ANCORA PRESENTI, CHE RIAVVIANO A VELOCITA' 1
  (TIMING 8 SECONDI) LA VMC FERMATA A VELOCITA' 0», E6, decisione del proprietario 1). Correzione: nella ripresa degli
  Inquinanti dopo la fine del Congelamento o del Δ Temp. una velocità scelta dopo l'avvio degli Inquinanti e prima
  della fine dell'allerta, diversa dalla memoria degli Inquinanti e uguale alla velocità che l'allerta ha ripristinato
  (la VMC è lì), spegne la memoria di prima come una velocità scelta dopo l'evento.
- DQ2, DQ3 (Velocità 0 scelta durante il Congelamento, anche nello stesso decimo del suo inizio, con la VMC lenta e il
  comando d'avvio dell'allerta sotto mandato meno di 8 secondi prima e già arrivato): il Rimando della Scelta vedeva la
  VMC ancora alla velocità di quel comando alla fine della sua attesa (il tasto 0 non era ancora arrivato), segnava la
  Velocità 0 per il Congelamento e a fine allerta la rimandava insieme al ripristino. Foglio Logiche C6 «SE SI SCEGLIE
  VELOCITA' 0 NON CAMBIA NULLA (VMC GIA' FERMA)». Correzione: la Velocità 0 scelta durante il Congelamento non si segna
  per l'allerta (e quindi non si rimanda).
- DQ4 (tasto 0 premuto prima del Congelamento, eseguito e letto proprio all'istante del suo comando,
  ``Q|UMID|CONG|s3|a6|L0.5|card_u|0|43.5``): la lettura nello stesso istante dell'inizio contava come «letta prima
  dell'inizio» e il tasto non diventava la velocità in uso (decisione del proprietario Q5, punto 7 del giro 2). Correzione:
  una lettura meno di 0,05 secondi prima dell'inizio non conta (l'inizio non l'ha vista), nella fine del Congelamento e
  nelle due copie del Rimando della Scelta (punto QC1).

Prove con i modelli resi da Home Assistant e dal codice tradotto della modalità nativa (devono dare lo stesso
risultato). Le prove «rilievo» falliscono sulla base 1b0d89b e passano dopo; le prove «regola» passano su tutte e due.
"""

from __future__ import annotations

import time
from typing import Any

import pytest
from homeassistant.core import HomeAssistant

from .test_b35_allerte import IP, LETTURA, LETTURA_I, MEMORIE_CO2, PARTENZA, SPIA_CO2, SPIA_DELTA, _automazione
from .test_v10312_rimando import _rendi, _rimando
from .test_v10313_osservazioni import _letture
from .test_v10313_registro import SCELTA
from .test_v10315_qc2_velocita_imposta import LETTURE, _metti

SPIA_GELO = "input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia"
SENSORE_GELO = "sensor.vmc_master_congelamento_verifica_soglia"
SPIA_BO = "input_boolean.vmc_master_spia_calendario_black_out"
CHIAVI = ["0", "1", "2", "3", "4", "iperventilazione", "notturna", "freecooling"]
MEMORIE_GELO = [f"input_boolean.vmc_master_spia_velocita_{k}_congelamento" for k in CHIAVI]
NOMI = ["Velocità 0", "Velocità 1", "Velocità 2", "Velocità 3", "Velocità 4", "Iperventilazione", "Notturna",
        "Free Cooling"]


def _cerca(nodo: Any, prova) -> list:
    """Tutti i dizionari del nodo (ricorsivo) per cui ``prova`` è vera."""
    out = []
    if isinstance(nodo, dict):
        if prova(nodo):
            out.append(nodo)
        for v in nodo.values():
            out += _cerca(v, prova)
    elif isinstance(nodo, list):
        for v in nodo:
            out += _cerca(v, prova)
    return out


def _ripresa_inquinanti() -> str:
    """La condizione della ripresa degli Inquinanti 8 secondi dopo l'evento che li aveva fermati (trigger
    «inquinanti_co2_voc_on»): memoria Inquinanti di prima spenta."""
    (passo,) = _cerca(_automazione()["actions"], lambda d: str(d.get("alias", "")).startswith(
        "Logica Inquinanti in corso che riparte 8 Secondi dopo l'evento che l'aveva fermata"))
    return passo["if"][0]["value_template"]


def _fine_congelamento() -> str:
    (passo,) = _cerca(_automazione()["actions"], lambda d: "scelta_fine_congelamento" in d)
    return passo["scelta_fine_congelamento"]


def _segna_per_l_allerta() -> str:
    (passo,) = _cerca(_rimando()["actions"], lambda d: str(d.get("alias", "")).startswith(
        "Congelamento in corso, o Δ Temp. o Lim. Δ Punto di Rugiada in corso con la VMC alla loro velocità"))
    return passo["if"][0]["value_template"]


def _inquinanti_e_allerta(hass: HomeAssistant, adesso: float, allerta: str, fine: float, memoria: int,
                          t_memoria: float, scelta: str, letta: int, evento_ip: float | None = None) -> float:
    """Inquinanti in moto (Spia Inquinanti accesa a 18,25 s), memoria Inquinanti ``memoria`` accesa a ``t_memoria``,
    allerta sopra (``SPIA_GELO`` o ``SPIA_DELTA``) finita a ``fine``; ``adesso`` = ora della ripresa in secondi dello
    scenario; ``scelta`` = «codice|secondi|fonte»; VMC letta alla velocità ``letta``."""
    t0 = round(time.time() - adesso, 2)
    _metti(hass, IP, "ON-Line", t0 + (evento_ip if evento_ip is not None else -100.0))
    _metti(hass, LETTURA, NOMI[letta], t0 + fine + 1.0)
    _metti(hass, LETTURA_I, NOMI[letta], t0 + fine + 1.0)
    _metti(hass, SPIA_BO, "off", t0 - 100.0)
    for spia in (SPIA_GELO, SPIA_DELTA):
        _metti(hass, spia, "off", t0 + (fine if spia == allerta else -100.0))
    _metti(hass, SPIA_CO2, "on", t0 + 18.25)
    _metti(hass, PARTENZA, "off", t0 - 100.0)
    for i, m in enumerate(MEMORIE_CO2):
        _metti(hass, m, "on" if i == memoria else "off", t0 + (t_memoria if i == memoria else -100.0))
    codice, secondi, fonte = scelta.split("|")
    _metti(hass, SCELTA, f"{codice}|{round(t0 + float(secondi), 2)}|{fonte}")
    hass.states.async_set("sensor.vmc_master_status_ventola_memorizzata", "Velocità 3",
                          {"ora_ultima_lettura_riuscita": t0 + fine + 1.0})
    return t0


CASI_RIPRESA = {
    # rilievo DQ1, Congelamento: tasto 0 a 23,5 s (letto a 25,0 s, dopo l'inizio a 24,0 s), memoria 3 accesa
    # all'inizio del Congelamento, fine a 54,25 s, ripresa a 62,0 s con la VMC a Velocità 0 (base: False)
    "rilievo_dq1_congelamento": (62.0, SPIA_GELO, 54.25, 3, 24.02, "00000|23.5|scheda", 0, None, True),
    # rilievo DQ1, Δ Temp.: memoria 3 degli Inquinanti a 26,0 s, tasto 0 a 27,0 s letto al comando del Δ Temp. (28,0 s),
    # fine a 66,25 s, ripresa a 74,0 s (base: False)
    "rilievo_dq1_delta": (74.0, SPIA_DELTA, 66.25, 3, 26.0, "00000|27.0|scheda", 0, None, True),
    # rilievo DQ1, Δ Temp., Velocità 0 dall'App letta al comando del Δ Temp. (base: False)
    "rilievo_dq1_delta_app": (74.0, SPIA_DELTA, 66.25, 3, 26.0, "00000|28.0|lettura", 0, None, True),
    # regola: Velocità 0 scelta durante il Congelamento, che non cambia nulla: la VMC è tornata alla Velocità 3 in uso
    "regola_zero_durante_il_congelamento": (62.0, SPIA_GELO, 54.25, 3, 24.02, "00000|30.0|scheda", 3, None, False),
    # regola: scelta fatta prima dell'avvio degli Inquinanti (la velocità in uso al loro avvio): niente
    "regola_scelta_prima_degli_inquinanti": (62.0, SPIA_GELO, 54.25, 3, 24.02, "00000|15.0|scheda", 0, None, False),
    # regola: la scelta è la memoria degli Inquinanti: niente
    "regola_scelta_uguale_alla_memoria": (62.0, SPIA_GELO, 54.25, 3, 26.0, "00003|23.5|scheda", 3, None, False),
    # regola: evento = ritorno della VMC ON-Line dopo la fine del Congelamento: come prima (solo le scelte dopo
    # l'evento)
    "regola_ritorno_on_line": (62.0, SPIA_GELO, 50.0, 3, 24.02, "00000|23.5|scheda", 0, 54.0, False),
}


@pytest.mark.parametrize("caso", list(CASI_RIPRESA))
async def test_ripresa_degli_inquinanti(hass: HomeAssistant, caso: str) -> None:
    adesso, allerta, fine, memoria, t_memoria, scelta, letta, evento_ip, atteso = CASI_RIPRESA[caso]
    _inquinanti_e_allerta(hass, adesso, allerta, fine, memoria, t_memoria, scelta, letta, evento_ip)
    reso = _rendi(hass, _ripresa_inquinanti(), {"trigger": {"id": "inquinanti_co2_voc_on", "platform": "template"}})
    assert (reso.strip() == "True") is atteso, (caso, reso)


CASI_FINE_GELO = {
    # rilievo DQ4: tasto 0 a 43,5 s eseguito e letto a 44,0 s, inizio del Congelamento a 44,02 s (stesso istante, la
    # memoria è la Velocità 3 letta dall'inizio): il tasto è la velocità in uso (base: niente)
    "rilievo_dq4_lettura_nello_stesso_istante": ({"v0": 44.0, "v3": 0.5}, "0"),
    # regola: lettura del tasto 0,12 secondi prima dell'inizio (vista prima dell'inizio): niente, come prima
    "regola_lettura_prima_dell_inizio": ({"v0": 43.9, "v3": 0.5}, ""),
    # regola: nessuna lettura fra il tasto e l'inizio (letto dopo): il tasto è la velocità in uso, come prima
    "regola_letto_dopo_l_inizio": ({"v0": 45.0, "v3": 0.5}, "0"),
}


@pytest.mark.parametrize("caso", list(CASI_FINE_GELO))
async def test_fine_del_congelamento(hass: HomeAssistant, caso: str) -> None:
    """Fine del Congelamento (``scelta_fine_congelamento``) a 74,0 s: Congelamento iniziato a 44,02 s con la memoria
    della Velocità 3, tasto 0 della finestra Telecomando a 43,5 s."""
    letture, atteso = CASI_FINE_GELO[caso]
    t0 = round(time.time() - 74.0, 2)
    _metti(hass, SPIA_GELO, "on", t0 + 44.02)
    _metti(hass, SENSORE_GELO, "No", t0 + 74.0)
    for i, m in enumerate(MEMORIE_GELO):
        _metti(hass, m, "on" if i == 3 else "off", t0 + 44.02)
    _metti(hass, SCELTA, f"00000|{round(t0 + 43.5, 2)}|scheda")
    _metti(hass, LETTURE, _letture(**{k: round(t0 + v, 2) for k, v in letture.items()}))
    reso = _rendi(hass, _fine_congelamento(), {"trigger": {"id": "Congelamento OFF", "platform": "template"}})
    assert reso.strip() == atteso, (caso, reso)


CASI_SEGNA = {
    # rilievo DQ2/DQ3: tasto 0 nello stesso decimo dell'inizio del Congelamento (24,0 s; inizio a 24,02 s), VMC ancora
    # alla velocità del comando d'avvio degli Inquinanti alla fine dell'attesa: non si segna (base: True)
    "rilievo_zero_all_inizio": (0, 24.0, False),
    # rilievo: lo stesso per la Velocità 0 scelta durante il Congelamento (base: True)
    "rilievo_zero_durante": (0, 24.5, False),
    # regola: un'altra velocità scelta durante il Congelamento si segna per l'allerta, come prima
    "regola_altra_velocita_durante": (3, 24.5, True),
    # regola: tasto 0 premuto prima dell'inizio del Congelamento (velocità in uso, punto 7 del giro 2): si segna, come
    # prima
    "regola_zero_prima_dell_inizio": (0, 23.5, True),
}


@pytest.mark.parametrize("caso", list(CASI_SEGNA))
async def test_rimando_segna_per_il_congelamento(hass: HomeAssistant, caso: str) -> None:
    """Rimando della Scelta, passo «Congelamento in corso ... -> si segna per l'allerta» con il Congelamento iniziato a
    24,02 s e la memoria della velocità scelta spenta."""
    indice, ts, atteso = CASI_SEGNA[caso]
    t0 = round(time.time() - 30.0, 1)   # ora del tasto al decimo, come il Registro
    _metti(hass, SPIA_GELO, "on", t0 + 24.02)
    for i, m in enumerate(MEMORIE_GELO):
        _metti(hass, m, "on" if i == 1 else "off", t0 + 24.02)
    memoria = f"input_boolean.vmc_master_spia_velocita_{CHIAVI[indice]}_congelamento"
    reso = _rendi(hass, _segna_per_l_allerta(), {"allerta": "congelamento", "memoria": memoria, "indice": indice,
                                                  "ts_scelta": round(t0 + ts, 2), "codice": f"0000{indice}"})
    assert (reso.strip() == "True") is atteso, (caso, reso)


def test_rilievo_testi() -> None:
    """Le frasi nuove dei passi e della descrizione del Rimando della Scelta, con le celle del Foglio; nessun entity_id
    nelle frasi nuove."""
    azioni = _automazione()["actions"]
    passi = " ".join(str(d.get("alias", "")) for d in _cerca(azioni, lambda d: "alias" in d))
    assert ("alla fine del Congelamento o del Δ Temp. per una velocità scelta con gli Inquinanti in corso prima "
            "dell'inizio dell'allerta (anche nella sua attesa) e non ancora memorizzata dagli Inquinanti") in passi
    assert "con la Velocità 0 gli Inquinanti riavviano la VMC a Velocità 1 e a fine Inquinanti torna la Velocità 0" in passi
    assert "una lettura nello stesso istante dell'inizio non conta, l'inizio non l'ha vista" in passi
    rimando = _rimando()
    assert ("La Velocità 0 scelta durante il Congelamento, anche nello stesso decimo di secondo in cui inizia, non si "
            "segna per l'allerta e non si rimanda a fine allerta: non cambia nulla") in rimando["description"]
    passi_r = " ".join(str(d.get("alias", "")) for d in _cerca(rimando["actions"], lambda d: "alias" in d))
    assert ("(non la Velocità 0 scelta durante il Congelamento, anche nello stesso decimo del suo inizio: non cambia "
            "nulla)") in passi_r
    for testo in (passi, rimando["description"], passi_r):
        assert "vmc_master_clona_" not in testo


def test_rilievo_prova_della_lettura_nello_stesso_istante() -> None:
    """La prova della lettura prima dell'inizio del Congelamento esclude la lettura dello stesso istante (meno di 0,05
    secondi prima) in tutti e tre i punti (fine del Congelamento, due copie QC1 del Rimando) e nessuna copia vecchia.
    Quattro scelte Q8 (Q8B-4): la lettura conta dal decimo dopo il tasto (non più dall'ora del tasto, ``ora <= x``) e non
    conta quella arrivata meno del tempo della VMC dopo il tasto (prove in
    ``test_q8b_tasto_prima_del_congelamento_letto``): il pezzo dello stesso istante dell'inizio resta nei tre punti."""
    nuova = "x | float(0) < t_inizio and t_inizio - x | float(0) >= 0.05"
    vecchia = "{%- if ora <= x | float(0) < t_inizio -%}"
    testi = str(_automazione()["actions"]) + str(_rimando()["actions"])
    assert testi.count(nuova) == 3
    assert vecchia not in testi
    assert "ora <= x | float(0) < t_inizio" not in testi
