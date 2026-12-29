"""10.3.15, punto 7 (decisione del proprietario del 16-12-2026: «vale il tasto per TUTTE le allerte»): tasto della
finestra Telecomando premuto nello stesso decimo di secondo in cui parte il ripristino di fine allerta.

Esempio (RZD|1694): VMC a 4, il Δ Temp. la porta a 1; a 20,89 s, 4 s dopo il rientro, parte il ripristino a 4 e nello
stesso istante, un attimo prima, si preme Velocità 1 nella finestra Telecomando. La VMC esegue il tasto e poi il
ripristino. Nella 10.3.14 il Rimando della Scelta vedeva la Velocità 1 «scelta nell'attesa della fine» (la memoria del Δ
Temp. era ancora accesa) e non la rimandava (Foglio D6, A27 N.B., punto 11: nell'attesa la velocità dell'allerta non
cambia nulla): la VMC finiva a 4. Con il Congelamento, gli Inquinanti e l'Umidità il tasto dello stesso decimo vale già
(la VMC finisce al tasto), e così con il tasto premuto 0,05 s dopo. Lo stesso con il Lim. Δ PdR e la Velocità 0.

Dalla 10.3.15 il tasto dello stesso decimo del ripristino vale come premuto subito dopo:
1. Rimando della Scelta: la condizione «velocità dell'allerta scelta nell'attesa della fine -> niente da rimandare» non
   vale se la memoria del Δ Temp. o del Lim. Δ PdR (quella che alla scelta diceva «nell'attesa») è spenta e si è spenta
   nello stesso decimo della scelta (il ripristino). Con la velocità dell'allerta scelta nell'attesa il Rimando guarda
   dopo 1 secondo anche con un altro comando già in viaggio (variabile ``nell_attesa_alla_scelta``): il ripristino dello
   stesso decimo può partire subito dopo la scelta. Una scelta nell'attesa (un decimo prima o più) non cambia nulla, come
   prima (punto 11). Solo con il tasto della finestra Telecomando (fonte scheda): la velocità scelta con l'App o con il
   telecomando della VMC (fonte lettura) Home Assistant la vede solo alla lettura, e quella dello stesso decimo del
   ripristino è la lettura allo scadere dell'attesa, fatta prima del comando di ripristino: scelta nell'attesa, come
   prima (P7I|211).
2. Gemella con gli Inquinanti in corso (ramo ``inquinanti_co2_voc_on``, ripartenza degli Inquinanti 8 s dopo la fine del
   Congelamento o del Δ Temp., il ritorno ON-Line o il Black-Out): «velocità scelta dopo l'evento» si confronta al decimo
   (l'ora della scelta è al decimo, quella dell'evento è esatta): una scelta nello stesso decimo del ripristino è dopo
   l'evento. Nella 10.3.14, con la scelta registrata a un decimo arrotondato per difetto, la memoria Inquinanti di prima
   restava e la VMC tornava alla velocità di prima (P7C|764: Δ Temp. con la CO₂, tasto Velocità 3 0,02 s dopo il
   ripristino a 2, VMC veloce: finiva a 2). Solo per il tasto della finestra Telecomando: la velocità letta dalla VMC
   (App o telecomando della VMC) si confronta come prima, con l'ora della lettura.

3. Rilettura allo scadere dell'attesa della fine allerta (automazione principale, primo passo): con la VMC a un'altra
   velocità (per esempio Y scelta durante l'allerta) il tasto della velocità dell'allerta è un cambio vero e la
   rilettura lo aspettava 2 s; poi il ripristino lo leggeva come «velocità dell'allerta scelta nell'attesa» e rimandava Y
   (P7Y|12: Δ Temp. da 2, Y = 3 scelta 1,5 s prima della fine, tasto Velocità 1 0,03 s prima del ripristino: finiva a 3,
   col tasto 0,05 s dopo a 1). Dalla 10.3.15 il tasto della velocità dell'allerta premuto nello stesso decimo della
   rilettura allo scadere dell'attesa (ora della rilettura, con cui parte il ripristino; con l'automazione occupata la
   rilettura arriva dopo la scadenza e il tasto della scadenza è nell'attesa: si aspetta come prima, P7U|13) non si
   aspetta: il ripristino parte subito con la velocità letta
   prima del tasto, come col tasto 0,05 s dopo, e spegne la memoria nello stesso decimo (punto 1). Velocità dell'allerta:
   Velocità 1 del Δ Temp.; Velocità 0 del Lim. Δ PdR e, con gli Inquinanti in corso, anche la Velocità 1 (il ripristino
   del PdR con gli Inquinanti non tiene come scelta né la 0 né la 1); velocità di avvio dell'Umidità partita da
   Velocità 0. Gli altri tasti e gli altri eventi si aspettano come prima.

Le prove con «rilievo» nel nome falliscono su 35a8213 (10.3.14) e passano dalla 10.3.15; quelle con «regola» passano su
tutte e due (punto 11 e scelte di altre velocità: come prima). Le condizioni sono rese da Home Assistant e dal motore
nativo (``_rendi``: stesso risultato); le prove «automazione_vera» fanno girare il Rimando della Scelta del package in
Home Assistant con l'orologio finto.
"""

