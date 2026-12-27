"""10.3.14, correzione R1 dei casi XAT rimasti dell'audit 1:1 della 10.3.13 pubblicata: Registro Comandi e Scelte.

Classe R2 («lettura arrivata dopo l'invio del tasto», 17 casi XAT, es. XAT|300): l'utente sceglie Y dall'App Air Guard o
dal telecomando della VMC e subito dopo preme Z nella finestra Telecomando; la lettura di Y arriva DOPO l'invio del tasto Z,
quando la VMC non ha ancora eseguito Z (lo esegue dopo, nell'ordine di arrivo). Il Registro scriveva Y come Ultima Scelta
SOPRA il tasto Z ancora in viaggio; poi la lettura di Z era spiegata dal tasto: l'Ultima Scelta restava Y, ma l'ultima
velocità scelta (e quella che la VMC ha alla fine) è Z. Così a fine allerta, con Z = velocità dell'allerta («non cambia
nulla», Foglio F6, D6, A21; A28 N.B. per la Velocità 1 nell'attesa della ripresa degli Inquinanti), il ramo della
velocità dell'allerta scelta nell'attesa non partiva e la scelta Y si perdeva. Dalla 10.3.14 una velocità letta mentre
l'Ultima Scelta è un tasto della finestra Telecomando ancora in viaggio e mandato da meno della latenza (il tempo
impiegato dalla VMC per l'ultimo comando eseguito: la VMC non può ancora averlo eseguito) è stata scelta prima del tasto e
non lo sostituisce come Ultima Scelta.

Classe R3 forma b (A28, «Velocità 1 letta presa per una copia del comando 1», es. XAT|1174): nell'attesa della ripresa
degli Inquinanti l'utente sceglie Y dal telecomando della VMC e poi la Velocità 1. La lettura di Y arriva almeno la latenza
dopo la copia del comando 1 (la VMC l'aveva già eseguita, senza cambiare velocità) ma prima della latenza più 1 s: la
copia restava in viaggio «in dubbio» per la latenza più 10 s e spiegava la lettura della Velocità 1 scelta dall'utente
(Ultima Scelta = Y: la ripresa portava a 0 o il Rimando della Scelta rimandava Y). Dalla 10.3.14 un comando o un tasto in
dubbio non spiega più la lettura della sua velocità se dopo il suo invio è arrivata, almeno la latenza dopo l'invio, la
lettura di un'altra velocità (Foglio A27 N.B.: una velocità scelta dall'App o dal telecomando della VMC «viene letta e
rimandata; va persa solo se dura meno di un secondo o se si sceglie la velocità che la VMC ha ancora»; A28 N.B.).

Classe R1 sottoclasse «attesa della fine» («tasto della finestra Telecomando mai letto», 23 casi XAT, es. XAT|1136,
XAT|1315): nell'attesa della fine di un'allerta Δ Temp., Lim. Δ PdR o Umidità partita da Velocità 0 l'utente preme il tasto
Y della finestra Telecomando; la VMC lo esegue e il telecomando della VMC la riporta alla velocità dell'allerta prima della
lettura (o la VMC non l'ha ancora eseguito alla fine): nessuna lettura mostra mai Y. A fine allerta i rami di fine
guardavano solo la velocità letta e le memorie dell'allerta (accese solo da letture): tornava la memoria dell'allerta o
la Velocità 0. Il tasto è un comando mandato da Home Assistant, che lo conosce anche se non l'ha mai letto (Foglio F6,
D6, A21, A27 N.B. «una velocità scelta negli ultimi secondi di un'attesa vale anche se non è ancora stata letta»; la
velocità dell'allerta data dal telecomando della VMC «non cambia nulla»): dalla 10.3.14 i rami della velocità
dell'allerta scelta nell'attesa (B1-X4) tengono anche il tasto premuto nell'attesa della fine e mai letto, con la VMC
letta alla velocità dell'allerta (prove sui rami di fine veri: ``tests/test_v10313_osservazioni.py``).

Classe R1 sottoclasse «durante l'allerta» (es. XAT|113, 514: Umidità partita da Velocità 0): lo stesso tasto premuto
durante l'allerta, dopo l'ultima memoria dell'allerta e mai letto (la memoria si accende solo da una lettura che dura i
Secondi della memoria): vale come velocità scelta e non ancora memorizzata («se l'allerta finisce prima che sia
memorizzata, resta la velocità scelta», Foglio F6, D6, A21): a fine allerta la VMC va alla velocità del tasto. Per gli
Inquinanti partiti da Velocità 0 (XAT|252, 4783, 5720: velocità dell'allerta = Velocità 1), decisione del proprietario
(Foglio E6 «scelta memorizzata ... e mantenuta a fine allerta»): il tasto premuto durante l'allerta o nell'attesa della
fine e mai letto diventa la memoria degli Inquinanti come una scelta letta e a fine allerta la VMC va alla sua velocità.

Le prove fanno girare il Registro del package passo per passo nei due modi, Home Assistant e nativo (stessi aiutanti dopo
ogni evento: ``tests/test_v10313_registro.py``). Su 101feae (codice unito delle correzioni 10.3.14 prima di R1) e sulla
10.3.13 (1db8d7d) falliscono le prove con «rilievo» nel nome e passano quelle con «controllo».
"""

