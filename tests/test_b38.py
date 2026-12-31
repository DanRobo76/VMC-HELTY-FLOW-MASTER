"""Prove della 9.0.0b38: velocità scelta dall'utente persa per i tempi di lettura o di esecuzione della VMC.

Classe del difetto (segnalazione del 22-11-2026: Velocità 0 premuta negli ultimi secondi dei 16 Secondi del Lim. Δ PdR,
VMC ferma ma «Velocità Registrata» Velocità 2): Home Assistant legge la velocità ogni 5 Secondi, quindi allo scadere di
un'attesa (trigger template con «for») la guardia «Evento ancora valido» poteva rivalutare il trigger con una lettura
vecchia. Correzioni:
- A: prima della guardia la velocità si rilegge; se l'ultimo comando mandato alla VMC (tasto della finestra Telecomando o comando dell'automazione) non è ancora stato letto dopo l'invio si rilegge ogni 2 Secondi finché la VMC
  lo esegue (al massimo 12 Secondi dall'invio);
- B: «VMC Master - Registro Comandi e Scelte» annota le scelte dell'utente, l'ora dei comandi dell'automazione e l'ora
  in cui la lettura passa a ogni velocità;
- C: «VMC Master - Rimando della Scelta» rimanda la scelta cancellata da un comando dell'automazione in viaggio;
- D: «VMC Master - Letture Ravvicinate» dopo ogni comando dell'automazione legge la velocità ogni secondo per 7 Secondi,
  così una scelta dall'App Air Guard o dal telecomando della VMC che dura pochi secondi viene vista e rimandata.
La verifica dinamica (HA vero, VMC simulata veloce e lenta) è nel simulatore (famiglia R e famiglie W/V)."""

from __future__ import annotations

import json
import re
from functools import lru_cache
from pathlib import Path

from homeassistant.core import HomeAssistant
from homeassistant.helpers.template import Template, result_as_boolean
from homeassistant.util import dt as dt_util
from homeassistant.util import yaml as hay

from tests.versioni import almeno

PKG = Path(__file__).resolve().parents[1] / "custom_components" / "vmc_master" / "package"
GREZZA = "sensor.vmc_master_status_ventola"
SCELTA = "input_text.vmc_master_ultima_scelta_utente"
COMANDI = "input_text.vmc_master_ultimi_comandi_automazione"
LETTURE = "input_text.vmc_master_ultime_letture_velocita"
REGISTRO = "automation.vmc_master_registro_comandi_e_scelte"
RIMANDO = "automation.vmc_master_rimando_della_scelta"
LETTURE_RAVVICINATE = "automation.vmc_master_letture_ravvicinate"
CODICI = ["00000", "00001", "00002", "00003", "00004", "00005", "00006", "00007"]


def _testo(nome: str) -> str:
    return (PKG / nome).read_text(encoding="utf-8").replace("\r\n", "\n")


@lru_cache
def _automazione() -> dict:
    return hay.load_yaml(str(PKG / "vmc_master_automazione.txt"))


@lru_cache
def _package() -> dict:
    return hay.load_yaml(str(PKG / "vmc_master.yaml"))


def _auto(alias: str) -> dict:
    return next(a for a in _package()["automation"] if a["alias"] == alias)


@lru_cache
def _servizi_velocita() -> dict[str, int]:
    """Tutti gli shell_command che mandano una velocità alla VMC (VMWH000000<n>) con il loro codice n."""
    servizi = {}
    for nome, comando in _package()["shell_command"].items():
        trovato = re.search(r"VMWH000000(\d)\\n", str(comando))
        if trovato:
            servizi[nome] = int(trovato.group(1))
    return servizi


# ------------------------------------------------------------------ versioni
def test_versioni_b38() -> None:
    """Automazione, scheda e manifest cambiano nella b38 (dalla b39 possono avere una versione successiva); gli script
    .sh no."""
    for nome, titolo in (("vmc_master_automazione.txt", "AUTOMAZIONE"),
                         ("vmc_master_scheda_manuale_interfaccia.txt", "SCHEDA MANUALE INTERFACCIA")):
        # dalla 10.3.1 l'automazione puo' avere la VER. di una versione stabile (senza «b»)
        trovata = re.search(titolo + r" VMC HELTY FLOW PLUS RELEASE \[VER\. ([0-9][0-9.b]*)\]", _testo(nome)[:2000])
        assert trovata and almeno(trovata.group(1), "9.0.0b38"), nome
    manifest = json.loads((PKG.parent / "manifest.json").read_text(encoding="utf-8"))
    assert almeno(manifest["version"], "9.0.0b38")
    assert "RELEASE [VER. 9.0.0b31]" in _testo("vmc_master_script_cambio_ip.sh")[:1000]
    assert "RELEASE [VER. 9.0.0b32]" in _testo("vmc_master_script_cambio_nome.sh")[:1000]


