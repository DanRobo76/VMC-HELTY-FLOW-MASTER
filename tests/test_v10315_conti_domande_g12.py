"""Giro 12 (g12-mod, 22-12-2026): conti per domanda in ogni caso del controllo completo e decisioni di modello aperte.

1. Conti per domanda (esegui.py, comune.py, raccogli.py, leggi_registro.py, conta_domande.py): esegui.py rivaluta ogni
   caso (giusto o no) con ogni lettera delle domande di modello_scelte.SCELTE che il modello tocca, scrive la riga
   compatta in domande.tsv e le somme in conti.json («domande»), che e' nell'archivio stampato nel registro del job;
   raccogli.py e conta_domande.py --controllo le sommano.
2. Domande nuove (modello_scelte.SCELTE, rapporti g11-f par. 1, 2b, 3, g11-c par. 5, g11-mod par. 5):
   QF7 (comando d'avvio in viaggio al taglio, C), QF8 (interruzione non rilevata nell'attesa della fine, A), QF9
   (principale nella situazione di QF4 con QF5 B, A), QC8 C -> A, QF10 (scelta dall'App subito dopo l'arrivo del ripristino, B), QC9
   (Velocita' 0 dall'App al bordo dei 4 s di A21, B).
I grezzi sono quelli veri del simulatore (codice delle basi dei giri 10-11), ridotti alle voci che il modello legge.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys

import pytest

QUI = os.path.dirname(os.path.abspath(__file__))
VC = os.path.join(QUI, '..', 'strumenti', 'verifica_completa')
sys.path.insert(0, VC)
import comune  # noqa: E402
import conta_domande as CD  # noqa: E402
import dominio as D  # noqa: E402
import dominio_prova  # noqa: E402
import esegui  # noqa: E402
import modello_scelte as S  # noqa: E402
import raccogli  # noqa: E402


@pytest.fixture
def scelta(monkeypatch):
    """Cambia la lettera di una domanda solo per la prova."""
    def cambia(domanda, lettera):
        monkeypatch.setitem(S.SCELTE, domanda, dict(S.SCELTE[domanda], scelta=lettera))
    return cambia


def _v(g):
    return D.valuta(D.caso_da_id(g['id']), json.loads(json.dumps(g)))['esito']


def _lettere(g, domanda):
    _, per = CD.conta_caso(D, D.caso_da_id(g['id']), json.loads(json.dumps(g)))
    return per.get(domanda)


# --------------------------------------------------------------------------------------------- grezzi ridotti
# Inquinanti da 0: avvio (Velocita' 1) a 18,0 nello stesso istante del taglio (Black-Out rilevato), comando mai eseguito;
# ripristino a 111,05: il codice manda la Velocita' 1 dell'allerta e la fine 12 s dopo (QF5 B), non la fine allerta (QF4 A).
CO2_AVVIO_IN_VIAGGIO = {"id": "F|S|CO2|s0|L0.5|D60|V1|18.0",
 "ip": [[23.0, "OFF-Line"], [79.05, "ON-Line"]],
 "log": [[18.0, "power", "off", "power_off", 0], [18.0, "cmd", "0000001", "ha", 0],
         [22.05, "cmd", "0000001", "ha", 0], [26.1, "cmd", "0000001", "ha", 0], [30.15, "cmd", "0000001", "ha", 0],
         [34.2, "cmd", "0000001", "ha", 0], [38.25, "cmd", "0000001", "ha", 0], [42.3, "cmd", "0000001", "ha", 0],
         [46.35, "cmd", "0000001", "ha", 0], [50.4, "cmd", "0000001", "ha", 0], [54.45, "cmd", "0000001", "ha", 0],
         [78.0, "speed", 0, "power_on", 0], [111.05, "cmd", "0000001", "ha", 0], [111.55, "speed", 1, "cmd_ha", 0],
         [123.1, "cmd", "0000000", "ha", 1], [123.6, "speed", 0, "cmd_ha", 1]],
 "raw": [[18.95, "unavailable"], [78.95, "00000"], [112.05, "00001"], [123.95, "00000"]],
 "seen": [[0.0, 0], [18.95, 0], [78.95, 0], [112.05, 1], [123.95, 0]],
 "snaps": {"final": [0, True]}}

CO2_TAGLIO_PRIMA = {"id": "F|S|CO2|s0|L0.5|D60|V1|16.3",
 "ip": [[23.0, "OFF-Line"], [79.05, "ON-Line"]],
 "log": [[16.3, "power", "off", "power_off", 0], [18.0, "cmd", "0000001", "ha", 0],
         [22.05, "cmd", "0000001", "ha", 0], [26.1, "cmd", "0000001", "ha", 0], [30.15, "cmd", "0000001", "ha", 0],
         [34.2, "cmd", "0000001", "ha", 0], [38.25, "cmd", "0000001", "ha", 0], [42.3, "cmd", "0000001", "ha", 0],
         [46.35, "cmd", "0000001", "ha", 0], [50.4, "cmd", "0000001", "ha", 0], [54.45, "cmd", "0000001", "ha", 0],
         [76.3, "speed", 0, "power_on", 0], [111.05, "cmd", "0000001", "ha", 0], [111.55, "speed", 1, "cmd_ha", 0],
         [123.1, "cmd", "0000000", "ha", 1], [123.6, "speed", 0, "cmd_ha", 1]],
 "raw": [[18.0, "unavailable"], [78.95, "00000"], [112.05, "00001"], [123.95, "00000"]],
 "seen": [[0.0, 0], [18.0, 0], [78.95, 0], [112.05, 1], [123.95, 0]],
 "snaps": {"final": [0, True]}}

APP_DOPO_RIPRISTINO = {"id": "F|C|NESSUNA|s2|L0.5|D10|V1|press|1|111.7",
 "ip": [[73.0, "OFF-Line"], [79.05, "ON-Line"]],
 "log": [[60.0, "power", "off", "power_off", 2], [70.0, "speed", 1, "power_on", 2],
         [111.05, "cmd", "0000002", "ha", 1], [111.55, "speed", 2, "cmd_ha", 1], [111.7, "speed", 1, "user", 2],
         [115.1, "cmd", "0000002", "ha", 1], [115.6, "speed", 2, "cmd_ha", 1]],
 "raw": [[63.95, "unavailable"], [73.95, "00001"], [116.1, "00002"]],
 "seen": [[0.0, 2], [63.95, 2], [73.95, 1], [116.1, 2]],
 "snaps": {"final": [2, True]}}

G5_APP_BORDO = {"id": "C|UMID|s0|a6|L0.5|press|1|38.5|press|0|43.0",
 "ip": [],
 "log": [[38.0, "cmd", "0000006", "ha", 0], [38.5, "speed", 6, "cmd_ha", 0], [38.5, "speed", 1, "user", 6],
         [43.0, "speed", 0, "user", 1], [51.05, "cmd", "0000006", "ha", 0], [51.55, "speed", 6, "cmd_ha", 0],
         [86.0, "cmd", "0000000", "ha", 6], [86.5, "speed", 0, "cmd_ha", 6]],
 "raw": [[38.95, "00001"], [43.0, "00000"], [52.05, "00006"], [87.0, "00000"]],
 "seen": [[0.0, 0], [38.95, 1], [43.0, 0], [52.05, 6], [87.0, 0]],
 "snaps": {"final": [0, True]}}

UMID_FINENDO_NON_RILEVATA = {"id": "F|S|UMID|s0|L0.5|D10|V1|79.9",
 "ip": [[93.0, "OFF-Line"], [99.05, "ON-Line"]],
 "log": [[38.0, "cmd", "0000003", "ha", 0], [38.5, "speed", 3, "cmd_ha", 0], [79.9, "power", "off", "power_off", 3],
         [86.0, "cmd", "0000000", "ha", 3], [89.9, "speed", 1, "power_on", 3], [131.05, "cmd", "0000003", "ha", 1],
         [131.55, "speed", 3, "cmd_ha", 1]],
 "raw": [[38.95, "00003"], [83.95, "unavailable"], [90.0, "00001"], [132.05, "00003"]],
 "seen": [[0.0, 0], [38.95, 3], [83.95, 3], [90.0, 1], [132.05, 3]],
 "snaps": {"final": [3, True]}}

PDR_AVVIO_IN_VIAGGIO = {"id": "F|S|PDR|s2|L3.7|D10|V1|29.1",
 "ip": [[43.0, "OFF-Line"], [49.05, "ON-Line"]],
 "log": [[26.0, "cmd", "0000000", "ha", 2], [29.1, "power", "off", "power_off", 2],
         [30.05, "cmd", "0000000", "ha", 2], [34.1, "cmd", "0000000", "ha", 2], [38.15, "cmd", "0000000", "ha", 2],
         [39.1, "speed", 1, "power_on", 2], [81.05, "cmd", "0000002", "ha", 1], [84.75, "speed", 2, "cmd_ha", 1],
         [101.1, "cmd", "0000002", "ha", 2], [104.8, "speed", 2, "cmd_ha", 2]],
 "raw": [[30.0, "unavailable"], [39.15, "00001"], [85.05, "00002"]],
 "seen": [[0.0, 2], [30.0, 2], [39.15, 1], [85.05, 2]],
 "snaps": {"final": [2, True]}}


# --------------------------------------------------------------------------------------------- 2. domande nuove
def test_domande_nuove_in_scelte():
    attese = {'QF7': 'C', 'QF8': 'C', 'QF9': 'A', 'QF10': 'B', 'QC9': 'B', 'QC8': 'A'}     # QF8 A -> C: giro 15
    for d, x in attese.items():
        s = S.SCELTE[d]
        assert s['scelta'] == x and x in s['opzioni'] and s['frase'] and s['motivo'], d
        assert s['principale'] in s['opzioni'], d


def test_qf7_avvio_in_viaggio_al_taglio(scelta):
    g = CO2_AVVIO_IN_VIAGGIO
    assert _v(g) == 'giusto'
    cat, esiti = _lettere(g, 'QF7')
    assert cat == 'proposta' and esiti == {'A': 'sbagliato', 'B': 'giusto', 'C': 'giusto'}
    scelta('QF7', 'A')                  # il modello del giro 11: «sbagliato QF4 (il codice segue la lettura B)»
    v = D.valuta(D.caso_da_id(g['id']), json.loads(json.dumps(g)))
    assert v['esito'] == 'sbagliato'


def test_qf7_non_tocca_il_taglio_prima_dell_avvio():
    # taglio a 16,3, prima dell'avvio (QF5 B). Giro 13 (g13-mod, QF7 allo specchio): Home Assistant vede la VMC
    # OFF-Line solo a 23,0, dopo il comando d'avvio (18,0): ora QF7 e' toccata e il codice fa B (giusto con B e C)
    assert _v(CO2_TAGLIO_PRIMA) == 'giusto'
    assert _lettere(CO2_TAGLIO_PRIMA, 'QF7') == ('proposta', {'A': 'sbagliato', 'B': 'giusto', 'C': 'giusto'})


def test_qf7_pdr_avvio_perso_resta_giusto(scelta):
    # Lim. Δ PdR con l'avvio (0) perso al taglio: giusto con ogni lettera (il giro 11 lo rendeva giusto con QF4 A)
    for x in 'ABC':
        scelta('QF7', x)
        assert _v(PDR_AVVIO_IN_VIAGGIO) == 'giusto', x


def test_qf8_interruzione_nell_attesa_della_fine(scelta):
    g = UMID_FINENDO_NON_RILEVATA
    assert _v(g) == 'giusto'            # il codice rimanda l'ultima velocita' letta (3): lettura A
    cat, esiti = _lettere(g, 'QF8')
    # giro 15 (g15-mf): QF8 = C, la fine (86,0) non e' ripetuta e non arriva: con C vale A
    assert cat == 'proposta' and esiti == {'A': 'giusto', 'B': 'sbagliato', 'C': 'giusto'}


def test_qf10_app_dopo_l_arrivo_del_ripristino(scelta):
    g = APP_DOPO_RIPRISTINO
    assert _v(g) == 'giusto'
    cat, esiti = _lettere(g, 'QF10')
    assert cat == 'proposta' and esiti == {'A': 'sbagliato', 'B': 'giusto'}


def test_qc9_velocita_0_dall_app_al_bordo(scelta):
    g = G5_APP_BORDO
    assert _v(g) == 'giusto'
    cat, esiti = _lettere(g, 'QC9')
    assert cat == 'proposta' and esiti == {'A': 'sbagliato', 'B': 'giusto'}


# --------------------------------------------------------------------------------------------- 1. conti per domanda
def test_sigle_compatte():
    assert comune.voci_domanda('p') == ['proposta']
    assert comune.voci_domanda('p:A+B') == ['proposta', 'proposta_e:A+B']
    assert comune.voci_domanda('a:B') == ['altra', 'altra:B']
    assert comune.voci_domanda('n') == ['nessuna'] and comune.voci_domanda('v') == ['vista']
    with pytest.raises(ValueError):
        comune.voci_domanda('x')
    assert comune.leggi_domande_riga('QC4=p QC5=a:B') == {'QC4': 'p', 'QC5': 'a:B'}
    assert comune.leggi_domande_riga('-') == {}
    per = {'QC5': ('altra', {'A': 'sbagliato', 'B': 'giusto'}), 'QC7': ('proposta', {'C': 'giusto', 'A': 'giusto',
                                                                                     'B': 'sbagliato'}),
           'QB5': ('vista', {'B': 'giusto', 'A': 'giusto'}), 'QC1': ('nessuna', {'A': 'sbagliato', 'B': 'errore'})}
    riga = CD.compatta(per)
    assert riga == 'QB5=v QC1=n QC5=a:B QC7=p:A'
    voci = {d: comune.voci_domanda(x) for d, x in comune.leggi_domande_riga(riga).items()}
    assert voci == {d: CD.voci(d, *per[d]) for d in per}
    assert CD.compatta({}) == '-'
    assert comune.riga_domande({'QC5': {'altra': 2, 'altra:B': 2, 'proposta': 3, 'vista': 1}}) == \
        'QC5 5/3/2/0/1 (altra B 2)'


def test_leggi_domande_riga_incompleta(tmp_path):
    p = tmp_path / 'domande.tsv'
    p.write_bytes(b'3\tQC4=p\n4\t-\n5\tQC5=a:')
    assert comune.leggi_domande(str(p), tronca=True) == {3: {'QC4': 'p'}, 4: {}}
    assert p.read_bytes() == b'3\tQC4=p\n4\t-\n'


def _lotto(tmp_path, classe='PROVA', extra=()):
    a = esegui.argomenti(['--dominio', 'dominio_prova', '--classe', classe, '--uscita', str(tmp_path / 'l'),
                          '--lotto', '0', '--lotti', '200', *extra])
    return esegui.Lotto(a, dominio_prova, 'dominio_prova', os.path.join(QUI, '..'))


def test_lotto_conti_per_domanda_e_ripresa(tmp_path):
    lotto = _lotto(tmp_path)
    lotto.apri()
    lotto.registra(0, dict(esito='giusto', domande='QC4=p QC7=p:A'))
    lotto.registra(1, dict(esito='sbagliato', motivi=['x'], domande='QC4=a:B'))
    lotto.registra(2, dict(esito='giusto', domande='-'))
    lotto.registra(3, dict(esito='giusto'))                  # senza conti per domanda (--senza-domande o errore)
    lotto.chiudi()
    c = lotto.conti()
    assert c['domande'] == {'QC4': {'proposta': 1, 'altra': 1, 'altra:B': 1},
                            'QC7': {'proposta': 1, 'proposta_e:A': 1}}
    assert c['domande_casi'] == 3
    assert c['domande_esempi']['QC4|altra:B'] == [lotto.casi[1]['id']]
    assert 'QC4|vista' not in c['domande_esempi']
    # una riga di domande.tsv senza la riga di fatti.tsv (processo interrotto) non conta alla ripresa
    with open(lotto.p['domande'], 'a', encoding='ascii') as f:
        f.write('4\tQC4=n\n')
    lotto2 = _lotto(tmp_path)
    c2 = lotto2.conti()
    assert c2['domande'] == c['domande'] and c2['domande_casi'] == 3
    dati = json.loads(open(lotto2.p['conti'], encoding='utf-8').read())
    assert dati['domande']['QC4']['altra:B'] == 1


def _conti_lotto(cartella, classe, lotto, lotti, n, domande, casi_domande):
    da, a = comune.intervallo(n, lotto, lotti)
    d = os.path.join(cartella, f'lotto-{classe}-{lotto}')
    os.makedirs(d)
    c = dict(comune.conti_vuoti(), giusti=a - da)
    c['casi'] = a - da
    comune.scrivi_json(os.path.join(d, 'conti.json'), dict(
        formato=1, dominio='dominio_prova', classe=classe, lotto=lotto, lotti=lotti, da=da, a=a, totale_classe=n,
        conti=c, sottoclassi={'-': dict(c)}, completo=True, anomalie=[], commit='x', sessioni=[{}],
        domande=domande, domande_casi=casi_domande, domande_scelte={q: S.SCELTE[q]['scelta'] for q in domande},
        domande_esempi={f'{q}|{k}': [f'{classe}|{lotto}|{k}'] for q, v in domande.items() for k in v if k != 'vista'}))
    with open(os.path.join(d, 'fatti.tsv'), 'w', encoding='ascii') as f:
        f.writelines(f'{i}\tg\n' for i in range(da, a))
    open(os.path.join(d, 'esiti.jsonl'), 'w').close()


def test_raccogli_e_controllo_sommano(tmp_path, capsys):
    _conti_lotto(str(tmp_path), 'C', 0, 2, 10, {'QC5': {'proposta': 2, 'altra': 1, 'altra:B': 1, 'vista': 1}}, 5)
    _conti_lotto(str(tmp_path), 'C', 1, 2, 10, {'QC5': {'proposta': 1}, 'QC7': {'vista': 4}}, 5)
    classi, lotti, anomalie = raccogli.somma(str(tmp_path))
    assert not anomalie
    assert classi['C']['domande'] == {'QC5': {'proposta': 3, 'altra': 1, 'altra:B': 1, 'vista': 1},
                                      'QC7': {'vista': 4}}
    assert classi['C']['domande_casi'] == 10
    md, _ = raccogli.riepilogo_md(classi, raccogli.gruppi(lotti), anomalie)
    assert '## Conti per domanda' in md and '| QC5 | A | 4 | 3 | 1 | 0 | 1 |' in md
    r = CD.da_controllo(str(tmp_path))
    t = {x['domanda']: x for x in r['lotti'].tabella()}
    assert (t['QC5']['decide'], t['QC5']['proposta'], t['QC5']['altra'], t['QC5']['vista']) == (4, 3, 1, 1)
    assert t['QC7']['decide'] == 0 and t['QC7']['vista'] == 4
    assert r['lotti'].casi == {'C': 10}
    assert CD.main(['--controllo', str(tmp_path), '--uscita', str(tmp_path / 'u.json')]) == 0
    out = capsys.readouterr().out
    assert 'conti per domanda di OGNI caso' in out and 'NON contabili' not in out
    d = json.loads((tmp_path / 'u.json').read_text())
    assert d['lotti']['casi'] == {'C': 10}


def test_controllo_senza_conti_dei_lotti(tmp_path, capsys):
    # run di prima del giro 12: conti.json senza «domande»
    _conti_lotto(str(tmp_path), 'C', 0, 1, 4, {}, 0)
    assert CD.main(['--controllo', str(tmp_path)]) == 0
    assert 'NON contabili' in capsys.readouterr().out


def test_figlio_scrive_i_conti_per_domanda():
    # il processo figlio usa conta_domande come conta_caso: stesse sigle sul grezzo vero
    g = json.loads(json.dumps(CO2_AVVIO_IN_VIAGGIO))
    caso = D.caso_da_id(g['id'])
    with CD._Registro() as reg:
        v = D.valuta(caso, g)
    riga = CD.compatta(CD.altre_lettere(D, caso, g, reg.viste, v['esito']))
    e0, per = CD.conta_caso(D, caso, json.loads(json.dumps(CO2_AVVIO_IN_VIAGGIO)))
    assert riga == CD.compatta(per) and e0 == v['esito'] == 'giusto'
    assert 'QF7=p:B' in riga.split()


def test_esegui_opzione_senza_domande():
    a = esegui.argomenti(['--classe', 'PROVA', '--uscita', 'x', '--senza-domande'])
    assert a.senza_domande
    assert not esegui.argomenti(['--classe', 'PROVA', '--uscita', 'x']).senza_domande
    assert esegui.Simulatore.conta_domande is None


def test_leggi_registro_somma(tmp_path):
    _conti_lotto(str(tmp_path), 'C', 0, 1, 4, {'QC5': {'proposta': 2, 'vista': 1}}, 4)
    r = subprocess.run([sys.executable, '-c', 'import sys; sys.path.insert(0, sys.argv[1]); import leggi_registro as L; '
                        'print(L.somma_domande(sys.argv[2]))', VC, str(tmp_path)], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    assert r.stdout.strip() == "({'QC5': {'proposta': 2, 'vista': 1}}, 4, 4)"
