"""Quattro scelte Q9 (giro Q9a, casi «|CO2|» ancora sbagliati sull'unione Q8): Registro Comandi e Scelte, correzioni
Q9A-3 .. Q9A-7, Q9A-9 e Q9A-11 della scrittura dei comandi in viaggio alla lettura e della variabile «spiegata».

- Q9A-3: con il tempo della VMC gia' noto (senza la «t») la lettura dell'arrivo di un tasto della finestra Telecomando
  non lo allunga, lo puo' solo accorciare (T4|CO2|s0|a2|L3.7|card_u|3|24.0|card_u|1|32.4|press|6|36.1|press|1|38.0).
- Q9A-4: con la latenza non nota resta in viaggio in dubbio, mai letto, solo cio' che e' mandato prima di un tasto che
  spiega la lettura, non prima dell'ultimo comando dell'automazione della sua velocita'
  (T4|CO2|s3|a2|L3.7|press|0|24.0|card_u|0|33.4|press|6|34.7|press|0|40.1).
- Q9A-5: la latenza non si misura sulla lettura di un comando seguito in viaggio da una copia della stessa velocita'
  mandata prima della lettura, se dopo la copia e' partito un comando o un tasto di un'altra velocita'
  (T4|CO2|s3|a2|L0.5|press|0|24.0|press|0|35.0|card_u|6|38.5|press|1|41.5); senza, si misura come prima
  (X|CO2|s0|a2|L4.7|press|0|24.0|card_u|1|34.3|press|1|35.7|press|3|38.0).
- Q9A-6: regola R3 anche con l'altra velocita' letta nell'ultimo secondo prima del tempo noto e annotata come
  scelta (T4|CO2|s0|a2|L3.7|press|0|24.0|card_u|1|28.2|press|6|31.9|press|1|32.1), ma non se un comando o un tasto di
  un'altra velocita' mandato dopo di lui, ancora in viaggio, con quel tempo sarebbe gia' arrivato
  (X|CO2|s0|a2|L3.7|card_u|1|24.0|card_u|1|34.0|card_u|0|35.9|press|3|36.4, giusto su 5d70857). Nell'unione del giro
  Q9 e' la parte A della regola unica Q9U-1, con la Q9B-2 come parte B (test_q9u_1_regola_unica_tasto_nascosto.py).
- Q9A-7: tasto_scelto anche per il tasto della velocita' dell'ultima scelta mandato prima di lei, dopo la scelta di prima
  (T4|CO2|s3|a2|L3.7|press|1|24.0|card_u|0|35.0|card_u|0|36.3|press|0|37.0).
- Q9A-9: regola S4-2 solo con la velocita' di prima riletta da una lettura ravvicinata (entro 7 secondi da un comando
  dell'automazione), come la «rilettura certa» del modello (T4|CO2|s3|a2|L3.7|press|0|24.0|press|1|35.9|card_u|6|40.3|
  card_u|3|43.8).
- Q9A-11: un tasto in dubbio non spiega la lettura della sua velocita' se dopo il suo invio, prima del tempo noto, e'
  arrivata la lettura annotata come scelta della velocita' di un tasto in dubbio mandato prima di lui (puo' esserne
  l'arrivo con il tempo troppo corto: conta l'ultimo tasto; X|CO2|s3|a2|L3.6|press|0|24.0|press|1|35.1|card_u|3|35.4|
  card_u|0|38.5).
- Q9A-12: un comando o un tasto letto prima del tempo noto meno 1 secondo puo' essere arrivato se e' mandato dopo una
  copia dell'automazione di un'altra velocita', ancora in viaggio, letta prima del suo invio meno di quel tempo meno 1
  secondo dopo di lei (la lettura puo' essere l'arrivo della copia e il tempo troppo lungo; T4|CO2|s3|a2|L0.5|card_u|0|
  24.0|press|0|35.0|card_u|3|39.0|press|1|43.0).

Le prove «rilievo» falliscono su 5d70857 e passano dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

from homeassistant.core import HomeAssistant

from .test_v10313_registro import INIZIO, IN_VIAGGIO, SCELTA, _sequenza

I = INIZIO

# Q9A-3: tempo 4,0 misurato sul comando 1 (lettura 4 s dopo l'invio), Velocita' 0 dall'App, tasto 3 a 7,0
NOTO = [("lettura", 0.0, 0), ("comando", 1.0, 1), ("lettura", 5.0, 1), ("lettura", 6.0, 0), ("tasto", 7.0, 3)]


async def test_rilievo_q9a3_tasto_letto_tardi_non_allunga_il_tempo(hass: HomeAssistant, freezer) -> None:
    """Tasto 3 letto 4,95 s dopo l'invio (una lettura ogni 5 s): il tempo resta 4,0 (5d70857: diventava 5,0)."""
    dopo = _sequenza(hass, freezer, [*NOTO, ("lettura", 11.95, 3)])
    assert dopo[-1][IN_VIAGGIO].split("|")[0] == "4.0"


