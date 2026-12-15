"""10.3.13 (unione delle correzioni dell'audit della 10.3.12 pubblicata): nel Rimando della Scelta la conferma della
velocità che la VMC ha già da almeno 1 secondo non è una decisione nuova dell'automazione.

Scenari RGE|2513 e RGE|2962 del banco di B1 (Umidità che ha avviato la VMC da Velocità 0): l'utente sceglie una
velocità (4; 5) mentre è in viaggio il comando con cui l'Umidità conferma la velocità scelta prima (3; 2); il comando
arriva e cancella la scelta, la VMC è letta alla velocità del comando e 4 secondi dopo l'Umidità memorizza la velocità
letta e la conferma con lo stesso comando. Con la regola di B1-N3 (un comando con la velocità di quello in viaggio,
mandato più di 1 secondo dopo la scelta, è una decisione nuova) il Rimando non rimandava la scelta: VMC a 3 e a 2 invece
di 4 e 5 [Foglio Logiche A27 N.B. «UNA VELOCITA' SCELTA MENTRE UN COMANDO DELL'AUTOMAZIONE E' ANCORA IN VIAGGIO VERSO LA
VMC NON VIENE CANCELLATA: QUANDO IL COMANDO E' ARRIVATO LA SCELTA VIENE RIMANDATA»; A21 «SE DURANTE L'ALLERTA SI CAMBIA
VELOCITA', LA NUOVA VELOCITA' VIENE MEMORIZZATA DOPO 4 SECONDI»]. I due scenari passavano sulla 97ea01e e con la sola
correzione del Registro (B1-N4/N5/N2): la regressione nasceva dall'unione con B1-N3.

Ora un comando con la velocità di quello in viaggio non è nuovo se la VMC era già letta a quella velocità da più di 1
secondo quando è stato annotato (conferma di una lettura: l'Umidità o un'altra allerta che memorizza la velocità dopo la
sua attesa). Le decisioni nuove di B1-N3 restano tali: il riavvio degli Inquinanti e il ritorno dell'Umidità alla
velocità di avvio partono con la VMC letta a Velocità 0, e le ripetizioni del loro ciclo di conferma sono mandate prima
che la VMC sia letta alla loro velocità (il ciclo si ferma appena la legge).

Seconda parte (scenari RCN|696, RCN|3616 e RCN|4645 del banco di B1, passati sulla 97ea01e e sulla ae7cf94): una
decisione nuova vista alla fine della prima attesa resta nuova anche quando il suo ciclo di conferma la ripete con la
VMC già alla sua velocità (Velocità 0 del Lim. Δ PdR in viaggio, Velocità 3 scelta, il Congelamento che inizia e
ripete la Velocità 0 ogni 4 secondi: le ripetizioni con la VMC già a 0 sembravano conferme, l'attesa del comando nuovo
finiva subito e la scelta non si segnava più per l'allerta; a fine allerte la VMC andava alla Velocità 1 di prima del
Lim. Δ PdR invece della 3 scelta) [Foglio Logiche A27 N.B., C6, D6]. Variabile nuova ``nuovi_in_viaggio``.

Le prove fanno girare il Rimando del package in Home Assistant con l'orologio finto (VMC e Registro finti, come in
``test_v10313_allerte``); la variabile ``nuovi`` è resa anche dal motore della modalità nativa (``_rendi``: stesso
risultato). Sulla ae7cf94 falliscono la prima prova e la prova della variabile; sulla 87f0c97 (prima parte)
falliscono la prova delle ripetizioni dell'allerta e il caso della decisione già vista nella prova della variabile.
"""

from __future__ import annotations

from datetime import timedelta

from homeassistant.core import Event, HomeAssistant

from tests.test_v10312_rimando import (
    COMANDI,
    GREZZA,
    LETTA,
    MEMORIZZATA,
    NOMI,
    SCELTA,
    _avanza,
    _comandi,
    _ora,
    _prepara_rimando,
    _rendi,
    _rimando,
    _ventola,
)

DELTA_SEGNATA = "|delta"


