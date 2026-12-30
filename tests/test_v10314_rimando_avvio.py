"""10.3.14 (correzioni R2, dopo l'audit 1:1 della 10.3.13 pubblicata): Rimando della Scelta e velocità di avvio
dell'Umidità partita da Velocità 0.

R2-U (6 scenari XAT di C1, per esempio XAT|663; prova ``f1-scratch/prove/prova_f1_registro_rimando_umidita.py``):
Umidità partita da Velocità 0; l'utente sceglie una velocità Y durante l'Umidità, l'Umidità la memorizza (4 s) e la manda
(comando dell'automazione); nell'attesa della fine (umidità già rientrata) l'utente sceglie dall'App o dal telecomando
della VMC la velocità di avvio mentre il comando Y è ancora in viaggio. A fine Umidità il ripristino manda Y (Foglio A21
«LA STESSA VELOCITA' DI AVVIO NON CAMBIA NULLA»), ma il Rimando della Scelta, partito dalla lettura della velocità di
avvio, la rimandava dopo il ripristino: la VMC finiva alla velocità di avvio. La condizione del Rimando «velocità
dell'allerta scelta nell'attesa della fine allerta -> niente da rimandare» valeva solo per la Velocità 1 del Δ Temp. e la
Velocità 0 del Lim. Δ PdR. Dalla 10.3.14 vale anche per la velocità di avvio dell'Umidità partita da Velocità 0 (Spia
Velocità 0 accesa, o spenta dalla memoria di una velocità scelta durante l'Umidità con la Velocità 0 mai mantenuta: la
stessa regola del ripristino di fine Umidità), scelta nell'attesa della fine; con [Set Velocità Umidità di Avvio] su Free
Cool./Heat. la Velocità 1 o Free Cooling.

Punto 2 e punto 4 di R2 (RZD|4202, RZD|2953, XIQ|4430; gemella di C1-N2): la Velocità 0 scelta nello stesso decimo di
secondo di un comando di avvio, di riavvio degli Inquinanti o di ritorno alla velocità di avvio dell'Umidità vale come
scelta fatta dopo (ferma il ciclo di avvio; la ripetizione del riavvio/ritorno aspetta il TIMING dalla scelta); la
guardia b38 la prende per l'ultimo comando mandato; il Rimando della Scelta, con gli Inquinanti o con l'Umidità partita
da Velocità 0 in corso, non tiene il comando dello stesso decimo per «mandato nello stesso istante della scelta», così il
riavvio o il ritorno mandato dopo è una decisione nuova e lo 0 non si rimanda [Foglio A21, A27].

La condizione è resa da Home Assistant e dal motore nativo (``_rendi``: stesso risultato). Sulla 101feae (codice unito
prima di R2, con questo file copiato nella sua cartella tests) falliscono le prove con «rilievo» nel nome e passano
quelle con «regola» (la condizione di prima rimanda sempre la velocità di avvio).
"""

from __future__ import annotations

import time

import pytest
from homeassistant.core import HomeAssistant

from tests.test_v10312_rimando import _rendi, _rimando
from tests.test_v10314_rimando_registro import _cerca

# Unione Q9U: il tempo fermo (tests/conftest.py, ora_ferma): gli stati con l'ora di adesso e le condizioni con
# now() resi subito dopo si guardano nello stesso istante, su ogni macchina (con now() 0,5 s avanti, come su una
# macchina lenta, i due test_rilievo_riavvio_e_ritorno_velocita_0_nello_stesso_decimo, a 0,4 s, fallivano)
pytestmark = pytest.mark.usefixtures("ora_ferma")

SPIA_UMIDITA = "input_boolean.vmc_master_umidita_verifica_soglia_valore_spia"
SPIA_U0 = "input_boolean.vmc_master_spia_umidita_velocita_0"
MANTENUTA = "input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0"
AVVIO = "input_select.vmc_master_speed_umidita"
ALLERTA_UMIDITA = "sensor.vmc_master_alert_monitoraggio_umidita"
DELTA = "sensor.vmc_master_delta_temp_verifica_soglia"
CONFRONTO_PDR = "sensor.vmc_master_punto_di_rugiada_verifica_confronto"
# lo stesso aiutante nella modalità nativa (il codice tradotto legge quello)
NATIVE = {SPIA_UMIDITA: "binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia",
          SPIA_U0: "binary_sensor.vmc_master_spia_umidita_velocita_0",
          AVVIO: "select.vmc_master_speed_umidita"}


