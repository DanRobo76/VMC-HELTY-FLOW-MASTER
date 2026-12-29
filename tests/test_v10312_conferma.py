"""10.3.12: cicli di conferma dei comandi (audit della 10.3.11, rilievi A1-R2 e A2-R2).

- A1-R2 (Foglio A27 «SE NEL FRATTEMPO SI SCEGLIE UN'ALTRA VELOCITA' (TELECOMANDO, SCHEDA O APP) LA RIPETIZIONE SI
  INTERROMPE», voce 17 «la ripetizione si interrompe e la scelta viene rispettata»): il controllo di fine giro («until»)
  considerava fermato dall'utente solo un cambio verso una velocità diversa da quella di prima del comando
  (vel_prima_del_comando). Scegliendo proprio quella velocità (anche dalla finestra Telecomando, già registrata dal
  Registro Comandi e Scelte) il comando veniva rimandato circa 1 s dopo la scelta. Ora ogni ciclo memorizza anche l'ora
  del comando (ora_prima_del_comando, come l'ora del Registro: secondi con un decimale) e si ferma anche quando, dopo
  quell'ora, è stata registrata una scelta dell'utente, qualunque velocità (SCELTA).
  10.3.12 (audit 10.3.12, A1-N1 e A1-N6): qui c'era scritto che le allerte che impongono comunque la loro velocità
  (Congelamento, Δ Temp.) la reimpongono con i loro trigger, ma nessuna prova lo controllava ed era falso: scegliendo
  la velocità di prima del comando mentre il comando dell'allerta è in viaggio la lettura non cambia, nessun trigger
  di memoria riparte e la VMC restava alla velocità scelta per tutta l'allerta. Ora nei 24 cicli che impongono la
  velocità di un'allerta e memorizzano una velocità X (Congelamento 8, Δ Temp. 8, Lim. Δ PdR 8: 48 controlli
  dell'automazione) l'uscita SCELTA vale salvo la scelta della velocità X (SCELTA_SALVO): con quella il ciclo ripete
  il comando dell'allerta (Foglio C6, D6, F6, A27); con un'altra velocità si ferma e la reimpone il trigger di memoria
  di quella velocità. Le prove (anche con i passi veri dell'automazione) sono in test_v10312_audit2_allerte.py.
- A2-R2 (Foglio A25 N.B. «SE ALL'ENTRATA NELLA FASCIA LA VMC E' ON-LINE MA LA SUA VELOCITA' NON SI LEGGE PER 32
  SECONDI, IL COMANDO DELLA FASCIA SI INTERROMPE E SI ACCENDE LA SPIA COMANDO NON ESEGUITO DEL CALENDARIO»): il
  controllo «velocità raggiunta» usava lo Status Ventilazione, che con la velocità non leggibile mostra l'ultima lettura
  valida: con la velocità del comando uguale a quella letta prima del comando il comando risultava eseguito senza
  nessuna lettura dopo l'invio (niente ripetizione, niente Spia). Ora la velocità raggiunta vale solo se letta dopo il
  comando (FRESCA): lettura cambiata da quella di prima del comando, oppure velocità leggibile adesso.

La correzione è meccanica e uguale in tutta la classe: 215 memorie della velocità (213 nell'automazione, 2 negli script
delle Fasce), 571 cicli (211 nell'automazione, 360 negli script delle Fasce) e i 135 controlli «Comando non eseguito»
dopo i cicli, più la traduzione nel motore nativo (generato_fase4, rigenerato; fedeltà in test_traduzione_fase4 e
test_modelli_motore; i 48 modelli della classe resi qui con il motore nativo e con Home Assistant). Le prove col
simulatore (Home Assistant vero, motore nativo) sono nel rapporto della correzione.
"""

from __future__ import annotations

import re
from collections.abc import Iterator
from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import Any

import jinja2
import pytest
from homeassistant.core import HomeAssistant
from homeassistant.helpers.template import Template, result_as_boolean
from homeassistant.util import dt as dt_util
from homeassistant.util import yaml as hay
from jinja2 import nodes

from custom_components.vmc_master import trasforma

PKG = Path(__file__).resolve().parents[1] / "custom_components" / "vmc_master" / "package"
LETTURA = "sensor.vmc_master_status_ventola_lettura_codice_interpretato"
STATUS = "sensor.vmc_master_status_ventola"
SCELTE = "input_text.vmc_master_ultima_scelta_utente"
# uscita «scelta dell'utente» di prima (lettura cambiata da quella di prima del comando)
UTENTE = (f"(vel_prima_del_comando not in ['Non disponibile', 'unknown', 'unavailable', ''] and states('{LETTURA}') not in "
          f"[vel_prima_del_comando, 'Non disponibile', 'unknown', 'unavailable', ''])")
