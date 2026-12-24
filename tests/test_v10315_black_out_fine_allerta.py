"""10.3.15, giro 10 (Classe F del controllo completo, Black-Out): allerta finita durante il Black-Out o che stava
finendo al taglio (D-F6, QF4 = A) e Inquinanti che ripartono dopo il ritorno ON-Line (D-F2).

1. D-F6 e QF4 = A (Foglio A23 «SE IL BLACK-OUT ARRIVA MENTRE UN'ALLERTA STA FINENDO, TORNA ALLA VELOCITA' DI FINE
   ALLERTA», «LA VELOCITA' MEMORIZZATA TORNA A FINE ALLERTA»; modello_scelte QF4 = A, QF5 = B): con l'allerta che stava
   già finendo al taglio, o che è finita durante il Black-Out (sensore rientrato e attesa della fine scaduta prima del
   ripristino), il ripristino rimetteva la velocità dell'allerta (la velocità di prima del Black-Out) e l'allerta finiva
   28 s (Umidità) dopo lo spegnimento delle spie (es. F|S|UMID|s0|L0.5|D10|V1|58.4: Velocità 3 a 101,55 s, Velocità 0 a
   133,6 s invece che subito al ripristino). Dalla 10.3.15 gli 8 rami del ripristino («Black-Out Off ...») hanno un
   passo che, con una sola allerta in corso e finita, porta la VMC direttamente alla velocità memorizzata dall'allerta
   (velocità di fine allerta), con il ciclo di conferma, e poi spegne le spie del Black-Out.
2. D-F2 (A23 «CON UN'ALLERTA IN CORSO LA SCELTA E' GESTITA SUBITO DALL'ALLERTA, CON IL SUO TIMING DALLA SCELTA», E6):
   Velocità 0 scelta pochi secondi dopo lo spegnimento delle spie del Black-Out con gli Inquinanti in corso: la ripresa
   a Velocità 1 partiva 8 s dopo lo spegnimento delle spie invece che 8 s dopo la scelta (es.
   F|C|CO2|s2|L0.5|D60|V1|card_u|0|165.5: spie spente a 165,1 s, Velocità 1 a 173,6 invece che a 174,0 s). Dalla 10.3.15
   il ramo «inquinanti_co2_voc_on» aspetta i secondi che mancano agli 8 dalla scelta.

Le prove con «rilievo» nel nome falliscono sulla base e5f13d9 (il passo non c'è) e passano dopo. I modelli sono resi
da Home Assistant e dal codice tradotto della modalità nativa (``_rendi``: stesso risultato).
"""

from __future__ import annotations

import time

import pytest
from homeassistant.core import HomeAssistant

from tests.test_b35_allerte import (ALLERTA_UMIDITA, BLACK_OUT, CONFRONTO, FREE_C, FREE_H, IP, MEMORIE_CO2,
                                    MEMORIE_DELTA, MEMORIE_PDR, PARTENZA, SCONSIGLIATO, SPIA_CO2, SPIA_DELTA,
                                    SPIA_UMIDITA, SUFFISSI, V1_PDR, _ramo)
from tests.test_v10312_rimando import _imposta, _rendi

RAMI = ("Black-Out Off Vel. 0", "Black-Out Off Vel. 1", "Black-Out Off Vel. 2", "Black-Out Off Vel. 3",
        "Black-Out Off Vel. 4", "Black-Out Off Notturna", "Black-Out Off Iperventilazione",
        "Black-Out Off Free Cool./Heat.")
MEMORIE_UMIDITA = [f"input_boolean.vmc_master_spia_umidita_velocita_{s}" for s in SUFFISSI]
MEMORIE_CONG = [f"input_boolean.vmc_master_spia_velocita_{s}_congelamento" for s in SUFFISSI]
SPIA_CONG = "input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia"
CONG = "sensor.vmc_master_congelamento_verifica_soglia"
DELTA = "sensor.vmc_master_delta_temp_verifica_soglia"
CO2 = "sensor.vmc_master_alert_monitoraggio_co2"
VOC = "sensor.vmc_master_alert_monitoraggio_voc"
ATTESE = {"umidita": "input_number.vmc_master_attesa_umidita_fine",
          "inquinanti": "input_number.vmc_master_attesa_inquinanti_fine",
          "pdr": "input_number.vmc_master_attesa_pdr_ripristino",
          "delta": "input_number.vmc_master_attesa_delta_fine"}
