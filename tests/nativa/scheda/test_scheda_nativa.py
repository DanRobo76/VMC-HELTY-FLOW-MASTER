"""La scheda «VMC Master» tradotta ai nomi delle entità native (fase 4).

- la scheda tradotta, l'elenco delle modifiche e i totali sono quelli che scrive oggi il
  traduttore (con ``VMC_RIGENERA=1`` il test li riscrive);
- ogni entità della scheda tradotta esiste domani, nessuna voce interna o tolta resta, ogni
  entità di oggi che la scheda usava ha il suo nome di domani; le righe delle voci tolte
  (b46: il campo «Cambia IP VMC») escono intere;
- ogni azione chiama un servizio che Home Assistant ha per il dominio delle sue entità, con
  dati che lo schema del servizio accetta;
- oltre a nomi, servizi, righe dei timer (con il loro colore), condizioni dei timer, voci
  dell'elenco, chiavi dei tipi, ramo delle entità escluse dal Recorder e testi aggiornati
  (``TESTI``) non cambia niente (seconda traduzione indipendente, sulla struttura); i testi
  aggiornati cambiano solo le loro righe e nessun testo parla più del package, degli
  aiutanti, delle automazioni, degli script, delle esclusioni dal Recorder o dei tempi di
  attesa modificabili; i link vanno al repository nuovo (VMC-HELTY-FLOW-MASTER);
- con gli stati di oggi e quelli delle entità native nella stessa situazione ogni condizione
  della scheda dà lo stesso risultato e ogni modello Jinja lo stesso testo, a parte i testi
  aggiornati e i sottomenu (tranne l'elenco di «Pulisci cronologia», che perde le voci
  interne);
- i sottomenu del Pannello Informazioni (10.1.0, ultimo passo, ``SOTTOMENU``) sono soltanto
  inseriti: tolti i pezzi inseriti (righe di titolo, fine dei sottomenu e del gruppo, chiusura
  e riapertura dei riquadri) resta, byte per byte, la scheda tradotta senza sottomenu; ogni
  voce resta HTML ben annidato, ogni titolo viene dal testo della sua voce;
- il Segnale Luminoso (10.3.0): il settimo pulsante del piè di pagina di Opzioni e la finestra
  «Opzioni - Segnale Luminoso» dopo quella dell'audio (``BLOCCHI_NUOVI``), le 10 entità
  nell'elenco di «Pulisci cronologia» (``ELENCO_NUOVE``), le spie della voce 16, il riquadro
  del 7° Profilo e la voce 23 del Pannello Informazioni (``AGGIUNTE``, soltanto inseriti),
  con nomi, valori e colori di ``nativa/segnale.py``.
"""

from __future__ import annotations

import difflib
import html
import html.parser
import json
import os
import re
import shutil
import subprocess
from collections import Counter
from collections.abc import Mapping
from datetime import datetime
from pathlib import Path
from typing import Any

import pytest
import yaml
from homeassistant.core import HomeAssistant
from homeassistant.helpers.template import Template
from homeassistant.setup import async_setup_component

from custom_components.vmc_master.nativa import segnale
from custom_components.vmc_master.nativa.entita import nome_visibile
from custom_components.vmc_master.nativa.tabelle import IMPOSTAZIONI
from custom_components.vmc_master.trasforma import adatta_link_repository, per_vmc

from . import nativi
from .traduci_scheda import (
    AGGIUNTE,
    BLOCCHI_NUOVI,
    CHIAVI_TIPI,
    CICLO_ELENCO,
    CICLO_ID_DI_ADESSO,
    COMANDO,
    COMMENTI,
    CONTO_ALLA_ROVESCIA,
    ELENCO_NUOVE,
    ENTITA_ELENCO_NUOVE,
    ENTITA_NUOVE,
    ENTITA_RIGHE_NUOVE,
    ENTITA_SEGNALE,
    IMMAGINI,
    IMMAGINI_DI_PRIMA,
    PEZZO_SOTTOMENU,
    PREMI,
    PROFILI,
    QUANDO_SEGNALE,
    RAMO_ESCLUSE,
    RIGA_CONTO,
    RIGHE_NUOVE,
    SEGNALE,
    SERVIZI,
    SOTTOMENU,
    SOTTOMENU_NUOVI,
    TESTI,
    Aggiunta,
    BloccoNuovo,
    Commento,
    Mappa,
    Modifica,
    NonTraducibile,
    Sottomenu,
    Testo,
    colori_segnale,
    file_generati,
    inserisci_sottomenu,
    mappa_fase_1,
    modello_testo,
    scheda_master,
    togli_sottomenu,
    tolte_fase_1,
    traduci,
)

JS = (
    Path(__file__).resolve().parents[3]
    / "custom_components/vmc_master/frontend/vmc-master-card.js"
)
DOMINI_DI_DOMANI = (
    "binary_sensor",
    "button",
    "number",
    "select",
    "sensor",
    "switch",
    "text",
    "time",
)
SOLO_DI_OGGI = (
    "automation",
    "input_boolean",
    "input_datetime",
    "input_number",
    "input_select",
    "input_text",
    "script",
    COMANDO,
    "timer",
)
_NOME = re.compile(r"(?<![A-Za-z0-9_.])([a-z_]+)\.([a-z0-9_]*)")
# Domini che il frontend accende e spegne con un tocco (const.ts, DOMAINS_TOGGLE)
DOMINI_TOGGLE = {
    "fan",
    "input_boolean",
    "light",
    "switch",
    "group",
    "automation",
    "humidifier",
    "valve",
}
SERVIZI_DI_DOMANI = {*SERVIZI.values(), PREMI}


@pytest.fixture(scope="module")
def traduzione():
    return traduci()


@pytest.fixture(scope="module")
def senza_sottomenu():
    """La scheda tradotta senza il passo dei sottomenu del Pannello Informazioni."""
    return traduci(sottomenu=())


@pytest.fixture(scope="module")
def schede(traduzione):
    """(scheda di oggi, scheda tradotta) come configurazioni."""
    return yaml.safe_load(scheda_master()), yaml.safe_load(traduzione.testo)


# I sottomenu dei testi di prima (senza quelli dei testi aggiunti, 10.3)
SOTTOMENU_DI_PRIMA = tuple(s for s in SOTTOMENU if s not in SOTTOMENU_NUOVI)


@pytest.fixture(scope="module")
def senza_aggiunte():
    """La scheda tradotta senza i testi aggiunti (10.3) né i loro sottomenu."""
    return traduci(aggiunte=(), sottomenu=SOTTOMENU_DI_PRIMA)


def _stringhe(config: Any):
    if isinstance(config, Mapping):
        for valore in config.values():
            yield from _stringhe(valore)
    elif isinstance(config, list):
        for valore in config:
            yield from _stringhe(valore)
    elif isinstance(config, str):
        yield config


# I testi aggiornati cercati nei testi già letti (YAML o modelli): fra due parole uno o più
# spazi o a capo (anche fra due capoversi, «\n» nel testo)
_TESTI = [
    (re.compile(r"\s+".join(re.escape(p) for p in t.prima.split())), t) for t in TESTI
]
# Il sensore che oggi la scheda legge per le entità escluse dal Recorder: domani la scheda
# non lo legge più (nessuna entità è esclusa dal Recorder, vedi «esclusioni»); dalla 10.3.12
# è una voce dell'elenco di «Pulisci cronologia», come le altre entità della VMC
SENSORE_ESCLUSE = "sensor.vmc_master_entita_escluse_recorder"


def _testi_nuovi(testo: str, trovati: Counter[str] | None = None) -> str:
    """Il testo con i testi aggiornati (conta in ``trovati`` quelli trovati)."""
    for modello, t in _TESTI:
        testo, quanti = modello.subn(lambda _t, dopo=t.dopo: dopo, testo)
        if trovati is not None:
            trovati[t.prima] += quanti
    return testo


def _nomi(config: Any, domini) -> Counter[str]:
    """Nomi «dominio.oggetto» (interi o pezzi) dei ``domini`` nei testi della scheda."""
    return Counter(
        t.group(0)
        for s in _stringhe(config)
        for t in _NOME.finditer(s)
        if t.group(1) in domini
    )


# ------------------------------------------------------------------ file generati
def test_scheda_tradotta_aggiornata(traduzione) -> None:
    """Scheda tradotta, modifiche e totali sono quelli che scrive oggi il traduttore."""
    vecchi = []
    for percorso, testo in file_generati(traduzione):
        if os.environ.get("VMC_RIGENERA"):
            percorso.write_text(testo, encoding="utf-8", newline="")
        attuale = (
            percorso.read_text(encoding="utf-8", newline="")
            if percorso.exists()
            else None
        )
        if attuale != testo:
            vecchi.append(percorso.name)
    assert not vecchi, f"da rigenerare (VMC_RIGENERA=1): {vecchi}"


def test_scheda_tradotta_per_ogni_vmc(traduzione) -> None:
    """La scheda tradotta passa da per_vmc come quella di oggi: per la Master non cambia
    (le sezioni Clona e Installa non ci sono più), per un'altra VMC cambiano nome e IP."""
    assert per_vmc(traduzione.testo, "master", "192.168.1.160") == traduzione.testo
    sala = yaml.safe_load(
        adatta_link_repository(per_vmc(traduzione.testo, "sala", "192.168.1.161"))
    )
    nomi = _nomi(sala, DOMINI_DI_DOMANI + SOLO_DI_OGGI)
    assert not [n for n in nomi if "vmc_master" in n]
    interi = {n for n in nomi if not n.endswith("_")} - SERVIZI_DI_DOMANI
    assert interi <= nativi.insieme_nativo("sala")


def test_conteggi_delle_modifiche(traduzione) -> None:
    """Numero esatto di modifiche per tipo (vedi modifiche_scheda_totali.txt); i sottomenu a
    parte (test_sottomenu_per_voce)."""
    per_tipo = Counter(m.tipo for m in traduzione.modifiche if m.tipo != "sottomenu")
    assert per_tipo == {
        "nome": 1924,  # 10.3.15 (punto 9): + la Spia del Congelamento e del Δ Temp. nella previsione di fine allerta delle 2 schede
        "elenco": 128,  # quattro scelte Q4 (U1): + l'avvio dell'Umidità partita in moto (interna); quattro scelte Q2 (D2): + l'evento allo scadere di un'attesa dell'automazione (interna); 10.3.7: + i contesti delle ultime corse della finestra Opzioni (interna); 10.3.12: + la data dei totali dell'aria scambiata (interna); 10.3.13: + i comandi in viaggio verso la VMC (interna); tre scelte T2 (r2): + la scelta di velocità dell'utente di prima (interna)
        "servizio": 66,
        "condizione timer": 62,
        "riga conto alla rovescia": 39,
        "colore riga conto alla rovescia": 39,
        "comando": 23,
        # 10.3.1: + la finestra «Timer Lettura Dati VMC»; 10.3.2: + le 3 notifiche della Nota
        # Entità Scelte non Disponibili (solo con Invio Notifica acceso e la VMC ON-Line);
        # 10.3.5: + i 5 testi della voce 22 con il LED verde e il LED viola (2 frasi, 3 righe
        # della tabella dei colori) e i 10 «?v=» nuovi delle 7 gif con il LED nuovo (8: la gif
        # ferma_off_line c'è 2 volte), dell'immagine della voce 22 (2, link e immagine) e
        # dell'anteprima del video (1); 10.3.7: + il «Quando» della riga viola della tabella
        # dei colori della voce 22 (anche il Comando non eseguito nel Calendario); 10.3.8: + il
        # riquadro di conferma di «Pulisci cronologia Entità» e la voce 20, con i valori
        # orari dei due totali dell'aria scambiata; 10.3.11: + «Azzurro» nella riga dell'Umidità
        # della tabella dei colori della voce 22, i 3 giorni per difetto del riquadro «Rischio
        # Muffa: Status Medie» e l'esempio dell'85° giorno della voce 19; 10.3.12: + i 75
        # indirizzi delle immagini (VMC-HELTY-FLOW-MASTER), i 5 testi del Black-Out e della
        # finestra Telecomando della voce 17 (CORREZIONI_10312), la Nota VMC di nuovo ON-Line
        # della voce 1, i 2 titoli «Finestra Telecomando.» delle voci 2 e 3 e la «Zona Notte»
        # della voce 8; 10.3.13 (B1-X4): + i 5 testi della voce 17 sulla velocità dell'allerta
        # scelta nell'attesa della fine allerta (Δ Temp., 2; Inquinanti, Lim. Δ PdR, Umidità)
        # della voce 8; 10.3.13: + il Black-Out a fine Fascia con Inquinanti della voce 17
        # senza la Velocità 1 (CORREZIONI_10313); 10.3.14 (classe di N-C4-1): + le 8 righe
        # «[NON CALCOLABILE] O NON DISPONIBILE» delle allerte Lim. Δ PdR e la condizione del Msg 24;
        # 10.3.15: + il «comando dell'automazione ancora in viaggio» della voce 17 (punto 3 del
        # Foglio Logiche del 16-12-2026, A27 N.B.), tradotto in «comando dell'integrazione»; tre scelte (QC11,
        # Foglio del 25-12-2026): + «uguale a quella di un comando dell'automazione mandato prima di un'altra scelta»
        "testo": 200,
        "riga tolta": 27,
        "esclusioni": 20,
        # 10.3.15 (punto 9): + 22 nella previsione di fine allerta delle schede Congelamento e Δ Temp.
        # (gli orari e le Spie delle Fasce di oggi e dei giorni prima: da 8 a 20 input_datetime, da 4 a 14 input_boolean)
        "frammento": 34,
        # 10.3: le 10 entità del Segnale Luminoso; 10.3.12: + le 2 scelte della voce delle
        # Notifiche Audio, «Entità escluse dal Recorder» e 13 pulsanti (379 entità)
        "voce nuova": 26,
        "aggiunta": 6,
        "chiave tipi": 5,
        "intestazione": 2,
        "riga nuova": 2,
        "blocco nuovo": 2,
        # 10.3.13 (audit della 10.3.12, B4-N1): il ciclo dell'elenco del riquadro di conferma
        # di «Pulisci cronologia» con gli entity_id di adesso
        "id di adesso": 1,
    }
    # 10.3.7: + 1 testo (Segnale Luminoso) e + 1 voce dell'elenco (ultime aperture di
    # Opzioni); 10.3.8: + 2 testi (valori orari dei due totali); 10.3.11: + 5 testi («Azzurro»,
    # i 3 giorni per difetto dello Status Medie, l'esempio dell'85° giorno); 10.3.12: + 84 testi
    # (75 indirizzi delle immagini e 9 testi delle voci 1, 2, 3, 8 e 17) e + 16 voci nuove
    # (riquadro di conferma di «Pulisci cronologia Entità» e voce delle Notifiche Audio); + 1 voce
    # dell'elenco (la data dei totali dell'aria scambiata, interna); 10.3.13: + 1 voce dell'elenco
    # (i comandi e i tasti in viaggio verso la VMC del Registro Comandi e Scelte, interna); + 1 (id di adesso, B4-N1)
    # e + 5 testi della voce 17 (B1-X4)
    # (i comandi e i tasti in viaggio verso la VMC del Registro Comandi e Scelte, interna); + 1 (id di adesso, B4-N1);
    # + 1 testo della voce 17 (Black-Out a fine Fascia con Inquinanti senza la Velocità 1, B2-N2);
    # 10.3.14: + 9 testi (Verifica Lim. Δ PdR «Non disponibile»: 8 testi delle allerte e il Msg 24);
    # 10.3.15: + 1 testo della voce 17 (il «comando dell'automazione ancora in viaggio», punto 3 del
    # Foglio Logiche del 16-12-2026)
    # 10.3.14: + 9 testi (Verifica Lim. Δ PdR «Non disponibile»: 8 testi delle allerte e il Msg 24)
    # 10.3.15 (punto 9): + 2 nomi e + 22 frammenti della previsione di fine allerta del Congelamento e del Δ Temp.
    assert sum(per_tipo.values()) == 2606  # quattro scelte Q4 (U1): + 1 voce dell'elenco (l'avvio dell'Umidità partita in moto, interna); quattro scelte Q2 (D2): + 1 voce dell'elenco (l'evento allo scadere di un'attesa dell'automazione, interna); 10.3.15 unione: 2577 + 1 (punto 3) + 24 (punto 9); tre scelte T2 (r2): + 1 voce dell'elenco (la scelta di velocità dell'utente di prima, interna); tre scelte (foglio, QC11): + 1 testo della voce 17


