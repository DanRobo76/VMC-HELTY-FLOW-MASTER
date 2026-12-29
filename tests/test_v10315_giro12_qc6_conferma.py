"""10.3.15, giro 12 del controllo completo (agente g12-c): Classe C fuori dalla QC5.

QC6 dopo la memoria degli Inquinanti (25 casi, per esempio C|CO2|s0|a2|L0.5|card_u|0|41.0|card_u|1|41.2 e
C|CO2|s0|a2|L3.7|card_u|6|41.0|card_u|1|41.5): Inquinanti partiti da Velocità 0, memoria della Velocità 1 dell'avvio già
scattata, tasto di un'altra velocità (anche la Velocità 0) e subito dopo tasto Velocità 1, eseguiti dalla VMC fra due
letture: la lettura resta Velocità 1, nessuna memoria scatta e a fine allerta tornava la Velocità 0. Ora la variabile
``tasto_mai_letto_inquinanti`` tiene anche il tasto della Velocità 1 quando fra i comandi in viaggio c'è un tasto di
un'altra velocità premuto dopo la memoria (e dopo l'ultimo passaggio letto), mai letto e non comando dell'automazione
(lo stesso controllo della variabile ``qc6_velocita_1_cambiata``, Punto QC6 scelta A) [Foglio Logiche E6].

Cicli di conferma delle allerte che impongono la velocità (Congelamento e Lim. Δ PdR: Velocità 0; Δ Temp.: Velocità 1):
la scelta dell'utente fatta dopo il comando fermava il ciclo anche quando era la velocità dell'allerta (C|CONG|s3|a2|
L0.5|card_u|0|10.5|press|3|11.0: tasto 0 e subito dopo Velocità 3 dall'App, eseguiti fra due letture: la lettura resta
3, il ciclo si fermava per il tasto 0 e la VMC restava a 3 per tutto il Congelamento). Foglio Logiche C6 e F6 «SE SI
SCEGLIE VELOCITA' 0 NON CAMBIA NULLA (VMC GIA' FERMA)», D6 «SCEGLIERE VELOCITA' 1 NON CAMBIA LA MEMORIA»: la scelta della
velocità dell'allerta non ferma più il ciclo (come la scelta della velocità che l'allerta ha appena memorizzato).

Prove con i modelli resi da Home Assistant e dal codice tradotto della modalità nativa (devono dare lo stesso
risultato). Sulla base cfce72d le prove «rilievo» falliscono, le prove «controllo» passano.
"""

from __future__ import annotations

import re
import time

import pytest
from homeassistant.core import HomeAssistant

from .test_b35_allerte import PARTENZA, SPIA_CO2, V1_PDR
from .test_v10312_rimando import _rendi
from .test_v10313_osservazioni import _automazione, _comuni, _esegui_trigger, _letture, _passo

LETTURE = "input_text.vmc_master_ultime_letture_velocita"
COMANDI = "input_text.vmc_master_ultimi_comandi_automazione"
SCELTA = "input_text.vmc_master_ultima_scelta_utente"
IN_VIAGGIO = "input_text.vmc_master_comandi_in_viaggio"
LETTURA = "sensor.vmc_master_status_ventola_lettura_codice_interpretato"


def _metti(hass: HomeAssistant, entita: str, stato: str, ora: float | None = None) -> None:
    hass.states.async_set(entita, stato, timestamp=ora)
    if entita.startswith("input_boolean."):
        # la modalità nativa legge le spie come binary_sensor (stesso nome)
        hass.states.async_set(entita.replace("input_boolean.", "binary_sensor."), stato, timestamp=ora)


# ------------------------------------------------------------------------------------------------ QC6 dopo la memoria
def _stati_qc6(adesso: float, tasto: float, prima: str, letture: dict[str, float],
               comandi: dict[str, float]) -> dict[str, str]:
    """Fine Inquinanti (rientro adesso) partiti da Velocità 0 60 s fa (memoria della ripresa a Velocità 0 accesa allora,
    comando d'avvio della Velocità 1 50 s fa, letto subito), VMC letta a Velocità 1; tasto Velocità 1 premuto ``tasto``
    s dopo il rientro; ``prima`` = gli altri comandi in viaggio («codice@ora relativa»)."""
    viaggio = "0.5"
    for e in (prima.split("|") if prima else []) + [f"1@{tasto}"]:
        codice, ora = e.split("@")
        viaggio += f"|{codice}@{round(adesso + float(ora), 1)}"
    return {**_comuni("Velocità 1"), SPIA_CO2: "on", PARTENZA: "on", V1_PDR: "on",
            SCELTA: f"00001|{round(adesso + tasto, 1)}|scheda",
            LETTURE: _letture(**{k: round(adesso + v, 1) for k, v in letture.items()}),
            COMANDI: _letture(**{k: round(adesso + v, 1) for k, v in comandi.items()}),
            IN_VIAGGIO: viaggio}


