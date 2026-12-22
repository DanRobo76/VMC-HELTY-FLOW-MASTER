"""10.3.15, giro 10 (g10-c1, Classe C del controllo completo): resti del Registro Comandi e Scelte e del Rimando.

1. QC1 A con la regola R2 del Registro (56 casi: C|CONG|s3|a2|L3.7|card_u|0|25.0|press|1 o 6|25.1..27.0 e
   C|CONG|s3|a2|L3.7|press|1 o 6|25.0|card_u|0|25.1..25.8). Foglio Logiche C6 «SE SI SCEGLIE VELOCITA' 0 NON CAMBIA
   NULLA», QC1 proposta A. Tasto Velocità 0 della finestra Telecomando durante il Congelamento e Velocità 1 dall'App
   Air Guard letta dopo il tasto, quando il tasto è ancora in viaggio verso una VMC lenta: la regola R2 della 10.3.14
   (XAT|300: una velocità letta prima che la VMC possa avere eseguito il tasto è stata scelta prima del tasto e l'ultima
   scelta resta il tasto) la buttava; ma con il Congelamento lo 0 non cambia nulla, quindi in tutti e due gli ordini
   vale la velocità dall'App: ora è la scelta (variabile ``tasto_non_eseguito``, non con il tasto 0 premuto durante il
   Congelamento). Prima a fine allerta la VMC tornava alla velocità di prima dell'allerta.
2. Lettura «spiegata» da un comando già superato con la latenza non nota (4 casi C|PDR|s3|a2|L0.5|press|1 o
   6|26.5|press|0|34.3 o 34.5): comando 0 d'avvio del Lim. Δ PdR a 26,0 s, Velocità 1 dall'App letta a 27,0 s, Velocità 0
   dall'App letta a 38,95 s: era presa per l'arrivo del comando 0 (ancora nella lista per 20 s) e la scelta si perdeva.
   Ora (variabile ``spiegata``) con la latenza non nota un comando non spiega la lettura della sua velocità arrivata
   almeno 10 secondi dopo l'invio se dopo l'invio è stata letta un'altra velocità (come «latenza + 10 secondi» con la
   latenza 0). Giro 13 (g13-c, App/App): 8 secondi, come il Rimando della Scelta.
3. G1b «App, App» nello stesso decimo (4 casi C|CO2|s0|a2|L3.7|press|1|18.5|press|3 o 6|19.0 e
   C|UMID|s0|a6|L3.7|press|6|38.5|press|1 o 3|39.0): la prima scelta letta a 18,95 s (19,0 al decimo) e la seconda a
   19,0 s; la regola ``arrivo_comando_gia_letto`` del giro 9 chiedeva l'altra scelta annotata DOPO la lettura: ora anche
   nello stesso decimo.
4. G2 (6 casi C|CONG|s3|a2|L0.5 o L3.7|card_u|0, 1 o 6|9.0|card_u|0|9.9): tasto Velocità 0 nello stesso decimo
   dell'inizio del Congelamento (vale come scelta durante l'allerta) ma col Rimando partito prima dell'inizio: la
   regola QC1 (``qc1_scelta_prima_dello_zero``) non vedeva l'allerta e il tasto di prima (mai letto, la velocità in uso)
   si perdeva: a fine allerta tornava la velocità di prima dei due tasti. Ora il Rimando guarda di nuovo dopo 1
   secondo (variabile ``qc1_zero_all_inizio``).

Sulla base e5f13d9 falliscono le prove con «rilievo» nel nome; passano quelle con «controllo».
"""

from __future__ import annotations

import time

import pytest
from homeassistant.core import HomeAssistant

from .test_v10312_rimando import _rendi, _rimando, _Stato
from .test_v10313_registro import INIZIO, SCELTA, _scelta, _scelte_lette, _sequenza
from .test_v10315_scelta_dopo_scelta import CHIAVI, SPIA_GELO, _imposta, _memoria