# ------------------------------------------------------------------ A: rilettura prima della guardia (tutta la classe)
def test_rilettura_prima_della_guardia_per_tutte_le_attese() -> None:
    """La rilettura è la prima azione e vale per OGNI trigger template con «for» (136, di cui 126 sulla velocità):
    la condizione non elenca trigger, quindi un'attesa nuova è coperta senza modifiche; subito dopo c'è la guardia.
    Quattro scelte Q2 (D2): fra la rilettura e la guardia l'annotazione della decisione dell'evento allo scadere
    (input_text.vmc_master_evento_allo_scadere); nella rilettura, dopo la variabile del punto QC5, l'annotazione
    dell'evento con la decisione non ancora presa."""
    azioni = _automazione()["actions"]
    rilettura, decisione, guardia = azioni[0], azioni[1], azioni[2]
    assert rilettura["alias"].startswith("Rilettura della velocità allo scadere di un'attesa")
    assert decisione["alias"].startswith("Evento allo scadere dell'attesa, decisione presa adesso")
    assert decisione["then"][0]["target"]["entity_id"] == "input_text.vmc_master_evento_allo_scadere"
    assert guardia["alias"].startswith("Evento ancora valido")
    condizione = rilettura["if"][0]["value_template"]
    assert "trigger.platform == 'template' and trigger.for is not none" in condizione
    # 10.3.15 giro 5 (QB11): l'unica eccezione è il trigger «Umidità finita con Inquinanti in corso» senza Inquinanti in
    # corso, che scade con «Spia Umidità OFF» e non fa nulla (niente rilettura in più a fine Umidità)
    assert condizione.count("trigger.id") == 1
    assert "and not (trigger.id == 'umidita_off_con_inquinanti_partenza_velocita_0' and not (" in condizione
    assert "ON-Line" in condizione
    # 10.3.15 giro 9: il primo passo è la variabile del punto QC5 («qc5_ora_dello_scadere»), poi la rilettura
    assert "qc5_ora_dello_scadere" in rilettura["then"][0]["variables"]
    annota = rilettura["then"][1]
    assert annota["action"] == "input_text.set_value"
    assert annota["target"]["entity_id"] == "input_text.vmc_master_evento_allo_scadere"
    assert "|0|" in annota["data"]["value"]  # decisione non ancora presa
    passi = rilettura["then"][2:]
    assert passi[0]["action"] == "homeassistant.update_entity" and passi[0]["target"]["entity_id"] == GREZZA
    # 10.3.15 giro 12 (QC5 A): fra la rilettura immediata e il ciclo la «velocità allo scadere» (variabili)
    assert "qc5_velocita_allo_scadere" in passi[1]["variables"]
    ciclo = passi[2]["repeat"]
    attesa = ciclo["while"][0]["value_template"]
    for pezzo in ("repeat.index <= 6", "scelta[2] == 'scheda'", "< 12", SCELTA, COMANDI, LETTURE,
                  "('0000' ~ ns.i) != letta", "r[ns.i] < ns.ts"):
        assert pezzo in attesa, pezzo
    # quattro scelte Q10 (Q10A-6): a ogni giro la velocità letta (variabili), l'attesa di una lettura nuova (al più 2 s) e
    # la rilettura solo senza una lettura nuova; PRIMA un ritardo fisso di 2 s e la rilettura
    assert "qc5_codice_al_giro" in ciclo["sequence"][0]["variables"]
    assert "qc5_codice_al_giro" in ciclo["sequence"][1]["wait_template"]
    # quattro scelte Q10 (Q10U-6): l'attesa del giro dura al più 2 s e non oltre 12 s dall'invio del comando o del tasto
    # aspettato (variabile «qc5_secondi_al_giro», tests/test_q10u_6_attesa_non_oltre_12_secondi.py); PRIMA 2 s fissi
    # (timeout {"seconds": 2})
    assert "qc5_secondi_al_giro" in ciclo["sequence"][0]["variables"]
    assert ciclo["sequence"][1]["timeout"] == "{{ qc5_secondi_al_giro }}" and ciclo["sequence"][1]["continue_on_timeout"] is True
    assert ciclo["sequence"][2]["if"][0]["value_template"] == "{{ not wait.completed }}"
    assert ciclo["sequence"][2]["then"][0]["action"] == "homeassistant.update_entity"
    assert "sensor.vmc_master_status_ventola_memorizzata" in passi[3]["wait_template"]
    assert passi[3]["timeout"]["seconds"] == 2 and passi[3]["continue_on_timeout"] is True
    # 10.3.15 giro 12 (QC5 A): alla fine la velocità con cui decide l'avvio (vuota senza rilettura)
    assert "qc5_lettura_dell_evento" in passi[4]["variables"]
    assert rilettura["else"][0]["variables"] == {"qc5_lettura_dell_evento": ""}
    # ogni trigger template con «for» ha la sua copia nella guardia, che la rilettura precede
    con_for = [t for t in _automazione()["triggers"] if t.get("trigger") == "template" and "for" in t]
    # 10.3.15 giro 9 (g9-d, D_SCELTA_FREE): +4, i trigger gemelli dei 4 avvisi della Free (stesso id e stessa attesa:
    # la Free scelta dalla finestra Telecomando con il comando dell'avviso in viaggio), coperti come gli altri
    assert len(con_for) == 136
    assert sum("status_ventola_lettura_codice_interpretato" in t["value_template"] for t in con_for) == 126
    for t in con_for:
        assert f"trigger.id == '{t['id']}'" in guardia["value_template"], t["id"]


