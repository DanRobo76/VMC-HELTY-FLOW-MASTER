"""10.3.15, giro 9 (Classe F del controllo completo, Black-Out, con QF5 = B): ripristino e rimando.

1. Ripristino contato dal ritorno ON-Line invece che dalla velocità leggibile (Foglio A23 «PER RILEVAMENTO E
   RIPRISTINO - TIMING 32 SECONDI [...] DA QUANDO LA SUA VELOCITA' TORNA LEGGIBILE»): gli 8 trigger «Black-Out Velocità
   <v> [OFF, Ripristino]» (id «Black-Out Off ...») chiedevano solo la VMC ON-Line; con il ping tornato prima della
   prima lettura il ripristino partiva prima dei 32 s dalla velocità leggibile (es. F|S|CO2|s5|L0.5|D60|V1|59.0:
   ON-Line a 119 s, prima lettura a 123,95 s, ripristino a 151,05 invece che a 155,95 s). Dalla 10.3.15 chiedono anche
   la velocità leggibile (``sensor.vmc_master_status_ventola`` non «unavailable», come il ritorno della Fascia dopo un
   Black-Out), nel trigger, nella guardia «Evento ancora valido» e nelle 2 copie del Countdown Attese.
2. Velocità comandata poco prima o durante l'interruzione e mai letta (A23 ultimo capoverso «SE LA VMC RIPARTE DA SOLA
   A VELOCITA' 1 DOPO UN'INTERRUZIONE NON RILEVATA [...] SI RIMANDA L'ULTIMA VELOCITA' LETTA PRIMA DELL'INTERRUZIONE»):
   l'automazione «VMC Master - Ripartenza della VMC» non scattava se dopo l'ultima lettura di prima l'automazione aveva
   mandato un comando di un'altra velocità (es. F|S|PDR|s2|L0.5|D30|V1|20.9: avvio del Lim. Δ PdR a 26 s con la VMC
   spenta, VMC ripartita a Velocità 1 e rimasta lì; F|S|UMID|s0|L0.5|D10|V1|38.8: avvio dell'Umidità a 38 s, lettura
   di prima 0). Dalla 10.3.15 solo un comando della Velocità 1 (la velocità letta) ferma il rimando; il tasto di
   un'altra velocità della finestra Telecomando resta una scelta (A23 «UNA VELOCITA' SCELTA PRIMA DEL RIPRISTINO
   RESTA»).

Le prove con «rilievo» nel nome falliscono su f89cd5b e passano dopo. I modelli sono resi da Home Assistant e dal codice
tradotto della modalità nativa (``_rendi``: stesso risultato).
"""

from __future__ import annotations

import pytest
from homeassistant.core import HomeAssistant

from tests.test_b35_allerte import BLACK_OUT, FASE, IP, _automazione, _spente
from tests.test_b36_allerte import CALENDARIO
from tests.test_v10312_rimando import _auto, _imposta, _rendi

VENTOLA = "sensor.vmc_master_status_ventola"
LEGGIBILE = "states('sensor.vmc_master_status_ventola') not in ['unavailable', 'unknown', '']"
SPIE = {"Black-Out Off Vel. 0": "0", "Black-Out Off Vel. 1": "1", "Black-Out Off Vel. 2": "2",
        "Black-Out Off Vel. 3": "3", "Black-Out Off Vel. 4": "4", "Black-Out Off Notturna": "notturna",
        "Black-Out Off Iperventilazione": "iperventilazione", "Black-Out Off Free Cool./Heat.": "freecooling"}


def _norm(testo: str) -> str:
    return " ".join(str(testo).split())


def _trigger_ripristino(tid: str) -> dict:
    (t,) = [t for t in _automazione()["triggers"] if t.get("id") == tid]
    return t


def _guardia(tid: str) -> str:
    """La copia del trigger nel controllo «Evento ancora valido» all'inizio delle azioni (ramo ``elif trigger.id``)."""
    (riga,) = [r.split("{%- elif")[0].split("{%- else")[0]
               for r in _testo_automazione().split("{%- elif trigger.id == ")[1:] if r.startswith(f"'{tid}' -%}}")]
    return riga


def _testo_automazione() -> str:
    from tests.test_b35_allerte import PKG
    return (PKG / "vmc_master_automazione.txt").read_text(encoding="utf-8")


def _copie_countdown(tid: str) -> list[str]:
    numero = {"0": "0", "1": "1", "2": "2", "3": "3", "4": "4"}.get(SPIE[tid])
    nome = f"Black-Out Velocità {numero} terminato" if numero else None
    countdown = _auto("VMC Master - Countdown Attese Automazione")
    out = []
    for t in countdown["triggers"]:
        v = _norm(t.get("value_template", ""))
        if f"states('input_boolean.vmc_master_spia_velocita_{SPIE[tid]}') == \"on\"" in v.replace("'on'", '"on"') \
                and "blackout_ripristino" in str(t.get("id", "")) and (nome is None or nome in str(t["id"])):
            out.append(v)
    return out