from __future__ import annotations

import time
from datetime import datetime, timedelta, timezone

import pytest
from homeassistant.core import HomeAssistant
from homeassistant.helpers.template import Template

from custom_components.vmc_master.nativa.tabelle import DOMANI
from tests.test_v10312_rimando import (
    COMANDI,
    CONFRONTO_PDR,
    DELTA,
    GREZZA,
    INTERFACCIA,
    LETTA,
    MEMORIE,
    MEMORIZZATA,
    NOMI,
    SCELTA,
    SPIA_DELTA,
    SPIA_INQUINANTI,
    _automazione,
    _avanza,
    _comandi,
    _imposta,
    _ora,
    _prepara_rimando,
    _rendi,
    _rimando,
    _ventola,
)
from tests.test_v10314_rimando_registro import _cerca

CHIAVI = ["0", "1", "2", "3", "4", "iperventilazione", "notturna", "freecooling"]
SPIA_CONGELAMENTO = "input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia"
BLACK_OUT_CALENDARIO = "input_boolean.vmc_master_spia_calendario_black_out"
IP_INTERFACCIA = "sensor.vmc_master_status_ip_interfaccia"
PARTENZA_DA_0 = "input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0"
IMPOSTA = {"delta": 1, "pdr": 0}


def _alle(hass: HomeAssistant, entity_id: str, stato: str, ora: float) -> None:
    """Stato con l'ora dell'ultimo cambio (last_changed), anche nell'aiutante della modalità nativa (il codice tradotto
    legge quello: input_boolean -> binary_sensor)."""
    hass.states.async_set(entity_id, stato, timestamp=ora)
    dominio, nome = entity_id.split(".", 1)
    domani = DOMANI.get(f"{dominio}.{nome.removeprefix('vmc_master_')}")
    if domani and domani not in ("interna", dominio):
        hass.states.async_set(f"{domani}.{nome}", stato, timestamp=ora)


# ------------------------------------------------------------------------------------------------ 1. Rimando della Scelta
class _NuovaScelta:
    """Lo stato nuovo dell'Ultima Scelta che avvia il Rimando (``trigger.to_state``): «CODICE|ORA|FONTE»."""

    def __init__(self, codice: str, ora: float, fonte: str) -> None:
        self.state = f"{codice}|{ora}|{fonte}"


def _condizione_attesa() -> str:
    """La condizione «velocità dell'allerta scelta nell'attesa della fine allerta -> niente da rimandare»."""
    trovato = _cerca(_rimando()["actions"], lambda d: d.get("condition") == "template"
                     and "allerta_scelta == 'delta' and codice == '00001'" in str(d.get("value_template", "")))
    assert trovato is not None
    return str(trovato["value_template"])