async def test_controllo_q9a3_tasto_letto_prima_accorcia_il_tempo(hass: HomeAssistant, freezer) -> None:
    """Tasto 3 letto 3,5 s dopo l'invio: il tempo diventa 3,5, come prima. Quattro scelte Q11 (Q11B-1): letto proprio
    3,0 s dopo (il tempo noto meno 1 secondo) e' troppo presto per essere il suo arrivo e il tempo resta 4,0; PRIMA la
    prova leggeva a 3,0 s e il tempo diventava 3,0."""
    dopo = _sequenza(hass, freezer, [*NOTO, ("lettura", 10.5, 3)])
    assert dopo[-1][IN_VIAGGIO].split("|")[0] == "3.5"


# Q9A-4: latenza non nota; Velocita' 0 dall'App, tasto 0 a 9,4, riavvio 1 a 10,0, Notturna dall'App letta a 11,0,
# arrivo del riavvio letto a 14,0
MAI_LETTO = [("lettura", 0.0, 3), ("lettura", 2.0, 0), ("tasto", 9.4, 0), ("comando", 10.0, 1), ("lettura", 11.0, 6),
             ("lettura", 14.0, 1)]


async def test_rilievo_q9a4_tasto_prima_del_comando_che_spiega_la_lettura(hass: HomeAssistant, freezer) -> None:
    """Il tasto 0 mandato prima del riavvio letto e' eseguito: la Velocita' 0 letta dopo e' una scelta (5d70857: il
    tasto restava in viaggio in dubbio e la lettura era il suo arrivo, l'ultima scelta restava la Notturna)."""
    dopo = _sequenza(hass, freezer, [*MAI_LETTO, ("lettura", 17.0, 0)])
    assert f"|0@{I + 9.4}" not in dopo[-2][IN_VIAGGIO]
    assert dopo[-1][SCELTA] == f"00000|{I + 17.0}|lettura"


async def test_controllo_q9a4_tasto_prima_di_un_tasto(hass: HomeAssistant, freezer) -> None:
    """Con la lettura spiegata da un tasto 1 (non dal riavvio) il tasto 0 resta in viaggio in dubbio, come prima
    (regola R2-C1)."""
    eventi = [("lettura", 0.0, 3), ("lettura", 2.0, 0), ("tasto", 9.4, 0), ("tasto", 10.0, 1), ("lettura", 14.0, 1)]
    dopo = _sequenza(hass, freezer, eventi)
    assert f"|0@{I + 9.4}@" in dopo[-1][IN_VIAGGIO]


# Q9A-5: riavvio 1 a 10,0 cambiato subito dall'App (mai letto), copia 1 a 14,05, tasto 6 a 14,5, arrivo della copia letto
# a 14,95, arrivo del tasto a 15,05
COPIA = [("lettura", 0.0, 3), ("lettura", 2.0, 0), ("comando", 10.0, 1), ("comando", 14.05, 1), ("tasto", 14.5, 6),
         ("lettura", 14.95, 1), ("lettura", 15.05, 6)]


async def test_rilievo_q9a5_copia_della_stessa_velocita(hass: HomeAssistant, freezer) -> None:
    """La lettura 1 dopo la copia non misura il tempo (poteva essere l'arrivo della copia): il tasto 6 letto 0,55 s dopo
    spiega la lettura e la Velocita' 1 dall'App letta dopo e' una scelta (5d70857: tempo 5,0, tasto 6 troppo presto,
    copia in dubbio che spiegava la Velocita' 1)."""
    dopo = _sequenza(hass, freezer, [*COPIA, ("lettura", 18.1, 1)])
    assert not dopo[-3][IN_VIAGGIO].startswith("5.0")
    assert dopo[-1][SCELTA] == f"00001|{I + 18.1}|lettura"


async def test_controllo_q9a5_copia_senza_tasto_dopo(hass: HomeAssistant, freezer) -> None:
    """Con la copia ma senza un comando o un tasto di un'altra velocita' mandato dopo di lei, prima della lettura, la
    lettura del primo misura il tempo come prima (la VMC lenta ripete il comando non letto: avvio 1 a 10,0, copia a
    14,05, lettura a 15,05)."""
    eventi = [("lettura", 0.0, 0), ("comando", 10.0, 1), ("comando", 14.05, 1), ("lettura", 15.05, 1)]
    dopo = _sequenza(hass, freezer, eventi)
    assert dopo[-1][IN_VIAGGIO].split("|")[0] in ("5.0", "5.1")


