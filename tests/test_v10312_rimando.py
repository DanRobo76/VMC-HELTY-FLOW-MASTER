"""10.3.12: Rimando della Scelta durante le allerte, scelta letta dopo letture fallite (Registro Comandi e Scelte),
Letture Ravvicinate.

1. A1-R1: il Rimando della Scelta rimandava alla VMC la velocità scelta mentre era in viaggio un comando del
   Congelamento, del Δ Temp. o del Lim. Δ PdR, che impongono la loro velocità fino alla fine dell'allerta (Foglio C6,
   D6, F6, A27): la VMC andava alla velocità scelta e l'allerta la riportava alla sua. Adesso, con una di queste
   allerte in corso e la VMC alla sua velocità, il Rimando non manda niente: se l'allerta non ha ancora memorizzato
   la scelta, la segna per l'allerta («CODICE|ORA|FONTE|ALLERTA» nell'Ultima Scelta di Velocità dell'Utente), e il
   trigger di memoria di quella velocità scatta anche con la scelta segnata; a fine allerta la VMC va alla velocità
   scelta come prima.
2. A2-R1: il Registro Comandi e Scelte non guardava i cambi della lettura che arrivano da «non disponibile»: una
   velocità scelta dall'App Air Guard o dal telecomando della VMC mentre la lettura falliva non era una scelta (e la
   sua ora non era annotata). Adesso la prima velocità letta dopo letture fallite, diversa dall'ultima letta prima,
   è una scelta, salvo la Velocità 1 (la VMC riparte da sola a Velocità 1 dopo un taglio della corrente, A23) e
   salvo le letture fallite iniziate prima della fine del riallineamento delle allerte dopo un avvio di Home
   Assistant (la prima lettura dopo l'avvio non è una scelta).
3. A2-N1: le Letture Ravvicinate (ogni secondo per 7 secondi dopo un comando dell'automazione) non partivano con la
   VMC vista OFF-Line dal controllo Ping anche con la velocità già leggibile. Adesso partono e continuano con la VMC
   ON-Line o con la velocità leggibile; i tempi non cambiano.

Con la 10.3.12 passano tutti i 99 casi di questo file. Sulla 10.3.11 (15ba182, con questo file e
tests/test_v10312_conferma.py copiati nella sua cartella tests) 81 non passano e 18 passano (audit 10.3.12, A1-N6:
prima qui c'era scritto che non passava nessuna prova senza «controllo» nel nome): le 6 prove con «controllo» nel
nome e 12 casi di prove parametrizzate in cui la 10.3.11 dava già l'esito atteso, 1 di
test_registro_ora_delle_letture_dopo_letture_fallite e 7 di test_registro_scelta_dopo_letture_fallite (nessuna ora o
scelta da annotare) e 4 di test_letture_ravvicinate_con_la_velocita_leggibile (VMC ON-Line: le letture partono anche
sulla 10.3.11; VMC OFF-Line con la velocità non leggibile: non partono su nessuna delle due). Le prove
«automazione_vera» fanno girare l'automazione del package in Home Assistant con l'orologio finto; il motore della
modalità nativa esegue gli stessi modelli (il codice generato è controllato da
tests/nativa/motore/test_traduzione_fase4.py).
"""

from __future__ import annotations

import asyncio
import re
from datetime import timedelta
from functools import lru_cache
from pathlib import Path

import pytest
from homeassistant.core import HomeAssistant, ServiceCall, State
from homeassistant.helpers.template import Template, result_as_boolean
from homeassistant.setup import async_setup_component
from homeassistant.util import dt as dt_util
from homeassistant.util import yaml as hay
from pytest_homeassistant_custom_component.common import async_fire_time_changed

from custom_components.vmc_master.nativa.motore.contesto import Contesto
from custom_components.vmc_master.nativa.motore.generato_fase4 import modelli as modelli_nativi
from custom_components.vmc_master.nativa.motore.timer import TimerDelMotore
from custom_components.vmc_master.nativa.tabelle import DOMANI
from tests.test_b35_allerte import variabili_automazione
from tests.test_v10314_ripetizione_cadenza import registra_comando

PKG = Path(__file__).resolve().parents[1] / "custom_components" / "vmc_master" / "package"
GREZZA = "sensor.vmc_master_status_ventola"
MEMORIZZATA = "sensor.vmc_master_status_ventola_memorizzata"
IP = "sensor.vmc_master_status_ip_interfaccia"
BLACK_OUT = "binary_sensor.vmc_master_black_out_rilevato"
SCELTA = "input_text.vmc_master_ultima_scelta_utente"
COMANDI = "input_text.vmc_master_ultimi_comandi_automazione"
LETTURE = "input_text.vmc_master_ultime_letture_velocita"
# 10.3.13 (audit della 10.3.12 pubblicata, B1-N4, B1-N5, B1-N2): i comandi e i tasti in viaggio verso la VMC
IN_VIAGGIO = "input_text.vmc_master_comandi_in_viaggio"
FASE = "input_number.vmc_master_fase_riallineamento_al_riavvio"
FASE_NATIVA = "sensor.vmc_master_fase_riallineamento_al_riavvio"   # la stessa fase nella modalità nativa
CHIAVI = ["0", "1", "2", "3", "4", "iperventilazione", "notturna", "freecooling"]
SERVIZI = ["vmc_master_velocita_0", "vmc_master_velocita_1", "vmc_master_velocita_2", "vmc_master_velocita_3",
           "vmc_master_velocita_4", "vmc_master_iperventilazione", "vmc_master_notturna", "vmc_master_freecooling"]


@lru_cache
def _package() -> dict:
    return hay.load_yaml(str(PKG / "vmc_master.yaml"))


def _auto(alias: str) -> dict:
    return next(a for a in _package()["automation"] if a["alias"] == alias)


def _rimando() -> dict:
    return _auto("VMC Master - Rimando della Scelta")


def _registro() -> dict:
    return _auto("VMC Master - Registro Comandi e Scelte")


def _letture_ravvicinate() -> dict:
    return _auto("VMC Master - Letture Ravvicinate")


def _ventola(codice: int) -> str:
    return f"VMGO,0000{codice},00000,00000,00000,00000,00000,00000,00000,00000,00000,00000,00000,00000,00000"


def _ora() -> float:
    return round(dt_util.utcnow().timestamp(), 1)


def _umidita_partita_in_moto(hass: HomeAssistant, variabili: dict) -> object:
    """La variabile «umidita_partita_in_moto» (10.3.15 giro 16) resa da Home Assistant come nel passo del package
    (risultato letto come fa Home Assistant per le variabili: «True»/«False» diventano booleani)."""
    from tests.test_v10313_osservazioni import _passo  # noqa: PLC0415 (import circolare)

    testo = _passo("Umidità partita in moto")["variables"]["umidita_partita_in_moto"]
    return Template(testo, hass).async_render(variabili)


