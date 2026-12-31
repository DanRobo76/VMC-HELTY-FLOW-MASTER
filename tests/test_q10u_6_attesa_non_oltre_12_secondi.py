"""Quattro scelte Q10 (Q10U-6, unione del giro Q10): rilettura allo scadere di un'attesa (Automazione VMC Master). Ogni
giro del ciclo aspetta una lettura nuova al più 2 s e non oltre i 12 s dall'invio del comando o del tasto aspettato
(«qc5_secondi_al_giro», copia gemella della condizione del ciclo). Foglio 25-12 A27 N.B. «... SE L'ULTIMO COMANDO
MANDATO ALLA VMC NON E' ANCORA STATO ESEGUITO, SI ASPETTA CHE LA VMC LO ESEGUA (MAX 12 SECONDI)».

Regressione di Q10A-6 trovata nel controllo dell'unione (sim/resto1 su 21c4e90), sbagliata anche sul ramo t12/q10a e
giusta su t11/q9u e t12/q10b: X|DELTA|s0|a2|L0.5|press|3|15.0|card_u|2|19.0|card_u|1|20.1|press|2|20.6 (atteso la
VMC a 1 prima del rientro). Con Q10A-6 l'attesa delle 19,0 finisce alle 20,0 (lettura nuova) e l'evento della memoria
del Δ Temp. delle 24,0 aspetta il tasto 1 delle 20,1, nascosto dalla Velocità 2 dall'App delle 20,6, con giri di 2 s:
i 12 s erano superati solo al giro delle 34,0, a Δ Temp. finito, e l'evento non valeva più (sul ramo q10b, con i giri
dalle 27,0, decideva alle 33,0 e mandava la Velocità 1).

Prove «rilievo»: falliscono su 21c4e90 e passano dopo. Prova «controllo»: lontano dai 12 s il giro resta di 2 s,
come prima (su 21c4e90 non c'è la variabile e fallisce anche lei).
"""

from __future__ import annotations

from datetime import datetime, timezone

from homeassistant.core import HomeAssistant
from homeassistant.helpers.template import Template

from .test_q10a_1_6_letture_e_rilettura import _ciclo_della_rilettura

ORA = 1797000000.0
COMANDI = "input_text.vmc_master_ultimi_comandi_automazione"


def _secondi(hass: HomeAssistant, freezer, invio: float) -> float:
    """I secondi del giro con il comando 1 dell'automazione mandato ``invio`` secondi fa (nessun'altra scelta)."""
    freezer.move_to(datetime.fromtimestamp(ORA, timezone.utc))
    c = ["0.0"] * 16
    c[1] = str(ORA - invio)
    hass.states.async_set(COMANDI, "|".join(c))
    testo = _ciclo_della_rilettura()["sequence"][0]["variables"]["qc5_secondi_al_giro"]
    return float(Template(testo, hass).async_render(parse_result=False))


async def test_rilievo_q10u6_giro_con_il_tempo_calcolato() -> None:
    """La variabile del giro e l'attesa con il suo tempo; la variabile è la copia della condizione del ciclo, con i
    secondi che mancano ai 12 s al posto della condizione."""
    ciclo = _ciclo_della_rilettura()
    passi = ciclo["sequence"]
    assert list(passi[0]["variables"]) == ["qc5_codice_al_giro", "qc5_secondi_al_giro"]
    assert passi[1]["timeout"] == "{{ qc5_secondi_al_giro }}"
    condizione = ciclo["while"][0]["value_template"]
    variabile = passi[0]["variables"]["qc5_secondi_al_giro"]
    corpo_c = condizione[:condizione.index("{{ repeat.index <= 6")].split()
    corpo_v = variabile[:variabile.index("{{ ([[(12.05")].split()
    assert corpo_c == corpo_v
    assert "(as_timestamp(now()) - ns.ts) < 12" in condizione


async def test_rilievo_q10u6_non_oltre_12_secondi(hass: HomeAssistant, freezer) -> None:
    """Comando mandato 11 s fa: il giro aspetta 1,05 s (fino a 12,05 s dall'invio), non 2 s; oltre i 12 s 0 s."""
    assert _secondi(hass, freezer, 11.0) == 1.05
    assert _secondi(hass, freezer, 12.5) == 0.0


async def test_controllo_q10u6_giro_di_2_secondi(hass: HomeAssistant, freezer) -> None:
    """Comando mandato 5 s fa (o nessun comando): il giro resta di 2 s, come prima."""
    assert _secondi(hass, freezer, 5.0) == 2.0
    hass.states.async_set(COMANDI, "")
    freezer.move_to(datetime.fromtimestamp(ORA, timezone.utc))
    testo = _ciclo_della_rilettura()["sequence"][0]["variables"]["qc5_secondi_al_giro"]
    assert float(Template(testo, hass).async_render(parse_result=False)) == 2.0
