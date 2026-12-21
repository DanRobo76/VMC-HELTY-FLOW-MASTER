"""Rilegge i risultati di un controllo completo dal registro (log) di un job di GitHub Actions, quando gli artifact
non si possono scaricare: il job «Stampa i risultati» (.github/workflows/stampa_risultati.yml) e il job «Somma dei
lotti e riepilogo» stampano un archivio tar.gz in base64 fra due righe di riconoscimento.

    python strumenti/verifica_completa/leggi_registro.py --run <id del run> --uscita <cartella>

Scrive in <cartella> le cartelle dei lotti (esiti.jsonl, conti.json) e il riepilogo; serve il comando gh."""
import argparse, base64, io, json, os, subprocess, tarfile

INIZIO, FINE = '=== INIZIO ARCHIVIO RISULTATI ===', '=== FINE ARCHIVIO RISULTATI ==='


def gh(percorso):
    return subprocess.run(['gh', 'api', percorso], check=True, capture_output=True).stdout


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
        return 0
    print('nessun archivio nei registri dei job del run')
    return 1


if __name__ == '__main__':
    raise SystemExit(main())
