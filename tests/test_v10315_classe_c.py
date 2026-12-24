"""Classe C del controllo completo (giro 6): una allerta e due scelte.

Conto esatto, id avanti e indietro, agganci in dominio.py (Classe A invariata), scenario, e le regole del modello
(modello_c.py) su grezzi costruiti a mano, ognuna con la sua cella del Foglio Logiche (Versione del 16-12-2026).
"""
from __future__ import annotations

import os
import random
import sys

import pytest

QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(QUI, '..', 'strumenti', 'verifica_completa'))
import dominio as D  # noqa: E402
import dominio_c as C  # noqa: E402
import modello_c as MC  # noqa: E402


# --------------------------------------------------------------------------------------------- dominio
def test_conto_esatto():
    assert C.conta() == 624_640
    assert D.conta('C') == 624_640
    somma_d = {A: sum(len(ds) for _, _, ds in C.punti(A)) for A in C.ALLERTE}
    assert somma_d == {'CONG': 400, 'DELTA': 480, 'CO2': 520, 'PDR': 560, 'UMID': 480}
    assert sum(somma_d.values()) * len(C.S0) * len(C.LAT) * len(C.COPPIE_FONTI) * len(C.COPPIE_VEL) == 624_640
    assert len(C._BLOCCHI) == 29 * 2 * 2 * 4
    # classi gia' fatte invariate
    assert D.conta('A') == 1_303_540
    assert D.conta('B') == 529_956
    assert D.conta('P') == 5_306
    for k in [k for k, f in D._CONTI_PROPOSTI.items() if f is None]:
        with pytest.raises(NotImplementedError):
            D.conta(k)


def test_id_avanti_e_indietro():
    n = C.conta()
    idx = [0, 1, 79, 80, 1279, 1280, 312_319, 312_320, n - 1] + random.Random(20261217).sample(range(n), 500)
    for i in idx:
        c = C.caso(i)
        assert c['n'] == i
        assert C.indice(c['id']) == i
        assert D.indice(c['id']) == i
        assert D.caso_da_id(c['id']) == c
    assert C.caso(0)['id'] == 'C|CONG|s0|a2|L0.5|card_u|0|9.0|card_u|0|9.1'
    assert C.caso(n - 1)['id'] == 'C|UMID|s3|a6|L3.7|press|6|86.5|press|6|94.5'
    with pytest.raises(KeyError):
        C.indice('C|CONG|s0|a2|L0.5|card_u|0|9.0|card_u|0|17.1')     # d = 8,1 s: fuori dal dominio
    with pytest.raises(KeyError):
        C.indice('C|UMID|s0|a3|L0.5|card_u|0|37.0|card_u|0|37.1')    # avvio dell'Umidita' = Notturna
    with pytest.raises(IndexError):
        C.caso(n)


def test_elenca_e_ordine():
    casi = list(D.elenca('C', 3000, 3200))
    assert [c['n'] for c in casi] == list(range(3000, 3200))
    assert len({c['id'] for c in casi}) == 200
    blocco = list(C.elenca(0, 16 * 80))
    assert {(c['A'], c['s0'], c['L'], c['punto'], c['src'], c['src2']) for c in blocco} == \
        {('CONG', 0, 0.5, 'avvio-', 'card_u', 'card_u')}
    assert {(c['c'], c['c2']) for c in blocco} == set(C.COPPIE_VEL)
    assert sorted({c['d'] for c in blocco}) == [round(0.1 * k, 1) for k in range(1, 81)]


