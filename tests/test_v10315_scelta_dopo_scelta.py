"""10.3.15, giro 7 (Classe C del controllo completo: una allerta e due scelte): correzioni dei gruppi G2 e G1b e
proposta A del punto QC1 per il Congelamento.

G2 e QC1 (Congelamento, cella C6 «SE SI SCEGLIE VELOCITA' 0 NON CAMBIA NULLA ... E A FINE ALLERTA TORNA LA VELOCITA' DI
PRIMA», «A FINE ALLERTA: RIPRISTINO DELLA VELOCITA' IN USO»). Caso C|CONG|s3|a2|L0.5|card_u|1|9.0|card_u|0|13.4: VMC a
Velocità 3, tasto Velocità 1 della finestra Telecomando a 9,0 s (eseguito a 9,5 s, mai letto: è la velocità in uso
all'inizio del Congelamento, 10,0 s), poi tasto Velocità 0 durante l'allerta a 13,4 s. La memoria del Congelamento era la
Velocità 3 letta all'inizio; il ripristino di fine Congelamento correggeva la memoria con il tasto premuto prima, ma solo
se era ancora l'ultima scelta: il tasto 0 lo cancellava e a fine allerta tornava la Velocità 3 (atteso 1). Lo stesso con
una velocità scelta durante l'allerta e mai letta (tasto o App ancora in viaggio, QC1 proposta A:
C|CONG|s3|a2|L3.7|card_u|6|16.0|card_u|0|16.2, finale 3, atteso 6). Correzione nel Rimando della Scelta (variabile
``qc1_scelta_prima_dello_zero``): alla Velocità 0 scelta durante il Congelamento la scelta di prima (lo stato precedente
dell'Ultima Scelta, stesse regole del ripristino di fine Congelamento) diventa la memoria, se l'allerta non l'ha
memorizzata.

G1b (A27 N.B. «UNA VELOCITA' SCELTA MENTRE UN COMANDO DELL'AUTOMAZIONE E' ANCORA IN VIAGGIO ... NON VIENE CANCELLATA:
QUANDO IL COMANDO E' ARRIVATO LA SCELTA VIENE RIMANDATA»). Caso C|CONG|s3|a2|L3.7|press|3|26.5|press|6|27.9: ripristino
di fine Congelamento Velocità 3 mandato a 26,0 s (VMC lenta: eseguito a 29,7 s), Velocità 3 dall'App a 26,5 s (letta a
27,0 s), Velocità 6 dall'App a 27,9 s (letta a 28,0 s). La lettura della Velocità 3 a 27,0 s, 1 secondo dopo l'invio con
una VMC che ci mette circa 4 secondi, toglieva il ripristino dal viaggio (e la latenza diventava 1 secondo): il suo
arrivo a 29,7 s sembrava una scelta dell'utente e la Velocità 6 non si rimandava. Correzione nel Registro Comandi e
Scelte (variabile ``troppo_presto``): un comando o un tasto in viaggio letto prima della latenza meno 1 secondo dall'invio
resta in viaggio e la lettura della sua velocità non è una scelta (A27 N.B.: la stessa velocità di un comando ancora in
viaggio va persa).

Sul codice della base (529411f) falliscono le prove «rilievo» e le prove «controllo» della Velocità 0 durante il
Congelamento (la variabile del Rimando sulla base non c'è); passano le prove «controllo» del Registro.
"""

from __future__ import annotations

import time

import pytest
from homeassistant.core import HomeAssistant
from homeassistant.helpers.template import Template

from .test_v10312_rimando import (IN_VIAGGIO, LETTURE, _condizione_scelta_dall_app, _registro, _rendi, _rimando,
                                  _Stato, _variabili_registro, _ventola, _vero)

CHIAVI = ["0", "1", "2", "3", "4", "iperventilazione", "notturna", "freecooling"]
SPIA_GELO = "input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia"


def _memoria(k: int) -> str:
    return f"input_boolean.vmc_master_spia_velocita_{CHIAVI[k]}_congelamento"


def _imposta(hass: HomeAssistant, entita: str, stato: str, quando: float) -> None:
    # la modalità nativa legge le spie come binary_sensor (stesso nome)
    hass.states.async_set(entita, stato, timestamp=quando)
    hass.states.async_set(entita.replace("input_boolean.", "binary_sensor."), stato, timestamp=quando)


