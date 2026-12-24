"""Tre scelte, giro T2 (agente r1), gruppo CS (188 casi della Classe CS, rapporto g2-s1) e le sue guardie gemelle: il
Registro delle letture (``input_text.vmc_master_ultime_letture_velocita``) vuoto dopo un avvio di Home Assistant.

Dopo l'avvio di Home Assistant il Registro riparte vuoto (``initial: ""``) e resta vuoto finché la VMC non cambia
velocità. Cinque variabili dell'automazione, che devono valere «anche senza letture registrate dopo un avvio di Home
Assistant» (i loro nomi lo dicono), avevano la guardia ``r | length == 8`` e con il Registro vuoto non scattavano:

- ``qc5_lettura_dell_evento`` (``mai_letto``: tasto mandato prima dello scadere dell'attesa d'avvio e mai letto),
  caso ``C|DELTA|s1|a2|L3.7|card_u|0|13.0|press|1|16.7`` e ``C|CO2|s1|a2|L3.7|card_u|0|17.0|press|1|20.7``;
- ``scelta_prima_della_velocita_1`` (fine del Δ Temp.), caso ``C|DELTA|s1|a2|L0.5|card_u|0|20.0|card_u|1|20.1``;
- ``velocita_tenuta`` (fine del Lim. Δ PdR e dell'Umidità, gemella della precedente);
- ``tasto_mai_letto_inquinanti`` (Velocità 1 subito dopo il tasto di un'altra velocità, punto QC6, Inquinanti
  partiti da Velocità 0);
- ``umidita_partita_in_moto`` (memoria cambiata dall'avvio in poi senza lettura di quella velocità dopo l'avvio).

Foglio Logiche A27 (RIAVVIO DI HOME ASSISTANT): «UN TASTO DELLA FINESTRA TELECOMANDO PREMUTO DURANTE UN'ALLERTA E MAI
LETTO VALE COME SCELTA ANCHE SE LA VMC NON HA MAI CAMBIATO VELOCITA' DALL'AVVIO DI HOME ASSISTANT». Correzione: il
Registro vuoto vale come 8 ore a 0 («nessuna lettura»), come già nelle righe del punto QC5 della rilettura allo
scadere, e le guardie ``r | length == 8`` (sempre vere) sono tolte.

Prove con i modelli resi da Home Assistant e dal codice tradotto della modalità nativa (devono dare lo stesso
risultato). Le prove «rilievo» falliscono sul codice di prima (914db38) e passano dopo; le prove «regola» passano su
tutti e due.
"""

from __future__ import annotations

import time

import pytest
from homeassistant.core import HomeAssistant
from homeassistant.helpers.template import result_as_boolean

from .test_b35_allerte import PARTENZA
from .test_v10312_rimando import _rendi
from .test_v10313_osservazioni import _automazione, _comuni, _letture, _passo
from .test_v10315_giro12_qc6_conferma import _metti, _stati_qc6
from .test_v10315_qc2_qc5 import AVVIO, COMANDI, IN_VIAGGIO, LETTURE, SCELTA, SPIA_DELTA, VENTOLA, _ore
from .test_v10315_qc2_velocita_imposta import SENSORE_DELTA
from .test_v10315_qc5_app_giro12 import _variabile
from .test_t1_f2_scelta_prima_dell_avvio import _scenario, _tenuta
from .test_v10315_black_out_scelta_memoria import _imposta_t
from .test_v10315_umidita_in_moto_black_out import AVVIO_VAR, MOTO, _blocco, _umidita

VUOTO = ""
MANTENUTA = "input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0"


# ------------------------------------------------------------------------------------------------------------------
# 1. qc5_lettura_dell_evento (gruppo B di g2-s1, 56 casi)
# ------------------------------------------------------------------------------------------------------------------

def _evento(hass: HomeAssistant, evento: str, v: str, letta: str, letture: dict[str, float] | None) -> str:
    """Alla fine della rilettura: scadere 12 s fa, tasto ``v`` premuto 1 s prima dello scadere, VMC letta a ``letta``
    allo scadere e adesso; ``letture`` = ore relative allo scadere, None = Registro vuoto."""
    ora = round(time.time(), 1)
    scadere = ora - 12.0
    _metti(hass, SCELTA, f"{v}|{scadere - 1.0:.1f}|scheda", scadere - 1.0)
    _metti(hass, VENTOLA, f"0,{letta}")
    _metti(hass, LETTURE, VUOTO if letture is None else _ore(scadere, letture))
    _metti(hass, AVVIO, "Notturna")
    hass.states.async_set("select.vmc_master_speed_umidita", "Notturna")
    variabili = {"trigger": {"id": evento}, "qc5_ora_dello_scadere": scadere, "qc5_velocita_allo_scadere": v,
                 "qc5_letta_allo_scadere": letta}
    return _rendi(hass, _variabile("qc5_lettura_dell_evento"), variabili).strip()