def _rendi(hass: HomeAssistant, testo: str, variabili: dict) -> str:
    """Il modello reso da Home Assistant e dal codice tradotto della modalità nativa (``generato_fase4``, la funzione
    con lo stesso testo): devono dare lo stesso risultato."""
    (funzione,) = [f for f in vars(modelli_nativi).values()
                   if (getattr(f, "sorgente", None) or "").strip() == testo.strip()]
    variabili = {**variabili_automazione(), **variabili}   # 10.3.15 giro 13: le variabili dell'automazione («qc6»)
    # 10.3.15 giro 16 (g16-u): la variabile «umidita_partita_in_moto» del passo prima, resa con gli stessi stati
    if "umidita_partita_in_moto" in testo and "umidita_partita_in_moto" not in variabili:
        variabili = {**variabili, "umidita_partita_in_moto": _umidita_partita_in_moto(hass, variabili)}
    reso = Template(testo, hass).async_render(variabili, parse_result=False)
    # il contesto del motore con i suoi timer (``c.timer``: il codice tradotto legge da lì le entità con un nome
    # calcolato, che potrebbero essere timer del motore)
    contesto = Contesto(hass)
    contesto.timer = TimerDelMotore(contesto, {})
    try:
        nativo = funzione(contesto, variabili)
    finally:
        contesto.timer.ferma()
    assert result_as_boolean(nativo) is result_as_boolean(reso) or nativo.strip() == reso.strip()
    return reso


def _vero(hass: HomeAssistant, testo: str, variabili: dict) -> bool:
    return result_as_boolean(_rendi(hass, testo, variabili))


class _Stato:
    def __init__(self, s: str) -> None:
        self.state = s


def _comandi(**ore: float) -> str:
    return "|".join(str(ore.get(f"v{i}", 0)) for i in range(8))


async def _avanza(hass: HomeAssistant, freezer, secondi: int) -> None:
    """Avanza l'orologio finto di un secondo alla volta; dopo ogni passo lascia girare il ciclo degli eventi senza
    ``async_block_till_done``, che aspetterebbe per sempre le automazioni ferme in una pausa."""
    for passo in range(secondi + 1):
        if passo:
            freezer.tick(timedelta(seconds=1))
            async_fire_time_changed(hass)
        for _ in range(200):
            await asyncio.sleep(0)



# ------------------------------------------------------------------ 1. A1-R1: Rimando della Scelta durante le allerte
AUTOMAZIONE = "vmc_master_automazione.txt"
TE = "sensor.vmc_master_temp_esterna_status"
TE_SENZA_OFFSET = "sensor.vmc_master_temp_esterna_status_senza_offset"
DELTA = "sensor.vmc_master_delta_temp_verifica_soglia"
SPIA_CONGELAMENTO = "input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia"
SPIA_DELTA = "input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia"
CONFRONTO_PDR = "sensor.vmc_master_punto_di_rugiada_verifica_confronto"
INTERRUTTORE_PDR = "input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr"
SPIA_INQUINANTI = "input_boolean.vmc_master_spia_co2_o_voc"
INTERFACCIA = "sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia"
LETTA = "sensor.vmc_master_status_ventola_lettura_codice_interpretato"
NOMI = ["Velocità 0", "Velocità 1", "Velocità 2", "Velocità 3", "Velocità 4", "Iperventilazione", "Notturna",
        "Free Cooling"]
# velocità imposta da ogni allerta e trigger di memoria della velocità scelta (uno per velocità)
IMPOSTA = {"congelamento": 0, "delta": 1, "pdr": 0}
_ID_CHIAVI = ["0", "1", "2", "3", "4", "iperventilazione", "notturna", "Free Cooling"]
_PDR = ["", "PdR Vel. 1-> Imposta Velocità 0", "PdR Vel. 2-> Imposta Velocità 0", "PdR Vel. 3-> Imposta Velocità 0",
        "PdR Vel. 4-> Imposta Velocità 0", "PdR Iperventilazione -> Imposta Velocità 0",
        "PdR Notturna -> Imposta Velocità 0", "PdR Free-Cooling -> Imposta Velocità 0"]
TRIGGER_DI_MEMORIA = (
    [("congelamento", k, f"spia_velocita_{_ID_CHIAVI[k]}_congelamento") for k in range(1, 8)]
    + [("delta", k, f"spia_velocita_{_ID_CHIAVI[k]}_delta_temp") for k in (0, 2, 3, 4, 5, 6, 7)]
    + [("pdr", k, _PDR[k]) for k in range(1, 8)]
)
MEMORIE = {"congelamento": "input_boolean.vmc_master_spia_velocita_{}_congelamento",
           "delta": "input_boolean.vmc_master_spia_velocita_{}_delta_temp_verifica_soglia_valore",
           "pdr": "input_boolean.vmc_master_spia_velocita_{}_un_solo_avvio"}


def _segno(allerta: str, k: int) -> str:
    return f"states('input_text.vmc_master_ultima_scelta_utente').split('|')[::3] == ['0000{k}', '{allerta}']"


@lru_cache
def _automazione() -> dict:
    return hay.load_yaml(str(PKG / AUTOMAZIONE))


def _trigger(tid: str) -> dict:
    (trovato,) = [t for t in _automazione()["triggers"] if t.get("trigger") == "template" and t["id"] == tid]
    return trovato


def _imposta(hass: HomeAssistant, entity_id: str, stato: str) -> None:
    """Lo stato dell'entità di oggi e, se nella modalità nativa cambia dominio, anche della nativa (il codice tradotto
    legge quella: input_boolean -> binary_sensor o switch, input_number -> sensor)."""
    hass.states.async_set(entity_id, stato)
    dominio, nome = entity_id.split(".", 1)
    domani = DOMANI.get(f"{dominio}.{nome.removeprefix('vmc_master_')}")
    if domani and domani not in ("interna", dominio):
        hass.states.async_set(f"{domani}.{nome}", stato)


def _allerta_in_corso(hass: HomeAssistant, allerta: str | None, letta: int) -> None:
    """Stati di un'allerta in corso (None: nessuna) e la VMC letta alla velocità ``letta``."""
    stati = {TE: "10.0", TE_SENZA_OFFSET: "10.0", DELTA: "No", SPIA_CONGELAMENTO: "off", SPIA_DELTA: "off",
             CONFRONTO_PDR: "Se ne consiglia l'impiego", INTERRUTTORE_PDR: "on", SPIA_INQUINANTI: "off",
             FASE: "0", INTERFACCIA: NOMI[letta], LETTA: NOMI[letta], IP: "ON-Line", BLACK_OUT: "off",
             "input_boolean.vmc_master_spia_calendario_black_out": "off"}
    for k in CHIAVI:
        stati[f"input_boolean.vmc_master_spia_velocita_{k}"] = "off"
        for memoria in MEMORIE.values():
            stati[memoria.format(k)] = "off"
    if allerta == "congelamento":
        stati.update({TE: "-20.0", TE_SENZA_OFFSET: "-20.0", SPIA_CONGELAMENTO: "on"})
    elif allerta == "delta":
        stati.update({TE: "-13.0", TE_SENZA_OFFSET: "-13.0", DELTA: "Si", SPIA_DELTA: "on"})
    elif allerta == "pdr":
        # 10.3.15 (punto 1): allerta già avviata = memoria del Lim. Δ PdR accesa (qui partita con la VMC ferma); i
        # trigger della velocità valgono solo così, l'avvio è del trigger «PdR Avvio -> Imposta Velocità 0»
        stati.update({CONFRONTO_PDR: "Se ne sconsiglia l'impiego", TE: "19.5", TE_SENZA_OFFSET: "19.5",
                      MEMORIE["pdr"].format("0"): "on"})
    for entity_id, stato in stati.items():
        _imposta(hass, entity_id, stato)
    hass.states.async_set(GREZZA, _ventola(letta))
    hass.states.async_set(MEMORIZZATA, _ventola(letta))


