"""Raccolta dei risultati del controllo completo: somma i lotti e scrive il riepilogo. Solo la libreria standard
di Python (più il comando gh per scaricare gli artifact di un run di GitHub Actions).

Uso:
    python raccogli.py --cartella <dir> [--uscita <dir>] [--matrice <matrice.json>] [--riepilogo <file.md>]
        somma tutti i lotti trovati sotto <dir> (ogni cartella con conti.json è un lotto: quelle di esegui.py in
        locale o gli artifact scaricati);
    python raccogli.py --run <id del run> [--repo proprietario/nome] [--scarica <dir>] [--uscita <dir>]
        scarica con gh api (REST: repos/{repo}/actions/runs/{id}/artifacts e artifacts/{id}/zip) gli artifact
        «lotto-*» e «matrice» del run (quelli già scaricati si saltano), poi somma come sopra.

Lotti attesi: dalla matrice (matrice.json del job «prepara», o --matrice-json); senza matrice, per ogni classe
trovata i lotti 0..N-1 con N letto dai lotti stessi. Un lotto atteso senza risultati conta tutti i suoi casi come
mancanti. Controlli di esattezza: intervalli dei lotti che coprono [0, n) senza buchi né sovrapposizioni, stesso
n e stesso dominio in tutti i lotti di una classe, totale uguale a conta() della matrice, conti del lotto uguali a
quelli ricontati da fatti.tsv, una riga di esiti.jsonl per ogni caso non giusto.

Scrive in --uscita: riepilogo.md (completo), riepilogo.json, non_giusti.jsonl (tutti i casi non giusti con classe e
lotto). Conti per domanda (giro 12): somma per classe dei conti per domanda dei lotti (conti.json «domande», fatti da
esegui.py in ogni caso) in riepilogo.json (classi.<classe>.domande) e nella tabella «Conti per domanda». Con --riepilogo aggiunge il riepilogo breve a quel file (nel workflow: $GITHUB_STEP_SUMMARY, al massimo
1 MiB). Codice di uscita 0 solo se ogni caso di ogni classe è giusto (zero sbagliati, da decidere, errori, mancanti)
e non ci sono anomalie; altrimenti 1 (2 per argomenti sbagliati).
"""
import argparse
import json
import os
import re
import subprocess
import sys
import zipfile

QUI = os.path.dirname(os.path.realpath(__file__))
if QUI not in sys.path:
    sys.path.insert(0, QUI)
import comune  # noqa: E402
from comune import CODICI, VOCI  # noqa: E402

MAX_RIEPILOGO = 900_000          # byte del riepilogo breve (GITHUB_STEP_SUMMARY: 1 MiB per passo)
SENZA_SOTTOCLASSE = '(lotto senza risultati)'


# --- scaricamento ------------------------------------------------------------------------------------------------
def repo_da_git():
    try:
        url = subprocess.run(['git', '-C', QUI, 'remote', 'get-url', 'origin'], capture_output=True, text=True,
                             timeout=30).stdout.strip()
    except (OSError, subprocess.SubprocessError):
        return ''
    m = re.search(r'github\.com[:/]([^/]+)/([^/]+?)(?:\.git)?/?$', url)
    return f'{m.group(1)}/{m.group(2)}' if m else ''