from __future__ import annotations

import time

import pytest
from homeassistant.core import HomeAssistant

from .test_b35_allerte import PARTENZA
from .test_b36_allerte import _stato
from .test_v10313_osservazioni import _esegui_trigger, _stati_delta, _stati_inquinanti, _stati_pdr, _stati_umidita
from .test_v10313_registro import IN_VIAGGIO, INIZIO, SCELTA, _scelta, _scelte_lette, _sequenza

# ------------------------------------------------------------------------------------------------ R2
# come XAT|300 (Lim. Δ PdR da 2, VMC 1,7 s): comando 0 dell'allerta eseguito (latenza 2,0 s); nell'attesa della fine il
# telecomando della VMC sceglie Iperventilazione, il tasto 0 della finestra parte 0,23 s prima della lettura di 5 (la
# VMC non l'ha ancora eseguito: lo esegue dopo, letto a 15,0 s)
R2_XAT_300 = [("lettura", 0.0, 2), ("comando", 1.0, 0), ("lettura", 3.0, 0), ("tasto", 10.0, 0), ("lettura", 10.3, 5),
              ("lettura", 15.0, 0)]
# altri valori: VMC lenta (latenza 4,5 s), Velocità 4 dal telecomando letta 3,0 s dopo il tasto 1 (Δ Temp.)
R2_NUOVA = [("lettura", 0.0, 3), ("comando", 1.0, 1), ("lettura", 5.5, 1), ("tasto", 20.0, 1), ("lettura", 23.0, 4),
            ("lettura", 26.0, 1)]


@pytest.mark.parametrize(("nome", "eventi", "tasto"), [
    ("XAT|300", R2_XAT_300, "00000"),
    ("latenza 4,5", R2_NUOVA, "00001"),
])
async def test_rilievo_r2_lettura_arrivata_dopo_l_invio_del_tasto(hass: HomeAssistant, freezer, nome: str,
                                                                   eventi: list[tuple], tasto: str) -> None:
    """R2: la velocità letta dopo l'invio del tasto, prima che la VMC possa eseguirlo, è stata scelta prima del tasto:
    l'Ultima Scelta resta il tasto (su 101feae: la lettura scritta sopra il tasto, Ultima Scelta = velocità letta)."""
    dopo = _sequenza(hass, freezer, eventi)
    assert _scelte_lette(dopo) == [], nome
    assert _scelta(dopo[-1][SCELTA]) == (tasto, "scheda"), nome
    assert dopo[-1][SCELTA].split("|")[1] == str(INIZIO + eventi[3][1]), nome


