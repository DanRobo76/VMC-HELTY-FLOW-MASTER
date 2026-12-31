"""10.3.15, giro 10 del controllo completo (agente g10-c2): QC5 = A senza tasti persi, QC6 «tasto dopo tasto».

QC5 (proposta A, 1.395 casi della lista C_QC5, per esempio C|DELTA|s3|a2|L3.7|card_u|0|13.0|card_u|1|14.4): con «qc5» = 'A'
un tasto della finestra Telecomando premuto dopo lo scadere dell'attesa dell'avvio (o di una memoria) conta nella fase
dopo [Foglio Logiche A27 N.B.]. Nel giro 9 con 'A' 61 casi della Classe C tornavano sbagliati (per esempio
C|DELTA|s3|a2|L3.7|card_u|6|13.0|card_u|0|17.8): il tasto premuto dopo lo scadere con un'altra velocità non si aspettava,
l'allerta mandava il suo comando dopo il tasto e il tasto si perdeva. Ora la rilettura non aspetta il tasto premuto dopo
lo scadere solo se ha la velocità che l'allerta impone (Velocità 1 del Δ Temp., Velocità 0 del Lim. Δ Punto di Rugiada,
Velocità 1 degli Inquinanti e velocità di avvio dell'Umidità partiti da Velocità 0): lì non cambia nulla e non si perde.
Un tasto di un'altra velocità si aspetta come prima; anche nell'attesa della fine allerta (il ripristino lo cancellerebbe).

QC6 (proposta A, 25 casi rimasti del giro 8, per esempio C|CO2|s0|a2|L3.7|card_u|0|18.5|card_u|1|19.8): Inquinanti partiti
da Velocità 0, tasto di un'altra velocità e subito dopo il tasto Velocità 1, tutti e due ancora in viaggio: la VMC esegue
il primo tasto (letto dopo la scelta della Velocità 1) e poi la Velocità 1, che è una velocità cambiata [Foglio Logiche
E6]: prima l'ultimo passaggio letto prima della scelta era la Velocità 1 del comando d'avvio e la scelta «non cambiava
nulla» (a fine allerta Velocità 0).

Prove con i modelli resi da Home Assistant e dal codice tradotto della modalità nativa (devono dare lo stesso risultato).
Sulla base e5f13d9 falliscono (qc5 = 'B'; nessuna lettura dopo la scelta nella variabile QC6).
"""

from __future__ import annotations

import time

import pytest
from homeassistant.core import HomeAssistant

from .test_v10312_rimando import _rendi
from .test_v10313_osservazioni import _automazione, _passo
from .test_v10315_memorie_umidita_inquinanti import _inquinanti
from .test_v10315_qc2_qc5 import AVVIO, COMANDI, IN_VIAGGIO, IP, LETTURE, SCELTA, VENTOLA, _metti, _ore


def test_qc5_in_un_posto() -> None:
    testo = str(_automazione()["actions"])
    assert testo.count("{%- set qc5 = ") == 1 and testo.count("{%- set qc5 = 'A' -%}") == 1
    # quattro scelte Q2 (D2): il tasto dopo lo scadere non si aspetta con ogni velocità (prima solo con quella che
    # l'allerta impone, «scelta[0] in codici_imposti»)
    assert testo.count("scelta[0] in codici_imposti") == 0
    # quattro scelte Q10 (Q10U-6): 2, la condizione del ciclo della rilettura allo scadere e la sua copia gemella nella
    # variabile «qc5_secondi_al_giro» (i secondi del giro, non oltre 12 dall'invio); PRIMA 1
    assert testo.count("set tasto_dopo_lo_scadere = ora_scadere > 0 and ") == 2