# A2-R2: velocità raggiunta letta dopo il comando (non l'ultima lettura valida di prima del comando); 10.3.12 (audit
# 10.3.12, A2-D1): «letta dopo il comando» = ultima lettura riuscita dopo l'ora del comando (last_reported della lettura
# se leggibile, altrimenti l'ora annotata dall'Ultima Lettura Valida quando la lettura è fallita), non «leggibile adesso»
FRESCA = (f"(states('{LETTURA}') != vel_prima_del_comando or (as_timestamp(states.{STATUS}.last_reported, 0) | round(1) "
          f"if not is_state('{STATUS}', 'unavailable') else state_attr('{STATUS}_memorizzata', "
          f"'ora_ultima_lettura_riuscita') | float(0)) > ora_prima_del_comando | float(0))")
# A1-R2: scelta dell'utente registrata dopo l'ora del comando, qualunque velocità
SCELTA = (f"(states('{SCELTE}').split('|') + ['', '0'])[1] | float(0) > ora_prima_del_comando | float(0)")
ORA = "{{ as_timestamp(now()) | round(1) }}"
MEMORIA = {"vel_prima_del_comando": f"{{{{ states('{LETTURA}') }}}}", "ora_prima_del_comando": ORA}
# ciò che nei controlli del ciclo segue la «velocità raggiunta»
DOPO_RAGGIUNTA = f" and {FRESCA} or {UTENTE} or {SCELTA}"
# 10.3.14 (R2, Velocità 0 nello stesso decimo del comando): nei 37 controlli dei cicli di avvio degli Inquinanti (10 until
# e 10 condizioni negate) e dell'Umidità (17 until) l'uscita SCELTA vale anche per la Velocità 0 dello stesso decimo
SCELTA_ZERO = (f"({SCELTA} or (states('{SCELTE}').split('|')[0] == '00000' and ((states('{SCELTE}').split('|') + "
               f"['', '0'])[1] | float(0) - ora_prima_del_comando | float(0)) | round(1) == 0))")
DOPO_RAGGIUNTA_ZERO = f" and {FRESCA} or {UTENTE} or {SCELTA_ZERO}"
# 10.3.12 (audit 10.3.12, A1-N1): uscita SCELTA dei 24 cicli delle allerte che memorizzano la velocità X (codice)
CODICI = ("00000", "00001", "00002", "00003", "00004", "00005", "00006", "00007")


def _scelta_salvo(codice: str) -> str:
    return f"({SCELTA} and states('{SCELTE}').split('|')[0] != '{codice}')"


def _scelta_salvo_allerta(codice: str, allerta: str) -> str:
    """10.3.15 giro 12 (g12-c): nei 48 controlli dei cicli delle allerte la scelta non ferma il ciclo nemmeno quando è la
    velocità dell'allerta (Velocità 0 del Congelamento e del Lim. Δ PdR, Velocità 1 del Δ Temp.) [Foglio Logiche C6, D6,
    F6]."""
    return f"({SCELTA} and states('{SCELTE}').split('|')[0] not in ['{codice}', '{allerta}'])"


def _salvo_delle_allerte() -> list[str]:
    # quattro scelte Q7 (FZ-C): nel ciclo della Velocità 0 del Congelamento la velocità dell'allerta è
    # «arrivo_tasto_prima_dello_zero or '00000'» (anche la velocità letta dell'arrivo di un tasto mandato prima del tasto 0)
    return [_scelta_salvo_allerta(x, z) for x in CODICI for z in ("00000", "00001")] + [
        _scelta_salvo_allerta("00000", "X").replace("'X'", "arrivo_tasto_prima_dello_zero or '00000'")]


COMANDO = re.compile(r"^shell_command\.vmc_master_(velocita_[0-4]|notturna|freecooling|iperventilazione|\{\{.*\}\})$")
CAMBIO = f"states('{LETTURA}') not in [vel_prima_del_comando, 'Non disponibile', 'unknown', 'unavailable', '']"
# 10.3.13 (audit B1-X4): +1 memoria, +1 ciclo, +1 until e +1 controllo dopo il ciclo: il ciclo della velocità scelta
# durante l'allerta e tenuta alla fine (velocità dell'allerta scelta nell'attesa della fine) [Foglio Logiche F6, E6]
# 10.3.15 giro 10 (QF4 = A, D-F6): +8, memorie, until e cicli: il ciclo della velocità di fine allerta negli 8 rami del ripristino dopo il Black-Out
# 10.3.15 giro 13 (g13-f1, A23): until_automazione 219 -> 249, le 30 attese della conferma dei cicli del ripristino dopo
# il Black-Out (stessa condizione dell'until del loro ciclo)
FISSATI = {"memorie_automazione": 222, "memorie_package": 2, "until_automazione": 249, "until_package": 360,
           "dopo_ciclo_automazione": 136, "cambio_automazione": 1, "cicli_automazione": 220, "cicli_package": 360,
           # 10.3.12 (audit 10.3.12, A1-N1): controlli (until e dopo il ciclo) dei 24 cicli delle allerte con SCELTA_SALVO;
           # 10.3.13 (audit B1-N1): + 40 controlli dei 20 cicli del riavvio degli Inquinanti e l'until del ciclo del
           # ritorno dell'Umidità alla velocità di avvio, con SCELTA salvo la Velocità 0 [Foglio Logiche A27]
           # 10.3.15 giro 13 (g13-c): + 4, until e controllo dopo il ciclo dei 2 cicli «PdR Vel. 0 con Spia Free» (la
           # scelta della Velocità 0, la velocità dell'allerta, non li ferma) [Foglio Logiche F6]
           "salvo_automazione": 93}