LETTURA = "sensor.vmc_master_status_ventola_lettura_codice_interpretato"
SCELTA = "input_text.vmc_master_ultima_scelta_utente"
ATTESA_AVVIO_CO2 = "input_number.vmc_master_attesa_inquinanti_avvio"


def _passi(tid: str) -> list[dict]:
    return _ramo(tid)["sequence"]


def _passo_fine(tid: str) -> tuple[dict, dict]:
    """Il passo con la variabile ``comando_fine_allerta`` e il passo «if» che segue."""
    passi = _passi(tid)
    (i,) = [i for i, p in enumerate(passi) if "comando_fine_allerta" in p.get("variables", {})]
    return passi[i], passi[i + 1]


def _template_fine() -> str:
    return _passo_fine(RAMI[1])[0]["variables"]["comando_fine_allerta"]


@pytest.mark.parametrize("tid", RAMI)
def test_rilievo_passo_della_fine_allerta_negli_8_rami_del_ripristino(tid: str) -> None:
    """Il passo c'è in ogni ramo del ripristino, subito dopo la velocità scelta prima del ripristino (che resta), con lo
    stesso testo (gemelli) e il comando della velocità di fine allerta ripetuto fino alla conferma, poi le spie spente
    e lo stop (niente ripristino della velocità di prima del Black-Out)."""
    passi = _passi(tid)
    variabili, se = _passo_fine(tid)
    i = passi.index(variabili)
    assert "Velocità scelta dall'utente prima del ripristino" in passi[i - 1]["alias"]
    assert variabili["variables"]["comando_fine_allerta"] == _template_fine()
    testo = str(se)
    assert "shell_command.vmc_master_{{ comando_fine_allerta }}" in testo
    assert "== nome_fine_allerta" in testo
    assert all(s in testo for s in BLACK_OUT)
    assert "stop" in se["then"][-1]


def _stati(hass: HomeAssistant, **attese: str) -> None:
    """Nessuna allerta in corso, VMC ON-Line, spie del Black-Out accese (ripristino), attese di fine a 0 s (scadute)."""
    stati = {IP: "ON-Line", SPIA_UMIDITA: "off", SPIA_CO2: "off", PARTENZA: "off", V1_PDR: "off", SPIA_DELTA: "off",
             SPIA_CONG: "off", FREE_C: "off", FREE_H: "off", ALLERTA_UMIDITA: "Normale", CO2: "Normale",
             VOC: "Normale", CONFRONTO: "Se ne consiglia l'impiego", CONG: "No", DELTA: "No",
             **{e: "off" for e in MEMORIE_UMIDITA + MEMORIE_CO2 + MEMORIE_PDR + MEMORIE_CONG + MEMORIE_DELTA},
             **{e: "on" for e in BLACK_OUT[:1]}}
    stati.update({ATTESE[k]: "0" for k in ATTESE})
    stati.update({ATTESE[k]: v for k, v in attese.items()})
    for e, s in stati.items():
        _imposta(hass, e, s)


CASI = [
    # (allerta, stati accesi, velocità di fine attesa)
    ("umidita da 0", {SPIA_UMIDITA: "on", MEMORIE_UMIDITA[0]: "on"}, "velocita_0"),
    ("umidita da 2", {SPIA_UMIDITA: "on", MEMORIE_UMIDITA[2]: "on"}, "velocita_2"),
    ("umidita da notturna", {SPIA_UMIDITA: "on", MEMORIE_UMIDITA[5]: "on"}, "notturna"),
    ("inquinanti da 0", {SPIA_CO2: "on", PARTENZA: "on", MEMORIE_CO2[1]: "on"}, "velocita_0"),
    ("inquinanti da 3", {SPIA_CO2: "on", MEMORIE_CO2[3]: "on"}, "velocita_3"),
    ("pdr da 4", {MEMORIE_PDR[4]: "on"}, "velocita_4"),
    ("congelamento da 2", {SPIA_CONG: "on", MEMORIE_CONG[2]: "on"}, "velocita_2"),
    ("delta da iperventilazione", {SPIA_DELTA: "on", MEMORIE_DELTA[6]: "on"}, "iperventilazione"),
]


@pytest.mark.parametrize(("nome", "accesi", "atteso"), CASI, ids=[c[0] for c in CASI])
async def test_rilievo_velocita_di_fine_allerta_al_ripristino(hass: HomeAssistant, nome: str, accesi: dict,
                                                              atteso: str) -> None:
    """Allerta finita (sensore rientrato, attesa della fine scaduta): il ripristino comanda la velocità memorizzata."""
    _stati(hass)
    for e, s in accesi.items():
        _imposta(hass, e, s)
    assert _rendi(hass, _template_fine(), {}).strip() == atteso


