"""10.3.15, giro 13 del controllo completo (agente g13-c): resti della Classe C dei giri 11 e 12.

1. App/App (12 casi C|CO2|s0|a2|L0.5|press|3 o 6|18.5|press|1|26.0-26.5): Inquinanti partiti da Velocità 0, comando 1
   d'avvio a 18,0 s, Velocità 3 dall'App nello stesso istante (letta a 18,95 s: il comando 1 resta in viaggio, latenza
   non ancora nota), Velocità 1 dall'App letta a 26,95 s, 8,95 s dopo l'invio del comando: il Registro (variabile
   ``spiegata``) la prendeva per l'arrivo del comando (con la latenza non nota toglieva la spiegazione solo dopo 10
   secondi) e la scelta si perdeva. Proposta B di g12-c: 8 secondi, come il Rimando della Scelta, che considera arrivato
   un comando in viaggio 8 secondi dopo l'ultimo invio.
2. Incrocio QC5/QC6 (7 casi, per esempio C|CO2|s3|a2|L0.5|card_u|0|17.0|card_u|1|18.2 e
   C|CO2|s3|a2|L3.7|card_u|0|17.0|press|1|19.0): tasto 0 premuto prima dello scadere dell'attesa dell'avvio degli
   Inquinanti (la velocità allo scadere: l'allerta parte da Velocità 0), letto nello stesso istante del comando d'avvio
   della Velocità 1 o dopo, prima che la VMC possa averlo eseguito; Velocità 1 scelta dopo lo scadere: con QC5 A conta
   dopo l'avvio, dove è la velocità dell'allerta e non cambia nulla (Foglio Logiche A27 N.B., E6). La variabile
   ``qc6_velocita_1_cambiata`` prendeva la lettura della Velocità 0 per un'altra velocità scelta durante l'allerta e la
   Velocità 1 restava anche a fine allerta.
3. La variabile ``qc6`` in un posto solo (variabili dell'automazione), anche per il caso della QC6 della fine degli
   Inquinanti (``tasto_mai_letto_inquinanti``); i 2 cicli gemelli «PdR Vel. 0 con Spia Free» (Lim. Δ PdR con la VMC a
   Velocità 0 e la Free sospesa): la scelta della Velocità 0, la velocità dell'allerta, non ferma più il ciclo (Foglio
   Logiche F6 «SE SI SCEGLIE VELOCITA' 0 NON CAMBIA NULLA», come i 48 cicli del giro 12).

Prove con i modelli resi da Home Assistant e dal codice tradotto della modalità nativa (devono dare lo stesso
risultato). Sulla base 6c7d9be le prove «rilievo» falliscono, le prove «controllo» passano.
"""

from __future__ import annotations

import time

import pytest
from homeassistant.core import HomeAssistant

from .test_b35_allerte import PARTENZA, SPIA_CO2, V1_PDR
from .test_v10312_rimando import _rendi
from .test_v10313_osservazioni import _automazione, _comuni, _letture, _passo
from .test_v10313_registro import SCELTA, _scelta, _scelte_lette, _sequenza
from .test_v10315_giro12_qc6_conferma import CASI_QC6, _metti, _stati_qc6

LETTURE = "input_text.vmc_master_ultime_letture_velocita"
COMANDI = "input_text.vmc_master_ultimi_comandi_automazione"
IN_VIAGGIO = "input_text.vmc_master_comandi_in_viaggio"


# ------------------------------------------------------------------------------------------- 1. App/App (Registro)
# VMC ferma; comando 1 d'avvio degli Inquinanti a 18,0 s (mai letto); Velocità 3 dall'App letta a 18,95 s
APP_APP = [("lettura", 0.0, 0), ("comando", 18.0, 1), ("lettura", 18.95, 3)]


@pytest.mark.parametrize("secondi", [26.0, 26.95, 27.5])
async def test_rilievo_app_app_8_secondi(hass: HomeAssistant, freezer, secondi: float) -> None:
    """La Velocità 1 dall'App letta 8-10 s dopo il comando 1, dopo la lettura di un'altra velocità, è una scelta (su
    6c7d9be era presa per l'arrivo del comando 1 e si perdeva: a fine Inquinanti tornava la Velocità 0)."""
    dopo = _sequenza(hass, freezer, [*APP_APP, ("lettura", secondi, 1)])
    assert _scelta(dopo[-1][SCELTA]) == ("00001", "lettura")
    assert _scelte_lette(dopo) == ["00003", "00001"]


@pytest.mark.parametrize(("nome", "eventi"), [
    # meno di 8 s dall'invio: può essere l'arrivo del comando (come prima)
    ("7,9 s dopo l'invio", [*APP_APP, ("lettura", 25.9, 1)]),
    # nessuna lettura di un'altra velocità dopo l'invio: è l'arrivo del comando (VMC lenta), niente scelta
    ("nessuna lettura in mezzo", [("lettura", 0.0, 0), ("comando", 18.0, 1), ("lettura", 26.95, 1)]),
])
async def test_controllo_app_app_comando_in_viaggio(hass: HomeAssistant, freezer, nome: str,
                                                     eventi: list[tuple]) -> None:
    dopo = _sequenza(hass, freezer, eventi)
    assert "00001" not in _scelte_lette(dopo), nome


