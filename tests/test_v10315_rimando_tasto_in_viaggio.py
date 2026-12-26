"""10.3.15, giro 8 (g8-c1, Classe C del controllo completo): scelta dall'App Air Guard (o dal telecomando della VMC)
dopo un tasto della finestra Telecomando ancora in viaggio verso una VMC lenta (G1a, G1b) e memoria dell'Umidità di una
scelta letta dopo il comando d'avvio (G5).

Foglio Logiche A27 N.B. «UNA VELOCITA' SCELTA MENTRE UN COMANDO DELL'AUTOMAZIONE E' ANCORA IN VIAGGIO ... NON VIENE
CANCELLATA: QUANDO IL COMANDO E' ARRIVATO LA SCELTA VIENE RIMANDATA», «VIENE LETTA E RIMANDATA», «CONTA L'ULTIMO TASTO
PREMUTO»; A21 (Umidità partita da Velocità 0: una velocità tenuta 4 secondi si memorizza, poi la Velocità 0 ferma la VMC).

G1a (es. C|CONG|s0|a2|L3.7|card_u|3|26.5|press|1|27.5, C|UMID|s3|a6|L3.7|card_u|1|85.0|press|0|85.9): tasto della finestra
Telecomando, poi una velocità dall'App letta prima che la VMC esegua il tasto. Il Rimando della Scelta guardava solo i
comandi dell'automazione in viaggio: il tasto arrivava dopo e cancellava la scelta dall'App, che non si rimandava mai.
Correzione (Rimando della Scelta, variabile ``tasto_prima_in_viaggio``): se lo stato precedente dell'Ultima Scelta è un
tasto della finestra Telecomando con un'altra velocità, premuto fino a 8 secondi prima e mai letto dopo, il Rimando aspetta
anche il suo arrivo (8 secondi dall'invio) e poi rimanda la scelta.

G1b (es. C|DELTA|s3|a2|L3.7|card_u|1|38.5|press|0|39.8): con il tasto ancora in viaggio la regola R2 della 10.3.14
(variabile ``tasto_non_eseguito`` del Registro Comandi e Scelte, XAT|300) prende ogni velocità letta prima della latenza
per una scelta fatta PRIMA del tasto: l'Ultima Scelta restava il tasto e la scelta dall'App si perdeva. Non vale se dopo
l'invio del tasto Home Assistant ha già riletto la velocità di prima (``riportata_dopo``: l'ora dell'ultima lettura uguale
è dopo il tasto): la velocità letta adesso è stata scelta DOPO il tasto, è l'Ultima Scelta e il Rimando la rimanda.

G5 (finestra G5 di g6-c, es. C|UMID|s0|a6|L0.5|card_u|1|38.5|card_u|0|43.0 e le scelte dall'App lette nel giro di
conferma): allo scadere dell'attesa (4 s) della memoria dell'Umidità di una velocità diversa da 0 la rilettura aspettava
fino a 12 secondi il comando non ancora letto (per esempio quello d'avvio, eseguito nello stesso istante della scelta):
la Velocità 0 scelta intanto faceva cadere l'evento, la velocità tenuta 4 secondi non si memorizzava e la VMC ripartiva.
Correzione (stessa regola della memoria della scelta del Δ Temp. e del Lim. Δ PdR, ``scelta_letta_dopo_il_comando``):
con la scelta dell'utente letta dopo l'invio del comando non si aspetta.

Su 8f13875 (base del giro 8) falliscono le prove con «rilievo» nel nome; passano quelle con «controllo».
"""

from __future__ import annotations

import ast
import time

import pytest
from homeassistant.core import HomeAssistant
from homeassistant.helpers.template import Template

from .test_v10312_rimando import LETTURE, _rendi, _rimando, _Stato
from .test_v10313_registro import INIZIO, SCELTA, _scelta, _scelte_lette, _sequenza
from .test_v10315_delta_ritorno_memoria import _aspetta

# --------------------------------------------------------------------------------------- 1. Registro (G1b, R2)
# VMC lenta (latenza 4,5 s, come R2_NUOVA di test_v10314_registro_tasti): tasto 2 della finestra a 20,0 s; Home
# Assistant rilegge la Velocità 1 di prima a 21,0 s (stessa velocità: cambia solo l'ora dell'ultima lettura); a 22,0 s
# legge la Velocità 4 scelta dall'App dopo la rilettura (quindi dopo il tasto), prima che la VMC esegua il tasto
BASE = [("lettura", 0.0, 3), ("comando", 1.0, 1), ("lettura", 5.5, 1), ("tasto", 20.0, 2)]


