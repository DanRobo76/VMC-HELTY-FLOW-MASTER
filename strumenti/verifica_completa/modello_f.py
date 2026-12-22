"""Modello del Foglio Logiche per la Classe F (Black-Out), dominio in dominio_f.py.

Scritto SOLO dal Foglio (versione del 16-12-2026: A23 «PRIORITA' 7 - ALLERTA IN CASO DI MANCATA ALIMENTAZIONE DELLA VMC»,
A27 «CAMBIO MANUALE DELLA VELOCITA'» e N.B.) e, per le allerte, dal modello della Classe A (modello.py: celle C6-G13,
A21, A27, A28, A31, decisioni 1-14 e decisioni.md). Nessuna riga del codice dell'automazione e' stata letta. Testi per
l'utente: mai «la VMC riparte a Velocita' 1» (regola del proprietario); qui la ripartenza a Velocita' 1 e' un FATTO della
VMC finta (fakevmc.power, modello «V1»), non una regola.

Fatti osservati che non dipendono dalle logiche (come RL/RS della Classe A): istante del taglio t_bo e del ritorno
t_ret (scenario), velocita' della VMC finta al ritorno (voce 'power_on' del registro), istanti in cui Home Assistant vede
la VMC OFF-Line e di nuovo ON-Line (campo ip del grezzo: sensore dello stato ON/OFF-Line, ping), letture della velocita'
(campo raw: 'unavailable' mentre la VMC non risponde).

Regole (REGOLE_F, con la cella):
- R_A23_RIL (A23 «PER RILEVAMENTO E RIPRISTINO - TIMING 32 SECONDI», «VMC OFF-LINE ALMENO 32 SECONDI»): il Black-Out e'
  rilevato se Home Assistant vede la VMC OFF-Line per almeno 32 secondi;
- R_A23_RIP (A23 «AL RIPRISTINO LA VMC TORNA ALLA VELOCITA' IN USO PRIMA DEL BLACK-OUT; CON UN'ALLERTA ANCORA IN CORSO
  RESTA ALLA VELOCITA' DELL'ALLERTA E LA VELOCITA' MEMORIZZATA TORNA A FINE ALLERTA [...] SE IL BLACK-OUT ARRIVA MENTRE
  UN'ALLERTA STA FINENDO, TORNA ALLA VELOCITA' DI FINE ALLERTA», «TIMING 32 SECONDI DA QUANDO LA SUA VELOCITA' TORNA
  LEGGIBILE»): 32 s dopo il ritorno ON-Line con la velocita' leggibile (t_R = max(ON-Line, prima lettura) + 32) la VMC
  va alla velocita' che avrebbe senza Black-Out in quel momento (modello della Classe A: velocita' in uso, dell'allerta
  in corso o di fine allerta); il comando e' ripetuto finche' la VMC non lo conferma;
- R_A23_NR (A23 ultimo capoverso «SE LA VMC RIPARTE DA SOLA A VELOCITA' 1 DOPO UN'INTERRUZIONE NON RILEVATA [...] VALE
  COME UN BLACK-OUT: SI RIMANDA L'ULTIMA VELOCITA' LETTA PRIMA DELL'INTERRUZIONE - TIMING 32 SECONDI DA QUANDO LA VMC E'
  DI NUOVO ON-LINE CON LA VELOCITA' LEGGIBILE»): interruzione non rilevata e VMC tornata a Velocita' 1 senza comando
  con l'ultima velocita' letta diversa da 1: lo stesso comando a t_R; senza ripartenza a Velocita' 1 (VMC tornata alla
  velocita' di prima) nessun comando;
- R_A23_SCELTA (A23 «UNA VELOCITA' SCELTA PRIMA DEL RIPRISTINO RESTA E IL RIPRISTINO NON AVVIENE»): una scelta che Home
  Assistant conosce prima di t_R (finestra Telecomando: subito; App/telecomando della VMC: alla lettura, al massimo
  5,15 s, A27 N.B.) annulla il ripristino; la scelta segue le regole dell'allerta in corso (Classe A);
- R_A23_V1 (A23 «UNA VELOCITA' 1 SCELTA DALL'APP O DAL TELECOMANDO DELLA VMC MENTRE LA VELOCITA' NON SI LEGGEVA NON SI
  DISTINGUE DALLA RIPARTENZA»): Velocita' 1 dall'App prima della prima lettura dopo il ritorno: ammesse le due letture
  (scelta, oppure ripartenza con il ripristino);
- R_A27_VIAGGIO (A27 N.B. «UNA VELOCITA' SCELTA MENTRE UN COMANDO DELL'AUTOMAZIONE E' ANCORA IN VIAGGIO VERSO LA VMC NON
  VIENE CANCELLATA: QUANDO IL COMANDO E' ARRIVATO LA SCELTA VIENE RIMANDATA» e «DOPO OGNI COMANDO DELL'AUTOMAZIONE LA
  VELOCITA' SI LEGGE OGNI SECONDO PER 7 SECONDI [...] VIENE LETTA E RIMANDATA; VA PERSA SOLO [...] SE SI SCEGLIE LA
  VELOCITA' CHE LA VMC HA ANCORA»): scelta vicino al ripristino (finestra Telecomando dallo stesso decimo a fine viaggio
  del comando; App da 5,15 s prima): ammesse le due letture (ripristino annullato, oppure ripristino e scelta
  rimandata); App con la velocita' che la VMC ha gia': la scelta puo' andare persa (ripristino);
- R_A27_RIP (A27 «OGNI COMANDO DELL'AUTOMAZIONE VIENE RIPETUTO OGNI 4-5 SECONDI FINCHE' LA VMC NON LO ESEGUE»): un
  comando di un'allerta (avvio, fine, ritorno) che cade mentre la VMC e' OFF-Line arriva dopo il ritorno, al piu' tardi
  con il ripristino (t_R + tempo della VMC + 1,15 s);
- QF1 (punto da decidere): interruzione NON rilevata con un'allerta che ha cambiato la velocita' durante l'interruzione
  (o la cambia prima di t_R): l'ultimo capoverso di A23 dice «SI RIMANDA L'ULTIMA VELOCITA' LETTA PRIMA
  DELL'INTERRUZIONE» (lettura A, letterale), mentre il secondo capoverso dice per il Black-Out che con un'allerta in
  corso la VMC resta alla velocita' dell'allerta e a fine allerta torna la memorizzata (lettura B: «VALE COME UN
  BLACK-OUT», stessa velocita' del ripristino). Le due letture sono ammesse con l'etichetta QF1 quando danno velocita'
  diverse.

- QF5 (giro 8, g8-mod2; difetti D-F1, D-F5, D-F6, D-F7 del giro 6): avvio o fine di un'allerta il cui TIMING corre
  mentre Home Assistant non legge la VMC (OFF-Line) e la memoria del Black-Out resta accesa fino al ripristino (Black-Out
  rilevato, o ripartenza a Velocita' 1 non rilevata): A) (modello) l'allerta parte e finisce col suo TIMING dal sensore,
  il comando ripetuto arriva al ritorno (C6-G6, A27); B) fino al ripristino le allerte restano ferme (non partono e non
  finiscono) e dopo il ripristino partono o finiscono con la loro attesa contata dal ripristino (o dalla scelta che
  annulla il ripristino); un sensore rientrato prima non le fa partire. Fuori da QF5 (il Foglio o un'altra domanda
  decide): la fine di un'allerta che stava gia' finendo quando e' arrivato il Black-Out (A23 «SE IL BLACK-OUT ARRIVA
  MENTRE UN'ALLERTA STA FINENDO, TORNA ALLA VELOCITA' DI FINE ALLERTA») e la situazione di QF4.
  Giro 9 (g9-mod, Umidita' del campione di g8-mod2): (1) l'allerta che stava finendo non e' piu' fuori da QF5: con la
  lettura B la fine non parte prima del ripristino e al ripristino (o al rimando della ripartenza non rilevata, senza la
  domanda QF1, che riguarda un'allerta in corso) la VMC va alla velocita' di fine allerta, come dice A23 (_qf5_finendo);
  (2) taglio nello stesso istante del rientro del sensore: le due fasi (in corso, con la fine dal ripristino, e che
  stava finendo); (3) l'esclusione della situazione di QF4 ha la stessa condizione di _qf4 (taglio prima del rientro);
  (4) QF3 B: se l'attesa d'avvio ripartita da ON-Line finirebbe dopo il rientro del sensore l'allerta non parte (come
  per QF5 «un sensore rientrato prima non la fa partire»; prima il modello la faceva partire dopo il rientro).

- Giro 10 (g10-mod, 22-12-2026; rapporti g9-f par. 4-5 e g9-mod par. 6): (1) comando dell'allerta eseguito dalla VMC
  prima del taglio ma non ancora confermato da una lettura (_sposta, R_A27_RIP «RIPETUTO FINCHE' LA VMC NON LO ESEGUE»):
  ripetuto, arriva dopo il ritorno (al piu' tardi con il ripristino); se la prima lettura dopo il ritorno non e' la
  Velocita' 1 Home Assistant non vede la ripartenza e non c'e' rimando (_con_ripristino); se la legge prima, QF6 (A =
  rimando dell'ultima velocita' letta, B = vale il comando ripetuto); (2) _ripristino: se il ripristino o il rimando e'
  l'ultimo comando la velocita' finale e' la sua (prima restava quella del modello senza Black-Out).

- Giro 11 (g11-mod, 22-12-2026; rapporti g10-f par. 4 e g10-mod par. 7): QF3 B contro QF4 A / QF5 B. Con la memoria del
  Black-Out accesa l'attesa ripartita dal ritorno ON-Line (QF3 B) scade sempre prima del ripristino (TIMING al piu' 28
  s, ripristino 32 s dopo il ritorno ON-Line con la velocita' leggibile, A23), quando per QF5 B (A23 «FINO AL RIPRISTINO
  LE ALLERTE RESTANO FERME: NON PARTONO E NON FINISCONO») l'allerta e' ancora ferma: (1) le alternative QF3 B con la
  memoria accesa hanno anche l'etichetta di lettura 'QF5=A' (_qf3; anche quelle dell'avvio che non parte); (2) la
  principale, con la memoria accesa, vale con QF3 = A oppure con QF5 = B (due copie, prevedi); (3) situazione di QF4
  con la lettura B di QF5 e la A di QF4 (_qf4_ferma): allerta ferma dal taglio al ripristino, al ripristino (o al
  rimando della ripartenza non rilevata) la velocita' di fine allerta (A23 «LA VELOCITA' MEMORIZZATA TORNA A FINE
  ALLERTA»); prima la lettura A di QF4 c'era solo con l'allerta non ferma (comandi ripetuti dopo il ritorno).

- Giro 12 (g12-mod, 22-12-2026; rapporti g11-f par. 1, 2b, 3 e g11-mod par. 5): domande nuove di modello_scelte.SCELTE.
  QF7 (_avvio_in_viaggio): taglio con il comando d'avvio dell'allerta ancora in viaggio (t_a <= t_bo < t_a + L, VMC
  non ancora alla velocita' dell'allerta): A = situazione di QF4 (come prima), B = avvio durante il Black-Out (QF5,
  _qf5 senza l'esclusione di QF4), C = tutte e due (Home Assistant vede le stesse cose del taglio subito prima
  dell'avvio). QF8 (_finendo_al_taglio, _con_ripristino): interruzione non rilevata nell'attesa della fine; A = decide
  QF1 (come prima), B = solo la velocita' di fine allerta. QF9 (prevedi): nella situazione di QF4 con la memoria accesa
  la principale (fine prima del ripristino) vale con QF5 = A, o con la lettura B (larga) di QF9. QF10 (prevedi): scelta
  dall'App della velocita' letta prima del ripristino, fatta dopo il suo arrivo e prima della sua lettura: con la
  lettura B puo' andare persa (il ripristino non confermato si ripete, A23).

- Giro 13 (g13-mod, 22-12-2026; rapporto g12-f par. 4, «2 QF5 A»): QF7 allo specchio (_taglio_visto_dopo_l_avvio):
  taglio PRIMA del comando d'avvio (t_bo < t_a) che Home Assistant vede (VMC OFF-Line dal ping) solo DOPO il comando
  (t_a < t_ipoff), memoria accesa. Per Home Assistant l'allerta e' partita prima del Black-Out: alternative della
  situazione di QF4 con il taglio all'istante del comando d'avvio (_qf4, _qf4_ferma) con la lettura A di QF7, quelle di
  prima (QF5) con la lettura B; con C (SCELTE) valgono tutte e due. Il codice 6c7d9be fa A con Congelamento e Δ Temp.
  (prova mirata g13-mod-scratch/qf5: 220 casi su 617 da sbagliato a giusto, nessun giusto peggiorato).

- Giro 14 (g14-fs, 22-12-2026; rapporti g13-mod par. 1.7 «Limiti del modello» e g13-f2 par. 3): (1) interruzione NON
  rilevata: Home Assistant vede la ripartenza a Velocita' 1 (A23 ultimo capoverso «SE LA VMC RIPARTE DA SOLA A
  VELOCITA' 1») solo se la prima velocita' che legge dopo il ritorno e' la 1 e non e' la conferma del suo ultimo comando
  ancora da confermare (FattiBO.ripartenza_letta); senza, la memoria del Black-Out (QF5) non si accende e non c'e'
  rimando (_con_ripristino). Prima bastava la velocita' della VMC al ritorno (v_pon). (2) Comando eseguito dalla VMC nel
  TOL prima del taglio (ordine del registro della VMC): e' il comando eseguito e non letto (QF6), non un comando in
  viaggio (_sposta, FattiBO.eseguiti_al_taglio). (3) QF3 B con il comando d'avvio perso e ripetuto: la fine ripartita dal
  ritorno ON-Line aspetta la conferma dell'avvio (A27 N.B.), al piu' fino al ripristino (_qf3). (4) _sposta: chiave
  arrotondata al millesimo (pareggio di 155,1 + 3,7 con una scelta a 158,8).

- Giro 15 (g15-mf, 22-12-2026; rapporti g14-fs par. 3c e 6, g14-fc par. 4b): (1) QF8 comprende anche il taglio con il
  comando di fine gia' mandato e ancora in viaggio (_finendo_al_taglio: t_off <= t_bo < t_e + L; prima era QF1 «dopo»):
  per Home Assistant e' la stessa fine non confermata, ripetuta (A27), dell'attesa della fine. (2) QF8 lettura C
  (_fine_confermata): B se una ripetizione della fine arriva alla VMC dopo il ritorno (Home Assistant legge la velocita'
  di fine allerta prima del rimando), A se vanno perse tutte; il codice fa cosi' (76 B e 216 A, rifatti su 027095c).
  (3) QF9 e la copia «QF5=A» della principale nella situazione di QF4 solo per una fine mandata quando Home Assistant
  vede gia' la VMC OFF-Line (_fine_dopo_offline, t_e > B.t_cf come _qf5_tempi): F|S|CO2|s6|L3.7|D30|V1|39.2 (fine a
  50,0, OFF-Line vista a 53,0) era «QF9 scelta A».

- Giro 18 (g18-f, 22-12-2026): la Velocita' 1 scelta dall'App o dal telecomando della VMC prima della prima lettura dopo
  il ritorno (prevedi, copia B1 dei fatti con v_pon = 1, A23 ultimo capoverso «UNA VELOCITA' 1 SCELTA DALL'APP O DAL
  TELECOMANDO DELLA VMC MENTRE LA VELOCITA' NON SI LEGGEVA NON SI DISTINGUE DALLA RIPARTENZA») ricalcola anche i fatti
  del giro 14 che dipendono da v_pon (ripartenza_letta, memoria; FattiBO.comandata): con la VMC ferma al ritorno la copia
  restava «ripartenza non letta» e _con_ripristino non metteva il rimando dell'ultima velocita' letta prima
  dell'interruzione. 60 F|C|CONG/PDR/NESSUNA|...|D10|V1|press|1|70.5 e 72.0 da sbagliato a giusto (giusti col modello
  di a430692, sbagliati dal giro 14).

Scelte (giro 7, 17-12-2026, modello_scelte.SCELTE; proposte consigliate del rapporto g6-f, Vuby non ha ancora
risposto): QF1 = B, QF2 = B, QF3 = A, QF4 = B. Giro 8 (g8-mod2, controllo completo dell'intera classe sul codice
8f13875): QF1 = A, QF2 = A, QF3 = B, QF4 = A (il codice segue quella lettura nell'intera classe) e QF5 = B (nuova). L'etichetta QFn segna la lettura B, l'etichetta di lettura 'QFn=A' la
lettura A nella situazione della domanda (_segna): vale la lettera scelta, l'altra da' «sbagliato» con il motivo della
scelta. Cambiare una scelta = una lettera in modello_scelte.SCELTE.
"""
from __future__ import annotations

