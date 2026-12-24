"""Classe Q del controllo completo: due allerte e UNA scelta durante la seconda (giro 20, agente g20-q, 22-12-2026).

Proposta del giro 19 (rapporto g19-s1 par. 5): la situazione di S1 della simulazione completa (Umidita' partita da 0,
Δ Temp. sopra, velocita' di avvio scelta dall'App durante il Δ Temp.: a fine Umidita' la VMC andava alla Velocita' 1
del Δ Temp. invece che a 0) non c'era nel controllo completo: la Classe B ha due allerte senza scelte, le Classi A e C
una allerta con una o due scelte. Qui una allerta A1 (sotto) e' in corso, una allerta A2 piu' importante (sopra: impone
la sua velocita' o la tiene e memorizza la scelta) parte e finisce mentre A1 e' ancora in corso, e una scelta cade
intorno ai comandi di A2; a fine A2 la velocita' riportata va ad A1, che la tratta con le sue regole fino alla sua fine.

Dominio (esaustivo sulle dimensioni scelte, sulla forma delle Classi B e C):
- coppie (A1 sotto, A2 sopra) di allerte con sensori indipendenti nel simulatore (dominio.GRUPPI_B) in cui A2 ha la
  priorita' su A1 (tabella delle priorita', A3, A4, A21) e gestisce la scelta con la sua cella:
    Umidita' + Congelamento, Umidita' + Δ Temp., Umidita' + Inquinanti CO₂, Umidita' + Lim. Δ PdR,
    Inquinanti CO₂ + Congelamento, Inquinanti CO₂ + Δ Temp.   (6 coppie)
  Fuori: Lim. Δ PdR sotto il Congelamento o il Δ Temp. (stesso sensore della temperatura esterna nel simulatore: la
  Classe B non le ha), Inquinanti VOC (stessa cella E6 di CO₂), Lim. Δ PdR + Inquinanti sopra (F6 «MANTIENE LA
  VELOCITA' IN USO», A28 N.B. e decisione 12 decidono loro la velocita' prima della scelta e la domanda QB8 e' ancora
  aperta: rapporto g20-q, punti che restano);
- tempi (secondi della timeline, istanti al decimo): A1 oltre soglia a 10,0 s, comando d'avvio t1a = 10 + TIMING(A1)
  (Umidita' 28, Inquinanti 8); A2 oltre soglia a t2_on = t1a + 6 (A1 gia' ferma alla sua velocita'), comando d'avvio
  t2a = t2_on + TIMING(A2) (Congelamento 0, Δ Temp. 4, Inquinanti 8, Lim. Δ PdR 16); rientro di A2 a
  t2_off = t2a + 30 + MEM(A2) (MEM = memorizzazione della velocita' scelta: Congelamento 0, Δ Temp. 4, Inquinanti 8,
  Lim. Δ PdR 16: C6, D6, E6, F6), comando di fine t2e = t2_off + TIMING(A2); rientro di A1 a t1_off = t2e + 32 (la
  velocita' riportata da A2 e' memorizzata da A1 e ferma: A21 4 s, E6 8 s, riavvii 4/8 s, giro di conferma, lettura
  dall'App), comando di fine t1e = t1_off + TIMING(A1); fine dell'osservazione t1e + 12 + 25 s;
- velocita' di partenza s0 in {0, 3} (VMC ferma: Umidita' e Inquinanti la avviano, G7 e E7 [NOTA 1]; VMC in moto:
  righe 8-13), Umidita' con [Set Velocita' Umidita' di Avvio] = Notturna (6, come la Classe C); VMC 0,5/3,7 s;
- una scelta: finestra Telecomando (card_u) o App/telecomando della VMC (press), velocita' in {0, 1, 3, 6} (0 =
  velocita' del Congelamento e del Lim. Δ PdR, 1 = del Δ Temp. e degli Inquinanti partiti da 0, 3 = velocita' in uso
  con s0 = 3, 6 = velocita' di avvio dell'Umidita'), a ogni istante di 0,1 s nelle finestre di ±1 s intorno ai punti
  di A2 (PUNTI): avvio2 (comando d'avvio di A2: ultimo secondo dell'attesa e comando in viaggio), durante2 (6 s dopo
  l'avvio: la scelta si memorizza prima del rientro), memoria2 (rientro - MEM: la memorizzazione cade sul rientro;
  non per il Congelamento), rientro2 (rientro del sensore: attesa della fine, decisione 11; non per il Congelamento),
  fine2 (comando di fine di A2: decisione 7, ripristino in viaggio; dopo, la scelta e' solo di A1).

Conto: istanti per coppia = 21 x numero dei punti (Congelamento 3, gli altri 5): 63 + 105 + 105 + 105 + 63 + 105 = 546;
casi = 546 x 2 (s0) x 2 (VMC) x 2 (fonti) x 4 (velocita') = 17.472.

Punto prima2 (giro 22, agente g22-d; proposta di g21-q, rapporto par. 6 punto 1, difetto DQ5): la scelta cade durante A1,
da 12 a 8 s prima del comando d'avvio di A2 (finestra di ±2,0 s a passo 0,1 s intorno a t2a - 10: 41 istanti), cosi'
una Velocita' 0 scelta con gli Inquinanti in corso fa ripartire la VMC a Velocita' 1 dopo 8 s (A27; l'Umidita' partita da
0 alla velocita' di avvio dopo 4 s, A21) prima dell'avvio di A2 e A2 parte prima che la memoria degli 8 s (o dei 4 s)
registri la Velocita' 1 del riavvio. Con i tempi qui sopra la finestra cadrebbe in parte o tutta prima del comando
d'avvio di A1 (Congelamento 12-16 s, Δ Temp. 16-20 s con gli Inquinanti sotto avviati a 18 s): per contare la classe
(scelta con A1 gia' ferma alla sua velocita', finestra Telecomando che Home Assistant legge fino a 5 s dopo, VMC lenta)
nei casi prima2 A2 parte piu' tardi, con il comando d'avvio almeno T2A_PRIMA2 = 18 s dopo quello di A1 (t2_on = max(t1a
+ 6, t1a + 18 - TIMING(A2)); la finestra comincia cosi' almeno 6 s dopo l'avvio di A1, come t2_on nei casi di sopra) e
tutti gli altri istanti (rientri e fini) seguono come sopra. Casi prima2: 41 x 6 coppie x 32 = 7.872 (id con «|prima2»
in fondo, indici dopo i 17.472 di sopra).

Finestra prima2 piu' larga (giro 23, agente g23-m; rapporto g22-d par. 11 punto 2): con i tempi di prima2 la Velocita' 0
scelta da 17,9 a 10 s prima del comando d'avvio di A2 (Inquinanti CO₂ + Δ Temp.: da 18,1 a 26,0 s) da' DQ5 e la finestra
di ±2,0 s ne copriva solo la parte da 12 s prima (24,0-26,0 s). La finestra comincia ora 18,0 s prima del comando
d'avvio di A2 (8,0 s prima del punto prima2: INI_PRIMA2 = 80 passi), cioe' al comando d'avvio di A1 nelle coppie con
A2 a T2A_PRIMA2 = 18 s da A1 (tutte salvo Umidita' + Lim. Δ PdR, che comincia 4 s dopo il comando d'avvio
dell'Umidita'), e finisce 8 s prima come prima: 101 istanti (da t2a - 18,0 a t2a - 8,0 s). Gli istanti nuovi (da t2a -
18,0 a t2a - 12,1 s: 60 per blocco) hanno lo stesso id «|prima2», la stessa sottoclasse e gli stessi tempi del caso; i
loro indici vengono dopo i 25.344 casi del giro 22 (gli indici dei 25.344 non cambiano): 60 x 6 coppie x 32 = 11.520
casi. Casi prima2: 101 x 6 x 32 = 19.392. Totale 36.864.

Finestra continua (giro 24, agente g24-m; rapporto g23-c par. 6 e 9): con i tempi qui sopra la scelta cade ora a ogni
istante di 0,1 s dal comando d'avvio di A1 (t1a) fino a 1,0 s dopo il comando di fine di A2 (t2e + 1,0), non solo
nelle finestre di ±1 s intorno ai punti di A2: gli istanti fra le finestre (TRATTI: dal comando d'avvio di A1
all'avvio2, fra avvio2 e durante2, fra durante2 e memoria2 o fine2, fra memoria2 e rientro2, fra rientro2 e fine2)
hanno l'id senza suffisso come i casi dei punti, i tempi del caso e la sottoclasse Q/<A1>+<A2>/tra_<punto>_<punto>
(tra_avvio1_avvio2 ...); dove i tempi di prima2 sono uguali a questi (Umidita' + Lim. Δ PdR) gli istanti prima2
(42,0-52,0 s) restano quelli con «|prima2» e non si ripetono. Con i tempi di prima2 la finestra prima2 continua da
7,9 s prima a 1,0 s dopo il comando d'avvio di A2 (90 istanti, id con «|prima2», sottoclasse
Q/<A1>+<A2>/prima2_avvio2) nelle 5 coppie in cui i tempi di prima2 sono diversi da quelli qui sopra: il riavvio degli
Inquinanti (8 s) o dell'Umidita' (4 s) dopo una Velocita' 0 e la loro memoria cadono dopo il comando d'avvio di A2 con
A1 gia' ferma alla sua velocita' da almeno 10 s; dopo il comando d'avvio di A2 la scelta e' di A2 come con i tempi qui
sopra (gli stessi istanti relativi ad A2 sono nella finestra continua). Gli indici dei 36.864 casi di prima non
cambiano: i casi nuovi vengono dopo (_TOT3 = 36.864), prima quelli della finestra continua (2.539 istanti x 32 = 81.248
casi), poi quelli di prima2_avvio2 (450 x 32 = 14.400). Totale 132.512.

Giro 26 (agente g26-m; rapporto g24-m par. 9 punto 3, rapporto g25-d par. 7 punto 4):
- con i tempi di prima2 la finestra continua anche dopo il comando d'avvio di A2, da t2a + 1,1 s fino a t2e + 1,0 s
  (FINE_CONT): la scelta durante A2, nella sua attesa della fine e dopo il suo comando di fine con la memoria dell'avvio
  di A1 gia' fatta all'avvio di A2 (con i tempi normali, Inquinanti + Congelamento e con la VMC lenta anche il Δ Temp.,
  la memoria degli 8 s cade dopo il comando di A2). Umidita' + Congelamento 300 istanti, + Δ Temp. 380, + Inquinanti
  460, Inquinanti + Congelamento 300, + Δ Temp. 380 (Umidita' + Lim. Δ PdR: tempi di prima2 = tempi normali, gia'
  nella finestra continua): 1.820 x 32 = 58.240 casi, id con «|prima2», sottoclassi Q/<A1>+<A2>/prima2_<punto> nelle
  finestre di ±1 s dei punti di A2 (durante2, memoria2, rientro2, fine2) e Q/<A1>+<A2>/prima2_tra_<punto>_<punto> fra
  le finestre (32 sottoclassi);
- la scelta nell'ultimo secondo dell'attesa dell'avvio di A1 (da t1a - 1,0 a t1a - 0,1 s, ATTESA1 = 10 istanti), con A2
  che parte dopo con i tempi normali (6 coppie, sottoclasse Q/<A1>+<A2>/attesa1, id senza suffisso) o con quelli di
  prima2 (5 coppie, Q/<A1>+<A2>/prima2_attesa1, id con «|prima2»): (60 + 50) x 32 = 3.520 casi. Il modello la legge
  come la Classe A (velocita' in uso all'avvio di A1: modello_q.RQ_attesa1).
Gli indici dei 132.512 casi di prima non cambiano (_TOT5): dopo vengono i 58.240 (_TOT6 = 190.752), i 1.920 attesa1
(_TOT7 = 192.672) e i 1.600 prima2_attesa1. Totale 194.272, 106 sottoclassi.

Estensione QA (10.3.15 tre scelte, giro «estensioni», 24-12-2026): tutta l'attesa dell'avvio di A1. La scelta a ogni
istante di 0,1 s da t1_on - 1,0 s (1 s prima che il sensore di A1 vada oltre soglia) a t1a - 1,1 s (gli ultimi 10
istanti, t1a - 1,0 .. t1a - 0,1 s, sono gia' i punti attesa1 / prima2_attesa1 del giro 26): Umidita' sotto 280 istanti
(9,0-36,9 s), Inquinanti CO₂ sotto 80 (9,0-16,9 s); con i tempi normali (6 coppie, id senza suffisso) e con quelli di
prima2 (le 5 coppie di _istanti_attesa1(tardi=True), id con «|prima2»); punto prima1 (prima del sensore di A1:
t1_on - 1,0 .. t1_on - 0,1 s) o attesa1_resto (t1_on .. t1a - 1,1 s), con i tempi di prima2 prima2_prima1 e
prima2_attesa1_resto; sottoclasse QA/<A1>+<A2>/<punto>. Il modello e' lo stesso del punto attesa1 (modello_q.RQ_attesa1:
la scelta e' la velocita' in uso all'avvio di A1). Conto: (4 x 280 + 2 x 80 + 3 x 280 + 2 x 80) x 32 = 2.280 x 32 =
72.960 casi, indici dopo i 194.272 di prima (_TOT8, che non cambiano): prima i 40.960 con i tempi normali (_TOT9 =
235.232), poi i 32.000 con quelli di prima2. Totale della Classe Q: 267.232 casi; classe QA del dominio (dominio.py) =
solo i casi nuovi (TRATTI, conta(tratto), elenca(da, a, tratto)).

id: Q|<A1>|<A2>|s<s0>|a<avvio>|L<L>|<fonte>|<velocita'>|<istante> (es. Q|UMID|DELTA|s0|a6|L3.7|press|6|82.0); casi
prima2: Q|<A1>|<A2>|s<s0>|a<avvio>|L<L>|<fonte>|<velocita'>|<istante>|prima2 (es. Q|CO2|DELTA|s3|a2|L0.5|press|0|26.0|prima2);
sottoclasse: Q/<A1>+<A2>/<punto>. Il modello e' in modello_q.py (le regole cella per cella, le domande QQ1...).
"""
from __future__ import annotations