# ------------------------------------------------------------------------ i testi
# Parole dei testi della scheda che domani non sono più vere: il package e i suoi file, i
# domini degli aiutanti, le automazioni e gli script (domani c'è l'integrazione, con spie,
# interruttori e pulsanti), le esclusioni dal Recorder, il ricaricamento dello YAML, i tempi
# di attesa (e le spie) da non modificare e riportati ai valori originali (domani nessuno li
# può modificare), il repository di prima (domani VMC-HELTY-FLOW-MASTER).
TESTI_NON_PIU_VERI = {
    "package": re.compile(r"\b[Pp]ackage\b"),
    "file vmc_master.yaml": re.compile(r"vmc_master\.yaml"),
    "dominio di un aiutante": re.compile(
        r"\(input_(?:boolean|datetime|number|select|text)\)"
    ),
    "booleane": re.compile(r"\bBooleans?\b|[Vv]ariabili [Bb]ooleane"),
    "scan_interval": re.compile(r"scan_interval"),
    "automazione": re.compile(r"\b[Aa]utomazion[ei]\b"),
    "script": re.compile(r"\b[Ss]cript\b(?!\.)"),
    "ricarica dello YAML": re.compile(r"Strumenti → YAML"),
    "esclusioni dal Recorder": re.compile(
        r"sezione «recorder»|vmc_master_backup|non registrano storico"
    ),
    "entità escluse dal Recorder": re.compile(
        r"escluse dal Recorder|entita_escluse_recorder"
    ),
    "da non modificare": re.compile(
        r"non vanno modificat|[Vv]alori\s+[Oo]riginali|li riporta comunque"
    ),
    "repository di prima": re.compile(
        r"VMC-HELTY-FLOW-MARKETPLACE|github\.com/DanRobo76/VMC-HELTY-FLOW(?![-\w])"
    ),
}
# Restano, perché domani non si vedono: le etichette dei tipi «automation» e «script» del
# modello di «Pulisci cronologia» (domani nell'elenco non ci sono automazioni né script) e
# (10.3.12) la voce dell'elenco con l'entity_id di «Entità escluse dal Recorder»
TESTI_AMMESSI = (
    "'automation': 'Automazioni'",
    "'script': 'Script'",
    "'sensor.vmc_master_entita_escluse_recorder'",
)


def _testi_non_piu_veri(config: Any) -> Counter[str]:
    trovati: Counter[str] = Counter()
    for testo in _stringhe(config):
        for ammesso in TESTI_AMMESSI:
            testo = testo.replace(ammesso, "")
        for nome, modello in TESTI_NON_PIU_VERI.items():
            trovati[nome] += len(modello.findall(testo))
    return +trovati


def test_nessun_testo_non_piu_vero(schede) -> None:
    """Nessun testo della scheda tradotta parla ancora del package, dei suoi file, degli
    aiutanti, delle automazioni, degli script, delle esclusioni dal Recorder, dei tempi di
    attesa da non modificare o del repository di prima."""
    oggi, domani = schede
    assert _testi_non_piu_veri(oggi) == {
        "package": 19,
        # 10.3.15: + il «comando dell'automazione ancora in viaggio» della voce 17 (punto 3 del
        # Foglio Logiche del 16-12-2026), che la scheda tradotta dice «dell'integrazione»; tre scelte (QC11, Foglio
        # del 25-12-2026): + «un comando dell'automazione mandato prima di un'altra scelta dall'App»
        "automazione": 19,
        "script": 10,
        "da non modificare": 7,
        "dominio di un aiutante": 6,
        "booleane": 4,
        "esclusioni dal Recorder": 4,
        "file vmc_master.yaml": 3,
        "entità escluse dal Recorder": 2,
        "repository di prima": 2,
        "scan_interval": 1,
        "ricarica dello YAML": 1,
    }
    assert _testi_non_piu_veri(domani) == {}


# Il repository di prima, cercato anche nei commenti dell'intestazione del file
_REPOSITORY_DI_PRIMA = TESTI_NON_PIU_VERI["repository di prima"]


def _intestazione(testo: str) -> list[str]:
    """Le righe di commento prima della scheda."""
    righe = testo.split("\r\n")
    return righe[: next(i for i, r in enumerate(righe) if not r.startswith("#"))]


def test_nota_a27_scelte_di_seguito(traduzione) -> None:
    """Nota A27 del Foglio Logiche del 31-12-2026 (approvata da Vuby il 28-12-2026, solo la prima
    frase il 29-12-2026): la voce 17 della scheda tradotta la ha come la scheda di oggi, una volta,
    in fondo al cambio manuale (stesso testo: nessuna parola da tradurre)."""
    nota = (
        "Non c'è un limite alle velocità scelte di seguito dalla finestra Telecomando, dall'App Air "
        "Guard o dal telecomando della VMC: vale sempre l'ultima scelta, con le regole sopra."
    )
    fine = f"può restare la scelta o essere rimandata la scelta di prima. {nota}<br>"
    for testo in (scheda_master(), traduzione.testo):
        assert testo.count(nota) == 1
        assert testo.count(fine) == 1


def test_link_al_repository_nuovo(traduzione) -> None:
    """Nel file della scheda tradotta, commenti compresi, ogni link al repository
    dell'integrazione va a VMC-HELTY-FLOW-MASTER (il proprietario rinomina
    VMC-HELTY-FLOW-MARKETPLACE): copyright dell'intestazione, pagina del Marketplace e
    GitHub in Informazioni. 10.3.12 (O1): anche i 75 indirizzi delle immagini, con gli stessi
    percorsi e gli stessi «?v=» (mai spostare file: le schede installate puntano a percorsi
    fissi; il repository della beta è archiviato). L'intestazione resta una cornice di «#» larga
    uguale; dalla 9.0.0b46 cambia anche la versione della scheda nativa (riga 3)."""
    oggi, domani = scheda_master(), traduzione.testo
    assert len(_REPOSITORY_DI_PRIMA.findall(oggi)) == 3
    assert _REPOSITORY_DI_PRIMA.findall(domani) == []
    assert domani.count("VMC-HELTY-FLOW-MASTER") == 3 + 75
    assert oggi.count(IMMAGINI_DI_PRIMA) == domani.count(IMMAGINI) == 75
    assert domani.count(IMMAGINI_DI_PRIMA) == oggi.count(IMMAGINI) == 0
    assert oggi.replace(IMMAGINI_DI_PRIMA, IMMAGINI).count(IMMAGINI) == 75
    righe_oggi, righe_domani = _intestazione(oggi), _intestazione(domani)
    assert len(righe_oggi) == len(righe_domani) == 39
    assert [len(r) for r in righe_domani] == [len(r) for r in righe_oggi]
    assert [i for i, (a, b) in enumerate(zip(righe_oggi, righe_domani)) if a != b] == [
        2,
        10,
    ]
    assert "RELEASE [VER. 10.3.16]" in righe_domani[2]
    assert righe_domani[10].startswith(
        f"# Copyright © 2023-2026 Ing. Danilo Robotti {COMMENTI[0].dopo} "
    )


# --------------------------------------------------------------------- le tabelle
def test_tabelle_della_fase_1() -> None:
    """Le due tabelle della fase 1 coincidono; 219 voci su 330 (aiutanti e script) restano
    entità, 109 diventano interne (10.3.7: +1, i contesti delle ultime corse della finestra
    Opzioni; 10.3.12: +1, la data dei totali dell'aria scambiata; 10.3.13: +1, i comandi in
    viaggio verso la VMC; tre scelte T2 (r2): +1, la scelta di velocità dell'utente di prima) e 2 sono tolte; i 16 comandi di shell: 12 pulsanti, 3
    interni e 1 tolto; 13 delle 14 automazioni diventano il motore, 1 è tolta; 1 sensore è
    tolto (b46: il campo «Cambia IP VMC» e chi lo serve)."""
    mappa, tolte = mappa_fase_1(), tolte_fase_1()
    tipi = Counter()
    for oggi, domani in mappa.items():
        dominio = oggi.split(".", 1)[0]
        stato = "tolta" if oggi in tolte else "entità" if domani else "interna"
        if domani is None:
            assert stato != "entità"
        if dominio in ("sensor", "binary_sensor"):
            assert domani == oggi or stato == "tolta"
            tipi[("sensore", stato)] += stato == "tolta"
            continue
        gruppo = (
            "comando"
            if dominio == COMANDO
            else "automazione"
            if dominio == "automation"
            else "voce"
        )
        tipi[(gruppo, stato)] += 1
        if domani is not None:
            assert domani.split(".", 1)[1] == oggi.split(".", 1)[1], oggi
    assert +tipi == {
        ("voce", "entità"): 219,
        ("voce", "interna"): 111,  # quattro scelte Q4 (U1): + l'avvio dell'Umidità partita in moto; quattro scelte Q2 (D2): + l'evento allo scadere di un'attesa dell'automazione
        ("voce", "tolta"): 2,
        ("comando", "entità"): 12,
        ("comando", "interna"): 3,
        ("comando", "tolta"): 1,
        ("automazione", "interna"): 13,
        ("automazione", "tolta"): 1,
        ("sensore", "tolta"): 1,
    }
    assert tolte == {
        "automation.vmc_master_cambio_ip_vmc_riavvio_di_h_a",
        "input_text.vmc_master_ip_insert",
        "input_text.vmc_master_ip_insert_esito",
        "sensor.vmc_master_verifica_ip_inserito",
        "shell_command.vmc_master_aggiorna_indirizzo_ip",
    }


# ----------------------------------------------------------- entità della scheda
def test_entita_della_scheda_tradotta_esistono(schede) -> None:
    """Ogni nome della scheda tradotta è un'entità nativa (o l'inizio di entità native dello
    stesso dominio); nessun nome di oggi e nessuna voce interna restano."""
    _oggi, domani = schede
    nativo = nativi.insieme_nativo()
    nomi = _nomi(domani, DOMINI_DI_DOMANI + SOLO_DI_OGGI)
    assert not [n for n in nomi if n.split(".", 1)[0] in SOLO_DI_OGGI]
    assert not set(nomi) & nativi.interne()
    interi = {n for n in nomi if n in nativo}
    pezzi = set(nomi) - interi - SERVIZI_DI_DOMANI
    for pezzo in pezzi:
        assert [e for e in nativo if e.startswith(pezzo)], pezzo
    assert pezzi == {
        "binary_sensor.vmc_master_spia_calendario_",
        "time.vmc_master_accensione_",
        "time.vmc_master_spegnimento_",
        "sensor.vmc_",
        "sensor.vmc_master_",
    }
    # 379 entità native diverse, tutte: 136 sensori della fase 2, 231 di aiutanti, script e
    # comandi (10.3.12: anche il sensore delle entità escluse dal Recorder, nell'elenco di
    # «Pulisci cronologia»), «Seleziona Voce Notifiche Audio» (10.1), «Seleziona Nome Voce»
    # (10.2) e le 10 entità del Segnale Luminoso (10.3), che ci sono solo domani
    assert len(interi) == 379
    assert set(ENTITA_NUOVE) <= interi
    assert len(ENTITA_SEGNALE) == len(set(ENTITA_SEGNALE)) == 10
    assert SENSORE_ESCLUSE in nativo and SENSORE_ESCLUSE in interi
    assert Counter(e.split(".", 1)[0] for e in interi) == {
        "sensor": 159,
        "binary_sensor": 92,
        "switch": 39,
        "time": 32,
        "button": 27,
        "select": 18,
        "number": 11,
        "text": 1,
    }


def test_nessuna_entita_persa(schede) -> None:
    """Ogni entità che la scheda di oggi usa fuori dall'elenco di «Pulisci cronologia» è
    usata, con il nome di domani, dalla scheda tradotta, e viceversa; tranne le entità
    che ci sono solo domani (``ENTITA_NUOVE``). Il sensore delle entità escluse dal Recorder,
    che oggi leggeva solo il ramo tolto («esclusioni»), dalla 10.3.12 è una voce dell'elenco."""
    oggi, domani = schede
    mappa = mappa_fase_1()
    nomi_oggi = {
        n for n in _nomi(oggi, SOLO_DI_OGGI + ("sensor", "binary_sensor")) if n in mappa
    }
    assert mappa["input_select.vmc_master_entita_escluse_recorder"] == SENSORE_ESCLUSE
    attesi = {mappa[n] for n in nomi_oggi if mappa[n] is not None}
    assert SENSORE_ESCLUSE in attesi
    trovati = {
        n for n in _nomi(domani, DOMINI_DI_DOMANI) if n in nativi.insieme_nativo()
    }
    assert trovati == attesi | set(ENTITA_NUOVE)
    assert (
        len(nomi_oggi - set(SERVIZI)) == 495 - 0
    )  # come le righe di traduzione_scheda.csv (tre scelte T2, r2: + la scelta di velocità dell'utente di prima; quattro scelte Q2, D2: + l'evento allo scadere di un'attesa dell'automazione; quattro scelte Q4, U1: + l'avvio dell'Umidità partita in moto)
    assert {n for n in nomi_oggi if mappa[n] is None} == nativi.interne() - {
        e for e in nativi.interne() if e.startswith(COMANDO)
    }


# ----------------------------------------------------------------------- servizi
def _azioni(config: Any):
    if isinstance(config, Mapping):
        if "perform_action" in config or "service" in config:
            yield config
        for valore in config.values():
            yield from _azioni(valore)
    elif isinstance(config, list):
        for valore in config:
            yield from _azioni(valore)


def _bersagli(azione: Mapping[str, Any]) -> list[str]:
    bersagli = []
    for chiave in ("target", "data"):
        valore = (azione.get(chiave) or {}).get("entity_id")
        if valore:
            bersagli += valore if isinstance(valore, list) else [valore]
    return bersagli


async def test_servizi_delle_azioni_esistono(hass: HomeAssistant, schede) -> None:
    """Ogni azione della scheda tradotta chiama un servizio di Home Assistant del dominio di
    tutte le sue entità, e lo schema del servizio accetta bersaglio e dati."""
    assert await async_setup_component(hass, "homeassistant", {})
    for dominio in ("switch", "button", "number", "select", "text", "time"):
        assert await async_setup_component(hass, dominio, {})
    _oggi, domani = schede
    nativo = nativi.insieme_nativo()
    conteggio = Counter()
    for azione in _azioni(domani):
        assert "service" not in azione
        dominio, servizio = azione["perform_action"].split(".", 1)
        assert hass.services.has_service(dominio, servizio), azione["perform_action"]
        bersagli = _bersagli(azione)
        assert bersagli and all(
            b in nativo and b.split(".", 1)[0] == dominio for b in bersagli
        ), azione
        schema = hass.services.async_services_for_domain(dominio)[servizio].schema
        schema({**(azione.get("data") or {}), **(azione.get("target") or {})})
        conteggio[azione["perform_action"]] += 1
    # 10.3: 2 «button.press» in più, Prova e Profilo del Segnale Luminoso
    assert conteggio == {
        "switch.toggle": 48,
        "button.press": 41,
        "switch.turn_on": 1,
        "switch.turn_off": 1,
    }


def _senza_azione(config: Any, dentro_pulsanti: bool = False):
    """Schede e righe con un'entità e senza tap_action (tocco predefinito del frontend)."""
    if isinstance(config, Mapping):
        tipo = config.get("type")
        if (
            isinstance(config.get("entity"), str)
            and "tap_action" not in config
            and (tipo == "button" or dentro_pulsanti)
        ):
            yield config["entity"]
        for chiave, valore in config.items():
            yield from _senza_azione(valore, tipo == "buttons" and chiave == "entities")
    elif isinstance(config, list):
        for valore in config:
            yield from _senza_azione(valore, dentro_pulsanti)


