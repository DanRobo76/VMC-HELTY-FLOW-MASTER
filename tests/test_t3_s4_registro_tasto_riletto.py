"""Tre scelte T3 (s4-2): con il tempo di risposta della VMC noto, la lettura della velocità di un tasto della finestra
Telecomando mai letto non è il suo arrivo se la velocità di prima è stata riletta almeno quel tempo dopo l'invio del
tasto (la VMC l'aveva già eseguito e una scelta dall'App o dal telecomando della VMC l'ha cambiato senza una lettura,
o non lo esegue più): è una scelta.

Foglio Logiche A27 N.B. «HOME ASSISTANT LEGGE LA VELOCITA' DELLA VMC OGNI 5 SECONDI»; «UNA VELOCITA' SCELTA DALL'APP
AIR GUARD O DAL TELECOMANDO DELLA VMC CONTA DAL MOMENTO IN CUI E' SCELTA, ANCHE SE HOME ASSISTANT LA LEGGE DOPO»; «VA
PERSA SOLO SE ... O LA STESSA VELOCITA' DI UN COMANDO DELL'AUTOMAZIONE O DI UN TASTO DELLA FINESTRA TELECOMANDO ANCORA IN
VIAGGIO» (QC13 = B): un tasto già eseguito non è più in viaggio.

Caso del controllo completo sul codice unito di s1 e s2 (e485c7a): ``T|CO2|s0|a2|L3.7|card_u|3|24.0|press|1|28.5|press|3|
36.5``. Comando d'avvio 1 a 18,0 s letto a 22,0 s (tempo 4 s); tasto 3 a 24,0 s, eseguito a 27,7 s e cambiato dalla
Velocità 1 dall'App a 28,5 s: Home Assistant rilegge la Velocità 1 (32,0 e 36,0 s) e non vede mai il 3. La Velocità 3
dall'App a 36,5 s, letta a 37,0 s, era presa per l'arrivo del tasto 3 (13 s dopo l'invio, «spiegata» lo tiene in
viaggio fino a 20 s): la scelta si perdeva e all'arrivo del comando 1 della memoria della Velocità 1 la VMC restava a 1
(finale 0, atteso 3).

Correzione (``vmc_master.yaml``, Registro Comandi e Scelte, variabile ``spiegata``, ``riletta`` = last_reported della
lettura di prima): come la regola R3 dei comandi e tasti in dubbio, con una rilettura della velocità di prima al posto
della lettura di un'altra velocità. Restano come prima: un comando dell'automazione, il tempo non noto o con la «t»,
la lettura arrivata prima di quel tempo più 1 secondo dall'invio (il suo arrivo) e la rilettura più vecchia di quel
tempo dopo l'invio. Quattro scelte Q10: con il tempo non noto o con la «t» conta la rilettura almeno 8 secondi dopo
l'invio (Q10B-1), e con il tempo noto anche una rilettura non ravvicinata almeno 8 secondi dopo l'invio (Q10B-4).

Le sequenze passano per il Registro nei due modi (Home Assistant e motore nativo, ``_sequenza``: stessi aiutanti). Le
prove «rilievo» falliscono sul codice e485c7a e passano dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

from homeassistant.core import HomeAssistant

from .test_v10313_registro import IN_VIAGGIO, INIZIO, SCELTA, _sequenza

I = INIZIO
# lettura 0; comando 1 a 1,0 letto a 5,0 (tempo 4 s); tasto 3 a 7,0; riletture della Velocità 1 (stessa lettura: solo
# last_reported) a 12,0 e 17,0; Velocità 3 dall'App letta a 20,0 (13 s dopo il tasto)
PRIMA = [("lettura", 0.0, 0), ("comando", 1.0, 1), ("lettura", 5.0, 1), ("tasto", 7.0, 3)]


async def test_rilievo_velocita_del_tasto_letta_dopo_la_rilettura(hass: HomeAssistant, freezer) -> None:
    """Il caso in piccolo: la Velocità 3 letta a 20,0 è una scelta (su e485c7a restava l'ultima scelta il tasto 3 e il
    tempo della VMC diventava 13 s). Quattro scelte Q9 (Q9A-9): la rilettura deve essere ravvicinata, entro 7 secondi
    da un comando dell'automazione (nel caso del campione il comando 1 della memoria delle 32,0, riletto a 36,0): qui il
    comando 1 della memoria a 11,0, riletto a 12,0 e a 17,0; prima le riletture senza il comando."""
    dopo = _sequenza(hass, freezer, [*PRIMA, ("comando", 11.0, 1), ("lettura", 12.0, 1), ("lettura", 17.0, 1),
                                     ("lettura", 20.0, 3)])
    assert dopo[-1][SCELTA] == f"00003|{I + 20.0}|lettura"
    assert dopo[-1][IN_VIAGGIO].split("|")[0] == "4.0"


async def test_rilievo_rilettura_una_sola(hass: HomeAssistant, freezer) -> None:
    """Basta una rilettura almeno 5 s dopo l'invio (a 12,0) e la lettura almeno 5 s dopo (a 12,5). Quattro scelte Q5
    (Q5A-9, Foglio A27 N.B.): la rilettura deve essere almeno il tempo più 1 secondo dopo l'invio, come la lettura (il
    tempo può essere misurato troppo corto); prima bastava il tempo (rilettura a 11,0). Quattro scelte Q9 (Q9A-9): la
    rilettura ravvicinata, 1 s dopo il comando 1 della memoria a 11,0; prima senza il comando."""
    dopo = _sequenza(hass, freezer, [*PRIMA, ("comando", 11.0, 1), ("lettura", 12.0, 1), ("lettura", 12.5, 3)])
    assert dopo[-1][SCELTA] == f"00003|{I + 12.5}|lettura"


async def test_controllo_rilettura_al_tempo(hass: HomeAssistant, freezer) -> None:
    """Quattro scelte Q5 (Q5A-9): riletta solo il tempo dopo l'invio (a 11,0): il tasto può arrivare dopo, la lettura a
    12,5 è il suo arrivo."""
    dopo = _sequenza(hass, freezer, [*PRIMA, ("lettura", 11.0, 1), ("lettura", 12.5, 3)])
    assert dopo[-1][SCELTA] == f"00003|{I + 7.0}|scheda"


async def test_controllo_senza_rilettura(hass: HomeAssistant, freezer) -> None:
    """Senza riletture dopo il tasto la lettura della sua velocità è il suo arrivo, come prima."""
    dopo = _sequenza(hass, freezer, [*PRIMA, ("lettura", 20.0, 3)])
    assert dopo[-1][SCELTA] == f"00003|{I + 7.0}|scheda"


async def test_controllo_rilettura_troppo_presto(hass: HomeAssistant, freezer) -> None:
    """Riletta meno di 4 s dopo l'invio (a 10,0): il tasto può arrivare dopo, la lettura è il suo arrivo."""
    dopo = _sequenza(hass, freezer, [*PRIMA, ("lettura", 10.0, 1), ("lettura", 20.0, 3)])
    assert dopo[-1][SCELTA] == f"00003|{I + 7.0}|scheda"