import bisect
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import modello as M  # noqa: E402

COPPIE = [('UMID', 'CONG'), ('UMID', 'DELTA'), ('UMID', 'CO2'), ('UMID', 'PDR'), ('CO2', 'CONG'), ('CO2', 'DELTA')]
S0 = [0, 3]
AVVIO_UMID = 6
AVVIO_ALTRE = 2
LAT = [0.5, 3.7]
FONTI = ['card_u', 'press']
VEL = [0, 1, 3, 6]
T_ON_EV = 10.0
T_MEM = {'CONG': 0.0, 'DELTA': 4.0, 'CO2': 8.0, 'PDR': 16.0, 'UMID': 4.0}   # C6 subito, D6 4, E6 8, F6 16, A21 4
DOPO_A2 = 30.0          # dal comando d'avvio di A2 al rientro - MEM(A2)
DOPO_FINE2 = 32.0       # dal comando di fine di A2 al rientro di A1
DOPO = 12.0
CODA = 25.0
PASSO = 0.1
FIN_LARGA = 10          # finestra di ±1,0 s a passo 0,1 s: 21 istanti
PUNTI = ['avvio2', 'durante2', 'memoria2', 'rientro2', 'fine2']
PUNTI_TARDI = ['prima2']   # giro 22 (DQ5): A2 piu' tardi (T2A_PRIMA2); scelta 18-8 s prima del suo comando d'avvio
T2A_PRIMA2 = 18.0          # comando d'avvio di A2 almeno 18 s dopo quello di A1 nei casi prima2
FIN_PRIMA2 = 20            # finestra del giro 22: ±2,0 s a passo 0,1 s intorno al punto prima2: 41 istanti
INI_PRIMA2 = 80            # giro 23 (g23-m, DQ5 intera): la finestra comincia 8,0 s prima del punto (18 s prima
#                            del comando d'avvio di A2): 60 istanti in piu' (-8,0 .. -2,1 s), indici dopo i 25.344
FINE_CONT = 1.0            # giro 24 (g24-m): finestra continua con i tempi normali da t1a a t2e + 1,0 s
FIN_PRIMA2_AVVIO2 = 10     # giro 24: con i tempi di prima2 la finestra continua fino a t2a + 1,0 s (10 passi)
ATTESA1 = 10               # giro 26 (g26-m): scelta nell'ultimo secondo dell'attesa dell'avvio di A1 (t1a - 1,0 ..
#                            t1a - 0,1 s: 10 istanti), con i tempi normali e con quelli di prima2
INI_QA = 1.0               # estensione QA (24-12-2026): la scelta da t1_on - 1,0 s fino a t1a - 1,1 s (prima di attesa1)
PUNTI_QA = ('prima1', 'attesa1_resto', 'prima2_prima1', 'prima2_attesa1_resto')

