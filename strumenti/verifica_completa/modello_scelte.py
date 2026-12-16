"""Scelte sui punti da decidere della Classe B e della Classe P (giro 5, agente g5-mod, 16-12-2026): UN posto.

Ogni domanda del controllo completo (DOMANDE di modello_b.py e di modello_p.py; esempi, celle e opzioni in
domande-per-vuby-2.md e proposte-2.md) ha qui la sua scelta: la lettera dell'opzione, lo stato («proposta consigliata,
Vuby non ha ancora risposto» oppure «deciso: punto N del 16-12») e la frase del Foglio che la scrive. Cambiare una
scelta = cambiare la lettera in SCELTE (una riga): i modelli non hanno altre copie della scelta.

Come i modelli usano le scelte (giudica):
- 'principale' e' la lettera della lettura che il modello da' senza etichetta (la «vecchia principale»);
- 'etichette' dice quale lettera rappresenta ogni etichetta delle alternative (es. QP2 e QP3 = B, QP5 = B1);
- un'alternativa con un'etichetta della lettera scelta vale come principale (esito giusto, nessuna etichetta);
- un'alternativa con un'etichetta di una lettera NON scelta non e' piu' accettata: se il codice segue solo lei
  l'esito e' «sbagliato» con il motivo che nomina la scelta (motivo);
- un'alternativa principale segnata con la domanda (Seq.pq in modello_b.py: e' la vecchia principale nella
  situazione della domanda) non e' piu' accettata se la scelta non e' la lettera principale, salvo le domande con
  'vecchia_accettata' (la scelta allarga quello che il Foglio ammette, non lo sostituisce: QB10, punto 3 «PUO'
  PARTIRE FINO A ...»);
- le domande che non sono in SCELTE (QB1, QB2, QB3, QB4, QB6, QB8) restano «da_decidere».
"""
from __future__ import annotations

PROPOSTA = 'proposta consigliata, Vuby non ha ancora risposto'


def deciso(punto):
    return f'deciso: punto {punto} del 16-12 (secondo insieme)'


