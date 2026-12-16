"""Matrice dei lotti del controllo completo (job «prepara» del workflow verifica_completa.yml, o in locale per vedere
come si divide un lancio). Solo la libreria standard di Python.

Legge richiesta.json (accanto a questo file); gli argomenti non vuoti la sostituiscono (input del lancio a mano
del workflow). Formato di richiesta.json:
  dominio          modulo del dominio (nome in questa cartella), di base «dominio»
  classi           {classe: numero di lotti oppure "auto"}; {} = nessun lancio (il workflow non fa niente)
  casi_per_lotto   per "auto": lotti = ceil(conta(classe) / casi_per_lotto)
  processi         processi per lotto (0 = numero di CPU del runner)
  timeout_caso_s   secondi reali per un caso (oltre: errore)
  scadenza_s       secondi reali per lotto (oltre: nessun caso nuovo, i restanti mancanti; sotto il timeout del job)
  limite           solo i primi K casi di ogni lotto (0 = tutti; solo per provare il workflow)
Argomento --classi: «A:40,B:auto» (lotti per classe) oppure «A,B» (lotti da richiesta.json o "auto").

Scrive nel file --github-output (di solito $GITHUB_OUTPUT) le uscite matrice (lista JSON di {classe, lotto, lotti}),
n_lotti, parametri (JSON) e totali (JSON {classe: conta o null}); con --scrivi FILE anche matrice.json (matrice,
parametri, totali, richiesta). conta(classe) si chiede al dominio se si importa con la sola libreria standard;
altrimenti totali è null (serve solo con "auto" e per il controllo dei totali nella somma).
"""
import argparse
import importlib
import json
import math
import os
import sys

QUI = os.path.dirname(os.path.realpath(__file__))
if QUI not in sys.path:
    sys.path.insert(0, QUI)
from comune import NOME_CLASSE  # noqa: E402

MAX_LOTTI = 256          # GitHub Actions: al massimo 256 job per matrice
PREDEFINITI = dict(dominio='dominio', classi={}, casi_per_lotto=150000, processi=0, timeout_caso_s=180,
                   scadenza_s=18900, limite=0)


def leggi_richiesta(percorso):
    r = dict(PREDEFINITI)
    if percorso and os.path.exists(percorso):
        with open(percorso, encoding='utf-8') as f:
            dati = json.load(f)
        if not isinstance(dati, dict):
            raise ValueError('richiesta.json: serve un oggetto JSON')
        r.update({k: v for k, v in dati.items() if k in PREDEFINITI})
    return r


def classi_da_testo(testo, base):
    """«A:40,B:auto» -> {'A': 40, 'B': 'auto'}; «A» prende i lotti da richiesta.json (o "auto")."""
    out = {}
    for parte in testo.replace(';', ',').split(','):
        parte = parte.strip()
        if not parte:
            continue
        nome, _, lotti = parte.partition(':')
        nome, lotti = nome.strip(), lotti.strip()
        out[nome] = lotti if lotti else base.get(nome, 'auto')
    return out


def valida(r):
    if not isinstance(r['dominio'], str) or not NOME_CLASSE.match(r['dominio']) or r['dominio'].startswith('.'):
        raise ValueError(f'dominio non valido: {r["dominio"]!r}')
    if not isinstance(r['classi'], dict):
        raise ValueError('classi: serve un oggetto {classe: lotti}')
    for nome, lotti in r['classi'].items():
        if not NOME_CLASSE.match(str(nome)):
            raise ValueError(f'nome di classe non valido: {nome!r}')
        if lotti != 'auto' and not (str(lotti).isdigit() and 1 <= int(lotti) <= MAX_LOTTI):
            raise ValueError(f'lotti della classe {nome}: {lotti!r} (un numero da 1 a {MAX_LOTTI} o "auto")')
    for k in ('casi_per_lotto', 'processi', 'timeout_caso_s', 'scadenza_s', 'limite'):
        v = r[k]
        if isinstance(v, bool) or not isinstance(v, (int, float)) or v < 0:
            raise ValueError(f'{k}: {v!r} (serve un numero >= 0)')
    if r['casi_per_lotto'] < 1:
        raise ValueError('casi_per_lotto: almeno 1')
    if r['timeout_caso_s'] <= 0:
        raise ValueError('timeout_caso_s: maggiore di 0')


