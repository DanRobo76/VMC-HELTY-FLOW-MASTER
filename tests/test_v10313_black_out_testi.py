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

10.3.13 (F6, rilettura delle 50 frasi escluse con la regola alla lettera): 42 frasi corrette, restano escluse solo le 8
dei nomi della serie dei rami del Black-Out per ogni velocità in uso («Black-Out Velocità 1 [ON] …», «… [OFF,
Ripristino]»), dove la Velocità 1 è la velocità in uso memorizzata e ripristinata. Corrette: voce 17 / descrizione /
motore (al ritorno della corrente la VMC si arresta, «salvo Inquinanti» come nel Foglio A27 senza nominare la
Velocità 1), riga del Δ Temp. della tabella delle allerte (nella descrizione la nota del Calendario in sospeso con
«vedere Black-Out» chiude la riga), avviso [MOBILE] della VMC in funzione, il ramo «Velocità 1 scelta prima del
Ripristino» (senza «Black-Out» nel nome) e i passi che lo citano, i passi dei rami «Black-Out Off» e del ritorno della
Fascia, «memorizza questa velocità», il comando non confermato dello spegnimento del Calendario, la Velocità 0 degli
Inquinanti dopo il Black-Out e il motivo dello stop del ramo (ora sono scanditi anche gli «stop»: 43 frasi in tutto).
Sulla 796ed3b falliscono ``test_classe_velocita_1_mai_con_il_taglio_della_corrente`` e i tre test delle frasi corrette.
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
        testi += [(nome, s) for s in _valori(_yaml(PKG / nome), ("description", "alias", "name", "stop"))]
    testi += [("motore.py", m.group(1).replace("\\n", "\n").replace('\\"', '"'))
              for m in re.finditer(r'c\.N\("((?:[^"\\]|\\.)*)"\)', MOTORE.read_text(encoding="utf-8"))]
    # 10.3.14 (audit C2-N1 della 10.3.13): anche i nomi dei trigger copiati nel motore ('alias': ...)
    testi += [("motore.py", m.group(1)[1:-1].replace("\\'", "'").replace('\\"', '"'))
              for m in re.finditer(r"'alias': (\"(?:[^\"\\]|\\.)*\"|'(?:[^'\\]|\\.)*')",
                                   MOTORE.read_text(encoding="utf-8"))]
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