def test_trigger_di_memoria_con_la_scelta_segnata() -> None:
    """I 21 trigger di memoria della velocità scelta di Congelamento (Velocità 1-7), Δ Temp. (Velocità 0, 2-7) e Lim. Δ
    PdR (Velocità 1-7) scattano con la VMC letta a quella velocità o con la scelta di quella velocità segnata dal
    Rimando della Scelta per quell'allerta, in tutte le copie 1:1: trigger e guardia «Evento ancora valido»
    dell'Automazione VMC Master, copie ON e OFF del Countdown Attese per i trigger con un'attesa."""
    automazione = (PKG / AUTOMAZIONE).read_text(encoding="utf-8")
    package = (PKG / "vmc_master.yaml").read_text(encoding="utf-8")
    assert len(TRIGGER_DI_MEMORIA) == 21
    for allerta, k, tid in TRIGGER_DI_MEMORIA:
        lettura = f"states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == "
        modello = " ".join(_trigger(tid)["value_template"].split())
        assert re.search(r"\(" + re.escape(lettura) + r"(['\"])" + NOMI[k] + r"\1 or " + re.escape(_segno(allerta, k))
                         + r"\)", modello), tid
        assert automazione.count(_segno(allerta, k)) == 2, tid
        assert package.count(_segno(allerta, k)) == (2 if "for" in _trigger(tid) else 0), tid
    # nessun altro trigger legge il segno
    assert automazione.count("states('input_text.vmc_master_ultima_scelta_utente').split('|')[::3]") == 42


@pytest.mark.parametrize(("allerta", "k", "tid"), TRIGGER_DI_MEMORIA)
async def test_trigger_di_memoria_scatta_con_la_scelta_segnata(hass: HomeAssistant, allerta: str, k: int,
                                                               tid: str) -> None:
    """Allerta in corso, VMC alla velocità dell'allerta: il trigger della velocità k è vero solo con la scelta di k
    segnata per quell'allerta (non per un'altra velocità, non per un'altra allerta, non già memorizzata), sia in Home
    Assistant sia nel codice tradotto della modalità nativa."""
    _allerta_in_corso(hass, allerta, IMPOSTA[allerta])
    modello = _trigger(tid)["value_template"]
    altra = "delta" if allerta != "delta" else "pdr"
    for valore, atteso in [("", False), (f"0000{k}|100.0|scheda", False), (f"0000{k}|100.0|lettura|{allerta}", True),
                           (f"0000{k}|100.0|scheda|{allerta}", True), (f"0000{k}|100.0|scheda|memorizzata", False),
                           (f"0000{k}|100.0|scheda|{altra}", False), (f"0000{(k + 1) % 8}|100.0|scheda|{allerta}", False)]:
        hass.states.async_set(SCELTA, valore)
        assert _vero(hass, modello, {}) is atteso, valore
    # la lettura della velocità k vale come prima
    hass.states.async_set(SCELTA, "")
    _imposta(hass, LETTA, NOMI[k])
    assert _vero(hass, modello, {}) is True


def _guardia() -> str:
    (guardia,) = [p for p in _automazione()["actions"] if str(p.get("alias", "")).startswith("Evento ancora valido")]
    return guardia["value_template"]


def _copie_countdown(allerta: str, k: int) -> dict[str, str]:
    """Le copie ON e OFF del trigger nel Countdown Attese Automazione (solo per i trigger con un'attesa)."""
    countdown = _auto("VMC Master - Countdown Attese Automazione")
    return {t["id"].split("|")[0]: t["value_template"] for t in countdown["triggers"]
            if _segno(allerta, k) in " ".join(str(t.get("value_template", "")).split())}


@pytest.mark.parametrize(("allerta", "k", "tid"), TRIGGER_DI_MEMORIA)
async def test_copie_dei_trigger_di_memoria_come_il_trigger(hass: HomeAssistant, allerta: str, k: int,
                                                            tid: str) -> None:
    """Le copie 1:1 del trigger di memoria (guardia «Evento ancora valido»; copie ON e OFF del Countdown Attese per i
    trigger con un'attesa) danno lo stesso esito del trigger (OFF: l'opposto) con la scelta segnata o no, in Home
    Assistant e nel codice tradotto."""
    _allerta_in_corso(hass, allerta, IMPOSTA[allerta])
    modello = _trigger(tid)["value_template"]
    copie = _copie_countdown(allerta, k)
    assert sorted(copie) == (["OFF", "ON"] if "for" in _trigger(tid) else [])
    variabili_guardia = {"trigger": {"platform": "template", "id": tid}}
    for valore, atteso in [("", False), (f"0000{k}|100.0|scheda|{allerta}", True),
                           (f"0000{k}|100.0|scheda|memorizzata", False),
                           (f"0000{(k + 1) % 8}|100.0|scheda|{allerta}", False)]:
        hass.states.async_set(SCELTA, valore)
        assert _vero(hass, modello, {}) is atteso, valore
        assert _vero(hass, _guardia(), variabili_guardia) is atteso, valore
        if copie:
            assert _vero(hass, copie["ON"], {}) is atteso, valore
            assert _vero(hass, copie["OFF"], {}) is not atteso, valore


def _variabili_rimando(hass: HomeAssistant, indice: int) -> dict:
    # 10.3.12 (audit 10.3.12, A1-N3): ``chiave`` sta nelle variabili calcolate dopo l'attesa del comando in viaggio,
    # con l'allerta in corso senza la lettura; il calcolo dell'allerta guarda prima la scelta da segnare subito (qui no)
    blocchi = [p["variables"] for p in _rimando()["actions"] if "variables" in p]
    (prima,) = [b for b in blocchi if "chiave" in b]
    (variabili,) = [b for b in blocchi if "allerta" in b]
    # 10.3.13 (audit B1-X3): ``allerta_scelta`` (allerta segnata alla scelta) serve al Δ Temp. iniziato dopo il Lim. Δ
    # PdR con la VMC ancora alla Velocità 0; qui nessuna allerta alla scelta
    valori = {"indice": indice, "segna_subito": False, "allerta_ora": "", "allerta_scelta": ""}
    valori["chiave"] = _rendi(hass, prima["chiave"], valori).strip()
    for nome in ("allerta", "memoria"):
        valori[nome] = _rendi(hass, variabili[nome], valori).strip()
    return valori