CASI_QC6 = {
    # rilievo: tasto 0 a -1,0 s e tasto 1 a -0,8 s, mai letti (la lettura resta Velocità 1, letta a -49,5 s)
    "tasto_0_poi_1": (-0.8, "0@-1.0", {"v0": -200.0, "v1": -49.5}, {"v1": -50.0}, "1"),
    # rilievo: lo stesso con il tasto della Notturna
    "tasto_6_poi_1": (-0.5, "6@-1.0", {"v0": -200.0, "v1": -49.5}, {"v1": -50.0}, "1"),
    # controllo: il tasto 0 è stato letto dopo l'invio (la VMC è passata a 0: la memoria lo gestisce)
    "tasto_letto": (-0.8, "0@-1.0", {"v0": -0.5, "v1": -49.5}, {"v1": -50.0}, ""),
    # controllo: nessun altro tasto, VMC già a Velocità 1: non cambia nulla (come prima)
    "solo_tasto_1": (-0.8, "", {"v0": -200.0, "v1": -49.5}, {"v1": -50.0}, ""),
    # controllo: l'altro comando in viaggio è un comando dell'automazione (non un tasto)
    "comando_automazione": (-0.8, "0@-1.0", {"v0": -200.0, "v1": -49.5}, {"v0": -1.0, "v1": -50.0}, ""),
    # controllo: l'altro tasto è più vecchio dell'ultimo passaggio letto
    "tasto_vecchio": (-0.8, "0@-55.0", {"v0": -200.0, "v1": -49.5}, {"v1": -50.0}, ""),
}


@pytest.mark.parametrize("caso", list(CASI_QC6))
async def test_qc6_dopo_la_memoria_variabile(hass: HomeAssistant, caso: str) -> None:
    tasto, prima, letture, comandi, atteso = CASI_QC6[caso]
    adesso = time.time()
    _metti(hass, PARTENZA, "on", adesso - 60)
    for entita, stato in _stati_qc6(adesso, tasto, prima, letture, comandi).items():
        _metti(hass, entita, stato)
    passo = _passo("Tasto della finestra Telecomando premuto durante l'allerta Inquinanti")
    assert _rendi(hass, passo["variables"]["tasto_mai_letto_inquinanti"], {}).strip() == atteso, caso


async def test_qc6_dopo_la_memoria_controllo_nell_attesa(hass: HomeAssistant) -> None:
    """Controllo (anche su cfce72d): tasto 1 premuto nell'attesa della fine (rientro 2 s prima): lo tiene già il passo
    della velocità scelta nell'attesa, senza un comando (con il caso nuovo il ripristino la rimandava con la VMC già a
    Velocità 1: comando ridondante)."""
    adesso = time.time()
    _metti(hass, PARTENZA, "on", adesso - 60)
    for allerta in ("sensor.vmc_master_alert_monitoraggio_co2", "sensor.vmc_master_alert_monitoraggio_voc"):
        _metti(hass, allerta, "Nessuna Allerta", adesso - 2.0)
    tasto, prima, letture, comandi, _ = CASI_QC6["tasto_0_poi_1"]
    for entita, stato in _stati_qc6(adesso, tasto, prima, letture, comandi).items():
        _metti(hass, entita, stato)
    passo = _passo("Tasto della finestra Telecomando premuto durante l'allerta Inquinanti")
    assert _rendi(hass, passo["variables"]["tasto_mai_letto_inquinanti"], {}).strip() == ""


async def test_qc6_dopo_la_memoria_fine_allerta(hass: HomeAssistant) -> None:
    """Rilievo: il tasto Velocità 1 diventa la memoria degli Inquinanti e a fine allerta non torna la Velocità 0 (su
    cfce72d: comando della Velocità 0, la ripresa a Velocità 0)."""
    adesso = time.time()
    hass.states.async_set(PARTENZA, "on", timestamp=adesso - 60)
    tasto, prima, letture, comandi, _ = CASI_QC6["tasto_0_poi_1"]
    comandi_vmc = await _esegui_trigger(hass, "inquinanti_co2_voc_off",
                                        _stati_qc6(adesso, tasto, prima, letture, comandi))
    assert "vmc_master_velocita_0" not in comandi_vmc
    assert comandi_vmc[:1] in ([], ["vmc_master_velocita_1"])


