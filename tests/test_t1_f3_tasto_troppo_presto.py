"""Tre scelte T1 (f3, gruppo C1 di g1-umid): tasto della finestra Telecomando in viaggio letto troppo presto.

Foglio Logiche A27 N.B. «UNA VELOCITA' SCELTA DALL'APP AIR GUARD O DAL TELECOMANDO DELLA VMC CONTA DAL MOMENTO IN CUI E'
SCELTA, ANCHE SE HOME ASSISTANT LA LEGGE DOPO»; QC13 = B (proposta): la scelta dall'App uguale a un tasto ancora in
viaggio può andare persa, come la stessa velocità di un comando dell'automazione ancora in viaggio.

Caso T|UMID|s0|a6|L3.7|card_u|0|44.0|card_u|1|45.5|press|1|47.1: latenza nota 4,0 s; tasti 0 a 44,0 s e 1 a 45,5 s;
Velocità 1 dall'App a 47,1 s, letta a 47,5 s, 2,0 s dopo il tasto 1 (meno della latenza meno 1 secondo): il Registro la
prendeva per l'arrivo del tasto 1 e toglieva dal viaggio anche il tasto 0 (latenza 2,0); l'arrivo del tasto 0 a 47,7 s,
letto a 48,0 s, sembrava una scelta nuova dall'App e il Rimando della Scelta la rimandava (atteso 1). Correzione
(variabile ``troppo_presto``): anche un tasto in viaggio letto prima della latenza meno 1 secondo dall'invio resta in
viaggio con quelli mandati prima, come un comando dell'automazione.

Sul codice di cca51da falliscono le prove «rilievo»; passano le prove «controllo».
"""

from __future__ import annotations

import pytest
from homeassistant.core import HomeAssistant

from .test_v10313_registro import IN_VIAGGIO, INIZIO, SCELTA, _scelta, _sequenza

# Umidità con la VMC ferma: comando 6 a 38,0 s letto a 42,0 s (latenza 4,0), tasti 0 e 1
PRIMA = [("lettura", 0.0, 0), ("comando", 38.0, 6), ("lettura", 42.0, 6), ("tasto", 44.0, 0), ("tasto", 45.5, 1)]


@pytest.mark.parametrize(("nome", "eventi", "attesa"), [
    ("App 1 uguale al secondo tasto", [*PRIMA, ("lettura", 47.5, 1), ("lettura", 48.0, 0)], ("00001", "scheda")),
    ("App 3 uguale al secondo tasto", [*PRIMA[:4], ("tasto", 45.5, 3), ("lettura", 47.5, 3), ("lettura", 48.0, 0)],
     ("00003", "scheda")),
])
async def test_rilievo_arrivo_del_primo_tasto_non_e_una_scelta(hass: HomeAssistant, freezer, nome: str,
                                                               eventi: list[tuple], attesa: tuple[str, str]) -> None:
    """La lettura uguale al secondo tasto arrivata troppo presto lascia in viaggio i due tasti: l'arrivo del primo non
    è una scelta e l'ultima scelta resta il secondo tasto (su cca51da l'arrivo del tasto 0 diventava «00000|lettura»)."""
    dopo = _sequenza(hass, freezer, eventi)
    assert _scelta(dopo[-1][SCELTA]) == attesa, nome
    # dopo la lettura troppo presto i due tasti sono ancora in viaggio (in dubbio: «@» in fondo) e la latenza resta 4,0
    assert dopo[-2][IN_VIAGGIO] == f"4.0|0@{INIZIO + 44.0}@|{eventi[4][2]}@{INIZIO + 45.5}@", nome


@pytest.mark.parametrize(("nome", "eventi", "in_viaggio"), [
    # letta più della latenza meno 1 secondo dopo il tasto: è il suo arrivo, come prima (via anche il tasto 0); quattro
    # scelte Q11 (Q11B-1): letta proprio a 3,0 s (la latenza meno 1 secondo) è troppo presto, come prima di quel tempo;
    # PRIMA la prova leggeva a 3,0 s (48,5)
    ("letta dopo 3,1 secondi", [*PRIMA, ("lettura", 48.6, 1)], []),
    # latenza non nota: come prima (QC13 B, il tasto spiega la lettura); tre scelte T2 (r2-C1): il tasto 0 mandato
    # prima e mai letto resta in viaggio in dubbio (prima tolto: il suo arrivo sembrava una scelta dall'App,
    # T|UMID|s3|a6|L3.7|card_u|0|44.0|card_u|1|45.5|press|1|47.1, tests/test_t2_r2_c1_latenza_non_nota.py)
    ("latenza non nota", [("lettura", 0.0, 3), ("tasto", 44.0, 0), ("tasto", 45.5, 1), ("lettura", 47.5, 1)],
     [f"0@{INIZIO + 44.0}@"]),
])
async def test_controllo_tasto_eseguito_come_prima(hass: HomeAssistant, freezer, nome: str,
                                                   eventi: list[tuple], in_viaggio: list[str]) -> None:
    dopo = _sequenza(hass, freezer, eventi)
    assert _scelta(dopo[-1][SCELTA]) == ("00001", "scheda"), nome
    assert dopo[-1][IN_VIAGGIO].split("|")[1:] == in_viaggio, nome


async def test_controllo_latenza_misurata_su_un_tasto(hass: HomeAssistant, freezer) -> None:
    """Latenza misurata su un tasto senza una già nota (2,0 s con la «t»: tasto 1 a 24,0 s letto a 26,0 s, VMC da 0,5 s):
    il tasto 3 letto 0,9 s dopo è il suo arrivo, come prima, e la Velocità 1 dall'App letta dopo è una scelta (caso
    T|CO2|s3|a2|L0.5|card_u|1|24.0|card_u|3|34.1|press|1|37.8, giusto su cca51da)."""
    eventi = [("lettura", 0.0, 3), ("tasto", 24.0, 1), ("lettura", 26.0, 1), ("comando", 34.0, 1), ("tasto", 34.1, 3),
              ("lettura", 35.0, 3), ("lettura", 38.0, 1)]
    dopo = _sequenza(hass, freezer, eventi)
    assert dopo[-1][SCELTA] == f"00001|{INIZIO + 38.0}|lettura"
