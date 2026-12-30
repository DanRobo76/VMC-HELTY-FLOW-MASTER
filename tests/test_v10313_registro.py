"""10.3.13, audit della 10.3.12 pubblicata: Registro Comandi e Scelte (rilievi B1-N4, B1-N5, B1-N2 = B2-N3).

Fino alla 10.3.12 il Registro ricordava, per ogni velocità, solo l'ora dell'ultimo comando dell'automazione e l'ora
dell'ultima lettura che passava a quella velocità, e dei tasti della finestra Telecomando solo l'ultima scelta. Un
comando era «eseguito» se la sua velocità era stata letta dopo l'invio (variabile ``eseguito``), e i comandi mandati
prima di un comando eseguito non erano più in viaggio. Tre difetti con la stessa causa:

- B1-N4: la lettura di un tasto valeva come esecuzione di un comando dell'automazione con la stessa velocità mandato
  dopo il tasto (il ripristino di fine Congelamento): il comando di Velocità 0 della ripetizione del Congelamento,
  ancora in viaggio verso una VMC lenta, risultava superato e la sua lettura diventava una scelta dell'utente; il Rimando
  della Scelta la mandava e la VMC restava a Velocità 0 a fine allerta (Foglio C6; scenari RPR|3846, RPR|641, RPR|1309);
- B1-N5: una scelta dall'App Air Guard (o dal telecomando della VMC) uguale a un comando dell'automazione degli ultimi
  20 secondi, già eseguito e superato da un'altra scelta dall'App, non era registrata (34 scenari RGE);
- B1-N2 = B2-N3: il tasto contava solo se era l'ultima scelta: (A) dopo due tasti la lettura in ritardo del primo
  diventava una scelta «lettura»; (B) dopo due tasti una scelta dall'App uguale a un comando superato non era
  registrata (scenari SVP 26, RPR 26, B2S 14; prove ``prova_b1_tasto_lettura.py`` e ``casi_tasto.json`` A e B).

Dalla 10.3.13 il Registro tiene in ordine, per 20 secondi, i comandi e i tasti ancora in viaggio verso la VMC (aiutante
«Comandi di Velocità in Viaggio verso la VMC», nella nativa un valore della memoria interna): la VMC li esegue
nell'ordine in cui arrivano, quindi quando la lettura passa alla velocità di uno di loro il primo con quella velocità e
quelli mandati prima sono eseguiti (non con una lettura nello stesso decimo di secondo dell'invio, che può essere di
prima: la correzione f4a4bc8 della 10.3.12 resta). Una velocità letta senza un comando o un tasto in viaggio con quella
velocità è una scelta dell'utente; dopo una velocità così, i comandi in testa con la velocità letta prima e mandati da
almeno il tempo impiegato dalla VMC per l'ultimo comando eseguito più 1 secondo sono eseguiti senza cambiare la velocità
(le copie dei cicli di conferma: senza questo una scelta dall'App uguale a una copia già eseguita andava persa). La copia
ripetuta di un ciclo ancora in viaggio durante una scelta resta in viaggio (la correzione 2ad533b della 10.3.12 resta),
ma in dubbio, solo fino alla latenza più 10 secondi: una copia eseguita in silenzio poco prima della scelta, che alla
scelta non si distingue da una copia ancora in viaggio, non spiega più la scelta di quella velocità dall'App molti
secondi dopo (scenari RGE|3513 e RGE|3524). Gli altri comandi e tasti restano in viaggio 20 secondi.

Le prove fanno girare il Registro del package passo per passo nei due modi, Home Assistant (variabili, condizioni e valori
resi da Home Assistant) e nativo (gli stessi testi resi dal motore tradotto, ``generato_fase4``), ciascuno con i propri
aiutanti, e dopo ogni evento i due modi devono avere gli stessi aiutanti; le prove «automazione_vera» fanno girare
l'automazione vera in Home Assistant con l'orologio finto. Sulla 97ea01e (10.3.12 pubblicata, con questo file copiato
nella sua cartella tests) falliscono tutte le prove con «rilievo» nel nome e passano quelle con «controllo»; le prove
della regola nuova («coda») e quelle dei testi falliscono anche loro (l'aiutante non c'è).
"""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

import pytest
from homeassistant.core import Context, Event, HomeAssistant
from homeassistant.helpers.template import Template
from homeassistant.setup import async_setup_component

from custom_components.vmc_master.nativa.motore.contesto import Contesto
from custom_components.vmc_master.nativa.motore.esecuzione import Modello, rendi_variabili
from custom_components.vmc_master.nativa.motore.generato_fase4 import modelli as modelli_nativi
from custom_components.vmc_master.nativa.motore.memoria_interna import INTERNI
from custom_components.vmc_master.nativa.motore.timer import TimerDelMotore
from custom_components.vmc_master.nativa.tabelle import DOMANI, IMPOSTAZIONI

from .test_v10312_rimando import (
    COMANDI,
    FASE,
    FASE_NATIVA,
    GREZZA,
    LETTURE,
    PKG,
    SCELTA,
    SERVIZI,
    _package,
    _registro,
    _ventola,
)

IN_VIAGGIO = "input_text.vmc_master_comandi_in_viaggio"
TESTI = (SCELTA, COMANDI, LETTURE, IN_VIAGGIO)
INIZIO = 1797000000.0   # ora finta dell'inizio di ogni sequenza (secondi interi)


