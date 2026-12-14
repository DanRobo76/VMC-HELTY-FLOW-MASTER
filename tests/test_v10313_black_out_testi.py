"""10.3.13: testi del Black-Out e della Ripartenza della VMC (audit della 10.3.12 pubblicata, B2-N1 e B2-N2).

- B2-N1 (nota): la descrizione della «Ripartenza della VMC» diceva che OGNI velocità tornata leggibile senza un comando
  dopo un'interruzione della lettura vale come un taglio della corrente e fa rimandare l'ultima velocità letta; il
  codice scatta solo con la Velocità 1 letta senza un comando. Ora la regola è detta per la Velocità 1 letta senza che
  nessun comando l'abbia chiesta, senza il taglio della corrente nella stessa frase (package e motore tradotto).
- B2-N2 (nota): cinque testi legavano la Velocità 1 al taglio della corrente («salvo la Velocità 1 (dopo un taglio
  della corrente la velocità della VMC torna leggibile senza un comando: vale come un Black-Out…)» nella descrizione e
  nel nome di un passo del Registro Comandi e Scelte, «Non scatta se la VMC era già a Velocità 1, con un Black-Out…»
  nella Ripartenza; package e motore tradotto).

Regola del proprietario: Black-Out = la velocità in uso viene memorizzata e ripristinata; mai scrivere, nemmeno in modo
implicito, che la VMC va, torna o riparte a Velocità 1, e mai la Velocità 1 nella stessa frase del taglio della corrente
o del Black-Out. Il test di classe scandisce TUTTI i testi per l'utente: descrizioni, nomi (alias) e nomi delle entità
del package (vmc_master.yaml e vmc_master_automazione.txt), i testi del motore nativo tradotto, la scheda nativa, i
README (IT ed EN, le due copie), NOMI_NATIVI.md, strings.json e translations. La scheda della beta (package) è esclusa
per decisione del proprietario (resta quella della 9.0.0b44). Una frase finisce al punto (non dopo un'abbreviazione
come «Temp.» o «Lim.»), al punto e virgola o a un elemento di un elenco. Le frasi rimaste con la Velocità 1 e il Black-
Out sono escluse una per una, con il motivo: nessuna dice che la VMC va o riparte a Velocità 1 dopo un taglio.

Sulla 97ea01e (10.3.12 pubblicata) falliscono tutti e tre i test.
"""

from __future__ import annotations

import json
import re
from functools import lru_cache
from pathlib import Path

import yaml

RADICE = Path(__file__).resolve().parent.parent
CC = RADICE / "custom_components" / "vmc_master"
PKG = CC / "package"
MOTORE = CC / "nativa" / "motore" / "generato_fase4" / "motore.py"
SCHEDA_NATIVA = CC / "nativa" / "scheda_nativa.txt"
README = ("README.md", ".github/README.md")


class _Carica(yaml.SafeLoader):
    """YAML del package e della scheda: i tag («!secret», «!include»…) non servono per i testi."""


_Carica.add_multi_constructor("!", lambda carica, tag, nodo: None)


def _yaml(percorso: Path) -> object:
    return yaml.load(percorso.read_text(encoding="utf-8"), Loader=_Carica)  # noqa: S506 - SafeLoader


def _valori(nodo: object, chiavi: tuple[str, ...], chiave: object = None) -> list[str]:
    if isinstance(nodo, dict):
        return [s for k, v in nodo.items() for s in _valori(v, chiavi, k)]
    if isinstance(nodo, list):
        return [s for v in nodo for s in _valori(v, chiavi, chiave)]
    return [nodo] if isinstance(nodo, str) and (not chiavi or chiave in chiavi) else []


