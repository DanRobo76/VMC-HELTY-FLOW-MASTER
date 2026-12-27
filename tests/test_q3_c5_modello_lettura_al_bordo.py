"""Quattro scelte Q3 (C5): modello della Classe T (modello_c), punto QC7 (``_qc7_coppia``). Un tasto della finestra
Telecomando e una scelta dall'App senza una lettura di Home Assistant fra i due: l'ordine vero non è visibile e valgono
le due. Una lettura certa (ogni secondo dopo un comando dell'automazione) che cade a 0,05 s esatti dal tasto ha la stessa
ora al decimo nel Registro Comandi e Scelte e non separa i due; il modello la contava «in mezzo» per un errore di
virgola mobile (54.9 + 0.05 = 54.949999999999996 < 54.95) e ammetteva solo l'App.

Foglio Logiche A27 N.B. «SE UN TASTO DELLA FINESTRA TELECOMANDO E UNA VELOCITA' SCELTA DALL'APP AIR GUARD O DAL
TELECOMANDO DELLA VMC ARRIVANO A MENO DI 5 SECONDI L'UNO DALL'ALTRA, SENZA CHE HOME ASSISTANT LEGGA LA VELOCITA' FRA I
DUE, HOME ASSISTANT NON PUO' SAPERE QUALE E' STATO SCELTO PER ULTIMO: PUO' RESTARE L'UNO O L'ALTRA» (QC7 C).

Caso del terzo campione a quattro scelte (codice e2b5fa7):
``X|UMID|s0|a6|L3.7|card_u|1|44.0|press|0|48.8|card_u|1|54.9|press|3|55.2``: riavvio a 6 a 52,95 s (letture ogni secondo
fino a 59,95 s), tasto 1 a 54,9 s, App 3 a 55,2 s letta a 55,95 s, lettura certa a 54,95 s (Velocità 0): il codice
finisce a 1 (il tasto è l'ultima scelta), il modello di e2b5fa7 ammetteva solo 3.

Stessa classe con un cambio letto (gemello ``X|UMID|s0|a6|L3.7|card_u|1|44.0|press|0|48.8|card_u|1|56.9|press|3|57.2``):
l'arrivo del riavvio letto a 56,95 s (Velocità Notturna) ha nel Registro la stessa ora al decimo del tasto 1 delle 56,9 s
(«…68.0» tutti e due): Home Assistant non sa se è prima o dopo il tasto e valgono le due (regola del giro 12); il modello
di e2b5fa7 contava ogni cambio letto fra i due e ammetteva solo l'App 3.

Stessa classe nel caso C1 del campione (``X|CO2|s0|a2|L3.7|card_u|0|24.0|card_u|1|27.1|card_u|3|28.9|press|1|33.9``):
la lettura della Velocità 0 alle 28,95 s ha nel Registro la stessa ora al decimo del tasto 3 delle 28,9 s («…40.0»),
l'App 1 delle 33,9 s è letta alle 33,95 s (5,0 s dopo il tasto, meno di 5,15 s): l'ordine del tasto 3 e dell'App 1 non
si vede e valgono le due; il codice di e2b5fa7 finisce a 3 (il tasto rimandato), il modello di e2b5fa7 ammetteva solo 1.

Le prove «rilievo» falliscono sul modello di e2b5fa7 e passano dopo; le prove «controllo» passano su tutti e due.
"""
from __future__ import annotations

import copy
import json

from .test_q1_modello_persa_dopo_la_scelta import D, _caso

GREZZO = json.loads(r"""{"id": "X|UMID|s0|a6|L3.7|card_u|1|44.0|press|0|48.8|card_u|1|54.9|press|3|55.2", "log": [[38.0, "cmd", "0000006", "ha", 0], [41.7, "speed", 6, "cmd_ha", 0], [44.0, "cmd", "0000001", "user", 6], [47.7, "speed", 1, "cmd_user", 6], [48.8, "speed", 0, "user", 1], [52.95, "cmd", "0000006", "ha", 0], [54.9, "cmd", "0000001", "user", 0], [55.2, "speed", 3, "user", 0], [56.65, "speed", 6, "cmd_ha", 3], [58.6, "speed", 1, "cmd_user", 6], [62.95, "cmd", "0000001", "ha", 1], [66.65, "speed", 1, "cmd_ha", 1], [86.0, "cmd", "0000001", "ha", 1], [89.7, "speed", 1, "cmd_ha", 1]], "raw": [[42.0, "00006"], [48.0, "00001"], [48.95, "00000"], [55.95, "00003"], [56.95, "00006"], [58.95, "00001"]], "seen": [[0.0, 0], [42.0, 6], [48.0, 1], [48.95, 0], [55.95, 3], [56.95, 6], [58.95, 1]], "snaps": {"final": [1, true]}}""")


def _esito(finale: int | None = None, id_caso: str | None = None) -> str:
    g = copy.deepcopy(GREZZO)
    if finale is not None:
        g['snaps'] = {'final': [finale, True]}
    return D.valuta(_caso(id_caso or g['id']), g)['esito']


def test_rilievo_tasto_ultima_scelta_con_la_lettura_al_bordo() -> None:
    """Il finale del codice (Velocità 1, il tasto per ultimo) è ammesso: la lettura delle 54,95 non è fra i due (su
    e2b5fa7 sbagliato)."""
    assert _esito() == 'giusto'


def test_controllo_app_ultima_scelta() -> None:
    """La Velocità 3 dall'App (ultima scelta) resta ammessa."""
    assert _esito(3) == 'giusto'


