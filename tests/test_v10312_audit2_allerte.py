"""10.3.12, correzioni della seconda tornata dell'audit (audit della 10.3.12, area A1: allerte, cicli di conferma,
Rimando della Scelta).

1. A1-N1 (nato nella 10.3.12 dalla correzione di A1-R2): ogni ciclo di conferma si fermava anche con una scelta
   dell'utente registrata dopo il comando (finestra Telecomando compresa), qualunque velocità. Nei cicli che mandano la
   velocità imposta da un'allerta, se l'utente sceglieva la velocità che la VMC aveva prima del comando mentre il comando
   dell'allerta era in viaggio, la VMC eseguiva il comando dell'allerta e subito dopo quello dell'utente, Home Assistant
   non leggeva mai la velocità dell'allerta, il ciclo si fermava e nessun trigger dell'allerta ripartiva (la lettura non
   cambiava): la VMC restava alla velocità scelta per tutta l'allerta. Foglio Logiche C6 («SE DURANTE L'ALLERTA SI
   SCEGLIE UN'ALTRA VELOCITA', LA VMC VIENE RIPORTATA SUBITO A VELOCITA' 0»), D6 («INTANTO LA VMC TORNA A VELOCITA'
   1»), F6 («LA VMC VIENE RIPORTATA A VELOCITA' 0»), A27 («FANNO ECCEZIONE CONGELAMENTO E Δ TEMP., CHE IMPONGONO
   COMUNQUE LA LORO VELOCITA'»). Adesso, nei 24 cicli che memorizzano la velocità X e mandano la velocità
   dell'allerta (Congelamento 8, Velocità 0; Δ Temp. 8, Velocità 1; Lim. Δ PdR 8, Velocità 0), l'uscita «scelta
   registrata dopo il comando» del controllo di fine giro e del controllo dopo il ciclo vale salvo la scelta della
   velocità X, che l'allerta ha appena memorizzato (è la velocità di prima del comando: sceglierla non cambia la
   memoria e la VMC va riportata alla velocità dell'allerta). Con la scelta di un'altra velocità il ciclo si ferma
   ancora (come voleva A1-R2: niente comando ripetuto che cancella la scelta in viaggio verso la VMC): la lettura
   cambia e il trigger di memoria di quella velocità la memorizza e riporta la VMC alla velocità dell'allerta (C6
   subito, D6 dopo 4 s, F6 dopo 16 s), così l'allerta impone comunque la sua velocità (A27). Esclusi i 2 cicli «PdR
   Vel. 0 con Spia FreeHeating/FreeCooling On» (la VMC è già a Velocità 0, non memorizzano una velocità). Tutti gli
   altri 185 cicli dell'automazione (e i 360 degli script delle Fasce) restano come la correzione A1-R2.
   La proposta dell'audit (nei 16 cicli di Congelamento e Δ Temp. nessuna uscita della scelta) è stata provata e
   scartata: il ciclo ripeteva il comando dell'allerta anche dopo la scelta di un'altra velocità e con una VMC lenta
   il comando ripetuto arrivava dopo quello dell'utente e cancellava la scelta prima che l'allerta la memorizzasse (16
   dei 1.700 scenari passati dell'audit falliti, per esempio RFA|192: Velocità 6 persa a fine Δ Temp.).

Ogni prova qui sotto non passa sulla 10.3.12 di partenza (544baef) e passa con la correzione, tranne quelle con
«controllo» nel nome, che passano su tutte e due. Le prove «ciclo_vero» fanno girare i passi veri dell'automazione del
package in Home Assistant con l'orologio finto; il codice tradotto della modalità nativa (generato_fase4) dà gli stessi
risultati sugli stessi testi (resi a confronto qui e controllati da tests/nativa/motore/test_traduzione_fase4.py).
"""

from __future__ import annotations

import asyncio
import re
from datetime import timedelta
from functools import lru_cache
from pathlib import Path
from typing import Any

import pytest
from homeassistant.core import Context, HomeAssistant, ServiceCall
from homeassistant.helpers import config_validation as cv
from homeassistant.helpers.script import Script
from homeassistant.helpers.template import Template, result_as_boolean
from homeassistant.util import dt as dt_util
from homeassistant.util import yaml as hay
from pytest_homeassistant_custom_component.common import async_fire_time_changed
from tests.test_v10314_ripetizione_cadenza import registra_comando

PKG = Path(__file__).resolve().parents[1] / "custom_components" / "vmc_master" / "package"
LETTA = "sensor.vmc_master_status_ventola_lettura_codice_interpretato"
GREZZA = "sensor.vmc_master_status_ventola"
SCELTA = "input_text.vmc_master_ultima_scelta_utente"
# uscita «scelta dell'utente registrata dopo il comando» della correzione A1-R2
SCELTA_DOPO = (f"(states('{SCELTA}').split('|') + ['', '0'])[1] | float(0) > ora_prima_del_comando | float(0)")
NOMI = {"0": "Velocità 0", "1": "Velocità 1", "2": "Velocità 2", "3": "Velocità 3", "4": "Velocità 4",
        "iperventilazione": "Iperventilazione", "notturna": "Notturna", "freecooling": "Free Cooling"}
CODICI = {"0": "00000", "1": "00001", "2": "00002", "3": "00003", "4": "00004", "iperventilazione": "00005",
          "notturna": "00006", "freecooling": "00007"}
COMANDI = ["velocita_0", "velocita_1", "velocita_2", "velocita_3", "velocita_4", "iperventilazione", "notturna",
           "freecooling"]


# 10.3.15 giro 7 (g7-d, D-G2, Foglio D6 e A29): uscita in più del solo ciclo dell'avvio del Δ Temp. dalla Velocità 0
# (memoria Velocità 0): con la Free Cool./Heat. sospesa anche la Velocità 0 scelta dopo il comando o nello stesso decimo
# di secondo ferma il ciclo (prima il ciclo rimandava la Velocità 1 sopra lo 0 scelto)
FREE_SOSPESA = ("(is_state('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling', "
                "'on') or is_state('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_"
                "freeheating', 'on'))")
ZERO_FREE_SOSPESA = (f"(states('{SCELTA}').split('|')[0] == '00000' and ({SCELTA_DOPO} or ((states('{SCELTA}').split('|') "
                     f"+ ['', '0'])[1] | float(0) - ora_prima_del_comando | float(0)) | round(1) == 0) and {FREE_SOSPESA})")


def _scelta_salvo(codice: str) -> str:
    """Uscita della scelta nei cicli delle allerte: scelta registrata dopo il comando, salvo la velocità memorizzata."""
    return f"({SCELTA_DOPO} and states('{SCELTA}').split('|')[0] != '{codice}')"


def _scelta_salvo_allerta(codice: str, allerta: str) -> str:
    """10.3.15 giro 12 (g12-c): salvo la velocità memorizzata e la velocità dell'allerta (Velocità 0 del Congelamento e
    del Lim. Δ PdR, Velocità 1 del Δ Temp.), che non cambia nulla [Foglio Logiche C6, D6, F6]."""
    return f"({SCELTA_DOPO} and states('{SCELTA}').split('|')[0] not in ['{codice}', '{allerta}'])"


