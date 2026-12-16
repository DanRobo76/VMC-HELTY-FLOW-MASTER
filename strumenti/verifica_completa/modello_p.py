"""Modello del Foglio Logiche per la Classe P (punto 10, decisione 10 di Vuby, 16-12-2026).

Scritto SOLO dal Foglio Logiche del 16-12-2026 (celle E6-E13, F6-F13, A27, A27 N.B., A28) e dalle decisioni 1, 2, 7,
10, 11, 12 (REGOLE.md) e da decisioni.md (conferma C1, proposte dei punti 2-3 e 10); nessuna riga del codice
dell'automazione. Le parti comuni (fatti dal grezzo, transizioni con finestre, confronto a passi di 0,1 s, tolleranze)
sono quelle della Classe A (modello.py).

Dominio (dominio_p.py): Inquinanti CO₂ e Lim. Δ PdR insieme, nei due ordini (IP: Inquinanti prima; PI: PdR prima), s0
in 0..6, VMC 0,5/3,7/4,5 s, nessuna scelta oppure la Velocita' 0 dalla finestra Telecomando (card_u) o dall'App (press)
intorno ai comandi dell'automazione con gli Inquinanti in corso.

Regole (cella accanto):
- P_BASE_IP (E7-E13, F6 «SE SUPERATO: MANTIENE LA VELOCITA' IN USO - TIMING 12 SECONDI», F6 «A FINE ALLERTA RIPRISTINO
  DELLA VELOCITA' - TIMING 16 SECONDI (12 SECONDI CON INQUINANTI)», A28): Inquinanti da 0 -> Velocita' 1 dopo 8 s,
  altrimenti la velocita' in uso; il PdR con gli Inquinanti tiene la velocita' in uso (nessun cambio all'avvio e alla
  fine); a fine Inquinanti Velocita' 0 se partiti da 0, altrimenti la velocita' in uso.
- P_BASE_PI (F7-F13, A28 N.B. «SE UN'ALLERTA Lim. Δ PdR E' INIZIATA CON LA VMC A VELOCITA' 0, ALL'ARRIVO DEGLI
  INQUINANTI LA SUA MEMORIA DI VELOCITA' 0 SI AZZERA E LA VMC PARTE A VELOCITA' 1 - TIMING 8 SECONDI», F6 «SE
  SUPERATO: MANTIENE LA VELOCITA' IN USO»): PdR -> Velocita' 0 dopo 16 s; all'arrivo degli Inquinanti (8 s) la VMC
  riparte a Velocita' 1 se il PdR era partito da 0, altrimenti alla velocita' in uso prima del PdR (la sua memoria);
  fine del PdR con gli Inquinanti: la velocita' resta; fine Inquinanti: Velocita' 0 se s0 = 0, altrimenti s0.
- P_ZERO_INQ (E6 «LA NUOVA VELOCITA' VIENE MEMORIZZATA - TIMING 8 SECONDI E MANTENUTA ANCHE A FINE ALLERTA», A27
  «GLI INQUINANTI ANCORA PRESENTI, CHE RIAVVIANO A VELOCITA' 1 (TIMING 8 SECONDI) LA VMC FERMATA A VELOCITA' 0»,
  decisione 1 «A FINE INQUINANTI TORNA LA VELOCITA' 0 SCELTA», A28): Velocita' 0 scelta con gli Inquinanti in corso
  e la VMC in moto (fuori dal Lim. Δ PdR): la VMC si ferma, riparte a Velocita' 1 dopo 8 s (finestra fino a 12 s, il
  TIMING del PdR con gli Inquinanti, + lettura + giro di conferma, R_P23_ciclo), a fine Inquinanti Velocita' 0.
- P_VIAGGIO (A27 N.B. «UNA VELOCITA' SCELTA MENTRE UN COMANDO DELL'AUTOMAZIONE E' ANCORA IN VIAGGIO VERSO LA VMC NON
  VIENE CANCELLATA: QUANDO IL COMANDO E' ARRIVATO LA SCELTA VIENE RIMANDATA»): dopo l'arrivo dei comandi in viaggio
  la VMC torna a 0 (rimando) prima della ripartenza.
- P_STESSO_DECIMO (decisione 10, A27 N.B., decisioni 2 e 7, conferma C1): la Velocita' 0 scelta nello stesso decimo di
  un comando dell'automazione vale come scelta SUBITO DOPO il comando; la griglia cade sul bordo fra due decimi: a
  K - 0,1 s valgono la lettura «prima» e la lettura «subito dopo», a K solo «subito dopo».
- P_PERSA (A27 N.B. «VA PERSA SOLO SE DURA MENO DI UN SECONDO O SE SI SCEGLIE LA VELOCITA' CHE LA VMC HA ANCORA O LA
  STESSA VELOCITA' DI UN COMANDO DELL'AUTOMAZIONE ANCORA IN VIAGGIO», conferma C3): la scelta dall'App puo' andare
  persa solo cosi' (stessa lettura di modello._press); altrimenti vale come una scelta.
- P_PDR_FERMA (F6 «SE DURANTE L'ALLERTA SI SCEGLIE VELOCITA' 0 NON CAMBIA NULLA (VMC GIA' FERMA) E A FINE ALLERTA
  TORNA LA VELOCITA' DI PRIMA»): Velocita' 0 con il PdR in corso e la VMC ferma (PI prima dell'arrivo degli
  Inquinanti): non cambia nulla.

Punti da decidere (esito «da_decidere», rapporto g3-p10):
- QP2: Velocita' 0 scelta nell'ATTESA DELLA FINE del Lim. Δ PdR con gli Inquinanti in corso e la VMC in moto.
  A) vale come scelta per gli Inquinanti (P_ZERO_INQ: F6 «(VMC GIA' FERMA)» non vale, con gli Inquinanti il PdR
  «MANTIENE LA VELOCITA' IN USO», quindi lo 0 non e' la sua velocita'): a fine Inquinanti Velocita' 0;
  B) e' la velocita' dell'allerta Lim. Δ PdR scelta nell'attesa della fine: non cambia nulla (A27 N.B. «SALVO LA
  VELOCITA' DELL'ALLERTA SCELTA NELL'ATTESA DELLA FINE DI ... Lim. Δ PdR», decisione 11): a fine PdR torna la
  velocita' di prima e resta anche a fine Inquinanti (velocita' finale s0).
- QP3: Velocita' 0 scelta DURANTE il Lim. Δ PdR con gli Inquinanti in corso (dopo il suo comando d'avvio, o dopo
  l'arrivo degli Inquinanti nel PdR) e la VMC in moto o con il comando in viaggio.
  A) come QP2 A (a fine Inquinanti Velocita' 0); B) F6 «SE DURANTE L'ALLERTA SI SCEGLIE VELOCITA' 0 NON CAMBIA NULLA
  ... E A FINE ALLERTA TORNA LA VELOCITA' DI PRIMA» anche con la VMC in moto: velocita' finale s0.
- QP5 (lettura B1 di QP2 e QP3): come B, ma la VMC fermata dallo 0 viene riavviata a Velocita' 1 dagli Inquinanti
  ancora presenti (A27 «GLI INQUINANTI ANCORA PRESENTI, CHE RIAVVIANO A VELOCITA' 1 (TIMING 8 SECONDI) LA VMC FERMATA A
  VELOCITA' 0»); alla fine del PdR torna la velocita' di prima, che resta a fine Inquinanti (velocita' finale s0).
- QP4: stesso decimo con la VMC piu' lenta della ripetizione: gli 8 s della decisione 2 contati dalla conferma del
  comando invece che dal comando.
Con la lettura A le regole P_VIAGGIO e il riavvio valgono anche qui; per le tre letture il modello controlla la
velocita' prima della scelta e la velocita' finale.

Scelte (giro 5, 16-12-2026, modello_scelte.SCELTE): QP = A (proposta consigliata, Vuby non ha ancora risposto: la
lettura principale qui sopra, F6 «CON GLI INQUINANTI IN CORSO LA VELOCITA' 0 SCELTA DURANTE L'ALLERTA O NELL'ATTESA
DELLA FINE VALE PER GLI INQUINANTI ...»): le letture B (QP2, QP3) e B1 (QP5) non sono piu' accettate, un caso che segue
solo loro e' «sbagliato» con il motivo che nomina la scelta; QP4 = B (deciso, punto 2): gli 8 s contati dalla
conferma del comando arrivato valgono come la lettura principale.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import modello as M  # noqa: E402
import modello_scelte as S  # noqa: E402  (scelte di QP e QP4: SCELTE['QP'], SCELTE['QP4'])

REGOLE = {
    'P_BASE_IP': 'E7-E13, F6, A28', 'P_BASE_PI': 'F7-F13, A28 N.B., F6', 'P_ZERO_INQ': 'E6, A27, A28, decisione 1',
    'P_VIAGGIO': 'A27 N.B.', 'P_STESSO_DECIMO': 'decisione 10, A27 N.B., decisioni 2 e 7, conferma C1',
    'P_PERSA': 'A27 N.B., conferma C3', 'P_PDR_FERMA': 'F6', 'P_PDR_INQ': 'F6 «SE SUPERATO: MANTIENE LA VELOCITA\' IN USO»',
    'QP4': 'stesso decimo con la VMC piu\' lenta della ripetizione: 8 s della decisione 2 dal comando o dalla sua conferma',
    'QP2': 'attesa della fine del PdR con Inquinanti: F6/E6/decisione 1 contro A27 N.B. «SALVO»/decisione 11',
    'QP3': 'durante il PdR con Inquinanti: E6/decisione 1 contro F6 «NON CAMBIA NULLA ... TORNA LA VELOCITA\' DI PRIMA»',
    'QP5': 'QP2/QP3, lettura B1: F6 «NON CAMBIA NULLA ... TORNA LA VELOCITA\' DI PRIMA» con il riavvio degli Inquinanti (A27)',
}

T_RIAVVIO_LO = 8.0      # A27: riavvio a Velocita' 1 dopo 8 s
T_RIAVVIO_HI = 12.0     # F6: con gli Inquinanti il PdR tiene la velocita' in uso con TIMING 12 s (finestra larga)
SCARTO_RIAVVIO = 0.3    # R_P10_riavvio: «contato dal tasto o dal comando d'avvio (qualche decimo prima va bene)»


def _ev(c):
    return c['ev'], c['K']


def base_alt(c):
    """Alternativa senza scelta (P_BASE_IP / P_BASE_PI)."""
    s0, L, o = c['s0'], c['L'], c['ordine']
    e, K = _ev(c)
    a = M.Alt('base')
    if o == 'IP':
        a.regola('P_BASE_IP')
        if s0 == 0:
            M._ha(a, K['IA'] + L, K['IA'] + M.TOL + L, 1, 'avvio Inquinanti (E7)')
            M._ha(a, K['IF'] + L, K['IF'] + M.TOL + L, 0, 'fine Inquinanti (A28)', ciclo=True)
        a.finale = s0
        return a
    a.regola('P_BASE_PI')
    if s0 != 0:
        M._ha(a, K['PA'] + L, K['PA'] + M.TOL + L, 0, 'avvio Lim. Δ PdR (F7)')
    M._ha(a, K['IA'] + L, K['IA'] + M.TOL + L, 1 if s0 == 0 else s0, 'arrivo Inquinanti nel PdR (A28 N.B., F6)')
    if s0 == 0:
        M._ha(a, K['IF'] + L, K['IF'] + M.TOL + L, 0, 'fine Inquinanti (A28)', ciclo=True)
    a.finale = s0
    return a


def velocita_base(c, t):
    """Velocita' che la VMC ha a t senza scelte (transizioni della base eseguite entro t)."""
    a = base_alt(c)
    v = c['s0']
    for x in sorted(a.tr, key=lambda x: x.lo):
        if x.lo <= t + 1e-9:
            v = x.v
    return v