# ------------------------------------------------------------------ B: registro dei comandi e delle scelte
def test_registro_copre_tutti_i_comandi_di_velocita() -> None:
    """Un trigger per OGNI shell_command di velocità (VMWH000000<n>), con il codice giusto nella mappa."""
    servizi = _servizi_velocita()
    assert sorted(servizi.values()) == list(range(8))
    registro = _auto("VMC Master - Registro Comandi e Scelte")
    assert registro["mode"] == "queued"
    eventi = [t for t in registro["triggers"] if t["trigger"] == "event"]
    assert sorted(t["event_data"]["service"] for t in eventi) == sorted(servizi)
    assert all(t["event_type"] == "call_service" and t["event_data"]["domain"] == "shell_command"
               and t["id"] == "comando" for t in eventi)
    # 10.3.12 (audit 10.3.12, A2-R1b): l'altro trigger di stato è la lettura fallita dopo una lettura valida
    (lettura,) = [t for t in registro["triggers"] if t["trigger"] == "state" and t["id"] == "lettura"]
    assert lettura["entity_id"] == GREZZA
    # dalla 10.3.12 anche i cambi da «non disponibile» (prima velocità letta dopo letture fallite, A2-R1)
    assert "not_from" not in lettura and lettura["not_to"] == ["unavailable", "unknown"]
    mappa = eval(re.search(r"\{\{ (\{.*\}) \}\}", registro["variables"]["codici"]).group(1))  # noqa: S307
    assert mappa == servizi


def test_rimando_usa_gli_stessi_servizi() -> None:
    """Il servizio rimandato per il codice n è lo shell_command che manda VMWH000000<n>."""
    rimando = _auto("VMC Master - Rimando della Scelta")
    assert rimando["mode"] == "restart"
    assert rimando["triggers"] == [{"trigger": "state", "entity_id": SCELTA}]
    elenco = eval(re.search(r"\{\{ (\[.*\]) \}\}", rimando["variables"]["servizi"]).group(1))  # noqa: S307
    assert [_servizi_velocita()[s.split(".", 1)[1]] for s in elenco] == list(range(8))
    ciclo = rimando["actions"][-1]["repeat"]
    # 10.3.14 (Foglio A27, giro di 4,05 s): il primo passo del giro memorizza l'ora dell'invio, poi il comando
    assert "ora_invio_comando" in ciclo["sequence"][0]["variables"]
    assert ciclo["sequence"][1]["action"] == "{{ servizi[indice] }}"
    fine = ciclo["until"][0]["value_template"]
    for pezzo in ("== codice", "binary_sensor.vmc_master_black_out_rilevato", "ON-Line", "ns.nuovo",
                  "repeat.index >= 5"):
        assert pezzo in fine, pezzo


