"""10.3.15, giro 16 (Classe F del controllo completo, 1.406 casi F|C|UMID): Umidità partita «in moto» dopo il
ripristino del Black-Out.

Caso tipo F|C|UMID|s2|L0.5|D10|V1|press|3|112.1: Umidità partita a 38,0 s con la VMC a Velocità 2 (in moto: la
memoria dell'Umidità della Velocità 2 si accende all'avvio, la VMC resta a Velocità 2), Black-Out, ripristino della
Velocità 2 (comando a 111,05 s, lettura a 112,05 s), poi la velocità di avvio (Velocità 3) scelta dall'App o dal
telecomando della VMC a 112,1 s. La variabile della velocità di avvio decideva «in moto» SOLO dal Registro (lettura
della velocità in uso prima dell'avvio, comando entro 1 s dall'avvio), che il ripristino riscrive: rispondeva «nulla»
(la velocità di avvio non cambia nulla, QC3 A, che vale per l'Umidità partita da Velocità 0), la scelta non era
memorizzata e a fine Umidità tornava la Velocità 2. Foglio A21 «SE DURANTE L'ALLERTA SI CAMBIA VELOCITA', LA NUOVA
VELOCITA' VIENE MEMORIZZATA DOPO 4 SECONDI E MANTENUTA A FINE UMIDITA'», A23 «CON UN'ALLERTA ANCORA IN CORSO RESTA ALLA
VELOCITA' DELL'ALLERTA E LA VELOCITA' MEMORIZZATA TORNA A FINE ALLERTA».

Ora il segno «Umidità partita in moto» si decide in UN posto, la variabile «umidita_partita_in_moto», che vale anche
quando la memoria dell'Umidità accesa all'avvio non è mai cambiata dopo (la VMC ripassata a quella velocità, per
esempio con il ripristino, non la cambia); la usano la velocità di avvio e la fine dell'Umidità (prima due copie).

Le prove con «rilievo» nel nome falliscono sulla base ecce612 e passano dopo; le «regola» passano su tutte e due.
"""

from __future__ import annotations

import re
import time

import pytest
from homeassistant.core import HomeAssistant
from homeassistant.helpers.template import result_as_boolean

from tests.test_b35_allerte import PKG, _automazione
from tests.test_v10312_rimando import _imposta, _rendi
from tests.test_v10315_black_out_scelta_memoria import _imposta_t

LETTURE = "input_text.vmc_master_ultime_letture_velocita"
COMANDI = "input_text.vmc_master_ultimi_comandi_automazione"
AVVIO = "input_select.vmc_master_speed_umidita"
LETTA = "sensor.vmc_master_status_ventola_lettura_codice_interpretato"
SOGLIA = "input_boolean.vmc_master_umidita_verifica_soglia_valore_spia"
MEMORIE = ["0", "1", "2", "3", "4", "iperventilazione", "notturna", "freecooling"]
MOTO = "umidita_partita_in_moto"
AVVIO_VAR = "umidita_velocita_di_avvio"


def _registro(**ore: float) -> str:
    return "|".join(f"{ore.get(f'v{i}', 0):.2f}" for i in range(8))


def _blocco(nome: str) -> str | None:
    blocchi = [b for b in _automazione()["actions"] if nome in (b.get("variables") or {})]
    return blocchi[0]["variables"][nome] if blocchi else None


def _umidita(hass: HomeAssistant, ora: float, t0: float, memorie: dict[str, tuple[str, float]],
             letture: dict[str, float], comandi: dict[str, float]) -> None:
    """Umidità avviata a ``t0`` con [Set Velocità Umidità di Avvio] a Velocità 3 e la VMC letta a Velocità 3;
    ``memorie``: suffisso -> (stato, ora del cambio) delle memorie dell'Umidità (le altre spente da prima)."""
    _imposta(hass, AVVIO, "Velocità 3")
    _imposta(hass, LETTA, "Velocità 3")
    _imposta_t(hass, SOGLIA, "on", t0)
    for k in MEMORIE:
        stato, ts = memorie.get(k, ("off", ora - 500))
        _imposta_t(hass, f"input_boolean.vmc_master_spia_umidita_velocita_{k}", stato, ts)
    _imposta(hass, LETTURE, _registro(**letture))
    _imposta(hass, COMANDI, _registro(**comandi))


