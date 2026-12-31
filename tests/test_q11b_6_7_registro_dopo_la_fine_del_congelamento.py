"""Quattro scelte Q11 (Q11B-6, Q11B-7): Registro Comandi e Scelte dopo la fine del Congelamento, con il tasto 0 della
finestra Telecomando premuto prima della fine e il ripristino della velocità di prima ancora in viaggio.

Q11B-6, variabile «troppo_presto», regola Q9A-12 (un comando o un
tasto letto prima del tempo noto meno 1 secondo può essere arrivato se mandato dopo una copia dell'automazione di
un'altra velocità letta, prima del suo invio, meno di quel tempo meno 1 secondo dopo di lei).

La regola non vale con un tasto della finestra Telecomando di un'altra velocità ancora in viaggio (non in dubbio),
mandato dopo la lettura della copia e prima del comando: la lettura può essere una scelta dall'App fatta prima
dell'arrivo del tasto (il tempo noto può essere giusto). Caso del giro (gemelli larghi della famiglia F1):
X|CONG|s3|a2|L4.5|card_u|0|25.0|press|3|26.5 (comando 0 del Congelamento alle 10,0 letto alle 15,0, tempo 5,0, e sua
copia alle 14,05; tasto 0 alle 25,0; ripristino 3 alle 26,0; Velocità 3 dall'App letta alle 27,0). Su 7b22f81 la
Velocità 3 era l'arrivo del ripristino (tempo 1,0), il tasto 0 usciva dal viaggio, il suo arrivo letto alle 30,0 era
una scelta 0 rimandata alle 34,0: finiva a 0, atteso 3 (89 gemelli). I gemelli con le stesse letture
(X|CONG|s3|a2|L4.5|card_u|0|25.0|press|3|26.5|press|0|29.4, X|CONG|s3|a2|L0.5|press|3|10.9|card_u|0|25.0|press|0|29.5|
press|3|30.7) ammettono 0 e 3: la regola del giro 12 non dà lo 0 al caso, il Registro deve dare 3.

Q11B-7, variabile «spiegata», regola Q6A-5 (tasto in dubbio con la sua velocità letta nello stesso decimo della lettura
di un'altra velocità annotata come l'ultima scelta: «come arrivo del tasto l'altra velocità sarebbe persa, la lettura è
una scelta»): non con un comando dell'automazione di una terza velocità ancora in viaggio dopo il tasto (il ripristino
di fine allerta): persa l'altra velocità vale quel comando, non il tasto (Foglio «A FINE ALLERTA TORNA LA VELOCITA' DI
PRIMA, CIOE' L'ULTIMA SCELTA FATTA PRIMA DELLO 0»), e la lettura resta l'arrivo del tasto. Caso del giro:
X|CONG|s3|a2|L3.7|card_u|0|25.3|press|1|28.5 (Velocità 1 dall'App letta alle 28,95, arrivo del tasto 0 alle 29,0); su
7b22f81 lo 0 era una scelta rimandata alle 34,0 e finiva a 0, atteso 1 o 3 (18 gemelli L3.7 e L4.5). Il gemello con le
stesse letture X|CONG|s3|a2|L3.5|card_u|0|25.3|press|1|28.9|press|0|29.0 ammette 0, 1 e 3.

Prove «rilievo»: falliscono su 7b22f81, passano dopo. Prove «controllo» (senza il tasto 0: la regola Q9A-12 vale, la
Velocità 3 è l'arrivo del ripristino; senza il ripristino: la regola Q6A-5 vale, lo 0 è una scelta): passano prima e
dopo.
"""

from __future__ import annotations

from homeassistant.core import HomeAssistant

from .test_v10313_registro import IN_VIAGGIO, INIZIO, SCELTA, _sequenza

I = INIZIO
# comando 0 alle 10,0 (letture ogni secondo fino alle 14,0 ancora a 3), copia alle 14,1 letta alle 15,0 (tempo 5,0)
COPIA = [("lettura", 0.0, 3), ("comando", 10.0, 0), ("lettura", 11.0, 3), ("lettura", 12.0, 3), ("lettura", 13.0, 3),
         ("lettura", 14.0, 3), ("comando", 14.1, 0), ("lettura", 15.0, 0), ("lettura", 16.0, 0), ("lettura", 17.0, 0)]