@pytest.mark.parametrize(("nome", "evento", "letta", "prima", "dopo", "qc5", "atteso"), [
    # avvio del Δ Temp.: tasto 6 premuto prima dello scadere e già letto, tasto 1 dopo lo scadere -> l'evento decide
    # con il 6 (il tasto 1 non cambia nulla), niente attesa
    ("delta_avvio_uno", "delta_temp_ON", "6", "6", "1", "A", False),
    # stesso caso con 'B' (come prima): si aspetta il tasto 1
    ("delta_avvio_uno_b", "delta_temp_ON", "6", "6", "1", "B", True),
    # tasto 0 dopo lo scadere: quattro scelte Q2 (D2) non si aspetta (conta dopo l'avvio e il Rimando della Scelta lo
    # rimanda quando il comando dell'allerta è arrivato); prima si aspettava
    ("delta_avvio_zero", "delta_temp_ON", "6", "6", "0", "A", False),
    # memoria del Δ Temp.: tasto 1 dopo lo scadere, niente attesa
    ("delta_memoria_uno", "spia_velocita_notturna_delta_temp", "6", "6", "1", "A", False),
    # attesa della fine del Δ Temp.: il tasto 1 dopo lo scadere non si aspetta (giro 11: il ripristino parte con la
    # velocità letta e il Rimando della Scelta rimanda il tasto quando il ripristino è arrivato)
    ("delta_fine_uno", "delta_temp_OFF", "6", "6", "1", "A", False),
    # avvio del Lim. Δ Punto di Rugiada: tasto 0 dopo lo scadere, niente attesa; tasto 3 (quattro scelte Q2, D2) nemmeno
    # (prima si aspettava)
    ("pdr_avvio_zero", "PdR Avvio -> Imposta Velocità 0", "6", "6", "0", "A", False),
    ("pdr_avvio_tre", "PdR Avvio -> Imposta Velocità 0", "6", "6", "3", "A", False),
    # avvio degli Inquinanti con la VMC ferma (tasto 0 prima): tasto 1 dopo, niente attesa; con la VMC in moto
    # (quattro scelte Q2, D2) nemmeno (prima si aspettava)
    ("inquinanti_da_0", "inquinanti_co2_voc_on", "0", "0", "1", "A", False),
    ("inquinanti_in_moto", "inquinanti_co2_voc_on", "6", "6", "1", "A", False),
    # avvio dell'Umidità con la VMC ferma (velocità di avvio Notturna): tasto Notturna dopo, niente attesa; tasto 3
    # (quattro scelte Q2, D2) nemmeno (prima si aspettava)
    ("umidita_da_0_avvio", "spia_umidita_on", "0", "0", "6", "A", False),
    ("umidita_da_0_tre", "spia_umidita_on", "0", "0", "3", "A", False),
])
async def test_qc5_tasto_dopo_lo_scadere(hass: HomeAssistant, nome: str, evento: str, letta: str, prima: str, dopo: str,
                                        qc5: str, atteso: bool) -> None:
    ora = round(time.time(), 1)
    _metti(hass, SCELTA, f"0000{dopo}|{ora + 0.5:.1f}|scheda")
    _metti(hass, LETTURE, _ore(ora, {f"v{prima}": 0.2} | ({"v0": -60.0} if prima != "0" else {})))
    _metti(hass, COMANDI, _ore(ora, {"v1": -30.0}))
    _metti(hass, IN_VIAGGIO, f"3.7|{prima}@{ora - 1.0:.1f}|{dopo}@{ora + 0.5:.1f}")
    _metti(hass, VENTOLA, f"0,0000{letta}")
    _metti(hass, IP, "ON-Line")
    _metti(hass, AVVIO, "Notturna")
    hass.states.async_set("select.vmc_master_speed_umidita", "Notturna")  # l'aiutante della modalità nativa
    passo = _passo("Rilettura della velocità allo scadere di un'attesa")
    (ciclo,) = [p for p in passo["then"] if "repeat" in p]
    testo = ciclo["repeat"]["while"][0]["value_template"]
    reso = _rendi(hass, testo, {"repeat": {"index": 1}, "trigger": {"id": evento},
                                "qc5_ora_dello_scadere": ora if qc5 == "A" else 0})
    assert (reso.strip() == "True") is atteso, nome


@pytest.mark.parametrize(("nome", "scelta", "letture", "comandi", "atteso"), [
    # tasto 0 a 0,5 s e tasto 1 a 1,8 s, in viaggio: letti 0 a 5,0 s e 1 a 5,95 s (comando d'avvio letto a 4,0 s)
    ("tasto_dopo_tasto", 1.8, {"v0": 5.0, "v1": 5.95}, {"v1": 0.0}, True),
    # Notturna letta fra la scelta della Velocità 1 e il suo passaggio
    ("notturna_letta_dopo", 1.8, {"v0": -100.0, "v1": 5.95, "v6": 5.0}, {"v1": 0.0}, True),
    # la velocità letta in mezzo è un comando dell'automazione (per esempio la Velocità 0 mandata 0,1 s prima): no
    ("comando_in_mezzo", 1.8, {"v0": 5.0, "v1": 5.95}, {"v1": 0.0, "v0": 4.9}, False),
    # nessuna lettura in mezzo: VMC già a Velocità 1, non cambia nulla (come prima)
    ("gia_a_uno", 5.0, {"v0": -100.0, "v1": 0.5}, {"v1": 0.0}, False),
])
async def test_qc6_tasto_dopo_tasto(hass: HomeAssistant, nome: str, scelta: float, letture: dict[str, float],
                                   comandi: dict[str, float], atteso: bool) -> None:
    _inquinanti(hass, "on", scelta, letture, comandi)
    passo = _passo("Punto QC6")
    reso = _rendi(hass, passo["variables"]["qc6_velocita_1_cambiata"], {})
    assert (reso.strip() == "True") is atteso, nome
