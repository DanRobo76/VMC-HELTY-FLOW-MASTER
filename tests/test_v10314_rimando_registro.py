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
sono passati 8 s (4 s con l'Umidità): un passo d'attesa alla fine del giro, 0 s senza una Velocità 0 scelta dopo l'invio
e 0 s con la VMC già letta alla velocità del comando alla fine del giro (il ciclo finisce come prima, GRN|2155) o, nel
ritorno dell'Umidità alla velocità di avvio, con la Velocità 0 dall'App o dal telecomando della VMC e un comando del ciclo
ancora in viaggio (GRN|526).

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

import re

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
    _rimando,
    _ventola,
)
from .test_v10313_registro import IN_VIAGGIO, INIZIO, SCELTA, _scelta, _scelte_lette, _sequenza

# Unione Q9U: il tempo fermo (tests/conftest.py, ora_ferma): gli stati con l'ora di adesso e le condizioni con
# now() resi subito dopo si guardano nello stesso istante, su ogni macchina (con now() 0,5 s avanti, come su una
# macchina lenta, fallivano 5 prove a ora vera, C1-N2 e C1-N6, a 0,1 s dal TIMING; le prove con freezer restano
# come erano)
pytestmark = pytest.mark.usefixtures("ora_ferma")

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


# Quattro scelte Q4 (C1): la copia è l'ultimo comando dell'automazione della Velocità 1 ed è eseguita senza cambiare la
# velocità solo da 8 secondi (il tempo misurato può essere troppo corto, misurato su una scelta dall'App uguale al
# comando, QC8 A): alla scelta dall'App resta in viaggio in dubbio; il ritorno dall'App alla Velocità 1 letto 3,8 s dopo
# la copia è il suo arrivo e la scelta 2 resta (A27 N.B. «... PUO' RESTARE LA SCELTA O ESSERE RIMANDATA LA SCELTA DI
# PRIMA», QC11 C); letto 11,1 s dopo (da 8 secondi) è una scelta. Prima la copia era tolta («0.8», «1.3») e il ritorno era
# sempre una scelta.
@pytest.mark.parametrize(("nome", "eventi", "in_viaggio", "lette"), [
    ("latenza 0,8", C2_N3_A, f"0.8|1@{INIZIO + 1.2}@", ["00002"]),
    ("latenza 1,3", C2_N3_B, f"1.3|1@{INIZIO + 1.9}@", ["00004", "00001"]),
])
async def test_rilievo_c2_n3_copia_al_bordo_eseguita(hass: HomeAssistant, freezer, nome: str, eventi: list[tuple],
                                                     in_viaggio: str, lette: list[str]) -> None:
    """C2-N3: la copia mandata da latenza + 1 s esatti è eseguita (tolta dal viaggio) alla scelta dall'App; il ritorno
    dall'App alla velocità della copia è una scelta dell'utente (sulla 10.3.13: copia «in dubbio», scelta persa).
    Quattro scelte Q4 (C1): la copia resta in dubbio fino a 8 secondi (vedi sopra)."""
    dopo = _sequenza(hass, freezer, eventi)
    assert dopo[-2][IN_VIAGGIO] == in_viaggio, nome
    assert _scelte_lette(dopo) == lette, nome
    assert _scelta(dopo[-1][SCELTA]) == (lette[-1], "lettura"), nome


async def test_rilievo_c2_n3_copia_in_dubbio_scaduta_al_bordo(hass: HomeAssistant, freezer) -> None:
    """C2-N3, scadenza: la copia in dubbio resta in viaggio fino a latenza + 10 s (escluso); la lettura della sua
    velocità a latenza + 10 s esatti è una scelta (sulla 10.3.13: la copia la spiegava ancora)."""
    dopo = _sequenza(hass, freezer, C2_N3_SCADENZA)
    assert dopo[-2][IN_VIAGGIO] == f"0.8|1@{INIZIO + 1.2}@"
    assert _scelte_lette(dopo) == ["00002", "00001"]
    assert dopo[-1][IN_VIAGGIO] == "0.8"


