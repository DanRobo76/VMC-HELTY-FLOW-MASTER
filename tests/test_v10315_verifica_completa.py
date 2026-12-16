"""10.3.15: infrastruttura del controllo completo (strumenti/verifica_completa/): lotti, ripresa, somma, matrice e
workflow. Prove veloci senza Home Assistant (il simulatore non parte: esegui.py --senza-simulatore e la classe Lotto
con esiti scritti a mano); le prove con il simulatore sono nel rapporto dell'agente «griglia»."""
import json
import re
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

RADICE = Path(__file__).resolve().parents[1]
VC = RADICE / 'strumenti' / 'verifica_completa'
WF = RADICE / '.github' / 'workflows'
sys.path.insert(0, str(VC))

import comune  # noqa: E402
import dominio_prova  # noqa: E402
import esegui  # noqa: E402
import matrice  # noqa: E402
import raccogli  # noqa: E402


@pytest.mark.parametrize('n', [0, 1, 7, 1960, 1_000_003])
@pytest.mark.parametrize('lotti', [1, 3, 20, 256])
def test_lotti_contigui_e_esatti(n, lotti):
    """I lotti coprono [0, n) senza buchi né sovrapposizioni e differiscono al massimo di un caso."""
    pos, dim = 0, set()
    for i in range(lotti):
        da, a = comune.intervallo(n, i, lotti)
        assert da == pos and a >= da
        dim.add(a - da)
        pos = a
    assert pos == n
    assert max(dim) - min(dim) <= 1
    with pytest.raises(ValueError):
        comune.intervallo(n, lotti, lotti)


def test_fatti_riga_incompleta(tmp_path):
    """Una riga di fatti.tsv scritta a metà (processo ucciso) non conta e viene tolta."""
    p = tmp_path / 'fatti.tsv'
    p.write_bytes(b'0\tg\n1\ts\n2\t')
    assert comune.leggi_fatti(str(p), tronca=True) == {0: 'g', 1: 's'}
    assert p.read_bytes() == b'0\tg\n1\ts\n'
    p.write_bytes(b'0\tg\n1\tx\n')
    with pytest.raises(ValueError):
        comune.leggi_fatti(str(p))


def test_chiave_motivo():
    assert comune.chiave_motivo('TIM: primo comando (12.35, 0) atteso 1 a 4.00') == \
        comune.chiave_motivo('TIM: primo comando (3.1, 0) atteso 1 a 16')
    assert comune.chiave_motivo('RIM: finale 2 atteso 0 [(1.0, 2), (3.5, 0)]') == 'RIM: finale # atteso # […]'


def test_dominio_prova():
    for classe in ('PROVA', 'ERRORI'):
        n = dominio_prova.conta(classe)
        casi = list(dominio_prova.elenca(classe))
        assert len(casi) == n and len({c['id'] for c in casi}) == n
        assert list(dominio_prova.elenca(classe, 3, 7)) == casi[3:7]
        sc = dominio_prova.scenario(casi[0])
        assert sc['id'] == casi[0]['id'] and sc['end'] > sc['timeline'][0][0]
    assert dominio_prova.conta('PROVA') == 7 * 7 * 2 * 10 * 2
    caso = dominio_prova._prova(0)          # s0 0, scelta 0
    giusto = dict(snaps={'final': [0, True]}, log=[])
    assert dominio_prova.valuta(caso, giusto)['esito'] == 'giusto'
    caso = [c for c in dominio_prova.elenca('PROVA') if c['s0'] == 0 and c['c'] == 3 and c['src'] == 'press'][0]
    v = dominio_prova.valuta(caso, dict(snaps={'final': [3, True]}, log=[[caso['t'] + 2.0, 'speed', 3, 'user']]))
    assert v['esito'] == 'sbagliato' and v['istanti_diversi'] == 10     # da t+1 s a t+2 s (esclusa), a passi di 0,1 s


def _lotto(tmp_path, *argv):
    a = esegui.argomenti(['--dominio', 'dominio_prova', '--classe', 'ERRORI', '--uscita', str(tmp_path / 'l'),
                          '--senza-simulatore', '--silenzioso', *argv])
    return esegui.Lotto(a, dominio_prova, 'dominio_prova', str(RADICE))


