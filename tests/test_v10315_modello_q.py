"""Giro 20 (g20-q, 22-12-2026): Classe Q del controllo completo, due allerte e una scelta durante la seconda.

La situazione di S1 della simulazione completa (Umidita' partita da 0, Δ Temp. sopra, velocita' di avvio scelta dall'App
durante il Δ Temp.: a fine Umidita' la VMC deve tornare a 0, A21 «LA STESSA VELOCITA' DI AVVIO NON CAMBIA NULLA», A27
«FANNO ECCEZIONE CONGELAMENTO E Δ TEMP., CHE IMPONGONO COMUNQUE LA LORO VELOCITA'») non era nel controllo completo: la
Classe B ha due allerte senza scelte, le Classi A e C una sola allerta. Qui: il dominio (dominio_q.py: 6 coppie, s0,
VMC, fonte, velocita', 21 istanti intorno a ogni punto di A2 = 17.472 casi), il modello (modello_q.py, regole cella per
cella e domande QQ1-QQ4 in modello_scelte.SCELTE) e i grezzi veri del simulatore (codice ad45ef2), ridotti alle voci che
il modello legge:
- S1_UMID_DELTA: S1 con la VMC lenta, App Velocita' Notturna (velocita' di avvio) 6 s dopo il Δ Temp.: giusto; con la
  fine di S1 prima della correzione del giro 19 (Velocita' 1 del Δ Temp.) il modello dice «sbagliato»;
- DQ1_CO2_DELTA: difetto del codice trovato dalla classe (rapporto g20-q): Inquinanti partiti dalla Velocita' 3, Velocita'
  0 nella finestra Telecomando 0,2 s prima del comando d'avvio del Δ Temp.: a fine Δ Temp. la VMC torna a 0, 8 s dopo
  gli Inquinanti la riportano a 3 (non a 1, A27) e a fine Inquinanti resta 3 invece di 0 (decisione 1, E6);
- QQ2_CO2_CONG: Inquinanti partiti da 0, Velocita' 1 nella finestra Telecomando 1 s dopo il ripristino di fine
  Congelamento non ancora letto: QQ2 A (la Velocita' 1 resta a fine Inquinanti) giusto, con QQ2 B sbagliato;
- QQ1_UMID_CO2: Umidita' partita da 0, Inquinanti sopra, Velocita' 0 durante gli Inquinanti: riavvio a 1 dopo 8 s (QQ3
  A), a fine Inquinanti 0 e l'Umidita' riparte alla velocita' di avvio dopo 4 s (QQ1 A), a fine Umidita' 0;
- QQ4_UMID_CONG: Umidita' partita dalla Velocita' 3, Velocita' 0 nella finestra Telecomando durante il Congelamento, letta
  prima del suo comando: il codice applica C6 (a fine Umidita' la Velocita' 3), giusto con QQ4 A, sbagliato con QQ4 B;
- QQ4B_UMID_CONG: lo stesso con la VMC lenta e il comando del Congelamento in volo (difetto DQ3): il codice finisce a 0,
  come la lettura B (A21 N.B.), con la A sbagliato;
- DQ3_UMID_CONG: lo stesso 0,2 s dopo: la VMC va a 0 prima della fine dell'Umidita', sbagliato con le due letture.
Giro 22 (g22-d), punto prima2 (grezzi del simulatore, base b0b7e38 e ramo v10315/g22-d):
- DQ5_CO2_DELTA_BASE / DQ5_CO2_DELTA_DOPO: Inquinanti partiti dalla Velocita' 3, Velocita' 0 dall'App 10 s prima del
  comando d'avvio del Δ Temp.; 8 s dopo la lettura gli Inquinanti riavviano a 1 (A27, «Partenza e Ritorno a Velocita'
  0» accesa), il Δ Temp. parte prima della memoria degli 8 s; a fine Δ Temp. la ripresa degli Inquinanti spegneva la
  spia (ramo «Velocita' diversa da 0») e a fine Inquinanti la VMC restava a 1 invece di 0 (decisione 1); dopo la
  correzione la spia resta e la VMC torna a 0;
- UMID0_DELTA_PRIMA2: Umidita' partita da 0, Velocita' 0 10 s prima del Δ Temp., riavvio dell'Umidita' (4 s, A21) gia'
  fatto prima del Δ Temp.: la Velocita' 0 non e' riportata dall'allerta sopra e QQ1 non decide (regola RQ_umid0_prima:
  giusto con le due lettere; senza la regola, con QQ1 B, sbagliato);
- UMID0_CONG_PRIMA2: lo stesso con la VMC lenta 10 s prima del Congelamento, riavvio non ancora letto all'avvio del
  Congelamento: QQ1 decide (A giusto, B sbagliato).
Giro 24 (g24-m), finestra continua (grezzi del simulatore sul codice 9252a04):
- QQ5_VECCHIO (Inquinanti + Congelamento con i tempi dei punti, gia' nei 17.472) e QQ5_NUOVO (tempi di prima2, finestra
  continua): Inquinanti partiti da 0, Velocita' 1 dalla finestra Telecomando nello stesso istante del comando del
  Congelamento con la VMC ancora a 1: il codice finisce a 0 (QQ5 A, velocita' in uso, giusto); con QQ5 B (scelta durante
  il Congelamento, QQ2 A) sbagliato; QQ2_DOPO_CONG: lo stesso 0,1 s dopo il comando, QQ2 A (finale 1), QQ5 non c'entra.
Giro 23 (g23-m), finestra prima2 allargata da 18 a 8 s prima del comando d'avvio di A2 (grezzi del simulatore sul codice
0d9aa0f; DQ5_LARGA_BASE su b0b7e38, famiglia dq5e di g22-d con l'id del dominio):
- P9_UMID_CONG, P9_CO2_DELTA: tasto della finestra Telecomando con la velocita' di A1 (Umidita' da 0: Notturna;
  Inquinanti da 0: 1) nello stesso istante del comando d'avvio di A1: velocita' in uso (RQ_avvio1, punto 9 della Classe
  A), a fine A1 la velocita' del tasto; Q11_UMID_DELTA: un'altra velocita' nello stesso istante (Q11, non decide);
- VIAGGIO_CO2_CONG: Inquinanti da 0, Velocita' 1 con il loro comando d'avvio ancora in viaggio (VMC lenta), Congelamento
  sopra: non cambia nulla, a fine Inquinanti 0 (RQ_inq_a1_viaggio, come la Classe A: R_P6_vel1);
- DQ6_CO2_DELTA_L37, DQ6_CO2_DELTA_L05: lo stesso con il Δ Temp. sopra (comando d'avvio in viaggio, o eseguito e non
  ancora letto): il codice finisce a 1 invece di 0, sbagliato (difetto DQ6, di g23-c);
- DQ5_LARGA_BASE / DQ5_LARGA_DOPO: DQ5 a 16 s dal comando del Δ Temp. (Velocita' 0 dall'App a 20,0 s, Inquinanti dalla
  Velocita' 3): su b0b7e38 a fine Inquinanti 1 (sbagliato), su 0d9aa0f 0 (giusto).
"""
from __future__ import annotations

import copy
import hashlib
import json
import os
import sys

import pytest

QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(QUI, '..', 'strumenti', 'verifica_completa'))
import comune  # noqa: E402
import dominio as D  # noqa: E402
import dominio_q as DQ  # noqa: E402
import matrice  # noqa: E402
import modello_q as MQ  # noqa: E402
import modello_scelte as S  # noqa: E402

S1_UMID_DELTA = json.loads(r"""{"id": "Q|UMID|DELTA|s0|a6|L3.7|press|6|54.0", "log": [[38.0, "cmd", "0000006", "ha", 0], [41.7, "speed", 6, "cmd_ha", 0], [48.0, "cmd", "0000001", "ha", 6], [51.7, "speed", 1, "cmd_ha", 6], [54.0, "speed", 6, "user", 1], [58.0, "cmd", "0000001", "ha", 6], [61.7, "speed", 1, "cmd_ha", 6], [66.0, "cmd", "0000001", "ha", 1], [69.7, "speed", 1, "cmd_ha", 1], [86.0, "cmd", "0000006", "ha", 1], [89.7, "speed", 6, "cmd_ha", 1], [146.0, "cmd", "0000000", "ha", 6], [149.7, "speed", 0, "cmd_ha", 6]], "raw": [[42.0, "00006"], [52.0, "00001"], [54.0, "00006"], [62.0, "00001"], [90.0, "00006"], [150.0, "00000"]], "seen": [[0.0, 0], [42.0, 6], [52.0, 1], [54.0, 6], [62.0, 1], [90.0, 6], [150.0, 0]], "snaps": {"s2_on": [1, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "No", "delta": "Si"}], "s1_on": [1, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "No", "delta": "Si"}], "s2_off": [1, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "No", "delta": "No"}], "s1_off": [6, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No"}], "final": [0, true]}}""")

DQ1_CO2_DELTA = json.loads(r"""{"id": "Q|CO2|DELTA|s3|a2|L0.5|card_u|0|27.8", "log": [[27.8, "cmd", "0000000", "user", 3], [28.3, "speed", 0, "cmd_user", 3], [30.0, "cmd", "0000001", "ha", 0], [30.5, "speed", 1, "cmd_ha", 0], [35.0, "cmd", "0000001", "ha", 1], [35.5, "speed", 1, "cmd_ha", 1], [66.0, "cmd", "0000000", "ha", 1], [66.5, "speed", 0, "cmd_ha", 1], [74.0, "cmd", "0000003", "ha", 0], [74.5, "speed", 3, "cmd_ha", 0], [106.0, "cmd", "0000003", "ha", 3], [106.5, "speed", 3, "cmd_ha", 3]], "raw": [[28.95, "00000"], [31.0, "00001"], [67.0, "00000"], [75.0, "00003"]], "seen": [[0.0, 3], [28.95, 0], [31.0, 1], [67.0, 0], [75.0, 3]], "snaps": {"s2_on": [1, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "Si"}], "s1_on": [1, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "Si"}], "s2_off": [1, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No"}], "s1_off": [3, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No"}], "final": [3, true]}}""")

QQ2_CO2_CONG = json.loads(r"""{"id": "Q|CO2|CONG|s0|a2|L0.5|card_u|1|55.0", "log": [[18.0, "cmd", "0000001", "ha", 0], [18.5, "speed", 1, "cmd_ha", 0], [24.0, "cmd", "0000000", "ha", 1], [24.5, "speed", 0, "cmd_ha", 1], [54.0, "cmd", "0000001", "ha", 0], [54.5, "speed", 1, "cmd_ha", 0], [55.0, "cmd", "0000001", "user", 1], [55.5, "speed", 1, "cmd_user", 1], [62.0, "cmd", "0000001", "ha", 1], [62.5, "speed", 1, "cmd_ha", 1], [66.05, "cmd", "0000001", "ha", 1], [66.55, "speed", 1, "cmd_ha", 1], [94.0, "cmd", "0000001", "ha", 1], [94.5, "speed", 1, "cmd_ha", 1]], "raw": [[18.95, "00001"], [25.0, "00000"], [55.0, "00001"]], "seen": [[0.0, 0], [18.95, 1], [25.0, 0], [55.0, 1]], "snaps": {"s2_on": [0, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "Si", "delta": "-"}], "s1_on": [0, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "Si", "delta": "-"}], "s2_off": [1, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No"}], "s1_off": [1, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No"}], "final": [1, true]}}""")