def _memorizzata(c: dict[str, Any]) -> str | None:
    """La velocità X che il ciclo dell'allerta ha memorizzato: dal ramo (Congelamento, Δ Temp.) o dalla spia accesa dal
    ciclo (Lim. Δ PdR); None per i 2 cicli del Lim. Δ PdR con la VMC già a Velocità 0."""
    if c["famiglia"] == "pdr":
        return c["memoria_pdr"]
    m = re.search(r"spia_velocita_(.+?)_(?:congelamento|delta_temp)\b", " | ".join(c["ids"]))
    return m.group(1).replace("Free Cooling", "freecooling") if m else None


@lru_cache
def _automazione() -> dict[str, Any]:
    return hay.load_yaml(str(PKG / "vmc_master_automazione.txt"))


def _id_dei_trigger(nodo: Any) -> set[str]:
    out: set[str] = set()
    if isinstance(nodo, dict):
        if nodo.get("condition") == "trigger" and nodo.get("id") is not None:
            out |= set([nodo["id"]] if isinstance(nodo["id"], str) else nodo["id"])
        for k, v in nodo.items():
            out |= _id_dei_trigger(v)
    elif isinstance(nodo, list):
        for v in nodo:
            out |= _id_dei_trigger(v)
    elif isinstance(nodo, str):
        out |= set(re.findall(r"trigger\.id == '([^']+)'", nodo))
    return out


def _famiglia(ids: tuple[str, ...]) -> str:
    testo = " | ".join(ids)
    if "ongelamento" in testo and "Congelamento OFF" not in testo:
        return "congelamento"
    if "delta_temp_ON" in testo:
        return "delta"
    if "PdR" in testo and "Inquinanti" not in testo and "No PdR" not in testo:
        return "pdr"
    return ""


def _testo(nodo: Any) -> str:
    if isinstance(nodo, dict):
        return "\n".join(_testo(v) for v in nodo.values())
    if isinstance(nodo, list):
        return "\n".join(_testo(v) for v in nodo)
    return str(nodo)


COMANDO = re.compile(r"^shell_command\.vmc_master_(velocita_[0-4]|notturna|freecooling|iperventilazione|\{\{.*\}\})$")


def _comandi_diretti(sequenza: Any) -> bool:
    """La sequenza manda un comando di velocità alla VMC senza scendere nei repeat annidati (come
    test_v10312_conferma e test_controlli_cicli)."""
    if isinstance(sequenza, dict):
        a = sequenza.get("action")
        if isinstance(a, str) and COMANDO.match(a.strip()):
            return True
        return any(_comandi_diretti(v) for k, v in sequenza.items() if k != "repeat")
    if isinstance(sequenza, list):
        return any(_comandi_diretti(v) for v in sequenza)
    return False


def _cicli() -> list[dict[str, Any]]:
    """I 211 cicli di conferma dell'Automazione VMC Master (repeat che mandano direttamente un comando di velocità),
    ognuno con gli id dei trigger del ramo più interno che lo contiene, la famiglia dell'allerta, i comandi, la memoria
    accesa dal ciclo del Lim. Δ PdR, i testi del controllo di fine giro e del controllo dopo il ciclo (Comando non
    eseguito, se c'è) e i passi (memoria della velocità e dell'ora prima del comando, ciclo)."""
    out: list[dict[str, Any]] = []

    def visita(nodo: Any, ids: tuple[str, ...]) -> None:
        if isinstance(nodo, dict):
            if isinstance(nodo.get("choose"), list):
                for ramo in nodo["choose"]:
                    nuovi = tuple(sorted(_id_dei_trigger(ramo.get("conditions", []))))
                    visita(ramo.get("sequence", []), nuovi or ids)
                visita(nodo.get("default", []), ids)
                return
            for k, v in nodo.items():
                if k != "conditions":
                    visita(v, ids)
        elif isinstance(nodo, list):
            for i, passo in enumerate(nodo):
                ciclo = passo.get("repeat") if isinstance(passo, dict) else None
                if isinstance(ciclo, dict) and _comandi_diretti(ciclo.get("sequence")):
                    memorie = [p for p in nodo[:i]
                               if isinstance(p, dict) and "ora_prima_del_comando" in (p.get("variables") or {})]
                    dopo = nodo[i + 1] if i + 1 < len(nodo) and isinstance(nodo[i + 1], dict) else {}
                    dopo_testo = dopo["if"][0].get("value_template", "") if dopo.get("if") else ""
                    sequenza = _testo(ciclo["sequence"])
                    acc = re.findall(r"input_boolean\.vmc_master_spia_velocita_([a-z0-9]+)_un_solo_avvio\b", sequenza)
                    out.append({
                        "ids": ids, "famiglia": _famiglia(ids), "memoria": memorie[-1] if memorie else None,
                        "ciclo": passo, "comandi": re.findall(r"shell_command\.vmc_master_(\w+)", sequenza),
                        "memoria_pdr": acc[0] if acc else None,
                        "fine": ciclo["until"][0]["value_template"],
                        "dopo": dopo_testo if "vel_prima_del_comando" in dopo_testo else None,
                    })
                visita(passo, ids)

    visita(_automazione()["actions"], ())
    return out


IMPOSTA = {"congelamento": "velocita_0", "delta": "velocita_1", "pdr": "velocita_0"}


def _delle_allerte() -> list[dict[str, Any]]:
    """I 26 cicli che mandano la velocità imposta da Congelamento, Δ Temp. o Lim. Δ PdR."""
    return [c for c in _cicli() if c["famiglia"] and c["comandi"]
            and all(x == IMPOSTA[c["famiglia"]] for x in c["comandi"])]