async def test_controllo_q9a5_senza_copia(hass: HomeAssistant, freezer) -> None:
    """Senza la copia la lettura del riavvio misura il tempo (5,0), come prima."""
    eventi = [("lettura", 0.0, 3), ("lettura", 2.0, 0), ("comando", 10.0, 1), ("lettura", 14.95, 1)]
    dopo = _sequenza(hass, freezer, eventi)
    assert dopo[-1][IN_VIAGGIO].split("|")[0] == "5.0"


# Q9A-6: tempo 4,0 noto, Velocita' 0 dall'App, tasto 1 a 12,2 (Velocita' 0 riletta a 13,0: la scelta letta dopo e' fatta
# dopo il tasto), poi la Notturna dall'App che lo nasconde
NASCOSTO = [("lettura", 0.0, 0), ("comando", 1.0, 1), ("lettura", 5.0, 1), ("lettura", 7.0, 0), ("tasto", 12.2, 1),
            ("lettura", 13.0, 0)]


async def test_rilievo_q9a6_tasto_nascosto_dalla_scelta(hass: HomeAssistant, freezer) -> None:
    """Notturna letta 3,8 s dopo il tasto 1 (nell'ultimo secondo prima del tempo noto): la Velocita' 1 letta 4,8 s dopo il
    tasto e' una scelta (5d70857: arrivo del tasto in dubbio, l'ultima scelta restava la Notturna)."""
    dopo = _sequenza(hass, freezer, [*NASCOSTO, ("lettura", 16.0, 6), ("lettura", 17.0, 1)])
    assert dopo[-1][SCELTA] == f"00001|{I + 17.0}|lettura"


async def test_controllo_q9a6_scelta_letta_prima(hass: HomeAssistant, freezer) -> None:
    """Notturna letta 2,3 s dopo il tasto (prima dell'ultimo secondo): la Velocita' 1 letta dopo e' l'arrivo del tasto e
    l'ultima scelta resta la Notturna, come prima.

    Quattro scelte Q9 (Q9U-1, unione del giro Q9): con un comando 0 dell'automazione alle 10,0 (VMC gia' a 0) la
    Notturna e' letta da una lettura ravvicinata e puo' durare 1,15 s come arrivo del tasto: non vale nemmeno la parte B
    della regola (gia' Q9B-2). PRIMA senza il comando: la Notturna letta una volta fuori dalle letture ravvicinate,
    con la parte B la Velocita' 1 e' una scelta
    (test_q9u_1_regola_unica_tasto_nascosto.py::test_rilievo_parte_b_fuori_dalle_letture_ravvicinate)."""
    dopo = _sequenza(hass, freezer, [*NASCOSTO[:4], ("comando", 10.0, 0), *NASCOSTO[4:], ("lettura", 14.5, 6),
                                     ("lettura", 17.0, 1)])
    assert dopo[-1][SCELTA] == f"00006|{I + 14.5}|lettura"


# Q9A-7: Velocita' 1 dall'App, comando 1 a 10,0 (VMC gia' a 1), tasto 0 a 11,0 e di nuovo a 12,3, Velocita' 0 dall'App
# letta a 13,0 (presa per l'arrivo del primo tasto 0), arrivo del comando 1 letto a 14,0
RIPETUTO = [("lettura", 0.0, 3), ("lettura", 2.0, 1), ("comando", 10.0, 1), ("tasto", 11.0, 0), ("tasto", 12.3, 0),
            ("lettura", 13.0, 0)]


async def test_rilievo_q9a7_tasto_superato_dal_tasto_ripetuto(hass: HomeAssistant, freezer) -> None:
    """Il tempo misurato sul primo tasto 0 ha la «t» e il comando 1 resta in viaggio in dubbio: il suo arrivo non e'
    una scelta (5d70857: tempo 2,0 senza la «t», comando tolto dal viaggio e Velocita' 1 annotata come scelta)."""
    dopo = _sequenza(hass, freezer, [*RIPETUTO, ("lettura", 14.0, 1)])
    assert dopo[-2][IN_VIAGGIO].startswith("2.0t|")
    assert dopo[-1][SCELTA] == f"00000|{I + 12.3}|scheda"