def _condizione() -> str:
    """La condizione «velocità dell'allerta scelta nell'attesa della fine allerta -> niente da rimandare» del Rimando."""
    trovato = _cerca(_rimando(), lambda d: "allerta_scelta == 'delta' and codice == '00001'"
                     in str(d.get("value_template", "")) and d.get("condition") == "template")
    assert trovato is not None
    return str(trovato["value_template"])


def _imposta(hass: HomeAssistant, entity_id: str, stato: str, ora: float) -> None:
    """Stato con l'ora dell'ultimo cambio (last_changed), anche nell'aiutante della modalità nativa."""
    hass.states.async_set(entity_id, stato, timestamp=ora)
    if entity_id in NATIVE:
        hass.states.async_set(NATIVE[entity_id], stato, timestamp=ora)


def _rimanda(hass: HomeAssistant, *, avvio: str = "Velocità 1", codice: str = "00001", spia: str = "on",
             allerta: str = "Nessuna Allerta", u0: tuple[str, float] = ("off", -60), mantenuta: float = -1000,
             rientrata: float = -20, scelta: float = -2, allerta_scelta: str = "", in_viaggio: tuple[int, ...] = (),
             invio: float = 0.0, spia_alla_scelta: str | None = None) -> bool:
    """Umidità iniziata 100 s fa, umidità rientrata ``rientrata`` s fa (sensore non più in «Allerta»); Spia Velocità 0
    ``u0`` (stato, ora del cambio: -60 = spenta 60 s fa dalla memoria di una velocità scelta durante l'Umidità), Velocità
    0 mantenuta cambiata ``mantenuta`` s fa; scelta ``codice`` fatta ``scelta`` s fa. Vero = la condizione lascia
    continuare il Rimando (la scelta si rimanda). Quattro scelte Q6 (Q6C-10): ``in_viaggio`` = le velocità dei comandi
    dell'automazione in viaggio alla scelta, l'ultimo mandato ``invio`` s fa (variabili «in_viaggio» e
    «invio_in_viaggio» del Rimando, rese prima della condizione; prima non passate: dalla Q5b FA la condizione legge
    «in_viaggio» e il motore nativo dava KeyError: 'in_viaggio')."""
    adesso = time.time()
    _imposta(hass, SPIA_UMIDITA, spia, adesso - 100)
    _imposta(hass, ALLERTA_UMIDITA, allerta, adesso + rientrata)
    _imposta(hass, SPIA_U0, u0[0], adesso + u0[1])
    _imposta(hass, MANTENUTA, "off", adesso + mantenuta)
    _imposta(hass, AVVIO, avvio, adesso - 1000)
    _imposta(hass, DELTA, "No", adesso - 1000)
    _imposta(hass, CONFRONTO_PDR, "Se ne consiglia l'impiego", adesso - 1000)
    # 10.3.15 giro 11 (QC5 A): «qc5_dopo_lo_scadere» vuota (tasto non premuto dopo lo scadere con l'evento non ancora
    # partito: le prove di test_v10315_qc5_giro11 guardano l'altro caso)
    variabili = {"allerta_scelta": allerta_scelta, "codice": codice, "indice": int(codice),
                 "ts_scelta": round(adesso + scelta, 1), "qc5_dopo_lo_scadere": "", "in_viaggio": list(in_viaggio),
                 "invio_in_viaggio": adesso + invio if in_viaggio else 0}
    # quattro scelte Q7 (Q7B-1): «avvio_umidita_alla_scelta» (variabile dell'automazione, resa alla scelta prima della
    # condizione) con gli stati della scelta; ``spia_alla_scelta`` = la Spia Umidità alla scelta, se diversa da adesso
    # (Umidità finita fra la scelta e la condizione)
    if spia_alla_scelta is not None:
        _imposta(hass, SPIA_UMIDITA, spia_alla_scelta, adesso - 100)
    variabili["avvio_umidita_alla_scelta"] = _rendi(
        hass, str(_rimando()["variables"]["avvio_umidita_alla_scelta"]), variabili).strip().lower() == "true"
    if spia_alla_scelta is not None:
        _imposta(hass, SPIA_UMIDITA, spia, adesso - 0.5)
    return _rendi(hass, _condizione(), variabili).strip().lower() == "true"


