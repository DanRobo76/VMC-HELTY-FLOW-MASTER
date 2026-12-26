"""Quattro scelte Q1 (F4): modello della Classe T (modello_c), scelta dall'App persa dopo l'ultima scelta che cambia
qualcosa.

Foglio Logiche A27 N.B. «UNA VELOCITA' SCELTA DALL'APP AIR GUARD O DAL TELECOMANDO DELLA VMC ... VA PERSA SOLO SE DURA
MENO DI UN SECONDO»: la scelta dall'App persa (cancellata entro un secondo dal tasto o dal comando arrivato dopo) non
cambia la VMC, ma fino alla sua cancellazione la VMC è a quella velocità e Home Assistant la vede solo se la legge. Il
modello mette sullo stato una protezione dalla scelta persa (``max(perse)``); la scelta precedente nell'ordine vero (un
tasto premuto prima, eseguito dopo) era trattata dopo e sostituiva la protezione con la sua: la combinazione «finale e
velocità prima del rientro» del codice non era fra quelle ammesse (sbagliato COMB). Ora la protezione resta se la scelta
persa è più recente dell'istante vero dell'ultima scelta che ha fissato ``t_ult`` (``Stato.t_vera``).

Grezzi veri del simulatore (primo campione a quattro scelte, codice 97403c4), ridotti alle voci che il modello legge:
- ``X|CO2|s3|a2|L0.5|card_u|0|24.0|card_u|6|34.2|card_u|6|41.7|press|3|41.9``: tasto 6 a 41,7 s, App 3 a 41,9 (persa:
  il tasto arriva a 42,2), finale 6;
- ``X|CO2|s3|a2|L0.5|press|0|24.0|press|6|34.3|press|3|41.5|card_u|1|41.7``: App 3 a 41,5, tasto 1 a 41,7, finale 0;
- ``X|UMID|s0|a6|L0.5|card_u|1|44.0|card_u|6|47.2|press|0|54.9|press|6|58.8``: finale 1.

Le prove «rilievo» falliscono sul modello di 97403c4 (sbagliato COMB) e passano dopo; le prove «controllo» passano su
tutti e due (il finale che il modello ammetteva resta ammesso, un finale diverso resta sbagliato).
"""
from __future__ import annotations

import copy
import os
import sys

import pytest

QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(QUI, '..', 'strumenti', 'verifica_completa'))
import dominio as D  # noqa: E402
import dominio_c as DC  # noqa: E402
import dominio_t as DT  # noqa: E402

