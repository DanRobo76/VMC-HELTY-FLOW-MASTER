"""Quattro scelte Q8 (Q8B-3): Registro Comandi e Scelte, variabile «spiegata», regola W1 del giro Q7a. Un comando o
tasto mandato con la sua velocità già letta non spiega la lettura della sua velocità se dopo di lui è in viaggio uno
con la stessa velocità mandato con un'altra velocità letta, solo se era già eseguito alla lettura dell'altra velocità
(in dubbio, «@»: uno mandato dopo di lui è già arrivato; o con l'altra velocità letta più della latenza nota dopo il
suo invio, senza la «t»; o almeno 8 secondi dopo, con la latenza non nota o con la «t») e se quello mandato dopo non è
troppo presto (``troppo_presto``). Se l'altra velocità è una scelta dall'App o l'arrivo di uno mandato prima di lui,
letta prima del suo arrivo, il suo arrivo cambia la lettura e la lettura della sua velocità è il suo arrivo (la VMC li
esegue in ordine).

Casi (regressioni del giro Q7a, giusti su c8edf66 e su 6a6b6d5, sbagliati su 82eaf6f e sulla base 8ab3937):

- ``X|UMID|s3|a6|L3.7|press|0|44.0|press|6|52.4|card_u|0|53.2|press|1|54.2`` (atteso 1, finiva a 0): la copia 0 della
  memoria dell'Umidità (50,0, VMC già a 0) non spiegava la lettura dello 0 delle 53,95 dopo la Notturna dall'App letta
  alle 53,0; la spiegava il tasto 0 mandato 0,75 secondi prima, che usciva dal viaggio, e la Velocità 1 dall'App non si
  rimandava dopo il suo arrivo (57,0: scelta nuova 0);
- ``X|UMID|s0|a6|L3.7|card_u|3|35.0|card_u|0|38.5`` (atteso 0, finiva a 3): il tasto 0 delle 38,5, mandato con il
  tasto 3 ancora in viaggio (letto alle 38,95), non spiegava la lettura dello 0 delle 42,5; la spiegava il comando 0
  delle 40,5 (latenza di 2 secondi, vera 3,7) e l'arrivo del comando 3 delle 40,0 era una Velocità 3 dall'App.

Le prove «rilievo» falliscono sulla base 8ab3937 e passano dopo; le prove «controllo» passano su tutti e due (la
regola W1 resta con quello già eseguito: il caso del giro Q7a è in ``test_q7a_w1_lettura_del_comando_mandato_dopo``).
"""

from __future__ import annotations

from homeassistant.core import HomeAssistant

from .test_v10313_registro import IN_VIAGGIO, INIZIO, SCELTA, _sequenza

I = INIZIO
# X|UMID|s3|a6|L3.7|press|0|44.0|press|6|52.4|card_u|0|53.2|press|1|54.2: VMC a 3, comando 3 dell'avvio (38,0), Velocità
# 0 dall'App (44,0), copia 0 della memoria (50,0), Notturna dall'App (53,0), tasto 0 (53,2), arrivo della copia (53,95),
# Velocità 1 dall'App (55,0), arrivo del tasto 0 (57,0).
COPIA = [("lettura", 0.0, 3), ("comando", 38.0, 3), ("lettura", 44.0, 0), ("comando", 50.0, 0), ("lettura", 53.0, 6),
         ("tasto", 53.2, 0), ("lettura", 53.95, 0)]
COPIA_DOPO = [*COPIA, ("lettura", 55.0, 1), ("lettura", 57.0, 0)]
# X|UMID|s0|a6|L3.7|card_u|3|35.0|card_u|0|38.5: VMC a 0, tasto 3 (35,0), tasto 0 (38,5), arrivo del tasto 3 (39,0),
# comandi 3 e 0 dell'avvio dell'Umidità (40,0 e 40,5), arrivo del tasto 0 (42,5), del comando 3 (44,0) e del comando 0
# (44,5).
TASTO = [("lettura", 0.0, 0), ("tasto", 35.0, 3), ("tasto", 38.5, 0), ("lettura", 39.0, 3), ("comando", 40.0, 3),
         ("comando", 40.5, 0), ("lettura", 42.5, 0)]
TASTO_DOPO = [*TASTO, ("lettura", 44.0, 3), ("lettura", 44.5, 0)]
# Comando 3 mandato con la VMC già a 3 (6,0) e in dubbio dopo la Notturna dall'App (8,0), tasto 3 (8,5) con la latenza
# di 3,7 secondi: la lettura del 3 delle 10,0 è l'arrivo del comando (il tasto è troppo presto).
PRESTO = [("lettura", 0.0, 2), ("comando", 1.0, 3), ("lettura", 4.7, 3), ("comando", 6.0, 3), ("lettura", 8.0, 6),
          ("tasto", 8.5, 3), ("lettura", 10.0, 3)]
