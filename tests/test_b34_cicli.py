"""Prove della 9.0.0b34 (cicli di conferma), rilievi della verifica profonda della b33:
- B1-2: i comandi di velocita' del ripristino dopo il Black-Out («Black-Out Off Vel. 0», 9 comandi, e «Black-Out Off
  Free Cool./Heat.», 6 comandi) e della Velocita' 1 del Free con Inquinanti (2 comandi) erano singoli: ora usano il
  ciclo standard (Foglio A23 e A27: «ogni comando viene ripetuto finche' la VMC non lo esegue");
- B3-1: 3 cicli (comando + 4 s) senza la rilettura immediata: ora 1 s + rilettura + 3 s (sempre 4 s in totale);
  anche gli ultimi 2 cicli senza rilettura: fine Inquinanti in Free (4 s -> 1 s + rilettura + 3 s) e fine Umidita'
  in Free (5 s -> 1 s + rilettura + 4 s, come gli altri cicli dell'Umidita');
- B4-3: Inquinanti ON, opzione Iperventilazione: il ciclo delle spie sta prima del ciclo di comando, come nelle 4
  opzioni gemelle.
Nessun tempo cambia: il ciclo standard dura 4 s a giro, l'attesa di 12 s dopo il ripristino resta dov'era.
b39: il ciclo standard dei rami che possono girare anche in Fascia ha anche l'uscita «velocita' non leggibile da 32 s
con una Fascia in corso» ed e' seguito dal passo del Comando non eseguito; quello del ripristino dopo il Black-Out (fuori
Fascia) resta quello della b34 (tests/test_b39.py)."""

from __future__ import annotations

import re
from collections.abc import Iterator
from pathlib import Path
from typing import Any

from homeassistant.util import yaml as hay

from tests.test_b40 import FASCIA58
from tests.test_v10312_conferma import DOPO_RAGGIUNTA, DOPO_RAGGIUNTA_ZERO
from tests.test_v10312_conferma import MEMORIA as MEMORIA_10312
from tests.test_v10314_ripetizione_cadenza import (ATTESA_3, ATTESA_4, ESITO, ORA_INVIO_COMANDO, attesa_della_conferma,
                                                    rilettura_se_arrivato)

PKG = Path(__file__).parent.parent / "custom_components" / "vmc_master" / "package"
LETTURA = "sensor.vmc_master_status_ventola_lettura_codice_interpretato"
COMANDO = re.compile(r"^shell_command\.vmc_master_(velocita_[0-4]|notturna|freecooling|iperventilazione|\{\{.*\}\})$")
ETICHETTA = {
    "velocita_0": "Velocità 0", "velocita_1": "Velocità 1", "velocita_2": "Velocità 2", "velocita_3": "Velocità 3",
    "velocita_4": "Velocità 4", "notturna": "Notturna", "iperventilazione": "Iperventilazione",
    "freecooling": "Free Cooling",
}
# 10.3.12 (A1-R2): con la velocita' anche l'ora del comando (tests/test_v10312_conferma.py)
MEMORIA = MEMORIA_10312
UNO = {"delay": {"hours": 0, "minutes": 0, "seconds": 1, "milliseconds": 0}}
# 10.3.14 (C2-N5): dopo la rilettura si aspetta fino a 4,05 s (5,05 s) dall'invio del comando, al massimo 3 s (4 s)
TRE = ATTESA_3
QUATTRO = ATTESA_4
RILETTURA = {
    "action": "homeassistant.update_entity",
    "target": {"entity_id": "sensor.vmc_master_status_ventola"},
    "alias": "Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta "
             "dell'utente)",
}
UTENTE = (f"(vel_prima_del_comando not in ['Non disponibile', 'unknown', 'unavailable', ''] and "
          f"states('{LETTURA}') not in [vel_prima_del_comando, 'Non disponibile', 'unknown', 'unavailable', ''])")
BLACK_OUT = "is_state('binary_sensor.vmc_master_black_out_rilevato', 'on')"
# b39: uscita «velocita' non leggibile da 32 s con una Fascia del Calendario in corso» (durante una Fascia il Black-Out
# rilevato non si accende mai); fuori Fascia la condizione e' falsa e il ciclo resta quello della b34
FASCIA = " or ".join(f"is_state('input_boolean.vmc_master_spia_calendario_{g}_{n}', 'on')"
                     for g in ("lunedi", "martedi", "mercoledi", "giovedi", "venerdi", "sabato", "domenica")
                     for n in (1, 2))
