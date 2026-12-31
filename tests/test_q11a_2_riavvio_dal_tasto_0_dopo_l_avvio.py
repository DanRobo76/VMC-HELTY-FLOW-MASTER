"""Quattro scelte Q11 (giro Q11a, Q11A-2): Inquinanti partiti da Velocità 0, tasto della Velocità 0 premuto subito dopo il
comando d'avvio ed eseguito prima della prima lettura: Home Assistant non legge mai la Velocità 1 dell'avvio e l'attesa
del riavvio (evento ``spia_velocita_0_inquinanti_co2_voc``, «Velocità 0» per 8 s) è partita allo scadere dell'avvio, con
la VMC già letta a Velocità 0 prima del tasto. Il riavvio si conta dal tasto (variabile ``attesa_nuova_velocita_0``,
ramo nuovo): 8 secondi più il tempo della VMC (al più 5 secondi, 5 se non è noto) dal primo tasto della Velocità 0 dopo
il comando d'avvio.

Foglio Logiche F6 «CON GLI INQUINANTI IN CORSO LA VELOCITA' 0 SCELTA ... LA VMC SI FERMA, GLI INQUINANTI LA RIAVVIANO A
VELOCITA' 1 DOPO 8 SECONDI»; E6 «UNA VELOCITA' 0 SCELTA DI NUOVO CON LA VMC GIA' FERMA, PRIMA DEL RIAVVIO, NON CAMBIA
NULLA: IL RIAVVIO SI CONTA DALLA PRIMA VELOCITA' 0» (QC10 A).

Casi del controllo del giro Q10 (sbagliati su 7b22f81), per esempio ``C01|CO2|s0|a2|L0.5|card_u|0|18.1|card_u|1|26.1``:
avvio a 18,0, tasto 0 a 18,1 (eseguito a 18,6, prima della lettura delle 18,95: la VMC resta letta a 0), riavvio alle
26,0 (8 s dallo scadere, meno di 8 s dal tasto) e il tasto 1 delle 26,1 trovava il riavvio in viaggio («VMC già a 1»,
finale 0, atteso 1: per il Foglio la VMC è ancora ferma). Nella condizione dopo l'attesa un tasto della Velocità 0 premuto
di nuovo nell'attesa non annulla il riavvio (con il primo controllo dei gemelli
``X|CO2|s0|a2|L3.7|card_u|0|18.1|card_u|0|29.0`` restava senza riavvio: lettura B di QC10, giusto su 7b22f81).
Le prove «rilievo» falliscono su 7b22f81 (riavvio subito, 0; niente riavvio con il tasto 0 ripetuto) e passano dopo; le
prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

from datetime import datetime, timezone

import pytest
from homeassistant.core import HomeAssistant

from .test_q2_d3_velocita_0_alla_rilettura import ATTESA, LETTA, ORA, PRIMA
from .test_v10312_rimando import _rendi
from .test_v10313_osservazioni import _passo
from .test_v10315_qc2_velocita_imposta import COMANDI, IN_VIAGGIO, LETTURE, SCELTA, _metti

pytestmark = pytest.mark.usefixtures("ora_ferma")


def _attesa(hass: HomeAssistant, freezer, *, scelta: str = "00000|18.1|scheda", prima: str = "",
            letture: dict[int, float] | None = None, avvio: float = 18.0, viaggio: str = "|1@18.0|0@18.1",
            adesso: float = 26.0) -> float:
    """Attesa del passo del riavvio all'evento della Velocità 0 (``adesso``, secondi dello scenario); comando d'avvio
    della Velocità 1 dell'automazione a ``avvio``; ``viaggio`` = comandi in viaggio con i secondi dello scenario."""
    passo = _passo("Velocità 0 scelta di nuovo con un tasto della finestra Telecomando dopo un tasto di un'altra")
    freezer.move_to(datetime.fromtimestamp(ORA, timezone.utc))
    t0 = round(ORA - adesso, 2)
    _metti(hass, ATTESA, "8")
    _metti(hass, SCELTA, "|".join([scelta.split("|")[0], str(round(t0 + float(scelta.split("|")[1]), 2)),
                                   scelta.split("|")[2]]))
    _metti(hass, PRIMA, "" if not prima else "|".join([prima.split("|")[0],
                                                       str(round(t0 + float(prima.split("|")[1]), 2)),
                                                       prima.split("|")[2]]))
    letture = {0: 5.0} if letture is None else letture
    _metti(hass, LETTURE, "|".join(str(round(t0 + letture[i], 2)) if i in letture else "0.0" for i in range(8)))
    c = ["0.0"] * 16
    c[1] = c[9] = str(round(t0 + avvio, 2))
    _metti(hass, COMANDI, "|".join(c))
    parti = viaggio.split("|")
    _metti(hass, IN_VIAGGIO, "|".join([parti[0]] + [f"{p.split('@')[0]}@{round(t0 + float(p.split('@')[1]), 2)}"
                                                     for p in parti[1:]]))
    _metti(hass, LETTA, "Velocità 0")
    variabili = {"trigger": {"id": "spia_velocita_0_inquinanti_co2_voc", "platform": "template"},
                 "qc5_ora_dello_scadere": 0}
    return float(_rendi(hass, passo["variables"]["attesa_nuova_velocita_0"], variabili).strip())