def scarica(run, repo, cartella, log=print):
    """Artifact «lotto-*» e «matrice» del run in cartella/<nome>/ (quelli già scaricati si saltano)."""
    os.makedirs(cartella, exist_ok=True)
    elenco = subprocess.run(['gh', 'api', '--paginate', f'repos/{repo}/actions/runs/{run}/artifacts?per_page=100',
                             '--jq', '.artifacts[] | "\\(.id)\\t\\(.name)\\t\\(.expired)"'],
                            capture_output=True, text=True)
    if elenco.returncode != 0:
        raise SystemExit(f'gh api non riuscito: {elenco.stderr.strip()}')
    n = 0
    for riga in elenco.stdout.splitlines():
        aid, nome, scaduto = riga.split('\t')
        if not (nome.startswith('lotto-') or nome == 'matrice'):
            continue
        if scaduto == 'true':
            log(f'artifact {nome} scaduto: non scaricabile')
            continue
        dest = os.path.join(cartella, nome)
        if os.path.exists(os.path.join(dest, '.scaricato')):
            continue
        zp = os.path.join(cartella, f'{nome}.zip')
        with open(zp, 'wb') as f:
            r = subprocess.run(['gh', 'api', f'repos/{repo}/actions/artifacts/{aid}/zip'], stdout=f,
                               stderr=subprocess.PIPE)
        if r.returncode != 0:
            raise SystemExit(f'scaricamento di {nome} non riuscito: {r.stderr.decode(errors="replace").strip()}')
        os.makedirs(dest, exist_ok=True)
        with zipfile.ZipFile(zp) as z:
            for membro in z.namelist():           # niente percorsi fuori dalla cartella
                if membro.startswith('/') or '..' in membro.split('/'):
                    raise SystemExit(f'{nome}: percorso non valido nell\'artifact: {membro}')
            z.extractall(dest)
        os.remove(zp)
        open(os.path.join(dest, '.scaricato'), 'w').close()
        n += 1
    log(f'scaricati {n} artifact in {cartella}')


# --- somma -------------------------------------------------------------------------------------------------------
def trova_lotti(cartella):
    out = []
    for radice, _, file in os.walk(cartella):
        if 'conti.json' in file:
            out.append(radice)
    return sorted(out)


def ricontrolla_lotto(d, conti, anomalie):
    """Conti del lotto ricontati da fatti.tsv ed esiti.jsonl (se ci sono)."""
    nome = f'{conti["classe"]} lotto {conti["lotto"]}'
    c = conti['conti']
    if sum(c[k] for k in VOCI) != c['casi'] or c['casi'] != conti['a'] - conti['da']:
        anomalie.append(f'{nome}: conti incoerenti {c} per [{conti["da"]}, {conti["a"]})')
    esiti = comune.leggi_jsonl(os.path.join(d, 'esiti.jsonl'))
    attese = c['sbagliati'] + c['da_decidere'] + c['errori']
    pf = os.path.join(d, 'fatti.tsv')
    if os.path.exists(pf):
        fatti = comune.leggi_fatti(pf)
        fuori = [i for i in fatti if not conti['da'] <= i < conti['a']]
        r = comune.conti_vuoti()
        for v in fatti.values():
            r[CODICI[v]] += 1
        r['mancanti'] = c['casi'] - len(fatti)
        if fuori or any(r[k] != c[k] for k in VOCI):
            anomalie.append(f'{nome}: fatti.tsv dà {r} (fuori dal lotto {len(fuori)}), conti.json {c}')
        # una riga di esiti senza la sua riga di fatti (processo ucciso tra le due) non conta: il caso è mancante
        non_g = {i for i, v in fatti.items() if v != 'g'}
        per_indice = {e.get('indice'): e for e in esiti if e.get('indice') in non_g}
        esiti = [per_indice[i] for i in sorted(per_indice)]
        if set(per_indice) != non_g:
            anomalie.append(f'{nome}: {len(non_g - set(per_indice))} casi non giusti senza riga in esiti.jsonl')
    elif len(esiti) != attese or len({e.get('indice') for e in esiti}) != len(esiti):
        anomalie.append(f'{nome}: {len(esiti)} righe in esiti.jsonl per {attese} casi non giusti')
    return esiti


