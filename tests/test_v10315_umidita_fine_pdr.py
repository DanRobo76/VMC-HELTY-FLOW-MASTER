"""10.3.15 giro 5 (g5-qb9, QB9 proposta A): Umidità finita durante il Lim. Δ PdR.

Foglio Logiche F6 «A FINE ALLERTA RIPRISTINO DELLA VELOCITA' - TIMING 16 SECONDI» (la velocità memorizzata all'avvio
del Lim. Δ PdR è quella dell'Umidità), A21 «ARRESTO ... NON SONO PRESENTI ALLERTE» e, come il punto 14 approvato per
Congelamento e Δ Temp. (C6/D6 «SE L'UMIDITA' O IL Lim. Δ PdR SONO FINITI DURANTE L'ALLERTA, PRIMA TORNA LA LORO
VELOCITA' E POI FINISCONO CON LA LORO ATTESA»): con l'Umidità partita da Velocità 0 e finita (sensore rientrato) durante
il Lim. Δ PdR, a fine Lim. Δ PdR prima torna la velocità dell'Umidità e poi l'Umidità finisce con la sua attesa (28 s)
e il suo arresto. Fino a f749c8c i 7 ripristini di fine Lim. Δ PdR senza Inquinanti avevano in testa il ramo della
b25 «Umidità partita da Velocità 0 e già finita mentre il PdR teneva ferma la VMC -> nessun ripristino»: la VMC restava
ferma (controllo completo, 2.886 casi QB9, es. B|UMID|PDR|s0|a1|L0.5|55.4: fine Lim. Δ PdR a 119,4 s senza comandi,
Velocità 0 a 147,4 s con la VMC già ferma; ora Velocità 1 a 119,4 s e Velocità 0 a 147,4 s).

Le copie con gli Inquinanti presenti a fine Lim. Δ PdR («... se Spia Inquinanti ON») non avevano il ramo: lì la
velocità dell'Umidità tornava già e la fine Umidità segue la NOTE di A21 (area Umidità + Inquinanti, QB11).
"""

from __future__ import annotations

import pytest
from homeassistant.core import HomeAssistant

from tests.test_b35_allerte import (
    ALLERTA_UMIDITA,
    BLACK_OUT,
    FASE,
    FREE_C,
    FREE_H,
    IP,
    LETTURA,
    LETTURA_I,
    MEMORIE_CO2,
    MEMORIE_DELTA,
    MEMORIE_PDR,
    PARTENZA,
    SPIA_CO2,
    SPIA_U0,
    SPIA_UMIDITA,
    V1_PDR,
    _esegui,
    _imposta,
    _ramo,
    _render,
    _spente,
    _trigger,
)

PREFISSO = "input_boolean.vmc_master_spia_velocita_"
AVVIO_UMIDITA = "input_select.vmc_master_speed_umidita"
INT_UMIDITA = "input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita"
MEMORIE_CONGELAMENTO = [f"{PREFISSO}{s}_congelamento" for s in
                        ("0", "1", "2", "3", "4", "iperventilazione", "notturna", "freecooling")]
CALENDARIO = [f"input_boolean.vmc_master_spia_calendario_{g}_{n}" for g in
              ("lunedi", "martedi", "mercoledi", "giovedi", "venerdi", "sabato", "domenica") for n in (1, 2)]

# ripristino di fine Lim. Δ PdR senza Inquinanti -> (memoria del PdR = velocità dell'Umidità, comando, [Set Velocità
# Umidità di Avvio])
RIPRISTINI = {
    "Rip. Vel. 1 No PdR": ("1", "vmc_master_velocita_1", "Velocità 1"),
    "Rip. Vel. 2 No PdR": ("2", "vmc_master_velocita_2", "Velocità 2"),
    "Rip. Vel. 3 No PdR": ("3", "vmc_master_velocita_3", "Velocità 3"),
    "Rip. Vel. 4 No PdR": ("4", "vmc_master_velocita_4", "Velocità 4"),
    "Rip. Notturno No PdR": ("notturna", "vmc_master_notturna", "Notturna"),
    "Rip. Iperventilazione No PdR": ("iperventilazione", "vmc_master_iperventilazione", "Iperventilazione"),
    "Rip. Free Cool./Heat. No PdR": ("freecooling", "vmc_master_freecooling", "Free Cool./Heat."),
}
SENSORE = {"finita": "Nessuna Allerta", "in corso": "Allerta"}