# ------------------------------------------------------------------------------------------------ 1. A1-N1
def test_n1_forma_dei_cicli_delle_allerte() -> None:
    """Classe intera: 26 cicli che impongono la velocità di un'allerta (Congelamento 8, Δ Temp. 8, Lim. Δ PdR 10).
    Nei 24 che memorizzano una velocità l'uscita «scelta registrata» del controllo di fine giro e del controllo dopo il
    ciclo vale salvo la velocità memorizzata dal ciclo; i 2 cicli del Lim. Δ PdR con la VMC già a Velocità 0 restano
    come prima. 10.3.15 giro 7 (D-G2): il ciclo dell'avvio del Δ Temp. dalla Velocità 0 ha in più l'uscita della
    Velocità 0 scelta con la Free Cool./Heat. sospesa (dopo il comando o nello stesso decimo di secondo)."""
    allerte = _delle_allerte()
    conti: dict[str, int] = {}
    for c in allerte:
        conti[c["famiglia"]] = conti.get(c["famiglia"], 0) + 1
        testi = [c["fine"], c["dopo"]]
        assert c["dopo"] is not None and c["memoria"] is not None, c["ids"]
        # 10.3.15 giro 7 (D-G2): solo il ciclo dell'avvio del Δ Temp. dalla Velocità 0 ha l'uscita della Velocità 0
        # scelta con la Free sospesa (una volta nel controllo di fine giro e una nel controllo dopo il ciclo), che
        # contiene una seconda volta la scelta registrata dopo il comando
        zero_free = int(c["ids"] == ("delta_temp_ON", "spia_velocita_0_delta_temp") and _memorizzata(c) == "0")
        assert all(t.count(ZERO_FREE_SOSPESA) == zero_free for t in testi), c["ids"]
        if _memorizzata(c) is not None:
            # 10.3.15 giro 12 (g12-c): salvo anche la velocità dell'allerta
            allerta = "00001" if c["famiglia"] == "delta" else "00000"
            # quattro scelte Q7 (FZ-C): nel ciclo della Velocità 0 del Congelamento salvo anche la velocità letta
            # dell'arrivo di un tasto mandato prima del tasto 0 («arrivo_tasto_prima_dello_zero or '00000'»)
            if c["ids"] == ("Congelamento ON", "spia_velocita_0_congelamento"):
                allerta = "arrivo_tasto_prima_dello_zero or '00000'"
            salvo = (_scelta_salvo_allerta(CODICI[_memorizzata(c)], allerta) if "arrivo" not in allerta else
                     _scelta_salvo_allerta(CODICI[_memorizzata(c)], "X").replace("'X'", allerta))
            assert all(t.count(salvo) == 1 for t in testi), c["ids"]
            assert all(t.count(SCELTA_DOPO) == 1 + zero_free for t in testi), c["ids"]
        else:
            assert c["ids"][0].startswith("PdR Vel. 0 con Spia Free"), c["ids"]
            # 10.3.15 giro 13 (g13-c): salvo la Velocità 0, la velocità dell'allerta [Foglio Logiche F6]
            assert all(f" or {_scelta_salvo('00000')} or " in t for t in testi), c["ids"]
    assert conti == {"congelamento": 8, "delta": 8, "pdr": 10}
    assert sum(c["fine"].count(ZERO_FREE_SOSPESA) for c in allerte) == 1
    assert {f: sorted(_memorizzata(c) or "" for c in allerte if c["famiglia"] == f) for f in conti} == {
        "congelamento": ["0", "1", "2", "3", "4", "freecooling", "iperventilazione", "notturna"],
        "delta": ["0", "1", "2", "3", "4", "freecooling", "iperventilazione", "notturna"],
        "pdr": ["", "", "1", "1", "2", "3", "4", "freecooling", "iperventilazione", "notturna"]}


def test_n1_controllo_gli_altri_cicli_come_a1r2() -> None:
    """Gli altri 185 cicli dell'automazione (ripristini di fine allerta, Inquinanti, Umidità, Free, Black-Out...) restano
    come la correzione A1-R2: la scelta registrata dopo il comando li ferma, qualunque velocità. 10.3.13 (audit B1-N1):
    tranne i 21 cicli del riavvio degli Inquinanti e del ritorno dell'Umidità alla velocità di avvio (Foglio Logiche
    A27, eccezioni): la scelta li ferma salvo la Velocità 0 (prova in tests/test_v10313_allerte.py). 10.3.13 (audit
    B1-X4): +1, il ciclo della velocità tenuta alla fine delle allerte con un'attesa (la scelta lo ferma). 10.3.14 (R2):
    nei 27 cicli di avvio da Velocità 0 degli Inquinanti (10) e dell'Umidità (17) la scelta li ferma anche con la
    Velocità 0 registrata nello stesso decimo di secondo del comando (prova in tests/test_v10312_conferma.py)."""
    from tests.test_v10312_conferma import SCELTA_ZERO

    altri = [c for c in _cicli() if c not in _delle_allerte()]
    # 10.3.15 giro 10 (QF4 = A, D-F6): +8, il ciclo della velocità di fine allerta (comando con l'uscita SCELTA nell'until) negli 8 rami del ripristino dopo il Black-Out
    assert len(altri) + len(_delle_allerte()) == 220
    salvo_0 = [c for c in altri if _scelta_salvo("00000") in c["fine"]]
    assert len(salvo_0) == 21
    zero = [c for c in altri if f" or {SCELTA_ZERO}" in c["fine"]]
    assert len(zero) == 27 and not [c for c in zero if c in salvo_0]
    assert all(f" or {SCELTA_DOPO}" in c["fine"] and f"(states('{SCELTA}').split('|')[0]" not in c["fine"]
               for c in altri if c not in salvo_0 and c not in zero)


def _stati_del_ciclo(hass: HomeAssistant, vel_prima: str) -> None:
    for e in {e for c in _delle_allerte() for t in (c["fine"], c["dopo"])
              for e in re.findall(r"input_boolean\.vmc_master_\w+|binary_sensor\.vmc_master_\w+", t)}:
        hass.states.async_set(e, "off")
    hass.states.async_set("input_number.vmc_master_attesa_blackout_rilevazione", "32")
    hass.states.async_set(LETTA, vel_prima)
    hass.states.async_set(GREZZA, "unavailable")   # velocità dell'allerta mai letta dopo il comando


def _ferma(hass: HomeAssistant, c: dict[str, Any], quale: str, variabili: dict[str, Any]) -> bool:
    """Il ciclo si ferma (controllo di fine giro vero; il controllo dopo il ciclo, che è il «not», falso). Lo stesso
    testo reso dal codice tradotto della modalità nativa deve dare lo stesso risultato."""
    testo = c[quale]
    reso = result_as_boolean(Template(testo, hass).async_render(variabili))
    nativo = _nativo(hass, testo, variabili)
    if nativo is not None:
        assert nativo is reso, (c["ids"], quale)
    return reso if quale == "fine" else not reso


def _nativo(hass: HomeAssistant, testo: str, variabili: dict[str, Any]) -> bool | None:
    """Il modello del motore nativo (generato_fase4) con lo stesso testo, reso con i nomi della modalità nativa."""
    from custom_components.vmc_master.nativa.motore.contesto import Contesto
    from custom_components.vmc_master.nativa.motore.generato_fase4 import modelli as M4
    from tests.nativa.motore.traduci_fase4 import mappa_fase4

    funzioni = [f for n, f in vars(M4).items() if n[:1] == "m" and n[1:].isdigit()
                and (getattr(f, "sorgente", None) or "").strip() == testo.strip()]
    if not funzioni:
        return None
    mappa = mappa_fase4().entita
    entita = set(re.findall(r"\b(?:input_boolean|input_number|input_text|binary_sensor|sensor)\.vmc_master_\w+", testo))
    for e in entita:
        stato = hass.states.get(e)
        if stato is not None and mappa.get(e, e) != e:
            hass.states.async_set(mappa[e], stato.state)
    return result_as_boolean(Contesto(hass).testo(funzioni[0], variabili))