QQ1_UMID_CO2 = json.loads(r"""{"id": "Q|UMID|CO2|s0|a6|L0.5|card_u|0|52.1", "log": [[38.0, "cmd", "0000006", "ha", 0], [38.5, "speed", 6, "cmd_ha", 0], [52.1, "cmd", "0000000", "user", 6], [52.6, "speed", 0, "cmd_user", 6], [61.95, "cmd", "0000001", "ha", 0], [62.45, "speed", 1, "cmd_ha", 0], [70.95, "cmd", "0000001", "ha", 1], [71.45, "speed", 1, "cmd_ha", 1], [98.0, "cmd", "0000000", "ha", 1], [98.5, "speed", 0, "cmd_ha", 1], [102.95, "cmd", "0000006", "ha", 0], [103.45, "speed", 6, "cmd_ha", 0], [158.0, "cmd", "0000000", "ha", 6], [158.5, "speed", 0, "cmd_ha", 6]], "raw": [[38.95, "00006"], [53.95, "00000"], [62.95, "00001"], [98.95, "00000"], [103.95, "00006"], [158.95, "00000"]], "seen": [[0.0, 0], [38.95, 6], [53.95, 0], [62.95, 1], [98.95, 0], [103.95, 6], [158.95, 0]], "snaps": {"s2_on": [1, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "No", "delta": "No"}], "s1_on": [1, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "No", "delta": "No"}], "s2_off": [1, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "No", "delta": "No"}], "s1_off": [6, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No"}], "final": [0, true]}}""")

QQ4_UMID_CONG = json.loads(r"""{"id": "Q|UMID|CONG|s3|a6|L0.5|card_u|0|44.0", "log": [[38.0, "cmd", "0000003", "ha", 3], [38.5, "speed", 3, "cmd_ha", 3], [44.0, "cmd", "0000000", "user", 3], [44.0, "cmd", "0000000", "ha", 3], [44.5, "speed", 0, "cmd_user", 3], [44.5, "speed", 0, "cmd_ha", 0], [74.0, "cmd", "0000003", "ha", 0], [74.5, "speed", 3, "cmd_ha", 0], [134.0, "cmd", "0000003", "ha", 3], [134.5, "speed", 3, "cmd_ha", 3]], "raw": [[45.0, "00000"], [75.0, "00003"]], "seen": [[0.0, 3], [45.0, 0], [75.0, 3]], "snaps": {"s1_on": [0, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "Si", "delta": "-"}], "s2_on": [0, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "Si", "delta": "-"}], "s2_off": [3, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "No", "delta": "No"}], "s1_off": [3, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No"}], "final": [3, true]}}""")

QQ4B_UMID_CONG = json.loads(r"""{"id": "Q|UMID|CONG|s3|a6|L3.7|card_u|0|44.5", "log": [[38.0, "cmd", "0000003", "ha", 3], [41.7, "speed", 3, "cmd_ha", 3], [44.0, "cmd", "0000000", "ha", 3], [44.5, "cmd", "0000000", "user", 3], [47.7, "speed", 0, "cmd_ha", 3], [48.2, "speed", 0, "cmd_user", 0], [74.0, "cmd", "0000003", "ha", 0], [74.5, "cmd", "0000000", "ha", 0], [77.7, "speed", 3, "cmd_ha", 0], [78.05, "cmd", "0000003", "ha", 3], [78.2, "speed", 0, "cmd_ha", 3], [81.75, "speed", 3, "cmd_ha", 0], [89.55, "cmd", "0000000", "ha", 3], [93.25, "speed", 0, "cmd_ha", 3], [97.55, "cmd", "0000000", "ha", 0], [101.25, "speed", 0, "cmd_ha", 0], [134.0, "cmd", "0000000", "ha", 0], [137.7, "speed", 0, "cmd_ha", 0]], "raw": [[48.0, "00000"], [82.05, "00003"], [93.55, "00000"]], "seen": [[0.0, 3], [48.0, 0], [82.05, 3], [93.55, 0]], "snaps": {"s1_on": [0, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "Si", "delta": "-"}], "s2_on": [0, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "Si", "delta": "-"}], "s2_off": [0, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "No", "delta": "No"}], "s1_off": [0, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No"}], "final": [0, true]}}""")

DQ3_UMID_CONG = json.loads(r"""{"id": "Q|UMID|CONG|s3|a6|L3.7|card_u|0|44.7", "log": [[38.0, "cmd", "0000003", "ha", 3], [41.7, "speed", 3, "cmd_ha", 3], [44.0, "cmd", "0000000", "ha", 3], [44.7, "cmd", "0000000", "user", 3], [47.7, "speed", 0, "cmd_ha", 3], [48.4, "speed", 0, "cmd_user", 0], [74.0, "cmd", "0000003", "ha", 0], [74.7, "cmd", "0000000", "ha", 0], [77.7, "speed", 3, "cmd_ha", 0], [78.4, "speed", 0, "cmd_ha", 3], [82.7, "cmd", "0000000", "ha", 0], [86.4, "speed", 0, "cmd_ha", 0], [134.0, "cmd", "0000000", "ha", 0], [137.7, "speed", 0, "cmd_ha", 0]], "raw": [[48.0, "00000"], [77.7, "00003"], [78.7, "00000"]], "seen": [[0.0, 3], [48.0, 0], [77.7, 3], [78.7, 0]], "snaps": {"s1_on": [0, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "Si", "delta": "-"}], "s2_on": [0, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "Si", "delta": "-"}], "s2_off": [0, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "No", "delta": "No"}], "s1_off": [0, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No"}], "final": [0, true]}}""")

DQ5_CO2_DELTA_BASE = json.loads(r"""{"id": "Q|CO2|DELTA|s3|a2|L0.5|press|0|26.0|prima2", "log": [[26.0, "speed", 0, "user", 3], [34.0, "cmd", "0000001", "ha", 0], [34.5, "speed", 1, "cmd_ha", 0], [38.05, "cmd", "0000001", "ha", 1], [38.55, "speed", 1, "cmd_ha", 1], [42.1, "cmd", "0000001", "ha", 1], [42.6, "speed", 1, "cmd_ha", 1], [74.0, "cmd", "0000001", "ha", 1], [74.5, "speed", 1, "cmd_ha", 1], [82.0, "cmd", "0000001", "ha", 1], [82.5, "speed", 1, "cmd_ha", 1], [114.0, "cmd", "0000001", "ha", 1], [114.5, "speed", 1, "cmd_ha", 1]], "raw": [[26.0, "00000"], [35.0, "00001"]], "seen": [[0.0, 3], [26.0, 0], [35.0, 1]], "snaps": {"s2_on": [1, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "Si", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s1_on": [1, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "Si", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s2_off": [1, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s1_off": [1, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento)", "ip": "ON-Line"}], "final": [1, true]}}""")

DQ5_CO2_DELTA_DOPO = json.loads(r"""{"id": "Q|CO2|DELTA|s3|a2|L0.5|press|0|26.0|prima2", "log": [[26.0, "speed", 0, "user", 3], [34.0, "cmd", "0000001", "ha", 0], [34.5, "speed", 1, "cmd_ha", 0], [38.05, "cmd", "0000001", "ha", 1], [38.55, "speed", 1, "cmd_ha", 1], [42.1, "cmd", "0000001", "ha", 1], [42.6, "speed", 1, "cmd_ha", 1], [74.0, "cmd", "0000001", "ha", 1], [74.5, "speed", 1, "cmd_ha", 1], [82.0, "cmd", "0000001", "ha", 1], [82.5, "speed", 1, "cmd_ha", 1], [114.0, "cmd", "0000000", "ha", 1], [114.5, "speed", 0, "cmd_ha", 1]], "raw": [[26.0, "00000"], [35.0, "00001"], [115.0, "00000"]], "seen": [[0.0, 3], [26.0, 0], [35.0, 1], [115.0, 0]], "snaps": {"s2_on": [1, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "Si", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s1_on": [1, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "Si", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s2_off": [1, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s1_off": [1, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento)", "ip": "ON-Line"}], "final": [0, true]}}""")

UMID0_DELTA_PRIMA2 = json.loads(r"""{"id": "Q|UMID|DELTA|s0|a6|L0.5|press|0|46.0|prima2", "log": [[38.0, "cmd", "0000006", "ha", 0], [38.5, "speed", 6, "cmd_ha", 0], [46.0, "speed", 0, "user", 6], [52.95, "cmd", "0000006", "ha", 0], [53.45, "speed", 6, "cmd_ha", 0], [58.0, "cmd", "0000001", "ha", 6], [58.5, "speed", 1, "cmd_ha", 6], [62.95, "cmd", "0000001", "ha", 1], [63.45, "speed", 1, "cmd_ha", 1], [94.0, "cmd", "0000006", "ha", 1], [94.5, "speed", 6, "cmd_ha", 1], [154.0, "cmd", "0000000", "ha", 6], [154.5, "speed", 0, "cmd_ha", 6]], "raw": [[38.95, "00006"], [48.95, "00000"], [53.95, "00006"], [58.95, "00001"], [95.0, "00006"], [155.0, "00000"]], "seen": [[0.0, 0], [38.95, 6], [48.95, 0], [53.95, 6], [58.95, 1], [95.0, 6], [155.0, 0]], "snaps": {"s1_on": [1, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "No", "delta": "Si", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento)", "ip": "ON-Line"}], "s2_on": [1, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "No", "delta": "Si", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento)", "ip": "ON-Line"}], "s2_off": [1, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento)", "ip": "ON-Line"}], "s1_off": [6, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento)", "ip": "ON-Line"}], "final": [0, true]}}""")

UMID0_CONG_PRIMA2 = json.loads(r"""{"id": "Q|UMID|CONG|s0|a6|L3.7|card_u|0|46.1|prima2", "log": [[38.0, "cmd", "0000006", "ha", 0], [41.7, "speed", 6, "cmd_ha", 0], [46.1, "cmd", "0000000", "user", 6], [49.8, "speed", 0, "cmd_user", 6], [56.0, "cmd", "0000000", "ha", 0], [59.7, "speed", 0, "cmd_ha", 0], [86.0, "cmd", "0000000", "ha", 0], [89.7, "speed", 0, "cmd_ha", 0], [90.05, "cmd", "0000006", "ha", 0], [93.75, "speed", 6, "cmd_ha", 0], [146.0, "cmd", "0000000", "ha", 6], [149.7, "speed", 0, "cmd_ha", 6]], "raw": [[42.0, "00006"], [53.95, "00000"], [93.95, "00006"], [150.0, "00000"]], "seen": [[0.0, 0], [42.0, 6], [53.95, 0], [93.95, 6], [150.0, 0]], "snaps": {"s1_on": [0, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "Si", "delta": "-", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento)", "ip": "ON-Line"}], "s2_on": [0, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "Si", "delta": "-", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento)", "ip": "ON-Line"}], "s2_off": [0, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Riscaldamento)", "ip": "ON-Line"}], "s1_off": [6, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Riscaldamento)", "ip": "ON-Line"}], "final": [0, true]}}""")


P9_UMID_CONG = json.loads(r"""{"id": "Q|UMID|CONG|s0|a6|L0.5|card_u|6|38.0|prima2", "log": [[38.0, "cmd", "0000006", "user", 0], [38.5, "speed", 6, "cmd_user", 0], [40.0, "cmd", "0000006", "ha", 6], [40.5, "speed", 6, "cmd_ha", 6], [56.0, "cmd", "0000000", "ha", 6], [56.5, "speed", 0, "cmd_ha", 6], [86.0, "cmd", "0000006", "ha", 0], [86.5, "speed", 6, "cmd_ha", 0], [146.0, "cmd", "0000006", "ha", 6], [146.5, "speed", 6, "cmd_ha", 6]], "raw": [[38.95, "00006"], [57.0, "00000"], [87.0, "00006"]], "seen": [[0.0, 0], [38.95, 6], [57.0, 0], [87.0, 6]], "snaps": {"s1_on": [0, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "Si", "delta": "-", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento)", "ip": "ON-Line"}], "s2_on": [0, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "Si", "delta": "-", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento)", "ip": "ON-Line"}], "s2_off": [6, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Riscaldamento)", "ip": "ON-Line"}], "s1_off": [6, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Riscaldamento)", "ip": "ON-Line"}], "final": [6, true]}}""")