import copy
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import modello as M  # noqa: E402
import modello_scelte as S  # noqa: E402  (scelte QF1-QF4: modello_scelte.SCELTE)

T_BO = 32.0          # A23: rilevamento e ripristino - TIMING 32 SECONDI
EPS, TOL = M.EPS, M.TOL

REGOLE_F = {
    'R_A23_RIL': ('A23', 'Black-Out rilevato: VMC OFF-Line almeno 32 secondi'),
    'R_A23_RIP': ('A23', 'ripristino 32 s dopo il ritorno ON-Line con la velocita\' leggibile: velocita\' in uso, '
                  'dell\'allerta in corso o di fine allerta'),
    'R_A23_NR': ('A23 ultimo capoverso', 'interruzione non rilevata con ripartenza a Velocita\' 1: si rimanda l\'ultima '
                 'velocita\' letta prima dell\'interruzione, 32 s dopo il ritorno con la velocita\' leggibile'),
    'R_A23_SCELTA': ('A23', 'una velocita\' scelta prima del ripristino resta e il ripristino non avviene'),
    'R_A23_V1': ('A23 ultimo capoverso', 'Velocita\' 1 dall\'App mentre la velocita\' non si legge: non si distingue '
                 'dalla ripartenza'),
    'R_A27_VIAGGIO': ('A27 N.B.', 'scelta con il comando di ripristino in viaggio: rimandata; App con la velocita\' che '
                      'la VMC ha ancora: persa'),
    'R_A27_RIP': ('A27', 'comando dell\'automazione ripetuto ogni 4-5 s finche\' la VMC non lo esegue'),
}

DOMANDE = {
    'QF6': ('A27 «RIPETUTO OGNI 4-5 SECONDI FINCHE\' LA VMC NON LO ESEGUE» contro A23 ultimo capoverso «SI RIMANDA '
            'L\'ULTIMA VELOCITA\' LETTA PRIMA DELL\'INTERRUZIONE»',
            'comando dell\'automazione (es. la fine del Congelamento) eseguito dalla VMC subito prima di un\'interruzione '
            'non rilevata ma non ancora letto da Home Assistant, ripetuto al ritorno dopo che Home Assistant ha letto la '
            'Velocita\' 1 della ripartenza: A) si rimanda l\'ultima velocita\' letta prima dell\'interruzione (quella di '
            'prima del comando); B) vale il comando ripetuto, nessun rimando (giro 10). Se il comando ripetuto arriva '
            'prima che Home Assistant legga la Velocita\' 1 la ripartenza non si vede: vale il comando (R_A27_RIP)'),
    'QF5': ('A23 (nulla sulle allerte durante il Black-Out) contro C6-G6 (TIMING dal sensore) e A27 (comando ripetuto)',
            'avvio o fine di un\'allerta mentre la VMC e\' OFF-Line e la memoria del Black-Out e\' accesa fino al '
            'ripristino: A) partono e finiscono col loro TIMING dal sensore, il comando ripetuto arriva al ritorno; B) '
            'fino al ripristino restano ferme, poi partono o finiscono con la loro attesa dal ripristino; un\'allerta '
            'che stava finendo al taglio (A23 «TORNA ALLA VELOCITA\' DI FINE ALLERTA») non finisce prima del ripristino '
            'e al ripristino la VMC va alla velocita\' di fine allerta (giro 9)'),
    'QF4': ('A23 secondo capoverso: «TORNA ALLA VELOCITA\' IN USO PRIMA DEL BLACK-OUT» contro «LA VELOCITA\' MEMORIZZATA '
            'TORNA A FINE ALLERTA»',
            'Black-Out rilevato arrivato durante un\'allerta che finisce prima del ripristino: A) al ripristino la '
            'velocita\' di fine allerta; B) al ripristino la velocita\' in uso prima del Black-Out (dell\'allerta), poi '
            'la fine dell\'allerta con la sua attesa dal ripristino'),
    'QF3': ('C6-G6 (TIMING dal sensore) contro A27 (allerta a Home Assistant spento: «CON LA PROPRIA ATTESA»)',
            'attesa d\'avvio o di fine di un\'allerta che scade con la VMC OFF-Line o con il sensore cambiato mentre la '
            'VMC era OFF-Line: A) conta dal sensore, il comando ripetuto arriva al ritorno; B) riparte da quando la VMC '
            'e\' di nuovo ON-Line'),
    'QF2': ('A23 contro C6/D6/F6/A21/A31',
            'velocita\' scelta durante un\'allerta nei 32 s di attesa del ripristino: A) l\'allerta reagisce con il suo '
            'TIMING dalla scelta (Congelamento subito Velocita\' 0, Δ Temp. dopo 4 s, Lim. Δ PdR dopo 16 s); B) la '
            'scelta resta fino allo scadere dei 32 s e l\'allerta reagisce da li\''),
    'QF1': ('A23 ultimo capoverso contro A23 secondo capoverso',
            'interruzione non rilevata (VMC OFF-Line meno di 32 s) con ripartenza a Velocita\' 1 e un\'allerta che cambia '
            'la velocita\' durante l\'interruzione o prima del rimando: A) si rimanda l\'ultima velocita\' letta prima '
            'dell\'interruzione (letterale); B) come il ripristino del Black-Out: la velocita\' dell\'allerta in corso '
            '(o di fine allerta)'),
}