async def test_n1_scelta_della_velocita_di_prima_non_ferma_il_ciclo_dell_allerta(hass: HomeAssistant) -> None:
    """I 26 cicli, controllo di fine giro e controllo dopo il ciclo, resi da Home Assistant e dal motore nativo: VMC di
    nuovo alla velocità di prima del comando (la velocità dell'allerta non è mai stata letta) e scelta di quella velocità
    registrata dopo il comando (finestra Telecomando).
    - con la velocità memorizzata dal ciclo non si ferma (rimanda il comando dell'allerta: la VMC torna alla velocità
      dell'allerta);
    - con un'altra velocità si ferma (la gestisce il trigger di memoria della nuova velocità);
    - i 2 cicli del Lim. Δ PdR con la VMC già a Velocità 0: si fermano come gli altri cicli (A1-R2).
    Sulla 10.3.12 di partenza tutti i 26 si fermavano."""
    ora = 1_800_000_000.0
    sbagliati = []
    for c in _delle_allerte():
        chiave = _memorizzata(c) or "3"
        prima, codice = NOMI[chiave], CODICI[chiave]
        altro = "00002" if codice != "00002" else "00004"
        _stati_del_ciclo(hass, prima)
        variabili = {"vel_prima_del_comando": prima, "ora_prima_del_comando": ora}
        for quale in ("fine", "dopo"):
            hass.states.async_set(SCELTA, f"{codice}|{ora + 0.3}|scheda")
            stessa = _ferma(hass, c, quale, variabili)
            hass.states.async_set(SCELTA, f"{altro}|{ora + 0.3}|scheda")
            diversa = _ferma(hass, c, quale, variabili)
            atteso = (False, True) if _memorizzata(c) else (True, True)
            if (stessa, diversa) != atteso:
                sbagliati.append((c["ids"], quale, (stessa, diversa), atteso))
    assert sbagliati == [], sbagliati[:5]


async def test_n1_controllo_gli_altri_cicli_si_fermano_con_la_scelta(hass: HomeAssistant) -> None:
    """Controllo (A1-R2 resta): negli altri 185 cicli dell'automazione la scelta della velocità di prima registrata dopo
    il comando ferma il ciclo (fine giro e controllo dopo il ciclo), una scelta di prima del comando no."""
    ora = 1_800_000_000.0
    _stati_del_ciclo(hass, "Velocità 2")
    variabili = {"vel_prima_del_comando": "Velocità 2", "ora_prima_del_comando": ora,
                 "velocita_finale": "Velocità 3", "velocita_del_comando": "Velocità 3"}
    altri = [c for c in _cicli() if c not in _delle_allerte()]
    for e in {e for c in altri for t in (c["fine"], c["dopo"] or "")
              for e in re.findall(r"input_boolean\.vmc_master_\w+|binary_sensor\.vmc_master_\w+", t)}:
        hass.states.async_set(e, "off")
    sbagliati = []
    for c in altri:
        for quale in ("fine", "dopo") if c["dopo"] else ("fine",):
            hass.states.async_set(SCELTA, f"00002|{ora + 0.3}|scheda")
            if not _ferma(hass, c, quale, variabili):
                sbagliati.append((c["ids"], quale, "scelta dopo il comando"))
            hass.states.async_set(SCELTA, f"00002|{ora}|lettura")
            if _ferma(hass, c, quale, variabili):
                sbagliati.append((c["ids"], quale, "scelta di prima del comando"))
    assert sbagliati == [], sbagliati[:5]


async def _avanza(hass: HomeAssistant, freezer, secondi: float, passo: float = 0.1) -> None:
    """Avanza l'orologio finto a passi piccoli; dopo ogni passo lascia girare il ciclo degli eventi."""
    for _ in range(round(secondi / passo)):
        freezer.tick(timedelta(seconds=passo))
        async_fire_time_changed(hass)
        for _ in range(50):
            await asyncio.sleep(0)


async def _ciclo_vero(hass: HomeAssistant, freezer, c: dict[str, Any], prima: str, scelta: str,
                      secondi: float = 9.5) -> list[str]:
    """Memoria dell'ora e ciclo veri del ramo, VMC finta che esegue il comando dell'allerta e, 0,3 s dopo, quello
    dell'utente (la lettura resta la velocità di prima: Home Assistant non vede mai la velocità dell'allerta); la scelta
    dalla finestra Telecomando è registrata 0,3 s dopo il primo comando. Restituisce i comandi mandati alla VMC."""
    chiamati: list[str] = []

    async def comando(chiamata: ServiceCall) -> None:
        chiamati.append(chiamata.service.removeprefix("vmc_master_"))

    async def niente(chiamata: ServiceCall) -> None:
        return None

    async def accendi(chiamata: ServiceCall) -> None:
        for e in cv.ensure_list(chiamata.data.get("entity_id", [])):
            hass.states.async_set(e, "on")

    async def spegni(chiamata: ServiceCall) -> None:
        for e in cv.ensure_list(chiamata.data.get("entity_id", [])):
            hass.states.async_set(e, "off")

    for nome in COMANDI:
        registra_comando(hass, f"vmc_master_{nome}", comando)  # 10.3.14 (C2-N5): risponde come lo shell_command
    hass.services.async_register("homeassistant", "update_entity", niente)
    hass.services.async_register("input_boolean", "turn_on", accendi)
    hass.services.async_register("input_boolean", "turn_off", spegni)
    hass.services.async_register("input_text", "set_value", niente)
    _stati_del_ciclo(hass, prima)
    hass.states.async_set(GREZZA, "VMGO," + CODICI[next(k for k, v in NOMI.items() if v == prima)] + ",00000")
    hass.states.async_set(SCELTA, "")
    script = Script(hass, cv.SCRIPT_SCHEMA([c["memoria"], c["ciclo"]]), "Prova A1-N1", "test_v10312_audit2_allerte")
    corsa = hass.async_create_task(script.async_run(context=Context()))
    await _avanza(hass, freezer, 0.3)
    hass.states.async_set(SCELTA, f"{scelta}|{round(dt_util.utcnow().timestamp(), 1)}|scheda")
    await _avanza(hass, freezer, secondi - 0.3)
    await script.async_stop()
    await asyncio.gather(corsa, return_exceptions=True)
    return chiamati


def _ciclo(famiglia: str, ramo: str) -> dict[str, Any]:
    (trovato,) = [c for c in _delle_allerte() if c["famiglia"] == famiglia and ramo in c["ids"]
                  and _memorizzata(c) == "3"]
    return trovato


RAMI_3 = [("congelamento", "spia_velocita_3_congelamento"), ("delta", "spia_velocita_3_delta_temp"),
          ("pdr", "PdR Vel. 3-> Imposta Velocità 0")]