def test_lotto_ripresa_e_conti(tmp_path, monkeypatch):
    """Esiti scritti come li scrive il ciclo dei processi figli, poi una ripresa: conti esatti, una sola riga per caso."""
    lotto = _lotto(tmp_path)
    assert (lotto.da, lotto.fino, lotto.attesi) == (0, 9, 9)
    lotto.apri()
    lotto.registra(0, dict(esito='giusto', motivi=[], grezzo=None))
    lotto.registra(5, dict(esito='sbagliato', motivi=['atteso 3 a 12.5 s'], istanti_diversi=4, grezzo={'log': []}))
    lotto.registra(6, dict(esito='forse'))                          # esito non valido -> errore
    lotto.chiudi()
    # riga di esiti scritta ma processo ucciso prima della riga di fatti: alla ripresa il caso si rifà
    with open(lotto.p['esiti'], 'a', encoding='utf-8') as f:
        f.write(json.dumps(dict(indice=7, id='ERRORI|figlio_morto|7', esito='errore', motivi=['x'])) + '\n')
    d = lotto.conti(finale=True)
    assert d['conti'] == dict(casi=9, giusti=1, sbagliati=1, da_decidere=0, errori=1, mancanti=6)
    assert d['sottoclassi']['sbagliato']['sbagliati'] == 1 and not d['completo']
    ripreso = _lotto(tmp_path)
    assert sorted(ripreso.fatti) == [0, 5, 6]
    esiti = comune.leggi_jsonl(ripreso.p['esiti'])
    assert [e['indice'] for e in esiti] == [5, 6] and esiti[1]['esito'] == 'errore'
    grezzi = comune.leggi_jsonl(ripreso.p['grezzi'])
    assert [g['indice'] for g in grezzi] == [5]
    ripreso.apri()
    for k in (1, 2, 3, 4, 7, 8):
        ripreso.registra(k, dict(esito='giusto', motivi=[]))
    ripreso.chiudi()
    d = ripreso.conti(finale=True)
    assert d['conti'] == dict(casi=9, giusti=7, sbagliati=1, da_decidere=0, errori=1, mancanti=0) and d['completo']
    # un altro lotto nella stessa cartella, o lo stesso con un altro codice (integrazione, simulatore, dominio): si ferma
    with pytest.raises(SystemExit):
        _lotto(tmp_path, '--lotti', '2')
    monkeypatch.setattr(esegui, 'impronta_codice', lambda repo, dom: 'codice cambiato')
    with pytest.raises(SystemExit):
        _lotto(tmp_path)


def test_esegui_senza_simulatore(tmp_path):
    r = subprocess.run([sys.executable, str(VC / 'esegui.py'), '--dominio', 'dominio_prova', '--classe', 'PROVA',
                        '--lotto', '2', '--lotti', '3', '--uscita', str(tmp_path / 'p'), '--senza-simulatore'],
                       capture_output=True, text=True, timeout=120)
    assert r.returncode == 3, r.stderr
    d = json.loads((tmp_path / 'p' / 'conti.json').read_text(encoding='utf-8'))
    assert (d['da'], d['a'], d['totale_classe']) == (1306, 1960, 1960)
    assert d['conti']['mancanti'] == 654 and d['conti']['casi'] == 654
    assert sum(c['mancanti'] for c in d['sottoclassi'].values()) == 654


def _scrivi_lotto(base, classe, lotto, lotti, n, esiti_per_indice):
    da, a = comune.intervallo(n, lotto, lotti)
    d = base / f'lotto-{classe}-{lotto}'
    d.mkdir(parents=True)
    conti = comune.conti_vuoti()
    with open(d / 'fatti.tsv', 'w') as f, open(d / 'esiti.jsonl', 'w') as fe:
        for i in range(da, a):
            e = esiti_per_indice.get(i, 'giusto')
            f.write(f'{i}\t{comune.DA_ESITO[e]}\n')
            conti[comune.CODICI[comune.DA_ESITO[e]]] += 1
            if e != 'giusto':
                fe.write(json.dumps(dict(indice=i, id=f'{classe}|x|{i}', esito=e, sottoclasse='x',
                                         motivi=[f'atteso 1 a {i}.5 s'], gruppo=comune.chiave_motivo(f'atteso 1 a {i}.5 s')))
                         + '\n')
    conti['casi'] = a - da
    comune.scrivi_json(str(d / 'conti.json'), dict(
        formato=1, dominio='dominio_prova', classe=classe, lotto=lotto, lotti=lotti, da=da, a=a, totale_classe=n,
        conti=conti, sottoclassi={'x': {k: conti[k] for k in comune.VOCI}}, completo=True, anomalie=[], commit='abc',
        sessioni=[dict(casi=a - da, secondi_casi=10.0, processi=4, casi_al_secondo=(a - da) / 10)]))
    return d


