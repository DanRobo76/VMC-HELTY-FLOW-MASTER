"""10.3.15, giro 6: Classe E del controllo completo (Calendario).

Fascia del Calendario che inizia o finisce prima, durante, dopo un'allerta (anche a cavallo della mezzanotte: punto 9),
interruttore «VMC ON/OFF in Funzione del Calendario» ON/OFF, una scelta intorno ai comandi (dominio_e.py, modello_e.py).
Conto esatto della classe, id avanti e indietro, agganci in dominio.py ed esegui.py (orologio della classe), e le regole
del modello su casi costruiti a mano (registro della VMC finta e letture di Home Assistant come li da' il banco lean),
una riga per regola con la cella del Foglio Logiche (16-12-2026) o la decisione. Nessun Home Assistant, nessun
simulatore.
"""
from __future__ import annotations

import collections
import datetime as dt
import importlib.util
import sys
import zoneinfo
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
E = D.E
ME = sys.modules.get('modello_e') or _carica("modello_e")
T0 = (dt.datetime(2026, 1, 15, 23, 53, 1, tzinfo=zoneinfo.ZoneInfo('Europe/Rome')).timestamp()
      - E.inizio_orologio())     # t0 del banco: 23:53:01 (6 minuti e 1 s dopo l'avvio dell'orologio)


def grezzo(s0, L, azioni, fine=520.0, t0=T0):
    """Grezzo come quello del banco lean. azioni: ('ha', t, v) comando dell'automazione (eseguito dopo L), ('card', t,
    v) tasto della finestra Telecomando (eseguito dopo L), ('press', t, v) App/telecomando della VMC (subito). Letture
    di Home Assistant ogni secondo (a k + 0,05 s)."""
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
    return dict(log=log, raw=raw, seen=[[0.0, s0]], events=[], snaps={'final': [cur, True]}, t0=t0)


