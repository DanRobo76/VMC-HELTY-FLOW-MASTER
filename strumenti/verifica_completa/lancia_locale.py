"""Controllo completo in locale, come il workflow: matrice dei lotti (matrice.py), un lotto dopo l'altro con esegui.py
(ognuno riprendibile), poi la somma e il riepilogo (raccogli.py). I risultati hanno la forma degli artifact del
workflow: <uscita>/lotto-<classe>-<lotto>/, <uscita>/matrice/matrice.json, <uscita>/riepilogo/.

Uso (con il Python di Home Assistant):
    python lancia_locale.py --uscita <dir> [--classi A:4] [--dominio dominio] [--processi 1] [--limite K]
                     [--cfg <configurazione nativa4 già pronta>] [--solo-lotti 0,3] [--timeout-caso 180]
Senza --classi usa richiesta.json. Rilanciato con gli stessi argomenti riprende da dove si era fermato.
Codice di uscita: quello di raccogli.py (0 solo se tutti i casi sono giusti).
"""
import argparse
import json
import os
import subprocess
import sys

QUI = os.path.dirname(os.path.realpath(__file__))
if QUI not in sys.path:
    sys.path.insert(0, QUI)
import matrice as mx  # noqa: E402
import raccogli  # noqa: E402


def main(argv=None):
    ap = argparse.ArgumentParser(description='Controllo completo in locale (tutti i lotti uno dopo l\'altro).')
    ap.add_argument('--uscita', required=True)
    ap.add_argument('--richiesta', default=os.path.join(QUI, 'richiesta.json'))
    ap.add_argument('--classi', default='')
    ap.add_argument('--dominio', default='')
    ap.add_argument('--processi', type=int, default=1)
    ap.add_argument('--limite', type=int, default=None)
    ap.add_argument('--timeout-caso', type=float, default=None)
    ap.add_argument('--cfg', default='')
    ap.add_argument('--solo-lotti', default='', help='indici dei lotti da eseguire (gli altri solo nella somma)')
    ap.add_argument('--senza-somma', action='store_true')
    a = ap.parse_args(argv)
    r = mx.leggi_richiesta(a.richiesta)
    if a.classi.strip():
        r['classi'] = mx.classi_da_testo(a.classi, r['classi'])
    if a.dominio.strip():
        r['dominio'] = a.dominio.strip()
    if a.limite is not None:
        r['limite'] = a.limite
    if a.timeout_caso is not None:
        r['timeout_caso_s'] = a.timeout_caso
    matrice, parametri, totali = mx.costruisci(r)
    uscita = os.path.abspath(a.uscita)
    os.makedirs(os.path.join(uscita, 'matrice'), exist_ok=True)
    with open(os.path.join(uscita, 'matrice', 'matrice.json'), 'w', encoding='utf-8') as f:
        json.dump(dict(matrice=matrice, parametri=parametri, totali=totali, richiesta=r), f, ensure_ascii=False,
                  indent=1)
    solo = {int(x) for x in a.solo_lotti.split(',') if x.strip()} if a.solo_lotti.strip() else None
    print(f'{len(matrice)} lotti: ' + ', '.join(f'{c} {n}' for c, n in sorted({(m["classe"], m["lotti"])
                                                                                 for m in matrice})), flush=True)
    for m in matrice:
        if solo is not None and m['lotto'] not in solo:
            continue
        cmd = [sys.executable, os.path.join(QUI, 'esegui.py'), '--classe', m['classe'], '--lotto', str(m['lotto']),
               '--lotti', str(m['lotti']), '--dominio', parametri['dominio'], '--processi', str(a.processi),
               '--timeout-caso', str(parametri['timeout_caso_s']), '--limite', str(parametri['limite']),
               '--uscita', os.path.join(uscita, f'lotto-{m["classe"]}-{m["lotto"]}')]
        if a.cfg:
            cmd += ['--cfg', a.cfg]
        print(f'== lotto {m["classe"]} {m["lotto"]} di {m["lotti"]}', flush=True)
        rc = subprocess.run(cmd).returncode
        if rc not in (0, 3):
            print(f'lotto {m["classe"]} {m["lotto"]}: codice di uscita {rc}', flush=True)
    if a.senza_somma:
        return 0
    return raccogli.main(['--cartella', uscita, '--matrice', os.path.join(uscita, 'matrice', 'matrice.json'),
                          '--uscita', os.path.join(uscita, 'riepilogo')])


if __name__ == '__main__':
    sys.exit(main())