@pytest.mark.parametrize(("famiglia", "ramo"), RAMI_3)
async def test_n1_ciclo_vero_rimanda_il_comando_dell_allerta(hass: HomeAssistant, freezer, famiglia: str,
                                                            ramo: str) -> None:
    """Il ciclo vero del ramo della Velocità 3 (VMC a Velocità 3 prima del comando, Velocità 3 scelta dalla finestra
    Telecomando 0,3 s dopo il comando): il comando dell'allerta viene ripetuto (ogni 4 s), così la VMC torna
    alla velocità dell'allerta. Sulla 10.3.12 di partenza il ciclo si fermava dopo il primo comando e la VMC restava a
    Velocità 3 per tutta l'allerta."""
    chiamati = await _ciclo_vero(hass, freezer, _ciclo(famiglia, ramo), "Velocità 3", "00003")
    assert len(chiamati) >= 2 and set(chiamati) == {IMPOSTA[famiglia]}, chiamati


@pytest.mark.parametrize(("famiglia", "ramo"), RAMI_3)
async def test_n1_ciclo_vero_un_altra_velocita_ferma_il_ciclo_controllo(hass: HomeAssistant, freezer, famiglia: str,
                                                                       ramo: str) -> None:
    """Controllo (A1-R2 resta, C6, D6, F6): la scelta di un'altra velocità ferma la ripetizione, così il comando
    ripetuto non la cancella (poi il trigger di memoria di quella velocità la memorizza e riporta la VMC alla velocità
    dell'allerta)."""
    chiamati = await _ciclo_vero(hass, freezer, _ciclo(famiglia, ramo), "Velocità 3", "00002")
    assert chiamati == [IMPOSTA[famiglia]]


def _ripristino_delta() -> dict[str, Any]:
    (trovato,) = [c for c in _cicli() if c["ids"] == ("delta_temp_OFF",) and c["comandi"] == ["velocita_3"]]
    return trovato


async def test_n1_ciclo_vero_ripristino_fermato_dalla_scelta_controllo(hass: HomeAssistant, freezer) -> None:
    """Controllo (A1-R2 resta fuori dalle allerte che impongono la velocità): il ripristino della Velocità 3 a fine Δ
    Temp. con la Velocità 1 (quella di prima del comando) scelta dalla finestra Telecomando subito dopo il comando: il
    ciclo si ferma dopo il primo comando e la scelta resta."""
    chiamati = await _ciclo_vero(hass, freezer, _ripristino_delta(), "Velocità 1", "00001")
    assert chiamati == ["velocita_3"]


# ------------------------------------------------------------------------------------------------ 2. A1-N7
# Rimando della Scelta: il Congelamento (o il Δ Temp.) che inizia mentre il Rimando aspetta la memoria dell'allerta
# segnata, o nello stesso istante in cui decide, e la ripetizione degli invii quando un'allerta che impone la velocità
# si attiva. Automazione vera del package in Home Assistant con l'orologio finto (stessi aiuti delle prove di A1-R1).
from tests import test_v10312_rimando as R  # noqa: E402


async def _prepara(hass: HomeAssistant, allerta: str | None, esegue: bool = True) -> list[str]:
    """Come ``_prepara_rimando`` delle prove di A1-R1; con ``esegue`` falso la VMC finta non esegue i comandi (la
    lettura resta), così il Rimando ripete gli invii."""
    chiamati = await R._prepara_rimando(hass, allerta)
    if not esegue:
        async def comando(chiamata: ServiceCall) -> None:
            chiamati.append(chiamata.service)

        for servizio in R.SERVIZI:
            registra_comando(hass, servizio, comando)  # 10.3.14 (C2-N5): risponde come lo shell_command
    return chiamati


def _congelamento_inizia(hass: HomeAssistant, pdr_finito: bool = False) -> None:
    """La temperatura esterna scende sotto -18 °C: il Congelamento inizia e il Δ Temp. finisce (la VMC resta alla
    velocità di prima finché il comando 0 non arriva)."""
    for e in (R.TE, R.TE_SENZA_OFFSET):
        R._imposta(hass, e, "-20.0")
    R._imposta(hass, R.DELTA, "No")
    R._imposta(hass, R.SPIA_DELTA, "off")
    if pdr_finito:
        R._imposta(hass, R.CONFRONTO_PDR, "Se ne consiglia l'impiego")


async def test_n7_modo_a_congelamento_nello_stesso_istante(hass: HomeAssistant, freezer) -> None:
    """Modo a (RMA|1961): Δ Temp. in corso, scelta cancellata dal comando 1 in viaggio; la temperatura scende sotto
    -18 °C prima che il Rimando decida, con la VMC ancora a Velocità 1. La scelta si segna per il Congelamento e non
    si manda alla VMC. Sulla 10.3.12 di partenza il calcolo dell'allerta dava '' (VMC non a Velocità 0) e il Rimando
    mandava la Velocità 3 con il Congelamento in corso."""
    chiamati = await _prepara(hass, "delta")
    await hass.services.async_call("input_text", "set_value",
                                   {"entity_id": R.COMANDI, "value": R._comandi(v1=R._ora() - 3)}, blocking=True)
    scelta = f"00003|{R._ora()}|scheda"
    await hass.services.async_call("input_text", "set_value", {"entity_id": SCELTA, "value": scelta}, blocking=True)
    await R._avanza(hass, freezer, 2)
    _congelamento_inizia(hass)
    await R._avanza(hass, freezer, 5)
    assert hass.states.get(SCELTA).state == f"{scelta}|congelamento"
    assert chiamati == []


@pytest.mark.parametrize("allerta", ["delta", "pdr"])
async def test_n7_modo_b_congelamento_durante_l_attesa_della_memoria(hass: HomeAssistant, freezer,
                                                                      allerta: str) -> None:
    """Modo b (RMA|37, 38, 450; copie gemelle G1, G2): scelta segnata per il Δ Temp. o per il Lim. Δ PdR, il
    Congelamento inizia prima della loro memoria (e l'allerta segnata finisce). La scelta si segna per il Congelamento,
    che la memorizza; niente alla VMC. Sulla 10.3.12 di partenza l'attesa finiva («memorizzata») e la condizione
    finale mandava la Velocità 3 con il Congelamento in corso."""
    chiamati = await _prepara(hass, allerta)
    scelta = await R._scelta_cancellata(hass, freezer, allerta)
    assert hass.states.get(SCELTA).state == f"{scelta}|{allerta}"
    _congelamento_inizia(hass, pdr_finito=True)
    await R._avanza(hass, freezer, 2)
    assert hass.states.get(SCELTA).state == f"{scelta}|congelamento"
    assert chiamati == []
    hass.states.async_set(R.MEMORIE["congelamento"].format("3"), "on")   # il Congelamento l'ha memorizzata
    await R._avanza(hass, freezer, 2)
    assert hass.states.get(SCELTA).state == f"{scelta}|memorizzata"
    await R._avanza(hass, freezer, 30)
    assert chiamati == []