ON = {'CONG': {'te': -19.0}, 'DELTA': {'te': -5.0}, 'PDR': {'ue': 99.0, 'te': 19.5}, 'CO2': {'co2': 1500.0},
      'UMID': {'ui': 80.0}}
OFF = {'CONG': {'te': 10.0}, 'DELTA': {'te': 10.0}, 'PDR': {'ue': 30.0, 'te': 10.0}, 'CO2': {'co2': 500.0},
       'UMID': {'ui': 50.0}}
PREP = {'CONG': [['env', {'ti': 3.0}]]}
OPT = {0: 'Velocità 0', 1: 'Velocità 1', 2: 'Velocità 2', 3: 'Velocità 3', 4: 'Velocità 4', 5: 'Iperventilazione',
       6: 'Notturna'}
FERMA = ['ferma', 'aggiorna_aria_scambiata_e_gestisci_countdown']
S_UMID = 'input_select.vmc_master_speed_umidita'

DESCRIZIONE = (
    "Due allerte e una scelta durante la seconda (dominio_q.py, modello_q.py; giro 20): coppie (A1 sotto, A2 sopra) "
    "Umidità + {Congelamento, Δ Temp., Inquinanti CO₂, Lim. Δ PdR} e Inquinanti CO₂ + {Congelamento, Δ Temp.}; A1 "
    "oltre soglia a 10 s, A2 oltre soglia 6 s dopo l'avvio di A1 e rientrata 30 s + memorizzazione dopo il suo avvio, "
    "A1 rientrata 32 s dopo la fine di A2; s0 in {0, 3}; Umidità con avvio Notturna; VMC 0,5/3,7 s; una scelta "
    "(finestra Telecomando / App) con velocità in {0, 1, 3, Notturna} a ogni istante di 0,1 s nelle finestre di ±1 s "
    "intorno all'avvio di A2, 6 s dopo, alla memorizzazione sul rientro, al rientro e al comando di fine di A2. "
    "Copre S1 della simulazione completa (velocità scelta durante la seconda allerta, riportata alla sua fine e "
    "trattata dalla prima: A21, C6, D6, E6, F6, A27). 17.472 casi. Punto prima2 (giro 22, DQ5): scelta durante A1, "
    "da 12 a 8 s prima del comando d'avvio di A2, con A2 che parte almeno 18 s dopo l'avvio di A1 (Velocità 0 e riavvio "
    "degli Inquinanti a Velocità 1 o dell'Umidità alla velocità di avvio prima dell'avvio di A2, A27, A21): 7.872 casi; "
    "finestra allargata (giro 23, DQ5 intera) da 18 a 8 s prima del comando d'avvio di A2: 11.520 casi in più, 19.392 "
    "casi prima2. Finestra continua (giro 24): la scelta a ogni istante di 0,1 s dal comando d'avvio della prima "
    "allerta fino a 1 s dopo il comando di fine della seconda (81.248 casi in più fra le finestre dei punti) e, con i "
    "tempi di prima2, fino a 1 s dopo il comando d'avvio della seconda (14.400 casi in più). Giro 26: con i tempi di "
    "prima2 fino a 1 s dopo il comando di fine della seconda (58.240 casi in più) e scelta nell'ultimo secondo "
    "dell'attesa dell'avvio della prima allerta (3.520 casi in più). 194.272 casi. Estensione QA (24-12-2026), dopo: "
    "la scelta in tutta l'attesa dell'avvio della prima allerta, da 1 s prima del suo sensore oltre soglia a 1,1 s "
    "prima del suo comando d'avvio (72.960 casi in più). 267.232 casi.")