def test_nuove_entita_nelle_copie_gemelle() -> None:
    """Helper e automazioni nuove: esclusi dal recorder, nello script e nel pannello «Pulisci cronologia», icona
    mdi:hvac per le automazioni; descrizioni senza entity_id, IP, 'vmc_master_clona_' e «master» minuscolo."""
    pkg = _package()
    testo = _testo("vmc_master.yaml")
    scheda = _testo("vmc_master_scheda_manuale_interfaccia.txt")
    escluse = pkg["recorder"]["exclude"]["entities"]
    pulizia = next(s for s in pkg["script"].values() if s.get("alias") == "VMC Master - Pulisci cronologia Entità")
    da_pulire = pulizia["sequence"][0]["data"]["entity_id"]
    elenco = scheda[scheda.index("{%- set elenco = [") :]
    elenco = elenco[: elenco.index("] -%}")]
    for entita in (SCELTA, COMANDI, LETTURE, REGISTRO, RIMANDO, LETTURE_RAVVICINATE):
        assert entita in escluse and entita in da_pulire and f"'{entita}'" in elenco, entita
    for nome in ("vmc_master_ultima_scelta_utente", "vmc_master_ultimi_comandi_automazione",
                 "vmc_master_ultime_letture_velocita"):
        helper = pkg["input_text"][nome]
        assert helper["initial"] == "" and helper["max"] == 255
    for entita in (REGISTRO, RIMANDO, LETTURE_RAVVICINATE):
        assert pkg["homeassistant"]["customize"][entita]["icon"] == "mdi:hvac"
    for alias in ("VMC Master - Registro Comandi e Scelte", "VMC Master - Rimando della Scelta",
                  "VMC Master - Letture Ravvicinate"):
        descrizione = _auto(alias)["description"]
        assert not re.search(r"\b[a-z_]+\.vmc_[a-z0-9_]+", descrizione), alias
        assert "vmc_master_clona_" not in descrizione and not re.search(r"\d+\.\d+\.\d+\.\d+", descrizione)
        assert not re.search(r"\bmaster\b", descrizione), alias
    assert testo.count('alias: "VMC Master - Registro Comandi e Scelte"') == 1
    assert testo.count('alias: "VMC Master - Rimando della Scelta"') == 1
    assert testo.count('alias: "VMC Master - Letture Ravvicinate"') == 1


# ------------------------------------------------------------------ D: letture ravvicinate dopo un comando
def test_letture_ravvicinate_dopo_ogni_comando_dell_automazione() -> None:
    """Un trigger per OGNI shell_command di velocità; solo i comandi senza utente (dell'automazione) con la VMC ON-Line
    (dalla 10.3.12 anche con la velocità leggibile); 7 letture, una al secondo, interrotte se la VMC va OFF-Line (dalla
    10.3.12 con la velocità non leggibile); dalla Q10 (Q10A-1) ogni comando ha le sue 7 letture (parallel), prima un
    nuovo comando faceva ripartire le letture (restart)."""
    letture = _auto("VMC Master - Letture Ravvicinate")
    assert letture["mode"] == "parallel"
    eventi = letture["triggers"]
    assert sorted(t["event_data"]["service"] for t in eventi) == sorted(_servizi_velocita())
    assert all(t["trigger"] == "event" and t["event_type"] == "call_service"
               and t["event_data"]["domain"] == "shell_command" for t in eventi)
    condizione = letture["conditions"][0]["value_template"]
    assert "trigger.event.context.user_id is none" in condizione and "ON-Line" in condizione
    (azione,) = letture["actions"]
    ciclo = azione["repeat"]
    assert "repeat.index <= 7" in ciclo["while"][0]["value_template"]
    assert "ON-Line" in ciclo["while"][0]["value_template"]
    assert ciclo["sequence"][0]["delay"]["seconds"] == 1
    lettura = ciclo["sequence"][1]
    assert lettura["action"] == "homeassistant.update_entity" and lettura["target"]["entity_id"] == GREZZA
    assert lettura["continue_on_error"] is True