def _passi_rimando() -> list:
    """I passi del Rimando della Scelta, con quelli dentro un ciclo (quattro scelte Q7, FZ: la regola QC1 è in un ciclo)."""
    passi = []
    for p in _rimando()["actions"]:
        passi.append(p)
        if "repeat" in p:
            passi.extend(p["repeat"]["sequence"])
    return passi


def _modello_qc1() -> str:
    blocchi = [p["variables"] for p in _passi_rimando() if "variables" in p]
    trovati = [b["qc1_scelta_prima_dello_zero"] for b in blocchi if "qc1_scelta_prima_dello_zero" in b]
    assert trovati, "manca la variabile qc1_scelta_prima_dello_zero del Rimando della Scelta"
    return trovati[0]


def _qc1(hass: HomeAssistant, memoria: int, prima: str, codice: str = "00000", letture: dict[int, float] | None = None,
         allerta: str = "congelamento") -> str:
    """Velocità 0 (``codice``) scelta adesso, Congelamento iniziato 16 s fa con la memoria ``memoria``; ``prima`` = lo
    stato precedente dell'Ultima Scelta, con l'ora in secondi rispetto all'inizio («1|-1.0|scheda»)."""
    adesso = time.time()
    inizio = adesso - 16
    for k in range(8):
        _imposta(hass, _memoria(k), "on" if k == memoria else "off", inizio)
    _imposta(hass, SPIA_GELO, "on", inizio)
    v, ora, fonte = prima.split("|")
    ore = {i: 0.0 for i in range(8)}
    ore[memoria] = adesso - 100
    for i, t in (letture or {}).items():
        ore[i] = round(inizio + t, 1)
    hass.states.async_set(LETTURE, "|".join(str(ore[i]) for i in range(8)))
    variabili = {"trigger": {"from_state": _Stato(f"0000{v}|{round(inizio + float(ora), 1)}|{fonte}"),
                             "to_state": _Stato(f"{codice}|{round(adesso, 1)}|scheda")},
                 "codice": codice, "ts_scelta": round(adesso, 1), "allerta_scelta": allerta,
                 "repeat": {"first": True, "index": 1}}   # quattro scelte Q7 (FZ): il primo giro del ciclo della regola QC1
    return _rendi(hass, _modello_qc1(), variabili).strip()


@pytest.mark.parametrize(("memoria", "prima", "attesa"), [
    (3, "1|-1.0|scheda", "1"),       # G2: tasto premuto prima (velocità in uso), mai letto
    (3, "0|-1.0|scheda", "0"),       # G2: anche la Velocità 0 premuta prima
    (0, "6|-1.0|scheda", "notturna"),
    (3, "6|6.0|scheda", "notturna"),  # QC1 (proposta A): velocità scelta durante l'allerta e non memorizzata
    (3, "1|6.0|lettura", "1"),        # anche dall'App
])
async def test_rilievo_zero_durante_il_congelamento_dopo_un_altra_scelta(hass: HomeAssistant, memoria: int,
                                                                        prima: str, attesa: str) -> None:
    """La Velocità 0 scelta durante il Congelamento non cambia nulla: la scelta di prima diventa la memoria."""
    assert _qc1(hass, memoria, prima) == attesa


@pytest.mark.parametrize(("memoria", "prima", "codice", "letture", "allerta"), [
    (3, "3|-1.0|scheda", "00000", None, "congelamento"),     # scelta di prima uguale alla memoria
    (3, "1|-1.0|scheda", "00000", {1: -0.5}, "congelamento"),  # tasto premuto prima e letto prima dell'inizio
    (3, "1|-13.0|scheda", "00000", None, "congelamento"),   # più di 12 secondi prima dell'inizio
    (3, "1|-1.0|lettura", "00000", None, "congelamento"),   # App prima dell'inizio (letta: è già la memoria)
    (3, "0|0.0|scheda", "00000", None, "congelamento"),     # Velocità 0 nello stesso decimo dell'inizio
    (3, "1|-1.0|scheda", "00002", None, "congelamento"),    # la scelta adesso non è la Velocità 0
    (3, "1|-1.0|scheda", "00000", None, "delta"),           # nessun Congelamento in corso alla scelta
])
async def test_controllo_zero_durante_il_congelamento_senza_correzione(hass: HomeAssistant, memoria: int, prima: str,
                                                                      codice: str, letture: dict | None,
                                                                      allerta: str) -> None:
    """Negli altri casi la memoria del Congelamento resta com'è (decide il ripristino di fine Congelamento)."""
    assert _qc1(hass, memoria, prima, codice, letture, allerta) == ""