def test_raccogli_tutti_giusti_e_non(tmp_path):
    base = tmp_path / 'tutti'
    for i in range(3):
        _scrivi_lotto(base, 'A', i, 3, 100, {})
    m = [dict(classe='A', lotto=i, lotti=3) for i in range(3)]
    rc = raccogli.main(['--cartella', str(base), '--matrice-json', json.dumps(m), '--totali-json', '{"A": 100}'])
    assert rc == 0
    assert 'TUTTI I CASI GIUSTI' in (base / 'riepilogo.md').read_text(encoding='utf-8')
    base = tmp_path / 'non'
    _scrivi_lotto(base, 'A', 0, 3, 100, {5: 'sbagliato', 7: 'sbagliato', 9: 'da_decidere'})
    _scrivi_lotto(base, 'A', 2, 3, 100, {})                     # lotto 1 senza risultati
    somma_md = tmp_path / 'sommario.md'
    rc = raccogli.main(['--cartella', str(base), '--matrice-json', json.dumps(m), '--totali-json', '{"A": 100}',
                        '--riepilogo', str(somma_md)])
    assert rc == 1
    r = json.loads((base / 'riepilogo.json').read_text(encoding='utf-8'))
    assert r['classi']['A']['conti'] == dict(casi=100, giusti=64, sbagliati=2, da_decidere=1, errori=0, mancanti=33)
    gr = {(g['esito'], g['casi']) for g in r['gruppi']}
    assert gr == {('sbagliato', 2), ('da_decidere', 1)}         # 5 e 7: stesso gruppo «atteso # a # s»
    assert 'NON SUPERATO' in somma_md.read_text(encoding='utf-8')
    assert len((base / 'non_giusti.jsonl').read_text(encoding='utf-8').splitlines()) == 3


def test_raccogli_anomalie(tmp_path):
    base = tmp_path / 'r'
    d = _scrivi_lotto(base, 'A', 0, 2, 10, {})
    _scrivi_lotto(base, 'A', 1, 2, 10, {})
    with open(d / 'fatti.tsv', 'a') as f:                         # fatti.tsv diverso da conti.json
        f.write('3\ts\n')
    classi, _, anomalie = raccogli.somma(str(base))
    assert any('fatti.tsv' in x for x in anomalie)
    assert raccogli.main(['--cartella', str(base)]) == 1


def test_matrice():
    assert matrice.classi_da_testo('A:40, B:auto;C', {'C': 3}) == {'A': '40', 'B': 'auto', 'C': 3}
    r = dict(matrice.PREDEFINITI, dominio='dominio_prova', classi={'PROVA': 'auto', 'ERRORI': 2}, casi_per_lotto=500)
    m, p, tot = matrice.costruisci(r)
    assert tot == {'PROVA': 1960, 'ERRORI': 9}
    assert [x['lotto'] for x in m if x['classe'] == 'PROVA'] == [0, 1, 2, 3]
    assert len(m) == 6 and p['dominio'] == 'dominio_prova'
    for sbagliata in ({'classi': {'A b': 2}}, {'classi': {'PROVA': 0}}, {'classi': {'PROVA': 257}},
                      {'dominio': '../x'}, {'processi': -1}, {'classi': {'NO': 1}}):
        with pytest.raises(ValueError):
            matrice.costruisci(dict(r, **sbagliata))
    with pytest.raises(ValueError):
        matrice.costruisci(dict(r, classi={'PROVA': 'auto'}, casi_per_lotto=1))      # più di 256 lotti
    richiesta = json.loads((VC / 'richiesta.json').read_text(encoding='utf-8'))
    matrice.valida(dict(matrice.PREDEFINITI, **{k: v for k, v in richiesta.items() if k in matrice.PREDEFINITI}))


