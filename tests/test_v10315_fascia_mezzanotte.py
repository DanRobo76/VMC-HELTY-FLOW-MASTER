"""10.3.15, punto 9 dei punti ambigui del Foglio Logiche (decisione del proprietario del 16-12-2026): Fascia del
Calendario di ieri dentro un'allerta Congelamento o Δ Temp. a cavallo della mezzanotte.

Foglio C6 e D6 «SE DURANTE L'ALLERTA UNA FASCIA DEL CALENDARIO INIZIA O FINISCE, A FINE ALLERTA DECIDE IL CALENDARIO
(VELOCITA' DELLA FASCIA, OPPURE VELOCITA' 0 SE LA FASCIA E' FINITA)»; A25 N.B. «LE FASCE NON POSSONO ATTRAVERSARE LA
MEZZANOTTE» (la Fascia no, l'allerta sì). La 10.3.14 (C1-N8) accendeva a fine allerta la Spia delle sole Fasce di oggi
iniziate e finite durante l'allerta: con l'allerta iniziata ieri e una Fascia di ieri tutta dentro, a fine allerta tornava
la velocità di prima (simulatore, scenario P9|CONG|IERI2|F: VMC a 3 alle 22:50, Congelamento fino alle 00:20, Fascia di
ieri 23:00-23:40: a fine allerta Velocità 3 invece di Velocità 0). Ora, nei rami di fine Congelamento e di fine Δ Temp.,
si accende anche la Spia delle Fasce dei giorni prima (fino a 7: un Δ Temp. può durare più giorni) iniziate dopo l'inizio
dell'allerta, con gli orari validi del giorno (le stesse regole di «1° Accensione programmata»), salvo con una Fascia di
oggi in corso (decide lei): il blocco «Calendario in transizione» non fa la ripresa e la fine della Fascia (trigger del
giorno, che aspetta la fine di Congelamento e Δ Temp.) porta la VMC a Velocità 0.

Prove con i passi veri dell'Automazione VMC Master resi da Home Assistant (piccolo esecutore di test_b35_calendario), come
test_v10314_fine_allerta (C1-N8). Le prove «velocita_0» falliscono su 35a8213 (10.3.14); i controlli («come_prima»)
passano su tutte e due.

Gemella: la previsione di fine allerta delle schede Congelamento e Δ Temp. della scheda manuale («AL TERMINE DELL'ALLERTA
LA VMC RESTERÀ A VELOCITÀ 0 ...»): ora la stessa regola dell'Automazione (Fasce dei giorni prima e di oggi iniziate e
finite durante l'allerta, Spia di un altro giorno accesa), e con una Fascia di oggi iniziata durante l'allerta e in corso
la velocità della Fascia (anche con la 1° Fascia finita durante l'allerta: la 2° in corso decide, «Allerta a cavallo
delle due fasce»); la stessa previsione nella scheda nativa generata (nomi di domani). Le prove «scheda_velocita_0»,
«scheda_fascia_in_corso_dopo_la_1» e «scheda_nativa» (salvo i controlli) falliscono su 35a8213.
"""

from __future__ import annotations

import re
from datetime import datetime
from pathlib import Path

import pytest
from homeassistant.util import dt as dt_util

from tests.test_b35_calendario import GIORNI, INTERRUTTORE, SPIA_CNE, _automazione, _esegui, _nuovo_esito, _rami
from tests.test_b35_calendario import _render, _stato_base
from tests.test_b36_allerte import _stato
from tests.test_b36_calendario import ALLERTE, _allerta_in_corso, _trigger
from tests.test_v10314_fine_allerta import _fine_allerta_c1n8
from tests.test_b36_testi import _norm, _schede_gelo_delta
from tests.test_b36_testi import _render as _render_scheda
from tests.nativa.scheda.traduci_scheda import mappa_fase_1

RAMI = list(ALLERTE)
NOMI = {"lunedi": "Lunedi", "martedi": "Martedi", "mercoledi": "Mercoledi", "giovedi": "Giovedi",
        "venerdi": "Venerdi", "sabato": "Sabato", "domenica": "Domenica"}
SPENTO = ("00:00:00", "00:00:00", "00:00:00", "00:00:00")