@pytest.mark.parametrize(("nome", "eventi", "attesa", "lette"), [
    # la lettura arriva 5,0 s dopo il tasto, almeno la latenza di 4,5 s: la VMC ha già eseguito il tasto e la velocità
    # letta è stata scelta dopo: è l'Ultima Scelta (regola di sempre)
    ("tasto già eseguito", [*R2_NUOVA[:4], ("lettura", 25.0, 4)], ("00004", "lettura"), ["00004"]),
    # al bordo esatto della latenza (4,5 s): come sopra
    ("bordo della latenza", [*R2_NUOVA[:4], ("lettura", 24.5, 4)], ("00004", "lettura"), ["00004"]),
    # latenza non ancora nota (nessun comando eseguito): regola di sempre
    ("latenza non nota", [("lettura", 0.0, 3), ("tasto", 1.0, 1), ("lettura", 1.5, 4)], ("00004", "lettura"),
     ["00004"]),
    # l'ultima scelta è un tasto ma non è più in viaggio (letto ed eseguito): la velocità letta dopo è una scelta
    ("tasto letto", [*R2_NUOVA[:3], ("tasto", 20.0, 2), ("lettura", 21.0, 2), ("lettura", 22.0, 4)],
     ("00004", "lettura"), ["00004"]),
    # il comando in viaggio è dell'automazione, non un tasto: la velocità letta è una scelta (Rimando della Scelta)
    ("comando dell'automazione", [*R2_NUOVA[:3], ("comando", 20.0, 2), ("lettura", 21.0, 4)], ("00004", "lettura"),
     ["00004"]),
])
async def test_controllo_r2(hass: HomeAssistant, freezer, nome: str, eventi: list[tuple], attesa: tuple[str, str],
                            lette: list[str]) -> None:
    """Controlli (anche su 101feae): senza un tasto ancora in viaggio e mandato da meno della latenza le regole non
    cambiano."""
    dopo = _sequenza(hass, freezer, eventi)
    assert _scelta(dopo[-1][SCELTA]) == attesa, nome
    assert _scelte_lette(dopo) == lette, nome


# ------------------------------------------------------------------------------------------------ R3 (forma b)
# come XAT|1174 (CO2 da 0, VMC 0,71 s, latenza 1,0 s): copia del comando 1 a 10,0 s (VMC già a 1); Velocità 3 dal
# telecomando della VMC letta 1,0 s dopo la copia (la latenza: la copia era già eseguita); Velocità 1 dal telecomando
# letta a 15,0 s: è una scelta. Quattro scelte Q4 (C1): la copia è l'ultimo comando dell'automazione della Velocità 1 e il
# tempo di 1,0 s può essere misurato su una scelta dall'App uguale al comando 1, letta prima del suo arrivo (QC8 A, come
# T|CO2|s3|a2|L3.7|press|0|24.0|press|1|35.0|press|3|43.0): la copia in dubbio spiega la Velocità 1 letta 5,0 s dopo, la
# scelta 3 resta e si rimanda (A27 N.B. «... PUO' ESSERE PRESA PER L'ARRIVO DI QUEL COMANDO: PUO' RESTARE LA SCELTA O
# ESSERE RIMANDATA LA SCELTA DI PRIMA», QC11 C: Home Assistant non distingue le due; prima «00003», «00001»)
R3_XAT_1174 = [("lettura", 0.0, 0), ("comando", 1.0, 1), ("lettura", 2.0, 1), ("comando", 10.0, 1),
               ("lettura", 11.0, 3), ("lettura", 15.0, 1)]
# altri valori: latenza 2,5 s, Velocità 4 letta 2,8 s dopo la copia, Velocità 1 letta 9,0 s dopo la copia
R3_NUOVA = [("lettura", 0.0, 0), ("comando", 1.0, 1), ("lettura", 3.5, 1), ("comando", 10.0, 1), ("lettura", 12.8, 4),
            ("lettura", 19.0, 1)]
# le sequenze dei controlli della 10.3.13 e di C2-N3 con la scelta letta almeno la latenza dopo la copia: la copia (o il
# comando) resta in viaggio in dubbio ma non spiega più la lettura della sua velocità
R3_COPIA_1_7 = [("lettura", 0.0, 3), ("comando", 0.2, 1), ("lettura", 1.0, 1), ("comando", 1.2, 1), ("lettura", 2.9, 2),
                ("lettura", 5.0, 1)]
R3_CODA = [("lettura", 0.0, 1), ("comando", 1.0, 0), ("comando", 5.0, 0), ("comando", 7.0, 3), ("lettura", 6.0, 0),
           ("lettura", 10.0, 5), ("lettura", 19.9, 0)]