LETTURE = "input_text.vmc_master_ultime_letture_velocita"


def _congelamento(hass: HomeAssistant, stato: str, secondi: float) -> None:
    """Spia del Congelamento (package e nativa) ``stato`` dall'istante ``secondi`` della sequenza."""
    _imposta(hass, SPIA_GELO, stato, INIZIO + secondi)


# ------------------------------------------------------------------------------------- 1. QC1 A con la regola R2
# VMC a 3; comando 0 del Congelamento a 10,0 s, letto a 14,0 s (latenza 4,0 s); tasto 0 a 25,0 s; ripristino 3 a 26,0 s;
# Velocità 1 dall'App letta a 27,0 s, con il tasto 0 ancora in viaggio (mandato 2,0 s prima, meno della latenza)
R2 = [("lettura", 0.0, 3), ("comando", 10.0, 0), ("lettura", 14.0, 0), ("tasto", 25.0, 0), ("comando", 26.0, 3),
      ("lettura", 27.0, 1)]


@pytest.mark.parametrize(("nome", "eventi", "spia", "dalle"), [
    ("finito dopo il tasto (fine-)", R2, "off", 26.0),
    ("ancora in corso", R2, "on", 10.0),
    # VMC a 1 (comando 1 a 2,0 s letto a 6,0 s: latenza 4,0 s), tasto 0 nello stesso decimo dell'inizio, App 6
    ("tasto nello stesso decimo dell'inizio", [("lettura", 0.0, 3), ("comando", 2.0, 1), ("lettura", 6.0, 1),
                                               ("tasto", 10.0, 0), ("lettura", 11.0, 6)], "on", 10.0),
])
async def test_rilievo_zero_nel_congelamento_poi_app(hass: HomeAssistant, freezer, nome: str, eventi: list[tuple],
                                                    spia: str, dalle: float) -> None:
    """Il tasto 0 durante il Congelamento non cambia nulla: la velocità letta dopo è la scelta (su e5f13d9 l'Ultima
    Scelta restava il tasto 0 e la velocità dall'App si perdeva)."""
    _congelamento(hass, spia, dalle)
    dopo = _sequenza(hass, freezer, eventi)
    assert _scelta(dopo[-1][SCELTA]) == (f"0000{eventi[-1][2]}", "lettura"), nome


@pytest.mark.parametrize(("nome", "eventi", "spia", "dalle"), [
    # XAT|300 (regola R2): nessuna allerta, la velocità letta è stata scelta prima del tasto, che resta l'ultima scelta
    ("senza congelamento", R2, "off", -100.0),
    # Congelamento finito nello stesso decimo del tasto: il tasto vale come premuto dopo il ripristino (decisione 7)
    ("tasto nello stesso decimo della fine", R2, "off", 25.0),
    # Congelamento iniziato dopo il tasto
    ("congelamento iniziato dopo il tasto", R2, "on", 25.5),
    # tasto di un'altra velocità durante il Congelamento: R2 come prima
    ("tasto 6", [*R2[:3], ("tasto", 25.0, 6), ("comando", 26.0, 3), ("lettura", 27.0, 1)], "on", 10.0),
])
async def test_controllo_r2_come_prima(hass: HomeAssistant, freezer, nome: str, eventi: list[tuple], spia: str,
                                      dalle: float) -> None:
    _congelamento(hass, spia, dalle)
    dopo = _sequenza(hass, freezer, eventi)
    assert _scelta(dopo[-1][SCELTA]) == (f"0000{eventi[3][2]}", "scheda"), nome


# ------------------------------------------------------------- 2. comando superato con la latenza non nota (PdR)
# VMC a 3; comando 0 d'avvio del Lim. Δ PdR a 26,0 s, eseguito ma mai letto; Velocità 1 dall'App letta a 27,0 s
PDR = [("lettura", 0.0, 3), ("comando", 26.0, 0), ("lettura", 27.0, 1)]


