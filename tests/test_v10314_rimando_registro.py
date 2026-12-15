"""10.3.14, audit 1:1 della 10.3.13 pubblicata: Registro Comandi e Scelte e Rimando della Scelta.

C2-N3 (basso): il Registro confrontava in virgola mobile il tempo passato dall'invio di una copia di un ciclo di conferma
con il tempo impiegato dalla VMC per l'ultimo comando eseguito (latenza) più 1 secondo: le ore sono di circa 1,8·10⁹
secondi arrotondate al decimo, e per esempio 1797000003.0 − 1797000001.2 dà 1,7999999 < 1,8. Così una copia mandata
ESATTAMENTE da latenza + 1 s non era tolta dal viaggio: restava «in dubbio» per altri latenza + 10 s e una scelta dall'App
Air Guard (o dal telecomando della VMC) di quella velocità fatta in quei secondi non era registrata. Lo stesso alla
scadenza delle copie in dubbio («fino a latenza + 10 s»): al bordo esatto la copia restava in viaggio. Dalla 10.3.14 tutti
i confronti di tempi del Registro e del Rimando della Scelta si fanno al decimo di secondo (le differenze sono arrotondate
al decimo prima del confronto); con le soglie intere (20 s, 8 s, 13 s, 1 s) il risultato non cambia.

C1-N5 (basso, resto di B1-N5): un comando dell'automazione eseguito dalla VMC ma non ancora letto (l'utente sceglie
un'altra velocità dall'App prima della lettura) restava in viaggio 20 s: se l'utente tornava a quella velocità dall'App
in quei 20 s la scelta non era registrata (Ultima Scelta = la scelta di prima). Dalla 10.3.14, a una velocità letta senza
un comando o un tasto in viaggio con quella velocità, dopo una lettura valida, tutti i comandi e i tasti in viaggio restano
in viaggio in dubbio, solo fino alla latenza più 10 secondi (come le copie dei cicli di conferma dalla 10.3.13); dopo
letture fallite restano 20 s come prima.

C1-N9 (medio): durante il Δ Temp. con la VMC già alla Velocità 1 il ciclo dell'allerta ripete il comando 1 ogni 4-8 s.
Una scelta dall'App (o dalla finestra Telecomando) fatta mentre una ripetizione è in viaggio veniva cancellata dalla
ripetizione; il Rimando della Scelta aspettava 8 s dall'ultimo invio del comando in viaggio, ma le conferme dell'allerta
mandate dopo (con la VMC già tornata a 1) allungavano l'attesa fino alla fine del Δ: la scelta non veniva segnata per
l'allerta in tempo e a fine Δ tornava la velocità di prima (con gli Inquinanti la scelta si perdeva). Dalla 10.3.14
l'attesa parte dall'ultimo invio dei comandi in viaggio al momento della scelta e le conferme mandate con la VMC già
alla loro velocità non la allungano: 8 s dopo il comando in viaggio la scelta si segna per il Δ, che la memorizza e la
imposta a fine allerta (Foglio D6, A27 N.B.).

C1-N6 (basso): Inquinanti partiti da Velocità 0; nell'attesa della ripresa (8 s dopo la fine) l'utente sceglie una
velocità dall'App mentre è in viaggio il comando della Velocità 1 della memoria Inquinanti, che arriva dopo e riporta la
VMC a 1: alla fine dell'attesa la velocità letta è la Velocità 1 «data dagli Inquinanti», la ripresa portava la VMC a 0 e
fermava il Rimando della Scelta. Dalla 10.3.14 una velocità (non 0 o 1) registrata come scelta nell'attesa vale come
velocità cambiata dall'utente anche con la VMC tornata a 1: niente ripresa, la scelta resta e il Rimando la rimanda
(Foglio A27 N.B., A28 N.B.).

C1-N2 (basso): Inquinanti presenti e VMC fermata a Velocità 0: il riavvio a Velocità 1 parte dopo 8 s (A27; l'Umidità
partita da 0 riporta la VMC alla velocità di avvio dopo 4 s, A21). Se l'utente sceglie di nuovo la Velocità 0 mentre il
comando di riavvio è in viaggio, la VMC esegue il riavvio e poi lo 0; il ciclo di conferma ripeteva il riavvio alla fine
del giro e la VMC restava a 0 solo 1-5 s. Dalla 10.3.14 il ciclo ripete il comando solo quando dalla seconda Velocità 0
sono passati 8 s (4 s con l'Umidità): un passo d'attesa alla fine del giro, 0 s senza una Velocità 0 scelta dopo l'invio.

C1-N7 (basso): tasto della finestra Telecomando premuto nello stesso istante della fine del Congelamento: il ripristino
di fine allerta parte nello stesso decimo di secondo ma è annotato dopo che il Rimando della Scelta è partito; il Rimando
non vedeva comandi in viaggio e la VMC restava alla velocità di prima. Dalla 10.3.14, se all'avvio non ci sono comandi in
viaggio, il Rimando guarda di nuovo dopo 1 s (i comandi mandati nello stesso decimo della scelta sono in viaggio, Foglio
C6, A27 N.B.).

Le prove del Registro fanno girare il Registro del package passo per passo nei due modi, Home Assistant e nativo (stessi aiutanti dopo
ogni evento: ``tests/test_v10313_registro.py``). Sulla 10.3.13 (1db8d7d, con questo file copiato nella sua cartella
tests) falliscono le prove con «rilievo» nel nome (e quelle con «regola», che leggono la variabile nuova della fine degli
Inquinanti) e passano quelle con «controllo».
"""

