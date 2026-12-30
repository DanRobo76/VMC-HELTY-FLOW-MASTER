"""Quattro scelte Q7 (giro Q7b): Rimando della Scelta alla fine dell'Umidità [Foglio A21, A27 N.B. «CONTA DAL MOMENTO IN
CUI E' SCELTA», QC4 A, QC5 A].

Q7B-1 (QC4 lettura B, 240 casi, e tasto a 85,5 s, 2 casi; per esempio X|UMID|s0|a1|L0.5|press|2|70.0|card_u|1|86.0):
Umidità partita da Velocità 0, la velocità di avvio scelta (letta o premuta) nell'attesa della fine, prima o nello stesso
istante della fine. Le variabili del Rimando sono rese quando la scelta è scritta, con le spie dell'Umidità ancora
accese; il passo «velocità dell'allerta scelta nell'attesa della fine allerta -> niente da rimandare» è reso 1 s dopo,
con l'Umidità già finita (Spia Umidità spenta): la velocità di avvio non era più riconosciuta e la scelta si rimandava
dopo il ripristino (la VMC finiva alla velocità di avvio invece che alla velocità memorizzata). Dalla Q7 la velocità di
avvio dell'Umidità si guarda all'istante della scelta (variabile «avvio_umidita_alla_scelta»), quando l'Umidità è
finita dopo la scelta; prima solo all'istante del passo.

Q7B-2 (FIN, 120 casi, per esempio X|UMID|s0|a1|L0.5|press|2|76.0|press|1|88.0, e i 4 FIN dell'aggiunta
X|UMID|s0|a1|L0.5|press|2|70.0|card_u|1|86.0 ...): la copia della velocità 2 memorizzata dall'Umidità è in viaggio alla
scelta (dopo lo scadere), la fine dell'Umidità in coda manda il ripristino 2 dopo la scelta: lo stato QC5 dell'attesa
del comando in viaggio non lo contava fra i comandi dell'evento (la velocità 2 era già in viaggio) né fra i pari alla
scelta, così il ripristino era una velocità nuova e, senza allerta della scelta per l'Umidità, la scelta non si
rimandava (la VMC finiva a 2 invece che alla scelta 1). Dalla Q7 anche un comando dell'evento con la velocità di un
comando già in viaggio alla scelta è pari alla scelta.

Q7B-3 (gemelli di QC4 lettura B, per esempio X|UMID|s0|a1|L0.5|press|2|66.0|press|1|85.0): la velocità di avvio
letta meno di 1 s prima della fine (o con la fine) con la copia della memoria mandata più di 8 s prima ma ancora in
viaggio per una lettura (13 s): la regola Q6C-10 (si rimanda solo se il rimando parte almeno 1 s prima della fine)
guardava solo l'invio più 8 s, già passato, e la scelta si rimandava dopo il ripristino (la VMC finiva alla velocità
di avvio invece che alla velocità memorizzata). Dalla Q7 il rimando non parte prima del passo stesso (adesso).

Q7B-4 (FIN con l'Umidità partita in moto, per esempio X|UMID|s3|a1|L0.5|press|0|66.0|press|1|83.0 e
X|UMID|s3|a1|L0.5|press|0|76.0|press|1|87.0): Velocità 0 scelta e memorizzata durante l'Umidità partita in moto, poi la
velocità di avvio scelta poco prima della fine (non ancora memorizzata) o dopo lo scadere con la fine in coda: il
ripristino della memoria Velocità 0 la escludeva come con l'Umidità partita da Velocità 0 e riportava la VMC a 0
(atteso: resta la velocità scelta, Foglio A21 «SE L'UMIDITA' FINISCE PRIMA CHE SIA MEMORIZZATA, RESTA LA VELOCITA'
SCELTA», A27 N.B.; con l'Umidità partita in moto la velocità di avvio è una velocità cambiata, G4 e QC3, come nelle
opzioni delle altre memorie).

Le prove con «rilievo» nel nome falliscono sulla c8edf66 (codice prima della Q7, con questo file copiato nella sua
cartella tests) e passano dopo; quelle con «regola» passano prima e dopo.
"""

from __future__ import annotations

import ast
import time

import pytest
from homeassistant.core import HomeAssistant

from tests.test_v10312_rimando import _ora, _rendi, _rimando
from tests.test_v10314_rimando_avvio import (ALLERTA_UMIDITA, AVVIO, CONFRONTO_PDR, DELTA, MANTENUTA, SPIA_U0,
                                             SPIA_UMIDITA, _condizione, _imposta)
