"""Giro 10 (g10-mod, 22-12-2026): limiti del modello segnalati nel giro 9 e domande nuove QF6, QC8, QD8.

Classe F (rapporti g9-f par. 4-5 e g9-mod par. 6):
- comando dell'automazione eseguito dalla VMC subito prima del taglio ma non ancora letto (per Home Assistant non e'
  eseguito): A27 «RIPETUTO OGNI 4-5 SECONDI FINCHE' LA VMC NON LO ESEGUE», la ripetizione che trova la VMC accesa arriva
  dopo il ritorno (modello_f._sposta, R_A27_RIP); se arriva prima che Home Assistant legga la Velocita' 1 la ripartenza
  non si vede e non c'e' nulla da rimandare; se arriva dopo, domanda nuova QF6 (A = si rimanda l'ultima velocita' letta,
  B = vale il comando ripetuto; proposta B, quello che fa il codice);
- _ripristino: se il ripristino (o il rimando) e' l'ultimo comando, la velocita' finale e' la sua.
Classe C (rapporto g9-c1 par. 4.1): QC8, scelta dall'App con in viaggio una copia di un comando dell'automazione (VMC
gia' alla sua velocita') che arriva dopo: con la latenza misurata da una lettura che puo' essere una scelta dall'App Home
Assistant non distingue l'arrivo della copia da una scelta nuova (proposta C: valgono tutte e due).
Classe D (rapporto g9-d par. 5.1): QD8, Free rimandata dopo l'arrivo del comando Velocita' 0 dell'avviso: i 24 s di A29
contano dalla scelta (A) o dalla lettura della Free rimandata (B, proposta: il codice; lo 0 arriva dopo la fine dello
scenario). I grezzi sono quelli veri del simulatore (codice f89cd5b/e5f13d9), ridotti alle voci che il modello legge.
"""
from __future__ import annotations

import os
import sys

import pytest

QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(QUI, '..', 'strumenti', 'verifica_completa'))
import dominio as D  # noqa: E402
import modello as M  # noqa: E402
import modello_c as MC  # noqa: E402
import modello_d as MD  # noqa: E402
import modello_f as MF  # noqa: E402
import modello_scelte as S  # noqa: E402


@pytest.fixture
def scelta(monkeypatch):
    """Cambia la lettera di una domanda solo per la prova."""
    def cambia(domanda, lettera):
        monkeypatch.setitem(S.SCELTE, domanda, dict(S.SCELTE[domanda], scelta=lettera))
    return cambia


def _v(g):
    return D.valuta(D.caso_da_id(g['id']), g)


# Fine del Congelamento (s2) mandata a 26,0, eseguita a 26,5, taglio a 26,7 (lettura a 27,0 fallita), interruzione non
# rilevata, VMC ripartita a 1 a 36,7: il codice ripete il comando (38,15, VMC a 2 a 38,65) e la prima lettura e' 2.
NON_LETTO_V2 = {'id': 'F|S|CONG|s2|L0.5|D10|V1|26.7',
 'ip': [[33.0, 'OFF-Line'], [39.05, 'ON-Line']],
 'log': [[10.0, 'cmd', '0000000', 'ha', 2], [10.5, 'speed', 0, 'cmd_ha', 2], [26.0, 'cmd', '0000002', 'ha', 0],
         [26.5, 'speed', 2, 'cmd_ha', 0], [26.7, 'power', 'off', 'power_off', 2], [30.05, 'cmd', '0000002', 'ha', 2],
         [34.1, 'cmd', '0000002', 'ha', 2], [36.7, 'speed', 1, 'power_on', 2], [38.15, 'cmd', '0000002', 'ha', 1],
         [38.65, 'speed', 2, 'cmd_ha', 1]],
 'raw': [[11.0, '00000'], [27.0, 'unavailable'], [38.95, '00002']],
 'seen': [[0.0, 2], [11.0, 0], [27.0, 0], [38.95, 2]],
 'snaps': {'final': [2, True]}}

# Fine degli Inquinanti partiti da 2 (comando senza cambio di velocita') a 50,0, eseguita a 50,5, taglio a 50,7.
NON_LETTO_SENZA_CAMBIO = {'id': 'F|S|CO2|s2|L0.5|D30|V1|50.7',
 'ip': [[63.0, 'OFF-Line'], [89.05, 'ON-Line']],
 'log': [[50.0, 'cmd', '0000002', 'ha', 2], [50.5, 'speed', 2, 'cmd_ha', 2], [50.7, 'power', 'off', 'power_off', 2],
         [54.05, 'cmd', '0000002', 'ha', 2], [58.1, 'cmd', '0000002', 'ha', 2], [62.15, 'cmd', '0000002', 'ha', 2],
         [66.2, 'cmd', '0000002', 'ha', 2], [70.25, 'cmd', '0000002', 'ha', 2], [74.3, 'cmd', '0000002', 'ha', 2],
         [78.35, 'cmd', '0000002', 'ha', 2], [80.7, 'speed', 1, 'power_on', 2], [82.4, 'cmd', '0000002', 'ha', 1],
         [82.9, 'speed', 2, 'cmd_ha', 1]],
 'raw': [[51.0, 'unavailable'], [83.45, '00002']],
 'seen': [[0.0, 2], [51.0, 2], [83.45, 2]],
 'snaps': {'final': [2, True]}}