def test_tocco_predefinito_uguale(schede) -> None:
    """Pulsanti senza tap_action: il tocco predefinito (accendi/spegni o informazioni) dipende
    dal dominio; ogni entità di domani fa la stessa cosa di quella di oggi. Il pulsante nuovo
    della finestra del Segnale Luminoso (10.3) è un interruttore, come quello dell'audio."""
    oggi, domani = schede
    mappa = mappa_fase_1()
    prima, tutti = list(_senza_azione(oggi)), list(_senza_azione(domani))
    dopo = [e for e in tutti if e not in ENTITA_NUOVE]
    assert [e for e in tutti if e in ENTITA_NUOVE] == [SEGNALE[segnale.OGGETTO_FINESTRA]]
    assert [mappa.get(e, e) for e in prima] == dopo
    # 156 pulsanti, tutti di input_boolean che domani sono switch (tocco: accendi/spegni)
    assert Counter(e.split(".", 1)[0] for e in dopo) == {"switch": 156}
    for vecchia, nuova in zip(prima, dopo, strict=True):
        assert (vecchia.split(".", 1)[0] in DOMINI_TOGGLE) == (
            nuova.split(".", 1)[0] in DOMINI_TOGGLE
        )


# ---------------------------------------------- nient'altro cambia (seconda traduzione)
def _riga_tolta(config: Any, tolte: frozenset[str]) -> bool:
    """La riga di una voce tolta o una riga ``conditional`` con una condizione su una voce
    tolta (escono intere dalla scheda tradotta)."""
    if not isinstance(config, Mapping):
        return False
    if config.get("entity") in tolte:
        return True
    return config.get("type") == "conditional" and any(
        _riga_tolta(c, tolte) for c in config.get("conditions") or []
    )


def _traduci_struttura(config: Any, mappa: Mappa) -> Any:
    """La stessa traduzione fatta sulla configurazione (non sul testo), senza i testi aggiunti
    (``AGGIUNTE``, vedi test_aggiunte_soltanto_inserite)."""
    removibili = {n for n, d in mappa.entita.items() if d is None}
    trovati: Counter[str] = Counter()

    def nome(testo: str) -> str:
        def sostituisci(t: re.Match[str]) -> str:
            n = t.group(0)
            if (
                t.group(1) not in SOLO_DI_OGGI + ("sensor", "binary_sensor")
                or n in SERVIZI
            ):
                return n
            if n in mappa.entita:
                return mappa.entita[n] or n
            return mappa.frammento(n)

        elenco = "{%- set elenco = [" in testo
        if elenco:
            righe = testo.split("\n")
            testo = "\n".join(
                r
                for r in righe
                if not (
                    re.fullmatch(r"\s*'([a-z_.0-9]+)',?", r)
                    and r.strip(" ',") in removibili
                )
            )
        if "{%- set tipi = {" in testo:
            for vecchio, nuovo in CHIAVI_TIPI.items():
                testo = testo.replace(f"'{vecchio}': ", f"'{nuovo}': ", 1)
        if RAMO_ESCLUSE[0] in testo:
            # il ramo delle entità escluse dal Recorder (nel testo ripiegato le sue righe
            # sono unite da spazi) e il suo «endif», l'ultimo pezzo del modello
            testo, tolti = re.subn(
                re.escape(RAMO_ESCLUSE[0]) + r".*?\{%- else -%\}\s*",
                "",
                testo,
                flags=re.DOTALL,
            )
            testo, chiusi = re.subn(r"\s*\{%- endif -%\}\Z", "", testo)
            assert (tolti, chiusi) == (1, 1)
        if elenco and CICLO_ELENCO in testo:
            # 10.3.13 (B4-N1): le righe dell'elenco con gli entity_id di adesso
            assert testo.count(CICLO_ELENCO) == 1
            testo = testo.replace(CICLO_ELENCO, CICLO_ID_DI_ADESSO)
        testo = _NOME.sub(sostituisci, _testi_nuovi(testo, trovati))
        if elenco:
            # le voci nuove (10.3), dopo la voce della loro entità (già col nome di domani)
            righe = []
            for riga in testo.split("\n"):
                righe.append(riga)
                voce = re.fullmatch(r"(\s*)'([a-z_.0-9]+)',", riga)
                for oggi, nuove in ELENCO_NUOVE.items():
                    if voce and voce[2] == mappa.entita[oggi]:
                        righe += (f"{voce[1]}'{e}'," for e in nuove)
            testo = "\n".join(righe)
        return testo

    def visita(nodo: Any, colore: str | None = None, chiave: str | None = None) -> Any:
        if isinstance(nodo, list):
            uscita = []
            for x in nodo:
                if not _riga_tolta(x, mappa.tolte):
                    uscita.append(visita(x, colore))
                    uscita += (
                        {"entity": nuova, "secondary_info": "last-updated"}
                        for nuova in _righe_nuove_dopo(x)
                    )
                    uscita += (
                        yaml.safe_load("\n".join(b.righe))[0]
                        for b in BLOCCHI_NUOVI
                        if b.elenco == chiave and _contiene(x, b.dopo)
                    )
            return uscita
        if isinstance(nodo, str):
            return nome(nodo)
        if not isinstance(nodo, Mapping):
            return nodo
        if nodo.get("type") == "entities":
            colore = _colore_della_scheda(nodo)
        nuovo = {k: visita(v, colore, k) for k, v in nodo.items()}
        entita = nodo.get("entity")
        if isinstance(entita, str) and entita.startswith("timer."):
            if "condition" in nodo:
                stato = nuovo.pop("state")
                chiave, valore = CONTO_ALLA_ROVESCIA[stato].split(": ", 1)
                nuovo[chiave] = yaml.safe_load(valore)
            else:
                nuovo["type"] = RIGA_CONTO
                nuovo["color"] = colore
        servizio = nodo.get("perform_action")
        if servizio in SERVIZI:
            nuovo["perform_action"] = SERVIZI[servizio]
        elif isinstance(servizio, str) and servizio.startswith(f"{COMANDO}."):
            nuovo["perform_action"] = PREMI
            nuovo["target"] = {"entity_id": mappa.entita[servizio]}
        return nuovo

    tradotta = visita(config)
    assert trovati == {t.prima: t.volte for t in TESTI}
    return tradotta


def _togli_sottomenu_dai_testi(config: Any) -> tuple[Any, int]:
    """La configurazione con i sottomenu tolti da ogni testo e quanti testi cambiano."""
    cambiati = 0

    def visita(nodo: Any) -> Any:
        nonlocal cambiati
        if isinstance(nodo, list):
            return [visita(x) for x in nodo]
        if isinstance(nodo, Mapping):
            return {k: visita(v) for k, v in nodo.items()}
        if isinstance(nodo, str):
            nuovo = togli_sottomenu(nodo)
            cambiati += nuovo != nodo
            return nuovo
        return nodo

    return visita(config), cambiati


# I segni che nei modelli Jinja prendono il posto dei pezzi dei sottomenu (Unicode privato)
_SEGNO = 0xF0000
_SEGNI = re.compile("[\U000F0000-\U000FFFFD]")


def _contiene(voce: Any, dopo: Mapping[str, Any]) -> bool:
    """Se la voce è una mappa con le chiavi e i valori di ``dopo`` (``BloccoNuovo``)."""
    return isinstance(voce, Mapping) and all(voce.get(k) == v for k, v in dopo.items())


def _nuova(voce: Any) -> bool:
    """Una voce che c'è solo domani: la riga o il pulsante di un'entità nuova, o una scheda
    ``conditional`` con una condizione su un'entità nuova (10.3)."""
    if not isinstance(voce, Mapping):
        return False
    condizioni = [c for c in voce.get("conditions") or [] if isinstance(c, Mapping)]
    return voce.get("entity") in ENTITA_NUOVE or any(
        c.get("entity") in ENTITA_NUOVE for c in condizioni
    )


def _righe_nuove_dopo(riga: Any) -> tuple[str, ...]:
    """Le entità che ci sono solo domani le cui righe entrano dopo ``riga``, nell'ordine
    (``RIGHE_NUOVE``)."""
    if not isinstance(riga, Mapping) or "condition" in riga:
        return ()
    entita = riga.get("entity")
    return RIGHE_NUOVE.get(entita, ()) if isinstance(entita, str) else ()


def _colore_della_scheda(scheda: Mapping[str, Any]) -> str:
    """Il colore che la scheda entities dà alle sue righe (frontend 20261028:
    ``{color: "state", ...config}``, con ``state_color: false`` che diventa ``none``)."""
    if "color" in scheda:
        return scheda["color"]
    return "none" if scheda.get("state_color") is False else "state"


def _righe_dei_timer(oggi: Any, domani: Any, colore: str | None = None):
    """(riga di oggi, riga tradotta, colore che la scheda dà alla riga di oggi) per ogni riga
    di un timer. Il frontend passa il colore della scheda alle righe senza «type» o con un
    tipo suo, mai a quelle con un tipo ``custom:``: la riga tradotta lo deve avere scritto."""
    if isinstance(oggi, Mapping):
        if oggi.get("type") == "entities":
            colore = _colore_della_scheda(oggi)
        entita = oggi.get("entity")
        if (
            isinstance(entita, str)
            and entita.startswith("timer.")
            and "condition" not in oggi
        ):
            yield oggi, domani, colore
            return
        for chiave, valore in oggi.items():
            if (
                chiave in domani
            ):  # le condizioni dei timer cambiano «state» in «state_not»
                yield from _righe_dei_timer(valore, domani[chiave], colore)
    elif isinstance(oggi, list):
        tenute = [a for a in oggi if not _riga_tolta(a, tolte_fase_1())]
        domani = [b for b in domani if not _nuova(b)]
        for a, b in zip(tenute, domani, strict=True):
            yield from _righe_dei_timer(a, b, colore)


def test_colore_delle_righe_conto_alla_rovescia(schede) -> None:
    """Ogni riga conto alla rovescia ha scritto il colore che oggi la scheda entities dà alla
    riga del timer (icona colorata quando il timer è attivo)."""
    oggi, domani = schede
    righe = list(_righe_dei_timer(oggi, domani))
    assert len(righe) == 39
    assert Counter(colore for _o, _d, colore in righe) == {"state": 30, "none": 9}
    for riga_oggi, riga_domani, colore in righe:
        assert "color" not in riga_oggi and "state_color" not in riga_oggi
        assert riga_domani["type"] == RIGA_CONTO
        assert riga_domani["color"] == colore


def test_solo_nomi_e_servizi_cambiati(schede) -> None:
    """La traduzione del testo è uguale alla traduzione fatta sulla struttura: testi,
    disposizione e stili restano identici (senza i sottomenu e i testi aggiunti, che cambiano
    solo il testo del Pannello Informazioni: vedi i loro test)."""
    oggi, domani = schede
    senza = yaml.safe_load(traduci(aggiunte=(), sottomenu=()).testo)
    assert _traduci_struttura(oggi, Mappa(mappa_fase_1(), tolte_fase_1())) == senza
    # i sottomenu e i testi aggiunti cambiano un testo solo, quello del Pannello Informazioni
    assert [a for a, b in zip(_stringhe(senza), _stringhe(domani), strict=True) if a != b] == [
        _pannello(senza)
    ]


def test_righe_cambiate_solo_dalle_modifiche() -> None:
    """Righe tolte, aggiunte e cambiate: esattamente quelle delle modifiche (i testi a
    parte, vedi il test che segue; i sottomenu a parte, vedi i loro test)."""
    traduzione = traduci(testi=(), sottomenu=())
    prima = scheda_master().split("\r\n")
    dopo = traduzione.testo.split("\r\n")
    tolte, aggiunte = Counter(), Counter()
    for riga in difflib.ndiff(prima, dopo):
        if riga.startswith("- "):
            tolte[riga[2:]] += 1
        elif riga.startswith("+ "):
            aggiunte[riga[2:]] += 1
    tolte_intere = ("elenco", "esclusioni", "riga tolta")
    # una riga nuova, le voci nuove dell'elenco, un blocco nuovo e le righe aggiunte (10.3)
    # entrano prima della riga della modifica e non la cambiano; un'aggiunta nel rigo la
    # cambia
    righe_aggiunte = {a.dopo for a in AGGIUNTE if a.righe}

    def aggiunge_righe(m) -> bool:
        return m.tipo in ("riga nuova", "voce nuova", "blocco nuovo") or (
            m.tipo == "aggiunta" and m.prima in righe_aggiunte
        )

    righe_toccate = {
        m.riga
        for m in traduzione.modifiche
        if m.tipo not in tolte_intere and not aggiunge_righe(m)
    }
    righe_nuove = [m for m in traduzione.modifiche if m.tipo == "riga nuova"]
    elenco = [m for m in traduzione.modifiche if m.tipo == "elenco"]
    esclusioni = [m for m in traduzione.modifiche if m.tipo == "esclusioni"]
    righe_tolte = [m for m in traduzione.modifiche if m.tipo == "riga tolta"]
    # ogni riga toccata da una modifica è tolta e rimessa cambiata; tolte anche le voci
    # dell'elenco, le 20 righe del ramo delle entità escluse dal Recorder, i 17
    # «target: {}» dei comandi e le 237 righe del campo «Cambia IP VMC» (3 volte 79: la riga
    # del campo e le 8 righe condizionali dei suoi esiti); aggiunte le 39 righe «type:» e le
    # 39 righe «color:» delle righe dei timer, per i 23 comandi 23 «target:» e 23
    # «entity_id:», le 4 righe nuove, 2 di «Seleziona Voce Notifiche Audio» (10.1) e 2 di
    # «Seleziona Nome Voce» (10.2) e, per il Segnale Luminoso (10.3), le 10 voci nuove
    # dell'elenco, le 47 righe dei blocchi nuovi (1 del pulsante, 46 della finestra) e le 57
    # righe aggiunte (12 del riquadro del 7° Profilo e 41 della voce 23 dalla 10.3.1, più 1
    # della voce 23 dalla 10.3.3: i gruppi di lampadine, 1 dalla 10.3.7: colore e ritmo
    # lampadina per lampadina, 1 dalla 10.3.13: il colore rimesso e il limite delle Hue
    # «gamut B», e 1 dalla 10.3.16: il controllo della lampadina per 15 s dopo la fine);
    # 10.3.7: 123 voci nell'elenco (l'aiutante interno delle ultime
    # aperture della finestra Opzioni); 10.3.12: 16 voci nuove in più nell'elenco (2 scelte
    # della voce delle Notifiche Audio, «Entità escluse dal Recorder», 13 pulsanti) e 124 voci
    # nell'elenco (l'aiutante interno con la data dei totali dell'aria scambiata); 10.3.13: 125
    # voci nell'elenco (l'aiutante interno con i comandi in viaggio verso la VMC); tre scelte T2
    # (r2): 126 voci nell'elenco (l'aiutante interno con la scelta di velocità dell'utente di prima); quattro
    # scelte Q2 (D2): 127 voci nell'elenco (l'aiutante interno con l'evento allo scadere di un'attesa dell'automazione);
    # quattro scelte Q4 (U1): 128 voci nell'elenco (l'aiutante interno con l'avvio dell'Umidità partita in moto)
    assert len(elenco) == 128 and len(esclusioni) == 20 and len(righe_tolte) == 27
    assert Counter(m.posto for m in righe_tolte) == {"riga": 3, "riga condizionale": 24}
    assert not righe_toccate & set(range(556, 635))
    assert [m.prima for m in esclusioni][:3] == list(RAMO_ESCLUSE)
    assert [m.prima for m in esclusioni][-2:] == ["{%- else -%}", "{%- endif -%}"]
    assert not righe_toccate & {m.riga for m in esclusioni}
    assert sum(tolte.values()) == len(righe_toccate) + 128 + 20 + 17 + 237  # quattro scelte Q4 (U1): 128 voci nell'elenco
    assert Counter(m.prima for m in esclusioni) <= Counter(
        r.strip() for r in tolte.elements()
    )
    assert tolte[next(r for r in tolte if r.strip() == "target: {}")] == 17
    assert sum(aggiunte.values()) == len(righe_toccate) + 39 + 39 + 23 + 23 + 4 + 26 + 47 + 57
    nuove = Counter(r.strip() for r in aggiunte.elements())
    assert nuove[f"type: {RIGA_CONTO}"] == 39 and nuove["target:"] >= 23
    assert nuove["color: state"] == 30 and nuove["color: none"] == 9
    assert [m.dopo for m in righe_nuove] == list(ENTITA_RIGHE_NUOVE)
    assert len({m.riga for m in righe_nuove}) == 1
    assert nuove["- entity: select.vmc_master_selected_tts_engine"] == 1
    assert nuove["- entity: select.vmc_master_selected_tts_voice"] == 1
    assert [len(b.righe) for b in BLOCCHI_NUOVI] == [1, 46]
    # 10.3.3, 10.3.7, 10.3.13 e 10.3.16 (+1)
    assert sorted(len(a.righe) for a in AGGIUNTE if a.righe) == [12, 45]
    assert nuove[f"- entity: {SEGNALE[segnale.OGGETTO_FINESTRA]}"] == 1
    assert nuove["title: Opzioni - Segnale Luminoso"] == 1
    assert nuove["<summary><b>23 Segnale Luminoso</b></summary>"] == 1
    assert [nuove[f"'{e}',"] for e in ENTITA_ELENCO_NUOVE] == [1] * 26
    assert len(dopo) == len(prima) - 128 - 20 - 237 + 39 + 39 + 6 + 23 + 4 + 26 + 47 + 57  # quattro scelte Q4 (U1): 128 voci nell'elenco