# Controlli: comando 3 in dubbio alla Notturna dall'App letta 3 secondi dopo con la latenza di 1 secondo; comando 3
# con la latenza non nota e la Notturna dall'App letta 8 secondi dopo: la lettura del 3 è l'arrivo del tasto 3.
NOTA = [("lettura", 0.0, 2), ("comando", 1.0, 3), ("lettura", 2.0, 3), ("comando", 3.0, 3), ("lettura", 6.0, 6),
        ("tasto", 6.5, 3), ("lettura", 8.0, 3)]
OTTO = [("lettura", 0.0, 3), ("comando", 1.0, 3), ("lettura", 9.0, 6), ("tasto", 9.5, 3), ("lettura", 11.0, 3)]


async def test_rilievo_copia_con_la_notturna_dall_app_letta_prima(hass: HomeAssistant, freezer) -> None:
    """La lettura dello 0 delle 53,95 è l'arrivo della copia 0 delle 50,0 (la Notturna dall'App è letta prima del suo
    arrivo): il tasto 0 delle 53,2 resta in viaggio (8ab3937: lo spiegava il tasto, latenza 0,8t, niente in viaggio)."""
    dopo = _sequenza(hass, freezer, COPIA)
    assert dopo[-1][IN_VIAGGIO] == f"|0@{I + 53.2}"


async def test_rilievo_arrivo_del_tasto_dopo_la_velocita_dall_app(hass: HomeAssistant, freezer) -> None:
    """La lettura dello 0 delle 57,0 è l'arrivo del tasto 0: l'Ultima Scelta resta la Velocità 1 dall'App, che si
    rimanda (8ab3937: scelta nuova 0 dall'App)."""
    dopo = _sequenza(hass, freezer, COPIA_DOPO)
    assert dopo[-1][IN_VIAGGIO] == ""
    assert dopo[-1][SCELTA] == f"00001|{I + 55.0}|lettura"


async def test_rilievo_tasto_con_un_altro_in_viaggio(hass: HomeAssistant, freezer) -> None:
    """La lettura dello 0 delle 42,5 è l'arrivo del tasto 0 delle 38,5 (mandato con il tasto 3 ancora in viaggio): i
    comandi 3 e 0 dell'avvio restano in viaggio (8ab3937: lo spiegava il comando 0 delle 40,5, latenza 2 secondi)."""
    dopo = _sequenza(hass, freezer, TASTO)
    assert dopo[-1][IN_VIAGGIO] == f"4.0t|3@{I + 40.0}|0@{I + 40.5}"


async def test_rilievo_arrivo_del_comando_dopo_il_tasto(hass: HomeAssistant, freezer) -> None:
    """La lettura del 3 delle 44,0 è l'arrivo del comando 3 dell'avvio: l'Ultima Scelta resta il tasto 0 (8ab3937:
    Velocità 3 dall'App)."""
    dopo = _sequenza(hass, freezer, TASTO_DOPO)
    assert dopo[-2][SCELTA] == f"00000|{I + 38.5}|scheda"
    assert dopo[-2][IN_VIAGGIO] == f"4.0|0@{I + 40.5}"
    assert dopo[-1][SCELTA] == f"00000|{I + 38.5}|scheda"


async def test_rilievo_quello_mandato_dopo_troppo_presto(hass: HomeAssistant, freezer) -> None:
    """Il tasto 3 delle 8,5 è troppo presto per la lettura delle 10,0 (latenza 3,7 secondi): la spiega il comando 3
    delle 6,0, anche in dubbio, e il tasto resta in viaggio (8ab3937: nessuno la spiegava e restavano in viaggio
    tutti e due, in dubbio)."""
    dopo = _sequenza(hass, freezer, PRESTO)
    assert dopo[-1][IN_VIAGGIO] == f"3.7|3@{I + 8.5}"
    assert dopo[-1][SCELTA] == f"00003|{I + 8.5}|scheda"


async def test_controllo_in_dubbio_con_la_latenza_nota(hass: HomeAssistant, freezer) -> None:
    """Il comando 3 delle 3,0, in dubbio dopo la Notturna dall'App: la lettura del 3 delle 8,0 è l'arrivo del tasto 3
    delle 6,5 (come prima). Quattro scelte Q9 (Q9A-3): con il tempo già noto (1,0) la lettura dell'arrivo del tasto
    non lo allunga: resta 1,0; prima 1,5."""
    dopo = _sequenza(hass, freezer, NOTA)
    assert dopo[-1][IN_VIAGGIO] == "1.0"


async def test_controllo_otto_secondi_con_la_latenza_non_nota(hass: HomeAssistant, freezer) -> None:
    """Il comando 3 delle 1,0 con la Notturna dall'App letta 8 secondi dopo: la lettura del 3 delle 11,0 è l'arrivo del
    tasto 3 delle 9,5 (come prima)."""
    dopo = _sequenza(hass, freezer, OTTO)
    assert dopo[-1][IN_VIAGGIO] == "1.5t"
    assert dopo[-1][SCELTA] == f"00003|{I + 9.5}|scheda"