def _del_package(entity_id: str) -> str:
    """Il nome del package di un input_boolean che la modalità nativa chiama con un altro dominio (binary_sensor o
    switch, il codice tradotto scrive quello)."""
    dominio, nome = entity_id.strip().split(".", 1)
    if dominio != "input_boolean" and DOMANI.get(f"input_boolean.{nome.removeprefix('vmc_master_')}") == dominio:
        return f"input_boolean.{nome}"
    return entity_id.strip()


def _nativa(testo: str):
    """La funzione del motore tradotto con lo stesso testo del modello del package."""
    (funzione,) = [f for f in vars(modelli_nativi).values()
                   if (getattr(f, "sorgente", None) or "").strip() == str(testo).strip()]
    return funzione


class _Modo:
    """Il Registro del package interpretato passo per passo in un modo (Home Assistant o nativo), con i suoi aiutanti
    (scritti negli stati di Home Assistant solo durante il suo giro)."""

    def __init__(self, hass: HomeAssistant, nativo: bool) -> None:
        self.hass, self.nativo = hass, nativo
        self.testi = dict.fromkeys(TESTI, "")
        self.spie: list[tuple[str, tuple[str, ...]]] = []
        self.contesto = Contesto(hass) if nativo else None

    def _vera(self, testo: str, variabili: dict) -> bool:
        if self.nativo:
            return self.contesto.condizione(_nativa(testo), variabili)
        return Template(testo, self.hass).async_render(variabili, parse_result=False).lower() == "true"

    def _valore(self, testo: str, variabili: dict) -> Any:
        if self.nativo:
            return self.contesto.resa_complessa(Modello(_nativa(testo)), variabili)
        return Template(testo, self.hass).async_render(variabili)

    def _esegui(self, azioni: list[dict], variabili: dict) -> None:
        for azione in azioni:
            if "if" in azione:
                if all(self._vera(c["value_template"], variabili) for c in azione["if"]):
                    self._esegui(azione["then"], variabili)
            elif "choose" in azione:
                for ramo in azione["choose"]:
                    if all(self._vera(c["value_template"], variabili) for c in ramo["conditions"]):
                        self._esegui(ramo["sequence"], variabili)
                        break
            elif "variables" in azione:
                # quattro scelte Q10 (Q10B-2): il passo «variables» del Registro (la memoria dell'allerta per l'ultima
                # scelta) vale per i passi dopo di lui
                for nome, testo in azione["variables"].items():
                    variabili[nome] = self._valore(testo, variabili)
            elif azione["action"] in ("input_boolean.turn_on", "input_boolean.turn_off"):
                # quattro scelte Q10 (Q10B-2): le memorie dell'allerta accese e spente dal Registro, annotate in ordine
                # (non scritte negli stati: i due modi restano separati)
                bersagli = str(self._valore(azione["target"]["entity_id"], variabili))
                self.spie.append((azione["action"], tuple(sorted(_del_package(b) for b in bersagli.split(",") if b))))
            else:
                assert azione["action"] == "input_text.set_value"
                self.testi[azione["target"]["entity_id"]] = str(self._valore(azione["data"]["value"], variabili))

    def giro(self, trigger: dict) -> None:
        for entita, valore in self.testi.items():
            self.hass.states.async_set(entita, valore)
        registro = _registro()
        if self.nativo:
            self.contesto.timer = TimerDelMotore(self.contesto, {})
            try:
                variabili = rendi_variabili(self.contesto,
                                            {k: Modello(_nativa(v)) for k, v in registro["variables"].items()},
                                            {"trigger": trigger})
                self._esegui(registro["actions"], variabili)
            finally:
                self.contesto.timer.ferma()
            return
        variabili = {"trigger": trigger}
        for nome, testo in registro["variables"].items():
            variabili[nome] = Template(str(testo), self.hass).async_render(variabili)
        self._esegui(registro["actions"], variabili)


def _sequenza(hass: HomeAssistant, freezer, eventi: list[tuple]) -> list[dict[str, str]]:
    """Fa passare gli eventi (``("comando"|"tasto", secondi, velocità)`` o ``("lettura", secondi, velocità o
    "unavailable")``) per il Registro nei due modi; dopo ogni evento gli aiutanti dei due modi sono uguali. Restituisce
    gli aiutanti del package dopo ogni evento. Riallineamento delle allerte finito da prima dell'inizio."""
    for fase in (FASE, FASE_NATIVA):
        hass.states.async_set(fase, "0.0", timestamp=INIZIO - 1000)
    hass.states.async_remove(GREZZA)
    package, nativo = _Modo(hass, False), _Modo(hass, True)
    dopo = []
    for tipo, secondi, velocita in eventi:
        freezer.move_to(datetime.fromtimestamp(INIZIO + secondi, timezone.utc))
        trigger = None
        if tipo in ("comando", "tasto"):
            evento = Event("call_service",
                           {"domain": "shell_command", "service": SERVIZI[velocita], "service_data": {}},
                           context=Context(user_id="utente" if tipo == "tasto" else None))
            trigger = {"id": "comando", "event": evento}
        else:
            vecchio = hass.states.get(GREZZA)
            hass.states.async_set(GREZZA, velocita if velocita == "unavailable" else _ventola(velocita),
                                  timestamp=INIZIO + secondi)
            nuovo = hass.states.get(GREZZA)
            if vecchio is None or vecchio.state != nuovo.state:
                if nuovo.state != "unavailable":
                    trigger = {"id": "lettura", "from_state": vecchio, "to_state": nuovo}
                elif vecchio is not None and vecchio.state not in ("unavailable", "unknown"):
                    trigger = {"id": "lettura_fallita", "from_state": vecchio, "to_state": nuovo}
        if trigger is not None:
            package.giro(trigger)
            nativo.giro(trigger)
        assert package.testi == nativo.testi, (tipo, secondi, velocita)
        assert package.spie == nativo.spie, (tipo, secondi, velocita)
        dopo.append(dict(package.testi, spie=list(package.spie)))
    return dopo