def _valido(orari: tuple[str, str, str, str]) -> bool:
    """Le regole del sensore «1° Accensione programmata» (orari del giorno validi)."""
    a1, s1, a2, s2 = orari
    return a1 < s1 and a2 < s2 and a1 < a2 and s1 < s2 and len({a1, s1, a2, s2}) == 4 and a2 > s1


def _mezzanotte(hass, freezer, ramo: str, inizio: tuple[int, int, int, int], orari: dict[str, tuple[str, str, str, str]],
                adesso: tuple[int, int, int, int] = (11, 23, 0, 20), spie_accese: tuple[str, ...] = ()) -> None:
    """Lunedì 23-11-2026 alle 00:20 (``adesso``: mese, giorno, ora, minuti), Calendario acceso; orari delle Fasce per
    giorno (gli altri giorni «Disabilitata», 00:00 per tutti gli orari); VMC a Velocità 0 dell'allerta ``ramo`` iniziata
    a ``inizio`` (mese, giorno, ora, minuti; memoria della Velocità 2). Le Spie delle Fasce sono spente salvo
    ``spie_accese``. Gli istanti si fanno qui, con il fuso orario delle prove di Home Assistant (impostato dopo l'import
    del modulo)."""
    mese, giorno, ora, minuti = adesso
    freezer.move_to(_quando(mese, giorno, ora, minuti))
    _stato_base(hass)
    for g in GIORNI:
        a1, s1, a2, s2 = orari.get(g, SPENTO)
        for chiave, valore in ((f"accensione_{g}", a1), (f"spegnimento_{g}", s1), (f"accensione_{g}_2", a2),
                               (f"spegnimento_{g}_2", s2)):
            hass.states.async_set(f"input_datetime.vmc_master_{chiave}", valore)
    oggi = GIORNI[dt_util.now().weekday()]
    stato_oggi = NOMI[oggi] if _valido(orari.get(oggi, SPENTO)) else "Disabilitata"
    for sensore in ("accensione", "spegnimento"):
        for fascia in ("", "_2"):
            hass.states.async_set(f"sensor.vmc_master_status_{sensore}_vmc_tramite_calendario{fascia}", stato_oggi)
    for spia in spie_accese:
        hass.states.async_set(f"input_boolean.vmc_master_spia_calendario_{spia}", "on")
    _allerta_in_corso(hass, ramo, dt_util.now().timestamp())
    spia_allerta, _ = ALLERTE[ramo]
    hass.states.async_set(spia_allerta, "off")
    hass.states.async_set(spia_allerta, "on", timestamp=_quando(*inizio).timestamp())
    hass.states.async_set(SPIA_CNE, "off")


def _quando(mese: int, giorno: int, ora: int, minuti: int) -> datetime:
    return datetime(2026, mese, giorno, ora, minuti, tzinfo=dt_util.get_default_time_zone())


def _accese(hass) -> set[str]:
    """Le Spie delle Fasce accese, come «giorno_fascia»."""
    return {f"{g}_{n}" for g in GIORNI for n in (1, 2)
            if _stato(hass, f"input_boolean.vmc_master_spia_calendario_{g}_{n}") == "on"}


DOMENICA_2_DENTRO = {"domenica": ("08:00:00", "10:00:00", "23:00:00", "23:40:00")}


# ------------------------------------------------------------------------------------------------ Velocità 0
@pytest.mark.parametrize("ramo", RAMI)
@pytest.mark.parametrize(
    ("orari", "attese"),
    [
        (DOMENICA_2_DENTRO, {"domenica_2"}),  # P9|*|IERI2: 2° Fascia di ieri tutta dentro l'allerta
        ({"domenica": ("23:00:00", "23:20:00", "23:30:00", "23:50:00")}, {"domenica_1", "domenica_2"}),  # IERI12
        ({"domenica": ("22:50:00", "23:00:00", "23:58:00", "23:59:00")}, {"domenica_1", "domenica_2"}),  # dal minuto
        # dell'inizio dell'allerta fino all'ultimo minuto del giorno
    ],
    ids=["ieri_2", "ieri_1_e_2", "ieri_dal_minuto_dell_inizio"],
)
async def test_p9_fascia_di_ieri_dentro_l_allerta_velocita_0(hass, freezer, ramo, orari, attese) -> None:
    """Allerta da domenica 22:50 a lunedì 00:20: a fine allerta le Spie delle Fasce di ieri tutte dentro l'allerta si
    accendono, nessuna ripresa della Velocità 2 e la fine della Fascia di ieri (trigger «N° Domenica Off») porta la VMC a
    Velocità 0 (10.3.14: nessuna Spia, ripresa della Velocità 2)."""
    _mezzanotte(hass, freezer, ramo, (11, 22, 22, 50), orari)
    continua, esito = _fine_allerta_c1n8(hass, ramo)
    assert not continua and esito["comandi"] == []
    assert _accese(hass) == attese
    assert all(_stato(hass, e) == "off" for e in ALLERTE[ramo])
    for spia in sorted(attese):
        n = spia[-1]
        assert _render(hass, _trigger(f"{n}° Domenica Off")["value_template"]) == "True"
    esito = _nuovo_esito()
    _esegui(hass, _rami(_automazione())[f"{sorted(attese)[-1][-1]}° Domenica Off"]["sequence"], {}, esito)
    assert esito["comandi"] == ["velocita_0"]