async def _scelta_e_conferma(hass: HomeAssistant, freezer, scelta_utente: str, in_viaggio: int, letta_dopo: float,
                             conferma_dopo: float) -> list[str]:
    """Comando con la velocità ``in_viaggio`` annotato 0,5 s prima della scelta ``scelta_utente`` (eseguita subito
    dalla VMC); ``letta_dopo`` secondi dopo la scelta il comando arriva e la VMC è letta alla sua velocità;
    ``conferma_dopo`` secondi dopo la scelta l'automazione manda di nuovo la stessa velocità (ora annotata dal
    Registro)."""
    chiamati = await _prepara_rimando(hass, None)
    scelta = _ora()
    codice = int(scelta_utente[:5])
    hass.states.async_set(GREZZA, _ventola(codice))
    hass.states.async_set(MEMORIZZATA, _ventola(codice))
    hass.states.async_set(LETTA, NOMI[codice])
    await hass.services.async_call("input_text", "set_value",
                                   {"entity_id": COMANDI, "value": _comandi(**{f"v{in_viaggio}": round(scelta - 0.5, 1)})},
                                   blocking=True)
    await hass.services.async_call("input_text", "set_value",
                                   {"entity_id": SCELTA, "value": scelta_utente.format(scelta)}, blocking=True)
    await _avanza(hass, freezer, int(letta_dopo))
    # il comando in viaggio arriva: la VMC è letta alla sua velocità (la scelta è cancellata)
    hass.states.async_set(GREZZA, _ventola(in_viaggio))
    hass.states.async_set(MEMORIZZATA, _ventola(in_viaggio))
    hass.states.async_set(LETTA, NOMI[in_viaggio])
    await _avanza(hass, freezer, int(conferma_dopo - letta_dopo))
    await hass.services.async_call(
        "input_text", "set_value",
        {"entity_id": COMANDI, "value": _comandi(**{f"v{in_viaggio}": round(scelta + conferma_dopo, 1)})}, blocking=True)
    await _avanza(hass, freezer, 40)
    return chiamati


async def test_conferma_della_velocita_gia_letta_rimanda_la_scelta(hass: HomeAssistant, freezer) -> None:
    """RGE|2513: Velocità 4 scelta con la conferma della Velocità 3 dell'Umidità in viaggio; la VMC torna a 3 (letta 2 s
    dopo la scelta) e l'Umidità conferma la Velocità 3 4 s dopo: la scelta si rimanda (prima la VMC restava a 3)."""
    chiamati = await _scelta_e_conferma(hass, freezer, "00004|{}|lettura", 3, 2, 6)
    assert "vmc_master_velocita_4" in chiamati
    assert "vmc_master_velocita_3" not in chiamati


async def test_ripetizione_prima_della_lettura_resta_decisione_nuova(hass: HomeAssistant, freezer) -> None:
    """B1-N3 come in ``test_v10313_allerte``, con la VMC letta alla velocità del riavvio nello stesso istante in cui il
    ciclo lo ripete (la ripetizione parte prima della lettura): resta una decisione nuova, la Velocità 0 non si
    manda."""
    chiamati = await _scelta_e_conferma(hass, freezer, "00000|{}|lettura", 1, 4, 4)
    assert "vmc_master_velocita_0" not in chiamati


async def test_riavvio_con_la_vmc_a_velocita_0_resta_decisione_nuova(hass: HomeAssistant, freezer) -> None:
    """Riavvio degli Inquinanti a Velocità 1 mandato di nuovo 6 s dopo la scelta della Velocità 0, con la VMC ancora
    letta a Velocità 0 (il comando in viaggio non è ancora arrivato): decisione nuova, la Velocità 0 non si manda."""
    chiamati = await _prepara_rimando(hass, None)
    scelta = _ora()
    hass.states.async_set(GREZZA, _ventola(0))
    hass.states.async_set(MEMORIZZATA, _ventola(0))
    hass.states.async_set(LETTA, NOMI[0])
    await hass.services.async_call("input_text", "set_value",
                                   {"entity_id": COMANDI, "value": _comandi(v1=round(scelta - 3, 1))}, blocking=True)
    await hass.services.async_call("input_text", "set_value",
                                   {"entity_id": SCELTA, "value": f"00000|{scelta}|lettura"}, blocking=True)
    await _avanza(hass, freezer, 6)
    await hass.services.async_call("input_text", "set_value",
                                   {"entity_id": COMANDI, "value": _comandi(v1=round(scelta + 6, 1))}, blocking=True)
    await _avanza(hass, freezer, 1)
    hass.states.async_set(GREZZA, _ventola(1))
    hass.states.async_set(MEMORIZZATA, _ventola(1))
    hass.states.async_set(LETTA, NOMI[1])
    await _avanza(hass, freezer, 40)
    assert "vmc_master_velocita_0" not in chiamati


def _modello_nuovi() -> str:
    (blocco,) = [p["variables"] for p in _rimando()["actions"] if "variables" in p and "nuovi" in p["variables"]]
    return blocco["nuovi"]


