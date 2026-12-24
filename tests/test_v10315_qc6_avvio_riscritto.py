"""10.3.15, giro 23 (agente g23-c): DQ6 di g22-d (rapporto del giro 22, par. 1 e par. 11 punto 1), la Velocità 1 scelta
subito dopo l'avvio degli Inquinanti partiti da Velocità 0, con un'allerta sopra.

Caso guida: ``Q|CO2|DELTA|s0|a2|L0.5|card_u|1|18.6|prima2e`` (tempi del punto prima2 della Classe Q). VMC ferma,
Inquinanti oltre soglia a 10 s, comando d'avvio della Velocità 1 a 18,0 s (eseguito a 18,5 s, letto a 18,95 s);
Velocità 1 dalla finestra Telecomando a 18,6 s, con la VMC già a 1: non cambia nulla (Foglio Logiche E6 e decisione Q4,
punto 6: «SCEGLIERE VELOCITA' 1 CON LA VMC GIA' A VELOCITA' 1 (ALLERTA PARTITA DA VELOCITA' 0) NON CAMBIA NULLA: A FINE
ALLERTA LA VMC TORNA A VELOCITA' 0»). La memoria degli 8 secondi (trigger «spia_velocita_1_inquinanti_co2_voc», 26,95 s)
lo vede: la variabile ``qc6_velocita_1_cambiata`` trova il comando d'avvio nel Registro Comandi e Scelte (ultimo comando
della Velocità 1 a 18,0 s, prima della scelta) ed è falsa. Poi il Δ Temp. (comando a 36 s), il ripristino della Velocità
1 a fine Δ Temp. (74 s) e la ripresa degli Inquinanti (82 s) mandano altri comandi della Velocità 1: il Registro tiene
solo l'ultimo e la memoria della ripresa (86 s) non trovava più il comando d'avvio; l'ultimo passaggio prima della
scelta diventava la Velocità 0 letta prima dell'avvio e la Velocità 1 una velocità cambiata (QC6 A): «Partenza e
Ritorno a Velocità 0» spenta e a fine Inquinanti la VMC restava a 1 invece di tornare a 0 (senza Δ Temp. 0, giusto).
Lo stesso con la VMC lenta (3,7 s), dove la prima memoria arriva solo dopo il Δ Temp.

Correzione (``vmc_master_automazione.txt``, variabile ``qc6_velocita_1_cambiata``): con l'ultimo comando della Velocità
1 del Registro mandato dopo la scelta, la scelta dopo l'avvio (non nello stesso decimo) e la prima velocità letta dopo
l'avvio = Velocità 1, il comando d'avvio della Velocità 1 è all'ora della spia «Partenza e Ritorno a Velocità 0»
(``avvio_riscritto``): ogni memoria vede la scelta come la prima (A27 N.B., C6/D6 «A FINE ALLERTA: RIPRISTINO DELLA
VELOCITA' IN USO»).

Modello della Classe Q (``modello_q.fine_a1``): la Velocità 1 scelta dopo il comando d'avvio degli Inquinanti partiti
da 0 e prima dei comandi di A2, con la VMC non ancora a 1 (comando d'avvio in viaggio o non ancora letto), non cambia
nulla, come nella Classe A (``modello._durante``, R_P6_vel1, anche con il comando dell'allerta in viaggio): prima il
modello della Classe Q la prendeva per QC6 A (velocità cambiata, fine 1) e dava sbagliato il codice con il Congelamento
sopra (fine 0, come senza allerta sopra) e giusto il codice con il Δ Temp. sopra (fine 1, il difetto qui sopra).

Prove con il modello reso da Home Assistant e dal codice tradotto della modalità nativa (devono dare lo stesso
risultato). Le prove «rilievo» falliscono sulla base 0d9aa0f e passano dopo; le prove «regola» passano prima e dopo.
"""

from __future__ import annotations

import json
import os
import sys
import time

import pytest
from homeassistant.core import HomeAssistant