DESCRIZIONE_QA = (
    "Classe Q con tutta l'attesa dell'avvio della prima allerta (dominio_q.py, tratto QA, modello_q.py): come la "
    "Classe Q (6 coppie con i tempi normali e le 5 con i tempi di prima2, s0 in {0, 3}, Umidità con avvio Notturna, "
    "VMC 0,5/3,7 s, finestra Telecomando / App, velocità in {0, 1, 3, Notturna}) con la scelta a ogni istante di "
    "0,1 s da 1,0 s prima che il sensore di A1 vada oltre soglia a 1,1 s prima del comando d'avvio di A1 (Umidità "
    "sotto 280 istanti, Inquinanti CO₂ sotto 80; l'ultimo secondo è già nei punti attesa1 / prima2_attesa1): "
    "(4 x 280 + 2 x 80 + 3 x 280 + 2 x 80) x 32 = 72.960 casi, indici della Classe Q da 194.272 a 267.231.")


def tempi(A1, A2, tardi=False):
    """Istanti del caso: t1_on, t1a, t2_on, t2a, t2_off, t2e, t1_off, t1e. tardi: casi prima2 (A2 con il comando
    d'avvio almeno T2A_PRIMA2 dopo quello di A1)."""
    t1_on = T_ON_EV
    t1a = t1_on + M.T_ON[A1]
    t2_on = t1a + 6.0
    if tardi:
        t2_on = max(t2_on, t1a + T2A_PRIMA2 - M.T_ON[A2])
    t2a = t2_on + M.T_ON[A2]
    t2_off = t2a + DOPO_A2 + T_MEM[A2]
    t2e = t2_off + M.T_OFF[A2]
    t1_off = t2e + DOPO_FINE2
    t1e = t1_off + M.T_OFF[A1]
    return tuple(round(x, 1) for x in (t1_on, t1a, t2_on, t2a, t2_off, t2e, t1_off, t1e))