async def test_variabile_nuovi_con_home_assistant_e_motore_nativo(hass: HomeAssistant, freezer) -> None:
    """La variabile ``nuovi`` (resa da Home Assistant e dal motore nativo): la Velocità 3 in viaggio annotata di nuovo
    dopo la scelta della Velocità 4 è nuova se la VMC non è letta a 3, o è letta a 3 da meno di 1 secondo prima
    dell'annotazione; non è nuova (conferma) se la VMC è letta a 3 da più di 1 secondo."""
    await _prepara_rimando(hass, None)
    testo = _modello_nuovi()
    for k in range(8):
        assert f"'{NOMI[k]}'" in testo
    adesso = _ora()
    variabili = {"indice": 4, "ts_scelta": adesso - 3, "in_viaggio": [3], "pari_alla_scelta": []}
    casi = [
        ("Velocità 0", 2.0, [], "[3]"),     # VMC non alla velocità del comando: decisione nuova
        ("Velocità 3", 0.5, [], "[3]"),     # letta a 3 da 0,5 s all'annotazione: ripetizione prima della lettura
        ("Velocità 3", 2.0, [], "[]"),      # letta a 3 da 2 s: conferma della velocità che la VMC ha già
        ("Velocità 3", 4.0, [], "[]"),      # letta a 3 da 4 s (memoria dell'Umidità dopo la sua attesa): conferma
        ("Velocità 3", 4.0, [3], "[3]"),    # decisione nuova vista alla fine della prima attesa: resta nuova
    ]
    for lettura, dopo, nuovi_in_viaggio, atteso in casi:
        variabili["nuovi_in_viaggio"] = nuovi_in_viaggio
        hass.states.async_set(LETTA, "Non disponibile")
        freezer.tick(timedelta(seconds=1))
        hass.states.async_set(LETTA, lettura)
        letta_alle = hass.states.get(LETTA).last_changed.timestamp()
        await hass.services.async_call("input_text", "set_value",
                                       {"entity_id": COMANDI, "value": _comandi(v3=round(letta_alle + dopo, 1))},
                                       blocking=True)
        assert _rendi(hass, testo, variabili).strip() == atteso, (lettura, dopo, nuovi_in_viaggio)


async def test_decisione_nuova_resta_con_le_ripetizioni_del_suo_ciclo(hass: HomeAssistant, freezer) -> None:
    """RCN|696 in piccolo, con il Δ Temp. in corso: Velocità 1 in viaggio, Velocità 3 scelta dalla finestra Telecomando
    (eseguita subito); la VMC torna a 1 2 s dopo e 0,5 s dopo l'allerta manda la Velocità 1 (decisione nuova: la VMC
    era a 1 da meno di 1 secondo), poi il suo ciclo la ripete ogni 4 s con la VMC già a 1. La scelta si segna per il
    Δ Temp. («|delta», la memorizza l'allerta) e non si manda alla VMC. Con la sola prima parte le ripetizioni facevano
    dimenticare la decisione nuova: niente segno, la scelta andava persa."""
    chiamati = await _prepara_rimando(hass, "delta")
    valori: list[str] = []

    def annota(evento: Event) -> None:
        if evento.data["entity_id"] == SCELTA and evento.data["new_state"] is not None:
            valori.append(evento.data["new_state"].state)

    hass.bus.async_listen("state_changed", annota)
    scelta = _ora()
    hass.states.async_set(GREZZA, _ventola(3))
    hass.states.async_set(MEMORIZZATA, _ventola(3))
    hass.states.async_set(LETTA, NOMI[3])
    await hass.services.async_call("input_text", "set_value",
                                   {"entity_id": COMANDI, "value": _comandi(v1=round(scelta - 0.5, 1))}, blocking=True)
    await hass.services.async_call("input_text", "set_value",
                                   {"entity_id": SCELTA, "value": f"00003|{scelta}|scheda"}, blocking=True)
    await _avanza(hass, freezer, 2)
    hass.states.async_set(GREZZA, _ventola(1))
    hass.states.async_set(MEMORIZZATA, _ventola(1))
    hass.states.async_set(LETTA, NOMI[1])
    for dopo in (2.5, 6.5, 10.5):
        await hass.services.async_call("input_text", "set_value",
                                       {"entity_id": COMANDI, "value": _comandi(v1=round(scelta + dopo, 1))},
                                       blocking=True)
        await _avanza(hass, freezer, 4)
    await _avanza(hass, freezer, 40)
    assert f"00003|{scelta}|scheda{DELTA_SEGNATA}" in valori
    assert "vmc_master_velocita_3" not in chiamati