@pytest.mark.parametrize(("nome", "eventi", "attesa", "lette"), [
    # scelta letta 0,7 s dopo la copia (meno della latenza di 0,8 s: la copia può essere ancora in viaggio): la copia
    # resta in dubbio e spiega il ritorno a 1 (regola della 10.3.13, invariata). 10.3.14 (correzione R1, classe R3): con
    # la scelta letta almeno la latenza dopo la copia (per esempio 1,7 s, 0,1 s prima del bordo della latenza + 1 s) la
    # copia resta in viaggio in dubbio ma era già eseguita e non spiega più il ritorno (tests/test_v10314_registro_tasti.py)
    ("copia 0,7 s prima", [*C2_N3_A[:4], ("lettura", 1.9, 2), ("lettura", 5.0, 1)], ("00002", "lettura"), ["00002"]),
    # 0,1 s prima della scadenza: quattro scelte Q4 (C1): la copia, ultimo comando dell'automazione della Velocità 1,
    # spiega la lettura della sua velocità solo fino a 8 secondi dall'invio (regola degli 8 secondi, come con la latenza
    # non nota): letta 10,7 s dopo è una scelta (prima la copia in dubbio la spiegava ancora, «00002»)
    ("scadenza 10,7 s", [*C2_N3_SCADENZA[:4], ("lettura", 1.9, 2), ("lettura", 11.9, 1)], ("00001", "lettura"),
     ["00002", "00001"]),
    # 20 s esatti dopo un comando non eseguito: non è più in viaggio, la sua velocità letta è una scelta
    ("20 s esatti", [("lettura", 0.0, 2), ("comando", 1.3, 4), ("lettura", 21.3, 4)], ("00004", "lettura"), ["00004"]),
    ("19,9 s", [("lettura", 0.0, 2), ("comando", 1.3, 4), ("lettura", 21.2, 4)], None, []),
])
async def test_controllo_c2_n3_bordi(hass: HomeAssistant, freezer, nome: str, eventi: list[tuple],
                                     attesa: tuple[str, str] | None, lette: list[str]) -> None:
    """Controlli (anche sulla 10.3.13): un decimo prima dei bordi e le soglie intere restano come prima (quattro scelte
    Q4, C1: salvo la «scadenza 10,7 s», da 8 secondi una scelta)."""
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
    # il comando 4 è ancora in viaggio alla scelta dall'App (letta 2,0 s dopo l'invio, meno della latenza di 2,5 s) e
    # arriva 2,6 s dopo l'invio: non è una scelta (Foglio A27 N.B.: la scelta 2 resta e il Rimando della Scelta la
    # rimanda). 10.3.14 (correzione R1, classe R3): con la scelta letta almeno la latenza dopo l'invio il comando era già
    # eseguito (tests/test_v10314_registro_tasti.py)
    ("comando arrivato dopo la scelta", [*C1_N5_NUOVA[:4], ("lettura", 12.0, 2), ("lettura", 12.6, 4)],
     ("00002", "lettura"), ["00002"]),
    # ritorno dall'App prima della latenza più 10 s: quattro scelte Q4 (C1): il comando 4, ultimo comando
    # dell'automazione della Velocità 4, spiega la lettura della sua velocità solo fino a 8 secondi dall'invio (regola
    # degli 8 secondi): letta 12,4 s dopo è una scelta (prima il comando in dubbio la spiegava ancora, «00002»)
    ("ritorno entro latenza + 10 s", [*C1_N5_NUOVA[:4], ("lettura", 12.0, 2), ("lettura", 22.4, 4)],
     ("00004", "lettura"), ["00002", "00004"]),
    # scelta letta dopo letture fallite: i comandi in viaggio restano 20 s (correzione 9d5bed7 della 10.3.13)
    ("dopo letture fallite", [*C1_N5_NUOVA[:4], ("lettura", 11.0, "unavailable"), ("lettura", 13.0, 2),
                              ("lettura", 25.0, 4)], ("00002", "lettura"), ["00002"]),
])
async def test_controllo_c1_n5(hass: HomeAssistant, freezer, nome: str, eventi: list[tuple],
                               attesa: tuple[str, str], lette: list[str]) -> None:
    """Controlli (anche sulla 10.3.13): il comando ancora in viaggio alla scelta la spiega quando arriva (quattro scelte
    Q4, C1: il ritorno letto 12,4 s dopo l'invio, da 8 secondi, è una scelta)."""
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
    return (str(variabili["variables"]["scelta_nell_attesa"]), str(condizione["value_template"]),
            str(variabili["variables"]["velocita_1_scelta_nell_attesa"]))