def _rimanda(hass: HomeAssistant, *, allerta: str, codice: str, memoria: str = "off", spenta: float = 0.0,
             fonte: str = "scheda") -> bool:
    """Lim. Δ PdR o Δ Temp. finito (condizione rientrata da 10 s, nell'attesa della fine o appena ripristinato), scelta
    ``codice`` fatta ora (al decimo) con la finestra Telecomando (``fonte`` scheda) o letta dalla VMC (lettura: App o
    telecomando della VMC); la memoria della velocità 2 dell'allerta è ``memoria`` e ha cambiato stato ``spenta``
    secondi dopo la scelta (le altre memorie sono spente da 100 s). Vero = la condizione lascia continuare il Rimando
    (la scelta si rimanda)."""
    adesso = time.time()
    ts = round(adesso, 1)
    for k in CHIAVI:
        for a in ("delta", "pdr"):
            if (a, k) != (allerta, "2"):
                _alle(hass, MEMORIE[a].format(k), "off", adesso - 100)
    _alle(hass, MEMORIE[allerta].format("2"), "on", adesso - 60)    # memoria dell'allerta accesa durante l'allerta
    if memoria == "off":
        _alle(hass, MEMORIE[allerta].format("2"), "off", ts + spenta)
    _alle(hass, DELTA, "No", adesso - 10)
    _alle(hass, CONFRONTO_PDR, "Se ne consiglia l'impiego", adesso - 10)
    _alle(hass, "input_boolean.vmc_master_umidita_verifica_soglia_valore_spia", "off", adesso - 1000)
    # 10.3.15 giro 11 (QC5 A): «qc5_dopo_lo_scadere» vuota = tasto non premuto dopo lo scadere con l'evento non ancora
    # partito (le prove di test_v10315_qc5_giro11 guardano l'altro caso)
    # quattro scelte Q7 (Q7B-1): «avvio_umidita_alla_scelta» (velocità di avvio dell'Umidità vista alla scelta, resa
    # prima della condizione): falsa, l'Umidità è spenta da 1000 s
    variabili = {"allerta_scelta": allerta, "codice": codice, "indice": int(codice), "ts_scelta": ts,
                 "trigger": {"to_state": _NuovaScelta(codice, ts, fonte)}, "qc5_dopo_lo_scadere": "",
                 "avvio_umidita_alla_scelta": False}
    return _rendi(hass, _condizione_attesa(), variabili).strip().lower() == "true"


@pytest.mark.parametrize(("allerta", "codice"), [("delta", "00001"), ("pdr", "00000")])
async def test_rilievo_velocita_dell_allerta_nello_stesso_decimo_del_ripristino_si_rimanda(
        hass: HomeAssistant, allerta: str, codice: str) -> None:
    """Velocità dell'allerta scelta nello stesso decimo in cui il ripristino spegne la memoria dell'allerta: vale come
    scelta subito dopo il ripristino e si rimanda (su 35a8213: niente da rimandare)."""
    assert _rimanda(hass, allerta=allerta, codice=codice, memoria="off", spenta=0.0) is True


@pytest.mark.parametrize(("allerta", "codice"), [("delta", "00001"), ("pdr", "00000")])
@pytest.mark.parametrize(("memoria", "spenta"), [
    ("on", -50.0),     # memoria ancora accesa: la scelta è nell'attesa della fine (il ripristino non è partito)
    ("off", 0.1),      # ripristino nel decimo dopo la scelta: la scelta era nell'attesa (punto 11)
    ("off", 1.0),      # ripristino 1 s dopo la scelta
    ("off", -0.1),     # memoria spenta nel decimo prima della scelta
])
async def test_regola_velocita_dell_allerta_nell_attesa_non_cambia_nulla(
        hass: HomeAssistant, allerta: str, codice: str, memoria: str, spenta: float) -> None:
    """Punto 11 (confermato «non cambia nulla»): fuori dallo stesso decimo del ripristino la velocità dell'allerta
    scelta nell'attesa della fine non si rimanda, come prima."""
    assert _rimanda(hass, allerta=allerta, codice=codice, memoria=memoria, spenta=spenta) is False