class FattiBO:
    """Fatti del Black-Out osservati nel grezzo."""

    def __init__(self, caso, grezzo, F):
        self.t_bo, self.t_ret = caso['t_bo'], caso['t_ret']
        ip = [(t, s) for t, s in (grezzo.get('ip') or [])]
        self.t_ipoff = next((t for t, s in ip if s == 'OFF-Line' and t >= self.t_bo - EPS), None)
        self.t_ipon = None
        if self.t_ipoff is not None:
            self.t_ipon = next((t for t, s in ip if s == 'ON-Line' and t > self.t_ipoff), None)
        self.t_leg = next((t for t, _ in F.raw if t >= self.t_ret - EPS), None)
        on = self.t_ipon if self.t_ipon is not None else self.t_ret
        leg = self.t_leg if self.t_leg is not None else self.t_ret
        self.t_ref = max(on, leg, self.t_ret)
        self.t_R = self.t_ref + T_BO
        fino = self.t_ipon if self.t_ipon is not None else float('inf')
        self.rilevato = self.t_ipoff is not None and fino - self.t_ipoff >= T_BO - EPS
        prima = [x for t, x in F.raw if t <= self.t_bo + EPS]
        self.v_letta = prima[-1] if prima else F.v0
        self.v_pon = next((v for t, v, s in F.vel if s == 'power_on' and abs(t - self.t_ret) <= EPS), None)
        # (giro 10) prima velocita' letta dopo il ritorno: se non e' la Velocita' 1 Home Assistant non vede la ripartenza
        self.v_leg = next((x for t, x in F.raw if t >= self.t_ret - EPS), None)
        # QF5: da quando Home Assistant vede la VMC OFF-Line (senza OFF-Line: da quando non legge piu' la velocita') e se
        # la memoria del Black-Out resta accesa fino al ripristino (Black-Out rilevato, o ripartenza a Velocita' 1 non
        # rilevata)
        t_nl = next((t for t, x in (grezzo.get('raw') or []) if t >= self.t_bo - EPS and not str(x).isdigit()), None)
        self.t_cf = self.t_ipoff if self.t_ipoff is not None else (t_nl if t_nl is not None else self.t_ret)
        # (giro 14, g14-fs) A23 ultimo capoverso «SE LA VMC RIPARTE DA SOLA A VELOCITA' 1 DOPO UN'INTERRUZIONE NON
        # RILEVATA»: Home Assistant vede la ripartenza solo se la prima velocita' che LEGGE dopo il ritorno e' la 1 e non
        # e' la velocita' del suo ultimo comando ancora da confermare (A27: comando ripetuto finche' la VMC non lo esegue;
        # ripetuto, in viaggio o gia' arrivato). Se il comando ripetuto arriva prima della prima lettura (es.
        # F|S|CONG|s2|L0.5|D10|V1|4.1: ritorno a 14,1, Velocita' 0 del Congelamento a 18,6, prima lettura 0 a 18,95), o se
        # e' la Velocita' 1 (es. F|S|CONG|s1|L3.7|D30|V1|29.7: fine del Congelamento ripetuta a 62,45, lettura 1 a 63,5),
        # Home Assistant non distingue la ripartenza dalla conferma del suo comando: la memoria del Black-Out (QF5) non si
        # accende e non c'e' rimando (_con_ripristino). Prima: bastava la velocita' della VMC al ritorno (v_pon)
        cmd = [(t, v) for t, v, o in F.cmd if o == 'ha' and (self.t_leg is None or t < self.t_leg - EPS)]
        comandata = bool(cmd) and cmd[-1][1] == 1 and not any(
            cmd[-1][0] < t <= self.t_bo + EPS and x == 1 for t, x in F.raw)
        self.ripartenza_letta = self.v_pon == 1 and self.v_leg == 1 and not comandata
        # (giro 18, g18-f) prima lettura dopo il ritorno che e' la conferma di un comando dell'automazione: serve anche a
        # prevedi per la Velocita' 1 scelta mentre la velocita' non si leggeva (copia B1 con v_pon = 1, A23 ultimo
        # capoverso «NON SI DISTINGUE DALLA RIPARTENZA»)
        self.comandata = comandata
        self.memoria = self.rilevato or (self.v_pon == 1 and self.v_letta != 1 and self.ripartenza_letta)
        # (giro 14) comandi dell'automazione eseguiti dalla VMC prima del taglio (nell'ordine del registro della VMC, anche
        # nello stesso istante del taglio): (istante, velocita'), per _sposta
        log = grezzo.get('log') or []
        i_off = next((i for i, e in enumerate(log) if len(e) > 3 and e[1] == 'power' and e[3] == 'power_off'
                      and e[0] >= self.t_bo - EPS), len(log))
        self.eseguiti_al_taglio = [(e[0], int(e[2])) for e in log[:i_off]
                                   if e[1] == 'speed' and e[3] == 'cmd_ha' and e[0] >= self.t_bo - 10.0]


NON_DISTINTA = 'scelta App (non distinta dalla ripartenza'


def stato(alt, t, s0):
    """Velocita' dell'alternativa (senza Black-Out) all'istante t: insieme delle velocita' possibili (finestre aperte)."""
    trs = sorted((x for x in alt.tr if not str(x.ref).startswith(NON_DISTINTA)), key=lambda x: x.lo)
    fatto, aperto = s0, set()
    for x in trs:
        if x.hi <= t + EPS:
            fatto = x.v
            aperto = set()
        elif x.lo <= t + EPS:
            aperto.add(x.v)
    return {fatto} | aperto


def _nuova(a, nome):
    b = a.copia(nome)
    b.tr = []
    return b


def _copia_tr(b, x, lo, hi):
    b.add(lo, hi, x.v, x.ref)
    b.tr[-1].ha = getattr(x, 'ha', False)
    b.tr[-1].ciclo = getattr(x, 'ciclo', False)


def _sposta(a, caso, B):
    """Alternative con le transizioni del modello della Classe A spostate dal Black-Out (R_A27_RIP) e la ripartenza
    della VMC (fatto) al ritorno."""
    L = caso['L']
    hi_post = B.t_R + L + TOL + M.RL
    out = [_nuova(a, a.nome + '+BO')]
    # (giro 14, g14-fs; rapporto g13-f2 par. 3) chiave arrotondata al millesimo: un comando dell'allerta a tt + L
    # (155,1 + 3,7 = 158,79999999999998) e una scelta nello stesso istante (158,8) sono pari e restano nell'ordine delle
    # transizioni del modello della Classe A (prima la scelta), come a 140,0 + 3,7 = 143,7 (A27 N.B., stesso decimo)
    for x in sorted(a.tr, key=lambda x: round(x.lo, 3)):
        if x.hi < B.t_bo - EPS or (x.lo == x.hi and x.lo < B.t_bo - EPS):
            for b in out:
                _copia_tr(b, x, x.lo, x.hi)
        elif x.lo >= B.t_ret - EPS and not (str(x.ref).startswith(('avvio ', 'fine ')) and
                                             B.t_bo - EPS <= x.lo - L < B.t_ret - EPS):
            # (giro 9) un comando d'avvio o di fine mandato durante il taglio non arriva alla VMC senza corrente anche se
            # il suo tempo di risposta finisce dopo il ritorno: va con il ramo sotto (R_A27_RIP, ripetuto)
            for b in out:
                _copia_tr(b, x, x.lo, x.hi)
        elif x.lo <= B.t_bo + EPS:
            # finestra che comincia prima del taglio (o nello stesso istante: conta l'ordine del registro della VMC)
            nuovi = []
            for b in out:
                b2 = b.copia(b.nome + '+rimandato')
                _copia_tr(b, x, x.lo, B.t_bo)
                _copia_tr(b2, x, B.t_ret + 0.001, max(x.hi, hi_post))
                nuovi.append(b2)
            out += nuovi
        else:
            for b in out:
                _copia_tr(b, x, B.t_ret + 0.001, max(x.hi, hi_post))
                b.regola('R_A27_RIP')
    # R_A27_RIP: un comando dell'allerta (avvio, fine) mandato mentre la VMC non risponde viene ripetuto e arriva dopo
    # il ritorno; anche un comando senza cambio di velocita' nel modello della Classe A (es. Umidita' con la VMC gia'
    # alla sua velocita', fine degli Inquinanti partiti da una velocita' diversa da 0) riporta la VMC, ripartita a
    # Velocita' 1, alla velocita' dell'allerta. Il Foglio non dice se un comando senza cambio parte: facoltativo
    # (alternative con e senza)
    rinvii = []
    if caso['A'] != 'NESSUNA':
        t_on, t_a, t_off, t_e = M.tempi(M_caso(caso))
        for K in (t_a, t_e):
            if B.t_bo - L - TOL - EPS <= K < B.t_ret - EPS:
                # (giro 14, g14-fs) comando che la VMC ha eseguito nel TOL prima del taglio (o nello stesso istante, prima
                # del taglio nell'ordine del registro della VMC): e' il comando eseguito e non letto del giro 10 (QF6), non
                # un comando in viaggio. Es. F|S|CONG|s2|L3.7|D30|V1|29.8: fine del Congelamento mandata a 26,0, eseguita a
                # 29,7, taglio a 29,8, ultima lettura 0
                vs = stato(a, K + L + TOL, caso['s0'])
                eseguito = any(K + L - TOL - EPS <= t and v in vs for t, v in B.eseguiti_al_taglio)
                rinvii.append((B.t_ret + 0.002, hi_post, vs, K,
                               eseguito and (B.v_letta not in vs or B.t_bo < K + L + M.RL)))
            elif B.t_ret - EPS <= K < B.t_R:
                rinvii.append((K + L - TOL, K + L + TOL, stato(a, K + L + TOL, caso['s0']), K, False))
            elif K < B.t_bo - L - TOL - EPS and B.t_bo - K <= RIL_CONF + L:
                # (giro 10, g10-mod) comando eseguito dalla VMC prima del taglio ma non ancora confermato da una lettura
                # (l'ultima velocita' letta prima del taglio non e' quella del comando): per Home Assistant la VMC non lo
                # ha eseguito e lo ripete ogni 4-5 s (A27 «RIPETUTO OGNI 4-5 SECONDI FINCHE' LA VMC NON LO ESEGUE»); la
                # prima ripetizione che trova la VMC accesa arriva dopo il ritorno (K + n·4,05 + tempo della VMC), al
                # piu' tardi con il ripristino
                # Non confermato: l'ultima velocita' letta non e' quella del comando, oppure (comando senza cambio di
                # velocita') il taglio arriva prima della lettura che segue l'esecuzione (al piu' 1,15 s dopo, A27 N.B.)
                vs = stato(a, K + L + TOL, caso['s0'])
                if B.v_letta not in vs or B.t_bo < K + L + M.RL:
                    rinvii.append((B.t_ret + 0.002, hi_post, vs, K, True))
    for b in out:
        if B.v_pon is not None:
            b.add(B.t_ret, B.t_ret, B.v_pon, 'ritorno della corrente (fatto della VMC)')
    for lo, hi, vs, K, non_letto in rinvii:
        nuovi = []
        for b in out:
            for v in sorted(vs):
                b2 = b.copia(b.nome + f'+comando{K:.0f}' + ('_non_letto' if non_letto else ''))
                M._ha(b2, lo, hi, v, f'comando dell\'allerta delle {K:.1f} (A27)', ciclo=True)
                b2.regola('R_A27_RIP')
                if non_letto:
                    b2.non_letto = v
                nuovi.append(b2)
        out += nuovi
    for b in out:
        # a parita' di inizio, prima le transizioni esatte (la scelta), poi le finestre che la seguono
        b.tr = [x for _, x in sorted(enumerate(b.tr), key=lambda p: (round(p[1].lo, 3), 0 if p[1].lo == p[1].hi else 1, p[0]))]
        b.finale = a.finale
    return out


