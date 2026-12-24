"""10.3.15, giro 6: Classe D del controllo completo (Free Cooling / Free Heating).

Dominio (strumenti/verifica_completa/dominio_d.py, agganci in dominio.py): conto esatto, id avanti e indietro,
scenario; modello (modello_d.py): le regole su casi costruiti a mano (registro della VMC finta e letture di Home
Assistant come li da' il banco lean), una riga per regola con la cella del Foglio Logiche (16-12-2026). Nessun Home
Assistant, nessun simulatore.
"""
from __future__ import annotations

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
DD = D.D
MD = _carica("modello_d")


def grezzo(s0, L, azioni, fine=160.0):
    """Grezzo come quello del banco lean (stesso costruttore di test_v10315_classe_p). azioni: ('ha', t, v) comando
    dell'automazione (eseguito dopo L), ('card', t, v) tasto della finestra Telecomando (eseguito dopo L), ('press',
    t, v) App/telecomando della VMC (subito). Letture di Home Assistant ogni secondo (a k + 0,05 s)."""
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


def test_conto_esatto():
    assert D.conta('D') == 400_040 == DD.conta() == DD.TOTALE
    assert len(DD.BLOCCHI) == 2 * (4 + 2) * (5 + 2) * 2      # 168: modo, mese x profili, allerte (Umidita' 2 avvii), L
    assert sum(b[7] for b in DD.BLOCCHI) == 400_040
    assert sum(1 + 2 * 8 * len(DD.istanti(dict(M=b[0], mese=b[1], prof=b[2], A=b[3], avvio=b[4], L=b[5])))
               for b in DD.BLOCCHI) == 400_040
    assert 'D' in D.CLASSI and str(400_040) in D.CLASSI['D'].replace('.', '')


def test_id_avanti_e_indietro():
    n = D.conta('D')
    for i in (0, 1, 976, 977, 978, 123_456, 200_019, 200_020, n - 2, n - 1):
        c = next(D.elenca('D', i, i + 1))
        assert c['n'] == i and c['classe'] == 'D'
        assert D.indice(c['id']) == i
        assert D.caso_da_id(c['id']) == c
        assert D.sottoclasse(c).startswith('D/')
        sc = D.scenario(c)
        assert sc['id'] == c['id'] and sc['meta']['fam'] == 'VC-D' and ['press', 7] in sc['setup']
    with pytest.raises(KeyError):
        D.indice('D|HP|FF|CONG|a2|L0.5|card_u|3|99.9')      # fuori dalle finestre
    ids = [c['id'] for c in D.elenca('D', 0, 3000)]
    assert len(set(ids)) == 3000


def test_scenario_condizioni():
    # Free Heating, mese programmato, condizioni favorevoli e poi sfavorevoli con gli Inquinanti in corso (FS)
    c = D.caso_da_id('D|HP|FS|CO2|a2|L0.5|-')
    sc = D.scenario(c)
    assert ['switch', 'input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_freeheating', True] in sc['setup']
    assert ['env', {'te': 22.0}] in sc['setup']
    assert [20.0, ['env', {'te': 10.0}]] in sc['timeline']           # sfavorevole 2 s dopo l'avvio degli Inquinanti
    assert DD.comandi(c) == [18.0, 40.0, 44.0, 58.0]
    # mese non programmato: marzo-maggio e giugno-agosto (il simulatore e' al 15 gennaio)
    sc = D.scenario(D.caso_da_id('D|CN|SS|NESSUNA|a2|L3.7|-'))
    assert ['select', 'input_select.vmc_master_mese_1_fascia_freecooling', 'Giugno'] in sc['setup']
    assert ['env', {'te': 25.0}] in sc['setup']


def caso(id_):
    return D.caso_da_id(id_)