@pytest.mark.parametrize(("nome", "evento", "v", "letta", "letture", "atteso"), [
    # rilievo: C|DELTA|s1|a2|L3.7|card_u|0|13.0|press|1|16.7 (VMC a 1 dall'avvio di Home Assistant: Registro vuoto)
    ("rilievo_delta_registro_vuoto", "delta_temp_ON", "00000", "00001", None, "Velocità 0"),
    # rilievo: C|CO2|s1|a2|L3.7|card_u|0|17.0|press|1|20.7 (Inquinanti partiti da 0 allo scadere)
    ("rilievo_inquinanti_registro_vuoto", "inquinanti_co2_voc_on", "00000", "00001", None, "Velocità 0"),
    # regola: Registro pieno, tasto 0 mai letto (lettura dello 0 di prima del tasto): come prima
    ("regola_delta_registro_pieno", "delta_temp_ON", "00000", "00001", {"v0": -60.0, "v1": -30.0}, "Velocità 0"),
    # regola: Registro pieno, tasto 0 letto dopo l'invio: decide la lettura (come prima)
    ("regola_delta_tasto_letto", "delta_temp_ON", "00000", "00001", {"v0": -0.5, "v1": 3.0}, ""),
    # regola: Registro vuoto ma la VMC non è alla velocità dell'allerta (Δ Temp. con la VMC letta a 3): niente
    ("regola_registro_vuoto_velocita_diversa", "delta_temp_ON", "00000", "00003", None, ""),
])
async def test_qc5_tasto_mai_letto(hass: HomeAssistant, nome: str, evento: str, v: str, letta: str,
                                   letture: dict[str, float] | None, atteso: str) -> None:
    assert _evento(hass, evento, v, letta, letture) == atteso, nome


# ------------------------------------------------------------------------------------------------------------------
# 2. scelta_prima_della_velocita_1 (gruppo A di g2-s1, 132 casi)
# ------------------------------------------------------------------------------------------------------------------

def _fine_delta(hass: HomeAssistant, scelta: str, letture: dict[str, float] | None, viaggio: str) -> str:
    """Fine del Δ Temp. (evento a 38 s): Δ Temp. partito a 14 s con la VMC già a Velocità 1 (memoria della Velocità 1
    accesa allora e comando della Velocità 1), condizione finita a 34 s, VMC letta a Velocità 1; ``letture`` = ore
    relative (None = Registro vuoto), ``viaggio`` = registro dei comandi in viaggio con le ore relative."""
    t0 = round(time.time() - 38.0, 1)
    m1 = "input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore"
    for entita, stato in _comuni("Velocità 1").items():
        if entita not in (SPIA_DELTA, SENSORE_DELTA, m1):
            _metti(hass, entita, stato, t0)
    _metti(hass, SPIA_DELTA, "on", t0 + 14.0)
    _metti(hass, m1, "on", t0 + 14.0)
    _metti(hass, SENSORE_DELTA, "No", t0 + 34.0)
    codice, secondi, fonte = scelta.split("|")
    _metti(hass, SCELTA, f"{codice}|{round(t0 + float(secondi), 2)}|{fonte}")
    _metti(hass, LETTURE, VUOTO if letture is None else _letture(**{k: round(t0 + v, 2) for k, v in letture.items()}))
    _metti(hass, COMANDI, _letture(v1=round(t0 + 14.0, 2)))
    parti = viaggio.split("|")
    for n, p in enumerate(parti[1:], 1):
        x = p.split("@")
        x[1] = str(round(t0 + float(x[1]), 2))
        parti[n] = "@".join(x)
    _metti(hass, IN_VIAGGIO, "|".join(parti))
    (passo,) = [b for b in _automazione()["actions"]
                if str(b.get("alias", "")).startswith("Fine dell'allerta Δ Temp. con la Velocità 1")]
    testo = passo["then"][0]["variables"]["scelta_prima_della_velocita_1"]
    return _rendi(hass, testo, {"trigger": {"id": "delta_temp_OFF", "platform": "template"}, "qc2": "A",
                                "lettura_ripartenza_black_out": 0}).strip()