@pytest.mark.parametrize(("avvio", "codice", "u0"), [
    ("Velocità 1", "00001", ("off", -60)),        # XAT|663: Notturna memorizzata, poi la velocità di avvio
    ("Notturna", "00006", ("off", -30)),          # XAT|4234: Velocità 1 memorizzata, poi la Notturna di avvio
    ("Velocità 3", "00003", ("on", -100)),        # partita da 0, nessuna velocità memorizzata (Spia Velocità 0 accesa)
    ("Free Cool./Heat.", "00001", ("off", -60)),  # Free Cool./Heat. con allerte Free: Velocità 1 [Nota 3]
    ("Free Cool./Heat.", "00007", ("off", -60)),
])
async def test_rilievo_r2u_velocita_di_avvio_nell_attesa_della_fine_non_si_rimanda(
        hass: HomeAssistant, avvio: str, codice: str, u0: tuple[str, float]) -> None:
    """R2-U: la velocità di avvio dell'Umidità partita da Velocità 0, scelta nell'attesa della fine, non cambia nulla
    (Foglio A21): il Rimando non la rimanda (sulla 101feae la rimandava dopo il ripristino di fine Umidità). Quattro
    scelte Q6 (Q6C-10): senza comandi in viaggio; con un comando in viaggio vedi tests/test_q6c_r2u_rimando_e_fine_umidita.py
    (si rimanda, quattro scelte Q5 FA, solo se il rimando parte prima della fine dell'Umidità)."""
    assert _rimanda(hass, avvio=avvio, codice=codice, u0=u0) is False


@pytest.mark.parametrize(("nome", "argomenti"), [
    ("un'altra velocità", {"codice": "00004"}),
    ("Velocità 0", {"codice": "00000"}),
    ("umidità ancora fuori soglia", {"allerta": "Allerta"}),
    ("scelta fatta prima del rientro", {"scelta": -25}),
    ("Spia Umidità spenta", {"spia": "off"}),
    ("Umidità partita da un'altra velocità", {"u0": ("off", -1000)}),
    ("Velocità 0 mantenuta durante l'Umidità", {"mantenuta": -50}),
    ("Velocità 1 con avvio Velocità 2", {"avvio": "Velocità 2"}),
])
async def test_regola_r2u_le_altre_scelte_si_rimandano_come_prima(hass: HomeAssistant, nome: str,
                                                                  argomenti: dict) -> None:
    """Fuori da quel caso la condizione non cambia: la scelta si rimanda come prima."""
    assert _rimanda(hass, **argomenti) is True, nome


@pytest.mark.parametrize(("allerta_scelta", "codice"), [("delta", "00001"), ("pdr", "00000")])
async def test_regola_r2u_delta_e_pdr_come_prima(hass: HomeAssistant, allerta_scelta: str, codice: str) -> None:
    """La Velocità 1 del Δ Temp. e la Velocità 0 del Lim. Δ PdR scelte nell'attesa della fine: niente da rimandare,
    come prima (anche senza Umidità)."""
    assert _rimanda(hass, spia="off", allerta_scelta=allerta_scelta, codice=codice) is False


# ------------------------------------------------------------------------------------------------ cicli di avvio
# Gemella di C1-N2 nel ciclo di AVVIO (RZD|4202, RZD|2953; prova ``r2-scratch/prove/prova_r2_avvio_zero.py``): Inquinanti
# partiti con la VMC a Velocità 0 (ramo ``inquinanti_co2_voc_on``) o Umidità all'avvio (ramo ``spia_umidita_on``); la
# Velocità 0 scelta nello STESSO decimo di secondo del comando di avvio non fermava il ciclo (scelta contata solo se
# registrata dopo l'ora del comando, al decimo): il ciclo ripeteva l'avvio alla fine del primo giro, la VMC restava a 0
# solo 4-5 s, il Rimando della Scelta rimandava lo 0 e poi l'allerta riavviava la VMC. Dalla 10.3.14 la Velocità 0 dello
# stesso decimo ferma il ciclo come una scelta fatta dopo (le altre velocità come prima: le rimanda il Rimando).
SCELTA = "input_text.vmc_master_ultima_scelta_utente"
LETTA = "sensor.vmc_master_status_ventola_lettura_codice_interpretato"
GREZZA = "sensor.vmc_master_status_ventola"