def _scelta(testo: str) -> tuple[str, str] | None:
    """Codice e fonte dell'Ultima Scelta di Velocità dell'Utente (None se vuota)."""
    return None if not testo else (testo.split("|")[0], testo.split("|")[2])


def _scelte_lette(dopo: list[dict[str, str]]) -> list[str]:
    """Le scelte «lettura» registrate lungo la sequenza (codice), nell'ordine."""
    viste, prima = [], ""
    for testi in dopo:
        if testi[SCELTA] != prima and testi[SCELTA].endswith("|lettura"):
            viste.append(testi[SCELTA].split("|")[0])
        prima = testi[SCELTA]
    return viste


# ------------------------------------------------------------------------------------------------ i rilievi
# B1-N4 (scenario RPR|3846): Congelamento con la VMC a 2, VMC lenta (5,5-6 s). Velocità 0 del Congelamento, tasto 2 della
# finestra Telecomando, ripetizione della Velocità 0, poi fine del Congelamento: ripristino della Velocità 2. La VMC
# esegue in ordine: 0 (letto a 9,0), il tasto 2 (12,6), la ripetizione 0 (13,6), il ripristino 2 (17,6).
B1_N4 = [("lettura", 0.0, 2), ("comando", 3.5, 0), ("tasto", 6.5, 2), ("comando", 7.6, 0), ("lettura", 9.0, 0),
         ("comando", 11.6, 2), ("lettura", 12.6, 2), ("lettura", 13.6, 0), ("lettura", 17.6, 2)]
# B1-N5: comando 1 del ciclo (e la sua copia 4 s dopo, eseguita senza cambiare la lettura), poi Velocità 2 e di nuovo
# Velocità 1 dall'App Air Guard entro 20 s dal comando. Quattro scelte Q4 (C1): con la copia la Velocità 2 è letta 3 s
# dopo la copia (meno di 8 s: la copia, ultimo comando dell'automazione della Velocità 1, resta in viaggio in dubbio) e
# la Velocità 1 letta 7 s dopo la copia è il suo arrivo: la scelta 2 resta e si rimanda (A27 N.B. «... PUO' ESSERE
# PRESA PER L'ARRIVO DI QUEL COMANDO: PUO' RESTARE LA SCELTA O ESSERE RIMANDATA LA SCELTA DI PRIMA», QC11 C; QC8 A: il
# tempo di 1 s può essere misurato su una scelta dall'App uguale al comando); prima «00001»
B1_N5_COPIA = [("lettura", 0.0, 3), ("comando", 1.0, 1), ("lettura", 2.0, 1), ("comando", 5.0, 1),
               ("lettura", 8.0, 2), ("lettura", 12.0, 1)]
B1_N5 = [("lettura", 0.0, 3), ("comando", 1.0, 1), ("lettura", 2.0, 1), ("lettura", 8.0, 2), ("lettura", 12.0, 1)]
# B1-N5, copia lenta (scenario RGE|3513, VMC lenta 4,2 s): comando 0 e la sua copia; la lettura del comando 1 s dopo la copia
# (latenza 5,0 s); Velocità 5 dall'App 5 s dopo la copia (la copia, eseguita poco prima in silenzio, non si distingue da una
# copia ancora in viaggio), poi di nuovo Velocità 0 dall'App, letta 18,4 s dopo la copia
B1_N5_COPIA_LENTA = [("lettura", 0.0, 1), ("comando", 1.0, 0), ("comando", 5.0, 0), ("lettura", 6.0, 0),
                     ("lettura", 10.0, 5), ("lettura", 23.4, 0)]
# B1-N2 = B2-N3, caso A (casi_tasto.json): tasto 4, tasto 2 prima che la VMC esegua il 4, la VMC esegue il 4.
# Quattro scelte Q6 (Q6C-9): letto 13,5 s dopo il tasto 4, senza un'altra velocità letta dopo il suo invio: dalla
# quattro scelte Q5 (Q5A-2) con il tempo della VMC non noto un tasto è in viaggio per Home Assistant al più 13 secondi
# (8 per l'arrivo, come il Rimando della Scelta, più 5 fra due letture: QC13 B, regola T3 S1-TASTO del modello; ritardi
# misurati della VMC al più 3,93 s), quindi la Velocità 4 letta è una scelta dall'App [Foglio Logiche A27 N.B. «UNA
# VELOCITA' SCELTA DALL'APP AIR GUARD O DAL TELECOMANDO DELLA VMC CONTA DAL MOMENTO IN CUI E' SCELTA»]; la VMC di
# casi_tasto.json, più lenta di 8 secondi, è fuori da quella regola. Con il 4 letto 12,9 s dopo il tasto (B1_N2_A_13S)
# resta il caso del rilievo: la lettura è il suo arrivo e il tasto 2 resta l'ultima scelta
B1_N2_A = [("lettura", 5.03, 7), ("tasto", 49.43, 4), ("tasto", 57.23, 2), ("lettura", 62.93, 4)]
B1_N2_A_13S = [("lettura", 5.03, 7), ("tasto", 49.43, 4), ("tasto", 57.23, 2), ("lettura", 62.33, 4)]
# come prova_b1_tasto_lettura.py: tasto 2, tasto 3 4,5 s dopo, la lettura del 2 arriva dopo il tasto 3
B1_N2_A_PROVA = [("lettura", 0.0, 0), ("tasto", 1.0, 2), ("tasto", 5.5, 3), ("lettura", 6.0, 2), ("lettura", 11.0, 3)]
# caso B: comando 6 eseguito, tasto 7 eseguito, tasto 4 non ancora eseguito, poi Velocità 6 dall'App
B1_N2_B = [("lettura", 5.03, 2), ("comando", 316.83, 6), ("lettura", 319.23, 6), ("tasto", 321.23, 7),
           ("lettura", 322.83, 7), ("tasto", 327.53, 4), ("lettura", 335.63, 6)]


