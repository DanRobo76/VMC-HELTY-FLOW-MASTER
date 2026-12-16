"""Parti comuni del controllo completo (esegui.py, raccogli.py, matrice.py): solo la libreria standard di Python,
perché raccogli.py e matrice.py girano anche nei job di GitHub Actions senza Home Assistant.

File di un lotto (cartella --uscita di esegui.py):
  stato.json                    dominio, classe, lotto, intervallo di indici [da, a), impronta dei casi (ripresa)
  fatti.tsv                     una riga per caso finito: «indice<TAB>esito» (g giusto, s sbagliato,
                                d da decidere, e errore); è il segno che il caso è fatto (ripresa)
  esiti.jsonl                   solo i casi non giusti: id, indice, sottoclasse, esito, motivi brevi, istanti_diversi
  grezzi_non_giusti.jsonl.gz    i grezzi del simulatore dei casi non giusti (uno per riga, gzip a membri)
  conti.json                    conti esatti del lotto: totali e per sottoclasse (giusti, sbagliati, da_decidere,
                                errori, mancanti), tempi e velocità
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