@lru_cache
def _testi() -> tuple[tuple[str, str], ...]:
    """(file, testo) di ogni testo per l'utente."""
    testi: list[tuple[str, str]] = []
    for nome in ("vmc_master.yaml", "vmc_master_automazione.txt"):
        testi += [(nome, s) for s in _valori(_yaml(PKG / nome), ("description", "alias", "name"))]
    testi += [("motore.py", m.group(1).replace("\\n", "\n").replace('\\"', '"'))
              for m in re.finditer(r'c\.N\("((?:[^"\\]|\\.)*)"\)', MOTORE.read_text(encoding="utf-8"))]
    for s in _valori(_yaml(SCHEDA_NATIVA), ("name", "title", "alt_text", "content", "text", "label")):
        testi += [("scheda_nativa.txt", b) for b in re.split(
            r"<(?:br|/?p|/?li|/?div|/?ul|/?ol|/?tr|/?td|/?h\d)[^>]*>|\n\s*\n|\n(?=\s*[-*]\s)", s)]
    for nome in (*README, "NOMI_NATIVI.md"):
        testi += [(nome, b) for b in re.split(r"\n\s*\n|\n(?=\s*(?:[-*|#>]|\d+\.)\s)|<br\s*/?>",
                                                (RADICE / nome).read_text(encoding="utf-8"))]
    for nome in ("strings.json", "translations/it.json", "translations/en.json"):
        testi += [(nome, s) for s in _valori(json.loads((CC / nome).read_text(encoding="utf-8")), ())]
    return tuple((f, " ".join(re.sub(r"<[^>]*>", " ", t).split())) for f, t in testi)


# fine di una frase: punto (non dopo un'abbreviazione), punto e virgola, nuovo elemento di un elenco
_ABBREVIAZIONI = "".join(rf"(?<!\b{a})" for a in ("Temp", "Lim", "Heat", "Cool", "es", "Vel", "Rip", r"N\.B", "nr",
                                                   "pag", "ecc", r"e\.g", r"i\.e", "vs"))
_FINE = re.compile(_ABBREVIAZIONI + r"[.!?](?=\s|$)|;|\s-\s(?=[A-ZÀ-ÚΔ])")
_VELOCITA_1 = re.compile(r"(?i)velocit[àa]\s+1\b|\bspeed\s+1\b|\bvel\.\s*1\b")
_CORRENTE = re.compile(
    r"(?i)taglio della corrente|black[\s-]?out|ripart\w*\s+da\s+sol|riaccend\w*\s+da\s+sol|riprende\w*\s+da\s+sol|"
    r"power\s+(?:cut|outage|failure|loss)|(?:restarts?|starts?\s+again|turns?\s+on\s+again)\s+(?:on\s+(?:its|their)\s+"
    r"own|by\s+itself)|mancanza\s+(?:di|della)\s+corrente|manca\s+la\s+corrente|ritorno\s+della\s+corrente|"
    r"corrente\s+torna|power\s+(?:comes\s+back|returns?|is\s+restored)")

# frasi escluse: (modello che le riconosce, motivo). Ogni esclusione deve servire ancora (controllo in fondo).
ESCLUSE = (
    (r"^Black-Out Velocità 1 \[",
     "nomi dei rami del Black-Out della VMC in uso a Velocità 1: la velocità in uso memorizzata e ripristinata "
     "(Foglio A23), non una ripartenza a Velocità 1"),
    (r"^Black-Out Velocità 1 scelta prima del Ripristino \[",
     "nomi del ramo della Velocità 1 scelta dall'utente dopo il ritorno della corrente: una scelta (Foglio A23)"),
    (r"^Velocità 1 scelta dall'utente dopo il ritorno della corrente e prima del ripristino",
     "stesso ramo: la Velocità 1 scelta dall'utente resta, il ripristino non avviene"),
    (r"^la riaccensione della VMC arriva da una lettura fallita\), .*la Velocità 1 resta, il ripristino non avviene",
     "stesso ramo: la Velocità 1 è la scelta dell'utente"),
    (r"^Velocità scelta dall'utente dopo il ritorno della corrente e prima del (?:ripristino|ritorno della Fascia)",
     "rami della velocità scelta dopo il ritorno della corrente: la Velocità 1 è nominata solo per dire che la "
     "riconosce un altro ramo"),
    (r"^la Velocità 1 scelta dall'utente la riconosce il ramo «Black-Out Velocità 1 scelta prima del Ripristino»",
     "rimando al ramo della Velocità 1 scelta dall'utente"),
    (r"^Black-Out prima della conferma -> memorizza la Velocità 1 per il ripristino dopo il Black-Out",
     "la Velocità 1 comandata e non ancora confermata è la velocità in uso memorizzata per il ripristino"),
    (r"^Inquinanti in corso: si azzerano le memorie della velocità degli Inquinanti",
     "la Velocità 1 è la scelta dell'utente o il riavvio degli Inquinanti dalla Velocità 0 (Foglio A27)"),
    (r"^Velocità 1 non confermata perché la VMC risponde al ping ma la sua velocità non si legge",
     "comando della Velocità 1 del Calendario; il Black-Out c'è solo come «senza Black-Out»"),
    (r"^Avviso \[MOBILE\] richiamato dall'Automazione VMC Master quando la VMC passa a una velocità diversa",
     "elenco delle velocità dell'avviso (Velocità 1-4); il ripristino da Black-Out è una condizione dell'avviso"),
    (r"^Δ Temp\. > 23 °C \(con un comando del Calendario in sospeso a fine allerta riparte quel comando, vedere "
     r"Black-Out\)",
     "rimando alla voce del Black-Out; la Velocità 1 è quella dell'allerta Δ Temp."),
    (r"^se invece la corrente manca proprio mentre la Fascia finisce o mentre si spegne l'interruttore del "
     r"Calendario",
     "la Velocità 1 è il comando dato spegnendo l'interruttore del Calendario con Inquinanti presenti, ripetuto al "
     "ritorno della corrente (comando dell'integrazione, non una ripartenza)"),
)