@pytest.mark.parametrize("ramo", RAMI)
@pytest.mark.parametrize(
    ("inizio", "orari", "attese"),
    [
        # Δ Temp. da sabato 22:50 a lunedì 00:20: la 2° Fascia di sabato (dopo l'inizio) e le due di domenica
        ((11, 21, 22, 50), {"sabato": ("08:00:00", "10:00:00", "23:00:00", "23:40:00"),
                                   "domenica": ("08:00:00", "10:00:00", "18:00:00", "20:00:00")},
         {"sabato_2", "domenica_1", "domenica_2"}),
        # 8 giorni (da domenica 15-11 alle 12:00): anche le Fasce di lunedì 16-11, più tardi del minuto di adesso
        ((11, 15, 12, 0), {"lunedi": ("08:00:00", "10:00:00", "18:00:00", "20:00:00")},
         {"lunedi_1", "lunedi_2"}),
    ],
    ids=["da_sabato", "otto_giorni"],
)
async def test_p9_allerta_di_piu_giorni_velocita_0(hass, freezer, ramo, inizio, orari, attese) -> None:
    """Allerta di più giorni: si accendono le Spie delle Fasce di tutti i giorni dell'allerta iniziate dopo il suo inizio
    (10.3.14: nessuna Spia, ripresa della Velocità 2)."""
    _mezzanotte(hass, freezer, ramo, inizio, orari)
    continua, esito = _fine_allerta_c1n8(hass, ramo)
    assert not continua and esito["comandi"] == []
    assert _accese(hass) == attese


# ------------------------------------------------------------------------------------------------ controlli
@pytest.mark.parametrize("ramo", RAMI)
@pytest.mark.parametrize(
    ("inizio", "orari", "interruttore"),
    [
        ((11, 22, 22, 50), {"domenica": ("08:00:00", "10:00:00", "18:00:00", "20:00:00")}, "on"),  # finite prima
        ((11, 23, 0, 5), DOMENICA_2_DENTRO, "on"),  # allerta iniziata oggi: la Fascia di ieri era già finita
        ((11, 22, 22, 50), {"domenica": ("23:00:00", "23:40:00", "23:30:00", "23:50:00")}, "on"),  # Disabilitata
        ((11, 22, 22, 50), DOMENICA_2_DENTRO, "off"),  # VMC ON/OFF in Funzione del Calendario su OFF
        ((11, 22, 23, 41), DOMENICA_2_DENTRO, "on"),  # allerta iniziata dopo la fine della Fascia
    ],
    ids=["finite_prima_dell_allerta", "allerta_di_oggi", "giorno_disabilitato", "calendario_spento",
         "allerta_dopo_la_fascia"],
)
async def test_p9_fascia_di_ieri_non_dentro_l_allerta_come_prima(hass, freezer, ramo, inizio, orari,
                                                                  interruttore) -> None:
    """Controlli: nessuna Spia accesa e la ripresa continua come nella 10.3.14."""
    _mezzanotte(hass, freezer, ramo, inizio, orari)
    hass.states.async_set(INTERRUTTORE, interruttore)
    continua, esito = _fine_allerta_c1n8(hass, ramo)
    assert continua and esito["comandi"] == []
    assert _accese(hass) == set()