@pytest.mark.parametrize(("allerta", "letta", "attesa"), [
    ("congelamento", 0, "congelamento"),
    ("delta", 1, "delta"),
    ("pdr", 0, "pdr"),
    # 10.3.12 (audit 10.3.12, A1-N7): con il Congelamento in corso la scelta si segna sempre per il Congelamento, anche
    # con la VMC non ancora a Velocità 0 (prima: '', e il Rimando mandava la scelta con il Congelamento in corso)
    ("congelamento", 2, "congelamento"),
    ("delta", 0, ""),
    ("pdr", 1, ""),
    (None, 0, ""),             # nessuna allerta
])
async def test_rimando_riconosce_l_allerta(hass: HomeAssistant, allerta: str | None, letta: int, attesa: str) -> None:
    """Variabili del Rimando: l'allerta in corso che impone la sua velocità (le condizioni dei suoi trigger di memoria,
    lettura esclusa) con la VMC a quella velocità, e la memoria della velocità scelta di quell'allerta."""
    _allerta_in_corso(hass, allerta, letta)
    valori = _variabili_rimando(hass, 3)
    assert valori["allerta"] == attesa
    assert valori["memoria"] == (MEMORIE[attesa].format("3") if attesa else "")


@pytest.mark.parametrize("ostacolo", [
    "input_boolean.vmc_master_spia_velocita_2",                 # ripristino del Black-Out in attesa
    "input_boolean.vmc_master_spia_calendario_black_out",
    FASE,                                                         # riallineamento dopo un avvio in corso
    INTERFACCIA,                                                  # velocità non disponibile
])
async def test_rimando_allerta_come_i_trigger_di_memoria_ostacoli(hass: HomeAssistant, ostacolo: str) -> None:
    """Con una condizione comune dei trigger di memoria falsa (che non scatterebbero) il Rimando non segna la scelta per
    l'allerta e la rimanda come prima."""
    _allerta_in_corso(hass, "congelamento", 0)
    _imposta(hass, ostacolo, {FASE: "1", INTERFACCIA: "Non disponibile"}.get(ostacolo, "on"))
    assert _variabili_rimando(hass, 3)["allerta"] == ""


async def test_rimando_delta_non_con_una_memoria_del_congelamento(hass: HomeAssistant) -> None:
    """Come i trigger di memoria del Δ Temp.: con una memoria del Congelamento accesa il Δ non memorizza la scelta, il
    Rimando non la segna per il Δ."""
    _allerta_in_corso(hass, "delta", 1)
    assert _variabili_rimando(hass, 3)["allerta"] == "delta"
    _imposta(hass, MEMORIE["congelamento"].format("2"), "on")
    assert _variabili_rimando(hass, 3)["allerta"] == ""


def _modelli_del_segno() -> dict[str, str]:
    """I modelli del Rimando che segnano la scelta per l'allerta, aspettano la sua memoria e decidono se rimandare."""
    # 10.3.14 (audit C1-N7): non l'attesa di 1 secondo senza comandi in viaggio all'avvio
    # 10.3.15 giro 7 (G2, QC1): non la Velocità 0 scelta durante il Congelamento dopo un'altra scelta
    (blocco,) = [p for p in _rimando()["actions"] if "if" in p and "then" in p
                 and not str(p.get("alias", "")).startswith("Nessun comando dell'automazione")
                 and not str(p.get("alias", "")).startswith("Velocità 0 scelta durante il Congelamento")
                 # 10.3.15 giro 8 (g8-c3, QC1 A): il passo della Velocità 0 durante il Lim. Δ PdR dopo un'altra scelta
                 and not str(p.get("alias", "")).startswith("Velocità 0 scelta durante il Lim. Δ Punto di Rugiada")
                 # 10.3.15 giro 10 (g10-c1, G2): il passo della Velocità 0 nello stesso decimo dell'inizio del Congelamento
                 and not str(p.get("alias", "")).startswith("Velocità 0 scelta nello stesso decimo di secondo dell'inizio")
                 # 10.3.15 giro 25 (g25-d): il passo della Velocità 1 scelta prima dell'inizio del Δ Temp. (memoria subito)
                 and not str(p.get("alias", "")).startswith("Velocità 1 (la velocità del Δ Temp.) scelta prima dell'inizio")]
    # 10.3.12 (audit 10.3.12, A1-N7): tra l'attesa e il segno tolto, la nuova allerta iniziata (variabili e segno)
    (segna, attesa, _superiore, _nuovo_segno, togli) = blocco["then"]
    (condizione,) = [p for p in _rimando()["actions"] if str(p.get("alias", "")).startswith("Nessuna di queste allerte")]
    return {"se": blocco["if"][0]["value_template"], "segno": segna["data"]["value"],
            "attesa": attesa["repeat"]["until"][0]["value_template"], "ancora": togli["if"][0]["value_template"],
            "memorizzata": togli["then"][0]["data"]["value"], "rimanda": condizione["value_template"]}