@pytest.mark.parametrize(("nome", "eventi", "lette"), [
    ("XAT|1174", R3_XAT_1174, ["00003"]),  # quattro scelte Q4 (C1): prima ["00003", "00001"]
    ("latenza 2,5", R3_NUOVA, ["00004", "00001"]),
    # quattro scelte Q4 (C1): la Velocità 1 letta 3,8 s dopo la copia (meno di 8 s) è il suo arrivo; prima ["00002", "00001"]
    ("copia 1,7 s prima (C2-N3)", R3_COPIA_1_7, ["00002"]),
    ("coda della 10.3.13", R3_CODA, ["00005", "00000"]),
])
async def test_rilievo_r3_copia_in_dubbio_gia_eseguita(hass: HomeAssistant, freezer, nome: str, eventi: list[tuple],
                                                       lette: list[str]) -> None:
    """R3 forma b: la copia in dubbio non spiega la lettura della sua velocità dopo la lettura di un'altra velocità
    arrivata almeno la latenza dopo il suo invio; la velocità letta è una scelta (su 101feae: spiegata dalla copia).
    Quattro scelte Q4 (C1): con la copia ultimo comando dell'automazione della sua velocità vale la regola degli 8 secondi
    (la latenza può essere troppo corta): la lettura entro 8 secondi dall'invio è il suo arrivo (XAT|1174, C2-N3), da 8
    secondi è una scelta (latenza 2,5 s, coda della 10.3.13)."""
    dopo = _sequenza(hass, freezer, eventi)
    assert _scelte_lette(dopo) == lette, nome
    assert _scelta(dopo[-1][SCELTA]) == (lette[-1], "lettura"), nome


@pytest.mark.parametrize(("nome", "eventi", "attesa", "lette"), [
    # Velocità 4 letta 2,3 s dopo la copia (meno della latenza di 2,5 s: la copia può essere ancora in viaggio), poi la
    # copia arriva (Velocità 1 letta 3,5 s dopo l'invio): la spiega (Foglio A27 N.B.: la scelta 4 resta e il Rimando la
    # rimanda)
    ("copia arrivata dopo la scelta", [*R3_NUOVA[:4], ("lettura", 12.3, 4), ("lettura", 13.5, 1)],
     ("00004", "lettura"), ["00004"]),
    # come sopra, con la Velocità 1 letta 9,0 s dopo la copia: quattro scelte Q4 (C1): la copia, ultimo comando
    # dell'automazione della Velocità 1, la spiega solo fino a 8 secondi dall'invio (regola degli 8 secondi, come con la
    # latenza non nota): è una scelta (prima entro la latenza più 10 s la copia in dubbio la spiegava ancora, «00004»)
    ("entro latenza + 10 s", [*R3_NUOVA[:4], ("lettura", 12.3, 4), ("lettura", 19.0, 1)], ("00001", "lettura"),
     ["00004", "00001"]),
    # un comando non in dubbio (mandato dopo la scelta) spiega sempre la sua velocità
    ("comando dopo la scelta", [*R3_NUOVA[:5], ("comando", 13.0, 1), ("lettura", 14.0, 1)], ("00004", "lettura"),
     ["00004"]),
])
async def test_controllo_r3(hass: HomeAssistant, freezer, nome: str, eventi: list[tuple], attesa: tuple[str, str],
                            lette: list[str]) -> None:
    """Controlli (anche su 101feae): con la scelta letta prima della latenza dall'invio la copia in dubbio spiega ancora
    la lettura della sua velocità (quattro scelte Q4, C1: fino a 8 secondi dall'invio, «entro latenza + 10 s» cambia)."""
    dopo = _sequenza(hass, freezer, eventi)
    assert _scelta(dopo[-1][SCELTA]) == attesa, nome
    assert _scelte_lette(dopo) == lette, nome


# W-5 (verifica finale della 10.3.14, come RZD|1866: latenza 1,0 s, fine Inquinanti a 0 e tasto 6 del telecomando della
# VMC nello stesso istante): Velocità 6 letta 1,0 s dopo il comando 0 (al decimo: «almeno la latenza dopo», ma prima che
# il comando arrivi), il comando 0 diventa in dubbio; poi lo 0 arriva e si legge 1,1 s dopo l'invio: è il suo arrivo e
# lo spiega (prima della latenza più 1 s la regola R3 forma b non vale): l'ultima scelta resta il 6 (Foglio A27 N.B.)
W5_RZD_1866 = [("lettura", 0.0, 1), ("comando", 1.0, 2), ("lettura", 2.0, 2), ("comando", 10.0, 0), ("lettura", 11.0, 6),
               ("lettura", 11.1, 0)]