def punti(A1, A2):
    """Punti (nome, istante K) intorno ai quali cade la scelta (finestra K - 1,0 .. K + 1,0 a passo 0,1 s)."""
    _, _, _, t2a, t2_off, t2e, _, _ = tempi(A1, A2)
    out = [('avvio2', t2a), ('durante2', t2a + 6.0)]
    if T_MEM[A2] > 0:
        out.append(('memoria2', t2_off - T_MEM[A2]))
    if M.T_OFF[A2] > 0:
        out.append(('rientro2', t2_off))
    out.append(('fine2', t2e))
    return [(p, round(k, 1)) for p, k in out]


def punti_tardi(A1, A2):
    """Punti dei casi prima2 (A2 piu' tardi): prima2 = 10 s prima del comando d'avvio di A2 (finestra da -8,0 a +2,0 s:
    da 18 a 8 s prima del comando d'avvio di A2)."""
    t2a = tempi(A1, A2, tardi=True)[3]
    return [('prima2', round(t2a - 10.0, 1))]


def _istanti(A1, A2):
    out = []
    for p, k in punti(A1, A2):
        out += [(p, round(k + j * PASSO, 1)) for j in range(-FIN_LARGA, FIN_LARGA + 1)]
    return out


def _istanti_tardi(A1, A2):
    """Istanti prima2 del giro 22 (±2,0 s intorno al punto: 41)."""
    out = []
    for p, k in punti_tardi(A1, A2):
        out += [(p, round(k + j * PASSO, 1)) for j in range(-FIN_PRIMA2, FIN_PRIMA2 + 1)]
    return out


def _istanti_larghi(A1, A2):
    """Istanti prima2 del giro 23 (finestra allargata: da -8,0 a -2,1 s dal punto: 60), dopo i 25.344 casi."""
    out = []
    for p, k in punti_tardi(A1, A2):
        out += [(p, round(k + j * PASSO, 1)) for j in range(-INI_PRIMA2, -FIN_PRIMA2)]
    return out


def istanti_prima2(A1, A2):
    """Tutti gli istanti prima2 della coppia in ordine di tempo (101: da t2a - 18,0 a t2a - 8,0 s)."""
    return sorted(_istanti_larghi(A1, A2) + _istanti_tardi(A1, A2), key=lambda y: y[1])


def _nome_tratto(prec, succ):
    return f'tra_{prec}_{succ}'


def _istanti_continui(A1, A2):
    """Istanti nuovi della finestra continua con i tempi normali (giro 24): da t1a a t2e + FINE_CONT a passo 0,1 s,
    meno gli istanti dei punti (_istanti) e, se i tempi di prima2 sono uguali a quelli normali (Umidita' + Lim. Δ PdR),
    meno gli istanti prima2 (stesso caso con l'id «|prima2»). Punto = tratto fra la finestra del punto prima e quella
    dopo (tra_avvio1_avvio2 dal comando d'avvio di A1, ...)."""
    _, t1a, _, _, _, t2e, _, _ = tempi(A1, A2)
    gia = {t for _, t in _istanti(A1, A2)}
    if tempi(A1, A2, tardi=True) == tempi(A1, A2):
        gia |= {t for _, t in istanti_prima2(A1, A2)}
    fin = [('avvio1', round(t1a - 1.0, 1))] + punti(A1, A2)   # avvio1: il tratto comincia al comando d'avvio di A1
    out = []
    n = int(round((t2e + FINE_CONT - t1a) / PASSO))
    for j in range(n + 1):
        t = round(t1a + j * PASSO, 1)
        if t in gia:
            continue
        k = max(i for i, (_, K) in enumerate(fin) if K + FIN_LARGA * PASSO < t + 1e-9)
        out.append((_nome_tratto(fin[k][0], fin[k + 1][0]), t))
    return out