@pytest.mark.parametrize("allerta", ["congelamento", "delta", "pdr"])
async def test_rimando_modelli_del_segno(hass: HomeAssistant, allerta: str) -> None:
    """I modelli del Rimando che segnano la scelta per l'allerta e aspettano la sua memoria, resi da Home Assistant e
    dal codice tradotto: segno «CODICE|ORA|FONTE|ALLERTA» solo con la memoria spenta, attesa finita con la memoria
    accesa, a fine allerta o dopo 60 giri, segno tolto («|memorizzata») solo se è ancora quello, rimando solo senza
    allerta o con l'allerta finita prima della memoria."""
    m = _modelli_del_segno()
    memoria = MEMORIE[allerta].format("3")
    # 10.3.15 giro 7 (g7-g, D-G2): la condizione del rimando guarda anche ``interruttore_spento_dopo_la_scelta``, la
    # variabile del passo prima (qui nessun interruttore spento dopo la scelta). 10.3.15 giro 21 (g21-q, DQ2 e DQ3): la
    # condizione del segno guarda anche ``indice`` e ``ts_scelta``, le variabili dell'automazione (qui la Velocità 3:
    # la Velocità 0 durante il Congelamento non si segna, tests/test_v10315_allerta_sopra_scelta_non_letta.py)
    v = {"allerta": allerta, "memoria": memoria, "trigger": {"to_state": _Stato("00003|100.0|scheda")},
         "repeat": {"index": 1}, "superiore": "", "interruttore_spento_dopo_la_scelta": False,
         "indice": 3, "ts_scelta": 100.0,
         # quattro scelte Q10 (Q10B-3): la condizione del rimando guarda anche ``velocita_1_durante_il_delta``, la
         # variabile dell'automazione (qui la Velocità 3: falsa; tests/test_q10b_rimando.py)
         "velocita_1_durante_il_delta": False}
    _allerta_in_corso(hass, allerta, IMPOSTA[allerta])
    assert _vero(hass, m["se"], v) is True
    assert _vero(hass, m["se"], {**v, "allerta": ""}) is False
    assert _rendi(hass, m["segno"], v).strip() == f"00003|100.0|scheda|{allerta}"
    assert _rendi(hass, m["memorizzata"], v).strip() == "00003|100.0|scheda|memorizzata"
    hass.states.async_set(SCELTA, f"00003|100.0|scheda|{allerta}")
    assert _vero(hass, m["ancora"], v) is True
    hass.states.async_set(SCELTA, "00002|101.0|scheda")
    assert _vero(hass, m["ancora"], v) is False
    # allerta in corso, memoria spenta: si aspetta (fino al 60° giro) e non si rimanda
    assert _vero(hass, m["attesa"], v) is False
    assert _vero(hass, m["attesa"], {**v, "repeat": {"index": 60}}) is True
    assert _vero(hass, m["rimanda"], v) is False
    assert _vero(hass, m["rimanda"], {**v, "allerta": ""}) is True
    # memoria accesa: niente segno, attesa finita, non si rimanda
    _imposta(hass, memoria, "on")
    assert _vero(hass, m["se"], v) is False
    assert _vero(hass, m["attesa"], v) is True
    assert _vero(hass, m["rimanda"], v) is False
    # allerta finita prima della memoria: attesa finita, si rimanda
    _allerta_in_corso(hass, None, IMPOSTA[allerta])
    assert _vero(hass, m["attesa"], v) is True
    assert _vero(hass, m["rimanda"], v) is True


async def _prepara_rimando(hass: HomeAssistant, allerta: str | None) -> list[str]:
    """Automazione Rimando della Scelta vera, allerta in corso e VMC alla sua velocità; comandi di velocità e lettura
    finti (la VMC finta esegue subito)."""
    chiamati: list[str] = []

    async def comando(chiamata: ServiceCall) -> None:
        chiamati.append(chiamata.service)
        hass.states.async_set(GREZZA, _ventola(SERVIZI.index(chiamata.service)))
        hass.states.async_set(MEMORIZZATA, hass.states.get(GREZZA).state)

    async def lettura(chiamata: ServiceCall) -> None:
        return

    for servizio in SERVIZI:
        registra_comando(hass, servizio, comando)  # 10.3.14 (C2-N5): risponde come lo shell_command
    hass.services.async_register("homeassistant", "update_entity", lettura)
    testi = {e.split(".", 1)[1]: {"initial": "", "max": 255} for e in (SCELTA, COMANDI)}
    assert await async_setup_component(hass, "input_text", {"input_text": testi})
    _allerta_in_corso(hass, allerta, IMPOSTA.get(allerta or "", 0))
    assert await async_setup_component(hass, "automation", {"automation": [_rimando()]})
    await hass.async_block_till_done()
    return chiamati


async def _scelta_cancellata(hass: HomeAssistant, freezer, allerta: str | None) -> str:
    """Velocità 3 premuta nella finestra Telecomando 3 s dopo un comando dell'allerta con la sua velocità, in viaggio
    verso una VMC lenta: il comando arriva dopo e la VMC resta alla velocità dell'allerta; 6 s dopo la scelta il
    Rimando ha finito di aspettare il comando in viaggio (8 s dal comando)."""
    imposta = IMPOSTA.get(allerta or "", 0)
    await hass.services.async_call("input_text", "set_value",
                                   {"entity_id": COMANDI, "value": _comandi(**{f"v{imposta}": _ora() - 3})}, blocking=True)
    scelta = f"00003|{_ora()}|scheda"
    await hass.services.async_call("input_text", "set_value", {"entity_id": SCELTA, "value": scelta}, blocking=True)
    await _avanza(hass, freezer, 6)
    return scelta


@pytest.mark.parametrize("allerta", ["congelamento", "delta", "pdr"])
async def test_rimando_automazione_vera_scelta_segnata_per_l_allerta(hass: HomeAssistant, freezer,
                                                                     allerta: str) -> None:
    """Scelta cancellata dal comando dell'allerta prima che l'allerta la veda: niente rimando alla VMC (l'allerta impone
    la sua velocità, Foglio C6, D6, F6, A27) ma la scelta segnata per l'allerta; quando l'allerta l'ha memorizzata il
    segno si toglie («memorizzata»). Prima il Rimando mandava la Velocità 3 alla VMC con l'allerta in corso."""
    chiamati = await _prepara_rimando(hass, allerta)
    scelta = await _scelta_cancellata(hass, freezer, allerta)
    assert hass.states.get(SCELTA).state == f"{scelta}|{allerta}"
    assert chiamati == []
    await _avanza(hass, freezer, 3)
    assert hass.states.get(SCELTA).state == f"{scelta}|{allerta}"   # attesa della memoria dell'allerta
    hass.states.async_set(MEMORIE[allerta].format("3"), "on")       # il trigger di memoria dell'allerta l'ha memorizzata
    await _avanza(hass, freezer, 2)
    assert hass.states.get(SCELTA).state == f"{scelta}|memorizzata"
    await _avanza(hass, freezer, 30)
    assert chiamati == []
    assert hass.states.get(GREZZA).state == _ventola(IMPOSTA[allerta])


@pytest.mark.parametrize("allerta", ["congelamento", "delta", "pdr"])
async def test_rimando_automazione_vera_scelta_gia_memorizzata(hass: HomeAssistant, freezer, allerta: str) -> None:
    """L'allerta ha già memorizzato la Velocità 3 (l'ha vista e ha riportato la VMC alla sua velocità): niente da fare,
    né rimando né segno. Prima la rimandava 8 s dopo il comando dell'allerta."""
    chiamati = await _prepara_rimando(hass, allerta)
    hass.states.async_set(MEMORIE[allerta].format("3"), "on")
    scelta = await _scelta_cancellata(hass, freezer, allerta)
    await _avanza(hass, freezer, 30)
    assert chiamati == []
    assert hass.states.get(SCELTA).state == scelta


async def test_rimando_automazione_vera_allerta_finita_prima_della_memoria(hass: HomeAssistant, freezer) -> None:
    """Il Lim. Δ PdR finisce mentre aspetta di memorizzare la scelta segnata (16 s): la scelta si rimanda a fine
    allerta, come una scelta senza allerta."""
    chiamati = await _prepara_rimando(hass, "pdr")
    scelta = await _scelta_cancellata(hass, freezer, "pdr")
    assert hass.states.get(SCELTA).state == f"{scelta}|pdr"
    await _avanza(hass, freezer, 5)
    assert chiamati == []
    _imposta(hass, CONFRONTO_PDR, "Se ne consiglia l'impiego")
    await _avanza(hass, freezer, 3)
    assert chiamati == ["vmc_master_velocita_3"]
    assert hass.states.get(SCELTA).state == f"{scelta}|memorizzata"