def test_workflow():
    """Parte solo a mano o col push di richiesta.json; permessi minimi; azioni con SHA (le stesse di validate.yml);
    20 lotti in parallelo; job sotto le 6 ore; stesso Home Assistant e stesso Python dei test."""
    testo = (WF / 'verifica_completa.yml').read_text(encoding='utf-8')
    wf, val = yaml.safe_load(testo), yaml.safe_load((WF / 'validate.yml').read_text(encoding='utf-8'))
    on = wf[True]
    assert set(on) == {'workflow_dispatch', 'push'}
    assert on['push'] == {'branches': ['**'], 'paths': ['strumenti/verifica_completa/richiesta.json']}
    assert wf['permissions'] == {'contents': 'read'}
    assert all('permissions' not in j for j in wf['jobs'].values())
    usi = re.findall(r'uses: (\S+)@(\S+)', testo)
    assert usi and all(re.fullmatch(r'[0-9a-f]{40}', sha) for _, sha in usi)
    sha_val = dict(re.findall(r'uses: (\S+)@(\S+)', (WF / 'validate.yml').read_text(encoding='utf-8')))
    for azione, sha in usi:
        if azione in sha_val:
            assert sha == sha_val[azione], azione
    lotto = wf['jobs']['lotto']
    assert lotto['strategy']['max-parallel'] == 20 and lotto['strategy']['fail-fast'] is False
    assert lotto['timeout-minutes'] < 360
    assert lotto['env']['HA_VERSION'] == val['jobs']['pytest']['env']['HA_VERSION']
    passi = {s.get('name', s.get('uses')): s for s in lotto['steps']}
    installa = passi['Installa Home Assistant e le dipendenze (come i test)']['run']
    come_i_test = [s for s in val['jobs']['pytest']['steps'] if s.get('name') == 'Installa le dipendenze dei test'][0]['run']
    # come i test, più le due librerie dell'integrazione «rest» che il simulatore carica (xmltodict e jsonpath)
    assert installa.startswith(come_i_test)
    assert [r.strip() for r in installa[len(come_i_test):].splitlines() if r.strip() and not r.strip().startswith('#')] == \
        ['pip install "xmltodict==1.1.1" "jsonpath-python==1.1.6"']
    for job in wf['jobs'].values():
        for s in job['steps']:
            if 'setup-python' in s.get('uses', ''):
                assert s['with']['python-version'] == '3.14'
            assert '${{ inputs.' not in s.get('run', ''), 'input nel codice: passarli con env'
    assert max(json.loads(json.dumps(matrice.PREDEFINITI))['scadenza_s'], 0) < (lotto['timeout-minutes'] - 15) * 60
    assert wf['jobs']['somma']['if'].startswith('always()')


def test_stampa_dei_risultati():
    """Il workflow che stampa i risultati di un run nel registro: parte solo a mano o col push di stampa_run.txt,
    legge solo (artifact e codice), azioni con SHA, input passati con env; la somma stampa lo stesso archivio."""
    testo = (WF / 'stampa_risultati.yml').read_text(encoding='utf-8')
    wf = yaml.safe_load(testo)
    on = wf[True]
    assert set(on) == {'workflow_dispatch', 'push'}
    assert on['push'] == {'branches': ['**'], 'paths': ['strumenti/verifica_completa/stampa_run.txt']}
    assert wf['permissions'] == {'actions': 'read', 'contents': 'read'}
    assert all('permissions' not in j for j in wf['jobs'].values())
    usi = re.findall(r'uses: ([\w/-]+)@(\S+)', testo)
    assert usi and all(re.fullmatch(r'[0-9a-f]{40}', sha) for _, sha in usi)
    for job in wf['jobs'].values():
        for s in job['steps']:
            assert '${{ inputs.' not in s.get('run', ''), 'input nel codice: passarli con env'
    assert re.fullmatch(r'\d+\s*', (VC / 'stampa_run.txt').read_text(encoding='utf-8'))
    somma = yaml.safe_load((WF / 'verifica_completa.yml').read_text(encoding='utf-8'))['jobs']['somma']['steps']
    for passi in (somma, wf['jobs']['stampa']['steps']):
        run = '\n'.join(s.get('run', '') for s in passi)
        assert '=== INIZIO ARCHIVIO RISULTATI ===' in run and '=== FINE ARCHIVIO RISULTATI ===' in run
        assert 'base64 -w 0 archivio.tgz' in run
    import leggi_registro  # noqa: PLC0415
    assert leggi_registro.INIZIO == '=== INIZIO ARCHIVIO RISULTATI ===' and leggi_registro.FINE == '=== FINE ARCHIVIO RISULTATI ==='
