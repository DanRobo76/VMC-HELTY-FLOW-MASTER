"""10.3.15, giro 11 del controllo completo (agente g11-c): Classe C fuori dalla QC5.

G5, bordo dei 4 secondi (12 casi della lista del giro 9, per esempio C|UMID|s0|a6|L0.5|card_u|1|38.5|card_u|0|43.0, e 4
casi «App» C|UMID|s0|a6|L0.5|press|{1,3}|44.0|{card_u,press}|0|48.0 della lista C_DIFETTODUR_): Umidità partita da
Velocità 0 (avvio Notturna), Velocità 1 scelta e letta, Velocità 0 scelta 4 secondi dopo la lettura. La memoria della
Velocità 1 scatta nello stesso decimo del tasto 0 e si scarta (la velocità letta è già cambiata): 4 secondi dopo la
memoria della Velocità 0 trovava l'Umidità «da 0» senza altre memorie e riportava la VMC alla Notturna. Foglio Logiche
A21: «SE INVECE PRIMA SI SCEGLIE UNA VELOCITA' DIVERSA DA QUELLA DI AVVIO E LA SI TIENE ALMENO 4 SECONDI, LA VELOCITA' 0
SCELTA DOPO VIENE MEMORIZZATA E LA VMC RESTA FERMA ANCHE A FINE UMIDITA'». Lo stesso con la VMC lenta (6 casi
C|UMID|s0|a6|L3.7|press|{1,3}|38.5|press|0|45.7-45.9): la Velocità 1 scelta dall'App è letta mentre il comando di avvio
è in viaggio e il suo arrivo la cancella.

QC6 «tasto dopo tasto» (12 dei 15 casi rimasti del giro 10): Inquinanti partiti da Velocità 0, tasto di un'altra
velocità e subito dopo tasto Velocità 1, eseguiti dalla VMC fra due letture (il primo tasto non è mai letto, resta fra i
comandi in viaggio), o scelta dall'App letta mentre il comando d'avvio della Velocità 1 era in viaggio e cancellata dal
suo arrivo: la Velocità 1 è una velocità cambiata [Foglio Logiche E6].

XAT|967|UMID|attesa|0|3: a fine Umidità (partita da 0, memoria Velocità 3, tasto della velocità di avvio nell'attesa
della fine) il passo «velocità tenuta» mandava la Velocità 3 e il ripristino la mandava di nuovo con la VMC già a 3.

Prove con i modelli resi da Home Assistant e dal codice tradotto della modalità nativa (devono dare lo stesso
risultato). Sulla base a7df234 le prove «rilievo» falliscono (condizione G5 assente; QC6 senza comandi in viaggio e
senza scelta cancellata; velocità tenuta = Velocità 3), le prove «controllo» passano.
"""

from __future__ import annotations

import time

import pytest
from homeassistant.core import HomeAssistant

from .test_b35_allerte import PARTENZA, SPIA_U0, SPIA_UMIDITA
from .test_v10312_rimando import _rendi
from .test_v10313_osservazioni import _automazione, _passo
from .test_v10315_tasto_mai_letto import ATTESA, _fine_umidita

LETTURE = "input_text.vmc_master_ultime_letture_velocita"
COMANDI = "input_text.vmc_master_ultimi_comandi_automazione"
SCELTA = "input_text.vmc_master_ultima_scelta_utente"
IN_VIAGGIO = "input_text.vmc_master_comandi_in_viaggio"
AVVIO = "input_select.vmc_master_speed_umidita"


def _metti(hass: HomeAssistant, entita: str, stato: str, ora: float | None = None) -> None:
    hass.states.async_set(entita, stato, timestamp=ora)
    if entita.startswith("input_boolean."):
        # la modalità nativa legge le spie come binary_sensor (stesso nome)
        hass.states.async_set(entita.replace("input_boolean.", "binary_sensor."), stato, timestamp=ora)
    if entita == AVVIO:
        hass.states.async_set("select.vmc_master_speed_umidita", stato, timestamp=ora)


