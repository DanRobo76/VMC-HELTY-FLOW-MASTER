"""Quattro scelte Q4 (giro Q4b, gruppo G3): modello della Classe T (modello_c), Umidità partita da Velocità 0, velocità X
(diversa da quella di avvio) in attesa di essere memorizzata e un'altra velocità scelta proprio allo scadere dei 4
secondi, poi la Velocità 0. Il codice 079dff6 non memorizza X e riporta la VMC alla velocità di avvio (riavvio), il
modello di 079dff6 ammetteva solo X memorizzata (VMC ferma): 66 casi della Classe T sbagliati, il codice non cambia.

(a) tasto della finestra Telecomando nello stesso decimo dello scadere (36 casi, es.
``T|UMID|s0|a6|L0.5|press|1|44.0|card_u|3|48.0|card_u|0|48.9``): conferma C1 «stesso istante» = stesso decimo
dell'orologio di Home Assistant (come R_C1_decimo per i comandi di avvio e di fine): il tasto può essere prima dello
scadere (X non memorizzata) o nello stesso istante (X memorizzata); regola nuova ``RC_c1_memoria`` (``_c1_memoria``),
solo con X conosciuta da Home Assistant nel decimo della scelta (lettura della scelta dall'App): con X un tasto letto
dopo, la VMC tiene X più di 4 s e X è memorizzata (``test_v10315_classe_c``,
``C|UMID|s0|a6|L0.5|card_u|3|44.0|card_u|0|49.0``).
Una correzione del codice (il tasto dello stesso decimo contato dopo lo scadere) è stata provata e scartata: 24 gemelli
giusti diventavano sbagliati (punto QC2 e la memoria della velocità di avvio confrontano l'ora del tasto con l'istante
della memoria).

(b) scelta dall'App letta 4 s dopo la lettura di X (30 casi, es.
``T|UMID|s0|a6|L0.5|press|1|44.0|press|3|48.0|card_u|0|48.1``): Foglio Logiche A21 «(CON UNA SCELTA DALL'APP ... I 4
SECONDI SI CONTANO DA QUANDO HOME ASSISTANT LA LEGGE: AL BORDO, ENTRO UN SECONDO, PUO' VALERE L'UNA O L'ALTRA COSA)» e
punto QC9 B, esteso da «la Velocità 0 dall'App» a ogni altra velocità dall'App letta da 4 a 5 s dopo la lettura di X;
regola del giro 12: ``T|UMID|s0|a6|L0.5|press|1|44.0|press|3|48.0|card_u|0|48.1`` (X memorizzata) e
``X|UMID|s0|a6|L0.5|press|1|44.0|press|3|47.9|card_u|0|48.1`` (X non memorizzata) hanno le stesse letture (1 a 44,0 s,
3 a 48,0 s, 0 a 48,95 s).

Le prove «rilievo» falliscono sul modello di 079dff6 e passano dopo; le prove «controllo» passano su tutti e due.
"""
from __future__ import annotations

import copy
import json

from .test_q1_modello_persa_dopo_la_scelta import D, _caso

# grezzi del codice 079dff6 (riavvio alla Notturna a 54,0 / 52,95 s, Velocità 0 a fine Umidità)
GREZZO_A = json.loads(r"""{"id": "T|UMID|s0|a6|L0.5|press|1|44.0|card_u|3|48.0|card_u|0|48.9", "log": [[38.0, "cmd", "0000006", "ha", 0], [38.5, "speed", 6, "cmd_ha", 0], [44.0, "speed", 1, "user", 6], [48.0, "cmd", "0000003", "user", 1], [48.5, "speed", 3, "cmd_user", 1], [48.9, "cmd", "0000000", "user", 3], [49.4, "speed", 0, "cmd_user", 3], [54.0, "cmd", "0000006", "ha", 0], [54.5, "speed", 6, "cmd_ha", 0], [86.0, "cmd", "0000000", "ha", 6], [86.5, "speed", 0, "cmd_ha", 6]], "raw": [[38.95, "00006"], [44.0, "00001"], [48.95, "00003"], [50.0, "00000"], [55.0, "00006"], [87.0, "00000"]], "seen": [[0.0, 0], [38.95, 6], [44.0, 1], [48.95, 3], [50.0, 0], [55.0, 6], [87.0, 0]], "snaps": {"final": [0, true]}}""")
GREZZO_B = json.loads(r"""{"id": "T|UMID|s0|a6|L0.5|press|1|44.0|press|3|48.0|card_u|0|48.1", "log": [[38.0, "cmd", "0000006", "ha", 0], [38.5, "speed", 6, "cmd_ha", 0], [44.0, "speed", 1, "user", 6], [48.0, "speed", 3, "user", 1], [48.1, "cmd", "0000000", "user", 3], [48.6, "speed", 0, "cmd_user", 3], [52.95, "cmd", "0000006", "ha", 0], [53.45, "speed", 6, "cmd_ha", 0], [86.0, "cmd", "0000000", "ha", 6], [86.5, "speed", 0, "cmd_ha", 6]], "raw": [[38.95, "00006"], [44.0, "00001"], [48.0, "00003"], [48.95, "00000"], [53.95, "00006"], [87.0, "00000"]], "seen": [[0.0, 0], [38.95, 6], [44.0, 1], [48.0, 3], [48.95, 0], [53.95, 6], [87.0, 0]], "snaps": {"final": [0, true]}}""")


