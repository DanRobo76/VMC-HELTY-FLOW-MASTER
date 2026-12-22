"""Conti per domanda (punti da decidere di modello_scelte.SCELTE, QB12 ... QG4) per il documento di Vuby (giro 11, g11-mod).

Per ogni caso e per ogni domanda che il modello tocca nel caso (etichette delle alternative passate a
modello_scelte.giudica), il caso si rivaluta con ogni lettera della domanda (le altre domande restano come in SCELTE):
- la domanda DECIDE il caso se gli esiti con le lettere non sono tutti uguali (le letture danno risultati diversi);
- il codice fa il caso COME LA PROPOSTA se con la lettera di SCELTE l'esito e' «giusto»;
- COME L'ALTRA LETTURA se con la lettera di SCELTE non e' giusto ma con un'altra lettera si' (si contano anche le
  lettere: es. «B» o «A+C»);
- NESSUNA se gli esiti cambiano ma nessuna lettera da' «giusto».
Una domanda toccata che non decide (stesso esito con ogni lettera) e' contata a parte («vista»). Un caso puo' essere
deciso da piu' domande: e' contato in ognuna. Si cambia UNA domanda alla volta (i casi che due domande decidono solo
insieme non sono contati come decisi).

Ingressi:
- grezzi del banco degli scenari o di rifai.py (un grezzo per riga, con 'id' e 'snaps': cartelle g*-scratch);
- risultati di un controllo completo nel formato di leggi_registro.py (una cartella con le cartelle dei lotti:
  esiti.jsonl, conti.json, ed eventualmente grezzi_non_giusti.jsonl.gz se scaricati dagli artifact). Dal giro 12
  esegui.py fa questi conti in OGNI caso del lotto (giusto o no) nel processo figlio, dove il grezzo c'e', e li somma
  in conti.json («domande»: {domanda: {voce: casi}}, «domande_casi», «domande_scelte», «domande_esempi»): conti.json e'
  nell'archivio stampato nel registro del job (leggi_registro.py), e --controllo li somma su tutti i lotti (conti
  esatti del run intero, anche «come la proposta»). Per i run di prima (conti.json senza «domande») da esiti.jsonl si
  contano esatti solo i casi in cui il codice segue l'altra lettura (motivo «Qxx scelta ...: il codice segue la
  lettura ...»); i casi giusti in cui la domanda decide non si possono contare senza i loro grezzi: lo script lo
  scrive. Con i grezzi dei non giusti (artifact) quei casi si rivalutano anche con le altre lettere.

uso:
    python strumenti/verifica_completa/conta_domande.py --grezzi <grezzi.jsonl> [<grezzi.jsonl> ...] [--uscita <f.json>]
    python strumenti/verifica_completa/conta_domande.py --controllo <cartella di leggi_registro.py> [--uscita <f.json>]
    python strumenti/verifica_completa/conta_domande.py --somma <parte1.json> <parte2.json> ... [--uscita <f.json>]
    (--grezzi @lista.txt: i file di grezzi da una lista, uno per riga)
    opzioni: --classi C,F (solo queste classi), --domande QF3,QF4 (solo queste domande), --esempi N (id per voce)
Controllo completo del codice a7df234 (run 50951273441, prima del giro 12: solo i non giusti):
    python strumenti/verifica_completa/leggi_registro.py --run 50951273441 --uscita /tmp/run50951273441
    python strumenti/verifica_completa/conta_domande.py --controllo /tmp/run50951273441 --uscita domande_a7df234.json
"""
from __future__ import annotations

import argparse
import gzip
import json
import os
import re
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import comune  # noqa: E402
import modello_scelte as S  # noqa: E402

_MOTIVO = re.compile(r'^(Q[A-Z]+\d*) scelta (\S+) .*?: il codice segue la lettura (\S+) ')


# --------------------------------------------------------------------------------------------- un caso
class _Registro:
    """Domande toccate durante una valutazione: avvolge modello_scelte.giudica e accetta_principale (i modelli le
    chiamano come attributi del modulo, S.giudica, quindi l'avvolgimento le vede tutte)."""

    def __init__(self):
        self.viste = set()
        self._g, self._p = S.giudica, S.accetta_principale

    def __enter__(self):
        reg = self

        def giudica(amb, pq=()):
            for d in S.domande(amb):
                if d in S.SCELTE:
                    reg.viste.add(d)
            for d in pq:
                if d in S.SCELTE:
                    reg.viste.add(d)
            return reg._g(amb, pq)

        def accetta_principale(domanda):
            if domanda in S.SCELTE:
                reg.viste.add(domanda)
            return reg._p(domanda)
        S.giudica, S.accetta_principale = giudica, accetta_principale
        return self

    def __exit__(self, *a):
        S.giudica, S.accetta_principale = self._g, self._p
        return False


