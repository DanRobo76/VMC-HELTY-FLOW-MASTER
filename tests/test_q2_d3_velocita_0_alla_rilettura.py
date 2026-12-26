"""Quattro scelte Q2 (D3, opzione A): riavvio degli Inquinanti contato dalla prima rilettura a Velocità 0 dopo
l'esecuzione di un tasto della finestra Telecomando di un'altra velocità premuto dopo la lettura della Velocità 0 e mai
letto (evento ``spia_velocita_0_inquinanti_co2_voc``, variabile ``attesa_nuova_velocita_0``, ramo nuovo).

Foglio Logiche A27 N.B. «UNA VELOCITA' SCELTA DALL'APP AIR GUARD O DAL TELECOMANDO DELLA VMC CONTA DAL MOMENTO IN CUI E'
SCELTA, ANCHE SE HOME ASSISTANT LA LEGGE DOPO»; F6 «GLI INQUINANTI LA RIAVVIANO A VELOCITA' 1 DOPO 8 SECONDI». La
Velocità 0 scelta dall'App dopo il tasto, con la VMC già letta a 0, non è mai vista come un cambio: il primo istante che
Home Assistant conosce è la rilettura allo scadere dell'attesa (o una delle riletture che la seguono ogni 2 secondi
aspettando il tasto) dopo l'esecuzione del tasto, e il riavvio si conta da lì (decisione D3, opzione A).

Gemelli del giro Q1 (codice d7242df, 8 casi CO2), per esempio
``X|CO2|s3|a2|L3.7|press|0|24.0|card_u|3|27.0|press|0|31.5|card_u|1|35.0``: il riavvio partiva allo scadere degli 8
secondi dalla prima lettura della Velocità 0 e il tasto 1 premuto dopo trovava la VMC già a 1.

Con l'ultima scelta un tasto premuto dopo lo scadere (conta dopo, D2) il tasto mai letto è la scelta di prima; con il
tasto eseguito dopo lo scadere la prima rilettura dopo l'esecuzione è la prima a 2, 4, ... secondi dallo scadere.

Modelli resi da Home Assistant e dal codice tradotto della modalità nativa (``_rendi``: stesso risultato). Le prove
«rilievo» falliscono sul codice d7242df (il ramo non c'era, riavvio subito) e passano dopo; le prove «controllo» passano
su tutti e due.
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
LETTA = "sensor.vmc_master_status_ventola_lettura_codice_interpretato"

ORA = 1797000300.0   # ora finta dell'evento (secondi interi)


def attesa_al_riavvio(hass: HomeAssistant, freezer, *, scelta: str, prima: str, letture: dict[int, float],
                      tempo: str, adesso: float, scadere: float | None, letta: str = "Velocità 0") -> float:
    """Attesa del passo del riavvio all'evento della Velocità 0 (``adesso``, secondi dello scenario); ``scelta`` e
    ``prima`` «codice|secondi|fonte» con i secondi dello scenario; ``letture`` per velocità; ``tempo`` = primo campo
    dei comandi in viaggio; ``scadere`` = ora della rilettura allo scadere (None = nessuna: 0, come la variabile del passo dello scadere); ``letta`` = velocità letta
    adesso. Ritorna i secondi d'attesa da adesso."""
    passo = _passo("Velocità 0 scelta di nuovo con un tasto della finestra Telecomando dopo un tasto di un'altra")
    freezer.move_to(datetime.fromtimestamp(ORA, timezone.utc))
    t0 = round(ORA - adesso, 2)
    _metti(hass, ATTESA, "8")
    for entita, testo in ((SCELTA, scelta), (PRIMA, prima)):
        c, s, f = testo.split("|")
        _metti(hass, entita, f"{c}|{round(t0 + float(s), 2)}|{f}")
    _metti(hass, LETTURE, "|".join(str(round(t0 + letture[i], 2)) if i in letture else "0.0" for i in range(8)))
    _metti(hass, COMANDI, "")
    _metti(hass, IN_VIAGGIO, tempo)
    _metti(hass, LETTA, letta)
    variabili = {"trigger": {"id": "spia_velocita_0_inquinanti_co2_voc", "platform": "template"},
                 "qc5_ora_dello_scadere": 0 if scadere is None else round(t0 + scadere, 1)}
    reso = _rendi(hass, passo["variables"]["attesa_nuova_velocita_0"], variabili)
    return float(reso.strip())


