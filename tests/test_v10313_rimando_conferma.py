"""10.3.13 (unione delle correzioni dell'audit della 10.3.12 pubblicata): nel Rimando della Scelta la conferma della
velocità che la VMC ha già quando parte il comando non è una decisione nuova dell'automazione.

Scenari RGE|2513 e RGE|2962 del banco di B1 (Umidità che ha avviato la VMC da Velocità 0): l'utente sceglie una
velocità (4; 5) mentre è in viaggio il comando con cui l'Umidità conferma la velocità scelta prima (3; 2); il comando
arriva e cancella la scelta, la VMC è letta alla velocità del comando e 4 secondi dopo l'Umidità memorizza la velocità
letta e la conferma con lo stesso comando. Con la regola di B1-N3 (un comando con la velocità di quello in viaggio,
mandato più di 1 secondo dopo la scelta, è una decisione nuova) il Rimando non rimandava la scelta: VMC a 3 e a 2 invece
di 4 e 5 [Foglio Logiche A27 N.B. «UNA VELOCITA' SCELTA MENTRE UN COMANDO DELL'AUTOMAZIONE E' ANCORA IN VIAGGIO VERSO LA
VMC NON VIENE CANCELLATA: QUANDO IL COMANDO E' ARRIVATO LA SCELTA VIENE RIMANDATA»; A21 «SE DURANTE L'ALLERTA SI CAMBIA
VELOCITA', LA NUOVA VELOCITA' VIENE MEMORIZZATA DOPO 4 SECONDI»]. I due scenari passavano sulla 97ea01e e con la sola
correzione del Registro (B1-N4/N5/N2): la regressione nasceva dall'unione con B1-N3.

Seconda parte (scenari RCN|696, RCN|3616 e RCN|4645 del banco di B1, passati sulla 97ea01e e sulla ae7cf94): una
decisione nuova vista alla fine della prima attesa resta nuova anche quando il suo ciclo di conferma la ripete con la
VMC già alla sua velocità. Con la prima parte (VMC letta da almeno 1 secondo) la Velocità 0 del Congelamento, iniziato
dopo la scelta della Velocità 3 con la Velocità 0 del Lim. Δ PdR in viaggio, era nuova al primo invio e diventava una
conferma alle ripetizioni ogni 4 secondi: l'attesa del comando nuovo finiva subito e la scelta non si segnava più per
l'allerta; a fine allerte la VMC andava alla Velocità 1 di prima del Lim. Δ PdR invece della 3 scelta [Foglio Logiche
A27 N.B., C6, D6]. Variabile nuova ``nuovi_in_viaggio``. Con la terza parte quella Velocità 0, mandata 0,05 secondi
dopo la lettura della Velocità 0 del Lim. Δ PdR arrivata, è una conferma fin dal primo invio, come nella 10.3.12; la
variabile serve per una decisione nuova mandata con la VMC a un'altra velocità e poi ripetuta dal suo ciclo.

Terza parte (scenari B|CO2|i|0|L|B|4, B|CO2|i|0|L|R|4, B|VOC|i|0|L|B|4 e B|VOC|i|0|L|R|4 della famiglia Black-Out
del simulatore, giusti sulla 10.3.12 e sbagliati da B1-N3 in poi): Inquinanti in corso, VMC lenta, Velocità 4 scelta dal telecomando della VMC mentre è in viaggio la
Velocità 1 dell'allerta; il comando arriva e cancella la scelta e l'allerta conferma la Velocità 1 0,05 secondi dopo la
lettura. La prima correzione chiedeva che la VMC fosse letta a quella velocità da almeno 1 secondo: la conferma subito
dopo la lettura restava una decisione nuova e la scelta non si rimandava (VMC a 1, poi a 0 a fine allerta invece che a
4). Ora conta la lettura al momento dell'invio: un comando con la velocità di quello in viaggio è una decisione nuova
solo se parte con la VMC a un'altra velocità (il riavvio degli Inquinanti e il ritorno dell'Umidità partono con la VMC
a Velocità 0 o a un'altra velocità; le ripetizioni del ciclo di conferma partono prima che la VMC sia letta alla loro
velocità, perché il ciclo si ferma appena la legge). Le ore dei comandi sono annotate al decimo di secondo: una lettura
e un comando nello stesso decimo di secondo contano come conferma (la scelta si rimanda, come nella 10.3.12).

Le prove fanno girare il Rimando del package in Home Assistant con l'orologio finto (VMC e Registro finti, come in
``test_v10313_allerte``); la variabile ``nuovi`` è resa anche dal motore della modalità nativa (``_rendi``: stesso
risultato). Sulla ae7cf94 falliscono la prima prova, la prova dello stesso decimo di secondo, la prova della conferma
subito dopo la lettura e la prova della variabile; sulla 87f0c97 (prima parte) falliscono le ultime tre e la prova
delle ripetizioni dell'allerta; sulla 7dce0ef (prima e seconda parte) falliscono la prova dello stesso decimo di
secondo, la prova della conferma subito dopo la lettura e la prova della variabile (casi della lettura nello stesso
istante e 0,05 s prima dell'annotazione).
"""