def _velocita_di_avvio(hass: HomeAssistant, evento: str = "umidita_velocita_3") -> str:
    """La variabile della velocità di avvio, con prima (se c'è) quella del segno «in moto», rese da Home Assistant e
    dal codice tradotto della modalità nativa."""
    variabili: dict = {"trigger": {"id": evento}}
    moto = _blocco(MOTO)
    if moto is not None:
        variabili[MOTO] = result_as_boolean(_rendi(hass, moto, variabili).strip())
    return _rendi(hass, _blocco(AVVIO_VAR), variabili).strip()


# 1. I casi F|C|UMID: ripristino del Black-Out dopo l'avvio in moto ------------------------------------------------

@pytest.mark.parametrize("ritardo", [0.0, 0.05, 0.9])
@pytest.mark.parametrize("memoria", ["1", "2", "4", "iperventilazione", "notturna"])
async def test_rilievo_velocita_di_avvio_dopo_il_ripristino_e_cambiata(hass: HomeAssistant, memoria: str,
                                                                      ritardo: float) -> None:
    """Memoria dell'Umidità accesa all'avvio (``ritardo`` s dopo la spia dell'Umidità) e mai cambiata; comando e
    lettura del ripristino della stessa velocità nel Registro dopo l'avvio: è l'Umidità partita in moto («cambiata»;
    prima «nulla»)."""
    ora = time.time()
    t0 = ora - 80
    i = MEMORIE.index(memoria)
    _umidita(hass, ora, t0, {memoria: ("on", t0 + ritardo)},
             letture={f"v{i}": ora - 6, "v3": ora - 4.5}, comandi={f"v{i}": ora - 7})
    assert _velocita_di_avvio(hass) == "cambiata"


async def test_rilievo_velocita_di_avvio_dopo_il_ripristino_con_la_vmc_lenta(hass: HomeAssistant) -> None:
    """Come sopra con la VMC lenta (L3.7): lettura del ripristino dopo la scelta dall'App, nessun comando
    dell'avvio (la VMC era già in moto)."""
    ora = time.time()
    t0 = ora - 130
    _umidita(hass, ora, t0, {"2": ("on", t0)}, letture={"v2": ora - 8.2, "v3": ora - 4.1}, comandi={"v2": ora - 12})
    assert _velocita_di_avvio(hass) == "cambiata"


def test_rilievo_segno_in_moto_in_un_posto() -> None:
    """Il segno «in moto» si calcola in UN posto (variabile «umidita_partita_in_moto», prima della fine dell'Umidità e
    della velocità di avvio): la regola del Registro compare una volta sola e le due variabili usano la nuova."""
    testo = (PKG / "vmc_master_automazione.txt").read_text(encoding="utf-8")
    # TRE SCELTE T2 (R1-CS): senza la parentesi di «r | length == 8 and ...» (il Registro vuoto vale come 8 ore a 0)
    # quattro scelte Q3 (c4): + 8, la copia nel TIMING («for») degli 8 trigger «Umidità ON Vel. X», che non vede le
    # variabili dell'automazione (stesso testo negli 8); nelle azioni resta un posto solo
    regola = r"r\[loop\.index\] \| float\(0\) < t0\b"
    assert len(re.findall(regola, testo)) == 9
    tempi = [str(t["for"]) for t in _automazione()["triggers"] if str(t.get("id", "")).startswith("umidita_velocita_")
             and "for" in t]
    assert len(tempi) == 8 and len(set(tempi)) == 1
    assert sum(len(re.findall(regola, x)) for x in tempi) == 8
    moto = _blocco(MOTO)
    assert moto is not None and "m.state == 'on' and (as_timestamp(m.last_changed, 0) - t0) | abs <= 1" in moto
    assert "{%- if umidita_partita_in_moto -%}" in _blocco(AVVIO_VAR)
    (fine,) = [b for b in _automazione()["actions"] if "if" in b and "then" in b
               and "velocita_tenuta" in (b["then"][0].get("variables") or {})]
    assert "not umidita_partita_in_moto" in fine["then"][0]["variables"]["velocita_tenuta"]
    assert "nm.moto" not in fine["then"][0]["variables"]["velocita_tenuta"]
    nomi = [n for b in _automazione()["actions"] for n in (b.get("variables") or {})]
    assert nomi.index(MOTO) < nomi.index(AVVIO_VAR)