# ------------------------------------------------------------------ B e C: le regole dei template
async def test_registro_scelta_dall_app(hass: HomeAssistant) -> None:
    """Una lettura che cambia è una scelta dall'App solo senza un comando dell'automazione con quella velocità negli
    ultimi 20 Secondi e senza un tasto della finestra Telecomando con quella velocità negli ultimi 20 Secondi
    (10.3.13, audit della 10.3.12 pubblicata: ancora in viaggio verso la VMC; i casi con comandi già eseguiti sono in
    tests/test_v10313_registro.py). Quattro scelte Q6 (Q6C-6): con il tempo della VMC non noto un tasto della finestra
    Telecomando spiega la lettura della sua velocità solo fino a 13 secondi dall'invio (quattro scelte Q5, Q5A-2: per
    Home Assistant un tasto è in viaggio al più 13 secondi, 8 per l'arrivo più 5 fra due letture, QC13 B; Foglio Logiche
    A27 N.B. «UNA VELOCITA' SCELTA DALL'APP AIR GUARD O DAL TELECOMANDO DELLA VMC CONTA DAL MOMENTO IN CUI E' SCELTA»);
    un comando dell'automazione (la sua ora anche negli ultimi comandi dell'automazione) fino a 20 secondi."""
    registro = _auto("VMC Master - Registro Comandi e Scelte")
    # quattro scelte Q6 (FG-b): il passo con «choose» (prima c'è il ramo nuovo della scelta di prima riscritta)
    passo = next(a for a in registro["actions"] if "choose" in a)
    condizione = Template(passo["choose"][2]["conditions"][0]["value_template"], hass)

    class Stato:
        def __init__(self, s: str) -> None:
            self.state = s

    def scelta_app(da: str, a: str, in_viaggio: str = "", comandi: str = "") -> bool:
        trigger = {"id": "lettura", "from_state": Stato(f"VMGH,{da},0"), "to_state": Stato(f"VMGH,{a},0")}
        # 10.3.13: i comandi e i tasti in viaggio verso la VMC («VELOCITA'@ORA», dall'aiutante) e il primo con la
        # velocità letta
        hass.states.async_set("input_text.vmc_master_comandi_in_viaggio", in_viaggio)
        # quattro scelte Q6 (Q6C-6): un comando dell'automazione in viaggio ha la sua ora anche negli ultimi comandi
        # dell'automazione (il Registro le scrive tutte e due al comando senza utente); senza, è un tasto
        hass.states.async_set(COMANDI, comandi)
        variabili = {"trigger": trigger, "ora": 1000.0}
        # quattro scelte Q6 (Q6C-6): tutte le variabili del Registro nel loro ordine, come Home Assistant (salvo «ora»,
        # fissata): «spiegata» usa anche «comandi», «letture», «ultima», «latenza_su_tasto» e «troppo_presto», resi prima
        # di lei (quattro scelte Q5, Q5A-2: «comandi» anche fuori dal giro sulle letture); prima solo «latenza»,
        # «in_viaggio» e «spiegata», con le altre non definite (UndefinedError: 'comandi' is undefined)
        for nome, testo in registro["variables"].items():
            if nome != "ora":
                variabili[nome] = Template(str(testo), hass).async_render(variabili)
        return result_as_boolean(condizione.async_render(variabili))

    assert scelta_app("00002", "00004") is True
    assert scelta_app("00002", "00002") is False  # codice uguale
    # comando dell'automazione di Velocità 4 15 s prima: è il suo
    assert scelta_app("00002", "00004", "|4@985.0", "0|0|0|0|985.0|0|0|0") is False
    # quattro scelte Q6 (Q6C-6): tasto di Velocità 4 12,9 s prima: è il suo; 15 s prima è già eseguito (Q5A-2: oltre 13 s
    # un tasto non spiega più la lettura della sua velocità) e la lettura è una scelta dall'App; prima il tasto di 15 s
    # prima la spiegava come un comando (fino a 20 s)
    assert scelta_app("00002", "00004", "|4@987.1") is False
    assert scelta_app("00002", "00004", "|4@985.0") is True
    assert scelta_app("00002", "00004", "|4@980.0", "0|0|0|0|980.0|0|0|0") is True  # 20 s prima: non è più il suo
    assert scelta_app("00002", "00004", "|3@990.0", "0|0|0|990.0|0|0|0|0") is True  # in viaggio solo un'altra velocità


