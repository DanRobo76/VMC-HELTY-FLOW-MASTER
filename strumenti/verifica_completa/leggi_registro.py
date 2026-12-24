"""Rilegge i risultati di un controllo completo dal registro (log) di un job di GitHub Actions, quando gli artifact
non si possono scaricare: il job «Stampa i risultati» (.github/workflows/stampa_risultati.yml) e il job «Somma dei
lotti e riepilogo» stampano un archivio tar.gz in base64 fra due righe di riconoscimento.

    python strumenti/verifica_completa/leggi_registro.py --run <id del run> --uscita <cartella>

Scrive in <cartella> le cartelle dei lotti (esiti.jsonl, conti.json) e il riepilogo; serve il comando gh.
Dal giro 12 conti.json di ogni lotto ha anche i conti per domanda di OGNI caso (esegui.py): alla fine si stampa la
loro somma (decide/proposta/altra/nessuna/vista per domanda); la tabella intera con le classi e gli esempi la da'
conta_domande.py --controllo <cartella>."""
import argparse, base64, io, json, os, subprocess, sys, tarfile

sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))
import comune  # noqa: E402

INIZIO, FINE = '=== INIZIO ARCHIVIO RISULTATI ===', '=== FINE ARCHIVIO RISULTATI ==='


def gh(percorso):
    return subprocess.run(['gh', 'api', percorso], check=True, capture_output=True).stdout


def somma_domande(cartella):
    """Somma dei conti per domanda dei lotti estratti (conti.json delle cartelle «lotto-*»): (domande, casi contati,
    casi dei lotti)."""
    tot, casi, n = {}, 0, 0
    for radice, _, nomi in sorted(os.walk(cartella)):
        if 'conti.json' in nomi and os.path.basename(radice).startswith('lotto'):
            with open(os.path.join(radice, 'conti.json'), encoding='utf-8') as f:
                c = json.load(f)
            comune.somma_domande(tot, c.get('domande'))
            casi += c.get('domande_casi', 0)
            n += (c.get('conti') or {}).get('casi', 0)
    return tot, casi, n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--run', required=True)
    ap.add_argument('--repo', default='DanRobo76/VMC-HELTY-FLOW-MASTER')
    ap.add_argument('--uscita', required=True)
    a = ap.parse_args()
    jobs, pagina = [], 1
    while True:     # pagine da 100 job: un run con piu' di 99 lotti ha il job della somma nella seconda pagina
        parte = json.loads(gh(f'repos/{a.repo}/actions/runs/{a.run}/jobs?per_page=100&page={pagina}'))['jobs']
        jobs += parte
        if len(parte) < 100:
            break
        pagina += 1
    for job in jobs:
        if job['name'] not in ('Stampa i risultati', 'Somma dei lotti e riepilogo'):
            continue
        righe = gh(f'repos/{a.repo}/actions/jobs/{job["id"]}/logs').decode('utf-8', 'replace').splitlines()
        # ogni riga del registro comincia con l'ora del runner e uno spazio
        testo = [r.split(' ', 1)[1] if ' ' in r else '' for r in righe]
        if INIZIO not in testo or FINE not in testo:
            continue
        dati = ''.join(t.strip() for t in testo[testo.index(INIZIO) + 1:testo.index(FINE)])
        os.makedirs(a.uscita, exist_ok=True)
        with tarfile.open(fileobj=io.BytesIO(base64.b64decode(dati)), mode='r:gz') as t:
            t.extractall(a.uscita, filter='data')
        print(f'archivio del job «{job["name"]}» estratto in {a.uscita}')
        tot, casi, n = somma_domande(a.uscita)
        if casi:
            print(f'conti per domanda (casi contati {casi} di {n}; decide/proposta/altra/nessuna/vista): '
                  + comune.riga_domande(tot))
        else:
            print('nessun conto per domanda nei lotti (run di esegui.py prima del giro 12)')
        return 0
    print('nessun archivio nei registri dei job del run')
    return 1


if __name__ == '__main__':
    raise SystemExit(main())