async def test_rilievo_w5_arrivo_del_comando_prima_della_latenza_piu_1(hass: HomeAssistant, freezer) -> None:
    """W-5: la lettura della velocità del comando in dubbio entro la latenza più 1 s dall'invio è il suo arrivo e il
    comando la spiega (su 578f8ae era una scelta: la Velocità 6 scelta si perdeva)."""
    dopo = _sequenza(hass, freezer, W5_RZD_1866)
    assert _scelte_lette(dopo) == ["00006"]
    assert _scelta(dopo[-1][SCELTA]) == ("00006", "lettura")


async def test_controllo_w5_lettura_dopo_la_latenza_piu_1(hass: HomeAssistant, freezer) -> None:
    """Controllo W-5: la stessa velocità letta almeno la latenza più 1 s dopo l'invio, dopo la lettura di un'altra
    velocità arrivata almeno la latenza dopo l'invio: regola R3 forma b, è una scelta. Quattro scelte Q4 (C1): il comando 0
    è l'ultimo comando dell'automazione della Velocità 0 e la regola R3 non vale più (la latenza di 1,0 s può essere
    misurata su una scelta dall'App uguale al comando 2, QC8 A): la Velocità 0 letta 2,5 s dopo l'invio è il suo arrivo e
    la scelta 6 resta (A27 N.B., QC11 C; prima «00006», «00000»)."""
    dopo = _sequenza(hass, freezer, [*W5_RZD_1866[:5], ("lettura", 12.5, 0)])
    assert _scelte_lette(dopo) == ["00006"]
    assert _scelta(dopo[-1][SCELTA]) == ("00006", "lettura")


async def test_controllo_r3_copia_resta_in_viaggio_in_dubbio(hass: HomeAssistant, freezer) -> None:
    """Controllo (anche su 101feae): con la scelta letta fra la latenza e la latenza più 1 s dopo la copia la copia resta
    in viaggio in dubbio (bordo di C2-N3 invariato); è tolta solo dalla latenza più 1 s. Quattro scelte Q4 (C1): la copia
    ultimo comando dell'automazione della sua velocità è tolta solo da 8 secondi (prima dalla latenza più 1 s, «0.8»)."""
    dopo = _sequenza(hass, freezer, R3_COPIA_1_7[:5])
    assert dopo[-1][IN_VIAGGIO] == f"0.8|1@{INIZIO + 1.2}@"
    dopo = _sequenza(hass, freezer, [*R3_COPIA_1_7[:4], ("lettura", 3.0, 2)])
    assert dopo[-1][IN_VIAGGIO] == f"0.8|1@{INIZIO + 1.2}@"
    dopo = _sequenza(hass, freezer, [*R3_COPIA_1_7[:4], ("lettura", 9.1, 2)])
    assert dopo[-1][IN_VIAGGIO] == f"0.8|1@{INIZIO + 1.2}@"
    dopo = _sequenza(hass, freezer, [*R3_COPIA_1_7[:4], ("lettura", 9.2, 2)])
    assert dopo[-1][IN_VIAGGIO] == "0.8"


# ------------------------------------------------------------------------------------------------ R1 (attesa della fine)
# Tasto della finestra Telecomando premuto nell'attesa della fine (2 s dopo la fine della condizione), mai letto: la VMC
# è letta alla velocità dell'allerta (il telecomando della VMC l'ha riportata lì prima della lettura, «non cambia nulla»).
# Rami di fine allerta B1-X4 nell'automazione vera (stati e aiutanti delle prove di tests/test_v10313_osservazioni.py).
@pytest.mark.parametrize(("trigger_id", "stati", "codice", "comando"), [
    ("delta_temp_OFF", _stati_delta, "00003", "vmc_master_velocita_3"),          # come XAT|3715
    ("delta_temp_OFF", _stati_delta, "00000", "vmc_master_velocita_0"),          # come XAT|1315
    ("Rip. Vel. 3 No PdR", _stati_pdr, "00005", "vmc_master_iperventilazione"),  # come XAT|1136
    ("Rip. Vel. 3 No PdR", _stati_pdr, "00004", "vmc_master_velocita_4"),
    ("spia_umidita_off", _stati_umidita, "00004", "vmc_master_velocita_4"),      # come XAT|2934
    ("spia_umidita_off", _stati_umidita, "00006", "vmc_master_notturna"),
])
async def test_rilievo_r1_tasto_mai_letto_nell_attesa_della_fine(hass: HomeAssistant, trigger_id: str, stati,
                                                                codice: str, comando: str) -> None:
    """R1: il tasto mai letto vale come velocità scelta e non memorizzata: a fine allerta la VMC ci va (su 101feae: la
    memoria dell'allerta o il ritorno a Velocità 0)."""
    adesso = time.time()
    comandi = await _esegui_trigger(hass, trigger_id, {**stati(adesso), SCELTA: f"{codice}|{adesso + 2}|scheda"})
    assert comandi[:1] == [comando]


