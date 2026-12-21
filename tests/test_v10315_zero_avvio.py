"""10.3.15, giro 2 del controllo completo (agente g2-zero), punti 5 e 8 delle proposte a Vuby (proposta A di entrambi):
Velocità 0 all'avvio degli Inquinanti (CO₂, VOC) e dell'Umidità.

Punto 5 (Q10 «Q10s0», 2.410 casi): Velocità 0 scelta nell'attesa d'avvio (di solito dall'App o dal telecomando della
VMC) e letta proprio allo scadere dell'attesa (A27 N.B. «ALLO SCADERE DELL'ATTESA LA VELOCITA' VIENE RILETTA»). Esempio
A|CO2|s2|a2|L0.5|press|0|15.0: Velocità 0 dall'App a 15,0 s, a 18,0 s la rilettura vede lo 0 e gli Inquinanti partono
da fermi (Velocità 1, E7), ma il Rimando della Scelta prendeva il comando d'avvio dello stesso decimo per un comando in
viaggio che cancella lo 0: a 26,0 s rimandava lo 0 e a 34,95 s gli Inquinanti riavviavano la VMC. Lo stesso con
l'Umidità (A|UMID|s2|a3|L0.5|press|0|35.0) e con il tasto 0 della finestra Telecomando 0,1 s prima dell'avvio con la
VMC ferma (A|VOC|s0|a2|L3.7|card_u|0|17.9: stesso decimo arrotondato del comando d'avvio). Lo 0 è la velocità in uso:
l'avvio l'ha vista. Dalla 10.3.15 il Rimando (variabile ``zero_in_uso_all_avvio``) toglie dai comandi in viaggio il
comando d'avvio dello stesso decimo quando la Velocità 0 è letta (App, telecomando della VMC) nel decimo in cui partono
gli Inquinanti o l'Umidità da Velocità 0, o è un tasto premuto almeno 0,05 s prima dell'avvio: niente rimando né
riavvio. Il tasto 0 premuto nello stesso istante dell'avvio (meno di 0,05 s) si rimanda come prima (decisione 2, A27
N.B. «ANCHE LA VELOCITA' 0 SCELTA NELLO STESSO ISTANTE ... VALE COME SCELTA SUBITO DOPO L'AVVIO»).

Punto 8 (Q11 con lo 0, 60 casi, compresi i 3 «Q1»): tasto Velocità 0 della finestra Telecomando nello stesso istante
dell'avvio, con la VMC già in moto. Esempio A|UMID|s5|a6|L0.5|card_u|0|38.0: la rilettura allo scadere dell'attesa
aspettava che la VMC eseguisse il tasto e l'Umidità partiva come da ferma (VMC in Notturna fino alla fine);
A|CO2|s2|a2|L0.5|card_u|0|18.0: gli Inquinanti partivano da fermi a 20,0 s. Dalla 10.3.15 la rilettura allo scadere
dell'attesa dell'avvio di Inquinanti o Umidità non aspetta il tasto Velocità 0 premuto nello stesso istante (meno di
0,05 s, ora esatta dell'Ultima Scelta) con la VMC letta in moto: l'allerta parte dalla velocità in uso e lo 0 vale come
scelta subito dopo l'avvio (A27 N.B.; G7 «SE LA VMC ERA GIA' IN MOTO: VELOCITA' 0 MEMORIZZATA»; A27 «RIAVVIANO A
VELOCITA' 1 (TIMING 8 SECONDI) LA VMC FERMATA A VELOCITA' 0»). Il punto 9 (tasto con la velocità dell'allerta nello
stesso istante dell'avvio) resta com'era.

Le prove con «rilievo» nel nome falliscono sul codice unito 1481996 e passano dopo; quelle con «regola» passano su
tutte e due. Simulazioni (Home Assistant vero, integrazione nativa, /home/user/w/g2-zero-scratch): 310 casi (tutti i
60 del punto 8, 250 del punto 5: 1 su 10 per allerta, velocità di partenza, avvio dell'Umidità, VMC e fonte) da
decidere su 1481996 e giusti dopo.
"""

from __future__ import annotations