def test_righe_cambiate_dai_testi(senza_sottomenu) -> None:
    """I testi aggiornati cambiano solo le loro righe: ogni pezzo cambiato è fatto delle
    righe di uno o più testi di oggi (o entra subito dopo l'ultima riga di un testo: le righe
    nuove più rientrate, 10.2) e, rimesse le righe in fila, è il testo nuovo (tutte e due le
    schede senza i sottomenu)."""
    senza = traduci(testi=(), sottomenu=()).testo
    righe_senza = senza.split("\r\n")
    righe_con = senza_sottomenu.testo.split("\r\n")
    inizi = [0] + [i + 2 for i in range(len(senza)) if senza.startswith("\r\n", i)]
    coperte: set[int] = set()
    for t in TESTI:
        trovati = list(modello_testo(t.prima).finditer(senza))
        assert len(trovati) == t.volte, t.prima
        for trovato in trovati:
            a = sum(1 for inizio in inizi if inizio <= trovato.start()) - 1
            b = sum(1 for inizio in inizi if inizio < trovato.end()) - 1
            coperte.update(range(a, b + 1))
    pezzi = difflib.SequenceMatcher(None, righe_senza, righe_con, autojunk=False)
    corrispondenti: dict[int, int] = {}
    inserite = 0
    for tipo, i1, i2, j1, fine_j in pezzi.get_opcodes():
        if tipo == "equal":
            corrispondenti.update({i1 + k: j1 + k for k in range(i2 - i1)})
        elif tipo == "insert":
            # le righe nuove di un testo dopo la sua ultima riga, che resta (10.2: la riga di
            # Google Translate nell'elenco del Profilo Audio)
            assert i1 - 1 in coperte, (tipo, i1, j1)
            inserite += fine_j - j1
        else:
            # «delete»: un testo che domani sparisce (la nota di uno script senza pulsante)
            assert tipo in ("replace", "delete"), (tipo, i1, j1)
            assert set(range(i1, i2)) <= coperte
    assert inserite == 1
    # ogni gruppo di righe di testi di oggi, rimesso in fila, diventa il testo nuovo
    gruppi: list[list[int]] = []
    for riga in sorted(coperte):
        if gruppi and gruppi[-1][-1] == riga - 1:
            gruppi[-1].append(riga)
        else:
            gruppi.append([riga])
    for gruppo in gruppi:
        j1 = corrispondenti[gruppo[0] - 1] + 1
        j2 = corrispondenti[gruppo[-1] + 1]
        # con i suoi a capo e le righe vuote (un testo su due capoversi), spazi a parte
        vecchio = "\r\n".join(righe_senza[gruppo[0] : gruppo[-1] + 1])
        assert " ".join(_testi_nuovi(vecchio).split()) == " ".join(
            " ".join(righe_con[j1:j2]).split()
        )
    # 122 righe con testi di oggi (59 testi, alcuni su più righe, su più capoversi o sulla
    # stessa riga), in 56 gruppi di righe consecutive (10.1: +2 righe, +1 gruppo, la voce
    # delle Notifiche Audio nella voce 15, che va a capo su 2 righe in più; 10.2: il suo
    # nome, su altre 2 righe in più, e +1 riga, +1 gruppo, l'ultima riga dell'elenco del
    # Profilo Audio, con la riga nuova di Google Translate dopo; 10.3: +2 righe, la riga dei
    # 6 Profili del Panic Button, unita al gruppo della riga che segue, e la prima riga dei
    # Valori impostabili della voce 15, che con quelli del Segnale Luminoso va a capo su 1
    # riga in più; +2 righe, +1 gruppo, il N.b. della voce 16 con il Segnale Luminoso e il
    # Panic Button; 10.3.1: +2 righe, la frase della finestra «Timer Lettura Dati VMC» con
    # la riga sotto ogni voce, nel gruppo del Ping che la precede; 10.3.2: +1 riga, -1
    # gruppo, il N.b. della voce 16 che comincia dalle spie della fine Fascia, sulla riga che
    # unisce il gruppo della sua prima frase a quello del Panic Button; +7 righe, +3 gruppi,
    # le 3 notifiche della Nota Entità Scelte non Disponibili, 2 righe ciascuna, e la riga
    # che finisce la Nota, con le notifiche che si tolgono spegnendo Invio Notifica; 10.3.5:
    # +7 righe, +2 gruppi, nella voce 22 le 2 frasi del LED bianco e grigio, 3 righe di
    # seguito, le 3 righe Grigio, Bianco e Bianco della tabella dei colori, di seguito, e la
    # riga «ricalcolano da soli.» del «Come funziona», ora nel suo testo, nello stesso gruppo;
    # +9 righe, +9 gruppi, i «?v=» nuovi delle gif con il LED nuovo, 8 righe, e la riga
    # dell'immagine della voce 22, con il link e l'immagine; 10.3.8: +6 righe, +2 gruppi, le 4
    # righe del riquadro di conferma di «Pulisci cronologia Entità», fino alla tabella, e le 2
    # righe della voce 20 con i valori orari, che «Pulisci cronologia Entità» cancella; 10.3.11:
    # +6 righe, +3 gruppi, la riga Blu della tabella dei colori della voce 22, le 3 righe delle
    # medie del riquadro «Rischio Muffa: Status Medie», di seguito, e le 2 righe dell'esempio
    # dell'85° giorno della voce 19; +1 riga, la riga della voce 20 con «30 secondi dopo
    # l'azzeramento (o al riavvio, ...)», nel gruppo delle 2 righe dei valori orari; 10.3.12:
    # +51 righe, +45 gruppi: 43 righe con indirizzi delle immagini che nessun altro testo
    # toccava (75 indirizzi: link e immagine spesso sulla stessa riga, le 10 righe dei «?v=»
    # nuovi erano già contate), le 4 righe della Nota VMC di nuovo ON-Line della voce 1, le 2
    # righe «Telecomando.» delle voci 2 e 3, la riga «Locale Camera» della voce 8 e la riga del
    # Calendario della voce 17 con il secondo «(Telecomando, scheda o App)»; le altre
    # correzioni della voce 17 sono sulla riga del Black-Out, già contata); 10.3.12 (audit
    # 10.3.12, T1): +1 riga, la quinta riga della Nota VMC di nuovo ON-Line della voce 1
    # («leggibile a velocità 1 senza un comando)» diventa «leggibile senza un comando)»), nel
    # gruppo delle altre 4; 10.3.13 (B1-X4): +5 righe, +2 gruppi, le righe della voce 17 con la
    # velocità dell'allerta scelta nell'attesa della fine allerta (Δ Temp. tra le Priorità; Δ
    # Temp., Inquinanti, Lim. Δ PdR e Umidità avviata da Velocità 0 nella tabella del cambio di
    # velocità durante un'allerta); 10.3.14 (classe di N-C4-1 dell'audit della 10.3.13): +10
    # righe, +9 gruppi, le 8 righe «[NON CALCOLABILE] O NON DISPONIBILE» delle allerte Lim. Δ
    # PdR e le 2 righe della condizione del Msg 24 con la Verifica Lim. Δ PdR «Non disponibile»
    assert (len(coperte), len(gruppi)) == (230, 131)
    # (10.3: il N.b. della voce 16 va a capo su 1 riga in più: -28 invece di -29; 10.3.1: il
    # Panic Button che spegne anche la lampadina del Segnale Luminoso, 1 riga in più, e la
    # frase della finestra «Timer Lettura Dati VMC», 6 righe in più: -21; 10.3.2: le 3
    # notifiche della Nota Entità Scelte non Disponibili, 1 riga in più ciascuna, e la frase
    # che finisce la Nota, 1 riga in più: -17; 10.3.4: la frase della finestra «Timer Lettura
    # Dati VMC» sulle letture ripetute con Home Assistant fermo, 2 righe in più: -15; 10.3.5:
    # nella voce 22 la frase sui nomi «bianco» e «grigio» dello Stato LED Interfaccia, 1 riga
    # in più: -14; 10.3.7: la frase sulle letture ripetute riscritta (quando, solo quale
    # lettura, fino a quante volte), 1 riga in più: -13; 10.3.8: la Nota VMC Master - Pulisci
    # cronologia Entità con i valori orari dei due totali, 2 righe in più, la voce 20 che lo
    # dice, 1 riga in più, e il riquadro di conferma, 1 riga in meno: -11; 10.3.14 (audit C2-N2
    # della 10.3.13): la Nota VMC di nuovo ON-Line della voce 1 con «dei tasti della finestra
    # Telecomando conta solo l'ultimo premuto», 1 riga in più: -10; 10.3.14 (classe di N-C4-1):
    # la condizione del Msg 24 con la lettura delle sonde della VMC, 2 righe in più: -8)
    assert len(righe_con) == len(righe_senza) - 8


# ------------------------------------------ stessi risultati con gli stati di domani
def _varianti(stati: nativi.Stati):
    """Gli stati del simulatore e varianti: ogni input_boolean invertito, ogni timer attivo
    o fermo, ogni fase del riallineamento, un comando non eseguito."""
    yield "base", stati
    for entita, (stato, attributi) in stati.items():
        dominio = entita.split(".", 1)[0]
        if dominio == "input_boolean":
            yield (
                entita,
                {**stati, entita: ("off" if stato == "on" else "on", attributi)},
            )
        elif dominio == "timer":
            if stato == "active":
                nuovi = {k: v for k, v in attributi.items() if k != "finishes_at"}
                yield entita, {**stati, entita: ("idle", nuovi)}
            else:
                yield (
                    entita,
                    {
                        **stati,
                        entita: (
                            "active",
                            {**attributi, "finishes_at": "2026-01-15T09:15:00+00:00"},
                        ),
                    },
                )
    fase = "input_number.vmc_master_fase_riallineamento_al_riavvio"
    for valore in ("1.0", "2.0", "3.0", "4.0"):
        yield f"fase {valore}", {**stati, fase: (valore, stati[fase][1])}
    comando = "input_text.vmc_master_comando_non_eseguito"
    yield "comando", {**stati, comando: ("Velocità 2", stati[comando][1])}


def test_condizioni_uguali(schede) -> None:
    """Ogni condizione della scheda (schede e righe conditional, visibility) dà lo stesso
    risultato con gli stati di oggi e con quelli delle entità native, in 155 situazioni
    (tranne le 24 righe condizionali del campo «Cambia IP VMC», che escono, e la condizione
    nuova della finestra del Segnale Luminoso, 10.3: vedi test_finestra_segnale_luminoso)."""
    oggi, domani = schede
    tolte = tolte_fase_1()
    tutte_oggi = list(nativi.condizioni(oggi))
    elenchi_oggi = [e for e in tutte_oggi if not any(_riga_tolta(c, tolte) for c in e)]
    tutte_domani = list(nativi.condizioni(domani))
    elenchi_domani = [e for e in tutte_domani if not any(_nuova(c) for c in e)]
    assert len(tutte_oggi) == 162
    assert len(tutte_domani) == 139
    assert len(elenchi_oggi) == len(elenchi_domani) == 138
    stati = nativi.leggi_stati()
    situazioni = 0
    for nome, variante in _varianti(stati):
        prima = {**variante}
        dopo = {
            **{
                e: v
                for e, v in variante.items()
                if e.split(".", 1)[0] in ("sensor", "binary_sensor")
            },
            **nativi.stati_nativi(variante),
        }
        for elenco_oggi, elenco_domani in zip(
            elenchi_oggi, elenchi_domani, strict=True
        ):
            esito_oggi = all(nativi.vero(c, prima) for c in elenco_oggi)
            esito_domani = all(nativi.vero(c, dopo) for c in elenco_domani)
            assert esito_oggi == esito_domani, (nome, elenco_oggi)
        situazioni += 1
    assert situazioni == 155


async def _carica(hass: HomeAssistant, stati: nativi.Stati) -> None:
    for entita in list(hass.states.async_entity_ids()):
        hass.states.async_remove(entita)
    for entita, (stato, attributi) in stati.items():
        hass.states.async_set(entita, stato, attributi)
    await hass.async_block_till_done()


async def test_modelli_uguali(
    hass: HomeAssistant, schede, senza_aggiunte, freezer
) -> None:
    """Ogni modello Jinja della scheda dà lo stesso testo con gli stati di oggi e con quelli
    delle entità native, a parte i testi aggiornati e i sottomenu del Pannello Informazioni
    (tutti tranne l'elenco di «Pulisci cronologia»; senza i testi aggiunti, 10.3: vedi
    test_aggiunte_soltanto_inserite e test_spie_del_segnale_luminoso), in 4 situazioni; il
    Pannello
    Informazioni mostra tutti i pezzi dei sottomenu in ogni situazione, ognuno una volta,
    al suo posto e intero (anche le righe vuote dopo il pezzo).

    I pezzi si riconoscono nel modello (``PEZZO_SOTTOMENU``), non nel testo reso: lì un pezzo
    nella riga seguito da righe vuote rese da Jinja sarebbe uguale a un pezzo a sé. Nel
    modello ogni pezzo diventa un segno (un carattere Unicode privato) e il testo reso con i
    segni, senza i segni, è quello di oggi; con i pezzi al posto dei segni, è quello reso dal
    modello vero."""
    freezer.move_to(datetime.fromisoformat("2026-01-15T10:05:00+01:00"))
    oggi, domani = schede[0], yaml.safe_load(senza_aggiunte.testo)
    modelli_oggi, modelli_domani = (
        list(nativi.modelli(oggi)),
        list(nativi.modelli(domani)),
    )
    assert len(modelli_oggi) == len(modelli_domani) == 13
    stati = nativi.leggi_stati()
    accesi = {
        e: ("on", a) for e, (s, a) in stati.items() if e.startswith("input_boolean.")
    }
    attivi = {
        e: ("active", {**a, "finishes_at": "2026-01-15T09:15:00+00:00"})
        for e, (s, a) in stati.items()
        if e.startswith("timer.")
    }
    situazioni = {
        "base": stati,
        "spie accese": {**stati, **accesi},
        "timer attivi": {**stati, **attivi},
        "tutto": {**stati, **accesi, **attivi},
    }
    elenchi = 0
    pezzi: list[str] = []

    def segna(trovato: re.Match[str]) -> str:
        pezzi.append(trovato.group(0))
        return chr(_SEGNO + len(pezzi) - 1)

    assert not any(_SEGNI.search(m) for m in modelli_domani)
    modelli_segnati = [PEZZO_SOTTOMENU.sub(segna, m) for m in modelli_domani]
    assert len(pezzi) == len(SOTTOMENU_DI_PRIMA) + 16
    for nome, variante in situazioni.items():
        await _carica(hass, variante)
        testi_oggi = [
            Template(m, hass).async_render(parse_result=False) for m in modelli_oggi
        ]
        await _carica(
            hass,
            {
                **{
                    e: v
                    for e, v in variante.items()
                    if e.split(".", 1)[0] in ("sensor", "binary_sensor")
                },
                **nativi.stati_nativi(variante),
            },
        )
        testi_domani = [
            Template(m, hass).async_render(parse_result=False) for m in modelli_domani
        ]
        testi_segnati = [
            Template(m, hass).async_render(parse_result=False) for m in modelli_segnati
        ]
        segni_visti = []
        for modello, prima, dopo, segnato in zip(
            modelli_oggi, testi_oggi, testi_domani, testi_segnati, strict=True
        ):
            segni_visti += _SEGNI.findall(segnato)
            pezzi_al_posto = _SEGNI.sub(lambda t: pezzi[ord(t.group(0)) - _SEGNO], segnato)
            assert pezzi_al_posto == dopo, (nome, modello[:200])
            if "{%- set elenco = [" in modello:
                elenchi += 1
                continue
            assert _testi_nuovi(prima) == _SEGNI.sub("", segnato), (nome, modello[:200])
        assert segni_visti == [chr(_SEGNO + i) for i in range(len(pezzi))], nome
    assert elenchi == 4