@pytest.mark.parametrize(("allerta", "codice"), [("delta", "00001"), ("pdr", "00000")])
@pytest.mark.parametrize(("memoria", "spenta"), [("off", 0.0), ("off", 0.04), ("on", -50.0)])
async def test_regola_velocita_dell_allerta_letta_dalla_vmc_nello_stesso_decimo_e_nell_attesa(
        hass: HomeAssistant, allerta: str, codice: str, memoria: str, spenta: float) -> None:
    """Velocità dell'allerta scelta con l'App o con il telecomando della VMC (fonte lettura): Home Assistant la vede
    solo alla lettura, e quella dello stesso decimo del ripristino è la lettura allo scadere dell'attesa, fatta prima del
    comando di ripristino: il tasto è stato premuto nell'attesa (anche un decimo prima o più, indistinguibile) e non
    cambia nulla (punto 11), come prima (P7I|211: Lim. Δ PdR con gli Inquinanti, VMC a 2, Velocità 0 dall'App 0,10 s
    prima del ripristino: finisce a 2)."""
    assert _rimanda(hass, allerta=allerta, codice=codice, memoria=memoria, spenta=spenta, fonte="lettura") is False


@pytest.mark.parametrize(("allerta", "codice"), [("delta", "00003"), ("pdr", "00004"), ("delta", "00000"),
                                                 ("pdr", "00001")])
async def test_regola_altre_velocita_si_rimandano_come_prima(hass: HomeAssistant, allerta: str, codice: str) -> None:
    """Le altre velocità si rimandano come prima, con la memoria accesa o spenta."""
    assert _rimanda(hass, allerta=allerta, codice=codice, memoria="on", spenta=-50.0) is True
    assert _rimanda(hass, allerta=allerta, codice=codice, memoria="off", spenta=0.0) is True


def test_rilievo_si_guarda_dopo_1_secondo_anche_con_un_comando_in_viaggio() -> None:
    """Con la velocità dell'allerta scelta nell'attesa della fine il Rimando guarda dopo 1 secondo anche con un altro
    comando già in viaggio (il ripristino dello stesso decimo può partire subito dopo la scelta)."""
    rimando = _rimando()
    assert "nell_attesa_alla_scelta" in rimando["variables"]
    primo = next(p for p in rimando["actions"] if str(p.get("alias", "")).startswith("Nessun comando dell'automazione con un'altra velocità in viaggio all'avvio"))  # 10.3.15 giro 7: dopo il passo nuovo della Velocità 0 durante il Congelamento
    assert primo["if"][0]["value_template"].strip() == "{{ in_viaggio | length == 0 or nell_attesa_alla_scelta }}"
    assert primo["then"][0]["delay"]["seconds"] == 1


@pytest.mark.parametrize(("allerta", "codice", "fonte", "atteso"), [
    ("delta", "00001", "scheda", True), ("pdr", "00000", "scheda", True), ("delta", "00003", "scheda", False),
    ("pdr", "00002", "scheda", False), ("", "00001", "scheda", False), ("", "00000", "scheda", False),
    ("delta", "00001", "lettura", False), ("pdr", "00000", "lettura", False),
])
async def test_rilievo_velocita_dell_allerta_nell_attesa_alla_scelta(hass: HomeAssistant, allerta: str, codice: str,
                                                                     fonte: str, atteso: bool) -> None:
    """La variabile ``nell_attesa_alla_scelta`` è la stessa condizione vista alla scelta (senza l'eccezione dello stesso
    decimo): velocità dell'allerta nell'attesa della fine del Δ Temp. o del Lim. Δ PdR, scelta con la finestra
    Telecomando (la velocità letta dalla VMC nello stesso decimo è scelta nell'attesa: niente da guardare di nuovo)."""
    adesso = time.time()
    _alle(hass, DELTA, "No", adesso - 10)
    _alle(hass, CONFRONTO_PDR, "Se ne consiglia l'impiego", adesso - 10)
    _alle(hass, "input_boolean.vmc_master_umidita_verifica_soglia_valore_spia", "off", adesso - 1000)
    testo = str(_rimando()["variables"]["nell_attesa_alla_scelta"])
    variabili = {"allerta_scelta": allerta, "codice": codice, "indice": int(codice), "ts_scelta": round(adesso, 1),
                 "trigger": {"to_state": _NuovaScelta(codice, round(adesso, 1), fonte)}}
    # quattro scelte Q7 (Q7B-1): la velocità di avvio dell'Umidità vista alla scelta è la variabile
    # «avvio_umidita_alla_scelta», resa prima di «nell_attesa_alla_scelta» (come Home Assistant, in ordine)
    variabili["avvio_umidita_alla_scelta"] = _rendi(
        hass, str(_rimando()["variables"]["avvio_umidita_alla_scelta"]), variabili).strip().lower() == "true"
    assert (_rendi(hass, testo, variabili).strip().lower() == "true") is atteso