from __future__ import annotations

import pytest
from homeassistant.core import HomeAssistant

from .test_v10312_rimando import (
    COMANDI,
    _automazione,
    _imposta,
    _rendi,
    GREZZA,
    LETTA,
    MEMORIE,
    MEMORIZZATA,
    _avanza,
    _comandi,
    _ora,
    _prepara_rimando,
    _ventola,
)
from .test_v10313_registro import IN_VIAGGIO, INIZIO, SCELTA, _scelta, _scelte_lette, _sequenza

# ------------------------------------------------------------------------------------------------ C2-N3
# VMC a 3; comando 1 dell'automazione eseguito in 0,8 s (latenza 0,8); la copia del ciclo di conferma a 1,2 s, eseguita
# senza cambiare la velocità; Velocità 2 dall'App letta ESATTAMENTE 1,8 s dopo la copia (la copia è eseguita e tolta),
# poi di nuovo Velocità 1 dall'App: è una scelta dell'utente
C2_N3_A = [("lettura", 0.0, 3), ("comando", 0.2, 1), ("lettura", 1.0, 1), ("comando", 1.2, 1), ("lettura", 3.0, 2),
           ("lettura", 5.0, 1)]
# altri valori: latenza 1,3 s, copia a 1,9 s, Velocità 4 dall'App 2,3 s dopo la copia, ritorno a 1 dall'App 11,1 s dopo
C2_N3_B = [("lettura", 0.0, 3), ("comando", 0.4, 1), ("lettura", 1.7, 1), ("comando", 1.9, 1), ("lettura", 4.2, 4),
           ("lettura", 13.0, 1)]
# copia in dubbio (Velocità 2 dall'App 0,8 s dopo la copia), poi Velocità 1 dall'App ESATTAMENTE latenza + 10 s dopo la
# copia: la copia in dubbio è scaduta, la Velocità 1 è una scelta
C2_N3_SCADENZA = [("lettura", 0.0, 3), ("comando", 0.2, 1), ("lettura", 1.0, 1), ("comando", 1.2, 1),
                  ("lettura", 2.0, 2), ("lettura", 12.0, 1)]