from .test_b35_allerte import PARTENZA
from .test_v10312_rimando import _rendi
from .test_v10313_osservazioni import _passo
from .test_v10315_giro12_qc6_conferma import _metti
from .test_v10315_qc5_avvio_ripetuto import _stati

QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(QUI, '..', 'strumenti', 'verifica_completa'))
import dominio_q as DQ  # noqa: E402
import modello as M  # noqa: E402
import modello_q as MQ  # noqa: E402

# stato alla memoria della Velocità 1 (secondi dopo il comando d'avvio degli Inquinanti partiti da 0): scelta
# («codice|secondi|fonte»), ultime letture, ultimo comando della Velocità 1 nel Registro, comandi in viaggio, atteso
CASI = {
    # rilievo DQ6 (caso guida, memoria della ripresa a 86 s = 68 s dopo l'avvio): Velocità 1 dalla finestra Telecomando
    # 0,7 s dopo l'avvio, Velocità 1 letta 1,0 s dopo, ultimo comando della Velocità 1 = ripresa degli Inquinanti (64 s)
    "rilievo_ripresa_dopo_il_delta": ("00001|0.7|scheda", {"v0": -6.0, "v1": 1.0}, 64.0, "1.0|1@56.0|1@64.0",
                                      "False"),
    # rilievo: VMC lenta (3,7 s), Velocità 1 letta 4,0 s dopo l'avvio, prima memoria dopo il ripristino di fine Δ Temp.
    "rilievo_vmc_lenta": ("00001|0.7|scheda", {"v0": -6.0, "v1": 4.0}, 56.0, "4.0|1@48.0|1@56.0", "False"),
    # rilievo: scelta col comando d'avvio ancora in viaggio (0,2 s dopo l'avvio), letta dopo; Registro riscritto
    "rilievo_comando_d_avvio_in_viaggio": ("00001|0.2|scheda", {"v0": -6.0, "v1": 1.0}, 64.0, "1.0|1@64.0", "False"),
    # rilievo: subito dopo il comando della memoria degli 8 secondi (ultimo comando della Velocità 1 a 9,0 s)
    "rilievo_dopo_la_memoria": ("00001|0.7|scheda", {"v0": -6.0, "v1": 1.0}, 9.0, "1.0|1@0.7|1@9.0", "False"),
    # regola: il comando d'avvio è ancora l'ultimo della Velocità 1 nel Registro (prima memoria): come prima
    "regola_comando_d_avvio_nel_registro": ("00001|0.7|scheda", {"v0": -6.0, "v1": 1.0}, 0.0, "1.0|1@0.7", "False"),
    # regola: Velocità 1 letta prima della scelta: come prima
    "regola_velocita_1_letta_prima": ("00001|2.0|scheda", {"v0": -6.0, "v1": 1.0}, 64.0, "1.0|1@64.0", "False"),
    # regola: prima velocità letta dopo l'ora della spia = Velocità 0 (per esempio la spia riaccesa dal Congelamento,
    # che comanda la Velocità 0): niente comando d'avvio della Velocità 1 lì, velocità cambiata come prima
    "regola_zero_letto_dopo_la_spia": ("00001|0.5|scheda", {"v0": 0.1, "v1": 30.0}, 30.0, "1.0|1@30.0", "True"),
    # regola: un'altra velocità (3) letta dopo l'avvio e prima della scelta: velocità cambiata come prima
    "regola_altra_velocita_letta_dopo_l_avvio": ("00001|1.5|scheda", {"v0": -6.0, "v3": 0.4, "v1": 6.0}, 40.0,
                                                 "1.0|1@40.0", "True"),
    # regola: scelta nello stesso decimo dell'avvio (avvio_ripetuto del giro 18, Velocità 0 letta prima): come prima
    "regola_scelta_nello_stesso_decimo": ("00001|0.0|scheda", {"v0": -6.0, "v1": 1.0}, 64.0, "1.0|1@64.0", "True"),
}