_ENV = jinja2.Environment()
_CACHE: dict[str, Any] = {}


def _carica(nome: str) -> Any:
    """File del package come arriva nell'HA dell'utente (vmc_master.yaml senza le sezioni CLONA e INSTALLA)."""
    if nome not in _CACHE:
        testo = (PKG / nome).read_text(encoding="utf-8").replace("\r\n", "\n")
        if nome == "vmc_master.yaml":
            testo = trasforma.rimuovi_sezioni_solo_master(testo)
        _CACHE[nome] = hay.parse_yaml(testo)
    return _CACHE[nome]


def _visita(nodo: Any, percorso: tuple = ()) -> Iterator[tuple[tuple, Any]]:
    yield percorso, nodo
    if isinstance(nodo, dict):
        for k, v in nodo.items():
            yield from _visita(v, (*percorso, k))
    elif isinstance(nodo, list):
        for i, v in enumerate(nodo):
            yield from _visita(v, (*percorso, i))


def _memorie(nome: str) -> list[dict[str, Any]]:
    return [n["variables"] for _, n in _visita(_carica(nome))
            if isinstance(n, dict) and isinstance(n.get("variables"), dict) and "vel_prima_del_comando" in n["variables"]]


def _controlli(nome: str) -> list[tuple[str, str]]:
    """(ruolo, template) di ogni template con l'uscita «scelta dell'utente»: «until» del ciclo o controllo dopo il
    ciclo (Comando non eseguito)."""
    out = []
    for percorso, n in _visita(_carica(nome)):
        if isinstance(n, str) and "vel_prima_del_comando" in n and (UTENTE in n or n.lstrip("{ ").startswith(CAMBIO)):
            # 10.3.15 giro 13 (g13-f1, A23): l'attesa della conferma dei 30 cicli del ripristino dopo il Black-Out
            # (``wait_template`` con la condizione dell'until del suo ciclo) ha il ruolo dell'until
            out.append(("until" if "until" in percorso or percorso[-1:] == ("wait_template",) else "dopo", n))
    return out


def _espressione(testo: str) -> nodes.Node:
    corpo = _ENV.parse(testo).body
    assert len(corpo) == 1 and isinstance(corpo[0], nodes.Output), testo[:120]
    pezzi = [p for p in corpo[0].nodes if not (isinstance(p, nodes.TemplateData) and not p.data.strip())]
    assert len(pezzi) == 1, testo[:120]
    return pezzi[0]


def _disgiunti(e: nodes.Node) -> list[nodes.Node]:
    return _disgiunti(e.left) + _disgiunti(e.right) if isinstance(e, nodes.Or) else [e]


def _nodo(testo: str) -> nodes.Node:
    return _espressione("{{ " + testo + " }}")


def _comandi_diretti(sequenza: Any) -> bool:
    """La sequenza manda un comando di velocità alla VMC senza scendere nei repeat annidati."""
    if isinstance(sequenza, dict):
        a = sequenza.get("action")
        if isinstance(a, str) and COMANDO.match(a.strip()):
            return True
        return any(_comandi_diretti(v) for k, v in sequenza.items() if k != "repeat")
    if isinstance(sequenza, list):
        return any(_comandi_diretti(v) for v in sequenza)
    return False


def _cicli(nome: str) -> list[dict[str, Any]]:
    """Cicli (repeat) che mandano direttamente un comando di velocità alla VMC (come test_controlli_cicli)."""
    return [n["repeat"] for _, n in _visita(_carica(nome))
            if isinstance(n, dict) and isinstance(n.get("repeat"), dict) and _comandi_diretti(n["repeat"].get("sequence"))]


# ------------------------------------------------------------------------------------------------ forma (classe intera)
def test_ogni_memoria_della_velocita_ha_l_ora_del_comando() -> None:
    """215 memorie della velocità prima del comando (213 + 2): ognuna memorizza anche l'ora del comando, nella stessa
    forma dell'ora del Registro Comandi e Scelte (secondi con un decimale)."""
    for nome, chiave in (("vmc_master_automazione.txt", "memorie_automazione"), ("vmc_master.yaml", "memorie_package")):
        memorie = _memorie(nome)
        assert len(memorie) == FISSATI[chiave], (nome, len(memorie))
        assert all(m["ora_prima_del_comando"] == ORA for m in memorie), nome
        assert all(m["vel_prima_del_comando"] == MEMORIA["vel_prima_del_comando"] for m in memorie), nome