def somma(cartella, matrice=None, totali=None):
    """Somma dei lotti sotto cartella. matrice: lista di {classe, lotto, lotti} attesi (o None)."""
    anomalie, lotti, classi = [], {}, {}
    for d in trova_lotti(cartella):
        with open(os.path.join(d, 'conti.json'), encoding='utf-8') as f:
            conti = json.load(f)
        chiave = (conti['classe'], conti['lotto'])
        if chiave in lotti:
            anomalie.append(f'lotto {chiave} presente due volte: {lotti[chiave]["cartella"]} e {d}')
            continue
        conti['cartella'] = d
        conti['esiti'] = ricontrolla_lotto(d, conti, anomalie)
        lotti[chiave] = conti
    attesi = {}
    if matrice is not None:
        for m in matrice:
            attesi.setdefault(m['classe'], set()).add((m['lotto'], m['lotti']))
    else:
        for (cl, _), c in lotti.items():
            attesi.setdefault(cl, set()).update((i, c['lotti']) for i in range(c['lotti']))
    for (cl, lo), c in sorted(lotti.items()):
        if cl not in attesi:
            anomalie.append(f'lotto {cl} {lo} non nella matrice')
    for cl in sorted(attesi):
        nl = {n for _, n in attesi[cl]}
        if len(nl) != 1 or {i for i, _ in attesi[cl]} != set(range(next(iter(nl)))):
            anomalie.append(f'{cl}: matrice dei lotti incoerente {sorted(attesi[cl])}')
        N = max(nl)
        trovati = {lo: c for (c_cl, lo), c in lotti.items() if c_cl == cl}
        ns = {c['totale_classe'] for c in trovati.values()}
        dom = {c['dominio'] for c in trovati.values()}
        imp = {c.get('commit') for c in trovati.values()}
        n = (totali or {}).get(cl)
        if len(ns) > 1:
            anomalie.append(f'{cl}: totale della classe diverso tra i lotti {sorted(ns)}')
        if ns and n is not None and ns != {n}:
            anomalie.append(f'{cl}: totale della classe {sorted(ns)} nei lotti, {n} nella matrice')
        if n is None and ns:
            n = min(ns)
        if len(dom) > 1:
            anomalie.append(f'{cl}: domini diversi tra i lotti {sorted(dom)}')
        if len(imp) > 1:
            anomalie.append(f'{cl}: commit diversi tra i lotti {sorted(map(str, imp))}')
        tot, per, righe, intervalli = comune.conti_vuoti(), {}, [], []
        dom_cl, dom_es, dom_casi, dom_scelte = {}, {}, 0, {}
        for c in trovati.values():          # conti per domanda dei lotti (giro 12)
            comune.somma_domande(dom_cl, c.get('domande'))
            comune.somma_esempi(dom_es, c.get('domande_esempi'))
            dom_casi += c.get('domande_casi', 0)
            for d, x in (c.get('domande_scelte') or {}).items():
                dom_scelte.setdefault(d, set()).add(x)
        diverse = {d: sorted(x) for d, x in dom_scelte.items() if len(x) > 1}
        if diverse:
            anomalie.append(f'{cl}: lettere di SCELTE diverse tra i lotti {diverse}')
        for i in range(N):
            c = trovati.get(i)
            if c is not None and c['lotti'] != N:
                anomalie.append(f'{cl} lotto {i}: diviso in {c["lotti"]} lotti invece di {N}')
            if c is None:
                if n is None:
                    anomalie.append(f'{cl} lotto {i}: nessun risultato e totale della classe sconosciuto')
                    righe.append(dict(lotto=i, da=None, a=None, stato='senza risultati'))
                    continue
                da, a = comune.intervallo(n, i, N)
                mc = dict(comune.conti_vuoti(), mancanti=a - da)
                comune.somma_conti(tot, mc)
                comune.somma_conti(per.setdefault(SENZA_SOTTOCLASSE, comune.conti_vuoti()), mc)
                righe.append(dict(lotto=i, da=da, a=a, stato='senza risultati', conti=mc))
                intervalli.append((da, a))
                continue
            if n is not None and (c['da'], c['a']) != comune.intervallo(n, i, N):
                anomalie.append(f'{cl} lotto {i}: intervallo [{c["da"]}, {c["a"]}) invece di '
                                f'{list(comune.intervallo(n, i, N))}')
            intervalli.append((c['da'], c['a']))
            comune.somma_conti(tot, c['conti'])
            for s, sc in c['sottoclassi'].items():
                comune.somma_conti(per.setdefault(s, comune.conti_vuoti()), sc)
            ses = c.get('sessioni') or [{}]
            righe.append(dict(lotto=i, da=c['da'], a=c['a'], conti=c['conti'], completo=c['completo'],
                              anomalie=c.get('anomalie', []), commit=c.get('commit'),
                              casi_al_secondo=ses[-1].get('casi_al_secondo'), processi=ses[-1].get('processi'),
                              cpu_per_caso_s=ses[-1].get('cpu_per_caso_s'),
                              secondi=sum(s.get('secondi_casi', 0) for s in ses)))
            for x in c.get('anomalie', []):
                anomalie.append(f'{cl} lotto {i}: {x}')
        intervalli.sort()
        pos = 0
        for da, a in intervalli:
            if da != pos:
                anomalie.append(f'{cl}: intervalli dei lotti non contigui a {pos} (lotto che parte da {da})')
            pos = a
        if n is not None and pos != n:
            anomalie.append(f'{cl}: i lotti coprono [0, {pos}) invece di [0, {n})')
        tot['casi'] = sum(tot[k] for k in VOCI)
        classi[cl] = dict(totale=n, lotti=N, conti=tot, sottoclassi=dict(sorted(per.items())), righe=righe,
                          dominio=sorted(dom), commit=sorted(map(str, imp)),
                          domande=dict(sorted(dom_cl.items(), key=lambda x: comune.ordina_domanda(x[0]))),
                          domande_casi=dom_casi, domande_scelte={d: sorted(x) for d, x in dom_scelte.items()},
                          domande_esempi=dom_es)
    return classi, lotti, anomalie