async def _scelta_nell_attesa(hass: HomeAssistant, scelta: str, fine: str) -> tuple[str, bool]:
    variabile, condizione, velocita_1 = _fine_inquinanti()
    for entita in ("input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia",
                   "input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia",
                   "input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr"):
        _imposta(hass, entita, "off")
    hass.states.async_set("input_number.vmc_master_attesa_inquinanti_fine", "8")
    hass.states.async_set(SCELTA, scelta)
    valore = _rendi(hass, variabile, {}).strip()
    # unione con F1 (C1-N4): la Velocità 1 scelta nell'attesa della ripresa resta (A28 N.B.)
    velocita_1_scelta = _rendi(hass, velocita_1, {}).strip().lower() == "true"
    # 10.3.14 (correzione R1, Inquinanti): la condizione guarda anche ``tasto_mai_letto_inquinanti`` (vuota: nessun tasto
    # della finestra Telecomando mai letto diventato la memoria; qui le scelte sono letture)
    # tre scelte T1 (f1): la condizione guarda anche ``velocita_1_cambiata_non_memorizzata`` (falsa: qui nessuna Velocità
    # 1 cambiata scelta prima del rientro e letta tardi; la Velocità 1 scelta nell'attesa è la variabile qui sopra)
    variabili = {"vel_fine_inquinanti": fine, "vel_ripristino_inquinanti": "Velocità 0", "scelta_nell_attesa": valore,
                 "velocita_1_scelta_nell_attesa": velocita_1_scelta, "tasto_mai_letto_inquinanti": "",
                 "velocita_1_cambiata_non_memorizzata": False}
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
    # la Velocità 1 scelta nell'attesa resta e la ripresa non avviene (C1-N4 di F1, Foglio Logiche A28 N.B.)
    ("00001|{ora2}|lettura", "Velocità 1", True),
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


def _velocita_del_comando(modello: str) -> str:
    """La velocità del comando del ciclo (la condizione «comando confermato» nel modello dell'attesa); il ritorno
    dell'Umidità alla velocità di avvio è confermato da ogni velocità letta diversa da 0 (qui la Velocità 3)."""
    m = re.search(r"if not \(states\('sensor\.vmc_master_status_ventola_lettura_codice_interpretato'\) == '([^']+)'",
                  modello)
    return m.group(1) if m else "Velocità 3"


def _attesa(hass: HomeAssistant, modello: str, scelta: str, ora_prima: float, letta: str = "Velocità 0",
            in_viaggio: str = "") -> float:
    hass.states.async_set(SCELTA, scelta)
    hass.states.async_set(LETTA, letta)
    hass.states.async_set(IN_VIAGGIO, in_viaggio)
    return float(_rendi(hass, modello, {"ora_prima_del_comando": ora_prima,
                                        "vel_prima_del_comando": "Velocità 0"}).strip())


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


