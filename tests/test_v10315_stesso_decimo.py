"""10.3.15, giro 1 del controllo completo (gruppo g1-pic): scelte nello stesso istante (o nello stesso decimo di
secondo) di un comando dell'automazione o del rientro di un'allerta.

1. Codice - Inquinanti partiti da Velocità 0, tasto Velocità 1 della finestra Telecomando nello stesso decimo del
   rientro (A|CO2|s0|a2|L0.5|card_u|1|42.0, A|VOC|s0|a2|L3.7|card_u|1|42.0): Foglio Logiche A28 N.B. «UNA VELOCITA'
   SCELTA DURANTE L'ATTESA DELLA RIPRESA (8 SECONDI) RESTA E LA RIPRESA NON AVVIENE» (punto 11 dell'elenco dei punti
   ambigui: «per gli Inquinanti A28 N.B. è chiara: la Velocità 1 resta»). Nella fine degli Inquinanti la variabile
   ``velocita_1_scelta_nell_attesa`` confrontava l'ora del tasto (al decimo) con l'ora esatta del rientro: un tasto
   nello stesso decimo, arrotondato per difetto, risultava prima del rientro e la VMC tornava a Velocità 0. Dalla
   10.3.15 il tasto (fonte scheda) si confronta al decimo, come nella ripartenza degli Inquinanti (punto 7): nello
   stesso decimo del rientro è scelto nell'attesa e resta. La velocità letta dalla VMC (App o telecomando della VMC,
   fonte lettura) si confronta come prima, con l'ora della lettura.
2. Modello (strumenti/verifica_completa/modello.py) - scelta dall'App o dal telecomando della VMC nello stesso istante
   in cui la VMC esegue un comando dell'automazione, dopo il comando nel registro della VMC finta (19 casi, es.
   A|DELTA|s3|a2|L3.7|press|3|17.7): la VMC passa alla velocità del comando e il tasto la riporta subito a quella di
   prima. Il modello guardava la velocità «subito prima dell'istante» (quella di prima del comando) e prevedeva
   «scelta uguale, nessun effetto»; la VMC invece cambia, Home Assistant non lo vede (legge sempre la velocità di
   prima) e la ripetizione del comando non confermato la riporta alla velocità del comando: la scelta è persa come
   ammette A27 N.B. «VA PERSA SOLO ... SE SI SCEGLIE LA VELOCITA' CHE LA VMC HA ANCORA». Ora la velocità al tasto si
   prende nell'ordine del registro.
3. Modello - tasto della velocità dell'allerta 0,1 s prima del ripristino di fine allerta (Δ Temp., Lim. Δ PdR,
   Umidità partita da 0, es. A|DELTA|s4|a2|L0.5|card_u|1|37.9): decisione 7 e A27 N.B. «UN TASTO DELLA FINESTRA
   TELECOMANDO PREMUTO NELLO STESSO ISTANTE IN CUI PARTE IL RIPRISTINO DI FINE ALLERTA INVECE VALE»; lo stesso istante
   è lo stesso decimo dell'orologio di Home Assistant (decisioni 7 e 10) e gli istanti della griglia del controllo
   cadono sul bordo fra due decimi (lo scenario parte a ...,05 s): il tasto 0,1 s prima del ripristino può avere il suo
   stesso decimo. Il modello accetta anche la lettura «nello stesso istante» (vale il tasto, rimandato dopo il
   ripristino) oltre a quella «nell'attesa della fine» (decisione 11, non cambia nulla).

Le prove con «rilievo» nel nome falliscono sul codice unito 6483abf e passano dopo; quelle con «regola» passano su
tutte e due.
"""

from __future__ import annotations

import time

import pytest
from homeassistant.core import HomeAssistant

from tests.test_v10312_rimando import _automazione, _rendi
from tests.test_v10314_rimando_registro import _cerca
from tests.test_v10315_modello_foglio import D, caso, grezzo
from tests.test_v10315_tasto_ripristino import _alle

