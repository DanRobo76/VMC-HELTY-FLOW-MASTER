"""10.3.13: correzioni dell'audit della 10.3.12 pubblicata sulle allerte (B1-N1, B1-N3, B1-X3).

- B1-N1 (basso): i cicli di conferma del riavvio degli Inquinanti (20 cicli del ramo «spia_velocita_0_inquinanti_co2_voc»)
  e del ritorno dell'Umidità alla velocità di avvio (ramo «umidita_velocita_0») si fermavano con qualunque scelta
  dell'utente fatta dopo il comando, anche con la Velocità 0 scelta di nuovo mentre il comando di riavvio era in
  viaggio: la VMC restava ferma per tutta l'allerta. Il Foglio Logiche (A27) fa eccezione proprio per questi due casi:
  «GLI INQUINANTI ANCORA PRESENTI, CHE RIAVVIANO A VELOCITA' 1 LA VMC FERMATA A VELOCITA' 0; L'UMIDITA' CHE HA AVVIATO
  LA VMC DA VELOCITA' 0, CHE LA RIPORTA ALLA VELOCITA' DI AVVIO». Ora l'uscita «scelta registrata» di quei cicli vale
  salvo la Velocità 0 (come i cicli delle allerte che impongono la velocità con la velocità memorizzata, A1-N1 della
  10.3.12): con la Velocità 0 scelta il ciclo ripete il comando. Classe: 21 cicli (41 controlli) nel package e i 12
  modelli nuovi del motore nativo.
- B1-N3 (basso): il Rimando della Scelta prendeva il comando dell'automazione con la stessa velocità di quello in viaggio
  alla scelta, mandato di nuovo dopo la scelta, per il comando in viaggio: rimandava la scelta (per esempio la Velocità
  0 dopo il riavvio degli Inquinanti) e la VMC si fermava di nuovo. Ora quel comando, mandato più di 1 secondo dopo la
  scelta, è una decisione nuova dell'automazione (il ciclo che lo ripete si ferma con la scelta, salvo le eccezioni di
  A27): il Rimando non rimanda.
- B1-X3 (nota): il Δ Temp. iniziato dopo il Lim. Δ PdR con la scelta in viaggio (VMC ancora alla Velocità 0 del Lim. Δ
  PdR, spia del Δ non ancora accesa): il Rimando mandava la scelta invece di segnarla per il Δ Temp. Ora il Δ Temp. vale
  iniziato dopo l'attesa del suo avvio (come nel ciclo dei rimandi) e, con il Lim. Δ PdR segnato alla scelta, anche con
  la VMC ancora alla Velocità 0.

Sulla 97ea01e (10.3.12 pubblicata) falliscono tutti i test tranne i due casi di controllo (la copia del comando in
viaggio entro 1 s, che si rimanda come prima, e i due casi di B1-X3 senza Δ Temp. iniziato o senza Lim. Δ PdR).
"""

from __future__ import annotations

from datetime import timedelta
from typing import Any

import pytest
import yaml
from homeassistant.core import HomeAssistant
from homeassistant.helpers.template import Template

from tests.test_v10312_conferma import (
    _ENTITA,
    LETTURA,
    PKG,
    SCELTE,
    STATUS,
    _controlli,
    _esito,
    _modelli_nativi_della_classe,
    _scelta_salvo,
    _stati_base,
    _variabili,
)
from tests.test_v10312_rimando import (
    COMANDI,
    DELTA,
    GREZZA,
    MEMORIZZATA,
    SCELTA,
    SPIA_DELTA,
    _allerta_in_corso,
    _avanza,
    _comandi,
    _ora,
    _prepara_rimando,
    _rendi,
    _rimando,
    _ventola,
)

SALVO_0 = _scelta_salvo("00000")
TRIGGER_DEL_RIAVVIO = {"spia_velocita_0_inquinanti_co2_voc": 20, "umidita_velocita_0": 1}


class _Carica(yaml.SafeLoader):
    pass


_Carica.add_multi_constructor("!", lambda carica, tag, nodo: None)