def M_caso(caso):
    return dict(caso, classe='A', t_on=caso['t_on'] or 10.0, t_off=caso['t_off'] or 10.0)


GIRO = 4.05     # A27: ripetizione del comando ogni 4-5 s (giro di conferma misurato: 4,05 s)
RIL_CONF = 7.0 + M.RL   # A27 N.B. «DOPO OGNI COMANDO DELL'AUTOMAZIONE LA VELOCITA' SI LEGGE OGNI SECONDO PER 7 SECONDI»


def _conferma_del_ripristino(L):
    """(giro 13, g13-f1) Secondi fra il comando di ripristino e la sua conferma letta (A23 «FINCHE' LA VMC NON LO
    CONFERMA»): la prima lettura dopo che la VMC lo ha eseguito (latenza L), con le letture ogni secondo dopo il comando
    (A27 N.B.): 1 s con una VMC veloce (rilettura), 4 s con L = 3,7 s; al più il giro di conferma (4,05 s)."""
    secondi = 1.0
    while secondi < L - EPS:
        secondi += 1.0
    return min(GIRO, secondi)


def _ripristino(b, B, L, v, ref, dopo=None):
    """Comando di ripristino (o di rimando) a t_R. dopo: istante di una scelta fatta col comando in viaggio (arriva
    dopo la scelta, A27 N.B.). A27 N.B. «UN COMANDO DOVUTO A UN NUOVO EVENTO [...] ASPETTA LA FINE DEL GIRO DI CONFERMA
    DEL COMANDO GIA' PARTITO»: i comandi delle allerte che cadono nel giro di conferma del ripristino possono aspettarlo
    (Tr.ciclo, lettura dei punti 2 e 3 della Classe A)."""
    lo = B.t_R - TOL if dopo is None else max(B.t_R - TOL, dopo + 0.001)
    M._ha(b, lo, B.t_R + TOL + L, v, ref, ciclo=True)
    b.regola(ref)
    b.finale_senza_rip = b.finale
    if not any(x.lo > lo + EPS for x in b.tr):
        # (giro 10, g10-mod) il ripristino (o il rimando) e' l'ultimo comando: la VMC finisce alla sua velocita' (prima la
        # velocita' finale restava quella del modello senza Black-Out anche quando il rimando la cambiava)
        b.finale = v
    for x in b.tr:
        if x.lo < x.hi and B.t_R - TOL <= x.lo <= B.t_R + GIRO + L + M.RL + TOL:
            x.ciclo = True
    if hasattr(b, '_ord'):
        del b._ord


def _con_ripristino(alts_A, caso, F, B, nome='', dopo=None, bersaglio=None, finendo=False):
    """Alternative con il ripristino (o il rimando della ripartenza non rilevata) a t_R. bersaglio: velocita' del
    ripristino date dal modello senza la scelta (scelta col ripristino in viaggio o non ancora letta). finendo (giro 9):
    interruzione arrivata mentre l'allerta stava finendo, A23 «SE IL BLACK-OUT ARRIVA MENTRE UN'ALLERTA STA FINENDO, TORNA
    ALLA VELOCITA' DI FINE ALLERTA» e, per l'interruzione non rilevata, «VALE COME UN BLACK-OUT»: solo la velocita' di
    fine allerta (bersaglio), senza la domanda QF1 (che riguarda un'allerta in corso)."""
    out = []
    s0, L = caso['s0'], caso['L']
    for a in alts_A:
        for b in _sposta(a, caso, B):
            b.nome += nome
            if B.rilevato:
                b.regola('R_A23_RIL')
                for v in sorted(bersaglio or stato(a, B.t_R, s0)):
                    c = b.copia(b.nome + f'+ripristino{v}')
                    _ripristino(c, B, L, v, 'R_A23_RIP', dopo)
                    out.append(c)
            elif B.v_pon == 1 and B.v_letta != 1 and not B.ripartenza_letta:
                # (giro 14, g14-fs) A23 ultimo capoverso «SE LA VMC RIPARTE DA SOLA A VELOCITA' 1»: Home Assistant non legge
                # la Velocita' 1 della ripartenza (il comando dell'automazione ripetuto, A27, arriva prima della prima
                # lettura dopo il ritorno, anche se e' la Velocita' 1): non vede la ripartenza e non c'e' nulla da
                # rimandare, come per il comando eseguito e non letto del giro 10 (QF6: «SE IL COMANDO RIPETUTO ARRIVA
                # PRIMA CHE HOME ASSISTANT LEGGA LA VELOCITA' 1 LA RIPARTENZA NON SI VEDE»). Es. F|S|CONG|s1|L0.5|D30|R|26.5:
                # fine del Congelamento eseguita a 26,5 nell'istante del taglio, ripetuta e arrivata a 58,9, prima lettura
                # (1) a 58,95: nessun rimando della Velocita' 0 letta prima dell'interruzione
                out.append(b)
            elif B.v_pon == 1 and B.v_letta != 1 and finendo:
                for v in sorted(bersaglio):
                    c = b.copia(b.nome + f'+rimando{v}')
                    _ripristino(c, B, L, v, 'R_A23_NR', dopo)
                    out.append(c)
            elif B.v_pon == 1 and B.v_letta != 1 and getattr(b, 'non_letto', None) is not None and B.v_leg != 1:
                # (giro 10, g10-mod) il comando eseguito e non letto prima del taglio, ripetuto (A27), arriva prima che
                # Home Assistant legga la Velocita' 1: la ripartenza non si vede (A23 «SE LA VMC RIPARTE DA SOLA A
                # VELOCITA' 1»: la prima lettura e' la velocita' del comando) e non c'e' nulla da rimandare
                out.append(b)
            elif B.v_pon == 1 and B.v_letta != 1:
                tv = set(bersaglio or stato(a, B.t_R, s0))
                fc = _finendo_al_taglio(caso, B)
                for v in sorted(tv | {B.v_letta}):
                    c = b.copia(b.nome + f'+rimando{v}')
                    _ripristino(c, B, L, v, 'R_A23_NR', dopo)
                    # QF6 (giro 10): comando eseguito e non letto prima del taglio, ripetuto al ritorno (A27) dopo che
                    # Home Assistant ha letto la Velocita' 1 della ripartenza: l'ultima velocita' letta e' quella di prima
                    # del comando. Fuori da QF6: QF1 (l'allerta cambia la velocita' durante l'interruzione)
                    q = 'QF6' if getattr(b, 'non_letto', None) is not None else 'QF1'
                    if tv != {B.v_letta}:
                        # QF1: B = la velocita' dell'allerta (come il ripristino), A = l'ultima velocita' letta; la
                        # velocita' che e' tutte e due vale con ogni scelta
                        if v not in tv:
                            c.amb.append(S.lettura(q, 'A'))
                        elif v != B.v_letta:
                            c.amb.append(q)
                        if fc and q == 'QF1':
                            # (giro 12) QF8: taglio nell'attesa della fine (allerta che stava finendo): con la lettura
                            # A decide QF1 (come prima), con la B solo la velocita' di fine allerta, senza QF1 (A23 «SE
                            # IL BLACK-OUT ARRIVA MENTRE UN'ALLERTA STA FINENDO, TORNA ALLA VELOCITA' DI FINE ALLERTA»).
                            # (giro 15, g15-mf) lettura C: B se il comando di fine ripetuto (A27 «RIPETUTO OGNI 4-5
                            # SECONDI FINCHE' LA VMC NON LO ESEGUE») arriva alla VMC dopo il ritorno e Home Assistant ne
                            # legge la velocita' prima del rimando (vale lui), A se tutte le ripetizioni vanno perse
                            # (la VMC resta alla Velocita' 1 della ripartenza: A23 ultimo capoverso)
                            ca = _fine_confermata(F, B, tv)
                            if v in tv and v != B.v_letta:
                                c2 = c.copia(c.nome + '+QF8_B')
                                c2.amb = [e for e in c2.amb if e != q] + [S.lettura('QF8', 'B', 'C') if ca else
                                                                          S.lettura('QF8', 'B')]
                                out.append(c2)
                            c.amb.append(S.lettura('QF8', 'A') if ca else S.lettura('QF8', 'A', 'C'))
                    out.append(c)
            else:
                out.append(b)
    # QF1: se le due letture coincidono con una alternativa senza etichetta, quella vale
    return out