@pytest.mark.parametrize("ramo", RAMI)
async def test_p9_fascia_di_oggi_in_corso_decide_lei_come_prima(hass, freezer, ramo) -> None:
    """Fascia di ieri dentro l'allerta e 1° Fascia di oggi iniziata durante l'allerta e ancora in corso (00:10-01:00):
    decide la Fascia di oggi (trigger «1° Lunedi On»), la Spia della Fascia di ieri resta spenta, così la sua fine non
    manda una Velocità 0 prima della velocità della Fascia (come nella 10.3.14: scenario P9|*|IERI2+OGGI1-INCORSO)."""
    orari = {**DOMENICA_2_DENTRO, "lunedi": ("00:10:00", "01:00:00", "06:00:00", "07:00:00")}
    _mezzanotte(hass, freezer, ramo, (11, 22, 22, 50), orari)
    continua, esito = _fine_allerta_c1n8(hass, ramo)
    assert not continua and esito["comandi"] == []  # Calendario in transizione (Fascia di oggi iniziata)
    assert _accese(hass) == set()
    assert _render(hass, _trigger("1° Lunedì On")["value_template"]) == "True"
    assert _render(hass, _trigger("2° Domenica Off")["value_template"]) == "False"


@pytest.mark.parametrize("ramo", RAMI)
async def test_p9_fascia_di_ieri_gia_iniziata_come_prima(hass, freezer, ramo) -> None:
    """Fascia di ieri iniziata prima dell'allerta (22:30-23:40, Spia accesa) e finita durante: la Spia era già accesa,
    nessuna Spia nuova; la transizione la decide la Spia di un altro giorno accesa (C1-4), come nella 10.3.14."""
    orari = {"domenica": ("08:00:00", "10:00:00", "22:30:00", "23:40:00")}
    _mezzanotte(hass, freezer, ramo, (11, 22, 22, 50), orari, spie_accese=("domenica_2",))
    continua, esito = _fine_allerta_c1n8(hass, ramo)
    assert not continua and esito["comandi"] == []
    assert _accese(hass) == {"domenica_2"}


# ------------------------------------------------------------------------------------------------ struttura
def test_p9_i_due_rami_usano_lo_stesso_modello() -> None:
    """Congelamento e Δ Temp.: lo stesso modello delle Fasce dentro l'allerta, salvo la Spia dell'allerta."""
    rami = _rami(_automazione())
    gelo, delta = (rami[r]["sequence"][0]["variables"]["fasce_dentro_l_allerta"] for r in RAMI)
    assert gelo.replace("congelamento_verifica", "delta_temp_verifica") == delta
    for testo in (gelo, delta):
        assert "timedelta(days=k)" in testo and "ns.in_corso" in testo
        assert "[1, 2, 3, 4, 5, 6, 7]" in testo


# ------------------------------------------------------------------------------------------------ scheda (gemella)
SCHEDA = {"Congelamento OFF": ("congelamento_verifica", 0, 11), "delta_temp_OFF": ("delta_temp_verifica", 1, 7)}
ZERO = "A <strong>VELOCITÀ 0</strong> (FASCIA DEL CALENDARIO TERMINATA DURANTE L'ALLERTA)"  # «RESTERÀ» o «SARÀ»
FASCIA = "RIPRESA AUTOMATICA DELLA VMC SULLA <strong>VELOCITÀ DELLA FASCIA DEL CALENDARIO</strong>"
RIPRESA = "RIPRESA AUTOMATICA DELLA VMC SULLA <strong>VELOCITA' 2</strong>"


def _previsioni(hass, ramo: str) -> list[str]:
    """Gli annunci di fine allerta della scheda dell'allerta ``ramo`` (11 Congelamento, 7 Δ Temp.), resi con la memoria
    della Velocità 2."""
    _, indice, quanti = SCHEDA[ramo]
    testa, annunci = _schede_gelo_delta()[indice]
    assert len(annunci) == quanti
    return [_norm(_render_scheda(hass, testa + annuncio, {"spia_velocita_2": "on"})) for annuncio in annunci]