async def test_n7_modo_b_delta_dopo_il_pdr(hass: HomeAssistant, freezer) -> None:
    """Copia gemella G3 nello stesso istante: scelta segnata per il Lim. Δ PdR, il Δ Temp. inizia e il Lim. Δ PdR
    finisce prima della sua memoria. La scelta si segna per il Δ Temp. (D6: la memorizza dopo 4 s); niente alla VMC.
    Sulla 10.3.12 di partenza il Rimando la mandava con il Δ Temp. in corso."""
    chiamati = await _prepara(hass, "pdr")
    scelta = await R._scelta_cancellata(hass, freezer, "pdr")
    for e in (R.TE, R.TE_SENZA_OFFSET):
        R._imposta(hass, e, "-13.0")
    R._imposta(hass, R.DELTA, "Si")
    R._imposta(hass, R.SPIA_DELTA, "on")
    R._imposta(hass, R.CONFRONTO_PDR, "Se ne consiglia l'impiego")
    await R._avanza(hass, freezer, 2)
    assert hass.states.get(SCELTA).state == f"{scelta}|delta"
    hass.states.async_set(R.MEMORIE["delta"].format("3"), "on")
    await R._avanza(hass, freezer, 32)
    assert hass.states.get(SCELTA).state == f"{scelta}|memorizzata"
    assert chiamati == []


@pytest.mark.parametrize("spia", [False, True])
async def test_n7_ripetizione_fermata_dal_delta_che_si_attiva(hass: HomeAssistant, freezer, spia: bool) -> None:
    """G3: il Lim. Δ PdR finisce prima della memoria (la temperatura esterna sale e il sensore del Δ Temp. passa a
    'Si') e il Rimando manda la Velocità 3 (giusto, F6: il Δ Temp. non è ancora attivo); la VMC non la esegue ancora e
    il Δ Temp. si attiva dopo l'attesa del suo trigger (4 s, D6), con la spia ancora spenta (l'Automazione VMC Master
    aspetta il comando in viaggio) o accesa: la ripetizione si ferma (la VMC torna a Velocità 1). Sulla 10.3.12 di
    partenza il Rimando la ripeteva (fino a 5 invii) con il Δ Temp. in corso."""
    chiamati = await _prepara(hass, "pdr", esegue=False)
    scelta = await R._scelta_cancellata(hass, freezer, "pdr")
    assert hass.states.get(SCELTA).state == f"{scelta}|pdr"
    for e in (R.TE, R.TE_SENZA_OFFSET):
        R._imposta(hass, e, "-13.0")
    R._imposta(hass, R.DELTA, "Si")
    R._imposta(hass, R.CONFRONTO_PDR, "Se ne consiglia l'impiego")
    await R._avanza(hass, freezer, 2)
    assert chiamati == ["vmc_master_velocita_3"]
    if spia:
        R._imposta(hass, R.SPIA_DELTA, "on")
    await R._avanza(hass, freezer, 25)
    assert chiamati == ["vmc_master_velocita_3"]


async def test_n7_ripetizione_con_il_sensore_del_delta_appena_cambiato_controllo(hass: HomeAssistant, freezer) -> None:
    """Controllo: il sensore del Δ Temp. passa a 'Si' poco prima di un controllo della ripetizione e torna 'No' prima
    dell'attesa del trigger (il Δ Temp. non si attiva): la ripetizione continua finché la VMC esegue (5 invii)."""
    chiamati = await _prepara(hass, None, esegue=False)
    await R._scelta_cancellata(hass, freezer, None)
    await R._avanza(hass, freezer, 3)
    R._imposta(hass, R.DELTA, "Si")
    await R._avanza(hass, freezer, 2)
    R._imposta(hass, R.DELTA, "No")
    await R._avanza(hass, freezer, 25)
    assert chiamati == ["vmc_master_velocita_3"] * 5


async def test_n7_ripetizione_senza_allerte_controllo(hass: HomeAssistant, freezer) -> None:
    """Controllo: senza allerte, con la VMC che non esegue, il Rimando ripete gli invii fino a 5 (come prima)."""
    chiamati = await _prepara(hass, None, esegue=False)
    await R._scelta_cancellata(hass, freezer, None)
    await R._avanza(hass, freezer, 25)
    assert chiamati == ["vmc_master_velocita_3"] * 5


# ------------------------------------------------------------------------------------------------ 3. A1-N3
# Rimando della Scelta: una velocità scelta mentre un comando dell'automazione è in viaggio (cancellata da quel
# comando) e, durante l'attesa del suo arrivo, un comando nuovo dell'automazione: l'inizio di un'allerta che impone la
# velocità (la scelta si segna per l'allerta) o il ripristino di fine dell'allerta in corso alla scelta (la scelta si
# rimanda quando il ripristino è arrivato). Prima il Rimando si fermava e la scelta andava persa [Foglio A27 N.B., C6,
# D6, F6].
async def _scelta_con_comando_in_viaggio(hass: HomeAssistant, in_viaggio: int) -> str:
    """Velocità 3 dalla finestra Telecomando 1 s dopo un comando ``in_viaggio`` verso una VMC lenta."""
    await hass.services.async_call("input_text", "set_value",
                                   {"entity_id": R.COMANDI, "value": R._comandi(**{f"v{in_viaggio}": R._ora() - 1})},
                                   blocking=True)
    scelta = f"00003|{R._ora()}|scheda"
    await hass.services.async_call("input_text", "set_value", {"entity_id": SCELTA, "value": scelta}, blocking=True)
    return scelta


async def _comando_nuovo(hass: HomeAssistant, codice: int, esegue: bool = False) -> None:
    """L'automazione manda la velocità ``codice`` (con ``esegue`` la VMC finta la esegue subito)."""
    ore = dict(zip([f"v{i}" for i in range(8)], (float(x) for x in hass.states.get(R.COMANDI).state.split("|"))))
    ore[f"v{codice}"] = R._ora()
    await hass.services.async_call("input_text", "set_value", {"entity_id": R.COMANDI, "value": R._comandi(**ore)},
                                   blocking=True)
    if esegue:
        hass.states.async_set(R.GREZZA, R._ventola(codice))
        hass.states.async_set(R.MEMORIZZATA, R._ventola(codice))


@pytest.mark.parametrize("prima", ["delta", None])
async def test_n3_congelamento_iniziato_durante_l_attesa(hass: HomeAssistant, freezer, prima: str | None) -> None:
    """Casi F e E della prova dell'audit (RMA DC): scelta cancellata dal comando del Δ Temp. (o di un'altra logica,
    senza allerte), poi il Congelamento inizia e manda la Velocità 0 durante l'attesa del Rimando. La scelta si segna
    per il Congelamento, che la memorizza; niente alla VMC. Sulla 10.3.12 di partenza il Rimando si fermava («comando
    nuovo») e la scelta andava persa."""
    chiamati = await _prepara(hass, prima)
    scelta = await _scelta_con_comando_in_viaggio(hass, 1 if prima else 2)
    await R._avanza(hass, freezer, 2)
    _congelamento_inizia(hass)
    await _comando_nuovo(hass, 0)
    await R._avanza(hass, freezer, 6)
    assert hass.states.get(SCELTA).state == scelta          # attesa dell'arrivo del comando nuovo (8 s)
    await R._avanza(hass, freezer, 4)
    assert hass.states.get(SCELTA).state == f"{scelta}|congelamento"
    hass.states.async_set(R.MEMORIE["congelamento"].format("3"), "on")
    await R._avanza(hass, freezer, 2)
    assert hass.states.get(SCELTA).state == f"{scelta}|memorizzata"
    await R._avanza(hass, freezer, 30)
    assert chiamati == []