@pytest.mark.parametrize(("dopo_il_comando", "adesso"), [(1.0, 4.05), (2.5, 5.05)])
async def test_regola_c1_n2_nessuna_attesa_con_la_velocita_del_comando_gia_letta(hass: HomeAssistant,
                                                                                 dopo_il_comando: float,
                                                                                 adesso: float) -> None:
    """GRN|2155 (turno 4): seconda Velocità 0 scelta dopo l'invio, ma alla fine del giro la VMC è già letta alla
    velocità del comando (il riavvio è arrivato prima dello 0): nessuna attesa, il ciclo finisce come sulla 10.3.13 e
    la memoria riavvia la VMC dopo il TIMING dalla lettura dello 0. Con l'attesa (commit 8e65a23-6dd1559) il ciclo
    ripeteva il riavvio quando la lettura era già tornata a 0, sovrapposto al riavvio della memoria."""
    attese = _attese_seconda_zero()
    assert len(attese) == 21
    ora_prima = round(_ora() - adesso, 1)
    scelta = f"00000|{round(ora_prima + dopo_il_comando, 1)}|scheda"
    for nome, modello in {m: (n, m) for n, m in attese}.values():
        assert _attesa(hass, modello, scelta, ora_prima, _velocita_del_comando(modello)) == 0, nome
        assert _attesa(hass, modello, scelta, ora_prima, "Velocità 0") > 0, nome


@pytest.mark.parametrize(("fonte", "in_viaggio", "attende"), [
    ("lettura", "5.8|3@{invio}@", False),   # GRN|526: 0 dall'App, comando del ciclo in viaggio (in dubbio): nessuna attesa
    #                                         (solo nel ritorno dell'Umidità; negli Inquinanti l'attesa resta)
    ("lettura", "5.7|1@{invio}", False),    # comando del ciclo in viaggio (non in dubbio): nessuna attesa
    ("scheda", "5.8|3@{invio}|0@{scelta}", True),  # tasto della finestra Telecomando, mandato dopo: attesa del TIMING
    ("lettura", "", True),                  # 0 dall'App senza comandi del ciclo in viaggio: attesa del TIMING
    ("lettura", "5.8|3@{prima}", True),     # comando in viaggio mandato prima del ciclo: non è del ciclo
])
async def test_regola_c1_n2_zero_dall_app_con_il_comando_del_ciclo_in_viaggio(hass: HomeAssistant, fonte: str,
                                                                            in_viaggio: str, attende: bool) -> None:
    """GRN|526, 913, 2994 (turno 4): Umidità partita da Velocità 0, seconda Velocità 0 dall'App o dal telecomando della
    VMC (eseguita subito) con un comando del ritorno alla velocità di avvio ancora in viaggio (Registro Comandi e
    Scelte): il comando arriva dopo lo 0 e riporta lui la VMC alla velocità di avvio; il ciclo non aspetta e ripete il
    comando alla fine del giro come sulla 10.3.13 (per il Rimando della Scelta è la decisione nuova che non fa rimandare
    lo 0). Con il tasto della finestra Telecomando o senza comandi del ciclo in viaggio l'attesa dei 4 s resta. Nei 20
    cicli del riavvio degli Inquinanti l'attesa resta sempre (TIMING di 8 s: il rimando dello 0 dopo l'arrivo del
    comando e il riavvio 8 s dopo la lettura dello 0 danno il TIMING, GRN|53)."""
    attese = _attese_seconda_zero()
    assert len(attese) == 21
    ora_prima = round(_ora() - 4.05, 1)
    invio, scelta, prima = round(ora_prima + 0.1, 1), round(ora_prima + 2.0, 1), round(ora_prima - 3, 1)
    testo = in_viaggio.format(invio=invio, scelta=scelta, prima=prima)
    for nome, modello in {m: (n, m) for n, m in attese}.values():
        attesa = _attesa(hass, modello, f"00000|{scelta}|{fonte}", ora_prima, "Velocità 0", testo)
        assert (attesa > 0) is (attende or "Umidità" not in nome), nome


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


