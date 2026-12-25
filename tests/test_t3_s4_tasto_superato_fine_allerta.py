"""Tre scelte T3 (s4-4): a fine allerta il tasto della finestra Telecomando mai letto non torna (e non diventa la memoria
degli Inquinanti) se la VMC è alla velocità dell'allerta per una decisione dell'automazione mandata almeno il tempo di
risposta della VMC già noto (senza la «t») più 1 secondo dopo il tasto, con la VMC letta passare a quella velocità
almeno quel tempo dopo il tasto: il tasto era già superato (la VMC l'ha eseguito e una scelta non letta l'ha cambiato, o
non lo esegue più) e la VMC non è stata riportata lì dal telecomando della VMC senza che Home Assistant la vedesse.

Foglio Logiche A21 (note) «SE L'UMIDITA' HA AVVIATO LA VMC DA VELOCITA' 0 E SI SCEGLIE VELOCITA' 0 (ANCHE DURANTE
UN'ALTRA ALLERTA CHE LA RIPORTA ALLA SUA FINE), LA VMC RIPARTE ALLA [Set Velocità Umidità di Avvio] - TIMING 4 SECONDI»
e «E A FINE UMIDITA' TORNA A VELOCITA' 0»; A27 N.B. «UNA VELOCITA' SCELTA DALL'APP AIR GUARD O DAL TELECOMANDO DELLA VMC
CONTA DAL MOMENTO IN CUI E' SCELTA, ANCHE SE HOME ASSISTANT LA LEGGE DOPO».

Caso del controllo dei 20.028 casi dopo la correzione s4-1 (simulatore, sonda con l'avvio a Notturna):
``X|UMID|s0|a1|L3.7|card_u|0|44.0|card_u|1|44.1|press|0|48.0`` (e i tasti 2-5 al posto dell'1): l'Umidità avvia la VMC
da 0 a Notturna (comando a 38,0 s, tempo di risposta 4,0 s); tasto 0 a 44,0 s, tasto 1 a 44,1 s (annotato a 44,2 s),
eseguiti a 47,7 e 47,8 s; Velocità 0 dall'App a 48,0 s, letta a 48,0 s: il Registro la prende per l'arrivo del tasto 0
e l'ultima scelta resta il tasto 1, mai letto. Allo scadere dei 4 secondi della Velocità 0 (52,0 s) la rilettura non
aspetta più il tasto 1 (s4-1) e l'Umidità riavvia la VMC a Notturna (decisione a 52,0 s, letta a 56,0 s). A fine
Umidità (86,0 s) la variabile ``velocita_tenuta`` prendeva il tasto 1 mai letto «con la VMC letta alla velocità
dell'allerta» e la VMC finiva a 1 (atteso 0). Gemello degli Inquinanti (gemelli del giro, sbagliati già su e485c7a):
``T|CO2|s0|a2|L3.7|card_u|0|24.0|card_u|3|24.1|press|0|28.0``: Velocità 0 dall'App presa per l'arrivo del tasto 0, riavvio
a Velocità 1 (36,95 s, letto a 40,95 s), memoria degli 8 secondi della Velocità 1 (48,95 s, riscrive l'ora della
decisione con la VMC già a 1) e a fine Inquinanti ``tasto_mai_letto_inquinanti`` faceva della Velocità 3 la memoria
(finale 3, atteso 0).

Correzione (``vmc_master_automazione.txt``, ``portata_dopo_il_tasto``) in ``velocita_tenuta`` (fine dell'Umidità e del
Lim. Δ Punto di Rugiada) e nei gemelli ``scelta_prima_della_velocita_1`` (fine del Δ Temp., Velocità 1) e
``tasto_mai_letto_inquinanti`` (fine degli Inquinanti, la velocità che l'allerta tiene). Restano come prima: il tempo di
risposta non noto o con la «t», la decisione mandata prima di quel tempo più 1 secondo dal tasto, la VMC letta passare
alla velocità dell'allerta prima di quel tempo dal tasto (o già lì prima del tasto), la decisione mandata prima del
tasto.

Modelli resi da Home Assistant (come tests/test_t3_s2_scelta_di_prima_stesso_decimo.py). Le prove «rilievo» falliscono
sul codice e485c7a e sul codice con s4-1, s4-2 e s4-3 e passano dopo; le prove «controllo» passano su tutti.
"""

from __future__ import annotations

import pytest
from homeassistant.core import HomeAssistant
from homeassistant.helpers.template import Template

from .test_t2_r2_scelta_di_prima import I, _stati, _umidita, _variabile