def _ore(t0: float, ore: dict[str, float]) -> str:
    return "|".join(str(round(t0 + ore[f"v{i}"], 1)) if f"v{i}" in ore else "0.0" for i in range(8))


# ------------------------------------------------------------------------------------------------ G5
def _condizione_g5() -> str:
    passo = _passo("Umidità che ha avviato la VMC da Velocità 0 e VMC ancora (o di nuovo) a 0")
    (cond,) = [c for c in passo["if"] if "GIRO 11" in str(c.get("alias", "")) or "TIMING della" in str(c.get("alias", ""))]
    return cond["value_template"]


def test_g5_condizione_in_un_posto() -> None:
    passo = _passo("Umidità che ha avviato la VMC da Velocità 0 e VMC ancora (o di nuovo) a 0")
    assert len(passo["if"]) == 2
    assert "LA SI TIENE ALMENO 4 SECONDI, LA VELOCITA' 0 SCELTA DOPO VIENE MEMORIZZATA" in passo["if"][1]["alias"]
    assert str(_automazione()["actions"]).count("LA SI TIENE ALMENO 4 SECONDI, LA VELOCITA' 0 SCELTA DOPO") == 1


@pytest.mark.parametrize(("nome", "scelta", "fonte", "letture", "comandi", "atteso"), [
    # rilievo: Velocità 1 letta a 1,0 s (Notturna del comando di avvio letta nello stesso decimo), tasto 0 a 5,0 s ->
    # la Velocità 0 si memorizza (la condizione del riavvio è falsa)
    ("tasto_al_bordo", 5.0, "scheda", {"v1": 1.0, "v6": 1.0}, {"v6": 0.0}, False),
    # rilievo: Velocità 0 scelta dall'App (ora della scelta = lettura) 5,0 s dopo la lettura della Velocità 1
    ("app_5_secondi", 6.0, "lettura", {"v0": 6.0, "v1": 1.0, "v6": 1.0}, {"v6": 0.0}, False),
    # controllo: Velocità 0 dall'App letta 4,0 s dopo la Velocità 1: Home Assistant non sa se è stata scelta prima dei
    # 4 secondi (la lettura arriva fino a 1 secondo dopo la scelta): la VMC riparte alla velocità di avvio (come prima)
    ("app_al_bordo", 5.0, "lettura", {"v0": 5.0, "v1": 1.0, "v6": 1.0}, {"v6": 0.0}, True),
    # rilievo: VMC lenta, Velocità 1 dall'App letta a 1,0 s, comando di avvio (0,0 s) letto a 4,0 s, tasto 0 a 7,8 s
    ("cancellata_dal_comando", 7.8, "lettura", {"v0": 7.8, "v1": 1.0, "v6": 4.0}, {"v6": 0.0}, False),
    # controllo: Velocità 1 tenuta 3,9 s -> la VMC riparte alla velocità di avvio (come prima)
    ("tenuta_meno_di_4", 4.9, "scheda", {"v1": 1.0, "v6": 0.5}, {"v6": 0.0}, True),
    # controllo: la velocità letta prima dello 0 è quella di avvio scelta dall'utente -> riparte (come prima)
    ("avvio_scelto", 9.0, "scheda", {"v1": 1.0, "v6": 4.0}, {"v6": -30.0}, True),
    # controllo: la velocità letta prima dello 0 è portata da un comando dell'automazione -> riparte (come prima)
    ("comando", 9.0, "scheda", {"v1": 1.0, "v6": 0.5}, {"v1": 0.5, "v6": 0.0}, True),
    # controllo: velocità letta prima dell'avvio dell'Umidità -> riparte (come prima)
    ("prima_dell_avvio", 9.0, "scheda", {"v1": -10.0, "v6": -20.0}, {}, True),
    # controllo: l'ultima scelta non è la Velocità 0 (per esempio VMC ferma per un altro motivo) -> come prima
    ("non_scelta", 9.0, "", {"v1": 1.0, "v6": 0.5}, {"v6": 0.0}, True),
])
async def test_g5_velocita_tenuta_4_secondi(hass: HomeAssistant, nome: str, scelta: float, fonte: str,
                                           letture: dict[str, float], comandi: dict[str, float], atteso: bool) -> None:
    t0 = round(time.time() - 60, 1)
    _metti(hass, SPIA_UMIDITA, "on", t0)
    _metti(hass, AVVIO, "Notturna")
    _metti(hass, SCELTA, f"00000|{t0 + scelta:.1f}|{fonte}" if fonte else f"00003|{t0 - 50:.1f}|scheda")
    _metti(hass, LETTURE, _ore(t0, letture))
    _metti(hass, COMANDI, _ore(t0, comandi))
    # giro 14 (g14-fc): la condizione usa anche la variabile dell'automazione «lettura_ripartenza_black_out» (0 = nessun
    # Black-Out: la memoria del Black-Out non c'è in questi casi)
    reso = _rendi(hass, _condizione_g5(), {"lettura_ripartenza_black_out": 0})
    assert (reso.strip() == "True") is atteso, nome