async def test_rilievo_scelta_dall_app_dopo_la_rilettura_della_velocita_di_prima(hass: HomeAssistant,
                                                                                  freezer) -> None:
    """La Velocità 4 letta dopo la rilettura della Velocità 1 (fatta dopo il tasto) è stata scelta dopo il tasto: è
    l'Ultima Scelta (su 8f13875 restava il tasto 2 e la scelta dall'App si perdeva)."""
    dopo = _sequenza(hass, freezer, [*BASE, ("lettura", 21.0, 1), ("lettura", 22.0, 4)])
    assert _scelta(dopo[-1][SCELTA]) == ("00004", "lettura")
    assert _scelte_lette(dopo) == ["00004"]


@pytest.mark.parametrize(("nome", "eventi", "attesa"), [
    # nessuna rilettura dopo il tasto: regola R2 della 10.3.14 (la velocità letta è stata scelta prima del tasto)
    ("senza rilettura", [*BASE, ("lettura", 22.0, 4)], ("00002", "scheda")),
    # la rilettura della Velocità 1 è arrivata prima del tasto: come sopra
    ("rilettura prima del tasto", [*BASE[:3], ("lettura", 19.5, 1), BASE[3], ("lettura", 22.0, 4)],
     ("00002", "scheda")),
    # lettura dopo la latenza: la VMC ha già eseguito il tasto, la velocità letta è una scelta (regola di sempre)
    ("dopo la latenza", [*BASE, ("lettura", 21.0, 1), ("lettura", 25.0, 4)], ("00004", "lettura")),
])
async def test_controllo_r2_come_prima(hass: HomeAssistant, freezer, nome: str, eventi: list[tuple],
                                       attesa: tuple[str, str]) -> None:
    dopo = _sequenza(hass, freezer, eventi)
    assert _scelta(dopo[-1][SCELTA]) == attesa, nome


# ------------------------------------------------------------------------------- 2. Rimando della Scelta (G1a)
def _tasto_prima(hass: HomeAssistant, prima: str, adesso: str, letture: dict[int, float] | None = None,
                 richiesta: bool = True) -> int:
    """``tasto_prima_in_viaggio`` del Rimando: Ultima Scelta passata da ``prima`` ad ``adesso`` («codice|secondi|fonte»,
    secondi rispetto a ora); ``letture``: velocità -> secondi della sua ultima lettura (rispetto a ora). Senza la
    variabile (su 8f13875) e ``richiesta`` falso: -1, nessun tasto di prima in viaggio (come prima)."""
    variabili = _rimando()["variables"]
    if not richiesta and "tasto_prima_in_viaggio" not in variabili:
        return -1
    assert "tasto_prima_in_viaggio" in variabili, "manca tasto_prima_in_viaggio nel Rimando della Scelta"
    ora = round(time.time(), 1)
    ore = [0.0] * 8
    ore[0] = round(ora - 100, 1)
    for v, t in (letture or {}).items():
        ore[v] = round(ora + t, 1)
    hass.states.async_set(LETTURE, "|".join(str(x) for x in ore))

    def stato(testo: str) -> str:
        c, t, f = testo.split("|")
        return f"0000{c}|{round(ora + float(t), 1)}|{f}"

    nuovo = stato(adesso)
    valori = {"trigger": {"from_state": _Stato(stato(prima)), "to_state": _Stato(nuovo)},
              "codice": nuovo.split("|")[0], "ts_scelta": float(nuovo.split("|")[1])}
    if "invio_tasto_ripetuto" in variabili:
        # tre scelte T1 (f3, gruppo B): invio del tasto ripetuto con la velocità della scelta di prima ancora in viaggio
        # (qui nessuno: 0), che serve a ``tasto_prima_in_viaggio``
        valori["invio_tasto_ripetuto"] = _rendi(hass, variabili["invio_tasto_ripetuto"], valori).strip()
    if "tasto_vecchio_in_viaggio" in variabili:
        # quattro scelte Q1 (F7): il tasto più vecchio ancora nei comandi in viaggio (lista [velocità, invio]), che serve
        # a ``tasto_prima_in_viaggio`` quando la scelta di prima non è un tasto in viaggio
        valori["tasto_vecchio_in_viaggio"] = ast.literal_eval(
            _rendi(hass, variabili["tasto_vecchio_in_viaggio"], valori).strip())
    return int(_rendi(hass, variabili["tasto_prima_in_viaggio"], valori).strip())


