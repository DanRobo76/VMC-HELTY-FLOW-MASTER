"""10.3.15, giro 5 del controllo completo (Classe B, Umidità con CO₂ o VOC, proposta QB11 A): la fine dell'Umidità non
aspetta gli Inquinanti.

Casi del controllo completo (5.760, ``/home/user/w/giro5/ids_QB11.txt``): Umidità partita da Velocità 0 (avvio a
Velocità 1, 3 o Notturna) e CO₂ o VOC saliti durante l'Umidità o nei 28 secondi della sua attesa della fine. Esempio
``B|UMID|CO2|s0|a3|L0.5|77.5``: l'Umidità avvia la VMC a 3 a 38,0 s, l'umidità rientra a 58,0 s, la CO₂ sale a 77,5 s e
gli Inquinanti partono a 85,5 s (la VMC resta a 3). Prima l'attesa di 28 secondi della fine Umidità ripartiva da capo con
gli Inquinanti (le loro spie erano nella condizione del trigger «Spia Umidità OFF», il trigger della NOTE di A21 chiedeva
gli Inquinanti presenti per 28 secondi): a 86,0 s nulla, a fine Inquinanti (117,5 s) di nuovo la Velocità 3 e la
Velocità 0 solo 28 secondi dopo (145,5 s). Ora l'Umidità finisce a 86,0 s, 28 secondi dopo il rientro dell'umidità, e
con gli Inquinanti ancora in corso vale la NOTE: Velocità 1, poi Velocità 0 a fine Inquinanti (117,5 s). Con gli
Inquinanti già finiti (``B|UMID|CO2|s0|a6|L0.5|40.8``: Inquinanti 48,8-80,8 s) la VMC si ferma a 86,0 s invece che a
108,8 s.

Foglio Logiche A21 NOTE «SE L'UMIDITA' HA AVVIATO LA VMC DA VELOCITA' 0, LA VMC E' ANCORA ALLA [Set Velocità Umidità di
Avvio] E A FINE UMIDITA' SONO ANCORA PRESENTI GLI INQUINANTI, LA VMC SCENDE A VELOCITA' 1 - TIMING 28 SECONDI E TORNA A
VELOCITA' 0 AL RIENTRO DEGLI INQUINANTI»; A21 «ARRESTO DELLA VMC PER ASSENZA DI UMIDITA' INTERNA: TIMING 28 SECONDI».
Proposta QB11 A (domande-per-vuby-2 del 16-12-2026). Gli Inquinanti tengono la velocità in uso (E7-E13): con l'Umidità
partita da una velocità in moto anche la sua fine non li aspetta più (nessun cambio di velocità visibile). Restano come
prima: l'Umidità partita da Velocità 0 con una velocità scelta dall'utente (la scelta resta e l'Umidità finisce dopo gli
Inquinanti), Congelamento, Δ Temp. e Lim. Δ PdR (decisione 14 e F6: le loro spie restano nel trigger). La modalità
nativa è tradotta dal package (tests/nativa/motore/test_traduzione_fase4.py controlla che sia rigenerata).

Com'è fatto: nel trigger «Spia Umidità OFF» le spie degli Inquinanti contano solo con l'Umidità partita da Velocità 0 e
la VMC non più alla sua velocità di avvio; il trigger «Umidità finita con Inquinanti in corso» ha la stessa condizione
più l'Umidità partita da Velocità 0 (scadono insieme); il ramo della NOTE parte solo con gli Inquinanti in corso e la VMC
alla velocità di avvio, il ramo «Spia Umidità OFF» in tutti gli altri casi. Su f749c8c falliscono le prove con «nuovo»
nel nome e quella delle copie (8 copie della condizione nuova); passano quelle con «come_prima» (comportamento
che non cambia: la NOTE dal suo trigger, la fine Umidità senza Inquinanti, la scelta dell'utente, il Congelamento).
"""

from __future__ import annotations

import re
import time

import pytest
from homeassistant.core import HomeAssistant

from tests.test_b35_allerte import (
    MEMORIE_CO2,
    SPIA_CO2,
    SPIA_U0,
    SPIA_UMIDITA,
    _copia_guardia,
    _copie_countdown,
    _imposta,
    _norm,
    _render,
    _testo,
    _trigger,
)
from tests.test_v10313_osservazioni import (
    ALLERTA_CO2,
    ALLERTA_UMIDITA,
    ALLERTA_VOC,
    INT_UMIDITA,
    SET_UMIDITA,
    _comuni,
    _esegui_trigger,
)