def fase(c, te, dopo_k=False):
    """Fase dell'allerta per una scelta efficace all'istante te (dopo_k: subito dopo il comando della finestra).
    'solo_inq' (Inquinanti in corso, PdR non in corso o non ancora partito), 'pdr_inq' (PdR in corso con gli
    Inquinanti), 'attesa_fine_pdr' (PdR rientrato, attesa della fine), 'pdr_ferma' (PdR in corso, VMC ferma, Inquinanti
    non ancora arrivati)."""
    e, K = _ev(c)
    eps = 1e-9
    # dopo_k: la scelta e' all'istante K del comando e vale come fatta subito dopo (le fasi cambiano proprio a K)
    if c['ordine'] == 'IP':
        if te < K['PA'] - eps:
            return 'solo_inq'          # attesa d'avvio del PdR (F6: la scelta non fa ripartire l'attesa e torna a fine allerta)
        if te < e['pdr_off'] - eps:
            return 'pdr_inq'
        if te < K['PF'] - eps:
            return 'attesa_fine_pdr'
        return 'solo_inq'
    if te < K['IA'] - eps:
        return 'pdr_ferma'
    if te < e['pdr_off'] - eps:
        return 'pdr_inq'
    if te < K['PF'] - eps:
        return 'attesa_fine_pdr'
    return 'solo_inq'