# (regola, cella, id, velocita' iniziale, azioni, esito atteso[, etichetta])
RIGHE = [
    ('D_MESE_N', 'C14/C17: Congelamento Velocita\' 0, a fine allerta la Free', 'D|HN|FF|CONG|a2|L0.5|-', 7,
     [('ha', 10.0, 0), ('ha', 26.0, 7)], 'giusto'),
    ('D_MESE_N', 'E14/E17: gli Inquinanti mantengono la Free (nessun cambio)', 'D|CN|SS|CO2|a2|L0.5|-', 7,
     [('ha', 26.0, 7), ('ha', 58.0, 7)], 'giusto'),
    ('D_MESE_N', 'B14 = B17: senza mese programmato le condizioni non fermano la Free', 'D|CN|SS|NESSUNA|a2|L0.5|-', 7,
     [('ha', 34.0, 0)], 'sbagliato'),
    ('D_FAV', 'F16: Lim. Δ PdR Velocita\' 0 (16 s) e ripristino della Free (16 s)', 'D|HP|FF|PDR|a2|L0.5|-', 7,
     [('ha', 26.0, 0), ('ha', 74.0, 7)], 'giusto'),
    ('D_AVVISO', 'B19: condizioni sfavorevoli -> Velocita\' 0 [NOTA 2] dopo 24 s', 'D|HP|FS|NESSUNA|a2|L0.5|-', 7,
     [('ha', 34.0, 0)], 'giusto'),
    ('D_AVVISO', 'B19: senza l\'avviso la VMC resterebbe in Free', 'D|HP|FS|NESSUNA|a2|L0.5|-', 7, [], 'sbagliato'),
    ('D_AVVISO', 'B15 «CON ALLARME INQUINAMENTO: VELOCITA\' 1 [NOTA 3] - TIMING 20 SECONDI», A28 fine: Velocita\' 0',
     'D|CP|FS|CO2|a2|L0.5|-', 7, [('ha', 40.0, 1), ('ha', 58.0, 0)], 'giusto'),
    ('D_AVVISO', 'B19 «CON ALLERTA UMIDITA\': VELOCITA\' 1 [NOTA 3] - TIMING 24 SECONDI»', 'D|HP|FS|UMID|a2|L0.5|-', 7,
     [('ha', 64.0, 1), ('ha', 102.0, 0)], 'giusto'),
    # QD6 = B (modello_scelte.SCELTE, giro 7): la Velocita' 0 di A21 e' giusta, la Velocita' 1 [NOTA 3] di B19 no
    ('QD6', 'A21 «CON [Set Velocita\' Umidita\' di Avvio] SU VELOCITA\' 0 LA VMC RESTA FERMA» (scelta B)',
     'D|HP|FS|UMID|a0|L0.5|-', 7, [('ha', 64.0, 0)], 'giusto'),
    ('QD6', 'B19 Velocita\' 1 [NOTA 3] con l\'avvio su Velocita\' 0 (lettura A, non scelta)',
     'D|HP|FS|UMID|a0|L0.5|-', 7, [('ha', 64.0, 1), ('ha', 102.0, 0)], 'sbagliato', 'QD6 scelta B'),
    ('D_RIPRESA', 'A29 «AD ALLERTA TERMINATA RIPRESA AUTOMATICA DELLA VELOCITA\'» TIMING 24 s', 'D|HP|SF|NESSUNA|a2|L0.5|-',
     0, [('ha', 34.0, 7)], 'giusto'),
    ('D_SOSPESA', 'E19 Velocita\' 1 [NOTA 3] (8 s), A28 a fine allerta Velocita\' 0', 'D|HP|SS|CO2|a2|L0.5|-', 0,
     [('ha', 18.0, 1), ('ha', 58.0, 0)], 'giusto'),
    # QD1 = B (modello_scelte.SCELTE, giro 7): 28 s (TIMING dell'Umidita'); i 24 s di G19 (lettura A) non piu'
    ('QD1', 'G19 «VELOCITA\' 1 [NOTA 3] - TIMING 24 SECONDI» (lettura A, non scelta)', 'D|HP|SS|UMID|a2|L0.5|-', 0,
     [('ha', 34.0, 1), ('ha', 102.0, 0)], 'sbagliato', 'QD1 scelta B'),
    ('QD1', 'G6/A21 TIMING 28 s invece dei 24 s di G19 (scelta B)', 'D|HP|SS|UMID|a2|L0.5|-', 0,
     [('ha', 38.0, 1), ('ha', 102.0, 0)], 'giusto'),
    ('D_SOSPESA', 'A21: Umidita\' con la Free sospesa e avvio su Velocita\' 0: la VMC resta ferma', 'D|CP|SS|UMID|a0|L0.5|-',
     0, [], 'giusto'),
    # QD2 = C (modello_scelte.SCELTE, giro 7): ripresa dalla fine dell'allerta (B) dopo il Congelamento, dal cambio
    # delle condizioni (A) dopo il Lim. Δ PdR
    ('QD2', 'ripresa contata dalla fine del Congelamento (lettura B, parte della C scelta)',
     'D|CP|SF|CONG|a2|L0.5|-', 0, [('ha', 10.0, 0), ('ha', 26.0, 0), ('ha', 50.5, 7)], 'giusto'),
    ('QD2', 'ripresa 24 s dopo le condizioni favorevoli dopo il Congelamento (lettura A, non scelta)',
     'D|CP|SF|CONG|a2|L0.5|-', 0, [('ha', 10.0, 0), ('ha', 26.0, 0), ('ha', 34.0, 7)], 'sbagliato', 'QD2 scelta C'),
    ('QD2', 'ripresa dopo il Lim. Δ PdR 24 s dopo le condizioni favorevoli (rientro a 58 s: lettura A, parte della C)',
     'D|HP|SF|PDR|a2|L0.5|-', 0, [('ha', 82.0, 7)], 'giusto'),
    ('QD2', 'ripresa dopo il Lim. Δ PdR 24 s dopo la fine dell\'allerta (74 s: lettura B, non nella C)',
     'D|HP|SF|PDR|a2|L0.5|-', 0, [('ha', 98.0, 7)], 'sbagliato', 'QD2 scelta C'),
    # QD7 = A (modello_scelte.SCELTE, giro 7): la Velocita' 1 scelta nell'attesa dell'avvio degli Inquinanti con la Free
    # sospesa resta a fine allerta
    ('QD7', 'A29 «UN\'ALTRA VELOCITA\' ... ANNULLA LA RIPRESA»: resta 1 (scelta A)', 'D|HP|SS|CO2|a2|L0.5|card_u|1|16.0', 0,
     [('card', 16.0, 1)], 'giusto'),
    ('QD7', 'E6/E19: a fine Inquinanti Velocita\' 0 (lettura B, non scelta)', 'D|HP|SS|CO2|a2|L0.5|card_u|1|16.0', 0,
     [('card', 16.0, 1), ('ha', 58.0, 0)], 'sbagliato', 'QD7 scelta A'),
    # scelte
    ('D_SCELTA_ZERO', 'A29 «SE SI SCEGLIE VELOCITA\' 0 NON CAMBIA NULLA (VMC GIA\' FERMA) E ... RIPRENDE»',
     'D|HP|SF|NESSUNA|a2|L0.5|card_u|0|9.0', 0, [('card', 9.0, 0), ('ha', 34.0, 7)], 'giusto'),
    ('D_SCELTA_ALTRA', 'A29 «UN\'ALTRA VELOCITA\' SCELTA DURANTE L\'ATTESA DELLA RIPRESA ... ANNULLA LA RIPRESA»',
     'D|HP|SF|NESSUNA|a2|L0.5|card_u|3|9.0', 0, [('card', 9.0, 3)], 'giusto'),
    ('D_SCELTA_ALTRA', 'A29: con la ripresa dopo la scelta della Velocita\' 3 il caso e\' sbagliato',
     'D|HP|SF|NESSUNA|a2|L0.5|card_u|3|9.0', 0, [('card', 9.0, 3), ('ha', 34.0, 7)], 'sbagliato'),
    ('D_SCELTA_ZERO', 'A29/D6 «CON UN\'ALLERTA Δ TEMP. ... LA VELOCITA\' 0 SCELTA ... ANNULLA LA RIPRESA»',
     'D|HP|SF|DELTA|a2|L0.5|card_u|0|16.0', 0, [('ha', 14.0, 1), ('card', 16.0, 0)], 'giusto'),
    ('D_SCELTA_ZERO', 'A29/D6: con la ripresa dopo la Velocita\' 0 scelta durante il Δ Temp. il caso e\' sbagliato',
     'D|HP|SF|DELTA|a2|L0.5|card_u|0|16.0', 0, [('ha', 14.0, 1), ('card', 16.0, 0), ('ha', 55.0, 7)], 'sbagliato'),
    ('D_SCELTA_FREE', 'A29 «SCEGLIENDO FREE ... CON CONDIZIONI ANCORA SFAVOREVOLI LA VMC TORNA A VELOCITA\' 0»',
     'D|CP|SS|NESSUNA|a2|L0.5|press|7|9.0', 0, [('press', 9.0, 7), ('ha', 33.5, 0)], 'giusto'),
    ('D_PERSA', 'A27 N.B.: l\'App sceglie la velocita\' che la VMC ha gia\': non cambia nulla',
     'D|HP|FF|PDR|a2|L0.5|press|0|30.0', 7, [('ha', 26.0, 0), ('press', 30.0, 0), ('ha', 74.0, 7)], 'giusto'),
    # gruppi di differenze del giro 6 (difetti del codice, rapporto g6-d): il modello resta quello del Foglio
    ('D_SCELTA_ALTRA', 'D-G1, A28 N.B. «UNA VELOCITA\' SCELTA DURANTE L\'ATTESA ... RESTA»: Inquinanti con la Free sospesa',
     'D|HP|SS|CO2|a2|L0.5|card_u|4|56.0', 0, [('ha', 18.0, 1), ('card', 56.0, 4)], 'giusto'),
    ('D_SCELTA_ALTRA', 'D-G1: lo 0 a fine Inquinanti dopo la Velocita\' 4 scelta nell\'attesa della fine e\' sbagliato',
     'D|HP|SS|CO2|a2|L0.5|card_u|4|56.0', 0, [('ha', 18.0, 1), ('card', 56.0, 4), ('ha', 60.0, 0)], 'sbagliato'),
    ('D_SCELTA_ALTRA', 'D-G3, A21 «SE L\'UMIDITA\' FINISCE PRIMA CHE SIA MEMORIZZATA, RESTA LA VELOCITA\' SCELTA»',
     'D|HP|FF|UMID|a2|L0.5|card_u|1|100.0', 7, [('card', 100.0, 1), ('ha', 102.0, 7)], 'sbagliato'),
    ('D_SCELTA_ALTRA', 'D-G4, E6 «MEMORIZZATA ... E MANTENUTA ANCHE A FINE ALLERTA» (scelta sull\'avviso, VMC lenta)',
     'D|HP|FS|CO2|a2|L3.7|press|3|41.0', 7, [('ha', 40.0, 1), ('press', 41.0, 3), ('ha', 48.0, 3)], 'giusto'),
    ('D_SCELTA_ALTRA', 'D-G4: lo 0 a fine Inquinanti dopo la Velocita\' 3 scelta sull\'avviso della Free e\' sbagliato',
     'D|HP|FS|CO2|a2|L3.7|press|3|41.0', 7, [('ha', 40.0, 1), ('press', 41.0, 3), ('ha', 48.0, 3), ('ha', 58.0, 0)],
     'sbagliato'),
]


@pytest.mark.parametrize('riga', RIGHE, ids=[f'{i}-{r[0]}' for i, r in enumerate(RIGHE)])
def test_regole_del_modello(riga):
    regola, cella, id_, v0, azioni, atteso = riga[:6]
    k = caso(id_)
    v = D.valuta(k, grezzo(v0, k['L'], azioni, k['end']))
    assert v['esito'] == atteso, (regola, cella, v['motivi'])
    if len(riga) > 6:
        assert v['motivi'][0].startswith(riga[6])


def test_regole_hanno_cella():
    usate = {r[0] for r in RIGHE}
    assert usate <= set(MD.REGOLE) | set(MD.DOMANDE)
    for nome, cella in MD.REGOLE.items():
        assert cella, nome
    assert set(MD.DOMANDE) == {'QD1', 'QD2', 'QD3', 'QD4', 'QD6', 'QD7', 'QD8'}