from __future__ import annotations

from datetime import timedelta

from homeassistant.core import Event, HomeAssistant, callback
from homeassistant.util import dt as dt_util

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
    """B1-N3 come in ``test_v10313_allerte``: il ciclo ripete la Velocità 1 del riavvio 4 s dopo la scelta della
    Velocità 0, con la VMC ancora letta a 0, e la VMC è letta a 1 un secondo dopo: la ripetizione parte prima della
    lettura e resta una decisione nuova, la Velocità 0 non si manda."""
    chiamati = await _prepara_rimando(hass, None)
    scelta = _ora()
    hass.states.async_set(GREZZA, _ventola(0))
    hass.states.async_set(MEMORIZZATA, _ventola(0))
    hass.states.async_set(LETTA, NOMI[0])
    await hass.services.async_call("input_text", "set_value",
                                   {"entity_id": COMANDI, "value": _comandi(v1=round(scelta - 0.5, 1))}, blocking=True)
    await hass.services.async_call("input_text", "set_value",
                                   {"entity_id": SCELTA, "value": f"00000|{scelta}|lettura"}, blocking=True)
    await _avanza(hass, freezer, 4)
    await hass.services.async_call("input_text", "set_value",
                                   {"entity_id": COMANDI, "value": _comandi(v1=round(scelta + 4, 1))}, blocking=True)
    await _avanza(hass, freezer, 1)
    hass.states.async_set(GREZZA, _ventola(1))
    hass.states.async_set(MEMORIZZATA, _ventola(1))
    hass.states.async_set(LETTA, NOMI[1])
    await _avanza(hass, freezer, 40)
    assert "vmc_master_velocita_0" not in chiamati


async def test_lettura_e_comando_nello_stesso_decimo_contano_come_conferma(hass: HomeAssistant, freezer) -> None:
    """Velocità 1 in viaggio, Velocità 0 scelta; 4 s dopo la VMC è letta a 1 (il comando è arrivato e ha cancellato la
    scelta) e nello stesso istante l'automazione manda di nuovo la Velocità 1. Con le ore al decimo di secondo non si sa
    cosa è venuto prima: conta come conferma della velocità che la VMC ha già e la scelta si rimanda (Foglio A27 N.B.;
    con gli Inquinanti presenti la VMC riparte poi dopo 8 secondi, eccezione di A27)."""
    chiamati = await _scelta_e_conferma(hass, freezer, "00000|{}|lettura", 1, 4, 4)
    assert "vmc_master_velocita_0" in chiamati