LETTURA_PERSA_IN_FASCIA = (
    "(is_state('sensor.vmc_master_status_ventola', 'unavailable') and (now() - "
    "states.sensor.vmc_master_status_ventola.last_changed).total_seconds() >= "
    "states('input_number.vmc_master_attesa_blackout_rilevazione') | int(32) and (" + FASCIA + "))")


def _fine(etichetta: str, fascia: bool = True, zero: bool = False) -> str:
    # b40 (fascia58): i cicli fuori Fascia si fermano quando inizia una Fascia con la velocita' non leggibile
    persa = f" or {LETTURA_PERSA_IN_FASCIA}" if fascia else f" or {FASCIA58}"
    # 10.3.12: velocita' raggiunta letta dopo il comando, scelta dell'utente registrata dopo il comando (A2-R2, A1-R2);
    # 10.3.14 (R2, ``zero``): nei cicli di avvio degli Inquinanti da Velocità 0 la scelta della Velocità 0 conta anche
    # nello stesso decimo di secondo del comando
    dopo = DOPO_RAGGIUNTA_ZERO if zero else DOPO_RAGGIUNTA
    assert dopo.startswith(" and ") and f" or {UTENTE} or " in dopo
    return f"{{{{ states('{LETTURA}') == '{etichetta}'{dopo} or {BLACK_OUT}{persa} }}}}"


def _automazione() -> dict[str, Any]:
    return hay.load_yaml(str(PKG / "vmc_master_automazione.txt"))


def _rami(dati: dict[str, Any]) -> dict[str, dict[str, Any]]:
    """Rami dei choose di primo livello, per id del trigger (anche gli id in elenco)."""
    out: dict[str, dict[str, Any]] = {}
    for blocco in dati["actions"]:
        for ramo in blocco.get("choose", []):
            ident = ramo["conditions"][0].get("id")
            for nome in ([ident] if isinstance(ident, str) else ident or []):
                out[nome] = ramo
    return out


def _comandi(nodo: Any, dentro: bool = False) -> Iterator[tuple[str, bool]]:
    """Tutti i comandi di velocita' (anche con template) e se stanno dentro un repeat."""
    if isinstance(nodo, dict):
        azione = nodo.get("action")
        if isinstance(azione, str) and COMANDO.match(azione.strip()):
            yield azione, dentro
        for chiave, valore in nodo.items():
            yield from _comandi(valore, dentro or chiave == "repeat")
    elif isinstance(nodo, list):
        for valore in nodo:
            yield from _comandi(valore, dentro)


def _coppie(nodo: Any) -> Iterator[tuple[dict[str, Any], dict[str, Any]]]:
    """Ogni passo con un repeat che contiene un comando di velocita', con il passo che lo precede."""
    if isinstance(nodo, list):
        for i, passo in enumerate(nodo):
            if isinstance(passo, dict) and "repeat" in passo and list(_comandi(passo["repeat"]["sequence"])):
                yield (nodo[i - 1] if i else {}), passo
        for valore in nodo:
            yield from _coppie(valore)
    elif isinstance(nodo, dict):
        for valore in nodo.values():
            yield from _coppie(valore)


def _ciclo_standard(precedente: dict[str, Any], passo: dict[str, Any], fascia: bool = True,
                    zero: bool = False, ripristino: bool = False) -> str:
    """La forma esatta del ciclo standard (fascia: ramo che puo' girare anche in Fascia, b39; ripristino: ciclo del
    ripristino dopo il Black-Out, 10.3.15 giro 13); restituisce il nome del comando."""
    assert precedente.get("variables") == MEMORIA
    ciclo = passo["repeat"]
    assert set(ciclo) == {"sequence", "until"}
    ora, comando, se, tre = ciclo["sequence"]
    # 10.3.14 (C2-N5): l'ora dell'invio del comando e l'esito azzerato, il comando con la risposta nell'esito, 1 s e
    # rilettura solo con il comando arrivato
    assert ora["variables"] == ORA_INVIO_COMANDO
    uno, rilettura = rilettura_se_arrivato(se)
    assert set(comando) == {"data", "action", "response_variable"} and comando["data"] == {}
    assert comando["response_variable"] == ESITO
    nome = comando["action"].removeprefix("shell_command.vmc_master_")
    # 10.3.15 giro 13 (Foglio A23, il ripristino finisce quando la VMC lo conferma): nei cicli del ripristino dopo il
    # Black-Out l'ultimo passo è l'attesa della conferma (condizione dell'until, timeout del tempo che manca a 4,05 s)
    assert (uno, rilettura, tre) == (UNO, RILETTURA, attesa_della_conferma(ciclo) if ripristino else TRE)
    assert ciclo["until"] == [{"condition": "template", "value_template": _fine(ETICHETTA[nome], fascia, zero)}]
    return nome


