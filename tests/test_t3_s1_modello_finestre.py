"""Tre scelte T3 (s1): finestre del modello della Classe T (modello_c) allineate al Registro Comandi e Scelte.

QC11 (C, deciso il 24-12-2026), Foglio 25-12 A27 N.B. «UNA VELOCITA' SCELTA DALL'APP AIR GUARD O DAL TELECOMANDO DELLA
VMC UGUALE A QUELLA DI UN COMANDO DELL'AUTOMAZIONE MANDATO PRIMA DI UN'ALTRA SCELTA DALL'APP PUO' ESSERE PRESA PER
L'ARRIVO DI QUEL COMANDO: PUO' RESTARE LA SCELTA O ESSERE RIMANDATA LA SCELTA DI PRIMA».

Caso T|CO2|s3|a2|L0.5|card_u|0|24.0|press|6|34.6|press|1|40.2 (grezzo vero del simulatore, codice 63f3831, ridotto alle
voci che il modello legge): Inquinanti riavviati da Velocità 0, comando 1 di riavvio a 34,0 (la VMC lo esegue a 34,5),
Velocità 6 dall'App a 34,6 (letta a 35,0), Velocità 1 dall'App a 40,2 (letta a 41,0, 7,0 s dopo il comando 1). Per il
Registro il comando 1 è ancora in viaggio (latenza misurata su un tasto, «2.0t»: regola degli 8 secondi della variabile
«spiegata»): la lettura della Velocità 1 è il suo arrivo e il Rimando della Scelta rimanda la 6 (finale 6). Il modello
ammetteva l'arrivo solo entro 6 s dall'invio (sbagliato FIN); ora la finestra è quella del Registro: giusto.

QC13 (B), A27 N.B. «... O LA STESSA VELOCITA' DI UN COMANDO DELL'AUTOMAZIONE O DI UN TASTO DELLA FINESTRA TELECOMANDO
ANCORA IN VIAGGIO»: con la latenza non nota un tasto mai letto è in viaggio per Home Assistant fino a 13 s dall'invio,
salvo un'altra velocità letta almeno 8 s dopo l'invio (prima 8 s).

Sul modello di 91fcca6 falliscono le prove «rilievo»; passano le prove «controllo».
"""
from __future__ import annotations

import copy
import os
import sys

QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(QUI, '..', 'strumenti', 'verifica_completa'))
import dominio_t as DT  # noqa: E402
import modello as M  # noqa: E402
import modello_c as MC  # noqa: E402

QC11_7_0 = {"id": "T|CO2|s3|a2|L0.5|card_u|0|24.0|press|6|34.6|press|1|40.2", "log": [[24.0, "cmd", "0000000", "user", 3], [24.5, "speed", 0, "cmd_user", 3], [34.0, "cmd", "0000001", "ha", 0], [34.5, "speed", 1, "cmd_ha", 0], [34.6, "speed", 6, "user", 1], [40.2, "speed", 1, "user", 6], [42.0, "cmd", "0000006", "ha", 1], [42.5, "speed", 6, "cmd_ha", 1]], "raw": [[26.0, "00000"], [35.0, "00006"], [41.0, "00001"], [43.0, "00006"]], "seen": [[0.0, 3], [26.0, 0], [35.0, 6], [41.0, 1], [43.0, 6]], "snaps": {"final": [6, True]}}


def _esito(grezzo: dict) -> str:
    return DT.valuta(DT.caso_da_id(grezzo['id']), copy.deepcopy(grezzo))['esito']


def test_rilievo_qc11_arrivo_dopo_7_secondi() -> None:
    """La Velocità 1 letta 7,0 s dopo il comando 1 può essere presa per il suo arrivo (su 91fcca6 sbagliato)."""
    assert _esito(QC11_7_0) == 'giusto'


def test_controllo_qc11_finale_1() -> None:
    """La scelta che resta (finale 1, nessun rimando) è giusta come prima."""
    g = copy.deepcopy(QC11_7_0)
    g['log'] = [x for x in g['log'] if x[0] < 41.9]
    g['raw'] = [x for x in g['raw'] if x[0] < 42.0]
    g['seen'] = [x for x in g['seen'] if x[0] < 42.0]
    g['snaps'] = {'final': [1, True]}
    assert _esito(g) == 'giusto'


def _fatti_tasto(t_scelta: float, letture: list) -> tuple:
    """Inquinanti a 3 senza comandi (latenza non nota): tasto 0 a 24,0 eseguito a 24,5 e mai letto, poi le letture."""
    caso = {'L': 0.5, 's0': 3}
    g = {'log': [[24.0, 'cmd', '0000000', 'user', 3], [24.5, 'speed', 0, 'cmd_user', 3], [26.0, 'speed', 1, 'user', 0],
                 [t_scelta, 'speed', 0, 'user', 1]],
         'raw': letture, 'seen': [[0.0, 3]] + [[t, int(v)] for t, v in letture], 'snaps': {'final': [0, True]}}
    return caso, M.Fatti(g, caso['s0'])


def test_rilievo_qc13_tasto_in_viaggio_fino_a_13_secondi() -> None:
    """La Velocità 0 scelta 9,5 s dopo il tasto 0 (letta a 34,0), con la Velocità 1 letta a 26,5 (prima degli 8 s):
    per Home Assistant il tasto 0 è ancora in viaggio (su 91fcca6 no)."""
    caso, F = _fatti_tasto(33.5, [[26.5, '00001'], [34.0, '00000']])
    assert 0 in MC._tasti_in_viaggio(F, 34.0, caso['L'])


def test_controllo_qc13_altra_velocita_letta_dopo_8_secondi() -> None:
    """Con la Velocità 1 letta a 32,5 (8,5 s dopo il tasto) la VMC l'aveva già eseguito: non è in viaggio, come prima."""
    caso, F = _fatti_tasto(33.5, [[32.5, '00001'], [34.0, '00000']])
    assert 0 not in MC._tasti_in_viaggio(F, 34.0, caso['L'])


def test_controllo_qc13_dopo_13_secondi() -> None:
    """Letta 13 s o più dopo il tasto: non è in viaggio, come prima."""
    caso, F = _fatti_tasto(36.5, [[26.5, '00001'], [37.0, '00000']])
    assert 0 not in MC._tasti_in_viaggio(F, 37.0, caso['L'])