async def test_conferma_subito_dopo_la_lettura_rimanda_la_scelta(hass: HomeAssistant, freezer) -> None:
    """B|CO2|i|0|L|B|4 in piccolo: Velocità 1 degli Inquinanti in viaggio (mandata 3 s prima), Velocità 4 scelta dal
    telecomando della VMC; 3 s dopo la VMC è letta a 1 (il comando è arrivato e ha cancellato la scelta), l'allerta
    conferma la Velocità 1 0,05 s dopo la lettura e di nuovo 8 s dopo. La scelta si rimanda (prima la VMC restava a 1
    e a fine allerta tornava a 0)."""
    chiamati = await _prepara_rimando(hass, None)
    scelta = _ora()
    hass.states.async_set(GREZZA, _ventola(4))
    hass.states.async_set(MEMORIZZATA, _ventola(4))
    hass.states.async_set(LETTA, NOMI[4])
    await hass.services.async_call("input_text", "set_value",
                                   {"entity_id": COMANDI, "value": _comandi(v1=round(scelta - 3, 1))}, blocking=True)
    await hass.services.async_call("input_text", "set_value",
                                   {"entity_id": SCELTA, "value": f"00004|{scelta}|lettura"}, blocking=True)
    await _avanza(hass, freezer, 3)
    hass.states.async_set(GREZZA, _ventola(1))
    hass.states.async_set(MEMORIZZATA, _ventola(1))
    hass.states.async_set(LETTA, NOMI[1])
    freezer.tick(timedelta(seconds=0.05))
    conferma = dt_util.utcnow().timestamp()
    await hass.services.async_call("input_text", "set_value",
                                   {"entity_id": COMANDI, "value": _comandi(v1=round(conferma, 1))}, blocking=True)
    await _avanza(hass, freezer, 8)
    await hass.services.async_call("input_text", "set_value",
                                   {"entity_id": COMANDI, "value": _comandi(v1=round(conferma + 8, 1))}, blocking=True)
    await _avanza(hass, freezer, 40)
    assert "vmc_master_velocita_4" in chiamati
    assert "vmc_master_velocita_1" not in chiamati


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
    dopo la scelta della Velocità 4 è nuova se la VMC non è letta a 3 o lo è solo dopo l'annotazione (ripetizione
    partita prima della lettura); non è nuova (conferma) se la VMC è letta a 3 già quando parte il comando, anche nello
    stesso decimo di secondo o 0,05 s prima; resta nuova se era nuova alla fine della prima attesa."""
    await _prepara_rimando(hass, None)
    testo = _modello_nuovi()
    for k in range(8):
        assert f"'{NOMI[k]}'" in testo
    adesso = _ora()
    variabili = {"indice": 4, "ts_scelta": adesso - 3, "in_viaggio": [3], "pari_alla_scelta": []}
    casi = [
        ("Velocità 0", 2.0, [], "[3]"),     # VMC non alla velocità del comando: decisione nuova
        ("Velocità 3", -0.5, [], "[3]"),    # annotato 0,5 s prima della lettura: ripetizione partita prima
        ("Velocità 3", -0.2, [], "[3]"),    # annotato 0,2 s prima della lettura: ripetizione partita prima
        ("Velocità 3", 0.0, [], "[]"),      # lettura e annotazione nello stesso istante: conferma
        ("Velocità 3", 0.05, [], "[]"),     # annotato 0,05 s dopo la lettura (l'allerta reagisce alla lettura): conferma
        ("Velocità 3", 0.5, [], "[]"),      # letta a 3 da 0,5 s: conferma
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
    (eseguita subito); 2,5 s dopo l'allerta manda la Velocità 1 con la VMC ancora a 3 (decisione nuova), la VMC è letta
    a 1 4 s dopo la scelta e il ciclo ripete la Velocità 1 ogni 4 s con la VMC già a 1. La scelta si segna per il Δ Temp.
    («|delta», la memorizza l'allerta) e non si manda alla VMC. Senza ``nuovi_in_viaggio`` le ripetizioni, conferme
    della velocità che la VMC ha già, facevano dimenticare la decisione nuova: niente segno, la scelta andava persa."""
    chiamati = await _prepara_rimando(hass, "delta")
    valori: list[str] = []

    @callback  # nel ciclo, non in un thread dell'esecutore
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
    freezer.tick(timedelta(seconds=0.5))
    await hass.services.async_call("input_text", "set_value",
                                   {"entity_id": COMANDI, "value": _comandi(v1=round(scelta + 2.5, 1))}, blocking=True)
    await _avanza(hass, freezer, 1)
    freezer.tick(timedelta(seconds=0.5))
    hass.states.async_set(GREZZA, _ventola(1))
    hass.states.async_set(MEMORIZZATA, _ventola(1))
    hass.states.async_set(LETTA, NOMI[1])
    await _avanza(hass, freezer, 2)
    for dopo in (6.5, 10.5):
        await hass.services.async_call("input_text", "set_value",
                                       {"entity_id": COMANDI, "value": _comandi(v1=round(scelta + dopo, 1))},
                                       blocking=True)
        await _avanza(hass, freezer, 4)
    await _avanza(hass, freezer, 40)
    assert f"00003|{scelta}|scheda{DELTA_SEGNATA}" in valori
    assert "vmc_master_velocita_3" not in chiamati