def _istanti_prima2_avvio2(A1, A2):
    """Istanti nuovi dei casi prima2 (giro 24): da t2a - 7,9 a t2a + 1,0 s con i tempi di prima2 (90), solo se i tempi
    di prima2 sono diversi da quelli normali (altrimenti gli stessi istanti sono nella finestra continua)."""
    if tempi(A1, A2, tardi=True) == tempi(A1, A2):
        return []
    t2a = tempi(A1, A2, tardi=True)[3]
    return [('prima2_avvio2', round(t2a - 8.0 + j * PASSO, 1)) for j in range(1, 80 + FIN_PRIMA2_AVVIO2 + 1)]


def istanti_continui(A1, A2, tardi=False):
    """Tutti gli istanti della coppia con i tempi normali (tardi=False: da t1a a t2e + 1,0 s, contando i casi prima2
    con gli stessi tempi) o con i tempi di prima2 (tardi=True: da t2a - 18,0 a t2e + 1,0 s; giro 24 fino a t2a + 1,0 s,
    giro 26 fino a t2e + 1,0 s), in ordine di tempo. Senza gli istanti dell'attesa dell'avvio di A1 (_istanti_attesa1)."""
    if tardi:
        return sorted(istanti_prima2(A1, A2) + _istanti_prima2_avvio2(A1, A2) + _istanti_prima2_fine2(A1, A2),
                      key=lambda y: y[1])
    out = _istanti(A1, A2) + _istanti_continui(A1, A2)
    if tempi(A1, A2, tardi=True) == tempi(A1, A2):
        out += istanti_prima2(A1, A2)
    return sorted(out, key=lambda y: y[1])


def punti_tempi(A1, A2, tardi=False):
    """Punti di A2 (come punti) con i tempi normali o con quelli di prima2 (tardi=True)."""
    _, _, _, t2a, t2_off, t2e, _, _ = tempi(A1, A2, tardi)
    out = [('avvio2', t2a), ('durante2', t2a + 6.0)]
    if T_MEM[A2] > 0:
        out.append(('memoria2', t2_off - T_MEM[A2]))
    if M.T_OFF[A2] > 0:
        out.append(('rientro2', t2_off))
    out.append(('fine2', t2e))
    return [(p, round(k, 1)) for p, k in out]


def _istanti_prima2_fine2(A1, A2):
    """Istanti nuovi dei casi prima2 (giro 26, g26-m; rapporto g24-m par. 9 punto 3): con i tempi di prima2 la finestra
    continua da t2a + 1,1 s fino a t2e + FINE_CONT (la scelta durante A2, nella sua attesa della fine e dopo il suo
    comando di fine, con la memoria dell'avvio di A1 gia' fatta all'avvio di A2), solo se i tempi di prima2 sono diversi
    da quelli normali. Punto = prima2_<punto> nelle finestre di ±1,0 s dei punti di A2 (punti_tempi) e
    prima2_tra_<punto>_<punto> fra le finestre, come la finestra continua dei tempi normali."""
    if tempi(A1, A2, tardi=True) == tempi(A1, A2):
        return []
    _, _, _, t2a, _, t2e, _, _ = tempi(A1, A2, tardi=True)
    fin = punti_tempi(A1, A2, tardi=True)
    out = []
    n = int(round((t2e + FINE_CONT - t2a) / PASSO))
    for j in range(FIN_PRIMA2_AVVIO2 + 1, n + 1):
        t = round(t2a + j * PASSO, 1)
        dentro = [p for p, K in fin if abs(t - K) <= FIN_LARGA * PASSO + 1e-9]
        if dentro:
            out.append(('prima2_' + dentro[0], t))
            continue
        k = max(i for i, (_, K) in enumerate(fin) if K + FIN_LARGA * PASSO < t + 1e-9)
        out.append(('prima2_' + _nome_tratto(fin[k][0], fin[k + 1][0]), t))
    return out


def _istanti_attesa1(A1, A2, tardi=False):
    """Istanti della scelta nell'ultimo secondo dell'attesa dell'avvio di A1 (giro 26, g26-m; rapporto g25-d par. 7
    punto 4: gli 80 casi della famiglia F1 a 37,0-37,9 s): da t1a - 1,0 a t1a - 0,1 s (ATTESA1 istanti), A2 parte dopo
    con i suoi tempi (normali o di prima2: tardi=True, solo se diversi da quelli normali). Punto attesa1 (tempi normali)
    o prima2_attesa1 (tempi di prima2)."""
    if tardi and tempi(A1, A2, tardi=True) == tempi(A1, A2):
        return []
    t1a = tempi(A1, A2, tardi)[1]
    nome = 'prima2_attesa1' if tardi else 'attesa1'
    return [(nome, round(t1a - j * PASSO, 1)) for j in range(ATTESA1, 0, -1)]