CASI_DELTA = {
    # rilievo (C|DELTA|s1|a2|L0.5|card_u|0|20.0|card_u|1|20.1): tasto 0 a 20,0 s e tasto 1 a 20,1 s, eseguiti fra due
    # letture e mai letti, Registro vuoto dall'avvio di Home Assistant: la velocità scelta prima è lo 0 (prima «-1»)
    "rilievo_tasto_in_viaggio_registro_vuoto": ("00001|20.1|scheda", None, "0.5|0@20.0|1@20.1", "0"),
    # rilievo (fine-, C|DELTA|s1|a2|L0.5|card_u|0|37.0|card_u|1|37.1): le due scelte nell'attesa della fine
    "rilievo_attesa_della_fine_registro_vuoto": ("00001|37.1|scheda", None, "0.5|0@37.0|1@37.1", "0"),
    # regola: lo stesso con il Registro pieno (VMC passata a 1 prima dell'allerta): come prima
    "regola_registro_pieno": ("00001|20.1|scheda", {"v1": 5.0, "v3": 2.0}, "0.5|0@20.0|1@20.1", "0"),
    # regola: Registro vuoto e nessun altro tasto: niente da tenere
    "regola_registro_vuoto_solo_il_tasto_1": ("00001|20.1|scheda", None, "0.5|1@20.1", "-1"),
    # regola: Registro vuoto, ultima scelta il tasto 3 mai letto (la VMC letta a 1): il tasto 3 (come prima)
    "regola_registro_vuoto_tasto_3_mai_letto": ("00003|20.0|scheda", None, "0.5|3@20.0", "3"),
}


@pytest.mark.parametrize("caso", list(CASI_DELTA))
async def test_fine_del_delta_temp(hass: HomeAssistant, caso: str) -> None:
    scelta, letture, viaggio, atteso = CASI_DELTA[caso]
    assert _fine_delta(hass, scelta, letture, viaggio) == atteso, caso


# ------------------------------------------------------------------------------------------------------------------
# 3. velocita_tenuta (gemella: fine dell'Umidità e del Lim. Δ PdR)
# ------------------------------------------------------------------------------------------------------------------

@pytest.mark.parametrize(("nome", "vuoto", "atteso"), [
    # rilievo: Umidità partita da 0 (memoria 0), tasto 3 mai letto a 59,8 s, tasto della velocità di avvio a 60,0 s
    # nell'attesa della fine, Registro vuoto: la velocità tenuta è la 3 (prima «»: il blocco non si calcolava)
    ("rilievo_umidita_registro_vuoto", True, "Velocità 3"),
    # regola: lo stesso con il Registro pieno: come prima
    ("regola_umidita_registro_pieno", False, "Velocità 3"),
])
async def test_fine_dell_umidita(hass: HomeAssistant, nome: str, vuoto: bool, atteso: str) -> None:
    _scenario(hass, 64.0, 2, "00002|60.0|scheda", {"v0": 2.0, "v2": 38.5}, {"v2": 38.0}, {"v2": 38.0},
              None, "1.0|3@59.8|2@60.0", fine=58.0)
    if vuoto:
        _metti(hass, LETTURE, VUOTO)
    assert _tenuta(hass) == atteso, nome


def _fine_pdr(hass: HomeAssistant, letture: str, viaggio_tasto: float) -> str:
    """Fine del Lim. Δ PdR senza Inquinanti (evento «Rip. Vel. 1 No PdR»): memoria della Velocità 1 accesa 40 s fa
    (velocità di prima), condizione finita 10 s fa, tasto della Velocità 0 (la velocità dell'allerta) 5 s fa, tasto
    della Velocità 3 ``viaggio_tasto`` s fa ancora in viaggio, VMC letta a Velocità 0."""
    ora = round(time.time(), 1)
    for entita, stato in _comuni("Velocità 0").items():
        _metti(hass, entita, stato, ora - 300)
    _metti(hass, "input_boolean.vmc_master_spia_velocita_1_un_solo_avvio", "on", ora - 40.0)
    hass.states.async_set("sensor.vmc_master_punto_di_rugiada_verifica_confronto", "Si può impiegare",
                          timestamp=ora - 10.0)
    _metti(hass, SCELTA, f"00000|{ora - 5.0:.1f}|scheda", ora - 5.0)
    _metti(hass, LETTURE, letture)
    _metti(hass, IN_VIAGGIO, f"0.5|3@{ora - viaggio_tasto:.1f}|0@{ora - 5.0:.1f}")
    testo = _fine_umidita_o_pdr()
    return _rendi(hass, testo, {"trigger": {"id": "Rip. Vel. 1 No PdR", "platform": "template"}, "qc2": "A",
                                "lettura_ripartenza_black_out": 0}).strip()


