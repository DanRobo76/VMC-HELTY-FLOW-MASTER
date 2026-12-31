"""Quattro scelte Q11 (Q11B-1, Q11B-2, Q11B-3): Registro Comandi e Scelte, letture al bordo del tempo di risposta noto
della VMC e lettura presa per l'arrivo di un comando dell'automazione.

Q11B-1 (variabile «troppo_presto»): la lettura della velocità di un comando dell'automazione in viaggio proprio al tempo
noto meno 1 secondo dall'invio è troppo presto per essere il suo arrivo (la VMC non può ancora averlo eseguito: il
tempo misurato con le letture ogni secondo è al più 1 s più lungo del vero), come prima di quel tempo. Su 7b22f81 il
confronto era «<»: con l'ora della lettura arrotondata al decimo (lettura delle 939,95 -> 940,0, 3,0 s dopo il comando
del ripristino, tempo 4,0) la Velocità 3 dall'App era presa per l'arrivo del comando 3, il tasto 0 tolto dal viaggio e
il suo arrivo diventava una scelta 0 (C01|CONG|s3|a2|L3.7|card_u|0|25.3|press|3|28.1 e gli altri 8 della famiglia).

Q11B-2 (variabile «spiegata», parte A della regola Q9U-1): l'altra velocità letta proprio al tempo noto meno 1 secondo
dall'invio di un tasto della finestra Telecomando non può averlo nascosto (la VMC non può ancora averlo eseguito); solo
nell'ultimo secondo prima del tempo, dopo quel bordo. Su 7b22f81 «>=»: X|UMID|s0|a6|L3.7|card_u|3|44.0|press|0|48.8|
card_u|2|56.9|press|3|59.4 (Velocità 3 dall'App letta 3,0 s dopo il tasto 2, tempo 4,0) finiva con l'arrivo del
tasto 2 preso per una scelta.

Q11B-3 (regola Q6A-4 della variabile «comandi_in_viaggio»): il tasto mandato con la sua velocità letta nello stesso
istante resta in viaggio se quella lettura può essere l'arrivo dell'ultimo comando dell'automazione della sua velocità,
mandato meno di 8 secondi prima di lei (Foglio A27 N.B. «... PUO' ESSERE PRESA PER L'ARRIVO DI QUEL COMANDO»). Su
7b22f81 il tasto era preso per già eseguito e il suo arrivo per una scelta (X|UMID|s3|a6|L2.5|press|0|44.0|press|3|52.0|
card_u|0|53.0|press|1|54.2, R3 del rapporto Q10a §6).

Prove «rilievo»: falliscono su 7b22f81, passano dopo. Prove «controllo» (un decimo oltre il bordo; il comando della
velocità del tasto mandato 8 s prima della lettura): passano prima e dopo.
"""

from __future__ import annotations

from homeassistant.core import HomeAssistant

from .test_v10313_registro import IN_VIAGGIO, INIZIO, SCELTA, _sequenza

I = INIZIO
# Congelamento: comando 0 alle 10,0 letto alle 14,0 (tempo 4,0), tasto 0 alle 25,3, ripristino 3 alle 26,0
CONGELAMENTO = [("lettura", 0.0, 3), ("comando", 10.0, 0), ("lettura", 14.0, 0), ("tasto", 25.3, 0),
                ("comando", 26.0, 3)]
# Umidità: comando 6 alle 53,0 letto alle 57,0 (tempo 4,0), tasto 2 alle 56,9
UMIDITA = [("lettura", 0.0, 0), ("comando", 53.0, 6), ("tasto", 56.9, 2), ("lettura", 57.0, 6)]


async def test_rilievo_q11b1_lettura_al_tempo_meno_1_secondo(hass: HomeAssistant, freezer) -> None:
    """Velocità 3 letta alle 29,0 (3,0 s dopo il ripristino, tempo 4,0): troppo presto, in dubbio; lo 0 delle 29,1 è
    l'arrivo del tasto 0 (ultima scelta il tasto), il 3 delle 30,0 l'arrivo del ripristino."""
    dopo = _sequenza(hass, freezer, CONGELAMENTO + [("lettura", 29.0, 3), ("lettura", 29.1, 0), ("lettura", 30.0, 3)])
    assert dopo[-3][IN_VIAGGIO] == f"4.0|0@{I + 25.3}@|3@{I + 26.0}@"
    assert dopo[-2][SCELTA] == f"00000|{I + 25.3}|scheda"
    assert dopo[-1][SCELTA] == f"00000|{I + 25.3}|scheda"
    assert dopo[-1][IN_VIAGGIO] == "4.0"