def _coppie_ripristino(sequenza: Any) -> list[tuple[dict[str, Any], dict[str, Any]]]:
    """I cicli del ripristino dopo il Black-Out, senza quello della velocità di fine allerta (10.3.15 giro 10, D-F6 e
    QF4 = A: comando con template, controllato qui sotto e in tests/test_v10315_black_out_fine_allerta.py)."""
    return [(p, c) for p, c in _coppie(sequenza)
            if "comando_fine_allerta" not in str(c["repeat"]["sequence"][1].get("action", ""))]


def test_ciclo_della_velocita_di_fine_allerta_al_ripristino() -> None:
    """10.3.15 giro 10 (D-F6, QF4 = A): negli 8 rami del ripristino il ciclo della velocità di fine allerta ha la forma
    del ciclo standard (memoria prima del comando, ora dell'invio, rilettura solo col comando arrivato, ripetizione ogni
    4,05 s) con la conferma della velocità ``nome_fine_allerta``."""
    rami = _rami(_automazione())
    for ident in ("Black-Out Off Vel. 0", "Black-Out Off Vel. 1", "Black-Out Off Vel. 2", "Black-Out Off Vel. 3",
                  "Black-Out Off Vel. 4", "Black-Out Off Notturna", "Black-Out Off Iperventilazione",
                  "Black-Out Off Free Cool./Heat."):
        ((precedente, passo),) = [(p, c) for p, c in _coppie(rami[ident]["sequence"])
                                  if "comando_fine_allerta" in str(c["repeat"]["sequence"][1].get("action", ""))]
        assert precedente.get("variables") == MEMORIA
        ora, comando, se, tre = passo["repeat"]["sequence"]
        assert ora["variables"] == ORA_INVIO_COMANDO
        assert comando["action"] == "shell_command.vmc_master_{{ comando_fine_allerta }}"
        assert comando["response_variable"] == ESITO
        # 10.3.15 giro 13 (A23): l'ultimo passo è l'attesa della conferma (finisce appena vale l'until)
        assert (*rilettura_se_arrivato(se), tre) == (UNO, RILETTURA, attesa_della_conferma(passo["repeat"]))
        conferma = passo["repeat"]["until"][0]["value_template"]
        assert conferma == _fine("Velocità 1", False, False).replace("== 'Velocità 1'", "== nome_fine_allerta", 1)


def test_comandi_di_velocita_fuori_ciclo_solo_quelli_voluti() -> None:
    """B1-2: nell'automazione nessun comando di velocita' resta fuori da un ciclo, tranne i 5 della Velocita' 1 nel
    ramo «Spia Velocità 1 CO₂ e/o VOC» (4, + 1 del caso QC6 del 10.3.15): il trigger chiede gia' la lettura
    «Velocità 1» da 8 s, il comando la ribadisce soltanto (con un ciclo uscirebbe al primo giro)."""
    dati = _automazione()
    tutti = list(_comandi(dati["actions"]))
    # b35 (C1-1): +1, Velocita' 0 di fine Fascia ripetuta nel ramo del ritorno della VMC; b36 (C1-5): +1, Velocita' 1
    # dello spegnimento del Calendario con gli Inquinanti ripetuta nel ramo del ritorno della VMC; b39: +1, ripetizione del
    # Comando non eseguito durante una Fascia (comando con template, nel ciclo standard); 10.3.13 (audit B1-X4): +1, la
    # velocità tenuta alla fine delle allerte con un'attesa (comando con template, nel ciclo standard); 10.3.15 giro 8
    # (g8-c2, QC6 proposta A, Foglio E6): +1, la Velocità 1 del ramo nuovo «Spia Velocità 1 CO₂ e/o VOC» che memorizza la
    # Velocità 1 scelta con gli Inquinanti partiti da 0 e la VMC a un'altra velocità: fuori dal ciclo come gli altri 4 del
    # ramo, il trigger chiede già la lettura «Velocità 1» da 8 s); 10.3.15 giro 10 (g10-f, D-F6 e QF4 = A): +8, la
    # velocità di fine allerta (comando con template) negli 8 rami del ripristino dopo il Black-Out, nel ciclo standard
    assert len(tutti) == 231
    fuori = [azione for azione, dentro in tutti if not dentro]
    assert fuori == ["shell_command.vmc_master_velocita_1"] * 5
    ramo = _rami(dati)["spia_velocita_1_inquinanti_co2_voc"]
    assert [a for a, dentro in _comandi(ramo) if not dentro] == fuori
    (trigger,) = [t for t in dati["triggers"] if t.get("id") == "spia_velocita_1_inquinanti_co2_voc"]
    assert f"and states('{LETTURA}') == 'Velocità 1'\n" in trigger["value_template"]