def _cicli_per_trigger(nodo: Any, trigger: tuple[str, ...] = ()) -> list[tuple[tuple[str, ...], dict]]:
    """(trigger del ramo, ciclo) di ogni ciclo «repeat … until» che manda un comando alla VMC."""
    trovati: list[tuple[tuple[str, ...], dict]] = []
    if isinstance(nodo, dict):
        if "conditions" in nodo and "sequence" in nodo:
            ids = [i for c in nodo["conditions"] if isinstance(c, dict) and c.get("condition") == "trigger"
                   for i in (c["id"] if isinstance(c["id"], list) else [c["id"]])]
            if ids:
                trigger = tuple(ids)
        ripeti = nodo.get("repeat")
        if isinstance(ripeti, dict) and "until" in ripeti and "shell_command.vmc_master_" in str(ripeti["sequence"]):
            trovati.append((trigger, ripeti))
        for v in nodo.values():
            trovati += _cicli_per_trigger(v, trigger)
    elif isinstance(nodo, list):
        for v in nodo:
            trovati += _cicli_per_trigger(v, trigger)
    return trovati


def test_b1n1_classe_dei_cicli_del_riavvio() -> None:
    """I 21 cicli del riavvio degli Inquinanti (tutti i cicli del loro ramo) e del ritorno dell'Umidità hanno SCELTA
    salvo la Velocità 0 (until e controllo dopo il ciclo: 41 controlli). Gli altri 4 controlli con la Velocità 0 esclusa
    sono quelli dei 2 cicli del Congelamento e del Δ Temp. con la Velocità 0 memorizzata (A1-N1 della 10.3.12)."""
    automazione = yaml.load((PKG / "vmc_master_automazione.txt").read_text(encoding="utf-8"), Loader=_Carica)  # noqa: S506
    cicli = _cicli_per_trigger(automazione["actions"])
    # audit B1-X4: +1, il ciclo della velocità tenuta alla fine delle allerte con un'attesa (non è del riavvio)
    # 10.3.15 giro 10 (QF4 = A, D-F6): +8, il ciclo della velocità di fine allerta (non è del riavvio) negli 8 rami del ripristino dopo il Black-Out
    assert len(cicli) == 220
    for tid, numero in TRIGGER_DEL_RIAVVIO.items():
        # il ramo dell'Umidità ha anche il ciclo che manda la Velocità 0 (escluso: con la Velocità 0 scelta la VMC è
        # già dove la porta il comando)
        del_ramo = [c for t, c in cicli if t == (tid,) and "vmc_master_velocita_0" not in str(c["sequence"])]
        assert len(del_ramo) == numero, tid
        assert all(SALVO_0 in c["until"][0]["value_template"] for c in del_ramo), tid
    assert [str(c["sequence"]).count("{{ comando_avvio }}") for t, c in cicli if t == ("umidita_velocita_0",)] == [1, 0]
    testo = (PKG / "vmc_master_automazione.txt").read_text(encoding="utf-8")
    # 10.3.15 giro 12 (g12-c): i 2 cicli del Congelamento e del Δ Temp. con la Velocità 0 memorizzata escludono anche la
    # velocità dell'allerta (forma «not in [...]», tests/test_v10315_giro12_qc6_conferma.py): - 2 until e - 4 controlli
    # 10.3.15 giro 13 (g13-c): i 2 cicli «PdR Vel. 0 con Spia Free» (Lim. Δ PdR, nessuna velocità memorizzata) non si
    # fermano con la scelta della Velocità 0, la velocità dell'allerta (tests/test_v10315_giro13_qc6_registro.py): + 2
    # until e + 4 controlli
    assert sum(SALVO_0 in c["until"][0]["value_template"] for _, c in cicli) == 23
    assert sum(SALVO_0 in t for _, t in _controlli("vmc_master_automazione.txt")) == 45
    assert testo.count(SALVO_0) == 45
    assert SALVO_0 not in (PKG / "vmc_master.yaml").read_text(encoding="utf-8")


async def test_b1n1_la_velocita_0_scelta_non_ferma_il_riavvio(hass: HomeAssistant) -> None:
    """I 41 controlli (e i 4 dei cicli delle allerte con la Velocità 0 memorizzata) resi con Home Assistant: VMC di
    nuovo letta a Velocità 0 (la velocità di prima del comando di riavvio) e Velocità 0 scelta dopo il comando: il ciclo
    continua e ripete il riavvio [Foglio Logiche A27]; un'altra velocità scelta dopo il comando lo ferma, come prima."""
    _stati_base(hass)
    ora = 1_800_000_000.0
    hass.states.async_set(LETTURA, "Velocità 0")
    hass.states.async_set(STATUS, "unavailable")
    controlli = [(r, t) for r, t in _controlli("vmc_master_automazione.txt") if SALVO_0 in t]
    assert len(controlli) == 45   # 10.3.15 giro 12 (g12-c): - 4 (forma «not in [...]» nei cicli delle allerte); giro 13 (g13-c): + 4 (cicli «PdR Vel. 0 con Spia Free»)
    sbagliati = []
    for ruolo, testo in controlli:
        hass.states.async_set(SCELTE, f"00000|{ora + 3.0}|lettura")
        if _esito(hass, ruolo, testo, _variabili("Velocità 0", ora)):
            sbagliati.append(("Velocità 0 scelta ferma il riavvio", testo[:120]))
        hass.states.async_set(SCELTE, f"00002|{ora + 3.0}|scheda")
        if not _esito(hass, ruolo, testo, _variabili("Velocità 0", ora)):
            sbagliati.append(("Velocità 2 scelta non ferma il ciclo", testo[:120]))
    assert sbagliati == []