def letture(c, d):
    """Letture dell'istante della scelta (P_STESSO_DECIMO): lista di (istante efficace, nome)."""
    K = c['K'][c['k']]
    if abs(d) <= 1e-9:
        return [(K, 'subito_dopo')]
    if abs(d + M.DEC) <= 1e-9:
        return [(c['t_c'], 'prima'), (K, 'subito_dopo')]
    return [(c['t_c'], 'istante')]


def _persa_ok(c, F):
    """P_PERSA: la scelta dall'App puo' andare persa (stessa lettura di modello._press). Restituisce (ok, letta, info)."""
    t_c, L = c['t_c'], c['L']
    pc = F.cambio_dopo_scelta(t_c, 0)
    t_fine = pc[0] if pc else c['end']
    dur = t_fine - t_c
    t_vis = F.lettura(t_c, 0, fino=t_fine)
    vista_ha = F.v0
    for t, x in F.raw:
        if t < t_c - 1e-9:
            vista_ha = x
    in_viaggio = F.comando_in_viaggio(t_c, L)
    certe = [x for x in F.letture_veloci() if t_c + 0.1 < x < t_fine - 0.1]
    for x in c['K'].values():
        if t_c + 0.05 < x < t_fine - 0.05:
            certe.append(x)
    in_viaggio_let = F.comando_in_viaggio(t_vis, L) if t_vis is not None else set()
    ok = dur < M.RL or 0 in in_viaggio or 0 in in_viaggio_let or vista_ha == 0 or (dur < M.RS and not certe)
    return ok, t_vis is not None, dict(dur=round(dur, 2), letta=t_vis, vista_ha=vista_ha)


