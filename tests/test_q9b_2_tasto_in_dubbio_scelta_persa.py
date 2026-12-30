"""Quattro scelte Q9 (Q9B-2, giro Q9b): Registro Comandi e Scelte, variabile «spiegata»: con la latenza nota (senza la
«t») un tasto della finestra Telecomando in dubbio non spiega la lettura della sua velocità se la velocità letta prima
(l'ultima scelta, letta dopo l'invio del tasto, senza un'altra scelta letta dopo l'invio prima di lei) come arrivo del
tasto non potrebbe essere durata almeno 1,15 secondi con una lettura ravvicinata: letta e riletta fuori dai 7 secondi
delle letture ravvicinate dopo un comando dell'automazione, o letta meno di 1,15 secondi dopo la lettura ravvicinata di
prima, o con il tasto mandato meno di 1,15 secondi dopo l'ultimo comando dell'automazione (la VMC li esegue in ordine).
Come arrivo del tasto sarebbe persa (A27 N.B. «VA PERSA SOLO SE DURA MENO DI UN SECONDO»): la lettura è una scelta.

Casi: ``T4|UMID|s0|a6|L3.7|press|0|44.0|card_u|1|46.1|press|3|50.0|press|1|52.1`` (finiva a 3) e
``T4|UMID|s0|a6|L3.7|press|3|44.0|card_u|1|44.2|press|0|47.9|press|1|48.1`` (finiva a 0), atteso 1: il tasto 1 eseguito
nello stesso decimo della scelta dall'App che lo nasconde, letta 3,9 s dopo l'invio (meno della latenza di 4 s), restava
in dubbio e spiegava la Velocità 1 scelta dopo dall'App; il Rimando della Scelta rimandava la scelta che lo nascondeva.
Con una lettura ravvicinata che lascia almeno 1,15 s il tasto spiega ancora la lettura (regola del giro 12, Q9B-1 del
modello). Le prove «rilievo» falliscono su 5d70857 e passano dopo; le prove «controllo» passano su tutti e due.

Non vale se l'ultimo comando dell'automazione mandato prima del tasto, di un'altra velocità, con il tasto davvero in
viaggio arriva dopo l'ultima rilettura della velocità di prima e almeno 1,15 s dopo la lettura ravvicinata di prima e
l'invio del tasto: può averla cambiata senza farsi leggere, la velocità di prima è durata abbastanza e il tasto spiega
la lettura. Senza questa parte la prima stesura del giro sbagliava 4 casi T4|UMID s3 del controllo finale, giusti su
5d70857 (prova test_controllo_comando_arrivato_dopo_la_scelta, che falliva con quella stesura). Non vale nemmeno se dopo
il tasto è ancora in viaggio un altro comando o tasto: come scelta la lettura sarebbe più nuova di quello, che arriva
dopo (prova test_controllo_altro_tasto_in_viaggio_dopo, che falliva con la seconda stesura su
X|UMID|s0|a6|L3.7|press|0|44.0|card_u|0|45.6|card_u|1|46.4|press|6|48.8, giusto su 5d70857).
"""

from __future__ import annotations

from homeassistant.core import HomeAssistant

from .test_v10313_registro import INIZIO, SCELTA, _sequenza

I = INIZIO

# latenza 4,0 s misurata sul comando 6 dell'automazione, Velocità 0 scelta dall'App (letta a 7,0)
BASE = [("lettura", 0.0, 0), ("comando", 1.0, 6), ("lettura", 5.0, 6), ("lettura", 7.0, 0)]
# tasto 1 a 20,0 con la VMC a 0 (riletta a 21,0: la velocità letta dopo è scelta dopo il tasto) e Velocità 3 letta 3,9 s
# dopo l'invio (meno della latenza: tasto in dubbio), fuori dai 7 s delle letture ravvicinate del comando delle 1,0
FUORI = [*BASE, ("tasto", 20.0, 1), ("lettura", 21.0, 0), ("lettura", 23.9, 3)]
# comando 6 a 17,0 letto a 21,0; tasto 1 3,1 s dopo il comando, Velocità 3 letta a 24,0, ultima lettura ravvicinata
RAVVICINATA = [*BASE, ("comando", 17.0, 6), ("tasto", 20.1, 1), ("lettura", 21.0, 6), ("lettura", 24.0, 3)]