P9_CO2_DELTA = json.loads(r"""{"id": "Q|CO2|DELTA|s0|a2|L0.5|card_u|1|18.0|prima2", "log": [[18.0, "cmd", "0000001", "user", 0], [18.5, "speed", 1, "cmd_user", 0], [28.0, "cmd", "0000001", "ha", 1], [28.5, "speed", 1, "cmd_ha", 1], [36.0, "cmd", "0000001", "ha", 1], [36.5, "speed", 1, "cmd_ha", 1], [40.05, "cmd", "0000001", "ha", 1], [40.55, "speed", 1, "cmd_ha", 1], [74.0, "cmd", "0000001", "ha", 1], [74.5, "speed", 1, "cmd_ha", 1], [82.0, "cmd", "0000001", "ha", 1], [82.5, "speed", 1, "cmd_ha", 1], [86.05, "cmd", "0000001", "ha", 1], [86.55, "speed", 1, "cmd_ha", 1], [114.0, "cmd", "0000001", "ha", 1], [114.5, "speed", 1, "cmd_ha", 1]], "raw": [[18.95, "00001"]], "seen": [[0.0, 0], [18.95, 1]], "snaps": {"s2_on": [1, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "Si", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s1_on": [1, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "Si", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s2_off": [1, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s1_off": [1, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento)", "ip": "ON-Line"}], "final": [1, true]}}""")

Q11_UMID_DELTA = json.loads(r"""{"id": "Q|UMID|DELTA|s0|a6|L0.5|card_u|3|38.0|prima2", "log": [[38.0, "cmd", "0000003", "user", 0], [38.5, "speed", 3, "cmd_user", 0], [40.0, "cmd", "0000003", "ha", 3], [40.5, "speed", 3, "cmd_ha", 3], [56.0, "cmd", "0000001", "ha", 3], [56.5, "speed", 1, "cmd_ha", 3], [61.0, "cmd", "0000001", "ha", 1], [61.5, "speed", 1, "cmd_ha", 1], [94.0, "cmd", "0000003", "ha", 1], [94.5, "speed", 3, "cmd_ha", 1], [154.0, "cmd", "0000003", "ha", 3], [154.5, "speed", 3, "cmd_ha", 3]], "raw": [[38.95, "00003"], [57.0, "00001"], [95.0, "00003"]], "seen": [[0.0, 0], [38.95, 3], [57.0, 1], [95.0, 3]], "snaps": {"s1_on": [1, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "No", "delta": "Si", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento)", "ip": "ON-Line"}], "s2_on": [1, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "No", "delta": "Si", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento)", "ip": "ON-Line"}], "s2_off": [1, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento)", "ip": "ON-Line"}], "s1_off": [3, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento)", "ip": "ON-Line"}], "final": [3, true]}}""")

VIAGGIO_CO2_CONG = json.loads(r"""{"id": "Q|CO2|CONG|s0|a2|L3.7|card_u|1|20.0|prima2", "log": [[18.0, "cmd", "0000001", "ha", 0], [20.0, "cmd", "0000001", "user", 0], [21.7, "speed", 1, "cmd_ha", 0], [23.7, "speed", 1, "cmd_user", 1], [30.0, "cmd", "0000001", "ha", 1], [33.7, "speed", 1, "cmd_ha", 1], [36.0, "cmd", "0000000", "ha", 1], [39.7, "speed", 0, "cmd_ha", 1], [66.0, "cmd", "0000001", "ha", 0], [69.7, "speed", 1, "cmd_ha", 0], [74.0, "cmd", "0000001", "ha", 1], [77.7, "speed", 1, "cmd_ha", 1], [78.05, "cmd", "0000001", "ha", 1], [81.75, "speed", 1, "cmd_ha", 1], [106.0, "cmd", "0000000", "ha", 1], [109.7, "speed", 0, "cmd_ha", 1]], "raw": [[22.0, "00001"], [40.0, "00000"], [70.0, "00001"], [110.0, "00000"]], "seen": [[0.0, 0], [22.0, 1], [40.0, 0], [70.0, 1], [110.0, 0]], "snaps": {"s2_on": [0, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "Si", "delta": "-", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s1_on": [0, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "Si", "delta": "-", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s2_off": [0, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Riscaldamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s1_off": [1, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Riscaldamento)", "ip": "ON-Line"}], "final": [0, true]}}""")

DQ6_CO2_DELTA_L37 = json.loads(r"""{"id": "Q|CO2|DELTA|s0|a2|L3.7|card_u|1|20.0|prima2", "log": [[18.0, "cmd", "0000001", "ha", 0], [20.0, "cmd", "0000001", "user", 0], [21.7, "speed", 1, "cmd_ha", 0], [23.7, "speed", 1, "cmd_user", 1], [30.0, "cmd", "0000001", "ha", 1], [33.7, "speed", 1, "cmd_ha", 1], [36.0, "cmd", "0000001", "ha", 1], [39.7, "speed", 1, "cmd_ha", 1], [40.05, "cmd", "0000001", "ha", 1], [43.75, "speed", 1, "cmd_ha", 1], [74.0, "cmd", "0000001", "ha", 1], [77.7, "speed", 1, "cmd_ha", 1], [82.0, "cmd", "0000001", "ha", 1], [85.7, "speed", 1, "cmd_ha", 1], [86.05, "cmd", "0000001", "ha", 1], [89.75, "speed", 1, "cmd_ha", 1], [114.0, "cmd", "0000001", "ha", 1], [117.7, "speed", 1, "cmd_ha", 1]], "raw": [[22.0, "00001"]], "seen": [[0.0, 0], [22.0, 1]], "snaps": {"s2_on": [1, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "Si", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s1_on": [1, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "Si", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s2_off": [1, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s1_off": [1, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento)", "ip": "ON-Line"}], "final": [1, true]}}""")

DQ6_CO2_DELTA_L05 = json.loads(r"""{"id": "Q|CO2|DELTA|s0|a2|L0.5|card_u|1|18.6|prima2", "log": [[18.0, "cmd", "0000001", "ha", 0], [18.5, "speed", 1, "cmd_ha", 0], [18.6, "cmd", "0000001", "user", 1], [19.1, "speed", 1, "cmd_user", 1], [26.95, "cmd", "0000001", "ha", 1], [27.45, "speed", 1, "cmd_ha", 1], [36.0, "cmd", "0000001", "ha", 1], [36.5, "speed", 1, "cmd_ha", 1], [40.05, "cmd", "0000001", "ha", 1], [40.55, "speed", 1, "cmd_ha", 1], [74.0, "cmd", "0000001", "ha", 1], [74.5, "speed", 1, "cmd_ha", 1], [82.0, "cmd", "0000001", "ha", 1], [82.5, "speed", 1, "cmd_ha", 1], [86.05, "cmd", "0000001", "ha", 1], [86.55, "speed", 1, "cmd_ha", 1], [114.0, "cmd", "0000001", "ha", 1], [114.5, "speed", 1, "cmd_ha", 1]], "raw": [[18.95, "00001"]], "seen": [[0.0, 0], [18.95, 1]], "snaps": {"s2_on": [1, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "Si", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s1_on": [1, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "Si", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s2_off": [1, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s1_off": [1, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento)", "ip": "ON-Line"}], "final": [1, true]}}""")

DQ5_LARGA_BASE = json.loads(r"""{"id": "Q|CO2|DELTA|s3|a2|L0.5|press|0|20.0|prima2", "log": [[20.0, "speed", 0, "user", 3], [31.95, "cmd", "0000001", "ha", 0], [32.45, "speed", 1, "cmd_ha", 0], [36.0, "cmd", "0000001", "ha", 1], [36.5, "speed", 1, "cmd_ha", 1], [40.05, "cmd", "0000001", "ha", 1], [40.55, "speed", 1, "cmd_ha", 1], [74.0, "cmd", "0000001", "ha", 1], [74.5, "speed", 1, "cmd_ha", 1], [82.0, "cmd", "0000001", "ha", 1], [82.5, "speed", 1, "cmd_ha", 1], [114.0, "cmd", "0000001", "ha", 1], [114.5, "speed", 1, "cmd_ha", 1]], "raw": [[23.95, "00000"], [32.95, "00001"]], "seen": [[0.0, 3], [23.95, 0], [32.95, 1]], "snaps": {"s2_on": [1, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "Si", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s1_on": [1, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "Si", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s2_off": [1, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s1_off": [1, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento)", "ip": "ON-Line"}], "final": [1, true]}}""")

DQ5_LARGA_DOPO = json.loads(r"""{"id": "Q|CO2|DELTA|s3|a2|L0.5|press|0|20.0|prima2", "log": [[20.0, "speed", 0, "user", 3], [31.95, "cmd", "0000001", "ha", 0], [32.45, "speed", 1, "cmd_ha", 0], [36.0, "cmd", "0000001", "ha", 1], [36.5, "speed", 1, "cmd_ha", 1], [40.05, "cmd", "0000001", "ha", 1], [40.55, "speed", 1, "cmd_ha", 1], [74.0, "cmd", "0000001", "ha", 1], [74.5, "speed", 1, "cmd_ha", 1], [82.0, "cmd", "0000001", "ha", 1], [82.5, "speed", 1, "cmd_ha", 1], [114.0, "cmd", "0000000", "ha", 1], [114.5, "speed", 0, "cmd_ha", 1]], "raw": [[23.95, "00000"], [32.95, "00001"], [115.0, "00000"]], "seen": [[0.0, 3], [23.95, 0], [32.95, 1], [115.0, 0]], "snaps": {"s2_on": [1, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "Si", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s1_on": [1, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "Si", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s2_off": [1, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s1_off": [1, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento)", "ip": "ON-Line"}], "final": [0, true]}}""")

QQ5_VECCHIO = json.loads(r"""{"id": "Q|CO2|CONG|s0|a2|L3.7|card_u|1|24.0", "log": [[18.0, "cmd", "0000001", "ha", 0], [21.7, "speed", 1, "cmd_ha", 0], [24.0, "cmd", "0000001", "user", 1], [24.0, "cmd", "0000000", "ha", 1], [27.7, "speed", 1, "cmd_user", 1], [27.7, "speed", 0, "cmd_ha", 1], [54.0, "cmd", "0000001", "ha", 0], [57.7, "speed", 1, "cmd_ha", 0], [62.0, "cmd", "0000001", "ha", 1], [65.7, "speed", 1, "cmd_ha", 1], [66.05, "cmd", "0000001", "ha", 1], [69.75, "speed", 1, "cmd_ha", 1], [94.0, "cmd", "0000000", "ha", 1], [97.7, "speed", 0, "cmd_ha", 1]], "raw": [[22.0, "00001"], [28.0, "00000"], [58.0, "00001"], [98.0, "00000"]], "seen": [[0.0, 0], [22.0, 1], [28.0, 0], [58.0, 1], [98.0, 0]], "snaps": {"s2_on": [0, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "Si", "delta": "-", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s1_on": [0, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "Si", "delta": "-", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s2_off": [0, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Riscaldamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s1_off": [1, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Riscaldamento)", "ip": "ON-Line"}], "final": [0, true]}}""")