def _valuta(dom, caso, grezzo):
    try:
        return dom.valuta(caso, grezzo)['esito']
    except Exception as e:  # noqa: BLE001  (un'eccezione e' un esito, come in esegui.py)
        return 'eccezione: ' + repr(e)[:80]


def conta_caso(dom, caso, grezzo, solo=None):
    """(esito con le scelte di SCELTE, {domanda: (categoria, {lettera: esito})}) per le domande toccate dal caso. Categorie: 'proposta', 'altra',
    'nessuna' (la domanda decide), 'vista' (toccata, stesso esito con ogni lettera)."""
    with _Registro() as reg:
        e0 = _valuta(dom, caso, grezzo)
    return e0, altre_lettere(dom, caso, grezzo, reg.viste, e0, solo)


def altre_lettere(dom, caso, grezzo, viste, e0, solo=None):
    """Seconda parte di conta_caso: il caso gia' valutato con le scelte di SCELTE (esito e0, domande toccate viste) si
    rivaluta con ogni altra lettera di ogni domanda toccata. esegui.py la chiama nel processo figlio dopo la valutazione
    del caso (giro 12: conti per domanda in ogni caso del controllo completo)."""
    out = {}
    if solo is None:
        solo = ()
    for d in sorted(viste):
        if solo and d not in solo:
            continue
        s = S.SCELTE[d]
        p = s['scelta']
        esiti = {p: e0}
        try:
            for x in s['opzioni']:
                if x == p:
                    continue
                s['scelta'] = x
                esiti[x] = _valuta(dom, caso, grezzo)
        finally:
            s['scelta'] = p
        if len(set(esiti.values())) == 1:
            cat = 'vista'
        elif esiti[p] == 'giusto':
            cat = 'proposta'
        elif any(v == 'giusto' for v in esiti.values()):
            cat = 'altra'
        else:
            cat = 'nessuna'
        out[d] = (cat, esiti)
    return out


def voci(d, cat, esiti):
    """Voci dei conti di una domanda in un caso: la categoria, e per 'altra' le lettere giuste ('altra:B'), per
    'proposta' le altre lettere giuste ('proposta_e:A')."""
    out = [cat]
    if cat == 'altra':
        out.append('altra:' + '+'.join(sorted(x for x, v in esiti.items() if v == 'giusto')))
    elif cat == 'proposta':
        altre = sorted(x for x, v in esiti.items() if v == 'giusto' and x != S.SCELTE[d]['scelta'])
        if altre:
            out.append('proposta_e:' + '+'.join(altre))
    return out


def compatta(per_domanda):
    """{domanda: (categoria, esiti)} -> riga compatta di domande.tsv («QC4=p QC5=a:B QC7=p:A+B QB5=v», «-» se vuoto):
    sigle di comune.SIGLE_DOMANDE, le lettere dopo i due punti."""
    parti = []
    for d in sorted(per_domanda, key=comune.ordina_domanda):
        cat, esiti = per_domanda[d]
        vv = voci(d, cat, esiti)
        parti.append(f'{d}={cat[0]}' + (':' + vv[1].split(':', 1)[1] if len(vv) > 1 else ''))
    return ' '.join(parti) or '-'