SCELTA = "input_text.vmc_master_ultima_scelta_utente"
CO2 = "sensor.vmc_master_alert_monitoraggio_co2"
VOC = "sensor.vmc_master_alert_monitoraggio_voc"


# ------------------------------------------------------------------------------------------------ 1. codice
def _velocita_1_scelta_nell_attesa() -> str:
    trovato = _cerca(_automazione()["actions"], lambda d: "velocita_1_scelta_nell_attesa" in d)
    assert trovato is not None
    return str(trovato["velocita_1_scelta_nell_attesa"])


def _nell_attesa(hass: HomeAssistant, *, codice: str, dopo: float, fonte: str = "scheda",
                 rientro: str = "voc") -> bool:
    """Inquinanti rientrati (monitoraggio della CO₂ o del VOC cambiato a un'ora esatta, 0,04 s dopo l'inizio di un
    decimo); Ultima Scelta ``codice`` con l'ora al decimo ``dopo`` secondi dopo quel decimo (0: lo stesso decimo del
    rientro, arrotondato per difetto). Vero = la Velocità 1 è scelta nell'attesa della fine (resta)."""
    decimo = round(round(time.time(), 1) - 100, 1)
    fine = decimo + 0.04
    _alle(hass, CO2 if rientro == "co2" else VOC, "Normale", fine)
    _alle(hass, VOC if rientro == "co2" else CO2, "Normale", fine - 500)
    _alle(hass, SCELTA, f"{codice}|{round(decimo + dopo, 1)}|{fonte}", fine + 0.01)
    return _rendi(hass, _velocita_1_scelta_nell_attesa(), {}).strip().lower() == "true"


@pytest.mark.parametrize("rientro", ["co2", "voc"])
async def test_rilievo_tasto_velocita_1_nello_stesso_decimo_del_rientro_resta(hass: HomeAssistant,
                                                                               rientro: str) -> None:
    """A28 N.B.: il tasto Velocità 1 nello stesso decimo del rientro degli Inquinanti è scelto nell'attesa (su 6483abf:
    ora del tasto arrotondata per difetto, prima del rientro: la VMC tornava a Velocità 0)."""
    assert _nell_attesa(hass, codice="00001", dopo=0.0, rientro=rientro) is True


@pytest.mark.parametrize(("codice", "dopo", "fonte", "atteso"), [
    ("00001", 0.1, "scheda", True),       # tasto nel decimo dopo il rientro: nell'attesa, come prima
    ("00001", 2.0, "scheda", True),       # tasto 2 s dopo il rientro
    ("00001", -0.1, "scheda", False),     # tasto nel decimo prima del rientro: durante l'allerta (Q4), come prima
    ("00001", 0.0, "lettura", False),     # velocità letta dalla VMC nello stesso decimo: ora della lettura, come prima
    ("00001", 0.1, "lettura", True),      # letta dopo il rientro
    ("00003", 0.0, "scheda", False),      # altre velocità: non è la Velocità 1 (hanno la loro regola)
])
async def test_regola_velocita_1_nell_attesa_come_prima(hass: HomeAssistant, codice: str, dopo: float, fonte: str,
                                                        atteso: bool) -> None:
    """Fuori dallo stesso decimo, o con la velocità letta dalla VMC, il confronto è quello di prima."""
    assert _nell_attesa(hass, codice=codice, dopo=dopo, fonte=fonte) is atteso