# frasi escluse: (modello che le riconosce, quante frasi, motivo). Ogni esclusione copre esattamente quelle frasi.
# 10.3.13 (F6): resta solo la serie dei nomi dei rami del Black-Out per velocità in uso (8 frasi: 5 trigger, 3 rami);
# 10.3.14 (C2-N1): 13, con le 5 copie dei nomi dei trigger nel motore, ora lette anche loro.
ESCLUSE = (
    (r"^Black-Out Velocità 1 \[(?:ON\] - \[RILEVAZIONE DISATTIVATA SE SPIA GIORNO CALENDARIO E' ON\] e \[SPIE "
     r"INQUINANTI O(?:N|FF)\] e \[SPIE FREE[A-Za-z ]+\]|OFF, Ripristino\])$",
     13,
     "nomi della serie dei rami del Black-Out per ogni velocità in uso (Velocità 0-4, Notturna, Iperventilazione, "
     "Free; solo nelle tracce): la Velocità 1 è la velocità in uso memorizzata e ripristinata (Foglio A23), la regola "
     "stessa del proprietario; il nome non si può dire senza la velocità né senza il Black-Out"),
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
    usate: dict[str, int] = dict.fromkeys((m for m, _volte, _motivo in ESCLUSE), 0)
    cattive = []
    for dove, frase in _frasi():
        if not (_VELOCITA_1.search(frase) and _CORRENTE.search(frase)):
            continue
        esclusa = [m for m, _volte, _motivo in ESCLUSE if re.search(m, frase)]
        for m in esclusa:
            usate[m] += 1
        if not esclusa:
            cattive.append(f"{dove}: «{frase}»")
    assert cattive == []
    assert usate == {m: volte for m, volte, _motivo in ESCLUSE}   # ogni esclusione copre esattamente le sue frasi


# 10.3.14 (audit C2-N1 della 10.3.13): periodi interi (il «;» non li spezza), la lettura passata a Velocità 1 e la
# ripartenza / riaccensione della VMC dopo un Black-Out nello stesso periodo (in modo implicito: «la ripartenza della
# VMC dopo un Black-Out arriva invece da una lettura fallita»)
_RIPARTE = re.compile(r"ripartenza della VMC dopo (un|il) (Black-?Out|taglio)|riaccension\w* della VMC arriva|"
                      r"VMC riparte da sola|riaccende da sola|torna leggibile a Velocit[àa] 1", re.IGNORECASE)
_LETTA_V1 = re.compile(r"passat[ao] a Velocit[àa] 1|(va|torna|riparte|ripartita|si riaccende|riaccesa) a "
                       r"Velocit[àa] 1", re.IGNORECASE)


def test_periodi_interi_senza_ripartenza_accanto_alla_velocita_1_letta() -> None:
    periodi = [(dove, p) for dove, testo in _testi()
               for p in re.split(_ABBREVIAZIONI + r"[.!?](?=\s|$)", testo)]
    cattivi = [f"{dove}: «{p[:200]}»" for dove, p in periodi if _RIPARTE.search(p) and _LETTA_V1.search(p)]
    assert cattivi == []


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


# ------------------------------------------------------------------- 10.3.13 (F6): le frasi corrette, una per una
SALVO_INQUINANTI = ("se invece la corrente manca proprio mentre la Fascia finisce o mentre si spegne l'interruttore "
                    "del Calendario, al ritorno della corrente la VMC si arresta dopo 32 Secondi (se l'interruttore è "
                    "stato spento con Inquinanti presenti, si arresta quando rientrano);")
NOTA_CALENDARIO = "con un comando del Calendario in sospeso a fine allerta riparte quel comando, vedere Black-Out;"


def _norm(testo: str) -> str:
    return " ".join(testo.split())


def _descrizioni_automazione() -> tuple[str, str]:
    """La descrizione dell'Automazione VMC Master nel package e nel motore tradotto."""
    pacchetto = _norm(_yaml(PKG / "vmc_master_automazione.txt")["description"])
    trovata = re.search(r"Automazione\(alias=c\.N\('Automazione VMC Master'\), id=[^,]+, descrizione=c\.N\(\"(.*?)\"\)",
                        MOTORE.read_text(encoding="utf-8"))
    assert trovata is not None
    return pacchetto, _norm(trovata.group(1).replace("\\n", " ").replace('\\"', '"'))


def test_voce_17_salvo_inquinanti_senza_la_velocita_1() -> None:
    """Il Black-Out a fine Fascia o allo spegnimento del Calendario: «salvo Inquinanti» (Foglio A27: la VMC si arresta
    quando rientrano) senza la Velocità 1, nella descrizione, nel motore e nella voce 17 della scheda nativa."""
    scheda = _norm(SCHEDA_NATIVA.read_text(encoding="utf-8"))
    for testo in (*_descrizioni_automazione(), scheda):
        assert testo.count(SALVO_INQUINANTI) == 1
        assert "(o va a Velocità 1, se l'interruttore" not in testo


def test_tabella_delle_allerte_rimando_al_black_out_in_fondo_alla_riga() -> None:
    """Nella descrizione (e nel motore) la nota del comando del Calendario in sospeso, con «vedere Black-Out», chiude le
    righe del Congelamento e del Δ Temp.: non è più nella frase «viene riportata a Velocità 1». Nella tabella della
    scheda nativa resta sotto il nome dell'allerta (cella a parte)."""
    for testo in _descrizioni_automazione():
        # 10.3.15 (giro 2, punto 4 delle proposte del 16-12-2026): «(subito o al più tardi quando la Velocità scelta è
        # memorizzata)» dopo «viene riportata a Velocità 1»; la nota del Calendario resta fuori dalla frase
        assert ("- Δ Temp. > 23 °C: si sceglie un'altra Velocità → viene riportata a Velocità 1 (subito o al più tardi"
                " quando la Velocità scelta è memorizzata);") in testo
        assert "- Congelamento: si sceglie un'altra Velocità → viene riportata subito a Velocità 0;" in testo
        assert testo.count(NOTA_CALENDARIO) == 2
        assert "(con un comando del Calendario in sospeso" not in testo
    scheda = SCHEDA_NATIVA.read_text(encoding="utf-8")
    assert scheda.count("(con un comando del Calendario in sospeso a fine allerta riparte quel comando, vedere "
                        "Black-Out)</td>") == 2


def test_ramo_della_velocita_1_scelta_e_avviso_senza_black_out() -> None:
    """Il ramo della Velocità 1 scelta dall'utente prima del ripristino e i passi che lo citano senza «Black-Out» nel
    nome; l'avviso [MOBILE] della VMC in funzione senza l'elenco «Velocità 1-4» nella frase del Black-Out."""
    automazione = _yaml(PKG / "vmc_master_automazione.txt")
    nomi = [_norm(s) for s in _valori(automazione, ("alias",))]
    # 10.3.15 giro 13 (g13-f2, QF2 = A): il ramo riconosce ogni velocità («Velocità scelta prima del Ripristino [»)
    assert sum(n.startswith("Velocità 1 scelta prima del Ripristino [") for n in nomi) == 2
    assert sum(n.startswith("Velocità scelta prima del Ripristino [") for n in nomi) == 1
    assert not [n for n in nomi if "Black-Out Velocità 1 scelta" in n]
    # 10.3.15 giro 14 (g14-fc): l'alias dei 9 rami gemelli nomina il ramo che riconosce subito ogni velocità
    assert sum("salvo le scelte che il ramo «Velocità scelta prima del Ripristino» riconosce subito (tasto della "
               "finestra Telecomando, velocità letta cambiata; QF2 = A): qui restano le scelte che quel ramo non vede, "
               "lette solo allo scadere;" in n for n in nomi) == 9
    assert not [n for n in nomi if "la riconosce il ramo «Velocità 1 scelta prima del Ripristino»" in n]
    assert ("Velocità scelta dall'utente prima del ripristino mantenuta (nessun ripristino, QF2 = A)"
            in _valori(automazione, ("stop",)))
    avviso = _norm(_yaml(PKG / "vmc_master.yaml")["script"]["vmc_master_notifica_velocita_diversa_da_0"]["description"])
    assert avviso.startswith("Avviso [MOBILE] richiamato dall'Automazione VMC Master quando la VMC passa a una velocità "
                             "diversa da Velocità 0 (Notturna, Iperventilazione e Free Cool./Heat. comprese), con Invio "
                             "Notifica attivo e nessun ripristino da Black-Out in corso.")