QQ5_NUOVO = json.loads(r"""{"id": "Q|CO2|CONG|s0|a2|L0.5|card_u|1|36.0|prima2", "log": [[18.0, "cmd", "0000001", "ha", 0], [18.5, "speed", 1, "cmd_ha", 0], [26.95, "cmd", "0000001", "ha", 1], [27.45, "speed", 1, "cmd_ha", 1], [36.0, "cmd", "0000001", "user", 1], [36.0, "cmd", "0000000", "ha", 1], [36.5, "speed", 1, "cmd_user", 1], [36.5, "speed", 0, "cmd_ha", 1], [66.0, "cmd", "0000001", "ha", 0], [66.5, "speed", 1, "cmd_ha", 0], [74.0, "cmd", "0000001", "ha", 1], [74.5, "speed", 1, "cmd_ha", 1], [78.05, "cmd", "0000001", "ha", 1], [78.55, "speed", 1, "cmd_ha", 1], [106.0, "cmd", "0000000", "ha", 1], [106.5, "speed", 0, "cmd_ha", 1]], "raw": [[18.95, "00001"], [37.0, "00000"], [67.0, "00001"], [107.0, "00000"]], "seen": [[0.0, 0], [18.95, 1], [37.0, 0], [67.0, 1], [107.0, 0]], "snaps": {"s2_on": [0, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "Si", "delta": "-", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s1_on": [0, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "Si", "delta": "-", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s2_off": [1, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Riscaldamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s1_off": [1, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Riscaldamento)", "ip": "ON-Line"}], "final": [0, true]}}""")

QQ2_DOPO_CONG = json.loads(r"""{"id": "Q|CO2|CONG|s0|a2|L3.7|card_u|1|36.1|prima2", "log": [[18.0, "cmd", "0000001", "ha", 0], [21.7, "speed", 1, "cmd_ha", 0], [30.0, "cmd", "0000001", "ha", 1], [33.7, "speed", 1, "cmd_ha", 1], [36.0, "cmd", "0000000", "ha", 1], [36.1, "cmd", "0000001", "user", 1], [39.7, "speed", 0, "cmd_ha", 1], [39.8, "speed", 1, "cmd_user", 0], [40.05, "cmd", "0000000", "ha", 1], [43.75, "speed", 0, "cmd_ha", 1], [66.0, "cmd", "0000001", "ha", 0], [69.7, "speed", 1, "cmd_ha", 0], [74.0, "cmd", "0000001", "ha", 1], [77.7, "speed", 1, "cmd_ha", 1], [78.05, "cmd", "0000001", "ha", 1], [81.75, "speed", 1, "cmd_ha", 1], [106.0, "cmd", "0000001", "ha", 1], [109.7, "speed", 1, "cmd_ha", 1]], "raw": [[22.0, "00001"], [43.95, "00000"], [70.0, "00001"]], "seen": [[0.0, 0], [22.0, 1], [43.95, 0], [70.0, 1]], "snaps": {"s2_on": [0, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "Si", "delta": "-", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s1_on": [0, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "Si", "delta": "-", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s2_off": [0, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Riscaldamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s1_off": [1, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Riscaldamento)", "ip": "ON-Line"}], "final": [1, true]}}""")

# giro 26 (g26-m): scelta nell'ultimo secondo dell'attesa dell'avvio di A1, grezzi del codice 1561b0d
ATTESA1_UMID_DELTA = json.loads(r"""{"id": "Q|UMID|DELTA|s0|a6|L3.7|card_u|6|37.5", "log": [[37.5, "cmd", "0000006", "user", 0], [41.2, "speed", 6, "cmd_user", 0], [42.0, "cmd", "0000006", "ha", 6], [45.7, "speed", 6, "cmd_ha", 6], [48.0, "cmd", "0000001", "ha", 6], [51.7, "speed", 1, "cmd_ha", 6], [56.0, "cmd", "0000001", "ha", 1], [59.7, "speed", 1, "cmd_ha", 1], [86.0, "cmd", "0000006", "ha", 1], [89.7, "speed", 6, "cmd_ha", 1], [146.0, "cmd", "0000006", "ha", 6], [149.7, "speed", 6, "cmd_ha", 6]], "raw": [[42.0, "00006"], [52.0, "00001"], [90.0, "00006"]], "seen": [[0.0, 0], [42.0, 6], [52.0, 1], [90.0, 6]], "snaps": {"s2_on": [1, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "No", "delta": "Si", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento)", "ip": "ON-Line"}], "s1_on": [1, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "No", "delta": "Si", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento)", "ip": "ON-Line"}], "s2_off": [1, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento)", "ip": "ON-Line"}], "s1_off": [6, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento)", "ip": "ON-Line"}], "final": [6, true]}}""")

ATTESA1_UMID_CONG_PRIMA2 = json.loads(r"""{"id": "Q|UMID|CONG|s3|a6|L3.7|press|0|37.9|prima2", "log": [[37.9, "speed", 0, "user", 3], [38.0, "cmd", "0000006", "ha", 0], [41.7, "speed", 6, "cmd_ha", 0], [56.0, "cmd", "0000000", "ha", 6], [59.7, "speed", 0, "cmd_ha", 6], [86.0, "cmd", "0000006", "ha", 0], [89.7, "speed", 6, "cmd_ha", 0], [146.0, "cmd", "0000000", "ha", 6], [149.7, "speed", 0, "cmd_ha", 6]], "raw": [[38.0, "00000"], [42.0, "00006"], [60.0, "00000"], [90.0, "00006"], [150.0, "00000"]], "seen": [[0.0, 3], [38.0, 0], [42.0, 6], [60.0, 0], [90.0, 6], [150.0, 0]], "snaps": {"s1_on": [0, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "Si", "delta": "-", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento)", "ip": "ON-Line"}], "s2_on": [0, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "Si", "delta": "-", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento)", "ip": "ON-Line"}], "s2_off": [0, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Riscaldamento)", "ip": "ON-Line"}], "s1_off": [6, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Riscaldamento)", "ip": "ON-Line"}], "final": [0, true]}}""")

ATTESA1_CO2_CONG = json.loads(r"""{"id": "Q|CO2|CONG|s0|a2|L3.7|card_u|1|17.5", "log": [[17.5, "cmd", "0000001", "user", 0], [21.2, "speed", 1, "cmd_user", 0], [24.0, "cmd", "0000000", "ha", 1], [27.7, "speed", 0, "cmd_ha", 1], [54.0, "cmd", "0000001", "ha", 0], [57.7, "speed", 1, "cmd_ha", 0], [62.0, "cmd", "0000001", "ha", 1], [65.7, "speed", 1, "cmd_ha", 1], [66.05, "cmd", "0000001", "ha", 1], [69.75, "speed", 1, "cmd_ha", 1], [94.0, "cmd", "0000001", "ha", 1], [97.7, "speed", 1, "cmd_ha", 1]], "raw": [[22.0, "00001"], [28.0, "00000"], [58.0, "00001"]], "seen": [[0.0, 0], [22.0, 1], [28.0, 0], [58.0, 1]], "snaps": {"s2_on": [0, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "Si", "delta": "-", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s1_on": [0, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "Si", "delta": "-", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s2_off": [0, true, {"co2": "Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Riscaldamento, Presenza di Inquinanti)", "ip": "ON-Line"}], "s1_off": [1, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Riscaldamento)", "ip": "ON-Line"}], "final": [1, true]}}""")

ATTESA1_DECIMO = json.loads(r"""{"id": "Q|UMID|DELTA|s3|a6|L0.5|card_u|0|37.9", "log": [[37.9, "cmd", "0000000", "user", 3], [38.4, "speed", 0, "cmd_user", 3], [40.0, "cmd", "0000006", "ha", 0], [40.5, "speed", 6, "cmd_ha", 0], [48.0, "cmd", "0000001", "ha", 6], [48.5, "speed", 1, "cmd_ha", 6], [52.95, "cmd", "0000001", "ha", 1], [53.45, "speed", 1, "cmd_ha", 1], [86.0, "cmd", "0000006", "ha", 1], [86.5, "speed", 6, "cmd_ha", 1], [146.0, "cmd", "0000000", "ha", 6], [146.5, "speed", 0, "cmd_ha", 6]], "raw": [[38.95, "00000"], [41.0, "00006"], [48.95, "00001"], [87.0, "00006"], [147.0, "00000"]], "seen": [[0.0, 3], [38.95, 0], [41.0, 6], [48.95, 1], [87.0, 6], [147.0, 0]], "snaps": {"s2_on": [1, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "No", "delta": "Si", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento)", "ip": "ON-Line"}], "s1_on": [1, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "No", "delta": "Si", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento)", "ip": "ON-Line"}], "s2_off": [1, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento)", "ip": "ON-Line"}], "s1_off": [6, true, {"co2": "Nessuna Allerta", "voc": "Nessuna Allerta", "pdr": "Si può impiegare", "umid": "Nessuna Allerta", "cong": "No", "delta": "No", "free": "Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento)", "ip": "ON-Line"}], "final": [0, true]}}""")


def _valuta(g):
    return D.valuta(D.caso_da_id(g['id']), g)


def test_dominio_conti_e_indici():
    assert 'Q' in D.CLASSI and D.CLASSI['Q'] == DQ.DESCRIZIONE
    assert DQ.conta('Q') == DQ._TOT8 == 194272     # giro 22 (g22-d): + 7.872 casi prima2 (DQ5); giro 23: + 11.520;
    #                                                 giro 24 (g24-m): + 81.248 della finestra continua + 14.400 prima2;
    #                                                 giro 26 (g26-m): + 58.240 prima2 fino a t2e + 1,0 + 3.520 attesa1
    assert D.conta('Q') == DQ.conta() == 267232    # estensione QA (24-12-2026): + 72.960 (test_estensione_qa)
    assert DQ._TOT1 == 17472 and DQ._TOT2 == 25344 and DQ._TOT3 == 36864 and DQ._TOT4 == 118112
    assert DQ._TOT5 == 132512 and DQ._TOT6 == 190752 and DQ._TOT7 == 192672
    per_coppia = {k: len(DQ._istanti(*k)) for k in DQ.COPPIE}
    assert per_coppia == {('UMID', 'CONG'): 63, ('UMID', 'DELTA'): 105, ('UMID', 'CO2'): 105, ('UMID', 'PDR'): 105,
                          ('CO2', 'CONG'): 63, ('CO2', 'DELTA'): 105}
    assert sum(per_coppia.values()) * 2 * 2 * 2 * 4 == 17472
    visti, sotto = set(), set()
    for i in list(range(0, DQ._TOT8, 97)) + [DQ._TOT8 - 1]:
        c = DQ.caso(i)
        assert D.indice(c['id']) == i and D.caso_da_id(c['id']) == c and c['n'] == i
        visti.add(c['id'])
        sotto.add(D.sottoclasse(c))
    assert len(visti) == len(range(0, DQ._TOT8, 97)) + 1
    assert len({DQ.sottoclasse(c) for c in DQ.elenca(0, DQ._TOT3)}) == 32     # giro 22: + 6 sottoclassi .../prima2
    assert len({DQ.sottoclasse(c) for c in DQ.elenca(0, DQ._TOT5)}) == 63     # giro 24: + 26 tratti e 5 prima2_avvio2
    assert len({DQ.sottoclasse(c) for c in DQ.elenca(0, DQ._TOT8)}) == 106    # giro 26: + 32 prima2_* e 11 attesa1
    assert len({DQ.sottoclasse(c) for c in DQ.elenca()}) == 128    # estensione QA: + 22 QA/...
    assert [c['id'] for c in D.elenca('Q', 100, 103)] == [DQ.caso(i)['id'] for i in range(100, 103)]
    for x in ('Q|UMID|DELTA|s0|a6|L3.7|press|6|87.1', 'Q|UMID|DELTA|s0|a6|L3.7|press|6|8.9'):
        with pytest.raises(KeyError):
            D.caso_da_id(x)     # fuori dalla finestra continua (giro 24: da 38,0 a 87,0 s; giro 26: attesa1 da 37,0;
    #                             estensione QA: da 9,0 s)
    assert D.indice('Q|UMID|DELTA|s0|a6|L3.7|press|6|36.9') >= DQ._TOT8      # estensione QA (prima: fuori)