async def test_rimando_automazione_vera_memoria_mai_arrivata(hass: HomeAssistant, freezer) -> None:
    """Allerta ancora in corso dopo 60 s senza la memoria (il trigger di memoria non è scattato): il segno si toglie e
    la scelta non si manda alla VMC finché c'è l'allerta."""
    chiamati = await _prepara_rimando(hass, "congelamento")
    scelta = await _scelta_cancellata(hass, freezer, "congelamento")
    await _avanza(hass, freezer, 58)
    assert hass.states.get(SCELTA).state == f"{scelta}|congelamento"
    await _avanza(hass, freezer, 4)
    assert hass.states.get(SCELTA).state == f"{scelta}|memorizzata"
    await _avanza(hass, freezer, 10)
    assert chiamati == []


async def test_rimando_automazione_vera_senza_allerta_controllo(hass: HomeAssistant, freezer) -> None:
    """Controllo (A27): senza allerte la scelta cancellata dal comando in viaggio si rimanda, una volta (la VMC finta
    la esegue subito), e la scelta resta com'era."""
    chiamati = await _prepara_rimando(hass, None)
    scelta = await _scelta_cancellata(hass, freezer, None)
    await _avanza(hass, freezer, 10)
    assert chiamati == ["vmc_master_velocita_3"]
    assert hass.states.get(SCELTA).state == scelta


async def test_rimando_non_riparte_per_il_suo_segno_controllo(hass: HomeAssistant, freezer) -> None:
    """Controllo: un valore con 4 campi (il segno per l'allerta) non fa partire il Rimando."""
    assert "| length == 3" in _rimando()["conditions"][0]["value_template"]
    chiamati = await _prepara_rimando(hass, None)
    await hass.services.async_call("input_text", "set_value",
                                   {"entity_id": COMANDI, "value": _comandi(v0=_ora() - 3)}, blocking=True)
    await hass.services.async_call("input_text", "set_value",
                                   {"entity_id": SCELTA, "value": f"00003|{_ora()}|scheda|congelamento"}, blocking=True)
    await _avanza(hass, freezer, 15)
    assert chiamati == []


# ------------------------------------------------------------------ 2. A2-R1: Registro Comandi e Scelte
def test_registro_guarda_anche_le_letture_dopo_letture_fallite() -> None:
    """Il trigger della lettura non scarta più i cambi da «non disponibile» o «sconosciuto» (scarta ancora quelli
    verso). 10.3.12 (audit 10.3.12, A2-R1b): l'altro trigger di stato è la lettura fallita dopo una lettura valida
    (tests/test_v10312_audit2_registro.py)."""
    (lettura,) = [t for t in _registro()["triggers"] if t["trigger"] == "state" and t["id"] == "lettura"]
    assert lettura["entity_id"] == GREZZA and lettura["id"] == "lettura"
    assert "not_from" not in lettura and lettura["not_to"] == ["unavailable", "unknown"]


def _variabili_registro(hass: HomeAssistant, trigger: dict, letture: list[float], in_viaggio: str = "",
                        comandi: list[float] | None = None) -> dict:
    # quattro scelte Q6 (Q6C-7): ``comandi`` = le ore degli ultimi comandi dell'automazione (un comando dell'automazione
    # in viaggio ha la sua ora anche lì: il Registro le scrive tutte e due al comando senza utente; con 0 la voce in
    # viaggio è un tasto della finestra Telecomando); prima sempre 0
    variabili = {"trigger": trigger, "ora": _ora(), "comandi": list(comandi or [0.0] * 8), "letture": letture}
    if "ultima" in _registro()["variables"]:   # sulla 10.3.11 la variabile non c'è (le prove «controllo» girano anche lì)
        variabili["ultima"] = int(_rendi(hass, _registro()["variables"]["ultima"], variabili))
    # 10.3.13 (audit della 10.3.12 pubblicata, B1-N4, B1-N5, B1-N2): al posto delle ore dell'ultimo comando per velocità
    # e dell'ultima scelta (variabili ``scelta`` ed ``eseguito``) la scelta guarda i comandi e i tasti in viaggio verso la
    # VMC (``in_viaggio``, dall'aiutante, solo quelli mandati da meno di 20 s e, con la latenza nota, da meno della
    # latenza più 10 s) e il primo con la velocità letta (``spiegata``); qui resi da Home Assistant e dal motore nativo,
    # uguali
    hass.states.async_set(IN_VIAGGIO, in_viaggio)
    # 10.3.14 (correzione R1 del Registro, classe R2): anche ``tasto_non_eseguito`` (tasto della finestra Telecomando
    # ancora in viaggio e mandato da meno della latenza), se c'è
    # 10.3.15 giro 7 (G1b): ``troppo_presto`` (comandi e tasti in viaggio letti prima della latenza meno 1 secondo, che
    # non spiegano la lettura) serve a ``spiegata``; 10.3.15 giro 9 (G1b «App, App»): ``arrivo_comando_gia_letto``
    # (lettura della velocità di un comando dell'automazione già letto, dopo un'altra scelta: arrivo del comando)
    # tre scelte T1 (f3, gruppo E di g1-umid): ``latenza_su_tasto`` (latenza misurata su un tasto senza una già nota);
    # tre scelte T1 (f3, gruppo B di g1-inq): ``tasto_ripetuto`` (tasto con la velocità dell'ultima scelta che non l'ha
    # cambiata, ancora in viaggio), che serve a ``tasto_non_eseguito``
    for nome in ("latenza", "latenza_su_tasto", "in_viaggio", "troppo_presto", "spiegata", "tasto_ripetuto",
                 "tasto_non_eseguito",
                 "arrivo_comando_gia_letto"):
        if nome not in _registro()["variables"]:
            continue
        testo = _registro()["variables"][nome]
        _rendi(hass, testo, variabili)
        variabili[nome] = Template(testo, hass).async_render(variabili)
    return variabili


@pytest.mark.parametrize(("prima", "letta", "letture", "annota"), [
    ("unavailable", 3, {2: 100.0}, True),          # dopo letture fallite, diversa dall'ultima letta
    ("unknown", 3, {2: 100.0}, True),
    (None, 3, {2: 100.0}, True),                   # all'avvio (nessuno stato prima)
    (None, 3, {}, True),                           # all'avvio, nessuna lettura annotata
    ("unavailable", 2, {2: 100.0, 4: 50.0}, False),  # uguale all'ultima letta: niente da annotare
    ("unavailable", 1, {2: 100.0}, True),          # anche la Velocità 1 (l'ora della lettura serve)
])
async def test_registro_ora_delle_letture_dopo_letture_fallite(hass: HomeAssistant, prima: str | None, letta: int,
                                                               letture: dict[int, float], annota: bool) -> None:
    """L'ora della lettura si annota anche per la prima velocità letta dopo letture fallite o all'avvio, se diversa
    dall'ultima velocità letta (quella con l'ora più recente)."""
    passo = _registro()["actions"][0]
    trigger = {"id": "lettura", "from_state": None if prima is None else _Stato(prima),
               "to_state": _Stato(_ventola(letta))}
    variabili = _variabili_registro(hass, trigger, [letture.get(i, 0.0) for i in range(8)])
    assert _vero(hass, passo["if"][0]["value_template"], variabili) is annota


