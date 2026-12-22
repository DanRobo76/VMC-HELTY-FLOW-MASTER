"""Parti comuni del controllo completo (esegui.py, raccogli.py, matrice.py): solo la libreria standard di Python,
perché raccogli.py e matrice.py girano anche nei job di GitHub Actions senza Home Assistant.

File di un lotto (cartella --uscita di esegui.py):
  stato.json                    dominio, classe, lotto, intervallo di indici [da, a), impronta dei casi (ripresa)
  fatti.tsv                     una riga per caso finito: «indice<TAB>esito» (g giusto, s sbagliato,
                                d da decidere, e errore); è il segno che il caso è fatto (ripresa)
  esiti.jsonl                   solo i casi non giusti: id, indice, sottoclasse, esito, motivi brevi, istanti_diversi
  grezzi_non_giusti.jsonl.gz    i grezzi del simulatore dei casi non giusti (uno per riga, gzip a membri)
  conti.json                    conti esatti del lotto: totali e per sottoclasse (giusti, sbagliati, da_decidere,
                                errori, mancanti), tempi e velocità; conti per domanda (giro 12: «domande»,
                                «domande_casi», «domande_scelte», «domande_esempi»)
  domande.tsv                   conti per domanda di OGNI caso valutato (giusto o no), una riga per caso:
                                «indice<TAB>QC4=p QC5=a:B QC7=p:A+B QB5=v» («-» = nessuna domanda toccata); scritta
                                prima della riga di fatti.tsv (ripresa: vale solo per i casi in fatti.tsv)

Conti per domanda (giro 12, conta_domande.py): per ogni domanda di modello_scelte.SCELTE che il modello tocca nel caso,
il caso si rivaluta con ogni lettera (le altre domande come in SCELTE). Sigle: «p» = la domanda decide e il codice fa
come la proposta («p:X» = giusto anche con X), «a:X» = decide e il codice fa come l'altra lettura X (non giusto con la
proposta, giusto con X), «n» = decide e nessuna lettera dà giusto, «v» = vista (stesso esito con ogni lettera).
"""
import gzip
import json
import os
import re

FORMATO = 1
CODICI = {'g': 'giusti', 's': 'sbagliati', 'd': 'da_decidere', 'e': 'errori'}
DA_ESITO = {'giusto': 'g', 'sbagliato': 's', 'da_decidere': 'd', 'errore': 'e'}
ESITO_DA_CODICE = {v: k for k, v in DA_ESITO.items()}
VOCI = ('giusti', 'sbagliati', 'da_decidere', 'errori', 'mancanti')
NON_GIUSTI = ('sbagliati', 'da_decidere', 'errori', 'mancanti')
MAX_MOTIVO = 300          # caratteri di un motivo in esiti.jsonl
MAX_MOTIVI = 12           # motivi per caso in esiti.jsonl (gli altri contati in «motivi_omessi»)
NOME_CLASSE = re.compile(r'^[A-Za-z0-9_.\-]{1,64}$')
SIGLE_DOMANDE = {'p': 'proposta', 'a': 'altra', 'n': 'nessuna', 'v': 'vista'}
VOCI_DECIDE = ('proposta', 'altra', 'nessuna')
MAX_ESEMPI_DOMANDA = 3    # id di esempio per domanda e voce in conti.json


def intervallo(n, lotto, lotti):
    """Indici [da, a) del lotto (0 <= lotto < lotti) di una classe di n casi: lotti contigui, dimensioni che
    differiscono al massimo di 1, unione esatta di [0, n)."""
    if lotti < 1 or not 0 <= lotto < lotti:
        raise ValueError(f'lotto {lotto} fuori da 0..{lotti - 1}')
    return n * lotto // lotti, n * (lotto + 1) // lotti


def conti_vuoti():
    return {k: 0 for k in VOCI}


def somma_conti(a, b):
    for k in VOCI:
        a[k] = a.get(k, 0) + b.get(k, 0)
    return a


def non_giusti(c):
    return sum(c.get(k, 0) for k in NON_GIUSTI)


def leggi_fatti(percorso, tronca=False):
    """{indice: codice} dal file fatti.tsv. Una riga incompleta in fondo (processo interrotto mentre scriveva)
    non conta; con tronca=True viene tolta dal file. Un indice ripetuto tiene l'ultimo esito."""
    fatti = {}
    if not os.path.exists(percorso):
        return fatti
    with open(percorso, 'rb') as f:
        dati = f.read()
    completi = dati.rfind(b'\n') + 1           # dopo l'ultimo «a capo»: riga incompleta
    for riga in dati[:completi].split(b'\n'):
        if not riga:
            continue
        parti = riga.decode('ascii', 'replace').split('\t')
        if len(parti) != 2 or not parti[0].isdigit() or parti[1] not in CODICI:
            raise ValueError(f'{percorso}: riga non valida {riga[:80]!r}')
        fatti[int(parti[0])] = parti[1]
    if tronca and completi < len(dati):
        with open(percorso, 'r+b') as f:
            f.truncate(completi)
    return fatti


def leggi_jsonl(percorso):
    """Righe JSON di un file (anche .gz a più membri); una riga rovinata in fondo (interruzione) si salta."""
    if not os.path.exists(percorso):
        return []
    apri = gzip.open if percorso.endswith('.gz') else open
    righe = []
    try:
        with apri(percorso, 'rt', encoding='utf-8') as f:
            for riga in f:
                riga = riga.strip()
                if not riga:
                    continue
                try:
                    righe.append(json.loads(riga))
                except json.JSONDecodeError:
                    pass
    except (EOFError, OSError):        # gzip troncato: si tiene quello letto
        pass
    return righe