# ------------------------------------------------------------------------------------------------ automazione vera
async def _ripristino_nello_stesso_istante(hass: HomeAssistant, freezer, allerta: str, dopo: float) -> list[str]:
    """VMC alla velocità dell'allerta (Δ Temp.: 1, Lim. Δ PdR: 0) nell'attesa della fine, memoria dell'allerta: Velocità 4
    (accesa 40 s fa); il tasto della velocità dell'allerta (finestra Telecomando) e, ``dopo`` secondi dopo, il ripristino
    di fine allerta: spegne la memoria, manda la Velocità 4 e la VMC finta lo esegue dopo il tasto (il tasto è
    cancellato). Restituisce i comandi mandati dal Rimando della Scelta nei 14 s dopo il tasto."""
    imposta = IMPOSTA[allerta]
    chiamati = await _prepara_rimando(hass, None)
    _imposta(hass, LETTA, NOMI[imposta])
    _imposta(hass, INTERFACCIA, NOMI[imposta])
    hass.states.async_set(GREZZA, _ventola(imposta))
    hass.states.async_set(MEMORIZZATA, _ventola(imposta))
    _imposta(hass, MEMORIE[allerta].format("4"), "on")
    if allerta == "delta":
        _imposta(hass, SPIA_DELTA, "on")
    await _avanza(hass, freezer, 40)
    await hass.services.async_call("input_text", "set_value",
                                   {"entity_id": COMANDI, "value": _comandi(**{f"v{imposta}": _ora() - 30})},
                                   blocking=True)
    scelta = f"0000{imposta}|{_ora()}|scheda"
    await hass.services.async_call("input_text", "set_value", {"entity_id": SCELTA, "value": scelta}, blocking=True)
    if dopo:
        freezer.tick(dopo)
    _imposta(hass, MEMORIE[allerta].format("4"), "off")
    if allerta == "delta":
        _imposta(hass, SPIA_DELTA, "off")
    await hass.services.async_call(
        "input_text", "set_value",
        {"entity_id": COMANDI, "value": _comandi(**{f"v{imposta}": _ora() - 30 - dopo, "v4": _ora()})}, blocking=True)
    hass.states.async_set(GREZZA, _ventola(4))
    hass.states.async_set(MEMORIZZATA, _ventola(4))
    _imposta(hass, LETTA, NOMI[4])
    await _avanza(hass, freezer, 14)
    assert hass.states.get(SCELTA).state == scelta
    return chiamati


@pytest.mark.parametrize("allerta", ["delta", "pdr"])
async def test_rilievo_automazione_vera_tasto_nello_stesso_istante_del_ripristino(hass: HomeAssistant, freezer,
                                                                                allerta: str) -> None:
    """RZD|1694 (Δ Temp.) e RZD|95 (Lim. Δ PdR): il tasto premuto nello stesso istante del ripristino si rimanda dopo
    l'arrivo del ripristino (8 s): la VMC finisce al tasto (su 35a8213: nessun comando, la VMC restava a 4)."""
    chiamati = await _ripristino_nello_stesso_istante(hass, freezer, allerta, 0)
    assert chiamati == [f"vmc_master_velocita_{IMPOSTA[allerta]}"]


@pytest.mark.parametrize("allerta", ["delta", "pdr"])
@pytest.mark.parametrize("dopo", [0.3, 1.0])
async def test_regola_automazione_vera_tasto_nell_attesa_non_cambia_nulla(hass: HomeAssistant, freezer, allerta: str,
                                                                        dopo: float) -> None:
    """Punto 11: il tasto premuto nell'attesa della fine, uno o più decimi prima del ripristino, non cambia nulla: niente
    da rimandare, la VMC resta alla velocità del ripristino (come prima)."""
    chiamati = await _ripristino_nello_stesso_istante(hass, freezer, allerta, dopo)
    assert chiamati == []