def _primo(F, da, v, fino=None):
    """Primo istante >= da in cui la VMC e' a v (anche gia' a v in da), o None."""
    if F.vel_a(da) == v:
        return da
    for tt, x, _ in F.vel:
        if tt >= da - M.EPS and (fino is None or tt <= fino + M.EPS) and x == v:
            return tt
    return None


def _zero_effettivo(c, F, te, escludi_pf=False):
    """P_VIAGGIO: istante t0 in cui la Velocita' 0 e' sulla VMC dopo l'arrivo dei comandi dell'automazione partiti fino
    allo stesso decimo della scelta (rimando, A27 N.B.), con il limite della finestra; (t0 o None, k_hi, motivi)."""
    L, t_c, src = c['L'], c['t_c'], c['src']
    x_c = t_c if src == 'press' else (F.esecuzione_tasto(t_c, 0) or t_c + L)
    K = c['K'][c['k']]
    stesso = K - M.DEC - M.EPS <= t_c <= K + L + M.EPS     # stesso decimo del comando o comando ancora in viaggio
    lim = max(t_c, te, K if stesso else t_c) + 0.06
    if escludi_pf:
        # lettura B nell'attesa della fine del PdR: il comando di fine del PdR e' il ripristino atteso, non sovrascrive
        lim = min(lim, c['K']['PF'] - M.EPS)
    arrivi = [tt + L for tt, v, s in F.cmd if s == 'ha' and tt <= lim and tt + L > x_c - M.EPS and v != 0]
    t_ok = max([x_c] + arrivi)
    if src == 'press':
        k = F.lettura(t_c, 0)
        k_hi = k if k is not None else x_c + M.RS
    else:
        k_hi = t_c                      # voce 17: il tasto della finestra Telecomando Home Assistant lo vede subito
    k_hi = max([k_hi] + arrivi)
    hi = k_hi + M.RL
    if stesso:
        # decisione 10 «SI ESTENDE LA REGOLA DELLO STESSO DECIMO» (decisione 2, A27 N.B.): tempi approvati con la
        # decisione 2 (esempio del punto 2: comando a 11,95 s, rimando dello 0 a 19,95 s): il rimando puo' partire fino a
        # 8 s dopo il comando (come modello._rimando_d2), piu' il giro di conferma (R_P23_ciclo)
        hi = max(hi, K + 8.0)
    hi0 = hi + M.TOL + L + M.RIT_CICLO
    # QP4 (stesso decimo, VMC piu' lenta della ripetizione): gli 8 s della decisione 2 contati dalla conferma del comando
    # (lettura della sua velocita' dopo l'arrivo) invece che dal comando
    hi4 = None
    if stesso:
        vk = [v for tt, v, s in F.cmd if s == 'ha' and abs(tt - K) <= 0.06 and v != 0]
        conf = F.lettura(K + L, vk[0]) if vk else None
        if conf is not None:
            hi4 = conf + 8.0 + M.TOL + L + M.RIT_CICLO
    t0, eti = None, None
    if F.vel_a(t_ok) == 0:              # stato dopo tutti i cambi all'istante t_ok (ordine del registro)
        t0 = t_ok
    else:
        for tt, x, _ in F.vel:
            if tt > t_ok + M.EPS and x == 0:
                if tt <= hi0 + M.EPS:
                    t0 = tt
                elif hi4 is not None and tt <= hi4 + M.EPS:
                    t0, eti = tt, 'QP4'
                break
    if t0 is None:
        return None, k_hi, [f'P_VIAGGIO: Velocita\' 0 scelta a {t_c:.1f} s non e\' tornata sulla VMC dopo l\'arrivo dei '
                            f'comandi in viaggio ({t_ok:.2f} s) entro {hi0:.2f} s'], None
    return t0, k_hi, [], eti