import time
from datetime import datetime, timedelta, timezone

import pytest
from homeassistant.core import HomeAssistant

from tests.test_v10312_rimando import COMANDI, GREZZA, SCELTA, SPIA_INQUINANTI, _rendi, _rimando
from tests.test_v10314_rimando_registro import _cerca
from tests.test_v10315_tasto_ripristino import (
    AVVIO_UMIDITA,
    IP_INTERFACCIA,
    LETTURE,
    PARTENZA_DA_0,
    UMIDITA_DA_0,
    UMIDITA_MANTENUTA_0,
    UMIDITA_SPIA,
    _alle,
    _rilettura,
)

AVVIO_INQUINANTI = "inquinanti_co2_voc_on"
AVVIO_UMIDITA_ID = "spia_umidita_on"


# ------------------------------------------------------------------------------------------------ punto 8
def _aspetta(hass: HomeAssistant, freezer, evento: str, codice: str, prima: float, letta: int = 4) -> bool:
    """Passaggio di ``evento`` (trigger con un'attesa) alla prima rilettura, ora (orologio fermo a X,X3); VMC letta a
    ``letta``; tasto ``codice`` della finestra Telecomando premuto ``prima`` secondi fa (ora esatta dell'Ultima Scelta;
    nel testo l'ora al decimo), non ancora letto. Vero = la rilettura aspetta il tasto (2 s) e l'allerta parte dalla
    velocità del tasto."""
    adesso = int(time.time()) + 0.33
    freezer.move_to(datetime.fromtimestamp(adesso, tz=timezone.utc))
    _alle(hass, IP_INTERFACCIA, "ON-Line", adesso - 1000)
    hass.states.async_set(GREZZA, f"VMGH,0000{letta},0")
    hass.states.async_set(COMANDI, "|".join(["0.0"] * 8))
    hass.states.async_set(LETTURE, "|".join(str(adesso - 100) for _ in range(8)))
    _alle(hass, SCELTA, f"{codice}|{round(adesso - prima, 1)}|scheda", adesso - prima)
    _alle(hass, AVVIO_UMIDITA, "Velocità 2", adesso - 1000)
    _alle(hass, UMIDITA_SPIA, "off", adesso - 500)
    _alle(hass, UMIDITA_DA_0, "off", adesso - 1000)
    _alle(hass, UMIDITA_MANTENUTA_0, "off", adesso - 1000)
    trigger = {"platform": "template", "id": evento, "for": timedelta(seconds=8)}
    return _rendi(hass, _rilettura(), {"trigger": trigger, "repeat": {"index": 1}, "qc5_ora_dello_scadere": 0}).strip().lower() == "true"


@pytest.mark.parametrize("evento", [AVVIO_INQUINANTI, AVVIO_UMIDITA_ID])
@pytest.mark.parametrize("letta", [1, 2, 4, 5, 6])
async def test_rilievo_tasto_0_nello_stesso_istante_dell_avvio_con_la_vmc_in_moto_non_si_aspetta(
        hass: HomeAssistant, freezer, evento: str, letta: int) -> None:
    """A|UMID|s5|a6|L0.5|card_u|0|38.0, A|CO2|s2|a2|L0.5|card_u|0|18.0, A|UMID|s1|a1|L3.7|card_u|0|38.0 (punto 8):
    l'allerta parte dalla velocità in uso, lo 0 è una scelta subito dopo l'avvio (su 1481996 si aspettava il tasto e
    l'allerta partiva come da ferma)."""
    assert _aspetta(hass, freezer, evento, "00000", 0.0, letta) is False