from tests.test_v10314_rimando_registro import _fine_umidita_da_zero
from tests.test_v10315_qc2_qc5 import COMANDI, _metti, _ore
from tests.test_v10315_qc5_giro11 import SPIA_DELTA, _passo_qc5

# Unione Q9U: il tempo fermo (tests/conftest.py, ora_ferma): gli stati con l'ora di adesso e le condizioni con now() a
# 0,1 s (i bordi Q7B-3) si guardano nello stesso istante, su ogni macchina (prima su GitHub «bordo: 1,1 s prima della
# fine» falliva: fra time.time() e la condizione resa passavano più di 0,1 s)
pytestmark = pytest.mark.usefixtures("ora_ferma")


def _rimanda_dopo_la_fine(hass: HomeAssistant, *, avvio: str, codice: str, u0: tuple[str, float],
                          spia_alla_scelta: str = "on", spia_al_passo: str = "off", scelta: float = -1.0,
                          fine: float = -1.0, rientrata: float = -28.0, in_viaggio: tuple[int, ...] = (),
                          invio: float = 0.0) -> bool:
    """Umidità iniziata 100 s fa, umidità rientrata ``rientrata`` s fa (sensore non più in «Allerta»; la fine arriva 28 s
    dopo), scelta ``codice`` fatta ``scelta`` s fa; la Spia Umidità è ``spia_alla_scelta`` quando la scelta è scritta
    (variabili del Rimando) e ``spia_al_passo`` al passo «niente da rimandare» (spenta ``fine`` s fa: fine
    dell'Umidità); ``in_viaggio`` i comandi dell'automazione in viaggio alla scelta, l'ultimo mandato ``invio`` s fa.
    Vero = la scelta si rimanda."""
    adesso = time.time()
    _imposta(hass, SPIA_UMIDITA, spia_alla_scelta, adesso - 100 if spia_alla_scelta == "on" else adesso + fine)
    _imposta(hass, ALLERTA_UMIDITA, "Nessuna Allerta", adesso + rientrata)
    _imposta(hass, SPIA_U0, u0[0], adesso + u0[1])
    _imposta(hass, MANTENUTA, "off", adesso - 1000)
    _imposta(hass, AVVIO, avvio, adesso - 1000)
    _imposta(hass, DELTA, "No", adesso - 1000)
    _imposta(hass, CONFRONTO_PDR, "Se ne consiglia l'impiego", adesso - 1000)
    variabili = {"allerta_scelta": "", "codice": codice, "indice": int(codice), "ts_scelta": round(adesso + scelta, 1),
                 "qc5_dopo_lo_scadere": "", "in_viaggio": list(in_viaggio),
                 "invio_in_viaggio": adesso + invio if in_viaggio else 0}
    modello = _rimando()["variables"].get("avvio_umidita_alla_scelta")
    variabili["avvio_umidita_alla_scelta"] = (
        modello is not None and _rendi(hass, str(modello), variabili).strip().lower() == "true")
    if spia_al_passo != spia_alla_scelta:
        _imposta(hass, SPIA_UMIDITA, spia_al_passo, adesso + fine if spia_al_passo == "off" else adesso - 100)
    return _rendi(hass, _condizione(), variabili).strip().lower() == "true"


VELOCITA_DI_AVVIO = [
    ("Velocità 1", "00001", ("on", -100)),        # a1 partita da 0, nessuna velocità memorizzata (Spia Velocità 0 accesa)
    ("Notturna", "00006", ("on", -100)),          # a6
    ("Velocità 1", "00001", ("off", -60)),        # Spia Velocità 0 spenta dalla memoria di una velocità scelta durante
    ("Notturna", "00006", ("off", -60)),          # l'Umidità (la stessa regola del ripristino di fine Umidità)
    ("Free Cool./Heat.", "00001", ("on", -100)),  # Free Cool./Heat.: Velocità 1 o Free Cooling [Nota 3]
    ("Free Cool./Heat.", "00007", ("on", -100)),
]