# --------------------------------------------------------------------------------------------- conti
class Conti:
    def __init__(self, esempi=3):
        self.esempi = esempi
        self.casi = defaultdict(int)                      # classe -> casi letti
        self.esiti = defaultdict(lambda: defaultdict(int))  # classe -> esito (con la scelta di SCELTE) -> n
        self.voci = defaultdict(lambda: defaultdict(int))   # (domanda, classe) -> voce -> n
        self.es = defaultdict(list)                         # (domanda, voce) -> id

    def aggiungi(self, cid, classe, esito, per_domanda):
        self.casi[classe] += 1
        self.esiti[classe][esito] += 1
        for d, (cat, esiti) in per_domanda.items():
            for v in voci(d, cat, esiti):
                self.voci[(d, classe)][v] += 1
                if len(self.es[(d, v)]) < self.esempi:
                    self.es[(d, v)].append(cid)

    def aggiungi_lotto(self, classe, conti_lotto):
        """Conti per domanda gia' fatti da esegui.py (conti.json di un lotto: «domande», «domande_casi»,
        «domande_esempi»; giro 12)."""
        self.casi[classe] += conti_lotto.get('domande_casi', 0)
        for d, v in (conti_lotto.get('domande') or {}).items():
            for k, n in v.items():
                self.voci[(d, classe)][k] += n
        for k, ids in (conti_lotto.get('domande_esempi') or {}).items():
            d, x = k.split('|', 1)
            self.es[(d, x)] = (self.es[(d, x)] + [i for i in ids if i not in self.es[(d, x)]])[:self.esempi]

    def dati(self):
        return dict(casi=dict(self.casi), esiti={c: dict(v) for c, v in self.esiti.items()}, domande=self.tabella(),
                    voci={f'{d}|{cl}': dict(v) for (d, cl), v in self.voci.items()},
                    id_esempi={f'{d}|{k}': v for (d, k), v in self.es.items()})

    def carica(self, dati):
        """Somma i conti di un file JSON scritto da dati() (una parte della lista)."""
        for c, n in dati['casi'].items():
            self.casi[c] += n
        for c, v in dati['esiti'].items():
            for e, n in v.items():
                self.esiti[c][e] += n
        for k, v in dati['voci'].items():
            d, cl = k.split('|')
            for x, n in v.items():
                self.voci[(d, cl)][x] += n
        for k, v in dati['id_esempi'].items():
            d, x = k.split('|', 1)
            self.es[(d, x)] = (self.es[(d, x)] + v)[:self.esempi]

    def tabella(self):
        righe = []
        tot = defaultdict(lambda: defaultdict(int))
        for (d, cl), v in self.voci.items():
            for k, n in v.items():
                tot[d][k] += n
        for d in sorted(tot, key=lambda q: (q[:2], int(re.sub(r'\D', '', q) or 0), q)):
            v = tot[d]
            dec = v['proposta'] + v['altra'] + v['nessuna']
            dett = ', '.join(f'{k} {n}' for k, n in sorted(v.items()) if ':' in k)
            classi = ', '.join(f'{cl} {sum(self.voci[(d, cl)][k] for k in ("proposta", "altra", "nessuna"))}'
                               for cl in sorted(self.casi) if (d, cl) in self.voci)
            righe.append(dict(domanda=d, scelta=S.SCELTE[d]['scelta'], decide=dec, proposta=v['proposta'],
                              altra=v['altra'], nessuna=v['nessuna'], vista=v['vista'], dettagli=dett, classi=classi,
                              esempi={k: self.es[(d, k)] for k in v if self.es[(d, k)]}))
        return righe

    def stampa(self, f=sys.stdout):
        print('casi letti per classe: ' + ', '.join(f'{c} {n}' for c, n in sorted(self.casi.items())), file=f)
        for c in sorted(self.esiti):
            print(f'  {c}: ' + ', '.join(f'{e} {n}' for e, n in sorted(self.esiti[c].items())), file=f)
        print('| domanda | scelta | decide | come la proposta | come l\'altra lettura | nessuna | vista, non decide | '
              'dettagli | per classe (decide) |', file=f)
        print('|---|---|---:|---:|---:|---:|---:|---|---|', file=f)
        for r in self.tabella():
            print(f'| {r["domanda"]} | {r["scelta"]} | {r["decide"]} | {r["proposta"]} | {r["altra"]} | {r["nessuna"]} | '
                  f'{r["vista"]} | {r["dettagli"]} | {r["classi"]} |', file=f)


def righe_jsonl(percorso):
    apri = gzip.open if percorso.endswith('.gz') else open
    with apri(percorso, 'rt', encoding='utf-8') as f:
        for riga in f:
            riga = riga.strip()
            if not riga:
                continue
            try:
                yield json.loads(riga)
            except json.JSONDecodeError:
                continue


def da_grezzi(dom, files, conti, classi=None, solo=None):
    for p in files:
        for r in righe_jsonl(p):
            if 'grezzo' in r and 'snaps' not in r:      # grezzi_non_giusti.jsonl.gz del controllo completo
                r = dict(r['grezzo'], id=r.get('id') or r['grezzo'].get('id'))
            cid = r.get('id', '')
            if '|' not in cid or cid.startswith('__'):
                continue
            classe = cid.split('|', 1)[0]
            if classi and classe not in classi:
                continue
            if 'snaps' not in r and not r.get('error'):
                continue
            caso = dom.caso_da_id(cid)
            e0, per = conta_caso(dom, caso, r, solo)
            conti.aggiungi(cid, classe, e0, per)