@pytest.mark.parametrize(("nome", "eventi", "attesa"), [
    ("B1-N4", B1_N4, ("00002", "scheda")),
    ("B1-N5 copia", B1_N5_COPIA, ("00002", "lettura")),  # quattro scelte Q4 (C1): prima «00001»
    ("B1-N5", B1_N5, ("00001", "lettura")),
    ("B1-N5 copia lenta", B1_N5_COPIA_LENTA, ("00000", "lettura")),
    ("B1-N2 A", B1_N2_A, ("00004", "lettura")),   # quattro scelte Q6 (Q6C-9, Q5A-2): prima («00002», «scheda»)
    ("B1-N2 A entro 13 s", B1_N2_A_13S, ("00002", "scheda")),
    ("B1-N2 A prova", B1_N2_A_PROVA, ("00003", "scheda")),
    ("B1-N2 B", B1_N2_B, ("00006", "lettura")),
])
async def test_rilievo_sequenze(hass: HomeAssistant, freezer, nome: str, eventi: list[tuple],
                                attesa: tuple[str, str]) -> None:
    """L'ultima scelta alla fine della sequenza è quella dell'utente (Home Assistant e motore nativo: stessi aiutanti a
    ogni evento)."""
    dopo = _sequenza(hass, freezer, eventi)
    assert _scelta(dopo[-1][SCELTA]) == attesa, nome


async def test_rilievo_b1_n4_nessuna_velocita_0_letta(hass: HomeAssistant, freezer) -> None:
    """B1-N4: la ripetizione della Velocità 0 del Congelamento eseguita in ritardo non diventa mai una scelta (sulla
    97ea01e: 00000|lettura alla lettura di 13,6 s, che il Rimando della Scelta mandava alla VMC)."""
    assert _scelte_lette(_sequenza(hass, freezer, B1_N4)) == []


# ------------------------------------------------------------------------------------------------ i controlli
# come la correzione 2ad533b della 10.3.12: comando 1 del ciclo e la sua copia; VMC lenta (6 s); Velocità 3 dall'App
# mentre la copia è ancora in viaggio; la copia arriva: non è una scelta
COPIA_IN_RITARDO = [("lettura", 0.0, 2), ("comando", 0.5, 1), ("comando", 4.5, 1), ("lettura", 6.5, 1),
                    ("lettura", 8.0, 3), ("lettura", 10.5, 1)]
# come la correzione f4a4bc8 della 10.3.12: lettura 4 nello stesso decimo di secondo del comando 4 (mandato prima): non
# dice che il comando 4 e quelli prima sono eseguiti, la copia del comando 0 arriva dopo
STESSO_DECIMO = [("lettura", 0.0, 2), ("comando", 0.5, 0), ("comando", 4.5, 0), ("lettura", 6.5, 0),
                 ("comando", 8.5, 4), ("lettura", 8.5, 4), ("lettura", 10.5, 0)]
# VMC lenta: il comando arriva 3 s dopo l'invio
IN_VIAGGIO_LENTO = [("lettura", 0.0, 0), ("comando", 1.0, 1), ("lettura", 4.0, 1)]
# scelta dall'App con un comando di un'altra velocità in viaggio (Foglio A27): scelta; poi il comando arriva
ALTRA_IN_VIAGGIO = [("lettura", 0.0, 2), ("comando", 1.0, 4), ("lettura", 3.0, 3), ("lettura", 7.0, 4)]
# comando 4 perso (mai letto): la Velocità 4 dall'App 15 s dopo è il suo comando, 25 s dopo è una scelta
VENTI_15 = [("lettura", 0.0, 2), ("comando", 15.0, 4), ("lettura", 30.0, 4)]
VENTI_25 = [("lettura", 0.0, 2), ("comando", 5.0, 4), ("lettura", 30.0, 4)]
# la VMC diventa lenta (famiglia LRV): latenza 0,5 s, poi un comando letto 7,5 s dopo l'invio: è il suo comando; e un
# comando letto 15 s dopo l'invio (letture fallite in mezzo): anche (la scadenza a latenza + 10 s vale solo per le copie
# in dubbio)
LENTA_DOPO = [("lettura", 0.0, 2), ("comando", 1.0, 3), ("lettura", 1.5, 3), ("comando", 10.0, 4), ("lettura", 17.5, 4)]
LETTURE_FALLITE_DOPO = [("lettura", 0.0, 2), ("comando", 1.0, 3), ("lettura", 1.5, 3), ("comando", 10.0, 4),
                        ("lettura", 11.0, "unavailable"), ("lettura", 25.0, 4)]