@pytest.mark.parametrize("caso", list(CASI))
async def test_qc6_comando_d_avvio_riscritto(hass: HomeAssistant, caso: str) -> None:
    scelta, letture, comando_1, viaggio, atteso = CASI[caso]
    adesso = round(time.time(), 1) - 90
    _metti(hass, PARTENZA, "on", adesso)     # prima: lo stato «on» rimesso dopo non cambia l'ora del cambio
    for entita, stato in _stati(adesso, scelta, letture, comando_1, viaggio).items():
        _metti(hass, entita, stato)
    passo = _passo("Punto QC6")
    assert _rendi(hass, passo["variables"]["qc6_velocita_1_cambiata"], {"qc6": "A"}).strip() == atteso, caso


def test_rilievo_testo_della_variabile() -> None:
    """La variabile nuova e la frase del giro 23 nella descrizione del passo della QC6; nessun entity_id."""
    passo = _passo("Punto QC6")
    assert "avvio_riscritto" in passo["variables"]["qc6_velocita_1_cambiata"]
    alias = passo["alias"]
    assert ("o un altro comando della Velocità 1 mandato dopo la scelta (la memoria degli 8 secondi, il Δ Temp., il "
            "ripristino di fine allerta, la ripresa degli Inquinanti), se la prima velocità letta dopo l'avvio è la "
            "Velocità 1") in " ".join(alias.split())
    assert "input_boolean." not in alias and "vmc_master_" not in alias and " master" not in alias


# ------------------------------------------------------------------------------------------------ modello Classe Q

DQ6_BASE = json.loads(r"""{"id": "Q|CO2|DELTA|s0|a2|L0.5|card_u|1|18.6|prima2e", "log": [[18.0, "cmd", "0000001", "ha", 0], [18.5, "speed", 1, "cmd_ha", 0], [18.6, "cmd", "0000001", "user", 1], [19.1, "speed", 1, "cmd_user", 1], [26.95, "cmd", "0000001", "ha", 1], [27.45, "speed", 1, "cmd_ha", 1], [36.0, "cmd", "0000001", "ha", 1], [36.5, "speed", 1, "cmd_ha", 1], [40.05, "cmd", "0000001", "ha", 1], [40.55, "speed", 1, "cmd_ha", 1], [74.0, "cmd", "0000001", "ha", 1], [74.5, "speed", 1, "cmd_ha", 1], [82.0, "cmd", "0000001", "ha", 1], [82.5, "speed", 1, "cmd_ha", 1], [86.05, "cmd", "0000001", "ha", 1], [86.55, "speed", 1, "cmd_ha", 1], [114.0, "cmd", "0000001", "ha", 1], [114.5, "speed", 1, "cmd_ha", 1]], "raw": [[18.95, "00001"]], "seen": [[0.0, 0], [18.95, 1]], "snaps": {"s2_on": [1, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "Si", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s1_on": [1, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "Si", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s2_off": [1, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s1_off": [1, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento)", "ip": "ON-Line"}], "final": [1, true]}}""")

DQ6_DOPO = json.loads(r"""{"id": "Q|CO2|DELTA|s0|a2|L0.5|card_u|1|18.6|prima2e", "log": [[18.0, "cmd", "0000001", "ha", 0], [18.5, "speed", 1, "cmd_ha", 0], [18.6, "cmd", "0000001", "user", 1], [19.1, "speed", 1, "cmd_user", 1], [26.95, "cmd", "0000001", "ha", 1], [27.45, "speed", 1, "cmd_ha", 1], [36.0, "cmd", "0000001", "ha", 1], [36.5, "speed", 1, "cmd_ha", 1], [40.05, "cmd", "0000001", "ha", 1], [40.55, "speed", 1, "cmd_ha", 1], [74.0, "cmd", "0000001", "ha", 1], [74.5, "speed", 1, "cmd_ha", 1], [82.0, "cmd", "0000001", "ha", 1], [82.5, "speed", 1, "cmd_ha", 1], [86.05, "cmd", "0000001", "ha", 1], [86.55, "speed", 1, "cmd_ha", 1], [114.0, "cmd", "0000000", "ha", 1], [114.5, "speed", 0, "cmd_ha", 1]], "raw": [[18.95, "00001"], [115.0, "00000"]], "seen": [[0.0, 0], [18.95, 1], [115.0, 0]], "snaps": {"s2_on": [1, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "Si", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s1_on": [1, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "Si", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s2_off": [1, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s1_off": [1, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento)", "ip": "ON-Line"}], "final": [0, true]}}""")