GREZZI = {
    "inquinanti_tasto_6_app_3": {"id": "X|CO2|s3|a2|L0.5|card_u|0|24.0|card_u|6|34.2|card_u|6|41.7|press|3|41.9", "log": [[24.0, "cmd", "0000000", "user", 3], [24.5, "speed", 0, "cmd_user", 3], [34.0, "cmd", "0000001", "ha", 0], [34.2, "cmd", "0000006", "user", 0], [34.5, "speed", 1, "cmd_ha", 0], [34.7, "speed", 6, "cmd_user", 1], [41.7, "cmd", "0000006", "user", 6], [41.9, "speed", 3, "user", 6], [42.2, "speed", 6, "cmd_user", 3], [50.0, "cmd", "0000006", "ha", 6], [50.5, "speed", 6, "cmd_ha", 6]], "raw": [[26.0, "00000"], [35.0, "00006"]], "seen": [[0.0, 3], [26.0, 0], [35.0, 6]], "snaps": {"final": [6, True]}},  # noqa: E501
    "inquinanti_app_3_tasto_1": {"id": "X|CO2|s3|a2|L0.5|press|0|24.0|press|6|34.3|press|3|41.5|card_u|1|41.7", "log": [[24.0, "speed", 0, "user", 3], [34.0, "cmd", "0000001", "ha", 0], [34.3, "speed", 6, "user", 0], [34.5, "speed", 1, "cmd_ha", 6], [41.5, "speed", 3, "user", 1], [41.7, "cmd", "0000001", "user", 3], [42.2, "speed", 1, "cmd_user", 3], [43.0, "cmd", "0000001", "ha", 1], [43.5, "speed", 1, "cmd_ha", 1], [50.0, "cmd", "0000000", "ha", 1], [50.5, "speed", 0, "cmd_ha", 1]], "raw": [[26.0, "00000"], [35.0, "00001"], [51.0, "00000"]], "seen": [[0.0, 3], [26.0, 0], [35.0, 1], [51.0, 0]], "snaps": {"final": [0, True]}},  # noqa: E501
    "umidita_app_0_app_6": {"id": "X|UMID|s0|a6|L0.5|card_u|1|44.0|card_u|6|47.2|press|0|54.9|press|6|58.8", "log": [[38.0, "cmd", "0000006", "ha", 0], [38.5, "speed", 6, "cmd_ha", 0], [44.0, "cmd", "0000001", "user", 6], [44.5, "speed", 1, "cmd_user", 6], [47.2, "cmd", "0000006", "user", 1], [47.7, "speed", 6, "cmd_user", 1], [54.9, "speed", 0, "user", 6], [58.8, "speed", 6, "user", 0], [86.0, "cmd", "0000001", "ha", 6], [86.5, "speed", 1, "cmd_ha", 6]], "raw": [[38.95, "00006"], [45.0, "00001"], [48.95, "00006"], [87.0, "00001"]], "seen": [[0.0, 0], [38.95, 6], [45.0, 1], [48.95, 6], [87.0, 1]], "snaps": {"final": [1, True]}},  # noqa: E501
}
# finale che il modello di 97403c4 ammetteva già, e un finale che resta sbagliato
GIA_AMMESSO = {"inquinanti_tasto_6_app_3": 3, "inquinanti_app_3_tasto_1": 1, "umidita_app_0_app_6": 0}
SBAGLIATO = {"inquinanti_tasto_6_app_3": 1, "inquinanti_app_3_tasto_1": 6, "umidita_app_0_app_6": 3}


def _caso(id_caso: str) -> dict:
    """Caso del campione a quattro scelte dall'id «X|A|s0|a<avvio>|L<L>|f1|c1|t1|...» (come la sonda del campione)."""
    p = id_caso.split('|')
    A, s0, L = p[1], int(p[2][1:]), float(p[4][1:])
    n = (len(p) - 5) // 3
    sc = [(round(float(p[7 + 3 * k]), 1), p[5 + 3 * k], int(p[6 + 3 * k])) for k in range(n)]
    t_on, _t_a, t_off, t_e = DC.tempi(A)
    av = int(p[3][1:]) if A == 'UMID' and p[3][1:].isdigit() else DC._avvio(A)
    x = dict(classe='T', A=A, s0=s0, avvio=av, L=L, punto='durante', t_on=t_on, t_off=t_off,
             scelte=[[t, f, c] for t, f, c in sc])
    for k in range(3):
        suf = '' if k == 0 else str(k + 1)
        t, f, c = sc[k] if k < len(sc) else (None, None, None)
        x['src' + suf], x['c' + suf], x['t_c' + suf] = f, c, t
    x['id'] = id_caso
    x['end'] = round(max(t_e, sc[-1][0]) + DT.DOPO + DT.CODA, 1)
    x['n'] = -1
    return x


def _esito(nome: str, finale: int | None = None) -> str:
    g = copy.deepcopy(GREZZI[nome])
    if finale is not None:
        g['snaps'] = {'final': [finale, True]}
    return D.valuta(_caso(g['id']), g)['esito']


@pytest.mark.parametrize("nome", list(GREZZI))
def test_rilievo_finale_del_codice(nome: str) -> None:
    """Il finale del codice (velocità persa per meno di un secondo dopo l'ultima scelta) è giusto (su 97403c4
    sbagliato COMB)."""
    assert _esito(nome) == 'giusto', nome


@pytest.mark.parametrize("nome", list(GREZZI))
def test_controllo_finale_gia_ammesso(nome: str) -> None:
    assert _esito(nome, GIA_AMMESSO[nome]) == 'giusto', nome


@pytest.mark.parametrize("nome", list(GREZZI))
def test_controllo_finale_sbagliato(nome: str) -> None:
    assert _esito(nome, SBAGLIATO[nome]) != 'giusto', nome