def _vicino(tasto: float) -> list[tuple]:
    """Comando 6 a 17,0 letto a 21,0, tasto 1 a ``tasto``, Velocità 3 letta a 22,0 (lettura ravvicinata)."""
    return [*BASE, ("comando", 17.0, 6), ("tasto", tasto, 1), ("lettura", 21.0, 6), ("lettura", 22.0, 3)]


async def test_rilievo_scelta_letta_fuori_dalle_letture_ravvicinate(hass: HomeAssistant, freezer) -> None:
    """La Velocità 3 letta una volta fuori dalle letture ravvicinate: la Velocità 1 letta 4 s dopo è una scelta
    (5d70857: resta «00003 ... lettura», la Velocità 1 presa per l'arrivo del tasto in dubbio)."""
    dopo = _sequenza(hass, freezer, [*FUORI, ("lettura", 27.9, 1)])
    assert dopo[-1][SCELTA] == f"00001|{I + 27.9}|lettura"


async def test_rilievo_tasto_poco_dopo_il_comando(hass: HomeAssistant, freezer) -> None:
    """Il tasto 1,1 s dopo il comando: come suo arrivo la Velocità 3 sarebbe durata meno di 1,15 s, la Velocità 1 è una
    scelta (5d70857: resta la Velocità 3)."""
    dopo = _sequenza(hass, freezer, [*_vicino(18.1), ("lettura", 23.0, 1)])
    assert dopo[-1][SCELTA] == f"00001|{I + 23.0}|lettura"


async def test_controllo_tasto_piu_tardi_dopo_il_comando(hass: HomeAssistant, freezer) -> None:
    """Il tasto 1,3 s dopo il comando: la Velocità 3 può essere durata 1,15 s con la lettura ravvicinata delle 21,2, la
    Velocità 1 è l'arrivo del tasto e l'ultima scelta resta la Velocità 3, come prima.

    Quattro scelte Q9 (Q9U-1, unione del giro Q9): la Velocità 3 è letta 2,9 s dopo il tasto, prima dell'ultimo secondo
    prima del tempo noto, così non vale nemmeno la parte A della regola (già Q9A-6). PRIMA la Velocità 3 era letta alle
    22,0, 3,7 s dopo il tasto: con la parte A la Velocità 1 è una scelta
    (test_q9u_1_regola_unica_tasto_nascosto.py::test_rilievo_parte_a_tasto_piu_tardi_dopo_il_comando)."""
    dopo = _sequenza(hass, freezer, [*BASE, ("comando", 17.0, 6), ("tasto", 18.3, 1), ("lettura", 21.0, 6),
                                     ("lettura", 21.2, 3), ("lettura", 23.0, 1)])
    assert dopo[-1][SCELTA] == f"00003|{I + 21.2}|lettura"


async def test_controllo_lettura_ravvicinata(hass: HomeAssistant, freezer) -> None:
    """La Velocità 3 letta da una lettura ravvicinata e la Velocità 1 6 s dopo: l'arrivo del tasto, l'ultima scelta
    resta la Velocità 3, come prima.

    Quattro scelte Q9 (Q9U-1, unione del giro Q9): la Velocità 3 è letta alle 22,0, 1,9 s dopo il tasto, prima
    dell'ultimo secondo prima del tempo noto (non vale nemmeno la parte A della regola, già Q9A-6). PRIMA era letta alle
    24,0 (RAVVICINATA), 3,9 s dopo il tasto: con la parte A la Velocità 1 è una scelta
    (test_q9u_1_regola_unica_tasto_nascosto.py::test_rilievo_parte_a_con_la_lettura_ravvicinata)."""
    dopo = _sequenza(hass, freezer, [*BASE, ("comando", 17.0, 6), ("tasto", 20.1, 1), ("lettura", 21.0, 6),
                                     ("lettura", 22.0, 3), ("lettura", 28.0, 1)])
    assert dopo[-1][SCELTA] == f"00003|{I + 22.0}|lettura"


async def test_controllo_comando_sovrascritto(hass: HomeAssistant, freezer) -> None:
    """Un nuovo comando 6 dopo la lettura della Velocità 3 sovrascrive l'ora del comando delle 17,0: conta l'ora della
    sua lettura meno la latenza, e l'ultima scelta resta la Velocità 3, come prima."""
    dopo = _sequenza(hass, freezer, [*RAVVICINATA, ("comando", 24.1, 6), ("lettura", 28.0, 1)])
    assert dopo[-1][SCELTA] == f"00003|{I + 24.0}|lettura"