# Istanti: 2° Fascia di giovedi' 23:55-23:57 = t 119-239 s (entrata 127, uscita 242); posizione M: 23:58-23:59 = t 299-359
# s (entrata 307, uscita 362), allerta fino alle 00:00:30 (t 449). Comandi del registro: entrata/uscita a +0,26 s.
RIGHE = [
    # (regola, cella, id del caso, azioni, esito atteso)
    ('E_ENTRATA/E_USCITA', 'A25 «ENTRATA ... TIMING 3 SECONDI (... ULTERIORI 5 SECONDI)», «ALL\'USCITA ... SI ARRESTA»',
     'E|NESSUNA|ON|N|s0|f3|L0.5|-', [('ha', 127.26, 3), ('ha', 242.26, 0)], 'giusto'),
    ('E_USCITA', 'A25 «ALL\'USCITA DEL PERIODO PROGRAMMATO DEL CALENDARIO LA VMC SI ARRESTA»: senza uscita e\' sbagliato',
     'E|NESSUNA|ON|N|s0|f3|L0.5|-', [('ha', 127.26, 3)], 'sbagliato'),
    ('E_OFF', 'A27, A25 N.B.: con l\'interruttore su OFF la fascia non fa nulla',
     'E|NESSUNA|OFF|N|s2|f3|L0.5|-', [], 'giusto'),
    ('E_OFF', 'A27: con l\'interruttore su OFF un comando della fascia e\' sbagliato',
     'E|NESSUNA|OFF|N|s2|f3|L0.5|-', [('ha', 127.26, 3), ('ha', 242.26, 0)], 'sbagliato'),
    ('E_ATTESA_CD punto 9', 'C6 «A FINE ALLERTA DECIDE IL CALENDARIO (... VELOCITA\' 0 SE LA FASCIA E\' FINITA)», punto 9',
     'E|CONG|ON|M|s2|f3|L0.5|-', [('ha', 269.0, 0), ('ha', 452.0, 0)], 'giusto'),
    ('E_ATTESA_CD punto 9', 'punto 9: la ripresa della velocita\' di prima a fine allerta (10.3.14) e\' sbagliata',
     'E|CONG|ON|M|s2|f3|L0.5|-', [('ha', 269.0, 0), ('ha', 449.0, 2)], 'sbagliato'),
    ('E_ATTESA_CD', 'D6: fascia iniziata durante il Δ Temp.: a fine allerta la velocita\' della fascia',
     'E|DELTA|ON|I|s2|f3|L0.5|-', [('ha', 109.0, 1), ('ha', 133.0, 3), ('ha', 242.26, 0)], 'giusto'),
    ('E_ATTESA_CD', 'A25 N.B. «L\'ENTRATA ... ASPETTANO LA FINE DI UN\'ALLERTA ... Δ TEMP.»: entrata durante l\'allerta',
     'E|DELTA|ON|I|s2|f3|L0.5|-', [('ha', 109.0, 1), ('ha', 127.26, 3), ('ha', 242.26, 0)], 'sbagliato'),
    ('E_USCITA_INQ', 'A25 N.B. «CON INQUINANTI PRESENTI, LA LOGICA INQUINANTI RIPARTE DALLA VMC FERMA»',
     'E|CO2|ON|F|s2|f3|L0.5|-', [('ha', 127.26, 3), ('ha', 242.26, 0), ('ha', 254.31, 1), ('ha', 287.0, 0)], 'giusto'),
    ('E_USCITA_INQ', 'A25 N.B.: senza la Velocita\' 1 degli Inquinanti dopo l\'uscita e\' sbagliato',
     'E|CO2|ON|F|s2|f3|L0.5|-', [('ha', 127.26, 3), ('ha', 242.26, 0)], 'sbagliato'),
    ('E_USCITA_INQ', 'A25 N.B. «CON INQUINANTI PRESENTI»: Inquinanti rientrati prima dello scadere della ripartenza (8 s)',
     'E|CO2|ON|SF|s0|f1|L0.5|229.4', [('ha', 127.26, 1), ('ha', 237.4, 1), ('ha', 242.26, 0)], 'giusto'),
    ('E_USCITA_UMID', 'A25 N.B. «... L\'ALLERTA UMIDITA\' RIPARTE ALLA [Set Velocità Umidità di Avvio] - TIMING 28»',
     'E|UMID|ON|T|s0|f3|L0.5|-', [('ha', 89.0, 2), ('ha', 127.26, 3), ('ha', 242.26, 0), ('ha', 274.31, 2),
                                  ('ha', 307.0, 0)], 'giusto'),
    ('E_UMID_NO', 'A21 N.B. «SE SI ENTRA PRIMA NEL CALENDARIO ... L\'ALLERTA UMIDITA\' NON SCATTA»',
     'E|UMID|ON|D|s0|f3|L0.5|-', [('ha', 127.26, 3), ('ha', 149.0, 2), ('ha', 242.26, 0)], 'sbagliato'),
    ('E_UMID_NO', 'A21 N.B. «... E POI SALE L\'UMIDITA\', L\'ALLERTA UMIDITA\' NON SCATTA»: salita dentro la fascia, avvio '
     'dopo l\'uscita, rientro prima dei 28 s della ripartenza', 'E|UMID|ON|SF|s0|f3|L0.5|244.0',
     [('ha', 127.26, 3), ('ha', 242.26, 0)], 'giusto'),
    ('A27 N.B. PdR', 'A27 N.B. «UN\'ALLERTA CONTA PER LE ALTRE LOGICHE DAL SUO AVVIO»: all\'entrata la velocita\' della fascia, '
     'poi la Velocita\' 0 del PdR', 'E|PDR|ON|SI|s2|f3|L0.5|127.7',
     [('ha', 127.26, 3), ('ha', 127.7, 0), ('ha', 175.7, 3), ('ha', 242.26, 0)], 'giusto'),
    ('A27 N.B. PdR', 'difetto della base: la Velocita\' 0 del PdR mandata dall\'entrata prima del suo avvio (TIMING 16 s)',
     'E|PDR|ON|SI|s2|f3|L0.5|127.7', [('ha', 127.26, 0), ('ha', 175.7, 3), ('ha', 242.26, 0)], 'sbagliato'),
    ('QE2 A', 'Inquinanti da 0 finiti dentro la fascia: la VMC resta alla velocita\' della fascia (lettura principale)',
     'E|CO2|ON|I|s0|f3|L0.5|-', [('ha', 109.0, 1), ('ha', 127.26, 3), ('ha', 242.26, 0)], 'giusto'),
    # giro 7: le domande hanno la scelta di modello_scelte.SCELTE (QE2 = A, QE3 = A, QE4 = C, QE7 = A): la lettura non
    # scelta e' «sbagliato» con il motivo della scelta
    ('QE2 B', 'A28 «RITORNO AUTOMATICO DELLA VELOCITA\' 0»: lettura B, non scelta',
     'E|CO2|ON|I|s0|f3|L0.5|-', [('ha', 109.0, 1), ('ha', 127.26, 3), ('ha', 141.0, 0), ('ha', 242.26, 0)], 'sbagliato'),
    ('QE3 A', 'F6: fascia iniziata durante il PdR, la VMC resta a 0 e a fine PdR la velocita\' della fascia',
     'E|PDR|ON|I|s2|f3|L0.5|-', [('ha', 109.0, 0), ('ha', 127.26, 0), ('ha', 157.0, 3), ('ha', 242.26, 0)], 'giusto'),
    ('QE3 C', 'A25: la velocita\' della fascia subito: lettura C, non scelta',
     'E|PDR|ON|I|s2|f3|L0.5|-', [('ha', 109.0, 0), ('ha', 127.26, 3), ('ha', 242.26, 0)], 'sbagliato'),
    ('QE4 A', 'fascia finita durante il PdR: a fine PdR resta la Velocita\' 0 (A25 uscita)',
     'E|PDR|ON|F|s2|f3|L0.5|-', [('ha', 127.26, 3), ('ha', 229.0, 0), ('ha', 242.26, 0)], 'giusto'),
    ('QE4 B', 'F6 «A FINE ALLERTA RIPRISTINO DELLA VELOCITA\'» senza scelta: lettura B, non scelta (C = A senza scelta)',
     'E|PDR|ON|F|s2|f3|L0.5|-', [('ha', 127.26, 3), ('ha', 229.0, 0), ('ha', 242.26, 0), ('ha', 295.0, 3)],
     'sbagliato'),
    ('QE7 A', 'A25 N.B.: Congelamento partito nell\'attesa dello script della fascia, l\'entrata aspetta la fine',
     'E|CONG|ON|SI|s2|f3|L0.5|126.0', [('ha', 126.0, 0), ('ha', 142.0, 3), ('ha', 242.26, 0)], 'giusto'),
    ('QE7 B', 'A27: il comando della fascia gia\' partito arriva, poi il Congelamento impone lo 0: lettura B, non scelta',
     'E|CONG|ON|SI|s2|f3|L0.5|126.0', [('ha', 127.26, 3), ('ha', 131.31, 0), ('ha', 142.0, 3), ('ha', 242.26, 0)],
     'sbagliato'),
    ('E_CICLO', 'A27 N.B.: l\'entrata dopo la fine di un\'allerta aspetta il giro di conferma (fino a circa 5 s)',
     'E|CONG|ON|SI|s0|f3|L0.5|102.7', [('ha', 102.7, 0), ('ha', 118.7, 0), ('ha', 127.75, 3), ('ha', 242.26, 0)],
     'giusto'),
    ('E_SCELTA', 'B6: scelta dopo l\'uscita, la VMC resta alla velocita\' scelta',
     'E|NESSUNA|ON|N|s2|f3|L0.5|card_u|4|243.0', [('ha', 127.26, 3), ('ha', 242.26, 0), ('card', 243.0, 4)], 'giusto'),
    ('E_SCELTA', 'A25: scelta prima dell\'uscita, l\'uscita ferma la VMC',
     'E|NESSUNA|ON|N|s2|f3|L0.5|press|4|126.5', [('press', 126.5, 4), ('ha', 127.26, 3), ('ha', 242.26, 0)], 'giusto'),
    ('E_SCELTA', 'A25: velocita\' scelta prima dell\'uscita che resta dopo l\'uscita e\' sbagliata',
     'E|NESSUNA|ON|N|s2|f3|L0.5|press|4|126.5', [('press', 126.5, 4)], 'sbagliato'),
]