def _attesa(hass: HomeAssistant, freezer, **kw) -> float:
    """Il primo gemello in piccolo: Velocità 0 dall'App letta a 26,0 s, tasto 3 a 27,0 s mai letto (eseguito a
    31,0 s con il tempo di 4 s), Velocità 0 dall'App dopo il tasto mai vista; scadere a 34,0 s, adesso."""
    argomenti = {"scelta": "00003|27.0|scheda", "prima": "00000|24.0|lettura", "letture": {0: 26.0}, "tempo": "4.0",
                 "adesso": 34.0, "scadere": 34.0} | kw
    return attesa_al_riavvio(hass, freezer, **argomenti)


# ------------------------------------------------------------------------------------------------------- rilievo
async def test_rilievo_rilettura_allo_scadere(hass: HomeAssistant, freezer) -> None:
    """Tasto eseguito prima dello scadere: il riavvio si conta dalla rilettura allo scadere (8 s, su d7242df 0)."""
    assert _attesa(hass, freezer) == pytest.approx(8.05, abs=0.01)


@pytest.mark.parametrize(("tempo", "invio", "adesso", "attesa"), [
    # tasto 3 a 31,0 s, VMC lenta 4 s: eseguito a 35,0 s, prima rilettura dopo a 36,0 s (2 s dallo scadere)
    ("4.0", 31.0, 36.0, 8.05),
    # eseguito a 36,0 s, nello stesso istante della rilettura: conta quella
    ("5.0", 31.0, 36.0, 8.05),
    # eseguito a 36,5 s: la rilettura dopo è a 38,0 s (tempo non noto: 5 s)
    ("", 31.5, 38.0, 8.05),
])
async def test_rilievo_tasto_eseguito_dopo_lo_scadere(hass: HomeAssistant, freezer, tempo: str, invio: float,
                                                     adesso: float, attesa: float) -> None:
    assert _attesa(hass, freezer, scelta=f"00003|{invio}|scheda", tempo=tempo, adesso=adesso) == pytest.approx(
        attesa, abs=0.01)


async def test_rilievo_evento_trattato_dopo(hass: HomeAssistant, freezer) -> None:
    """L'evento trattato dopo la rilettura (la rilettura ha aspettato 2 s un altro tasto): l'attesa si conta sempre
    dalla rilettura dopo l'esecuzione."""
    assert _attesa(hass, freezer, adesso=36.0) == pytest.approx(6.05, abs=0.01)


async def test_rilievo_ultima_scelta_dopo_lo_scadere(hass: HomeAssistant, freezer) -> None:
    """Ultima scelta un tasto premuto dopo lo scadere (conta dopo, D2): il tasto mai letto è la scelta di prima."""
    assert _attesa(hass, freezer, scelta="00001|34.5|scheda", prima="00003|27.0|scheda",
                   adesso=36.0) == pytest.approx(6.05, abs=0.01)


# ------------------------------------------------------------------------------------------------------ controllo
@pytest.mark.parametrize(("nome", "argomenti"), [
    ("nessuna rilettura allo scadere", {"scadere": None}),
    ("VMC letta a un'altra velocità", {"letta": "Velocità 3"}),
    ("tasto letto dopo l'invio", {"letture": {0: 26.0, 3: 31.5}}),
    ("tasto premuto prima della lettura e già eseguito", {"scelta": "00003|20.0|scheda"}),
    ("tasto non ancora eseguito", {"scelta": "00003|31.0|scheda", "adesso": 34.0}),
    ("ultima scelta dall'App", {"scelta": "00003|27.0|lettura"}),
    ("ultima scelta dopo lo scadere con la scelta di prima dall'App",
     {"scelta": "00001|34.5|scheda", "prima": "00003|27.0|lettura", "adesso": 36.0}),
])
async def test_controllo_riavvio_subito(hass: HomeAssistant, freezer, nome: str, argomenti: dict) -> None:
    """Negli altri casi l'attesa è 0: il riavvio parte subito, come prima."""
    assert _attesa(hass, freezer, **argomenti) == 0, nome