@pytest.mark.parametrize(("nome", "eventi", "in_viaggio"), [
    ("latenza 0,8", C2_N3_A, "0.8"),
    ("latenza 1,3", C2_N3_B, "1.3"),
])
async def test_rilievo_c2_n3_copia_al_bordo_eseguita(hass: HomeAssistant, freezer, nome: str, eventi: list[tuple],
                                                     in_viaggio: str) -> None:
    """C2-N3: la copia mandata da latenza + 1 s esatti è eseguita (tolta dal viaggio) alla scelta dall'App; il ritorno
    dall'App alla velocità della copia è una scelta dell'utente (sulla 10.3.13: copia «in dubbio», scelta persa)."""
    dopo = _sequenza(hass, freezer, eventi)
    assert dopo[-2][IN_VIAGGIO] == in_viaggio, nome
    assert _scelte_lette(dopo) == [f"0000{eventi[-2][2]}", "00001"], nome
    assert _scelta(dopo[-1][SCELTA]) == ("00001", "lettura"), nome


async def test_rilievo_c2_n3_copia_in_dubbio_scaduta_al_bordo(hass: HomeAssistant, freezer) -> None:
    """C2-N3, scadenza: la copia in dubbio resta in viaggio fino a latenza + 10 s (escluso); la lettura della sua
    velocità a latenza + 10 s esatti è una scelta (sulla 10.3.13: la copia la spiegava ancora)."""
    dopo = _sequenza(hass, freezer, C2_N3_SCADENZA)
    assert dopo[-2][IN_VIAGGIO] == f"0.8|1@{INIZIO + 1.2}@"
    assert _scelte_lette(dopo) == ["00002", "00001"]
    assert dopo[-1][IN_VIAGGIO] == "0.8"


@pytest.mark.parametrize(("nome", "eventi", "attesa", "lette"), [
    # 0,1 s prima del bordo: la copia resta in dubbio e spiega il ritorno a 1 (regola della 10.3.13, invariata)
    ("copia 1,7 s prima", [*C2_N3_A[:4], ("lettura", 2.9, 2), ("lettura", 5.0, 1)], ("00002", "lettura"), ["00002"]),
    # 0,1 s prima della scadenza: la copia in dubbio spiega ancora la lettura della sua velocità
    ("scadenza 10,7 s", [*C2_N3_SCADENZA[:5], ("lettura", 11.9, 1)], ("00002", "lettura"), ["00002"]),
    # 20 s esatti dopo un comando non eseguito: non è più in viaggio, la sua velocità letta è una scelta
    ("20 s esatti", [("lettura", 0.0, 2), ("comando", 1.3, 4), ("lettura", 21.3, 4)], ("00004", "lettura"), ["00004"]),
    ("19,9 s", [("lettura", 0.0, 2), ("comando", 1.3, 4), ("lettura", 21.2, 4)], None, []),
])
async def test_controllo_c2_n3_bordi(hass: HomeAssistant, freezer, nome: str, eventi: list[tuple],
                                     attesa: tuple[str, str] | None, lette: list[str]) -> None:
    """Controlli (anche sulla 10.3.13): un decimo prima dei bordi e le soglie intere restano come prima."""
    dopo = _sequenza(hass, freezer, eventi)
    assert _scelta(dopo[-1][SCELTA]) == attesa, nome
    assert _scelte_lette(dopo) == lette, nome


# ------------------------------------------------------------------------------------------------ C1-N5
# come QRG|1098 (fine del CO2 partito da 0, VMC lenta 3,6 s): comando 1 e copia, poi la Velocità 0 di fine allerta a 34,2 s,
# eseguita a 37,8 s ma prima della lettura l'utente sceglie 2 dall'App (letta a 38,2 s); a 48,2 s torna a 0 dall'App (letta
# a 49,0 s, 14,8 s dopo il comando): è una scelta
C1_N5_QRG_1098 = [("lettura", 0.0, 0), ("comando", 11.2, 1), ("lettura", 15.2, 1), ("comando", 23.2, 1),
                  ("comando", 34.2, 0), ("lettura", 38.2, 2), ("lettura", 49.0, 0)]
# altri valori: latenza 2,5 s; ripristino 4 a fine allerta eseguito, Velocità 2 dall'App letta 3 s dopo, ritorno a 4
# dall'App letto 12,6 s dopo l'invio del comando 4
C1_N5_NUOVA = [("lettura", 0.0, 3), ("comando", 2.0, 1), ("lettura", 4.5, 1), ("comando", 10.0, 4), ("lettura", 13.0, 2),
               ("lettura", 22.6, 4)]


