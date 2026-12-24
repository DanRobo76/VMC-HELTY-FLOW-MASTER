"""Controllo completo: esegue un lotto di una classe del dominio con il simulatore del repository e valuta ogni caso.

Uso (dalla radice del repository o da qualsiasi cartella, con il Python di Home Assistant):

    python strumenti/verifica_completa/esegui.py --classe A --lotto 0 --lotti 20 --uscita risultati/A-0 \
        [--processi 4] [--dominio dominio] [--cfg <configurazione nativa4 già pronta>] [--scadenza 19200]

- Il lotto i di N (0 <= i < N) è l'intervallo contiguo di indici [n*i//N, n*(i+1)//N) della classe (n = conta).
- Simulatore del repository in modalità «lean» (come il banco degli scenari): Home Assistant vero, variante
  varianti.nativa4 (integrazione nativa del repository), avvio e riscaldamento una volta, poi un processo figlio
  (fork) per caso; configurazione costruita dal repository in una cartella temporanea (build_config.py e
  nativa4.prepara_configurazione), tolta alla fine.
- Nel processo figlio, subito dopo lo scenario: valuta(caso, grezzo) del dominio. Il grezzo si salva solo per i
  casi non giusti (al massimo --max-grezzi, --max-grezzi-gruppo per gruppo di motivo).
- Uscita (vedi comune.py): stato.json, fatti.tsv, esiti.jsonl (solo i non giusti), grezzi_non_giusti.jsonl.gz,
  domande.tsv, conti.json (conti esatti per classe e sottoclasse, conti per domanda, tempi e velocità).
- Conti per domanda (giro 12): nel processo figlio, dopo la valutazione, il caso (giusto o no) si rivaluta con ogni
  lettera di ogni domanda di modello_scelte.SCELTE che il modello ha toccato (conta_domande.altre_lettere): la riga
  compatta va in domande.tsv e le somme in conti.json («domande», «domande_casi», «domande_scelte», «domande_esempi»),
  che è nell'archivio stampato nel registro del job (leggi_registro.py, conta_domande.py --controllo); alla fine del
  lotto una riga «domande: ...» nel registro del lotto. --senza-domande li toglie.
- Riprendibile: rilanciato con gli stessi argomenti salta i casi già fatti (fatti.tsv); se il dominio è cambiato
  (impronta diversa) si ferma, salvo --ricomincia.
- Robusto: uno scenario o una valutazione che va in errore, un processo figlio che muore o che supera
  --timeout-caso è un «errore» e il lotto continua. SIGINT/SIGTERM o --scadenza: nessun caso nuovo, conti
  scritti con i casi non fatti come «mancanti».
Codice di uscita: 0 lotto completo (ogni caso ha un esito, giusto o no), 3 lotto incompleto (mancanti), 2 errore
negli argomenti o nel dominio, 1 errore del simulatore (avvio).
"""
import argparse
import gzip
import hashlib
import importlib
import importlib.util
import itertools
import json
import os
import random
import resource
import select
import shutil
import signal
import subprocess
import sys
import tempfile
import time
import traceback
import zlib

QUI = os.path.dirname(os.path.realpath(__file__))
if QUI not in sys.path:
    sys.path.insert(0, QUI)
import comune  # noqa: E402
from comune import CODICI, DA_ESITO, VOCI  # noqa: E402

ora = time.perf_counter   # tempo reale per durate, timeout e scadenza (il simulatore cambia time.time)
AZIONE_FERMA = 'ferma'
AZIONE_MEM = 'mem'


def argomenti(argv=None):
    ap = argparse.ArgumentParser(description='Controllo completo: un lotto di una classe del dominio.')
    ap.add_argument('--classe', required=True)
    ap.add_argument('--lotto', type=int, default=0, help='indice del lotto, da 0 a lotti-1')
    ap.add_argument('--lotti', type=int, default=1)
    ap.add_argument('--uscita', required=True, help='cartella dei risultati del lotto')
    ap.add_argument('--processi', type=int, default=0, help='processi figli in parallelo (0 = numero di CPU)')
    ap.add_argument('--dominio', default='dominio', help='modulo del dominio (nome in questa cartella o file .py)')
    ap.add_argument('--repo', default=None, help='radice del repository (di base quella di questo file)')
    ap.add_argument('--cfg', default=None, help='configurazione nativa4 già pronta (se ne usa una copia)')
    ap.add_argument('--timeout-caso', type=float, default=180.0, help='secondi reali per un caso (errore oltre)')
    ap.add_argument('--scadenza', type=float, default=0.0, help='secondi reali dall\'avvio: poi nessun caso nuovo')
    ap.add_argument('--max-grezzi', type=int, default=2000, help='grezzi dei non giusti salvati al massimo')
    ap.add_argument('--max-grezzi-gruppo', type=int, default=50, help='grezzi salvati per gruppo di motivo')
    ap.add_argument('--grezzi-tutti', action='store_true', help='salva il grezzo di ogni caso (solo prove)')
    ap.add_argument('--limite', type=int, default=0, help='solo i primi K casi da fare (prove)')
    ap.add_argument('--ricomincia', action='store_true', help='cancella i risultati già nella cartella')
    ap.add_argument('--senza-simulatore', action='store_true',
                    help='solo enumerazione e conti (tutti i casi da fare restano mancanti)')
    ap.add_argument('--senza-domande', action='store_true',
                    help='senza i conti per domanda (rivalutazione del caso con ogni lettera delle domande toccate)')
    ap.add_argument('--silenzioso', action='store_true')
    return ap.parse_args(argv)