FINE = "spia_umidita_off"
NOTE = "umidita_off_con_inquinanti_partenza_velocita_0"
MEMORIA_INQ_3 = "input_boolean.vmc_master_spia_velocita_3_co2_o_voc"
MEMORIA_UMID_2 = "input_boolean.vmc_master_spia_umidita_velocita_2"
INT_INQ = "input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_co2_e_voc"
RIPRESA_DA_0 = "input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0"
GELO_3 = "input_boolean.vmc_master_spia_velocita_3_congelamento"


def _stati(letta: str = "Velocità 3", da_0: bool = True, inquinanti: bool = True, sensore_co2: bool = True,
           **altri: str) -> dict[str, str]:
    """Umidità in corso con il sensore rientrato ([Set Velocità Umidità di Avvio] su Velocità 3): partita da Velocità 0
    (memoria Velocità 0) o da Velocità 2 (memoria Velocità 2); Inquinanti partiti dalla velocità in uso (Spia Inquinanti
    e memoria della Velocità 3) con il sensore della CO₂ oltre soglia o già rientrato (attesa della fine degli
    Inquinanti). Le spie del trigger non nominate qui sono spente."""
    spie = set(re.findall(r"input_boolean\.vmc_master_[a-z0-9_]+", _trigger(FINE)["value_template"]))
    stati = {**{e: "off" for e in spie}, **_comuni(letta), SPIA_UMIDITA: "on", INT_UMIDITA: "on", INT_INQ: "on", SET_UMIDITA: "Velocità 3",
             ALLERTA_UMIDITA: "Nessuna Allerta", SPIA_U0: "on" if da_0 else "off", MEMORIA_UMID_2: "off" if da_0 else "on"}
    if inquinanti:
        stati.update({SPIA_CO2: "on", MEMORIA_INQ_3: "on", ALLERTA_CO2: "Allerta" if sensore_co2 else "Nessuna Allerta"})
    return {**stati, **altri}


async def _vero(hass: HomeAssistant, tid: str, stati: dict[str, str]) -> bool:
    _imposta(hass, stati)
    return _render(hass, _trigger(tid)["value_template"]) is True


# ------------------------------------------------------------------------------------------------ i due trigger
@pytest.mark.parametrize("sensore_co2", [True, False])
async def test_nuovo_inquinanti_in_corso_non_fanno_ripartire_l_attesa(hass: HomeAssistant, sensore_co2: bool) -> None:
    """Umidità partita da Velocità 0, VMC alla velocità di avvio, Inquinanti in corso (anche nella loro attesa della
    fine): i due trigger di fine Umidità restano veri, l'attesa di 28 secondi dal rientro dell'umidità continua."""
    stati = _stati(sensore_co2=sensore_co2)
    assert await _vero(hass, FINE, stati)
    assert await _vero(hass, NOTE, stati)


async def test_nuovo_umidita_partita_da_velocita_in_moto_non_aspetta_gli_inquinanti(hass: HomeAssistant) -> None:
    stati = _stati(letta="Velocità 2", da_0=False, **{MEMORIA_INQ_3: "off",
                                                      "input_boolean.vmc_master_spia_velocita_2_co2_o_voc": "on"})
    assert await _vero(hass, FINE, stati)
    assert not await _vero(hass, NOTE, stati)


async def test_come_prima_velocita_scelta_dall_utente_aspetta_gli_inquinanti(hass: HomeAssistant) -> None:
    """Umidità partita da Velocità 0 e VMC a un'altra velocità (scelta dall'utente): la scelta resta e la fine Umidità
    aspetta ancora la fine degli Inquinanti (A21 NOTE solo con la VMC alla velocità di avvio)."""
    stati = _stati(letta="Velocità 4")
    assert not await _vero(hass, FINE, stati)
    assert not await _vero(hass, NOTE, stati)


async def test_come_prima_senza_inquinanti_e_con_congelamento(hass: HomeAssistant) -> None:
    assert await _vero(hass, FINE, _stati(inquinanti=False))
    assert not await _vero(hass, FINE, _stati(**{GELO_3: "on"}))
    assert not await _vero(hass, FINE, _stati(inquinanti=False, **{GELO_3: "on"}))


def test_nuovo_la_nota_ha_la_condizione_della_fine_umidita_piu_la_partenza_da_0() -> None:
    fine, nota = _trigger(FINE), _trigger(NOTE)
    assert fine["for"] == nota["for"]
    riga = "states('input_boolean.vmc_master_spia_umidita_velocita_0') == 'on' and"
    assert _norm(nota["value_template"]) == _norm(fine["value_template"].replace(
        "states('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia') == 'on' and",
        "states('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia') == 'on' and " + riga, 1))


