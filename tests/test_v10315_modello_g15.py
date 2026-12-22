"""Giro 15 (g15-mf, 22-12-2026): modello della Classe F (Black-Out), QF8/QF1 «dopo», QF9 (rapporti g14-fs par. 3c e 6,
g14-fc par. 4b).

1. Interruzione NON rilevata nell'attesa della fine dell'Umidita' (QF8) o con il comando di fine in viaggio al taglio
   (prima QF1 «dopo», ora anche QF8: modello_f._finendo_al_taglio), VMC lenta: il codice ripete la fine (A27). Se una
   ripetizione arriva alla VMC dopo il ritorno (Home Assistant legge 1, poi la fine prima del rimando: 80.0, 86.3) il
   codice fa B (velocita' di fine allerta); se tutte le ripetizioni vanno perse (81.3, 87.0) fa A (rimando della
   Velocita' 3 letta prima). QF8 = C (modello_f._fine_confermata): B nel primo caso, A nel secondo; con A erano
   sbagliati i 76 del giro 14, con B lo sarebbero i 216 id rifatti sul codice 027095c.
2. QF9 e QF5 B solo per una fine mandata quando Home Assistant vede gia' la VMC OFF-Line (t_e > t_cf, come _qf5_tempi):
   F|S|CO2|s6|L3.7|D30|V1|39.2 (fine degli Inquinanti mandata a 50,0, VMC OFF-Line vista a 53,0, ripetizione arrivata
   dopo il ritorno) era «QF9 scelta A: il codice segue la lettura B».
I grezzi sono quelli veri del simulatore (codice a430692 per 80.0, 86.3, 29.0, 39.2; 027095c per 81.3 e 87.0), ridotti
alle voci che il modello legge. Sul modello della base 027095c i casi di rilievo sono «sbagliato».
"""
from __future__ import annotations

import json
import os
import sys

import pytest

QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(QUI, '..', 'strumenti', 'verifica_completa'))
import conta_domande as CD  # noqa: E402
import dominio as D  # noqa: E402
import modello as M  # noqa: E402
import modello_f as MF  # noqa: E402
import modello_scelte as S  # noqa: E402

# ripetizione della fine dell'Umidita' a 111,25 arrivata (ritorno a 110,0): lettura 1 a 112,3, poi 0 a 118,95
UMID_ATTESA_CONFERMATA = {"id": "F|S|UMID|s0|L3.7|D30|V1|80.0",
 "ip": [[93.0, "OFF-Line"], [119.05, "ON-Line"]],
 "log": [[38.0, "cmd", "0000003", "ha", 0], [41.7, "speed", 3, "cmd_ha", 0], [80.0, "power", "off", "power_off", 3],
         [86.0, "cmd", "0000000", "ha", 3], [91.05, "cmd", "0000000", "ha", 3], [96.1, "cmd", "0000000", "ha", 3],
         [101.15, "cmd", "0000000", "ha", 3], [106.2, "cmd", "0000000", "ha", 3], [110.0, "speed", 1, "power_on", 3],
         [111.25, "cmd", "0000000", "ha", 1], [114.95, "speed", 0, "cmd_ha", 1]],
 "raw": [[42.0, "00003"], [83.95, "unavailable"], [112.3, "00001"], [118.95, "00000"]],
 "seen": [[0.0, 0], [42.0, 3], [83.95, 3], [112.3, 1], [118.95, 0]],
 "snaps": {"final": [0, True]}}

# fine mandata a 86,0 e in viaggio al taglio (86,3): ripetizione a 116,3 nell'istante del ritorno, arrivata
UMID_VIAGGIO_CONFERMATA = {"id": "F|S|UMID|s0|L3.7|D30|V1|86.3",
 "ip": [[93.0, "OFF-Line"], [119.05, "ON-Line"]],
 "log": [[38.0, "cmd", "0000003", "ha", 0], [41.7, "speed", 3, "cmd_ha", 0], [86.0, "cmd", "0000000", "ha", 3],
         [86.3, "power", "off", "power_off", 3], [91.05, "cmd", "0000000", "ha", 3], [96.1, "cmd", "0000000", "ha", 3],
         [101.15, "cmd", "0000000", "ha", 3], [106.2, "cmd", "0000000", "ha", 3], [111.25, "cmd", "0000000", "ha", 3],
         [116.3, "speed", 1, "power_on", 3], [116.3, "cmd", "0000000", "ha", 1], [120.0, "speed", 0, "cmd_ha", 1]],
 "raw": [[42.0, "00003"], [87.0, "unavailable"], [117.35, "00001"], [123.95, "00000"]],
 "seen": [[0.0, 0], [42.0, 3], [87.0, 3], [117.35, 1], [123.95, 0]],
 "snaps": {"final": [0, True]}}