# ------------------------------------------------------------------------------------------------ 2. Inquinanti in corso
def _ripartenza_inquinanti() -> str:
    """La condizione «Logica Inquinanti in corso che riparte 8 Secondi dopo l'evento che l'aveva fermata ... con una
    velocità scelta dall'utente dopo quell'evento» del ramo ``inquinanti_co2_voc_on``."""
    trovato = _cerca(_automazione()["actions"], lambda d: d.get("condition") == "template"
                     and "scelta[1] | float(0)" in str(d.get("value_template", ""))
                     and "as_timestamp(now()) - evento <= 120" in str(d.get("value_template", "")))
    assert trovato is not None
    return str(trovato["value_template"])


def _riparte(hass: HomeAssistant, *, scelta: str, decimi: int, frazione: float = 0.03, da_0: str = "off",
             fonte: str = "scheda") -> bool:
    """Fine del Δ Temp. (memoria spenta) 8 s fa, all'ora esatta X,X + ``frazione``; scelta ``scelta`` registrata
    ``decimi`` decimi dopo X,X (al decimo, come la registra il Registro Comandi e Scelte) con la finestra Telecomando
    (``fonte`` scheda) o letta dalla VMC (lettura). Vero = la memoria Inquinanti di prima si spegne e la logica
    Inquinanti riparte dalla velocità in uso."""
    adesso = time.time()
    base = round(adesso - 8, 1) - 0.1
    evento = base + frazione
    _alle(hass, SPIA_INQUINANTI, "on", adesso - 60)
    _alle(hass, SPIA_DELTA, "off", evento)
    _alle(hass, SPIA_CONGELAMENTO, "off", adesso - 1000)
    _alle(hass, BLACK_OUT_CALENDARIO, "off", adesso - 1000)
    _alle(hass, IP_INTERFACCIA, "ON-Line", adesso - 1000)
    _alle(hass, PARTENZA_DA_0, da_0, adesso - 60)
    hass.states.async_set(SCELTA, f"{scelta}|{round(base + decimi / 10, 1)}|{fonte}")
    return _rendi(hass, _ripartenza_inquinanti(), {}).strip().lower() == "true"


@pytest.mark.parametrize("frazione", [0.01, 0.03, 0.049])
@pytest.mark.parametrize("scelta", ["00003", "00000", "00002", "00001"])
async def test_rilievo_inquinanti_scelta_nello_stesso_decimo_del_ripristino(hass: HomeAssistant, frazione: float,
                                                                          scelta: str) -> None:
    """Scelta registrata nello stesso decimo della fine del Δ Temp. (al decimo, arrotondata per difetto rispetto all'ora
    esatta del ripristino): è dopo l'evento, la logica Inquinanti riparte dalla velocità in uso (su 35a8213 no: la
    memoria Inquinanti di prima restava e la VMC tornava alla velocità di prima). Anche la Velocità 1 con gli
    Inquinanti partiti da un'altra velocità."""
    assert _riparte(hass, scelta=scelta, decimi=0, frazione=frazione) is True


@pytest.mark.parametrize(("scelta", "decimi", "da_0", "atteso"), [
    ("00003", 1, "off", True),     # scelta nel decimo dopo: come prima
    ("00003", -1, "off", False),   # scelta nel decimo prima (prima dell'evento): come prima
    ("00003", -5, "off", False),
    ("00001", 0, "on", False),     # Velocità 1 con gli Inquinanti partiti da Velocità 0: non cambia nulla, come prima
    ("00001", 1, "off", True),     # Velocità 1 con gli Inquinanti partiti da un'altra velocità: vale come le altre
])
async def test_regola_inquinanti_scelta_fuori_dallo_stesso_decimo(hass: HomeAssistant, scelta: str, decimi: int,
                                                                  da_0: str, atteso: bool) -> None:
    assert _riparte(hass, scelta=scelta, decimi=decimi, da_0=da_0) is atteso