def test_punti_e_sottoclassi():
    assert [p for p, _, _ in C.punti('CONG')] == ['avvio-', 'avvio+', 'durante', 'fine-', 'fine+']
    assert [(p, t) for p, t, _ in C.punti('DELTA')] == [('avvio-', 13.0), ('avvio+', 14.5), ('durante', 20.0),
                                                        ('rientro', 33.0), ('fine-', 37.0), ('fine+', 38.5)]
    pdr = dict((p, ds) for p, _, ds in C.punti('PDR'))
    assert pdr['durante'][79] == 8.0 and pdr['durante'][80] == 12.1 and pdr['durante'][-1] == 20.0
    assert dict((p, ds) for p, _, ds in C.punti('CO2'))['durante'][-1] == 12.0
    c = D.caso_da_id('C|PDR|s3|a2|L3.7|press|1|32.0|card_u|0|48.1')
    assert D.sottoclasse(c) == 'C/PDR/durante'


def test_scenario():
    c = D.caso_da_id('C|UMID|s0|a6|L3.7|card_u|3|44.0|press|0|48.5')
    sc = D.scenario(c)
    assert sc['id'] == c['id']
    assert ['select', C.S_UMID, 'Notturna'] in sc['setup'] and ['latency', 3.7] in sc['setup']
    assert sc['setup'][-1] == ['press', 0]
    assert sc['timeline'] == [[10.0, ['env', {'ui': 80.0}]], [44.0, ['card_u', 3]], [48.5, ['press', 0]],
                              [58.0, ['env', {'ui': 50.0}]]]
    assert sc['end'] == 86.0 + 12.0 + 25.0
    c2 = D.caso_da_id('C|CO2|s3|a2|L0.5|card_u|1|50.5|press|6|58.5')
    assert D.scenario(c2)['end'] == round(58.5 + 12.0 + 25.0, 1)
    assert D.CLASSI['C'] == C.DESCRIZIONE


# --------------------------------------------------------------------------------------------- modello
def _grezzo(s0, finale, cmd=(), vel=(), raw=()):
    """Grezzo minimo del banco lean: cmd (t, v, src), vel (t, v, src[, vecchia]), raw (t, v)."""
    log = [[t, 'cmd', f'000000{v}', s] for t, v, s in cmd]
    for x in vel:
        log.append([x[0], 'speed', x[1], x[2]] + ([x[3]] if len(x) > 3 else []))
    log.sort(key=lambda e: e[0])
    return dict(log=log, raw=[list(x) for x in raw], seen=[[0.0, s0]], snaps={'final': [finale, True]})


def _v(id_, g):
    return MC.valuta(D.caso_da_id(id_), g)


def test_regole_hanno_cella():
    for k, (cella, testo) in MC.REGOLE_C.items():
        assert cella and testo, k
    for k, (cella, testo) in MC.DOMANDE.items():
        assert k.startswith('QC') and cella and testo


def test_congelamento_zero_dopo_scelta_qc1():
    # C6 «SE DURANTE L'ALLERTA SI SCEGLIE UN'ALTRA VELOCITA' ... A FINE ALLERTA VA ALLA VELOCITA' SCELTA; SE SI SCEGLIE
    # VELOCITA' 0 NON CAMBIA NULLA»: tasto 3 durante, poi tasto 0: a fine allerta 3 (QC1 A); s0 = QC1 B
    i = 'C|CONG|s0|a2|L0.5|card_u|3|16.0|card_u|0|20.0'
    cmd = [(10.0, 0, 'ha'), (16.0, 3, 'user'), (17.0, 0, 'ha'), (20.0, 0, 'user'), (26.0, 3, 'ha')]
    vel = [(16.5, 3, 'cmd_user'), (17.5, 0, 'cmd_ha'), (26.5, 3, 'cmd_ha')]
    assert _v(i, _grezzo(0, 3, cmd, vel, [(17.0, 3), (18.0, 0), (27.0, 3)]))['esito'] == 'giusto'
    r = _v(i, _grezzo(0, 0, cmd[:-1], vel[:-1], [(17.0, 3), (18.0, 0)]))
    # giro 7: QC1 = A (modello_scelte.SCELTE): la lettura B non e' piu' accettata, il motivo nomina la scelta
    assert r['esito'] == 'sbagliato' and r['motivi'][0].startswith('QC1 scelta A')


