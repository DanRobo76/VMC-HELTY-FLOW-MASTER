"""10.3.15: modello eseguibile del Foglio Logiche e oracolo del controllo completo (Classe A).

Casi a mano, una riga per regola con la cella del Foglio (o la decisione) che la dice: per ogni riga un grezzo
costruito a mano come lo darebbe il simulatore (registro della VMC finta: comandi e cambi di velocita'; letture di
Home Assistant) e l'esito atteso di valuta. Nessun Home Assistant, nessun simulatore: solo il modello
(strumenti/verifica_completa).

Giro 2 (16-12-2026): PROPOSTE = i punti da decidere chiusi con le proposte raccomandate (decisioni.md, da confermare
da Vuby), per ogni punto la lettura ammessa e quella non piu' ammessa. Con il modello del giro 1 (1481996) queste
righe erano «da_decidere» (o «sbagliato» per C1 e C3).
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest

_CARTELLA = Path(__file__).resolve().parents[1] / "strumenti" / "verifica_completa"


def _carica():
    sys.path.insert(0, str(_CARTELLA))
    spec = importlib.util.spec_from_file_location("vc_dominio", _CARTELLA / "dominio.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


D = _carica()
M = D.M


def grezzo(s0, L, azioni, fine=None):
    """Grezzo come quello del banco lean. azioni: ('ha', t, v) comando dell'automazione (eseguito dopo L),
    ('card', t, v) tasto della finestra Telecomando (eseguito dopo L), ('press', t, v) App/telecomando della VMC
    (subito). Letture di Home Assistant ogni secondo (a k + 0,05 s): nel campo raw solo i cambi."""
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
    fine = fine or 130.0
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


def caso(A, s0, src=None, c=None, t_c=None, L=0.5, avvio=2):
    if src is None:
        return D.caso_da_id(f'A|{A}|s{s0}|a{avvio}|L{L}|-')
    return D.caso_da_id(f'A|{A}|s{s0}|a{avvio}|L{L}|{src}|{c}|{t_c:.1f}')


# Istanti dei casi della Classe A: sensore oltre soglia a 10 s; rientro dopo 16 (Congelamento), 24 (Δ Temp.),
# 32 (Inquinanti), 48 (Lim. Δ PdR, Umidita'); TIMING d'avvio e di fine 0 / 4 / 8 / 16 / 28 s.
RIGHE = [
    # (regola, cella, caso, azioni, esito atteso)
    ('R_nessuna', 'B6-B13', ('NESSUNA', 2, 'card_u', 4, 12.0), [('card', 12.0, 4)], 'giusto'),
    ('R_nessuna', 'B6-B13', ('NESSUNA', 2, 'card_u', 4, 12.0), [('card', 12.0, 4), ('ha', 13.0, 2)], 'sbagliato'),
    ('R_C7', 'C6, C7-C13', ('CONG', 3), [('ha', 10.0, 0), ('ha', 26.0, 3)], 'giusto'),
    ('R_C7', 'C6, C7-C13 (ripristino 8 s in ritardo)', ('CONG', 3), [('ha', 10.0, 0), ('ha', 34.0, 3)],
     'sbagliato'),
    ('R_C6_scelta', 'C6, A31', ('CONG', 3, 'card_u', 5, 15.0),
     [('ha', 10.0, 0), ('card', 15.0, 5), ('ha', 15.6, 0), ('ha', 26.0, 5)], 'giusto'),
    ('R_C6_scelta', 'C6 (a fine allerta la velocita\' in uso invece della scelta)', ('CONG', 3, 'card_u', 5, 15.0),
     [('ha', 10.0, 0), ('card', 15.0, 5), ('ha', 15.6, 0), ('ha', 26.0, 3)], 'sbagliato'),
    ('R_D7', 'D6, D7-D13', ('DELTA', 3), [('ha', 14.0, 1), ('ha', 38.0, 3)], 'giusto'),
    ('R_D7', 'D7-D13 (fine senza TIMING 4)', ('DELTA', 3), [('ha', 14.0, 1), ('ha', 34.0, 3)], 'sbagliato'),
    ('R_D6_scelta', 'D6', ('DELTA', 3, 'press', 5, 20.0),
     [('ha', 14.0, 1), ('press', 20.0, 5), ('ha', 24.05, 1), ('ha', 38.0, 5)], 'giusto'),
    ('R_D6_scelta', 'D6 (scelta mandata al rientro del sensore, prima del TIMING 4: differenza D3)',
     ('DELTA', 3, 'press', 5, 20.0), [('ha', 14.0, 1), ('press', 20.0, 5), ('ha', 24.05, 1), ('ha', 34.0, 5)],
     'sbagliato'),
    ('R_E7', 'E6, E7-E13 [NOTA 1]', ('CO2', 0), [('ha', 18.0, 1), ('ha', 50.0, 0)], 'giusto'),
    ('R_E7', 'E7-E13: gia\' in moto resta la velocita\' in uso', ('CO2', 3), [], 'giusto'),
    ('R_E7', 'E7-E13: gia\' in moto, nessun comando', ('CO2', 3), [('ha', 18.0, 1)], 'sbagliato'),
    ('R_E6_scelta', 'E6, A27, decisione 1: Velocita\' 0 -> riavvio a 1 dopo 8 s, a fine allerta 0',
     ('CO2', 0, 'card_u', 0, 25.0), [('ha', 18.0, 1), ('card', 25.0, 0), ('ha', 33.0, 1), ('ha', 50.0, 0)],
     'giusto'),
    ('R_E6_scelta', 'E6 «MANTENUTA ANCHE A FINE ALLERTA»', ('CO2', 0, 'card_u', 4, 25.0),
     [('ha', 18.0, 1), ('card', 25.0, 4)], 'giusto'),
    ('R_E6_scelta', 'E6 (a fine allerta Velocita\' 0 invece della scelta)', ('CO2', 0, 'card_u', 4, 25.0),
     [('ha', 18.0, 1), ('card', 25.0, 4), ('ha', 50.0, 0)], 'sbagliato'),
    ('R_F7', 'F6, F7-F13', ('PDR', 3), [('ha', 26.0, 0), ('ha', 74.0, 3)], 'giusto'),
    ('R_F6_scelta', 'F6: ritorno a 0 (TIMING 16), a fine allerta la scelta', ('PDR', 3, 'card_u', 5, 30.0),
     [('ha', 26.0, 0), ('card', 30.0, 5), ('ha', 46.0, 0), ('ha', 74.0, 5)], 'giusto'),
    ('R_G7', 'G6, G7-G13: da 0 alla velocita\' di avvio, a fine 0', ('UMID', 0, None, None, None, 0.5, 3),
     [('ha', 38.0, 3), ('ha', 86.0, 0)], 'giusto'),
    ('R_G7', 'G7-G13: gia\' in moto resta la velocita\' in uso', ('UMID', 2, None, None, None, 0.5, 3), [],
     'giusto'),
    ('R_A21_scelta', 'G6 riga 406: Velocita\' 0 -> di nuovo all\'avvio dopo 4 s, a fine Umidita\' 0',
     ('UMID', 0, 'card_u', 0, 45.0, 0.5, 3), [('ha', 38.0, 3), ('card', 45.0, 0), ('ha', 49.0, 3), ('ha', 86.0, 0)],
     'giusto'),
    ('R_A21_scelta', 'A21: velocita\' cambiata mantenuta', ('UMID', 0, 'card_u', 5, 45.0, 0.5, 3),
     [('ha', 38.0, 3), ('card', 45.0, 5)], 'giusto'),
    ('R_A27_viaggio', 'A27 N.B. riga 458: scelta sovrascritta dal comando in viaggio, poi rimandata',
     ('CO2', 0, 'press', 4, 19.0, 3.7), [('ha', 18.0, 1), ('press', 19.0, 4), ('ha', 22.75, 4)], 'giusto'),
    ('R_A27_viaggio', 'A27 N.B. riga 458: la scelta sovrascritta non viene rimandata', ('CO2', 0, 'press', 4, 19.0, 3.7),
     [('ha', 18.0, 1), ('press', 19.0, 4), ('ha', 50.0, 0)], 'sbagliato'),
    ('R_A27_persa', 'A27 N.B. riga 459: dura meno di un secondo -> persa', ('CO2', 0, 'press', 4, 18.2),
     [('ha', 18.0, 1), ('press', 18.2, 4), ('ha', 50.0, 0)], 'giusto'),
    ('R_D11', 'decisione 11: nell\'attesa della fine la velocita\' dell\'allerta non cambia nulla',
     ('DELTA', 3, 'card_u', 1, 35.0), [('ha', 14.0, 1), ('card', 35.0, 1), ('ha', 38.0, 3)], 'giusto'),
    ('R_A28_attesa', 'A28 N.B./A27 N.B.: Inquinanti, scelta nell\'attesa della fine resta', ('CO2', 0, 'card_u', 3, 45.0),
     [('ha', 18.0, 1), ('card', 45.0, 3)], 'giusto'),
    ('R_A27_attesa', 'A27 N.B.: scelta nell\'attesa d\'avvio = velocita\' in uso', ('PDR', 3, 'card_u', 5, 25.0),
     [('card', 25.0, 5), ('ha', 26.0, 0), ('ha', 74.0, 5)], 'giusto'),
    ('R_D7dec', 'decisione 7 (punto 7): tasto nello stesso istante del ripristino, vale il tasto',
     ('DELTA', 4, 'card_u', 1, 38.0), [('ha', 14.0, 1), ('card', 38.0, 1)], 'giusto'),
    ('R_D7dec', 'decisione 7: comportamento della 10.3.14 (ripristino della velocita\' di prima)',
     ('DELTA', 4, 'card_u', 1, 38.0), [('ha', 14.0, 1), ('card', 38.0, 1), ('ha', 38.0, 4)], 'sbagliato'),
    ('R_A27_ripetizione', 'A27 riga 456: la ripetizione si interrompe con la scelta (differenza D6)',
     ('CO2', 0, 'card_u', 1, 50.1), [('ha', 18.0, 1), ('ha', 50.0, 0), ('card', 50.1, 1), ('ha', 54.1, 0),
                                     ('ha', 62.1, 1)], 'sbagliato'),
    ('R_arrivo', 'A27, README: rimando e ripetizione nello stesso istante, la VMC torna indietro (differenza D4)',
     ('CO2', 0, 'press', 4, 19.0, 3.7),
     [('ha', 18.0, 1), ('press', 19.0, 4), ('ha', 22.75, 4), ('ha', 22.75, 1), ('ha', 30.0, 4)], 'sbagliato'),
    # ex Q1 (giro 2): Umidita' con la velocita' in uso = velocita' di avvio: «gia' in moto», a fine Umidita' resta
    ('R_G7', 'ex Q1, A21 «MEMORIZZA SUBITO LA VELOCITA\' IN USO»: gia\' in moto, a fine Umidita\' la velocita\' in uso',
     ('UMID', 3, None, None, None, 0.5, 3), [], 'giusto'),
    ('R_G7', 'ex Q1: lettura «avviata dall\'Umidita\'» (fine a 0) non piu\' ammessa',
     ('UMID', 3, None, None, None, 0.5, 3), [('ha', 86.0, 0)], 'sbagliato'),
]

# Giro 2 (16-12-2026): punti da decidere chiusi con le proposte raccomandate (decisioni.md, da confermare da Vuby).
# (punto, regola, cella, caso, azioni, esito atteso). «oggi»: cio' che il codice 1481996 fa e che prima era da_decidere.
PROPOSTE = [
    # punto 1, CODICE: Lim. Δ PdR, la scelta nell'attesa d'avvio non fa ripartire i 16 s
    ('1', 'R_P1_attesa', 'F6: allerta al suo TIMING, la scelta torna a fine allerta', ('PDR', 1, 'card_u', 3, 20.0),
     [('card', 20.0, 3), ('ha', 26.0, 0), ('ha', 74.0, 3)], 'giusto'),
    ('1', 'R_P1_attesa', 'oggi: l\'attesa riparte dalla lettura della scelta (ex Q10)', ('PDR', 1, 'card_u', 3, 20.0),
     [('card', 20.0, 3), ('ha', 39.95, 0), ('ha', 74.0, 3)], 'sbagliato'),
    # punto 2, SOLO MODELLO: rimando della scelta sovrascritta alla fine del giro di conferma
    ('2', 'R_P23_ciclo', 'A27 N.B.: rimando ~4 s dopo che il comando e\' arrivato (ex Q12)',
     ('DELTA', 4, 'press', 2, 38.0, 3.7), [('ha', 14.0, 1), ('press', 38.0, 2), ('ha', 38.0, 4), ('ha', 45.95, 2)],
     'giusto'),
    ('2', 'R_P23_ciclo', 'A27 N.B.: rimando oltre il giro di conferma (circa 4 s)', ('DELTA', 4, 'press', 2, 38.0, 3.7),
     [('ha', 14.0, 1), ('press', 38.0, 2), ('ha', 38.0, 4), ('ha', 49.0, 2)], 'sbagliato'),
    # punto 3, SOLO MODELLO: un comando dovuto a un nuovo evento aspetta il giro di conferma del comando gia' partito
    ('3', 'R_P23_ciclo', 'C6 «SUBITO» + giro di conferma: ritorno a 0 con la ripetizione (ex Q9)',
     ('CONG', 0, 'card_u', 2, 10.9), [('ha', 10.0, 0), ('card', 10.9, 2), ('ha', 14.05, 0), ('ha', 26.0, 2)], 'giusto'),
    ('3', 'R_P23_ciclo', 'C6: ritorno a 0 oltre il giro di conferma', ('CONG', 0, 'card_u', 2, 10.9),
     [('ha', 10.0, 0), ('card', 10.9, 2), ('ha', 18.0, 0), ('ha', 26.0, 2)], 'sbagliato'),
    # punto 4: ritorno alla velocita' dell'allerta subito (SOLO MODELLO) o al piu' tardi alla memorizzazione (CODICE)
    ('4', 'R_P4_ritorno', 'D6: ritorno a 1 prima della memorizzazione (ex Q6)', ('DELTA', 4, 'press', 2, 20.0),
     [('ha', 14.0, 1), ('press', 20.0, 2), ('ha', 21.0, 1), ('ha', 38.0, 2)], 'giusto'),
    ('4', 'R_P4_ritorno', 'F6: ritorno a 0 con la ripetizione del comando, prima dei 16 s (ex Q6)',
     ('PDR', 1, 'card_u', 1, 26.1), [('ha', 26.0, 0), ('card', 26.1, 1), ('ha', 30.05, 0), ('ha', 74.0, 1)], 'giusto'),
    ('4', 'R_P4_ritorno', 'oggi: ritorno 8 s dopo la memorizzazione (ex Q6)', ('DELTA', 4, 'press', 2, 20.0),
     [('ha', 14.0, 1), ('press', 20.0, 2), ('ha', 32.0, 1), ('ha', 38.0, 2)], 'sbagliato'),
    ('4', 'R_P4_ritorno', 'oggi: nessun ritorno (ex Q6senza)', ('DELTA', 4, 'press', 2, 20.0),
     [('ha', 14.0, 1), ('press', 20.0, 2), ('ha', 38.0, 2)], 'sbagliato'),
    # punto 5, CODICE: Velocita' 0 nell'attesa letta all'avvio = velocita' in uso, niente rimando ne' riavvio
    ('5', 'R_P5_attesa', 'A27 N.B., E7: avvio da fermo, fine a 0', ('CO2', 2, 'press', 0, 15.0),
     [('press', 15.0, 0), ('ha', 18.0, 1), ('ha', 50.0, 0)], 'giusto'),
    ('5', 'R_P5_attesa', 'oggi: rimando dello 0 e riavvio (ex Q10)', ('CO2', 2, 'press', 0, 15.0),
     [('press', 15.0, 0), ('ha', 18.0, 1), ('ha', 26.0, 0), ('ha', 34.95, 1), ('ha', 50.0, 0)], 'sbagliato'),
    # punto 6, SOLO MODELLO: Velocita' 1 con la VMC gia' a 1 (Inquinanti partiti da 0) non cambia nulla
    ('6', 'R_P6_vel1', 'E6: a fine allerta Velocita\' 0 (ex Q4)', ('CO2', 0, 'card_u', 1, 30.0),
     [('ha', 18.0, 1), ('card', 30.0, 1), ('ha', 50.0, 0)], 'giusto'),
    ('6', 'R_P6_vel1', 'E6: la VMC resta a 1 a fine allerta', ('CO2', 0, 'card_u', 1, 30.0),
     [('ha', 18.0, 1), ('card', 30.0, 1)], 'sbagliato'),
    # punto 7, CODICE: Congelamento, tasto 0 premuto prima ed eseguito durante = velocita' in uso
    ('7', 'R_P7_cong', 'C6: a fine Congelamento la VMC resta ferma', ('CONG', 1, 'card_u', 0, 9.7),
     [('card', 9.7, 0), ('ha', 10.0, 0)], 'giusto'),
    ('7', 'R_P7_cong', 'oggi: a fine Congelamento torna la velocita\' di prima del tasto (ex Q5)',
     ('CONG', 1, 'card_u', 0, 9.7), [('card', 9.7, 0), ('ha', 10.0, 0), ('ha', 26.0, 1)], 'sbagliato'),
    # punto 8, CODICE: Velocita' 0 nello stesso istante dell'avvio con la VMC gia' in moto = scelta dopo l'avvio
    ('8', 'R_P8_zero', 'A27 N.B.: Umidita\' gia\' in moto, 0 memorizzato, VMC ferma', ('UMID', 5, 'card_u', 0, 38.0, 0.5, 6),
     [('card', 38.0, 0)], 'giusto'),
    ('8', 'R_P8_zero', 'oggi: l\'Umidita\' parte come da ferma (ex Q11)', ('UMID', 5, 'card_u', 0, 38.0, 0.5, 6),
     [('card', 38.0, 0), ('ha', 40.0, 6), ('ha', 86.0, 0)], 'sbagliato'),
    ('8', 'R_P8_zero', 'A27 N.B.: Inquinanti, VMC ferma e riavvio a 1 dopo 8 s', ('CO2', 2, 'card_u', 0, 18.0),
     [('card', 18.0, 0), ('ha', 26.0, 1), ('ha', 50.0, 0)], 'giusto'),
    ('8', 'R_P8_zero', 'oggi: Inquinanti avviati come da fermo dopo 2 s (ex Q11)', ('CO2', 2, 'card_u', 0, 18.0),
     [('card', 18.0, 0), ('ha', 20.0, 1), ('ha', 50.0, 0)], 'sbagliato'),
    ('8', 'R_P8_zero', 'ex Q1: VMC gia\' alla velocita\' di avvio, l\'Umidita\' riparte alla velocita\' di avvio',
     ('UMID', 3, 'card_u', 0, 38.0, 3.7, 3), [('card', 38.0, 0), ('ha', 43.0, 3), ('ha', 86.0, 0)], 'sbagliato'),
    # punto 9, SOLO MODELLO: velocita' dell'allerta nello stesso istante dell'avvio = velocita' in uso
    ('9', 'R_P9_avvio', 'A27 N.B.: a fine allerta resta la velocita\' del tasto (ex Q11)', ('DELTA', 4, 'card_u', 1, 14.0),
     [('card', 14.0, 1), ('ha', 16.0, 1), ('ha', 38.0, 1)], 'giusto'),
    ('9', 'R_P9_avvio', 'lettura «dopo l\'avvio» (fine alla velocita\' di prima) non piu\' ammessa',
     ('DELTA', 4, 'card_u', 1, 14.0), [('card', 14.0, 1), ('ha', 16.0, 1), ('ha', 38.0, 4)], 'sbagliato'),
    ('9', 'R_P9_avvio', 'Inquinanti da 0, Velocita\' 1 all\'avvio: resta 1 (ex Q4 a 18,0 s)', ('CO2', 0, 'card_u', 1, 18.0),
     [('card', 18.0, 1), ('ha', 18.0, 1)], 'giusto'),
    # punto 10, SOLO MODELLO: riavvio contato dal comando d'avvio
    ('10', 'R_P10_riavvio', 'A27: riavvio 8 s dopo il comando d\'avvio, 0,2 s prima che dal tasto (ex Q13)',
     ('VOC', 0, 'card_u', 0, 18.2, 3.7), [('ha', 18.0, 1), ('card', 18.2, 0), ('ha', 26.0, 1), ('ha', 50.0, 0)],
     'giusto'),
    # conferma C1: stesso decimo
    ('C1', 'R_C1_decimo', 'decisione 7: tasto 0 0,1 s prima della fine del Congelamento, vale il tasto',
     ('CONG', 1, 'card_u', 0, 25.9), [('ha', 10.0, 0), ('card', 25.9, 0), ('ha', 26.0, 1), ('ha', 30.0, 0)], 'giusto'),
    ('C1', 'R_C1_decimo', 'Congelamento: tasto 0 0,1 s prima, nello stesso istante (non cambia nulla)',
     ('CONG', 1, 'card_u', 0, 9.9), [('card', 9.9, 0), ('ha', 10.0, 0), ('ha', 26.0, 1)], 'giusto'),
    ('C1', 'R_C1_decimo', 'Congelamento: tasto 0 0,1 s prima, premuto prima (punto 7)', ('CONG', 1, 'card_u', 0, 9.9),
     [('card', 9.9, 0), ('ha', 10.0, 0)], 'giusto'),
    ('C1', 'R_C1_decimo', 'decisione 2: tasto 0 0,1 s prima dell\'avvio, vale come nello stesso istante',
     ('VOC', 0, 'card_u', 0, 17.9, 3.7),
     [('card', 17.9, 0), ('ha', 18.0, 1), ('ha', 26.9, 0), ('ha', 38.9, 1), ('ha', 50.0, 0)], 'giusto'),
    ('C1', 'R_C1_decimo', 'tasto 0 0,1 s prima dell\'avvio, premuto prima (punto 5)', ('VOC', 0, 'card_u', 0, 17.9, 3.7),
     [('card', 17.9, 0), ('ha', 18.0, 1), ('ha', 50.0, 0)], 'giusto'),
    ('C1', 'R_C1_decimo', 'tasto 0 0,2 s prima dell\'avvio: non nello stesso decimo', ('VOC', 0, 'card_u', 0, 17.8, 3.7),
     [('card', 17.8, 0), ('ha', 18.0, 1), ('ha', 26.9, 0), ('ha', 38.9, 1), ('ha', 50.0, 0)], 'sbagliato'),
    ('C1', 'R_C1_decimo', 'A28 N.B.: Velocita\' 1 0,1 s prima del rientro (Inquinanti da 0), nell\'attesa: resta',
     ('CO2', 0, 'card_u', 1, 41.9), [('ha', 18.0, 1), ('card', 41.9, 1)], 'giusto'),
    ('C1', 'R_C1_decimo', 'E6: lo stesso tasto durante l\'allerta (punto 6): a fine allerta Velocita\' 0',
     ('CO2', 0, 'card_u', 1, 41.9), [('ha', 18.0, 1), ('card', 41.9, 1), ('ha', 50.0, 0)], 'giusto'),
    ('C1', 'R_C1_decimo', 'E6: 0,2 s prima del rientro non e\' nello stesso decimo: a fine allerta Velocita\' 0',
     ('CO2', 0, 'card_u', 1, 41.8), [('ha', 18.0, 1), ('card', 41.8, 1)], 'sbagliato'),
    # conferma C3: scelta dall'App con la velocita' di un comando ancora in viaggio quando Home Assistant la legge
    ('C3', 'R_C3_persa', 'A27 N.B.: Velocita\' 0 dall\'App persa col comando 0 del Congelamento in viaggio',
     ('CONG', 1, 'press', 0, 9.5, 3.7), [('press', 9.5, 0), ('ha', 10.0, 0), ('ha', 26.0, 1)], 'giusto'),
]


@pytest.mark.parametrize('punto,regola,cella,c,azioni,atteso', PROPOSTE,
                         ids=[f'p{r[0]}-{i}' for i, r in enumerate(PROPOSTE)])
def test_proposte(punto, regola, cella, c, azioni, atteso):
    k = caso(*c)
    v = D.valuta(k, grezzo(k['s0'], k['L'], azioni, k['end']))
    assert v['esito'] == atteso, (punto, regola, cella, v['motivi'])
    assert regola in M.REGOLE


def test_nessun_da_decidere_per_i_punti_decisi():
    """Dopo le proposte del giro 2 restano solo Q2 e Q11 (velocita' diverse da 0 con Inquinanti/Umidita' e dalla
    velocita' dell'allerta): nessun'altra etichetta nel modello."""
    import re
    testo = (_CARTELLA / 'modello.py').read_text(encoding='utf-8')
    etichette = set(re.findall(r"amb\.append\('(Q\d+)'\)", testo))
    assert etichette == {'Q2', 'Q11'}