def _prossimo_non_zero(F, t0):
    for tt, x, _ in F.vel:          # primo cambio a una velocita' diversa da 0 (i comandi 0 ripetuti non contano)
        if tt > t0 + 1e-9 and x != 0:
            return (tt, x)
    return None


def _controlla_zero(c, F, te):
    """Lettura A (P_ZERO_INQ, P_VIAGGIO): la Velocita' 0 non viene cancellata e gli Inquinanti riavviano la VMC a
    Velocita' 1 nella finestra del riavvio (A27). Restituisce i motivi."""
    L, t_c = c['L'], c['t_c']
    t0, k_hi, motivi, eti = _zero_effettivo(c, F, te)
    if t0 is None:
        return motivi, eti
    t_if = c['K']['IF']
    K = c['K'][c['k']]
    rif = min(t_c, te)
    if K <= t_c <= K + L + M.RL:
        # R_P10_riavvio: scelta con il comando della finestra in viaggio o non ancora confermato: il riavvio puo' essere
        # contato anche dal comando (qualche decimo prima va bene)
        rif = min(rif, K)
    lo_r = rif + T_RIAVVIO_LO + L - SCARTO_RIAVVIO
    hi_r = max(t0, k_hi) + T_RIAVVIO_HI + M.RL + M.TOL + L + M.RIT_CICLO
    nx = _prossimo_non_zero(F, t0)
    if hi_r < t_if + L:
        if nx is None or nx[1] != 1 or not (lo_r - M.EPS <= nx[0] <= hi_r + M.EPS):
            motivi.append(f'P_ZERO_INQ: dopo lo 0 a {t0:.2f} s riavvio a Velocita\' 1 atteso in [{lo_r:.2f}, '
                          f'{hi_r:.2f}] s, VMC: {nx}')
    if not motivi and nx is not None and nx[0] < t_if + L:
        # P_PDR_INQ (F6 «SE SUPERATO: MANTIENE LA VELOCITA' IN USO»): dopo il riavvio la VMC resta in moto fino alla fine
        # degli Inquinanti; il Lim. Δ PdR non la riporta a 0 (la regola «RIPORTATA A VELOCITA' 0 ... QUANDO LA NUOVA
        # VELOCITA' E' MEMORIZZATA, 16 SECONDI» e' del PdR senza Inquinanti). Unica eccezione ammessa: alla fine del PdR
        # (scelta fatta prima) il ripristino della velocita' scelta (F6 «RIPRISTINATA A FINE ALLERTA»), poi di nuovo il
        # riavvio degli Inquinanti
        K_pf = c['K']['PF']
        lo_pf, hi_pf = K_pf + L, K_pf + M.MAX_ATT + M.TOL + L + M.RIT_CICLO
        for tt, x, _ in F.vel:
            if nx[0] + 1e-9 < tt < t_if + L - 1e-9 and x == 0 and F.vel_a(tt - 1e-6) != 0:
                if t_c < K_pf - M.EPS and lo_pf - M.EPS <= tt <= hi_pf + M.EPS:
                    continue
                motivi.append(f'P_PDR_INQ: dopo il riavvio a {nx[0]:.2f} s la VMC torna a 0 a {tt:.2f} s con gli '
                              f'Inquinanti in corso (F6 «MANTIENE LA VELOCITA\' IN USO»)')
                break
    return motivi, eti


