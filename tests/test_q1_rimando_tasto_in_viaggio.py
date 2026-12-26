"""Quattro scelte Q1 (F7): il Rimando della Scelta aspetta anche il tasto della finestra Telecomando di prima letto solo
nel decimo del suo invio, e il tasto più vecchio della scelta di prima ancora nei comandi in viaggio (variabili
``tasto_prima_in_viaggio``, nuova ``tasto_vecchio_in_viaggio``, ``invio_tasto_di_prima``).

Foglio Logiche A27 N.B. «UNA VELOCITA' SCELTA DALL'APP AIR GUARD O DAL TELECOMANDO DELLA VMC CONTA DAL MOMENTO IN CUI E'
SCELTA, ANCHE SE HOME ASSISTANT LA LEGGE DOPO» e «UNA VELOCITA' SCELTA MENTRE UN COMANDO ... E' ANCORA IN VIAGGIO VERSO
LA VMC NON VIENE CANCELLATA: QUANDO IL COMANDO E' ARRIVATO LA SCELTA VIENE RIMANDATA»; il tasto premuto prima arriva
dopo e cancellerebbe la scelta dall'App (come già per il tasto di prima mai letto, 10.3.15 giro 8). Il Registro
Comandi e Scelte tiene in viaggio un tasto letto nello stesso decimo del suo invio («può essere di prima»).

Gemelli del primo campione a quattro scelte (codice 97403c4, finale = velocità del tasto, atteso = la scelta dall'App):
- ``X|UMID|s0|a6|L3.7|press|0|44.0|card_u|3|53.9|press|3|54.0|press|1|54.5``: tasto 3 annotato a 54,0 s, App 3 letta
  nello stesso decimo, App 1 letta a 55,0 s; il tasto arriva a 57,6 s e la VMC resta a 3;
- ``X|UMID|s0|a6|L3.7|press|0|44.0|card_u|6|52.4|press|0|53.2|press|1|54.2``: tasto 6 a 52,5 s mai letto, App 0 letta
  a 54,0 s, App 1 letta a 55,0 s; il tasto arriva a 56,1 s e la VMC resta a 6.

Il tasto più vecchio non contava con il tempo della VMC misurato su un tasto (la «t»): la scelta letta può essere
l'arrivo in ritardo di un tasto con la sua velocità premuto prima (``X|UMID|s3|a6|L3.7|card_u|1|44.0|press|1|44.9|press|6|
45.5|card_u|0|45.7``, giusto su 97403c4); da Quattro scelte Q2 (Q4B-5, con la decisione D1) conta anche con la «t».

Modelli resi da Home Assistant e dal codice tradotto della modalità nativa. Le prove «rilievo» falliscono sul codice
97403c4 e passano dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

import ast
import time

import pytest
from homeassistant.core import HomeAssistant

from .test_v10312_rimando import COMANDI, IN_VIAGGIO, LETTURE, _rendi, _rimando, _Stato


def _rimando_scelta(hass: HomeAssistant, prima: str, viaggio: str, letture: dict[int, float],
                    comandi: dict[int, float] | None = None, tempo: str = "4.0") -> tuple[int, float]:
    """``tasto_prima_in_viaggio`` e ``invio_tasto_di_prima`` (secondi rispetto ad adesso, 0 = nessuno) del Rimando per
    la Velocità 1 dall'App letta adesso; ``prima`` = scelta di prima «codice|secondi|fonte» con i secondi rispetto ad
    adesso; ``viaggio``: comandi e tasti in viaggio («velocità@secondi», «@» in fondo = in dubbio); ``letture`` e
    ``comandi``: secondi rispetto ad adesso per velocità; ``tempo``: tempo della VMC (primo campo dei comandi in viaggio)."""
    ora = round(time.time(), 1)
    r = ["0.0"] * 8
    for k, v in letture.items():
        r[k] = str(round(ora + v, 1))
    hass.states.async_set(LETTURE, "|".join(r))
    c = ["0.0"] * 16
    for k, v in (comandi or {6: -7.0}).items():
        c[k] = c[8 + k] = str(round(ora + v, 1))
    hass.states.async_set(COMANDI, "|".join(c))
    parti = []
    for e in viaggio.split("|") if viaggio else []:
        v, t, *dubbio = e.split("@")
        parti.append(f"{v}@{round(ora + float(t), 1)}" + ("@" if dubbio else ""))
    hass.states.async_set(IN_VIAGGIO, "|".join([tempo, *parti]))
    codice, secondi, fonte = prima.split("|")
    prima = f"{codice}|{round(ora + float(secondi), 1)}|{fonte}"
    valori = {"trigger": {"from_state": _Stato(prima), "to_state": _Stato(f"00001|{ora}|lettura")}, "codice": "00001",
              "ts_scelta": ora, "invio_tasto_ripetuto": "0"}
    variabili = _rimando()["variables"]
    if "tasto_vecchio_in_viaggio" in variabili:
        # la variabile resa come lista (come la rende Home Assistant con i tipi nativi)
        valori["tasto_vecchio_in_viaggio"] = ast.literal_eval(
            _rendi(hass, variabili["tasto_vecchio_in_viaggio"], valori).strip())
    tasto = int(_rendi(hass, variabili["tasto_prima_in_viaggio"], valori).strip())
    valori["tasto_prima_in_viaggio"] = str(tasto)
    passo = [b for b in _rimando()["actions"] if isinstance(b, dict) and "invio_tasto_di_prima" in (b.get("variables") or {})]
    invio = float(_rendi(hass, passo[0]["variables"]["invio_tasto_di_prima"], valori).strip()) if passo else 0.0
    return tasto, (round(invio - ora, 1) if invio else 0.0)


async def test_rilievo_tasto_letto_nel_decimo_dell_invio(hass: HomeAssistant) -> None:
    """Tasto 3 di 1,0 s fa letto nello stesso decimo (App 3): è ancora in viaggio (su 97403c4 «-1»)."""
    assert _rimando_scelta(hass, "00003|-1.0|scheda", "3@-1.0@", {3: -1.0}) == (3, -1.0)


@pytest.mark.parametrize(("prima", "viaggio", "letture", "atteso"), [
    # tasto di prima: lettura 0,1 s dopo l'invio, tempo della VMC 4 s (la VMC non può averlo già eseguito)
    ("00003|-1.0|scheda", "3@-1.0@", {3: -0.9}, (3, -1.0)),
    # tasto più vecchio (scelta di prima l'App 0): lettura del 6 1 s dopo l'invio
    ("00000|-1.0|lettura", "6@-2.5@", {0: -1.0, 6: -1.5}, (6, -2.5)),
])
async def test_rilievo_tasto_letto_prima_del_tempo_della_vmc(hass: HomeAssistant, prima: str, viaggio: str,
                                                             letture: dict, atteso: tuple) -> None:
    """La velocità del tasto letta prima del tempo della VMC meno 1 secondo dall'invio è una scelta dall'App uguale al
    tasto (troppo_presto del Registro): il tasto è ancora in viaggio (su 97403c4 «-1»; X|UMID|s0|a6|L3.7|press|0|44.0|
    card_u|3|53.9|press|3|54.0|press|1|54.5)."""
    assert _rimando_scelta(hass, prima, viaggio, letture) == atteso


async def test_rilievo_tasto_piu_vecchio_della_scelta_di_prima(hass: HomeAssistant) -> None:
    """Tasto 6 di 2,5 s fa mai letto, scelta di prima l'App 0 letta 1 s fa: il Rimando aspetta il tasto 6, con la sua
    ora (su 97403c4 «-1»)."""
    assert _rimando_scelta(hass, "00000|-1.0|lettura", "6@-2.5@", {0: -1.0, 6: -3.0}) == (6, -2.5)


async def test_controllo_tasto_piu_vecchio_con_il_tempo_su_un_tasto(hass: HomeAssistant) -> None:
    """Lo stesso tasto 6 più vecchio della scelta di prima, mai letto, con il tempo della VMC misurato su un tasto (la
    «t», può essere troppo corto). Quattro scelte Q2 (Q4B-5): il Rimando lo aspetta anche con la «t» (su d7242df no,
    tests/test_q2_q4b5_rimando_tasto_vecchio.py): la Velocità 1 letta può essere l'arrivo in ritardo di un tasto 1
    premuto prima del tasto 6, ma con la decisione D1 (QC13 B esteso: l'arrivo vero del tasto può contare come una
    scelta nuova) il Rimando della Velocità 1 dopo il tasto 0 è ammesso
    (X|UMID|s3|a6|L3.7|card_u|1|44.0|press|1|44.9|press|6|45.5|card_u|0|45.7, giusto con il codice nuovo)."""
    assert _rimando_scelta(hass, "00000|-1.0|lettura", "6@-2.5@", {0: -1.0, 6: -3.0}, tempo="1.0t") == (6, -2.5)


@pytest.mark.parametrize(("nome", "prima", "viaggio", "letture", "comandi"), [
    # letto 3,2 s dopo l'invio (almeno il tempo della VMC meno 1 secondo): è il suo arrivo
    ("tasto più vecchio già letto", "00000|-1.0|lettura", "6@-4.5@", {0: -1.0, 6: -1.3}, None),
    ("comando dell'automazione", "00000|-1.0|lettura", "6@-2.5", {0: -1.0, 6: -3.0}, {6: -2.5}),
    ("più di 8 secondi", "00000|-1.0|lettura", "6@-8.5@", {0: -1.0, 6: -9.0}, None),
    ("tasto dopo la scelta di prima", "00000|-3.0|lettura", "6@-2.5", {0: -3.0, 6: -4.0}, None),
    ("tasto della velocità scelta", "00000|-1.0|lettura", "1@-2.5", {0: -1.0, 1: -4.0}, None),
    ("tasto di prima già letto", "00003|-4.0|scheda", "3@-4.0@", {3: -0.8}, None),
])
async def test_controllo_nessun_tasto(hass: HomeAssistant, nome: str, prima: str, viaggio: str, letture: dict,
                                      comandi) -> None:
    assert _rimando_scelta(hass, prima, viaggio, letture, comandi)[0] == -1, nome


@pytest.mark.parametrize("tempo", ["", "4.0t"])
async def test_controllo_tempo_non_noto_o_su_un_tasto(hass: HomeAssistant, tempo: str) -> None:
    """Con il tempo della VMC non noto o misurato su un tasto (la «t») la lettura dopo il decimo dell'invio è l'arrivo
    del tasto, come prima."""
    assert _rimando_scelta(hass, "00003|-1.0|scheda", "3@-1.0@", {3: -0.9}, tempo=tempo)[0] == -1
    assert _rimando_scelta(hass, "00000|-1.0|lettura", "6@-2.5@", {0: -1.0, 6: -1.5}, tempo=tempo)[0] == -1