@pytest.mark.parametrize(("nome", "eventi", "lette"), [
    ("QRG|1098", C1_N5_QRG_1098, ["00002", "00000"]),
    ("latenza 2,5", C1_N5_NUOVA, ["00002", "00004"]),
])
async def test_rilievo_c1_n5_comando_eseguito_non_letto(hass: HomeAssistant, freezer, nome: str, eventi: list[tuple],
                                                       lette: list[str]) -> None:
    """C1-N5: il comando eseguito ma non letto prima della scelta dall'App resta in viaggio in dubbio, fino alla latenza
    più 10 s: il ritorno dell'utente alla sua velocità dopo quel tempo è una scelta (sulla 10.3.13: in viaggio 20 s,
    scelta persa)."""
    dopo = _sequenza(hass, freezer, eventi)
    assert _scelte_lette(dopo) == lette, nome
    assert _scelta(dopo[-1][SCELTA]) == (lette[-1], "lettura"), nome


@pytest.mark.parametrize(("nome", "eventi", "attesa", "lette"), [
    # il comando 4 è ancora in viaggio alla scelta dall'App e arriva 2,6 s dopo l'invio: non è una scelta (Foglio A27 N.B.:
    # la scelta 2 resta e il Rimando della Scelta la rimanda)
    ("comando arrivato dopo la scelta", [*C1_N5_NUOVA[:5], ("lettura", 12.6, 4)], ("00002", "lettura"), ["00002"]),
    # ritorno dall'App prima della latenza più 10 s: il comando in dubbio lo spiega ancora (come le copie della 10.3.13)
    ("ritorno entro latenza + 10 s", [*C1_N5_NUOVA[:5], ("lettura", 22.4, 4)], ("00002", "lettura"), ["00002"]),
    # scelta letta dopo letture fallite: i comandi in viaggio restano 20 s (correzione 9d5bed7 della 10.3.13)
    ("dopo letture fallite", [*C1_N5_NUOVA[:4], ("lettura", 11.0, "unavailable"), ("lettura", 13.0, 2),
                              ("lettura", 25.0, 4)], ("00002", "lettura"), ["00002"]),
])
async def test_controllo_c1_n5(hass: HomeAssistant, freezer, nome: str, eventi: list[tuple],
                               attesa: tuple[str, str], lette: list[str]) -> None:
    """Controlli (anche sulla 10.3.13): il comando ancora in viaggio alla scelta la spiega quando arriva."""
    dopo = _sequenza(hass, freezer, eventi)
    assert _scelta(dopo[-1][SCELTA]) == attesa, nome
    assert _scelte_lette(dopo) == lette, nome


# ------------------------------------------------------------------------------------------------ C1-N9
async def _scelta_coperta_nel_delta(hass: HomeAssistant, freezer, conferme: list[int]) -> tuple[list[str], str]:
    """Δ Temp. in corso con la VMC a 1 (VMC lenta): ripetizione del comando 1 mandata 3 s prima della scelta della
    Velocità 3 dall'App; la ripetizione arriva 1 s dopo la scelta e riporta la VMC a 1; il ciclo del Δ conferma la
    Velocità 1 ai secondi ``conferme`` dopo la scelta (VMC già a 1)."""
    chiamati = await _prepara_rimando(hass, "delta")
    await hass.services.async_call("input_text", "set_value",
                                   {"entity_id": COMANDI, "value": _comandi(v1=_ora() - 3)}, blocking=True)
    for entita, stato in ((GREZZA, _ventola(3)), (MEMORIZZATA, _ventola(3)), (LETTA, "Velocità 3")):
        hass.states.async_set(entita, stato)
    scelta = f"00003|{_ora()}|lettura"
    await hass.services.async_call("input_text", "set_value", {"entity_id": SCELTA, "value": scelta}, blocking=True)
    await _avanza(hass, freezer, 1)
    for entita, stato in ((GREZZA, _ventola(1)), (MEMORIZZATA, _ventola(1)), (LETTA, "Velocità 1")):
        hass.states.async_set(entita, stato)
    for secondo in range(2, 7):
        await _avanza(hass, freezer, 1)
        if secondo in conferme:
            await hass.services.async_call("input_text", "set_value",
                                           {"entity_id": COMANDI, "value": _comandi(v1=_ora())}, blocking=True)
    return chiamati, scelta