def _stati_fine_pdr(tid: str, sensore: str) -> dict[str, str]:
    """Fine Lim. Δ PdR con l'Umidità partita da Velocità 0 (memoria Velocità 0 dell'Umidità accesa, VMC ferma dal PdR)."""
    memoria, _, avvio = RIPRISTINI[tid]
    return {SPIA_UMIDITA: "on", SPIA_U0: "on", ALLERTA_UMIDITA: SENSORE[sensore], AVVIO_UMIDITA: avvio,
            **_spente(MEMORIE_PDR), f"{PREFISSO}{memoria}_un_solo_avvio": "on", FREE_C: "off", FREE_H: "off",
            LETTURA: "Velocità 0", "binary_sensor.vmc_master_black_out_rilevato": "off"}


@pytest.mark.parametrize("tid", list(RIPRISTINI))
def test_nessun_ramo_che_lascia_ferma_la_vmc(tid: str) -> None:
    """Il ramo della b25 («nessun ripristino», fine affidata all'Umidità) non c'è più nei 7 ripristini, e non c'era
    nelle copie con gli Inquinanti presenti."""
    for ramo in (tid, tid.replace("Rip. Vel. 3 No PdR", "Rip. Vel. 3 No PdR ") + " se Spia Inquinanti ON"):
        passi = _ramo(ramo)["sequence"]
        assert not any(str(p.get("alias", "")).startswith("Umidità partita da Velocità 0 e già finita") for p in passi)
        assert "Fine Umidità affidata" not in repr(passi)
        assert "vmc_master_spia_umidita_velocita_0" not in repr(passi[:2])


@pytest.mark.parametrize("sensore", list(SENSORE))
@pytest.mark.parametrize("tid", list(RIPRISTINI))
async def test_a_fine_pdr_torna_la_velocita_dell_umidita(hass: HomeAssistant, tid: str, sensore: str) -> None:
    """QB9 A: a fine Lim. Δ PdR torna la velocità dell'Umidità sia con l'Umidità ancora in corso (come prima) sia con
    l'Umidità finita durante l'allerta (su f749c8c nessun comando: la VMC restava ferma)."""
    comandi = await _esegui(hass, _ramo(tid)["sequence"], _stati_fine_pdr(tid, sensore), attesa=0.5)
    assert comandi[:1] == [RIPRISTINI[tid][1]]
    assert all(hass.states.get(e).state == "off" for e in MEMORIE_PDR)
    assert hass.states.get(SPIA_UMIDITA).state == "on" and hass.states.get(SPIA_U0).state == "on"


def _stati_fine_umidita(memoria_pdr: str) -> dict[str, str]:
    """Umidità partita da Velocità 0 e finita (sensore rientrato), nessun'altra allerta, salvo la memoria del PdR."""
    return {INT_UMIDITA: "on", ALLERTA_UMIDITA: "Nessuna Allerta", SPIA_UMIDITA: "on", SPIA_U0: "on", IP: "ON-Line",
            LETTURA_I: "Velocità 1", FASE: "0", SPIA_CO2: "off", PARTENZA: "off", V1_PDR: "off",
            **_spente(MEMORIE_CO2 + MEMORIE_PDR + MEMORIE_CONGELAMENTO + MEMORIE_DELTA + BLACK_OUT + CALENDARIO),
            f"{PREFISSO}1_un_solo_avvio": memoria_pdr}


async def test_poi_l_umidita_finisce_con_la_sua_attesa(hass: HomeAssistant) -> None:
    """La fine Umidità (A21, 28 s) aspetta la fine del Lim. Δ PdR (memoria accesa: non scatta) e parte con la sua
    attesa dal ripristino, che spegne la memoria del PdR."""
    trigger = _trigger("spia_umidita_off")
    assert "attesa_umidita_fine" in trigger["for"]["seconds"] and "int(28)" in trigger["for"]["seconds"]
    _imposta(hass, _stati_fine_umidita("on"))
    assert _render(hass, trigger["value_template"]) is False
    _imposta(hass, _stati_fine_umidita("off"))
    assert _render(hass, trigger["value_template"]) is True


async def test_l_arresto_dell_umidita_dopo_la_sua_velocita(hass: HomeAssistant) -> None:
    """Allo scadere dei 28 s la VMC, tornata alla velocità dell'Umidità (non una scelta dell'utente), va a Velocità 0
    (A21: l'Umidità partita da Velocità 0 torna a Velocità 0)."""
    stati = {**_stati_fine_umidita("off"), LETTURA: "Velocità 1", AVVIO_UMIDITA: "Velocità 1"}
    comandi = await _esegui(hass, _ramo("spia_umidita_off")["sequence"], stati, attesa=0.5)
    assert comandi[:1] == ["vmc_master_velocita_0"]