@pytest.mark.parametrize("tid", sorted(SPIE))
def test_rilievo_ripristino_con_la_velocita_leggibile_in_tutte_le_copie(tid: str) -> None:
    """Il trigger del ripristino, la sua guardia e le 2 copie del Countdown chiedono la velocità leggibile."""
    trigger = _norm(_trigger_ripristino(tid)["value_template"])
    assert LEGGIBILE in trigger
    assert LEGGIBILE in _norm(_guardia(tid))
    copie = _copie_countdown(tid)
    assert len(copie) == 2, tid
    assert all(LEGGIBILE in c for c in copie)


def _stati_ripristino(hass: HomeAssistant, suffisso: str, ventola: str) -> None:
    stati = {IP: "ON-Line", FASE: "0", **_spente(BLACK_OUT), **_spente(CALENDARIO), VENTOLA: ventola,
             f"input_boolean.vmc_master_spia_velocita_{suffisso}": "on"}
    for e, s in stati.items():
        _imposta(hass, e, s)


@pytest.mark.parametrize("tid", sorted(SPIE))
async def test_rilievo_ripristino_aspetta_la_velocita_leggibile(hass: HomeAssistant, tid: str) -> None:
    """VMC di nuovo ON-Line (ping) con la velocità non ancora letta: il TIMING dei 32 s del ripristino non parte."""
    _stati_ripristino(hass, SPIE[tid], "unavailable")
    testo = _trigger_ripristino(tid)["value_template"]
    assert _rendi(hass, testo, {}).strip().lower() == "false"


@pytest.mark.parametrize("tid", sorted(SPIE))
async def test_regola_ripristino_con_la_velocita_leggibile(hass: HomeAssistant, tid: str) -> None:
    """VMC ON-Line con la velocità letta: il TIMING del ripristino parte (come prima)."""
    _stati_ripristino(hass, SPIE[tid], "VMGO,00001")
    testo = _trigger_ripristino(tid)["value_template"]
    assert _rendi(hass, testo, {}).strip().lower() == "true"


# Ripartenza della VMC: comando di un'altra velocità dopo l'ultima lettura di prima -----------------------------------

def _condizione_comandi() -> str:
    auto = _auto("VMC Master - Ripartenza della VMC")
    (c,) = [c for c in auto["conditions"] if "ns.comando" in c.get("value_template", "")]
    return c["value_template"]


def _variabili(codice_prima: int, comandi: dict[int, float], scelta: list[str] | None = None) -> dict:
    lista = [0.0] * 8
    for k, t in comandi.items():
        lista[k] = t
    return {"comandi": lista, "codice_prima": codice_prima, "prima_dalle": 100.0,
            "scelta": scelta or ["", "0", ""]}


@pytest.mark.parametrize(("codice_prima", "comando"), [(2, 0), (0, 3), (3, 0), (4, 2), (0, 5), (6, 7)])
async def test_rilievo_rimando_con_un_comando_di_un_altra_velocita(hass: HomeAssistant, codice_prima: int,
                                                                   comando: int) -> None:
    """Comando dell'automazione di un'altra velocità (non la 1) dopo l'ultima lettura di prima dell'interruzione
    (avvio o fine di un'allerta poco prima o durante l'interruzione): la Velocità 1 letta è la ripartenza e il rimando
    scatta."""
    testo = _condizione_comandi()
    assert _rendi(hass, testo, _variabili(codice_prima, {comando: 105.0})).strip().lower() == "true"


@pytest.mark.parametrize("codice_prima", [0, 2, 3, 4, 5, 6, 7])
async def test_regola_comando_della_velocita_1_ferma_il_rimando(hass: HomeAssistant, codice_prima: int) -> None:
    """Comando della Velocità 1 dopo l'ultima lettura di prima: la Velocità 1 letta è quella chiesta, niente rimando
    (come prima); un comando prima dell'ultima lettura non conta."""
    testo = _condizione_comandi()
    assert _rendi(hass, testo, _variabili(codice_prima, {1: 105.0})).strip().lower() == "false"
    assert _rendi(hass, testo, _variabili(codice_prima, {1: 95.0, 4: 99.0})).strip().lower() == "true"


async def test_regola_tasto_di_un_altra_velocita_resta_una_scelta(hass: HomeAssistant) -> None:
    """Ultimo tasto della finestra Telecomando di un'altra velocità dopo l'ultima lettura di prima: è una scelta, niente
    rimando (A23 «UNA VELOCITA' SCELTA PRIMA DEL RIPRISTINO RESTA»); il tasto della velocità di prima non lo ferma."""
    testo = _condizione_comandi()
    assert _rendi(hass, testo, _variabili(2, {}, ["00004", "105.0", "scheda"])).strip().lower() == "false"
    assert _rendi(hass, testo, _variabili(2, {}, ["00002", "105.0", "scheda"])).strip().lower() == "true"