@pytest.mark.parametrize("conferme", [[4], [2, 6], [3]])
async def test_rilievo_c1_n9_scelta_segnata_per_il_delta(hass: HomeAssistant, freezer, conferme: list[int]) -> None:
    """C1-N9: 8 s dopo la ripetizione in viaggio la scelta cancellata si segna per il Δ Temp. anche se il ciclo del Δ
    ha confermato la Velocità 1 dopo (sulla 10.3.13 l'attesa ripartiva da ogni conferma); il Δ la memorizza e niente
    va alla VMC durante l'allerta (Foglio D6)."""
    chiamati, scelta = await _scelta_coperta_nel_delta(hass, freezer, conferme)
    assert hass.states.get(SCELTA).state == f"{scelta}|delta"
    assert chiamati == []
    hass.states.async_set(MEMORIE["delta"].format("3"), "on")       # il trigger di memoria del Δ l'ha memorizzata
    await _avanza(hass, freezer, 2)
    assert hass.states.get(SCELTA).state == f"{scelta}|memorizzata"
    await _avanza(hass, freezer, 30)
    assert chiamati == []


async def test_controllo_c1_n9_senza_conferme(hass: HomeAssistant, freezer) -> None:
    """Controllo (anche sulla 10.3.13): senza conferme dopo la scelta la scelta si segna per il Δ 8 s dopo il comando in
    viaggio."""
    chiamati, scelta = await _scelta_coperta_nel_delta(hass, freezer, [])
    assert hass.states.get(SCELTA).state == f"{scelta}|delta"
    assert chiamati == []


# ------------------------------------------------------------------------------------------------ C1-N6
def _cerca(nodo, prova):
    """Il primo dizionario dell'automazione per cui ``prova`` è vera (visita in profondità)."""
    if isinstance(nodo, dict):
        if prova(nodo):
            return nodo
        nodi = list(nodo.values())
    elif isinstance(nodo, list):
        nodi = nodo
    else:
        return None
    for figlio in nodi:
        trovato = _cerca(figlio, prova)
        if trovato is not None:
            return trovato
    return None


def _fine_inquinanti() -> tuple[str, str]:
    """Il testo della variabile ``scelta_nell_attesa`` e la condizione «velocità cambiata dall'utente durante l'attesa
    della fine dell'allerta Inquinanti» del ramo ``inquinanti_co2_voc_off``."""
    automazione = _automazione()
    variabili = _cerca(automazione, lambda d: isinstance(d.get("variables"), dict)
                       and "vel_fine_inquinanti" in d["variables"])
    assert variabili is not None
    assert "scelta_nell_attesa" in variabili["variables"], "manca la scelta fatta nell'attesa della fine (C1-N6)"
    condizione = _cerca(automazione, lambda d: "vel_fine_inquinanti != vel_ripristino_inquinanti"
                        in str(d.get("value_template", "")))
    return str(variabili["variables"]["scelta_nell_attesa"]), str(condizione["value_template"])


async def _scelta_nell_attesa(hass: HomeAssistant, scelta: str, fine: str) -> tuple[str, bool]:
    variabile, condizione = _fine_inquinanti()
    for entita in ("input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia",
                   "input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia",
                   "input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr"):
        _imposta(hass, entita, "off")
    hass.states.async_set("input_number.vmc_master_attesa_inquinanti_fine", "8")
    hass.states.async_set(SCELTA, scelta)
    valore = _rendi(hass, variabile, {}).strip()
    variabili = {"vel_fine_inquinanti": fine, "vel_ripristino_inquinanti": "Velocità 0", "scelta_nell_attesa": valore}
    return valore, _rendi(hass, condizione, variabili).strip().lower() == "true"