async def test_elenco_pulisci_cronologia(hass: HomeAssistant, schede) -> None:
    """L'elenco di «Pulisci cronologia» tradotto: 379 voci, tutte le entità della VMC (481 di
    oggi meno le 128 interne (tre scelte T2, r2: + la scelta di velocità dell'utente di prima; quattro scelte Q2,
    D2: + l'evento allo scadere di un'attesa dell'automazione; quattro scelte Q4, U1: + l'avvio dell'Umidità partita
    in moto), del motore o tolte, più le 10 entità del Segnale Luminoso, 10.3,
    dopo le Notifiche Audio; 10.3.12: più le 2 scelte della voce delle Notifiche Audio ed
    «Entità escluse dal Recorder» dopo il Media Player e 13 pulsanti dopo «Pulisci cronologia
    Audio»).
    Il riquadro mostra sempre il ramo senza esclusioni (domani tutte le entità
    sono registrate: un'integrazione del catalogo non può escluderne dal Recorder), anche se
    il sensore delle entità escluse ha l'attributo «options» con l'elenco del package, come
    lo scriveva fino alla 10.3.11 ``comandi.SensoreSceltaVMC`` (con quel ramo il riquadro
    direbbe 267 entità registrate e 86 escluse; dalla 10.3.12 il sensore elenca le entità
    della VMC che il Recorder non registra, ``comandi.SensoreEscluseRecorder``)."""
    oggi, domani = schede
    elenco = next(m for m in nativi.modelli(domani) if "{%- set elenco = [" in m)
    elenco_oggi = next(m for m in nativi.modelli(oggi) if "{%- set elenco = [" in m)
    voci = re.findall(r"^\s*'([a-z_]+\.[a-z0-9_]+)',?$", elenco, re.MULTILINE)
    voci_oggi = re.findall(r"^\s*'([a-z_]+\.[a-z0-9_]+)',?$", elenco_oggi, re.MULTILINE)
    assert (len(voci_oggi), len(voci)) == (481, 379)  # quattro scelte Q4 (U1): + l'avvio dell'Umidità partita in moto (interna); quattro scelte Q2 (D2): + l'evento allo scadere di un'attesa dell'automazione (interna)
    mappa = mappa_fase_1()
    attese = []
    for v in voci_oggi:
        if mappa[v] is not None:
            attese.append(mappa[v])
        attese += ELENCO_NUOVE.get(v, ())
    assert voci == attese
    assert list(ELENCO_NUOVE.values())[0] == ENTITA_SEGNALE
    assert len(ENTITA_ELENCO_NUOVE) == len(set(ENTITA_ELENCO_NUOVE) - set(voci_oggi)) == 26
    dopo = voci.index("switch.vmc_master_notifica_allerta_riepilogo") + 1
    assert voci[dopo : dopo + 10] == list(ENTITA_SEGNALE)
    dopo = voci.index("select.vmc_master_selected_media_player_entity") + 1
    assert voci[dopo : dopo + 3] == [*ENTITA_RIGHE_NUOVE, SENSORE_ESCLUSE]
    dopo = voci.index("button.vmc_master_pulisci_cronologia_audio") + 1
    assert voci[dopo] == "button.vmc_master_pulisci_cronologia_entita"
    assert len(voci) == len(set(voci))
    stati = nativi.leggi_stati()
    await _carica(
        hass,
        {
            **{
                e: v
                for e, v in stati.items()
                if e.split(".", 1)[0] in ("sensor", "binary_sensor")
            },
            **nativi.stati_nativi(stati),
        },
    )
    testo = Template(elenco, hass).async_render(parse_result=False)
    assert "Vuoi cancellare la cronologia di 379 entità della VMC «Master»?" in testo
    # il ramo delle esclusioni non c'è: «escluse» solo nel nome del sensore nell'elenco
    assert testo.count("escluse") == 2 and "registrate" not in testo
    assert testo.count("Entità escluse dal Recorder") == 1
    assert testo.count(f"<small>{SENSORE_ESCLUSE}</small>") == 1
    assert "Elenco completo delle 379 entità" in testo
    # il modello non legge il sensore (10.3.12: è solo una voce dell'elenco)
    assert elenco.count(SENSORE_ESCLUSE) == 1 and SENSORE_ESCLUSE in voci
    # il sensore nativo con l'attributo «options» (l'elenco del package, coi nomi di oggi)
    opzioni = [
        nome_visibile(o, "master")
        for o in IMPOSTAZIONI["input_select.entita_escluse_recorder"]["options"]
    ]
    assert len(opzioni) == 429  # quattro scelte Q4 (U1): + l'avvio dell'Umidità partita in moto; quattro scelte Q2 (D2): + l'evento allo scadere di un'attesa dell'automazione; 10.3.12: + la data dei totali dell'aria scambiata; 10.3.13: + i comandi in viaggio; tre scelte T2 (r2): + la scelta di velocità dell'utente di prima
    stato = hass.states.get(SENSORE_ESCLUSE)
    hass.states.async_set(
        SENSORE_ESCLUSE, stato.state, {**stato.attributes, "options": opzioni}
    )
    await hass.async_block_till_done()
    assert Template(elenco, hass).async_render(parse_result=False) == testo
    # le voci dell'elenco che il ramo tolto avrebbe chiamato escluse
    assert Counter(v.split(".", 1)[0] for v in voci if v in opzioni) == {
        "sensor": 71,
        "binary_sensor": 15,
    }
    righe = dict(
        re.findall(r"<tr><td[^>]*>([^<]+)</td><td[^>]*>(\d+)</td></tr>", testo)
    )
    # 10.3: 2 interruttori, 2 selettori, 1 valore numerico, 2 orari, 1 sensore e 2 pulsanti
    # del Segnale Luminoso in più; 10.3.12: 13 pulsanti, 2 selettori e 1 sensore in più
    assert righe == {
        "Sensori binari": "92",
        "Pulsanti": "27",
        "Interruttori": "39",
        "Orari": "32",
        "Valori numerici": "11",
        "Selettori": "18",
        "Testi": "1",
        "Sensori": "159",
    }
    assert sum(int(n) for n in righe.values()) == 379
    # le voci nuove, una riga ciascuna nell'elenco completo
    assert [testo.count(f"<small>{e}</small>") for e in ENTITA_ELENCO_NUOVE] == [1] * 26


# ------------------------------------------------------------- riga conto alla rovescia
PROVA_RIGA = r"""
const classi = {};
globalThis.window = globalThis;
globalThis.HTMLElement = class extends EventTarget {
  replaceChildren(...figli) { this.figli = figli; }
};
globalThis.CustomEvent = class extends Event { constructor(t, o) { super(t, o); this.detail = o && o.detail; } };
globalThis.customElements = { get: (n) => classi[n], define: (n, c) => { classi[n] = c; } };
const creati = [];
window.loadCardHelpers = async () => ({ createRowElement: (config) => {
  const riga = new EventTarget(); riga.config = config; riga.setConfig = (c) => { riga.config = c; }; creati.push(riga); return riga;
} });
await import(new URL("./scheda.mjs", import.meta.url).href);
const Riga = classi["vmc-master-conto-alla-rovescia"];
const riga = new Riga();
riga.setConfig({ type: "custom:vmc-master-conto-alla-rovescia", entity: "sensor.vmc_master_lettura_ping", color: "state", name: "Ping", icon: "mdi:x", secondary_info: "last-updated" });
await new Promise((r) => setTimeout(r, 0));
const sensore = (stato) => ({ entity_id: "sensor.vmc_master_lettura_ping", state: stato,
  attributes: { device_class: "timestamp", friendly_name: "Prossima Lettura", icon: "mdi:timer-sync-outline" },
  last_changed: "2026-01-15T09:05:00+00:00", last_updated: "2026-01-15T09:05:01+00:00", context: { id: "c" } });
const esiti = {};
for (const [nome, stato] of [["attivo", "2026-01-15T09:05:10+00:00"], ["fermo", "unknown"], ["non disponibile", "unavailable"]]) {
  const s = sensore(stato);
  riga.hass = { states: { [s.entity_id]: s, "sensor.altro": { state: "1" } }, localize: "L" };
  const hass = creati[0].hass;
  esiti[nome] = { config: creati[0].config, stato: hass.states["timer.vmc_master_lettura_ping"], altro: hass.states["sensor.altro"], localize: hass.localize,
                  stessoOggetto: (riga.hass = { states: { [s.entity_id]: s }, localize: "L" }, creati[0].hass.states["timer.vmc_master_lettura_ping"] === hass.states["timer.vmc_master_lettura_ping"]) };
}
const aperti = [];
riga.addEventListener("hass-more-info", (e) => aperti.push(e.detail.entityId));
creati[0].dispatchEvent = undefined;
riga.dispatchEvent(new CustomEvent("hass-more-info", { detail: { entityId: "timer.vmc_master_lettura_ping" }, bubbles: true }));
esiti.informazioni = aperti;
console.log(JSON.stringify(esiti));
"""


def test_riga_conto_alla_rovescia(tmp_path: Path) -> None:
    """La riga della scheda costruisce dal sensore con l'ora di fine lo stato «timer» per la
    riga del timer di Home Assistant (attivo, fermo, non disponibile) e apre le informazioni
    del sensore."""
    node = shutil.which("node")
    if node is None:
        pytest.skip("node non installato")
    shutil.copyfile(JS, tmp_path / "scheda.mjs")
    (tmp_path / "prova.mjs").write_text(PROVA_RIGA, encoding="utf-8")
    uscita = subprocess.run(
        [node, str(tmp_path / "prova.mjs")],
        capture_output=True,
        text=True,
        check=True,
        timeout=60,
    )
    esiti = json.loads(uscita.stdout)
    config = {
        "entity": "timer.vmc_master_lettura_ping",
        "color": "state",
        "name": "Ping",
        "icon": "mdi:x",
        "secondary_info": "last-updated",
    }
    attributi = {"friendly_name": "Prossima Lettura", "icon": "mdi:timer-sync-outline"}
    tempi = {
        "last_changed": "2026-01-15T09:05:00+00:00",
        "last_updated": "2026-01-15T09:05:01+00:00",
        "context": {"id": "c"},
        "entity_id": "timer.vmc_master_lettura_ping",
    }
    assert esiti["attivo"]["config"] == config
    assert esiti["attivo"]["stato"] == {
        **tempi,
        "state": "active",
        "attributes": {
            **attributi,
            "remaining": "0:00:10",
            "finishes_at": "2026-01-15T09:05:10.000Z",
        },
    }
    assert esiti["fermo"]["stato"] == {
        **tempi,
        "state": "idle",
        "attributes": {**attributi, "remaining": "0:00:00"},
    }
    assert esiti["non disponibile"]["stato"]["state"] == "unavailable"
    for esito in ("attivo", "fermo", "non disponibile"):
        assert (
            esiti[esito]["altro"] == {"state": "1"} and esiti[esito]["localize"] == "L"
        )
        assert esiti[esito]["stessoOggetto"] is True
    assert esiti["informazioni"] == ["sensor.vmc_master_lettura_ping"]


# ------------------------------------------------------------------ tipo «testo»
def test_testo_aggiornato_va_a_capo_come_prima() -> None:
    """Un testo su più righe di un testo ripiegato («>») va a capo con lo stesso rientro,
    con il resto della sua ultima riga e senza superare la riga più lunga di prima."""
    scheda = "a: >\r\n  uno due tre\r\n  quattro cinque\r\nb: x\r\n"
    tradotta = traduci(scheda, Mappa({}), (Testo("due tre quattro", "2 3 4"),), ())
    assert tradotta.testo == "a: >\r\n  uno 2 3 4\r\n  cinque\r\nb: x\r\n"
    assert yaml.safe_load(tradotta.testo) == {"a": "uno 2 3 4 cinque\n", "b": "x"}
    assert [(m.riga, m.colonna, m.tipo, m.posto) for m in tradotta.modifiche] == [
        (2, 7, "testo", "a")
    ]
    # su una riga sola il testo nuovo resta dov'era, anche fra virgolette
    tradotta = traduci('a: "uno due"\r\n', Mappa({}), (Testo("due", "l'altro"),), ())
    assert tradotta.testo == 'a: "uno l\'altro"\r\n'


def test_testo_aggiornato_su_due_capoversi() -> None:
    """Un testo con «\\n» prende due capoversi (nel file la riga vuota fra i due): il testo
    nuovo li sostituisce tutti e due, a capo come prima."""
    scheda = "a: >\r\n  uno due\r\n\r\n  tre quattro\r\nb: x\r\n"
    assert yaml.safe_load(scheda) == {"a": "uno due\ntre quattro\n", "b": "x"}
    tradotta = traduci(scheda, Mappa({}), (Testo("due\ntre", "2 3"),), ())
    assert tradotta.testo == "a: >\r\n  uno 2 3\r\n  quattro\r\nb: x\r\n"
    assert yaml.safe_load(tradotta.testo) == {"a": "uno 2 3 quattro\n", "b": "x"}
    # senza «\\n» il testo non salta la riga vuota
    with pytest.raises(NonTraducibile, match="trovato 0 volte"):
        traduci(scheda, Mappa({}), (Testo("due tre", "2 3"),), ())


def test_commento_dell_intestazione() -> None:
    """Un testo di ``COMMENTI`` cambia una volta nelle righe di commento prima della
    scheda; la cornice di «#» resta allineata."""
    scheda = "###########\r\n# a (x)   #\r\n###########\r\nb: (x)\r\n"
    tradotta = traduci(scheda, Mappa({}), (), (Commento("(x)", "(xyz)"),))
    assert tradotta.testo == "###########\r\n# a (xyz) #\r\n###########\r\nb: (x)\r\n"
    tradotta = traduci(scheda, Mappa({}), (), (Commento("(x)", ""),))
    assert tradotta.testo == "###########\r\n# a       #\r\n###########\r\nb: (x)\r\n"
    assert [(m.riga, m.colonna, m.tipo, m.posto) for m in tradotta.modifiche] == [
        (2, 5, "intestazione", "commento")
    ]


