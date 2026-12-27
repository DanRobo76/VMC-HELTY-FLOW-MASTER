"""Quattro scelte Q3 (R1, regressione della C6 trovata dalla non regressione): con la «t» dal tasto della scelta di
prima (o dell'ultima scelta), un comando dell'automazione mandato prima del tasto, di un'altra velocità, mai letto dopo il
suo invio e da meno di 8 secondi, resta in viaggio in dubbio, come un tasto (regola T2 R2-C1).

Foglio Logiche A27 N.B. «UNA VELOCITA' SCELTA MENTRE UN COMANDO DELL'AUTOMAZIONE E' ANCORA IN VIAGGIO VERSO LA VMC
NON VIENE CANCELLATA: QUANDO IL COMANDO E' ARRIVATO LA SCELTA VIENE RIMANDATA» (l'arrivo del comando non è una scelta);
QC13 B: la lettura della velocità del tasto può essere una scelta dall'App uguale, letta prima dell'arrivo del tasto, e
la VMC esegue in ordine: il comando mandato prima del tasto può essere ancora in viaggio.

Caso della non regressione sul primo commit del giro (giusto su e2b5fa7):
``X|UMID|s3|a6|L3.7|press|0|44.0|card_u|1|50.7|card_u|6|50.8|press|1|51.3``: copia 0 della memoria a 50,0 s (VMC già
a 0), tasto 1 a 50,7, tasto 6 a 50,8, App 1 letta a 52,0, presa per l'arrivo del tasto 1 (la scelta di prima: «1.2t»);
la copia 0, tolta dal viaggio come eseguita, arrivava a 53,7 e la sua lettura diventava una scelta; l'arrivo del tasto
6, preso per il suo arrivo, non la cancellava più e il Rimando della Scelta rimandava la Velocità 0 (finale 0, atteso
1 o 6). Su e2b5fa7 il tempo era «1.2» senza la «t» e l'arrivo del tasto 6 era una scelta, che cancellava l'altra.

Le sequenze passano per il Registro nei due modi (Home Assistant e motore nativo, ``_sequenza``). Le prove «rilievo»
falliscono sul codice e2b5fa7 e sul primo commit del giro e passano dopo; le prove «controllo» passano su tutti.
"""

from __future__ import annotations

from homeassistant.core import HomeAssistant

from .test_v10313_registro import IN_VIAGGIO, INIZIO, SCELTA, _sequenza

I = INIZIO
# VMC a 0; copia 0 dell'automazione a 6,0; tasto 1 a 6,7; tasto 6 a 6,8; Velocità 1 (App) letta a 8,0; arrivo della
# copia 0 letto a 9,95; arrivo del tasto 6 letto a 11,0
EVENTI = [("lettura", 0.0, 0), ("comando", 6.0, 0), ("tasto", 6.7, 1), ("tasto", 6.8, 6), ("lettura", 8.0, 1),
          ("lettura", 9.95, 0), ("lettura", 11.0, 6)]


async def test_rilievo_copia_resta_in_dubbio(hass: HomeAssistant, freezer) -> None:
    """Alla lettura della Velocità 1 (tasto 1 della scelta di prima, «1.3t») la copia 0 resta in viaggio in dubbio (su
    e2b5fa7 e sul primo commit del giro era tolta)."""
    dopo = _sequenza(hass, freezer, EVENTI)
    assert dopo[4][IN_VIAGGIO].startswith("1.3t|")
    assert f"|0@{I + 6.0}@" in dopo[4][IN_VIAGGIO]


async def test_rilievo_arrivo_della_copia_non_e_una_scelta(hass: HomeAssistant, freezer) -> None:
    """L'arrivo della copia 0 è il suo arrivo, non una scelta: l'ultima scelta resta il tasto 6, anche dopo il suo arrivo
    (su e2b5fa7 e sul primo commit del giro la Velocità 0 diventava 00000|lettura)."""
    dopo = _sequenza(hass, freezer, EVENTI)
    assert dopo[5][SCELTA] == f"00006|{I + 6.8}|scheda"
    assert dopo[6][SCELTA] == f"00006|{I + 6.8}|scheda"


async def test_rilievo_tasto_ultima_scelta_e_un_tasto_dopo(hass: HomeAssistant, freezer) -> None:
    """Con il tasto 1 come ultima scelta alla lettura («0.3t») e il tasto 6 premuto dopo, la copia resta in viaggio in
    dubbio e il suo arrivo non è una scelta (su e2b5fa7 la copia era tolta e la Velocità 0 diventava 00000|lettura:
    X|UMID|s3|a6|L3.7|press|0|44.0|card_u|1|50.7|press|1|51.0|card_u|6|51.1 finiva a 0 già su e2b5fa7)."""
    eventi = [*EVENTI[:3], ("lettura", 7.0, 1), ("tasto", 7.1, 6), ("lettura", 9.95, 0), ("lettura", 11.0, 6)]
    dopo = _sequenza(hass, freezer, eventi)
    assert dopo[3][IN_VIAGGIO].startswith("0.3t|")
    assert f"|0@{I + 6.0}@" in dopo[3][IN_VIAGGIO]
    assert dopo[5][SCELTA] == f"00006|{I + 7.1}|scheda"


async def test_controllo_tempo_gia_noto(hass: HomeAssistant, freezer) -> None:
    """Con il tempo già noto (comando 3 a 0,5 letto a 2,5, poi Velocità 0 dall'App) la copia è tolta dal viaggio, come
    prima."""
    eventi = [("lettura", 0.0, 0), ("comando", 0.5, 3), ("lettura", 2.5, 3), ("lettura", 3.0, 0), *EVENTI[1:5]]
    dopo = _sequenza(hass, freezer, eventi)
    assert not dopo[-1][IN_VIAGGIO].split("|")[0].endswith("t")
    assert f"|0@{I + 6.0}" not in dopo[-1][IN_VIAGGIO]


async def test_controllo_copia_letta_dopo_l_invio(hass: HomeAssistant, freezer) -> None:
    """Con la velocità della copia già letta dopo il suo invio (Velocità 0 riletta a 6,3 dopo la Velocità 2 dall'App) il
    comando è eseguito e tolto dal viaggio, come prima."""
    eventi = [("lettura", 0.0, 0), ("lettura", 5.0, 2), EVENTI[1], ("lettura", 6.3, 0), *EVENTI[2:5]]
    dopo = _sequenza(hass, freezer, eventi)
    assert f"|0@{I + 6.0}" not in dopo[-1][IN_VIAGGIO]


async def test_controllo_copia_di_piu_di_8_secondi(hass: HomeAssistant, freezer) -> None:
    """La copia mandata 9,4 secondi prima della lettura è tolta dal viaggio, come prima (il Rimando della Scelta la
    considera arrivata dopo 8 secondi)."""
    eventi = [("lettura", 0.0, 0), ("comando", 0.5, 0), ("tasto", 8.6, 1), ("tasto", 8.7, 6), ("lettura", 9.9, 1)]
    dopo = _sequenza(hass, freezer, eventi)
    assert f"|0@{I + 0.5}" not in dopo[-1][IN_VIAGGIO]
