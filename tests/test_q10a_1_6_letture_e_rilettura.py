"""Quattro scelte Q10 (giro Q10a): Letture Ravvicinate in parallelo (Q10A-1) e rilettura allo scadere di un'attesa che
finisce alla prima lettura nuova (Q10A-6).

Q10A-1 (``T4|UMID|s3|a6|L3.7|card_u|3|44.0|card_u|0|45.2|card_u|1|53.1|press|6|53.4``, finiva a 1, atteso 6, e
``T4|UMID|s3|a6|L3.7|card_u|6|44.0|card_u|1|45.2|card_u|0|53.1|press|6|53.6``): con «restart» il comando delle 52,95
fermava le letture ogni secondo del comando delle 46,2; senza la lettura delle 53,2 Home Assistant vedeva il tasto e la
Velocità 6 dall'App nello stesso ordine dei due comandi (QC7 C). Foglio 25-12 A27 N.B. «DOPO OGNI COMANDO
DELL'AUTOMAZIONE LA VELOCITA' SI LEGGE OGNI SECONDO PER 7 SECONDI»: ogni comando ha le sue 7 letture (``parallel``).

Q10A-6 (``T4|UMID|s0|a6|L0.5|press|1|44.0|card_u|6|46.0|card_u|1|48.0|press|0|50.0``, finiva a 0, atteso 1, e lo
stesso con la Velocità 3): allo scadere della memoria della Velocità 1 (48,0) la rilettura aspettava il tasto 1 premuto
nello stesso istante con un ritardo fisso di 2 s; la Velocità 0 dall'App delle 50,0 era letta prima della rilettura
delle 50,0 e l'evento non era più valido. A27 N.B. «ALLO SCADERE DELL'ATTESA LA VELOCITA' VIENE RILETTA E, SE L'ULTIMO
COMANDO MANDATO ALLA VMC NON E' ANCORA STATO ESEGUITO, SI ASPETTA CHE LA VMC LO ESEGUA (MAX 12 SECONDI). UNA VELOCITA'
SCELTA DOPO LO SCADERE DI UN'ATTESA CONTA PER LA FASE IN CUI E' SCELTA»: ora a ogni giro si aspetta una lettura nuova
(al più 2 s) e si rilegge solo senza; l'evento decide con la lettura che mostra il tasto eseguito.

Le prove «rilievo» falliscono sulla base 5df06b4 e passano dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

from homeassistant.core import HomeAssistant
from homeassistant.helpers.template import Template

from .test_b38 import GREZZA, _auto, _automazione


def _ciclo_della_rilettura() -> dict:
    """Il ciclo della rilettura allo scadere di un'attesa (Automazione VMC Master, prima della guardia «Evento ancora
    valido»)."""
    (rilettura,) = [p for p in _automazione()["actions"]
                    if str(p.get("alias", "")).startswith("Rilettura della velocità allo scadere")]
    (ciclo,) = [p["repeat"] for p in rilettura["then"] if "repeat" in p]
    return ciclo


async def test_rilievo_q10a1_letture_ravvicinate_in_parallelo() -> None:
    """Ogni comando dell'automazione ha le sue 7 letture: un nuovo comando non le ferma (sulla base «restart»)."""
    letture = _auto("VMC Master - Letture Ravvicinate")
    assert letture["mode"] == "parallel"
    assert "un nuovo comando non ferma" in letture["description"]


async def test_controllo_q10a1_sette_letture_ogni_secondo() -> None:
    """Le letture restano 7, una al secondo (come prima)."""
    ciclo = _auto("VMC Master - Letture Ravvicinate")["actions"][-1]["repeat"]
    assert ciclo["sequence"][0]["delay"]["seconds"] == 1
    assert "repeat.index <= 7" in ciclo["while"][0]["value_template"]


async def test_rilievo_q10a6_attesa_di_una_lettura_nuova() -> None:
    """A ogni giro la velocità letta, l'attesa di una lettura nuova al più 2 s e la rilettura solo senza una lettura
    nuova (sulla base un ritardo fisso di 2 s e sempre la rilettura)."""
    passi = _ciclo_della_rilettura()["sequence"]
    # Quattro scelte Q10 (Q10U-6, unione del giro Q10): con la velocità al giro anche i secondi del giro (al più 2 e non
    # oltre i 12 s dall'invio, tests/test_q10u_6_attesa_non_oltre_12_secondi.py); PRIMA solo ["qc5_codice_al_giro"] e
    # un tempo fisso di 2 s
    assert list(passi[0]["variables"]) == ["qc5_codice_al_giro", "qc5_secondi_al_giro"]
    assert "wait_template" in passi[1] and "delay" not in passi[1]
    assert passi[1]["timeout"] == "{{ qc5_secondi_al_giro }}"
    assert passi[1]["continue_on_timeout"] is True
    assert passi[2]["if"][0]["value_template"] == "{{ not wait.completed }}"
    assert passi[2]["then"][0]["action"] == "homeassistant.update_entity"
    assert passi[2]["then"][0]["target"]["entity_id"] == GREZZA


async def test_rilievo_q10a6_fine_dell_attesa(hass: HomeAssistant) -> None:
    """L'attesa finisce con una velocità diversa da quella letta al giro, non con la stessa né senza lettura."""
    passi = _ciclo_della_rilettura()["sequence"]
    al_giro = Template(passi[0]["variables"]["qc5_codice_al_giro"], hass)
    attesa = Template(passi[1]["wait_template"], hass)
    for prima, dopo, finita in (("00006", "00001", True), ("00006", "00006", False), ("00006", "unavailable", False)):
        hass.states.async_set(GREZZA, f"VMGO,{prima},00000" if prima != "unavailable" else prima)
        codice = al_giro.async_render(parse_result=False)
        assert codice == prima
        hass.states.async_set(GREZZA, f"VMGO,{dopo},00000" if dopo != "unavailable" else dopo)
        assert attesa.async_render({"qc5_codice_al_giro": codice}, parse_result=False) == str(finita), (prima, dopo)