def gruppi(lotti):
    """Casi non giusti raggruppati per (classe, esito, gruppo del primo motivo), con un esempio per gruppo."""
    g = {}
    for (cl, lo), c in sorted(lotti.items()):
        for e in c['esiti']:
            k = (cl, e.get('esito'), e.get('gruppo') or comune.chiave_motivo((e.get('motivi') or [''])[0]))
            x = g.setdefault(k, dict(classe=cl, esito=k[1], gruppo=k[2], casi=0, sottoclassi={}, esempio=None))
            x['casi'] += 1
            s = e.get('sottoclasse', '-')
            x['sottoclassi'][s] = x['sottoclassi'].get(s, 0) + 1
            if x['esempio'] is None:
                x['esempio'] = dict(id=e.get('id'), indice=e.get('indice'), lotto=lo, motivi=e.get('motivi'),
                                    istanti_diversi=e.get('istanti_diversi'), cartella=c['cartella'])
    return sorted(g.values(), key=lambda x: (x['classe'], -x['casi'], x['esito'], x['gruppo']))


def num(x):
    """Numero intero con il punto delle migliaia (1.303.540)."""
    return f'{x:,}'.replace(',', '.')


def tabella_conti(intest, righe):
    out = [f'| {intest} | casi | ' + ' | '.join(VOCI) + ' |', '|---|' + '---:|' * (len(VOCI) + 1)]
    for nome, c in righe:
        out.append(f'| {nome} | {num(sum(c[k] for k in VOCI))} | ' + ' | '.join(num(c[k]) for k in VOCI) + ' |')
    return out


def tabella_domande(classi):
    """Conti per domanda sommati sulle classi (giro 12): decide = come la proposta + come l'altra lettura + nessuna."""
    tot, per_cl, es, scelte = {}, {}, {}, {}
    casi = {cl: c.get('domande_casi', 0) for cl, c in classi.items()}
    for cl, c in classi.items():
        comune.somma_domande(tot, c.get('domande'))
        for d, v in (c.get('domande') or {}).items():
            per_cl.setdefault(d, []).append(f'{cl} {num(comune.decide(v))}')
        comune.somma_esempi(es, c.get('domande_esempi'))
        for d, x in (c.get('domande_scelte') or {}).items():
            scelte.setdefault(d, set()).update(x)
    if not tot:
        return []
    r = ['Casi contati: ' + ', '.join(f'{cl} {num(n)} di {num(classi[cl]["conti"].get("casi", 0))}'
                                      for cl, n in casi.items()) + '.', '',
         '| domanda | scelta | decide | come la proposta | come l\'altra lettura | nessuna | vista, non decide | '
         'dettagli | per classe (decide) | esempi (altra lettura) |', '|---|---|---:|---:|---:|---:|---:|---|---|---|']
    for d in sorted(tot, key=comune.ordina_domanda):
        v = tot[d]
        dett = ', '.join(f'{k} {num(n)}' for k, n in sorted(v.items()) if ':' in k)
        esempi = ', '.join(f'`{i}`' for k in sorted(es) if k.startswith(d + '|altra:') for i in es[k][:1])
        r.append(f'| {d} | {"/".join(sorted(scelte.get(d, [])))} | {num(comune.decide(v))} | {num(v.get("proposta", 0))} | '
                 f'{num(v.get("altra", 0))} | {num(v.get("nessuna", 0))} | {num(v.get("vista", 0))} | {dett} | '
                 f'{", ".join(per_cl.get(d, []))} | {esempi} |')
    return r