def test_congelamento_tasto_prima_poi_zero():
    # C6 «UN TASTO ... PREMUTO PRIMA DEL CONGELAMENTO E' LA VELOCITA' IN USO» + «VELOCITA' 0 NON CAMBIA NULLA ... TORNA
    # LA VELOCITA' DI PRIMA»: tasto 6 prima, tasto 0 durante -> a fine allerta 6 (gruppo G2: il codice torna a s0)
    i = 'C|CONG|s0|a2|L0.5|card_u|6|9.0|card_u|0|13.9'
    cmd = [(9.0, 6, 'user'), (10.0, 0, 'ha'), (13.9, 0, 'user'), (26.0, 6, 'ha')]
    vel = [(9.5, 6, 'cmd_user'), (10.5, 0, 'cmd_ha'), (26.5, 6, 'cmd_ha')]
    assert _v(i, _grezzo(0, 6, cmd, vel, [(27.0, 6)]))['esito'] == 'giusto'
    r = _v(i, _grezzo(0, 0, cmd[:-1], vel[:-1], []))
    assert r['esito'] == 'sbagliato' and r['motivi'][0].startswith('FIN')


def test_delta_velocita_1_non_cambia_la_memoria():
    # D6 «LA NUOVA VELOCITA' VIENE MEMORIZZATA - TIMING 4 SECONDI ... SCEGLIERE VELOCITA' 1 NON CAMBIA LA MEMORIA»
    i = 'C|DELTA|s3|a2|L0.5|card_u|6|20.0|card_u|1|26.0'
    cmd = [(14.0, 1, 'ha'), (20.0, 6, 'user'), (24.0, 1, 'ha'), (26.0, 1, 'user'), (38.0, 6, 'ha')]
    vel = [(14.5, 1, 'cmd_ha'), (20.5, 6, 'cmd_user'), (24.5, 1, 'cmd_ha'), (38.5, 6, 'cmd_ha')]
    raw = [(15.0, 1), (20.5, 6), (25.0, 1), (39.0, 6)]
    assert _v(i, _grezzo(3, 6, cmd, vel, raw))['esito'] == 'giusto'
    r = _v(i, _grezzo(3, 3, cmd[:-1] + [(38.0, 3, 'ha')], vel[:-1] + [(38.5, 3, 'cmd_ha')], raw[:-1] + [(39.0, 3)]))
    assert r['esito'] == 'sbagliato'
    # D6: Velocita' 1 meno di 4 s dopo (prima scelta non ancora memorizzata): s0 a fine allerta = QC2 B
    j = 'C|DELTA|s3|a2|L0.5|card_u|6|20.0|card_u|1|22.0'
    cmd2 = [(14.0, 1, 'ha'), (20.0, 6, 'user'), (22.0, 1, 'user'), (38.0, 3, 'ha')]
    vel2 = [(14.5, 1, 'cmd_ha'), (20.5, 6, 'cmd_user'), (22.5, 1, 'cmd_user'), (38.5, 3, 'cmd_ha')]
    r = _v(j, _grezzo(3, 3, cmd2, vel2, [(15.0, 1), (21.0, 6), (23.0, 1), (39.0, 3)]))
    # giro 7: QC2 = A (modello_scelte.SCELTE): la lettura B non e' piu' accettata, il motivo nomina la scelta
    assert r['esito'] == 'sbagliato' and r['motivi'][0].startswith('QC2 scelta A')