@pytest.mark.parametrize(
    ("scheda", "commento", "motivo"),
    [
        ("# a #\r\nb: (x)\r\n", Commento("(x)", "(y)"), "trovato 0 volte"),
        ("# (x) (x) #\r\nb: c\r\n", Commento("(x)", "(y)"), "trovato 2 volte"),
        ("# a (x) #\r\nb: c\r\n", Commento("(x)", "(xyz)"), "cornice"),
        ("# a (x) b #\r\nb: c\r\n", Commento("(x)", "(y)"), "cornice"),
    ],
)
def test_commento_non_aggiornabile(
    scheda: str, commento: Commento, motivo: str
) -> None:
    """Un testo di ``COMMENTI`` fuori dall'intestazione, trovato più volte, troppo lungo per
    la cornice o non alla fine della riga ferma la traduzione."""
    with pytest.raises(NonTraducibile, match=motivo):
        traduci(scheda, Mappa({}), (), (commento,))


_ELENCO = "a: >-\r\n  {%- set elenco = [\r\n    'sensor.x'\r\n  ] -%}\r\n"
_RAMO = "".join(f"  {r}\r\n" for r in RAMO_ESCLUSE)


def test_ramo_delle_entita_escluse() -> None:
    """Dal modello di «Pulisci cronologia» esce il ramo per le entità escluse dal Recorder,
    con il suo «endif»: resta il ramo «else»."""
    scheda = f"{_ELENCO}{_RAMO}  A\r\n  {{%- else -%}}\r\n  B\r\n  {{%- endif -%}}\r\nb: x\r\n"
    tradotta = traduci(scheda, Mappa({"sensor.x": "sensor.x"}), (), ())
    assert tradotta.testo == f"{_ELENCO}  B\r\nb: x\r\n"
    assert [(m.riga, m.tipo, m.prima) for m in tradotta.modifiche] == [
        (5, "esclusioni", RAMO_ESCLUSE[0]),
        (6, "esclusioni", RAMO_ESCLUSE[1]),
        (7, "esclusioni", RAMO_ESCLUSE[2]),
        (8, "esclusioni", "A"),
        (9, "esclusioni", "{%- else -%}"),
        (11, "esclusioni", "{%- endif -%}"),
    ]


@pytest.mark.parametrize(
    ("ramo", "motivo"),
    [
        ("  B\r\n", "non trovato"),
        (
            _RAMO.replace("is not none", "is none")
            + "  {%- else -%}\r\n  {%- endif -%}\r\n",
            "non previsto",
        ),
        (_RAMO + "  {%- endif -%}\r\n", "non unici"),
        (_RAMO + "  {%- endif -%}\r\n  {%- else -%}\r\n", "fuori ordine"),
        (_RAMO + "  {%- else -%}\r\n  {%- endif -%}\r\n  B\r\n", "non alla fine"),
    ],
)
def test_ramo_delle_entita_escluse_non_previsto(ramo: str, motivo: str) -> None:
    """Un modello di «Pulisci cronologia» senza il ramo delle entità escluse, con un ramo
    diverso o con «else» ed «endif» non come oggi ferma la traduzione."""
    with pytest.raises(NonTraducibile, match=motivo):
        traduci(f"{_ELENCO}{ramo}b: x\r\n", Mappa({"sensor.x": "sensor.x"}), (), ())


@pytest.mark.parametrize(
    ("scheda", "testo", "motivo"),
    [
        ("a: |\r\n  uno due\r\n  tre\r\n", Testo("due tre", "2 3"), "fuori da un"),
        ("a: >\r\n  x\r\n    due\r\n    tre\r\n", Testo("due tre", "2 3"), "rientrate"),
        ("a: >\r\n  due tre\r\n", Testo("due", "2", 2), "trovato 1 volte"),
        ("a: 'uno due'\r\n", Testo("due", "2"), "escape"),
    ],
)
def test_testo_non_aggiornabile(scheda: str, testo: Testo, motivo: str) -> None:
    """Un testo su più righe fuori da un «>» o su righe più rientrate (dove gli a capo
    restano), trovato un numero di volte diverso o da scrivere con escape ferma la
    traduzione."""
    with pytest.raises(NonTraducibile, match=motivo):
        traduci(scheda, Mappa({}), (testo,), ())


# ------------------------------------------------------------------ sottomenu del Pannello Informazioni

# Quanti pezzi il passo inserisce in ogni voce (un pezzo per sottomenu e uno per la fine del
# gruppo, se la fine non è scritta in ``SOTTOMENU``): le voci 3, 9 e 21 restano come sono
_PEZZI_PER_VOCE = {
    1: 5, 2: 6, 4: 6, 5: 6, 6: 4, 7: 5, 8: 8, 10: 7, 11: 5, 12: 9, 13: 5,
    14: 12, 15: 23, 16: 4, 17: 18, 18: 8, 19: 9, 20: 9, 22: 5, 23: 5,
}
# Il titolo che non è scritto nel testo della sua voce (la voce 17 finisce con tre schemi
# senza titolo)
_TITOLI_NON_NEL_TESTO = {(17, "Schemi")}
_INIZIO_VOCE = re.compile(r"<details[^>]*>\s*<summary><(?:b|strong)>(\d+)\s")
_TAG_VUOTI = frozenset(
    {
        "area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta",
        "param", "source", "track", "wbr",
    }
)


def _pannello(config: Any) -> str:
    """Il testo della scheda markdown del Pannello Informazioni."""
    (testo,) = [s for s in _stringhe(config) if "<strong>Indice:</strong>" in s]
    return testo


def _voci_del_pannello(testo: str) -> dict[int, str]:
    """Il testo di ogni voce del menù principale, fino alla voce che segue."""
    inizi = list(_INIZIO_VOCE.finditer(testo))
    return {
        int(a[1]): testo[a.start() : b.start() if b else len(testo)]
        for a, b in zip(inizi, [*inizi[1:], None], strict=True)
    }


class _Annidamento(html.parser.HTMLParser):
    """I tag HTML di un testo: aperture e chiusure contate, tag chiusi fuori posto (chiusura,
    tag aperto in cima), tag aperti alla fine, genitore di ogni «blockquote» e «details»."""

    def __init__(self, testo: str) -> None:
        super().__init__(convert_charrefs=True)
        self.aperti: list[str] = []
        self.aperture: Counter[str] = Counter()
        self.chiusure: Counter[str] = Counter()
        self.fuori_posto: list[tuple[str, str | None]] = []
        self.genitori: list[tuple[str, str | None]] = []
        self.feed(testo)
        self.close()

    def handle_starttag(self, tag: str, attrs) -> None:
        if tag in _TAG_VUOTI:
            return
        self.aperture[tag] += 1
        if tag in ("blockquote", "details"):
            self.genitori.append((tag, self.aperti[-1] if self.aperti else None))
        self.aperti.append(tag)

    def handle_startendtag(self, tag: str, attrs) -> None:
        pass

    def handle_endtag(self, tag: str) -> None:
        if tag in _TAG_VUOTI:
            return
        self.chiusure[tag] += 1
        if not self.aperti or self.aperti[-1] != tag:
            self.fuori_posto.append((tag, self.aperti[-1] if self.aperti else None))
        if tag in self.aperti:
            del self.aperti[len(self.aperti) - 1 - self.aperti[::-1].index(tag) :]


def test_sottomenu_soltanto_inseriti(traduzione, senza_sottomenu) -> None:
    """Tolti i pezzi inseriti, nelle loro posizioni, resta la scheda tradotta senza sottomenu,
    byte per byte; ogni pezzo è un pezzo dei sottomenu e l'espressione che li toglie dà la
    stessa scheda (nella scheda senza sottomenu non trova niente)."""
    assert traduzione.testo != senza_sottomenu.testo
    pezzi = traduzione.sottomenu
    assert len(pezzi) == len(SOTTOMENU) + 17 == 159
    assert [p.posizione for p in pezzi] == sorted(p.posizione for p in pezzi)
    tolto, spostamento, dove = [], 0, 0
    for pezzo in pezzi:
        a = pezzo.posizione + spostamento
        assert traduzione.testo[a : a + len(pezzo.testo)] == pezzo.testo
        assert PEZZO_SOTTOMENU.fullmatch(pezzo.testo), pezzo
        tolto.append(traduzione.testo[dove:a])
        dove = a + len(pezzo.testo)
        spostamento += len(pezzo.testo)
    tolto.append(traduzione.testo[dove:])
    assert "".join(tolto) == senza_sottomenu.testo
    assert togli_sottomenu(traduzione.testo) == senza_sottomenu.testo
    assert len(PEZZO_SOTTOMENU.findall(traduzione.testo)) == len(pezzi)
    assert not PEZZO_SOTTOMENU.search(senza_sottomenu.testo)
    assert not PEZZO_SOTTOMENU.search(scheda_master())
    # le modifiche dei sottomenu sono una per pezzo
    assert sum(m.tipo == "sottomenu" for m in traduzione.modifiche) == len(pezzi)


def test_sottomenu_nel_testo_letto(traduzione, senza_sottomenu) -> None:
    """Letta la scheda, cambia soltanto il testo del Pannello Informazioni e, tolti i pezzi
    dei sottomenu, è quello della scheda senza sottomenu (anche i blocchi del markdown)."""
    con, cambiati = _togli_sottomenu_dai_testi(yaml.safe_load(traduzione.testo))
    assert cambiati == 1
    assert con == yaml.safe_load(senza_sottomenu.testo)


def test_sottomenu_html_ben_annidato(traduzione, senza_sottomenu) -> None:
    """Voce per voce i tag inseriti si aprono e si chiudono in ordine: nessun tag chiuso fuori
    posto in più, gli stessi tag aperti alla fine, per ogni tag tante aperture in più quante
    chiusure in più; un gruppo «blockquote» dentro la voce e ogni sottomenu dentro il
    gruppo."""
    prima = _voci_del_pannello(_pannello(yaml.safe_load(senza_sottomenu.testo)))
    dopo = _voci_del_pannello(_pannello(yaml.safe_load(traduzione.testo)))
    assert list(prima) == list(dopo) == list(range(1, 24))
    titoli = Counter(s.voce for s in SOTTOMENU if s.titolo is not None)
    for numero, testo in dopo.items():
        a, b = _Annidamento(prima[numero]), _Annidamento(testo)
        assert b.fuori_posto == a.fuori_posto, numero
        assert b.aperti == a.aperti, numero
        for tag in a.aperture | b.aperture | a.chiusure | b.chiusure:
            assert (
                b.aperture[tag] - a.aperture[tag] == b.chiusure[tag] - a.chiusure[tag]
            ), (numero, tag)
        gruppi = 1 if titoli[numero] else 0
        assert b.aperture["blockquote"] - a.aperture["blockquote"] == gruppi, numero
        assert b.aperture["details"] - a.aperture["details"] == titoli[numero], numero
        assert b.aperture["summary"] - a.aperture["summary"] == titoli[numero], numero
        nuovi = Counter(b.genitori) - Counter(a.genitori)
        attesi = Counter(
            {("blockquote", "details"): gruppi, ("details", "blockquote"): titoli[numero]}
        )
        assert nuovi == +attesi, numero
    # fuori posto già prima: soltanto il riquadro «open» della voce 16, chiuso da «</pre>»
    assert {n for n, t in prima.items() if _Annidamento(t).fuori_posto} == {16}


def test_titoli_dei_sottomenu(traduzione, senza_sottomenu) -> None:
    """Ogni titolo viene dal testo della sua voce come il passo lo trova (titolo della voce,
    testo o testo alternativo di un'immagine; maiuscole e «A'» per «À» a parte), è unico
    nella voce e non ha tag; i pezzi sono quelli attesi voce per voce, le voci 3, 9 e 21
    restano senza."""
    voci = _voci_del_pannello(_pannello(yaml.safe_load(senza_sottomenu.testo)))

    def semplice(testo: str) -> str:
        testo = html.unescape(re.sub(r"<[^>]*?alt=\"([^\"]*)\"[^>]*>|<[^>]+>", r" \1 ", testo))
        return " ".join(testo.casefold().replace("a'", "à").split())

    for numero in {s.voce for s in SOTTOMENU}:
        elenco = [s.titolo for s in SOTTOMENU if s.voce == numero and s.titolo]
        assert len(set(elenco)) == len(elenco), numero
        for titolo in elenco:
            assert re.fullmatch(r"[^<\r\n\[!][^<\r\n]*", titolo), titolo
            if (numero, titolo) not in _TITOLI_NON_NEL_TESTO:
                assert semplice(titolo) in semplice(voci[numero]), (numero, titolo)
    assert Counter(p.voce for p in traduzione.sottomenu) == _PEZZI_PER_VOCE
    assert set(range(1, 24)) - set(_PEZZI_PER_VOCE) == {3, 9, 21}
    assert [(p.voce, p.titolo) for p in traduzione.sottomenu if p.titolo] == [
        (s.voce, s.titolo) for s in SOTTOMENU if s.titolo
    ]


# Un Pannello Informazioni piccolo: due righe vuote nel file fanno una riga vuota nel testo
# letto, cioè un blocco nuovo del markdown
_PANNELLO = (
    "a:\r\n"
    "  content: >-\r\n"
    "    <strong>Indice:</strong>\r\n"
    "\r\n"
    "    <details><summary><b>1 Uno</b></summary>\r\n"
    '    <table><tr><td align="justify"> <b>Che cos\'è.</b> Testo uno.\r\n'
    "    <br><br> <b>Come.</b> Testo due {% if is_state('x', 'on') %}Acceso{% endif %}\r\n"
    '    <font color="red">Molto rosso</font> </td></tr></table>\r\n'
    "\r\n"
    "\r\n"
    "    <b>Fuori.</b> Un capoverso\r\n"
    "    markdown.\r\n"
    "\r\n"
    "\r\n"
    "    </details>\r\n"
    "\r\n"
    "\r\n"
    "    <details><summary><b>2 Due</b></summary> Solo testo. </details>\r\n"
    "b: 1\r\n"
)
_SOTTOMENU_PICCOLI = (
    Sottomenu(1, "<b>Che cos'è.</b>", "Che cos'è"),
    Sottomenu(1, "<b>Come.</b>", "Come"),
    Sottomenu(1, "<b>Fuori.</b>", "Fuori"),
)


def test_sottomenu_inseriti() -> None:
    """Nel riquadro subito aperto il sottomenu comincia prima del riquadro; dentro il
    riquadro il passo lo chiude e lo riapre con gli stessi tag; all'inizio di un blocco del
    markdown il pezzo è un blocco a sé; la fine del gruppo va prima della fine della voce."""
    nuovo, pezzi = inserisci_sottomenu(_PANNELLO, _SOTTOMENU_PICCOLI)
    assert nuovo == (
        "a:\r\n"
        "  content: >-\r\n"
        "    <strong>Indice:</strong>\r\n"
        "\r\n"
        "    <details><summary><b>1 Uno</b></summary>\r\n"
        "    <blockquote><details><summary>Che cos'è</summary>"
        '<table><tr><td align="justify"> <b>Che cos\'è.</b> Testo uno.\r\n'
        "    <br><br> </td></tr></table></details><details><summary>Come</summary>"
        '<table><tr><td align="justify"><b>Come.</b> Testo due'
        " {% if is_state('x', 'on') %}Acceso{% endif %}\r\n"
        '    <font color="red">Molto rosso</font> </td></tr></table>\r\n'
        "\r\n"
        "\r\n"
        "    </details><details><summary>Fuori</summary>\r\n"
        "\r\n"
        "\r\n"
        "    <b>Fuori.</b> Un capoverso\r\n"
        "    markdown.\r\n"
        "\r\n"
        "\r\n"
        "    </details></blockquote>\r\n"
        "\r\n"
        "\r\n"
        "    </details>\r\n"
        "\r\n"
        "\r\n"
        "    <details><summary><b>2 Due</b></summary> Solo testo. </details>\r\n"
        "b: 1\r\n"
    )
    assert [(p.voce, p.titolo) for p in pezzi] == [
        (1, "Che cos'è"), (1, "Come"), (1, "Fuori"), (1, None)
    ]
    assert togli_sottomenu(nuovo) == _PANNELLO
    letto = yaml.safe_load(nuovo)["a"]["content"]
    assert togli_sottomenu(letto) == yaml.safe_load(_PANNELLO)["a"]["content"]
    assert "</summary>\n\n<b>Fuori.</b>" in letto
    # la fine scritta: niente fine del gruppo in fondo alla voce
    fine = (*_SOTTOMENU_PICCOLI[:2], Sottomenu(1, "<b>Fuori.</b>", None))
    nuovo, pezzi = inserisci_sottomenu(_PANNELLO, fine)
    assert [p.titolo for p in pezzi] == ["Che cos'è", "Come", None]
    assert "</details></blockquote>\r\n\r\n\r\n    <b>Fuori.</b>" in nuovo
    assert inserisci_sottomenu(_PANNELLO, ()) == (_PANNELLO, [])