def _cicli_di_avvio() -> list[str]:
    """Le condizioni ``until`` dei cicli di avvio dei rami ``inquinanti_co2_voc_on`` (10) e ``spia_umidita_on`` (17)
    che si fermano con una scelta dell'utente registrata dopo il comando."""
    from tests.test_v10312_rimando import _automazione

    automazione = _automazione()
    trovati: list[str] = []
    for tid, quanti in (("inquinanti_co2_voc_on", 10), ("spia_umidita_on", 17)):
        def _opzione(d: dict, tid: str = tid) -> bool:
            condizioni = d.get("conditions")
            return isinstance(condizioni, list) and any(
                isinstance(c, dict) and c.get("condition") == "trigger"
                and tid in (c["id"] if isinstance(c.get("id"), list) else [c.get("id")]) for c in condizioni)

        opzione = _cerca(automazione["actions"], _opzione)
        assert opzione is not None
        cicli: list[str] = []

        def _visita(nodo) -> None:
            if isinstance(nodo, dict):
                ripeti = nodo.get("repeat")
                if isinstance(ripeti, dict) and "until" in ripeti:
                    testo = str(ripeti["until"][0]["value_template"])
                    if "> ora_prima_del_comando | float(0)" in testo and "vmc_master_ultima_scelta_utente" in testo:
                        cicli.append(testo)
                for valore in nodo.values():
                    _visita(valore)
            elif isinstance(nodo, list):
                for valore in nodo:
                    _visita(valore)

        _visita(opzione["sequence"])
        assert len(cicli) == quanti, (tid, len(cicli))
        trovati += cicli
    return trovati


def _si_ferma(hass: HomeAssistant, testo: str, scelta: str | None, dopo: float) -> bool:
    """Fine del primo giro di un ciclo di avvio: VMC letta ancora a Velocità 0 (la velocità di prima del comando) e
    l'ultima lettura prima del comando; ``scelta`` registrata ``dopo`` secondi dopo l'ora del comando (al decimo)."""
    ora = round(time.time() - 4, 1)
    hass.states.async_set(LETTA, "Velocità 0", timestamp=ora - 30)
    hass.states.async_set(GREZZA, "VMGO,00000", timestamp=ora - 1)
    hass.states.async_set("binary_sensor.vmc_master_black_out_rilevato", "off")
    hass.states.async_set(SCELTA, "" if scelta is None else f"{scelta}|{round(ora + dopo, 1)}|scheda")
    variabili = {"vel_prima_del_comando": "Velocità 0", "ora_prima_del_comando": ora}
    return _rendi(hass, testo, variabili).strip().lower() == "true"


async def test_rilievo_avvio_velocita_0_nello_stesso_decimo_ferma_il_ciclo(hass: HomeAssistant) -> None:
    """La Velocità 0 scelta nello stesso decimo di secondo del comando di avvio ferma il ciclo in tutti i 27 cicli (sulla
    101feae il ciclo ripeteva l'avvio)."""
    for testo in _cicli_di_avvio():
        assert _si_ferma(hass, testo, "00000", 0) is True


@pytest.mark.parametrize(("scelta", "dopo", "ferma"), [
    ("00000", 0.1, True),      # Velocità 0 scelta dopo il comando: come prima
    ("00003", 0.1, True),      # un'altra velocità scelta dopo il comando: come prima
    ("00003", 0, False),       # un'altra velocità nello stesso decimo: come prima (la rimanda il Rimando della Scelta)
    ("00000", -0.1, False),    # Velocità 0 scelta prima del comando: come prima
    (None, 0, False),          # nessuna scelta
])
async def test_regola_avvio_altre_scelte_come_prima(hass: HomeAssistant, scelta: str | None, dopo: float,
                                                    ferma: bool) -> None:
    for testo in _cicli_di_avvio():
        assert _si_ferma(hass, testo, scelta, dopo) is ferma


# Stessa classe nel ciclo di RIAVVIO degli Inquinanti (XIQ|4430; ramo ``spia_velocita_0_inquinanti_co2_voc``, 20 cicli)
# e nel ciclo che riporta la VMC alla velocità di avvio dell'Umidità (ramo ``umidita_velocita_0``, 2 cicli): la Velocità 0
# scelta nello stesso decimo di secondo del comando ferma il ciclo e sposta la ripetizione al TIMING dalla scelta (8 s
# Inquinanti, 4 s Umidità); la guardia b38 «Rilettura della velocità allo scadere di un'attesa» prende quella Velocità 0
# per l'ultimo comando mandato alla VMC (prima rileggeva fino a 12 s dal comando e il riavvio partiva 6 s dopo); il Rimando
# della Scelta, con gli Inquinanti o con l'Umidità partita da Velocità 0 in corso, non prende il comando dello stesso
# decimo per «mandato nello stesso istante della scelta» (le sue ripetizioni restavano il comando in viaggio: il riavvio
# arrivato dopo sembrava una ripetizione e lo 0 si rimandava dopo il riavvio, RZD|4202 a 27,36 s) [Foglio A21, A27].
RIAVVIO_E_RITORNO = (("spia_velocita_0_inquinanti_co2_voc", 20, 20), ("umidita_velocita_0", 2, 1))