def _controlla_b(c, F, te):
    """Lettura B (QP2/QP3): lo 0 non cambia nulla per il Lim. Δ PdR: la VMC resta ferma (nessun riavvio degli
    Inquinanti) fino alla fine del PdR, che riporta la velocita' di prima del PdR (F6, attesa della fine con il comando
    ancora da eseguire: max 12 s, A27 N.B.)."""
    L = c['L']
    t0, k_hi, motivi, eti = _zero_effettivo(c, F, te, escludi_pf=te < c['K']['PF'] - M.EPS)
    if t0 is None:
        return motivi, eti
    K_pf = c['K']['PF']
    v_prima = velocita_base(c, c['ev']['pdr_on'] - 0.01)
    nx = _prossimo_non_zero(F, t0)
    lo, hi = K_pf + L, K_pf + M.MAX_ATT + M.TOL + L + M.RIT_CICLO
    if nx is None or nx[1] != v_prima or not (lo - M.EPS <= nx[0] <= hi + M.EPS):
        motivi.append(f'QP_B: dopo lo 0 a {t0:.2f} s fine del PdR con la velocita\' di prima {v_prima} attesa in '
                      f'[{lo:.2f}, {hi:.2f}] s, VMC: {nx}')
    return motivi, eti


def _controlla_b1(c, F, te):
    """Lettura B1 (QP5): come la lettura B (F6 «SE DURANTE L'ALLERTA SI SCEGLIE VELOCITA' 0 NON CAMBIA NULLA ... E A
    FINE ALLERTA TORNA LA VELOCITA' DI PRIMA», decisione 11), ma con la VMC in moto lo 0 la ferma e gli Inquinanti ancora
    presenti la riavviano a Velocita' 1 (A27 «GLI INQUINANTI ANCORA PRESENTI, CHE RIAVVIANO A VELOCITA' 1 (TIMING 8
    SECONDI) LA VMC FERMATA A VELOCITA' 0»); alla fine del PdR torna la velocita' di prima (F6, attesa con il comando
    ancora da eseguire: max 12 s, A27 N.B.), che resta anche a fine Inquinanti (velocita' finale s0, controllata da FIN).
    Dopo lo 0: primo cambio = riavvio a 1 (finestra del riavvio) o la velocita' di prima alla fine del PdR; poi nessun
    altro cambio fino alla fine degli Inquinanti, salvo la velocita' di prima alla fine del PdR."""
    L, t_c = c['L'], c['t_c']
    K_pf, t_if = c['K']['PF'], c['K']['IF']
    t0, k_hi, motivi, eti = _zero_effettivo(c, F, te, escludi_pf=te < K_pf - M.EPS)
    if t0 is None:
        return motivi, eti
    K = c['K'][c['k']]
    rif = min(t_c, te)
    if K <= t_c <= K + L + M.RL:
        rif = min(rif, K)
    lo_r = rif + T_RIAVVIO_LO + L - SCARTO_RIAVVIO
    hi_r = max(t0, k_hi) + T_RIAVVIO_HI + M.RL + M.TOL + L + M.RIT_CICLO
    v_prima = velocita_base(c, c['ev']['pdr_on'] - 0.01)
    lo_pf, hi_pf = K_pf + L, K_pf + M.MAX_ATT + M.TOL + L + M.RIT_CICLO
    nx = _prossimo_non_zero(F, t0)
    ok_r = nx is not None and nx[1] == 1 and lo_r - M.EPS <= nx[0] <= hi_r + M.EPS
    ok_pf = nx is not None and nx[1] == v_prima and lo_pf - M.EPS <= nx[0] <= hi_pf + M.EPS
    if not (ok_r or ok_pf):
        motivi.append(f'QP_B1: dopo lo 0 a {t0:.2f} s riavvio a Velocita\' 1 in [{lo_r:.2f}, {hi_r:.2f}] s o velocita\' '
                      f'di prima {v_prima} in [{lo_pf:.2f}, {hi_pf:.2f}] s attesi, VMC: {nx}')
        return motivi, eti
    for tt, x, _ in F.vel:
        if nx[0] + 1e-9 < tt < t_if + L - 1e-9 and x != F.vel_a(tt - 1e-6):
            if x == v_prima and lo_pf - M.EPS <= tt <= hi_pf + M.EPS:
                continue
            motivi.append(f'QP_B1: dopo il riavvio a {nx[0]:.2f} s la VMC va a {x} a {tt:.2f} s (attesa solo la '
                          f'velocita\' di prima {v_prima} alla fine del PdR)')
            break
    return motivi, eti


