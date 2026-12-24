"""10.3.15, giro 6: Classe G del controllo completo (interruttori delle funzioni).

Interruttore della funzione di una allerta (CO₂/VOC, Lim. Δ PdR, Umidita') spento a ogni istante di 0,1 s dell'allerta
e riacceso 4 s dopo, con e senza una scelta prima (dominio_g.py, modello_g.py). Conto esatto della classe, id avanti e
indietro, agganci in dominio.py, e le regole del modello su casi costruiti a mano (registro della VMC finta e letture
di Home Assistant come li da' il banco lean), una riga per regola con la cella del Foglio Logiche (16-12-2026), la voce
17 o la decisione. Nessun Home Assistant, nessun simulatore.
"""
from __future__ import annotations

import collections
import importlib.util
import sys
from pathlib import Path

import pytest

_CARTELLA = Path(__file__).resolve().parents[1] / "strumenti" / "verifica_completa"


def _carica(nome):
    sys.path.insert(0, str(_CARTELLA))
    spec = importlib.util.spec_from_file_location(f"vc_{nome}", _CARTELLA / f"{nome}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


D = _carica("dominio")
G = D.G
MG = _carica("modello_g")


def grezzo(s0, L, azioni, fine=130.0):
    """Grezzo come quello del banco lean (stesso costruttore di test_v10315_classe_p). azioni: ('ha', t, v) comando
    dell'automazione (eseguito dopo L), ('card', t, v) tasto della finestra Telecomando (eseguito dopo L), ('press', t,
    v) App/telecomando della VMC (subito). Letture di Home Assistant ogni secondo (a k + 0,05 s)."""
    ev = []
    for i, (tipo, t, v) in enumerate(azioni):
        if tipo == 'ha':
            ev.append((t, i, 'cmd', f'000000{v}', 'ha'))
            ev.append((round(t + L, 3), i, 'speed', v, 'cmd_ha'))
        elif tipo == 'card':
            ev.append((t, i, 'cmd', f'000000{v}', 'user'))
            ev.append((round(t + L, 3), i, 'speed', v, 'cmd_user'))
        else:
            ev.append((t, i, 'speed', v, 'user'))
    ev.sort(key=lambda e: (e[0], e[1]))
    log, cur = [], s0
    for t, _, k, v, src in ev:
        log.append([t, k, v, src, cur])
        if k == 'speed':
            cur = v
    raw, letto, j, vv = [], s0, 0, s0
    cambi = [(e[0], e[2]) for e in log if e[1] == 'speed']
    k = 0
    while k + 0.05 <= fine:
        t = k + 0.05
        while j < len(cambi) and cambi[j][0] <= t + 1e-9:
            vv = cambi[j][1]
            j += 1
        if vv != letto:
            raw.append([t, f'0000{vv}'])
            letto = vv
        k += 1
    return dict(log=log, raw=raw, seen=[[0.0, s0]], events=[], snaps={'final': [cur, True]})


# Istanti della classe (comandi del Foglio, modello.T_ON/T_OFF): CO₂ oltre soglia 10-42 s, avvio 18, fine 50, scelta 24;
# Lim. Δ PdR 10-58 s, avvio 26, fine 74, scelta 32; Umidita' 10-58 s, avvio 38, fine 86, scelta 44. Interruttore
# riacceso 4 s dopo lo spegnimento.
RIGHE = [
    # (regola, cella, id, azioni, esito atteso)
    ('G_COMANDA', 'A27 «PORTA LA VMC A VELOCITA\' 0 ... ALLERTA IN CORSO»: CO₂ da 0 spento a 25 s -> 0; riacceso a 29 '
     's con la CO₂ alta: Velocita\' 1 dopo 8 s (37 s, G_RIACCESO), fine a 0', 'G|CO2|s0|a2|L0.5|-|25.0',
     [('ha', 18.0, 1), ('ha', 25.0, 0), ('ha', 37.0, 1), ('ha', 50.0, 0)], 'giusto'),
    ('G_RIACCESO', 'A21/NOTA 1 «... E\' ON, DIVERSAMENTE NON HA EFFETTO»: stesso caso senza la ripartenza -> sbagliato',
     'G|CO2|s0|a2|L0.5|-|25.0', [('ha', 18.0, 1), ('ha', 25.0, 0)], 'sbagliato'),
    ('G_COMANDA', 'A27 «ALLERTA IN CORSO» anche con la velocita\' in uso (CO₂ da 3): spento a 25 s -> 0, riparte da 0 '
     '(Velocita\' 1 a 37 s), a fine allerta 0', 'G|CO2|s3|a2|L0.5|-|25.0',
     [('ha', 25.0, 0), ('ha', 37.0, 1), ('ha', 50.0, 0)], 'giusto'),
    ('G_COMANDA', 'stesso caso con la VMC lasciata a 3 (spegnimento senza effetto) -> sbagliato',
     'G|CO2|s3|a2|L0.5|-|25.0', [], 'sbagliato'),
    ('G_NON_COMANDA', 'A27 «SE LA FUNZIONE NON STA COMANDANDO LA VMC, LA VELOCITA\' NON CAMBIA»: spento a 12 s '
     '(attesa d\'avvio), riacceso a 16 s: l\'allerta parte 8 s dopo il riaccendere (24 s)', 'G|CO2|s0|a2|L0.5|-|12.0',
     [('ha', 24.0, 1), ('ha', 50.0, 0)], 'giusto'),
    ('G_NON_COMANDA', 'stesso caso con l\'avvio a 18 s come se l\'interruttore non fosse stato spento -> sbagliato',
     'G|CO2|s0|a2|L0.5|-|12.0', [('ha', 18.0, 1), ('ha', 50.0, 0)], 'sbagliato'),
    ('G_NON_COMANDA', 'dopo il comando di fine (Lim. Δ PdR da 3 ripristinato a 74 s): spento a 80 s, la VMC resta a 3',
     'G|PDR|s3|a2|L0.5|-|80.0', [('ha', 26.0, 0), ('ha', 74.0, 3)], 'giusto'),
    ('G_NON_COMANDA', 'stesso caso con la VMC fermata a 80 s -> sbagliato', 'G|PDR|s3|a2|L0.5|-|80.0',
     [('ha', 26.0, 0), ('ha', 74.0, 3), ('ha', 80.0, 0)], 'sbagliato'),
    ('G_COMANDA', 'attesa della fine del Lim. Δ PdR (rientro 58 s, fine 74 s): spento a 65 s, le memorie si azzerano, '
     'nessun ripristino: finale 0', 'G|PDR|s3|a2|L0.5|-|65.0', [('ha', 26.0, 0), ('ha', 65.0, 0)], 'giusto'),
    ('G_COMANDA', 'stesso caso con il ripristino di 3 a 74 s -> sbagliato', 'G|PDR|s3|a2|L0.5|-|65.0',
     [('ha', 26.0, 0), ('ha', 65.0, 0), ('ha', 74.0, 3)], 'sbagliato'),
    ('G_COMANDA', 'A21 «SE ... VIENE IMPOSTATO SU OFF DURANTE UN\'ALLERTA UMIDITA\', LA VMC SI ARRESTA»: Umidita\' da 0 '
     '(avvio 3) spenta a 50 s; riaccesa a 54 s, 28 s finiscono dopo il rientro (58 s): resta 0',
     'G|UMID|s0|a3|L0.5|-|50.0', [('ha', 38.0, 3), ('ha', 50.0, 0)], 'giusto'),
    ('G_CICLO', 'A27 N.B. «ASPETTA LA FINE DEL GIRO DI CONFERMA DEL COMANDO GIA\' PARTITO»: Umidita\' da 3 spenta a '
     '40 s, arresto a 43,05 s dopo il giro di conferma del comando d\'avvio (38 s)', 'G|UMID|s3|a6|L0.5|-|40.0',
     [('ha', 38.0, 3), ('ha', 43.05, 0)], 'giusto'),
    ('G_COMANDA', 'scelta prima (tasto 4 a 24 s, memorizzata): spento a 40 s -> 0; riacceso a 44 s dopo il rientro '
     '(42 s): finale 0', 'G|CO2|s0|a2|L0.5|c4|40.0', [('ha', 18.0, 1), ('card', 24.0, 4), ('ha', 40.0, 0)], 'giusto'),
    ('G_COMANDA', 'stesso caso con la velocita\' scelta ripristinata a fine allerta -> sbagliato',
     'G|CO2|s0|a2|L0.5|c4|40.0', [('ha', 18.0, 1), ('card', 24.0, 4), ('ha', 40.0, 0), ('ha', 50.0, 4)], 'sbagliato'),
    ('G_DECIMO', 'conferma C1: spento 0,1 s prima del comando di fine del Lim. Δ PdR (74 s): vale anche come dopo il '
     'comando (ripristino di 3, che resta)', 'G|PDR|s3|a2|L0.5|-|73.9', [('ha', 26.0, 0), ('ha', 74.0, 3)], 'giusto'),
    ('G_DECIMO', 'conferma C1: stesso caso, lettura prima del comando (arresto, nessun ripristino)',
     'G|PDR|s3|a2|L0.5|-|73.9', [('ha', 26.0, 0), ('ha', 73.9, 0)], 'giusto'),
    # giro 7: QG1 = B, QG2 = A, QG3 = A, QG4 = A; giro 8: QG2 = B (modello_scelte.SCELTE): la lettura scelta e' giusta, l'altra
    # «sbagliato» con il motivo della scelta
    ('QG1', 'spento nello stesso istante dell\'avvio degli Inquinanti da 3 (18 s): la lettura «prima del comando» '
     '(nessun arresto, l\'allerta riparte dal riaccendere senza comandi) -> scelta B: giusto', 'G|CO2|s3|a2|L0.5|-|18.0',
     [], 'giusto'),
    ('QG1', 'stesso caso, lettura A «dopo il comando»: arresto, ripartenza a 30 s, fine a 0 -> non scelta: sbagliato',
     'G|CO2|s3|a2|L0.5|-|18.0', [('ha', 18.0, 0), ('ha', 30.0, 1), ('ha', 50.0, 0)], 'sbagliato'),
    ('QG2', 'Umidita\' da 3 spenta a 38,3 s e riaccesa a 42,3 s, dentro il giro di conferma del comando d\'avvio (38 s): '
     'l\'arresto non parte e l\'allerta continua (lettura B) -> scelta B (giro 8): giusto', 'G|UMID|s3|a6|L0.5|-|38.3',
     [('ha', 38.0, 3), ('ha', 86.0, 3)], 'giusto'),
    ('G_COMANDA', 'giro 14 (QG2 solo con l\'arresto ancora in attesa al riaccendere): Inquinanti spenti a 18,1 s, arresto '
     'partito a 22,05 s alla fine del giro di conferma dell\'avvio (18 s), PRIMA del riaccendere (22,1 s): l\'interruttore '
     'era spento, nessuna domanda; ripartenza a 30,1 s, fine a 0 -> giusto (registro vero del codice a430692)',
     'G|CO2|s0|a2|L0.5|-|18.1', [('ha', 18.0, 1), ('ha', 22.05, 0), ('ha', 30.1, 1), ('ha', 39.1, 1), ('ha', 50.0, 0)],
     'giusto'),
    ('G_COMANDA', 'giro 14: Umidita\' (VMC lenta) con il tasto 6 a 44 s e il comando 6 a 46 s, spenta a 47,1 s: arresto '
     'subito (47,1 s), 4 s prima del riaccendere (51,1 s): nessuna domanda -> giusto (registro vero del codice a430692)',
     'G|UMID|s1|a0|L3.7|c6|47.1', [('ha', 38.0, 1), ('card', 44.0, 6), ('ha', 46.0, 6), ('ha', 47.1, 0)], 'giusto'),
    ('G_DECIMO', 'conferma C1 e decisioni 2 e 7: tasto 4 a 32,0 s e interruttore del PdR a 32,1 s (stesso decimo): il tasto '
     'conta come premuto dopo lo spegnimento (rimandato), riacceso a 36,1 s il PdR riparte da 4 (0 a 52,1 s, fine a 4)',
     'G|PDR|s1|a2|L0.5|c4|32.1', [('ha', 26.0, 0), ('card', 32.0, 4), ('ha', 32.1, 0), ('ha', 34.0, 4), ('ha', 52.1, 0),
                                  ('ha', 74.0, 4)], 'giusto'),
    ('QG4', 'stesso caso con l\'interruttore a 32,5 s (tasto ancora in viaggio, piu\' di 0,1 s dopo): il rimando del tasto '
     '(lettura B) -> non scelta: sbagliato', 'G|PDR|s1|a2|L0.5|c4|32.5',
     [('ha', 26.0, 0), ('card', 32.0, 4), ('ha', 32.5, 0), ('ha', 34.4, 4), ('ha', 52.5, 0), ('ha', 74.0, 4)], 'sbagliato'),
    ('QG4', 'stesso caso, lettura principale A27: arresto, memorie azzerate, il PdR riacceso riparte dalla VMC ferma: 0',
     'G|PDR|s1|a2|L0.5|c4|32.5', [('ha', 26.0, 0), ('card', 32.0, 4), ('ha', 32.5, 0)], 'giusto'),
    ('G_COMANDA', 'difetto del codice (Rimando della Scelta): VMC lenta, tasto 3 a 32 s nel PdR, interruttore a 40,1 s: '
     'arresto e poi di nuovo 3 a 41,0 s -> sbagliato', 'G|PDR|s2|a2|L3.7|c3|40.1',
     [('ha', 26.0, 0), ('card', 32.0, 3), ('ha', 40.1, 0), ('ha', 41.0, 3)], 'sbagliato'),
    # «SALVO INQUINANTI»: SI_IP Inquinanti 10-80 s (avvio 18, fine 88), PdR 24-44 s (avvio 36, fine 56, 12 s con gli
    # Inquinanti); SI_PI PdR 10-54 s (avvio 26, fine 66), Inquinanti 34-90 s (avvio nel PdR 42, fine 98)
    ('G_SALVO_INQ', 'A27 «SALVO INQUINANTI ... PASSA A VELOCITA\' 1 E SI ARRESTA QUANDO GLI INQUINANTI RIENTRANO»: '
     'PdR con gli Inquinanti da 3, interruttore del PdR a 40 s -> 1, a fine Inquinanti 0', 'G|SI_IP|s3|a2|L0.5|-|40.0',
     [('ha', 40.0, 1), ('ha', 88.0, 0)], 'giusto'),
    ('G_SALVO_INQ', 'stesso caso con la VMC fermata (0 invece di 1) -> sbagliato', 'G|SI_IP|s3|a2|L0.5|-|40.0',
     [('ha', 40.0, 0)], 'sbagliato'),
    ('G_SALVO_INQ', 'F6 (contano gli Inquinanti partiti): PdR da 3, interruttore a 30 s, Inquinanti non ancora oltre '
     'soglia: arresto, poi gli Inquinanti partono dalla VMC ferma (1 a 42 s, 0 a 98 s)', 'G|SI_PI|s3|a2|L0.5|-|30.0',
     [('ha', 26.0, 0), ('ha', 30.0, 0), ('ha', 42.0, 1), ('ha', 98.0, 0)], 'giusto'),
    ('QG3', 'interruttore a 38 s con la CO₂ oltre soglia da 34 s ma Inquinanti non partiti (42 s): Velocita\' 1 subito '
     '(conta il sensore, lettura B) -> non scelta: sbagliato', 'G|SI_PI|s3|a2|L0.5|-|38.0',
     [('ha', 26.0, 0), ('ha', 38.0, 1), ('ha', 98.0, 0)], 'sbagliato'),
    ('G_NON_COMANDA', 'interruttore del PdR spento nella sua attesa d\'avvio (20 s) e riacceso dopo il rientro: il PdR '
     'non parte, restano gli Inquinanti da 3 (nessun comando)', 'G|SI_PI|s3|a2|L0.5|-|20.0', [], 'giusto'),
    ('G_NON_COMANDA', 'stesso caso con il PdR partito come senza interruttore -> sbagliato', 'G|SI_PI|s3|a2|L0.5|-|20.0',
     [('ha', 26.0, 0), ('ha', 42.0, 3)], 'sbagliato'),
    ('G_SALVO_INQ', 'difetto del codice: interruttore del PdR nello stesso istante dell\'avvio degli Inquinanti nel PdR '
     '(42 s): lo spegnimento si perde e a fine Inquinanti resta 3 -> sbagliato', 'G|SI_PI|s3|a2|L3.7|-|42.0',
     [('ha', 26.0, 0), ('ha', 42.0, 3), ('ha', 98.0, 3)], 'sbagliato'),
]


@pytest.mark.parametrize('regola,cella,i,azioni,atteso', RIGHE, ids=[f'{r[0]}-{k}' for k, r in enumerate(RIGHE)])
def test_regola(regola, cella, i, azioni, atteso):
    k = D.caso_da_id(i)
    v = D.valuta(k, grezzo(k['s0'], k['L'], azioni, k['end']))
    assert v['esito'] == atteso, (regola, cella, v['motivi'])
    assert regola in MG.REGOLE
    if atteso == 'da_decidere':
        assert v['motivi'][0].startswith(regola), v['motivi']
    if atteso == 'sbagliato' and regola.startswith('QG'):
        assert v['motivi'][0].startswith(regola + ' scelta'), v['motivi']     # motivo della scelta (giro 7)


def test_conto_esatto_e_sottoclassi():
    assert D.conta('G') == G.conta() == 433_846
    assert D.CLASSI['G'] == G.DESCRIZIONE
    # blocchi: (CO₂, VOC, PdR: 7 s0 x 2 L; Umidita': x 4 avvii) x (nessuna scelta + 7 velocita') + «SALVO INQUINANTI»
    # (2 ordini x 7 s0 x 2 L, nessuna scelta)
    assert len(G.BLOCCHI) == (3 * 14 + 56) * 8 + 2 * 14
    n = collections.Counter()
    for A, s0, av, L, c, k in G.BLOCCHI:
        n[(A, c is None)] += k
    assert n[('CO2', True)] == n[('VOC', True)] == 14 * 581            # griglia 4,0-62,0 s
    assert n[('PDR', True)] == 14 * 821 and n[('UMID', True)] == 56 * 941
    assert n[('CO2', False)] == 14 * 7 * 380 and n[('UMID', False)] == 56 * 7 * 540
    assert n[('SI_IP', True)] == 14 * 391 and n[('SI_PI', True)] == 14 * 631          # 23,0-62,0 s e 9,0-72,0 s
    assert sum(n.values()) == 433_846
    sotto = collections.Counter(D.sottoclasse(c) for c in D.elenca('G', 0, 581))
    assert sotto == {'G/CO2/senza/prima': 60, 'G/CO2/senza/attesa_avvio': 80, 'G/CO2/senza/durante': 240,
                     'G/CO2/senza/attesa_fine': 80, 'G/CO2/senza/dopo': 121}


def test_id_avanti_e_indietro():
    n = D.conta('G')
    for i in (0, 1, 580, 581, 582, 12_345, 200_000, 419_537, 419_538, 424_011, n - 2, n - 1):
        c = next(D.elenca('G', i, i + 1))
        assert c['n'] == i
        assert D.indice(c['id']) == i
        assert D.caso_da_id(c['id']) == c
    ids = [c['id'] for c in D.elenca('G', 0, 20_000)]
    assert len(set(ids)) == 20_000
    for sbagliato in ('G|CO2|s3|a2|L0.5|c4|24.0',       # con la scelta la griglia parte 0,1 s dopo la scelta
                      'G|CO2|s3|a2|L0.5|-|62.1', 'G|CO2|s3|a3|L0.5|-|20.0', 'G|CO2|s3|a2|L4.5|-|20.0'):
        with pytest.raises(KeyError):
            D.caso_da_id(sbagliato)


def test_scenario():
    c = D.caso_da_id('G|UMID|s3|a6|L3.7|c0|60.0')
    s = D.scenario(c)
    assert s['id'] == c['id'] and s['end'] == c['end'] == 123.0
    assert ['latency', 3.7] in s['setup'] and ['press', 3] in s['setup']
    assert ['select', 'input_select.vmc_master_speed_umidita', 'Notturna'] in s['setup']
    sw = 'input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita'
    assert [60.0, ['switch', sw, False]] in s['timeline'] and [64.0, ['switch', sw, True]] in s['timeline']
    assert [44.0, ['card_u', 0]] in s['timeline']
    assert [t for t, _ in s['timeline']] == sorted(t for t, _ in s['timeline'])
    assert D.sottoclasse(c) == 'G/UMID/scelta/attesa_fine'
    c = D.caso_da_id('G|SI_PI|s0|a2|L3.7|-|42.0')
    s = D.scenario(c)
    sw = 'input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr'
    assert c['t_r'] == 55.0 and s['end'] == 128.0          # riacceso dopo il rientro del PdR (54 s) + 1 s
    assert [42.0, ['switch', sw, False]] in s['timeline'] and [55.0, ['switch', sw, True]] in s['timeline']
    assert [34.0, ['env', {'co2': 1500.0}]] in s['timeline'] and [54.0, ['env', {'ue': 30.0, 'te': 10.0}]] in s['timeline']
    assert D.sottoclasse(c) == 'G/SI_PI/senza/durante'


def test_altre_classi_invariate():
    assert D.conta('A') == 1_303_540 and D.conta('B') == 529_956 and D.conta('P') == 5_306
    c = next(D.elenca('A', 654_321, 654_322))
    assert D.caso_da_id(c['id']) == c and D.sottoclasse(c).startswith('A/')
    # le altre classi del giro 6 (unite insieme): conti esatti
    assert [D.conta(k) for k in 'CDEF'] == [4_060_160, 400_040, 276_768, 545_664]     # C: + CV e CS (24-12-2026)