# tasto della finestra Telecomando eseguito: resta la scelta del tasto
TASTO = [("lettura", 0.0, 0), ("tasto", 1.0, 4), ("lettura", 3.0, 4)]
# A1-N2 (10.3.12): comando 1 con la VMC già a 1, comando 0 eseguito, poi Velocità 1 dall'App: scelta
J = [("lettura", 0.0, 1), ("comando", 13.0, 1), ("comando", 28.0, 0), ("lettura", 28.5, 0), ("lettura", 30.0, 1)]


@pytest.mark.parametrize(("nome", "eventi", "attesa", "lette"), [
    ("copia in ritardo", COPIA_IN_RITARDO, ("00003", "lettura"), ["00003"]),
    ("stesso decimo", STESSO_DECIMO, None, []),
    ("comando in viaggio", IN_VIAGGIO_LENTO, None, []),
    ("altra velocità in viaggio", ALTRA_IN_VIAGGIO, ("00003", "lettura"), ["00003"]),
    ("20 s, comando 15 s prima", VENTI_15, None, []),
    ("20 s, comando 25 s prima", VENTI_25, ("00004", "lettura"), ["00004"]),
    ("VMC più lenta", LENTA_DOPO, None, []),
    ("letture fallite dopo un comando", LETTURE_FALLITE_DOPO, None, []),
    ("tasto", TASTO, ("00004", "scheda"), []),
    ("A1-N2 J", J, ("00001", "lettura"), ["00001"]),
])
async def test_controllo_sequenze(hass: HomeAssistant, freezer, nome: str, eventi: list[tuple],
                                  attesa: tuple[str, str] | None, lette: list[str]) -> None:
    """Controlli (anche sulla 97ea01e): i casi che la 10.3.12 trattava già come vuole il Foglio restano uguali."""
    dopo = _sequenza(hass, freezer, eventi)
    assert _scelta(dopo[-1][SCELTA]) == attesa, nome
    assert _scelte_lette(dopo) == lette, nome


# ------------------------------------------------------------------------------------------------ la coda
async def test_coda_comandi_e_tasti_in_ordine_poi_eseguiti(hass: HomeAssistant, freezer) -> None:
    """Comandi e tasti entrano in ordine con l'ora dell'invio; la lettura toglie il primo con la sua velocità e quelli
    prima e annota il tempo impiegato dalla VMC (latenza)."""
    dopo = _sequenza(hass, freezer, [("lettura", 0.0, 2), ("comando", 1.0, 0), ("tasto", 2.0, 4), ("comando", 3.0, 1),
                                     ("lettura", 4.5, 4)])
    assert dopo[3][IN_VIAGGIO] == f"|0@{INIZIO + 1}|4@{INIZIO + 2}|1@{INIZIO + 3}"
    # tre scelte T1 (f3, gruppo E di g1-umid): la latenza misurata sul tasto (l'ultima scelta) senza una latenza già
    # nota si scrive con la «t» in fondo (può essere una scelta dall'App uguale al tasto: la regola R3 non vale); prima «2.5»;
    # quattro scelte Q3 (R1): con la «t» il comando 0 mandato prima del tasto, mai letto e da meno di 8 secondi, resta in
    # viaggio in dubbio (la VMC esegue in ordine e, se la lettura è l'App, può essere ancora in viaggio); prima era tolto
    assert dopo[4][IN_VIAGGIO] == f"2.5t|0@{INIZIO + 1}@|1@{INIZIO + 3}"
    # stesso decimo di secondo dell'invio: niente tolto, latenza uguale
    dopo = _sequenza(hass, freezer, [("lettura", 0.0, 2), ("comando", 1.0, 0), ("comando", 3.0, 1),
                                     ("lettura", 3.04, 1)])
    assert dopo[-1][IN_VIAGGIO] == f"|0@{INIZIO + 1}|1@{INIZIO + 3}"


async def test_coda_copie_eseguite_a_una_scelta(hass: HomeAssistant, freezer) -> None:
    """A una velocità letta senza un comando in viaggio, i comandi in testa con la velocità letta prima sono eseguiti se
    mandati da almeno la latenza più 1 secondo (quelli più recenti restano in dubbio; dalla 10.3.14, C1-N5, dopo una
    lettura valida anche quelli dopo un comando di un'altra velocità restano in dubbio); senza latenza nota nessuno."""
    eventi = [("lettura", 0.0, 3), ("comando", 1.0, 1), ("lettura", 2.0, 1), ("comando", 3.0, 1), ("comando", 4.0, 1),
              ("comando", 4.5, 5), ("comando", 4.6, 1), ("lettura", 5.5, 2)]
    dopo = _sequenza(hass, freezer, eventi)
    # latenza 1,0: tolta la copia di 3,0 s (2,5 s prima), resta in dubbio quella di 4,0 s (1,5 s prima), e (10.3.14,
    # C1-N5) anche il comando di un'altra velocità e quello dopo restano in viaggio in dubbio
    assert dopo[-1][IN_VIAGGIO] == f"1.0|1@{INIZIO + 4}@|5@{INIZIO + 4.5}@|1@{INIZIO + 4.6}@"
    assert _scelta(dopo[-1][SCELTA]) == ("00002", "lettura")
    dopo = _sequenza(hass, freezer, [("lettura", 0.0, 3), ("comando", 1.0, 3), ("lettura", 9.0, 2)])
    assert dopo[-1][IN_VIAGGIO] == f"|3@{INIZIO + 1}"