async def test_controllo_q11b1_lettura_un_decimo_dopo(hass: HomeAssistant, freezer) -> None:
    """Velocità 3 letta alle 29,1 (3,1 s dopo): può essere l'arrivo del ripristino (tempo 3,1), il tasto 0 esce dal
    viaggio e lo 0 delle 29,2 è una scelta, prima e dopo."""
    dopo = _sequenza(hass, freezer, CONGELAMENTO + [("lettura", 29.1, 3), ("lettura", 29.2, 0), ("lettura", 30.0, 3)])
    assert dopo[-3][IN_VIAGGIO] == "3.1"
    assert dopo[-1][SCELTA] == f"00000|{I + 29.2}|lettura"


async def test_rilievo_q11b2_altra_velocita_al_tempo_meno_1_secondo(hass: HomeAssistant, freezer) -> None:
    """Velocità 3 letta alle 59,9 (3,0 s dopo il tasto 2, tempo 4,0): non può aver nascosto il tasto (parte A), la
    Velocità 2 delle 64,0 è il suo arrivo e l'ultima scelta resta la Velocità 3."""
    dopo = _sequenza(hass, freezer, UMIDITA + [("lettura", 59.9, 3), ("lettura", 64.0, 2)])
    assert dopo[-2][SCELTA] == f"00003|{I + 59.9}|lettura"
    assert dopo[-1][SCELTA] == f"00003|{I + 59.9}|lettura"


async def test_controllo_q11b2_altra_velocita_un_decimo_dopo(hass: HomeAssistant, freezer) -> None:
    """Velocità 3 letta alle 60,0 (3,1 s dopo il tasto): nell'ultimo secondo prima del tempo, può averlo nascosto
    (parte A); la Velocità 2 delle 64,0 è una scelta, prima e dopo."""
    dopo = _sequenza(hass, freezer, UMIDITA + [("lettura", 60.0, 3), ("lettura", 64.0, 2)])
    assert dopo[-2][SCELTA] == f"00003|{I + 60.0}|lettura"
    assert dopo[-1][SCELTA] == f"00002|{I + 64.0}|lettura"


def _umidita_r3(comando_0: float) -> list[tuple]:
    """Comando 3 alle 38,0 mai letto (tempo non noto), Velocità 0 alle 44,0, comando 0 a ``comando_0``, Velocità 3 alle
    52,0, Velocità 0 alle 53,0 con il tasto 0 nello stesso istante, Velocità 1 alle 55,0 e 0 alle 56,0."""
    return [("lettura", 0.0, 3), ("comando", 38.0, 3), ("lettura", 44.0, 0), ("comando", comando_0, 0),
            ("lettura", 52.0, 3), ("lettura", 53.0, 0), ("tasto", 53.0, 0), ("lettura", 55.0, 1), ("lettura", 56.0, 0)]


async def test_rilievo_q11b3_lettura_del_tasto_arrivo_del_comando(hass: HomeAssistant, freezer) -> None:
    """Comando 0 alle 50,0: lo 0 delle 53,0 può essere il suo arrivo (3 s dopo), il tasto 0 delle 53,0 resta in
    viaggio, la Velocità 1 dall'App delle 55,0 resta l'ultima scelta e lo 0 delle 56,0 è l'arrivo del tasto."""
    dopo = _sequenza(hass, freezer, _umidita_r3(50.0))
    assert dopo[-2][SCELTA] == f"00001|{I + 55.0}|lettura"
    assert dopo[-1][SCELTA] == f"00001|{I + 55.0}|lettura"


async def test_controllo_q11b3_comando_da_8_secondi(hass: HomeAssistant, freezer) -> None:
    """Comando 0 alle 45,0 (8 s prima dello 0 delle 53,0): la regola Q6A-4 vale, il tasto è preso per già eseguito e lo
    0 delle 56,0 è una scelta, prima e dopo."""
    dopo = _sequenza(hass, freezer, _umidita_r3(45.0))
    assert dopo[-2][SCELTA] == f"00001|{I + 55.0}|lettura"
    assert dopo[-1][SCELTA] == f"00000|{I + 56.0}|lettura"