async def test_controllo_q9a7_un_tasto_solo(hass: HomeAssistant, freezer) -> None:
    """Con un tasto 0 solo (l'ultima scelta) il tempo ha la «t», come prima."""
    eventi = [("lettura", 0.0, 3), ("lettura", 2.0, 1), ("comando", 10.0, 1), ("tasto", 11.0, 0), ("lettura", 13.0, 0)]
    dopo = _sequenza(hass, freezer, eventi)
    assert dopo[-1][IN_VIAGGIO].startswith("2.0t")


# Q9A-9: tempo 2,0 noto (comando 1 a 10,0 letto a 12,0), tasto 6 a 16,3, velocita' 1 riletta ogni 5 secondi a 19,95
# (9,95 secondi dopo il comando: non e' una lettura ravvicinata), arrivo del tasto letto a 20,0
RILETTA_5S = [("lettura", 0.0, 0), ("comando", 10.0, 1), ("lettura", 12.0, 1), ("tasto", 16.3, 6), ("lettura", 19.95, 1)]


async def test_rilievo_q9a9_rilettura_ogni_5_secondi(hass: HomeAssistant, freezer) -> None:
    """Con la rilettura ogni 5 secondi la regola S4-2 non vale: il tasto 6 spiega la lettura (e' il suo arrivo, il tempo
    noto puo' essere troppo corto) e l'ultima scelta resta il tasto (5d70857: la lettura era una scelta dall'App)."""
    dopo = _sequenza(hass, freezer, [*RILETTA_5S, ("lettura", 20.0, 6)])
    assert dopo[-1][SCELTA] == f"00006|{I + 16.3}|scheda"


async def test_controllo_q9a9_rilettura_ravvicinata(hass: HomeAssistant, freezer) -> None:
    """Con la rilettura entro 7 secondi dal comando dell'automazione la regola S4-2 vale come prima: la lettura del tasto
    6 e' una scelta."""
    eventi = [("lettura", 0.0, 0), ("comando", 10.0, 1), ("lettura", 12.0, 1), ("tasto", 13.3, 6), ("lettura", 16.95, 1),
              ("lettura", 17.0, 6)]
    dopo = _sequenza(hass, freezer, eventi)
    assert dopo[-1][SCELTA] == f"00006|{I + 17.0}|lettura"


# Q9A-11: tempo 2,0 misurato sul riavvio 1 a 10,0 (lettura a 12,0; puo' essere una Velocita' 1 dall'App uguale al
# riavvio, quindi troppo corto), tasto 3 a 11,4, tasto 0 a 14,5, Velocita' 1 riletta a 14,95 (3,55 s dopo il tasto 3:
# regola S4-2, il tasto 3 e' eseguito e la Velocita' 3 letta a 15,0 e' annotata come scelta, i tasti in dubbio),
# Velocita' 0 letta a 20,0
TASTO_PRIMA = [("lettura", 0.0, 3), ("lettura", 2.0, 0), ("comando", 10.0, 1), ("tasto", 11.4, 3), ("lettura", 12.0, 1),
               ("lettura", 13.0, 1), ("lettura", 14.0, 1), ("tasto", 14.5, 0), ("lettura", 14.95, 1), ("lettura", 15.0, 3)]


async def test_rilievo_q9a11_scelta_della_velocita_di_un_tasto_mandato_prima(hass: HomeAssistant, freezer) -> None:
    """La Velocita' 3 letta 0,5 s dopo il tasto 0 puo' essere l'arrivo del tasto 3 (tempo troppo corto): il tasto 0 non
    spiega la lettura dello 0, che e' una scelta (conta l'ultimo tasto premuto; 5d70857: arrivo del tasto 0, l'ultima
    scelta restava la Velocita' 3 e il Rimando della Scelta la rimandava)."""
    dopo = _sequenza(hass, freezer, [*TASTO_PRIMA, ("lettura", 20.0, 0)])
    assert dopo[-2][SCELTA] == f"00003|{I + 15.0}|lettura"
    assert dopo[-1][SCELTA] == f"00000|{I + 20.0}|lettura"


async def test_controllo_q9a11_senza_il_tasto_prima(hass: HomeAssistant, freezer) -> None:
    """Senza il tasto 3 la Velocita' 3 letta dopo il tasto 0 e' una scelta dall'App fatta con il tasto in viaggio: la
    lettura dello 0 e' l'arrivo del tasto e l'ultima scelta resta la Velocita' 3 (si rimanda), come prima."""
    eventi = [("lettura", 0.0, 3), ("lettura", 2.0, 0), ("comando", 10.0, 1), ("lettura", 12.0, 1), ("lettura", 13.0, 1),
              ("lettura", 14.0, 1), ("tasto", 14.5, 0), ("lettura", 14.95, 1), ("lettura", 15.0, 3), ("lettura", 20.0, 0)]
    dopo = _sequenza(hass, freezer, eventi)
    assert dopo[-1][SCELTA] == f"00003|{I + 15.0}|lettura"


