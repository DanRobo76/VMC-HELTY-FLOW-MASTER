"""10.3.15, giro 24 (agente g24-u): Velocità 0 scelta con il comando d'avvio dell'Umidità in viaggio e il Congelamento
sopra (g23-c, rapporto par. 6 e par. 9: 13 casi della gemella Umidità, ``g23c_umid_13.ids``).

Caso guida: ``Q|UMID|CONG|s3|a6|L3.7|press|0|39.0|avvio1e`` (tempi della Classe Q). VMC a Velocità 3, Umidità oltre
soglia a 10 s: comando d'avvio della Velocità 3 (VMC già in moto: la logica Umidità memorizza la velocità in uso) a 38,0
s, eseguito dalla VMC lenta a 41,7 s. Velocità 0 dall'App a 39,0 s, letta a 39,0 s: il comando in viaggio la cancella
(VMC di nuovo a 3, letta a 42,0 s). Il Rimando della Scelta aspetta il comando in viaggio; a 44,0 s parte il
Congelamento (memoria = Velocità 3, la velocità letta) e il Rimando segna la scelta per il Congelamento
(«00000|ORA|lettura|congelamento»), che però non memorizza la Velocità 0 (nessun trigger della sua memoria per la
Velocità 0: la Velocità 0 scelta DURANTE il Congelamento non cambia nulla). A fine Congelamento (74,0 s) il Rimando,
allerta finita senza memoria, rimandava la Velocità 0 nello stesso istante in cui il ripristino di fine Congelamento
mandava la Velocità 3 memorizzata: la VMC eseguiva 3 e poi 0, il ciclo di conferma del ripristino (VMC letta a 0)
ripeteva la Velocità 3 a 78,05 s, la logica Umidità memorizzava la Velocità 3 e a fine Umidità la VMC restava a 3.
Con il rimando un istante dopo il ripristino (scelta letta a x,95 s) o senza Congelamento (Classe A) finiva a 0.

Foglio Logiche A27 N.B. «UNA VELOCITA' SCELTA MENTRE UN COMANDO DELL'AUTOMAZIONE E' ANCORA IN VIAGGIO VERSO LA VMC NON
VIENE CANCELLATA: QUANDO IL COMANDO E' ARRIVATO LA SCELTA VIENE RIMANDATA» (la Velocità 0 è la velocità in uso
all'inizio del Congelamento), C6 «A FINE ALLERTA: RIPRISTINO DELLA VELOCITA' IN USO», G7 «SE LA VMC ERA GIA' IN MOTO:
VELOCITA' 0 MEMORIZZATA» (a fine Umidità Velocità 0).

Correzione (variabile ``scelta_fine_congelamento`` della fine del Congelamento): anche la scelta fatta prima
dell'inizio del Congelamento, segnata dal Rimando per il Congelamento («|congelamento») e non memorizzata, diventa la
memoria del Congelamento: il ripristino la rimette lui (niente velocità di prima nello stesso istante del rimando, niente
ciclo di conferma che la ripete dopo la scelta).

Prove con i passi veri dell'automazione eseguiti da Home Assistant (comandi di velocità finti) e con la variabile resa da
Home Assistant e dal codice tradotto della modalità nativa. Sulla base 9252a04 falliscono le prove con «rilievo» nel nome;
quelle con «controllo» passano prima e dopo.
"""

from __future__ import annotations

import pytest
from homeassistant.core import HomeAssistant

from .test_v10312_rimando import Contesto, TimerDelMotore, _rendi, modelli_nativi
from .test_v10313_osservazioni import _esegui_trigger, _passo
from .test_v10313_registro import SCELTA
from .test_v10315_congelamento_tasto_prima import COMANDO, _fine_congelamento


def _segnata(hass: HomeAssistant, memoria: int, codice: int, anticipo: float, segno: str, fonte: str = "lettura",
             **letture: float) -> dict[str, str]:
    """Fine Congelamento (aiuto di ``test_v10315_congelamento_tasto_prima``) con l'Ultima Scelta «CODICE|ORA|FONTE|SEGNO»
    (``anticipo`` secondi prima dell'inizio; negativo: dopo)."""
    stati = _fine_congelamento(hass, memoria, codice, anticipo, fonte, **letture)
    if segno:
        stati[SCELTA] = stati[SCELTA] + "|" + segno
    return stati


@pytest.mark.parametrize(("memoria", "codice", "anticipo", "fonte", "letture"), [
    # Q|UMID|CONG|s3|a6|L3.7|press|0|39.0|avvio1e: App 5 s prima dell'inizio, letta, poi la Velocità 3 del comando d'avvio
    # dell'Umidità letta 2 s prima dell'inizio
    (3, 0, 5.0, "lettura", {"v3": -2.0}),
    # Q|UMID|CONG|s3|a6|L0.5|card_u|0|38.0|avvio1e: tasto della finestra Telecomando 6 s prima, letto a 3 (VMC già
    # tornata alla velocità del comando d'avvio dello stesso istante)
    (3, 0, 6.0, "scheda", {"v3": -1.0}),
    # Inquinanti o Umidità partiti da Velocità 0 (memoria del Congelamento = la loro velocità): Velocità 0 segnata
    (1, 0, 4.0, "lettura", {"v1": -1.0}),
    (6, 0, 4.0, "lettura", {"v6": -1.0}),
])
async def test_rilievo_velocita_0_segnata_per_il_congelamento(hass: HomeAssistant, memoria: int, codice: int,
                                                              anticipo: float, fonte: str,
                                                              letture: dict[str, float]) -> None:
    """A fine Congelamento il ripristino manda la Velocità 0 segnata (sulla base: la velocità memorizzata)."""
    stati = _segnata(hass, memoria, codice, anticipo, "congelamento", fonte, **letture)
    assert (await _esegui_trigger(hass, "Congelamento OFF", stati))[:1] == [COMANDO[codice]]