async def test_rilievo_riavvio_dal_tasto_0(hass: HomeAssistant, freezer) -> None:
    """Tempo della VMC non noto: 18,1 + 0,05 + 8 + 5 = 31,15, 5,15 s dall'evento (7b22f81: 0, riavvio subito)."""
    assert _attesa(hass, freezer) == pytest.approx(5.15, abs=0.01)


@pytest.mark.parametrize(("nome", "argomenti", "attesa"), [
    # tempo della VMC noto (1,0): 18,1 + 0,05 + 8 + 1 = 27,15
    ("tempo noto", {"viaggio": "1.0|1@18.0|0@18.1"}, 1.15),
    # tasto 0 nello stesso decimo del comando d'avvio (A27 N.B.: conta dopo l'avvio)
    ("tasto nel decimo dell'avvio", {"scelta": "00000|18.0|scheda", "viaggio": "|1@18.0|0@18.0"}, 5.05),
    # due tasti 0 (18,1 e 18,4): il riavvio si conta dal primo (E6, QC10 A)
    ("due tasti 0", {"scelta": "00000|18.4|scheda", "prima": "00000|18.1|scheda",
                     "viaggio": "|1@18.0|0@18.1|0@18.4"}, 5.15),
])
async def test_rilievo_varianti(hass: HomeAssistant, freezer, nome: str, argomenti: dict, attesa: float) -> None:
    assert _attesa(hass, freezer, **argomenti) == pytest.approx(attesa, abs=0.01), nome


@pytest.mark.parametrize(("nome", "argomenti"), [
    # la Velocità 0 dall'App (non un tasto): Home Assistant non la vede, riavvio subito come prima
    ("Velocità 0 dall'App", {"scelta": "00000|5.0|lettura"}),
    # il tasto 0 prima del comando d'avvio: come prima
    ("tasto prima dell'avvio", {"scelta": "00000|17.5|scheda", "viaggio": "|0@17.5|1@18.0"}),
    # la VMC letta a Velocità 1 dopo l'avvio (l'avvio è arrivato prima del tasto): l'evento è della Velocità 0 letta
    # dopo (26,0 - 19,0 > 7,5): riavvio subito, come prima
    ("Velocità 1 letta", {"letture": {0: 18.0, 1: 19.0}, "adesso": 27.0}),
])
async def test_controllo_riavvio_subito(hass: HomeAssistant, freezer, nome: str, argomenti: dict) -> None:
    assert _attesa(hass, freezer, **argomenti) == 0, nome


# ------------------------------------- la condizione dopo l'attesa: il tasto 0 ripetuto nell'attesa non annulla il riavvio
def _dopo_l_attesa(hass: HomeAssistant, freezer, al_riavvio: str, adesso_scelta: str) -> bool:
    """Condizione del passo dopo l'attesa (31,15 s): ``al_riavvio`` = ultima scelta all'evento (26,0 s),
    ``adesso_scelta`` = ultima scelta adesso; VMC letta a Velocità 0, Inquinanti in allerta."""
    passo = _passo("Dopo l'attesa della Velocità 0 nuova, riavvio solo con la stessa ultima scelta")
    freezer.move_to(datetime.fromtimestamp(ORA, timezone.utc))
    t0 = round(ORA - 31.15, 2)

    def ora(s: str) -> str:
        c, x, f = s.split("|")
        return f"{c}|{round(t0 + float(x), 2)}|{f}"

    _metti(hass, SCELTA, ora(adesso_scelta))
    _metti(hass, LETTA, "Velocità 0")
    _metti(hass, "input_boolean.vmc_master_spia_co2_o_voc", "on")
    _metti(hass, "sensor.vmc_master_alert_monitoraggio_co2", "Allerta")
    _metti(hass, "sensor.vmc_master_alert_monitoraggio_voc", "Nessuna Allerta")
    variabili = {"attesa_nuova_velocita_0": "5.15", "scelta_al_riavvio": ora(al_riavvio)}
    return str(_rendi(hass, passo["value_template"], variabili)).strip() == "True"


async def test_rilievo_tasto_0_ripetuto_nell_attesa(hass: HomeAssistant, freezer) -> None:
    """Tasto 0 a 18,1 all'evento, tasto 0 di nuovo a 29,0 (L3.7: X|CO2|s0|a2|L3.7|card_u|0|18.1|card_u|0|29.0): il
    riavvio resta contato dal primo (E6, QC10 A; 7b22f81: niente riavvio)."""
    assert _dopo_l_attesa(hass, freezer, "00000|18.1|scheda", "00000|29.0|scheda")


@pytest.mark.parametrize(("nome", "al_riavvio", "adesso_scelta", "atteso"), [
    ("stessa scelta", "00000|18.1|scheda", "00000|18.1|scheda", True),
    # un tasto di un'altra velocità nell'attesa: scelta durante l'allerta, niente riavvio (come prima)
    ("tasto 3 nell'attesa", "00000|18.1|scheda", "00003|29.0|scheda", False),
    # all'evento un tasto di un'altra velocità (ramo della rilettura allo scadere), poi un tasto 0: come prima
    ("tasto 3 all'evento", "00003|18.1|scheda", "00000|29.0|scheda", False),
])
async def test_controllo_dopo_l_attesa(hass: HomeAssistant, freezer, nome: str, al_riavvio: str, adesso_scelta: str,
                                       atteso: bool) -> None:
    assert _dopo_l_attesa(hass, freezer, al_riavvio, adesso_scelta) is atteso, nome
