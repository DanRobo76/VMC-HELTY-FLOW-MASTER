"""Quattro scelte Q7 (FQ): Registro Comandi e Scelte, variabile «spiegata», regola Q6A-4 (giro Q6a). Con la latenza non
ancora nota un tasto della finestra Telecomando con la sua velocità letta nello stesso decimo dell'invio non spiega più
la lettura della sua velocità dopo la lettura di un'altra velocità, ma solo se dopo di lui non è ancora in viaggio un
comando o un tasto di un'altra velocità: la VMC li esegue in ordine, e se quello mandato dopo è ancora in viaggio anche
il tasto lo è (la lettura della sua velocità è il suo arrivo).

Caso (non regressione del giro Q6a): ``X|PDR|s0|a2|L3.7|press|1|20.0|card_u|1|24.0|card_u|0|24.4|press|2|24.9``. Velocità
1 dall'App letta a 23,95, tasto 1 a 24,0, tasto 0 a 24,4, Velocità 2 dall'App letta a 26,0 con il comando 0 d'avvio del
Lim. Δ PdR, arrivo del tasto 1 letto a 28,0. Con Q6A-4 il tasto 1 era già eseguito, la Velocità 1 letta a 28,0 era una
scelta nuova dall'App, diventava la memoria del Lim. Δ PdR e a fine allerta tornava la Velocità 1 (atteso 0 o 2). Il
gemello con le stesse letture e gli stessi comandi
``X|PDR|s0|a2|L1.5|press|1|20.0|card_u|1|24.0|card_u|0|24.4|press|2|25.95|press|1|27.8|press|0|28.9`` ammette 1 e 2:
il risultato comune è 2 (giro 12), quello del codice di fa35a8f, prima di Q6A-4.

Le prove «rilievo» falliscono su c8edf66 e passano dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

from homeassistant.core import HomeAssistant

from .test_v10313_registro import INIZIO, SCELTA, _sequenza

I = INIZIO
PRIMA = [("lettura", 0.0, 0), ("tasto", 24.0, 1), ("lettura", 24.04, 1)]


async def test_rilievo_tasto_0_ancora_in_viaggio(hass: HomeAssistant, freezer) -> None:
    """Tasto 0 mandato dopo il tasto 1 e ancora in viaggio: la Velocità 1 letta a 28,0 è l'arrivo del tasto 1 e
    l'ultima scelta resta la Velocità 2 dall'App (c8edf66: «00001 ... lettura», una scelta nuova)."""
    dopo = _sequenza(hass, freezer, [*PRIMA, ("tasto", 24.4, 0), ("lettura", 26.0, 2), ("comando", 26.05, 0),
                                     ("lettura", 28.0, 1)])
    assert dopo[-1][SCELTA] == f"00002|{I + 26.0}|lettura"


async def test_rilievo_comando_ancora_in_viaggio(hass: HomeAssistant, freezer) -> None:
    """Senza il tasto 0, con il comando 0 dell'automazione mandato dopo il tasto 1 e ancora in viaggio: come sopra (il
    risultato 2 è ammesso anche dal caso ``X|PDR|s3|a2|L3.7|press|1|20.0|card_u|1|24.0|press|6|26.4``, atteso 6)."""
    dopo = _sequenza(hass, freezer, [*PRIMA, ("lettura", 26.0, 2), ("comando", 26.05, 0), ("lettura", 28.0, 1)])
    assert dopo[-1][SCELTA] == f"00002|{I + 26.0}|lettura"


async def test_controllo_niente_in_viaggio_dopo_il_tasto(hass: HomeAssistant, freezer) -> None:
    """Niente in viaggio dopo il tasto 1: vale ancora Q6A-4, la Velocità 1 letta a 28,0 è una scelta (come prima)."""
    dopo = _sequenza(hass, freezer, [*PRIMA, ("lettura", 26.0, 2), ("lettura", 28.0, 1)])
    assert dopo[-1][SCELTA] == f"00001|{I + 28.0}|lettura"


async def test_controllo_caso_di_q6a(hass: HomeAssistant, freezer) -> None:
    """Il caso del giro Q6a (``T4|CO2|s3|a2|L0.5|press|0|24.0|card_u|0|25.9|press|3|27.1|press|0|29.0``), senza niente in
    viaggio dopo il tasto 0: la Velocità 0 letta a 34,0 resta una scelta."""
    dopo = _sequenza(hass, freezer, [("lettura", 0.0, 3), ("tasto", 26.0, 0), ("lettura", 26.04, 0), ("lettura", 29.0, 3),
                                     ("lettura", 34.0, 0)])
    assert dopo[-1][SCELTA] == f"00000|{I + 34.0}|lettura"


# Quattro scelte Q7 (FQ2): variabile «tasto_mai_letto» dei Comandi in Viaggio. Un tasto con la sua velocità letta solo
# nello stesso decimo dell'invio (le due ore sono arrotondate al decimo: la lettura può essere di poco prima) è mai letto
# dopo l'invio e resta in viaggio in dubbio quando un tasto mandato dopo spiega la lettura di un'altra velocità. Caso
# (gemelli FQ del giro Q7a): ``X|PDR|s0|a2|L3.7|press|1|20.0|card_u|1|24.0|press|3|24.3|card_u|3|25.5``: la Velocità 1
# dall'App letta a 23,95 (annotata alle 24,0), il tasto 1 alle 24,0, la Velocità 3 dall'App letta a 26,0 presa per
# l'arrivo del tasto 3 delle 25,5 (QC13 B), l'arrivo del tasto 1 letto a 28,0 era una scelta nuova e a fine allerta
# tornava la Velocità 1 (atteso 3).
FQ2 = [("lettura", 0.0, 0), ("lettura", 23.95, 1), ("tasto", 24.0, 1), ("tasto", 25.5, 3), ("lettura", 26.0, 3),
       ("comando", 26.0, 0)]


async def test_rilievo_tasto_letto_solo_nello_stesso_decimo_resta_in_viaggio(hass: HomeAssistant, freezer) -> None:
    """Dopo la lettura della Velocità 3 il tasto 1 resta in viaggio in dubbio (c8edf66: uscito, già letto)."""
    dopo = _sequenza(hass, freezer, FQ2)
    assert f"|1@{I + 24.0}@" in dopo[-1]["input_text.vmc_master_comandi_in_viaggio"]


async def test_rilievo_arrivo_del_tasto_letto_solo_nello_stesso_decimo(hass: HomeAssistant, freezer) -> None:
    """La Velocità 1 letta a 28,0 è l'arrivo del tasto 1: l'Ultima Scelta resta il tasto 3 (c8edf66: «00001 ...
    lettura», una scelta nuova)."""
    dopo = _sequenza(hass, freezer, [*FQ2, ("lettura", 28.0, 1)])
    assert dopo[-1][SCELTA] == f"00003|{I + 25.5}|scheda"


async def test_controllo_tasto_letto_dopo_l_invio(hass: HomeAssistant, freezer) -> None:
    """La Velocità 1 letta dopo l'invio (24,2): il tasto 1 non è mai letto, esce alla lettura della Velocità 3 e la
    Velocità 1 letta a 28,0 è una scelta (come prima)."""
    eventi = [("lettura", 24.2, 1) if e == ("lettura", 23.95, 1) else e for e in FQ2]
    eventi = [eventi[0], eventi[2], eventi[1], *eventi[3:]]
    dopo = _sequenza(hass, freezer, [*eventi, ("lettura", 28.0, 1)])
    assert dopo[-1][SCELTA] == f"00001|{I + 28.0}|lettura"