async def test_rimando_comandi_in_viaggio(hass: HomeAssistant) -> None:
    """In viaggio: comandi dell'automazione con un'altra velocità mandati fino a 8 s prima della scelta dalla scheda
    (13 s prima della lettura per l'App), non dopo la scelta."""
    rimando = _auto("VMC Master - Rimando della Scelta")
    modello = Template(rimando["variables"]["in_viaggio"], hass)

    class Stato:
        def __init__(self, s: str) -> None:
            self.state = s

    def in_viaggio(comandi: list[float], scelta: str) -> list[int]:
        hass.states.async_set(COMANDI, "|".join(str(c) for c in comandi))
        codice, ts, _ = scelta.split("|")
        return modello.async_render({"trigger": {"to_state": Stato(scelta)}, "indice": int(codice),
                                     "ts_scelta": float(ts)})

    comandi = [0.0] * 8
    comandi[2] = 995.0
    assert in_viaggio(comandi, "00004|1000.0|scheda") == [2]
    assert in_viaggio(comandi, "00002|1000.0|scheda") == []  # stessa velocità della scelta
    comandi[2] = 991.0
    assert in_viaggio(comandi, "00004|1000.0|scheda") == []  # 9 s prima: già eseguito
    assert in_viaggio(comandi, "00004|1000.0|lettura") == [2]  # App: fino a 13 s prima della lettura
    comandi[2] = 1001.0
    assert in_viaggio(comandi, "00004|1000.0|scheda") == []  # mandato dopo la scelta: decisione dell'automazione


async def test_rilettura_aspetta_solo_un_comando_in_viaggio(hass: HomeAssistant) -> None:
    """Si aspetta solo se l'ultimo comando (dell'automazione o un tasto della finestra Telecomando) è diverso dalla lettura, mandato da
    meno di 12 s e non ancora letto dopo l'invio; un comando già letto e poi cambiato dall'App non fa aspettare."""
    # quattro scelte Q2 (D2): il ciclo è il quinto passo (dopo l'annotazione dell'evento allo scadere)
    attesa = Template(_automazione()["actions"][0]["then"][4]["repeat"]["while"][0]["value_template"], hass)
    ora = dt_util.utcnow().timestamp()

    def aspetta(lettura: str, comandi: dict[int, float], letture: dict[int, float], scelta: str = "") -> bool:
        hass.states.async_set("sensor.vmc_master_status_ip_interfaccia", "ON-Line")
        hass.states.async_set(GREZZA, f"VMGH,{lettura},0")
        hass.states.async_set(COMANDI, "|".join(str(comandi.get(i, 0.0)) for i in range(8)))
        hass.states.async_set(LETTURE, "|".join(str(letture.get(i, 0.0)) for i in range(8)))
        hass.states.async_set(SCELTA, scelta)
        return result_as_boolean(attesa.async_render({"repeat": {"index": 1}}))

    assert aspetta("00002", {4: ora - 5}, {2: ora - 30, 4: ora - 60}) is True  # V4 in viaggio da 5 s
    assert aspetta("00004", {4: ora - 5}, {4: ora - 1}) is False  # già eseguito
    assert aspetta("00002", {4: ora - 5}, {4: ora - 4}) is False  # eseguito e poi cambiato dall'App
    assert aspetta("00002", {4: ora - 13}, {}) is False  # oltre 12 s dall'invio
    assert aspetta("00002", {}, {}, f"00000|{ora - 2}|scheda") is True  # tasto della finestra Telecomando in viaggio
    assert aspetta("00002", {}, {}, f"00000|{ora - 2}|lettura") is False  # scelta dall'App: già eseguita
    assert aspetta("00002", {4: ora - 1}, {}, f"00000|{ora - 2}|scheda") is True  # l'ultimo è il comando V4
    hass.states.async_set("sensor.vmc_master_status_ip_interfaccia", "OFF-Line")
    assert result_as_boolean(attesa.async_render({"repeat": {"index": 1}})) is False


async def test_registro_ora_delle_letture(hass: HomeAssistant) -> None:
    """Ogni cambio della lettura annota l'ora per la nuova velocità."""
    registro = _auto("VMC Master - Registro Comandi e Scelte")
    passo = registro["actions"][0]
    condizione = Template(passo["if"][0]["value_template"], hass)
    valore = Template(passo["then"][0]["data"]["value"], hass)

    class Stato:
        def __init__(self, s: str) -> None:
            self.state = s

    trigger = {"id": "lettura", "from_state": Stato("VMGH,00002,0"), "to_state": Stato("VMGH,00004,0")}
    assert result_as_boolean(condizione.async_render({"trigger": trigger})) is True
    assert valore.async_render({"trigger": trigger, "ora": 1000.5, "letture": [1.0] * 8},
                               parse_result=False) == "1.0|1.0|1.0|1.0|1000.5|1.0|1.0|1.0"
    uguale = {"id": "lettura", "from_state": Stato("VMGH,00004,1"), "to_state": Stato("VMGH,00004,0")}
    assert result_as_boolean(condizione.async_render({"trigger": uguale})) is False