@pytest.mark.parametrize(
    ("sottomenu", "motivo"),
    [
        ((Sottomenu(3, "Testo", "T"),), "voce 3 del Pannello Informazioni non trovata"),
        ((Sottomenu(1, "Assente", "A"),), "trovato 0 volte"),
        ((Sottomenu(1, "Testo", "T"),), "trovato 2 volte"),
        (_SOTTOMENU_PICCOLI[1::-1], "fuori ordine"),
        ((Sottomenu(1, "<b>Come.</b>", None),), "la fine dei sottomenu non è l'ultima"),
        (
            (Sottomenu(1, "<b>Come.</b>", None), Sottomenu(1, "<b>Fuori.</b>", "F")),
            "la fine dei sottomenu non è l'ultima",
        ),
        ((Sottomenu(1, "Acceso", "A"),), "dentro un tag, un modello o un blocco Jinja"),
        ((Sottomenu(1, "justify", "J"),), "dentro un tag, un modello o un blocco Jinja"),
        ((Sottomenu(1, "rosso", "R"),), "dentro '<table><tr><td align=\"justify\"><font"),
        ((Sottomenu(1, "markdown.", "M"),), "dentro un blocco markdown che non è HTML"),
    ],
)
def test_sottomenu_non_inseribile(sottomenu: tuple[Sottomenu, ...], motivo: str) -> None:
    """Un inizio che non è nella sua voce una volta sola, fuori ordine, dentro un tag, un
    modello o un blocco Jinja, dentro un contenitore diverso da quelli previsti o dentro un
    capoverso del markdown, o la fine del gruppo non per ultima, fermano la traduzione."""
    with pytest.raises(NonTraducibile, match=re.escape(motivo)):
        inserisci_sottomenu(_PANNELLO, sottomenu)


# ------------------------------------------------------------- Segnale Luminoso (10.3)
FINESTRA_SEGNALE = SEGNALE[segnale.OGGETTO_FINESTRA]
INVIO_SEGNALE = SEGNALE[segnale.OGGETTO_INVIO]


def _schede_con(config: Any, condizione) -> list[Mapping[str, Any]]:
    """Le schede e righe (mappe) della configurazione per cui ``condizione`` è vera."""
    trovate = []
    if isinstance(config, Mapping):
        if condizione(config):
            trovate.append(config)
        for valore in config.values():
            trovate += _schede_con(valore, condizione)
    elif isinstance(config, list):
        for valore in config:
            trovate += _schede_con(valore, condizione)
    return trovate


def _finestra(config: Any, entita: str) -> tuple[list[Any], int]:
    """(elenco, posizione) della finestra di Opzioni che si apre con l'interruttore
    ``entita``: la scheda ``conditional`` con la sola condizione su di lui."""
    trovate = []

    def visita(nodo: Any) -> None:
        if isinstance(nodo, list):
            for i, voce in enumerate(nodo):
                if isinstance(voce, Mapping) and voce.get("conditions") == [
                    {"condition": "state", "entity": entita, "state": "on"}
                ]:
                    trovate.append((nodo, i))
                visita(voce)
        elif isinstance(nodo, Mapping):
            for valore in nodo.values():
                visita(valore)

    visita(config)
    (trovata,) = trovate
    return trovata


def test_pulsante_della_finestra_nel_pie_di_pagina(schede) -> None:
    """Il piè di pagina di Opzioni (uno solo, l'unico con il pulsante della finestra Audio) ha
    un settimo pulsante, l'ultimo, subito dopo quello dell'audio: la Finestra Segnale
    Luminoso, un interruttore senza tap_action come gli altri."""
    oggi, domani = schede
    audio = "switch.vmc_master_opzione_finestra_audio"
    (opzioni,) = _schede_con(
        domani,
        lambda c: c.get("type") == "buttons"
        and {"entity": audio} in (c.get("entities") or []),
    )
    assert opzioni["entities"][-2:] == [{"entity": audio}, {"entity": FINESTRA_SEGNALE}]
    assert len(opzioni["entities"]) == 7
    (scheda,) = _schede_con(domani, lambda c: c.get("footer") is opzioni)
    assert scheda["title"] == "Opzioni"
    (di_oggi,) = _schede_con(
        oggi,
        lambda c: c.get("type") == "buttons"
        and {"entity": "input_boolean.vmc_master_opzione_finestra_audio"}
        in (c.get("entities") or []),
    )
    assert len(di_oggi["entities"]) == 6


def test_finestra_segnale_luminoso(schede) -> None:
    """La finestra «Opzioni - Segnale Luminoso» viene subito dopo la finestra Audio, fatta
    come lei (vertical-stack con una scheda entities, state_color, senza interruttore
    generale): le righe nell'ordine di ``segnale.ENTITA``, con l'ora dell'ultimo cambio
    (l'Ora Fine senza, il Segnale Luminoso in Corso con l'ora dell'ultimo cambio di stato), poi
    Prova e Profilo, pulsanti con conferma come quelli dell'audio. Si vede solo con la Finestra
    Segnale Luminoso su ON."""
    _oggi, domani = schede
    elenco, i = _finestra(domani, "switch.vmc_master_opzione_finestra_audio")
    assert _finestra(domani, FINESTRA_SEGNALE) == (elenco, i + 1)
    assert i + 2 == len(elenco)
    audio, nuova = elenco[i]["card"], elenco[i + 1]["card"]
    assert set(nuova) == set(audio) == {"type", "cards"}
    assert nuova["type"] == audio["type"] == "vertical-stack"
    ((scheda,), (scheda_audio,)) = nuova["cards"], audio["cards"]
    assert {k: v for k, v in scheda.items() if k != "entities"} == {
        "type": "entities",
        "title": "Opzioni - Segnale Luminoso",
        "state_color": True,
        "show_header_toggle": False,
    }
    assert set(scheda) == set(scheda_audio)
    righe = scheda["entities"]
    assert [r["entity"] for r in righe] == list(ENTITA_SEGNALE[1:])
    s = segnale
    assert {r["entity"]: r.get("secondary_info") for r in righe[:7]} == {
        SEGNALE[s.OGGETTO_INVIO]: "last-updated",
        SEGNALE[s.OGGETTO_LAMPADINA]: "last-updated",
        SEGNALE[s.OGGETTO_STATI]: "last-updated",
        SEGNALE[s.OGGETTO_LUMINOSITA]: "last-updated",
        SEGNALE[s.OGGETTO_INIZIO]: "last-updated",
        SEGNALE[s.OGGETTO_FINE]: None,
        SEGNALE[s.OGGETTO_IN_CORSO]: "last-changed",
    }
    assert all(set(r) <= {"entity", "secondary_info"} for r in righe[:7])
    profilo_audio = next(
        r for r in scheda_audio["entities"] if r.get("entity") == "button.vmc_master_audio_profilo"
    )
    conferme = {
        # 10.3.2: le 8 situazioni della Prova, 24 s in tutto (tests/test_v1032_testi.py)
        SEGNALE[s.OGGETTO_PROVA]: (
            "Vuoi Procedere? La lampadina mostra in fila gli 8 segnali del Segnale Luminoso (3 s"
            " ciascuno, 24 s in tutto) e poi torna com'era."
        ),
        SEGNALE[s.OGGETTO_PROFILO]: "Vuoi Procedere?",
    }
    for riga in righe[7:]:
        entita = riga["entity"]
        assert riga == {
            **profilo_audio,
            "entity": entita,
            "tap_action": {
                "action": "perform-action",
                "perform_action": "button.press",
                "target": {"entity_id": entita},
                "confirmation": {"text": conferme[entita]},
            },
        }
    assert (
        f"{len(s.SITUAZIONI)} segnali del Segnale Luminoso ({s.PROVA_SECONDI} s ciascuno,"
        f" {len(s.SITUAZIONI) * s.PROVA_SECONDI} s in tutto)"
    ) in conferme[SEGNALE[s.OGGETTO_PROVA]]
    # la finestra si vede solo con il suo interruttore su ON
    (condizioni,) = [e for e in nativi.condizioni(domani) if any(_nuova(c) for c in e)]
    for stato, visibile in (("on", True), ("off", False)):
        stati = {FINESTRA_SEGNALE: (stato, {})}
        assert all(nativi.vero(c, stati) for c in condizioni) is visibile
    assert not all(nativi.vero(c, {}) for c in condizioni)


def test_blocchi_nuovi_dichiarati() -> None:
    """I blocchi nuovi: ognuno una voce di un elenco, con soli nomi di domani di entità
    native; dopo voci con nomi di oggi."""
    for blocco in BLOCCHI_NUOVI:
        (voce,) = yaml.safe_load("\n".join(blocco.righe))
        assert isinstance(voce, Mapping)
        nomi = set(_nomi(voce, DOMINI_DI_DOMANI + SOLO_DI_OGGI)) - SERVIZI_DI_DOMANI
        assert nomi and nomi <= set(ENTITA_SEGNALE), nomi
        assert set(_nomi(blocco.dopo, SOLO_DI_OGGI)) <= set(mappa_fase_1())


def test_aggiunte_soltanto_inserite(senza_sottomenu) -> None:
    """I testi aggiunti sono soltanto inseriti: confrontate riga per riga con la scheda senza
    testi aggiunti (tutte e due senza sottomenu), le righe nuove sono le righe intere di
    ``AGGIUNTE`` (con il rientro del testo) e ogni riga cambiata è la riga di prima con il
    testo aggiunto nel rigo; nient'altro cambia."""
    senza = traduci(aggiunte=(), sottomenu=()).testo.split("\r\n")
    con = senza_sottomenu.testo.split("\r\n")
    (indice,) = [r for r in con if "<strong>Indice:</strong>" in r]
    rientro = " " * (len(indice) - len(indice.lstrip(" ")))
    # le righe intere, ognuna una volta sola, con il rientro del Pannello Informazioni
    resto = list(con)
    for aggiunta in (a for a in AGGIUNTE if a.righe):
        blocco = [f"{rientro}{r}" if r else "" for r in aggiunta.righe]
        posti = [k for k in range(len(resto)) if resto[k : k + len(blocco)] == blocco]
        assert len(posti) == 1, aggiunta.dopo
        del resto[posti[0] : posti[0] + len(blocco)]
    # le altre righe: quelle di prima, 4 con un testo aggiunto nel rigo
    assert len(resto) == len(senza)
    nel_rigo = [a.nuovo for a in AGGIUNTE if a.nuovo]
    cambiate = []
    for vecchia, nuova in zip(senza, resto, strict=True):
        if vecchia != nuova:
            (aggiunto,) = [
                n
                for n in nel_rigo
                if any(nuova == vecchia[:k] + n + vecchia[k:] for k in range(len(vecchia) + 1))
            ]
            cambiate.append(aggiunto)
    assert sorted(cambiate) == sorted(nel_rigo) and len(nel_rigo) == 4


async def test_spie_del_segnale_luminoso(hass: HomeAssistant, schede) -> None:
    """Voce 16 «Spie e Interruttori ON»: con la Finestra Segnale Luminoso su ON compare la sua
    riga nel riquadro SCHEDE (anche se è l'unica accesa), con l'Invio Segnale Luminoso su ON
    la sua riga nel riquadro AUTOMAZIONI, accanto a quelle dell'audio; spenti, il Pannello
    Informazioni è quello senza le due righe."""
    _oggi, domani = schede
    pannello = _pannello(domani)
    stati = nativi.leggi_stati()
    nativi_ = {
        **{e: v for e, v in stati.items() if e.split(".", 1)[0] in ("sensor", "binary_sensor")},
        **nativi.stati_nativi(stati),
    }
    spenti = {
        e: ("off", a) if e.split(".", 1)[0] in ("switch", "binary_sensor") else (s, a)
        for e, (s, a) in nativi_.items()
    }
    riga_finestra = "vmc_master_opzione_finestra_segnale_luminoso: On <br>"
    riga_invio = "vmc_master_segnale_luminoso: On <br>"
    resi = {}
    for nome, accesi in (
        ("spenti", {}),
        ("finestra", {FINESTRA_SEGNALE: ("on", {})}),
        ("invio", {INVIO_SEGNALE: ("on", {})}),
    ):
        await _carica(hass, {**spenti, **accesi})
        resi[nome] = Template(pannello, hass).async_render(parse_result=False)
    assert "<b>SCHEDE</b>" not in resi["spenti"]
    assert "<b>AUTOMAZIONI" not in resi["spenti"]
    assert riga_finestra not in resi["spenti"] and riga_invio not in resi["spenti"]
    schede_ = resi["finestra"].split("<b>SCHEDE</b></summary>", 1)[1].split("</pre>", 1)[0]
    assert schede_.strip() == riga_finestra
    automazioni = resi["invio"].split("[Interruttori]</b></summary>", 1)[1]
    assert automazioni.split("</pre>", 1)[0].strip() == riga_invio
    for nome, riga in (("finestra", riga_finestra), ("invio", riga_invio)):
        assert resi[nome].count(riga) == 1
        assert "<b>AUTOMAZIONI" in resi[nome] or nome == "finestra"
    # accanto alle righe dell'audio, nello stesso ordine della finestra
    tutto = {**nativi_, FINESTRA_SEGNALE: ("on", {}), INVIO_SEGNALE: ("on", {})}
    tutto["switch.vmc_master_opzione_finestra_audio"] = ("on", {})
    tutto["switch.vmc_master_notifica_audio"] = ("on", {})
    await _carica(hass, tutto)
    reso = Template(pannello, hass).async_render(parse_result=False)
    assert f"vmc_master_opzione_finestra_audio: On <br>{riga_finestra}" in reso
    assert f"vmc_master_notifica_audio: On <br>{riga_invio}</pre>" in reso


def test_sette_profili(schede) -> None:
    """Voce 15: i 7 Profili in fila, il 7° (Segnale Luminoso) con i valori di
    ``nativa/segnale.py``, che dalla 10.3.1 accende l'Invio e non cambia la lampadina (la
    notifica per sceglierla, 10.3.2, solo se l'Invio era spento); i Valori impostabili del
    Segnale Luminoso; nessun «6 Profili» resta (Panic Button e Profilo Inizializzazione dicono
    7, il Profilo Inizializzazione con l'elenco dei Profili)."""
    _oggi, domani = schede
    voce = " ".join(_voci_del_pannello(_pannello(domani))[15].split())
    posti = [voce.index(f"<strong>{n}° VMC Master - Profilo {p}") for n, p in enumerate(PROFILI, 1)]
    assert posti == sorted(posti)
    s = segnale
    riquadro = voce[posti[6] : voce.index("<strong>Nota VMC Master - Pulisci cronologia Audio")]
    for parte in (
        f"la fascia oraria del Segnale Luminoso dalle {s.PROFILO_INIZIO[:5]} alle"
        f" {s.PROFILO_FINE[:5]}",
        f"la {s.NOME_LUMINOSITA} al {s.PROFILO_LUMINOSITA} %",
        f"gli Stati Segnalati su «{s.PROFILO_STATI}»",
        "On, l'Invio del Segnale Luminoso",
        "Non cambia la lampadina scelta. Se la lampadina manca e l'Invio era spento,",
        "con la VMC ON-Line una notifica chiede di sceglierla.",
    ):
        assert parte in riquadro, parte
    assert (s.PROFILO_INIZIO, s.PROFILO_FINE, s.PROFILO_LUMINOSITA) == ("08:00:00", "21:00:00", 60)
    assert f"[{s.NOME_LUMINOSITA}] da 5 a 100 % (passo 5)" in voce
    assert "orari di inizio e fine del Segnale Luminoso in ore e minuti" in voce
    assert (s.LUMINOSITA_MIN, s.LUMINOSITA_MAX, s.LUMINOSITA_PASSO) == (5, 100, 5)
    testi = [" ".join(t.split()) for t in _stringhe(domani)]
    assert not any("6 Profili" in t for t in testi)
    assert sum(t.count("7 Profili sopra Esposti") for t in testi) == 2
    assert (
        "Attiva i 7 Profili sopra Esposti (Elementi Chimici, Umidità Interna di Avvio, Lim. Δ P."
        " di Rugiada, Calendario, Free Heating/Cooling, Audio e Segnale Luminoso), Azzera"
        in voce
    )
    assert "Disattiva i 7 Profili sopra Esposti, Arresta subito la VMC" in voce


