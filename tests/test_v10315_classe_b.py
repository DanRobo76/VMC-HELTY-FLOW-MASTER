"""10.3.15 giro 3: Classe B del controllo completo (due allerte sovrapposte, nessuna scelta).

Dominio (strumenti/verifica_completa/dominio_b.py, agganci in dominio.py): conto esatto, id avanti e indietro, scenario.
Modello (modello_b.py, scritto solo dal Foglio Logiche del 16-12-2026 e dalle decisioni): regole su casi costruiti a
mano, una riga per regola con la cella del Foglio (o la decisione); il grezzo e' quello che darebbe il simulatore
(registro della VMC finta, letture di Home Assistant, snap dei sensori). Nessun Home Assistant, nessun simulatore.
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest

_CARTELLA = Path(__file__).resolve().parents[1] / "strumenti" / "verifica_completa"


def _carica():
    sys.path.insert(0, str(_CARTELLA))
    spec = importlib.util.spec_from_file_location("vc_dominio_b_test", _CARTELLA / "dominio.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


D = _carica()
import dominio_b as B  # noqa: E402
import modello_b as MB  # noqa: E402

M = D.M


def snaps(caso, sbaglia=None):
    """Snap dei sensori come li scrive il runner: ogni sensore oltre soglia solo nel suo intervallo."""
    iv = {caso['A']: (caso['t_on'], caso['t_off']), caso['A2']: (caso['t2_on'], caso['t2_off'])}
    out = {}
    for nome, t in B.istanti_snap(caso).items():
        st = {}
        for X, k in MB.SENS.items():
            on = X in iv and iv[X][0] <= t < iv[X][1]
            st[k] = sorted(MB.SI[k] if on else MB.NO[k])[0]
        if sbaglia and sbaglia[0] == nome:
            st[sbaglia[1]] = sbaglia[2]
        out[nome] = [0, True, st]
    return out


def grezzo(caso, comandi, sbaglia=None):
    """comandi: [(t, v)] comandi dell'automazione (eseguiti dalla VMC dopo la latenza L); letture di Home Assistant
    ogni secondo (a k + 0,05 s, nel campo raw solo i cambi)."""
    s0, L = caso['s0'], caso['L']
    ev = []
    for i, (t, v) in enumerate(comandi):
        ev.append((t, i, 'cmd', f'000000{v}', 'ha'))
        ev.append((round(t + L, 3), i, 'speed', v, 'cmd_ha'))
    ev.sort(key=lambda e: (e[0], e[1]))
    log, cur = [], s0
    for t, _, k, v, src in ev:
        log.append([t, k, v, src, cur])
        if k == 'speed':
            cur = v
    raw, letto, j, vv = [], s0, 0, s0
    cambi = [(e[0], e[2]) for e in log if e[1] == 'speed']
    k = 0
    while k + 0.05 <= caso['end']:
        t = k + 0.05
        while j < len(cambi) and cambi[j][0] <= t + 1e-9:
            vv = cambi[j][1]
            j += 1
        if vv != letto:
            raw.append([t, f'0000{vv}'])
            letto = vv
        k += 1
    sn = snaps(caso, sbaglia)
    sn['final'] = [cur, True]
    return dict(log=log, raw=raw, seen=[[0.0, s0]], events=[], snaps=sn)


# (regola, cella, id del caso, comandi, esito)
RIGHE = [
    # decisione 14, C6/D6: Umidita' finita durante il Δ Temp.: prima torna la sua velocita', poi la fine dopo 28 s
    ('RB_d14', 'D6, decisione 14', 'B|UMID|DELTA|s0|a3|L0.5|45.0', [(38.0, 3), (49.0, 1), (73.0, 3), (101.0, 0)], 'giusto'),
    ('RB_d14', 'D6, decisione 14 (fine subito: no)', 'B|UMID|DELTA|s0|a3|L0.5|45.0', [(38.0, 3), (49.0, 1), (73.0, 0)],
     'sbagliato'),
    # decisione 12, F6: Inquinanti rientrati durante il Lim. Δ PdR: ripresa dopo 8 s, Velocita' 0 dopo altri 16 s
    ('RB_d12', 'F6, decisione 12', 'B|CO2|PDR|s2|a2|L0.5|20.0', [(32.0, 2), (50.0, 2), (66.0, 0), (84.0, 2)], 'giusto'),
    ('RB_d12', 'F6, decisione 12 (16 s dal rientro: no)', 'B|CO2|PDR|s2|a2|L0.5|20.0', [(58.0, 0), (84.0, 2)],
     'sbagliato'),
    # E6 «CO₂ > 800 ppm E/O VOC > 300 ppb»: una sola allerta, finisce con l'ultimo sensore
    ('RB_inq_eo', 'E6, A28', 'B|CO2|VOC|s0|a2|L0.5|20.0', [(18.0, 1), (60.0, 0)], 'giusto'),
    ('RB_inq_eo', 'E6, A28 (fine col CO₂: no)', 'B|CO2|VOC|s0|a2|L0.5|20.0', [(18.0, 1), (50.0, 0)], 'sbagliato'),
    # A21: Umidita' partita da 0 finita con gli Inquinanti presenti: Velocita' 1 (28 s), poi 0 al loro rientro (8 s)
    ('RB_umid_inq', 'A21', 'B|UMID|CO2|s0|a3|L0.5|50.0', [(38.0, 3), (86.0, 1), (90.0, 0)], 'giusto'),
    ('RB_umid_inq', 'A21 (Velocita\' 0 a fine Umidita\': no)', 'B|UMID|CO2|s0|a3|L0.5|50.0', [(38.0, 3), (86.0, 0)],
     'sbagliato'),
    # A21 N.B.: Umidita' salita durante il Congelamento: non scatta; parte 28 s dopo la fine del Congelamento
    ('RB_umid_no', 'A21, A21 N.B., C6', 'B|CONG|UMID|s0|a3|L0.5|12.0', [(10.0, 0), (26.0, 0), (54.0, 3), (88.0, 0)],
     'giusto'),
    ('RB_umid_no', 'A21 N.B. (avvio durante il Congelamento: no)', 'B|CONG|UMID|s0|a3|L0.5|12.0',
     [(10.0, 0), (40.0, 3), (88.0, 0)], 'sbagliato'),
    # C6/D6 «A FINE ALLERTA LA LOGICA INQUINANTI RIPARTE», E7 TIMING 8
    ('RB_inq_riparte', 'D6, E7', 'B|DELTA|CO2|s0|a2|L0.5|15.0', [(14.0, 1), (38.0, 0), (46.0, 1), (55.0, 0)], 'giusto'),
    # C6 «RIPRISTINO DELLA VELOCITA' IN USO» con gli Inquinanti in corso: la loro velocita'
    ('RB_ripr', 'C6', 'B|CO2|CONG|s0|a2|L0.5|20.0', [(18.0, 1), (20.0, 0), (36.0, 1), (50.0, 0)], 'giusto'),
    # QB1: ripristino a 0 e ripartenza degli Inquinanti dopo 8 s (lettura alternativa: da decidere)
    ('QB1', 'C6, E7', 'B|CO2|CONG|s0|a2|L0.5|20.0', [(18.0, 1), (20.0, 0), (44.0, 1), (50.0, 0)], 'da_decidere'),
    # QB2: CO₂/VOC che risale nell'attesa della fine (8 s) degli Inquinanti
    ('QB2', 'E6, A28', 'B|CO2|VOC|s0|a2|L0.5|45.0', [(18.0, 1), (50.0, 0), (53.0, 1), (85.0, 0)], 'da_decidere'),
    ('RB_inq_eo', 'E6, A28 (fine annullata)', 'B|CO2|VOC|s0|a2|L0.5|45.0', [(18.0, 1), (85.0, 0)], 'giusto'),
    # F6 «A FINE ALLERTA RIPRISTINO DELLA VELOCITA'» con gli Inquinanti finiti prima (E7-E13): resta la velocita'
    # memorizzata (A28 N.B. memoria di Velocita' 0 azzerata, nessun ritorno a 1)
    ('RB_pdr_fine', 'F6, A28 N.B.', 'B|PDR|CO2|s0|a2|L3.7|26.2', [(34.2, 1), (66.2, 0)], 'giusto'),
    # F6: Inquinanti saliti nell'attesa della fine del PdR ma non ancora partiti (8 s): a fine PdR la velocita'
    # memorizzata, poi gli Inquinanti al loro avvio
    ('RB_pdr_fine', 'F6, E7', 'B|PDR|CO2|s0|a2|L3.7|71.6', [(79.6, 1), (111.6, 0)], 'giusto'),
    ('RB_pdr_fine', 'F6, E7 (Velocita\' 1 a fine PdR prima degli Inquinanti: no)', 'B|PDR|CO2|s0|a2|L3.7|71.6',
     [(74.0, 1), (111.6, 0)], 'sbagliato'),
    # A21 NOTE: Umidita' partita da 0, a fine Umidita' gli Inquinanti presenti: Velocita' 1 (28 s), 0 al loro rientro
    ('RB_umid_inq', 'A21 NOTE', 'B|UMID|CO2|s0|a3|L0.5|77.5', [(38.0, 3), (86.0, 1), (117.5, 0)], 'giusto'),
    # QB11: come la decisione 14, a fine Inquinanti la velocita' dell'Umidita' e poi l'arresto dopo 28 s
    ('QB11', 'A21 «ARRESTO ... NON SONO PRESENTI ALLERTE»', 'B|UMID|CO2|s0|a3|L0.5|77.5',
     [(38.0, 3), (117.5, 3), (145.5, 0)], 'da_decidere'),
    # QB12: comando del Congelamento che aspetta un giro di conferma intero (4,8 s) di A27 «OGNI 4-5 SECONDI»
    ('QB12', 'A27, A27 N.B.', 'B|UMID|CONG|s2|a3|L0.5|43.3', [(38.0, 2), (43.05, 2), (48.1, 0), (59.3, 2)],
     'da_decidere'),
    ('RB_pri', 'A27 N.B. (6,2 s dopo il TIMING: no)', 'B|UMID|CONG|s2|a3|L0.5|43.3',
     [(38.0, 2), (43.05, 2), (49.5, 0), (59.3, 2)], 'sbagliato'),
    # QB5: Inquinanti saliti nell'attesa della fine dell'Umidita', non ancora partiti (8 s) alla sua fine
    ('QB5', 'A21 NOTE, E7', 'B|UMID|CO2|s0|a3|L0.5|81.9', [(38.0, 3), (86.0, 0), (91.05, 1), (121.9, 0)],
     'da_decidere'),
    ('QB5', 'A21, E7 (QB5 + QB11)', 'B|UMID|CO2|s0|a3|L0.5|32.3', [(38.0, 3), (72.3, 3), (100.3, 0)], 'da_decidere'),
]


@pytest.mark.parametrize('regola,cella,id_caso,comandi,atteso', RIGHE, ids=[f'{r[0]}-{i}' for i, r in enumerate(RIGHE)])
def test_regola(regola, cella, id_caso, comandi, atteso):
    c = D.caso_da_id(id_caso)
    v = D.valuta(c, grezzo(c, comandi))
    assert v['esito'] == atteso, (regola, cella, v['motivi'])


def test_regole_e_domande_hanno_cella():
    usate = {r[0] for r in RIGHE if r[0].startswith('RB_')}
    assert usate <= set(MB.REGOLE_B)
    for nome, (cella, testo) in MB.REGOLE_B.items():
        assert cella and testo, nome
    assert {r[0] for r in RIGHE if r[0].startswith('QB')} <= set(MB.DOMANDE)


def test_sensori():
    """Il sensore di una allerta non deve far partire o finire l'altra (es. Lim. Δ PdR con l'umidita' interna)."""
    c = D.caso_da_id('B|PDR|UMID|s0|a3|L0.5|30.0')
    ok = grezzo(c, [(26.0, 0), (74.0, 0)])
    assert D.valuta(c, ok)['esito'] == 'giusto'
    v = D.valuta(c, grezzo(c, [(26.0, 0), (74.0, 0)], sbaglia=('s2_on', 'pdr', 'Si può impiegare')))
    assert v['esito'] == 'sbagliato' and any(m.startswith('SENS: pdr') for m in v['motivi'])