def _finendo_al_taglio(caso, B):
    """(giro 12) QF8: interruzione arrivata nell'attesa della fine dell'allerta (sensore gia' rientrato, t_off <= t_bo <
    t_e): l'allerta stava finendo.
    (giro 15, g15-mf; rapporto g14-fs par. 3c) anche con il comando di fine gia' mandato e ancora in viaggio al taglio
    (t_e <= t_bo < t_e + L, la VMC non l'ha eseguito): A23 «SE IL BLACK-OUT ARRIVA MENTRE UN'ALLERTA STA FINENDO» e,
    per Home Assistant, il comando di fine non ancora confermato e' ripetuto come nell'attesa della fine (A27). Il
    comando di fine eseguito dalla VMC prima del taglio e non letto resta QF6 (_sposta, _con_ripristino). Es.
    F|S|UMID|s0|L3.7|D30|V1|87.0: fine dell'Umidita' mandata a 86,0, taglio a 87,0, ultima ripetizione a 116,3 persa,
    ritorno a 117,0, lettura 1 a 118,95, rimando della Velocita' 3 a 151,05 (A); F|S|UMID|s0|L3.7|D30|V1|86.3:
    ripetizione a 116,3 nell'istante del ritorno, arrivata (lettura 0 a 123,95: B). Prima tutti e due erano QF1."""
    if caso.get('A', 'NESSUNA') == 'NESSUNA':
        return False
    t_on, t_a, t_off, t_e = M.tempi(M_caso(caso))
    return t_off - EPS <= B.t_bo < t_e + caso['L'] - EPS


def _fine_confermata(F, B, tv):
    """(giro 15, g15-mf; rapporto g14-fs par. 3c) QF8 lettura C: dopo la prima lettura del ritorno (la Velocita' 1 della
    ripartenza) e prima del rimando Home Assistant legge la velocita' di fine allerta: una ripetizione del comando di
    fine e' arrivata alla VMC dopo il ritorno (A27). Es. F|S|UMID|s0|L3.7|D30|V1|80.0: ritorno a 110,0, ripetizione a
    111,25 (arriva a 114,95), lettura 1 a 112,3 e 0 a 118,95: vale la fine (B). F|S|UMID|s0|L3.7|D30|V1|81.3: ultima
    ripetizione a 111,25 persa (ritorno a 111,3), lettura 1 a 113,95 e poi niente fino al rimando della Velocita' 3 (A)."""
    if B.t_leg is None:
        return False
    return any(B.t_leg + EPS < t < B.t_R - TOL - EPS and x in tv for t, x in F.raw)


def _fine_dopo_offline(caso, B):
    """(giro 15, g15-mf; rapporti g13-f2 par. 4 e g14-fc par. 4b) QF9 e QF5 B valgono solo per una fine che Home Assistant
    manda quando vede gia' la VMC OFF-Line (t_e > B.t_cf, la stessa condizione di _qf5_tempi): una fine mandata prima
    (VMC ancora ON-Line per il ping, letture fallite o no) segue il suo TIMING e il comando, perso, e' ripetuto (A27
    «RIPETUTO OGNI 4-5 SECONDI FINCHE' LA VMC NON LO ESEGUE»): la principale, senza la domanda. Es.
    F|S|CO2|s6|L3.7|D30|V1|39.2: taglio a 39,2, fine degli Inquinanti mandata a 50,0, VMC OFF-Line vista a 53,0, la
    ripetizione arriva dopo il ritorno (73,95): prima «QF9 scelta A: il codice segue la lettura B»."""
    if caso.get('A', 'NESSUNA') == 'NESSUNA':
        return False
    t_e = M.tempi(M_caso(caso))[3]
    return t_e > B.t_cf + EPS


def _avvio_in_viaggio(alts, caso, F, B):
    """(giro 12) QF7: taglio nella situazione di QF4 (t_a <= t_bo) con il comando d'avvio dell'allerta ancora in viaggio:
    mandato a t_a, la VMC lo eseguirebbe dopo la sua risposta (t_bo < t_a + L) e al taglio e' ancora alla velocita' di
    prima, diversa da quella dell'allerta. Home Assistant vede le stesse cose del taglio subito prima dell'avvio (avvio
    durante il Black-Out, QF5): il comando d'avvio parte e non arriva."""
    if caso.get('A', 'NESSUNA') == 'NESSUNA':
        return False
    t_on, t_a, t_off, t_e = M.tempi(M_caso(caso))
    L = caso['L']
    if not (t_a - EPS <= B.t_bo < t_a + L - EPS):
        return False
    prima = [v for t, v, _ in F.vel if t <= t_a + EPS]
    v0 = prima[-1] if prima else F.v0
    allerta = set()
    for a in alts:
        allerta |= stato(a, t_a + L + 0.5, caso['s0'])
    return v0 not in allerta


def _taglio_visto_dopo_l_avvio(caso, B):
    """(giro 13, g13-mod) QF7 allo specchio: taglio PRIMA del comando d'avvio dell'allerta (t_bo < t_a) che Home
    Assistant vede (VMC OFF-Line dal ping) solo DOPO il comando d'avvio (t_a < t_ipoff), con la memoria del Black-Out
    accesa. Per Home Assistant l'allerta e' partita prima del Black-Out (situazione di QF4): non distingue questo taglio
    da quello subito dopo il comando d'avvio (come QF7). Esempi (codice 6c7d9be, rapporto g12-f par. 4, «2 QF5 A»):
    F|S|CONG|s1|L3.7|D60|R|7.9 (taglio a 7,9, avvio del Congelamento a 10,0, OFF-Line visto a 13,0: al ripristino la
    velocita' di fine allerta) e F|S|DELTA|s0|L3.7|D60|V1|12.7 (avvio a 14,0, OFF-Line visto a 23,0). Restituisce una
    copia dei fatti del Black-Out con il taglio all'istante del comando d'avvio (come lo vede Home Assistant), o None."""
    if caso.get('A', 'NESSUNA') == 'NESSUNA' or not B.memoria or B.t_ipoff is None:
        return None
    t_on, t_a, t_off, t_e = M.tempi(M_caso(caso))
    if not (B.t_bo < t_a - EPS and t_a < B.t_ipoff - EPS and t_a < t_off - EPS):
        return None
    Bv = copy.copy(B)
    Bv.t_bo = t_a
    return Bv


def _qf4(alts_A, caso, F, B):
    """QF4 (da decidere): Black-Out rilevato arrivato durante un'allerta (prima del rientro del sensore) che finisce
    prima del ripristino. Lettura A (modello): al ripristino la VMC va alla velocita' di fine allerta (A23 «LA
    VELOCITA' MEMORIZZATA TORNA A FINE ALLERTA»). Lettura B: A23 «AL RIPRISTINO LA VMC TORNA ALLA VELOCITA' IN USO PRIMA
    DEL BLACK-OUT» (la velocita' dell'allerta), poi l'allerta finisce con la sua attesa contata dal ripristino."""
    A = caso['A']
    rimando = B.rilevato or (B.v_pon == 1 and B.v_letta != 1)
    if A == 'NESSUNA' or not rimando:
        return []
    t_on, t_a, t_off, t_e = M.tempi(M_caso(caso))
    if not (t_a - EPS <= B.t_bo < t_off - EPS and t_e < B.t_R + EPS):
        return []
    out = []
    L, s0 = caso['L'], caso['s0']
    for a in alts_A:
        prima = stato(a, B.t_bo - EPS, s0)
        b0 = a.copia(a.nome + '+QF4_B')
        d = B.t_R + M.T_OFF[A] - t_e
        for x in b0.tr:
            if str(x.ref).startswith('fine '):
                # A27 N.B.: allo scadere dell'attesa, se l'ultimo comando (il ripristino, senza cambio di velocita') non
                # risulta eseguito si aspetta che la VMC lo esegua, al massimo 12 secondi
                x.lo += d
                x.hi += d + M.MAX_ATT
        if hasattr(b0, '_ord'):
            del b0._ord
        for b in _sposta(b0, caso, B):
            for v in sorted(prima):
                c = b.copia(b.nome + f'+ripristino{v}')
                _ripristino(c, B, L, v, 'R_A23_RIP' if B.rilevato else 'R_A23_NR')
                c.amb.append('QF4')
                out.append(c)
    return out


def _qf4_ferma(alts_A, caso, F, B):
    """(giro 11, g11-mod) Situazione di QF4 (stessa condizione di _qf4) con la lettura B di QF5 e la lettura A di QF4:
    A23 «FINO AL RIPRISTINO LE ALLERTE RESTANO FERME: NON PARTONO E NON FINISCONO» (QF5 = B, la memoria del Black-Out
    e' accesa per costruzione: Black-Out rilevato o ripartenza a Velocita' 1 non rilevata) e «SE L'ALLERTA E' FINITA
    DURANTE IL BLACK-OUT, AL RIPRISTINO LA VMC VA ALLA VELOCITA' DI FINE ALLERTA» (QF4 = A, «LA VELOCITA' MEMORIZZATA
    TORNA A FINE ALLERTA»): nessun comando di fine prima del ripristino (e nessuna ripetizione dell'avvio dopo il ritorno,
    salvo quella del comando ancora in viaggio al taglio, facoltativa come in _sposta), al ripristino (o al rimando della
    ripartenza non rilevata, senza la domanda QF1: l'allerta e' finita) la velocita' di fine allerta. Prima il modello
    aveva per la lettura A di QF4 solo l'allerta non ferma (comandi ripetuti dopo il ritorno, lettura A di QF5) e, con
    QF3 = B, la fine ripartita dal ritorno ON-Line PRIMA del ripristino (55 F|S|PDR, 6 F|S|UMID|...|R|39.0, Congelamento
    e Δ Temp. con l'attesa che scade con la VMC OFF-Line: rapporto g10-f par. 4). Etichette 'QF5' (lettura B) e 'QF4=A'."""
    A = caso['A']
    if A == 'NESSUNA' or not B.memoria:
        return []
    t_on, t_a, t_off, t_e = M.tempi(M_caso(caso))
    if not (t_a - EPS <= B.t_bo < t_off - EPS and t_e < B.t_R + EPS):
        return []
    out = []
    for a in alts_A:
        fine = stato(a, B.t_R, caso['s0'])
        b = a.copia(a.nome + '+QF4_A_ferma')
        b.tr = [x for x in b.tr if not (str(x.ref).startswith('fine ') or
                                         (str(x.ref).startswith('avvio ') and x.lo > B.t_bo + EPS))]
        if hasattr(b, '_ord'):
            del b._ord
        # t_off lontano: nessuna ripetizione del comando di fine (l'allerta non finisce prima del ripristino); resta
        # quella, facoltativa, del comando d'avvio in viaggio o eseguito e non letto al taglio (R_A27_RIP, _sposta)
        for z in _con_ripristino([b], dict(caso, t_off=1e6), F, B, '', bersaglio=fine, finendo=True):
            z.amb += ['QF5', S.lettura('QF4', 'A')]
            z.regola('QF5')
            out.append(z)
    return out