@pytest.mark.parametrize(("evento", "codice", "prima", "letta", "atteso"), [
    (AVVIO_INQUINANTI, "00000", 0.1, 2, True),    # tasto 0,1 s prima dell'avvio: nell'attesa, si aspetta come prima
    (AVVIO_UMIDITA_ID, "00000", 0.1, 5, True),    # (A|CO2|s2|a2|L0.5|card_u|0|17.9, giusto)
    (AVVIO_INQUINANTI, "00000", 2.0, 2, True),
    (AVVIO_INQUINANTI, "00003", 0.0, 2, True),    # un'altra velocità nello stesso istante: come prima (punto 9 e
    (AVVIO_UMIDITA_ID, "00001", 0.0, 4, True),    # velocità diverse dalla 0 non cambiano)
    (AVVIO_INQUINANTI, "00000", 0.0, 0, False),   # VMC già ferma: il tasto è la velocità letta, niente da aspettare
    ("inquinanti_co2_voc_off", "00000", 0.0, 2, True),  # altri eventi: come prima
    ("Inquinanti con Spia PdR Velocità 0 -> Spia PdR Velocità 0 OFF", "00000", 0.0, 2, True),
    ("spia_umidita_off", "00000", 0.0, 3, True),
])
async def test_regola_rilettura_all_avvio_come_prima(hass: HomeAssistant, freezer, evento: str, codice: str,
                                                     prima: float, letta: int, atteso: bool) -> None:
    """Tasto premuto prima dell'avvio, un'altra velocità, la VMC ferma o un altro evento: come prima."""
    assert _aspetta(hass, freezer, evento, codice, prima, letta) is atteso


# ------------------------------------------------------------------------------------------------ punto 5
class _NuovaScelta:
    """Lo stato nuovo dell'Ultima Scelta che avvia il Rimando (``trigger.to_state``), con l'ora esatta del cambio."""

    def __init__(self, stato: str, quando: float) -> None:
        self.state = stato
        self.last_changed = datetime.fromtimestamp(quando, tz=timezone.utc)


def _blocco() -> dict:
    """Le variabili del Rimando «Comandi in viaggio al momento della scelta» (calcolate dopo l'attesa di 1 secondo)."""
    trovato = _cerca(_rimando()["actions"], lambda d: isinstance(d.get("variables"), dict)
                     and "zero_vista" in d["variables"] and "in_viaggio" in d["variables"])
    assert trovato is not None
    return trovato["variables"]


def _in_viaggio(hass: HomeAssistant, *, allerta: str, fonte: str, codice: str = "00000", prima: float = 0.0,
                da_0: bool = True, altri: dict[int, float] | None = None) -> list[int]:
    """Inquinanti («co2») o Umidità («umidita», avvio Velocità 3) partiti ora da Velocità 0 (``da_0``): la spia
    dell'allerta si è accesa all'ora esatta X,X49 e il comando d'avvio è annotato al decimo X,X; scelta ``codice`` con
    ``fonte`` «lettura» (letta 0,01 s prima dell'avvio, nello stesso decimo: la rilettura allo scadere dell'attesa) o
    «scheda» (tasto premuto ``prima`` secondi prima dell'avvio; con 0,098 s è nello stesso decimo arrotondato, come i
    casi della griglia del controllo completo a X,X5); ``altri``: altri comandi dell'automazione (velocità -> secondi
    prima del decimo dell'avvio). Restituisce i comandi in viaggio che possono cancellare la scelta."""
    decimo = round(round(time.time(), 1) - 100, 1)
    avvio = decimo + 0.049
    quando = avvio - (0.01 if fonte == "lettura" else prima)
    ts = round(quando, 1)
    comando = 1 if allerta == "co2" else 3
    ore = {comando: decimo, **{v: decimo - s for v, s in (altri or {}).items()}}
    hass.states.async_set(COMANDI, "|".join(str(ore.get(i, 0.0)) for i in range(8)))
    _alle(hass, SPIA_INQUINANTI, "on" if allerta == "co2" else "off", avvio if allerta == "co2" else avvio - 1000)
    _alle(hass, PARTENZA_DA_0, "on" if allerta == "co2" and da_0 else "off", avvio)
    _alle(hass, UMIDITA_SPIA, "on" if allerta == "umidita" else "off", avvio if allerta == "umidita" else avvio - 1000)
    _alle(hass, UMIDITA_DA_0, "on" if allerta == "umidita" and da_0 else "off", avvio)
    for e in ("input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia",
              "input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia"):
        _alle(hass, e, "off", avvio - 1000)
    stato = f"{codice}|{ts}|{fonte}"
    hass.states.async_set(SCELTA, stato)
    variabili = {"codice": codice, "indice": int(codice), "ts_scelta": ts, "allerta_scelta": "", "in_viaggio": [],
                 "trigger": {"to_state": _NuovaScelta(stato, quando)}}
    blocco = _blocco()
    if "zero_in_uso_all_avvio" in blocco:
        variabili["zero_in_uso_all_avvio"] = _rendi(hass, blocco["zero_in_uso_all_avvio"], variabili).strip() == "True"
    if "zero_vista_dalla_ripresa_free" in blocco:  # 10.3.15 giro 8 (g8-d2): Velocità 0 vista dalla ripresa della Free
        variabili["zero_vista_dalla_ripresa_free"] = (
            _rendi(hass, blocco["zero_vista_dalla_ripresa_free"], variabili).strip() == "True")
    reso = _rendi(hass, blocco["in_viaggio"], variabili).strip()
    return [int(x) for x in reso.strip("[]").split(",") if x.strip()]