def test_ogni_controllo_del_ciclo_ha_la_scelta_e_la_lettura_dopo_il_comando() -> None:
    """Ogni controllo della classe (until dei cicli e controllo «Comando non eseguito» dopo il ciclo), letto
    sull'albero di Jinja: (velocità raggiunta E letta dopo il comando) o lettura cambiata dall'utente o scelta
    registrata dopo il comando o le uscite di prima (Black-Out, lettura persa in Fascia...). L'unico ciclo senza
    «velocità raggiunta» (umidita_velocita_0: ogni cambio dalla Velocità 0 lo chiude) ha la scelta subito dopo il
    cambio."""
    conti: dict[str, int] = {}
    for nome, file in (("vmc_master_automazione.txt", "automazione"), ("vmc_master.yaml", "package")):
        for ruolo, testo in _controlli(nome):
            e = _espressione(testo)
            if ruolo == "dopo":
                assert isinstance(e, nodes.Not), testo[:200]
                e = e.node
            parti = _disgiunti(e)
            if _nodo(UTENTE) in parti:
                # 10.3.12 (audit 10.3.12, A1-N1): nei cicli delle allerte SCELTA salvo la velocità memorizzata
                salvo = parti[2] in [_nodo(_scelta_salvo(x)) for x in CODICI] + [_nodo(s) for s in _salvo_delle_allerte()]
                assert parti[1] == _nodo(UTENTE) and (parti[2] == _nodo(SCELTA) or salvo), testo[:300]
                if salvo:
                    conti[f"salvo_{file}"] = conti.get(f"salvo_{file}", 0) + 1
                assert isinstance(parti[0], nodes.And) and parti[0].right == _nodo(FRESCA), testo[:300]
                chiave = f"{'until' if ruolo == 'until' else 'dopo_ciclo'}_{file}"
            else:
                # 10.3.13 (audit B1-N1): il ritorno dell'Umidità alla velocità di avvio ha SCELTA salvo la Velocità 0
                salvo = parti[1] == _nodo(_scelta_salvo("00000"))
                assert ruolo == "until" and parti[0] == _nodo(CAMBIO) and (parti[1] == _nodo(SCELTA) or salvo), testo[:300]
                if salvo:
                    conti[f"salvo_{file}"] = conti.get(f"salvo_{file}", 0) + 1
                chiave = f"cambio_{file}"
            conti[chiave] = conti.get(chiave, 0) + 1
    attesi = {k: v for k, v in FISSATI.items() if k.split("_")[0] in ("until", "dopo", "cambio", "salvo")}
    assert conti == attesi, conti


def test_ogni_ciclo_di_comando_si_ferma_con_la_scelta_dell_utente() -> None:
    """571 cicli che mandano un comando alla VMC (211 + 360): ognuno ha l'uscita SCELTA nel suo until e la
    memoria dell'ora del comando prima di lui (nessun ciclo nuovo senza). 10.3.12 (audit 10.3.12, A1-N1): nei 24 cicli
    delle allerte che impongono la velocità l'uscita è SCELTA salvo la velocità memorizzata (contiene SCELTA)."""
    for nome, chiave in (("vmc_master_automazione.txt", "cicli_automazione"), ("vmc_master.yaml", "cicli_package")):
        cicli = _cicli(nome)
        assert len(cicli) == FISSATI[chiave], (nome, len(cicli))
        for ciclo in cicli:
            (fine,) = ciclo["until"]
            assert SCELTA in fine["value_template"], fine["value_template"][:200]


def test_nessun_controllo_con_la_lettura_di_prima_del_comando() -> None:
    """Nel package non resta nessun controllo «velocità raggiunta or scelta dell'utente» senza la lettura dopo il
    comando (forma della 10.3.11)."""
    for nome in ("vmc_master_automazione.txt", "vmc_master.yaml"):
        testo = (PKG / nome).read_text(encoding="utf-8")
        # 10.3.12 (audit 10.3.12, A1-N1): nei 48 controlli dei cicli delle allerte dopo UTENTE c'è SCELTA_SALVO;
        # 10.3.13 (audit B1-N1): + 40 dei cicli del riavvio degli Inquinanti (SCELTA salvo la Velocità 0)
        salvo = sum(testo.count(f" and {FRESCA} or {UTENTE} or {_scelta_salvo(x)}") for x in CODICI) + sum(
            testo.count(f" and {FRESCA} or {UTENTE} or {s}") for s in _salvo_delle_allerte())
        assert salvo == (92 if nome == "vmc_master_automazione.txt" else 0), (nome, salvo)   # 10.3.15 giro 13: + 4 (cicli «PdR Vel. 0 con Spia Free»)
        zero = testo.count(DOPO_RAGGIUNTA_ZERO)
        assert zero == (37 if nome == "vmc_master_automazione.txt" else 0), (nome, zero)
        assert testo.count(UTENTE) == testo.count(DOPO_RAGGIUNTA) + zero + salvo > 300, nome