def test_ripristino_dopo_il_black_out_ogni_comando_nel_ciclo_standard() -> None:
    """B1-2: «Black-Out Off Vel. 0» (8 memorie PdR, Inquinanti -> Velocita' 1 e il caso senza memorie) e «Black-Out
    Off Free Cool./Heat.» (4 casi e i 2 del caso non coperto): ogni comando nel ciclo standard, uguale a quello dei
    rami «Black-Out Off Vel. 1..4, Notturna, Iperventilazione» a parte il comando; l'attesa di 12 s prima di
    spegnere le spie resta (b40: non attende se e' iniziata una Fascia con la velocita' non leggibile)."""
    rami = _rami(_automazione())
    alias_modello: set[str] = set()
    for ident in ("Black-Out Off Vel. 1", "Black-Out Off Vel. 2", "Black-Out Off Vel. 3", "Black-Out Off Vel. 4",
                  "Black-Out Off Notturna", "Black-Out Off Iperventilazione"):
        ((precedente, passo),) = _coppie_ripristino(rami[ident]["sequence"])
        _ciclo_standard(precedente, passo, fascia=False, ripristino=True)
        alias_modello.add(passo["alias"])
    (modello_alias,) = alias_modello
    attesi = {
        "Black-Out Off Vel. 0": ["velocita_0", "velocita_1", "velocita_2", "velocita_3", "velocita_4", "notturna",
                                 "freecooling", "iperventilazione", "velocita_1", "velocita_0"],
        "Black-Out Off Free Cool./Heat.": ["freecooling", "freecooling", "freecooling", "velocita_1", "velocita_1",
                                           "freecooling"],
    }
    for ident, nomi in attesi.items():
        ramo = rami[ident]
        assert all(dentro for _, dentro in _comandi(ramo)), ident
        coppie = _coppie_ripristino(ramo["sequence"])
        assert [_ciclo_standard(p, c, fascia=False, ripristino=True) for p, c in coppie] == nomi, ident
        assert all(c["alias"] == modello_alias for _, c in coppie), ident
        attesa = [p for p in ramo["sequence"] if "wait_template" in p]
        assert len(attesa) == 1 and attesa[0]["timeout"] == "00:00:12", ident
        assert attesa[0]["wait_template"] == (
            f"{{{{ states('{LETTURA}') != vel_prima_del_comando or {BLACK_OUT} or {FASCIA58} }}}}"), ident
        # b36 (scelta): il primo passo e' la velocita' scelta dall'utente prima del ripristino (test_b36_scelta); 10.3.15
        # giro 10 (D-F6, QF4 = A): poi la velocità di fine allerta (variabile e passo «if»), poi la memoria del ripristino
        assert "comando_fine_allerta" in ramo["sequence"][1]["variables"], ident
        assert ramo["sequence"][3]["variables"] == MEMORIA, ident
    # Inquinanti -> Velocita' 1: la memoria della Velocita' 0 si spegne dopo il ciclo, come prima dopo il comando
    scelta = next(p for p in rami["Black-Out Off Vel. 0"]["sequence"] if "choose" in p)
    inquinanti = next(o for o in scelta["choose"] if o["alias"] == "Inquinanti ON, Partenza Vel.0 -> Vel. 1")
    assert [list(p)[0] for p in inquinanti["sequence"]] == ["variables", "alias", "action"]
    assert inquinanti["sequence"][2]["target"]["entity_id"] == ["input_boolean.vmc_master_spia_velocita_0"]


def test_free_con_inquinanti_velocita_1_nel_ciclo_standard() -> None:
    """B1-2: «Spia Velocità Free Heating/Cooling CO₂ e/o VOC»: le 2 Velocita' 1 (Free programmato) hanno lo stesso
    ciclo del Free Cooling del primo caso, a parte il comando."""
    ramo = _rami(_automazione())["spia_velocita_freecooling_inquinanti_co2_voc"]
    assert all(dentro for _, dentro in _comandi(ramo))
    coppie = list(_coppie(ramo["sequence"]))
    assert [_ciclo_standard(p, c) for p, c in coppie] == ["freecooling", "velocita_1", "velocita_1"]
    assert all(set(c) == {"repeat"} for _, c in coppie)