# Le situazioni del Segnale Luminoso come le ha approvate il proprietario (01-12-2026)
COLORI_APPROVATI = [
    ("Verde fisso", "VMC in funzione senza allerte"),
    ("Verde, respiro lento (4 s)", "Velocità 0 senza allerte"),
    ("Azzurro fisso", "Allerta Umidità"),
    ("Rosso fisso", "Allerta CO₂/VOC"),
    ("Giallo fisso", "Congelamento o Δ Temp. con la VMC in funzione"),
    (
        "Giallo, lampeggio veloce (1 s)",
        "VMC ferma per Congelamento, Δ Temp., P. di Rugiada o Free arrestato",
    ),
    ("Giallo, respiro lento", "VMC ferma con un'altra allerta"),
    # 10.3.2: anche durante il ripristino della velocità dopo un Black-Out, come la gif;
    # 10.3.7 (decisione del proprietario «Sì, viola come la gif»): anche con la Spia Comando
    # non eseguito del Calendario accesa e la VMC ON-Line, come la gif
    (
        "Viola, lampeggio veloce",
        "VMC OFF-Line o Non disponibile, anche durante un Black-Out e il ripristino della"
        " velocità in uso prima del Black-Out; VMC ON-Line con la Spia Comando non eseguito del"
        " Calendario accesa: la VMC risponde in rete ma la sua velocità non si legge, la Fascia"
        " riparte da sola appena la velocità torna leggibile (voce 12), non serve fare nulla",
    ),
]


def test_voce_23_segnale_luminoso(schede) -> None:
    """La voce 23 «Segnale Luminoso», in fondo al Pannello Informazioni: quattro sottomenu
    (Che cos'è, Colori, Come si imposta, Note), la tabella dei colori di
    ``segnale.SITUAZIONI``, i nomi delle entità fra parentesi quadre (quelli di
    ``nativa/segnale.py``, anche senza la parte prima del trattino), nessun entity_id e
    nessuna Velocità 1 (il Black-Out dice solo il colore)."""
    _oggi, domani = schede
    voci = _voci_del_pannello(_pannello(domani))
    assert list(voci)[-1] == 23
    voce = voci[23]
    assert " ".join(voce.split()).startswith(
        "<details> <summary><b>23 Segnale Luminoso</b></summary>"
    )
    assert [s.titolo for s in SOTTOMENU if s.voce == 23] == [
        "Che cos'è", "Colori", "Come si imposta", "Note"
    ]
    assert QUANDO_SEGNALE.keys() == segnale.SITUAZIONI.keys()
    assert colori_segnale() == COLORI_APPROVATI
    celle = re.findall(r"<tr><td[^>]*>([^<]+)</td><td[^>]*>([^<]+)</td></tr>", voce)
    assert celle == COLORI_APPROVATI
    s = segnale
    nomi = {s.NOME_FINESTRA, s.NOME_INVIO, s.NOME_LAMPADINA, s.NOME_STATI, s.NOME_LUMINOSITA,
            s.NOME_INIZIO, s.NOME_FINE, s.NOME_IN_CORSO, s.NOME_PROVA}
    tra_quadre = set(re.findall(r"\[([^\]]+)\]", voce))
    assert tra_quadre == {
        "Finestra Segnale Luminoso",
        "Invio Segnale Luminoso", "Seleziona Lampadina Segnale Luminoso", "Ora Inizio",
        "Ora Fine", "Stati Segnalati", "Luminosità Lampadina", "Segnale Luminoso in Corso",
        "Prova Segnale Luminoso",
    }
    assert all(any(n == q or n.endswith(f" - {q}") for n in nomi) for q in tra_quadre)
    assert not _nomi(voce, DOMINI_DI_DOMANI + SOLO_DI_OGGI) and "vmc_" not in voce
    assert "Velocità 1" not in voce
    for parte in (
        # decisione 1 (in attesa): non «spenta di partenza» (tests/test_v1032_testi.py)
        "voce 22", "in una VMC nuova il Profilo Inizializzazione automatico accende [Invio"
        " Segnale Luminoso]", "Ogni VMC ha la sua lampadina",
        "in funzione la luce è fissa; con la VMC ferma «respira»", "solo le lampadine a"
        " colori", "può andare oltre la mezzanotte",
        f"«{s.TUTTI_GLI_STATI}» o «{s.SOLO_ALLERTE}»",
        "torna com'era", "va in pausa fino al prossimo cambio di stato della VMC",
        # 10.3.2: la notifica solo con l'Invio acceso, la Prova con le 8 situazioni
        "compare una sola notifica, che sparisce scegliendo la lampadina o spegnendo",
        f"{s.PROVA_SECONDI} s ciascuno", f'<ha-icon icon="{s.ICONA_FINESTRA}"></ha-icon>',
        f"gli {len(s.SITUAZIONI)} segnali della tabella",
    ):
        assert parte in " ".join(voce.split()), parte


# ------------------------------------------------------------------ passi della 10.3
_ELENCO_YAML = (
    "a:\r\n"
    "  entities:\r\n"
    "    - entity: input_boolean.x\r\n"
    "    - entity: input_boolean.y\r\n"
    "  b: 1\r\n"
)
_MAPPA_XY = Mappa({"input_boolean.x": "switch.x", "input_boolean.y": "switch.y"})
_BLOCCO_Z = ("- entity: switch.z", "  name: Z")


def test_blocco_nuovo() -> None:
    """Un blocco nuovo entra dopo la sua voce, con il suo rientro: dopo l'ultima voce
    dell'elenco, dopo la sua ultima riga; dopo un'altra voce, prima della voce che segue."""
    dopo_y = BloccoNuovo("entities", {"entity": "input_boolean.y"}, _BLOCCO_Z)
    tradotta = traduci(_ELENCO_YAML, _MAPPA_XY, (), (), blocchi=(dopo_y,))
    assert tradotta.testo == (
        "a:\r\n"
        "  entities:\r\n"
        "    - entity: switch.x\r\n"
        "    - entity: switch.y\r\n"
        "    - entity: switch.z\r\n"
        "      name: Z\r\n"
        "  b: 1\r\n"
    )
    assert [m for m in tradotta.modifiche if m.tipo == "blocco nuovo"] == [
        Modifica(5, 1, "blocco nuovo", "entities", "{entity: input_boolean.y}", "- entity:"
                 " switch.z\n  name: Z")
    ]
    dopo_x = BloccoNuovo("entities", {"entity": "input_boolean.x"}, _BLOCCO_Z)
    tradotta = traduci(_ELENCO_YAML, _MAPPA_XY, (), (), blocchi=(dopo_x,))
    assert yaml.safe_load(tradotta.testo)["a"]["entities"] == [
        {"entity": "switch.x"}, {"entity": "switch.z", "name": "Z"}, {"entity": "switch.y"}
    ]
    # senza blocchi nuovi la scheda di prova non cambia
    assert "switch.z" not in traduci(_ELENCO_YAML, _MAPPA_XY, (), ()).testo


@pytest.mark.parametrize(
    ("scheda", "blocco", "motivo"),
    [
        (_ELENCO_YAML, BloccoNuovo("entities", {"entity": "input_boolean.w"}, _BLOCCO_Z),
         "trovata 0 volte"),
        (_ELENCO_YAML, BloccoNuovo("cards", {"entity": "input_boolean.y"}, _BLOCCO_Z),
         "trovata 0 volte"),
        (_ELENCO_YAML + "c:\r\n  entities:\r\n    - entity: input_boolean.y\r\n  d: 1\r\n",
         BloccoNuovo("entities", {"entity": "input_boolean.y"}, _BLOCCO_Z), "trovata 2 volte"),
        (_ELENCO_YAML, BloccoNuovo("entities", {"entity": "input_boolean.y"}, ("entity: z",)),
         "non è una voce di un elenco"),
        ("a:\r\n  entities: [{entity: input_boolean.y}]\r\n",
         BloccoNuovo("entities", {"entity": "input_boolean.y"}, _BLOCCO_Z),
         "non dopo una voce di un elenco"),
        (_ELENCO_YAML.replace("input_boolean.y\r\n", "input_boolean.y  # y\r\n"),
         BloccoNuovo("entities", {"entity": "input_boolean.y"}, _BLOCCO_Z),
         "non finisce a fine riga"),
        ("entities:\r\n- entity: input_boolean.y\r\nb: 1\r\n",
         BloccoNuovo("entities", {"entity": "input_boolean.y"}, _BLOCCO_Z),
         "l'elenco non finisce dopo la voce"),
    ],
)
def test_blocco_nuovo_non_inseribile(scheda: str, blocco: BloccoNuovo, motivo: str) -> None:
    """Una voce di oggi non trovata una volta sola (anche in un elenco con un'altra chiave), un
    blocco che non è una voce di un elenco, una voce di oggi fuori da un elenco a blocchi, che
    non finisce a fine riga o dopo cui l'elenco non finisce fermano la traduzione."""
    with pytest.raises(NonTraducibile, match=re.escape(motivo)):
        traduci(scheda, _MAPPA_XY, (), (), blocchi=(blocco,))


_TESTO_RIPIEGATO = "a: >-\r\n  uno due tre\r\n  quattro\r\nb: x\r\n"


def test_aggiunta() -> None:
    """Un testo aggiunto nel rigo entra subito dopo il suo testo di oggi; le righe intere
    entrano dopo la sua riga, con il rientro del testo (una riga vuota senza)."""
    tradotta = traduci(_TESTO_RIPIEGATO, Mappa({}), (), (), aggiunte=(Aggiunta("due", " 2"),))
    assert tradotta.testo == "a: >-\r\n  uno due 2 tre\r\n  quattro\r\nb: x\r\n"
    assert [(m.riga, m.colonna, m.tipo, m.posto, m.prima, m.dopo) for m in tradotta.modifiche] == [
        (2, 10, "aggiunta", "a", "due", " 2")
    ]
    righe = Aggiunta("uno due tre", righe=("", "cinque"))
    tradotta = traduci(_TESTO_RIPIEGATO, Mappa({}), (), (), aggiunte=(righe,))
    assert tradotta.testo == "a: >-\r\n  uno due tre\r\n\r\n  cinque\r\n  quattro\r\nb: x\r\n"
    assert yaml.safe_load(tradotta.testo) == {"a": "uno due tre\ncinque quattro", "b": "x"}
    assert [(m.riga, m.colonna, m.tipo, m.dopo) for m in tradotta.modifiche] == [
        (3, 1, "aggiunta", "\ncinque")
    ]


@pytest.mark.parametrize(
    ("scheda", "aggiunta", "motivo"),
    [
        (_TESTO_RIPIEGATO, Aggiunta("sei", " 6"), "trovata 0 volte"),
        (_TESTO_RIPIEGATO, Aggiunta("u", " 6"), "trovata 3 volte"),
        (_TESTO_RIPIEGATO.replace(">-", "|-"), Aggiunta("due", " 2"), "fuori da un testo"),
        (_TESTO_RIPIEGATO, Aggiunta("due", righe=("x",)), "righe aggiunte non a fine riga"),
        (_TESTO_RIPIEGATO, Aggiunta("due", " 2", ("x",)), "una sola delle due"),
        (_TESTO_RIPIEGATO, Aggiunta("due"), "una sola delle due"),
        (_TESTO_RIPIEGATO, Aggiunta("due", " 2\r\n  3"), "a capo nel testo aggiunto"),
        (_TESTO_RIPIEGATO, Aggiunta("tre", righe=("x\ny",)), "a capo nel testo aggiunto"),
        ("a: >-\r\n  uno", Aggiunta("uno", righe=("x",)), "righe aggiunte non a fine riga"),
    ],
)
def test_aggiunta_non_inseribile(scheda: str, aggiunta: Aggiunta, motivo: str) -> None:
    """Un testo di oggi non trovato una volta sola o fuori da un testo ripiegato, righe intere
    non a fine riga, un'aggiunta né nel rigo né in righe (o in tutti e due) e gli a capo nel
    testo aggiunto fermano la traduzione."""
    with pytest.raises(NonTraducibile, match=re.escape(motivo)):
        traduci(scheda, Mappa({}), (), (), aggiunte=(aggiunta,))


_ANCORA = next(iter(ELENCO_NUOVE))
# il modello di «Pulisci cronologia» ha il ramo delle entità escluse (vedi «esclusioni»)
_FINE_ELENCO = f"  ] -%}}\r\n{_RAMO}  A\r\n  {{%- else -%}}\r\n  B\r\n  {{%- endif -%}}\r\n"
_ELENCO_CON_ANCORA = (
    f"a: >-\r\n  {{%- set elenco = [\r\n    '{_ANCORA}',\r\n    'sensor.x'\r\n{_FINE_ELENCO}"
)


def test_voci_nuove_dell_elenco() -> None:
    """Le voci nuove entrano subito dopo la voce della loro entità, con il suo rientro e la
    virgola, una modifica per voce."""
    mappa = Mappa({_ANCORA: "switch.vmc_master_notifica_allerta_riepilogo", "sensor.x": "sensor.x"})
    tradotta = traduci(_ELENCO_CON_ANCORA, mappa, (), ())
    voci = "".join(f"    '{e}',\r\n" for e in ENTITA_SEGNALE)
    assert tradotta.testo == (
        "a: >-\r\n  {%- set elenco = [\r\n    'switch.vmc_master_notifica_allerta_riepilogo',"
        f"\r\n{voci}    'sensor.x'\r\n  ] -%}}\r\n  B\r\n"
    )
    nuove = [m for m in tradotta.modifiche if m.tipo == "voce nuova"]
    assert [(m.riga, m.colonna, m.posto, m.prima, m.dopo) for m in nuove] == [
        (4, 1, "elenco", _ANCORA, e) for e in ENTITA_SEGNALE
    ]


@pytest.mark.parametrize(
    ("scheda", "domani", "motivo"),
    [
        (
            f"a: >-\r\n  {{%- set elenco = [\r\n    'sensor.x',\r\n    '{_ANCORA}'\r\n{_FINE_ELENCO}",
            "switch.x",
            "voce tolta o ultima dell'elenco",
        ),
        (_ELENCO_CON_ANCORA, None, "voce tolta o ultima dell'elenco"),
        (
            f"a: >-\r\n  {{%- set elenco = [\r\n    'sensor.x'\r\n{_FINE_ELENCO}",
            "switch.x",
            "0 volte invece di 1",
        ),
    ],
)
def test_voci_nuove_non_inseribili(scheda: str, domani: str | None, motivo: str) -> None:
    """La voce dell'entità ultima dell'elenco o tolta, o un elenco senza la sua voce (con
    l'entità nella mappa) fermano la traduzione."""
    with pytest.raises(NonTraducibile, match=re.escape(motivo)):
        traduci(scheda, Mappa({_ANCORA: domani, "sensor.x": "sensor.x"}), (), ())