@pytest.mark.parametrize("allerta", ["co2", "umidita"])
async def test_rilievo_velocita_0_letta_all_avvio_e_la_velocita_in_uso(hass: HomeAssistant, allerta: str) -> None:
    """A|CO2|s2|a2|L0.5|press|0|15.0, A|UMID|s2|a3|L0.5|press|0|35.0 (punto 5): lo 0 letto allo scadere dell'attesa
    è la velocità con cui l'allerta è partita: il comando d'avvio dello stesso decimo non è in viaggio, niente rimando
    (su 1481996: in viaggio, lo 0 si rimandava 8 s dopo e poi l'allerta riavviava la VMC)."""
    assert _in_viaggio(hass, allerta=allerta, fonte="lettura") == []


@pytest.mark.parametrize("allerta", ["co2", "umidita"])
async def test_rilievo_tasto_0_prima_dell_avvio_con_la_vmc_ferma(hass: HomeAssistant, allerta: str) -> None:
    """A|VOC|s0|a2|L3.7|card_u|0|17.9 (punto 5, 10 casi): tasto 0 0,1 s prima dell'avvio, VMC già ferma, nello stesso
    decimo arrotondato del comando d'avvio: è la velocità in uso (su 1481996: rimandato e poi riavvio)."""
    assert _in_viaggio(hass, allerta=allerta, fonte="scheda", prima=0.098) == []


async def test_rilievo_un_comando_piu_vecchio_in_viaggio_resta(hass: HomeAssistant) -> None:
    """Con un altro comando dell'automazione ancora in viaggio (Velocità 4 mandata 5 s prima) resta in viaggio solo
    quello: la scelta si rimanda se lui la cancella (su 1481996 anche il comando d'avvio: [1, 4])."""
    assert _in_viaggio(hass, allerta="co2", fonte="lettura", altri={4: 5.0}) == [4]


@pytest.mark.parametrize(("allerta", "fonte", "codice", "prima", "da_0", "altri", "atteso"), [
    ("co2", "scheda", "00000", 0.01, True, None, [1]),       # tasto 0 nello stesso istante dell'avvio: si rimanda
    ("umidita", "scheda", "00000", 0.0, True, None, [3]),    # (decisione 2, A|CO2|s0|a2|L0.5|card_u|0|18.0: giusto)
    ("co2", "lettura", "00002", 0.0, True, None, [1]),       # un'altra velocità: come prima
    ("co2", "lettura", "00000", 0.0, False, None, [1]),      # allerta non partita da Velocità 0: come prima
    ("umidita", "lettura", "00000", 0.0, False, None, [3]),
])
async def test_regola_comandi_in_viaggio_come_prima(hass: HomeAssistant, allerta: str, fonte: str, codice: str,
                                                    prima: float, da_0: bool, altri: dict | None,
                                                    atteso: list[int]) -> None:
    """Fuori dalla Velocità 0 in uso all'avvio i comandi in viaggio sono quelli di prima."""
    assert _in_viaggio(hass, allerta=allerta, fonte=fonte, codice=codice, prima=prima, da_0=da_0,
                       altri=altri) == atteso