async def test_n3_delta_iniziato_durante_l_attesa_del_pdr(hass: HomeAssistant, freezer) -> None:
    """Scelta cancellata dal comando 0 del Lim. Δ PdR; il Δ Temp. si attiva e manda la Velocità 1 durante l'attesa
    (A27: impone comunque la sua velocità): la scelta si segna per il Δ Temp. (lo stesso caso con il Lim. Δ PdR finito
    e la spia del Δ Temp. accesa)."""
    chiamati = await _prepara(hass, "pdr")
    scelta = await _scelta_con_comando_in_viaggio(hass, 0)
    await R._avanza(hass, freezer, 2)
    for e in (R.TE, R.TE_SENZA_OFFSET):
        R._imposta(hass, e, "-13.0")
    R._imposta(hass, R.DELTA, "Si")
    R._imposta(hass, R.SPIA_DELTA, "on")
    R._imposta(hass, R.CONFRONTO_PDR, "Se ne consiglia l'impiego")
    await _comando_nuovo(hass, 1)
    await R._avanza(hass, freezer, 10)
    assert hass.states.get(SCELTA).state == f"{scelta}|delta"
    assert chiamati == []


@pytest.mark.parametrize("allerta", ["delta", "congelamento"])
async def test_n3_ripristino_di_fine_allerta_durante_l_attesa(hass: HomeAssistant, freezer, allerta: str) -> None:
    """Caso G della prova dell'audit (RFA|72) e copia del Congelamento (RFA C2 CONG): scelta cancellata dal comando
    dell'allerta, l'allerta finisce e il suo ripristino (Velocità 2, la velocità memorizzata prima dell'allerta) arriva
    durante l'attesa del Rimando. Finita l'attesa del ripristino (8 s), la VMC è alla velocità del ripristino e la
    scelta, che l'allerta (con la Velocità 2 memorizzata alla scelta) non ha memorizzato, si rimanda (D6: «resta la velocità scelta»; C6: a fine allerta la
    velocità scelta). Sulla 10.3.12 di partenza il Rimando si fermava e la VMC restava alla Velocità 2."""
    chiamati = await _prepara(hass, allerta)
    hass.states.async_set(R.MEMORIE[allerta].format("2"), "on")     # velocità di prima dell'allerta memorizzata
    scelta = await _scelta_con_comando_in_viaggio(hass, R.IMPOSTA[allerta])
    await R._avanza(hass, freezer, 2)
    R._allerta_in_corso(hass, None, R.IMPOSTA[allerta])              # fine dell'allerta e ripristino: memoria spenta
    await R._avanza(hass, freezer, 1)
    await _comando_nuovo(hass, 2, esegue=True)
    await R._avanza(hass, freezer, 6)
    assert chiamati == []
    await R._avanza(hass, freezer, 6)
    assert chiamati == ["vmc_master_velocita_3"]
    assert hass.states.get(SCELTA).state == scelta
    assert hass.states.get(R.GREZZA).state == R._ventola(3)


async def test_n3_scelta_dopo_la_fine_del_delta_prima_del_ripristino(hass: HomeAssistant, freezer) -> None:
    """RFA|4332 e simili: la velocità scelta dal telecomando della VMC durante il Δ Temp. viene letta subito dopo la
    fine dell'allerta, mentre il comando 1 è ancora in viaggio e prima del ripristino (4 s dopo la fine, la memoria
    del Δ Temp. è ancora accesa): il ripristino arriva durante l'attesa del Rimando e la scelta si rimanda dopo di lui
    (D6: l'allerta è finita prima di memorizzarla, resta la velocità scelta)."""
    chiamati = await _prepara(hass, "delta")
    hass.states.async_set(R.MEMORIE["delta"].format("2"), "on")
    R._imposta(hass, R.DELTA, "No")                                    # allerta finita, ripristino fra 4 s
    for e in (R.TE, R.TE_SENZA_OFFSET):
        R._imposta(hass, e, "10.0")
    await _scelta_con_comando_in_viaggio(hass, 1)
    await R._avanza(hass, freezer, 3)
    R._allerta_in_corso(hass, None, 1)
    await _comando_nuovo(hass, 2, esegue=True)
    await R._avanza(hass, freezer, 12)
    assert chiamati == ["vmc_master_velocita_3"]


async def test_n3_comando_nuovo_senza_allerte_controllo(hass: HomeAssistant, freezer) -> None:
    """Controllo: senza allerte, né alla scelta né dopo, un comando nuovo dell'automazione durante l'attesa è una sua
    decisione: niente rimando, niente segno (come prima)."""
    chiamati = await _prepara(hass, None)
    scelta = await _scelta_con_comando_in_viaggio(hass, 2)
    await R._avanza(hass, freezer, 2)
    await _comando_nuovo(hass, 4, esegue=True)
    await R._avanza(hass, freezer, 40)
    assert chiamati == []
    assert hass.states.get(SCELTA).state == scelta


async def test_n3_congelamento_che_ha_gia_memorizzato_la_scelta_controllo(hass: HomeAssistant, freezer) -> None:
    """Controllo: il Congelamento iniziato durante l'attesa ha già memorizzato la Velocità 3 (la VMC era a 3 al suo
    inizio): niente segno, niente rimando (a fine allerta il ripristino rimette la Velocità 3)."""
    chiamati = await _prepara(hass, "delta")
    scelta = await _scelta_con_comando_in_viaggio(hass, 1)
    await R._avanza(hass, freezer, 2)
    _congelamento_inizia(hass)
    hass.states.async_set(R.MEMORIE["congelamento"].format("3"), "on")
    await _comando_nuovo(hass, 0)
    await R._avanza(hass, freezer, 40)
    assert chiamati == []
    assert hass.states.get(SCELTA).state == scelta


@pytest.mark.parametrize("allerta", ["congelamento", "delta", "pdr", None])
async def test_n3_allerta_ora_senza_la_lettura(hass: HomeAssistant, allerta: str | None) -> None:
    """``allerta_ora`` (dopo l'attesa del comando nuovo) è il calcolo dell'allerta del Rimando senza la lettura: con la
    VMC letta a un'altra velocità dà l'allerta in corso."""
    R._allerta_in_corso(hass, allerta, 3)
    (dopo,) = [p["variables"] for p in R._rimando()["actions"] if "allerta_ora" in p.get("variables", {})]
    assert R._rendi(hass, dopo["allerta_ora"], {"indice": 3}).strip() == (allerta or "")