def test_rilievo_testo_del_passo() -> None:
    """Nome del passo nuovo: il Foglio, il ripristino del Black-Out, nessuna velocità numerata sul Black-Out."""
    (blocco,) = [b for b in _automazione()["actions"] if MOTO in (b.get("variables") or {})]
    alias = " ".join(blocco["alias"].split())
    assert "si decide QUI" in alias and "ripristino dopo un Black-Out" in alias and "A21" in alias
    assert "Velocità 1" not in alias


# 2. Regole che restano ----------------------------------------------------------------------------------------------

async def test_regola_in_moto_con_il_registro_di_prima(hass: HomeAssistant) -> None:
    """Umidità partita in moto senza Black-Out: lettura della Velocità 2 prima dell'avvio -> «cambiata»; anche con la
    memoria della Velocità 2 spenta da una scelta memorizzata dopo (Velocità 4)."""
    ora = time.time()
    t0 = ora - 80
    _umidita(hass, ora, t0, {"2": ("on", t0)}, letture={"v2": t0 - 30, "v3": ora - 4.5}, comandi={})
    assert _velocita_di_avvio(hass) == "cambiata"
    _umidita(hass, ora, t0, {"2": ("off", t0 + 20), "4": ("on", t0 + 20)},
             letture={"v2": t0 - 30, "v4": t0 + 16, "v3": ora - 4.5}, comandi={})
    assert _velocita_di_avvio(hass) == "cambiata"


async def test_regola_partita_da_0(hass: HomeAssistant) -> None:
    """Umidità partita da Velocità 0 (memoria 0 accesa all'avvio): la velocità di avvio non cambia nulla
    («avvio_da_0»); con un'altra velocità memorizzata dopo l'avvio (Velocità 4, accesa 20 s dopo) QC3 A: «nulla»,
    anche dopo un ripristino della Velocità 4 (comando e lettura nel Registro)."""
    ora = time.time()
    t0 = ora - 80
    _umidita(hass, ora, t0, {"0": ("on", t0)}, letture={"v0": t0 - 30, "v3": ora - 4.5}, comandi={"v3": t0})
    assert _velocita_di_avvio(hass) == "avvio_da_0"
    _umidita(hass, ora, t0, {"0": ("off", t0 + 20), "4": ("on", t0 + 20)},
             letture={"v0": t0 - 30, "v4": ora - 6, "v3": ora - 4.5}, comandi={"v3": t0, "v4": ora - 7})
    assert _velocita_di_avvio(hass) == "nulla"


async def test_regola_altri_eventi(hass: HomeAssistant) -> None:
    """Altri eventi, o la VMC non letta alla velocità di avvio: «diversa» (niente cambia)."""
    ora = time.time()
    t0 = ora - 80
    _umidita(hass, ora, t0, {"2": ("on", t0)}, letture={"v2": ora - 6, "v3": ora - 4.5}, comandi={"v2": ora - 7})
    assert _velocita_di_avvio(hass, "spia_umidita_on") == "diversa"
    _imposta(hass, LETTA, "Velocità 2")
    assert _velocita_di_avvio(hass) == "diversa"