def _controlla_base(c, F, salta=None):
    """La VMC segue la base (P_PDR_FERMA, velocita' che la VMC ha ancora; scelta persa: fuori dall'intervallo salta in
    cui la VMC e' a 0 per la scelta)."""
    diff = M.confronta(base_alt(c), F, c['end'])
    if salta is not None:
        diff = [d for d in diff if not (salta[0] - 0.05 <= d[0] <= salta[1] + 0.05)]
    if diff:
        return [f'BASE: {len(diff)} istanti diversi dalla base (scelta senza effetto), primo a {diff[0][0]:.1f} s '
                f'(VMC a {diff[0][1]})'], None
    return [], None


def _prima_della_scelta(c, F):
    """Istanti prima della scelta in cui la VMC non segue la base (P_BASE_*)."""
    a = base_alt(c)
    lim = c['t_c'] - 0.05
    return [d for d in M.confronta(a, F, max(0.0, lim)) if d[0] < lim]


def prevedi_finali(c, F):
    """Velocita' finali ammesse con le loro etichette: lista di (finale, etichetta o None, nome, controlla_zero, te, pq)
    (pq: domande di cui la lettura e' la vecchia principale nella situazione della domanda, modello_scelte.giudica)."""
    s0 = c['s0']
    b = base_alt(c)
    d = round(c['t_c'] - c['K'][c['k']], 1)
    out = []
    for te, nome in letture(c, d):
        dopo_k = nome == 'subito_dopo'
        ph = fase(c, te, dopo_k)
        u_now = velocita_base(c, c['t_c'])
        if c['src'] == 'press' and F.prima_della_scelta(c['t_c'], 0) == 0:
            # A27 N.B. «SE SI SCEGLIE LA VELOCITA' CHE LA VMC HA ANCORA»: nessun effetto
            out.append((b.finale, None, f'{nome}:velocita_che_ha_ancora', 'BASE', te, ()))
            continue
        if ph == 'pdr_ferma' and u_now == 0:
            out.append((b.finale, None, f'{nome}:pdr_ferma', 'BASE', te, ()))     # P_PDR_FERMA (F6)
            continue
        if ph == 'solo_inq':
            out.append((0, None, f'{nome}:solo_inq', True, te, ()))                 # P_ZERO_INQ
        elif ph in ('attesa_fine_pdr', 'pdr_inq', 'pdr_ferma'):
            q = 'QP2' if ph == 'attesa_fine_pdr' else 'QP3'
            n = 'attesa_fine_pdr' if ph == 'attesa_fine_pdr' else 'pdr_inq'
            if not (c['ordine'] == 'PI' and s0 == 0):
                # PI con s0 = 0: A28 N.B. «LA SUA MEMORIA DI VELOCITA' 0 SI AZZERA»: il PdR non ha piu' una velocita' sua
                out.append((0, None, f'{nome}:{n}+A', True, te, ('QP',)))
                out.append((s0, q, f'{nome}:{n}+B', 'B', te, ()))
                out.append((s0, 'QP5', f'{nome}:{n}+B1', 'B1', te, ()))
            else:
                out.append((0, None, f'{nome}:{n}+A', True, te, ()))
    return out