def test_inquinanti_velocita_1_dopo_scelta_memorizzata():
    # E6 «SE DURANTE L'ALLERTA SI CAMBIA VELOCITA', LA NUOVA VELOCITA' VIENE MEMORIZZATA - TIMING 8 SECONDI E
    # MANTENUTA ANCHE A FINE ALLERTA»; l'eccezione e' solo «CON LA VMC GIA' A VELOCITA' 1»: 3 memorizzata, poi 1 -> 1
    i = 'C|CO2|s0|a2|L3.7|card_u|3|24.0|card_u|1|36.0'
    cmd = [(18.0, 1, 'ha'), (24.0, 3, 'user'), (36.0, 1, 'user')]
    vel = [(21.7, 1, 'cmd_ha'), (27.7, 3, 'cmd_user'), (39.7, 1, 'cmd_user')]
    raw = [(22.0, 1), (28.0, 3), (40.0, 1)]
    assert _v(i, _grezzo(0, 1, cmd, vel, raw))['esito'] == 'giusto'
    r = _v(i, _grezzo(0, 0, cmd + [(50.0, 0, 'ha')], vel + [(53.7, 0, 'cmd_ha')], raw + [(54.0, 0)]))
    assert r['esito'] == 'sbagliato'        # gruppo G3


def test_inquinanti_velocita_1_con_vmc_gia_a_1():
    # E6 «SCEGLIERE VELOCITA' 1 CON LA VMC GIA' A VELOCITA' 1 (ALLERTA PARTITA DA VELOCITA' 0) NON CAMBIA NULLA»
    i = 'C|CO2|s0|a2|L0.5|press|1|24.0|card_u|1|28.0'
    cmd = [(18.0, 1, 'ha'), (28.0, 1, 'user'), (50.0, 0, 'ha')]
    vel = [(18.5, 1, 'cmd_ha'), (50.5, 0, 'cmd_ha')]
    assert _v(i, _grezzo(0, 0, cmd, vel, [(19.0, 1), (51.0, 0)]))['esito'] == 'giusto'


def test_umidita_zero_dopo_velocita_tenuta_4_secondi():
    # A21 «SE INVECE PRIMA SI SCEGLIE UNA VELOCITA' DIVERSA DA QUELLA DI AVVIO E LA SI TIENE ALMENO 4 SECONDI, LA
    # VELOCITA' 0 SCELTA DOPO VIENE MEMORIZZATA E LA VMC RESTA FERMA ANCHE A FINE UMIDITA'»
    i = 'C|UMID|s0|a6|L0.5|card_u|3|44.0|card_u|0|49.0'
    cmd = [(38.0, 6, 'ha'), (44.0, 3, 'user'), (49.0, 0, 'user')]
    vel = [(38.5, 6, 'cmd_ha'), (44.5, 3, 'cmd_user'), (49.5, 0, 'cmd_user')]
    raw = [(39.0, 6), (45.0, 3), (50.0, 0)]
    assert _v(i, _grezzo(0, 0, cmd, vel, raw))['esito'] == 'giusto'
    # la VMC che riparte alla velocita' di avvio (regola della Velocita' 0 senza scelta tenuta 4 s) e' sbagliata
    r = _v(i, _grezzo(0, 0, cmd + [(53.0, 6, 'ha'), (86.0, 0, 'ha')], vel + [(53.5, 6, 'cmd_ha'), (86.5, 0, 'cmd_ha')],
                      raw + [(54.0, 6), (87.0, 0)]))
    assert r['esito'] == 'sbagliato' and r['motivi'][0].startswith('DUR')
    # A21 «SI SCEGLIE VELOCITA' 0, LA VMC RIPARTE ALLA [Set Velocita' Umidita' di Avvio] - TIMING 4 SECONDI»: senza
    # una velocita' tenuta 4 s la VMC riparte
    j = 'C|UMID|s0|a6|L0.5|card_u|3|44.0|card_u|0|46.0'
    cmd2 = [(38.0, 6, 'ha'), (44.0, 3, 'user'), (46.0, 0, 'user'), (50.0, 6, 'ha'), (86.0, 0, 'ha')]
    vel2 = [(38.5, 6, 'cmd_ha'), (44.5, 3, 'cmd_user'), (46.5, 0, 'cmd_user'), (50.5, 6, 'cmd_ha'), (86.5, 0, 'cmd_ha')]
    assert _v(j, _grezzo(0, 0, cmd2, vel2, [(39.0, 6), (45.0, 3), (47.0, 0), (51.0, 6), (87.0, 0)]))['esito'] == \
        'giusto'