def _esito(g: dict) -> str:
    return D.valuta(_caso(g['id']), g)['esito']


def _senza_riavvio(g: dict) -> dict:
    """La VMC resta ferma dopo la Velocità 0 (X memorizzata, la Velocità 0 memorizzata): niente riavvio né fine."""
    g = copy.deepcopy(g)
    g['log'] = [x for x in g['log'] if x[0] <= 50.5]
    g['raw'] = [x for x in g['raw'] if x[0] <= 50.0]
    g['seen'] = [x for x in g['seen'] if x[0] <= 50.0]
    return g


def _sposta(g: dict, da: float, a: float, ritocchi: dict[float, float]) -> dict:
    """La scelta di ``da`` secondi spostata ad ``a`` (id e righe di quell'ora); ``ritocchi`` = altre ore da spostare."""
    g = copy.deepcopy(g)
    ore = {da: a, **ritocchi}
    g['id'] = g['id'].replace(f'|{da}|', f'|{a}|')
    for k in ('log', 'raw', 'seen'):
        g[k] = [[ore.get(x[0], x[0]), *x[1:]] for x in g[k]]
    return g


# ------------------------------------------------------------------------- (a) tasto nello stesso decimo
def test_rilievo_tasto_nello_stesso_decimo_dello_scadere() -> None:
    """Il codice (X non memorizzata, riavvio alla Notturna) è ammesso (079dff6: sbagliato)."""
    assert _esito(GREZZO_A) == 'giusto'


def test_controllo_tasto_x_memorizzata() -> None:
    """X memorizzata e la VMC ferma resta ammessa."""
    assert _esito(_senza_riavvio(GREZZO_A)) == 'giusto'


def test_controllo_tasto_un_decimo_dopo_lo_scadere() -> None:
    """Tasto 3 a 48,1 s (decimo dopo lo scadere di 48,0 s): X è memorizzata e il riavvio resta sbagliato."""
    g = _sposta(GREZZO_A, 48.0, 48.1, {48.5: 48.6})
    assert _esito(g) == 'sbagliato'
    assert _esito(_senza_riavvio(g)) == 'giusto'


def test_controllo_tasto_prima_dello_scadere() -> None:
    """Tasto 3 a 47,9 s (prima dello scadere): X non è memorizzata, il riavvio è giusto come prima."""
    g = _sposta(GREZZO_A, 48.0, 47.9, {48.5: 48.4})
    assert _esito(g) == 'giusto'


# ----------------------------------------------------------------------- (b) App letta al bordo dei 4 s
def test_rilievo_app_letta_4_secondi_dopo() -> None:
    """Il codice (X non memorizzata, riavvio alla Notturna) è ammesso (079dff6: sbagliato)."""
    assert _esito(GREZZO_B) == 'giusto'


def test_controllo_app_x_memorizzata() -> None:
    assert _esito(_senza_riavvio(GREZZO_B)) == 'giusto'


def test_controllo_app_letta_5_secondi_dopo() -> None:
    """App 3 letta a 49,0 s (5 s dopo la lettura di X: fuori dal bordo), tasto 0 a 49,1 s: X è memorizzata e il
    riavvio resta sbagliato."""
    g = _sposta(GREZZO_B, 48.0, 49.0, {48.1: 49.1, 48.6: 49.6, 48.95: 49.95})
    g['id'] = g['id'].replace('|48.1', '|49.1')
    assert _esito(g) == 'sbagliato'
    assert _esito(_senza_riavvio(g)) == 'giusto'


def test_controllo_finale_diverso() -> None:
    """Un finale fuori dalle due risposte resta sbagliato."""
    for g in (GREZZO_A, GREZZO_B):
        x = copy.deepcopy(g)
        x['snaps'] = {'final': [6, True]}
        assert _esito(x) == 'sbagliato'