# ------------------------------------------------------------------------------------- 2. incrocio QC5/QC6
def _stati_avvio(adesso: float, scelta: str, letture: dict[str, float], viaggio: str) -> dict[str, str]:
    """Inquinanti partiti da Velocità 0 (memoria della ripresa a Velocità 0 e comando d'avvio della Velocità 1 nello
    stesso istante, ``adesso``); ``scelta`` = «codice|secondi|fonte» (secondi dopo l'avvio); ``letture`` in secondi
    dopo l'avvio; ``viaggio`` = la lista dei comandi in viaggio (latenza in testa)."""
    codice, secondi, fonte = scelta.split("|")
    return {**_comuni("Velocità 1"), SPIA_CO2: "on", PARTENZA: "on", V1_PDR: "on",
            SCELTA: f"{codice}|{round(adesso + float(secondi), 1)}|{fonte}",
            LETTURE: _letture(**{k: round(adesso + v, 1) for k, v in letture.items()}),
            COMANDI: _letture(v1=adesso), IN_VIAGGIO: viaggio}


CASI_INCROCIO = {
    # rilievo (L0.5): tasto 0 prima dello scadere letto nello stesso istante dell'avvio, tasto 1 0,2 s dopo l'avvio
    "zero_letto_all_avvio": ("00001|0.2|scheda", {"v0": 0.0, "v1": 0.95, "v3": -20.0}, "1.0", "False"),
    # rilievo (L3.7): App 1 dopo lo scadere letta all'avvio, tasto 0 di prima letto 1,0 s dopo il comando d'avvio
    # (latenza 4,0 s: la VMC non può ancora averlo eseguito)
    "zero_letto_dopo_l_avvio": ("00001|0.0|lettura", {"v0": 1.0, "v1": 3.95, "v3": -26.0}, "4.0", "False"),
    # controllo (C|CO2|s0|a2|L0.5|card_u|0|18.5|card_u|1|18.6): comando d'avvio letto a 0,95 s, tasto 0 a 0,5 s letto
    # a 1,0 s (meno del tempo impiegato dalla VMC per l'ultimo comando), tasto 1 a 0,6 s: scelte dopo l'avvio
    "zero_scelto_dopo_l_avvio": ("00001|0.6|scheda", {"v0": 1.0, "v1": 2.0}, "1.3", "True"),
    # controllo: Velocità 0 scelta durante l'allerta (letta 5,95 s dopo il comando, già eseguito e letto) poi 1
    "zero_prima_del_riavvio": ("00001|7.0|scheda", {"v0": 5.95, "v1": 0.95, "v3": -20.0}, "1.0", "True"),
    # controllo: VMC ferma prima dell'allerta, Velocità 3 dall'App letta con il comando d'avvio in viaggio, poi 1
    "altra_velocita_in_viaggio": ("00001|8.0|lettura", {"v0": -100.0, "v3": 0.95, "v1": 8.0}, "", "True"),
}


@pytest.mark.parametrize("caso", list(CASI_INCROCIO))
async def test_incrocio_qc5_qc6(hass: HomeAssistant, caso: str) -> None:
    scelta, letture, viaggio, atteso = CASI_INCROCIO[caso]
    adesso = round(time.time(), 1) - 30
    _metti(hass, PARTENZA, "on", adesso)     # prima: lo stato «on» rimesso dopo non cambia l'ora del cambio
    for entita, stato in _stati_avvio(adesso, scelta, letture, viaggio).items():
        _metti(hass, entita, stato)
    passo = _passo("Punto QC6")
    assert _rendi(hass, passo["variables"]["qc6_velocita_1_cambiata"], {"qc6": "A"}).strip() == atteso, caso


# ------------------------------------------------------------------------------------- 3. qc6 in un posto solo
def _modelli_con(testo: str) -> list[str]:
    trovati: list[str] = []

    def visita(nodo) -> None:
        if isinstance(nodo, dict):
            for v in nodo.values():
                visita(v)
        elif isinstance(nodo, list):
            for v in nodo:
                visita(v)
        elif isinstance(nodo, str) and testo in nodo:
            trovati.append(nodo)

    visita(_automazione()["actions"])
    return trovati


def test_rilievo_qc6_in_un_posto_solo() -> None:
    """La scelta QC6 è fra le variabili dell'automazione; nessun modello la imposta da sé, e la usano la variabile
    della Spia Velocità 1 Inquinanti e il caso della QC6 della fine degli Inquinanti."""
    # giro 14 (g14-e): accanto a «qc6» c'è la scelta «qe4_qe6» del Calendario, anche lei in un posto solo
    assert _automazione()["variables"] == {"qc6": "A", "qe4_qe6": "A"}
    assert not _modelli_con("set qc6")
    usano = _modelli_con("qc6 == 'A'")
    # tre scelte T1 (f1): +1, la variabile «velocita_1_cambiata_non_memorizzata» della fine degli Inquinanti (la copia
    # del controllo della Spia Velocità 1 Inquinanti, per la Velocità 1 cambiata letta tardi): anche lei legge «qc6»
    assert len(usano) == 3
    assert sum("q6.cambiata" in u for u in usano) == 1 and sum("nd.dopo" in u for u in usano) == 2