def _condizione_scelta_dall_app() -> str:
    # quattro scelte Q6 (FG-b): il passo con «choose» (prima c'è il ramo nuovo della scelta di prima riscritta)
    passo = next(a for a in _registro()["actions"] if "choose" in a)
    return passo["choose"][2]["conditions"][0]["value_template"]


@pytest.mark.parametrize(("prima", "letta", "fase", "interruzione_dopo_fase", "comando", "tasto", "scelta"), [
    ("unavailable", 3, "0", True, None, None, True),    # App o telecomando della VMC durante le letture fallite
    ("unavailable", 0, "0", True, None, None, True),
    ("unavailable", 7, "0", True, None, None, True),
    ("unavailable", 1, "0", True, None, None, False),   # Velocità 1: ripartenza dopo un taglio della corrente (A23)
    ("unavailable", 2, "0", True, None, None, False),   # uguale all'ultima letta
    ("unknown", 3, "0", True, None, None, False),       # sconosciuto: avvio dell'entità, non una lettura fallita
    ("unavailable", 3, "2", True, None, None, False),   # riallineamento dopo l'avvio in corso
    ("unavailable", 3, "0", False, None, None, False),  # letture fallite iniziate prima della fine del riallineamento
    ("unavailable", 3, "0", True, 15, None, False),     # comando dell'automazione di Velocità 3 15 s prima
    ("unavailable", 3, "0", True, 25, None, True),      # 25 s prima: non è più il suo
    ("unavailable", 3, "0", True, None, 10, False),     # tasto Velocità 3 della finestra Telecomando 10 s prima
    # quattro scelte Q6 (Q6C-7): il tasto Velocità 3 15 s prima è già eseguito (quattro scelte Q5, Q5A-2: con il tempo
    # della VMC non noto un tasto spiega la lettura della sua velocità solo fino a 13 s dall'invio, QC13 B; Foglio
    # Logiche A27 N.B. «UNA VELOCITA' SCELTA DALL'APP AIR GUARD O DAL TELECOMANDO DELLA VMC CONTA DAL MOMENTO IN CUI E'
    # SCELTA»): la lettura è una scelta dall'App
    ("unavailable", 3, "0", True, None, 15, True),
])
async def test_registro_scelta_dopo_letture_fallite(hass: HomeAssistant, freezer, prima: str, letta: int, fase: str,
                                                    interruzione_dopo_fase: bool, comando: int | None,
                                                    tasto: int | None, scelta: bool) -> None:
    """Prima velocità letta dopo letture fallite, diversa dall'ultima letta prima (Velocità 2): è una scelta
    dall'App Air Guard o dal telecomando della VMC, con le regole di sempre (niente comando dell'automazione o tasto
    della finestra Telecomando della stessa velocità in viaggio, mandato negli ultimi 20 s: 10.3.13; quattro scelte
    Q5, Q5A-2: il tasto, con il tempo della VMC non noto, negli ultimi 13 s), salvo la Velocità 1 e salvo le letture
    fallite iniziate prima della fine del riallineamento delle allerte dopo un avvio di Home Assistant."""
    if not interruzione_dopo_fase:
        interruzione = dt_util.utcnow()
        freezer.tick(timedelta(seconds=5))
    hass.states.async_set(FASE, fase)
    hass.states.async_set(FASE_NATIVA, fase)
    freezer.tick(timedelta(seconds=5))
    if interruzione_dopo_fase:
        interruzione = dt_util.utcnow()
    freezer.tick(timedelta(seconds=30))
    trigger = {"id": "lettura", "from_state": State(GREZZA, prima, last_changed=interruzione),
               "to_state": State(GREZZA, _ventola(letta))}
    # 10.3.13: il comando o il tasto della stessa velocità è in viaggio verso la VMC (se mandato da meno di 20 s)
    in_viaggio = "".join(f"|{letta}@{round(_ora() - s, 1)}" for s in (comando, tasto) if s is not None)
    # quattro scelte Q6 (Q6C-7): il comando dell'automazione ha la sua ora anche negli ultimi comandi dell'automazione
    # (prima 0: per il Registro era un tasto, che dalla Q5A-2 oltre 13 s non spiega più la lettura)
    comandi = [0.0] * 8
    if comando is not None:
        comandi[letta] = round(_ora() - comando, 1)
    variabili = _variabili_registro(hass, trigger, [0.0, 0.0, _ora() - 40, 0.0, 0.0, 0.0, 0.0, 0.0], in_viaggio,
                                    comandi)
    assert _vero(hass, _condizione_scelta_dall_app(), variabili) is scelta


async def test_registro_scelta_tra_due_letture_valide_controllo(hass: HomeAssistant) -> None:
    """Controllo: tra due letture valide le regole non cambiano (scelta se nessun comando o tasto recente)."""
    hass.states.async_set(FASE, "0")
    trigger = {"id": "lettura", "from_state": State(GREZZA, _ventola(2)), "to_state": State(GREZZA, _ventola(4))}
    variabili = _variabili_registro(hass, trigger, [0.0, 0.0, _ora() - 40, 0.0, 0.0, 0.0, 0.0, 0.0])
    assert _vero(hass, _condizione_scelta_dall_app(), variabili) is True
    # 10.3.13: comando di Velocità 4 mandato 5 s prima, in viaggio
    variabili = _variabili_registro(hass, trigger, [0.0, 0.0, _ora() - 40, 0.0, 0.0, 0.0, 0.0, 0.0],
                                    f"|4@{round(_ora() - 5, 1)}")
    assert _vero(hass, _condizione_scelta_dall_app(), variabili) is False


async def _prepara_registro(hass: HomeAssistant, freezer, fase_prima: bool = True) -> None:
    """Automazione Registro Comandi e Scelte vera; letture valide a Velocità 4 e poi a Velocità 2 (riallineamento
    finito)."""
    testi = {e.split(".", 1)[1]: {"initial": "", "max": 255} for e in (SCELTA, COMANDI, LETTURE, IN_VIAGGIO)}
    assert await async_setup_component(hass, "input_text", {"input_text": testi})
    if fase_prima:
        hass.states.async_set(FASE, "0")
        freezer.tick(timedelta(seconds=1))
    assert await async_setup_component(hass, "automation", {"automation": [_registro()]})
    await hass.async_block_till_done()
    hass.states.async_set(GREZZA, _ventola(4))
    await hass.async_block_till_done()
    freezer.tick(timedelta(seconds=5))
    # la Velocità 2 è un comando dell'automazione (non una scelta); 10.3.13: il comando passa dal Registro (entra fra
    # quelli in viaggio verso la VMC) e la VMC lo esegue mezzo secondo dopo
    hass.bus.async_fire("call_service", {"domain": "shell_command", "service": "vmc_master_velocita_2",
                                         "service_data": {}})
    await hass.async_block_till_done()
    freezer.tick(timedelta(seconds=0.5))
    hass.states.async_set(GREZZA, _ventola(2))
    await hass.async_block_till_done()
    assert hass.states.get(LETTURE).state.split("|")[2] != "0.0"
    assert hass.states.get(SCELTA).state == ""