@pytest.mark.parametrize(("avvio", "codice", "u0"), VELOCITA_DI_AVVIO)
@pytest.mark.parametrize(("scelta", "fine"), [
    (-1.0, -1.0),   # QC4 lettura B: velocità letta nello stesso istante della fine (passo 1 s dopo)
    (-1.5, -1.0),   # tasto premuto 0,5 s prima della fine (85,5 s con la fine a 86 s)
])
async def test_rilievo_q7b1_velocita_di_avvio_scelta_prima_della_fine_non_si_rimanda(
        hass: HomeAssistant, avvio: str, codice: str, u0: tuple[str, float], scelta: float, fine: float) -> None:
    assert not _rimanda_dopo_la_fine(hass, avvio=avvio, codice=codice, u0=u0, scelta=scelta, fine=fine)


@pytest.mark.parametrize(("avvio", "codice", "u0"), VELOCITA_DI_AVVIO)
async def test_regola_q7b1_velocita_di_avvio_scelta_dopo_la_fine_si_rimanda(
        hass: HomeAssistant, avvio: str, codice: str, u0: tuple[str, float]) -> None:
    # Umidità già finita alla scelta (Spia Umidità spenta 2 s prima della scelta): come prima, la scelta si rimanda
    assert _rimanda_dopo_la_fine(hass, avvio=avvio, codice=codice, u0=u0, spia_alla_scelta="off", scelta=-1.0,
                                 fine=-3.0)


@pytest.mark.parametrize(("avvio", "codice"), [("Velocità 1", "00003"), ("Notturna", "00001"), ("Velocità 1", "00002")])
async def test_regola_q7b1_altra_velocita_scelta_prima_della_fine_si_rimanda(
        hass: HomeAssistant, avvio: str, codice: str) -> None:
    assert _rimanda_dopo_la_fine(hass, avvio=avvio, codice=codice, u0=("on", -100))


async def test_regola_q7b1_umidita_non_ancora_finita_al_passo(hass: HomeAssistant) -> None:
    # Spia Umidità accesa anche al passo: la velocità di avvio si riconosce al passo, come prima
    assert not _rimanda_dopo_la_fine(hass, avvio="Velocità 1", codice="00001", u0=("on", -100), spia_al_passo="on")


@pytest.mark.parametrize(("nome", "argomenti"), [
    # X|UMID|s0|a1|L0.5|press|2|66.0|press|1|85.0: copia 2 mandata 12,5 s prima (in viaggio per una lettura, 13 s),
    # l'attesa del suo arrivo è finita 4,5 s fa; Velocità 1 letta 0,5 s prima della fine
    ("letta prima della fine", {"spia_al_passo": "on", "scelta": -0.5, "rientrata": -27.5, "in_viaggio": (2,),
                                "invio": -12.5}),
    # letta allo scadere dell'attesa della fine (passo 1 s dopo, Umidità già finita: Q7B-1)
    ("letta con la fine", {"scelta": -1.0, "fine": -1.0, "rientrata": -29.0, "in_viaggio": (2,), "invio": -13.0}),
    # bordo: passo 0,9 s prima della fine
    ("bordo: 0,9 s prima della fine", {"spia_al_passo": "on", "scelta": -0.2, "rientrata": -27.1, "in_viaggio": (3,),
                                       "invio": -12.0}),
])
async def test_rilievo_q7b3_rimando_che_partirebbe_adesso_non_prima_della_fine(hass: HomeAssistant, nome: str,
                                                                              argomenti: dict) -> None:
    """Q7B-3: l'attesa dell'arrivo del comando in viaggio è già finita alla scelta, il rimando partirebbe adesso, meno
    di 1 s prima della fine (o dopo): niente da rimandare, decide il ripristino (prima si rimandava dopo il
    ripristino)."""
    assert not _rimanda_dopo_la_fine(hass, avvio="Velocità 1", codice="00001", u0=("off", -60), **argomenti), nome


@pytest.mark.parametrize(("nome", "argomenti"), [
    # passo 1,1 s prima della fine, attesa dell'arrivo finita prima: si rimanda (Q5b FA, come prima)
    ("bordo: 1,1 s prima della fine", {"spia_al_passo": "on", "scelta": -0.5, "rientrata": -26.9, "in_viaggio": (2,),
                                       "invio": -12.0}),
    # scelta 3 s prima della fine
    ("3 s prima della fine", {"spia_al_passo": "on", "scelta": -0.5, "rientrata": -25.0, "in_viaggio": (2,),
                              "invio": -12.0}),
])
async def test_regola_q7b3_rimando_che_parte_prima_della_fine(hass: HomeAssistant, nome: str, argomenti: dict) -> None:
    assert _rimanda_dopo_la_fine(hass, avvio="Velocità 1", codice="00001", u0=("off", -60), **argomenti), nome