def _fine_umidita_o_pdr() -> str:
    (passo,) = [b for b in _automazione()["actions"]
                if str(b.get("alias", "")).startswith("Fine di un'allerta con un'attesa (Lim. Δ Punto di Rugiada")]
    return passo["then"][0]["variables"]["velocita_tenuta"]


@pytest.mark.parametrize(("nome", "vuoto", "atteso"), [
    # rilievo: Registro vuoto, tasto 3 mai letto prima della Velocità 0 dell'allerta: la velocità tenuta è la 3
    ("rilievo_pdr_registro_vuoto", True, "Velocità 3"),
    # regola: Registro pieno (VMC passata a 0 prima dell'allerta, a 1 all'avvio): come prima
    ("regola_pdr_registro_pieno", False, "Velocità 3"),
])
async def test_fine_del_pdr(hass: HomeAssistant, nome: str, vuoto: bool, atteso: str) -> None:
    ora = round(time.time(), 1)
    letture = VUOTO if vuoto else _letture(v0=ora - 200.0, v1=ora - 120.0)
    assert _fine_pdr(hass, letture, 6.0) == atteso, nome


# ------------------------------------------------------------------------------------------------------------------
# 4. tasto_mai_letto_inquinanti (QC6 degli Inquinanti partiti da Velocità 0)
# ------------------------------------------------------------------------------------------------------------------

@pytest.mark.parametrize(("nome", "vuoto", "atteso"), [
    # rilievo: tasto 0 e tasto 1 mai letti dopo il rientro, Registro vuoto: la Velocità 1 è cambiata (prima «»)
    ("rilievo_registro_vuoto", True, "1"),
    # regola: Registro pieno, come prima
    ("regola_registro_pieno", False, "1"),
])
async def test_qc6_tasto_mai_letto(hass: HomeAssistant, nome: str, vuoto: bool, atteso: str) -> None:
    adesso = round(time.time(), 1)
    _metti(hass, PARTENZA, "on", adesso - 60)
    stati = _stati_qc6(adesso, -0.8, "0@-1.0", {"v0": -200.0, "v1": -49.5}, {"v1": -50.0})
    if vuoto:
        stati[LETTURE] = VUOTO
    for entita, stato in stati.items():
        _metti(hass, entita, stato)
    passo = _passo("Tasto della finestra Telecomando premuto durante l'allerta Inquinanti")
    assert _rendi(hass, passo["variables"]["tasto_mai_letto_inquinanti"], {}).strip() == atteso, nome


# ------------------------------------------------------------------------------------------------------------------
# 5. umidita_partita_in_moto
# ------------------------------------------------------------------------------------------------------------------

@pytest.mark.parametrize(("nome", "vuoto", "atteso"), [
    # rilievo: in moto da Velocità 2, Velocità 0 memorizzata 10 s dopo l'avvio (memoria 2 spenta allora), un comando
    # della velocità di avvio dopo l'avvio (per esempio di un'altra allerta), Registro vuoto: la memoria della
    # Velocità 2 cambiata dall'avvio senza nessuna lettura dopo l'avvio vale «in moto» (prima falso)
    ("rilievo_registro_vuoto", True, True),
    # regola: lo stesso con la Velocità 2 letta dopo l'avvio: falso (come prima)
    ("regola_lettura_dopo_l_avvio", False, False),
])
async def test_umidita_partita_in_moto(hass: HomeAssistant, nome: str, vuoto: bool, atteso: bool) -> None:
    ora = time.time()
    t0 = ora - 30
    _umidita(hass, ora, t0, {"0": ("on", t0 + 10), "2": ("off", t0 + 10)},
             letture={"v2": t0 + 2, "v0": t0 + 6}, comandi={"v3": t0 + 15})
    _imposta_t(hass, MANTENUTA, "on", t0 + 10)
    if vuoto:
        _metti(hass, LETTURE, VUOTO)
    segno = result_as_boolean(_rendi(hass, _blocco(MOTO), {"trigger": {"id": "umidita_velocita_3"}}).strip())
    assert segno is atteso, nome
    assert _blocco(AVVIO_VAR) is not None
