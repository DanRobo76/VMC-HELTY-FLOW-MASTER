"""Quattro scelte Q2 (D3, opzione A): modello della Classe T (modello_c). Inquinanti, Velocità 0 scelta dall'App (o
dal telecomando della VMC) dopo un tasto della finestra Telecomando di un'altra velocità eseguito e mai letto: Home
Assistant la rilegge a 0 allo scadere dell'attesa del riavvio (o a una rilettura che la segue ogni 2 s aspettando il
tasto) e non la vede mai come un cambio. Il modello ammette anche quell'istante (regola RC_rilettura0, funzione
``rilettura_zero``; Q4B-1: anche con il tasto premuto prima della lettura della Velocità 0 ed eseguito dopo) oltre al
momento vero della scelta: Home Assistant non distingue, valgono le due. Lo stesso per un tasto della Velocità 0 di
nuovo (``_noto``: la lettura del tasto anche solo quella prima che la VMC cambi di nuovo velocità; prima valeva solo la
prima lettura della sua velocità anche molto dopo, la fine dell'allerta: valgono le due).

Foglio Logiche A27 N.B. «UNA VELOCITA' SCELTA DALL'APP AIR GUARD O DAL TELECOMANDO DELLA VMC CONTA DAL MOMENTO IN CUI E'
SCELTA, ANCHE SE HOME ASSISTANT LA LEGGE DOPO»; F6 «GLI INQUINANTI LA RIAVVIANO A VELOCITA' 1 DOPO 8 SECONDI».

Grezzi del simulatore (gemelli D3 del giro Q2, codice con il riavvio contato dalla rilettura): finale 0, sbagliato con il
modello di d7242df (ammetteva solo il riavvio contato dal momento vero, finale 1).

Le prove «rilievo» falliscono sul modello di d7242df e passano dopo; le prove «controllo» passano su tutti e due (il
finale del momento vero resta ammesso, un finale diverso resta sbagliato).
"""
from __future__ import annotations

import copy
import json

import pytest

from .test_q1_modello_persa_dopo_la_scelta import D, _caso

GREZZI = {
    # Velocità 0 dall'App a 32,0 s dopo il tasto 3 di 29,5 s (eseguito a 30,0 s, mai letto): rilettura a 33,0 s
    "app_0_dopo_il_tasto_3": json.loads(r"""{"id": "X|CO2|s0|a2|L0.5|card_u|0|24.0|card_u|3|29.5|press|0|32.0|card_u|1|41.2", "log": [[18.0, "cmd", "0000001", "ha", 0], [18.5, "speed", 1, "cmd_ha", 0], [24.0, "cmd", "0000000", "user", 1], [24.5, "speed", 0, "cmd_user", 1], [29.5, "cmd", "0000003", "user", 0], [30.0, "speed", 3, "cmd_user", 0], [32.0, "speed", 0, "user", 3], [41.0, "cmd", "0000001", "ha", 0], [41.2, "cmd", "0000001", "user", 0], [41.5, "speed", 1, "cmd_ha", 0], [41.7, "speed", 1, "cmd_user", 1], [50.0, "cmd", "0000000", "ha", 1], [50.5, "speed", 0, "cmd_ha", 1]], "raw": [[18.95, "00001"], [25.0, "00000"], [42.0, "00001"], [51.0, "00000"]], "seen": [[0.0, 0], [18.95, 1], [25.0, 0], [42.0, 1], [51.0, 0]], "snaps": {"final": [0, true]}}"""),
    "app_0_dopo_il_tasto_6": json.loads(r"""{"id": "X|CO2|s0|a2|L0.5|card_u|0|24.0|card_u|6|28.6|press|0|30.5|card_u|1|41.6", "log": [[18.0, "cmd", "0000001", "ha", 0], [18.5, "speed", 1, "cmd_ha", 0], [24.0, "cmd", "0000000", "user", 1], [24.5, "speed", 0, "cmd_user", 1], [28.6, "cmd", "0000006", "user", 0], [29.1, "speed", 6, "cmd_user", 0], [30.5, "speed", 0, "user", 6], [41.0, "cmd", "0000001", "ha", 0], [41.5, "speed", 1, "cmd_ha", 0], [41.6, "cmd", "0000001", "user", 1], [42.1, "speed", 1, "cmd_user", 1], [50.0, "cmd", "0000000", "ha", 1], [50.5, "speed", 0, "cmd_ha", 1]], "raw": [[18.95, "00001"], [25.0, "00000"], [42.0, "00001"], [51.0, "00000"]], "seen": [[0.0, 0], [18.95, 1], [25.0, 0], [42.0, 1], [51.0, 0]], "snaps": {"final": [0, true]}}"""),
    # tasto 0 di nuovo dopo il tasto 3 mai letto (_noto)
    "tasto_0_dopo_il_tasto_3": json.loads(r"""{"id": "X|CO2|s0|a2|L0.5|card_u|0|24.0|card_u|3|28.6|card_u|0|32.0|card_u|1|41.6", "log": [[18.0, "cmd", "0000001", "ha", 0], [18.5, "speed", 1, "cmd_ha", 0], [24.0, "cmd", "0000000", "user", 1], [24.5, "speed", 0, "cmd_user", 1], [28.6, "cmd", "0000003", "user", 0], [29.1, "speed", 3, "cmd_user", 0], [32.0, "cmd", "0000000", "user", 3], [32.5, "speed", 0, "cmd_user", 3], [41.0, "cmd", "0000001", "ha", 0], [41.5, "speed", 1, "cmd_ha", 0], [41.6, "cmd", "0000001", "user", 1], [42.1, "speed", 1, "cmd_user", 1], [50.0, "cmd", "0000000", "ha", 1], [50.5, "speed", 0, "cmd_ha", 1]], "raw": [[18.95, "00001"], [25.0, "00000"], [42.0, "00001"], [51.0, "00000"]], "seen": [[0.0, 0], [18.95, 1], [25.0, 0], [42.0, 1], [51.0, 0]], "snaps": {"final": [0, true]}}"""),
    "tasto_0_dopo_il_tasto_3_app_0_prima": json.loads(r"""{"id": "X|CO2|s0|a2|L0.5|press|0|24.3|card_u|3|28.6|card_u|0|31.5|card_u|1|41.2", "log": [[18.0, "cmd", "0000001", "ha", 0], [18.5, "speed", 1, "cmd_ha", 0], [24.3, "speed", 0, "user", 1], [28.6, "cmd", "0000003", "user", 0], [29.1, "speed", 3, "cmd_user", 0], [31.5, "cmd", "0000000", "user", 3], [32.0, "speed", 0, "cmd_user", 3], [40.5, "cmd", "0000001", "ha", 0], [41.0, "speed", 1, "cmd_ha", 0], [41.2, "cmd", "0000001", "user", 1], [41.7, "speed", 1, "cmd_user", 1], [49.5, "cmd", "0000001", "ha", 1], [50.0, "speed", 1, "cmd_ha", 1], [50.0, "cmd", "0000000", "ha", 1], [50.5, "speed", 0, "cmd_ha", 1]], "raw": [[18.95, "00001"], [25.0, "00000"], [41.5, "00001"], [51.0, "00000"]], "seen": [[0.0, 0], [18.95, 1], [25.0, 0], [41.5, 1], [51.0, 0]], "snaps": {"final": [0, true]}}"""),
}