# VMC lenta: fine del Congelamento a 26,0 eseguita a 29,7, taglio a 29,9; al ritorno Home Assistant legge 1 (63,5) e poi
# il comando ripetuto (6 a 68,95): il codice non rimanda la Velocita' 0 del Congelamento (QF6 B).
NON_LETTO_DOPO_V1 = {'id': 'F|S|CONG|s2|L3.7|D30|V1|29.9',
 'ip': [[43.0, 'OFF-Line'], [69.05, 'ON-Line']],
 'log': [[10.0, 'cmd', '0000000', 'ha', 2], [13.7, 'speed', 0, 'cmd_ha', 2], [26.0, 'cmd', '0000002', 'ha', 0],
         [29.7, 'speed', 2, 'cmd_ha', 0], [29.9, 'power', 'off', 'power_off', 2], [30.05, 'cmd', '0000002', 'ha', 2],
         [34.1, 'cmd', '0000002', 'ha', 2], [38.15, 'cmd', '0000002', 'ha', 2], [42.2, 'cmd', '0000002', 'ha', 2],
         [46.25, 'cmd', '0000002', 'ha', 2], [50.3, 'cmd', '0000002', 'ha', 2], [54.35, 'cmd', '0000002', 'ha', 2],
         [58.4, 'cmd', '0000002', 'ha', 2], [59.9, 'speed', 1, 'power_on', 2], [62.45, 'cmd', '0000002', 'ha', 1],
         [66.15, 'speed', 2, 'cmd_ha', 1]],
 'raw': [[13.95, '00000'], [30.0, 'unavailable'], [63.5, '00001'], [68.95, '00002']],
 'seen': [[0.0, 2], [13.95, 0], [30.0, 0], [63.5, 1], [68.95, 2]],
 'snaps': {'final': [2, True]}}

# Black-Out rilevato senza allerta, Velocita' 1 dall'App a 161,6 (non distinta dalla ripartenza) e ripristino a 2: la
# velocita' finale e' quella del ripristino (prima: «FIN» con la velocita' finale del modello senza Black-Out).
RIPRISTINO_FINALE = {'id': 'F|C|NESSUNA|s2|L0.5|D60|V1|press|1|161.6',
 'ip': [[73.0, 'OFF-Line'], [129.05, 'ON-Line']],
 'log': [[60.0, 'power', 'off', 'power_off', 2], [120.0, 'speed', 1, 'power_on', 2],
         [161.05, 'cmd', '0000002', 'ha', 1], [161.55, 'speed', 2, 'cmd_ha', 1], [161.6, 'speed', 1, 'user', 2],
         [165.1, 'cmd', '0000002', 'ha', 1], [165.6, 'speed', 2, 'cmd_ha', 1]],
 'raw': [[63.95, 'unavailable'], [123.95, '00001'], [166.1, '00002']],
 'seen': [[0.0, 2], [63.95, 2], [123.95, 1], [166.1, 2]],
 'snaps': {'final': [2, True]}}

# Δ Temp. con la VMC lenta: App 1 a 14,5 (tenuta), copia del comando 1 a 19,0 (VMC gia' a 1), App 3 a 19,1 letta a 20,0,
# la copia arriva a 22,7 e la lettura 1 a 23,0 diventa una scelta per il codice: a fine allerta 0 invece di 3.
QC8_CASO = {'id': 'C|DELTA|s0|a2|L3.7|press|1|14.5|press|3|19.1',
 'ip': [],
 'log': [[14.0, 'cmd', '0000001', 'ha', 0], [14.5, 'speed', 1, 'user', 0], [17.7, 'speed', 1, 'cmd_ha', 1],
         [19.0, 'cmd', '0000001', 'ha', 1], [19.1, 'speed', 3, 'user', 1], [22.7, 'speed', 1, 'cmd_ha', 3],
         [27.0, 'cmd', '0000001', 'ha', 1], [30.7, 'speed', 1, 'cmd_ha', 1], [38.0, 'cmd', '0000000', 'ha', 1],
         [41.7, 'speed', 0, 'cmd_ha', 1]],
 'raw': [[15.0, '00001'], [20.0, '00003'], [23.0, '00001'], [42.0, '00000']],
 'seen': [[0.0, 0], [15.0, 1], [20.0, 3], [23.0, 1], [42.0, 0]],
 'snaps': {'final': [0, True]}}