def test_tempi_e_scenario():
    assert DQ.tempi('UMID', 'DELTA') == (10.0, 38.0, 44.0, 48.0, 82.0, 86.0, 118.0, 146.0)
    assert DQ.punti('UMID', 'DELTA') == [('avvio2', 48.0), ('durante2', 54.0), ('memoria2', 78.0), ('rientro2', 82.0),
                                         ('fine2', 86.0)]
    assert DQ.punti('CO2', 'CONG') == [('avvio2', 24.0), ('durante2', 30.0), ('fine2', 54.0)]
    c = D.caso_da_id('Q|UMID|DELTA|s0|a6|L3.7|press|6|54.0')
    sc = D.scenario(c)
    assert sc['setup'][-2:] == [['select', DQ.S_UMID, 'Notturna'], ['press', 0]]
    assert sc['timeline'] == [[10.0, ['env', {'ui': 80.0}]], [44.0, ['env', {'te': -5.0}]], [54.0, ['press', 6]],
                              [82.0, ['env', {'te': 10.0}]], [118.0, ['env', {'ui': 50.0}]]]
    assert [x[1] for x in sc['checks']] == ['s2_on', 's1_on', 's2_off', 's1_off'] and sc['end'] == 183.0
    assert D.sottoclasse(c) == 'Q/UMID+DELTA/durante2'


def test_punto_prima2():
    """Giro 22 (g22-d, DQ5): casi prima2, scelta durante A1 da 12 a 8 s prima del comando d'avvio di A2, con A2 che parte
    almeno 18 s dopo l'avvio di A1; id con «|prima2» in fondo, indici dopo i 17.472 casi dei punti di A2."""
    assert DQ.tempi('CO2', 'DELTA', tardi=True) == (10.0, 18.0, 32.0, 36.0, 70.0, 74.0, 106.0, 114.0)
    assert DQ.tempi('CO2', 'CONG', tardi=True) == (10.0, 18.0, 36.0, 36.0, 66.0, 66.0, 98.0, 106.0)
    assert DQ.tempi('UMID', 'PDR', tardi=True) == DQ.tempi('UMID', 'PDR')     # gia' 22 s dopo l'avvio di A1
    assert DQ.punti_tardi('CO2', 'DELTA') == [('prima2', 26.0)] and DQ.punti_tardi('UMID', 'PDR') == [('prima2', 50.0)]
    assert {k: len(DQ._istanti_tardi(*k)) for k in DQ.COPPIE} == {k: 41 for k in DQ.COPPIE}
    ids = [DQ.caso(i)['id'] for i in range(DQ._TOT1, DQ._TOT2)]
    assert len(ids) == len(set(ids)) == 7872 and all(x.endswith('|prima2') for x in ids)
    c = D.caso_da_id('Q|CO2|DELTA|s3|a2|L0.5|press|0|26.0|prima2')
    assert (c['t2_on'], c['t2_off'], c['t_off'], c['end'], c['punto']) == (32.0, 70.0, 106.0, 151.0, 'prima2')
    assert D.indice(c['id']) >= DQ._TOT1 and D.sottoclasse(c) == 'Q/CO2+DELTA/prima2'
    sc = D.scenario(c)
    assert sc['timeline'] == [[10.0, ['env', {'co2': 1500.0}]], [26.0, ['press', 0]], [32.0, ['env', {'te': -5.0}]],
                              [70.0, ['env', {'te': 10.0}]], [106.0, ['env', {'co2': 500.0}]]]
    # stesso istante di un caso dei punti di A2 (avvio2 del Δ Temp. con gli Inquinanti sotto: 27,0-29,0 s): id diversi
    assert D.caso_da_id('Q|CO2|DELTA|s3|a2|L0.5|press|0|27.5')['t2_on'] == 24.0
    assert D.caso_da_id('Q|CO2|DELTA|s3|a2|L0.5|press|0|27.5|prima2')['t2_on'] == 32.0
    with pytest.raises(KeyError):
        D.caso_da_id('Q|CO2|DELTA|s3|a2|L0.5|press|0|75.1|prima2')     # fuori dalla finestra (giro 26: 17,0-75,0 s)


def test_finestra_prima2_allargata():
    """Giro 23 (g23-m, rapporto g22-d par. 11 punto 2): la finestra prima2 va da 18 a 8 s prima del comando d'avvio di
    A2 (101 istanti: la classe DQ5 intera, Velocita' 0 da 17,9 a 10 s prima); i 60 istanti nuovi per blocco hanno lo
    stesso id «|prima2», la stessa sottoclasse e gli stessi tempi del caso, indici dopo i 25.344 casi del giro 22 (che
    non cambiano)."""
    assert {k: len(DQ._istanti_larghi(*k)) for k in DQ.COPPIE} == {k: 60 for k in DQ.COPPIE}
    for A1, A2 in DQ.COPPIE:
        ist = [t for _, t in DQ.istanti_prima2(A1, A2)]
        _, t1a, _, t2a, _, _, _, _ = DQ.tempi(A1, A2, tardi=True)
        assert len(ist) == len(set(ist)) == 101
        assert ist[0] == round(t2a - 18.0, 1) and ist[-1] == round(t2a - 8.0, 1) and ist[0] >= t1a
        assert (ist[0] == t1a) == ((A1, A2) != ('UMID', 'PDR'))       # Umidita' + Lim. Δ PdR: 4 s dopo l'avvio di A1
        assert sorted(DQ._istanti_tardi(A1, A2) + DQ._istanti_larghi(A1, A2)) == sorted(DQ.istanti_prima2(A1, A2))
    assert DQ._TOT3 - DQ._TOT2 == 11520 and DQ._TOT3 - DQ._TOT1 == 19392 == 101 * 6 * 32
    nuovi = [DQ.caso(i)['id'] for i in range(DQ._TOT2, DQ._TOT3)]
    vecchi = {DQ.caso(i)['id'] for i in range(DQ._TOT1, DQ._TOT2)}
    assert len(set(nuovi)) == 11520 and not set(nuovi) & vecchi and all(x.endswith('|prima2') for x in nuovi)
    # indici dei casi del giro 22 invariati (primo e ultimo caso prima2 del giro 22), poi i casi nuovi
    assert DQ.caso(17472)['id'] == 'Q|UMID|CONG|s0|a6|L0.5|card_u|0|44.0|prima2'
    assert DQ.caso(25343)['id'] == 'Q|CO2|DELTA|s3|a2|L3.7|press|6|28.0|prima2'
    assert DQ.caso(25344)['id'] == 'Q|UMID|CONG|s0|a6|L0.5|card_u|0|38.0|prima2'
    assert DQ.caso(36863)['id'] == 'Q|CO2|DELTA|s3|a2|L3.7|press|6|23.9|prima2'
    c, c26 = D.caso_da_id('Q|CO2|DELTA|s3|a2|L0.5|press|0|20.0|prima2'), D.caso_da_id(
        'Q|CO2|DELTA|s3|a2|L0.5|press|0|26.0|prima2')
    fuori = ('id', 't_c', 'n')
    assert {k: v for k, v in c.items() if k not in fuori} == {k: v for k, v in c26.items() if k not in fuori}
    assert DQ._TOT3 > D.indice(c['id']) >= DQ._TOT2 and D.sottoclasse(c) == 'Q/CO2+DELTA/prima2'
    assert D.scenario(c)['timeline'] == [[10.0, ['env', {'co2': 1500.0}]], [20.0, ['press', 0]],
                                         [32.0, ['env', {'te': -5.0}]], [70.0, ['env', {'te': 10.0}]],
                                         [106.0, ['env', {'co2': 500.0}]]]
    assert D.caso_da_id('Q|UMID|PDR|s0|a6|L0.5|press|0|42.0|prima2')['t2_on'] == 44.0
    for x in ('Q|CO2|DELTA|s3|a2|L0.5|press|0|16.9|prima2', 'Q|UMID|DELTA|s0|a6|L0.5|press|0|36.9|prima2'):
        assert D.indice(x) >= DQ._TOT8 and D.indice(x, 'QA') >= 0      # estensione QA (prima: fuori dal dominio)
    for x in ('Q|CO2|DELTA|s3|a2|L0.5|press|0|8.9|prima2', 'Q|CO2|DELTA|s3|a2|L0.5|press|0|75.1|prima2',
              'Q|UMID|PDR|s0|a6|L0.5|press|0|41.9|prima2', 'Q|UMID|DELTA|s0|a6|L0.5|press|0|8.9|prima2'):
        with pytest.raises(KeyError):
            D.caso_da_id(x)


def test_matrice_con_la_classe_q():
    m, p, tot = matrice.costruisci(dict(matrice.PREDEFINITI, dominio='dominio', classi={'Q': 1}))
    assert tot == {'Q': 267232} and len(m) == 1 and m[0]['classe'] == 'Q'     # estensione QA: 194.272 + 72.960
    m, p, tot = matrice.costruisci(dict(matrice.PREDEFINITI, dominio='dominio', classi={'Q': 16}))
    lotti = [comune.intervallo(267232, x['lotto'], 16) for x in m]
    assert len(m) == 16 and lotti[0] == (0, 16702) and lotti[-1] == (250530, 267232)     # Q:16 con QA
    assert all(b - a == 16702 for a, b in lotti) and sum(b - a for a, b in lotti) == 267232
    assert all(lotti[k][1] == lotti[k + 1][0] for k in range(15))
    m, p, tot = matrice.costruisci(dict(matrice.PREDEFINITI, dominio='dominio', classi={'QA': 6}))
    lotti = [comune.intervallo(72960, x['lotto'], 6) for x in m]
    assert tot == {'QA': 72960} and len(m) == 6 and all(b - a == 12160 for a, b in lotti)


def test_domande_qq_nelle_scelte():
    for q in ('QQ1', 'QQ2', 'QQ3', 'QQ4', 'QQ5'):
        assert q in MQ.DOMANDE
        s = S.SCELTE[q]
        assert s['scelta'] == 'A' and s['principale'] == 'A' and s['etichette'] == {q: 'B'}
        assert set(s['opzioni']) == {'A', 'B'} and s['stato'] == S.DECISO_23_12


def test_s1_giusto_e_la_fine_di_s1_sbagliata():
    assert _valuta(S1_UMID_DELTA) == dict(esito='giusto', motivi=[], istanti_diversi=0)
    g = copy.deepcopy(S1_UMID_DELTA)
    g['snaps']['final'] = [1, True]          # la fine di S1 prima del giro 19: la Velocita' 1 del Δ Temp.
    v = _valuta(g)
    assert v['esito'] == 'sbagliato' and v['motivi'][0].startswith("FIN: velocita' finale 1, attesa 0")


def test_dq1_difetto_del_codice():
    v = _valuta(DQ1_CO2_DELTA)
    assert v['esito'] == 'sbagliato'
    assert v['motivi'][0].startswith("FIN: velocita' finale 3, attesa 0")
    assert v['motivi'][1].startswith('V1: VMC a 3 prima del rientro di A1, attesa 1')


def test_qq2_lettura_a_giusta_b_sbagliata(monkeypatch):
    assert _valuta(QQ2_CO2_CONG)['esito'] == 'giusto'
    monkeypatch.setitem(S.SCELTE['QQ2'], 'scelta', 'B')
    v = _valuta(QQ2_CO2_CONG)
    assert v['esito'] == 'sbagliato' and v['motivi'][0].startswith('QQ2 scelta B')


def test_qq1_qq3_lettura_a(monkeypatch):
    assert _valuta(QQ1_UMID_CO2)['esito'] == 'giusto'
    for q in ('QQ1', 'QQ3'):
        monkeypatch.setitem(S.SCELTE[q], 'scelta', 'B')
        v = _valuta(QQ1_UMID_CO2)
        assert v['esito'] == 'sbagliato' and v['motivi'][0].startswith(f'{q} scelta B')
        monkeypatch.setitem(S.SCELTE[q], 'scelta', 'A')