def scrivi_json(percorso, dati):
    """Scrittura atomica (file temporaneo e rename): un conti.json letto a metà non esiste mai."""
    tmp = percorso + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(dati, f, ensure_ascii=False, indent=1, sort_keys=True)
        f.write('\n')
    os.replace(tmp, percorso)


_NUMERI = re.compile(r'-?\d+(?:[.,]\d+)?')
_ELENCHI = re.compile(r'\[[^\[\]]*\]')


def chiave_motivo(motivo):
    """Gruppo di un motivo: numeri -> «#», elenchi tra parentesi quadre -> «[…]», al massimo 160 caratteri.
    «TIM: primo comando 0 a 12.35 s atteso entro 4.00 s» e «... 13.1 s ...» finiscono nello stesso gruppo."""
    s = _ELENCHI.sub('[…]', str(motivo))
    s = _NUMERI.sub('#', s)
    return ' '.join(s.split())[:160]


def motivi_brevi(motivi):
    if motivi is None:
        return [], 0
    if isinstance(motivi, str):
        motivi = [motivi]
    motivi = [str(m)[:MAX_MOTIVO] for m in motivi]
    return motivi[:MAX_MOTIVI], max(0, len(motivi) - MAX_MOTIVI)


# --------------------------------------------------------------------------------------- conti per domanda (giro 12)
def voci_domanda(sigla):
    """Sigla di una domanda in domande.tsv -> voci dei conti: 'p' -> ['proposta'], 'p:A+B' -> ['proposta',
    'proposta_e:A+B'], 'a:B' -> ['altra', 'altra:B'], 'n' -> ['nessuna'], 'v' -> ['vista']."""
    s, _, lettere = sigla.partition(':')
    voce = SIGLE_DOMANDE.get(s)
    if voce is None:
        raise ValueError(f'sigla di domanda non valida: {sigla!r}')
    if not lettere:
        return [voce]
    return [voce, ('proposta_e:' if s == 'p' else voce + ':') + lettere]


def leggi_domande_riga(testo):
    """«QC4=p QC5=a:B» -> {domanda: sigla}; «-» o vuoto -> {}."""
    out = {}
    for x in testo.split():
        if x == '-':
            continue
        d, uguale, sigla = x.partition('=')
        if not uguale or not d:
            raise ValueError(f'voce di domanda non valida: {x!r}')
        voci_domanda(sigla)
        out[d] = sigla
    return out


def leggi_domande(percorso, tronca=False):
    """{indice: {domanda: sigla}} dal file domande.tsv (come leggi_fatti: una riga incompleta in fondo non conta e con
    tronca=True viene tolta; un indice ripetuto tiene l'ultima riga)."""
    out = {}
    if not os.path.exists(percorso):
        return out
    with open(percorso, 'rb') as f:
        dati = f.read()
    completi = dati.rfind(b'\n') + 1
    for riga in dati[:completi].split(b'\n'):
        if not riga:
            continue
        parti = riga.decode('ascii', 'replace').split('\t')
        if len(parti) != 2 or not parti[0].isdigit():
            raise ValueError(f'{percorso}: riga non valida {riga[:80]!r}')
        out[int(parti[0])] = leggi_domande_riga(parti[1])
    if tronca and completi < len(dati):
        with open(percorso, 'r+b') as f:
            f.truncate(completi)
    return out


def somma_domande(acc, domande):
    """acc[domanda][voce] += n per domande = {domanda: {voce: n}} (conti.json di un lotto o di una classe)."""
    for d, v in (domande or {}).items():
        a = acc.setdefault(d, {})
        for k, n in v.items():
            a[k] = a.get(k, 0) + n
    return acc


def somma_esempi(acc, esempi, limite=MAX_ESEMPI_DOMANDA):
    for k, ids in (esempi or {}).items():
        a = acc.setdefault(k, [])
        a.extend(i for i in ids if i not in a and len(a) < limite)
    return acc


def decide(v):
    """Casi in cui la domanda decide (voci di una domanda): come la proposta + come l'altra lettura + nessuna."""
    return sum(v.get(k, 0) for k in VOCI_DECIDE)


def riga_domande(domande, ordine=None):
    """Forma compatta per il registro del job: «QC4 56/56/0/0/19» = decide/proposta/altra/nessuna/vista (+ lettere
    dell'altra lettura fra parentesi)."""
    parti = []
    for d in ordine or sorted(domande, key=ordina_domanda):
        v = domande[d]
        altre = '+'.join(f'{k.split(":", 1)[1]} {n}' for k, n in sorted(v.items()) if k.startswith('altra:'))
        parti.append(f'{d} {decide(v)}/{v.get("proposta", 0)}/{v.get("altra", 0)}/{v.get("nessuna", 0)}/'
                     f'{v.get("vista", 0)}' + (f' (altra {altre})' if altre else ''))
    return ', '.join(parti)


def ordina_domanda(q):
    """QB5 < QB12 < QC1 < ... (lettere della classe, poi il numero)."""
    return q[:2], int(re.sub(r'\D', '', q) or 0), q