async def test_b1n1_motore_nativo(hass: HomeAssistant) -> None:
    """Gli stessi controlli nel motore nativo (17 modelli con SCELTA salvo la Velocità 0: 12 nuovi, quello del ritorno
    dell'Umidità e i 4 dei cicli delle allerte della 10.3.12; 10.3.15 giro 7, Classe D: + 2, until e controllo del ciclo
    della Velocità 1 all'avvio del Δ Temp., dove la Velocità 0 ferma il ciclo solo con la Free sospesa), resi con il
    motore e con Home Assistant: stesso risultato, la Velocità 0 scelta (senza la Free sospesa) non ferma il ciclo."""
    from custom_components.vmc_master.nativa.motore.contesto import Contesto
    from tests.nativa.motore.traduci_fase4 import mappa_fase4

    mappa = mappa_fase4().entita
    modelli = [f for f in _modelli_nativi_della_classe() if SALVO_0 in f.sorgente]
    assert len(modelli) == 17   # 10.3.15 giro 12 (g12-c): - 4 (forma «not in [...]» nei cicli delle allerte); giro 13 (g13-c): + 2 (until e controllo dei cicli «PdR Vel. 0 con Spia Free», stesso testo nei 2 cicli)
    c = Contesto(hass)
    ora = 1_800_000_000.0

    def imposta(stati: dict[str, str]) -> None:
        for e, v in stati.items():
            hass.states.async_set(mappa.get(e, e), v)

    imposta({"input_number.vmc_master_attesa_blackout_rilevazione": "32", "sensor.vmc_master_status_ip_interfaccia":
             "ON-Line", LETTURA: "Velocità 0", STATUS: "unavailable"})
    for f in modelli:
        imposta({e: "off" for e in set(_ENTITA.findall(f.sorgente)) if e.startswith(("input_boolean.", "binary_sensor."))})
        ferma = "False" if f.sorgente.startswith("{{ not (") else "True"
        testo = _ENTITA.sub(lambda m: mappa.get(m.group(0), m.group(0)), f.sorgente)
        for scelta, attesa in ((f"00000|{ora + 3.0}|lettura", False), (f"00002|{ora + 3.0}|scheda", True)):
            imposta({SCELTE: scelta})
            nativa = c.testo(f, _variabili("Velocità 0", ora))
            assert nativa == Template(testo, hass).async_render(_variabili("Velocità 0", ora), parse_result=False)
            assert (nativa == ferma) is attesa, (f.__name__, scelta)


# ------------------------------------------------------------------------------------- B1-N3 (automazione vera)
async def _riavvio_e_scelta(hass: HomeAssistant, freezer, dopo: float, prima: float = 3,
                            scelta_utente: str = "00000|{}|lettura") -> list[str]:
    """Comando di riavvio a Velocità 1 in viaggio (``prima`` secondi prima della scelta), Velocità 0 scelta dal
    telecomando della VMC (o ``scelta_utente``); il ciclo di conferma rimanda la Velocità 1 ``dopo`` secondi dopo la
    scelta (ora annotata dal Registro)."""
    chiamati = await _prepara_rimando(hass, None)
    scelta = _ora()
    await hass.services.async_call("input_text", "set_value",
                                   {"entity_id": COMANDI, "value": _comandi(v1=round(scelta - prima, 1))}, blocking=True)
    await hass.services.async_call("input_text", "set_value",
                                   {"entity_id": SCELTA, "value": scelta_utente.format(scelta)}, blocking=True)
    await _avanza(hass, freezer, 4)
    # il comando di riavvio arriva (la VMC va a Velocità 1: la scelta è cancellata) e il ciclo lo ha mandato di nuovo
    hass.states.async_set(GREZZA, _ventola(1))
    hass.states.async_set(MEMORIZZATA, _ventola(1))
    await hass.services.async_call("input_text", "set_value",
                                   {"entity_id": COMANDI, "value": _comandi(v1=round(scelta + dopo, 1))}, blocking=True)
    await _avanza(hass, freezer, 40)
    return chiamati


