"""10.3.15, giro 22 (agente g22-r): le righe dell'oracolo corretto di g20-v nell'oracolo del simulatore
(``strumenti/simulatore/oracle.py`` e ``analyze.py``), con la correzione di questo giro (g21-q §6 punto 5).

Righe di g20-v (giro 20, §2.3 del suo rapporto): D6 (Δ Temp.: la Velocità 1 scelta non cambia la memoria), A21
(Umidità partita da 0: la velocità di avvio scelta non cambia nulla), decisione 14 (Umidità finita durante il Δ Temp. o
il Congelamento: finisce dopo, con la sua attesa, e la velocità di avvio scelta non resta). Con l'oracolo di prima i
vicini di S1 ``V|UMIDA+DELTA|N|0|L|A1@{115,117,120}`` e ``V|UMIDA+DELTA|O|0|{F,L}|A2@{305,307,309}`` (9 dei 220 di
g19-s1) risultavano sbagliati pur essendo come il Foglio.

Correzione del giro 22: la riga A21 / decisione 14 di g20-v valeva anche per l'Umidità salita con il Congelamento o il
Δ Temp. già in corso (16 scenari ``P|CONG+UMIDA/UMIDS|{O,N}|0|{F,L}|A2`` e ``P|DELTA+UMIDA/UMIDS|{O,N}|0|{F,L}|A2``: per
la copia di g20-v finale 0, per il codice e l'oracolo di prima 2). Per il Foglio quell'Umidità non scatta (A21 N.B. «SE
... E' GIA' IN CORSO UN'ALTRA ALLERTA, E POI SALE L'UMIDITA', L'ALLERTA UMIDITA' NON SCATTA»; modello del Foglio, Classe
B, ``modello_b._umid_dopo``: parte, TIMING 28, quando non sono più presenti allerte): la Velocità 2 scelta dall'App
durante il Congelamento o il Δ Temp. è una scelta durante quell'allerta (C6, D6) e torna alla sua fine; l'Umidità, se
ancora alta, parte dopo da quella velocità e a fine Umidità torna lì (A21 «LA LOGICA UMIDITA' MEMORIZZA SUBITO LA
VELOCITA' IN USO»). Finale 2: il codice è giusto, la copia di g20-v no. Nell'oracolo la riga vale solo se l'Umidità è
partita prima del Δ Temp. / Congelamento (``umid_sotto``).

Le prove usano i grezzi veri ridotti (comandi, letture, eventi, istantanee) di quattro scenari: i due V falliscono con
l'oracolo di prima (base b0b7e38) e passano dopo; i due P passano con tutte e due (e fallivano con la copia di g20-v).
"""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

SIMULATORE = Path(__file__).resolve().parents[1] / "strumenti" / "simulatore"