def _istanti_qa(A1, A2, tardi=False):
    """Istanti dell'estensione QA (24-12-2026): la scelta da t1_on - INI_QA (1,0 s prima che il sensore di A1 vada oltre
    soglia) a t1a - 1,1 s, cioe' fino all'istante prima di _istanti_attesa1; con i tempi normali (tardi=False) o con
    quelli di prima2 (tardi=True, solo se diversi da quelli normali, come _istanti_attesa1). Punto prima1 prima del
    sensore (t1_on - 1,0 .. t1_on - 0,1 s), attesa1_resto dopo; con i tempi di prima2 prima2_prima1 e
    prima2_attesa1_resto."""
    if tardi and tempi(A1, A2, tardi=True) == tempi(A1, A2):
        return []
    t1_on, t1a = tempi(A1, A2, tardi)[:2]
    pre = 'prima2_' if tardi else ''
    n = int(round((t1a - ATTESA1 * PASSO - (t1_on - INI_QA)) / PASSO))
    out = []
    for j in range(n):
        t = round(t1_on - INI_QA + j * PASSO, 1)
        out.append((pre + ('prima1' if t < t1_on - 1e-9 else 'attesa1_resto'), t))
    return out


def _avvio(A1, A2):
    return AVVIO_UMID if 'UMID' in (A1, A2) else AVVIO_ALTRE


def _blocchi():
    """Blocchi (A1, A2, s0, L, fonte, velocita') in ordine fisso; ognuno ha un caso per istante (_istanti)."""
    out = []
    for A1, A2 in COPPIE:
        for s0 in S0:
            for L in LAT:
                for f in FONTI:
                    for c in VEL:
                        out.append((A1, A2, s0, L, f, c))
    return out


_BLOCCHI = _blocchi()
_IST = {k: _istanti(*k) for k in COPPIE}
_IST2 = {k: _istanti_tardi(*k) for k in COPPIE}     # casi prima2 (giro 22), dopo i 17.472
_IST3 = {k: _istanti_larghi(*k) for k in COPPIE}    # casi prima2 della finestra allargata (giro 23), dopo i 25.344
_INI = []
_acc = 0
for _b in _BLOCCHI:
    _INI.append(_acc)
    _acc += len(_IST[(_b[0], _b[1])])
_TOT1 = _acc
_INI2 = []
for _b in _BLOCCHI:
    _INI2.append(_acc)
    _acc += len(_IST2[(_b[0], _b[1])])
_TOT2 = _acc
_INI3 = []
for _b in _BLOCCHI:
    _INI3.append(_acc)
    _acc += len(_IST3[(_b[0], _b[1])])
_TOT3 = _acc
_IST4 = {k: _istanti_continui(*k) for k in COPPIE}        # finestra continua con i tempi normali (giro 24)
_IST5 = {k: _istanti_prima2_avvio2(*k) for k in COPPIE}   # prima2 fino a 1 s dopo il comando d'avvio di A2 (giro 24)
_INI4 = []
for _b in _BLOCCHI:
    _INI4.append(_acc)
    _acc += len(_IST4[(_b[0], _b[1])])
_TOT4 = _acc
_INI5 = []
for _b in _BLOCCHI:
    _INI5.append(_acc)
    _acc += len(_IST5[(_b[0], _b[1])])
_TOT5 = _acc
_IST6 = {k: _istanti_prima2_fine2(*k) for k in COPPIE}       # prima2 fino a 1 s dopo il comando di fine di A2 (giro 26)
_IST7 = {k: _istanti_attesa1(*k) for k in COPPIE}            # attesa dell'avvio di A1, tempi normali (giro 26)
_IST8 = {k: _istanti_attesa1(*k, tardi=True) for k in COPPIE}  # attesa dell'avvio di A1, tempi di prima2 (giro 26)
_INI6 = []
for _b in _BLOCCHI:
    _INI6.append(_acc)
    _acc += len(_IST6[(_b[0], _b[1])])
_TOT6 = _acc
_INI7 = []
for _b in _BLOCCHI:
    _INI7.append(_acc)
    _acc += len(_IST7[(_b[0], _b[1])])
_TOT7 = _acc
_INI8 = []
for _b in _BLOCCHI:
    _INI8.append(_acc)
    _acc += len(_IST8[(_b[0], _b[1])])
_TOT8 = _acc                                                  # 194.272 casi fino al giro 26 (indici che non cambiano)
_IST9 = {k: _istanti_qa(*k) for k in COPPIE}                  # estensione QA, tempi normali (24-12-2026)
_IST10 = {k: _istanti_qa(*k, tardi=True) for k in COPPIE}     # estensione QA, tempi di prima2
_INI9 = []
for _b in _BLOCCHI:
    _INI9.append(_acc)
    _acc += len(_IST9[(_b[0], _b[1])])
_TOT9 = _acc
_INI10 = []
for _b in _BLOCCHI:
    _INI10.append(_acc)
    _acc += len(_IST10[(_b[0], _b[1])])
_TOT = _acc
# tratti degli indici in ordine: (primo indice, inizi dei blocchi, istanti, tempi di prima2)
_TRATTI = [(0, _INI, _IST, False), (_TOT1, _INI2, _IST2, True), (_TOT2, _INI3, _IST3, True),
           (_TOT3, _INI4, _IST4, False), (_TOT4, _INI5, _IST5, True), (_TOT5, _INI6, _IST6, True),
           (_TOT6, _INI7, _IST7, False), (_TOT7, _INI8, _IST8, True), (_TOT8, _INI9, _IST9, False),
           (_TOT9, _INI10, _IST10, True)]
TRATTI = {'Q': (0, _TOT8), 'QA': (_TOT8, _TOT)}     # intervalli [da, a) degli indici della Classe Q
_PER_CHIAVE = {b: i for i, b in enumerate(_BLOCCHI)}