# ultima ripetizione a 111,25 persa (ritorno a 111,3): la ripartenza si vede, rimando della Velocita' 3 a 151,05
UMID_ATTESA_PERSA = {"id": "F|S|UMID|s0|L3.7|D30|V1|81.3",
 "ip": [[93.0, "OFF-Line"], [119.05, "ON-Line"]],
 "log": [[38.0, "cmd", "0000003", "ha", 0], [41.7, "speed", 3, "cmd_ha", 0], [81.3, "power", "off", "power_off", 3],
         [86.0, "cmd", "0000000", "ha", 3], [91.05, "cmd", "0000000", "ha", 3], [96.1, "cmd", "0000000", "ha", 3],
         [101.15, "cmd", "0000000", "ha", 3], [106.2, "cmd", "0000000", "ha", 3], [111.25, "cmd", "0000000", "ha", 3],
         [111.3, "speed", 1, "power_on", 3], [151.05, "cmd", "0000003", "ha", 1], [154.75, "speed", 3, "cmd_ha", 1]],
 "raw": [[42.0, "00003"], [83.95, "unavailable"], [113.95, "00001"], [155.05, "00003"]],
 "seen": [[0.0, 0], [42.0, 3], [83.95, 3], [113.95, 1], [155.05, 3]],
 "snaps": {"final": [3, True]}}

UMID_VIAGGIO_PERSA = {"id": "F|S|UMID|s0|L3.7|D30|V1|87.0",
 "ip": [[93.0, "OFF-Line"], [119.05, "ON-Line"]],
 "log": [[38.0, "cmd", "0000003", "ha", 0], [41.7, "speed", 3, "cmd_ha", 0], [86.0, "cmd", "0000000", "ha", 3],
         [87.0, "power", "off", "power_off", 3], [91.05, "cmd", "0000000", "ha", 3], [96.1, "cmd", "0000000", "ha", 3],
         [101.15, "cmd", "0000000", "ha", 3], [106.2, "cmd", "0000000", "ha", 3], [111.25, "cmd", "0000000", "ha", 3],
         [116.3, "cmd", "0000000", "ha", 3], [117.0, "speed", 1, "power_on", 3], [151.05, "cmd", "0000003", "ha", 1],
         [154.75, "speed", 3, "cmd_ha", 1]],
 "raw": [[42.0, "00003"], [87.0, "unavailable"], [118.95, "00001"], [155.05, "00003"]],
 "seen": [[0.0, 0], [42.0, 3], [87.0, 3], [118.95, 1], [155.05, 3]],
 "snaps": {"final": [3, True]}}

# Lim. Δ PdR, comando d'avvio (0) in viaggio al taglio, allerta in corso: il codice rimanda la Velocita' 2 letta prima
# (QF1 A, non cambia)
PDR_AVVIO_IN_VIAGGIO = {"id": "F|S|PDR|s2|L3.7|D10|V1|29.0",
 "ip": [[33.0, "OFF-Line"], [39.05, "ON-Line"]],
 "log": [[26.0, "cmd", "0000000", "ha", 2], [29.0, "power", "off", "power_off", 2], [30.05, "cmd", "0000000", "ha", 2],
         [34.1, "cmd", "0000000", "ha", 2], [38.15, "cmd", "0000000", "ha", 2], [39.0, "speed", 1, "power_on", 2],
         [42.2, "cmd", "0000000", "ha", 1], [45.9, "speed", 0, "cmd_ha", 1], [75.2, "cmd", "0000002", "ha", 0],
         [78.9, "speed", 2, "cmd_ha", 0], [94.95, "cmd", "0000002", "ha", 2], [98.65, "speed", 2, "cmd_ha", 2]],
 "raw": [[29.0, "unavailable"], [43.2, "00001"], [46.2, "00000"], [78.95, "00002"]],
 "seen": [[0.0, 2], [29.0, 2], [43.2, 1], [46.2, 0], [78.95, 2]],
 "snaps": {"final": [2, True]}}

# Inquinanti da Notturna: taglio a 39,2 (allerta in corso), fine mandata a 50,0 con la VMC ancora ON-Line per il ping
# (OFF-Line vista a 53,0), ripetuta e arrivata a 73,95 dopo il ritorno (69,2)
CO2_FINE_PRIMA_DELL_OFFLINE = {"id": "F|S|CO2|s6|L3.7|D30|V1|39.2",
 "ip": [[53.0, "OFF-Line"], [79.05, "ON-Line"]],
 "log": [[39.2, "power", "off", "power_off", 6], [50.0, "cmd", "0000006", "ha", 6], [54.05, "cmd", "0000006", "ha", 6],
         [58.1, "cmd", "0000006", "ha", 6], [62.15, "cmd", "0000006", "ha", 6], [66.2, "cmd", "0000006", "ha", 6],
         [69.2, "speed", 1, "power_on", 6], [70.25, "cmd", "0000006", "ha", 1], [73.95, "speed", 6, "cmd_ha", 1]],
 "raw": [[43.95, "unavailable"], [71.3, "00001"], [78.95, "00006"]],
 "seen": [[0.0, 6], [43.95, 6], [71.3, 1], [78.95, 6]],
 "snaps": {"final": [6, True]}}


@pytest.fixture
def scelta(monkeypatch):
    def cambia(domanda, lettera):
        monkeypatch.setitem(S.SCELTE, domanda, dict(S.SCELTE[domanda], scelta=lettera))
    return cambia