def test_qq4_e_dq3(monkeypatch):
    assert _valuta(QQ4_UMID_CONG)['esito'] == 'giusto'
    v = _valuta(QQ4B_UMID_CONG)
    assert v['esito'] == 'sbagliato' and v['motivi'][0].startswith('QQ4 scelta A')
    v = _valuta(DQ3_UMID_CONG)
    assert v['esito'] == 'sbagliato' and v['motivi'][0].startswith("FIN: velocita' finale 0, attesa 3")
    monkeypatch.setitem(S.SCELTE['QQ4'], 'scelta', 'B')
    v = _valuta(QQ4_UMID_CONG)
    assert v['esito'] == 'sbagliato' and v['motivi'][0].startswith('QQ4 scelta B')
    assert _valuta(QQ4B_UMID_CONG)['esito'] == 'giusto'
    assert _valuta(DQ3_UMID_CONG)['esito'] == 'sbagliato'


def test_dq5_ripresa_degli_inquinanti_dopo_il_delta(monkeypatch):
    """Giro 22 (g22-d, DQ5): sulla base a fine Inquinanti la Velocita' 1 (sbagliato, A27 e decisione 1), dopo la
    correzione 0 (giusto)."""
    v = _valuta(DQ5_CO2_DELTA_BASE)
    assert v['esito'] == 'sbagliato' and v['motivi'][0].startswith("FIN: velocita' finale 1, attesa 0")
    assert DQ5_CO2_DELTA_BASE['snaps']['final'][0] == 1 and DQ5_CO2_DELTA_DOPO['snaps']['final'][0] == 0
    assert _valuta(DQ5_CO2_DELTA_DOPO) == dict(esito='giusto', motivi=[], istanti_diversi=0)
    for q in ('QQ1', 'QQ2', 'QQ3', 'QQ4'):          # nessuna domanda decide il caso
        monkeypatch.setitem(S.SCELTE[q], 'scelta', 'B')
        assert _valuta(DQ5_CO2_DELTA_DOPO)['esito'] == 'giusto'
        monkeypatch.setitem(S.SCELTE[q], 'scelta', 'A')


def test_umidita_da_0_riavvio_prima_dell_allerta_sopra(monkeypatch):
    """Giro 22 (g22-d): riavvio dell'Umidita' gia' fatto prima dell'allerta sopra, QQ1 non decide (RQ_umid0_prima);
    riavvio non ancora letto all'avvio dell'allerta sopra, QQ1 decide."""
    assert _valuta(UMID0_DELTA_PRIMA2)['esito'] == 'giusto'
    assert _valuta(UMID0_CONG_PRIMA2)['esito'] == 'giusto'
    monkeypatch.setitem(S.SCELTE['QQ1'], 'scelta', 'B')
    assert _valuta(UMID0_DELTA_PRIMA2)['esito'] == 'giusto'
    v = _valuta(UMID0_CONG_PRIMA2)
    assert v['esito'] == 'sbagliato' and v['motivi'][0].startswith('QQ1 scelta B')


def test_tasto_allo_stesso_istante_dell_avvio_di_a1():
    """Giro 23 (g23-m): tasto della finestra Telecomando nello stesso istante del comando d'avvio di A1 (RQ_avvio1, come la
    Classe A, punto 9 e Q11 di decisioni.md)."""
    for g, fin in ((P9_UMID_CONG, 6), (P9_CO2_DELTA, 1)):
        assert g['snaps']['final'][0] == fin
        c = D.caso_da_id(g['id'])
        assert c['t_c'] == c['t_on'] + (28.0 if c['A'] == 'UMID' else 8.0)
        assert [a['nome'] for a in MQ.prevedi(c, MQ.M.Fatti(g, c['s0']))] == ['avvio1:uso:punto9']
        assert _valuta(g) == dict(esito='giusto', motivi=[], istanti_diversi=0)
    g = copy.deepcopy(P9_UMID_CONG)
    g['snaps']['final'] = [0, True]          # lettura «dopo l'avvio» (velocita' di avvio: non cambia nulla): non ammessa
    v = _valuta(g)
    assert v['esito'] == 'sbagliato' and v['motivi'][0].startswith("FIN: velocita' finale 0, attesa 6")
    c = D.caso_da_id(Q11_UMID_DELTA['id'])
    alts = MQ.prevedi(c, MQ.M.Fatti(Q11_UMID_DELTA, 0))
    assert {(a['nome'], a['finale'], tuple(a['amb'])) for a in alts} >= {('avvio1:uso:Q11', 3, ('Q11',))}
    assert {a['finale'] for a in alts} == {3} and _valuta(Q11_UMID_DELTA)['esito'] == 'giusto'
    # un istante dopo il comando d'avvio la regola non vale piu'
    c = dict(D.caso_da_id(P9_UMID_CONG['id']), t_c=38.1)
    assert all(not a['nome'].startswith('avvio1') for a in MQ.prevedi(c, MQ.M.Fatti(P9_UMID_CONG, 0)))


def test_velocita_1_con_il_comando_d_avvio_degli_inquinanti_in_viaggio():
    """Giro 23 (g23-m): Inquinanti da 0, Velocita' 1 dalla finestra Telecomando prima che la VMC esegua il loro comando
    d'avvio: non cambia nulla (RQ_inq_a1_viaggio, come la Classe A R_P6_vel1), non QC6; con il Congelamento sopra il codice
    finisce a 0 (giusto), con il Δ Temp. sopra a 1 (sbagliato: DQ6, anche con il comando gia' eseguito e non ancora letto)."""
    c = D.caso_da_id(VIAGGIO_CO2_CONG['id'])
    F = MQ.M.Fatti(VIAGGIO_CO2_CONG, 0)
    assert F.vel_a(c['t_c'], prima=True) == 0                      # VMC ancora ferma: comando d'avvio in viaggio
    alts = MQ.prevedi(c, F)
    assert {a['finale'] for a in alts} == {0} and all('QC6' not in a['amb'] for a in alts)
    assert any('RQ_inq_a1_viaggio' in a['regole'] for a in alts)
    assert _valuta(VIAGGIO_CO2_CONG) == dict(esito='giusto', motivi=[], istanti_diversi=0)
    for g in (DQ6_CO2_DELTA_L37, DQ6_CO2_DELTA_L05):
        assert g['snaps']['final'][0] == 1
        v = _valuta(g)
        assert v['esito'] == 'sbagliato' and v['motivi'][0].startswith("FIN: velocita' finale 1, attesa 0")


def test_dq5_nella_finestra_allargata():
    """Giro 23 (g23-m): DQ5 16 s prima del comando d'avvio del Δ Temp. (fuori dalla finestra del giro 22): sbagliato sul
    codice b0b7e38, giusto su 0d9aa0f (correzione di g22-d), con ogni lettera di QQ1-QQ4."""
    assert DQ.indice(DQ5_LARGA_BASE['id']) >= DQ._TOT2
    v = _valuta(DQ5_LARGA_BASE)
    assert v['esito'] == 'sbagliato' and v['motivi'][0].startswith("FIN: velocita' finale 1, attesa 0")
    assert _valuta(DQ5_LARGA_DOPO) == dict(esito='giusto', motivi=[], istanti_diversi=0)


def test_finestra_continua():
    """Giro 24 (g24-m, rapporto g23-c par. 6 e 9): la scelta cade a ogni istante di 0,1 s dal comando d'avvio di A1 a
    1,0 s dopo il comando di fine di A2 con i tempi normali, e da 18,0 s prima a 1,0 s dopo il comando d'avvio di A2 con
    i tempi di prima2; gli istanti nuovi (fra le finestre dei punti: sottoclassi Q/<A1>+<A2>/tra_*; prima2_avvio2) hanno
    l'id dei casi con gli stessi tempi, indici dopo i 36.864 casi di prima (che non cambiano)."""
    per_coppia = {k: len(DQ._istanti_continui(*k)) for k in DQ.COPPIE}
    assert per_coppia == {('UMID', 'CONG'): 308, ('UMID', 'DELTA'): 386, ('UMID', 'CO2'): 506, ('UMID', 'PDR'): 645,
                          ('CO2', 'CONG'): 308, ('CO2', 'DELTA'): 386}
    assert sum(per_coppia.values()) * 32 == DQ._TOT4 - DQ._TOT3 == 81248
    assert {k: len(DQ._istanti_prima2_avvio2(*k)) for k in DQ.COPPIE} == {
        k: (0 if k == ('UMID', 'PDR') else 90) for k in DQ.COPPIE}
    assert DQ._TOT5 - DQ._TOT4 == 14400 == 5 * 90 * 32
    for A1, A2 in DQ.COPPIE:
        _, t1a, _, _, _, t2e, _, _ = DQ.tempi(A1, A2)
        ist = [t for _, t in DQ.istanti_continui(A1, A2)]
        assert ist == [round(t1a + j * 0.1, 1) for j in range(int(round((t2e + 1.0 - t1a) * 10)) + 1)]
        t2a_p = DQ.tempi(A1, A2, tardi=True)[3]
        ist = [t for _, t in DQ.istanti_continui(A1, A2, tardi=True)]
        if (A1, A2) == ('UMID', 'PDR'):      # tempi di prima2 = tempi normali: la finestra continua normale li contiene
            assert DQ.tempi(A1, A2, tardi=True) == DQ.tempi(A1, A2) and ist[0] == 42.0 and ist[-1] == 52.0
        else:
            t2e_p = DQ.tempi(A1, A2, tardi=True)[5]     # giro 26: con i tempi di prima2 fino a t2e + 1,0 s
            assert ist == [round(t2a_p - 18.0 + j * 0.1, 1) for j in range(int(round((t2e_p - t2a_p + 19.0) * 10)) + 1)]
    # i 36.864 casi di prima nello stesso ordine (primi e ultimi), poi i nuovi
    assert DQ.caso(36863)['id'] == 'Q|CO2|DELTA|s3|a2|L3.7|press|6|23.9|prima2'
    assert DQ.caso(36864)['id'] == 'Q|UMID|CONG|s0|a6|L0.5|card_u|0|38.0'
    assert DQ.caso(118111)['id'] == 'Q|CO2|DELTA|s3|a2|L3.7|press|6|64.9'
    assert DQ.caso(118112)['id'] == 'Q|UMID|CONG|s0|a6|L0.5|card_u|0|48.1|prima2'
    assert DQ.caso(132511)['id'] == 'Q|CO2|DELTA|s3|a2|L3.7|press|6|37.0|prima2'
    nuovi = [DQ.caso(i)['id'] for i in range(DQ._TOT3, DQ._TOT5)]
    assert len(set(nuovi)) == 95648 and not set(nuovi) & {DQ.caso(i)['id'] for i in range(DQ._TOT3)}
    # stessi tempi e stesso scenario (a parte la scelta) dei casi dei punti
    c, c0 = D.caso_da_id('Q|UMID|DELTA|s0|a6|L3.7|press|6|70.0'), D.caso_da_id('Q|UMID|DELTA|s0|a6|L3.7|press|6|54.0')
    fuori = ('id', 't_c', 'n', 'punto')
    assert {k: v for k, v in c.items() if k not in fuori} == {k: v for k, v in c0.items() if k not in fuori}
    assert D.indice(c['id']) >= DQ._TOT3 and D.sottoclasse(c) == 'Q/UMID+DELTA/tra_durante2_memoria2'
    assert D.scenario(c)['timeline'] == [[10.0, ['env', {'ui': 80.0}]], [44.0, ['env', {'te': -5.0}]],
                                         [70.0, ['press', 6]], [82.0, ['env', {'te': 10.0}]],
                                         [118.0, ['env', {'ui': 50.0}]]]
    sotto = {x: D.sottoclasse(D.caso_da_id(f'Q|UMID|DELTA|s0|a6|L3.7|press|6|{x}')) for x in
             ('38.0', '46.9', '49.1', '52.9', '55.1', '76.9', '79.1', '80.9', '83.1', '84.9', '87.0')}
    assert sotto == {'38.0': 'Q/UMID+DELTA/tra_avvio1_avvio2', '46.9': 'Q/UMID+DELTA/tra_avvio1_avvio2',
                     '49.1': 'Q/UMID+DELTA/tra_avvio2_durante2', '52.9': 'Q/UMID+DELTA/tra_avvio2_durante2',
                     '55.1': 'Q/UMID+DELTA/tra_durante2_memoria2', '76.9': 'Q/UMID+DELTA/tra_durante2_memoria2',
                     '79.1': 'Q/UMID+DELTA/tra_memoria2_rientro2', '80.9': 'Q/UMID+DELTA/tra_memoria2_rientro2',
                     '83.1': 'Q/UMID+DELTA/tra_rientro2_fine2', '84.9': 'Q/UMID+DELTA/tra_rientro2_fine2',
                     '87.0': 'Q/UMID+DELTA/fine2'}
    assert D.sottoclasse(D.caso_da_id('Q|CO2|CONG|s0|a2|L0.5|card_u|1|40.0')) == 'Q/CO2+CONG/tra_durante2_fine2'
    # Umidita' + Lim. Δ PdR: gli istanti prima2 (42,0-52,0 s, stessi tempi) restano con «|prima2», senza doppioni
    assert D.sottoclasse(D.caso_da_id('Q|UMID|PDR|s0|a6|L0.5|press|0|41.9')) == 'Q/UMID+PDR/tra_avvio1_avvio2'
    assert D.sottoclasse(D.caso_da_id('Q|UMID|PDR|s0|a6|L0.5|press|0|52.1')) == 'Q/UMID+PDR/tra_avvio1_avvio2'
    for x in ('Q|UMID|PDR|s0|a6|L0.5|press|0|45.0', 'Q|UMID|PDR|s0|a6|L0.5|press|0|55.0|prima2'):
        with pytest.raises(KeyError):
            D.caso_da_id(x)
    # tempi di prima2: da 7,9 s prima a 1,0 s dopo il comando d'avvio di A2
    c, c26 = D.caso_da_id('Q|CO2|DELTA|s3|a2|L0.5|press|0|37.0|prima2'), D.caso_da_id(
        'Q|CO2|DELTA|s3|a2|L0.5|press|0|26.0|prima2')
    assert {k: v for k, v in c.items() if k not in fuori} == {k: v for k, v in c26.items() if k not in fuori}
    assert D.indice(c['id']) >= DQ._TOT4 and D.sottoclasse(c) == 'Q/CO2+DELTA/prima2_avvio2'
    assert D.sottoclasse(D.caso_da_id('Q|CO2|DELTA|s3|a2|L0.5|press|0|28.1|prima2')) == 'Q/CO2+DELTA/prima2_avvio2'