async def test_coda_copie_in_dubbio_scadono_a_latenza_piu_10_secondi(hass: HomeAssistant, freezer) -> None:
    """A una velocità letta senza un comando in viaggio, i comandi in testa con la velocità letta prima e mandati da meno
    della latenza più 1 secondo restano in viaggio in dubbio («@» in fondo), solo fino alla latenza più 10 secondi; dalla
    10.3.14 (C1-N5) anche gli altri comandi in viaggio a quella lettura, se la lettura di prima era valida; i comandi
    mandati dopo restano 20 secondi. 10.3.14 (correzione R1, classe R3): la Velocità 5 si legge 4,9 s dopo la copia
    (meno della latenza di 5 s: la copia può essere ancora in viaggio); letta 5 s dopo (la latenza), la copia era già
    eseguita e non spiega più la lettura della sua velocità (``tests/test_v10314_registro_tasti.py``). Quattro scelte Q4
    (C1): restano in viaggio in dubbio fino alla latenza più 10 secondi, ma l'ultimo comando dell'automazione della sua
    velocità (la copia 0 e il comando 3) spiega la lettura della sua velocità solo fino a 8 secondi dall'invio, come con
    la latenza non nota (la latenza può essere misurata su una scelta dall'App uguale a un comando in viaggio). Quattro
    scelte Q5 (Q5A-7): la latenza non si misura su un comando letto dopo un'altra velocità presa per una scelta dall'App
    (la Velocità 5)."""
    base = [("lettura", 0.0, 1), ("comando", 1.0, 0), ("comando", 5.0, 0), ("comando", 7.0, 3), ("lettura", 6.0, 0),
            ("lettura", 9.9, 5)]
    dopo = _sequenza(hass, freezer, base)
    assert dopo[-1][IN_VIAGGIO] == f"5.0|0@{INIZIO + 5}@|3@{INIZIO + 7}@"
    dopo = _sequenza(hass, freezer, [*base, ("tasto", 12.0, 2)])
    assert dopo[-1][IN_VIAGGIO] == f"5.0|0@{INIZIO + 5}@|3@{INIZIO + 7}@|2@{INIZIO + 12}"
    # quattro scelte Q4 (C1): 7,9 s dopo la copia la sua lettura non è una scelta (e la toglie); 8,0 s dopo è una scelta e
    # la copia resta in viaggio in dubbio, come 14,9 s dopo (prima a 14,9 s la lettura non era una scelta e la toglieva;
    # quattro scelte Q1, F5: il tempo della VMC si misura solo con l'arrivo letto entro 8 s dall'invio)
    # quattro scelte Q6 (Q6C-8): il tempo della VMC resta 5,0: non si misura sulla copia 0 letta dopo la Velocità 5 presa
    # per una scelta dall'App (quattro scelte Q5, Q5A-7: la Velocità 0 letta dopo può essere una scelta dall'App uguale
    # alla copia, fatta prima del suo arrivo [Foglio Logiche A27 N.B. «... PUO' ESSERE PRESA PER L'ARRIVO DI QUEL
    # COMANDO»], e il tempo misurato non è quello della VMC); prima «7.9»
    dopo = _sequenza(hass, freezer, [*base, ("lettura", 12.9, 0)])
    assert _scelte_lette(dopo) == ["00005"] and dopo[-1][IN_VIAGGIO] == f"5.0|3@{INIZIO + 7}@"
    dopo = _sequenza(hass, freezer, [*base, ("lettura", 13.0, 0)])
    assert _scelte_lette(dopo) == ["00005", "00000"] and dopo[-1][IN_VIAGGIO] == f"5.0|0@{INIZIO + 5}@|3@{INIZIO + 7}@"
    dopo = _sequenza(hass, freezer, [*base, ("lettura", 19.9, 0)])
    assert _scelte_lette(dopo) == ["00005", "00000"] and dopo[-1][IN_VIAGGIO] == f"5.0|0@{INIZIO + 5}@|3@{INIZIO + 7}@"
    # 15,0 s dopo: scaduta, la Velocità 0 è una scelta; il comando 3 (in dubbio, mandato 2 s dopo) resta
    dopo = _sequenza(hass, freezer, [*base, ("lettura", 20.0, 0)])
    assert _scelte_lette(dopo) == ["00005", "00000"] and dopo[-1][IN_VIAGGIO] == f"5.0|3@{INIZIO + 7}@"
    # il comando 3 era in viaggio alla scelta della Velocità 5 (10.3.14, C1-N5): in dubbio, spiega la sua velocità fino
    # a 8 secondi dall'invio (quattro scelte Q4, C1; prima fino alla latenza più 10 secondi), poi è una scelta
    # (quattro scelte Q6, Q6C-8: il tempo resta 5,0, come sopra: Velocità 5 presa per una scelta dall'App letta fra
    # l'invio del comando 3 e la sua lettura, Q5A-7; prima «7.9»)
    dopo = _sequenza(hass, freezer, [*base, ("lettura", 14.9, 3)])
    assert _scelte_lette(dopo) == ["00005"] and dopo[-1][IN_VIAGGIO] == "5.0"
    dopo = _sequenza(hass, freezer, [*base, ("lettura", 15.0, 3)])
    assert _scelte_lette(dopo) == ["00005", "00003"]
    dopo = _sequenza(hass, freezer, [*base, ("lettura", 21.9, 3)])
    assert _scelte_lette(dopo) == ["00005", "00003"] and dopo[-1][IN_VIAGGIO] == f"5.0|3@{INIZIO + 7}@"   # prima «5.0»
    dopo = _sequenza(hass, freezer, [*base, ("lettura", 22.0, 3)])
    assert _scelte_lette(dopo) == ["00005", "00003"]
    # un comando mandato dopo la scelta, non in dubbio, spiega la sua velocità fino a 20 s dall'invio
    dopo = _sequenza(hass, freezer, [*base, ("comando", 11.0, 4), ("lettura", 30.9, 4)])
    assert _scelte_lette(dopo) == ["00005"] and dopo[-1][IN_VIAGGIO] == "5.0"   # Q1 (F5): prima «19.9»
    # anche con 15 voci in dubbio il testo sta nei 255 caratteri dell'aiutante
    assert len("19.9" + f"|0@{INIZIO + 19.9}@" * 15) <= 255


