"""Quattro scelte Q10 (Q10U-5, unione del giro Q10): Registro Comandi e Scelte, variabile «spiegata», parte A della
regola Q9U-1 (già Q9A-6). L'altra velocità letta nell'ultimo secondo prima del tempo noto non nasconde un tasto che
ripete un tasto della sua velocità annotato come scelta (ultima scelta o scelta di prima, «scheda») e mandato meno di
quel tempo prima di lui: la VMC li esegue in ordine, il cambio nascosto prima di quella lettura è l'arrivo del tasto di
prima e il tasto ripetuto è ancora in viaggio (come il modello: l'esecuzione del tasto ripetuto è la prima della sua
velocità dopo l'invio, quella del tasto di prima, e la regola del giro 12 di _scelta_prima_del_tempo non vale).

Regressione dell'unione trovata nella prova prima del commit (sim/pre_q10a):
X|CO2|s0|a2|L4.5|card_u|1|23.0|card_u|1|24.9|press|2|28.5|press|1|33.0 finiva a 1, atteso 0 o 2. Con Q10A-1 (lettura
delle 23,0) e Q10A-4 bis (niente «t» sulla copia del comando 1 delle 18,0) il tempo 5,0 è noto e la parte A prendeva
per eseguito il tasto 1 delle 24,9 con la Velocità 2 dall'App letta 4,1 s dopo: la Velocità 1 letta alle 32,95, suo
arrivo, era una scelta. Giusto sul ramo t11/q9u (tempo 5,1t con la «t» di Q9A-7) e sul ramo t12/q10a (senza la parte A).

Prova «rilievo»: fallisce su 2e449cf (unione rigenerata), passa dopo Q10U-5.
Prova «controllo»: senza il tasto di prima la parte A vale ancora (la Velocità 1 letta dopo è una scelta, come il
modello che con un tasto solo ammette la regola del giro 12); passa su 2e449cf e dopo.
"""

from __future__ import annotations

from homeassistant.core import HomeAssistant

from custom_components.vmc_master.nativa.tabelle import DOMANI

from .test_v10313_registro import INIZIO, SCELTA, _sequenza

I = INIZIO
# le letture ogni secondo dopo la copia del comando delle 22,1 (Velocità 1, senza cambio: solo last_reported)
RAVVICINATE = [("lettura", x, 1) for x in (25.0, 26.0, 27.0, 28.0)]


def _inquinanti(hass: HomeAssistant) -> None:
    """Allerta CO2 in corso (spia accesa): il tasto 1 di nuovo con la VMC già letta a 1 dopo l'ultima scelta non la
    sostituisce (tasto_gia_scelto), che tiene la sua ora, come nel caso della simulazione."""
    for entity_id, stato in (("input_boolean.vmc_master_spia_co2_o_voc", "on"),
                             ("sensor.vmc_master_alert_monitoraggio_co2", "Allerta")):
        hass.states.async_set(entity_id, stato, timestamp=I - 100)
        dominio, nome = entity_id.split(".", 1)
        domani = DOMANI.get(f"{dominio}.{nome.removeprefix('vmc_master_')}")
        if domani and domani not in ("interna", dominio):   # la modalità nativa con un altro dominio
            hass.states.async_set(f"{domani}.{nome}", stato, timestamp=I - 100)


async def test_rilievo_parte_a_non_con_il_tasto_ripetuto(hass: HomeAssistant, freezer) -> None:
    """Comando 1 a 18,0 e la sua copia a 22,1, tasto 1 a 23,0 con la Velocità 1 letta a 23,0 (tempo 5,0 noto, senza
    la «t»), tasto 1 ripetuto a 24,9, Velocità 2 dall'App letta a 29,0 (4,1 s dopo il tasto ripetuto, nell'ultimo
    secondo prima del tempo), Velocità 1 a 33,0: è l'arrivo del tasto ripetuto, l'ultima scelta resta la Velocità 2
    (su 2e449cf era una scelta). Con l'allerta CO2 in corso, come nel caso: il tasto ripetuto non sostituisce
    l'ultima scelta, che resta il tasto delle 23,0 e diventa la scelta di prima con la Velocità 2."""
    _inquinanti(hass)
    dopo = _sequenza(hass, freezer, [("lettura", 0.0, 0), ("comando", 18.0, 1), ("comando", 22.1, 1),
                                     ("tasto", 23.0, 1), ("lettura", 23.0, 1), ("tasto", 24.9, 1)] + RAVVICINATE
                     + [("lettura", 29.0, 2), ("lettura", 33.0, 1)])
    assert dopo[-3][SCELTA] == f"00001|{I + 23.0}|scheda"
    assert dopo[-2][SCELTA] == f"00002|{I + 29.0}|lettura"
    assert dopo[-1][SCELTA] == f"00002|{I + 29.0}|lettura"


async def test_controllo_parte_a_con_un_tasto_solo(hass: HomeAssistant, freezer) -> None:
    """Come sopra senza il tasto 1 delle 23,0: il tasto 1 delle 24,9 non ripete un tasto annotato come scelta, la
    Velocità 2 letta a 29,0 può averlo nascosto (parte A) e la Velocità 1 letta a 33,0 è una scelta."""
    _inquinanti(hass)
    dopo = _sequenza(hass, freezer, [("lettura", 0.0, 0), ("comando", 18.0, 1), ("comando", 22.1, 1),
                                     ("lettura", 23.0, 1), ("tasto", 24.9, 1)] + RAVVICINATE
                     + [("lettura", 29.0, 2), ("lettura", 33.0, 1)])
    assert dopo[-2][SCELTA] == f"00002|{I + 29.0}|lettura"
    assert dopo[-1][SCELTA] == f"00001|{I + 33.0}|lettura"
