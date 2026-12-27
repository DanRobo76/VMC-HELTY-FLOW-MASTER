"""Quattro scelte Q4 (giro Q4b, gruppo G2): Umidità partita da Velocità 0, Velocità 0 scelta di nuovo mentre l'Umidità
riporta la VMC alla velocità di avvio, poi un'altra velocità scelta dall'App durante l'attesa dei 4 secondi.

``T|UMID|s0|a6|L0.5|card_u|0|44.0|card_u|0|50.7|press|1|54.1`` (18 casi della Classe T sul codice 079dff6) finiva a
0 (atteso 1): tasto 0 a 44,0 s, riavvio alla Notturna a 49,0 s (ramo «umidita_velocita_0», la Velocità 0 non
mantenuta), tasto 0 di nuovo a 50,7 s, App 1 a 54,1 s. Nel ciclo che ripete il comando della velocità di avvio, con la
Velocità 0 scelta di nuovo dopo l'invio il giro aspetta 4 secondi dalla scelta e ripete il comando (54,8 s) senza
rileggere la velocità: la Velocità 1 scelta dall'App durante l'attesa (non ancora letta) era cancellata dal comando
ripetuto, non era mai memorizzata e a fine Umidità tornava la Velocità 0 di prima dell'allerta.

Foglio Logiche A27 N.B. «ALLO SCADERE DELL'ATTESA LA VELOCITA' VIENE RILETTA»; A21 «LA SI TIENE ALMENO 4 SECONDI».

Correzione: allo scadere dell'attesa della Velocità 0 scelta di nuovo (solo se il giro ha aspettato oltre i 5,05
secondi dall'invio) la velocità si rilegge (``homeassistant.update_entity`` e attesa della lettura nuova, al più 2 s),
prima della condizione ``until`` che ferma il ciclo con una velocità diversa da quella di prima del comando. Le 20
copie dell'attesa di 8 s della logica Inquinanti non cambiano: il Rimando della Scelta rilegge già la velocità allo
scadere degli 8 s (1260 + 776 gemelli giusti sul codice 079dff6).

Le prove «rilievo» falliscono sul codice 079dff6 (il passo non c'è) e passano dopo.
"""

from __future__ import annotations

import time

from homeassistant.core import HomeAssistant
from homeassistant.helpers.template import result_as_boolean

from .test_v10312_rimando import _rendi
from .test_v10313_osservazioni import _passo

ATTESA = "Velocità 0 scelta di nuovo dopo l'invio del comando che riporta la VMC alla velocità di avvio"
RILETTURA = "Rilettura della velocità allo scadere dell'attesa della Velocità 0 scelta di nuovo"


def _ciclo() -> list[dict]:
    """I passi del ciclo che ripete il comando della velocità di avvio (quello con l'attesa della Velocità 0 scelta di
    nuovo)."""
    trovati = []

    def visita(nodo) -> None:
        if isinstance(nodo, dict):
            passi = (nodo.get("repeat") or {}).get("sequence") if isinstance(nodo.get("repeat"), dict) else None
            if isinstance(passi, list) and any(str(p.get("alias", "")).startswith(ATTESA) for p in passi
                                               if isinstance(p, dict)):
                trovati.append(passi)
            for v in nodo.values():
                visita(v)
        elif isinstance(nodo, list):
            for v in nodo:
                visita(v)

    from .test_v10313_osservazioni import _automazione
    visita(_automazione()["actions"])
    assert len(trovati) == 1, len(trovati)
    return trovati[0]


def test_rilievo_rilettura_dopo_l_attesa() -> None:
    """Il passo dopo l'attesa della Velocità 0 scelta di nuovo (ultimo del ciclo, prima di ``until``) rilegge la
    velocità e aspetta la lettura nuova (079dff6: nessun passo, il comando si ripeteva senza rileggere)."""
    passi = _ciclo()
    i = [n for n, p in enumerate(passi) if str(p.get("alias", "")).startswith(ATTESA)][0]
    assert i == len(passi) - 2
    rilettura = passi[i + 1]
    assert str(rilettura["alias"]).startswith(RILETTURA)
    azioni = rilettura["then"]
    assert azioni[0]["action"] == "homeassistant.update_entity"
    assert azioni[0]["target"]["entity_id"] == "sensor.vmc_master_status_ventola"
    assert "wait_template" in azioni[1] and azioni[1]["continue_on_timeout"] is True
    assert azioni[1]["timeout"]["seconds"] == 2


async def test_rilievo_rilettura_solo_dopo_i_4_secondi(hass: HomeAssistant) -> None:
    """La rilettura si fa solo se il giro ha aspettato oltre i 5,05 secondi dall'invio (la Velocità 0 scelta di nuovo):
    senza la scelta il ciclo resta com'era (rilettura 1 s dopo l'invio, nuovo invio a 5,05 s; qui 4,5 s dopo l'invio,
    con un margine per il tempo della prova)."""
    testo = _passo(RILETTURA)["if"][0]["value_template"]
    adesso = time.time()
    assert result_as_boolean(_rendi(hass, testo, {"ora_invio_comando": adesso - 4.5})) is False
    assert result_as_boolean(_rendi(hass, testo, {"ora_invio_comando": adesso - 8.9})) is True