def test_conto_esatto():
    assert D.conta('B') == 529_956 == D._conta_B() == B.conta()
    blocchi = B.blocchi()
    assert len(blocchi) == 24 * 7 * 2 + 10 * 7 * 2 * 3      # 756: 24 coppie, s0, L; Umidita' con 4 avvii
    assert sum(b[5] for b in blocchi) == 529_956
    assert len(B.COPPIE) == 24 and len(set(B.COPPIE)) == 24
    assert all(D.GRUPPI_B.index(next(g for g in D.GRUPPI_B if a in g)) !=
               D.GRUPPI_B.index(next(g for g in D.GRUPPI_B if b in g)) for a, b in B.COPPIE)
    assert D.conta('A') == 1_303_540
    with pytest.raises(NotImplementedError):
        D.conta('C')


def test_id_avanti_e_indietro():
    n = D.conta('B')
    for i in (0, 1, 340, 341, 342, 9_547, 100_000, 264_978, n - 2, n - 1):
        c = next(D.elenca('B', i, i + 1))
        assert c['n'] == i and c['classe'] == 'B'
        assert D.indice(c['id']) == i
        assert D.caso_da_id(c['id']) == c
    ids = [c['id'] for c in D.elenca('B', 200_000, 203_000)]
    assert len(set(ids)) == len(ids)
    assert D.caso_da_id('B|CONG|CO2|s0|a2|L0.5|4.0')['n'] == 0
    assert D.caso_da_id('B|UMID|VOC|s6|a6|L3.7|98.0')['n'] == n - 1
    with pytest.raises(KeyError):
        D.caso_da_id('B|CONG|DELTA|s0|a2|L0.5|4.0')     # stesso gruppo di sensori: fuori dal dominio
    with pytest.raises(KeyError):
        D.caso_da_id('B|CONG|CO2|s0|a2|L0.5|3.9')       # fuori dalla griglia


