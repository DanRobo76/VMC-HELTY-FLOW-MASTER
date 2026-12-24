"""Giro 18 (g18-f, 22-12-2026): modello della Classe F (Black-Out), Velocita' 1 scelta dall'App o dal telecomando della
VMC mentre la velocita' non si leggeva (60 F|C|CONG/PDR/NESSUNA|...|D10|V1|press|1|70.5 e 72.0).

Foglio A23 ultimo capoverso: «SE LA VMC RIPARTE DA SOLA A VELOCITA' 1 DOPO UN'INTERRUZIONE NON RILEVATA (... VELOCITA' DI
NUOVO LEGGIBILE A VELOCITA' 1 SENZA UN COMANDO MANDATO) VALE COME UN BLACK-OUT: SI RIMANDA L'ULTIMA VELOCITA' LETTA PRIMA
DELL'INTERRUZIONE [...]; UNA VELOCITA' 1 SCELTA DALL'APP O DAL TELECOMANDO DELLA VMC MENTRE LA VELOCITA' NON SI LEGGEVA NON
SI DISTINGUE DALLA RIPARTENZA».

Situazione: VMC ferma al taglio (Congelamento, Lim. Δ PdR, nessuna allerta con la Velocita' 0), interruzione di 10 s non
rilevata (60,0-70,0 s), al ritorno la VMC resta ferma (non era in moto) e a 70,5 o 72,0 s si sceglie la Velocita' 1 dal
telecomando della VMC; la prima lettura dopo il ritorno (73,95 s) e' la Velocita' 1, senza un comando mandato: per Home
Assistant e' la ripartenza e il codice rimanda a 111,05 s la Velocita' 0 letta prima dell'interruzione.

Il modello aveva l'alternativa giusta (prevedi, copia B1 dei fatti con v_pon = 1: «la Velocita' 1 scelta vale come la
ripartenza»), ma dal giro 14 (d4a2378, g14-fs) _con_ripristino guarda anche FattiBO.ripartenza_letta, calcolata una
volta sola con la velocita' vera della VMC al ritorno (0): la copia restava «ripartenza non letta», ramo «non vede la
ripartenza e non c'e' nulla da rimandare», e il modello voleva la VMC alla Velocita' 1 fino a fine allerta (IST dal
rimando in poi) o, con s1, solo le alternative con le etichette QF2/QF3. Sul modello di a430692 (giro 13) i 60 erano
giusti; sul modello della base dc0c389 sono 60 sbagliati, con la correzione 60 giusti. I grezzi sono quelli veri del
simulatore (codice dc0c389), ridotti alle voci che il modello legge.
"""
from __future__ import annotations

import copy
import os
import sys

import pytest

QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(QUI, '..', 'strumenti', 'verifica_completa'))
import dominio as D  # noqa: E402
import modello as M  # noqa: E402
import modello_f as MF  # noqa: E402

CONG_S0_70_5 = {"id": "F|C|CONG|s0|L0.5|D10|V1|press|1|70.5",
 "ip": [[73.0, "OFF-Line"], [79.05, "ON-Line"]],
 "log": [[10.0, "cmd", "0000000", "ha", 0], [10.5, "speed", 0, "cmd_ha", 0], [60.0, "power", "off", "power_off", 0], [70.0, "speed", 0, "power_on", 0], [70.5, "speed", 1, "user", 0], [111.05, "cmd", "0000000", "ha", 1], [111.55, "speed", 0, "cmd_ha", 1], [112.1, "cmd", "0000000", "ha", 0], [112.6, "speed", 0, "cmd_ha", 0], [190.0, "cmd", "0000000", "ha", 0], [190.5, "speed", 0, "cmd_ha", 0]],
 "raw": [[63.95, "unavailable"], [73.95, "00001"], [112.05, "00000"]],
 "seen": [[0.0, 0], [63.95, 0], [73.95, 1], [112.05, 0]],
 "snaps": {"final": [0, True]}}

CONG_S1_72_0 = {"id": "F|C|CONG|s1|L3.7|D10|V1|press|1|72.0",
 "ip": [[73.0, "OFF-Line"], [79.05, "ON-Line"]],
 "log": [[10.0, "cmd", "0000000", "ha", 1], [13.7, "speed", 0, "cmd_ha", 1], [60.0, "power", "off", "power_off", 0], [70.0, "speed", 0, "power_on", 0], [72.0, "speed", 1, "user", 0], [111.05, "cmd", "0000000", "ha", 1], [114.75, "speed", 0, "cmd_ha", 1], [190.0, "cmd", "0000001", "ha", 0], [193.7, "speed", 1, "cmd_ha", 0]],
 "raw": [[13.95, "00000"], [63.95, "unavailable"], [73.95, "00001"], [115.05, "00000"], [193.95, "00001"]],
 "seen": [[0.0, 1], [13.95, 0], [63.95, 0], [73.95, 1], [115.05, 0], [193.95, 1]],
 "snaps": {"final": [1, True]}}

PDR_S3_72_0 = {"id": "F|C|PDR|s3|L0.5|D10|V1|press|1|72.0",
 "ip": [[73.0, "OFF-Line"], [79.05, "ON-Line"]],
 "log": [[26.0, "cmd", "0000000", "ha", 3], [26.5, "speed", 0, "cmd_ha", 3], [60.0, "power", "off", "power_off", 0], [70.0, "speed", 0, "power_on", 0], [72.0, "speed", 1, "user", 0], [111.05, "cmd", "0000000", "ha", 1], [111.55, "speed", 0, "cmd_ha", 1], [206.0, "cmd", "0000003", "ha", 0], [206.5, "speed", 3, "cmd_ha", 0]],
 "raw": [[27.0, "00000"], [63.95, "unavailable"], [73.95, "00001"], [112.05, "00000"], [207.0, "00003"]],
 "seen": [[0.0, 3], [27.0, 0], [63.95, 0], [73.95, 1], [112.05, 0], [207.0, 3]],
 "snaps": {"final": [3, True]}}