async def test_b1n3_comando_nuovo_con_la_stessa_velocita_non_rimanda(hass: HomeAssistant, freezer) -> None:
    """Il riavvio degli Inquinanti rimandato 4 s dopo la scelta della Velocità 0 (il ciclo ripete con la Velocità 0
    scelta, B1-N1) è una decisione nuova dell'automazione: il Rimando non manda la Velocità 0 [Foglio Logiche A27]. Prima
    la mandava 8 s dopo, e la VMC si fermava di nuovo."""
    chiamati = await _riavvio_e_scelta(hass, freezer, 4.0)
    assert "vmc_master_velocita_0" not in chiamati


async def test_b1n3_la_copia_entro_un_secondo_resta_il_comando_in_viaggio(hass: HomeAssistant, freezer) -> None:
    """Una copia del comando in viaggio annotata entro 1 s dalla scelta (il ciclo che la manda non ha ancora visto la
    scelta) resta il comando in viaggio: la scelta si rimanda, come prima."""
    chiamati = await _riavvio_e_scelta(hass, freezer, 0.5)
    assert "vmc_master_velocita_0" in chiamati


async def test_b1n3_comando_nello_stesso_decimo_di_secondo_della_scelta(hass: HomeAssistant, freezer) -> None:
    """Scenari GEM|354|CO2|6 e GEM|2684|UMID|0: il comando dell'automazione annotato nello stesso decimo di secondo
    della scelta (Velocità 4 dalla finestra Telecomando 0,02 s dopo il riavvio degli Inquinanti). Il suo ciclo di
    conferma non vede la scelta (l'ora della scelta non è maggiore dell'ora prima del comando, arrotondate a 0,1 s) e
    lo ripete 4 s dopo: la ripetizione resta il comando in viaggio e la scelta si rimanda [Foglio Logiche A27: con
    un'altra velocità scelta la ripetizione si interrompe]. Con la prima correzione di B1-N3 la ripetizione valeva come
    un comando nuovo e la scelta andava persa."""
    chiamati = await _riavvio_e_scelta(hass, freezer, 4.0, prima=0, scelta_utente="00004|{}|scheda")
    assert "vmc_master_velocita_4" in chiamati


# ------------------------------------------------------------------------------------------- B1-X3 (variabili)
def _allerta_dopo_l_attesa(hass: HomeAssistant, allerta_scelta: str) -> str:
    blocchi = [p["variables"] for p in _rimando()["actions"] if "variables" in p]
    (prima,) = [b for b in blocchi if "chiave" in b]
    (variabili,) = [b for b in blocchi if "allerta" in b]
    valori: dict[str, Any] = {"indice": 3, "segna_subito": False, "allerta_ora": "", "allerta_scelta": allerta_scelta}
    valori["chiave"] = _rendi(hass, prima["chiave"], valori).strip()
    valori["allerta_ora"] = _rendi(hass, prima["allerta_ora"], valori).strip()
    return _rendi(hass, variabili["allerta"], valori).strip()


@pytest.mark.parametrize(("allerta_scelta", "secondi", "attesa"), [
    ("pdr", 5, "delta"),    # Δ Temp. iniziato (attesa del suo avvio passata), VMC ancora alla Velocità 0 del Lim. Δ PdR
    ("pdr", 2, ""),         # Δ Temp. non ancora iniziato
    ("", 5, ""),            # VMC a Velocità 0 senza il Lim. Δ PdR alla scelta: non è la velocità del Δ Temp.
])
async def test_b1x3_delta_dopo_il_pdr(hass: HomeAssistant, freezer, allerta_scelta: str, secondi: int,
                                      attesa: str) -> None:
    """Il Rimando riconosce il Δ Temp. iniziato dopo il Lim. Δ PdR (spia del Δ ancora spenta, VMC ancora a Velocità 0):
    la scelta si segna per il Δ Temp. invece di mandarla alla VMC [Foglio Logiche D6, A27]."""
    _allerta_in_corso(hass, "delta", 0)
    hass.states.async_set(SPIA_DELTA, "off")
    hass.states.async_set(DELTA, "No")
    hass.states.async_set(DELTA, "Si")
    freezer.tick(timedelta(seconds=secondi))
    assert _allerta_dopo_l_attesa(hass, allerta_scelta) == attesa