def conta(tratto=None):
    """Casi della Classe Q (tratto None: tutti, 267.232) o di un tratto ('Q' = fino al giro 26, 'QA')."""
    if tratto is None:
        return _TOT
    da, a = TRATTI[tratto]
    return a - da


def _id(A1, A2, s0, L, f, c, t, tardi=False):
    return f'Q|{A1}|{A2}|s{s0}|a{_avvio(A1, A2)}|L{L}|{f}|{c}|{t:.1f}' + ('|prima2' if tardi else '')


def caso(i):
    if not 0 <= i < _TOT:
        raise IndexError(i)
    _, ini, ist, tardi = [x for x in _TRATTI if x[0] <= i][-1]
    b = bisect.bisect_right(ini, i) - 1     # un blocco vuoto (prima2_avvio2 di Umidita' + PdR) ha l'inizio del seguente
    A1, A2, s0, L, f, c = _BLOCCHI[b]
    p, t_c = ist[(A1, A2)][i - ini[b]]
    t1_on, t1a, t2_on, t2a, t2_off, t2e, t1_off, t1e = tempi(A1, A2, tardi)
    x = dict(classe='Q', A=A1, A2=A2, s0=s0, avvio=_avvio(A1, A2), L=L, punto=p, t_on=t1_on, t_off=t1_off,
             t2_on=t2_on, t2_off=t2_off, src=f, c=c, t_c=t_c)
    x['id'] = _id(A1, A2, s0, L, f, c, t_c, tardi)
    x['end'] = round(t1e + DOPO + CODA, 1)
    x['n'] = i
    return x


def indice(id_caso):
    p = id_caso.split('|')
    tardi = len(p) == 10 and p[9] == 'prima2'
    if not (len(p) == 9 or tardi) or p[0] != 'Q':
        raise KeyError(id_caso)
    A1, A2, s0, L, f, c, t = p[1], p[2], int(p[3][1:]), float(p[5][1:]), p[6], int(p[7]), round(float(p[8]), 1)
    b = _PER_CHIAVE.get((A1, A2, s0, L, f, c))
    if b is None or int(p[4][1:]) != _avvio(A1, A2):
        raise KeyError(id_caso)
    for _, ini, ist, _t in _TRATTI:
        if _t != tardi:
            continue
        ist = [x[1] for x in ist[(A1, A2)]]
        if t in ist:
            return ini[b] + ist.index(t)
    raise KeyError(id_caso)


def caso_da_id(id_caso):
    x = caso(indice(id_caso))
    if x['id'] != id_caso:
        raise KeyError(id_caso)
    return x


def elenca(da=0, a=None, tratto=None):
    """Casi con indice in [da, a): della Classe Q intera (tratto None) o di un tratto ('QA': indici contati dall'inizio
    del tratto; caso['n'] resta l'indice nella Classe Q)."""
    t0, t1 = (0, _TOT) if tratto is None else TRATTI[tratto]
    a = t1 - t0 if a is None else min(a, t1 - t0)
    for i in range(max(0, da), a):
        yield caso(t0 + i)


def tratto_di(x):
    """Tratto del caso: 'QA' (estensione: scelta prima dell'ultimo secondo dell'attesa dell'avvio di A1) o 'Q'."""
    return 'QA' if x['punto'] in PUNTI_QA else 'Q'


def sottoclasse(x):
    """Q/<A1>+<A2>/<punto> (fino al giro 26), QA/<A1>+<A2>/<punto> (estensione QA)."""
    return f"{tratto_di(x)}/{x['A']}+{x['A2']}/{x['punto']}"


def scenario(x):
    """Scenario per il banco lean: setup della Classe B (due allerte), la scelta nella timeline, gli snap dei sensori
    della Classe B (modello_b.sensori: il sensore di una allerta non fa partire o finire l'altra)."""
    import dominio_b as DB
    A1, A2, s0, L = x['A'], x['A2'], x['s0'], x['L']
    setup = [list(FERMA), ['latency', L]]
    for A in (A1, A2):
        setup += [list(y) for y in PREP.get(A, [])]
    if 'UMID' in (A1, A2):
        setup.append(['select', S_UMID, OPT[x['avvio']]])
    setup.append(['press', s0])
    tl = []

    def env(t, kv):
        tl.append([t, ['env', dict(kv)]])
    env(x['t_on'], ON[A1])
    env(x['t_off'], OFF[A1])
    env(x['t2_on'], ON[A2])
    env(x['t2_off'], OFF[A2])
    tl.append([x['t_c'], [x['src'], x['c']]])
    tl.sort(key=lambda y: y[0])     # ordinamento stabile: a parita' di istante le allerte prima della scelta
    checks = sorted(([t, n] for n, t in DB.istanti_snap(x).items()), key=lambda y: y[0])
    meta = {k: x[k] for k in ('classe', 'A', 'A2', 's0', 'avvio', 'L', 'punto', 'src', 'c', 't_c', 't_on', 't_off',
                              't2_on', 't2_off', 'n')}
    meta['fam'] = 'VC-Q'
    return dict(id=x['id'], setup=setup, settle=10, timeline=tl, checks=checks, end=x['end'], meta=meta)


def valuta(x, grezzo):
    import modello_q
    return modello_q.valuta(x, grezzo)