NESSUNA_S0_70_5 = {"id": "F|C|NESSUNA|s0|L3.7|D10|V1|press|1|70.5",
 "ip": [[73.0, "OFF-Line"], [79.05, "ON-Line"]],
 "log": [[60.0, "power", "off", "power_off", 0], [70.0, "speed", 0, "power_on", 0], [70.5, "speed", 1, "user", 0], [111.05, "cmd", "0000000", "ha", 1], [114.75, "speed", 0, "cmd_ha", 1]],
 "raw": [[63.95, "unavailable"], [73.95, "00001"], [115.05, "00000"]],
 "seen": [[0.0, 0], [63.95, 0], [73.95, 1], [115.05, 0]],
 "snaps": {"final": [0, True]}}

RILIEVO = [CONG_S0_70_5, CONG_S1_72_0, PDR_S3_72_0, NESSUNA_S0_70_5]


def _v(g):
    return D.valuta(D.caso_da_id(g['id']), copy.deepcopy(g))


def _fatti(g):
    c = D.caso_da_id(g['id'])
    F = M.Fatti(g, c['s0'])
    return MF.FattiBO(c, g, F)


@pytest.mark.parametrize('g', RILIEVO, ids=lambda g: g['id'])
def test_rilievo_velocita_1_non_distinta_dalla_ripartenza_giusta(g):
    v = _v(g)
    assert v['esito'] == 'giusto', v['motivi']


@pytest.mark.parametrize('g', RILIEVO, ids=lambda g: g['id'])
def test_regola_fatti_della_situazione(g):
    """VMC ferma al ritorno (nessuna ripartenza vera), prima lettura dopo il ritorno = la Velocita' 1 scelta, nessun
    comando dell'automazione da confermare, interruzione non rilevata."""
    B = _fatti(g)
    assert B.v_pon == 0 and B.v_leg == 1 and not B.rilevato
    assert not B.ripartenza_letta and not B.memoria


def test_rilievo_alternativa_della_ripartenza_con_il_rimando():
    """L'alternativa «+ripartenza» (A23) ha il rimando della Velocita' 0 letta prima dell'interruzione."""
    c = D.caso_da_id(CONG_S0_70_5['id'])
    g = copy.deepcopy(CONG_S0_70_5)
    F = M.Fatti(g, c['s0'])
    B = MF.FattiBO(c, g, F)
    assert getattr(B, 'comandata', None) is False
    nomi = [a.nome for a in MF.prevedi(c, F, B)]
    assert any('+ripartenza' in n and '+rimando0' in n for n in nomi), nomi


def test_regola_velocita_1_che_resta_giusta():
    """Senza il rimando (la VMC resta alla Velocita' 1 scelta: A23 «UNA VELOCITA' SCELTA PRIMA DEL RIPRISTINO RESTA E IL
    RIPRISTINO NON AVVIENE») il caso era giusto e resta giusto."""
    g = copy.deepcopy(NESSUNA_S0_70_5)
    g['log'] = [e for e in g['log'] if e[0] < 100]
    g['raw'] = [e for e in g['raw'] if e[0] < 100]
    g['seen'] = [e for e in g['seen'] if e[0] < 100]
    g['snaps'] = {'final': [1, True]}
    v = _v(g)
    assert v['esito'] == 'giusto', v['motivi']


def test_regola_rimando_di_un_altra_velocita_sbagliato():
    """Un rimando di una velocita' che Home Assistant non aveva letto prima dell'interruzione (2) resta sbagliato."""
    g = copy.deepcopy(NESSUNA_S0_70_5)
    g['log'] = [e if e[0] != 111.05 else [111.05, 'cmd', '0000002', 'ha', 1] for e in g['log']]
    g['log'] = [e if e[0] != 114.75 else [114.75, 'speed', 2, 'cmd_ha', 1] for e in g['log']]
    g['raw'] = [e if e[0] != 115.05 else [115.05, '00002'] for e in g['raw']]
    g['seen'] = [e if e[0] != 115.05 else [115.05, 2] for e in g['seen']]
    g['snaps'] = {'final': [2, True]}
    v = _v(g)
    assert v['esito'] == 'sbagliato', v['motivi']


def test_regola_prima_lettura_conferma_di_un_comando():
    """Se la prima lettura dopo il ritorno e' la conferma di un comando Velocita' 1 dell'automazione ancora da
    confermare (giro 14: la ripartenza non si vede), la copia della scelta non diventa «ripartenza letta»."""
    c = D.caso_da_id(NESSUNA_S0_70_5['id'])
    g = copy.deepcopy(NESSUNA_S0_70_5)
    g['log'] = [[50.0, 'cmd', '0000001', 'ha', 0]] + g['log']
    F = M.Fatti(g, c['s0'])
    B = MF.FattiBO(c, g, F)
    assert not B.ripartenza_letta
    nomi = [a.nome for a in MF.prevedi(c, F, B)]
    assert not any('+ripartenza' in n and '+rimando' in n for n in nomi), nomi