# le frasi di B2-N1 / B2-N2 (e quelle tolte nella 10.3.12), in qualunque testo per l'utente
VECCHIE = (
    r"salvo la Velocità 1 \(dopo un taglio della corrente",
    r"torna leggibile a Velocità 1",
    r"letta di nuovo, a Velocità 1, dopo un'interruzione",
    r"la Velocità 1 non è stata chiesta",
    r"Non scatta se la VMC era già a Velocità 1",
    r"ripart\w* (da sola )?a Velocità 1 dopo (un|il) (taglio|Black-Out|ritorno)",
    r"riaccende\w* (da sola )?a Velocità 1",
    r"Speed 1 after a (power|short)",
)


def _frasi() -> list[tuple[str, str]]:
    return [(f, frase.strip(" -")) for f, testo in _testi() for frase in _FINE.split(testo)]


def test_classe_velocita_1_mai_con_il_taglio_della_corrente() -> None:
    usate: set[str] = set()
    cattive = []
    for dove, frase in _frasi():
        if not (_VELOCITA_1.search(frase) and _CORRENTE.search(frase)):
            continue
        esclusa = [m for m, _motivo in ESCLUSE if re.search(m, frase)]
        usate.update(esclusa)
        if not esclusa:
            cattive.append(f"{dove}: «{frase}»")
    assert cattive == []
    assert [m for m, _motivo in ESCLUSE if m not in usate] == []   # nessuna esclusione rimasta senza frasi


def test_frasi_vecchie_della_velocita_1_tolte_ovunque() -> None:
    cattive = [f"{dove}: «{testo[:200]}»" for dove, testo in _testi() for m in VECCHIE
               if re.search(m, testo, re.IGNORECASE)]
    assert cattive == []


def test_ripartenza_della_vmc_regola_solo_per_la_velocita_1_letta() -> None:
    """B2-N1: la regola del rimando è detta per la Velocità 1 letta senza un comando (com'è nel codice), uguale nel
    package e nel motore tradotto; «Non scatta» con la Velocità 1 in una frase senza il Black-Out."""
    automazione = next(a for a in _yaml(PKG / "vmc_master.yaml")["automation"]
                       if a.get("id") == "vmc_master_ripartenza_della_vmc")
    descrizione = " ".join(automazione["description"].split())
    regola = descrizione[:descrizione.index(", si rimanda l'ultima velocità letta prima dell'interruzione")]
    assert "la velocità si legge a Velocità 1 senza che nessun comando l'abbia chiesta" in regola
    assert not _CORRENTE.search(regola)
    assert "Non scatta se l'ultima velocità letta prima dell'interruzione era la Velocità 1." in descrizione
    # la condizione del codice dice la stessa cosa: Velocità 1 letta
    condizione = automazione["conditions"][0]["value_template"]
    assert "codice_letto == 1" in condizione
    motore = MOTORE.read_text(encoding="utf-8")
    trovata = re.search(r"Ripartenza della VMC'\), id=[^,]+, descrizione=c\.N\(\"(.*?)\"\)", motore)
    assert trovata is not None
    assert " ".join(trovata.group(1).replace("\\n", " ").split()) == descrizione