def _opzione_del_trigger(tid: str) -> dict:
    from tests.test_v10312_rimando import _automazione

    def _opzione(d: dict) -> bool:
        condizioni = d.get("conditions")
        return isinstance(condizioni, list) and any(
            isinstance(c, dict) and c.get("condition") == "trigger"
            and tid in (c["id"] if isinstance(c.get("id"), list) else [c.get("id")]) for c in condizioni)

    opzione = _cerca(_automazione()["actions"], _opzione)
    assert opzione is not None
    return opzione


def _cicli_e_pause(tid: str) -> tuple[list[str], list[str]]:
    """Le condizioni ``until`` dei cicli che si fermano con una scelta registrata dopo il comando e le pause «Velocità 0
    scelta di nuovo dopo l'invio del comando» del ramo ``tid``."""
    cicli: list[str] = []
    pause: list[str] = []

    def _visita(nodo) -> None:
        if isinstance(nodo, dict):
            ripeti = nodo.get("repeat")
            if isinstance(ripeti, dict) and "until" in ripeti:
                testo = str(ripeti["until"][0]["value_template"])
                if "> ora_prima_del_comando | float(0)" in testo and "vmc_master_ultima_scelta_utente" in testo:
                    cicli.append(testo)
            pausa = nodo.get("delay")
            if isinstance(pausa, dict) and "ora_prima_del_comando" in str(pausa.get("seconds", "")) \
                    and "vmc_master_ultima_scelta_utente" in str(pausa.get("seconds", "")):
                pause.append(str(pausa["seconds"]))
            for valore in nodo.values():
                _visita(valore)
        elif isinstance(nodo, list):
            for valore in nodo:
                _visita(valore)

    _visita(_opzione_del_trigger(tid)["sequence"])
    return cicli, pause


def _pausa(hass: HomeAssistant, testo: str, scelta: str, dopo: float) -> float:
    """Pausa resa 3 s dopo il comando, VMC ancora letta a Velocità 0 (la velocità di prima del comando); ``scelta``
    della finestra Telecomando registrata ``dopo`` secondi dopo l'ora del comando (al decimo)."""
    ora = round(time.time() - 3, 1)
    hass.states.async_set(LETTA, "Velocità 0", timestamp=ora - 30)
    hass.states.async_set(GREZZA, "VMGO,00000", timestamp=ora - 1)
    hass.states.async_set(SCELTA, f"{scelta}|{round(ora + dopo, 1)}|scheda")
    variabili = {"vel_prima_del_comando": "Velocità 0", "ora_prima_del_comando": ora}
    return float(_rendi(hass, testo, variabili))


@pytest.mark.parametrize(("tid", "quanti_cicli", "quante_pause"), RIAVVIO_E_RITORNO)
async def test_rilievo_riavvio_e_ritorno_velocita_0_nello_stesso_decimo(hass: HomeAssistant, tid: str,
                                                                       quanti_cicli: int, quante_pause: int) -> None:
    """XIQ|4430 (riavvio degli Inquinanti) e ritorno dell'Umidità alla velocità di avvio: con la Velocità 0 nello stesso
    decimo del comando la ripetizione aspetta il TIMING dalla scelta, 8 s Inquinanti e 4 s Umidità (sulla 101feae il
    ciclo ripeteva il comando alla fine del giro, 4,05 s dopo, e cancellava lo 0). Gli ``until`` di questi cicli non si
    fermano con la Velocità 0 (la ripetizione la decide la pausa): restano come prima."""
    cicli, pause = _cicli_e_pause(tid)
    assert (len(cicli), len(pause)) == (quanti_cicli, quante_pause)
    timing = 8 if tid.startswith("spia_velocita_0") else 4
    for testo in pause:
        # la ripetizione aspetta fino a TIMING + 0,05 s dalla scelta: ancora circa TIMING - 3 s
        assert timing - 3 - 0.4 < _pausa(hass, testo, "00000", 0) <= timing - 3 + 0.4