# ------------------------------------------------------------------------------------------------ C1-N7, resto (RZD|2108)
async def _tasto_con_un_altro_comando_in_viaggio(hass: HomeAssistant, freezer) -> tuple[list[str], list[str]]:
    """Fine del Congelamento con la VMC a 0 (il comando 0 del Congelamento è stato mandato 6,6 s prima e letto dopo: è
    in viaggio): tasto 5 della finestra Telecomando e, nello stesso decimo di secondo, il ripristino 2 di fine allerta,
    annotato dopo che il Rimando è partito; 4 s dopo il ciclo del ripristino, che non vede la scelta (stessa ora), ripete
    il 2, che la VMC esegue (letto 1 s dopo). Ritorna i comandi mandati dal Rimando a 6 s e a 20 s dalla scelta."""
    chiamati = await _prepara_rimando(hass, None)
    adesso = _ora()
    await hass.services.async_call("input_text", "set_value",
                                   {"entity_id": COMANDI, "value": _comandi(v0=round(adesso - 6.6, 1))}, blocking=True)
    for entita, stato in ((GREZZA, _ventola(0)), (MEMORIZZATA, _ventola(0)), (LETTA, "Velocità 0")):
        hass.states.async_set(entita, stato)
    scelta = f"00005|{adesso}|scheda"
    await hass.services.async_call("input_text", "set_value", {"entity_id": SCELTA, "value": scelta}, blocking=True)
    await hass.services.async_call("input_text", "set_value",
                                   {"entity_id": COMANDI, "value": _comandi(v0=round(adesso - 6.6, 1), v2=adesso)},
                                   blocking=True)
    await _avanza(hass, freezer, 4)
    await hass.services.async_call("input_text", "set_value",
                                   {"entity_id": COMANDI, "value": _comandi(v0=round(adesso - 6.6, 1), v2=_ora())},
                                   blocking=True)
    for entita, stato in ((GREZZA, _ventola(2)), (MEMORIZZATA, _ventola(2))):
        hass.states.async_set(entita, stato)
    await _avanza(hass, freezer, 1)
    hass.states.async_set(LETTA, "Velocità 2")
    await _avanza(hass, freezer, 1)
    a_6_secondi = list(chiamati)
    await _avanza(hass, freezer, 14)
    return a_6_secondi, chiamati


async def test_rilievo_c1_n7_ripristino_nello_stesso_istante_con_un_altro_comando_in_viaggio(
        hass: HomeAssistant, freezer) -> None:
    """C1-N7 (RZD|2108): il ripristino mandato nello stesso decimo del tasto è in viaggio anche se all'avvio del Rimando
    c'era già un altro comando in viaggio: il Rimando aspetta il suo arrivo (8 s dall'ultima ripetizione) e poi rimanda
    la scelta; la VMC finisce alla velocità del tasto (Foglio C6, A27 N.B.). Sulla 10.3.13 e sulla prima correzione di
    C1-N7 il Rimando rimandava la scelta 2 s dopo (8 s dal comando 0), la ripetizione del ripristino lo fermava come una
    decisione nuova e la VMC restava alla velocità del ripristino."""
    a_6_secondi, chiamati = await _tasto_con_un_altro_comando_in_viaggio(hass, freezer)
    assert a_6_secondi == []
    assert chiamati == ["vmc_master_iperventilazione"]
    assert hass.states.get(GREZZA).state == _ventola(5)