def riepilogo_md(classi, gr, anomalie, breve=False):
    tot = comune.conti_vuoti()
    for c in classi.values():
        comune.somma_conti(tot, c['conti'])
    ok = comune.non_giusti(tot) == 0 and not anomalie and bool(classi)
    n_casi = sum(tot[k] for k in VOCI)
    r = ['# Controllo completo: riepilogo', '']
    if ok:
        r.append(f'**ESITO: TUTTI I CASI GIUSTI** ({num(n_casi)} casi, zero non giusti, zero mancanti).')
    else:
        r.append(f'**ESITO: NON SUPERATO** — {num(comune.non_giusti(tot))} casi non giusti o mancanti su {num(n_casi)}'
                 + (f', {len(anomalie)} anomalie' if anomalie else '')
                 + ('' if classi else ', nessuna classe trovata') + '. Regola: zero casi non giusti.')
    r += ['', '## Conti per classe', '']
    r += tabella_conti('classe', [(f'{cl} ({c["lotti"]} lotti)', c['conti']) for cl, c in classi.items()])
    td = tabella_domande(classi)
    if td:
        r += ['', '## Conti per domanda (ogni caso, giro 12)', ''] + td
    if anomalie:
        r += ['', f'## Anomalie ({len(anomalie)})', '']
        r += [f'- {a}' for a in (anomalie[:100] if breve else anomalie)]
        if breve and len(anomalie) > 100:
            r.append(f'- ... altre {len(anomalie) - 100} (riepilogo.md completo nell\'artifact «riepilogo»)')
    r += ['', '## Casi non giusti per motivo', '']
    if not gr:
        r.append('Nessuno.')
    lim = 60 if breve else len(gr)
    for x in gr[:lim]:
        sott = ', '.join(f'{s} {n}' for s, n in sorted(x['sottoclassi'].items(), key=lambda y: -y[1])[:8])
        es = x['esempio']
        r += [f'### {x["classe"]} · {x["esito"]} · {num(x["casi"])} casi', '',
              f'Gruppo: `{x["gruppo"]}`', '', f'Sottoclassi: {sott}', '',
              f'Esempio: `{es["id"]}` (indice {es["indice"]}, lotto {es["lotto"]}, istanti diversi '
              f'{es["istanti_diversi"]})', '']
        r += [f'- {m}' for m in (es['motivi'] or [])]
        r.append('')
    if len(gr) > lim:
        r.append(f'... altri {len(gr) - lim} gruppi (riepilogo.md completo nell\'artifact «riepilogo»).')
    for cl, c in classi.items():
        sotto = list(c['sottoclassi'].items())
        if breve:
            sotto = [x for x in sotto if comune.non_giusti(x[1])][:150]
            titolo = f'## {cl}: sottoclassi con casi non giusti o mancanti'
        else:
            titolo = f'## {cl}: conti per sottoclasse'
        r += ['', titolo, '']
        r += tabella_conti('sottoclasse', sotto) if sotto else ['Nessuna.']
        if not breve:
            r += ['', f'## {cl}: lotti', '', '| lotto | indici | casi | non giusti | mancanti | casi/s | processi | '
                  'CPU per caso (s) | secondi | commit |', '|---:|---|---:|---:|---:|---:|---:|---:|---:|---|']
            for x in c['righe']:
                cc = x.get('conti') or comune.conti_vuoti()
                r.append(f'| {x["lotto"]} | [{x["da"]}, {x["a"]}) | {sum(cc[k] for k in VOCI)} | '
                         f'{comune.non_giusti(cc) - cc["mancanti"]} | {cc["mancanti"]} | {x.get("casi_al_secondo", "")} | '
                         f'{x.get("processi", "")} | {x.get("cpu_per_caso_s", "")} | {x.get("secondi", "")} | '
                         f'{x.get("commit", "")} |')
    return '\n'.join(r) + '\n', ok