@pytest.mark.parametrize(("scelta", "dopo", "aspetta"), [
    ("00000", 0.1, True),      # Velocità 0 scelta dopo il comando: come prima (regola C1-N2)
    ("00003", 0, False),       # un'altra velocità nello stesso decimo: come prima
    ("00000", -0.1, False),    # Velocità 0 scelta prima del comando: come prima
])
async def test_regola_riavvio_e_ritorno_altre_scelte_come_prima(hass: HomeAssistant, scelta: str, dopo: float,
                                                               aspetta: bool) -> None:
    for tid, _cicli, _pause in RIAVVIO_E_RITORNO:
        for testo in _cicli_e_pause(tid)[1]:
            assert (_pausa(hass, testo, scelta, dopo) > 0) is aspetta


def _guardia_b38() -> str:
    from tests.test_v10312_rimando import _automazione

    trovato = _cerca(_automazione()["actions"], lambda d: "namespace(i=-1, ts=0)" in str(d.get("value_template", "")))
    assert trovato is not None
    return str(trovato["value_template"])


@pytest.mark.parametrize(("scelta", "dopo", "rilegge"), [
    ("00000", 0, False),       # RILIEVO: Velocità 0 della finestra Telecomando nello stesso decimo del comando 1
    ("00000", 0.1, False),     # Velocità 0 dopo il comando: come prima (ultimo comando = la Velocità 0, già letta)
    ("00003", 0, True),        # un'altra velocità nello stesso decimo: come prima (ultimo comando = l'1, non letto)
    ("00000", -0.1, True),     # Velocità 0 prima del comando: come prima
])
async def test_guardia_b38_velocita_0_nello_stesso_decimo(hass: HomeAssistant, scelta: str, dopo: float,
                                                         rilegge: bool) -> None:
    """Allo scadere di un'attesa (trigger con ``for``) la guardia rilegge la VMC se l'ultimo comando mandato non è
    ancora letto: con la Velocità 0 della finestra Telecomando nello stesso decimo del comando 1 dell'automazione e la
    VMC letta a 0, l'ultimo comando è lo 0 (letto) e la guardia non rilegge (sulla 101feae rileggeva fino a 12 s)."""
    ora = round(time.time() - 3, 1)
    hass.states.async_set("input_text.vmc_master_ultimi_comandi_automazione", f"0|{ora}|0|0|0|0|0|0")
    hass.states.async_set("input_text.vmc_master_ultime_letture_velocita", "0|0|0|0|0|0|0|0")
    hass.states.async_set(SCELTA, f"{scelta}|{round(ora + dopo, 1)}|scheda")
    hass.states.async_set(GREZZA, "VMGO,00000", timestamp=ora + 1)
    hass.states.async_set("sensor.vmc_master_status_ip_interfaccia", "ON-Line")
    variabili = {"repeat": {"index": 1, "first": True}, "qc5_ora_dello_scadere": 0}  # 10.3.15 giro 9: punto QC5
    assert _rendi(hass, _guardia_b38(), variabili).strip().lower() == str(rilegge).lower()


def _variabili_in_viaggio() -> dict:
    """Il passo «Comandi in viaggio al momento della scelta» del Rimando della Scelta."""
    blocchi = [p["variables"] for p in _rimando()["actions"] if "variables" in p]
    (blocco,) = [b for b in blocchi if "pari_alla_scelta" in b and "invio_in_viaggio" in b]
    return blocco