def test_scenario():
    c = D.caso_da_id('B|CO2|CONG|s3|a2|L3.7|20.0')
    s = D.scenario(c)
    assert s['id'] == c['id'] and s['end'] == c['end']
    assert ['latency', 3.7] in s['setup'] and ['press', 3] in s['setup'] and ['env', {'ti': 3.0}] in s['setup']
    assert [10.0, ['env', {'co2': 1500.0}]] in s['timeline'] and [20.0, ['env', {'te': -19.0}]] in s['timeline']
    assert [42.0, ['env', {'co2': 500.0}]] in s['timeline'] and [36.0, ['env', {'te': 10.0}]] in s['timeline']
    assert [n for _, n in s['checks']] == ['s1_on', 's2_on', 's2_off', 's1_off']
    assert D.sottoclasse(c) == 'B/CO2+CONG/durante'
    u = D.scenario(D.caso_da_id('B|PDR|UMID|s0|a6|L0.5|86.0'))
    assert ['select', D.S_UMID, 'Notturna'] in u['setup']
    assert u['end'] >= 86.0 + 48.0 + 28.0 + D.DOPO


def test_classe_a_invariata():
    """Gli agganci della Classe B non cambiano la Classe A (id, indici, sottoclassi)."""
    c = D.caso_da_id('A|UMID|s0|a6|L3.7|press|0|38.0')
    assert D.sottoclasse(c) == 'A/UMID/durante' and D.scenario(c)['meta']['fam'] == 'VC-A'
    assert next(D.elenca('A', 0, 1))['id'] == 'A|NESSUNA|s0|a2|L0.5|-'