def _esito(g: dict, finale: int | None = None) -> str:
    g = copy.deepcopy(g)
    if finale is not None:
        g['snaps'] = {'final': [finale, True]}
    return D.valuta(_caso(g['id']), g)['esito']


@pytest.mark.parametrize("nome", list(GREZZI))
def test_rilievo_riavvio_dalla_rilettura(nome: str) -> None:
    """Il finale del codice (riavvio dalla rilettura, il tasto 1 trova la VMC già a 1) è ammesso (su d7242df
    sbagliato)."""
    assert _esito(GREZZI[nome]) == 'giusto', nome


@pytest.mark.parametrize("nome", list(GREZZI))
def test_controllo_momento_vero(nome: str) -> None:
    """Il finale del riavvio contato dal momento vero (Velocità 1) resta ammesso."""
    assert _esito(GREZZI[nome], 1) == 'giusto', nome


@pytest.mark.parametrize("nome", list(GREZZI))
def test_controllo_finale_diverso(nome: str) -> None:
    assert _esito(GREZZI[nome], 3) == 'sbagliato', nome

# Grezzi della non regressione del giro Q1 (codice d7242df), giusti con il modello di d7242df: un tasto eseguito e superato
# da un altro cambio prima di una lettura della sua velocità; la prima lettura della sua velocità è molto dopo (fine
# dell'allerta). Per Home Assistant il tasto resta in viaggio fino a quella lettura oppure è noto dall'esecuzione: non
# distingue, valgono le due (prevedi con tutti e due gli istanti di _noto)
GREZZI_TASTO_SUPERATO = {
    "tasto_3_superato_dall_app_1": json.loads(r"""{"id": "X|CO2|s0|a2|L0.5|card_u|3|24.0|press|1|25.0|press|1|25.9|press|1|26.1", "log": [[18.0, "cmd", "0000001", "ha", 0], [18.5, "speed", 1, "cmd_ha", 0], [24.0, "cmd", "0000003", "user", 1], [24.5, "speed", 3, "cmd_user", 1], [25.0, "speed", 1, "user", 3], [25.9, "speed", 1, "user", 1], [26.1, "speed", 1, "user", 1], [32.95, "cmd", "0000001", "ha", 1], [33.45, "speed", 1, "cmd_ha", 1], [50.0, "cmd", "0000003", "ha", 1], [50.5, "speed", 3, "cmd_ha", 1]], "raw": [[18.95, "00001"], [51.0, "00003"]], "seen": [[0.0, 0], [18.95, 1], [51.0, 3]], "snaps": {"final": [3, true]}}"""),
    "tasti_3_e_6_superati_dall_app_1": json.loads(r"""{"id": "X|CO2|s0|a2|L0.5|press|0|24.0|card_u|3|31.0|card_u|6|31.1|press|1|31.6", "log": [[18.0, "cmd", "0000001", "ha", 0], [18.5, "speed", 1, "cmd_ha", 0], [24.0, "speed", 0, "user", 1], [31.0, "cmd", "0000003", "user", 0], [31.1, "cmd", "0000006", "user", 0], [31.5, "speed", 3, "cmd_user", 0], [31.6, "speed", 6, "cmd_user", 3], [31.6, "speed", 1, "user", 6], [40.0, "cmd", "0000001", "ha", 1], [40.5, "speed", 1, "cmd_ha", 1], [50.0, "cmd", "0000006", "ha", 1], [50.5, "speed", 6, "cmd_ha", 1]], "raw": [[18.95, "00001"], [24.0, "00000"], [32.0, "00001"], [51.0, "00006"]], "seen": [[0.0, 0], [18.95, 1], [24.0, 0], [32.0, 1], [51.0, 6]], "snaps": {"final": [6, true]}}"""),
}


@pytest.mark.parametrize("nome", list(GREZZI_TASTO_SUPERATO))
def test_controllo_tasto_superato_prima_della_lettura(nome: str) -> None:
    """La lettura del codice resta ammessa (anche il solo istante dell'esecuzione del tasto la toglieva)."""
    assert _esito(GREZZI_TASTO_SUPERATO[nome]) == 'giusto', nome