LETTE = f"{I + 48.0}|0.0|0.0|0.0|0.0|0.0|{I + 56.0}|0.0"     # Velocità 0 letta a 48,0 s, Notturna (riavvio) a 56,0 s


def _comandi(decisione: float) -> str:
    """Ultimi comandi dell'automazione: Notturna (riavvio dell'Umidità) a ``decisione`` s, anche come decisione."""
    return "|".join(["0.0"] * 6 + [str(I + decisione), "0.0"] + ["0.0"] * 6 + [str(I + decisione), "0.0"])


# ------------------------------------------------------------------------------- fine dell'Umidità (velocita_tenuta)
def _tenuta(hass: HomeAssistant, *, latenza: str = "4.0", decisione: float = 52.0, letture: str = LETTE) -> str:
    """Fine dell'Umidità partita da Velocità 0 (avvio Notturna, rientro a 58,0 s, fine a 86,0 s), VMC letta a Notturna;
    ultima scelta il tasto 1 a 44,2 s (mai letto), scelta di prima il tasto 0 a 44,0 s."""
    stati = _umidita(f"00001|{I + 44.2}|scheda", f"00000|{I + 44.0}|scheda", letture, latenza)
    stati.update({"sensor.vmc_master_alert_monitoraggio_umidita": ("Nessuna Allerta", I + 58.0),
                  "sensor.vmc_master_status_ventola_lettura_codice_interpretato": "Notturna",
                  "input_text.vmc_master_ultimi_comandi_automazione": _comandi(decisione)})
    _stati(hass, stati)
    variabili = {"trigger": {"id": "spia_umidita_off"}, "qc2": "A", "umidita_partita_in_moto": False,
                 "lettura_ripartenza_black_out": 0}
    return Template(_variabile("velocita_tenuta"), hass).async_render(variabili, parse_result=False).strip()


async def test_rilievo_tenuta_tasto_superato_dal_riavvio(hass: HomeAssistant) -> None:
    """Il riavvio a Notturna deciso 7,8 s dopo il tasto 1 e letto dopo: il tasto 1 non torna, il ripristino rimanda la
    Velocità 0 (su e485c7a «Velocità 1»)."""
    assert _tenuta(hass) == ""


async def test_rilievo_tenuta_tasto_superato_vmc_veloce(hass: HomeAssistant) -> None:
    """Lo stesso con la VMC veloce (tempo di risposta 1,0 s): decisione 2,0 s dopo il tasto, letta 1,0 s dopo."""
    assert _tenuta(hass, latenza="1.0", decisione=46.2,
                   letture=f"{I + 45.0}|0.0|0.0|0.0|0.0|0.0|{I + 47.2}|0.0") == ""


@pytest.mark.parametrize(("nome", "argomenti"), [
    # tempo di risposta misurato su un tasto («t»): come prima
    ("tempo con la t", {"latenza": "4.0t"}),
    # tempo di risposta non noto: come prima
    ("tempo non noto", {"latenza": "-1"}),
    # decisione mandata meno del tempo più 1 secondo dopo il tasto (48,0 s): come prima
    ("decisione presto", {"decisione": 49.1}),
    # VMC già a Notturna prima del tasto (letta a 42,0 s): come prima
    ("VMC già lì", {"letture": f"{I + 48.0}|0.0|0.0|0.0|0.0|0.0|{I + 42.0}|0.0"}),
    # nessuna decisione dopo il tasto (solo il comando d'avvio a 38,0 s): VMC riportata dal telecomando, come prima
    ("solo il comando d'avvio", {"decisione": 38.0, "letture": f"{I - 6.0}|0.0|0.0|0.0|0.0|0.0|{I + 42.0}|0.0"}),
])
async def test_controllo_tenuta(hass: HomeAssistant, nome: str, argomenti: dict) -> None:
    assert _tenuta(hass, **argomenti) == "Velocità 1", nome


# ---------------------------------------------------------------------------- gemello: fine del Δ Temp. (Velocità 1)
def _delta(hass: HomeAssistant, *, latenza: str = "1.0", decisione: float = 26.0, letta_1: float = 27.0) -> int:
    """Δ Temp. da 10,0 s (Velocità 1 decisa a 10,0 s), fine della condizione a 15,0 s; tasto 3 a 20,0 s mai letto;
    Velocità 1 decisa di nuovo a ``decisione`` s e letta a ``letta_1`` s; VMC letta a Velocità 1."""
    _stati(hass, {
        "input_text.vmc_master_ultima_scelta_utente": f"00003|{I + 20.0}|scheda",
        "input_text.vmc_master_scelta_di_prima": "",
        "sensor.vmc_master_delta_temp_verifica_soglia": ("off", I + 15.0),
        "input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia": ("on", I + 10.0),
        "sensor.vmc_master_status_ventola_lettura_codice_interpretato": "Velocità 1",
        "input_text.vmc_master_ultime_letture_velocita": f"{I + 5.0}|{I + letta_1}|0.0|0.0|0.0|0.0|0.0|0.0",
        "input_text.vmc_master_ultimi_comandi_automazione": "|".join(
            ["0.0", str(I + decisione)] + ["0.0"] * 6 + ["0.0", str(I + decisione)] + ["0.0"] * 6),
        "input_text.vmc_master_comandi_in_viaggio": latenza,
    })
    variabili = {"trigger": {"id": "delta_temp_OFF"}, "qc2": "A"}
    return int(Template(_variabile("scelta_prima_della_velocita_1"), hass).async_render(variabili, parse_result=False))