# ------------------------------------------------------------------------------------------------ QC6
@pytest.mark.parametrize(("nome", "scelta", "letture", "comandi", "in_viaggio", "atteso"), [
    # rilievo: tasto 0 a 6,0 s e tasto 1 a 6,6 s mai letti (la VMC li esegue fra due letture): il tasto 0 è ancora fra
    # i comandi in viaggio
    ("tasto_mai_letto", 6.6, {"v0": -100.0, "v1": 4.0}, {"v1": 0.0}, "4.0|0@{6.0}|1@{6.6}", True),
    # rilievo: Velocità 3 dall'App letta a 1,0 s con il comando d'avvio (0,0 s) in viaggio, letto a 4,0 s; tasto 1 a 7,1 s
    ("app_cancellata", 7.1, {"v0": -100.0, "v1": 4.0, "v3": 1.0}, {"v1": 0.0}, "4.0|1@{7.1}", True),
    # controllo: dopo il tasto 0 l'automazione ha mandato la Velocità 1 (6,3 s): la VMC va a 1 prima della scelta
    ("comando_dopo_il_tasto", 6.6, {"v0": -100.0, "v1": 4.0}, {"v1": 6.3}, "4.0|0@{6.0}|1@{6.3}|1@{6.6}", False),
    # controllo: il tasto in viaggio è più vecchio dell'ultimo passaggio letto (arrivato prima della lettura: tempo
    # della VMC 0,5 s); quattro scelte Q3 (c2): prima con il tempo 4,0 s, ma il tasto mandato 1 s prima della lettura
    # della Velocità 1 non era ancora arrivato (caso qui sotto)
    ("tasto_vecchio", 6.6, {"v0": -100.0, "v1": 4.0}, {"v1": 0.0}, "0.5|0@{3.0}|1@{6.6}", False),
    # rilievo, quattro scelte Q3 (c2): tasto 0 mandato meno del tempo della VMC (4,0 s) prima della lettura della
    # Velocità 1, mai letto: la lettura è arrivata prima del tasto (R2), la VMC esegue lo 0 dopo di lei e la Velocità 1
    # scelta dopo è una velocità cambiata (Foglio E6, QC6 = A; su e2b5fa7 «VMC già a Velocità 1»)
    ("tasto_meno_del_tempo", 6.6, {"v0": -100.0, "v1": 4.0}, {"v1": 0.0}, "4.0|0@{3.0}|1@{6.6}", True),
    # controllo: la Velocità 3 è letta prima del comando d'avvio (non cancellata da un comando in viaggio)
    ("app_prima_del_comando", 7.1, {"v0": -100.0, "v1": 4.0, "v3": -1.0}, {"v1": 0.0}, "4.0|1@{7.1}", False),
    # controllo: VMC già a Velocità 1, nessun altro tasto: non cambia nulla (come prima)
    ("gia_a_uno", 7.1, {"v0": -100.0, "v1": 4.0}, {"v1": 0.0}, "4.0|1@{7.1}", False),
])
async def test_qc6_tasto_mai_letto_e_scelta_cancellata(hass: HomeAssistant, nome: str, scelta: float,
                                                       letture: dict[str, float], comandi: dict[str, float],
                                                       in_viaggio: str, atteso: bool) -> None:
    t0 = round(time.time() - 60, 1)
    _metti(hass, PARTENZA, "on", t0)
    _metti(hass, SCELTA, f"00001|{t0 + scelta:.1f}|scheda")
    _metti(hass, LETTURE, _ore(t0, letture))
    _metti(hass, COMANDI, _ore(t0, comandi))
    viaggio = in_viaggio
    for d in ("3.0", "6.0", "6.3", "6.6", "7.1"):
        viaggio = viaggio.replace("{" + d + "}", f"{t0 + float(d):.1f}")
    _metti(hass, IN_VIAGGIO, viaggio)
    passo = _passo("Punto QC6")
    reso = _rendi(hass, passo["variables"]["qc6_velocita_1_cambiata"], {})
    assert (reso.strip() == "True") is atteso, nome