async def test_coda_20_secondi_15_al_massimo_e_valori_strani(hass: HomeAssistant, freezer) -> None:
    """Restano solo comandi e tasti mandati da meno di 20 s, al massimo gli ultimi 15 (il testo sta nei 255 caratteri
    dell'aiutante); parti illeggibili scartate."""
    eventi = [("lettura", 0.0, 2)] + [("comando", 1.0 + i * 0.5, i % 8) for i in range(20)]
    dopo = _sequenza(hass, freezer, eventi)
    voci = dopo[-1][IN_VIAGGIO].split("|")[1:]
    assert len(voci) == 15 and voci[0] == f"5@{INIZIO + 3.5}" and voci[-1] == f"3@{INIZIO + 10.5}"
    assert len(f"19.9|{'|'.join(voci)}") <= 255
    # 24 s dopo l'invio il comando non è più in viaggio: la Velocità 3 è una scelta
    dopo = _sequenza(hass, freezer, [("lettura", 0.0, 2), ("comando", 1.0, 3), ("lettura", 25.0, 3)])
    assert _scelta(dopo[-1][SCELTA]) == ("00003", "lettura")
    assert dopo[-1][IN_VIAGGIO] == ""
    # testo con parti illeggibili (latenza, velocità fuori elenco, senza ora, ora illeggibile): scartate
    freezer.move_to(datetime.fromtimestamp(INIZIO + 25, timezone.utc))
    package, nativo = _Modo(hass, False), _Modo(hass, True)
    for modo in (package, nativo):
        modo.testi[IN_VIAGGIO] = f"x|9@{INIZIO}|3|4@abc|2@{INIZIO + 20}"
        modo.giro({"id": "comando", "event": Event("call_service", {"domain": "shell_command",
                                                                    "service": SERVIZI[1], "service_data": {}})})
    assert package.testi == nativo.testi
    assert package.testi[IN_VIAGGIO] == f"|2@{INIZIO + 20}|1@{INIZIO + 25}"


# ------------------------------------------------------------------------------------------------ automazione vera
async def _automazione_vera(hass: HomeAssistant, freezer, eventi: list[tuple]) -> list[str]:
    """Il Registro vero in Home Assistant (mode: queued): gli eventi nell'ordine, con l'orologio finto; restituisce
    l'Ultima Scelta di Velocità dell'Utente dopo ogni evento."""
    testi = {e.split(".", 1)[1]: {"initial": "", "max": 255} for e in TESTI}
    assert await async_setup_component(hass, "input_text", {"input_text": testi})
    hass.states.async_set(FASE, "0")
    assert await async_setup_component(hass, "automation", {"automation": [_registro()]})
    await hass.async_block_till_done()
    freezer.move_to(datetime.fromtimestamp(INIZIO, timezone.utc))
    scelte = []
    for tipo, secondi, velocita in eventi:
        freezer.move_to(datetime.fromtimestamp(INIZIO + secondi, timezone.utc))
        if tipo in ("comando", "tasto"):
            hass.bus.async_fire("call_service", {"domain": "shell_command", "service": SERVIZI[velocita],
                                                 "service_data": {}},
                                context=Context(user_id="utente" if tipo == "tasto" else None))
        else:
            hass.states.async_set(GREZZA, velocita if velocita == "unavailable" else _ventola(velocita))
        await hass.async_block_till_done()
        scelte.append(hass.states.get(SCELTA).state)
    return scelte


@pytest.mark.parametrize(("nome", "eventi", "attesa"), [
    ("B1-N4", B1_N4, ("00002", "scheda")),
    ("B1-N5 copia", B1_N5_COPIA, ("00002", "lettura")),  # quattro scelte Q4 (C1): prima «00001»
    ("B1-N5 copia lenta", B1_N5_COPIA_LENTA, ("00000", "lettura")),
    ("B1-N2 A", B1_N2_A, ("00004", "lettura")),   # quattro scelte Q6 (Q6C-9, Q5A-2): prima («00002», «scheda»)
    ("B1-N2 A entro 13 s", B1_N2_A_13S, ("00002", "scheda")),
    ("B1-N2 B", B1_N2_B, ("00006", "lettura")),
])
async def test_rilievo_automazione_vera(hass: HomeAssistant, freezer, nome: str, eventi: list[tuple],
                                        attesa: tuple[str, str]) -> None:
    """Le sequenze dei rilievi con l'automazione vera: stessa ultima scelta."""
    scelte = await _automazione_vera(hass, freezer, eventi)
    assert _scelta(scelte[-1]) == attesa, nome
    assert all(len(s) <= 255 for s in (hass.states.get(e).state for e in TESTI))