def _senza_ripristino(alts_A, caso, B, nome=''):
    out = []
    for a in alts_A:
        for b in _sposta(a, caso, B):
            b.nome += nome
            b.regola('R_A23_SCELTA')
            out.append(b)
    return out


def _rimando_dopo(b, B, L, a_scelta, s0):
    """Ripristino arrivato dopo la scelta (in viaggio o non ancora letta): la scelta viene rimandata (A27 N.B.)."""
    for v in sorted(stato(a_scelta, B.t_R + L + M.RL + M.RS, s0)):
        c = b.copia(b.nome + f'+rimando_scelta{v}')
        c.finale = getattr(b, 'finale_senza_rip', c.finale)     # la scelta rimandata viene dopo il ripristino
        M._ha(c, B.t_R + L - TOL, B.t_R + L + M.RL + M.RS + L + TOL, v, 'R_A27_VIAGGIO', ciclo=True)
        c.regola('R_A27_VIAGGIO')
        yield c


def _qf2(alts_scelta, caso, F, B):
    """QF2 (da decidere): scelta durante un'allerta mentre si aspetta il ripristino. Lettura A (modello, C6/D6/F6/A21/A31
    con i loro TIMING dalla scelta): l'allerta reagisce alla scelta come senza Black-Out, A23 dice solo che il ripristino
    non avviene. Lettura B: A23 «UNA VELOCITA' SCELTA PRIMA DEL RIPRISTINO RESTA»: la scelta resta fino allo scadere
    dei 32 s del ripristino, poi l'allerta la tratta come scelta in quell'istante (le sue transizioni dopo la scelta
    si spostano da quando Home Assistant conosce la scelta a t_R)."""
    src, c, t_c, L = caso['src'], caso['c'], caso['t_c'], caso['L']
    if src == 'card_u':
        noto = t_c
    else:
        noto = F.lettura(t_c, c)
        noto = t_c + M.RS if noto is None else noto
    d = B.t_R - noto
    if d <= 0:
        return []
    t_on, t_a, t_off, t_e = M.tempi(M_caso(caso))
    out = []
    for a in alts_scelta:
        b = a.copia(a.nome + '+QF2_B')
        for x in b.tr:
            if x.lo > t_c - EPS and x.lo < t_e - EPS and not (x.lo == x.hi and x.v == c):
                x.lo += d
                x.hi += d
        if hasattr(b, '_ord'):
            del b._ord
        for z in _senza_ripristino([b], caso, B, ''):
            z.amb.append('QF2')
            out.append(z)
    return out


def _qf3(alts, caso, B):
    """QF3 (da decidere): attesa d'avvio o di fine di un'allerta (C6-G6: TIMING dal superamento o dal rientro del
    sensore) che scade mentre la VMC e' OFF-Line, o con il sensore cambiato mentre la VMC era OFF-Line. Lettura A
    (modello): l'attesa conta dal sensore e il comando, ripetuto (A27), arriva dopo il ritorno. Lettura B: l'attesa
    riparte da quando Home Assistant vede la VMC di nuovo ON-Line (come per un'allerta iniziata o finita a Home
    Assistant spento, A27 «RIPARTE O SI CHIUDE CON LA PROPRIA ATTESA»).
    Giro 11 (g11-mod; rapporti g10-f par. 4 e g10-mod par. 7): con la memoria del Black-Out accesa (Black-Out rilevato,
    o ripartenza a Velocita' 1 non rilevata: B.memoria) l'attesa ripartita dal ritorno ON-Line scade SEMPRE prima del
    ripristino (TIMING al piu' 28 s, ripristino 32 s dopo il ritorno ON-Line con la velocita' leggibile: A23 «TIMING 32
    SECONDI DA QUANDO LA SUA VELOCITA' TORNA LEGGIBILE»), cioe' quando per la lettura B di QF5 (A23 «FINO AL RIPRISTINO
    LE ALLERTE RESTANO FERME: NON PARTONO E NON FINISCONO») l'allerta e' ancora ferma: la lettura B di QF3 con la memoria
    accesa vale solo insieme alla lettura A di QF5 (etichetta di lettura 'QF5=A'). Con QF5 = B la QF3 non si pone: al
    ripristino decide QF4 (A23 «LA VELOCITA' MEMORIZZATA TORNA A FINE ALLERTA», QF4 = A: la velocita' di fine allerta,
    _qf4_ferma) o QF5 stessa (_qf5)."""
    A = caso['A']
    if A == 'NESSUNA' or B.t_ipon is None:
        return []
    t_on, t_a, t_off, t_e = M.tempi(M_caso(caso))
    sposta = {}
    for nome, ev, K, T in (('avvio', t_on, t_a, M.T_ON[A]), ('fine', t_off, t_e, M.T_OFF[A])):
        # (giro 9) l'attesa scade «CON LA VMC OFF-LINE» per Home Assistant: dopo che la vede OFF-Line (prima, per Home
        # Assistant la VMC e' ON-Line: il comando parte e viene ripetuto, R_A27_RIP)
        if ev < B.t_ipon - EPS and K >= B.t_ipoff - EPS and B.t_ipon + T > K + EPS:
            sposta[nome] = B.t_ipon + T - K
    if not sposta:
        return []
    out = []
    nomi = sorted(sposta)
    sottoinsiemi = [[n] for n in nomi] + ([nomi] if len(nomi) > 1 else [])
    if 'avvio' in sposta and t_a + sposta['avvio'] >= t_off - EPS:
        # giro 9 (g9-mod): con l'attesa ripartita da ON-Line l'avvio cadrebbe dopo il rientro del sensore: l'allerta
        # non parte (C6-G6: l'allerta parte se il sensore resta oltre soglia per tutto il TIMING; come per QF5, «un
        # sensore rientrato prima non la fa partire»). Alternative del modello senza allerta (qf3_mai)
        sottoinsiemi = [x for x in sottoinsiemi if 'avvio' not in x]
        out.append('mai')
    # (giro 14, g14-fs) comando d'avvio mandato durante il taglio (perso) e ripetuto (A27 «RIPETUTO OGNI 4-5 SECONDI
    # FINCHE' LA VMC NON LO ESEGUE»): con la fine ripartita dal ritorno ON-Line (lettura B) il comando di fine aspetta
    # la conferma dell'avvio ripetuto (A27 N.B. «ASPETTA LA FINE DEL GIRO DI CONFERMA DEL COMANDO GIA' PARTITO»), al piu'
    # come la ripetizione dell'avvio (R_A27_RIP, _sposta: fino al ripristino). Es. F|S|CONG|s2|L3.7|D30|R|6.0: taglio
    # 6,0-36,0, avvio del Congelamento a 10,0 ripetuto e confermato a 43,4, fine (rientro a 26,0, attesa ripartita da
    # ON-Line a 39,05) mandata a 46,45 dopo il giro di conferma dell'avvio. Prima la lettura B voleva la fine entro il
    # TOL da 39,05 + L: non si distingueva dalla A solo per il ritardo della ripetizione
    L = caso['L']
    # Solo senza la memoria del Black-Out: con la memoria accesa (Black-Out rilevato) la ripetizione dell'avvio si ferma al
    # rilevamento e al ritorno ON-Line non c'e' nessun comando da confermare
    avvio_ripetuto = (not B.memoria and 'avvio' not in sposta and B.t_bo - L - TOL - EPS <= t_a < B.t_ret - EPS)
    hi_rip = B.t_R + L + TOL + M.RL
    for a in alts:
        for sub in sottoinsiemi:
            b = a.copia(a.nome + '+QF3_B_' + '_'.join(sub))
            for x in b.tr:
                for nome in sub:
                    if str(x.ref).startswith(nome + ' '):
                        x.lo += sposta[nome]
                        x.hi += sposta[nome]
                        if nome == 'fine' and avvio_ripetuto and x.lo < x.hi:
                            x.hi = max(x.hi, hi_rip)
            if hasattr(b, '_ord'):
                del b._ord
            b.amb.append('QF3')
            if B.memoria:
                # (giro 11) fine o avvio ripartiti dal ritorno ON-Line prima del ripristino: solo con le allerte non
                # ferme durante il Black-Out (QF5 = A)
                b.amb.append(S.lettura('QF5', 'A'))
            b.regola('QF3')
            out.append(b)
    return out


def _qf5_tempi(caso, B, t_gf, qf4=True):
    """QF5 lettura B: istanti nuovi del sensore (t_on, t_off) per l'avvio e la fine fermi fino a t_gf, oppure None
    (nessun evento fermo), oppure 'mai' (sensore rientrato prima che l'avvio possa partire: l'allerta non parte)."""
    A = caso['A']
    if A == 'NESSUNA' or not B.memoria or t_gf is None:
        return None
    t_on, t_a, t_off, t_e = M.tempi(M_caso(caso))
    t_cf = B.t_cf
    avvio = t_on < t_gf - EPS and t_a > t_cf + EPS
    fine = t_off < t_gf - EPS and t_e > t_cf + EPS and not avvio
    out = []
    if fine and t_off < B.t_bo + EPS and t_e < t_gf - EPS:
        # A23 «SE IL BLACK-OUT ARRIVA MENTRE UN'ALLERTA STA FINENDO, TORNA ALLA VELOCITA' DI FINE ALLERTA» con la lettura
        # B (allerte ferme fino al ripristino): la fine non parte prima del ripristino e al ripristino la VMC va alla
        # velocita' di fine allerta (giro 9, g9-mod; prima: fuori da QF5). Taglio nello stesso istante del rientro: le
        # due fasi (anche l'allerta in corso, sotto)
        out.append('finendo')
    if fine and t_off < B.t_bo - EPS:
        fine = False            # stava finendo: solo la lettura sopra
    if qf4 and fine and t_a - EPS <= B.t_bo < t_off - EPS and t_e < B.t_R + EPS:
        fine = False            # situazione di QF4 (stessa condizione di _qf4): decide QF4 (salvo QF7 B, giro 12)
    if avvio:
        if t_off < t_gf + M.T_ON[A] - EPS:
            return 'mai'
        return t_gf, t_off
    if fine:
        out.append((t_on, t_gf))
    if not out:
        return None
    return out if len(out) > 1 or out[0] == 'finendo' else out[0]


