"""Dominio di prova del controllo completo (stessa interfaccia di dominio.py): serve a provare esegui.py, il
workflow e raccogli.py prima del dominio vero e senza di esso. Non è il modello del Foglio Logiche.

Classi:
- PROVA: autonoma (gira anche su GitHub). Nessuna allerta; velocità di partenza s0 e scelta c in 0-6 (Velocità 0-4,
  Iperventilazione, Notturna), dall'App/telecomando della VMC («press») o dalla finestra Telecomando («card_u»),
  istante della scelta da 5,0 a 5,9 s a passi di 0,1 s, VMC finta veloce (0,5 s) o lenta (3,7 s): 7 x 7 x 2 x 10 x 2
  = 1.960 casi. Giusto se dalla scelta (più la risposta della VMC e 1 s) alla fine la VMC finta è sempre alla velocità
  scelta, controllata ogni 0,1 s, e la velocità finale è quella scelta.
- ERRORI: 9 casi, uno per esito e per guasto (scenario non valido, eccezione in scenario o in valuta, valutazione
  bloccata oltre il timeout, processo figlio che muore, esito non valido, sbagliato, da decidere, giusto): prova che
  esegui.py conta ogni guasto come «errore» e non si ferma (con --timeout-caso basso, es. 20).
- RZD: solo in locale. I 6.000 scenari RZD dell'audit della 10.3.13 (file $VERIFICA_PROVA_FAM/RZD.jsonl, di base
  /home/user/w/fam/RZD.jsonl) con l'oracolo C1 ($VERIFICA_PROVA_FAM/lib_c1/oracolo_c1.py) come valuta; sottoclasse
  allerta|caso. L'oracolo è quello di un audit (vedi REGOLE.md): qui serve solo come valutazione realistica.
"""
import importlib.util
import itertools
import json
import os
import time

FAM = os.environ.get('VERIFICA_PROVA_FAM', '/home/user/w/fam')
FERMA = ['ferma', 'aggiorna_aria_scambiata_e_gestisci_countdown']
MEM = ['mem', 'input_text.vmc_master_ultima_scelta_utente']

CLASSI = {
    'PROVA': 'Prova autonoma: nessuna allerta, una scelta (App o finestra Telecomando) a 5,0-5,9 s, VMC 0,5 o 3,7 s '
             '(1.960 casi)',
    'ERRORI': 'Prova dei guasti: un caso per esito e per guasto (9 casi)',
    'RZD': 'Scenari RZD dell\'audit 10.3.13 con l\'oracolo C1 (6.000 casi, solo in locale)',
}

# --- PROVA ------------------------------------------------------------------------------------------------------
S0 = range(7)
SCELTE = range(7)
FONTI = ('press', 'card_u')
DECIMI = range(50, 60)              # istante della scelta in decimi di secondo
LATENZE = (0.5, 3.7)
DIM_PROVA = len(S0) * len(SCELTE) * len(FONTI) * len(DECIMI) * len(LATENZE)
DURATA = 40.0


def _prova(i):
    i, il = divmod(i, len(LATENZE))
    i, it = divmod(i, len(DECIMI))
    i, if_ = divmod(i, len(FONTI))
    s0, c = divmod(i, len(SCELTE))
    L, t, src = LATENZE[il], DECIMI[it] / 10, FONTI[if_]
    return dict(id=f'PROVA|{s0}|{c}|{src}|{t:.1f}|{L}', sottoclasse=f's0={s0}', s0=s0, c=c, src=src, t=t, L=L)


def _scenario_prova(caso):
    t = caso['t']
    return dict(id=caso['id'], setup=[FERMA, ['latency', caso['L']], ['press', caso['s0']]], settle=10,
                timeline=[[t, [caso['src'], caso['c']]], [DURATA - 0.3, MEM]], checks=[], end=DURATA,
                meta=dict(fam='PROVA'))


def _vel_a(grezzo, t, s0):
    v = s0
    for e in grezzo.get('log', []):
        if e[1] == 'speed' and e[0] <= t + 1e-9:
            v = e[2]
    return v