def _pari(hass: HomeAssistant, *, evento: str, comandi: dict[str, float], in_viaggio: list[int], indice: int = 1,
          spento: float = 8.0) -> tuple[list, list]:
    """Stato QC5 dell'attesa del comando in viaggio: scelta ``indice`` 10 s fa, dopo lo scadere dell'evento ``evento``
    ('umidita_fine' o 'delta'), spia dell'allerta spenta ``spento`` s dopo la scelta (avvio dell'evento), comandi
    dell'automazione mandati ``comandi`` s dopo la scelta, ``in_viaggio`` i comandi in viaggio alla scelta. Ritorna
    (comandi dell'evento, pari alla scelta)."""
    ts = round(time.time(), 1) - 10.0
    spia = SPIA_UMIDITA if evento == "umidita_fine" else SPIA_DELTA
    _metti(hass, spia, "off", ts + spento)
    _metti(hass, COMANDI, _ore(ts, comandi))
    variabili = _passo_qc5()
    base = {"qc5_dopo_lo_scadere": evento, "ts_scelta": ts, "indice": indice, "in_viaggio": list(in_viaggio),
            "pari_alla_scelta": [], "invio_in_viaggio": 0, "repeat": {"index": 2}}
    base["qc5_ora_dell_evento"] = float(_rendi(hass, variabili["qc5_ora_dell_evento"], base).strip())
    assert round(base["qc5_ora_dell_evento"], 1) == round(ts + spento, 1)
    base["qc5_comandi_dell_evento"] = ast.literal_eval(_rendi(hass, variabili["qc5_comandi_dell_evento"], base).strip())
    base["in_viaggio"] = ast.literal_eval(_rendi(hass, variabili["in_viaggio"], base).strip())
    pari = ast.literal_eval(_rendi(hass, variabili["pari_alla_scelta"], base).strip())
    return base["qc5_comandi_dell_evento"], pari


@pytest.mark.parametrize(("evento", "indice", "copia"), [
    ("umidita_fine", 1, 2),   # X|UMID|s0|a1|L0.5|press|2|76.0|press|1|88.0: ripristino 2 con la copia 2 in viaggio
    ("umidita_fine", 6, 3),
    ("umidita_fine", 0, 2),   # Y 0
    ("delta", 1, 2),          # la stessa regola nella copia di fine Δ Temp. (ripristino della velocità memorizzata)
])
async def test_rilievo_q7b2_ripristino_della_velocita_in_viaggio_pari_alla_scelta(
        hass: HomeAssistant, evento: str, indice: int, copia: int) -> None:
    dell_evento, pari = _pari(hass, evento=evento, comandi={f"v{copia}": 8.0}, in_viaggio=[copia], indice=indice)
    assert dell_evento == []
    assert pari == [copia]


@pytest.mark.parametrize(("nome", "comandi", "in_viaggio", "dell_evento", "pari"), [
    # comando dell'evento di una velocità non in viaggio: già prima comando dell'evento e pari alla scelta
    ("altra velocità", {"v3": 8.0}, [2], [3], [3]),
    # la copia in viaggio mandata prima della scelta e non rimandata: né dell'evento né pari
    ("copia di prima", {"v2": -1.0}, [2], [], []),
    # comando della velocità in viaggio mandato dopo l'avvio dell'evento (oltre 0,15 s): non è dell'evento
    ("dopo l'evento", {"v2": 9.0}, [2], [], []),
    # comando della velocità scelta: non conta
    ("velocità scelta", {"v1": 8.0}, [1], [], []),
])
async def test_regola_q7b2_altri_comandi(hass: HomeAssistant, nome: str, comandi: dict, in_viaggio: list,
                                         dell_evento: list, pari: list) -> None:
    assert _pari(hass, evento="umidita_fine", comandi=comandi, in_viaggio=in_viaggio) == (dell_evento, pari), nome