# ------------------------------------------------------------------------------------------------ resa (Home Assistant)
def _variabili(vel_prima: str, ora: float) -> dict[str, Any]:
    # 10.3.13 (audit B1-X4): ``velocita_tenuta``, la velocità del ciclo della velocità tenuta alla fine delle allerte
    return {"vel_prima_del_comando": vel_prima, "ora_prima_del_comando": ora, "velocita_finale": "Velocità 3",
            "velocita_del_comando": "Velocità 3", "velocita_tenuta": "Velocità 3",
            # 10.3.15 giro 10 (QF4 = A, D-F6): la velocità del ciclo della velocità di fine allerta al ripristino
            "nome_fine_allerta": "Velocità 3"}


def _stati_base(hass: HomeAssistant) -> None:
    hass.states.async_set("input_number.vmc_master_attesa_blackout_rilevazione", "32")
    hass.states.async_set("binary_sensor.vmc_master_black_out_rilevato", "off")
    hass.states.async_set("sensor.vmc_master_status_ip_interfaccia", "ON-Line")
    hass.states.async_set("input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario", "off")


def _esito(hass: HomeAssistant, ruolo: str, testo: str, variabili: dict[str, Any]) -> bool:
    """Il ciclo si ferma (until vero; il controllo dopo il ciclo, che è il «not», falso)."""
    v = result_as_boolean(Template(testo, hass).async_render(variabili))
    return v if ruolo == "until" else not v


async def test_a1r2_la_scelta_della_velocita_di_prima_ferma_ogni_ciclo(hass: HomeAssistant) -> None:
    """A1-R2 su tutti i 706 controlli della classe, resi con il motore dei template di Home Assistant: la VMC è
    tornata alla velocità di prima del comando (lettura uguale a vel_prima_del_comando, ancora da confermare).
    - scelta dell'utente registrata DOPO l'ora del comando (finestra Telecomando, App, telecomando della VMC): il
      ciclo si ferma (sulla 10.3.11 continuava e il comando veniva rimandato); 10.3.12 (audit 10.3.12, A1-N1): tranne
      i 6 controlli dei 3 cicli delle allerte che memorizzano proprio la Velocità 2 (Congelamento, Δ Temp., Lim. Δ
      PdR), che continuano: la VMC va riportata alla velocità dell'allerta;
    - scelta registrata PRIMA dell'ora del comando (è la scelta che il ramo sta già gestendo): il ciclo continua."""
    _stati_base(hass)
    ora = 1_800_000_000.0
    hass.states.async_set(LETTURA, "Velocità 2")
    hass.states.async_set(STATUS, "unavailable")  # nessuna lettura dopo il comando: velocità raggiunta non confermata
    sbagliati = []
    allerte = 0
    for nome in ("vmc_master_automazione.txt", "vmc_master.yaml"):
        for ruolo, testo in _controlli(nome):
            hass.states.async_set(SCELTE, f"00002|{ora + 3.0}|scheda")
            if _scelta_salvo("00002") in testo or any(s in testo for s in _salvo_delle_allerte() if "'00002'," in s):   # 10.3.12 (audit 10.3.12, A1-N1)
                allerte += 1
                if _esito(hass, ruolo, testo, _variabili("Velocità 2", ora)):
                    sbagliati.append(("scelta della velocità memorizzata ferma il ciclo dell'allerta", nome, testo[:120]))
            elif not _esito(hass, ruolo, testo, _variabili("Velocità 2", ora)):
                sbagliati.append(("scelta dopo il comando non ferma il ciclo", nome, testo[:120]))
            hass.states.async_set(SCELTE, f"00002|{ora}|lettura")
            if _esito(hass, ruolo, testo, _variabili("Velocità 2", ora)):
                sbagliati.append(("scelta di prima del comando ferma il ciclo", nome, testo[:120]))
    assert sbagliati == [], (len(sbagliati), sbagliati[:5])
    assert allerte == 6, allerte


def _con_velocita_fissa() -> Iterator[tuple[str, str, str, str]]:
    """(file, ruolo, template, velocità del comando) dei controlli con la velocità raggiunta nella forma semplice
    «states(LETTURA) == 'X'»."""
    for nome in ("vmc_master_automazione.txt", "vmc_master.yaml"):
        for ruolo, testo in _controlli(nome):
            e = _espressione(testo)
            primo = _disgiunti(e.node if ruolo == "dopo" else e)[0]
            # 10.3.12: And(velocità raggiunta, FRESCA); 10.3.11: la sola velocità raggiunta (prova sulla base)
            r = primo.left if isinstance(primo, nodes.And) and primo.right == _nodo(FRESCA) else primo
            if (isinstance(r, nodes.Compare) and isinstance(r.expr, nodes.Call) and len(r.ops) == 1
                    and r.ops[0].op == "eq" and isinstance(r.ops[0].expr, nodes.Const)
                    and r.expr.args and getattr(r.expr.args[0], "value", None) == LETTURA):
                yield nome, ruolo, testo, r.ops[0].expr.value