@pytest.mark.parametrize(("nome", "eventi", "attesa"), [
    ("copia in ritardo", COPIA_IN_RITARDO, ("00003", "lettura")),
    ("stesso decimo", STESSO_DECIMO, None),
    ("comando in viaggio", IN_VIAGGIO_LENTO, None),
    ("letture fallite dopo un comando", LETTURE_FALLITE_DOPO, None),
])
async def test_controllo_automazione_vera(hass: HomeAssistant, freezer, nome: str, eventi: list[tuple],
                                          attesa: tuple[str, str] | None) -> None:
    """Controlli con l'automazione vera (anche sulla 97ea01e)."""
    scelte = await _automazione_vera(hass, freezer, eventi)
    assert _scelta(scelte[-1]) == attesa, nome


# ------------------------------------------------------------------------------------------------ testi
def test_aiutante_nuovo_nelle_copie_gemelle() -> None:
    """L'aiutante nuovo come gli altri tre del Registro: riparte vuoto, 255 caratteri, escluso dal recorder, nello
    script, nella finestra della scheda «Pulisci cronologia» e nella memoria interna della nativa."""
    pkg = _package()
    aiutante = pkg["input_text"]["vmc_master_comandi_in_viaggio"]
    assert aiutante["initial"] == "" and aiutante["max"] == 255
    assert aiutante["name"] == "Comandi di Velocità in Viaggio verso la VMC"
    assert IN_VIAGGIO in pkg["recorder"]["exclude"]["entities"]
    pulizia = next(s for s in pkg["script"].values() if s.get("alias") == "VMC Master - Pulisci cronologia Entità")
    assert IN_VIAGGIO in pulizia["sequence"][0]["data"]["entity_id"]
    scheda = (PKG / "vmc_master_scheda_manuale_interfaccia.txt").read_text(encoding="utf-8")
    elenco = scheda[scheda.index("{%- set elenco = ["):]
    assert f"'{IN_VIAGGIO}'" in elenco[: elenco.index("] -%}")]
    assert "input_text.comandi_in_viaggio" in INTERNI
    assert IMPOSTAZIONI["input_text.comandi_in_viaggio"]["initial"] == ""


def test_descrizione_e_passi_dicono_la_regola() -> None:
    """La descrizione e i nomi dei passi del Registro dicono la regola nuova; niente più «negli ultimi 20 secondi»
    come finestra di un comando già eseguito."""
    registro = _registro()
    descrizione = " ".join(registro["description"].split())
    assert "tiene in ordine, per 20 secondi, i comandi e i tasti ancora in viaggio verso la VMC" in descrizione
    # quattro scelte Q4 (C1): con la copia che è l'ultimo comando dell'automazione della sua velocità da almeno 8 secondi
    # e la regola degli 8 secondi per l'ultimo comando dell'automazione in dubbio
    assert ("quelli in testa con la velocità letta prima sono eseguiti senza cambiare la velocità se mandati da almeno il "
            "tempo impiegato dalla VMC per l'ultimo comando eseguito (se noto) più 1 secondo (l'ultimo comando "
            "dell'automazione della sua velocità da almeno 8 secondi, per lo stesso motivo detto qui sotto), altrimenti "
            "restano in viaggio solo fino a quel tempo più 10 secondi") in descrizione
    assert ("salvo l'ultimo comando dell'automazione della sua velocità (quel tempo può essere troppo corto, misurato su "
            "una scelta dall'App uguale a un comando in viaggio e letta prima del suo arrivo: vale la regola degli 8 "
            "secondi del tempo non noto)") in descrizione
    assert "il primo con quella velocità e quelli mandati prima sono eseguiti" in descrizione
    assert "nello stesso decimo di secondo dell'invio" in descrizione
    assert "più 1 secondo" in descrizione
    assert "non conta un comando seguito da un altro che la VMC ha già eseguito" not in descrizione
    passi = " ".join(" ".join(a.get("alias", "").split()) for a in registro["actions"])
    # quattro scelte Q6 (FG-b): il passo con «choose» (prima c'è il ramo nuovo della scelta di prima riscritta)
    scelta = " ".join(next(a for a in registro["actions"] if "choose" in a)["choose"][2]["alias"].split())
    assert scelta.startswith("Velocità letta cambiata senza un comando dell'automazione o un tasto della finestra "
                             "Telecomando in viaggio con quella velocità")
    assert "negli ultimi 20 secondi" not in scelta
    assert "mandato da meno di 20 secondi e non ancora eseguito" in scelta
    # 10.3.14 (C1-N5): dopo una lettura valida anche gli altri comandi e tasti in viaggio restano solo fino a latenza + 10 s
    assert ("quelli più recenti, e dopo una lettura valida anche gli altri, restano in viaggio solo fino a quel tempo "
            "più 10 secondi") in passi
    assert ("se la velocità letta prima era una lettura valida, anche gli altri comandi e tasti in viaggio restano in "
            "viaggio solo fino a quel tempo più 10 secondi (la VMC può averli già eseguiti prima della scelta)") in descrizione
    assert "in viaggio verso la VMC, dopo quelli mandati prima" in passi
    assert "il primo comando o tasto in viaggio con quella velocità e quelli mandati prima sono eseguiti" in passi
    assert "eseguito" not in registro["variables"] and "scelta" not in registro["variables"]