@pytest.mark.parametrize("secondi", [34.3, 36.0, 38.9, 45.0])
async def test_rilievo_comando_superato_con_latenza_non_nota(hass: HomeAssistant, freezer, secondi: float) -> None:
    """La Velocità 0 dall'App letta almeno 8 s (giro 13; prima 10 s) dopo il comando 0, dopo la lettura di un'altra
    velocità, è una scelta (su e5f13d9 era presa per l'arrivo del comando 0 e si perdeva)."""
    _congelamento(hass, "off", -100.0)
    dopo = _sequenza(hass, freezer, [*PDR, ("lettura", secondi, 0)])
    assert _scelta(dopo[-1][SCELTA]) == ("00000", "lettura")
    assert _scelte_lette(dopo) == ["00001", "00000"]


@pytest.mark.parametrize(("nome", "eventi"), [
    # meno di 8 s dall'invio (giro 13; prima 10 s): può essere l'arrivo del comando
    ("7,9 s dopo l'invio", [*PDR, ("lettura", 33.9, 0)]),
    # nessuna lettura di un'altra velocità dopo l'invio: è l'arrivo del comando (VMC lenta), niente scelta
    ("nessuna lettura in mezzo", [("lettura", 0.0, 3), ("comando", 26.0, 0), ("lettura", 38.9, 0)]),
])
async def test_controllo_comando_ancora_in_viaggio(hass: HomeAssistant, freezer, nome: str, eventi: list[tuple]) -> None:
    _congelamento(hass, "off", -100.0)
    dopo = _sequenza(hass, freezer, eventi)
    assert "00000" not in _scelte_lette(dopo), nome


# ------------------------------------------------------------------------- 3. G1b «App, App» nello stesso decimo
# VMC ferma; comando 1 a 18,0 s; App 1 letta a 19,0 s (presa per l'esecuzione); App 3 letta nello stesso decimo;
# arrivo del comando 1 letto a 22,0 s
G1B = [("lettura", 0.0, 0), ("comando", 18.0, 1), ("lettura", 19.0, 1), ("lettura", 19.0, 3), ("lettura", 22.0, 1)]


async def test_rilievo_arrivo_del_comando_stesso_decimo(hass: HomeAssistant, freezer) -> None:
    """L'arrivo del comando 1 dopo la scelta 3 dello stesso decimo non è una scelta (su e5f13d9 la Velocità 3 si
    perdeva)."""
    _congelamento(hass, "off", -100.0)
    dopo = _sequenza(hass, freezer, G1B)
    assert _scelta(dopo[-1][SCELTA]) == ("00003", "lettura")
    assert _scelte_lette(dopo) == ["00003"]


async def test_controllo_arrivo_del_comando_decimo_dopo(hass: HomeAssistant, freezer) -> None:
    """La regola del giro 9 (altra scelta letta un decimo dopo) resta."""
    _congelamento(hass, "off", -100.0)
    dopo = _sequenza(hass, freezer, [*G1B[:3], ("lettura", 19.1, 3), G1B[4]])
    assert _scelta(dopo[-1][SCELTA]) == ("00003", "lettura")


# ------------------------------------------------------- 4. G2: tasto 0 nello stesso decimo dell'inizio del Congelamento
def _modello_g2() -> str:
    blocchi = [p["variables"] for p in _rimando()["actions"] if "variables" in p]
    trovati = [b["qc1_zero_all_inizio"] for b in blocchi if "qc1_zero_all_inizio" in b]
    assert trovati, "manca la variabile qc1_zero_all_inizio del Rimando della Scelta"
    return trovati[0]