@pytest.mark.parametrize(("memorie", "attesa"), [
    (["congelamento"], "congelamento"), (["delta"], "delta"), (["pdr"], "pdr"), ([], ""),
    (["pdr", "delta"], "delta"), (["delta", "congelamento"], "congelamento"),
])
async def test_n3_allerta_alla_scelta_con_una_velocita_memorizzata(hass: HomeAssistant, memorie: list[str],
                                                                   attesa: str) -> None:
    """``allerta_scelta`` (alla scelta) è l'allerta con una velocità memorizzata da ripristinare a fine allerta (in corso,
    o finita e in attesa del suo ripristino: il Δ Temp. lo fa 4 s dopo la fine); il Congelamento prima del Δ Temp.,
    il Δ Temp. prima del Lim. Δ PdR."""
    R._allerta_in_corso(hass, None, 3)
    for allerta in memorie:
        hass.states.async_set(R.MEMORIE[allerta].format("2"), "on")
    assert R._rendi(hass, R._rimando()["variables"]["allerta_scelta"], {"indice": 3}).strip() == attesa


# ------------------------------------------------------------------------------------------------ 4. A1-N4
# Fine del Congelamento: prima del ripristino, la velocità scelta dall'utente durante l'allerta e non memorizzata
# (comando dell'utente ancora in viaggio a fine allerta, scelta letta mentre l'automazione eseguiva ancora il comando 0)
# o scelta dopo la fine dell'allerta, prima del ripristino, diventa la velocità memorizzata (Foglio C6: a fine allerta
# la velocità scelta; la Velocità 0 scelta durante l'allerta non cambia la memoria). Ramo «Congelamento OFF» vero,
# eseguito da Home Assistant con i servizi finti delle prove della b36.
import time  # noqa: E402

from tests.test_b35_allerte import _ramo  # noqa: E402
from tests.test_b36_allerte import MEMORIE_GELO, SPIA_GELO, _esegui  # noqa: E402

SENSORE_GELO = "sensor.vmc_master_congelamento_verifica_soglia"
_CHIAVI_GELO = ["0", "1", "2", "3", "4", "iperventilazione", "notturna", "freecooling"]
_COMANDI_GELO = ["vmc_master_velocita_0", "vmc_master_velocita_1", "vmc_master_velocita_2", "vmc_master_velocita_3",
                 "vmc_master_velocita_4", "vmc_master_iperventilazione", "vmc_master_notturna",
                 "vmc_master_freecooling"]


async def _fine_congelamento(hass: HomeAssistant, memoria: int, codice: int | None, scelta: float,
                             fine: float = 10.0) -> list[str]:
    """Congelamento iniziato 60 s fa (spia accesa), finito ``fine`` s fa, con la velocità ``memoria`` memorizzata e
    l'Ultima Scelta di Velocità dell'Utente ``codice`` registrata ``scelta`` s fa; i comandi del ramo «Congelamento
    OFF» nel primo mezzo secondo."""
    ora = time.time()
    hass.states.async_set(SPIA_GELO, "on", timestamp=ora - 60)
    hass.states.async_set(SENSORE_GELO, "No", timestamp=ora - fine)
    hass.states.async_set(SCELTA, f"0000{codice}|{round(ora - scelta, 1)}|scheda" if codice is not None else "")
    stati = {m: "off" for m in MEMORIE_GELO}
    stati[f"input_boolean.vmc_master_spia_velocita_{_CHIAVI_GELO[memoria]}_congelamento"] = "on"
    stati.update({"sensor.vmc_master_status_ip_interfaccia": "ON-Line",
                  "sensor.vmc_master_status_ventola_lettura_codice_interpretato": "Velocità 0",
                  "sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia": "Velocità 0",
                  "input_boolean.vmc_master_spia_calendario_comando_non_eseguito": "off"})
    return await _esegui(hass, _ramo("Congelamento OFF")["sequence"], stati, attesa=0.5,
                         variabili={"trigger": {"id": "Congelamento OFF"}})


@pytest.mark.parametrize(("memoria", "codice", "scelta", "attesa"), [
    (5, 3, 12.0, 3),     # M (RFA|8): Velocità 3 dalla finestra Telecomando 1,7 s prima della fine, ancora in viaggio
    (4, 2, 10.5, 2),     # N (RFA|432): Velocità 2 letta 0,5 s prima della fine, memoria saltata (automazione occupata)
    (3, 0, 5.0, 0),      # O (CSC|2806): Velocità 0 dalla finestra Telecomando dopo la fine, prima del ripristino
    (0, 7, 30.0, 7),     # Free Cooling scelta durante l'allerta partita da Velocità 0
])
async def test_n4_fine_congelamento_ripristina_la_velocita_scelta(hass: HomeAssistant, memoria: int, codice: int,
                                                                  scelta: float, attesa: int) -> None:
    """Il ripristino di fine Congelamento manda la velocità scelta durante l'allerta (o dopo la sua fine), non quella
    memorizzata all'inizio. Sulla 10.3.12 di partenza mandava la velocità memorizzata, che arrivava alla VMC dopo la
    scelta (finale Iperventilazione, 4, 3 e 0 invece di 3, 2, 0 e Free Cooling)."""
    comandi = await _fine_congelamento(hass, memoria, codice, scelta)
    assert comandi[:1] == [_COMANDI_GELO[attesa]]


@pytest.mark.parametrize(("memoria", "codice", "scelta"), [
    (3, 0, 20.0),        # Velocità 0 scelta durante l'allerta: la memoria non cambia (C6)
    (3, 2, 90.0),        # scelta prima dell'inizio del Congelamento (memorizzata, o no, dal suo inizio)
    (3, 3, 20.0),        # scelta della velocità già memorizzata
    (3, None, 0.0),      # nessuna scelta registrata
])
async def test_n4_fine_congelamento_controllo(hass: HomeAssistant, memoria: int, codice: int | None,
                                              scelta: float) -> None:
    """Controllo: senza una scelta valida dopo l'inizio dell'allerta il ripristino manda la velocità memorizzata, come
    prima."""
    comandi = await _fine_congelamento(hass, memoria, codice, scelta)
    assert comandi[:1] == [_COMANDI_GELO[memoria]]


def test_n4_la_memoria_nuova_si_accende_prima_di_spegnere_le_altre() -> None:
    """Il cambio di memoria accende la memoria della velocità scelta prima di spegnere le altre (il trigger
    «Congelamento OFF», una memoria accesa, non torna vero); viene dopo le uscite del Calendario e prima del
    ripristino."""
    sequenza = _ramo("Congelamento OFF")["sequence"]
    (k,) = [k for k, passo in enumerate(sequenza) if "scelta_fine_congelamento" in passo.get("variables", {})]
    cambio, ripristino = sequenza[k + 1], sequenza[k + 2]
    assert ripristino["alias"] == "Ripristino Velocità"
    assert sequenza[k - 1]["alias"].lstrip().startswith("Calendario in transizione")
    assert [p["action"] for p in cambio["then"]] == ["input_boolean.turn_on", "input_boolean.turn_off"]
    assert "scelta_fine_congelamento ~ '_congelamento'" in cambio["then"][0]["target"]["entity_id"]
    assert "reject('eq'" in cambio["then"][1]["target"]["entity_id"]