def _g(g):
    return json.loads(json.dumps(g))


def _v(g):
    return D.valuta(D.caso_da_id(g['id']), _g(g))


def _fatti(g):
    c = D.caso_da_id(g['id'])
    return MF.FattiBO(c, g, M.Fatti(_g(g), c['s0']))


def _per(g):
    return CD.conta_caso(D, D.caso_da_id(g['id']), _g(g))[1]


@pytest.mark.parametrize('g', [UMID_ATTESA_CONFERMATA, UMID_VIAGGIO_CONFERMATA, CO2_FINE_PRIMA_DELL_OFFLINE],
                         ids=lambda g: g['id'])
def test_rilievo_giusti_col_modello_del_giro_15(g):
    v = _v(g)
    assert v['esito'] == 'giusto', v['motivi']


@pytest.mark.parametrize('g, confermata', [(UMID_ATTESA_CONFERMATA, True), (UMID_VIAGGIO_CONFERMATA, True),
                                           (UMID_ATTESA_PERSA, False), (UMID_VIAGGIO_PERSA, False)],
                         ids=lambda x: x['id'] if isinstance(x, dict) else str(x))
def test_qf8_c_fine_ripetuta_arrivata_o_persa(g, confermata):
    """QF8 = C: con la fine ripetuta arrivata vale B (fine allerta), con le ripetizioni perse vale A (rimando della
    Velocita' 3); la ripartenza si vede in tutti e quattro (prima lettura 1, comando 0 in attesa)."""
    c = D.caso_da_id(g['id'])
    B = _fatti(g)
    assert B.ripartenza_letta and B.memoria and not B.rilevato
    assert MF._finendo_al_taglio(c, B)
    assert MF._fine_confermata(M.Fatti(_g(g), c['s0']), B, {0}) is confermata
    assert _v(g)['esito'] == 'giusto'
    attesi = {'A': 'sbagliato', 'B': 'giusto', 'C': 'giusto'} if confermata else \
        {'A': 'giusto', 'B': 'sbagliato', 'C': 'giusto'}
    assert _per(g)['QF8'] == ('proposta', attesi)


def test_rilievo_qf8_c_sul_modello_della_base_era_a(scelta):
    """Con la lettera di prima (A) i due casi con la fine arrivata erano sbagliati (giro 14: 62 + 14)."""
    scelta('QF8', 'A')
    for g in (UMID_ATTESA_CONFERMATA, UMID_VIAGGIO_CONFERMATA):
        v = _v(g)
        assert v['esito'] == 'sbagliato' and v['motivi'][0].startswith('QF8 scelta A'), g['id']


def test_regola_avvio_in_viaggio_resta_qf1_a():
    """Comando d'avvio in viaggio al taglio, allerta in corso: non e' QF8 (l'allerta non sta finendo), decide QF1 (A)."""
    c = D.caso_da_id(PDR_AVVIO_IN_VIAGGIO['id'])
    assert not MF._finendo_al_taglio(c, _fatti(PDR_AVVIO_IN_VIAGGIO))
    assert _v(PDR_AVVIO_IN_VIAGGIO)['esito'] == 'giusto'
    per = _per(PDR_AVVIO_IN_VIAGGIO)
    assert per['QF1'] == ('proposta', {'A': 'giusto', 'B': 'sbagliato'}) and 'QF8' not in per


def test_qf8_bordo_della_fine_in_viaggio():
    c = D.caso_da_id('F|S|UMID|s0|L3.7|D30|V1|89.7')      # 86,0 + 3,7: la VMC esegue la fine nell'istante del taglio
    assert MF._finendo_al_taglio(c, _fatti(dict(UMID_VIAGGIO_PERSA, id=c['id']))) is False
    c = D.caso_da_id('F|S|UMID|s0|L3.7|D30|V1|89.6')
    assert MF._finendo_al_taglio(c, _fatti(dict(UMID_VIAGGIO_PERSA, id=c['id']))) is True


def test_rilievo_qf9_fine_prima_dell_offline():
    g = CO2_FINE_PRIMA_DELL_OFFLINE
    B = _fatti(g)
    assert B.memoria and B.t_cf == 53.0
    assert MF._fine_dopo_offline(D.caso_da_id(g['id']), B) is False
    assert 'QF9' not in _per(g)


def test_scelte_qf():
    assert {d: S.SCELTE[d]['scelta'] for d in ('QF1', 'QF8', 'QF9', 'QF6', 'QF7', 'QF10')} == \
        {'QF1': 'A', 'QF8': 'C', 'QF9': 'A', 'QF6': 'B', 'QF7': 'C', 'QF10': 'B'}
    assert set(S.SCELTE['QF8']['opzioni']) == {'A', 'B', 'C'}
    for d in ('QF7', 'QF10'):
        assert 'come QC7 e QC8' not in S.SCELTE[d]['motivo'] and '(come QC8)' not in S.SCELTE[d]['motivo'], d
    m = S.SCELTE['QF9']['motivo']           # giro 15: conti veri (il giro 12 diceva «non decide nessun caso»)
    assert 'decide 1 ' in m and 'decide 60 ' in m and 'Giro 15' in m