async def test_qc6_dopo_la_memoria_controllo_fine_allerta(hass: HomeAssistant) -> None:
    """Controllo (anche su cfce72d): senza un altro tasto mai letto a fine allerta torna la Velocità 0."""
    adesso = time.time()
    hass.states.async_set(PARTENZA, "on", timestamp=adesso - 60)
    tasto, prima, letture, comandi, _ = CASI_QC6["solo_tasto_1"]
    comandi_vmc = await _esegui_trigger(hass, "inquinanti_co2_voc_off",
                                        _stati_qc6(adesso, tasto, prima, letture, comandi))
    assert comandi_vmc[:1] == ["vmc_master_velocita_0"]


# ------------------------------------------------------------------------------------------------ cicli di conferma
# quattro scelte Q7 (FZ-C): nel ramo «Velocità 0» del Congelamento la seconda velocità esclusa è
# «arrivo_tasto_prima_dello_zero or '00000'» (anche la velocità letta del tasto arrivato dopo lo 0 non ferma il ciclo)
_ESCLUSE = re.compile(r"split\('\|'\)\[0\] not in \['0000(\d)', (?:arrivo_tasto_prima_dello_zero or )?'0000(\d)'\]\)")


def _cicli_delle_allerte() -> list[str]:
    """I modelli delle condizioni dei cicli di conferma (until e Comando non eseguito) che escludono la scelta della
    velocità memorizzata e della velocità dell'allerta."""
    trovati: list[str] = []

    def visita(nodo) -> None:
        if isinstance(nodo, dict):
            for v in nodo.values():
                visita(v)
        elif isinstance(nodo, list):
            for v in nodo:
                visita(v)
        elif isinstance(nodo, str) and "ora_prima_del_comando" in nodo and _ESCLUSE.search(nodo):
            trovati.append(nodo)

    visita(_automazione()["actions"])
    return trovati


def test_cicli_tutte_le_allerte() -> None:
    """Rilievo: 16 condizioni (8 until + 8 Comando non eseguito) per il Congelamento, 16 per il Δ Temp. e 16 per il
    Lim. Δ PdR; la velocità dell'allerta è la Velocità 0 (Congelamento, Lim. Δ PdR) o 1 (Δ Temp.)."""
    cicli = _cicli_delle_allerte()
    assert len(cicli) == 48
    allerta = [_ESCLUSE.search(t).group(2) for t in cicli]
    assert allerta.count("0") == 32 and allerta.count("1") == 16


@pytest.mark.parametrize("quale", ["allerta", "memorizzata", "altra"])
async def test_cicli_scelta_della_velocita_dell_allerta(hass: HomeAssistant, quale: str) -> None:
    """VMC letta alla velocità di prima del comando (lettura non ancora cambiata), scelta dell'utente fatta 0,5 s dopo
    il comando: la velocità dell'allerta (rilievo) e la velocità memorizzata non fermano il ciclo; un'altra velocità
    sì (controlli: come su cfce72d, dove le condizioni hanno la forma «!= '0000<memorizzata>'» e la prova non le trova)."""
    cicli = _cicli_delle_allerte()
    assert cicli
    adesso = round(time.time(), 1)
    for testo in cicli:
        memorizzata, allerta = _ESCLUSE.search(testo).groups()
        codice = {"allerta": allerta, "memorizzata": memorizzata,
                  "altra": next(c for c in "3602" if c not in (allerta, memorizzata))}[quale]
        hass.states.async_set(LETTURA, "Velocità 3" if memorizzata != "3" else "Velocità 6")
        hass.states.async_set("sensor.vmc_master_status_ventola", "VMGO,00003", timestamp=adesso - 5)
        hass.states.async_set(SCELTA, f"0000{codice}|{adesso + 0.5}|scheda")
        hass.states.async_set("binary_sensor.vmc_master_black_out_rilevato", "off")
        variabili = {"vel_prima_del_comando": "Velocità 3" if memorizzata != "3" else "Velocità 6",
                     "ora_prima_del_comando": adesso, "arrivo_tasto_prima_dello_zero": ""}
        reso = _rendi(hass, testo, variabili).strip()
        ferma = quale == "altra"
        if testo.strip().startswith("{{ not ("):     # condizione del Comando non eseguito: il contrario
            ferma = not ferma
        assert reso == str(ferma), (quale, memorizzata, allerta)