@pytest.mark.parametrize("ramo", RAMI)
@pytest.mark.parametrize(
    ("inizio", "orari", "spie_accese"),
    [
        ((11, 22, 22, 50), DOMENICA_2_DENTRO, ()),  # P9|*|IERI2
        ((11, 21, 22, 50), {"sabato": ("08:00:00", "10:00:00", "23:00:00", "23:40:00")}, ()),  # da sabato
        ((11, 22, 22, 50), {"lunedi": ("00:05:00", "00:15:00", "06:00:00", "07:00:00")}, ()),  # oggi dentro (C1-N8)
        ((11, 22, 22, 50), {"domenica": ("08:00:00", "10:00:00", "22:30:00", "23:40:00")}, ("domenica_2",)),  # C1-4
    ],
    ids=["ieri_2", "da_sabato", "oggi_dentro_dopo_la_mezzanotte", "spia_di_ieri_accesa"],
)
async def test_p9_scheda_velocita_0(hass, freezer, ramo, inizio, orari, spie_accese) -> None:
    """La scheda annuncia la Velocità 0 come fa l'Automazione (10.3.14: ripresa della Velocità 2)."""
    _mezzanotte(hass, freezer, ramo, inizio, orari, spie_accese=spie_accese)
    for testo in _previsioni(hass, ramo):
        assert ZERO in testo, testo


@pytest.mark.parametrize("ramo", RAMI)
@pytest.mark.parametrize(
    ("inizio", "orari", "interruttore", "atteso"),
    [
        ((11, 22, 22, 50), {"domenica": ("08:00:00", "10:00:00", "18:00:00", "20:00:00")}, "on", RIPRESA),
        ((11, 23, 0, 5), DOMENICA_2_DENTRO, "on", RIPRESA),
        ((11, 22, 22, 50), {"domenica": ("23:00:00", "23:40:00", "23:30:00", "23:50:00")}, "on", RIPRESA),
        ((11, 22, 22, 50), DOMENICA_2_DENTRO, "off", RIPRESA),
        ((11, 22, 23, 41), DOMENICA_2_DENTRO, "on", RIPRESA),
        ((11, 22, 22, 50), {**DOMENICA_2_DENTRO, "lunedi": ("00:10:00", "01:00:00", "06:00:00", "07:00:00")}, "on",
         FASCIA),
    ],
    ids=["finite_prima_dell_allerta", "allerta_di_oggi", "giorno_disabilitato", "calendario_spento",
         "allerta_dopo_la_fascia", "fascia_di_oggi_in_corso"],
)
async def test_p9_scheda_come_prima(hass, freezer, ramo, inizio, orari, interruttore, atteso) -> None:
    """Controlli della scheda: la stessa previsione della 10.3.14."""
    _mezzanotte(hass, freezer, ramo, inizio, orari)
    hass.states.async_set(INTERRUTTORE, interruttore)
    for testo in _previsioni(hass, ramo):
        assert atteso in testo, testo


@pytest.mark.parametrize("ramo", RAMI)
async def test_p9_scheda_fascia_in_corso_dopo_la_1(hass, freezer, ramo) -> None:
    """Stesso giorno: allerta dalle 07:00, 1° Fascia 06:00-09:00 (iniziata prima, Spia accesa) finita durante l'allerta e
    2° Fascia 10:00-14:00 iniziata durante l'allerta e in corso alle 12:00. L'Automazione: nessuna ripresa (Calendario in
    transizione), la fine della 1° Fascia non ferma la VMC («Allerta a cavallo delle due fasce») e la 2° Fascia parte;
    la scheda ora annuncia la velocità della Fascia (10.3.14: Velocità 0)."""
    orari = {"lunedi": ("06:00:00", "09:00:00", "10:00:00", "14:00:00")}
    _mezzanotte(hass, freezer, ramo, (11, 23, 7, 0), orari, adesso=(11, 23, 12, 0), spie_accese=("lunedi_1",))
    for testo in _previsioni(hass, ramo):
        assert FASCIA in testo and ZERO not in testo, testo
    continua, esito = _fine_allerta_c1n8(hass, ramo)
    assert not continua and esito["comandi"] == []
    assert _accese(hass) == {"lunedi_1"}
    assert _render(hass, _trigger("1° Lunedì Off")["value_template"]) == "True"
    esito = _nuovo_esito()
    _esegui(hass, _rami(_automazione())["1° Lunedì Off"]["sequence"], {}, esito)
    assert esito["comandi"] == []
    assert _render(hass, _trigger("2° Lunedì On")["value_template"]) == "True"