def test_ogni_ciclo_dell_automazione_ha_la_rilettura_immediata() -> None:
    """B3-1: i cicli dei rami 49, 61 e 63 ora hanno 1 s, la rilettura e 3 s; anche fine Inquinanti in Free (1 s +
    rilettura + 3 s, prima 4 s) e fine Umidita' in Free (1 s + rilettura + 4 s, prima 5 s). Nessun ciclo con un
    comando di velocita' resta senza la rilettura immediata e ogni giro dura come prima (4 s, o 5 s nell'Umidita')."""
    dati = _automazione()
    rami = _rami(dati)
    for ident in ("Rip. Free Cool./Heat. No PdR", "TeVsTi Free-Heating -> Imposta Velocità 0",
                  "TeVsTi Free-Cooling -> Imposta Velocità 0"):
        ((precedente, passo),) = list(_coppie(rami[ident]["sequence"]))
        assert precedente.get("variables") == MEMORIA or ident == "Rip. Free Cool./Heat. No PdR", ident
        sequenza = passo["repeat"]["sequence"]
        # 10.3.14 (C2-N5): 1 s e rilettura solo con il comando arrivato (un passo «if» prima dell'attesa)
        assert "if" in sequenza[-3], ident
        assert [*rilettura_se_arrivato(sequenza[-2]), sequenza[-1]] == [UNO, RILETTURA, TRE], ident
        assert all(dentro for _, dentro in _comandi(rami[ident])), ident
    senza = [c for _, c in _coppie(dati["actions"])
             if "'action': 'homeassistant.update_entity'" not in str(c["repeat"]["sequence"])]
    assert senza == []
    finali = [[*rilettura_se_arrivato(c["repeat"]["sequence"][-2]), c["repeat"]["sequence"][-1]]
              for _, c in _coppie(dati["actions"])
              if "else 'Free Cooling')" in c["repeat"]["until"][0]["value_template"]]
    assert finali.count([UNO, RILETTURA, TRE]) == 2  # Rip. Free Cool./Heat. No PdR, fine Inquinanti in Free
    assert finali.count([UNO, RILETTURA, QUATTRO]) == 1  # fine Umidita' in Free
    assert len(finali) == 3


def test_inquinanti_on_iperventilazione_ciclo_delle_spie_prima() -> None:
    """B4-3: nelle 5 opzioni «Caso Velocità 0 con PdR su Velocità X o Spia Inquinanti su Velocità X» (2, 3, 4,
    Notturna, Iperventilazione) l'ordine e' lo stesso: ciclo delle spie, memoria della velocita', ciclo di comando."""
    dati = _automazione()
    opzioni: dict[str, dict[str, Any]] = {}

    def cerca(nodo: Any) -> None:
        if isinstance(nodo, dict):
            alias = " ".join(str(nodo.get("alias", "")).split())
            trovato = re.match(r"Caso Velocità 0 con PdR su Velocità (\w+) o Spia Inquinanti su Velocità \1$", alias)
            if trovato and "conditions" in nodo:
                assert trovato.group(1) not in opzioni
                opzioni[trovato.group(1)] = nodo
            for valore in nodo.values():
                cerca(valore)
        elif isinstance(nodo, list):
            for valore in nodo:
                cerca(valore)

    cerca(dati["actions"])
    assert set(opzioni) == {"1", "2", "3", "4", "Notturna", "Iperventilazione"}
    del opzioni["1"]  # la Velocita' 1 e' un caso a parte: non ha il ciclo delle spie
    for nome, opzione in opzioni.items():
        spie, memoria, comando, non_eseguito = opzione["sequence"]  # b39: + passo del Comando non eseguito
        assert non_eseguito["then"][0]["target"]["entity_id"] == "input_text.vmc_master_comando_non_eseguito", nome
        assert spie["alias"] == "Ripeti FInchè Le Spie rispettano Le Regole", nome
        assert not list(_comandi(spie)), nome
        attesi = "velocita_" + nome if nome.isdigit() else nome.lower()
        # 10.3.14 (R2): ciclo di avvio degli Inquinanti da Velocità 0, Velocità 0 anche nello stesso decimo del comando
        assert _ciclo_standard(memoria, comando, zero=True) == attesi, nome