async def test_rilievo_delta_tasto_superato(hass: HomeAssistant) -> None:
    """La Velocità 1 decisa 6,0 s dopo il tasto 3 e letta dopo: il tasto 3 non è la velocità scelta prima (su e485c7a
    3: a fine Δ Temp. la VMC tornava a 3)."""
    assert _delta(hass) == -1


async def test_controllo_delta(hass: HomeAssistant) -> None:
    # Velocità 1 decisa solo all'inizio del Δ Temp. (letta a 11,0 s): il tasto 3 mai letto resta, come prima
    assert _delta(hass, decisione=10.0, letta_1=11.0) == 3
    # tempo di risposta con la «t»: come prima
    assert _delta(hass, latenza="1.0t") == 3


# --------------------------------------------------------- gemello: fine degli Inquinanti (tasto_mai_letto_inquinanti)
def _inquinanti(hass: HomeAssistant, *, latenza: str = "4.0", decisione: float = 36.0, letta_1: float = 40.0) -> str:
    """Inquinanti partiti da Velocità 0 (memoria della ripresa a Velocità 0 da 20,0 s), tasto 3 a 24,2 s mai letto,
    Velocità 0 letta a 28,0 s, Velocità 1 decisa a ``decisione`` s e letta a ``letta_1`` s; VMC letta a Velocità 1."""
    _stati(hass, {
        "input_text.vmc_master_ultima_scelta_utente": f"00003|{I + 24.2}|scheda",
        "input_text.vmc_master_scelta_di_prima": f"00000|{I + 24.0}|scheda",
        "input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0": ("on", I + 20.0),
        "input_boolean.vmc_master_spia_velocita_0_co2_o_voc": ("off", I + 20.0),
        "input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia": "off",
        "input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia": "off",
        "sensor.vmc_master_status_ventola_lettura_codice_interpretato": "Velocità 1",
        "input_text.vmc_master_ultime_letture_velocita": f"{I + 28.0}|{I + letta_1}|0.0|0.0|0.0|0.0|0.0|0.0",
        "input_text.vmc_master_ultimi_comandi_automazione": "|".join(
            ["0.0", str(I + decisione)] + ["0.0"] * 6 + ["0.0", str(I + decisione)] + ["0.0"] * 6),
        "input_text.vmc_master_comandi_in_viaggio": latenza,
    })
    return Template(_variabile("tasto_mai_letto_inquinanti"), hass).async_render({"qc6": "A"}, parse_result=False).strip()


async def test_rilievo_inquinanti_tasto_superato(hass: HomeAssistant) -> None:
    """Il riavvio a Velocità 1 deciso 11,8 s dopo il tasto 3 e letto dopo: il tasto 3 non diventa la memoria degli
    Inquinanti (su e485c7a «3»)."""
    assert _inquinanti(hass) == ""


async def test_rilievo_inquinanti_decisione_riscritta(hass: HomeAssistant) -> None:
    """Il riavvio letto a 40,0 s e l'ora della decisione riscritta a 49,0 s dalla memoria degli 8 secondi (VMC già a 1):
    il tasto 3 non diventa la memoria degli Inquinanti (su e485c7a «3»)."""
    assert _inquinanti(hass, decisione=49.0) == ""


async def test_controllo_inquinanti(hass: HomeAssistant) -> None:
    # Velocità 1 decisa prima del tasto (comando d'avvio a 20,0 s, letto a 22,0 s): il tasto 3 resta, come prima
    assert _inquinanti(hass, decisione=20.0, letta_1=22.0) == "3"
    # Velocità 1 letta presto (26,0 s, prima del tempo della VMC dal tasto): il tasto 3 resta, come prima
    assert _inquinanti(hass, letta_1=26.0) == "3"
    # tempo di risposta con la «t»: come prima
    assert _inquinanti(hass, latenza="4.0t") == "3"