@pytest.mark.parametrize(("codice", "inquinanti", "umidita_da_0", "pari"), [
    ("00000", "on", False, []),    # RILIEVO RZD|4202: Velocità 0 con gli Inquinanti in corso
    ("00000", "off", True, []),    # RILIEVO RZD|2953: Velocità 0 con l'Umidità partita da Velocità 0 in corso
    ("00000", "off", False, [1]),  # nessuna delle due allerte: come prima (le ripetizioni restano il comando in viaggio)
    ("00003", "on", False, [1]),   # un'altra velocità: come prima
])
async def test_rimando_velocita_0_nello_stesso_decimo_con_inquinanti_o_umidita(
        hass: HomeAssistant, codice: str, inquinanti: str, umidita_da_0: bool, pari: list[int]) -> None:
    """Rimando della Scelta, scelta nello stesso decimo del comando 1 in viaggio: con la Velocità 0 e gli Inquinanti (o
    l'Umidità partita da Velocità 0) in corso il comando non è «mandato nello stesso istante della scelta» (i cicli di
    queste allerte vedono lo 0: il riavvio o il ritorno mandato dopo è una decisione nuova e lo 0 non si rimanda); sulla
    101feae era sempre [1]."""
    import ast

    ora = round(time.time() - 2, 1)
    hass.states.async_set("input_text.vmc_master_ultimi_comandi_automazione", f"0|{ora}|0|0|0|0|0|0")
    hass.states.async_set("input_boolean.vmc_master_spia_co2_o_voc", inquinanti)
    hass.states.async_set("binary_sensor.vmc_master_spia_co2_o_voc", inquinanti)   # lo stesso aiutante nella nativa
    _imposta(hass, SPIA_UMIDITA, "on" if umidita_da_0 else "off", ora - 30)
    _imposta(hass, SPIA_U0, "on" if umidita_da_0 else "off", ora - 30)
    # 10.3.15 giro 8 (G1a, G1b): ``tasto_prima_in_viaggio`` (variabile del Rimando, -1 = nessun tasto di prima in viaggio)
    valori: dict = {"codice": codice, "indice": int(codice), "ts_scelta": ora, "in_viaggio": [1], "allerta_scelta": "",
                    "tasto_prima_in_viaggio": "-1", "trigger": {"to_state": {"state": f"{codice}|{ora}|scheda"}}}
    for nome, testo in _variabili_in_viaggio().items():
        reso = _rendi(hass, str(testo), valori).strip()
        valori[nome] = ast.literal_eval(reso) if nome in ("in_viaggio", "pari_alla_scelta") else (
            reso.lower() == "true" if nome in ("zero_vista", "zero_in_uso_all_avvio") else reso)
    assert valori["in_viaggio"] == [1]
    assert valori["pari_alla_scelta"] == pari
    # primo giro dell'attesa: il comando dello stesso decimo annotato dopo l'avvio non diventa «pari alla scelta»
    primo = _cerca(_rimando()["actions"], lambda d: "nello_stesso_istante" in d.get("variables", {}))
    assert primo is not None
    somma = str(primo["variables"]["pari_alla_scelta"])
    valori.update({"nello_stesso_istante": [3]})
    assert ast.literal_eval(_rendi(hass, somma, valori).strip()) == pari + ([] if pari == [] else [3])


# 10.3.14 (verifica finale della 10.3.14, W-2 e W-3; scenari XIQ|1335 e XIQ|2722 dell'audit della 10.3.13 pubblicata):
# W-2: con gli Inquinanti in corso il ripristino di fine Congelamento mandato nello stesso decimo di un tasto Velocità 0
# della finestra Telecomando non vede la scelta: le sue ripetizioni restano il comando in viaggio e lo 0 si rimanda (come
# nella 10.3.13); con ``zero_vista`` la ripetizione era una «decisione nuova» e lo 0 si perdeva. W-3: con gli Inquinanti in
# corso l'avvio degli Inquinanti mandato nello stesso decimo della Velocità 0 letta (telecomando della VMC) e annotato
# dopo l'avvio del Rimando è una decisione presa vedendo la scelta: non è in viaggio e lo 0 non si rimanda (come nella
# 10.3.13); con la correzione C1-N7 era in viaggio e il Rimando rimandava lo 0 a Inquinanti già ripartiti.
CONGELAMENTO = "input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia"
DELTA_SPIA = "input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia"


def _imposta_spia_allerta(hass: HomeAssistant, entity_id: str, stato: str, ora: float) -> None:
    hass.states.async_set(entity_id, stato, timestamp=ora)
    hass.states.async_set(entity_id.replace("input_boolean.", "binary_sensor."), stato, timestamp=ora)