# Q9A-12: riavvio 1 a 34,0 (nascosto dalla Velocita' 0 dall'App), copia 1 a 38,05 letta a 38,95 (0,9 s dopo la copia,
# 4,95 s dopo il riavvio: tempo 5,0), tasto 3 a 39,0 letto a 40,05
COPIA_LETTA = [("lettura", 0.0, 3), ("lettura", 26.0, 0), ("comando", 34.0, 1), ("comando", 38.05, 1),
               ("lettura", 38.95, 1), ("tasto", 39.0, 3), ("lettura", 40.05, 3)]


async def test_rilievo_q9a12_tasto_dopo_la_copia_letta_subito(hass: HomeAssistant, freezer) -> None:
    """La lettura dell'1 0,9 s dopo la copia puo' essere il suo arrivo (il tempo 5,0 misurato sul riavvio troppo lungo):
    il tasto 3 letto 1,05 s dopo l'invio puo' essere arrivato, il tempo diventa 1,0, la copia e' eseguita e la Velocita'
    1 dall'App letta alle 43,05 e' una scelta (5d70857: il tasto era troppo presto, restava in dubbio con la copia e la
    lettura dell'1 era l'arrivo della copia; T4|CO2|s3|a2|L0.5|card_u|0|24.0|press|0|35.0|card_u|3|39.0|press|1|43.0)."""
    dopo = _sequenza(hass, freezer, [*COPIA_LETTA, ("lettura", 43.05, 1)])
    assert dopo[4][IN_VIAGGIO] == f"5.0|1@{I + 38.0}"
    assert dopo[-2][IN_VIAGGIO] == "1.0"
    assert dopo[-1][SCELTA].startswith("00001|") and dopo[-1][SCELTA].endswith("|lettura")


async def test_controllo_q9a12_tasto_senza_la_copia(hass: HomeAssistant, freezer) -> None:
    """Senza la copia (riavvio 1 a 34,0 letto a 38,95) il tasto 3 letto 1,05 s dopo l'invio e' troppo presto: la Velocita'
    3 e' una scelta dall'App uguale al tasto, che resta in viaggio in dubbio, come prima."""
    eventi = [("lettura", 0.0, 3), ("lettura", 26.0, 0), ("comando", 34.0, 1), ("lettura", 38.95, 1), ("tasto", 39.0, 3),
              ("lettura", 40.05, 3)]
    dopo = _sequenza(hass, freezer, eventi)
    assert dopo[-1][IN_VIAGGIO] == f"5.0|3@{I + 39.0}@"


# Q9A-6 (non con un tasto mandato dopo che sarebbe gia' arrivato): tempo 4,0 noto, tasto 1 a 24,0 e a 34,0, riavvio 1
# a 30,0, tasto 0 a 35,9, Velocita' 3 dall'App letta a 37,0 (3,0 s dopo il tasto 1)
TASTO_DOPO = [("lettura", 0.0, 0), ("comando", 18.0, 1), ("lettura", 22.0, 1), ("tasto", 24.0, 1), ("comando", 30.0, 1),
              ("tasto", 34.0, 1), ("tasto", 35.9, 0), ("lettura", 37.0, 3)]


async def test_controllo_q9a6_tasto_mandato_dopo(hass: HomeAssistant, freezer) -> None:
    """Se il tasto 1 fosse gia' eseguito alle 37,0 (3,0 s dopo l'invio), il tasto 0 mandato dopo di lui sarebbe arrivato
    entro le 38,9: la Velocita' 1 letta a 38,95 e' l'arrivo del tasto 1 e l'ultima scelta resta il tasto 0, come su
    5d70857 (la prima Q9A-6 faceva il tasto 1 eseguito e la lettura dell'1 una scelta, poi per Q9A-11 anche l'arrivo del
    tasto 0; X|CO2|s0|a2|L3.7|card_u|1|24.0|card_u|1|34.0|card_u|0|35.9|press|3|36.4)."""
    dopo = _sequenza(hass, freezer, [*TASTO_DOPO, ("lettura", 38.95, 1)])
    assert dopo[-1][SCELTA] == f"00000|{I + 35.9}|scheda"
    assert dopo[-1][IN_VIAGGIO] == f"4.0|0@{I + 35.9}@"