def _registro_lettura(hass: HomeAssistant, letta: int, dopo: float, latenza: float = 4.0,
                      tasto: bool = False) -> dict:
    """Lettura della velocità ``letta`` adesso; in viaggio il ripristino Velocità 3 mandato ``dopo`` secondi fa (o il
    tasto Velocità 3 della finestra Telecomando, ``tasto``), con la latenza (secondi fra invio e lettura dell'ultimo
    comando eseguito) ``latenza``."""
    adesso = round(time.time(), 1)
    invio = round(adesso - dopo, 1)
    letture = [0.0] * 8
    letture[0] = adesso - 20
    trigger = {"id": "lettura", "from_state": _Stato(_ventola(0)), "to_state": _Stato(_ventola(letta))}
    variabili = _variabili_registro(hass, trigger, letture, f"{latenza}|3@{invio}")
    variabili["ora"] = adesso
    variabili["comandi"] = [0.0, 0.0, 0.0, 0.0 if tasto else invio, 0.0, 0.0, 0.0, 0.0]
    for nome in ("troppo_presto", "spiegata", "arrivo_comando_gia_letto"):   # 10.3.15 giro 9: anche arrivo_comando_gia_letto
        if nome in _registro()["variables"]:
            testo = _registro()["variables"][nome]
            _rendi(hass, testo, variabili)
            variabili[nome] = Template(testo, hass).async_render(variabili)
    return variabili


async def test_rilievo_comando_in_viaggio_letto_troppo_presto(hass: HomeAssistant) -> None:
    """Velocità 3 letta 1 secondo dopo l'invio del ripristino Velocità 3, con una VMC che ci mette 4 secondi: è una
    scelta dall'App uguale al comando in viaggio (persa, A27 N.B.), il comando resta in viaggio."""
    variabili = _registro_lettura(hass, 3, 1.0)
    assert int(variabili["spiegata"]) == -1
    assert not _vero(hass, _condizione_scelta_dall_app(), variabili)


@pytest.mark.parametrize(("dopo", "latenza"), [(3.5, 4.0), (5.0, 4.0), (1.0, 1.0), (0.5, 1.0)])
async def test_controllo_comando_in_viaggio_letto_dopo_la_latenza(hass: HomeAssistant, dopo: float,
                                                                 latenza: float) -> None:
    """Letto almeno la latenza meno 1 secondo dopo l'invio (VMC veloce: sempre) il comando è eseguito come prima."""
    variabili = _registro_lettura(hass, 3, dopo, latenza)
    assert int(variabili["spiegata"]) == 0
    assert not _vero(hass, _condizione_scelta_dall_app(), variabili)


async def test_controllo_tasto_in_viaggio_letto_presto(hass: HomeAssistant) -> None:
    """Tre scelte T1 (f3, gruppo C1 di g1-umid): anche un tasto della finestra Telecomando in viaggio letto prima della
    latenza meno 1 secondo resta in viaggio, come un comando dell'automazione: la lettura è una scelta dall'App uguale al
    tasto, che può andare persa (QC13 B). Prima (giro 7) il tasto restava eseguito e la lettura lo toglieva dal viaggio
    con quelli mandati prima."""
    variabili = _registro_lettura(hass, 3, 1.0, tasto=True)
    assert int(variabili["spiegata"]) == -1
    assert not _vero(hass, _condizione_scelta_dall_app(), variabili)


async def test_controllo_altra_velocita_letta_e_una_scelta(hass: HomeAssistant) -> None:
    """Una velocità diversa da quella del comando in viaggio resta una scelta dall'App (rimandata all'arrivo)."""
    variabili = _registro_lettura(hass, 6, 1.0)
    assert int(variabili["spiegata"]) == -1
    assert _vero(hass, _condizione_scelta_dall_app(), variabili)