@pytest.mark.parametrize(("regola", "cella", "id_caso", "azioni", "atteso"), RIGHE,
                         ids=[f"{r[0]}-{i}" for i, r in enumerate(RIGHE)])
def test_regola(regola, cella, id_caso, azioni, atteso):
    c = D.caso_da_id(id_caso)
    v = D.valuta(c, grezzo(c['s0'], c['L'], azioni))
    assert v['esito'] == atteso, (regola, cella, v)
    if atteso == 'da_decidere':
        assert any(regola.split()[0] in m for m in v['motivi'])
    if atteso == 'sbagliato' and regola.startswith('QE'):
        assert v['motivi'][0].startswith(regola.split()[0] + ' scelta')     # motivo della scelta (giro 7)


def test_orologio():
    """L'orologio della classe: t0 alle 23:53:01 di giovedi' 15-01-2026 (mezzanotte a t = 419 s); un t0 diverso e'
    un errore della prova (motivo OROLOGIO)."""
    c = D.caso_da_id('E|NESSUNA|ON|N|s0|f3|L0.5|-')
    az = [('ha', 127.26, 3), ('ha', 242.26, 0)]
    assert D.valuta(c, grezzo(0, 0.5, az))['esito'] == 'giusto'
    v = D.valuta(c, grezzo(0, 0.5, az, t0=T0 - 60))
    assert v['esito'] == 'sbagliato' and v['motivi'][0].startswith('OROLOGIO')
    assert D.orologio('E') == E.inizio_orologio() and D.orologio('A') is None
    mezzanotte = dt.datetime.fromtimestamp(E.inizio_orologio() + T0 + E.MEZZANOTTE, zoneinfo.ZoneInfo('Europe/Rome'))
    assert (mezzanotte.day, mezzanotte.hour, mezzanotte.minute, mezzanotte.second) == (16, 0, 0, 0)