# ------------------------------------------------------------------------------------------------ 2-3. modello
RIGHE = [
    # (prova, caso, azioni del grezzo costruito a mano, esito atteso)
    ("rilievo", "A27 N.B.: tasto dell'App nello stesso istante in cui la VMC esegue il comando d'avvio del Δ Temp., "
     "dopo il comando: la VMC torna a 3, Home Assistant non lo vede, la ripetizione la riporta a 1 (scelta persa)",
     ("DELTA", 3, "press", 3, 17.7, 3.7),
     [("ha", 14.0, 1), ("press", 17.7, 3), ("ha", 18.05, 1), ("ha", 26.05, 1), ("ha", 38.0, 3)], "giusto"),
    ("rilievo", "A27 N.B.: lo stesso con il ripristino di fine Congelamento",
     ("CONG", 1, "press", 0, 26.5),
     [("ha", 10.0, 0), ("ha", 26.0, 1), ("press", 26.5, 0), ("ha", 30.05, 1)], "giusto"),
    ("rilievo", "A27 N.B.: lo stesso con il comando di fine Inquinanti (VMC partita da 0)",
     ("VOC", 0, "press", 1, 50.5),
     [("ha", 18.0, 1), ("ha", 26.95, 1), ("ha", 50.0, 0), ("press", 50.5, 1), ("ha", 54.05, 0)], "giusto"),
    ("regola", "A27 N.B.: velocita' che la VMC ha davvero ancora (nessun comando nello stesso istante): nessun effetto",
     ("DELTA", 3, "press", 1, 20.0), [("ha", 14.0, 1), ("press", 20.0, 1), ("ha", 38.0, 3)], "giusto"),
    ("regola", "A27 N.B.: scelta letta e poi persa senza motivo (la VMC torna alla velocita' del Δ Temp. dopo 0,5 s "
     "senza un comando): resta sbagliato",
     ("DELTA", 3, "press", 3, 17.7, 3.7),
     [("ha", 14.0, 1), ("press", 17.7, 3), ("ha", 38.0, 3), ("ha", 39.0, 1)], "sbagliato"),
    ("rilievo", "decisione 7: tasto Velocita' 1 0,1 s prima del ripristino del Δ Temp. (stesso decimo): vale, "
     "rimandato dopo l'arrivo del ripristino",
     ("DELTA", 4, "card_u", 1, 37.9), [("ha", 14.0, 1), ("card", 37.9, 1), ("ha", 38.0, 4), ("ha", 46.9, 1)],
     "giusto"),
    ("rilievo", "decisione 7: lo stesso con il Lim. Δ PdR e la Velocita' 0",
     ("PDR", 2, "card_u", 0, 73.9), [("ha", 26.0, 0), ("card", 73.9, 0), ("ha", 74.0, 2), ("ha", 82.9, 0)],
     "giusto"),
    ("regola", "decisione 11: tasto Velocita' 1 0,1 s prima del ripristino, nell'attesa: non cambia nulla",
     ("DELTA", 4, "card_u", 1, 37.9), [("ha", 14.0, 1), ("card", 37.9, 1), ("ha", 38.0, 4)], "giusto"),
    ("regola", "decisione 11: tasto Velocita' 1 0,2 s prima del ripristino: nell'attesa, non cambia nulla",
     ("DELTA", 4, "card_u", 1, 37.8), [("ha", 14.0, 1), ("card", 37.8, 1), ("ha", 38.0, 4)], "giusto"),
    ("regola", "decisione 11: tasto 0,2 s prima del ripristino rimandato come se fosse nello stesso istante: sbagliato",
     ("DELTA", 4, "card_u", 1, 37.8), [("ha", 14.0, 1), ("card", 37.8, 1), ("ha", 38.0, 4), ("ha", 46.8, 1)],
     "sbagliato"),
]


@pytest.mark.parametrize(("prova", "cella", "c", "azioni", "atteso"), RIGHE,
                         ids=[f"{r[0]}-{i}" for i, r in enumerate(RIGHE)])
def test_modello(prova: str, cella: str, c: tuple, azioni: list, atteso: str) -> None:
    k = caso(*c)
    v = D.valuta(k, grezzo(k["s0"], k["L"], azioni, k["end"]))
    assert v["esito"] == atteso, (prova, cella, v["motivi"])
