"""10.3.15, punto 10 (decisione 10 di Vuby): Classe P del controllo completo.

Velocita' 0 scelta nello stesso decimo di un comando del Lim. Δ PdR con gli Inquinanti in corso (dominio_p.py,
modello_p.py). Conto esatto della classe, id avanti e indietro, agganci in dominio.py, e le regole del modello su casi
costruiti a mano (registro della VMC finta e letture di Home Assistant come li da' il banco lean), una riga per regola
con la cella del Foglio Logiche (16-12-2026) o la decisione. Nessun Home Assistant, nessun simulatore.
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
P = D.P
MP = _carica("modello_p")
S = sys.modules['modello_scelte']


def grezzo(s0, L, azioni, fine=130.0):
    """Grezzo come quello del banco lean (stesso costruttore di test_v10315_modello_foglio). azioni: ('ha', t, v)
    comando dell'automazione (eseguito dopo L), ('card', t, v) tasto della finestra Telecomando (eseguito dopo L),
    ('press', t, v) App/telecomando della VMC (subito). Letture di Home Assistant ogni secondo (a k + 0,05 s)."""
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


def caso(o, s0, L=0.5, src=None, t_c=None):
    if src is None:
        return D.caso_da_id(f'P|{o}|s{s0}|L{L}|-')
    return D.caso_da_id(f'P|{o}|s{s0}|L{L}|{src}|0|{t_c:.1f}')


# Istanti della classe: IP: CO₂ 10-80 s, PdR 24-44 s; comandi: Inquinanti 18, PdR 36 (12 s), fine PdR 56 (12 s), fine
# Inquinanti 88. PI: PdR 10-54 s, CO₂ 34-90 s; comandi: PdR 26 (16 s), Inquinanti nel PdR 42, fine PdR 66, fine 98.
RIGHE = [
    # (regola, cella, caso, azioni, esito atteso)
    ('P_BASE_IP', 'F6 «SE SUPERATO: MANTIENE LA VELOCITA\' IN USO - TIMING 12»: il PdR non ferma la VMC',
     ('IP', 3), [('ha', 36.0, 3), ('ha', 56.0, 3), ('ha', 88.0, 3)], 'giusto'),
    ('P_BASE_IP', 'F6: con gli Inquinanti il PdR NON porta la VMC a Velocita\' 0',
     ('IP', 3), [('ha', 36.0, 0), ('ha', 56.0, 3), ('ha', 88.0, 3)], 'sbagliato'),
    ('P_BASE_IP', 'E7, A28: Inquinanti da 0 -> Velocita\' 1, a fine Inquinanti Velocita\' 0',
     ('IP', 0), [('ha', 18.0, 1), ('ha', 88.0, 0)], 'giusto'),
    ('P_BASE_PI', 'F7, F6 «MANTIENE LA VELOCITA\' IN USO»: PdR a 0, all\'arrivo degli Inquinanti la velocita\' di prima',
     ('PI', 3), [('ha', 26.0, 0), ('ha', 42.0, 3), ('ha', 66.0, 3), ('ha', 98.0, 3)], 'giusto'),
    ('P_BASE_PI', 'A28 N.B. «LA VMC PARTE A VELOCITA\' 1 - TIMING 8 SECONDI» (PdR partito da 0)',
     ('PI', 0), [('ha', 42.0, 1), ('ha', 98.0, 0)], 'giusto'),
    ('P_ZERO_INQ', 'A27 «RIAVVIANO A VELOCITA\' 1 (TIMING 8)», decisione 1: dopo la fine del PdR, solo Inquinanti',
     ('IP', 3, 0.5, 'card_u', 56.5), [('ha', 36.0, 3), ('ha', 56.0, 3), ('card', 56.5, 0), ('ha', 65.0, 1),
                                      ('ha', 88.0, 0)], 'giusto'),
    ('P_ZERO_INQ', 'A27: senza il riavvio a Velocita\' 1 (VMC ferma fino alla fine degli Inquinanti)',
     ('IP', 3, 0.5, 'card_u', 56.5), [('ha', 36.0, 3), ('ha', 56.0, 3), ('card', 56.5, 0), ('ha', 88.0, 0)],
     'sbagliato'),
    ('P_ZERO_INQ', 'decisione 1 «A FINE INQUINANTI TORNA LA VELOCITA\' 0 SCELTA»: finale 3 sbagliata',
     ('IP', 3, 0.5, 'card_u', 56.5), [('ha', 36.0, 3), ('ha', 56.0, 3), ('card', 56.5, 0), ('ha', 65.0, 1),
                                      ('ha', 88.0, 3)], 'sbagliato'),
    ('P_STESSO_DECIMO', 'decisione 10, A27 N.B.: tasto nello stesso istante della fine del PdR, comando arrivato dopo '
     'lo 0: la scelta viene rimandata (entro 8 s come la decisione 2), poi riavvio e fine a 0',
     ('IP', 3, 0.5, 'card_u', 56.0), [('ha', 36.0, 3), ('card', 56.0, 0), ('ha', 56.0, 3), ('ha', 64.0, 0),
                                      ('ha', 73.0, 1), ('ha', 88.0, 0)], 'giusto'),
    ('P_STESSO_DECIMO', 'decisione 10: lo 0 nello stesso istante cancellato dal comando del PdR (mai rimandato)',
     ('IP', 3, 0.5, 'card_u', 56.0), [('ha', 36.0, 3), ('card', 56.0, 0), ('ha', 56.0, 3), ('ha', 88.0, 3)],
     'sbagliato'),
    ('P_STESSO_DECIMO', 'decisione 10: App 0 a K (letta, 3,7 s) persa: sbagliato (a K vale solo «subito dopo»)',
     ('IP', 3, 3.7, 'press', 56.0), [('ha', 36.0, 3), ('ha', 56.0, 3), ('press', 56.0, 0), ('ha', 88.0, 3)],
     'sbagliato'),
    ('QP2', 'conferma C1: App 0 a K-0,1 s puo\' essere «prima»: nell\'attesa della fine del PdR la lettura B '
     '(decisione 11: finale 3) non e\' accettata con la scelta A di QP (modello_scelte) -> sbagliato',
     ('IP', 3, 3.7, 'press', 55.9), [('ha', 36.0, 3), ('press', 55.9, 0), ('ha', 56.0, 3), ('ha', 88.0, 3)],
     'sbagliato'),
    ('P_PERSA', 'A27 N.B. «VA PERSA SOLO SE DURA MENO DI UN SECONDO»: App 0 a K, comando arrivato dopo 0,5 s',
     ('IP', 3, 0.5, 'press', 56.0), [('ha', 36.0, 3), ('ha', 56.0, 3), ('press', 56.0, 0), ('ha', 88.0, 3)],
     'giusto'),
    ('P_PDR_FERMA', 'F6 «VELOCITA\' 0 NON CAMBIA NULLA (VMC GIA\' FERMA)»: tasto 0 nel PdR prima degli Inquinanti',
     ('PI', 3, 0.5, 'card_u', 41.3), [('ha', 26.0, 0), ('card', 41.3, 0), ('ha', 42.0, 3), ('ha', 66.0, 3),
                                      ('ha', 98.0, 3)], 'giusto'),
    ('QP3', 'durante il PdR con gli Inquinanti, lettura B (F6 «NON CAMBIA NULLA ... TORNA LA VELOCITA\' DI PRIMA»): '
     'rimando, VMC ferma fino alla fine del PdR, poi 3 e finale 3 -> sbagliato (scelta A di QP)',
     ('IP', 3, 3.7, 'press', 36.0), [('ha', 36.0, 3), ('press', 36.0, 0), ('ha', 44.0, 0), ('ha', 56.0, 3),
                                     ('ha', 88.0, 3)], 'sbagliato'),
    ('QP3', 'durante il PdR con gli Inquinanti, lettura A (E6, A27, decisione 1): rimando, riavvio a 1, finale 0',
     ('IP', 3, 3.7, 'press', 36.0), [('ha', 36.0, 3), ('press', 36.0, 0), ('ha', 44.0, 0), ('ha', 53.0, 1),
                                     ('ha', 88.0, 0)], 'giusto'),
    ('QP5', 'PI s0 = 1 (codice 7e10e32): riavvio a 1 (A27) e finale 1 = lettura B1 (F6 «TORNA LA VELOCITA\' DI '
     'PRIMA» con il riavvio degli Inquinanti) -> sbagliato (scelta A di QP)',
     ('PI', 1, 3.7, 'card_u', 42.8), [('ha', 26.0, 0), ('ha', 42.0, 1), ('card', 42.8, 0), ('ha', 55.0, 1),
                                      ('ha', 98.0, 1)], 'sbagliato'),
    ('QP5', 'lettura B1 con s0 = 4: riavvio a 1, alla fine del PdR (66 s, 12 s con gli Inquinanti) la velocita\' di '
     'prima 4, finale 4 -> sbagliato (scelta A di QP)',
     ('PI', 4, 0.5, 'card_u', 43.0), [('ha', 26.0, 0), ('ha', 42.0, 4), ('card', 43.0, 0), ('ha', 51.0, 1),
                                      ('ha', 66.0, 4), ('ha', 98.0, 4)], 'sbagliato'),
    ('P_ZERO_INQ', 'scelta A di QP (F6 «... VALE PER GLI INQUINANTI»): stesso caso, riavvio a 1 e finale 0 -> giusto',
     ('PI', 4, 0.5, 'card_u', 43.0), [('ha', 26.0, 0), ('ha', 42.0, 4), ('card', 43.0, 0), ('ha', 51.0, 1),
                                      ('ha', 98.0, 0)], 'giusto'),
    ('P_PDR_INQ', 'F6 «SE SUPERATO: MANTIENE LA VELOCITA\' IN USO», A27: tasto 0 con il comando degli Inquinanti in '
     'viaggio, riavvio a 1 e poi di nuovo 0 a meta\' allerta (codice 7e10e32): sbagliato in tutte le letture',
     ('PI', 4, 0.5, 'card_u', 42.3), [('ha', 26.0, 0), ('ha', 42.0, 4), ('card', 42.3, 0), ('ha', 50.0, 1),
                                      ('ha', 58.3, 0), ('ha', 66.95, 1), ('ha', 98.0, 0)], 'sbagliato'),
    ('P_ZERO_INQ', 'stesso caso con il codice come la lettura A (un solo riavvio, finale 0): giusto',
     ('PI', 4, 0.5, 'card_u', 42.3), [('ha', 26.0, 0), ('ha', 42.0, 4), ('card', 42.3, 0), ('ha', 50.0, 1),
                                      ('ha', 98.0, 0)], 'giusto'),
    ('QP4', 'decisione 2 (deciso, punto 2): VMC da 4,5 s, tasto 0 nello stesso decimo del comando 1 degli Inquinanti '
     'nel PdR partito da fermo: lo 0 rimandato a 54,9 s, 8 s dalla conferma del comando arrivato (47,05 s) -> giusto',
     ('PI', 0, 4.5, 'card_u', 41.9), [('card', 41.9, 0), ('ha', 42.0, 1), ('ha', 54.9, 0), ('ha', 67.95, 1),
                                      ('ha', 98.0, 0)], 'giusto'),
]


@pytest.mark.parametrize('regola,cella,c,azioni,atteso', RIGHE, ids=[f'{r[0]}-{i}' for i, r in enumerate(RIGHE)])
def test_regola(regola, cella, c, azioni, atteso):
    k = caso(*c)
    v = D.valuta(k, grezzo(k['s0'], k['L'], azioni, k['end']))
    assert v['esito'] == atteso, (regola, cella, v['motivi'])
    assert regola in MP.REGOLE


def _esito(c, azioni):
    k = caso(*c)
    return D.valuta(k, grezzo(k['s0'], k['L'], azioni, k['end']))


def test_scelta_qp_nel_motivo():
    """Lettura B1 (QP5) con la scelta A di QP: «sbagliato», il primo motivo nomina la domanda e la scelta."""
    v = _esito(('PI', 4, 0.5, 'card_u', 43.0), [('ha', 26.0, 0), ('ha', 42.0, 4), ('card', 43.0, 0), ('ha', 51.0, 1),
                                                ('ha', 66.0, 4), ('ha', 98.0, 4)])
    assert v['esito'] == 'sbagliato' and v['motivi'][0].startswith('QP scelta A ('), v


def test_cambiare_una_scelta_e_una_riga(monkeypatch):
    """Con l'altra lettera in SCELTE (una riga): QP = B (la lettura A non e' piu' accettata, la B si', la B1 no) e
    QP4 = A (gli 8 s dal comando: il rimando a 54,9 s e' oltre)."""
    a = [('ha', 36.0, 3), ('press', 36.0, 0), ('ha', 44.0, 0), ('ha', 53.0, 1), ('ha', 88.0, 0)]
    b = [('ha', 36.0, 3), ('press', 36.0, 0), ('ha', 44.0, 0), ('ha', 56.0, 3), ('ha', 88.0, 3)]
    c = ('IP', 3, 3.7, 'press', 36.0)
    assert (_esito(c, a)['esito'], _esito(c, b)['esito']) == ('giusto', 'sbagliato')
    monkeypatch.setitem(S.SCELTE['QP'], 'scelta', 'B')
    assert (_esito(c, a)['esito'], _esito(c, b)['esito']) == ('sbagliato', 'giusto')
    q4 = (('PI', 0, 4.5, 'card_u', 41.9), [('card', 41.9, 0), ('ha', 42.0, 1), ('ha', 54.9, 0), ('ha', 67.95, 1),
                                           ('ha', 98.0, 0)])
    assert _esito(*q4)['esito'] == 'giusto'
    monkeypatch.setitem(S.SCELTE['QP4'], 'scelta', 'A')
    assert _esito(*q4)['esito'] == 'sbagliato'


def test_conto_esatto_e_sottoclassi():
    assert D.conta('P') == P.conta() == 5306
    assert 'P' in D.CLASSI
    sotto = collections.Counter(D.sottoclasse(c) for c in D.elenca('P'))
    assert sum(sotto.values()) == 5306
    assert sotto['P/IP/senza_scelta'] == sotto['P/PI/senza_scelta'] == 21
    for o, ks in (('IP', ('PA', 'PF')), ('PI', ('IA', 'PF'))):
        for k in ks:
            # stesso decimo: K-0,1 e K, 2 fonti, 7 velocita' di partenza, 3 tempi di risposta
            assert sotto[f'P/{o}/{k}/stesso_decimo'] == 2 * 2 * 7 * 3
            assert sotto[f'P/{o}/{k}/prima'] == 9 * 2 * 7 * 3
            assert sotto[f'P/{o}/{k}/dopo'] == 10 * 2 * 7 * 3
            assert sotto[f'P/{o}/{k}/ripetizione'] == 31 * 2 * 7          # solo la VMC da 4,5 s


def test_id_avanti_e_indietro():
    n = D.conta('P')
    for i in (0, 1, 84, 85, 86, 378, 379, 2653, n - 2, n - 1):
        c = next(D.elenca('P', i, i + 1))
        assert c['n'] == i
        assert D.indice(c['id']) == i
        assert D.caso_da_id(c['id']) == c
    ids = [c['id'] for c in D.elenca('P')]
    assert len(set(ids)) == n
    with pytest.raises(KeyError):
        D.caso_da_id('P|IP|s3|L0.5|card_u|0|50.0')        # fuori dalle finestre


def test_scenario():
    c = caso('IP', 3, 3.7, 'press', 55.9)
    s = D.scenario(c)
    assert s['id'] == c['id'] and s['end'] == c['end'] == 118.0
    assert ['latency', 3.7] in s['setup'] and ['press', 3] in s['setup']
    assert [55.9, ['press', 0]] in s['timeline']
    assert [10.0, ['env', {'co2': 1500.0}]] in s['timeline'] and [44.0, ['env', {'ue': 30.0, 'te': 10.0}]] in s['timeline']
    assert D.sottoclasse(c) == 'P/IP/PF/stesso_decimo'


def test_classe_a_invariata():
    assert D.conta('A') == 1_303_540
    c = next(D.elenca('A', 654_321, 654_322))
    assert D.caso_da_id(c['id']) == c and D.sottoclasse(c).startswith('A/')