@pytest.mark.parametrize("tid", [FINE, NOTE])
def test_copie_della_guardia_e_del_countdown_uguali_al_trigger(tid: str) -> None:
    modello = _norm(_trigger(tid)["value_template"])
    assert _norm(_copia_guardia(tid)) == modello
    accesa, spenta = _copie_countdown(tid)
    assert _norm(accesa) == modello
    assert modello in _norm(spenta)
    pacchetto = _testo("vmc_master.yaml") + _testo("vmc_master_automazione.txt")
    assert pacchetto.count("states('input_boolean.vmc_master_spia_umidita_velocita_0') == 'off' or") == 8


# ------------------------------------------------------------------------------------------------ i due rami
async def test_come_prima_nota_con_gli_inquinanti_velocita_1_e_ritorno_a_0(hass: HomeAssistant) -> None:
    stati = _stati(sensore_co2=False)
    comandi = await _esegui_trigger(hass, NOTE, stati)
    assert comandi[:1] == ["vmc_master_velocita_1"]
    assert hass.states.get(RIPRESA_DA_0).state == "on" and hass.states.get(MEMORIA_INQ_3).state == "off"
    assert hass.states.get(SPIA_UMIDITA).state == "off"


async def test_nuovo_inquinanti_che_finiscono_nello_stesso_istante(hass: HomeAssistant) -> None:
    """Fine Inquinanti nello stesso istante della fine Umidità (``B|UMID|CO2|s0|a3|L0.5|46.0``: sensore rientrato a 78,0
    s, fine Inquinanti e fine Umidità a 86,0 s): a fine Umidità gli Inquinanti non sono più presenti, niente NOTE; la
    fine Umidità è del ramo «Spia Umidità OFF» (Velocità 0)."""
    adesso = time.time()
    for sensore in (ALLERTA_CO2, ALLERTA_VOC):
        hass.states.async_set(sensore, "Nessuna Allerta", timestamp=adesso - 8.0)
    assert await _esegui_trigger(hass, NOTE, _stati(sensore_co2=False)) == []
    assert hass.states.get(SPIA_UMIDITA).state == "on"
    assert (await _esegui_trigger(hass, FINE, _stati(sensore_co2=False)))[:1] == ["vmc_master_velocita_0"]


async def test_nuovo_fine_umidita_lascia_la_nota_al_suo_trigger(hass: HomeAssistant) -> None:
    """Con la NOTE i due trigger scadono insieme: il ramo «Spia Umidità OFF» non parte (prima mandava la Velocità 0
    con gli Inquinanti in corso)."""
    comandi = await _esegui_trigger(hass, FINE, _stati())
    assert comandi == []
    assert hass.states.get(SPIA_UMIDITA).state == "on"


async def test_nuovo_nota_senza_inquinanti_non_parte(hass: HomeAssistant) -> None:
    """Senza Inquinanti (anche appena finiti) il trigger della NOTE scade con la fine Umidità ma il suo ramo non parte:
    la Velocità 0 la manda «Spia Umidità OFF»."""
    assert await _esegui_trigger(hass, NOTE, _stati(inquinanti=False)) == []
    assert (await _esegui_trigger(hass, FINE, _stati(inquinanti=False)))[:1] == ["vmc_master_velocita_0"]


async def test_come_prima_umidita_in_moto_con_gli_inquinanti_resta_la_velocita(hass: HomeAssistant) -> None:
    """Umidità partita da Velocità 2 con gli Inquinanti in corso a Velocità 2: fine Umidità con la memoria della
    Velocità 2 (la velocità in uso), nessun cambio; gli Inquinanti restano in corso."""
    stati = _stati(letta="Velocità 2", da_0=False, **{MEMORIA_INQ_3: "off",
                                                      "input_boolean.vmc_master_spia_velocita_2_co2_o_voc": "on"})
    comandi = await _esegui_trigger(hass, FINE, stati)
    assert set(comandi) <= {"vmc_master_velocita_2"}
    assert hass.states.get(SPIA_UMIDITA).state == "off" and hass.states.get(SPIA_CO2).state == "on"


def test_nuovo_rilettura_saltata_per_la_nota_senza_inquinanti() -> None:
    testo = _testo("vmc_master_automazione.txt")
    assert len(re.findall(r"and not \(trigger\.id == 'umidita_off_con_inquinanti_partenza_velocita_0' and not "
                          r"\(is_state\('input_boolean\.vmc_master_spia_co2_o_voc', 'on'\)", testo)) == 1