def valuta(c, grezzo):
    if grezzo.get('error'):
        return dict(esito='sbagliato', motivi=['ERR: errore dello scenario: ' + str(grezzo['error'])[-300:]],
                    istanti_diversi=-1)
    F = M.Fatti(grezzo, c['s0'])
    motivi = []
    if F.v0 != c['s0']:
        motivi.append(f'PREP: VMC a {F.v0} all\'inizio invece di {c["s0"]}')
    b = base_alt(c)
    if c.get('src') is None:
        diff = M.confronta(b, F, c['end'])
        if not diff and F.finale == b.finale and not motivi:
            return dict(esito='giusto', motivi=[], istanti_diversi=0)
        if F.finale != b.finale:
            motivi.append(f'FIN: velocita\' finale {F.finale}, attesa {b.finale} (base)')
        if diff:
            motivi.append(f'IST: {len(diff)} istanti diversi dalla base, primo a {diff[0][0]:.1f} s (VMC a {diff[0][1]})')
        return dict(esito='sbagliato', motivi=motivi, istanti_diversi=len(diff))
    pre = _prima_della_scelta(c, F)
    if pre:
        motivi.append(f'PRE: {len(pre)} istanti prima della scelta diversi dalla base, primo a {pre[0][0]:.1f} s '
                      f'(VMC a {pre[0][1]})')
    alts = prevedi_finali(c, F)
    persa = None
    if c['src'] == 'press':
        ok, letta, info = _persa_ok(c, F)
        if ok:
            alts.append((b.finale, None, 'persa (A27 N.B.)', 'PERSA', c['t_c'], ()))
        elif not letta:
            persa = f'LET: Velocita\' 0 dall\'App a {c["t_c"]:.1f} s mai letta ({info})'
    prove = []
    for fin, eti, nome, zero, te, pq in alts:
        m, e4 = [], None
        if F.finale != fin:
            m.append(f'FIN: velocita\' finale {F.finale}, attesa {fin} ({nome})')
        elif zero == 'B':
            m, e4 = _controlla_b(c, F, te)
        elif zero == 'B1':
            m, e4 = _controlla_b1(c, F, te)
        elif zero == 'BASE':
            m, e4 = _controlla_base(c, F)
        elif zero == 'PERSA':
            pc = F.cambio_dopo_scelta(c['t_c'], 0)
            m, e4 = _controlla_base(c, F, (c['t_c'], pc[0] if pc else c['end']))
        elif zero:
            m, e4 = _controlla_zero(c, F, te)
        if e4 is not None:
            nome += '+' + e4
        # etichette della lettura -> scelte (modello_scelte.SCELTE['QP'] e ['QP4']): rimaste (da decidere), respinte
        rim, resp = S.giudica([x for x in (eti, e4) if x is not None], pq)
        prove.append((len(m), len(rim) + 10 * len(resp), nome, rim, resp, m))
    buone = [p for p in prove if p[0] == 0]
    if buone and not motivi and persa is None:
        if any(not p[3] and not p[4] for p in buone):
            return dict(esito='giusto', motivi=[], istanti_diversi=0)
        acc = [p for p in buone if not p[4]]
        if acc:
            etis = sorted({e for p in acc for e in p[3]})
            return dict(esito='da_decidere', motivi=[f'{e}: ({", ".join(p[2] for p in acc if e in p[3])})'
                                                      for e in etis], istanti_diversi=0)
        # il codice segue solo letture non scelte (modello_scelte.SCELTE)
        resp = sorted({r for p in buone for r in p[4]})
        return dict(esito='sbagliato', motivi=[S.motivo(d, x, ', '.join(p[2] for p in buone if (d, x) in p[4]))
                                               for d, x in resp], istanti_diversi=0)
    prove.sort(key=lambda p: (p[0], p[1]))
    if persa is not None:
        motivi.append(persa)
    motivi += prove[0][5] if prove else []
    motivi.append('letture: ' + '; '.join(f'{p[2]}->{"ok" if p[0] == 0 else "no"}' for p in prove))
    return dict(esito='sbagliato', motivi=motivi, istanti_diversi=len(pre))