async def _lettura_fallita_poi(hass: HomeAssistant, freezer, codice: int) -> None:
    freezer.tick(timedelta(seconds=5))
    hass.states.async_set(GREZZA, "unavailable")
    await hass.async_block_till_done()
    freezer.tick(timedelta(seconds=30))
    hass.states.async_set(GREZZA, _ventola(codice))
    await hass.async_block_till_done()


async def test_registro_automazione_vera_scelta_durante_le_letture_fallite(hass: HomeAssistant, freezer) -> None:
    """Velocità 3 scelta dall'App mentre la lettura falliva: alla prima lettura buona è la scelta dell'utente (il
    Rimando della Scelta e l'attesa dei comandi in viaggio la conoscono) e la sua ora è annotata."""
    await _prepara_registro(hass, freezer)
    await _lettura_fallita_poi(hass, freezer, 3)
    codice, ora, origine = hass.states.get(SCELTA).state.split("|")
    assert (codice, origine) == ("00003", "lettura") and float(ora) == _ora()
    assert float(hass.states.get(LETTURE).state.split("|")[3]) == _ora()


@pytest.mark.parametrize("codice", [1, 2])
async def test_registro_automazione_vera_ripartenza_o_stessa_velocita_controllo(hass: HomeAssistant, freezer,
                                                                                codice: int) -> None:
    """Controllo: Velocità 1 dopo letture fallite (la VMC riparte da sola dopo un taglio della corrente) o la stessa
    velocità di prima: nessuna scelta."""
    await _prepara_registro(hass, freezer)
    await _lettura_fallita_poi(hass, freezer, codice)
    assert hass.states.get(SCELTA).state == ""


async def test_registro_automazione_vera_avvio_di_home_assistant_controllo(hass: HomeAssistant, freezer) -> None:
    """Controllo: lettura fallita già all'avvio (prima della fine del riallineamento delle allerte): la prima lettura
    buona non è una scelta."""
    await _prepara_registro(hass, freezer, fase_prima=False)
    freezer.tick(timedelta(seconds=5))
    hass.states.async_set(GREZZA, "unavailable")
    await hass.async_block_till_done()
    freezer.tick(timedelta(seconds=5))
    hass.states.async_set(FASE, "1")
    freezer.tick(timedelta(seconds=5))
    hass.states.async_set(FASE, "0")
    freezer.tick(timedelta(seconds=5))
    hass.states.async_set(GREZZA, _ventola(3))
    await hass.async_block_till_done()
    assert hass.states.get(SCELTA).state == ""


# ------------------------------------------------------------------ 3. A2-N1: Letture Ravvicinate
@pytest.mark.parametrize(("ping", "lettura", "utente", "parte"), [
    ("OFF-Line", _ventola(2), None, True),       # VMC tornata: velocità leggibile prima del Ping
    ("ON-Line", _ventola(2), None, True),
    ("ON-Line", "unavailable", None, True),
    ("OFF-Line", "unavailable", None, False),
    ("OFF-Line", "unknown", None, False),
    ("OFF-Line", _ventola(2), "utente", False),  # tasto della finestra Telecomando: Home Assistant lo vede subito
])
async def test_letture_ravvicinate_con_la_velocita_leggibile(hass: HomeAssistant, ping: str, lettura: str,
                                                            utente: str | None, parte: bool) -> None:
    """Le letture partono e continuano con la VMC ON-Line o con la velocità leggibile; si fermano con la VMC
    OFF-Line e la velocità non leggibile, o dopo 7 letture."""
    letture = _letture_ravvicinate()
    hass.states.async_set(IP, ping)
    hass.states.async_set(GREZZA, lettura)
    trigger = {"event": {"context": {"user_id": utente}}}
    assert _vero(hass, letture["conditions"][0]["value_template"], {"trigger": trigger}) is parte
    ciclo = letture["actions"][0]["repeat"]["while"][0]["value_template"]
    assert _vero(hass, ciclo, {"repeat": {"index": 7}}) is (utente is not None or parte)
    assert _vero(hass, ciclo, {"repeat": {"index": 8}}) is False


async def test_letture_ravvicinate_automazione_vera_vmc_vista_off_line(hass: HomeAssistant, freezer) -> None:
    """Comando dell'automazione con la VMC vista OFF-Line dal Ping ma la velocità già leggibile: 7 letture, una al
    secondo (prima nessuna)."""
    lette: list[float] = []

    async def comando(chiamata: ServiceCall) -> None:
        return

    async def lettura(chiamata: ServiceCall) -> None:
        lette.append(dt_util.utcnow().timestamp())

    for servizio in SERVIZI:
        registra_comando(hass, servizio, comando)  # 10.3.14 (C2-N5): risponde come lo shell_command
    hass.services.async_register("homeassistant", "update_entity", lettura)
    hass.states.async_set(IP, "OFF-Line")
    hass.states.async_set(GREZZA, _ventola(2))
    assert await async_setup_component(hass, "automation", {"automation": [_letture_ravvicinate()]})
    await hass.async_block_till_done()
    inizio = dt_util.utcnow().timestamp()
    await hass.services.async_call("shell_command", "vmc_master_velocita_3", {}, blocking=True)
    await _avanza(hass, freezer, 10)
    assert [round(t - inizio) for t in lette] == [1, 2, 3, 4, 5, 6, 7]


# ------------------------------------------------------------------ testi
def test_descrizioni_aggiornate() -> None:
    """Le descrizioni delle automazioni dicono il comportamento nuovo."""
    assert "la prima velocità letta dopo letture fallite" in _registro()["description"]
    assert "salvo la Velocità 1" in _registro()["description"]
    # 10.3.12 (audit 10.3.12, A1-N7): il Congelamento in corso conta sempre, il Δ Temp. e il Lim. Δ PdR con la VMC alla
    # loro velocità; la nuova allerta iniziata durante l'attesa e la ripetizione fermata
    assert ("Non rimanda nemmeno con il Congelamento in corso, o con il Δ Temp. o il Lim. Δ Punto di Rugiada in corso e "
            "la VMC alla loro velocità") in _rimando()["description"]
    assert "la segna per la nuova allerta" in _rimando()["description"]
    assert "Smette di rimandare la scelta anche se inizia il Congelamento o il Δ Temp." in _rimando()["description"]
    assert "con la sua velocità leggibile" in _letture_ravvicinate()["description"]