SCELTE = {
    # ------------------------------------------------------------------ Classe B (modello_b.py)
    'QB12': dict(
        scelta='B', stato=PROPOSTA, principale='A', etichette={'QB12': 'B'},
        opzioni={'A': 'il comando dovuto a un nuovo evento parte entro circa 4 s dopo il suo TIMING (RIT_CICLO 4,2 s)',
                 'B': 'il comando dovuto a un nuovo evento puo\' partire fino a circa 5 s dopo il suo TIMING: un giro di '
                      'conferma intero (RIT_GIRO 5,2 s)'},
        frase='A27 N.B. «UN COMANDO DOVUTO A UN NUOVO EVENTO ... ASPETTA LA FINE DEL GIRO DI CONFERMA DEL COMANDO GIA\' '
              'PARTITO: PUO\' PARTIRE FINO A CIRCA 5 SECONDI DOPO IL SUO TIMING» (A27 «RIPETUTO OGNI 4-5 SECONDI»)'),
    'QB7': dict(
        scelta='B', stato=PROPOSTA, principale='A', etichette={'QB7': 'B'},
        opzioni={'A': 'conta il sensore: il Lim. Δ PdR con gli Inquinanti oltre soglia mantiene la velocita\' in uso '
                      '(da ferma Velocita\' 1 8 s dopo il sensore)',
                 'B': 'conta l\'allerta partita: il Lim. Δ PdR porta la VMC a 0 finche\' gli Inquinanti non partono; da '
                      'VMC ferma Velocita\' 1 8 s dopo l\'avvio del Lim. Δ PdR (A28 N.B.)'},
        frase='F6 «SE ALL\'AVVIO GLI INQUINANTI SONO OLTRE SOGLIA MA NON ANCORA PARTITI (8 SECONDI), LA VMC VA A '
              'VELOCITA\' 0 E, QUANDO PARTONO, TORNA ALLA VELOCITA\' IN USO (DA VELOCITA\' 0: VELOCITA\' 1 8 SECONDI DOPO '
              'L\'AVVIO DEL Lim. Δ PdR)»'),
    'QB5': dict(
        scelta='B', stato=PROPOSTA, principale='A', etichette={'QB5': 'B'},
        opzioni={'A': 'un\'allerta conta per le altre logiche da quando il sensore supera la soglia',
                 'B': 'un\'allerta conta per le altre logiche dal suo avvio (allo scadere del suo TIMING)'},
        frase='A21 N.B. «UN\'ALLERTA CONTA PER LE ALTRE LOGICHE DAL SUO AVVIO (ALLO SCADERE DEL SUO TIMING), NON DA '
              'QUANDO IL SENSORE SUPERA LA SOGLIA»'),
    'QB10': dict(
        scelta='B', stato=deciso(3), principale='A', etichette={'QB10': 'B'}, vecchia_accettata=True,
        opzioni={'A': 'i 28 s dell\'Umidita\' si contano dal comando di fine dell\'altra allerta',
                 'B': 'i 28 s dell\'Umidita\' si contano dalla fine del giro di conferma del comando di fine dell\'altra '
                      'allerta'},
        frase='A27 N.B. «UN COMANDO DOVUTO A UN NUOVO EVENTO ... ASPETTA LA FINE DEL GIRO DI CONFERMA DEL COMANDO GIA\' '
              'PARTITO» (punto 3)'),
    'QB11': dict(
        scelta='A', stato=PROPOSTA, principale='A', etichette={'QB11': 'B'},
        opzioni={'A': 'fine Umidita\' 28 s dopo il rientro dell\'umidita\'; con gli Inquinanti ancora presenti la NOTE di '
                      'A21 (Velocita\' 1, poi 0 al loro rientro)',
                 'B': 'come la decisione 14: a fine Inquinanti torna la velocita\' dell\'Umidita\' e l\'arresto dopo '
                      'altri 28 s'},
        frase='A21 NOTE «A FINE UMIDITA\' (28 SECONDI DOPO IL RIENTRO, ANCHE SE GLI INQUINANTI SONO ARRIVATI NEL '
              'FRATTEMPO) SONO ANCORA PRESENTI GLI INQUINANTI, LA VMC SCENDE A VELOCITA\' 1 - TIMING 28 SECONDI E TORNA A '
              'VELOCITA\' 0 AL RIENTRO DEGLI INQUINANTI»'),
    'QB9': dict(
        scelta='A', stato=PROPOSTA, principale='A', etichette={'QB9': 'B'},
        opzioni={'A': 'come il punto 14: a fine Lim. Δ PdR torna la velocita\' dell\'Umidita\' e dopo 28 s l\'arresto',
                 'B': 'a fine Lim. Δ PdR subito la velocita\' di fine Umidita\''},
        frase='F6 «SE L\'UMIDITA\' E\' FINITA DURANTE L\'ALLERTA, A FINE ALLERTA PRIMA TORNA LA SUA VELOCITA\' E POI '
              'FINISCE CON LA SUA ATTESA (28 SECONDI)»'),
    # ------------------------------------------------------------------ Classe P (modello_p.py)
    'QP': dict(
        scelta='A', stato=PROPOSTA, principale='A', etichette={'QP2': 'B', 'QP3': 'B', 'QP5': 'B1'},
        opzioni={'A': 'la Velocita\' 0 vale per gli Inquinanti: la VMC si ferma, riparte a Velocita\' 1 dopo 8 s, a fine '
                      'Inquinanti Velocita\' 0',
                 'B': 'non cambia nulla per il Lim. Δ PdR: VMC ferma fino alla fine del PdR, poi la velocita\' di prima',
                 'B1': 'come B, ma gli Inquinanti riavviano a Velocita\' 1 la VMC fermata; a fine PdR la velocita\' di '
                       'prima'},
        frase='F6 «CON GLI INQUINANTI IN CORSO LA VELOCITA\' 0 SCELTA DURANTE L\'ALLERTA O NELL\'ATTESA DELLA FINE VALE '
              'PER GLI INQUINANTI: LA VMC SI FERMA, GLI INQUINANTI LA RIAVVIANO A VELOCITA\' 1 DOPO 8 SECONDI E A FINE '
              'INQUINANTI TORNA LA VELOCITA\' 0»'),
    'QP4': dict(
        scelta='B', stato=deciso(2), principale='A', etichette={'QP4': 'B'},
        opzioni={'A': 'gli 8 s del rimando della decisione 2 contati dal comando',
                 'B': 'gli 8 s del rimando della decisione 2 contati dalla conferma del comando arrivato'},
        frase='decisione 2 e A27 N.B. (la scelta sovrascritta si rimanda alla fine del giro di conferma del comando '
              'arrivato)'),
}

# etichetta -> (domanda, lettera)
ETICHETTE = {e: (d, x) for d, s in SCELTE.items() for e, x in s['etichette'].items()}


def accetta_principale(domanda):
    """True se la vecchia lettura principale del modello e' ancora accettata per la domanda."""
    s = SCELTE.get(domanda)
    return s is None or s['scelta'] == s['principale'] or bool(s.get('vecchia_accettata'))


def giudica(amb, pq=()):
    """Etichette di un'alternativa (amb: letture non principali; pq: domande di cui e' la vecchia principale nella
    situazione della domanda) -> (rimaste, respinte): rimaste = etichette di domande senza scelta (esito da_decidere),
    respinte = [(domanda, lettera)] delle letture non scelte (alternativa non piu' accettata)."""
    rimaste, respinte = [], []
    for e in amb:
        if e not in ETICHETTE:
            rimaste.append(e)
            continue
        d, x = ETICHETTE[e]
        if x != SCELTE[d]['scelta'] and (d, x) not in respinte:
            respinte.append((d, x))
    for d in pq:
        if not accetta_principale(d):
            x = SCELTE[d]['principale']
            if (d, x) not in respinte:
                respinte.append((d, x))
    return rimaste, respinte


def motivo(domanda, lettera, nome):
    """Motivo di un caso «sbagliato» perche' il codice segue una lettura non scelta (il primo motivo del caso)."""
    s = SCELTE[domanda]
    return (f'{domanda} scelta {s["scelta"]} ({s["stato"]}): il codice segue la lettura {lettera} ({nome}: '
            f'{s["opzioni"][lettera]}), non la {s["scelta"]} ({s["opzioni"][s["scelta"]]})')