def _qf5(caso, F, B, ca_scelta=None, noto=None, qf4=True):
    """QF5 lettura B (vedi il docstring): alternative con l'avvio o la fine fermi fino al ripristino (t_R), o fino alla
    scelta che annulla il ripristino (A23), con la loro attesa contata da li'. Etichetta 'QF5'."""
    # (giro 13, g13-f1) A23 «IL COMANDO DI RIPRISTINO VIENE RIPETUTO FINCHE' LA VMC NON LO CONFERMA»: la memoria si
    # spegne quando la VMC conferma il ripristino, cioè alla prima lettura dopo che la VMC lo ha eseguito (dopo ogni
    # comando la velocità si legge ogni secondo, A27 N.B.), al più alla fine del giro di conferma. Prima: sempre alla
    # fine del giro di 4,05 s (il codice controllava la conferma solo lì)
    t_gf = B.t_R + _conferma_del_ripristino(caso['L'])
    if noto is not None and noto < B.t_R - EPS:
        t_gf = max(noto, B.t_cf)
    tt = _qf5_tempi(caso, B, t_gf, qf4)
    if tt is None:
        return []
    if isinstance(tt, list):
        out = []
        for x in tt:
            if x == 'finendo':
                if ca_scelta is None:
                    out += _qf5_finendo(caso, F, B)
            else:
                out += _qf5_da(caso, F, B, x, ca_scelta, noto)
        return out
    return _qf5_da(caso, F, B, tt, ca_scelta, noto)


def _qf5_finendo(caso, F, B):
    """QF5 lettura B con l'allerta che stava finendo al taglio (A23 «SE IL BLACK-OUT ARRIVA MENTRE UN'ALLERTA STA
    FINENDO, TORNA ALLA VELOCITA' DI FINE ALLERTA»): nessun comando di fine prima del ripristino, al ripristino (o al
    rimando della ripartenza non rilevata) la velocita' di fine allerta. Etichetta 'QF5'."""
    ca = dict(caso, classe='A', t_on=caso['t_on'] or 10.0, t_off=caso['t_off'] or 10.0)
    out = []
    for a in M.prevedi(ca, F):
        b = a.copia(a.nome + '+fine_al_ripristino')
        b.tr = [x for x in b.tr if not str(x.ref).startswith('fine ')]
        if hasattr(b, '_ord'):
            del b._ord
        for z in _con_ripristino([b], dict(caso, A='NESSUNA'), F, B, '+QF5_B', bersaglio={a.finale}, finendo=True):
            z.finale = a.finale
            z.amb.append('QF5')
            z.regola('QF5')
            out.append(z)
    return out


def _qf5_da(caso, F, B, tt, ca_scelta, noto):
    base = dict(ca_scelta if ca_scelta is not None else caso)
    base.update(classe='A')
    if tt == 'mai':
        c5 = dict(caso, A='NESSUNA')
        ca5 = dict(base, A='NESSUNA', t_on=10.0, t_off=10.0)
    else:
        c5 = dict(caso, t_on=tt[0], t_off=tt[1])
        ca5 = dict(base, t_on=tt[0], t_off=tt[1])
    alts = M.prevedi(ca5, F)
    if noto is not None and noto < B.t_R - EPS:
        out = _senza_ripristino(alts, c5, B, '+QF5_B')
    else:
        out = _con_ripristino(alts, c5, F, B, '+QF5_B')
    for b in out:
        b.amb.append('QF5')
        b.regola('QF5')
    return out


def _segna(alts, domanda):
    """Lettura A (principale) di una domanda nella sua situazione: etichetta di lettura 'QFn=A' (modello_scelte)."""
    for a in alts:
        e = S.lettura(domanda, 'A')
        if e not in a.amb:
            a.amb.append(e)


def prevedi(caso, F, B):
    ca = dict(caso)
    ca.update(classe='A', t_on=caso['t_on'] or 10.0, t_off=caso['t_off'] or 10.0)
    src, c, t_c = caso.get('src'), caso.get('c'), caso.get('t_c')
    L, s0 = caso['L'], caso['s0']
    if src is None:
        alts = M.prevedi(ca, F)
        q3 = _qf3(alts, caso, B)
        q4 = _qf4(alts, caso, F, B)
        princ = _con_ripristino(alts, caso, F, B)
        mai = 'mai' in q3
        q3 = [x for x in q3 if x != 'mai']
        q3r = _con_ripristino(q3, caso, F, B)
        if mai:
            # QF3 B con l'avvio dopo il rientro del sensore: l'allerta non parte (modello senza allerta)
            cn = dict(caso, A='NESSUNA')
            for b in _con_ripristino(M.prevedi(dict(ca, A='NESSUNA', t_on=10.0, t_off=10.0), F), cn, F, B,
                                     '+QF3_B_avvio_mai'):
                b.amb.append('QF3')
                if B.memoria:
                    b.amb.append(S.lettura('QF5', 'A'))     # (giro 11) come in _qf3
                b.regola('QF3')
                q3r.append(b)
        q5 = _qf5(caso, F, B)
        q4f = _qf4_ferma(alts, caso, F, B) if q4 else []
        # letture A di QF3, QF4 e QF5 nella situazione della domanda (modello_scelte.SCELTE['QF3'], ['QF4'], ['QF5']):
        # l'attesa che riparte dal ritorno ON-Line (QF3 B) con la memoria del Black-Out accesa e' la lettura A di QF5
        if q3 or mai:
            if B.memoria:
                # (giro 11) con la memoria accesa la principale vale con QF3 = A oppure con QF5 = B (allerte ferme fino al
                # ripristino: la QF3 non si pone): due copie, una per lettura
                altra = [a.copia(a.nome) for a in princ]
                _segna(princ, 'QF3')
                for a in altra:
                    a.amb.append(S.lettura('QF5', 'B'))
                princ = princ + altra
            else:
                _segna(princ, 'QF3')
        if q4:
            _segna(princ + q3r, 'QF4')
            if B.memoria and _fine_dopo_offline(caso, B):
                # (giro 15) solo per una fine mandata quando Home Assistant vede gia' la VMC OFF-Line (_fine_dopo_offline)
                # (giro 12) QF9: nella situazione di QF4 con la memoria del Black-Out accesa la principale (fine
                # dell'allerta col suo TIMING prima del ripristino, comandi ripetuti dopo il ritorno) e' la lettura A di
                # QF5; con QF5 = B vale solo con la lettura B di QF9 (larga, quella del giro 11)
                larga = []
                for a in princ:
                    if S.lettura('QF5', 'A') in a.amb:
                        continue
                    c = a.copia(a.nome)
                    c.amb.append(S.lettura('QF5', 'A'))
                    a.amb.append(S.lettura('QF9', 'B'))
                    larga.append(c)
                princ = princ + larga
        if q5:
            _segna(princ + q3r, 'QF5')
        tutte = princ + q3r + q4 + q4f + q5
        if q4 and _avvio_in_viaggio(alts, caso, F, B):
            # (giro 12) QF7: comando d'avvio ancora in viaggio al taglio. A = situazione di QF4 (come prima), B = avvio
            # durante il Black-Out (QF5, come il taglio subito prima dell'avvio), C = tutte e due
            q7 = _qf5(caso, F, B, qf4=False)
            for a in tutte:
                a.amb.append(S.lettura('QF7', 'A', 'C'))
            for a in q7:
                a.nome += '+QF7_B'
                a.amb.append(S.lettura('QF7', 'B', 'C'))
            tutte = tutte + q7
        Bv = _taglio_visto_dopo_l_avvio(caso, B)
        if Bv is not None:
            # (giro 13) QF7 allo specchio: taglio prima del comando d'avvio visto da Home Assistant dopo il comando.
            # B = avvio durante il Black-Out (QF5, le alternative sopra, com'era), A = situazione di QF4 come la vede Home
            # Assistant (taglio all'istante del comando d'avvio: QF4 A con l'allerta ferma, QF4 B), C = tutte e due
            v4 = _qf4(alts, caso, F, Bv) + _qf4_ferma(alts, caso, F, Bv)
            if v4:
                for a in tutte:
                    a.amb.append(S.lettura('QF7', 'B', 'C'))
                for a in v4:
                    a.nome += '+QF7_A_visto'
                    a.amb.append(S.lettura('QF7', 'A', 'C'))
                tutte = tutte + v4
        return tutte
    alts_scelta = M.prevedi(ca, F)
    cb = dict(ca, src=None, c=None, t_c=None)
    alts_base = M.prevedi(cb, F)
    if src == 'card_u':
        noto = t_c
        vicino = (B.t_R - M.DEC - EPS, B.t_R + L + M.RL)
    else:
        noto = t_c + M.RS
        vicino = (B.t_R - M.RS, B.t_R + L + M.RL)
    out = []
    letta = t_c if src == 'card_u' else (F.lettura(t_c, c) or t_c + M.RS)
    if caso['A'] != 'NESSUNA' and B.t_ipon is not None and letta < B.t_ipon - EPS:
        # QF3 (anche per l'attesa che segue una scelta, C6-G6): scelta conosciuta mentre Home Assistant vede ancora la
        # VMC OFF-Line: la reazione dell'allerta puo' contare da quando la VMC e' di nuovo ON-Line
        t_e = M.tempi(M_caso(caso))[3]
        extra = []
        for a in alts_scelta:
            b = a.copia(a.nome + '+QF3_B_scelta')
            for x in b.tr:
                if x.lo > t_c - EPS and x.lo < t_e - EPS and not (x.lo == x.hi and x.v == c):
                    x.lo += B.t_ipon - letta
                    x.hi += B.t_ipon - letta
            if hasattr(b, '_ord'):
                del b._ord
            b.amb.append('QF3')
            extra.append(b)
        _segna(alts_scelta, 'QF3')
        alts_scelta = alts_scelta + extra
    q5 = _qf5(caso, F, B, ca, letta if letta >= B.t_cf - EPS else None)
    persa = src == 'press' and F.prima_della_scelta(t_c, c) == c
    indist = src == 'press' and c == 1 and (B.t_leg is None or t_c < B.t_leg - EPS)
    if t_c < vicino[0] and noto < B.t_R - EPS:
        prima = _senza_ripristino(alts_scelta, caso, B, '+scelta_prima')
        q2 = _qf2(alts_scelta, caso, F, B) if caso['A'] != 'NESSUNA' else []
        if q2:
            _segna(prima, 'QF2')
        out += prima + q2
    elif t_c <= vicino[1]:
        prima = _senza_ripristino(alts_scelta, caso, B, '+scelta_prima')
        q2 = _qf2(alts_scelta, caso, F, B) if caso['A'] != 'NESSUNA' else []
        if q2:
            _segna(prima, 'QF2')
        out += prima + q2
        bers = set()
        for ab in alts_base:
            bers |= stato(ab, B.t_R, s0)
        # la scelta rimandata dopo il ripristino (A27 N.B.) e' per l'allerta una scelta fatta al rimando: le sue
        # transizioni dopo la scelta possono arrivare fino alla fine della finestra del rimando piu' tardi
        t_e = M.tempi(M_caso(caso))[3] if caso['A'] != 'NESSUNA' else float('inf')
        rit = B.t_R + L + M.RL + M.RS + L + TOL - t_c
        viaggio = []
        for a in alts_scelta:
            b = a.copia(a.nome)
            if rit > 0:
                for x in b.tr:
                    if x.lo > t_c - EPS and x.lo < t_e - EPS and not (x.lo == x.hi and x.v == c):
                        x.hi += rit
                if hasattr(b, '_ord'):
                    del b._ord
            viaggio.append(b)
        for dopo in ([None, t_c] if t_c > B.t_R - TOL else [None]):
            for b in _con_ripristino(viaggio, caso, F, B, '+scelta_in_viaggio', dopo, bers):
                out.extend(_rimando_dopo(b, B, L, alts_scelta[0], s0))
                out.append(b)
    else:
        out += _con_ripristino(alts_scelta, caso, F, B, '+scelta_dopo')
    if src == 'press' and B.t_R - TOL <= t_c <= B.t_R + L + TOL:
        # A27 N.B. «VA PERSA SOLO SE DURA MENO DI UN SECONDO»: App con il ripristino in viaggio, che arriva meno di 1 s
        # dopo la scelta: la scelta puo' andare persa (resta il ripristino)
        dopo = F.cambio_dopo_scelta(t_c, c)
        if dopo is not None and dopo[0] < t_c + 1.0:
            bers = set()
            for ab in alts_base:
                bers |= stato(ab, B.t_R, s0)
            base = []
            for a in alts_base:
                b = a.copia(a.nome)
                b.add(t_c, t_c, c, NON_DISTINTA + ': scelta App durata meno di 1 s, A27 N.B.)')
                base.append(b)
            for b in _con_ripristino(base, caso, F, B, '+scelta_breve_persa', t_c, bers):
                b.regola('R_A27_VIAGGIO')
                out.append(b)
    if src == 'press' and B.t_R + L - EPS < t_c <= B.t_R + L + M.RL + TOL:
        # (giro 12) QF10, lettura B: scelta dall'App subito dopo l'arrivo del ripristino (o del rimando), prima che Home
        # Assistant legga la sua velocita' (lettura ogni secondo dopo il comando, A27 N.B.), della velocita' che Home
        # Assistant aveva letto prima: non si distingue dal ripristino non ancora eseguito, che viene ripetuto (A23 «IL
        # COMANDO DI RIPRISTINO VIENE RIPETUTO FINCHE' LA VMC NON LO CONFERMA»): la scelta puo' andare persa
        lette = [x for t, x in F.raw if t <= B.t_R + EPS]
        if lette and c == lette[-1]:
            bers = set()
            for ab in alts_base:
                bers |= stato(ab, B.t_R, s0)
            for b in _con_ripristino(alts_base, caso, F, B, '+QF10_B', None, bers):
                v = b.finale
                b.add(t_c, t_c, c, NON_DISTINTA + ': scelta App prima della lettura del ripristino, A23)')
                b.add(t_c, B.t_R + GIRO + L + M.RL + TOL, v, 'ripristino ripetuto (A23)')
                b.finale = v
                if hasattr(b, '_ord'):
                    del b._ord
                b.amb.append(S.lettura('QF10', 'B'))
                out.append(b)
    if persa or indist:
        base = []
        for a in alts_base:
            b = a.copia(a.nome)
            if indist and not persa:
                b.add(t_c, t_c, c, 'scelta App (non distinta dalla ripartenza, A23)')
            base.append(b)
        B1 = B
        if indist and not persa and B.v_pon != 1:
            B1 = copy.copy(B)       # la Velocita' 1 scelta vale come la ripartenza a Velocita' 1 (A23)
            B1.v_pon = 1
            # (giro 18, g18-f) anche i fatti che dipendono da v_pon (giro 14, FattiBO.ripartenza_letta e memoria): A23
            # ultimo capoverso «VELOCITA' DI NUOVO LEGGIBILE A VELOCITA' 1 SENZA UN COMANDO MANDATO [...] UNA VELOCITA' 1
            # SCELTA DALL'APP O DAL TELECOMANDO DELLA VMC MENTRE LA VELOCITA' NON SI LEGGEVA NON SI DISTINGUE DALLA
            # RIPARTENZA»: se la prima lettura dopo il ritorno e' la Velocita' 1 scelta (non la conferma di un comando)
            # Home Assistant vede la ripartenza e rimanda l'ultima velocita' letta prima dell'interruzione. Prima la
            # copia teneva ripartenza_letta = False (calcolata con la v_pon vera, VMC ferma al taglio e quindi al
            # ritorno) e _con_ripristino prendeva il ramo «non vede la ripartenza» del giro 14: nessun rimando (60
            # F|C|CONG/PDR/NESSUNA|...|D10|V1|press|1|70.5 e 72.0, giusti col modello di a430692)
            B1.ripartenza_letta = B.v_leg == 1 and not B.comandata
            B1.memoria = B.rilevato or (B.v_letta != 1 and B1.ripartenza_letta)
        for b in _con_ripristino(base, caso, F, B1, '+scelta_persa' if persa else '+ripartenza'):
            b.regola('R_A27_VIAGGIO' if persa else 'R_A23_V1')
            if B1 is not B:
                b.tr = [x for x in b.tr if not (x.ref.startswith('ritorno della corrente') and x.v == 1)]
                b.add(B.t_ret, B.t_ret, B.v_pon, 'ritorno della corrente (fatto della VMC)')
                b.tr = [x for _, x in sorted(enumerate(b.tr), key=lambda p: (round(p[1].lo, 3), 0 if p[1].lo == p[1].hi else 1, p[0]))]
                if hasattr(b, '_ord'):
                    del b._ord
            out.append(b)
    if q5:
        _segna(out, 'QF5')
        out += q5
    return out