@pytest.mark.parametrize(("qc6", "atteso"), [("A", "1"), ("B", "")])
async def test_rilievo_qc6_b_anche_a_fine_allerta(hass: HomeAssistant, qc6: str, atteso: str) -> None:
    """Il caso del giro 12 (tasto 0 e subito dopo tasto 1 dopo la memoria, mai letti) segue la variabile ``qc6``:
    con 'B' a fine allerta torna la Velocità 0 (su 6c7d9be il caso c'era anche con 'B')."""
    tasto, prima, letture, comandi, _ = CASI_QC6["tasto_0_poi_1"]
    adesso = time.time()
    _metti(hass, PARTENZA, "on", adesso - 60)
    for entita, stato in _stati_qc6(adesso, tasto, prima, letture, comandi).items():
        _metti(hass, entita, stato)
    passo = _passo("Tasto della finestra Telecomando premuto durante l'allerta Inquinanti")
    assert _rendi(hass, passo["variables"]["tasto_mai_letto_inquinanti"], {"qc6": qc6}).strip() == atteso


async def test_rilievo_qc6_b_velocita_1_cambiata(hass: HomeAssistant) -> None:
    """Con 'B' la Velocità 1 con la VMC a un'altra velocità non è una velocità cambiata (stesso caso del controllo
    «zero_prima_del_riavvio», vero con 'A')."""
    scelta, letture, viaggio, _ = CASI_INCROCIO["zero_prima_del_riavvio"]
    adesso = round(time.time(), 1) - 30
    _metti(hass, PARTENZA, "on", adesso)
    for entita, stato in _stati_avvio(adesso, scelta, letture, viaggio).items():
        _metti(hass, entita, stato)
    passo = _passo("Punto QC6")
    assert _rendi(hass, passo["variables"]["qc6_velocita_1_cambiata"], {"qc6": "B"}).strip() == "False"


# --------------------------------------------------------------------- 3. cicli «PdR Vel. 0 con Spia Free»
def _cicli_pdr_free() -> list[str]:
    """Le condizioni (until e Comando non eseguito) dei 2 cicli «PdR Vel. 0 con Spia Free … -> Imposta Velocità 0»."""
    trovati: list[str] = []

    def visita(nodo) -> None:
        if isinstance(nodo, dict):
            cond = nodo.get("conditions")
            if (isinstance(cond, list) and cond and isinstance(cond[0], dict)
                    and any(str(i).startswith("PdR Vel. 0 con Spia Free") and str(i).endswith("-> Imposta Velocità 0")
                            for i in (cond[0].get("id") or []))):
                for passo in nodo["sequence"]:
                    if "repeat" in passo:
                        trovati.extend(c["value_template"] for c in passo["repeat"]["until"])
                    elif "if" in passo:
                        trovati.extend(c["value_template"] for c in passo["if"])
                return
            for v in nodo.values():
                visita(v)
        elif isinstance(nodo, list):
            for v in nodo:
                visita(v)

    visita(_automazione()["actions"])
    return trovati


def test_rilievo_cicli_pdr_free_forma() -> None:
    cicli = _cicli_pdr_free()
    assert len(cicli) == 4
    for testo in cicli:
        assert "split('|')[0] != '00000')" in testo


@pytest.mark.parametrize("quale", ["allerta", "altra"])
async def test_cicli_pdr_free_scelta_della_velocita_0(hass: HomeAssistant, quale: str) -> None:
    """VMC letta alla velocità di prima del comando, scelta fatta 0,5 s dopo il comando: la Velocità 0 (rilievo) non
    ferma più il ciclo; un'altra velocità sì (controllo)."""
    adesso = round(time.time(), 1)
    for testo in _cicli_pdr_free():
        hass.states.async_set("sensor.vmc_master_status_ventola_lettura_codice_interpretato", "Velocità 3")
        hass.states.async_set("sensor.vmc_master_status_ventola", "VMGO,00003", timestamp=adesso - 5)
        hass.states.async_set(SCELTA, f"{'00000' if quale == 'allerta' else '00003'}|{adesso + 0.5}|scheda")
        hass.states.async_set("binary_sensor.vmc_master_black_out_rilevato", "off")
        reso = _rendi(hass, testo, {"vel_prima_del_comando": "Velocità 3", "ora_prima_del_comando": adesso}).strip()
        ferma = quale == "altra"
        if testo.strip().startswith("{{ not ("):     # condizione del Comando non eseguito: il contrario
            ferma = not ferma
        assert reso == str(ferma), quale