def assicura_hashseed():
    """Come runner.assicura_determinismo: PYTHONHASHSEED=0 (ordine dei set di stringhe), il processo si rilancia."""
    if os.environ.get('PYTHONHASHSEED') != '0':
        env = dict(os.environ, PYTHONHASHSEED='0')
        os.execve(sys.executable, [sys.executable] + sys.argv, env)


def carica_dominio(spec):
    if spec.endswith('.py') or os.sep in spec:
        nome = 'dominio_' + os.path.splitext(os.path.basename(spec))[0]
        sp = importlib.util.spec_from_file_location(nome, os.path.abspath(spec))
        mod = importlib.util.module_from_spec(sp)
        sys.modules[nome] = mod
        sp.loader.exec_module(mod)
    else:
        mod = importlib.import_module(spec)
    manca = [x for x in ('CLASSI', 'conta', 'elenca', 'scenario', 'valuta') if not hasattr(mod, x)]
    if manca:
        raise SystemExit(f'il dominio {spec} non ha {", ".join(manca)}')
    return mod


def sottoclasse_di(dom, caso):
    """Sottoclasse di un caso: caso['sottoclasse'], altrimenti dominio.sottoclasse(caso), altrimenti il secondo campo
    dell'id separato da «|» (classe|sottoclasse|...), altrimenti «-»."""
    s = caso.get('sottoclasse')
    if s is None and hasattr(dom, 'sottoclasse'):
        s = dom.sottoclasse(caso)
    if s is None:
        parti = str(caso.get('id', '')).split('|')
        s = parti[1] if len(parti) > 1 else '-'
    return str(s)


def normalizza_scenario(s):
    """Come il banco: timeline, setup e setup_t0 a tuple (il runner confronta le azioni come tuple)."""
    s = dict(s)
    s['timeline'] = [tuple([t, tuple(a)]) for t, a in s.get('timeline', [])]
    s['setup'] = [tuple(a) for a in s.get('setup', [])]
    if 'setup_t0' in s:
        s['setup_t0'] = [tuple(a) for a in s['setup_t0']]
    return s