@pytest.mark.parametrize('regola,cella,c,azioni,atteso', RIGHE, ids=[f'{r[0]}-{i}' for i, r in enumerate(RIGHE)])
def test_regola(regola, cella, c, azioni, atteso):
    k = caso(*c)
    v = D.valuta(k, grezzo(k['s0'], k['L'], azioni, k['end']))
    assert v['esito'] == atteso, (regola, cella, v['motivi'])


def test_regole_hanno_cella():
    usate = {r[0] for r in RIGHE if r[0].startswith('R_')}
    assert usate <= set(M.REGOLE)
    for nome, (cella, testo) in M.REGOLE.items():
        assert cella and testo, nome


def test_conti_esatti():
    assert D.conta('A') == 1_303_540
    assert D.conta('B') == 529_956
    for k in [k for k, f in D._CONTI_PROPOSTI.items() if f is None]:   # classi solo proposte
        with pytest.raises(NotImplementedError):
            D.conta(k)


def test_elenca_deterministico_e_id():
    n = D.conta('A')
    for i in (0, 1, 1414, 1415, 19_809, 19_810, 654_321, n - 1):
        c = next(D.elenca('A', i, i + 1))
        assert c['n'] == i
        assert D.indice(c['id']) == i
        assert D.caso_da_id(c['id']) == c
    ids = [c['id'] for c in D.elenca('A', 500_000, 502_000)]
    assert len(set(ids)) == len(ids)


def test_scenario():
    c = caso('UMID', 0, 'press', 0, 38.0, 3.7, 6)
    s = D.scenario(c)
    assert s['id'] == c['id'] and s['end'] == c['end']
    assert ['latency', 3.7] in s['setup'] and ['press', 0] in s['setup']
    assert [38.0, ['press', 0]] in s['timeline']
    assert D.sottoclasse(c) == 'A/UMID/durante'