def test_conto_esatto_e_sottoclassi():
    assert D.conta('E') == E.conta() == 276_768
    assert 'E' in D.CLASSI and '276.768' in D.CLASSI['E']
    n = 0
    sotto = collections.Counter()
    for c in D.elenca('E'):
        n += 1
        sotto[D.sottoclasse(c).split('/')[2] if c['pos'] not in E.SWEEP else c['pos']] += 1
    assert n == 276_768
    assert sotto['OFF'] == 208 and sotto['SI'] + sotto['SF'] == 36_560
    assert sotto['ON'] == 240_000


def test_id_avanti_e_indietro():
    n = D.conta('E')
    for i in (0, 1, 1177, 1178, 1179, 49_334, 125_598, 214_953, n - 2, n - 1):
        c = next(D.elenca('E', i, i + 1))
        assert c['n'] == i
        assert D.indice(c['id']) == i
        assert D.caso_da_id(c['id']) == c
    ids = [c['id'] for c in D.elenca('E', 0, 30_000)]
    assert len(set(ids)) == len(ids)
    with pytest.raises(KeyError):
        D.caso_da_id('E|DELTA|ON|I|s0|f1|L3.7|press|4|112.0')       # fuori dalle finestre
    with pytest.raises(KeyError):
        D.caso_da_id('E|DELTA|OFF|I|s0|f1|L3.7|press|4|109.0')      # con OFF solo i casi senza scelta


def test_scenario():
    c = D.caso_da_id('E|CONG|ON|M|s2|f3|L3.7|card_u|0|449.5')
    s = D.scenario(c)
    assert s['id'] == c['id'] and s['align_minute'] is True
    assert ['datetime_min', 'input_datetime.vmc_master_accensione_giovedi_2', 5] in s['setup_t0']
    assert ['switch', E.CAL_SW, True] in s['setup_t0']
    assert [269.0, ['env', {'te': -19.0}]] in s['timeline'] and [449.5, ['card_u', 0]] in s['timeline']
    assert ['press', 2] in s['setup'] and ['latency', 3.7] in s['setup']
    assert D.sottoclasse(c) == 'E/CONG/ON/M/AF'
    off = D.scenario(D.caso_da_id('E|CONG|OFF|M|s2|f3|L3.7|-'))
    assert not any(a[0] == 'switch' for a in off['setup_t0'])


def test_esegui_usa_l_orologio_della_classe():
    testo = (_CARTELLA / 'esegui.py').read_text(encoding='utf-8')
    assert "getattr(dom, 'orologio', None)" in testo and 'vclock.START_EPOCH[0] = inizio' in testo


def test_classi_a_b_p_invariate():
    assert D.conta('A') == 1_303_540
    assert D.conta('B') == 529_956
    assert D.conta('P') == 5_306
    c = next(D.elenca('A', 654_321, 654_322))
    assert D.caso_da_id(c['id']) == c and D.sottoclasse(c).startswith('A/')