# ------------------------------------------------------------------------------------------------ XAT|967
@pytest.mark.parametrize(("nome", "letture", "atteso"), [
    # rilievo: Umidità partita da 0 (avvio Velocità 4), Velocità 3 letta dopo l'avvio e memorizzata, tasto 4 (avvio)
    # nell'attesa della fine, VMC a 4: il ripristino rimanda la memoria, il passo non manda nulla (prima Velocità 3)
    ("memoria_letta_dopo_l_avvio", {"v3": -80.0}, ""),
    # controllo: memoria della Velocità 3 mai letta dopo l'avvio (tasto mai letto memorizzato). Giro «tre scelte» T1
    # (f2, gruppo D di g1-umid): l'Umidità partita da 0 con un'altra velocità memorizzata non è più «in moto», il
    # ripristino rimanda la Velocità 3 e il passo non manda nulla (sempre un solo comando Velocità 3:
    # tests/test_t1_f2_partita_in_moto.py); prima l'Umidità era «in moto» e la Velocità 3 la mandava il passo
    ("memoria_mai_letta", {"v3": -150.0}, ""),
    # controllo: velocità di avvio scelta dall'App (il Rimando della Scelta la rimanderebbe dopo il comando del
    # ripristino, XAT|3009): il passo manda la Velocità 3 (come prima)
    ("scelta_dall_app", {"v3": -80.0, "app": True}, "Velocità 3"),
    # controllo: un tasto ancora in viaggio verso la VMC: il passo manda la Velocità 3 (come prima)
    ("tasto_in_viaggio", {"v3": -80.0, "viaggio": True}, "Velocità 3"),
])
async def test_xat967_velocita_tenuta_senza_comando_doppio(hass: HomeAssistant, nome: str, letture: dict,
                                                           atteso: str) -> None:
    vecchia = time.time() - 300
    for s in ("1", "2", "4", "notturna", "iperventilazione", "freecooling"):
        _metti(hass, f"input_boolean.vmc_master_spia_umidita_velocita_{s}", "off", vecchia)
    app = letture.pop("app", False)
    viaggio = letture.pop("viaggio", False)
    stati = _fine_umidita(hass, 3, 4, 4, ATTESA, avvio=4, da_zero=True, **letture)
    if app:
        stati[SCELTA] = stati[SCELTA].replace("|scheda", "|lettura")
    stati[IN_VIAGGIO] = f"1.0|4@{time.time() + 1.0:.1f}" if viaggio else "1.0"
    for entita, stato in stati.items():
        _metti(hass, entita, stato) if entita == AVVIO else hass.states.async_set(entita, stato)
    passo = _passo("Velocità in uso, o in viaggio verso la VMC, al momento della velocità dell'allerta")
    variabili = {"trigger": {"id": "spia_umidita_off", "platform": "template"}}
    assert _rendi(hass, passo["variables"]["velocita_tenuta"], variabili).strip() == atteso, nome


def test_spie_usate() -> None:
    # le spie lette dalle prove sono quelle dell'Umidità della base
    assert SPIA_U0.endswith("spia_umidita_velocita_0")