def totali(dominio, classi):
    """conta(classe) per ogni classe, se il dominio si importa qui (senza Home Assistant); altrimenti None."""
    if not os.path.exists(os.path.join(QUI, dominio + '.py')):
        raise ValueError(f'dominio {dominio!r}: manca {dominio}.py in strumenti/verifica_completa/')
    try:
        dom = importlib.import_module(dominio)
    except Exception as e:  # noqa: BLE001 - il dominio può avere bisogno di pacchetti che qui non ci sono
        print(f'dominio {dominio} non importabile qui ({e!r}): totali non calcolati', file=sys.stderr)
        return {c: None for c in classi}
    out = {}
    for c in classi:
        if c not in dom.CLASSI:
            raise ValueError(f'classe {c!r} non nel dominio {dominio} (classi: {", ".join(dom.CLASSI)})')
        try:
            out[c] = int(dom.conta(c))
        except Exception as e:  # noqa: BLE001 - per esempio un file del dominio che c'è solo in locale
            print(f'conta({c}) non riuscito qui ({e!r}): totale non calcolato', file=sys.stderr)
            out[c] = None
    return out


def costruisci(r):
    valida(r)
    tot = totali(r['dominio'], r['classi']) if r['classi'] else {}
    matrice = []
    for nome, lotti in r['classi'].items():
        if lotti == 'auto':
            if tot.get(nome) is None:
                raise ValueError(f'lotti "auto" per {nome}: serve conta() del dominio, che qui non si importa')
            lotti = max(1, math.ceil(tot[nome] / r['casi_per_lotto']))
        lotti = int(lotti)
        if tot.get(nome) is not None and tot[nome] < lotti:
            lotti = max(1, tot[nome])
        matrice += [dict(classe=nome, lotto=i, lotti=lotti) for i in range(lotti)]
    if len(matrice) > MAX_LOTTI:
        raise ValueError(f'{len(matrice)} lotti: GitHub Actions ne accetta al massimo {MAX_LOTTI} in una matrice '
                         f'(aumentare casi_per_lotto o lanciare le classi in più giri)')
    parametri = dict(dominio=r['dominio'], processi=int(r['processi']), timeout_caso_s=r['timeout_caso_s'],
                     scadenza_s=r['scadenza_s'], limite=int(r['limite']))
    return matrice, parametri, tot


def main(argv=None):
    ap = argparse.ArgumentParser(description='Matrice dei lotti del controllo completo.')
    ap.add_argument('--richiesta', default=os.path.join(QUI, 'richiesta.json'))
    ap.add_argument('--classi', default='')
    ap.add_argument('--dominio', default='')
    ap.add_argument('--processi', default='')
    ap.add_argument('--limite', default='')
    ap.add_argument('--github-output', default='')
    ap.add_argument('--scrivi', default='', help='scrive anche matrice.json in questo file')
    a = ap.parse_args(argv)
    r = leggi_richiesta(a.richiesta)
    if a.classi.strip():
        r['classi'] = classi_da_testo(a.classi, r['classi'])
    if a.dominio.strip():
        r['dominio'] = a.dominio.strip()
    for k in ('processi', 'limite'):
        v = getattr(a, k).strip()
        if v:
            if not v.isdigit():
                raise SystemExit(f'{k}: {v!r} non è un numero')
            r[k] = int(v)
    try:
        matrice, parametri, tot = costruisci(r)
    except ValueError as e:
        print(f'::error::{e}', file=sys.stderr)
        return 2
    uscite = dict(matrice=json.dumps(matrice, separators=(',', ':')), n_lotti=str(len(matrice)),
                  parametri=json.dumps(parametri, separators=(',', ':')), totali=json.dumps(tot, separators=(',', ':')))
    if a.github_output:
        with open(a.github_output, 'a', encoding='utf-8') as f:
            for k, v in uscite.items():
                f.write(f'{k}={v}\n')
    if a.scrivi:
        with open(a.scrivi, 'w', encoding='utf-8') as f:
            json.dump(dict(matrice=matrice, parametri=parametri, totali=tot, richiesta=r), f, ensure_ascii=False,
                      indent=1)
            f.write('\n')
    per = {}
    for m in matrice:
        per[m['classe']] = m['lotti']
    print(f'dominio {parametri["dominio"]}: ' + (', '.join(f'{c} {per[c]} lotti ({tot.get(c)} casi)' for c in per)
                                               if per else 'nessuna classe richiesta: niente da lanciare'))
    return 0


if __name__ == '__main__':
    sys.exit(main())