DQ6_L37_BASE = json.loads(r"""{"id": "Q|CO2|DELTA|s0|a2|L3.7|card_u|1|19.0|avvio1e", "log": [[18.0, "cmd", "0000001", "ha", 0], [19.0, "cmd", "0000001", "user", 0], [21.7, "speed", 1, "cmd_ha", 0], [22.7, "speed", 1, "cmd_user", 1], [28.0, "cmd", "0000001", "ha", 1], [31.7, "speed", 1, "cmd_ha", 1], [32.05, "cmd", "0000001", "ha", 1], [35.75, "speed", 1, "cmd_ha", 1], [66.0, "cmd", "0000001", "ha", 1], [69.7, "speed", 1, "cmd_ha", 1], [74.0, "cmd", "0000001", "ha", 1], [77.7, "speed", 1, "cmd_ha", 1], [106.0, "cmd", "0000001", "ha", 1], [109.7, "speed", 1, "cmd_ha", 1]], "raw": [[22.0, "00001"]], "seen": [[0.0, 0], [22.0, 1]], "snaps": {"s2_on": [1, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "Si", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s1_on": [1, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "Si", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s2_off": [1, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s1_off": [1, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento)", "ip": "ON-Line"}], "final": [1, true]}}""")

DQ6_L37_DOPO = json.loads(r"""{"id": "Q|CO2|DELTA|s0|a2|L3.7|card_u|1|19.0|avvio1e", "log": [[18.0, "cmd", "0000001", "ha", 0], [19.0, "cmd", "0000001", "user", 0], [21.7, "speed", 1, "cmd_ha", 0], [22.7, "speed", 1, "cmd_user", 1], [28.0, "cmd", "0000001", "ha", 1], [31.7, "speed", 1, "cmd_ha", 1], [32.05, "cmd", "0000001", "ha", 1], [35.75, "speed", 1, "cmd_ha", 1], [66.0, "cmd", "0000001", "ha", 1], [69.7, "speed", 1, "cmd_ha", 1], [74.0, "cmd", "0000001", "ha", 1], [77.7, "speed", 1, "cmd_ha", 1], [106.0, "cmd", "0000000", "ha", 1], [109.7, "speed", 0, "cmd_ha", 1]], "raw": [[22.0, "00001"], [110.0, "00000"]], "seen": [[0.0, 0], [22.0, 1], [110.0, 0]], "snaps": {"s2_on": [1, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "Si", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s1_on": [1, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "Si", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s2_off": [1, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s1_off": [1, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento)", "ip": "ON-Line"}], "final": [0, true]}}""")

CONG_L37 = json.loads(r"""{"id": "Q|CO2|CONG|s0|a2|L3.7|card_u|1|19.0|avvio1e", "log": [[18.0, "cmd", "0000001", "ha", 0], [19.0, "cmd", "0000001", "user", 0], [21.7, "speed", 1, "cmd_ha", 0], [22.7, "speed", 1, "cmd_user", 1], [24.0, "cmd", "0000000", "ha", 1], [27.7, "speed", 0, "cmd_ha", 1], [54.0, "cmd", "0000001", "ha", 0], [57.7, "speed", 1, "cmd_ha", 0], [62.0, "cmd", "0000001", "ha", 1], [65.7, "speed", 1, "cmd_ha", 1], [66.05, "cmd", "0000001", "ha", 1], [69.75, "speed", 1, "cmd_ha", 1], [94.0, "cmd", "0000000", "ha", 1], [97.7, "speed", 0, "cmd_ha", 1]], "raw": [[22.0, "00001"], [28.0, "00000"], [58.0, "00001"], [98.0, "00000"]], "seen": [[0.0, 0], [22.0, 1], [28.0, 0], [58.0, 1], [98.0, 0]], "snaps": {"s2_on": [0, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "Si", "delta": "-", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s1_on": [0, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "Si", "delta": "-", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s2_off": [0, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Riscaldamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s1_off": [1, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Riscaldamento)", "ip": "ON-Line"}], "final": [0, true]}}""")


