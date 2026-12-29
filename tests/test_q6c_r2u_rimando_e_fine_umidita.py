"""Quattro scelte Q6c (Q6C-10, regressione del rilievo R2-U della 10.3.14 portata dalla correzione Q5b FA): Rimando
della Scelta, passo «Velocità dell'allerta ... scelta nell'attesa della fine allerta -> niente da rimandare».

Dalla quattro scelte Q5 (FA, 28309b8) la velocità di avvio dell'Umidità partita da Velocità 0, scelta nell'attesa della
fine con un comando dell'automazione di un'altra velocità ancora in viaggio, si rimanda quando il comando è arrivato
(Foglio Logiche A27 N.B. «UNA VELOCITA' SCELTA MENTRE UN COMANDO DELL'AUTOMAZIONE E' ANCORA IN VIAGGIO VERSO LA VMC NON
VIENE CANCELLATA: QUANDO IL COMANDO E' ARRIVATO LA SCELTA VIENE RIMANDATA»). Ma con la scelta vicina alla fine
dell'Umidità l'attesa dell'arrivo (8 secondi dall'ultimo invio) finisce con o dopo il ripristino di fine Umidità, e il
rimando partiva con o dopo il ripristino: la VMC finiva alla velocità di avvio invece che alla velocità memorizzata, il
difetto del rilievo R2-U che la 10.3.14 aveva corretto (Foglio Logiche A21 «LA STESSA VELOCITA' DI AVVIO NON CAMBIA
NULLA, ANCHE SUBITO DOPO UN'ALTRA SCELTA: QUELLA VIENE MEMORIZZATA LO STESSO; ANCHE DOPO CHE UN'ALTRA VELOCITA' E' STATA
MEMORIZZATA: A FINE UMIDITA' RESTA LA VELOCITA' MEMORIZZATA»). Casi del simulatore, giusti su 80543a3 e sbagliati su
e658bfc e fa35a8f: X|UMID|s0|a1|L3.7|press|2|70.0|press|1|79.0 (copia della memoria 2 mandata a 77,95, Velocità 1 dall'App
a 79,0, rimando a 86,0 con il ripristino: finale 1, atteso 2) e X|UMID|s0|a1|L0.5|press|2|80.0|press|1|84.0 (Velocità 1
letta a 86,0 con il ripristino 2 in viaggio: rimando a 94,0, finale 1, atteso 2).

Correzione: si rimanda solo se l'attesa dell'arrivo finisce almeno 1 secondo prima della fine dell'Umidità (rientro del
sensore più il suo TIMING, 28 secondi); altrimenti decide il ripristino. Le prove «rilievo» falliscono su fa35a8f e
passano dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

import pytest
from homeassistant.core import HomeAssistant

from tests.test_v10314_rimando_avvio import _rimanda


@pytest.mark.parametrize(("nome", "argomenti"), [
    # scelta 2 s fa, Umidità rientrata 26 s fa (fine fra 2 s), copia 2 mandata 3 s fa: l'attesa finisce fra 5 s
    ("copia in viaggio, attesa oltre la fine", {"rientrata": -26, "in_viaggio": (2,), "invio": -3}),
    # la Velocità 1 dall'App letta con il ripristino di fine Umidità (Velocità 2) mandato nello stesso decimo
    ("ripristino di fine Umidità in viaggio", {"rientrata": -28, "scelta": 0, "in_viaggio": (2,), "invio": 0}),
    # attesa che finisce esattamente 1 s prima della fine (fine fra 6 s, invio 3 s fa: attesa fino a fra 5 s)
    ("bordo: 1 s prima della fine", {"rientrata": -22, "in_viaggio": (2,), "invio": -3}),
])
async def test_rilievo_velocita_di_avvio_con_rimando_non_prima_della_fine(hass: HomeAssistant, nome: str,
                                                                        argomenti: dict) -> None:
    """Il rimando partirebbe con o dopo il ripristino di fine Umidità: niente da rimandare (fa35a8f: si rimandava)."""
    assert _rimanda(hass, avvio="Velocità 1", codice="00001", **argomenti) is False, nome


@pytest.mark.parametrize(("nome", "argomenti"), [
    # Q5b FA: fine fra 8 s, copia mandata 3 s fa: l'attesa finisce 3 s prima della fine
    ("copia in viaggio, attesa prima della fine", {"rientrata": -20, "in_viaggio": (2,), "invio": -3}),
    # bordo: l'attesa finisce 1,1 s prima della fine (fine fra 6,1 s)
    ("bordo: 1,1 s prima della fine", {"rientrata": -21.9, "in_viaggio": (2,), "invio": -3}),
    # copia mandata subito dopo il rientro, scelta 1 s dopo: la fine è lontana
    ("scelta appena dopo il rientro", {"rientrata": -3, "scelta": -1, "in_viaggio": (6,), "invio": -2}),
])
async def test_controllo_velocita_di_avvio_con_rimando_prima_della_fine(hass: HomeAssistant, nome: str,
                                                                       argomenti: dict) -> None:
    """Il rimando parte prima della fine dell'Umidità: la scelta si rimanda (Q5b FA, come prima)."""
    assert _rimanda(hass, avvio="Velocità 1", codice="00001", **argomenti) is True, nome


async def test_controllo_senza_comandi_in_viaggio(hass: HomeAssistant) -> None:
    """Senza comandi in viaggio la regola R2-U resta: niente da rimandare (come prima)."""
    assert _rimanda(hass, avvio="Velocità 1", codice="00001", rientrata=-26) is False