def test_qq5_velocita_1_nello_stesso_istante_del_congelamento(monkeypatch):
    """Giro 24 (g24-m): Inquinanti partiti da 0, Velocita' 1 dalla finestra Telecomando nello stesso istante del comando
    del Congelamento, VMC ancora a 1 (il tasto arriva alla VMC prima del comando 0): domanda QQ5, proposta A (velocita'
    in uso: a fine Inquinanti 0, come fa il codice); con la B (scelta durante il Congelamento: QQ2) il caso e' sbagliato.
    0,1 s dopo il comando vale QQ2 (finale 1), senza QQ5."""
    for g in (QQ5_VECCHIO, QQ5_NUOVO):
        c = D.caso_da_id(g['id'])
        assert g['snaps']['final'][0] == 0 and c['t_c'] == c['t2_on'] and c['A2'] == 'CONG'
        F = MQ.M.Fatti(g, 0)
        assert F.vel_a(c['t_c'], prima=True) == 1
        alts = MQ.prevedi(c, F)
        assert {(a['finale'], tuple(a['amb'])) for a in alts} == {(0, ('QQ5=A',)), (1, ('QQ2=A', 'QQ5')),
                                                                  (0, ('QQ2', 'QQ5'))}
        assert _valuta(g) == dict(esito='giusto', motivi=[], istanti_diversi=0)
    assert DQ._TOT1 > D.indice(QQ5_VECCHIO['id']) and D.indice(QQ5_NUOVO['id']) >= DQ._TOT4
    assert _valuta(QQ2_DOPO_CONG) == dict(esito='giusto', motivi=[], istanti_diversi=0)
    c = D.caso_da_id(QQ2_DOPO_CONG['id'])
    assert all('QQ5' not in x for a in MQ.prevedi(c, MQ.M.Fatti(QQ2_DOPO_CONG, 0)) for x in a['amb'])
    monkeypatch.setitem(S.SCELTE['QQ5'], 'scelta', 'B')
    for g in (QQ5_VECCHIO, QQ5_NUOVO):
        assert _valuta(g)['esito'] == 'sbagliato'
    assert _valuta(QQ2_DOPO_CONG)['esito'] == 'giusto'


def test_prima2_fino_alla_fine_di_a2_e_attesa1():
    """Giro 26 (g26-m; rapporto g24-m par. 9 punto 3 e rapporto g25-d par. 7 punto 4): con i tempi di prima2 la scelta
    cade anche da 1,1 s dopo il comando d'avvio di A2 fino a 1,0 s dopo il suo comando di fine (memoria dell'avvio di A1
    gia' fatta all'avvio di A2: 1.820 istanti, 58.240 casi, sottoclassi prima2_<punto> e prima2_tra_<punto>_<punto>), e
    nell'ultimo secondo dell'attesa dell'avvio di A1 (t1a - 1,0 .. t1a - 0,1 s) con i tempi normali (attesa1: 6 coppie,
    1.920 casi) e con quelli di prima2 (prima2_attesa1: 5 coppie, 1.600 casi). Indici dopo i 132.512 casi di prima (che
    non cambiano), id unici."""
    per_coppia = {k: len(DQ._istanti_prima2_fine2(*k)) for k in DQ.COPPIE}
    assert per_coppia == {('UMID', 'CONG'): 300, ('UMID', 'DELTA'): 380, ('UMID', 'CO2'): 460, ('UMID', 'PDR'): 0,
                          ('CO2', 'CONG'): 300, ('CO2', 'DELTA'): 380}
    assert sum(per_coppia.values()) == 1820 and DQ._TOT6 - DQ._TOT5 == 1820 * 32 == 58240
    assert {k: len(DQ._istanti_attesa1(*k)) for k in DQ.COPPIE} == {k: 10 for k in DQ.COPPIE}
    assert {k: len(DQ._istanti_attesa1(*k, tardi=True)) for k in DQ.COPPIE} == {
        k: (0 if k == ('UMID', 'PDR') else 10) for k in DQ.COPPIE}
    assert DQ._TOT7 - DQ._TOT6 == 1920 and DQ._TOT8 - DQ._TOT7 == 1600
    for A1, A2 in DQ.COPPIE:
        _, t1a, _, t2a, _, t2e, _, _ = DQ.tempi(A1, A2, tardi=True)
        p = [t for _, t in DQ._istanti_prima2_fine2(A1, A2)]
        if p:
            assert p == [round(t2a + 1.1 + j * 0.1, 1) for j in range(len(p))] and p[-1] == round(t2e + 1.0, 1)
        assert [t for _, t in DQ._istanti_attesa1(A1, A2)] == [round(t1a - 1.0 + j * 0.1, 1) for j in range(10)]
    # i 132.512 casi di prima nello stesso ordine, poi i nuovi
    assert DQ.caso(132511)['id'] == 'Q|CO2|DELTA|s3|a2|L3.7|press|6|37.0|prima2'
    assert DQ.caso(132512)['id'] == 'Q|UMID|CONG|s0|a6|L0.5|card_u|0|57.1|prima2'
    assert DQ.caso(190751)['id'] == 'Q|CO2|DELTA|s3|a2|L3.7|press|6|75.0|prima2'
    assert DQ.caso(190752)['id'] == 'Q|UMID|CONG|s0|a6|L0.5|card_u|0|37.0'
    assert DQ.caso(194271)['id'] == 'Q|CO2|DELTA|s3|a2|L3.7|press|6|17.9|prima2'
    nuovi = [DQ.caso(i)['id'] for i in range(DQ._TOT5, DQ._TOT8)]
    assert len(set(nuovi)) == 61760 and not set(nuovi) & {DQ.caso(i)['id'] for i in range(DQ._TOT5)}
    # stessi tempi del caso prima2 della stessa coppia e scenario con la scelta al suo istante
    fuori = ('id', 't_c', 'n', 'punto')
    c, c26 = D.caso_da_id('Q|CO2|CONG|s0|a2|L3.7|card_u|1|50.0|prima2'), D.caso_da_id(
        'Q|CO2|CONG|s0|a2|L3.7|card_u|1|26.0|prima2')
    assert {k: v for k, v in c.items() if k not in fuori} == {k: v for k, v in c26.items() if k not in fuori}
    assert D.indice(c['id']) >= DQ._TOT5 and D.sottoclasse(c) == 'Q/CO2+CONG/prima2_tra_durante2_fine2'
    assert D.scenario(c)['timeline'] == [[10.0, ['env', {'co2': 1500.0}]], [36.0, ['env', {'te': -19.0}]],
                                         [50.0, ['card_u', 1]], [66.0, ['env', {'te': 10.0}]],
                                         [98.0, ['env', {'co2': 500.0}]]]
    sotto = {x: D.sottoclasse(D.caso_da_id(f'Q|UMID|DELTA|s0|a6|L3.7|press|6|{x}|prima2')) for x in
             ('57.0', '57.1', '61.0', '61.1', '63.0', '63.1', '84.9', '85.0', '87.0', '87.1', '88.9', '89.0',
              '91.0', '91.1', '92.9', '93.0', '95.0', '37.0', '37.9')}
    assert sotto == {'57.0': 'Q/UMID+DELTA/prima2_avvio2', '57.1': 'Q/UMID+DELTA/prima2_tra_avvio2_durante2',
                     '61.0': 'Q/UMID+DELTA/prima2_durante2', '61.1': 'Q/UMID+DELTA/prima2_durante2',
                     '63.0': 'Q/UMID+DELTA/prima2_durante2', '63.1': 'Q/UMID+DELTA/prima2_tra_durante2_memoria2',
                     '84.9': 'Q/UMID+DELTA/prima2_tra_durante2_memoria2', '85.0': 'Q/UMID+DELTA/prima2_memoria2',
                     '87.0': 'Q/UMID+DELTA/prima2_memoria2', '87.1': 'Q/UMID+DELTA/prima2_tra_memoria2_rientro2',
                     '88.9': 'Q/UMID+DELTA/prima2_tra_memoria2_rientro2', '89.0': 'Q/UMID+DELTA/prima2_rientro2',
                     '91.0': 'Q/UMID+DELTA/prima2_rientro2', '91.1': 'Q/UMID+DELTA/prima2_tra_rientro2_fine2',
                     '92.9': 'Q/UMID+DELTA/prima2_tra_rientro2_fine2', '93.0': 'Q/UMID+DELTA/prima2_fine2',
                     '95.0': 'Q/UMID+DELTA/prima2_fine2', '37.0': 'Q/UMID+DELTA/prima2_attesa1',
                     '37.9': 'Q/UMID+DELTA/prima2_attesa1'}
    c = D.caso_da_id('Q|UMID|DELTA|s3|a6|L0.5|press|0|37.5')
    assert D.sottoclasse(c) == 'Q/UMID+DELTA/attesa1' and c['t2_on'] == 44.0 and D.indice(c['id']) >= DQ._TOT6
    assert D.scenario(c)['timeline'][:2] == [[10.0, ['env', {'ui': 80.0}]], [37.5, ['press', 0]]]
    assert D.caso_da_id('Q|UMID|DELTA|s3|a6|L0.5|press|0|37.5|prima2')['t2_on'] == 52.0
    for x in ('Q|UMID|DELTA|s3|a6|L0.5|press|0|36.9', 'Q|CO2|CONG|s0|a2|L3.7|card_u|1|16.9'):
        assert D.indice(x) >= DQ._TOT8 and D.sottoclasse(D.caso_da_id(x, 'QA')).endswith('/attesa1_resto')   # QA
    for x in ('Q|UMID|DELTA|s3|a6|L0.5|press|0|8.9', 'Q|UMID|DELTA|s3|a6|L0.5|press|0|95.1|prima2',
              'Q|UMID|PDR|s3|a6|L0.5|press|0|37.5|prima2', 'Q|UMID|PDR|s3|a6|L0.5|press|0|60.0|prima2',
              'Q|CO2|CONG|s0|a2|L3.7|card_u|1|8.9'):
        with pytest.raises(KeyError):
            D.caso_da_id(x)