# Free della finestra Telecomando a 53,9, Velocita' 0 dell'avviso a 54,0, VMC lenta: la Free arriva prima dello 0, viene
# rimandata a 62,9 (letta a 66,9) e l'avviso manda lo 0 a 90,9 (VMC a 0 a 94,6, dopo la fine dello scenario a 94,0).
QD8_CASO = {'id': 'D|HP|FS|CONG|a2|L3.7|card_u|7|53.9',
 'ip': [],
 'log': [[10.0, 'cmd', '0000000', 'ha', 7], [13.7, 'speed', 0, 'cmd_ha', 7], [26.0, 'cmd', '0000007', 'ha', 0],
         [29.7, 'speed', 7, 'cmd_ha', 0], [53.9, 'cmd', '0000007', 'user', 7], [54.0, 'cmd', '0000000', 'ha', 7],
         [57.6, 'speed', 7, 'cmd_user', 7], [57.7, 'speed', 0, 'cmd_ha', 7], [62.9, 'cmd', '0000007', 'ha', 0],
         [66.6, 'speed', 7, 'cmd_ha', 0], [90.9, 'cmd', '0000000', 'ha', 7]],
 'raw': [[13.95, '00000'], [30.0, '00007'], [58.0, '00000'], [66.9, '00007']],
 'seen': [[0.0, 7], [13.95, 0], [30.0, 7], [58.0, 0], [66.9, 7]],
 'snaps': {'final': [7, True]}}


def test_domande_nuove_nelle_scelte():
    assert S.SCELTE['QF6']['scelta'] == 'B' and 'QF6' in MF.DOMANDE
    assert S.SCELTE['QC8']['scelta'] == 'A' and 'QC8' in MC.DOMANDE   # giro 12: C -> A and 'RC_latenza' in MC.REGOLE_C
    assert S.SCELTE['QD8']['scelta'] == 'B' and 'QD8' in MD.DOMANDE
    for q in ('QF6', 'QC8', 'QD8'):
        s = S.SCELTE[q]
        assert s['scelta'] in s['opzioni'] and s['frase'] and s['motivo']


@pytest.mark.parametrize('g', [NON_LETTO_V2, NON_LETTO_SENZA_CAMBIO], ids=['v2', 'senza_cambio'])
def test_comando_non_letto_ripetuto_al_ritorno(g):
    """A27: il comando eseguito e non letto prima del taglio e' ripetuto; Home Assistant non vede la ripartenza."""
    assert _v(g)['esito'] == 'giusto'
    c = D.caso_da_id(g['id'])
    F = M.Fatti(g, c['s0'])
    B = MF.FattiBO(c, g, F)
    assert not B.rilevato and B.v_pon == 1 and B.v_leg != 1
    nomi = [a.nome for a in MF.prevedi(c, F, B)]
    assert any('_non_letto' in n for n in nomi)


def test_qf6_comando_ripetuto_dopo_la_velocita_1(scelta):
    g = NON_LETTO_DOPO_V1
    assert _v(g)['esito'] == 'giusto'
    scelta('QF6', 'A')
    v = _v(g)
    assert v['esito'] == 'sbagliato' and v['motivi'][0].startswith('QF6 scelta A')


def test_ripristino_aggiorna_la_velocita_finale():
    assert _v(RIPRISTINO_FINALE)['esito'] == 'giusto'
    b = M.Alt('prova')
    b.add(10.0, 10.1, 3, 'x')
    b.finale = 3
    B = type('B', (), {'t_R': 50.0})()
    MF._ripristino(b, B, 0.5, 2, 'R_A23_NR')
    assert b.finale == 2 and b.finale_senza_rip == 3
    b.add(60.0, 60.1, 4, 'fine dopo il ripristino')
    c = M.Alt('prova2')
    c.add(60.0, 60.1, 4, 'fine dopo il ripristino')
    c.finale = 4
    MF._ripristino(c, B, 0.5, 2, 'R_A23_NR')
    assert c.finale == 4          # un comando dopo il ripristino decide la velocita' finale


def test_qc8(scelta):
    g = QC8_CASO
    c = D.caso_da_id(g['id'])
    F = M.Fatti(g, c['s0'])
    assert MC.qc8(F, c['t_c2'], c['c2'], c['L']) and not MC.qc8(F, c['t_c'], c['c'], c['L'])
    # senza la scelta dall'App 1 letta prima dell'arrivo del comando (tempo di risposta misurato giusto) non e' QC8: la
    # scelta va rimandata (A27 N.B.)
    g2 = dict(g, log=[e for e in g['log'] if e[0] != 14.5], raw=[[18.0, '00001']] + g['raw'][1:])
    assert not MC.qc8(M.Fatti(g2, c['s0']), c['t_c2'], c['c2'], c['L'])
    # giro 12 (g12-mod): QC8 = A; il grezzo e' del codice del giro 9, che faceva B (la scelta persa)
    v = _v(g)
    assert v['esito'] == 'sbagliato' and any('QC8' in m for m in v['motivi'])
    scelta('QC8', 'B')
    assert _v(g)['esito'] == 'giusto'
    scelta('QC8', 'C')
    assert _v(g)['esito'] == 'giusto'


def test_qd8(scelta):
    g = QD8_CASO
    assert _v(g)['esito'] == 'giusto'
    scelta('QD8', 'A')
    v = _v(g)
    assert v['esito'] == 'sbagliato' and v['motivi'][0].startswith('QD8 scelta A')