@pytest.mark.parametrize(("codice", "secondi"), [("00004", 3), ("00002", 7.9), ("00007", 0)])
async def test_rilievo_c1_n6_scelta_nell_attesa_coperta_dal_comando_1(hass: HomeAssistant, codice: str,
                                                                      secondi: float) -> None:
    """C1-N6: scelta dall'App registrata nell'attesa della ripresa, VMC tornata a 1 per il comando della memoria
    Inquinanti in viaggio: la scelta resta, niente ripresa (sulla 10.3.13 la ripresa portava la VMC a 0)."""
    valore, resta = await _scelta_nell_attesa(hass, f"{codice}|{round(_ora() - secondi, 1)}|lettura", "Velocità 1")
    assert valore == codice
    assert resta


@pytest.mark.parametrize(("scelta", "fine", "resta"), [
    # nessuna scelta nell'attesa (scelta di 20 s prima): la Velocità 1 data dagli Inquinanti lascia la ripresa a 0
    ("00004|{ora20}|lettura", "Velocità 1", False),
    # la Velocità 1 scelta nell'attesa non cambia (C1-N4, regola della 10.3.13 invariata)
    ("00001|{ora2}|lettura", "Velocità 1", False),
    # la scelta letta alla fine dell'attesa vale come prima
    ("00004|{ora2}|lettura", "Velocità 4", True),
    ("", "Velocità 1", False),
])
async def test_regola_c1_n6_senza_scelta_nell_attesa(hass: HomeAssistant, scelta: str, fine: str, resta: bool) -> None:
    """Senza una scelta (non 0 o 1) nell'attesa la ripresa resta quella di prima (usa la variabile nuova: sulla 10.3.13
    non c'è)."""
    testo = scelta.format(ora20=round(_ora() - 20, 1), ora2=round(_ora() - 2, 1))
    assert (await _scelta_nell_attesa(hass, testo, fine))[1] is resta


# ------------------------------------------------------------------------------------------------ C1-N2
def _attese_seconda_zero() -> list[tuple[str, str]]:
    """(nome, modello dei secondi) dei passi d'attesa dopo una seconda Velocità 0 nei cicli del riavvio degli Inquinanti
    e del ritorno dell'Umidità alla velocità di avvio."""
    trovati: list[tuple[str, str]] = []

    def visita(nodo) -> None:
        if isinstance(nodo, dict):
            if isinstance(nodo.get("delay"), dict) and "Velocità 0 scelta di nuovo" in str(nodo.get("alias", "")):
                trovati.append((str(nodo["alias"]), str(nodo["delay"]["seconds"])))
            nodi = list(nodo.values())
        elif isinstance(nodo, list):
            nodi = nodo
        else:
            return
        for figlio in nodi:
            visita(figlio)

    visita(_automazione())
    return trovati


def _attesa(hass: HomeAssistant, modello: str, scelta: str, ora_prima: float) -> float:
    hass.states.async_set(SCELTA, scelta)
    return float(_rendi(hass, modello, {"ora_prima_del_comando": ora_prima}).strip())


@pytest.mark.parametrize(("dopo_il_comando", "adesso"), [(3.9, 4.0), (0.3, 4.05), (2.0, 5.05)])
async def test_rilievo_c1_n2_seconda_zero_attende_il_timing(hass: HomeAssistant, dopo_il_comando: float,
                                                           adesso: float) -> None:
    """C1-N2: Velocità 0 scelta di nuovo ``dopo_il_comando`` secondi dopo l'invio del riavvio degli Inquinanti (o del
    ritorno dell'Umidità alla velocità di avvio), fine del giro ``adesso`` secondi dopo l'invio: il comando si ripete solo
    8 s (Inquinanti, A27) o 4 s (Umidità, A21) dopo la scelta (ora della scelta al decimo + 0,05 s: almeno il TIMING
    anche con l'arrotondamento). Sulla 10.3.13 il comando si ripeteva alla fine del giro
    (la VMC restava a 0 solo 1-5 s)."""
    attese = _attese_seconda_zero()
    assert len(attese) == 21, "attesa del TIMING del riavvio dopo una seconda Velocità 0 (C1-N2)"
    assert sum("Umidità" in nome for nome, _ in attese) == 1
    ora_prima = round(_ora() - adesso, 1)
    scelta = f"00000|{round(ora_prima + dopo_il_comando, 1)}|scheda"
    for nome, modello in {m: (n, m) for n, m in attese}.values():
        timing = 4 if "Umidità" in nome else 8
        atteso = max(0.0, round(ora_prima + dopo_il_comando + 0.05 + timing - _ora(), 2))
        assert _attesa(hass, modello, scelta, ora_prima) == pytest.approx(atteso, abs=0.15), nome