def test_scelta_nell_attesa_dell_avvio_di_a1():
    """Giro 26 (g26-m; rapporto g25-d par. 7 punto 4): la scelta nell'ultimo secondo dell'attesa dell'avvio di A1 e' la
    velocita' in uso all'avvio di A1 (RQ_attesa1: A27 N.B. «UNA VELOCITA' SCELTA NEGLI ULTIMI SECONDI DI UN'ATTESA VALE
    ANCHE SE NON E' ANCORA STATA LETTA», come la Classe A, modello._con_uso; proposta del punto 5 per la Velocita' 0).
    Grezzi del codice 1561b0d:
    - Umidita' (avvio Notturna) dalla VMC ferma, Notturna dalla finestra Telecomando 0,5 s prima del comando d'avvio con
      la VMC lenta (il tasto arriva a 41,2 s, l'Umidita' lo aspetta e parte in moto): a fine Umidita' la Notturna (col
      modello della base, che la leggeva come scelta durante l'Umidita' partita da 0, era «sbagliato»: attesa 0);
    - Umidita' dalla Velocita' 3, Velocita' 0 dall'App 0,1 s prima del comando d'avvio (tempi di prima2): l'Umidita'
      parte dalla VMC ferma (Notturna, poi a fine Umidita' 0);
    - Inquinanti dalla VMC ferma, Velocita' 1 dalla finestra Telecomando 0,5 s prima: partono in moto e a fine
      Inquinanti resta la Velocita' 1."""
    for g, fin, sotto in ((ATTESA1_UMID_DELTA, 6, 'attesa1'), (ATTESA1_UMID_CONG_PRIMA2, 0, 'prima2_attesa1'),
                          (ATTESA1_CO2_CONG, 1, 'attesa1')):
        c = D.caso_da_id(g['id'])
        assert D.sottoclasse(c).endswith('/' + sotto) and c['t_c'] < MQ.tempi(c)[0] and D.indice(g['id']) >= DQ._TOT6
        assert g['snaps']['final'][0] == fin
        alts = MQ.prevedi(c, MQ.M.Fatti(g, c['s0']))
        assert all('RQ_attesa1' in a['regole'] or 'RQ_persa' in a['regole'] for a in alts)
        assert fin in {a['finale'] for a in alts if 'RQ_attesa1' in a['regole']}
        assert _valuta(g) == dict(esito='giusto', motivi=[], istanti_diversi=0)
    alts = MQ.prevedi(D.caso_da_id(ATTESA1_UMID_CONG_PRIMA2['id']), MQ.M.Fatti(ATTESA1_UMID_CONG_PRIMA2, 3))
    # App con la VMC lenta: la Velocita' 0 dura 3,8 s (fino all'arrivo della Notturna dell'Umidita'), non si perde
    assert {(a['finale'], a['v1']) for a in alts} == {(0, 6)}
    for g, fin in ((ATTESA1_UMID_DELTA, 0), (ATTESA1_CO2_CONG, 0)):
        h = copy.deepcopy(g)
        h['snaps']['final'] = [fin, True]       # la fine della lettura «scelta durante A1» (modello della base)
        v = _valuta(h)
        assert v['esito'] == 'sbagliato' and v['motivi'][0].startswith(f"FIN: velocita' finale {fin}, attesa ")
    # conferma C1 (come la Classe A): tasto della finestra Telecomando 0,1 s prima del comando d'avvio di A1, velocita'
    # diversa da quella di A1: valgono la velocita' in uso e le letture della scelta subito dopo l'avvio di A1
    c = D.caso_da_id(ATTESA1_DECIMO['id'])
    alts = MQ.prevedi(c, MQ.M.Fatti(ATTESA1_DECIMO, 3))
    assert {a['nome'].endswith('+stesso_decimo_avvio1') for a in alts} == {False, True}
    assert all('RQ_attesa1_decimo' in a['regole'] for a in alts if a['nome'].endswith('+stesso_decimo_avvio1'))
    assert _valuta(ATTESA1_DECIMO) == dict(esito='giusto', motivi=[], istanti_diversi=0)
    for g in (ATTESA1_UMID_DELTA, ATTESA1_CO2_CONG):        # 0,5 s prima: solo la velocita' in uso
        c = D.caso_da_id(g['id'])
        assert not any('RQ_attesa1_decimo' in a['regole'] for a in MQ.prevedi(c, MQ.M.Fatti(g, c['s0'])))


def test_estensione_qa():
    """Estensione QA (10.3.15 tre scelte, 24-12-2026): la scelta in tutta l'attesa dell'avvio di A1, da t1_on - 1,0 s
    a t1a - 1,1 s (l'ultimo secondo e' gia' attesa1 / prima2_attesa1), con i tempi normali (6 coppie) e con quelli di
    prima2 (5 coppie): (4 x 280 + 2 x 80 + 3 x 280 + 2 x 80) x 32 = 72.960 casi dopo i 194.272 di prima (indici e id
    che non cambiano: impronta della lista degli id di dominio_q.py di 86cdc09), id unici, indice(caso(i)) == i,
    classe QA del dominio con gli indici contati dall'inizio del tratto."""
    per = {k: (len(DQ._istanti_qa(*k)), len(DQ._istanti_qa(*k, tardi=True))) for k in DQ.COPPIE}
    assert per == {('UMID', 'CONG'): (280, 280), ('UMID', 'DELTA'): (280, 280), ('UMID', 'CO2'): (280, 280),
                   ('UMID', 'PDR'): (280, 0), ('CO2', 'CONG'): (80, 80), ('CO2', 'DELTA'): (80, 80)}
    assert (4 * 280 + 2 * 80 + 3 * 280 + 2 * 80) * 32 == 72960 == DQ.conta('QA') == D.conta('QA')
    assert DQ._TOT9 - DQ._TOT8 == 40960 and DQ.conta() - DQ._TOT9 == 32000
    assert DQ.TRATTI == {'Q': (0, 194272), 'QA': (194272, 267232)} and D.CLASSI['QA'] == DQ.DESCRIZIONE_QA
    for A1, A2 in DQ.COPPIE:
        t1_on, t1a = DQ.tempi(A1, A2)[:2]
        ist = [t for _, t in DQ._istanti_qa(A1, A2)]
        assert ist == [round(t1_on - 1.0 + j * 0.1, 1) for j in range(len(ist))] and ist[-1] == round(t1a - 1.1, 1)
        assert ist[-1] < DQ._istanti_attesa1(A1, A2)[0][1]
        assert {p for p, t in DQ._istanti_qa(A1, A2) if t < t1_on} == {'prima1'}
        assert {p for p, t in DQ._istanti_qa(A1, A2) if t >= t1_on} == {'attesa1_resto'}
    # indici vecchi invariati
    h = hashlib.sha256()
    for c in DQ.elenca(0, DQ._TOT8):
        h.update(c['id'].encode() + b'\n')
    assert h.hexdigest() == 'ae93475447de6a1d972864ebe66ead39de1c9dfe1ade97ac54b04ca07baf0ff8'
    assert DQ.caso(194271)['id'] == 'Q|CO2|DELTA|s3|a2|L3.7|press|6|17.9|prima2'
    # i casi nuovi: id unici, diversi da quelli di prima, indice e classe QA
    vecchi = {c['id'] for c in DQ.elenca(0, DQ._TOT8)}
    nuovi = [c['id'] for c in D.elenca('QA')]
    assert len(nuovi) == len(set(nuovi)) == 72960 and not set(nuovi) & vecchi
    for j in list(range(0, 72960, 89)) + [72959]:
        c = DQ.caso(DQ._TOT8 + j)
        assert c['id'] == nuovi[j] and c['n'] == DQ._TOT8 + j and D.indice(c['id']) == DQ._TOT8 + j
        assert D.indice(c['id'], 'QA') == j and D.caso_da_id(c['id'], 'QA') == c and c['classe'] == 'Q'
        assert D.sottoclasse(c) == f"QA/{c['A']}+{c['A2']}/{c['punto']}" and c['t_c'] < MQ.tempi(c)[0] - 1.0
    assert DQ.caso(194272)['id'] == 'Q|UMID|CONG|s0|a6|L0.5|card_u|0|9.0'
    assert DQ.caso(235231)['id'] == 'Q|CO2|DELTA|s3|a2|L3.7|press|6|16.9'
    assert DQ.caso(235232)['id'] == 'Q|UMID|CONG|s0|a6|L0.5|card_u|0|9.0|prima2'
    assert DQ.caso(267231)['id'] == 'Q|CO2|DELTA|s3|a2|L3.7|press|6|16.9|prima2'
    assert len({D.sottoclasse(c) for c in D.elenca('QA')}) == 22
    # stessi tempi dei casi attesa1 della stessa coppia; scenario con la scelta prima del sensore di A1
    fuori = ('id', 't_c', 'n', 'punto')
    for x, y in (('Q|UMID|DELTA|s3|a6|L0.5|press|0|9.0', 'Q|UMID|DELTA|s3|a6|L0.5|press|0|37.5'),
                 ('Q|UMID|DELTA|s3|a6|L0.5|press|0|20.0|prima2', 'Q|UMID|DELTA|s3|a6|L0.5|press|0|37.5|prima2')):
        a, b = D.caso_da_id(x), D.caso_da_id(y)
        assert {k: v for k, v in a.items() if k not in fuori} == {k: v for k, v in b.items() if k not in fuori}
    c = D.caso_da_id('Q|UMID|DELTA|s3|a6|L0.5|press|0|9.0')
    assert D.sottoclasse(c) == 'QA/UMID+DELTA/prima1'
    assert D.scenario(c)['timeline'][:2] == [[9.0, ['press', 0]], [10.0, ['env', {'ui': 80.0}]]]
    c = D.caso_da_id('Q|CO2|CONG|s0|a2|L3.7|card_u|6|10.0|prima2')
    assert D.sottoclasse(c) == 'QA/CO2+CONG/prima2_attesa1_resto'
    assert D.scenario(c)['timeline'][:2] == [[10.0, ['env', {'co2': 1500.0}]], [10.0, ['card_u', 6]]]
    for x in ('Q|UMID|DELTA|s3|a6|L0.5|press|0|8.9', 'Q|CO2|CONG|s0|a2|L3.7|card_u|1|8.9|prima2',
              'Q|UMID|PDR|s3|a6|L0.5|press|0|20.0|prima2'):
        with pytest.raises(KeyError):
            D.caso_da_id(x)
    with pytest.raises(KeyError):
        D.indice('Q|UMID|DELTA|s3|a6|L0.5|press|0|37.5', 'QA')      # attesa1 del giro 26: classe Q, non QA
