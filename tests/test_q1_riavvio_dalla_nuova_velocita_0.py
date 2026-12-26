"""Quattro scelte Q1 (F3): riavvio degli Inquinanti contato dalla Velocità 0 nuova, scelta con un tasto della finestra
Telecomando dopo un tasto di un'altra velocità premuto dopo la lettura della Velocità 0 e mai letto (passo nuovo in
testa al riavvio, evento ``spia_velocita_0_inquinanti_co2_voc``, variabile ``attesa_nuova_velocita_0``).

Foglio Logiche E6 «UN TASTO DELLA FINESTRA TELECOMANDO PREMUTO DURANTE L'ALLERTA ... VALE COME SCELTA ANCHE SE HOME
ASSISTANT NON L'HA LETTO», «UNA VELOCITA' 0 SCELTA DI NUOVO CON LA VMC GIA' FERMA, PRIMA DEL RIAVVIO, NON CAMBIA NULLA:
IL RIAVVIO SI CONTA DALLA PRIMA VELOCITA' 0» (qui la VMC non era già ferma: era passata alla velocità del tasto), F6
«CON GLI INQUINANTI IN CORSO LA VELOCITA' 0 ... GLI INQUINANTI LA RIAVVIANO A VELOCITA' 1 DOPO 8 SECONDI». Il modello
della Classe T conta il riavvio da quando Home Assistant conosce la Velocità 0 nuova (esecuzione del tasto).

Casi del primo campione a quattro scelte (codice 97403c4), tutti finale 0 atteso 1:
``X|CO2|s0|a2|L3.7|card_u|0|24.0|card_u|1|30.5|card_u|0|32.9|card_u|1|39.2``,
``X|CO2|s3|a2|L0.5|press|0|24.0|card_u|3|29.1|card_u|0|33.1|card_u|1|37.0``,
``X|CO2|s3|a2|L3.7|press|0|24.0|card_u|6|32.4|card_u|0|33.2|card_u|1|34.2``: il riavvio partiva 8 s dopo la prima
lettura della Velocità 0 (la VMC restava letta a 0: il tasto di mezzo e la Velocità 0 nuova mai letti) e il tasto 1
premuto dopo trovava la VMC «già a 1»: la Velocità 1 non era più una velocità cambiata (QC6 A).

Correzione: con l'ultima scelta il tasto della Velocità 0 e la scelta di prima un tasto di un'altra velocità premuto
dopo la lettura della Velocità 0 e mai letto, il riavvio aspetta 8 secondi dal tasto della Velocità 0 più il tempo
impiegato dalla VMC (al massimo 5 s; 5 s se non è noto o misurato su un tasto) e parte solo con la stessa ultima
scelta, la VMC ancora letta a Velocità 0 e gli Inquinanti ancora in allerta.

Modelli resi da Home Assistant e dal codice tradotto della modalità nativa (``_rendi``: stesso risultato). Le prove
«rilievo» falliscono sul codice 97403c4 (il passo non c'era) e passano dopo; le prove «controllo» passano dopo e
danno 0 (riavvio subito, come prima).
"""

from __future__ import annotations

from datetime import datetime, timezone

import pytest
from homeassistant.core import HomeAssistant

from .test_v10312_rimando import _rendi
from .test_v10313_osservazioni import _passo
from .test_v10315_qc2_velocita_imposta import COMANDI, IN_VIAGGIO, LETTURE, SCELTA, _metti

PRIMA = "input_text.vmc_master_scelta_di_prima"
ATTESA = "input_number.vmc_master_attesa_inquinanti_memoria"


ORA = 1797000100.0   # ora finta dell'evento (secondi interi)