@pytest.mark.parametrize(("giro", "comandi", "atteso"), [
    (1, {"v0": -6.6, "v2": 0.0}, [2]),        # ripristino nello stesso decimo, annotato dopo l'avvio
    (1, {"v0": -6.6, "v2": 0.04}, [2]),       # stesso decimo arrotondato
    (1, {"v0": -6.6, "v2": 0.1}, []),         # 0,1 s dopo: decisione nuova, non in viaggio
    (1, {"v0": -6.6, "v2": -0.1}, []),        # già in viaggio all'avvio (qui escluso: è in in_viaggio) o prima
    (2, {"v0": -6.6, "v2": 0.0}, []),         # dal secondo giro non si aggiunge più niente
    (1, {"v0": -6.6, "v5": 0.0}, []),         # la velocità scelta non è un comando in viaggio
])
async def test_regola_c1_n7_nello_stesso_istante(hass: HomeAssistant, giro: int, comandi: dict, atteso: list) -> None:
    passo = _cerca(_rimando(), lambda d: isinstance(d.get("variables"), dict)
                   and "nello_stesso_istante" in d["variables"])
    assert passo is not None
    adesso = 1797000000.0
    ore = {k: round(adesso + v, 2) for k, v in comandi.items()}
    hass.states.async_set(COMANDI, _comandi(**ore))
    in_viaggio = [0] + ([2] if comandi.get("v2", 1) == -0.1 else [])
    variabili = {"indice": 5, "ts_scelta": adesso, "in_viaggio": in_viaggio, "repeat": {"index": giro}}
    reso = _rendi(hass, str(passo["variables"]["nello_stesso_istante"]), variabili)
    assert [int(x) for x in reso.strip(" []").split(",") if x.strip()] == atteso


# ------------------------------------------------------------------------------------------------ Rimando a 4,05 s
async def _giri_del_rimando(hass: HomeAssistant, freezer, durata_comando: float, arrivato: bool = True,
                            durata_lettura: float = 0.0) -> tuple[list[float], int]:
    """Rimando vero: comando 2 dell'automazione mandato 3 s prima del tasto 4 e arrivato (la VMC è a 2); dopo l'attesa
    il Rimando rimanda il 4 con il suo ciclo. Ogni comando di velocità dura ``durata_comando`` (3 s: la VMC non
    risponde e il comando aspetta la risposta; 0,05 s: la VMC risponde) e la VMC resta a 2. Unione 10.3.14 (giro del
    Rimando nella forma 2 di C2-N5): il comando risponde come lo shell_command (``returncode`` 0 se arrivato alla VMC,
    1 se no) e la rilettura dura ``durata_lettura`` (3 s: il sensore che aspetta la VMC che non risponde). Ritorna gli
    intervalli fra i rimandi e il numero di riletture dal primo rimando."""
    from homeassistant.core import ServiceCall, SupportsResponse, callback
    from homeassistant.helpers.event import async_call_later
    from homeassistant.util import dt as dt_util
    from pytest_homeassistant_custom_component.common import async_fire_time_changed_exact
    import asyncio
    from datetime import timedelta

    from .test_v10312_rimando import SERVIZI

    freezer.move_to("2026-12-15 10:00:00+00:00")
    await _prepara_rimando(hass, None)
    ore: list[float] = []
    riletture: list[float] = []

    async def aspetta(secondi: float) -> None:
        if not secondi:
            return
        fatto = hass.loop.create_future()

        @callback
        def _risposta(_ora) -> None:
            if not fatto.done():
                fatto.set_result(None)

        async_call_later(hass, secondi, _risposta)
        await fatto

    async def comando(chiamata: ServiceCall) -> dict:
        ore.append(dt_util.utcnow().timestamp())
        await aspetta(durata_comando)
        return {"stdout": "", "stderr": "", "returncode": 0 if arrivato else 1}

    async def lettura(chiamata: ServiceCall) -> None:
        if ore:
            riletture.append(dt_util.utcnow().timestamp())
        await aspetta(durata_lettura)

    for servizio in SERVIZI:
        hass.services.async_register("shell_command", servizio, comando, supports_response=SupportsResponse.OPTIONAL)
    hass.services.async_register("homeassistant", "update_entity", lettura)
    adesso = _ora()
    await hass.services.async_call("input_text", "set_value",
                                   {"entity_id": COMANDI, "value": _comandi(v2=round(adesso - 3, 1))}, blocking=True)
    for entita, stato in ((GREZZA, _ventola(2)), (MEMORIZZATA, _ventola(2)), (LETTA, "Velocità 2")):
        hass.states.async_set(entita, stato)
    await hass.services.async_call("input_text", "set_value",
                                   {"entity_id": SCELTA, "value": f"00004|{adesso}|scheda"}, blocking=True)
    for _ in range(800):
        freezer.tick(timedelta(seconds=0.05))
        async_fire_time_changed_exact(hass)
        for _ in range(20):
            await asyncio.sleep(0)
    return [round(b - a, 2) for a, b in zip(ore, ore[1:])], len(riletture)