def test_p9_scheda_struttura() -> None:
    """Ognuna delle due schede guarda la Spia della sua allerta; la regola delle Fasce è la stessa."""
    (gelo, _), (delta, _) = _schede_gelo_delta()
    for testa, (spia, _, _) in ((gelo, SCHEDA["Congelamento OFF"]), (delta, SCHEDA["delta_temp_OFF"])):
        assert f"expand('input_boolean.vmc_master_{spia}_soglia_valore_spia') | first" in testa
        assert "timedelta(days=k)" in testa and "cal_oggi_in_corso" in testa and "cal_ns.altro" in testa
        assert ("{% set cal_uscita = ((cal_sp1 and not cal_in1) or (cal_sp2 and not cal_in2) or cal_ns.altro or "
                "cal_ns.dentro) and not cal_ingresso %}") in testa
    assert gelo.replace("congelamento_verifica", "delta_temp_verifica") == delta


# ------------------------------------------------------------------------------------------------ scheda nativa
NATIVA = Path(__file__).resolve().parent.parent / "custom_components" / "vmc_master" / "nativa" / "scheda_nativa.txt"


def _schede_native() -> list[tuple[str, list[str]]]:
    """Come _schede_gelo_delta, sulla scheda nativa generata (Congelamento, poi Δ Temp.)."""
    scheda = NATIVA.read_text(encoding="utf-8").replace("\r\n", "\n")
    schede = []
    inizio = 0
    while (inizio := scheda.find("{% set cal_g = ", inizio + 1)) != -1:
        testa = scheda[inizio: scheda.index("{% set ti_vmc_ripresa", inizio)]
        fine = scheda.find("{% set cal_g = ", inizio + 1)
        corpo = scheda[inizio: fine if fine != -1 else len(scheda)]
        annunci = [corpo[i: corpo.index("endif %}", i) + len("endif %}")]
                   for i in [m.start() for m in re.finditer(r"\{% if cal_uscita %\}", corpo)]]
        schede.append((testa, annunci))
    return schede


def _in_nativa(hass) -> None:
    """Gli stati delle prove anche con i nomi della nativa (binary_sensor, time, switch), con lo stesso last_changed."""
    mappa = mappa_fase_1()
    for stato in list(hass.states.async_all()):
        nuovo = mappa.get(stato.entity_id)
        if nuovo and nuovo != stato.entity_id:
            hass.states.async_set(nuovo, stato.state, dict(stato.attributes), timestamp=stato.last_changed.timestamp())


@pytest.mark.parametrize("ramo", RAMI)
@pytest.mark.parametrize(
    ("inizio", "orari", "adesso", "spie_accese", "atteso"),
    [
        ((11, 22, 22, 50), DOMENICA_2_DENTRO, (11, 23, 0, 20), (), ZERO),
        ((11, 22, 22, 50), {"domenica": ("08:00:00", "10:00:00", "22:30:00", "23:40:00")}, (11, 23, 0, 20),
         ("domenica_2",), ZERO),
        ((11, 23, 7, 0), {"lunedi": ("06:00:00", "09:00:00", "10:00:00", "14:00:00")}, (11, 23, 12, 0), ("lunedi_1",),
         FASCIA),
        ((11, 22, 22, 50), {"domenica": ("08:00:00", "10:00:00", "18:00:00", "20:00:00")}, (11, 23, 0, 20), (),
         RIPRESA),
        ((11, 22, 22, 50), {**DOMENICA_2_DENTRO, "lunedi": ("00:10:00", "01:00:00", "06:00:00", "07:00:00")},
         (11, 23, 0, 20), (), FASCIA),
    ],
    ids=["ieri_2", "spia_di_ieri_accesa", "fascia_in_corso_dopo_la_1", "controllo_finite_prima_dell_allerta",
         "controllo_fascia_di_oggi_in_corso"],
)
async def test_p9_scheda_nativa(hass, freezer, ramo, inizio, orari, adesso, spie_accese, atteso) -> None:
    """La scheda nativa generata (binary_sensor della Spia dell'allerta, time degli orari) prevede come la scheda."""
    _mezzanotte(hass, freezer, ramo, inizio, orari, adesso=adesso, spie_accese=spie_accese)
    _in_nativa(hass)
    _, indice, quanti = SCHEDA[ramo]
    testa, annunci = _schede_native()[indice]
    assert len(annunci) == quanti
    for annuncio in annunci:
        testo = _norm(_render_scheda(hass, testa + annuncio, {"spia_velocita_2": "on"}))
        assert atteso in testo, testo
    # la nativa guarda solo i nomi di domani
    assert "input_boolean." not in testa and "input_datetime." not in testa