def _valuta_prova(caso, grezzo):
    if 'error' in grezzo or 'snaps' not in grezzo:
        return dict(esito='errore', motivi=[str(grezzo.get('error', 'senza snaps'))[-300:]], istanti_diversi=0)
    da = caso['t'] + (caso['L'] if caso['src'] == 'card_u' else 0.0) + 1.0
    diversi = []
    for d in range(int(round(da * 10)), int(round(DURATA * 10)) + 1):
        v = _vel_a(grezzo, d / 10, caso['s0'])
        if v != caso['c']:
            diversi.append((d / 10, v))
    motivi = []
    if diversi:
        motivi.append(f'velocità diversa da {caso["c"]} in {len(diversi)} istanti da {diversi[0][0]:.1f} s '
                      f'(per esempio {diversi[0][1]})')
    fin = grezzo['snaps']['final'][0]
    if fin != caso['c']:
        motivi.append(f'velocità finale {fin} invece di {caso["c"]}')
    return dict(esito='sbagliato' if motivi else 'giusto', motivi=motivi, istanti_diversi=len(diversi))


# --- ERRORI -----------------------------------------------------------------------------------------------------
GUASTI = ('giusto', 'scenario_non_valido', 'eccezione_scenario', 'eccezione_valuta', 'blocco', 'sbagliato',
          'da_decidere', 'figlio_morto', 'esito_non_valido')


def _errori(i):
    g = GUASTI[i]
    base = _prova(0)               # s0 0, scelta 0, App, 5,0 s, VMC veloce
    return dict(base, id=f'ERRORI|{g}|{i}', sottoclasse=g, guasto=g)


# --- RZD --------------------------------------------------------------------------------------------------------
_RZD = {}


def _file_rzd():
    return os.path.join(FAM, 'RZD.jsonl')


def _oracolo():
    if 'oracolo' not in _RZD:
        p = os.path.join(FAM, 'lib_c1', 'oracolo_c1.py')
        sp = importlib.util.spec_from_file_location('oracolo_c1_prova', p)
        mod = importlib.util.module_from_spec(sp)
        sp.loader.exec_module(mod)
        _RZD['oracolo'] = mod
    return _RZD['oracolo']


# --- interfaccia ------------------------------------------------------------------------------------------------
def conta(classe):
    if classe == 'PROVA':
        return DIM_PROVA
    if classe == 'ERRORI':
        return len(GUASTI)
    if classe == 'RZD':
        with open(_file_rzd(), 'rb') as f:
            return sum(1 for riga in f if riga.strip())
    raise KeyError(classe)


def elenca(classe, da=0, a=None):
    n = conta(classe)
    a = n if a is None else min(a, n)
    if classe == 'PROVA':
        return (_prova(i) for i in range(da, a))
    if classe == 'ERRORI':
        return (_errori(i) for i in range(da, a))
    if classe == 'RZD':
        def gen():
            with open(_file_rzd(), encoding='utf-8') as f:
                righe = (r for r in f if r.strip())
                for r in itertools.islice(righe, da, a):
                    s = json.loads(r)
                    m = s['meta']
                    yield dict(s, sottoclasse=f'{m["A"]}|{m["caso"]}')
        return gen()
    raise KeyError(classe)


def scenario(caso):
    if caso['id'].startswith('RZD|'):
        return {k: v for k, v in caso.items() if k != 'sottoclasse'}
    if caso.get('guasto') == 'eccezione_scenario':
        raise RuntimeError('guasto di prova in scenario()')
    sc = _scenario_prova(caso)
    if caso.get('guasto') == 'scenario_non_valido':
        sc['timeline'].insert(0, [1.0, ['azione_inesistente', 1]])
    return sc


def valuta(caso, grezzo):
    if caso['id'].startswith('RZD|'):
        esito, msg = _oracolo().valuta(grezzo, caso)
        if esito == 'passato':
            return dict(esito='giusto', motivi=[], istanti_diversi=0)
        if esito == 'fallito':
            return dict(esito='sbagliato', motivi=msg.split(' | '), istanti_diversi=None)
        return dict(esito='errore', motivi=[msg], istanti_diversi=None)
    g = caso.get('guasto')
    if g == 'eccezione_valuta':
        raise ValueError('guasto di prova in valuta()')
    if g == 'blocco':
        time.sleep(3600)
    if g == 'figlio_morto':
        os._exit(7)
    if g == 'sbagliato':
        return dict(esito='sbagliato', motivi=['guasto di prova: atteso 3 a 12.5 s, ottenuto 0'], istanti_diversi=4)
    if g == 'da_decidere':
        return dict(esito='da_decidere', motivi=['guasto di prova: punto da decidere (domande.md)'],
                    istanti_diversi=0)
    if g == 'esito_non_valido':
        return dict(esito='forse', motivi=[])
    return _valuta_prova(caso, grezzo)