def test_controllo_finale_diverso() -> None:
    assert _esito(6) == 'sbagliato'


def test_controllo_lettura_davvero_in_mezzo() -> None:
    """Tasto 0,1 s prima (54,8 s): la lettura delle 54,95 cade 0,15 s dopo il tasto, è fra i due e l'ordine si vede (il
    tasto prima dell'App): l'ultima scelta è la Velocità 3 dall'App e il finale 1 resta sbagliato, come prima."""
    id_caso = 'X|UMID|s0|a6|L3.7|card_u|1|44.0|press|0|48.8|card_u|1|54.8|press|3|55.2'
    g = copy.deepcopy(GREZZO)
    g['id'] = id_caso
    g['log'] = [[54.8, *x[1:]] if x[0] == 54.9 else x for x in g['log']]
    assert D.valuta(_caso(id_caso), g)['esito'] == 'sbagliato'


GREZZO_CAMBIO = json.loads(r"""{"id": "X|UMID|s0|a6|L3.7|card_u|1|44.0|press|0|48.8|card_u|1|56.9|press|3|57.2", "log": [[38.0, "cmd", "0000006", "ha", 0], [41.7, "speed", 6, "cmd_ha", 0], [44.0, "cmd", "0000001", "user", 6], [47.7, "speed", 1, "cmd_user", 6], [48.8, "speed", 0, "user", 1], [52.95, "cmd", "0000006", "ha", 0], [56.65, "speed", 6, "cmd_ha", 0], [56.9, "cmd", "0000001", "user", 6], [57.2, "speed", 3, "user", 6], [60.6, "speed", 1, "cmd_user", 3], [65.9, "cmd", "0000001", "ha", 1], [69.6, "speed", 1, "cmd_ha", 1], [86.0, "cmd", "0000001", "ha", 1], [89.7, "speed", 1, "cmd_ha", 1]], "raw": [[42.0, "00006"], [48.0, "00001"], [48.95, "00000"], [56.95, "00006"], [57.95, "00003"], [61.9, "00001"]], "seen": [[0.0, 0], [42.0, 6], [48.0, 1], [48.95, 0], [56.95, 6], [57.95, 3], [61.9, 1]], "snaps": {"final": [1, true]}}""")


def _esito_cambio(finale: int, sposta: float = 0.0) -> str:
    """Il gemello con un cambio letto a 0,05 s dal tasto; ``sposta`` anticipa il tasto (s)."""
    g = copy.deepcopy(GREZZO_CAMBIO)
    g['snaps'] = {'final': [finale, True]}
    if sposta:
        t_k = round(56.9 - sposta, 1)
        g['id'] = g['id'].replace('|56.9|', f'|{t_k}|')
        g['log'] = [[t_k, *x[1:]] if x[0] == 56.9 else x for x in g['log']]
    return D.valuta(_caso(g['id']), g)['esito']


def test_rilievo_cambio_letto_al_bordo_del_tasto() -> None:
    """Il finale del codice (Velocità 1, il tasto per ultimo) è ammesso (su e2b5fa7 sbagliato)."""
    assert _esito_cambio(1) == 'giusto'


def test_controllo_cambio_letto_app_ultima_scelta() -> None:
    assert _esito_cambio(3) == 'giusto'
    assert _esito_cambio(6) == 'sbagliato'


def test_controllo_cambio_letto_davvero_in_mezzo() -> None:
    """Tasto 0,1 s prima (56,8 s): il cambio letto alle 56,95 è 0,15 s dopo il tasto, l'ordine si vede e il finale 1
    resta sbagliato, come prima."""
    assert _esito_cambio(1, 0.1) == 'sbagliato'


GREZZO_C1 = json.loads(r"""{"id": "X|CO2|s0|a2|L3.7|card_u|0|24.0|card_u|1|27.1|card_u|3|28.9|press|1|33.9", "log": [[18.0, "cmd", "0000001", "ha", 0], [21.7, "speed", 1, "cmd_ha", 0], [24.0, "cmd", "0000000", "user", 1], [27.1, "cmd", "0000001", "user", 1], [27.7, "speed", 0, "cmd_user", 1], [28.9, "cmd", "0000003", "user", 0], [30.8, "speed", 1, "cmd_user", 0], [32.6, "speed", 3, "cmd_user", 1], [33.9, "speed", 1, "user", 3], [41.95, "cmd", "0000001", "ha", 1], [45.65, "speed", 1, "cmd_ha", 1], [50.0, "cmd", "0000003", "ha", 1], [53.7, "speed", 3, "cmd_ha", 1]], "raw": [[22.0, "00001"], [28.95, "00000"], [33.95, "00001"], [53.95, "00003"]], "seen": [[0.0, 0], [22.0, 1], [28.95, 0], [33.95, 1], [53.95, 3]], "snaps": {"final": [3, true]}}""")


def _esito_c1(finale: int) -> str:
    g = copy.deepcopy(GREZZO_C1)
    g['snaps'] = {'final': [finale, True]}
    return D.valuta(_caso(g['id']), g)['esito']


def test_rilievo_c1_tasto_rimandato_con_la_lettura_al_bordo() -> None:
    """Il finale del codice di e2b5fa7 (Velocità 3, il tasto) è ammesso (su e2b5fa7 sbagliato)."""
    assert _esito_c1(3) == 'giusto'


def test_controllo_c1_app_ultima_scelta() -> None:
    assert _esito_c1(1) == 'giusto'
    assert _esito_c1(0) == 'sbagliato'