@pytest.mark.parametrize(("congelamento", "delta", "allerta_scelta", "zero"), [
    (0.0, -100.0, "", False),          # RILIEVO W-2: Congelamento finito nello stesso decimo della scelta
    (-0.08, -100.0, "", False),        # Congelamento finito 0,08 s prima della scelta (stesso decimo arrotondato)
    (-100.0, 0.05, "", False),         # Δ Temp. iniziato o finito nello stesso decimo
    (-100.0, -100.0, "congelamento", False),   # Congelamento in corso (velocità memorizzata alla scelta)
    (-100.0, -8.0, "", True),          # regola W-3: Δ Temp. finito 8 s prima: gli Inquinanti vedono lo 0 (come R2)
    (-100.0, -100.0, "", True),        # regola R2 (RZD|4202): nessuna allerta che impone la velocità
])
async def test_rimando_zero_vista_non_con_congelamento_o_delta_nello_stesso_decimo(
        hass: HomeAssistant, congelamento: float, delta: float, allerta_scelta: str, zero: bool) -> None:
    import ast

    ora = round(time.time() - 2, 1)
    hass.states.async_set("input_text.vmc_master_ultimi_comandi_automazione", f"0|{ora}|0|0|0|0|0|0")
    hass.states.async_set("input_boolean.vmc_master_spia_co2_o_voc", "on")
    hass.states.async_set("binary_sensor.vmc_master_spia_co2_o_voc", "on")
    _imposta(hass, SPIA_UMIDITA, "off", ora - 30)
    _imposta(hass, SPIA_U0, "off", ora - 30)
    _imposta_spia_allerta(hass, CONGELAMENTO, "off", ora + congelamento)
    _imposta_spia_allerta(hass, DELTA_SPIA, "off", ora + delta)
    # 10.3.15 giro 8 (G1a, G1b): ``tasto_prima_in_viaggio`` (variabile del Rimando, -1 = nessun tasto di prima in viaggio)
    valori: dict = {"codice": "00000", "indice": 0, "ts_scelta": ora, "in_viaggio": [1], "allerta_scelta": allerta_scelta,
                    "tasto_prima_in_viaggio": "-1", "trigger": {"to_state": {"state": f"00000|{ora}|scheda"}}}
    for nome, testo in _variabili_in_viaggio().items():
        reso = _rendi(hass, str(testo), valori).strip()
        valori[nome] = ast.literal_eval(reso) if nome in ("in_viaggio", "pari_alla_scelta") else (
            reso.lower() == "true" if nome in ("zero_vista", "zero_in_uso_all_avvio") else reso)
    assert valori["zero_vista"] is zero
    assert valori["pari_alla_scelta"] == ([] if zero else [1])


def _primo_giro() -> dict:
    primo = _cerca(_rimando()["actions"], lambda d: "nello_stesso_istante" in d.get("variables", {}))
    assert primo is not None
    return primo["variables"]


@pytest.mark.parametrize(("zero", "congelamento", "zero_dopo", "in_viaggio", "pari", "invio"), [
    (True, -100.0, True, [6], [], "INVIO"),         # RILIEVO W-3: avvio degli Inquinanti dello stesso decimo: non in viaggio
    (True, 0.03, False, [6, 3], [3], "SCELTA"),     # Congelamento finito nello stesso decimo, annotato dopo l'avvio
    (False, -100.0, False, [6, 3], [3], "SCELTA"),  # senza zero_vista: come la correzione C1-N7 (RZD|2108)
])
async def test_rimando_primo_giro_stesso_decimo_con_zero_vista(
        hass: HomeAssistant, zero: bool, congelamento: float, zero_dopo: bool, in_viaggio: list[int], pari: list[int],
        invio: str) -> None:
    import ast

    ora = round(time.time() - 2, 1)
    invio_prima = ora - 8.0
    hass.states.async_set("input_text.vmc_master_ultimi_comandi_automazione", f"0|0|0|{ora}|0|0|{invio_prima}|0")
    _imposta_spia_allerta(hass, CONGELAMENTO, "off", ora + congelamento)
    _imposta_spia_allerta(hass, DELTA_SPIA, "off", ora - 100)
    valori: dict = {"codice": "00000", "indice": 0, "ts_scelta": ora, "in_viaggio": [6], "pari_alla_scelta": [],
                    "zero_vista": zero, "zero_in_uso_all_avvio": False, "invio_in_viaggio": invio_prima,
                    "repeat": {"index": 1, "first": True}}
    for nome, testo in _primo_giro().items():
        reso = _rendi(hass, str(testo), valori).strip()
        valori[nome] = ast.literal_eval(reso) if nome in ("in_viaggio", "pari_alla_scelta", "nello_stesso_istante") else (
            reso.lower() == "true" if nome == "zero_vista" else float(reso))
    assert valori["nello_stesso_istante"] == [3]
    assert valori["zero_vista"] is zero_dopo
    assert valori["in_viaggio"] == in_viaggio
    assert valori["pari_alla_scelta"] == pari
    assert valori["invio_in_viaggio"] == pytest.approx(invio_prima if invio == "INVIO" else ora)