def test_dopo_la_fine_conta_l_ultima_scelta():
    # decisione 7, A27 N.B. «CONTA L'ULTIMO TASTO PREMUTO»; B6: senza allerta la VMC resta alla velocita' scelta
    i = 'C|PDR|s3|a2|L0.5|card_u|1|74.5|card_u|6|77.0'
    cmd = [(26.0, 0, 'ha'), (74.0, 3, 'ha'), (74.5, 1, 'user'), (77.0, 6, 'user')]
    vel = [(26.5, 0, 'cmd_ha'), (74.5, 3, 'cmd_ha'), (75.0, 1, 'cmd_user'), (77.5, 6, 'cmd_user')]
    raw = [(27.0, 0), (75.0, 1), (78.0, 6)]
    assert _v(i, _grezzo(3, 6, cmd, vel, raw))['esito'] == 'giusto'
    assert _v(i, _grezzo(3, 1, cmd[:-1], vel[:-1], raw[:-1]))['esito'] == 'sbagliato'


def test_app_letta_non_si_perde():
    # A27 N.B. «VA PERSA SOLO SE DURA MENO DI UN SECONDO O SE SI SCEGLIE LA VELOCITA' CHE LA VMC HA ANCORA O LA STESSA
    # VELOCITA' DI UN COMANDO DELL'AUTOMAZIONE ANCORA IN VIAGGIO»: App 6 letta con il comando di fine in viaggio, poi
    # sovrascritta dal comando e mai rimandata (gruppo G1b) -> sbagliato; rimandata -> giusto
    i = 'C|CONG|s3|a2|L3.7|press|3|26.5|press|6|27.9'
    cmd = [(10.0, 0, 'ha'), (26.0, 3, 'ha')]
    vel = [(13.7, 0, 'cmd_ha'), (26.5, 3, 'user', 0), (27.9, 6, 'user', 3), (29.7, 3, 'cmd_ha')]
    raw = [(13.95, 0), (27.0, 3), (28.0, 6), (30.0, 3)]
    r = _v(i, _grezzo(3, 3, cmd, vel, raw))
    assert r['esito'] == 'sbagliato' and r['motivi'][0].startswith('FIN')
    g = _grezzo(3, 6, cmd + [(31.0, 6, 'ha')], vel + [(31.5, 6, 'cmd_ha')], raw + [(32.0, 6)])
    assert _v(i, g)['esito'] == 'giusto'


def test_app_con_la_velocita_che_la_vmc_ha_ancora():
    # A27 N.B. «SE SI SCEGLIE LA VELOCITA' CHE LA VMC HA ANCORA» -> nessun effetto: vale la prima scelta
    i = 'C|DELTA|s0|a2|L0.5|press|1|44.0|press|1|46.0'
    cmd = [(14.0, 1, 'ha'), (38.0, 0, 'ha')]
    vel = [(14.5, 1, 'cmd_ha'), (38.5, 0, 'cmd_ha'), (44.0, 1, 'user', 0)]
    raw = [(15.0, 1), (39.0, 0), (44.5, 1)]
    with pytest.raises(KeyError):
        D.caso_da_id(i)          # punto fuori dal dominio: si usa un caso del dominio
    i = 'C|DELTA|s0|a2|L0.5|press|1|38.5|press|1|40.0'
    vel = [(14.5, 1, 'cmd_ha'), (38.5, 0, 'cmd_ha'), (38.5, 1, 'user', 0)]
    raw = [(15.0, 1), (39.0, 1)]
    assert _v(i, _grezzo(0, 1, cmd, vel, raw))['esito'] == 'giusto'
