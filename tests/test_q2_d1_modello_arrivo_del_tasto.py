"""Quattro scelte Q2 (D1, decisione del rapporto Q1, opzione B): modello della Classe T (modello_c), QC13 = B esteso.
Dopo la scelta dall'App presa per l'arrivo del tasto della finestra Telecomando (QC13 = B), il vero arrivo del tasto,
letto dopo, può valere come scelta nuova (regola RC_arrivo_tasto in modello_c, estensione di QC13 in
modello_scelte.SCELTE).

Foglio Logiche A27 N.B. «UNA VELOCITA' SCELTA DALL'APP AIR GUARD O DAL TELECOMANDO DELLA VMC UGUALE A QUELLA DI UN
COMANDO DELL'AUTOMAZIONE MANDATO PRIMA DI UN'ALTRA SCELTA DALL'APP PUO' ESSERE PRESA PER L'ARRIVO DI QUEL COMANDO: PUO'
RESTARE LA SCELTA O ESSERE RIMANDATA LA SCELTA DI PRIMA» e «SE UN TASTO DELLA FINESTRA TELECOMANDO E UNA VELOCITA'
SCELTA DALL'APP ... ARRIVANO A MENO DI 5 SECONDI L'UNO DALL'ALTRA, SENZA CHE HOME ASSISTANT LEGGA LA VELOCITA' FRA I
DUE, HOME ASSISTANT NON PUO' SAPERE QUALE E' STATO SCELTO PER ULTIMO: PUO' RESTARE L'UNO O L'ALTRA».

Gemelli del giro Q1 (codice d7242df, finale 3, atteso 1 con il modello di d7242df), per esempio
``X|UMID|s3|a6|L3.7|press|0|44.0|card_u|3|53.4|press|3|53.9|press|1|54.8``: tempo della VMC mai misurato, l'App 3
letta 0,55 s dopo il tasto 3 presa per il suo arrivo, poi l'App 1, poi il vero arrivo del tasto a 57,1 s, letto a
58,0 s, come una scelta dall'App 3 nuova. Le letture sono quelle del caso
``X|UMID|s3|a6|L0.5|press|0|44.0|card_u|3|53.5|press|1|54.5|press|3|57.1`` (tasto arrivato davvero a 54,0 s, App 3
vera a 57,1 s, atteso 3): nessun codice può dare 1 nel primo e 3 nel secondo.

Le prove «rilievo» falliscono sul modello di d7242df (sbagliato) e passano dopo; le prove «controllo» passano su tutti e
due (il gemello resta giusto, un finale diverso resta sbagliato).
"""
from __future__ import annotations

import copy
import json

import pytest

from .test_q1_modello_persa_dopo_la_scelta import D, _caso

GREZZI = {
    "tasto_3_app_3_app_1_a": json.loads(r"""{"id": "X|UMID|s3|a6|L3.7|press|0|44.0|card_u|3|53.4|press|3|53.9|press|1|54.8", "log": [[38.0, "cmd", "0000003", "ha", 3], [41.7, "speed", 3, "cmd_ha", 3], [44.0, "speed", 0, "user", 3], [50.0, "cmd", "0000000", "ha", 0], [53.4, "cmd", "0000003", "user", 0], [53.7, "speed", 0, "cmd_ha", 0], [53.9, "speed", 3, "user", 0], [54.8, "speed", 1, "user", 3], [57.1, "speed", 3, "cmd_user", 1], [62.0, "cmd", "0000003", "ha", 3], [65.7, "speed", 3, "cmd_ha", 3], [86.0, "cmd", "0000003", "ha", 3], [89.7, "speed", 3, "cmd_ha", 3]], "raw": [[44.0, "00000"], [53.95, "00003"], [55.0, "00001"], [58.0, "00003"]], "seen": [[0.0, 3], [44.0, 0], [53.95, 3], [55.0, 1], [58.0, 3]], "snaps": {"final": [3, true]}}"""),
    "tasto_3_app_3_app_1_b": json.loads(r"""{"id": "X|UMID|s3|a6|L3.7|press|0|44.0|card_u|3|53.4|press|3|54.0|press|1|54.5", "log": [[38.0, "cmd", "0000003", "ha", 3], [41.7, "speed", 3, "cmd_ha", 3], [44.0, "speed", 0, "user", 3], [50.0, "cmd", "0000000", "ha", 0], [53.4, "cmd", "0000003", "user", 0], [53.7, "speed", 0, "cmd_ha", 0], [54.0, "speed", 3, "user", 0], [54.5, "speed", 1, "user", 3], [57.1, "speed", 3, "cmd_user", 1], [62.0, "cmd", "0000003", "ha", 3], [65.7, "speed", 3, "cmd_ha", 3], [86.0, "cmd", "0000003", "ha", 3], [89.7, "speed", 3, "cmd_ha", 3]], "raw": [[44.0, "00000"], [54.0, "00003"], [55.0, "00001"], [58.0, "00003"]], "seen": [[0.0, 3], [44.0, 0], [54.0, 3], [55.0, 1], [58.0, 3]], "snaps": {"final": [3, true]}}"""),
}
GEMELLO = json.loads(r"""{"id": "X|UMID|s3|a6|L0.5|press|0|44.0|card_u|3|53.5|press|1|54.5|press|3|57.1", "log": [[38.0, "cmd", "0000003", "ha", 3], [38.5, "speed", 3, "cmd_ha", 3], [44.0, "speed", 0, "user", 3], [50.0, "cmd", "0000000", "ha", 0], [50.5, "speed", 0, "cmd_ha", 0], [53.5, "cmd", "0000003", "user", 0], [54.0, "speed", 3, "cmd_user", 0], [54.5, "speed", 1, "user", 3], [57.1, "speed", 3, "user", 1], [62.0, "cmd", "0000003", "ha", 3], [62.5, "speed", 3, "cmd_ha", 3], [86.0, "cmd", "0000003", "ha", 3], [86.5, "speed", 3, "cmd_ha", 3]], "raw": [[44.0, "00000"], [54.0, "00003"], [55.0, "00001"], [58.0, "00003"]], "seen": [[0.0, 3], [44.0, 0], [54.0, 3], [55.0, 1], [58.0, 3]], "snaps": {"final": [3, true]}}""")


def _esito(g: dict, finale: int | None = None) -> str:
    g = copy.deepcopy(g)
    if finale is not None:
        g['snaps'] = {'final': [finale, True]}
    return D.valuta(_caso(g['id']), g)['esito']


@pytest.mark.parametrize("nome", list(GREZZI))
def test_rilievo_arrivo_del_tasto_come_scelta_nuova(nome: str) -> None:
    """Il finale del codice (la Velocità 3 dell'arrivo del tasto) è ammesso (su d7242df sbagliato)."""
    assert _esito(GREZZI[nome]) == 'giusto', nome


@pytest.mark.parametrize("nome", list(GREZZI))
def test_controllo_finale_diverso(nome: str) -> None:
    """La Velocità 0 (né la scelta, né l'arrivo del tasto) resta sbagliata."""
    assert _esito(GREZZI[nome], 0) == 'sbagliato', nome


def test_controllo_gemello_con_le_stesse_letture() -> None:
    """Il caso con le stesse letture e il tasto arrivato davvero subito resta giusto (finale 3)."""
    assert _esito(GEMELLO) == 'giusto'