DOPO = [("comando", 26.0, 3), ("lettura", 27.0, 3), ("lettura", 28.0, 3), ("lettura", 29.0, 3), ("lettura", 30.0, 0),
        ("lettura", 31.0, 3), ("lettura", 32.0, 3)]


async def test_rilievo_copia_letta_con_il_tasto_in_viaggio(hass: HomeAssistant, freezer) -> None:
    """Con il tasto 0 delle 25,0 in viaggio la Velocità 3 delle 27,0 è troppo presto per il ripristino: il ripristino
    e il tasto restano in viaggio in dubbio, lo 0 delle 30,0 è l'arrivo del tasto e il 3 delle 31,0 quello del
    ripristino; l'ultima scelta resta il tasto (su 7b22f81: tempo 1,0 e lo 0 delle 30,0 una scelta)."""
    dopo = _sequenza(hass, freezer, COPIA + [("tasto", 25.0, 0)] + DOPO)
    assert dopo[len(COPIA) + 2][IN_VIAGGIO] == f"5.0|0@{I + 25.0}@|3@{I + 26.0}@"
    assert dopo[-3][SCELTA] == f"00000|{I + 25.0}|scheda"
    assert dopo[-1][SCELTA] == f"00000|{I + 25.0}|scheda"
    assert dopo[-1][IN_VIAGGIO] == "5.0"


async def test_controllo_copia_letta_senza_tasto(hass: HomeAssistant, freezer) -> None:
    """Senza il tasto la regola Q9A-12 vale: la Velocità 3 delle 27,0 è l'arrivo del ripristino (tempo 1,0) e lo 0 delle
    30,0 è una scelta, prima e dopo."""
    dopo = _sequenza(hass, freezer, COPIA + DOPO)
    assert dopo[len(COPIA) + 1][IN_VIAGGIO] == "1.0"
    assert dopo[-1][SCELTA] == f"00000|{I + 30.0}|lettura"


# ore della prova come le vede Home Assistant (banco + 911,05): comando 0 alle 10,05 letto alle 14,0 (tempo 4,0 circa),
# tasto 0 alle 25,35, ripristino 3 alle 26,05, Velocità 1 dall'App letta alle 29,0, arrivo del tasto alle 29,05
CONGELAMENTO = [("lettura", 0.0, 3), ("comando", 10.05, 0), ("lettura", 11.05, 3), ("lettura", 12.05, 3),
                ("lettura", 13.05, 3), ("lettura", 14.0, 0), ("lettura", 19.0, 0), ("lettura", 24.0, 0),
                ("tasto", 25.35, 0)]
APP_1 = [("lettura", 27.05, 0), ("lettura", 28.05, 0), ("lettura", 29.0, 1), ("lettura", 29.05, 0)]


async def test_rilievo_q11b7_arrivo_del_tasto_dopo_la_scelta_con_il_ripristino(hass: HomeAssistant, freezer) -> None:
    """Con il ripristino 3 in viaggio lo 0 delle 29,05 è l'arrivo del tasto: l'ultima scelta resta la Velocità 1, il 3
    delle 30,05 è l'arrivo del ripristino (su 7b22f81 lo 0 era una scelta)."""
    dopo = _sequenza(hass, freezer, CONGELAMENTO + [("comando", 26.05, 3)] + APP_1 + [("lettura", 30.05, 3)])
    assert dopo[-3][SCELTA] == f"00001|{I + 29.0}|lettura"
    assert dopo[-2][SCELTA] == f"00001|{I + 29.0}|lettura"
    assert dopo[-2][IN_VIAGGIO] == f"4.0|3@{I + 26.0}@"
    assert dopo[-1][SCELTA] == f"00001|{I + 29.0}|lettura"


async def test_controllo_q11b7_senza_ripristino(hass: HomeAssistant, freezer) -> None:
    """Senza il ripristino la regola Q6A-5 vale: lo 0 delle 29,05 è una scelta, prima e dopo."""
    dopo = _sequenza(hass, freezer, CONGELAMENTO + APP_1)
    assert dopo[-2][SCELTA] == f"00001|{I + 29.0}|lettura"
    assert dopo[-1][SCELTA] == f"00000|{I + 29.0}|lettura"