@pytest.mark.parametrize(("frazione", "decimi", "atteso"), [
    (0.03, 0, False),    # letta nello stesso decimo, con l'ora della lettura arrotondata per difetto: come prima
    (0.03, 1, True),     # letta nel decimo dopo: come prima
    (0.03, -1, False),
    (-0.03, 0, True),    # ora della lettura arrotondata per eccesso, dopo l'ora esatta dell'evento: come prima
])
async def test_regola_inquinanti_velocita_letta_dalla_vmc_come_prima(hass: HomeAssistant, frazione: float,
                                                                    decimi: int, atteso: bool) -> None:
    """La velocità scelta con l'App o con il telecomando della VMC (fonte lettura) si confronta come prima, con l'ora
    della lettura (al decimo) e l'ora esatta dell'evento: la regola dello stesso decimo vale per il tasto della
    finestra Telecomando, di cui Home Assistant conosce l'ora."""
    assert _riparte(hass, scelta="00003", decimi=decimi, frazione=frazione, fonte="lettura") is atteso


# ------------------------------------------------------------------------------------------------ 3. Rilettura alla scadenza
LETTURE = "input_text.vmc_master_ultime_letture_velocita"
AVVIO_UMIDITA = "input_select.vmc_master_speed_umidita"
UMIDITA_DA_0 = "input_boolean.vmc_master_spia_umidita_velocita_0"
UMIDITA_SPIA = "input_boolean.vmc_master_umidita_verifica_soglia_valore_spia"
UMIDITA_MANTENUTA_0 = "input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0"
PDR_INQUINANTI = "Rip. Vel. 2 No PdR se Spia Inquinanti ON"


def _rilettura() -> str:
    """La condizione del ciclo «Ultimo comando mandato alla VMC ... rilettura ogni 2 s» allo scadere di un'attesa."""
    trovato = _cerca(_automazione()["actions"], lambda d: "repeat" in d
                     and "Ultimo comando mandato alla VMC" in str(d.get("alias", "")))
    assert trovato is not None
    return str(trovato["repeat"]["while"][0]["value_template"])


def _aspetta(hass: HomeAssistant, freezer, evento: str, codice: str, decimi: int, *,
             umidita_da_0: bool = True) -> bool:
    """Passaggio di ``evento`` (trigger con un'attesa di 4 s) alla prima rilettura, ora (orologio fermo a X,X3); VMC
    letta a Velocità 4; tasto ``codice`` della finestra Telecomando registrato ``decimi`` decimi dopo il decimo di ora,
    non ancora letto. Vero = la rilettura aspetta il tasto (2 s)."""
    adesso = int(time.time()) + 0.33
    freezer.move_to(datetime.fromtimestamp(adesso, tz=timezone.utc))
    _alle(hass, IP_INTERFACCIA, "ON-Line", adesso - 1000)
    hass.states.async_set(GREZZA, "VMGH,00004,0")
    hass.states.async_set(COMANDI, "|".join(["0.0"] * 8))
    hass.states.async_set(LETTURE, "|".join(str(adesso - 100) for _ in range(8)))
    hass.states.async_set(SCELTA, f"{codice}|{round(round(adesso, 1) + decimi / 10, 1)}|scheda")
    _alle(hass, AVVIO_UMIDITA, "Velocità 2", adesso - 1000)
    _alle(hass, UMIDITA_SPIA, "on", adesso - 500)
    _alle(hass, UMIDITA_DA_0, "on" if umidita_da_0 else "off", adesso - 1000)
    _alle(hass, UMIDITA_MANTENUTA_0, "off", adesso - 1000)
    trigger = {"platform": "template", "id": evento, "for": timedelta(seconds=4)}
    return _rendi(hass, _rilettura(), {"trigger": trigger, "repeat": {"index": 1}, "qc5_ora_dello_scadere": 0}).strip().lower() == "true"