def main(argv=None):
    ap = argparse.ArgumentParser(description='Somma dei lotti del controllo completo e riepilogo.')
    ap.add_argument('--cartella', default='')
    ap.add_argument('--run', default='')
    ap.add_argument('--repo', default='')
    ap.add_argument('--scarica', default='', help='cartella degli artifact scaricati (di base run-<id>)')
    ap.add_argument('--uscita', default='', help='cartella del riepilogo (di base la cartella dei lotti)')
    ap.add_argument('--matrice', default='', help='matrice.json del job «prepara» (lotti attesi e totali)')
    ap.add_argument('--matrice-json', default='', help='lista JSON dei lotti attesi (uscita «matrice» di prepara)')
    ap.add_argument('--totali-json', default='', help='JSON {classe: conta} (uscita «totali» di prepara)')
    ap.add_argument('--riepilogo', default='', help='file a cui aggiungere il riepilogo breve ($GITHUB_STEP_SUMMARY)')
    a = ap.parse_args(argv)
    if bool(a.cartella) == bool(a.run):
        print('serve --cartella oppure --run', file=sys.stderr)
        return 2
    cartella = a.cartella
    if a.run:
        repo = a.repo or repo_da_git()
        if not re.fullmatch(r'[\w.-]+/[\w.-]+', repo or '') or not a.run.isdigit():
            print(f'repository {repo!r} o run {a.run!r} non validi', file=sys.stderr)
            return 2
        cartella = a.scarica or f'run-{a.run}'
        scarica(a.run, repo, cartella)
    matrice, totali = None, None
    mfile = a.matrice or next((os.path.join(r, 'matrice.json') for r, _, f in os.walk(cartella)
                               if 'matrice.json' in f), '')
    if mfile and os.path.exists(mfile):
        with open(mfile, encoding='utf-8') as f:
            m = json.load(f)
        matrice, totali = m.get('matrice'), m.get('totali')
    if a.matrice_json.strip():
        matrice = json.loads(a.matrice_json)
    if a.totali_json.strip():
        totali = json.loads(a.totali_json)
    classi, lotti, anomalie = somma(cartella, matrice, totali)
    gr = gruppi(lotti)
    completo, ok = riepilogo_md(classi, gr, anomalie)
    breve, _ = riepilogo_md(classi, gr, anomalie, breve=True)
    if len(breve.encode()) > MAX_RIEPILOGO:
        breve = breve.encode()[:MAX_RIEPILOGO].decode(errors='ignore') + '\n\n... (tagliato: vedi riepilogo.md)\n'
    uscita = a.uscita or cartella
    os.makedirs(uscita, exist_ok=True)
    with open(os.path.join(uscita, 'riepilogo.md'), 'w', encoding='utf-8') as f:
        f.write(completo)
    comune.scrivi_json(os.path.join(uscita, 'riepilogo.json'),
                       dict(esito='tutti giusti' if ok else 'non superato', classi=classi, gruppi=gr,
                            anomalie=anomalie, matrice=matrice, totali=totali))
    with open(os.path.join(uscita, 'non_giusti.jsonl'), 'w', encoding='utf-8') as f:
        for (cl, lo), c in sorted(lotti.items()):
            for e in c['esiti']:
                f.write(json.dumps(dict(e, classe=cl, lotto=lo), ensure_ascii=False, sort_keys=True) + '\n')
    if a.riepilogo:
        with open(a.riepilogo, 'a', encoding='utf-8') as f:
            f.write(breve)
    print(breve.split('\n## Casi non giusti')[0])
    print(f'riepilogo completo: {os.path.join(uscita, "riepilogo.md")}')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