@pytest.mark.parametrize(("nome", "accesi", "atteso"), CASI, ids=[c[0] for c in CASI])
async def test_regola_allerta_ancora_in_corso_ripristino_come_prima(hass: HomeAssistant, nome: str, accesi: dict,
                                                                    atteso: str) -> None:
    """Sensore ancora oltre soglia, o rientrato con l'attesa della fine non ancora scaduta (QF5 = B: la fine conta dal
    ripristino): nessuna velocità di fine allerta, il ripristino rimette la velocità di prima del Black-Out."""
    oltre = {"umidita": {ALLERTA_UMIDITA: "Allerta"}, "inquinanti": {CO2: "Allerta"},
             "pdr": {CONFRONTO: SCONSIGLIATO}, "congelamento": {CONG: "Si"}, "delta": {DELTA: "Si"}}
    chiave = nome.split()[0]
    _stati(hass)
    for e, s in {**accesi, **oltre[chiave]}.items():
        _imposta(hass, e, s)
    assert _rendi(hass, _template_fine(), {}).strip() == ""
    if chiave in ATTESE:
        _stati(hass, **{chiave: "1000"})
        for e, s in accesi.items():
            _imposta(hass, e, s)
        assert _rendi(hass, _template_fine(), {}).strip() == ""


async def test_regola_due_allerte_o_free_programmata_ripristino_come_prima(hass: HomeAssistant) -> None:
    """Due allerte in corso (una finita) o la Free Cool./Heat. programmata: il passo non decide, ripristino come
    prima; nessuna allerta: nulla."""
    _stati(hass)
    assert _rendi(hass, _template_fine(), {}).strip() == ""
    for e, s in {SPIA_UMIDITA: "on", MEMORIE_UMIDITA[0]: "on", SPIA_CO2: "on", CO2: "Allerta",
                 MEMORIE_CO2[2]: "on"}.items():
        _imposta(hass, e, s)
    assert _rendi(hass, _template_fine(), {}).strip() == ""
    _stati(hass)
    for e, s in {SPIA_UMIDITA: "on", MEMORIE_UMIDITA[0]: "on", FREE_C: "on"}.items():
        _imposta(hass, e, s)
    assert _rendi(hass, _template_fine(), {}).strip() == ""


# D-F2: Inquinanti che ripartono dopo il ritorno ON-Line -----------------------------------------------------------

def _template_df2() -> str:
    passi = _ramo("inquinanti_co2_voc_on")["sequence"]
    (p,) = [p for p in passi if "attesa_dalla_scelta" in p.get("variables", {})]
    return p["variables"]["attesa_dalla_scelta"]


def _stati_df2(hass: HomeAssistant, codice: str, dopo: float, lettura: str = "Velocità 0") -> None:
    for e in BLACK_OUT:
        _imposta(hass, e, "off")
    _imposta(hass, IP, "ON-Line")
    _imposta(hass, ATTESA_AVVIO_CO2, "8")
    _imposta(hass, LETTURA, lettura)
    _imposta(hass, SCELTA, f"{codice}|{time.time() + dopo:.1f}|scheda")


async def test_rilievo_ripresa_degli_inquinanti_contata_dalla_scelta(hass: HomeAssistant) -> None:
    """Velocità 0 scelta 1 s dopo lo spegnimento delle spie: la ripresa aspetta ancora circa 8 s (contati dalla
    scelta), non i circa 7 s che mancano agli 8 dallo spegnimento."""
    _stati_df2(hass, "00000", 1.0)
    attesa = float(_rendi(hass, _template_df2(), {}))
    assert 7.5 < attesa <= 9.1


async def test_regola_scelta_prima_delle_spie_o_di_un_altra_velocita(hass: HomeAssistant) -> None:
    """Scelta fatta prima dello spegnimento delle spie, scelta di un'altra velocità o VMC non a Velocità 0: nessuna
    attesa (come prima)."""
    _stati_df2(hass, "00000", -5.0)
    assert float(_rendi(hass, _template_df2(), {})) == 0
    _stati_df2(hass, "00002", 1.0, "Velocità 2")
    assert float(_rendi(hass, _template_df2(), {})) == 0
    _stati_df2(hass, "00000", 1.0, "Velocità 1")
    assert float(_rendi(hass, _template_df2(), {})) == 0