async def test_a2r2_velocita_non_leggibile_comando_non_confermato(hass: HomeAssistant, freezer) -> None:
    """A2-R2 su ogni controllo con la velocità raggiunta «== 'X'» (automazione e script delle Fasce), resi con il
    motore dei template di Home Assistant, senza scelte dell'utente:
    - velocità non leggibile e Status Ventilazione (ultima lettura valida) già uguale alla velocità del comando prima
      del comando: NON confermato, il ciclo continua (sulla 10.3.11 si fermava: un solo comando e nessuna Spia
      Comando non eseguito del Calendario);
    - stessa lettura con la velocità leggibile: confermato;
    - velocità del comando letta dopo il comando (lettura cambiata da quella di prima: qui nessuna lettura valida prima
      del comando, così l'uscita «scelta dell'utente» non c'entra) e poi non più leggibile: confermato, come prima.
    10.3.12 (audit 10.3.12, A2-D1): la velocità leggibile è letta dopo l'ora del comando (orologio 10 s dopo)."""
    _stati_base(hass)
    ora = 1_800_000_000.0
    freezer.move_to(datetime.fromtimestamp(ora + 10, UTC))
    hass.states.async_set(SCELTE, "")
    casi = list(_con_velocita_fissa())
    assert len(casi) > 600, len(casi)
    sbagliati = []
    for nome, ruolo, testo, x in casi:
        hass.states.async_set(LETTURA, x)
        hass.states.async_set(STATUS, "unavailable")
        if _esito(hass, ruolo, testo, _variabili(x, ora)):
            sbagliati.append(("lettura di prima del comando presa per confermata", nome, testo[:120]))
        if not _esito(hass, ruolo, testo, _variabili("Non disponibile", ora)):
            sbagliati.append(("lettura dopo il comando non confermata", nome, testo[:120]))
        hass.states.async_set(STATUS, "VMGH,00002,0")
        if not _esito(hass, ruolo, testo, _variabili(x, ora)):
            sbagliati.append(("velocità leggibile non confermata", nome, testo[:120]))
    assert sbagliati == [], (len(sbagliati), sbagliati[:5])


@pytest.mark.parametrize("velocita", ["Velocità 2", "Velocità 0"])
async def test_a2r2_fascia_dopo_32_secondi_esce_e_memorizza(hass: HomeAssistant, freezer, velocita: str) -> None:
    """A2-R2, entrata nella Fascia (script della 1° Fascia, velocità della Fascia uguale all'ultima letta, VMC ON-Line
    ma muta): il ciclo continua finché la velocità non si legge da 32 s, poi esce (e lo script accende la Spia Comando
    non eseguito del Calendario); nell'automazione il controllo dopo il ciclo memorizza il Comando non eseguito."""
    _stati_base(hass)
    ora = 1_800_000_000.0
    hass.states.async_set(SCELTE, "")
    hass.states.async_set(LETTURA, velocita)
    hass.states.async_set(STATUS, "unavailable")
    fascia = [(r, t) for n, r, t, x in _con_velocita_fissa() if n == "vmc_master.yaml" and x == velocita]
    automazione = [(r, t) for n, r, t, x in _con_velocita_fissa() if n == "vmc_master_automazione.txt" and x == velocita
                   and (r == "dopo" or "spia_calendario_lunedi_1" in t)]
    assert fascia and [r for r, _ in automazione if r == "until"] and [r for r, _ in automazione if r == "dopo"]
    hass.states.async_set("input_boolean.vmc_master_spia_calendario_lunedi_1", "on")
    freezer.tick(timedelta(seconds=31))
    assert not any(_esito(hass, r, t, _variabili(velocita, ora)) for r, t in fascia + automazione)
    freezer.tick(timedelta(seconds=1))
    assert all(_esito(hass, r, t, _variabili(velocita, ora)) for r, t in fascia + automazione if r == "until")
    # dopo il ciclo (uscito per la lettura persa): Comando non eseguito memorizzato (il «not» è vero)
    dopo = [t for r, t in automazione if r == "dopo"]
    assert dopo and all(result_as_boolean(Template(t, hass).async_render(_variabili(velocita, ora))) for t in dopo)


# ------------------------------------------------------------------------------------------------ motore nativo
ETICHETTE = ("Velocità 0", "Velocità 1", "Velocità 2", "Velocità 3", "Velocità 4", "Iperventilazione", "Notturna",
             "Free Cooling")
_ENTITA = re.compile(r"\b(?:input_boolean|input_number|input_text|input_select|binary_sensor|sensor)\.vmc_master_\w+")