async def test_rilievo_rimando_ogni_4_secondi_con_la_vmc_che_non_risponde(hass: HomeAssistant, freezer) -> None:
    """Foglio A27 («ogni comando dell'automazione viene ripetuto ogni 4-5 secondi finché la VMC non lo esegue»): con la
    VMC che non risponde (comando 3 s) il Rimando rimanda la scelta ogni 4,05 s, non ogni 7 s (10.3.13)."""
    intervalli, _ = await _giri_del_rimando(hass, freezer, 3.0)
    assert len(intervalli) == 4 and set(intervalli) == {4.05}, intervalli


async def test_controllo_rimando_ogni_4_secondi_con_la_vmc_che_risponde(hass: HomeAssistant, freezer) -> None:
    """Controllo (anche sulla 10.3.13): con la VMC che risponde (comando 0,05 s) il giro resta 0,05 + 1 + 3 s, con una
    rilettura per ogni rimando."""
    intervalli, riletture = await _giri_del_rimando(hass, freezer, 0.05)
    assert len(intervalli) == 4 and set(intervalli) == {4.05}, intervalli
    assert riletture == 5


@pytest.mark.parametrize("durata", [3.0, 0.01])
async def test_rilievo_rimando_comando_non_arrivato_senza_rilettura(hass: HomeAssistant, freezer,
                                                                     durata: float) -> None:
    """Unione 10.3.14 (giro del Rimando nella forma 2 di C2-N5, Foglio A27): VMC irraggiungibile, il comando non arriva
    (``returncode`` 1, dopo 3 s o subito) e la rilettura, che aspetterebbe 3 s, si salta: il Rimando rimanda la scelta
    ogni 4,05 s, non ogni 7 s (forma 1: comando 3 s + 1 s + rilettura 3 s) e senza riletture inutili."""
    intervalli, riletture = await _giri_del_rimando(hass, freezer, durata, arrivato=False, durata_lettura=3.0)
    assert len(intervalli) == 4 and set(intervalli) == {4.05}, intervalli
    assert riletture == 0


# ------------------------------------------------------------------------------------------------ C1-N6, gemella Umidità
def _fine_umidita_da_zero() -> tuple[str, str]:
    """Il testo della variabile ``scelta_negli_ultimi_secondi`` e la condizione «velocità cambiata dall'utente negli
    ultimi Secondi dell'allerta Umidità» del ramo con la memoria Velocità 0 (fine Umidità partita da Velocità 0)."""
    automazione = _automazione()
    variabili = _cerca(automazione, lambda d: isinstance(d.get("variables"), dict)
                       and "vel_prima_del_comando" in d["variables"]
                       and "scelta_negli_ultimi_secondi" in d["variables"])
    assert variabili is not None, "manca la scelta fatta negli ultimi secondi dell'Umidità (C1-N6, gemella)"
    condizione = _cerca(automazione, lambda d: "vel_prima_del_comando not in (['Free Cooling', 'Velocità 1']"
                        in str(d.get("value_template", "")))
    return str(variabili["variables"]["scelta_negli_ultimi_secondi"]), str(condizione["value_template"])