# (giro 12) Le alternative e il loro confronto con il grezzo non dipendono dalle lettere di modello_scelte.SCELTE (solo
# le etichette): per lo stesso oggetto grezzo (conti per domanda: il caso rivalutato con ogni lettera, esegui.py e
# conta_domande.py) si calcolano una volta sola. Un solo caso in memoria; chiave = l'oggetto grezzo stesso.
_GIA = {}


def _calcolo(caso, grezzo):
    c = _GIA.get('c')
    if c is not None and c[0] is grezzo and c[1] == caso.get('id'):
        return c[2]
    F = M.Fatti(grezzo, caso['s0'])
    B = FattiBO(caso, grezzo, F)
    alts = prevedi(caso, F, B)
    out = dict(F=F, B=B, alts=alts, conf={}, rilassate={})
    _GIA['c'] = (grezzo, caso.get('id'), out)
    return out


def valuta(caso, grezzo):
    if grezzo.get('error'):
        return dict(esito='sbagliato', motivi=['ERR: errore dello scenario: ' + str(grezzo['error'])[-300:]],
                    istanti_diversi=-1)
    calc = _calcolo(caso, grezzo)
    F, B, alts = calc['F'], calc['B'], calc['alts']
    motivi = []
    if F.v0 != caso['s0']:
        motivi.append(f'PREP: VMC a {F.v0} all\'inizio invece di {caso["s0"]}')
    prove = []

    def prova(alt):
        x = calc['conf'].get(id(alt))
        if x is None or x[0] is not alt:
            diff = M.confronta(alt, F, caso['end'])
            fin_ok = F.finale == alt.finale
            x = (alt, diff, fin_ok)
            calc['conf'][id(alt)] = x
        _, diff, fin_ok = x
        punti = len(diff) + (0 if fin_ok else 1000) + (500 if alt.flag else 0)
        rim, resp = S.giudica(alt.amb)
        prove.append((punti, len(rim) + 10 * len(resp), alt, diff, fin_ok))
        return punti == 0
    ok = [a for a in alts if prova(a)]
    if not any(S.accettata(a.amb)[0] for a in ok):
        for a in alts:
            if id(a) not in calc['rilassate'] or calc['rilassate'][id(a)][0] is not a:
                calc['rilassate'][id(a)] = (a, M.rilassa(a))
            r = calc['rilassate'][id(a)][1]
            if r is not None and prova(r):
                ok.append(r)
    info = (f'BO {B.t_bo:.1f}-{B.t_ret:.1f} rilevato={B.rilevato} t_R={B.t_R:.2f} letta={B.v_letta} '
            f'ritorno={B.v_pon}')
    if ok and not motivi:
        # etichette -> scelte (modello_scelte.giudica): giusto / da_decidere / sbagliato col motivo della scelta
        gi = sorted(((S.giudica(a.amb), a) for a in ok), key=lambda x: (len(x[0][1]), len(x[0][0])))
        (rim, resp), alt = gi[0]
        if not rim and not resp:
            return dict(esito='giusto', motivi=[], istanti_diversi=0)
        if not resp:
            return dict(esito='da_decidere', motivi=[f'{q}: alternativa {alt.nome}' for q in rim] + [info],
                        istanti_diversi=0)
        return dict(esito='sbagliato', motivi=[S.motivo(d, x, alt.nome) for d, x in resp] + [info], istanti_diversi=0)
    if not prove:
        return dict(esito='sbagliato', motivi=motivi + ['MOD: nessuna alternativa', info], istanti_diversi=-1)
    prove.sort(key=lambda x: (x[0], x[1]))
    punti, _, alt, diff, fin_ok = prove[0]
    if not fin_ok:
        motivi.append(f'FIN: velocita\' finale {F.finale}, attesa {alt.finale} ({alt.nome})')
    if diff:
        motivi.append(f'IST: {len(diff)} istanti diversi da {alt.nome}, primo a {diff[0][0]:.1f} s (VMC a {diff[0][1]}, '
                      f'ammesse {sorted(M.permessi(alt, F.v0, diff[0][0], getattr(alt, "_arr", None)))})')
    motivi += alt.flag
    motivi.append(info)
    motivi.append('modello: ' + '; '.join(f'{x.lo:.2f}-{x.hi:.2f}->{x.v}' for x in sorted(alt.tr, key=lambda x: x.lo)))
    return dict(esito='sbagliato', motivi=motivi, istanti_diversi=len(diff))