def _modelli_nativi_della_classe() -> list[Any]:
    """I modelli del motore nativo (generato_fase4, quello dell'integrazione) con l'uscita «lettura cambiata da quella
    di prima del comando» (CAMBIO, anche dentro UTENTE): i controlli della classe tradotti in Python (con il loro testo
    Jinja in ``sorgente``), sulla 10.3.11 come sulla 10.3.12."""
    from custom_components.vmc_master.nativa.motore.generato_fase4 import modelli as M4

    funzioni = [getattr(M4, n) for n in dir(M4) if n[:1] == "m" and n[1:].isdigit()]
    return [f for f in funzioni if CAMBIO in getattr(f, "sorgente", "")]


async def test_motore_nativo_ogni_controllo_della_classe(hass: HomeAssistant) -> None:
    """Gli stessi controlli nel motore nativo (generato_fase4, rigenerato dal package): 80 modelli, 79 con la
    velocità raggiunta (A2-R2) e 1 senza (umidita_velocita_0); 10.3.12 (audit 10.3.12, A1-N1): +32 dei cicli delle
    allerte che impongono la loro velocità, con SCELTA salvo la velocità memorizzata (si fermano come gli altri tranne
    che con la scelta di quella velocità); 10.3.13 (audit B1-N1): +12 (92) dei cicli del riavvio degli Inquinanti e
    del ritorno dell'Umidità, con SCELTA salvo la Velocità 0 (quello del ritorno dell'Umidità sostituisce il suo
    modello di prima, senza la velocità raggiunta: 91 con la velocità raggiunta). Ogni modello si rende con il
    motore nativo (``Contesto.testo``, nomi della fase 4: spie del Calendario binary_sensor) e con Home Assistant
    (stesso testo Jinja con i nomi della fase 4) in quattro situazioni; i testi devono coincidere e:
    - A1-R2: velocità di prima del comando di nuovo letta e scelta dell'utente registrata dopo il comando: si ferma;
    - scelta registrata prima del comando: non si ferma (senza altre uscite);
    - A2-R2: velocità non leggibile e ultima lettura valida uguale alla velocità del comando, già prima del comando:
      non confermato;
    - stessa lettura con la velocità leggibile (letta dopo il comando: 10.3.12, audit 10.3.12, A2-D1): confermato."""
    from custom_components.vmc_master.nativa.motore.contesto import Contesto
    from tests.nativa.motore.traduci_fase4 import mappa_fase4

    mappa = mappa_fase4().entita
    c = Contesto(hass)
    modelli = _modelli_nativi_della_classe()
    # 10.3.12 (audit 10.3.12, A1-N1): +32 dei cicli delle allerte; 10.3.13 (audit B1-N1): +12 dei cicli del riavvio
    # degli Inquinanti, con SCELTA salvo la Velocità 0 (e il modello del ritorno dell'Umidità, ora con SCELTA salvo la
    # Velocità 0, al posto di quello di prima); 10.3.13 (audit B1-X4): +2, l'until e il controllo dopo il ciclo della
    # velocità tenuta alla fine delle allerte con un'attesa; 10.3.14: +1 (C1-N2) il passo d'attesa dopo una seconda
    # Velocità 0 del ritorno dell'Umidità alla velocità di avvio (secondi d'attesa, controllato a parte qui sotto), +22
    # (R2, Velocità 0 nello stesso decimo del comando) i testi diventati distinti dei cicli di avvio degli Inquinanti e
    # dell'Umidità (15 until e 7 condizioni negate); 10.3.15 giro 7 (D-G2, Foglio D6 e A29): +2, l'until e la condizione
    # negata del ciclo dell'avvio del Δ Temp. dalla Velocità 0, diventati distinti con l'uscita della Velocità 0 scelta
    # con la Free Cool./Heat. sospesa
    # 10.3.15 giro 10 (QF4 = A, D-F6): +1, l'until del ciclo della velocità di fine allerta, uguale negli 8 rami del ripristino dopo il Black-Out (un modello solo)
    # 10.3.15 giro 13 (g13-c): +2, l'until e la condizione negata dei 2 cicli «PdR Vel. 0 con Spia Free» (testo nuovo)
    assert len(modelli) == 122, len(modelli)
    attese = [f for f in modelli if "| max | round(2)) if not (" in f.sorgente]
    assert len(attese) == 1, [f.__name__ for f in attese]
    modelli = [f for f in modelli if f not in attese]
    # 10.3.15 giro 7 (D-G2): +2, i 2 modelli qui sopra; giro 10 (QF4 = A, D-F6): +1, l'until del ciclo della velocità
    # di fine allerta al ripristino dopo il Black-Out (con l'uscita SCELTA)
    assert sum(UTENTE in f.sorgente for f in modelli) == 120   # 10.3.15 giro 13 (g13-c): + 2 (cicli «PdR Vel. 0 con Spia Free»)
    # 10.3.12 (audit 10.3.12, A2-D1): ora del comando prima delle letture del test (la lettura leggibile è dopo)
    ora = round(dt_util.utcnow().timestamp() - 100, 1)

    def imposta(stati: dict[str, str]) -> None:
        for e, v in stati.items():
            hass.states.async_set(mappa.get(e, e), v)

    def rese(f: Any, variabili: dict[str, Any]) -> str:
        nativa = c.testo(f, variabili)
        testo = _ENTITA.sub(lambda m: mappa.get(m.group(0), m.group(0)), f.sorgente)
        assert nativa == Template(testo, hass).async_render(variabili, parse_result=False), f.__name__
        return nativa

    def ferma(f: Any, variabili: dict[str, Any]) -> bool:
        resa = rese(f, variabili)
        return resa == ("False" if f.sorgente.startswith("{{ not (") else "True")

    for f in modelli:
        for e in set(_ENTITA.findall(f.sorgente)):
            if e.startswith(("input_boolean.", "binary_sensor.")):
                imposta({e: "off"})
        imposta({"input_number.vmc_master_attesa_blackout_rilevazione": "32",
                 "sensor.vmc_master_status_ip_interfaccia": "ON-Line"})
    controllati = 0
    for f in modelli:
        # A1-R2: VMC di nuovo alla velocità di prima del comando, scelta dell'utente dopo il comando
        imposta({LETTURA: "Velocità 2", STATUS: "unavailable", SCELTE: f"00002|{ora + 3.0}|scheda"})
        # 10.3.12 (audit 10.3.12, A1-N1): il ciclo dell'allerta che ha memorizzato la Velocità 2 non si ferma
        salvo_2 = _scelta_salvo("00002") in f.sorgente or any(s in f.sorgente for s in _salvo_delle_allerte() if "'00002'," in s)
        assert ferma(f, _variabili("Velocità 2", ora)) is not salvo_2, f.__name__
        imposta({SCELTE: f"00002|{ora}|lettura"})
        assert not ferma(f, _variabili("Velocità 2", ora)), f.__name__
        if UTENTE not in f.sorgente:
            continue
        # A2-R2: velocità non leggibile, ultima lettura valida = lettura di prima del comando: mai confermato,
        # qualunque sia la velocità del comando (anche quelle calcolate da altre entità o con altre condizioni)
        imposta({SCELTE: ""})
        confermate = []
        for x in ETICHETTE:
            imposta({LETTURA: x, STATUS: "unavailable"})
            assert not ferma(f, _variabili(x, ora)), (f.__name__, x)
            imposta({STATUS: "VMGH,00002,0"})
            if ferma(f, _variabili(x, ora)):
                confermate.append(x)
        # velocità del comando scritta nel controllo («== 'X'» o una variabile): confermata proprio quella
        m = re.match(r"\{\{ (?:not \()?states\('" + re.escape(LETTURA) + r"'\) == (?:'([^']+)'|(velocita_\w+)) and ",
                     f.sorgente)
        if m is not None:
            assert confermate == [m.group(1) or _variabili("", ora)[m.group(2)]], (f.__name__, confermate)
            controllati += 1
    # 10.3.12 (audit 10.3.12, A1-N1): +32 modelli delle allerte; 10.3.13 (audit B1-N1): +12 del riavvio degli Inquinanti;
    # audit B1-X4: +2 del ciclo della velocità tenuta alla fine delle allerte con un'attesa; 10.3.14 (R2): +22 dei cicli
    # di avvio degli Inquinanti e dell'Umidità (Velocità 0 nello stesso decimo del comando); 10.3.15 giro 7 (D-G2): +2
    # del ciclo dell'avvio del Δ Temp. dalla Velocità 0 (Velocità 0 scelta con la Free Cool./Heat. sospesa)
    # 10.3.15 giro 13 (g13-c): +2 dei 2 cicli «PdR Vel. 0 con Spia Free» (salvo la Velocità 0 dell'allerta)
    assert controllati == 108, controllati
    # 10.3.14 (C1-N2): il passo d'attesa del ritorno dell'Umidità, Velocità 0 scelta di nuovo dalla finestra Telecomando
    # 1 s dopo il comando: attende con la lettura ancora quella di prima del comando, 0 s con la lettura cambiata
    adesso = round(dt_util.utcnow().timestamp(), 1)
    imposta({SCELTE: f"00000|{adesso - 1.0}|scheda", STATUS: "VMGH,00002,0"})
    testo = _ENTITA.sub(lambda m: mappa.get(m.group(0), m.group(0)), attese[0].sorgente)
    for lettura, attende in (("Velocità 2", True), ("Velocità 3", False)):
        imposta({LETTURA: lettura})
        variabili = _variabili("Velocità 2", adesso - 2.0)
        nativa = float(c.testo(attese[0], variabili))  # secondi da adesso: stesso valore a meno del tempo passato
        resa_ha = float(Template(testo, hass).async_render(variabili, parse_result=False))
        assert nativa == pytest.approx(resa_ha, abs=0.5)
        assert (nativa > 0) is attende, (lettura, nativa)