async def _scelta_negli_ultimi_secondi(hass: HomeAssistant, avvio: str, scelta: str, letta: str,
                                      velocita_di_avvio: str = "avvio_da_0") -> tuple[str, bool]:
    """Quattro scelte Q7 (Q7B-4): ``velocita_di_avvio`` = la variabile «umidita_velocita_di_avvio» dell'automazione
    (resa prima, all'evento «Spia Umidità OFF»: «avvio_da_0» con l'Umidità partita da Velocità 0, «cambiata» partita in
    moto); prima non passata (la condizione non la leggeva)."""
    variabile, condizione = _fine_umidita_da_zero()
    hass.states.async_set("input_select.vmc_master_speed_umidita", avvio)
    hass.states.async_set("select.vmc_master_speed_umidita", avvio)          # lo stesso aiutante nel motore nativo
    hass.states.async_set("input_number.vmc_master_attesa_umidita_memoria", "4")
    hass.states.async_set(SCELTA, scelta)
    valore = _rendi(hass, variabile, {}).strip()
    variabili = {"vel_prima_del_comando": letta, "scelta_negli_ultimi_secondi": valore,
                 "umidita_velocita_di_avvio": velocita_di_avvio, "ora_prima_del_comando": round(_ora(), 1)}
    return valore, _rendi(hass, condizione, variabili).strip().lower() == "true"


@pytest.mark.parametrize(("avvio", "codice", "secondi", "letta"), [
    ("Velocità 3", "00004", 2, "Velocità 3"),
    ("Free Cool./Heat.", "00003", 1, "Free Cooling"),
    ("Free Cool./Heat.", "00006", 0, "Velocità 1"),
    ("Velocità 2", "00005", 3.9, "Velocità 2"),
])
async def test_rilievo_c1_n6_umidita_scelta_coperta_dal_comando_di_avvio(hass: HomeAssistant, avvio: str, codice: str,
                                                                        secondi: float, letta: str) -> None:
    """C1-N6, gemella nell'Umidità partita da Velocità 0: la velocità scelta negli ultimi secondi e cancellata dal
    comando della velocità di avvio in viaggio (letta = velocità di avvio) resta: niente ritorno a Velocità 0."""
    scelta = f"{codice}|{round(_ora() - secondi, 1)}|scheda"
    valore, resta = await _scelta_negli_ultimi_secondi(hass, avvio, scelta, letta)
    assert valore == codice and resta


@pytest.mark.parametrize(("avvio", "scelta", "letta", "resta"), [
    ("Velocità 3", ("00004", 4.1), "Velocità 3", False),       # scelta di più di 4 s fa (già memorizzata o vecchia)
    ("Velocità 3", ("00000", 1), "Velocità 3", False),         # la Velocità 0: a fine Umidità torna a 0
    ("Velocità 3", ("00003", 1), "Velocità 3", False),         # la velocità di avvio non è una scelta
    ("Free Cool./Heat.", ("00001", 1), "Velocità 1", False),   # Velocità 1 delle allerte Free [Nota 3]
    ("Free Cool./Heat.", ("00007", 1), "Free Cooling", False),
    ("Velocità 3", None, "Velocità 3", False),                 # nessuna scelta
    ("Velocità 3", ("00004", 1), "Velocità 4", True),          # scelta letta: regola di prima
    ("Velocità 3", ("00004", 1), "Velocità 0", False),         # VMC letta a 0: torna a 0 (regola di prima)
])
async def test_regola_c1_n6_umidita(hass: HomeAssistant, avvio: str, scelta: tuple | None, letta: str,
                                    resta: bool) -> None:
    testo = "" if scelta is None else f"{scelta[0]}|{round(_ora() - scelta[1], 1)}|lettura"
    _valore, risultato = await _scelta_negli_ultimi_secondi(hass, avvio, testo, letta)
    assert risultato is resta