@pytest.mark.parametrize(("trigger_id", "stati", "codice", "letture", "comando"), [
    # tasto letto dopo l'invio (la VMC l'ha eseguito e la lettura l'ha visto): regole di prima, torna la memoria
    ("delta_temp_OFF", _stati_delta, "00003", {"v3": 3}, "vmc_master_iperventilazione"),
    ("Rip. Vel. 3 No PdR", _stati_pdr, "00005", {"v5": 3}, "vmc_master_velocita_3"),
    # tasto premuto prima della fine della condizione (durante l'allerta): non è una scelta nell'attesa
    ("delta_temp_OFF", _stati_delta, "00003", None, "vmc_master_iperventilazione"),
    # tasto della velocità della memoria PdR: torna la memoria (la stessa velocità)
    ("Rip. Vel. 3 No PdR", _stati_pdr, "00003", {}, "vmc_master_velocita_3"),
])
async def test_controllo_r1(hass: HomeAssistant, trigger_id: str, stati, codice: str, letture: dict | None,
                            comando: str) -> None:
    """Controlli (anche su 101feae)."""
    adesso = time.time()
    quando = adesso - 2 if letture is None else adesso + 2
    st = {**stati(adesso, **{k: adesso + v for k, v in (letture or {}).items()}), SCELTA: f"{codice}|{quando}|scheda"}
    comandi = await _esegui_trigger(hass, trigger_id, st)
    assert comandi[:1] == [comando]


# ------------------------------------------------------------------------------------------------ R1 (durante l'allerta)
# Tasto della finestra Telecomando premuto durante l'allerta, dopo l'ultima memoria dell'allerta (accesa 60 s fa) e prima
# che una lettura lo mostri per i Secondi della memoria (non ancora memorizzato), mai letto: la VMC è letta alla velocità
# dell'allerta (il telecomando della VMC l'ha riportata lì prima della lettura, come XAT|113 e 514). Vale come velocità
# scelta e non memorizzata: «se l'allerta finisce prima che sia memorizzata, resta la velocità scelta» (Foglio F6, D6, A21).
MEMORIA_DELTA = ("input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore",
                 "input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia")
MEMORIA_PDR = ("input_boolean.vmc_master_spia_velocita_3_un_solo_avvio",)
MEMORIA_UMIDITA = ("input_boolean.vmc_master_spia_umidita_velocita_0",)


async def _fine_con_memoria(hass: HomeAssistant, trigger_id: str, stati, memoria: tuple[str, ...], codice: str,
                            prima: float) -> list[str]:
    adesso = time.time()
    for entita in memoria:
        hass.states.async_set(entita, "on", timestamp=adesso - 60)
    return await _esegui_trigger(hass, trigger_id, {**stati(adesso), SCELTA: f"{codice}|{adesso - prima}|scheda"})


@pytest.mark.parametrize(("trigger_id", "stati", "memoria", "codice", "comando"), [
    ("delta_temp_OFF", _stati_delta, MEMORIA_DELTA, "00003", "vmc_master_velocita_3"),
    ("Rip. Vel. 3 No PdR", _stati_pdr, MEMORIA_PDR, "00005", "vmc_master_iperventilazione"),
    ("spia_umidita_off", _stati_umidita, MEMORIA_UMIDITA, "00003", "vmc_master_velocita_3"),       # come XAT|113
    ("spia_umidita_off", _stati_umidita, MEMORIA_UMIDITA, "00005", "vmc_master_iperventilazione"),  # come XAT|514
])
async def test_rilievo_r1_tasto_mai_letto_durante_l_allerta(hass: HomeAssistant, trigger_id: str, stati,
                                                           memoria: tuple[str, ...], codice: str, comando: str) -> None:
    """R1: tasto premuto 20 s prima della fine, dopo l'ultima memoria: a fine allerta la VMC va alla velocità del tasto (su
    101feae: la memoria dell'allerta o il ritorno a Velocità 0)."""
    assert (await _fine_con_memoria(hass, trigger_id, stati, memoria, codice, 20))[:1] == [comando]