# grezzi ridotti: g21-q (famiglia P, codice di g21-q) e g19-s1 (vicini V, codice ad45ef2); final e c300 = [velocità, ON-Line]
CASI = {
    'P|CONG+UMIDA|O|0|F|A2': {'meta': {'fam': 'P', 's0': 0, 'vmc': 'F', 'alerts': [['CONG', 10, 210], ['UMIDA', 110, 310]], 'presses': [[150, 2]]}, 'log': [[10.0, 'cmd', '0000000', 'ha', 0], [10.5, 'speed', 0, 'cmd_ha', 0], [150.0, 'speed', 2, 'user', 0], [153.95, 'cmd', '0000000', 'ha', 2], [154.45, 'speed', 0, 'cmd_ha', 2], [210.0, 'cmd', '0000002', 'ha', 0], [210.5, 'speed', 2, 'cmd_ha', 0], [238.0, 'cmd', '0000002', 'ha', 2], [238.5, 'speed', 2, 'cmd_ha', 2], [338.0, 'cmd', '0000002', 'ha', 2], [338.5, 'speed', 2, 'cmd_ha', 2]], 'seen': [[0.0, 0], [153.95, 2], [154.95, 0], [211.0, 2]], 'events': [[150.0, 'press', 2]], 'final': [2, True], 'c300': [2, True]},
    'P|DELTA+UMIDA|N|0|L|A2': {'meta': {'fam': 'P', 's0': 0, 'vmc': 'L', 'alerts': [['DELTA', 10, 310], ['UMIDA', 110, 210]], 'presses': [[150, 2]]}, 'log': [[14.0, 'cmd', '0000001', 'ha', 0], [18.05, 'cmd', '0000001', 'ha', 0], [20.0, 'speed', 1, 'cmd_ha', 0], [24.05, 'speed', 1, 'cmd_ha', 1], [24.05, 'cmd', '0000001', 'ha', 1], [30.05, 'speed', 1, 'cmd_ha', 1], [150.0, 'speed', 2, 'user', 1], [157.95, 'cmd', '0000001', 'ha', 2], [162.0, 'cmd', '0000001', 'ha', 2], [163.95, 'speed', 1, 'cmd_ha', 2], [167.95, 'cmd', '0000001', 'ha', 1], [168.0, 'speed', 1, 'cmd_ha', 1], [173.95, 'speed', 1, 'cmd_ha', 1], [314.0, 'cmd', '0000002', 'ha', 1], [318.05, 'cmd', '0000002', 'ha', 1], [320.0, 'speed', 2, 'cmd_ha', 1], [324.05, 'speed', 2, 'cmd_ha', 2]], 'seen': [[0.0, 0], [20.05, 1], [153.95, 2], [163.95, 1], [320.05, 2]], 'events': [[150.0, 'press', 2]], 'final': [2, True], 'c300': [1, True]},
    'V|UMIDA+DELTA|O|0|F|A2@305': {'meta': {'fam': 'V', 's0': 0, 'vmc': 'F', 'alerts': [['UMIDA', 10, 210], ['DELTA', 110, 310]], 'presses': [[305, 2]]}, 'log': [[38.0, 'cmd', '0000002', 'ha', 0], [38.5, 'speed', 2, 'cmd_ha', 0], [114.0, 'cmd', '0000001', 'ha', 2], [114.5, 'speed', 1, 'cmd_ha', 2], [119.0, 'cmd', '0000001', 'ha', 1], [119.5, 'speed', 1, 'cmd_ha', 1], [305.0, 'speed', 2, 'user', 1], [342.0, 'cmd', '0000000', 'ha', 2], [342.5, 'speed', 0, 'cmd_ha', 2]], 'seen': [[0.0, 0], [38.95, 2], [115.0, 1], [308.95, 2], [343.0, 0]], 'events': [[305.0, 'press', 2]], 'final': [0, True], 'c300': [1, True]},
    'V|UMIDA+DELTA|N|0|L|A1@115': {'meta': {'fam': 'V', 's0': 0, 'vmc': 'L', 'alerts': [['UMIDA', 10, 310], ['DELTA', 110, 210]], 'presses': [[115, 1]]}, 'log': [[38.0, 'cmd', '0000002', 'ha', 0], [43.05, 'cmd', '0000002', 'ha', 0], [44.0, 'speed', 2, 'cmd_ha', 0], [49.05, 'speed', 2, 'cmd_ha', 2], [114.0, 'cmd', '0000001', 'ha', 2], [115.0, 'speed', 1, 'user', 2], [119.0, 'cmd', '0000001', 'ha', 1], [120.0, 'speed', 1, 'cmd_ha', 1], [125.0, 'speed', 1, 'cmd_ha', 1], [214.0, 'cmd', '0000002', 'ha', 1], [218.05, 'cmd', '0000002', 'ha', 1], [220.0, 'speed', 2, 'cmd_ha', 1], [224.05, 'speed', 2, 'cmd_ha', 2], [338.0, 'cmd', '0000000', 'ha', 2], [343.05, 'cmd', '0000000', 'ha', 2], [344.0, 'speed', 0, 'cmd_ha', 2], [349.05, 'speed', 0, 'cmd_ha', 0]], 'seen': [[0.0, 0], [44.05, 2], [115.0, 1], [220.05, 2], [344.05, 0]], 'events': [[115.0, 'press', 1]], 'final': [0, True], 'c300': [2, True]},
}


def _analyze():
    if str(SIMULATORE) not in sys.path:
        sys.path.insert(0, str(SIMULATORE))
    import analyze  # noqa: PLC0415 (oracolo del simulatore, fuori dal package)
    return analyze


def _errori(caso: str) -> list:
    d = CASI[caso]
    sc = {"meta": d["meta"], "end": 460, "checks": [[300, "c300"]]}
    res = {"log": d["log"], "seen": d["seen"], "events": d["events"],
           "snaps": {"c300": d["c300"] + [{}], "final": d["final"]}}
    return _analyze().check(sc, res)


@pytest.mark.parametrize("caso", ["V|UMIDA+DELTA|O|0|F|A2@305", "V|UMIDA+DELTA|N|0|L|A1@115"])
def test_rilievo_righe_di_g20v_nell_oracolo(caso: str) -> None:
    """A21 / decisione 14 (finale 0) e D6 (a 300 s la Velocità 2 scelta prima della Velocità 1): come il Foglio."""
    assert _errori(caso) == []


@pytest.mark.parametrize("caso", ["P|CONG+UMIDA|O|0|F|A2", "P|DELTA+UMIDA|N|0|L|A2"])
def test_regola_umidita_salita_durante_l_allerta(caso: str) -> None:
    """Umidità salita con il Congelamento / Δ Temp. in corso (non scatta): la Velocità 2 scelta resta, finale 2."""
    assert _errori(caso) == []
    analyze = _analyze()
    d = CASI[caso]
    res = {"log": d["log"], "seen": d["seen"], "events": d["events"]}
    assert 2 in analyze.expected(d["meta"], res, 460)


def test_rilievo_testo_delle_righe() -> None:
    """Le righe sono nell'oracolo del repository, con la cella del Foglio."""
    oracolo = (SIMULATORE / "oracle.py").read_text(encoding="utf-8")
    assert "s.umid_sotto = False" in oracolo and "and not st.umid_sotto and a in ('DELTA', 'CONG')" in oracolo
    assert "L'ALLERTA UMIDITA' NON SCATTA" in oracolo
    assert "and not st.umid_sotto:" in (SIMULATORE / "analyze.py").read_text(encoding="utf-8")