def _g2(hass: HomeAssistant, prima: str, zero: float = 0.0, memoria: int = 3, qc1: str = "", allerta: str = "",
        letta: float | None = None) -> str:
    """Congelamento iniziato 1 s fa (memoria ``memoria``); tasto 0 a ``zero`` secondi dall'inizio (Rimando partito
    allora, 1 s fa); ``prima`` = stato precedente dell'Ultima Scelta con l'ora rispetto all'inizio («1|-0.9|scheda»);
    ``letta`` = una lettura a quei secondi dall'inizio."""
    adesso = time.time()
    inizio = adesso - 1.0
    _imposta(hass, SPIA_GELO, "on", inizio)
    for k in range(8):
        _imposta(hass, _memoria(k), "on" if k == memoria else "off", inizio)
    ore = ["0"] * 8
    if letta is not None:
        ore[1] = str(round(inizio + letta, 1))
    hass.states.async_set(LETTURE, "|".join(ore))
    v, ora, fonte = prima.split("|")
    da = f"0000{v}|{round(inizio + float(ora), 1)}|{fonte}"
    ts = round(inizio + zero, 1)
    variabili = {"trigger": {"from_state": _Stato(da), "to_state": _Stato(f"00000|{ts}|scheda")},
                 "codice": "00000", "ts_scelta": ts, "allerta_scelta": allerta,
                 "qc1_scelta_prima_dello_zero": qc1}
    return _rendi(hass, _modello_g2(), variabili).strip()


@pytest.mark.parametrize(("prima", "attesa"), [
    ("1|-0.9|scheda", "1"),        # C|CONG|s3|a2|L0.5|card_u|1|9.0|card_u|0|9.9
    ("6|-0.9|scheda", "notturna"),
    ("0|-0.9|scheda", "0"),        # tasto 0 poi tasto 0: la velocità in uso è lo 0
])
async def test_rilievo_zero_nello_stesso_decimo_dell_inizio(hass: HomeAssistant, prima: str, attesa: str) -> None:
    """Il tasto premuto prima e mai letto diventa la memoria del Congelamento (su e5f13d9 la variabile non c'era e a
    fine allerta tornava la velocità di prima dei due tasti)."""
    assert _g2(hass, prima) == attesa


@pytest.mark.parametrize(("nome", "prima", "argomenti"), [
    ("la regola QC1 l'ha già vista", "1|-0.9|scheda", {"qc1": "1", "allerta": "congelamento"}),
    ("allerta già in corso alla scelta", "1|-0.9|scheda", {"allerta": "congelamento"}),
    ("tasto 0 un decimo prima dell'inizio", "1|-1.0|scheda", {"zero": -0.1}),
    ("scelta di prima dall'App", "1|-0.9|lettura", {}),
    ("scelta di prima letta prima dell'inizio", "1|-0.9|scheda", {"letta": -0.5}),
    ("scelta di prima uguale alla memoria", "3|-0.9|scheda", {}),
    ("scelta di prima oltre 12 s prima", "1|-12.5|scheda", {}),
])
async def test_controllo_zero_all_inizio_senza_correzione(hass: HomeAssistant, nome: str, prima: str,
                                                         argomenti: dict) -> None:
    assert _g2(hass, prima, **argomenti) == "", nome


async def test_rilievo_passo_g2_nel_rimando() -> None:
    """Il passo accende la memoria del Congelamento del tasto di prima e poi spegne le altre, dopo l'attesa di 1 secondo
    del Rimando."""
    azioni = _rimando()["actions"]
    (i,) = [n for n, p in enumerate(azioni) if "variables" in p and "qc1_zero_all_inizio" in p["variables"]]
    attesa = azioni[i - 1]
    assert "delay" in attesa["then"][0]
    passo = azioni[i + 1]
    assert "qc1_zero_all_inizio != ''" in passo["if"][0]["value_template"]
    accendi, spegni = passo["then"]
    assert accendi["action"] == "input_boolean.turn_on" and spegni["action"] == "input_boolean.turn_off"
    assert all(f"_{k}_congelamento" in spegni["target"]["entity_id"] for k in CHIAVI)