def _caso(id_caso: str) -> dict:
    """Caso della famiglia costruita per DQ6 (``…|avvio1e``: tempi della Classe Q; ``…|prima2e``: tempi del punto
    prima2, come la famiglia ``prima2e`` di g22-d) con la scelta a un istante qualsiasi."""
    p = id_caso.split('|')
    A1, A2, s0, L, f, c, t_c = p[1], p[2], int(p[3][1:]), float(p[5][1:]), p[6], int(p[7]), float(p[8])
    t1_on, _, t2_on, _, t2_off, _, t1_off, t1e = DQ.tempi(A1, A2, tardi=p[9] == 'prima2e')
    return dict(classe='Q', A=A1, A2=A2, s0=s0, avvio=DQ._avvio(A1, A2), L=L, punto=p[9], t_on=t1_on, t_off=t1_off,
                t2_on=t2_on, t2_off=t2_off, src=f, c=c, t_c=t_c, n=-1, id=id_caso,
                end=round(t1e + DQ.DOPO + DQ.CODA, 1))


GREZZI = {
    # (grezzo ridotto, esito atteso col modello di oggi)
    "dq6_base": (DQ6_BASE, "sbagliato"),             # fine 1 (difetto), attesa 0: già così col modello della base
    "dq6_dopo": (DQ6_DOPO, "giusto"),
    "dq6_vmc_lenta_base": (DQ6_L37_BASE, "sbagliato"),   # rilievo: col modello della base «giusto» (QC6 A, fine 1)
    "dq6_vmc_lenta_dopo": (DQ6_L37_DOPO, "giusto"),      # rilievo: col modello della base «sbagliato»
    "congelamento_vmc_lenta": (CONG_L37, "giusto"),      # rilievo: codice uguale prima e dopo (fine 0), modello della
                                                         # base «sbagliato» (QC6 A, fine 1)
}


@pytest.mark.parametrize("nome", list(GREZZI))
def test_modello_q_velocita_1_col_comando_d_avvio_in_viaggio(nome: str) -> None:
    grezzo, atteso = GREZZI[nome]
    v = MQ.valuta(_caso(grezzo["id"]), grezzo)
    assert v["esito"] == atteso, (nome, v)


class _Fatti:
    """La VMC ferma fino a ``arrivo`` (comando d'avvio della Velocità 1 in viaggio), poi a Velocità 1."""

    def __init__(self, arrivo: float) -> None:
        self.arrivo = arrivo

    def vel_a(self, t: float, prima: bool = False) -> int:
        return 1 if t > self.arrivo else 0


def test_modello_q_fine_a1() -> None:
    """``fine_a1``: Velocità 1 scelta dopo il comando d'avvio degli Inquinanti (18,0 s) con la VMC ancora ferma (VMC 3,7
    s): non cambia nulla, a fine Inquinanti Velocità 0; nello stesso istante del comando d'avvio (punto 9) e prima
    restano le due letture di QC6 come prima."""
    caso = _caso("Q|CO2|DELTA|s0|a2|L3.7|card_u|1|19.0|avvio1e")
    F = _Fatti(21.7)
    # senza il nome della regola: g23-m (finestra prima2 allargata) mette la stessa riga con «RQ_inq_a1_viaggio»
    for t in (19.0, 18.1):
        assert [x[:3] for x in MQ.fine_a1(caso, F, 1, True, 'prima', t, False)] == [(1, 0, [])], t
    for t in (18.0, 17.5):
        alt = MQ.fine_a1(caso, F, 1, True, 'prima', t, False)
        assert [x[1] for x in alt] == [1, 0] and alt[1][2] == ['QC6'], (t, alt)
    assert M.T_ON['CO2'] == 8.0 and DQ.tempi('CO2', 'DELTA')[1] == 18.0