# Quattro scelte Q9 (Q9B-2, comando arrivato dopo la scelta). Latenza 4,5 s; comando 0 a 19,7 con la VMC già a 0; tasto 1
# 0,3 s dopo, a 20,0; Velocità 0 riletta a 20,7 (la velocità letta dopo è scelta dopo il tasto); Velocità 3 dall'App
# letta a 24,4 (in dubbio). Il comando 0 arriva prima del tasto: la sua Velocità 0 può durare meno di una lettura e
# non vedersi (come T4|UMID|s3|a6|L3.7|card_u|0|44.0|card_u|0|45.4|card_u|1|52.7|press|6|53.8, atteso 6)
COMANDO_PRIMA = [("lettura", 0.0, 0), ("comando", 1.0, 6), ("lettura", 5.5, 6), ("lettura", 7.5, 0),
                 ("comando", 19.7, 0), ("tasto", 20.0, 1), ("lettura", 20.7, 0), ("lettura", 24.4, 3)]


async def test_controllo_comando_arrivato_dopo_la_scelta(hass: HomeAssistant, freezer) -> None:
    """Velocità 1 letta a 25,7: con il tasto davvero in viaggio il comando arriva a 25,4, dopo l'ultima rilettura
    della Velocità 3 (24,7), e la sovrascrive. La Velocità 3 può quindi essere durata più di 1,15 s, anche se il tasto è
    mandato 0,3 s dopo il comando. La Velocità 1 è l'arrivo del tasto e l'ultima scelta resta la Velocità 3, come su
    5d70857. La prima stesura di Q9B-2 la prendeva per una scelta (4 casi T4|UMID s3 del controllo finale, finale 1 o
    3, atteso 6).

    Quattro scelte Q9 (Q9U-1, unione del giro Q9): la Velocità 3 dall'App è letta alle 22,0, 2,0 s dopo il tasto (come
    nel caso T4|UMID s3, letta 1,25 s dopo il tasto), prima dell'ultimo secondo prima del tempo noto di 4,5 s: non vale
    nemmeno la parte A della regola (già Q9A-6). PRIMA era letta alle 24,4, 4,4 s dopo il tasto: con la parte A la
    Velocità 1 è una scelta (test_q9u_1_regola_unica_tasto_nascosto.py::test_rilievo_parte_a_comando_arrivato_dopo)."""
    dopo = _sequenza(hass, freezer, [*COMANDO_PRIMA[:-1], ("lettura", 22.0, 3), ("lettura", 24.7, 3),
                                     ("lettura", 25.7, 1)])
    assert dopo[-1][SCELTA] == f"00003|{I + 22.0}|lettura"


async def test_controllo_comando_arrivato_prima_della_rilettura(hass: HomeAssistant, freezer) -> None:
    """Velocità 3 riletta a 25,6, quando il comando sarebbe già arrivato (25,4). Come arrivo del tasto la Velocità 3
    sarebbe durata meno di 1,15 s, quindi la Velocità 1 è una scelta (lo era anche su 5d70857, per un'altra regola)."""
    dopo = _sequenza(hass, freezer, [*COMANDO_PRIMA, ("lettura", 25.6, 3), ("lettura", 25.7, 1)])
    assert dopo[-1][SCELTA] == f"00001|{I + 25.7}|lettura"


async def test_controllo_altro_tasto_in_viaggio_dopo(hass: HomeAssistant, freezer) -> None:
    """Come la prova «fuori dalle letture ravvicinate», ma con un tasto 6 mandato dopo il tasto 1 e ancora in viaggio.
    La Velocità 1 è l'arrivo del tasto 1, l'ultima scelta resta la Velocità 3 e il tasto 6 deve ancora arrivare, come
    su 5d70857. Se la lettura fosse una scelta, sarebbe più nuova del tasto 6 che arriva dopo. Le prime due stesure del
    giro la prendevano per una scelta: X|UMID|s0|a6|L3.7|press|0|44.0|card_u|0|45.6|card_u|1|46.4|press|6|48.8 finiva a
    0 (atteso 1, giusto su 5d70857), perché il Rimando della Scelta rimandava lo 0 dopo l'arrivo del tasto 1."""
    dopo = _sequenza(hass, freezer, [*BASE, ("tasto", 20.0, 1), ("tasto", 20.5, 6), ("lettura", 21.0, 0),
                                     ("lettura", 23.9, 3), ("lettura", 27.9, 1)])
    assert dopo[-1][SCELTA] == f"00003|{I + 23.9}|lettura"
