"""Quattro scelte Q5a (Q5A-6): il Registro Comandi e Scelte, variabile «troppo_presto», con il tempo della VMC misurato
su un tasto della finestra Telecomando (la «t»).

Caso: ``T4|CO2|s3|a2|L0.5|card_u|0|24.0|press|1|24.5|card_u|6|25.6|press|0|30.1``. Tempo 3,3 s con la «t» misurato
sul tasto 6 letto tardi (vero 0,5), comando 1 del Rimando a 29,0 letto 1,0 s dopo: prima era «troppo presto» (meno del
tempo meno 1 secondo), il comando restava in viaggio, il tasto 0 più vecchio restava in dubbio e la Velocità 0 dall'App
letta a 31,0 era presa per il suo arrivo (finale 1, atteso 0). Il tempo con la «t» vale come non noto (regola F3-E) e può
essere troppo lungo anche per un comando dell'automazione.
"""

from __future__ import annotations

from homeassistant.core import HomeAssistant

from .test_v10313_registro import IN_VIAGGIO, INIZIO, SCELTA, _sequenza

I = INIZIO
PRIMA = [("lettura", 0.0, 3), ("tasto", 24.0, 0), ("tasto", 25.6, 6), ("lettura", 26.0, 1), ("lettura", 29.0, 6)]


async def test_rilievo_comando_letto_presto_con_la_t(hass: HomeAssistant, freezer) -> None:
    """Il comando 1 letto 1,0 s dopo l'invio è arrivato: tempo 1,0 senza la «t» (80543a3: il comando restava in
    viaggio, «3.4t») e la Velocità 0 letta dopo è una scelta (80543a3: presa per l'arrivo del tasto 0, «00001»)."""
    dopo = _sequenza(hass, freezer, [*PRIMA, ("comando", 29.5, 1), ("lettura", 30.5, 1), ("lettura", 31.5, 0)])
    assert dopo[-2][IN_VIAGGIO].split("|")[0] == "1.0"
    assert dopo[-1][SCELTA] == f"00000|{I + 31.5}|lettura"


async def test_controllo_tempo_noto_troppo_presto(hass: HomeAssistant, freezer) -> None:
    """Con un tempo noto senza la «t» (4,0 s, misurato su un comando) il comando letto 1,0 s dopo resta in viaggio
    (G1b, come prima)."""
    dopo = _sequenza(hass, freezer, [("lettura", 0.0, 3), ("comando", 10.0, 2), ("lettura", 14.0, 2),
                                     ("comando", 20.0, 1), ("lettura", 21.0, 1)])
    assert dopo[-1][IN_VIAGGIO] == f"4.0|1@{I + 20.0}@"