def da_controllo(cartella, classi=None, solo=None, esempi=3):
    """Controllo completo (formato di leggi_registro.py): conti dai motivi dei non giusti e dai conti dei lotti."""
    giusti, non_giusti = defaultdict(int), defaultdict(int)
    altra = defaultdict(lambda: defaultdict(int))       # domanda -> classe -> casi (motivo «Qxx scelta»)
    lettere = defaultdict(lambda: defaultdict(int))     # domanda -> «scelta del run->lettura seguita» -> casi
    come_oggi = defaultdict(lambda: defaultdict(int))   # domanda -> classe -> casi (lettura seguita = scelta di oggi)
    es = defaultdict(list)
    grezzi = []
    lotti = Conti(esempi)                               # conti per domanda di esegui.py (giro 12), se ci sono
    casi_lotti, scelte_run = defaultdict(int), defaultdict(set)
    for radice, _, nomi in sorted(os.walk(cartella)):
        if 'conti.json' in nomi and os.path.basename(radice).startswith('lotto'):
            with open(os.path.join(radice, 'conti.json'), encoding='utf-8') as f:
                c = json.load(f)
            cl = c.get('classe') or os.path.basename(radice).split('-')[1]
            tot = c.get('conti') or {}
            if classi and cl not in classi:
                continue
            giusti[cl] += tot.get('giusti', 0)
            non_giusti[cl] += sum(tot.get(k, 0) for k in ('sbagliati', 'da_decidere', 'errori', 'mancanti'))
            casi_lotti[cl] += tot.get('casi', 0)
            if c.get('domande_casi'):               # lotti di esegui.py dal giro 12
                dd = c['domande'] if not solo else {d: v for d, v in c['domande'].items() if d in solo}
                lotti.aggiungi_lotto(cl, dict(c, domande=dd))
                for d, x in (c.get('domande_scelte') or {}).items():
                    scelte_run[d].add(x)
        if 'esiti.jsonl' in nomi:
            for r in righe_jsonl(os.path.join(radice, 'esiti.jsonl')):
                cid = r.get('id', '')
                cl = cid.split('|', 1)[0]
                if classi and cl not in classi:
                    continue
                viste = set()
                for m in r.get('motivi') or []:
                    mm = _MOTIVO.match(str(m))
                    if not mm or mm.group(1) not in S.SCELTE or mm.group(1) in viste:
                        continue
                    d = mm.group(1)
                    if solo and d not in solo:
                        continue
                    viste.add(d)
                    # scelta al momento del run (nel motivo) e lettura seguita dal codice: se la lettura seguita
                    # comprende la scelta di oggi (SCELTE cambiata dopo il run) il caso e' come la proposta di oggi
                    oggi = S.SCELTE[d]['scelta'] in mm.group(3).split('/')
                    lettere[d][f'{mm.group(2)}->{mm.group(3)}'] += 1
                    if oggi:
                        come_oggi[d][cl] += 1
                        continue
                    altra[d][cl] += 1
                    if len(es[d]) < esempi:
                        es[d].append(cid)
        for n in nomi:
            if n == 'grezzi_non_giusti.jsonl.gz':
                grezzi.append(os.path.join(radice, n))
    return dict(giusti=dict(giusti), non_giusti=dict(non_giusti),
                altra={d: dict(v) for d, v in altra.items()}, lettere={d: dict(v) for d, v in lettere.items()},
                come_oggi={d: dict(v) for d, v in come_oggi.items()},
                esempi=dict(es), grezzi=grezzi, lotti=lotti, casi_lotti=dict(casi_lotti),
                scelte_run={d: sorted(x) for d, x in scelte_run.items()})


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument('--grezzi', nargs='+', help='file di grezzi (jsonl o jsonl.gz)')
    g.add_argument('--controllo', help='cartella dei risultati di un controllo completo (leggi_registro.py)')
    g.add_argument('--somma', nargs='+', help='file JSON scritti con --grezzi --uscita (parti di una lista): conti sommati')
    ap.add_argument('--classi', default='', help='solo queste classi, es. C,F')
    ap.add_argument('--domande', default='', help='solo queste domande, es. QF3,QF4')
    ap.add_argument('--esempi', type=int, default=3)
    ap.add_argument('--uscita', help='file JSON con i conti')
    a = ap.parse_args(argv)
    classi = set(x for x in a.classi.split(',') if x)
    solo = set(x for x in a.domande.split(',') if x)
    import dominio as dom   # noqa: PLC0415  (il dominio carica i modelli: solo qui)
    if a.grezzi and a.grezzi[0].startswith('@'):     # @lista.txt: un file di grezzi per riga
        with open(a.grezzi[0][1:], encoding='utf-8') as f:
            a.grezzi = [x.strip() for x in f if x.strip() and not x.startswith('#')] + a.grezzi[1:]
    conti = Conti(a.esempi)
    dati = {}
    if a.somma:
        file = []
        for p in a.somma:
            with open(p, encoding='utf-8') as f:
                conti.carica(json.load(f))
            file.append(p)
        conti.stampa()
        dati = dict(fonte='somma', file=file, **conti.dati())
    elif a.grezzi:
        da_grezzi(dom, a.grezzi, conti, classi, solo)
        conti.stampa()
        dati = dict(fonte='grezzi', file=a.grezzi, **conti.dati())
    else:
        r = da_controllo(a.controllo, classi, solo, a.esempi)
        print('controllo completo: giusti ' + ', '.join(f'{c} {n}' for c, n in sorted(r['giusti'].items())))
        print('                    non giusti ' + ', '.join(f'{c} {n}' for c, n in sorted(r['non_giusti'].items())))
        print('casi in cui il codice segue l\'altra lettura (motivo «Qxx scelta ...» dei non giusti, esatti; «come la '
              'scelta di oggi» = la lettura seguita e\' la scelta di oggi di SCELTE, cambiata dopo il run):')
        print('| domanda | scelta di oggi | come l\'altra lettura | come la scelta di oggi | scelta del run -> lettura '
              'seguita | per classe (altra lettura) | esempi |')
        print('|---|---|---:|---:|---|---|---|')
        for d in sorted(set(r['altra']) | set(r['come_oggi']),
                        key=lambda q: (q[:2], int(re.sub(r'\D', '', q) or 0), q)):
            n = sum(r['altra'].get(d, {}).values())
            m = sum(r['come_oggi'].get(d, {}).values())
            print(f'| {d} | {S.SCELTE[d]["scelta"]} | {n} | {m} | '
                  + ', '.join(f'{x} {k}' for x, k in sorted(r['lettere'][d].items())) + ' | '
                  + ', '.join(f'{c} {k}' for c, k in sorted(r['altra'].get(d, {}).items())) + ' | '
                  + ', '.join(r['esempi'].get(d, [])) + ' |')
        lc = r['lotti']
        if lc.casi:
            print('conti per domanda di OGNI caso, fatti da esegui.py nei lotti (conti.json «domande», giro 12): casi '
                  'contati ' + ', '.join(f'{c} {n} di {r["casi_lotti"].get(c, 0)}' for c, n in sorted(lc.casi.items())))
            diverse = {d: x for d, x in r['scelte_run'].items() if d in S.SCELTE and x != [S.SCELTE[d]['scelta']]}
            if diverse:
                print('ATTENZIONE: scelte del run diverse da quelle di oggi (i conti valgono con le lettere del run): '
                      + ', '.join(f'{d} run {"/".join(x)} oggi {S.SCELTE[d]["scelta"]}' for d, x in sorted(diverse.items())))
            lc.stampa()
        else:
            print('casi giusti in cui una domanda decide (codice come la proposta): NON contabili dal controllo '
                  'completo senza i conti per domanda dei lotti (esegui.py prima del giro 12), che salva solo i grezzi '
                  'dei non giusti; servono i grezzi (rifai.py sui casi, oppure --grezzi su grezzi salvati per ogni '
                  'caso)')
        if r['grezzi']:
            print(f'grezzi dei non giusti trovati ({len(r["grezzi"])} file): rivalutati con ogni lettera')
            da_grezzi(dom, r['grezzi'], conti, classi, solo)
            conti.stampa()
        dati = dict(fonte='controllo', cartella=a.controllo,
                    **{k: v for k, v in r.items() if k not in ('grezzi', 'lotti')},
                    lotti=r['lotti'].dati(), grezzi=dict(file=r['grezzi'], **conti.dati()))
    if a.uscita:
        with open(a.uscita, 'w', encoding='utf-8') as f:
            json.dump(dati, f, ensure_ascii=False, indent=1)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
