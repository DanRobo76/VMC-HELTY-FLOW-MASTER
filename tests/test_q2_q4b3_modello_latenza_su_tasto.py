"""Quattro scelte Q2 (Q4B-3): modello della Classe T (modello_c), regola RC_latenza_tasto. Home Assistant misura il tempo
della VMC su una scelta dall'App uguale a un comando dell'automazione in viaggio (A27 N.B. «... PUO' ESSERE PRESA PER
L'ARRIVO DI QUEL COMANDO»): con quel tempo (troppo corto) il Registro giudica già eseguito un tasto della finestra
Telecomando ancora in viaggio, e il suo arrivo vero, letto dopo, è per Home Assistant una scelta nuova dall'App. Con le
stesse letture il tasto può essere arrivato davvero prima (decisione D1, QC13 B esteso): Home Assistant non distingue,
valgono le due (funzione ``arrivi_tasto_latenza``).

Foglio Logiche A27 N.B. «UNA VELOCITA' SCELTA DALL'APP AIR GUARD O DAL TELECOMANDO DELLA VMC UGUALE A QUELLA DI UN
COMANDO DELL'AUTOMAZIONE MANDATO PRIMA DI UN'ALTRA SCELTA DALL'APP PUO' ESSERE PRESA PER L'ARRIVO DI QUEL COMANDO: PUO'
RESTARE LA SCELTA O ESSERE RIMANDATA LA SCELTA DI PRIMA» e «SE UN TASTO DELLA FINESTRA TELECOMANDO E UNA VELOCITA'
SCELTA DALL'APP ... ARRIVANO A MENO DI 5 SECONDI L'UNO DALL'ALTRA ... PUO' RESTARE L'UNO O L'ALTRA».

Caso del secondo campione a quattro scelte (codice d7242df):
``X|CO2|s3|a2|L3.7|press|0|24.0|press|1|34.4|card_u|0|38.8|press|6|40.1``: App 1 a 34,4 s letta a 35,0 s, 1,0 s dopo il
comando 1 del riavvio (tempo della VMC 1,0 s), tasto 0 a 38,8 s, App 6 a 40,1 s letta a 41,0 s, arrivo del tasto 0
(42,5 s) letto a 43,95 s: finale 0, sbagliato con il modello di d7242df (ammetteva solo 6).

La prova «rilievo» fallisce sul modello di d7242df e passa dopo; le prove «controllo» passano su tutti e due.
"""
from __future__ import annotations

import copy
import json

from .test_q1_modello_persa_dopo_la_scelta import D, _caso

GREZZO = json.loads(r"""{"id": "X|CO2|s3|a2|L3.7|press|0|24.0|press|1|34.4|card_u|0|38.8|press|6|40.1", "log": [[24.0, "speed", 0, "user", 3], [34.0, "cmd", "0000001", "ha", 0], [34.4, "speed", 1, "user", 0], [37.7, "speed", 1, "cmd_ha", 1], [38.8, "cmd", "0000000", "user", 1], [40.1, "speed", 6, "user", 1], [42.5, "speed", 0, "cmd_user", 6], [50.0, "cmd", "0000000", "ha", 0], [53.7, "speed", 0, "cmd_ha", 0]], "raw": [[26.0, "00000"], [35.0, "00001"], [41.0, "00006"], [43.95, "00000"]], "seen": [[0.0, 3], [26.0, 0], [35.0, 1], [41.0, 6], [43.95, 0]], "snaps": {"final": [0, true]}}""")


def _esito(finale: int | None = None) -> str:
    g = copy.deepcopy(GREZZO)
    if finale is not None:
        g['snaps'] = {'final': [finale, True]}
    return D.valuta(_caso(g['id']), g)['esito']


def test_rilievo_arrivo_del_tasto_come_scelta_nuova() -> None:
    """Il finale del codice (Velocità 0, l'arrivo del tasto preso per una scelta nuova) è ammesso (su d7242df
    sbagliato)."""
    assert _esito() == 'giusto'


def test_controllo_ultima_scelta() -> None:
    """La Velocità 6 dall'App (ultima scelta, il tasto arrivato prima) resta ammessa."""
    assert _esito(6) == 'giusto'


def test_controllo_finale_diverso() -> None:
    assert _esito(1) == 'sbagliato'