@pytest.mark.parametrize(("nome", "memoria", "codice", "anticipo", "segno", "fonte", "letture", "atteso"), [
    # segno già tolto («memorizzata»: l'allerta l'ha memorizzata, o il Rimando l'ha già chiusa): la memoria
    ("segno_tolto", 3, 0, 5.0, "memorizzata", "lettura", {"v3": -2.0}, 3),
    # scelta senza segno (nessun comando in viaggio): la memoria
    ("senza_segno", 3, 0, 5.0, "", "lettura", {"v3": -2.0}, 3),
    # scelta segnata per un'altra allerta (Δ Temp.): la memoria del Congelamento
    ("segnata_per_il_delta", 3, 0, 5.0, "delta", "lettura", {"v3": -2.0}, 3),
    # Velocità 0 scelta durante il Congelamento: non cambia nulla (regola di prima; non viene segnata)
    ("zero_durante", 3, 0, -3.0, "", "lettura", {}, 3),
    # velocità segnata uguale alla memoria: la memoria
    ("uguale_alla_memoria", 3, 3, 5.0, "congelamento", "lettura", {"v3": -2.0}, 3),
    # velocità diversa da 0 segnata e già memorizzata dal Congelamento (il suo trigger la memorizza subito)
    ("segnata_memorizzata", 4, 4, 5.0, "congelamento", "lettura", {"v3": -6.0, "v4": -4.0}, 4),
])
async def test_controllo_fine_congelamento(hass: HomeAssistant, nome: str, memoria: int, codice: int, anticipo: float,
                                           segno: str, fonte: str, letture: dict[str, float], atteso: int) -> None:
    stati = _segnata(hass, memoria, codice, anticipo, segno, fonte, **letture)
    assert (await _esegui_trigger(hass, "Congelamento OFF", stati))[:1] == [COMANDO[atteso]], nome


@pytest.mark.parametrize(("caso", "atteso"), [
    ("rilievo_app", "0"), ("rilievo_tasto", "0"), ("controllo_segno_tolto", ""), ("controllo_senza_segno", ""),
    ("controllo_zero_durante", ""), ("controllo_uguale_alla_memoria", "")])
async def test_modello_uguale_nel_motore_nativo(hass: HomeAssistant, caso: str, atteso: str) -> None:
    """La variabile ``scelta_fine_congelamento`` resa da Home Assistant e dal codice tradotto della modalità nativa
    (sulla base i due «rilievo» danno «»)."""
    tabella = {"rilievo_app": (3, 0, 5.0, "congelamento", "lettura", {"v3": -2.0}),
               "rilievo_tasto": (3, 0, 6.0, "congelamento", "scheda", {"v3": -1.0}),
               "controllo_segno_tolto": (3, 0, 5.0, "memorizzata", "lettura", {"v3": -2.0}),
               "controllo_senza_segno": (3, 0, 5.0, "", "lettura", {"v3": -2.0}),
               "controllo_zero_durante": (3, 0, -3.0, "", "lettura", {}),
               "controllo_uguale_alla_memoria": (3, 3, 5.0, "congelamento", "lettura", {"v3": -2.0})}
    memoria, codice, anticipo, segno, fonte, letture = tabella[caso]
    stati = _segnata(hass, memoria, codice, anticipo, segno, fonte, **letture)
    for entita, stato in stati.items():
        hass.states.async_set(entita, stato)
        if entita.startswith("input_boolean."):
            hass.states.async_set(entita.replace("input_boolean.", "binary_sensor."), stato)
    testo = _passo("Ultima Scelta di Velocità dell'Utente registrata dopo l'inizio del Congelamento")["variables"][
        "scelta_fine_congelamento"]
    assert _rendi(hass, testo, {}).strip() == atteso
    (funzione,) = [f for f in vars(modelli_nativi).values() if (getattr(f, "sorgente", None) or "").strip() == testo.strip()]
    contesto = Contesto(hass)
    contesto.timer = TimerDelMotore(contesto, {})
    try:
        assert funzione(contesto, {}).strip() == atteso
    finally:
        contesto.timer.ferma()


def test_rilievo_testo_del_passo() -> None:
    """La frase del giro 24 nella descrizione del passo; nessun entity_id."""
    passo = _passo("Ultima Scelta di Velocità dell'Utente registrata dopo l'inizio del Congelamento")
    assert "s[3] == 'congelamento'" in passo["variables"]["scelta_fine_congelamento"]
    alias = " ".join(passo["alias"].split())
    assert "segnata dal Rimando della Scelta per il Congelamento e non ancora memorizzata" in alias
    assert "input_boolean." not in alias and "vmc_master_" not in alias and " master" not in alias