def commit_di(repo):
    try:
        c = subprocess.run(['git', '-C', repo, 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True,
                           timeout=30).stdout.strip()
        sporco = bool(subprocess.run(['git', '-C', repo, 'status', '--porcelain', '--', 'custom_components',
                                      'strumenti'], capture_output=True, text=True, timeout=60).stdout.strip())
        return c, sporco
    except (OSError, subprocess.SubprocessError):
        return '', None


def impronta_codice(repo, dom):
    """Impronta del codice provato e di chi lo prova: integrazione, simulatore e cartella del dominio (contenuto dei
    file, senza __pycache__). Una ripresa con un codice diverso mescolerebbe due versioni: esegui.py si ferma."""
    h = hashlib.sha256()
    cartelle = [os.path.join(repo, 'custom_components', 'vmc_master'), os.path.join(repo, 'strumenti', 'simulatore'),
                os.path.dirname(os.path.realpath(getattr(dom, '__file__', '') or QUI))]
    for c in dict.fromkeys(cartelle):
        for radice, dirs, files in os.walk(c):
            dirs[:] = sorted(d for d in dirs if d != '__pycache__')
            for f in sorted(files):
                if f.endswith('.pyc'):
                    continue
                p = os.path.join(radice, f)
                h.update(os.path.relpath(p, repo).encode('utf-8', 'replace') + b'\0')
                with open(p, 'rb') as fh:
                    h.update(fh.read())
    return h.hexdigest()[:24]


class Lotto:
    """Stato e file di un lotto (cartella --uscita)."""

    def __init__(self, a, dom, nome_dominio, repo):
        self.a, self.dom, self.repo = a, dom, repo
        self.uscita = os.path.abspath(a.uscita)
        os.makedirs(self.uscita, exist_ok=True)
        self.p = {k: os.path.join(self.uscita, f) for k, f in (
            ('stato', 'stato.json'), ('fatti', 'fatti.tsv'), ('esiti', 'esiti.jsonl'),
            ('grezzi', 'grezzi_non_giusti.jsonl.gz'), ('conti', 'conti.json'), ('domande', 'domande.tsv'))}
        if a.ricomincia:
            for f in self.p.values():
                if os.path.exists(f):
                    os.remove(f)
        if a.classe not in dom.CLASSI:
            raise SystemExit(f'classe {a.classe!r} non nel dominio (classi: {", ".join(dom.CLASSI)})')
        t = ora()
        self.n = int(dom.conta(a.classe))
        self.da, self.fino = comune.intervallo(self.n, a.lotto, a.lotti)
        self.attesi = self.fino - self.da
        self.anomalie = []
        casi = list(itertools.islice(dom.elenca(a.classe, self.da, self.fino), self.attesi + 1))
        if len(casi) != self.attesi:
            self.anomalie.append(f'elenca ha dato {len(casi)}{"+" if len(casi) > self.attesi else ""} casi '
                                 f'invece di {self.attesi}')
            casi = casi[:self.attesi]
        self.casi = casi
        ids = [c.get('id') for c in casi]
        if len(set(ids)) != len(ids) or any(i is None for i in ids):
            doppi = len(ids) - len(set(ids))
            self.anomalie.append(f'id ripetuti o mancanti nel lotto: {doppi}')
        self.sotto = [sottoclasse_di(dom, c) for c in casi]
        self.t_elenco = round(ora() - t, 3)
        impronta = hashlib.sha256(json.dumps([self.n, self.da, self.fino, casi[:1], casi[-1:]], sort_keys=True,
                                             default=str).encode()).hexdigest()[:24]
        self.commit, self.sporco = commit_di(repo)
        self.stato = dict(formato=comune.FORMATO, dominio=nome_dominio, classe=a.classe, lotto=a.lotto,
                          lotti=a.lotti, da=self.da, a=self.fino, totale_classe=self.n, impronta=impronta,
                          impronta_codice=impronta_codice(repo, dom))
        if os.path.exists(self.p['stato']):
            vecchio = json.load(open(self.p['stato'], encoding='utf-8'))
            diversi = {k: (vecchio.get(k), v) for k, v in self.stato.items() if vecchio.get(k) != v}
            if diversi:
                raise SystemExit(f'{self.uscita} contiene un altro lotto, un dominio o un codice diverso {diversi}: '
                                 f'usare un\'altra cartella o --ricomincia')
            self.sessioni = vecchio.get('sessioni', [])
        else:
            self.sessioni = []
        self.fatti = comune.leggi_fatti(self.p['fatti'], tronca=True)
        fuori = [i for i in self.fatti if not self.da <= i < self.fino]
        if fuori:
            raise SystemExit(f'{self.p["fatti"]}: {len(fuori)} indici fuori dal lotto')
        # conti per domanda dei casi gia' fatti (una riga senza la riga di fatti.tsv: caso interrotto, si rifa')
        self.domande = {i: d for i, d in comune.leggi_domande(self.p['domande'], tronca=True).items()
                        if i in self.fatti}
        self._pulisci()
        self.sessione = dict(inizio=time.strftime('%Y-%m-%dT%H:%M:%S'), commit=self.commit,
                             modifiche_non_salvate=self.sporco, processi=0, casi=0, secondi_casi=0.0,
                             configurazione_s=0.0, avvio_s=0.0, elenco_s=self.t_elenco, cpu=os.cpu_count(),
                             carico_inizio=list(os.getloadavg()), interrotta=None)
        self.stat = dict(scen_s=0.0, scen_max=0.0, val_s=0.0, val_max=0.0, dom_s=0.0, dom_max=0.0, n=0)
        self.ciclo_da = None
        self.scrivi_stato()

    # --- file ---------------------------------------------------------------------------------------------
    def _pulisci(self):
        """Ripresa: tiene in esiti.jsonl e nei grezzi solo i casi in fatti.tsv (l'ultimo per indice)."""
        non_g = {i for i, c in self.fatti.items() if c != 'g'}
        esiti = {}
        for r in comune.leggi_jsonl(self.p['esiti']):
            if r.get('indice') in non_g:
                esiti[r['indice']] = r
        mancano = sorted(non_g - set(esiti))
        if mancano:
            self.anomalie.append(f'{len(mancano)} casi non giusti senza riga in esiti.jsonl (es. {mancano[:5]})')
        with open(self.p['esiti'] + '.tmp', 'w', encoding='utf-8') as f:
            for i in sorted(esiti):
                f.write(json.dumps(esiti[i], ensure_ascii=False, sort_keys=True) + '\n')
        os.replace(self.p['esiti'] + '.tmp', self.p['esiti'])
        tieni = set(self.fatti) if self.a.grezzi_tutti else non_g
        grezzi = {}
        for r in comune.leggi_jsonl(self.p['grezzi']):
            if r.get('indice') in tieni:
                grezzi[r['indice']] = r
        self.n_grezzi, self.gruppi_grezzi, self.grezzi_omessi = 0, {}, 0
        if os.path.exists(self.p['grezzi']) or grezzi:
            with gzip.open(self.p['grezzi'] + '.tmp', 'wt', encoding='utf-8') as f:
                for i in sorted(grezzi):
                    f.write(json.dumps(grezzi[i], ensure_ascii=False) + '\n')
            os.replace(self.p['grezzi'] + '.tmp', self.p['grezzi'])
        for i, r in grezzi.items():
            if self.fatti.get(i) != 'g':
                self.n_grezzi += 1
                g = esiti.get(i, {}).get('gruppo', '')
                self.gruppi_grezzi[g] = self.gruppi_grezzi.get(g, 0) + 1
        self.grezzi_omessi = len(non_g) - self.n_grezzi

    def scrivi_stato(self):
        comune.scrivi_json(self.p['stato'], dict(self.stato, sessioni=self.sessioni + [self.sessione]))

    def apri(self):
        self.f_fatti = open(self.p['fatti'], 'a', encoding='ascii')
        self.f_esiti = open(self.p['esiti'], 'a', encoding='utf-8')

    def chiudi(self):
        for f in (getattr(self, 'f_fatti', None), getattr(self, 'f_esiti', None)):
            if f is not None and not f.closed:
                f.close()

    def registra(self, k, out):
        """Un caso finito: grezzo (se non giusto), riga di esiti (se non giusto), poi la riga di fatti (il segno)."""
        idx = self.da + k
        esito = out.get('esito')
        codice = DA_ESITO.get(esito)
        if codice is None:
            codice, out['motivi'] = 'e', [f'esito non valido dalla valutazione: {esito!r}'] + list(out.get('motivi') or [])
            esito = 'errore'
        motivi, omessi = comune.motivi_brevi(out.get('motivi'))
        gruppo = comune.chiave_motivo(motivi[0]) if motivi else ''
        grezzo = out.get('grezzo')
        if grezzo is not None and (self.a.grezzi_tutti or (
                codice != 'g' and self.n_grezzi < self.a.max_grezzi
                and self.gruppi_grezzi.get(gruppo, 0) < self.a.max_grezzi_gruppo)):
            with gzip.open(self.p['grezzi'], 'at', encoding='utf-8') as f:
                f.write(json.dumps(dict(indice=idx, id=self.casi[k].get('id'), esito=esito, grezzo=grezzo),
                                   ensure_ascii=False) + '\n')
            if codice != 'g':
                self.n_grezzi += 1
                self.gruppi_grezzi[gruppo] = self.gruppi_grezzi.get(gruppo, 0) + 1
        elif codice != 'g':
            self.grezzi_omessi += 1
        dd = out.get('domande')
        if dd is not None:
            with open(self.p['domande'], 'a', encoding='ascii') as f:
                f.write(f'{idx}\t{dd}\n')
            self.domande[idx] = comune.leggi_domande_riga(dd)
        if codice != 'g':
            riga = dict(indice=idx, id=self.casi[k].get('id'), sottoclasse=self.sotto[k], esito=esito, motivi=motivi,
                        gruppo=gruppo, istanti_diversi=out.get('istanti_diversi'), secondi=out.get('ts'))
            if omessi:
                riga['motivi_omessi'] = omessi
            self.f_esiti.write(json.dumps(riga, ensure_ascii=False, sort_keys=True) + '\n')
            self.f_esiti.flush()
        self.f_fatti.write(f'{idx}\t{codice}\n')
        self.f_fatti.flush()
        self.fatti[idx] = codice
        self.sessione['casi'] += 1
        st = self.stat
        st['n'] += 1
        for chiave, campo in (('scen', 'ts'), ('val', 'tv'), ('dom', 'td')):
            v = out.get(campo) or 0.0
            st[chiave + '_s'] += v
            st[chiave + '_max'] = max(st[chiave + '_max'], v)

    def conti(self, finale=False):
        tot, per = comune.conti_vuoti(), {}
        for k in range(len(self.casi)):
            c = self.fatti.get(self.da + k)
            voce = CODICI[c] if c else 'mancanti'
            tot[voce] += 1
            per.setdefault(self.sotto[k], comune.conti_vuoti())[voce] += 1
        tot['mancanti'] += self.attesi - len(self.casi)     # casi che elenca non ha dato
        tot['casi'] = self.attesi
        st = self.stat
        if st['n']:
            self.sessione.update(scenario_medio_s=round(st['scen_s'] / st['n'], 4), scenario_max_s=round(st['scen_max'], 3),
                                 valuta_media_s=round(st['val_s'] / st['n'], 5), valuta_max_s=round(st['val_max'], 4),
                                 domande_media_s=round(st['dom_s'] / st['n'], 5), domande_max_s=round(st['dom_max'], 4))
        secondi = self.sessione['secondi_casi'] + (ora() - self.ciclo_da if self.ciclo_da else 0.0)
        if secondi > 0:
            self.sessione['casi_al_secondo'] = round(self.sessione['casi'] / secondi, 3)
        if self.sessione['casi'] and self.sessione.get('cpu_casi_s'):
            self.sessione['cpu_per_caso_s'] = round(self.sessione['cpu_casi_s'] / self.sessione['casi'], 4)
        self.sessione['carico_fine'] = list(os.getloadavg())
        dati = dict(self.stato, conti=tot, sottoclassi=dict(sorted(per.items())), completo=tot['mancanti'] == 0,
                    **self.conti_domande(),
                    finale=finale, anomalie=self.anomalie, commit=self.commit, modifiche_non_salvate=self.sporco,
                    grezzi_salvati=self.n_grezzi, grezzi_omessi=self.grezzi_omessi,
                    sessioni=self.sessioni + [self.sessione], descrizione_classe=str(self.dom.CLASSI[self.a.classe]),
                    aggiornato=time.strftime('%Y-%m-%dT%H:%M:%S'))
        comune.scrivi_json(self.p['conti'], dati)
        self.scrivi_stato()
        return dati

    def conti_domande(self):
        """Somme per domanda dei casi del lotto (domande.tsv): {domanda: {voce: casi}}, casi contati, lettere di
        SCELTE con cui sono stati contati, primi id per voce (non «vista»)."""
        somme, esempi = {}, {}
        for k in range(len(self.casi)):
            dd = self.domande.get(self.da + k)
            if not dd:
                continue
            for d, sigla in dd.items():
                v = somme.setdefault(d, {})
                for voce in comune.voci_domanda(sigla):
                    v[voce] = v.get(voce, 0) + 1
                    if voce != 'vista':
                        e = esempi.setdefault(f'{d}|{voce}', [])
                        if len(e) < comune.MAX_ESEMPI_DOMANDA:
                            e.append(self.casi[k].get('id'))
        scelte = {}
        if somme:
            try:
                import modello_scelte  # noqa: PLC0415  (solo se ci sono domande: il dominio l'ha gia' caricato)
                scelte = {d: modello_scelte.SCELTE[d]['scelta'] for d in somme if d in modello_scelte.SCELTE}
            except ImportError:
                pass
        return dict(domande=dict(sorted(somme.items(), key=lambda x: comune.ordina_domanda(x[0]))),
                    domande_casi=sum(1 for k in range(len(self.casi)) if self.da + k in self.domande),
                    domande_scelte=scelte, domande_esempi=esempi)


# --- simulatore -------------------------------------------------------------------------------------------------

def prepara_configurazione(sim, repo, cfg_pronta, tmp, log):
    """Configurazione di Home Assistant con la variante nativa4, costruita dal repository (o copiata da --cfg)."""
    cfg = os.path.join(tmp, 'cfg_n4')
    if cfg_pronta:
        shutil.copytree(cfg_pronta, cfg)
        return cfg
    env = dict(os.environ, VMC_RADICE=repo, PYTHONDONTWRITEBYTECODE='1')
    for cmd in ([sys.executable, 'build_config.py', cfg, '--repo', repo],
                [sys.executable, '-c', 'import sys, varianti.nativa4 as v; v.prepara_configurazione(sys.argv[1])', cfg]):
        r = subprocess.run(cmd, cwd=sim, env=env, capture_output=True, text=True)
        if r.returncode != 0:
            raise RuntimeError(f'configurazione non riuscita ({cmd[1]}):\n{r.stdout[-2000:]}\n{r.stderr[-4000:]}')
        if r.stdout.strip():
            log(r.stdout.strip().splitlines()[-1])
    return cfg


class Simulatore:
    """Home Assistant avviato una volta (come runner.run_all del simulatore, modalità lean del banco), poi un
    processo figlio per caso."""

    def __init__(self, sim, cfg, inizio=None):
        self.sim, self.cfg = sim, cfg
        if sim not in sys.path:
            sys.path.insert(0, sim)
        os.chdir(sim)
        import asyncio
        import logging
        import runner
        import scen
        import simlib
        import tracce
        import vclock
        import fakevmc
        self.runner, self.simlib, self.vclock = runner, simlib, vclock
        if inizio is not None:           # orologio della classe (dominio.orologio, es. Classe E: la sera)
            vclock.START_EPOCH[0] = inizio
        # lean (come il banco): la traccia completa non si esporta
        tracce.Traccia.esporta = lambda self_, t0: ([], {})
        tracce.comprimi = lambda d: ''
        orig = runner.do_action

        async def do_action(a):          # azioni in più del banco: ('mem', chiave) e ('ferma', id della logica)
            if a[0] == AZIONE_MEM:
                import varianti.nativa4 as n4
                vmc = n4.STATO.get('vmc')
                try:
                    st = vmc.memoria.stato(a[1]) if hasattr(vmc.memoria, 'stato') else None
                except Exception as e:  # noqa: BLE001 - lo annota come il banco
                    st = f'ERR {e}'
                runner.REC.events.append((vclock._V[0], 'mem', a[1], getattr(st, 'state', st)))
                return
            if a[0] == AZIONE_FERMA:
                import varianti.nativa4 as n4
                vmc = n4.STATO.get('vmc')
                for x in vmc.motore.automazioni:
                    if x.entity_id.endswith(a[1]):
                        await x.ferma()
                        runner.REC.events.append((vclock._V[0], 'ferma', x.entity_id))
                return
            return await orig(a)
        runner.do_action = do_action
        # avvio e riscaldamento: come runner.run_all
        logging.disable(logging.CRITICAL)
        random.seed(runner.SEME)
        var = runner.carica_variante('varianti.nativa4')
        loop = vclock.VLoop()
        asyncio.set_event_loop(loop)
        simlib.installa_esecutori(loop)
        TR = tracce.TR

        def dopo_setup(hass):
            TR.reset()
            fakevmc.EVENTI = TR.ev
            TR.installa(hass)
            TR.istantanea(hass)

        async def warm():
            runner.install_patch()
            hass = await simlib.boot(cfg, var, dopo_setup)
            runner.install_listeners(hass)
            await scen.base_setup()
            await simlib.wait(300)
            TR.istantanea(hass)
        loop.run_until_complete(warm())
        sys.excepthook = sys.__excepthook__
        self.loop = loop

    conta_domande = None        # modulo conta_domande se si fanno i conti per domanda (giro 12)

    def figlio(self, dom, caso, wfd):
        """Nel processo figlio: scenario, grezzo, valutazione; scrive il risultato compatto nel tubo ed esce."""
        signal.signal(signal.SIGINT, signal.SIG_DFL)
        signal.signal(signal.SIGTERM, signal.SIG_DFL)
        out = dict(esito='errore', motivi=['nessun risultato'])
        try:
            self.simlib.fork_prepare_child()
            t0 = time.perf_counter()
            try:
                sc = normalizza_scenario(dom.scenario(caso))
            except Exception:  # noqa: BLE001
                out = dict(esito='errore', motivi=errore_breve('scenario(caso)'))
                raise _Fatto
            random.seed(zlib.crc32(sc['id'].encode('utf-8')) ^ self.runner.SEME)
            try:
                res = self.loop.run_until_complete(self.runner.run_scenario(sc))
            except BaseException:  # noqa: BLE001 - come runner.child
                out = dict(esito='errore', motivi=errore_breve('simulatore'),
                           grezzo=dict(id=sc['id'], error=traceback.format_exc()[-2000:]))
                raise _Fatto
            res.pop('trz', None)
            grezzo = json.loads(json.dumps(res))
            ts = time.perf_counter() - t0
            cd = self.conta_domande
            try:
                if cd is not None:
                    with cd._Registro() as reg:      # domande di SCELTE toccate dal modello (giro 12)
                        v = dom.valuta(caso, grezzo)
                else:
                    v = dom.valuta(caso, grezzo)
                v = dict(v) if v is not None else {}
            except Exception:  # noqa: BLE001
                out = dict(esito='errore', motivi=errore_breve('valuta'), grezzo=grezzo, ts=ts)
                raise _Fatto
            tv = time.perf_counter() - t0 - ts
            motivi = v.get('motivi')
            out = dict(esito=v.get('esito'), motivi=[motivi] if isinstance(motivi, str) else list(motivi or []),
                       istanti_diversi=v.get('istanti_diversi'), ts=round(ts, 4), tv=round(tv, 5))
            if cd is not None:
                try:
                    out['domande'] = cd.compatta(cd.altre_lettere(dom, caso, grezzo, reg.viste, v.get('esito')))
                except Exception:  # noqa: BLE001  (i conti per domanda non cambiano l'esito del caso)
                    out['domande'] = None
                out['td'] = round(time.perf_counter() - t0 - ts - tv, 5)
            if out['esito'] != 'giusto' or getattr(self, 'grezzi_tutti', False):
                out['grezzo'] = grezzo
        except _Fatto:
            pass
        except BaseException:  # noqa: BLE001
            out = dict(esito='errore', motivi=errore_breve('processo figlio'))
        try:
            dati = json.dumps(out, ensure_ascii=False, default=str).encode('utf-8')
        except Exception:  # noqa: BLE001
            dati = json.dumps(dict(esito='errore', motivi=['risultato non serializzabile'])).encode()
        try:
            with os.fdopen(wfd, 'wb') as f:
                f.write(dati)
        finally:
            os._exit(0)


class _Fatto(Exception):
    pass


def errore_breve(dove):
    """Motivi di un'eccezione: «dove: Tipo: messaggio» (gruppo del motivo) e la riga del codice che l'ha data."""
    tipo, ecc, tb = sys.exc_info()
    primo = f'{dove}: ' + ''.join(traceback.format_exception_only(tipo, ecc)).strip().replace('\n', ' ')
    righe = traceback.extract_tb(tb)
    dove_riga = f'in {os.path.basename(righe[-1].filename)}:{righe[-1].lineno} {righe[-1].name}' if righe else ''
    return [primo[:280], dove_riga]


def cpu_usata():
    """Secondi di CPU (utente e sistema) di questo processo e dei processi figli già raccolti."""
    a, b = resource.getrusage(resource.RUSAGE_SELF), resource.getrusage(resource.RUSAGE_CHILDREN)
    return a.ru_utime + a.ru_stime + b.ru_utime + b.ru_stime


def esegui_casi(sim, lotto, dom, todo, processi, timeout_caso, fine_entro, log):
    """Ciclo dei processi figli. Restituisce il motivo dell'interruzione (None se tutti i casi sono stati fatti)."""
    fermo = {'motivo': None}

    def ferma(signum, frame):
        if fermo['motivo'] is not None:
            raise KeyboardInterrupt
        fermo['motivo'] = f'segnale {signal.Signals(signum).name}'
    vecchi = {s: signal.signal(s, ferma) for s in (signal.SIGINT, signal.SIGTERM)}
    running = {}            # pid -> [k, fd, inizio, pezzi, timeout]
    i = errori_fork = 0
    t_inizio = ora()
    t_stampa = t_conti = t_inizio
    lotto.ciclo_da = t_inizio
    cpu_inizio = cpu_usata()
    fatti_inizio = lotto.sessione['casi']
    try:
        while True:
            if fine_entro and ora() > fine_entro and fermo['motivo'] is None:
                fermo['motivo'] = 'scadenza'
            while i < len(todo) and len(running) < processi and fermo['motivo'] is None:
                k = todo[i]
                tubo = None
                try:
                    tubo = os.pipe()
                    r, w = tubo
                    pid = os.fork()
                except OSError as e:             # memoria o processi esauriti: si riprova dopo, poi ci si ferma
                    for fd in tubo or ():
                        os.close(fd)
                    errori_fork += 1
                    log(f'fork non riuscito ({e!r}), tentativo {errori_fork}')
                    if errori_fork >= 20:
                        fermo['motivo'] = f'fork non riuscito: {e!r}'
                    time.sleep(1)
                    break
                errori_fork = 0
                i += 1
                if pid == 0:
                    os.close(r)
                    sim.figlio(dom, lotto.casi[k], w)
                os.close(w)
                running[pid] = [k, r, ora(), [], False]
            if not running:
                if i >= len(todo) or fermo['motivo'] is not None:
                    break
                continue                         # fork non riuscito: si riprova
            fds = {v[1]: pid for pid, v in running.items()}
            try:
                pronti, _, _ = select.select(list(fds), [], [], 0.5)
            except InterruptedError:
                pronti = []
            for fd in pronti:
                pid = fds[fd]
                pezzo = os.read(fd, 1 << 20)
                if pezzo:
                    running[pid][3].append(pezzo)
                    continue
                os.close(fd)
                _, stato_figlio = os.waitpid(pid, 0)
                k, _, t0, pezzi, scaduto = running.pop(pid)
                try:
                    out = json.loads(b''.join(pezzi))
                except (ValueError, UnicodeDecodeError):
                    if scaduto == 'fermato':
                        continue                     # fermato da noi (segnale o scadenza): resta mancante
                    if scaduto:
                        out = dict(esito='errore', motivi=[f'timeout: più di {timeout_caso:.0f} s reali'])
                    else:
                        out = dict(esito='errore', motivi=['processo figlio senza risultato (codice di uscita '
                                                           f'{os.waitstatus_to_exitcode(stato_figlio)})'])
                lotto.registra(k, out)
            adesso = ora()
            for pid, v in running.items():
                if not v[4] and adesso - v[2] > timeout_caso:
                    v[4] = True
                    os.kill(pid, signal.SIGKILL)
            if fermo['motivo'] is not None:
                for pid, v in running.items():
                    if not v[4]:
                        v[4] = 'fermato'
                        os.kill(pid, signal.SIGKILL)
            if adesso - t_stampa > 30:
                t_stampa = adesso
                fatti = lotto.sessione['casi'] - fatti_inizio
                el = adesso - t_inizio
                resto = len(todo) - fatti
                log(f'{fatti}/{len(todo)} in {el:.0f} s ({fatti / el:.2f} casi/s), mancano {resto}, '
                    f'circa {resto / max(fatti / el, 1e-9) / 60:.0f} min')
            if adesso - t_conti > 60:
                t_conti = adesso
                lotto.conti()
    finally:
        lotto.sessione['secondi_casi'] = round(lotto.sessione['secondi_casi'] + ora() - t_inizio, 2)
        lotto.sessione['cpu_casi_s'] = round(lotto.sessione.get('cpu_casi_s', 0.0) + cpu_usata() - cpu_inizio, 2)
        lotto.ciclo_da = None
        for s, h in vecchi.items():
            signal.signal(s, h)
        for pid in list(running):
            try:
                os.kill(pid, signal.SIGKILL)
                os.waitpid(pid, 0)
            except OSError:
                pass
    return fermo['motivo']


def main(argv=None):
    a = argomenti(argv)
    if not a.senza_simulatore:
        assicura_hashseed()
    t_avvio = ora()
    fine_entro = t_avvio + a.scadenza if a.scadenza > 0 else 0
    repo = os.path.abspath(a.repo or os.path.join(QUI, '..', '..'))
    sim = os.path.join(repo, 'strumenti', 'simulatore')
    os.environ['VMC_RADICE'] = repo
    log = (lambda m: None) if a.silenzioso else (lambda m: print(time.strftime('%H:%M:%S'), m, flush=True))
    if a.lotti < 1 or not 0 <= a.lotto < a.lotti:
        print(f'lotto {a.lotto} fuori da 0..{a.lotti - 1}', file=sys.stderr)
        return 2
    dom = carica_dominio(a.dominio)
    lotto = Lotto(a, dom, a.dominio, repo)
    for x in lotto.anomalie:
        log('ANOMALIA: ' + x)
    todo = [k for k in range(len(lotto.casi)) if lotto.da + k not in lotto.fatti]
    if a.limite > 0:
        todo = todo[:a.limite]
    log(f'classe {a.classe}: {lotto.n} casi; lotto {a.lotto} di {a.lotti} = indici [{lotto.da}, {lotto.fino}) '
        f'({lotto.attesi} casi); già fatti {len(lotto.fatti)}, da fare {len(todo)}')
    lotto.conti()
    if not todo or a.senza_simulatore:
        dati = lotto.conti(finale=True)
        return riassunto(dati, log)
    processi = a.processi if a.processi > 0 else (os.cpu_count() or 1)
    lotto.sessione['processi'] = processi
    tmp = tempfile.mkdtemp(prefix='verifica_completa_')
    try:
        t = ora()
        try:
            cfg = prepara_configurazione(sim, repo, a.cfg and os.path.abspath(a.cfg), tmp, log)
            lotto.sessione['configurazione_s'] = round(ora() - t, 2)
            t = ora()
            orologio = getattr(dom, 'orologio', None)
            simulatore = Simulatore(sim, cfg, orologio(a.classe) if orologio else None)
            simulatore.grezzi_tutti = a.grezzi_tutti
            if not a.senza_domande:
                import conta_domande  # noqa: PLC0415
                simulatore.conta_domande = conta_domande
            lotto.sessione['avvio_s'] = round(ora() - t, 2)
        except BaseException as e:  # noqa: BLE001
            traceback.print_exc()
            lotto.anomalie.append(f'simulatore non avviato: {e!r}'[:500])
            lotto.sessione['interrotta'] = 'avvio del simulatore non riuscito'
            lotto.conti(finale=True)
            return 1
        log(f'configurazione {lotto.sessione["configurazione_s"]} s, avvio e riscaldamento '
            f'{lotto.sessione["avvio_s"]} s; {processi} processi')
        lotto.apri()
        try:
            motivo = esegui_casi(simulatore, lotto, dom, todo, processi, a.timeout_caso, fine_entro, log)
        finally:
            lotto.chiudi()
        lotto.sessione['interrotta'] = motivo
        dati = lotto.conti(finale=True)
        return riassunto(dati, log)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def riassunto(dati, log):
    c = dati['conti']
    s = dati['sessioni'][-1]
    log(f'lotto {dati["classe"]} {dati["lotto"]}/{dati["lotti"]}: ' + ', '.join(f'{k} {c[k]}' for k in VOCI)
        + f' su {c["casi"]}' + (f'; {s.get("casi", 0)} casi in {s.get("secondi_casi", 0):.0f} s '
                                f'({s.get("casi_al_secondo", 0)} casi/s con {s.get("processi")} processi)'
                                if s.get('casi') else ''))
    if dati.get('domande_casi'):
        log(f'domande (casi contati {dati["domande_casi"]}; decide/proposta/altra/nessuna/vista): '
            + (comune.riga_domande(dati['domande']) or 'nessuna'))
    if s.get('interrotta'):
        log(f'interrotto: {s["interrotta"]}')
    return 0 if dati['completo'] else 3


if __name__ == '__main__':
    sys.exit(main())