@pytest.mark.parametrize(("evento", "codice"), [
    ("delta_temp_OFF", "00001"),               # Δ Temp.: Velocità 1
    ("Rip. Vel. 2 No PdR", "00000"),           # Lim. Δ PdR: Velocità 0
    ("Rip. Free Cool./Heat. No PdR", "00000"),
    (PDR_INQUINANTI, "00000"),                 # Lim. Δ PdR con gli Inquinanti in corso: Velocità 0 e Velocità 1
    (PDR_INQUINANTI, "00001"),
    ("Rip. Vel. 3 No PdR  se Spia Inquinanti ON", "00001"),
    ("spia_umidita_off", "00002"),             # Umidità partita da Velocità 0: velocità di avvio
])
async def test_rilievo_tasto_della_velocita_dell_allerta_alla_scadenza_non_si_aspetta(hass: HomeAssistant, freezer,
                                                                                      evento: str, codice: str) -> None:
    """Tasto della velocità dell'allerta nello stesso decimo della rilettura allo scadere dell'attesa della fine allerta
    (con cui parte il ripristino): non si aspetta, il ripristino parte con la velocità letta prima (su 35a8213 si
    aspettava: 2 s, poi «scelta nell'attesa»)."""
    assert _aspetta(hass, freezer, evento, codice, 0) is False


@pytest.mark.parametrize(("evento", "codice", "decimi", "umidita_da_0"), [
    ("delta_temp_OFF", "00001", -1, True),     # decimo prima: nell'attesa (punto 11), si aspetta come prima
    ("delta_temp_OFF", "00001", -5, True),
    ("delta_temp_OFF", "00003", 0, True),      # un'altra velocità: si aspetta come prima
    ("Rip. Vel. 2 No PdR", "00000", -1, True),
    ("Rip. Vel. 2 No PdR", "00001", 0, True),  # Velocità 1 senza Inquinanti: non è la velocità dell'allerta
    (PDR_INQUINANTI, "00003", 0, True),
    (PDR_INQUINANTI, "00001", -1, True),
    ("spia_umidita_off", "00002", -1, True),
    ("spia_umidita_off", "00002", -41, True),  # P7U|13: rilettura 4,1 s dopo la scadenza (automazione occupata): il
                                               # tasto della scadenza è prima del ripristino, si aspetta come prima
    ("delta_temp_OFF", "00001", -41, True),
    ("spia_umidita_off", "00002", 0, False),   # Umidità non partita da Velocità 0: come prima
    ("spia_umidita_off", "00003", 0, True),
    ("Rip. Vel. 0 No PdR", "00000", 0, True),  # altri eventi: come prima
    ("1° Giovedì On", "00001", 0, True),
    ("inquinanti_co2_voc_off", "00001", 0, True),
])
async def test_regola_rilettura_alla_scadenza_come_prima(hass: HomeAssistant, freezer, evento: str, codice: str,
                                                         decimi: int, umidita_da_0: bool) -> None:
    """Fuori dallo stesso decimo, con un altro tasto o un altro evento la rilettura aspetta il tasto come prima."""
    assert _aspetta(hass, freezer, evento, codice, decimi, umidita_da_0=umidita_da_0) is True


async def test_regola_rilettura_senza_trigger_come_prima(hass: HomeAssistant) -> None:
    """Senza ``trigger`` (come nelle prove della guardia b38 di test_v10314_rimando_avvio; nelle automazioni ``trigger``
    c'è sempre) la condizione si rende come prima, in Home Assistant e nel motore nativo (il trigger mancante vale {})."""
    adesso = time.time()
    _alle(hass, IP_INTERFACCIA, "ON-Line", adesso - 1000)
    hass.states.async_set(GREZZA, "VMGH,00004,0")
    hass.states.async_set(COMANDI, "|".join(["0.0"] * 8))
    hass.states.async_set(LETTURE, "|".join(str(adesso - 100) for _ in range(8)))
    hass.states.async_set(SCELTA, f"00001|{round(adesso, 1)}|scheda")
    assert Template(_rilettura(), hass).async_render({"repeat": {"index": 1}}) is True
    assert _rendi(hass, _rilettura(), {"repeat": {"index": 1}, "qc5_ora_dello_scadere": 0}).strip().lower() == "true"