async def test_controllo_arrivo_del_tasto(hass: HomeAssistant, freezer) -> None:
    """Letta prima del tempo più 1 secondo dall'invio (a 11,5) la velocità del tasto è il suo arrivo."""
    dopo = _sequenza(hass, freezer, [*PRIMA, ("lettura", 11.0, 1), ("lettura", 11.5, 3)])
    assert dopo[-1][SCELTA] == f"00003|{I + 7.0}|scheda"


async def test_controllo_comando_dell_automazione(hass: HomeAssistant, freezer) -> None:
    """Un comando dell'automazione (non un tasto) spiega la lettura come prima: è arrivato e non è più in viaggio
    (quattro scelte Q1, F5: il tempo della VMC si misura solo fino a 8 secondi dall'invio, la lettura di 13 s dopo non lo
    misura e resta quello di prima, 4 s; prima diventava 13 s)."""
    eventi = [("lettura", 0.0, 0), ("comando", 1.0, 1), ("lettura", 5.0, 1), ("comando", 7.0, 3),
              ("lettura", 12.0, 1), ("lettura", 17.0, 1), ("lettura", 20.0, 3)]
    assert _sequenza(hass, freezer, eventi)[-1][IN_VIAGGIO] == "4.0"


async def test_controllo_tempo_non_noto(hass: HomeAssistant, freezer) -> None:
    """Con il tempo della VMC non noto vale la regola dei 13 secondi (S1-TASTO), come prima. Quattro scelte Q10 (Q10B-1):
    con le riletture meno di 8 secondi dopo l'invio (a 12,0 e 14,9); prima a 12,0 e 17,0, ma la rilettura a 17,0 (10 s
    dopo l'invio) ora fa della lettura a 19,5 una scelta (S1-TASTO «A MENO CHE UN'ALTRA VELOCITA' SIA LETTA ALMENO 8
    SECONDI DOPO L'INVIO», tests/test_q10b_registro.py)."""
    eventi = [("lettura", 0.0, 1), ("tasto", 7.0, 3), ("lettura", 12.0, 1), ("lettura", 14.9, 1), ("lettura", 19.5, 3)]
    assert _sequenza(hass, freezer, eventi)[-1][SCELTA] == f"00003|{I + 7.0}|scheda"