@pytest.mark.parametrize(("trigger_id", "stati", "memoria", "codice", "comando"), [
    ("delta_temp_OFF", _stati_delta, MEMORIA_DELTA, "00003", "vmc_master_iperventilazione"),
    ("Rip. Vel. 3 No PdR", _stati_pdr, MEMORIA_PDR, "00005", "vmc_master_velocita_3"),
    ("spia_umidita_off", _stati_umidita, MEMORIA_UMIDITA, "00003", "vmc_master_velocita_0"),
])
async def test_controllo_r1_tasto_prima_dell_ultima_memoria(hass: HomeAssistant, trigger_id: str, stati,
                                                           memoria: tuple[str, ...], codice: str, comando: str) -> None:
    """Controlli (anche su 101feae): tasto premuto 70 s prima della fine, PRIMA dell'ultima memoria dell'allerta (la memoria
    venuta dopo vale): torna la memoria dell'allerta o la Velocità 0."""
    assert (await _fine_con_memoria(hass, trigger_id, stati, memoria, codice, 70))[:1] == [comando]


# ------------------------------------------------------------------------------------------------ R1 (Inquinanti)
# Inquinanti partiti da Velocità 0 (memoria della ripresa a Velocità 0 accesa 60 s fa, VMC letta alla Velocità 1
# dell'allerta): tasto della finestra Telecomando premuto durante l'allerta o nell'attesa della fine e mai letto (il
# telecomando della VMC ha riportato la VMC alla Velocità 1 prima della lettura, come XAT|252, 4783, 5720). Decisione del
# proprietario (Foglio E6 «scelta memorizzata ... e mantenuta a fine allerta»): diventa la memoria degli Inquinanti come una
# scelta letta e a fine allerta la VMC va alla velocità del tasto.
def _fine_inquinanti(hass: HomeAssistant, codice: str, quando: float, **letture: float) -> dict[str, str]:
    adesso = time.time()
    hass.states.async_set(PARTENZA, "on", timestamp=adesso - 60)
    return {**_stati_inquinanti(adesso, **{k: adesso + v for k, v in letture.items()}),
            SCELTA: f"{codice}|{adesso + quando}|scheda"}


@pytest.mark.parametrize(("codice", "quando", "comando"), [
    ("00003", -20, "vmc_master_velocita_3"),       # come XAT|252 (tasto durante l'allerta)
    ("00004", 2, "vmc_master_velocita_4"),         # come XAT|4783 (tasto nell'attesa della fine)
    ("00006", 3, "vmc_master_notturna"),           # come XAT|5720
    ("00005", -40, "vmc_master_iperventilazione"),
    ("00007", -10, "vmc_master_freecooling"),
])
async def test_rilievo_r1_inquinanti_tasto_mai_letto(hass: HomeAssistant, codice: str, quando: float,
                                                     comando: str) -> None:
    """R1: il tasto mai letto diventa la memoria degli Inquinanti e il ripristino la manda (su 101feae: la ripresa a
    Velocità 0, o nell'attesa nessun comando)."""
    comandi = await _esegui_trigger(hass, "inquinanti_co2_voc_off", _fine_inquinanti(hass, codice, quando))
    assert comandi[:1] == [comando]
    assert _stato(hass, PARTENZA) == "off"


@pytest.mark.parametrize(("codice", "quando", "letture", "comando"), [
    ("00003", -20, {"v3": -19}, "vmc_master_velocita_0"),   # tasto letto dopo l'invio: regole di prima (ripresa)
    ("00003", -70, {}, "vmc_master_velocita_0"),            # tasto premuto prima della memoria della ripresa
    ("00000", -20, {}, "vmc_master_velocita_0"),            # tasto Velocità 0: la ripresa porta comunque a 0
])
async def test_controllo_r1_inquinanti(hass: HomeAssistant, codice: str, quando: float, letture: dict,
                                       comando: str) -> None:
    """Controlli (anche su 101feae)."""
    comandi = await _esegui_trigger(hass, "inquinanti_co2_voc_off", _fine_inquinanti(hass, codice, quando, **letture))
    assert comandi[:1] == [comando]