@pytest.mark.parametrize(("prima", "adesso", "letture", "atteso"), [
    ("3|-1.0|scheda", "1|0.0|lettura", None, 3),      # C|CONG|s0|a2|L3.7|card_u|3|26.5|press|1|27.5
    ("1|-0.9|scheda", "0|0.0|lettura", None, 1),      # C|UMID|s3|a6|L3.7|card_u|1|85.0|press|0|85.9
    ("6|-7.9|scheda", "3|0.0|lettura", {6: -9.0}, 6),  # letto l'ultima volta prima del tasto
])
async def test_rilievo_tasto_di_prima_in_viaggio(hass: HomeAssistant, prima: str, adesso: str,
                                                 letture: dict | None, atteso: int) -> None:
    """Scelta dall'App letta dopo un tasto della finestra Telecomando con un'altra velocità, premuto fino a 8 secondi
    prima e mai letto: il Rimando aspetta anche il tasto (su 8f13875 la variabile non c'era: niente da rimandare)."""
    assert _tasto_prima(hass, prima, adesso, letture) == atteso


@pytest.mark.parametrize(("nome", "prima", "adesso", "letture"), [
    ("tasto letto", "3|-1.0|scheda", "1|0.0|lettura", {3: -0.5}),
    ("tasto vecchio", "3|-8.5|scheda", "1|0.0|lettura", None),
    ("stessa velocità", "1|-1.0|scheda", "1|0.0|lettura", None),
    ("scelta di prima dall'App", "3|-1.0|lettura", "1|0.0|lettura", None),
    ("tasto dopo tasto", "3|-1.0|scheda", "1|0.0|scheda", None),
])
async def test_controllo_nessun_tasto_di_prima_in_viaggio(hass: HomeAssistant, nome: str, prima: str, adesso: str,
                                                          letture: dict | None) -> None:
    assert _tasto_prima(hass, prima, adesso, letture, richiesta=False) == -1, nome


async def test_rilievo_rimando_anche_con_il_solo_tasto_in_viaggio(hass: HomeAssistant) -> None:
    """La condizione «niente da rimandare» lascia passare la scelta con il solo tasto di prima in viaggio (nessun
    comando dell'automazione); su 8f13875 si fermava."""
    (condizione,) = [p for p in _rimando()["actions"] if str(p.get("alias", "")).startswith(
        "Nessun comando dell'automazione con un'altra velocità in viaggio") and p.get("condition") == "template"
        and "in_viaggio | length > 0" in str(p.get("value_template"))]
    testo = condizione["value_template"]
    # 10.3.15 giro 11 (QC5 A): «qc5_dopo_lo_scadere» vuota (nessun evento deciso allo scadere prima del tasto)
    valori = {"in_viaggio": [], "tasto_prima_in_viaggio": "3", "qc5_dopo_lo_scadere": ""}
    assert Template(testo, hass).async_render(valori) is True
    assert Template(testo, hass).async_render({**valori, "tasto_prima_in_viaggio": "-1"}) is False


# ------------------------------------------------------------------------------------------ 3. Umidità (G5)
UMIDITA = ["umidita_velocita_1", "umidita_velocita_2", "umidita_velocita_3", "umidita_velocita_4",
           "umidita_velocita_notturna", "umidita_velocita_iperventilazione", "umidita_velocita_free_cooling"]
LETTA_UMIDITA = {"umidita_velocita_1": 1, "umidita_velocita_2": 2, "umidita_velocita_3": 3, "umidita_velocita_4": 4,
                 "umidita_velocita_notturna": 6, "umidita_velocita_iperventilazione": 5,
                 "umidita_velocita_free_cooling": 7}


@pytest.mark.parametrize("evento", UMIDITA)
async def test_rilievo_memoria_dell_umidita_non_aspetta_il_comando(hass: HomeAssistant, freezer, evento: str) -> None:
    """Comando dell'Umidità (Notturna d'avvio) mandato 5 s fa e mai letto, scelta dell'App letta 1 s dopo l'invio: allo
    scadere della memoria (4 s) la rilettura non aspetta il comando (su 8f13875 aspettava fino a 12 s dall'invio)."""
    comando = 6 if LETTA_UMIDITA[evento] != 6 else 1
    assert _aspetta(hass, freezer, evento, comando=comando, letta=LETTA_UMIDITA[evento]) is False


@pytest.mark.parametrize(("nome", "comando", "letta", "scelta", "fonte", "scelta_dopo"), [
    ("letta prima del comando", 6, 3, None, "lettura", -1.0),
    ("tasto della finestra Telecomando", 6, 3, "00004", "scheda", 1.0),
    ("ultima scelta diversa dalla velocità letta", 6, 3, "00002", "lettura", 1.0),
    ("VMC letta a Velocità 0", 6, 0, None, "lettura", 1.0),
])
async def test_controllo_memoria_dell_umidita_si_aspetta_come_prima(hass: HomeAssistant, freezer, nome: str,
                                                                    comando: int, letta: int, scelta: str | None,
                                                                    fonte: str, scelta_dopo: float) -> None:
    assert _aspetta(hass, freezer, "umidita_velocita_3", comando=comando, letta=letta, scelta=scelta, fonte=fonte,
                    scelta_dopo=scelta_dopo) is True, nome