@pytest.mark.parametrize("scelta", [
    "00000|{prima}|scheda",          # Velocità 0 scelta prima dell'invio (la prima Velocità 0): nessuna attesa in più
    "00000|{vecchia}|lettura",       # seconda Velocità 0 di più di 8 s fa: il TIMING è già passato
    "00003|{dopo}|scheda",           # un'altra velocità scelta dopo l'invio: il ciclo si ferma (nessuna attesa)
    "",
])
async def test_regola_c1_n2_nessuna_attesa_senza_seconda_zero(hass: HomeAssistant, scelta: str) -> None:
    """Senza una Velocità 0 scelta dopo l'invio (e da meno del TIMING) l'attesa è 0: il ciclo resta com'era."""
    ora_prima = round(_ora() - 9.5, 1)
    testo = scelta.format(prima=round(ora_prima - 8, 1), vecchia=round(ora_prima + 0.5, 1), dopo=round(ora_prima + 1, 1))
    attese = _attese_seconda_zero()
    assert len(attese) == 21
    for _, modello in {m: (n, m) for n, m in attese}.values():
        assert _attesa(hass, modello, testo, ora_prima) == 0


# ------------------------------------------------------------------------------------------------ C1-N7
async def _tasto_alla_fine_del_congelamento(hass: HomeAssistant, freezer, ripristino_dopo: float) -> list[str]:
    """Fine del Congelamento (VMC a 0): tasto 3 della finestra Telecomando e, ``ripristino_dopo`` secondi dopo, il
    ripristino 5 (Iperventilazione) dell'automazione, annotato dopo che il Rimando è partito; la VMC esegue il tasto e
    poi il ripristino."""
    chiamati = await _prepara_rimando(hass, None)
    for entita, stato in ((GREZZA, _ventola(0)), (MEMORIZZATA, _ventola(0)), (LETTA, "Velocità 0")):
        hass.states.async_set(entita, stato)
    scelta = f"00003|{_ora()}|scheda"
    await hass.services.async_call("input_text", "set_value", {"entity_id": SCELTA, "value": scelta}, blocking=True)
    await hass.services.async_call("input_text", "set_value",
                                   {"entity_id": COMANDI, "value": _comandi(v5=round(_ora() + ripristino_dopo, 1))},
                                   blocking=True)
    await _avanza(hass, freezer, 2)
    for entita, stato in ((GREZZA, _ventola(5)), (MEMORIZZATA, _ventola(5)), (LETTA, "Iperventilazione")):
        hass.states.async_set(entita, stato)
    await _avanza(hass, freezer, 12)
    return chiamati


async def test_rilievo_c1_n7_ripristino_nello_stesso_istante_del_tasto(hass: HomeAssistant, freezer) -> None:
    """C1-N7: il ripristino mandato nello stesso decimo di secondo del tasto è in viaggio: arrivato, la scelta si rimanda
    (Foglio C6, A27 N.B.). Sulla 10.3.13 il Rimando, partito prima dell'annotazione, non vedeva comandi in viaggio e la
    VMC restava alla velocità di prima."""
    chiamati = await _tasto_alla_fine_del_congelamento(hass, freezer, 0)
    assert chiamati and chiamati[0] == "vmc_master_velocita_3"


async def test_controllo_c1_n7_comando_dopo_il_tasto(hass: HomeAssistant, freezer) -> None:
    """Controllo (anche sulla 10.3.13): un comando mandato 0,1 s o più dopo il tasto è una decisione nuova
    dell'automazione: niente rimando."""
    assert await _tasto_alla_fine_del_congelamento(hass, freezer, 0.1) == []
