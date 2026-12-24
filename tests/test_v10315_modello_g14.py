"""Giro 14 (g14-fs, 22-12-2026): modello della Classe F (Black-Out), interruzione NON rilevata, pareggio di _sposta,
comando eseguito al taglio e QF3 B con l'avvio ripetuto (rapporto g13-mod par. 1.7 «Limiti del modello», g13-f2 par. 3).

1. A23 ultimo capoverso «SE LA VMC RIPARTE DA SOLA A VELOCITA' 1 DOPO UN'INTERRUZIONE NON RILEVATA»: Home Assistant vede
   la ripartenza solo se la prima velocita' che legge dopo il ritorno e' la 1 e non e' la conferma del suo ultimo
   comando ancora da confermare (A27, ripetuto). Prima bastava la velocita' della VMC al ritorno (v_pon): con il comando
   ripetuto arrivato prima della prima lettura (F|S|CONG|s2|L0.5|D10|V1|4.1, prima lettura 0) il modello accendeva la
   memoria del Black-Out (QF5) e voleva il Congelamento fermo; con il comando Velocita' 1 in viaggio
   (F|S|CONG|s1|L3.7|D30|V1|29.7, fine del Congelamento ripetuta a 62,45, lettura 1 a 63,5) voleva il rimando della
   Velocita' 0 letta prima dell'interruzione (QF1).
2. Comando eseguito dalla VMC nel TOL prima del taglio (nell'ordine del registro della VMC): e' il comando eseguito e
   non letto del giro 10 (QF6), non un comando in viaggio (F|S|CONG|s2|L3.7|D30|V1|29.8: fine mandata a 26,0, eseguita
   a 29,7, taglio a 29,8).
3. QF3 B con il comando d'avvio perso e ripetuto: la fine ripartita dal ritorno ON-Line aspetta la conferma dell'avvio
   (A27 N.B. «ASPETTA LA FINE DEL GIRO DI CONFERMA DEL COMANDO GIA' PARTITO»; F|S|CONG|s2|L3.7|D30|R|6.0).
4. _sposta: chiave arrotondata al millesimo (155,1 + 3,7 = 158,79999999999998 contro la scelta a 158,8: prima il
   comando passava davanti alla scelta; F|C|CONG|s0|L3.7|D60|V1|card_u|1|155.1, uno dei 24 di g13-f2).
I grezzi sono quelli veri del simulatore (codice a430692), ridotti alle voci che il modello legge. Sul modello della base
a430692 i casi 1-4 sono «sbagliato»; F|S|UMID|s0|L3.7|D30|V1|80.0 (Home Assistant legge la Velocita' 1 mentre il
comando di fine dell'Umidita' e' in viaggio: la ripartenza si vede) era «sbagliato» per QF8/QF1 A; giusto con QF8 = C
(giro 15).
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

CONG_QF5_4_1 = {"id": "F|S|CONG|s2|L0.5|D10|V1|4.1",
 "ip": [[13.0, "OFF-Line"], [19.05, "ON-Line"]],
 "log": [[4.1, "power", "off", "power_off", 2], [10.0, "cmd", "0000000", "ha", 2], [14.05, "cmd", "0000000", "ha", 2], [14.1, "speed", 1, "power_on", 2], [18.1, "cmd", "0000000", "ha", 1], [18.6, "speed", 0, "cmd_ha", 1], [26.0, "cmd", "0000002", "ha", 0], [26.5, "speed", 2, "cmd_ha", 0]],
 "raw": [[8.95, "unavailable"], [18.95, "00000"], [27.0, "00002"]],
 "seen": [[0.0, 2], [8.95, 2], [18.95, 0], [27.0, 2]],
 "snaps": {"final": [2, True]}}

CONG_COMANDO_1_29_7 = {"id": "F|S|CONG|s1|L3.7|D30|V1|29.7",
 "ip": [[43.0, "OFF-Line"], [69.05, "ON-Line"]],
 "log": [[10.0, "cmd", "0000000", "ha", 1], [13.7, "speed", 0, "cmd_ha", 1], [26.0, "cmd", "0000001", "ha", 0], [29.7, "speed", 1, "cmd_ha", 0], [29.7, "power", "off", "power_off", 1], [30.05, "cmd", "0000001", "ha", 1], [34.1, "cmd", "0000001", "ha", 1], [38.15, "cmd", "0000001", "ha", 1], [42.2, "cmd", "0000001", "ha", 1], [46.25, "cmd", "0000001", "ha", 1], [50.3, "cmd", "0000001", "ha", 1], [54.35, "cmd", "0000001", "ha", 1], [58.4, "cmd", "0000001", "ha", 1], [59.7, "speed", 1, "power_on", 1], [62.45, "cmd", "0000001", "ha", 1], [66.15, "speed", 1, "cmd_ha", 1]],
 "raw": [[13.95, "00000"], [30.0, "unavailable"], [63.5, "00001"]],
 "seen": [[0.0, 1], [13.95, 0], [30.0, 0], [63.5, 1]],
 "snaps": {"final": [1, True]}}

CONG_ESEGUITO_29_8 = {"id": "F|S|CONG|s2|L3.7|D30|V1|29.8",
 "ip": [[43.0, "OFF-Line"], [69.05, "ON-Line"]],
 "log": [[10.0, "cmd", "0000000", "ha", 2], [13.7, "speed", 0, "cmd_ha", 2], [26.0, "cmd", "0000002", "ha", 0], [29.7, "speed", 2, "cmd_ha", 0], [29.8, "power", "off", "power_off", 2], [30.05, "cmd", "0000002", "ha", 2], [34.1, "cmd", "0000002", "ha", 2], [38.15, "cmd", "0000002", "ha", 2], [42.2, "cmd", "0000002", "ha", 2], [46.25, "cmd", "0000002", "ha", 2], [50.3, "cmd", "0000002", "ha", 2], [54.35, "cmd", "0000002", "ha", 2], [58.4, "cmd", "0000002", "ha", 2], [59.8, "speed", 1, "power_on", 2], [62.45, "cmd", "0000002", "ha", 1], [66.15, "speed", 2, "cmd_ha", 1]],
 "raw": [[13.95, "00000"], [30.0, "unavailable"], [63.5, "00001"], [68.95, "00002"]],
 "seen": [[0.0, 2], [13.95, 0], [30.0, 0], [63.5, 1], [68.95, 2]],
 "snaps": {"final": [2, True]}}

CONG_QF3_6_0 = {"id": "F|S|CONG|s2|L3.7|D30|R|6.0",
 "ip": [[13.0, "OFF-Line"], [39.05, "ON-Line"]],
 "log": [[6.0, "power", "off", "power_off", 2], [10.0, "cmd", "0000000", "ha", 2], [14.05, "cmd", "0000000", "ha", 2], [18.1, "cmd", "0000000", "ha", 2], [22.15, "cmd", "0000000", "ha", 2], [26.2, "cmd", "0000000", "ha", 2], [30.25, "cmd", "0000000", "ha", 2], [34.3, "cmd", "0000000", "ha", 2], [36.0, "speed", 2, "power_on", 2], [38.35, "cmd", "0000000", "ha", 2], [42.05, "speed", 0, "cmd_ha", 2], [42.4, "cmd", "0000000", "ha", 0], [46.1, "speed", 0, "cmd_ha", 0], [46.45, "cmd", "0000002", "ha", 0], [50.15, "speed", 2, "cmd_ha", 0]],
 "raw": [[8.95, "unavailable"], [38.95, "00002"], [43.4, "00000"], [50.45, "00002"]],
 "seen": [[0.0, 2], [8.95, 2], [38.95, 2], [43.4, 0], [50.45, 2]],
 "snaps": {"final": [2, True]}}

CONG_PARI_155_1 = {"id": "F|C|CONG|s0|L3.7|D60|V1|card_u|1|155.1",
 "ip": [[73.0, "OFF-Line"], [129.05, "ON-Line"]],
 "log": [[10.0, "cmd", "0000000", "ha", 0], [13.7, "speed", 0, "cmd_ha", 0], [60.0, "power", "off", "power_off", 0], [120.0, "speed", 0, "power_on", 0], [155.1, "cmd", "0000001", "user", 0], [155.1, "cmd", "0000000", "ha", 0], [158.8, "speed", 1, "cmd_user", 0], [158.8, "speed", 0, "cmd_ha", 1], [164.1, "cmd", "0000000", "ha", 0], [167.8, "speed", 0, "cmd_ha", 0], [190.0, "cmd", "0000001", "ha", 0], [193.7, "speed", 1, "cmd_ha", 0]],
 "raw": [[63.95, "unavailable"], [123.95, "00000"], [193.95, "00001"]],
 "seen": [[0.0, 0], [63.95, 0], [123.95, 0], [193.95, 1]],
 "snaps": {"final": [1, True]}}

UMID_80_0 = {"id": "F|S|UMID|s0|L3.7|D30|V1|80.0",
 "ip": [[93.0, "OFF-Line"], [119.05, "ON-Line"]],
 "log": [[38.0, "cmd", "0000003", "ha", 0], [41.7, "speed", 3, "cmd_ha", 0], [80.0, "power", "off", "power_off", 3], [86.0, "cmd", "0000000", "ha", 3], [91.05, "cmd", "0000000", "ha", 3], [96.1, "cmd", "0000000", "ha", 3], [101.15, "cmd", "0000000", "ha", 3], [106.2, "cmd", "0000000", "ha", 3], [110.0, "speed", 1, "power_on", 3], [111.25, "cmd", "0000000", "ha", 1], [114.95, "speed", 0, "cmd_ha", 1]],
 "raw": [[42.0, "00003"], [83.95, "unavailable"], [112.3, "00001"], [118.95, "00000"]],
 "seen": [[0.0, 0], [42.0, 3], [83.95, 3], [112.3, 1], [118.95, 0]],
 "snaps": {"final": [0, True]}}


def _v(g):
    return D.valuta(D.caso_da_id(g['id']), copy.deepcopy(g))


def _fatti(g):
    c = D.caso_da_id(g['id'])
    F = M.Fatti(g, c['s0'])
    return MF.FattiBO(c, g, F)


@pytest.mark.parametrize('g', [CONG_QF5_4_1, CONG_COMANDO_1_29_7, CONG_ESEGUITO_29_8, CONG_QF3_6_0, CONG_PARI_155_1],
                         ids=lambda g: g['id'])
def test_rilievo_giusti_col_modello_del_giro_14(g):
    v = _v(g)
    assert v['esito'] == 'giusto', v['motivi']


def test_rilievo_ripartenza_non_letta():
    """Prima lettura dopo il ritorno = la velocita' del comando ripetuto (0) o la Velocita' 1 di un comando 1 ancora da
    confermare: nessuna ripartenza vista, memoria del Black-Out spenta."""
    for g in (CONG_QF5_4_1, CONG_COMANDO_1_29_7):
        B = _fatti(g)
        assert B.v_pon == 1 and not B.rilevato
        assert not B.ripartenza_letta and not B.memoria


def test_regola_ripartenza_letta_con_un_altro_comando_in_viaggio():
    """Lettura 1 a 112,3 con il comando Velocita' 0 dell'Umidita' ancora in viaggio (arriva a 114,95): la VMC e' a 1 da
    sola, Home Assistant la vede (memoria accesa come prima). Giro 15 (g15-mf): QF8 = C, la fine ripetuta arriva e Home
    Assistant la legge prima del rimando (lettura B): giusto (era sbagliato per QF8 A, test_v10315_modello_g15)."""
    B = _fatti(UMID_80_0)
    assert B.ripartenza_letta and B.memoria
    v = _v(UMID_80_0)
    assert v['esito'] == 'giusto', v['motivi']


def test_rilievo_comando_eseguito_al_taglio():
    B = _fatti(CONG_ESEGUITO_29_8)
    assert (29.7, 2) in B.eseguiti_al_taglio
    # il comando eseguito dopo il taglio non c'e': solo quelli prima del power_off nel registro
    assert all(t <= B.t_bo + 1e-9 for t, _ in B.eseguiti_al_taglio)


def test_rilievo_sposta_chiave_arrotondata():
    """Scelta a 158,8 e comando dell'allerta a 155,1 + 3,7 = 158,79999999999998 (stesso istante): restano nell'ordine del
    modello della Classe A (prima la scelta); prima la chiave non arrotondata metteva il comando davanti."""
    c = D.caso_da_id(CONG_PARI_155_1['id'])
    a = M.Alt('prova')
    a.add(158.8, 158.9, 1, 'scelta')
    a.add(155.1 + 3.7, 155.1 + 3.7 + M.TOL, 0, 'fine CONG')
    b = MF._sposta(a, c, _fatti(CONG_PARI_155_1))[0]
    assert [x.v for x in b.tr if x.ref in ('scelta', 'fine CONG')] == [1, 0]