async def _ripristino_della_velocita_0(hass: HomeAssistant, *, avvio: str, scelta: tuple[str, float] | None, letta: str,
                                       velocita_di_avvio: str, mantenuta: bool = True) -> bool:
    """Fine dell'Umidità con la memoria Velocità 0: condizione «velocità cambiata dall'utente negli ultimi Secondi ->
    resta» con la VMC letta ``letta``, la scelta ``scelta`` = (codice, secondi fa) dall'App e la variabile
    «umidita_velocita_di_avvio» dell'automazione = ``velocita_di_avvio`` («cambiata»: Umidità partita in moto);
    ``mantenuta``: la Spia Velocità 0 mantenuta era accesa e il ripristino l'ha appena spenta (altrimenti spenta da 200 s).
    Vero = resta la velocità letta."""
    adesso = time.time()
    _metti(hass, "input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0", "off", adesso if mantenuta else adesso - 200)
    variabile, condizione = _fine_umidita_da_zero()
    hass.states.async_set("input_select.vmc_master_speed_umidita", avvio)
    hass.states.async_set("select.vmc_master_speed_umidita", avvio)
    hass.states.async_set("input_number.vmc_master_attesa_umidita_memoria", "4")
    hass.states.async_set("input_text.vmc_master_ultima_scelta_utente",
                          "" if scelta is None else f"{scelta[0]}|{round(_ora() - scelta[1], 1)}|lettura")
    valore = _rendi(hass, variabile, {}).strip()
    variabili = {"vel_prima_del_comando": letta, "scelta_negli_ultimi_secondi": valore,
                 "umidita_velocita_di_avvio": velocita_di_avvio, "ora_prima_del_comando": round(adesso, 1)}
    return _rendi(hass, condizione, variabili).strip().lower() == "true"


@pytest.mark.parametrize(("avvio", "codice", "letta"), [
    ("Velocità 1", "00001", "Velocità 1"),       # X|UMID|s3|a1|L0.5|press|0|66.0|press|1|83.0
    ("Notturna", "00006", "Notturna"),           # X|UMID|s3|a6|...
    ("Velocità 3", "00003", "Velocità 3"),
])
@pytest.mark.parametrize("secondi", [0.5, 2.0, 3.9, 8.0])   # 8 s: fine in coda (X|UMID|s3|a1|L0.5|press|0|76.0|press|1|87.0)
async def test_rilievo_q7b4_velocita_di_avvio_con_l_umidita_partita_in_moto_resta(
        hass: HomeAssistant, avvio: str, codice: str, letta: str, secondi: float) -> None:
    assert await _ripristino_della_velocita_0(hass, avvio=avvio, scelta=(codice, secondi), letta=letta,
                                              velocita_di_avvio="cambiata")


@pytest.mark.parametrize(("nome", "argomenti", "resta"), [
    # Umidità partita da Velocità 0: la velocità di avvio non cambia nulla, a fine Umidità torna a 0 (come prima)
    ("partita da 0", {"avvio": "Velocità 1", "scelta": ("00001", 2.0), "letta": "Velocità 1",
                      "velocita_di_avvio": "avvio_da_0"}, False),
    ("partita da 0, nulla", {"avvio": "Notturna", "scelta": ("00006", 2.0), "letta": "Notturna",
                             "velocita_di_avvio": "nulla"}, False),
    # partita in moto senza la Velocità 0 mantenuta (prove di test_v10315_tasto_mai_letto e test_v10315_umidita_inquinanti:
    # memoria Velocità 0 dell'Umidità partita da 0): come prima, il ripristino manda 0
    ("senza Velocità 0 mantenuta", {"avvio": "Velocità 3", "scelta": ("00000", 2.0), "letta": "Velocità 3",
                                    "velocita_di_avvio": "cambiata", "mantenuta": False}, False),
    # partita in moto, VMC letta a Velocità 0: resta la memoria Velocità 0 (il ripristino manda 0)
    ("Velocità 0 letta", {"avvio": "Velocità 1", "scelta": ("00000", 2.0), "letta": "Velocità 0",
                          "velocita_di_avvio": "diversa"}, False),
    # partita in moto, un'altra velocità letta: resta (regola di prima)
    ("altra velocità", {"avvio": "Velocità 1", "scelta": ("00003", 2.0), "letta": "Velocità 3",
                        "velocita_di_avvio": "diversa"}, True),
    # partita da 0, un'altra velocità scelta negli ultimi secondi con la velocità di avvio letta (C1-N6, come prima)
    ("C1-N6", {"avvio": "Velocità 3", "scelta": ("00004", 2.0), "letta": "Velocità 3",
               "velocita_di_avvio": "avvio_da_0"}, True),
])
async def test_regola_q7b4_ripristino_della_velocita_0(hass: HomeAssistant, nome: str, argomenti: dict,
                                                      resta: bool) -> None:
    assert await _ripristino_della_velocita_0(hass, **argomenti) is resta, nome