def _attesa(hass: HomeAssistant, freezer, *, scelta: str = "00000|33.0|scheda", prima: str = "00001|30.5|scheda",
            letture: dict[int, float] | None = None, tempo: str = "4.0", adesso: float = 36.95) -> float:
    """Attesa del passo nuovo all'evento della Velocità 0 (``adesso``, secondi dello scenario); Velocità 0 letta a
    28,95 s (di base); ``scelta``/``prima`` con i secondi dello scenario; ``tempo`` = primo campo dei comandi in
    viaggio. Ritorna i secondi d'attesa da adesso."""
    passo = _passo("Velocità 0 scelta di nuovo con un tasto della finestra Telecomando dopo un tasto di un'altra")
    freezer.move_to(datetime.fromtimestamp(ORA, timezone.utc))   # ora ferma: l'attesa si conta da adesso
    t0 = round(ORA - adesso, 2)
    letture = {0: 28.95} if letture is None else letture
    _metti(hass, ATTESA, "8")
    for entita, testo in ((SCELTA, scelta), (PRIMA, prima)):
        if testo:
            c, s, f = testo.split("|")
            testo = f"{c}|{round(t0 + float(s), 2)}|{f}"
        _metti(hass, entita, testo)
    _metti(hass, LETTURE, "|".join(str(round(t0 + letture[i], 2)) if i in letture else "0.0" for i in range(8)))
    _metti(hass, COMANDI, "")
    _metti(hass, IN_VIAGGIO, tempo)
    reso = _rendi(hass, passo["variables"]["attesa_nuova_velocita_0"],
                  {"trigger": {"id": "spia_velocita_0_inquinanti_co2_voc", "platform": "template"},
                   # quattro scelte Q2 (D3): la variabile del passo dello scadere (0: nessuna rilettura allo scadere)
                   "qc5_ora_dello_scadere": 0})
    return float(reso.strip())


def test_rilievo_tasto_1_mai_letto_poi_tasto_0(hass: HomeAssistant, freezer) -> None:
    """Il primo caso: tasto 1 a 30,5 e tasto 0 a 33,0 mai letti, tempo della VMC 4 s: riavvio a 45,05 s."""
    assert _attesa(hass, freezer) == pytest.approx(33.0 + 0.05 + 8 + 4.0 - 36.95, abs=0.01)


@pytest.mark.parametrize(("tempo", "risposta"), [("", 5.0), ("1.0t", 5.0), ("7.0", 5.0), ("0.5", 0.5)])
def test_rilievo_tempo_della_vmc(hass: HomeAssistant, freezer, tempo: str, risposta: float) -> None:
    """Tempo della VMC non noto o misurato su un tasto: 5 s; al massimo 5 s."""
    assert _attesa(hass, freezer, tempo=tempo) == pytest.approx(33.0 + 0.05 + 8 + risposta - 36.95, abs=0.01)


@pytest.mark.parametrize(("scelta", "prima", "letture"), [
    # tasto di mezzo letto (la VMC è passata alla Velocità 0 di nuovo con una lettura: l'evento conta da lì)
    ("00000|33.0|scheda", "00001|30.5|scheda", {0: 28.95, 1: 31.0}),
    # tasto di mezzo premuto prima della lettura della Velocità 0 ed eseguito prima (quattro scelte Q2, Q4B-1: un tasto
    # eseguito dopo la lettura conta, tests/test_q2_q4b1_tasto_eseguito_dopo_la_lettura.py; prima 27,0 s, eseguito a
    # 31,0 s con il tempo di 4 s)
    ("00000|33.0|scheda", "00001|25.0|scheda", None),
    # Velocità 0 dall'App (lettura)
    ("00000|33.0|lettura", "00001|30.5|scheda", None),
    # scelta di prima dall'App
    ("00000|33.0|scheda", "00001|30.5|lettura", None),
    # scelta di prima un tasto della Velocità 0
    ("00000|33.0|scheda", "00000|30.5|scheda", None),
    # ultima scelta un tasto di un'altra velocità
    ("00003|33.0|scheda", "00001|30.5|scheda", None),
])
def test_controllo_riavvio_subito(hass: HomeAssistant, freezer, scelta: str, prima: str, letture) -> None:
    """Negli altri casi l'attesa è 0: il riavvio parte subito, come prima."""
    assert _attesa(hass, freezer, scelta=scelta, prima=prima, letture=letture) == 0


@pytest.mark.parametrize(("adesso", "attesa"), [
    # lettura della Velocità 0 da 7,0 s (meno di 8 - 0,5): l'evento è di una Velocità 0 di prima, il riavvio non parte
    (35.95, -1.0),
    # da 7,5 s: è l'evento di questa Velocità 0 (8 s, con le letture al decimo)
    (36.45, 33.0 + 0.05 + 8 + 4.0 - 36.45),
])
def test_rilievo_evento_di_una_velocita_0_di_prima(hass: HomeAssistant, freezer, adesso: float, attesa: float) -> None:
    """Evento in coda di una Velocità 0 letta prima (per esempio la Velocità 0 di prima, poi la VMC letta a un'altra
    velocità e di nuovo a 0 meno di 8 secondi fa): -1, il riavvio non parte (la Velocità 0 nuova ha il suo evento)."""
    assert _attesa(hass, freezer, adesso=adesso) == pytest.approx(attesa, abs=0.01)
