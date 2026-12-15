"""10.3.14: ogni comando dell'automazione si ripete ogni 4-5 secondi anche con la velocità della VMC non leggibile
(audit della 10.3.13 pubblicata, nota C2-N5).

Foglio Logiche A27: «OGNI COMANDO DELL'AUTOMAZIONE VIENE RIPETUTO OGNI 4-5 SECONDI FINCHE' LA VMC NON LO ESEGUE» e
N.B. «... LA RIPETIZIONE ... SI FERMA SE LA VMC RESTA OFF-LINE O LA SUA VELOCITA' NON SI LEGGE PER 32 SECONDI»: la
ripetizione ogni 4-5 secondi vale anche mentre la velocità non si legge. Ogni ciclo «comando → 1 s → rilettura della
velocità → 3 s (4 s nei cicli dell'Umidità) → controllo» durava 1 s + 3 s (4 s) più il tempo del comando e della
rilettura: con la VMC che non risponde il comando aspetta la risposta 3 s e il giro durava 7 s (8 s).

Ora il primo passo di ogni ciclo memorizza l'ora dell'invio del comando (``ora_invio_comando``) e l'attesa dopo la
rilettura è solo il tempo che manca a 4,05 s (5,05 s) dall'invio, al massimo i 3 s (4 s) di prima: con la VMC che
risponde subito (comando 0,05 s) l'attesa resta 3 s (4 s) e i comandi partono negli stessi istanti di prima; con la
VMC che non risponde l'attesa si accorcia e il giro resta 4,05 s (5,05 s). Il cambio è fatto su tutti i 572 cicli del
package (212 dell'automazione, 360 degli script) e tradotto nei 562 corpi del motore nativo che li ripetono.

Sulla 1db8d7d falliscono le prove della forma, dei modelli e del giro con la VMC che non risponde (7 s e 8 s); passa
il controllo con la VMC che risponde (4,05 s e 5,05 s, uguale prima e dopo).
"""

from __future__ import annotations

import asyncio
import re
from datetime import timedelta
from functools import lru_cache
from pathlib import Path
from typing import Any

import pytest
from homeassistant.core import HomeAssistant, ServiceCall, callback
from homeassistant.helpers.event import async_call_later
from homeassistant.helpers.template import Template
from homeassistant.setup import async_setup_component
from homeassistant.util import dt as dt_util
from homeassistant.util import yaml as hay
from pytest_homeassistant_custom_component.common import async_fire_time_changed_exact

from custom_components.vmc_master.nativa.motore.contesto import Contesto
from custom_components.vmc_master.nativa.motore.generato_fase4 import modelli as modelli_nativi
from custom_components.vmc_master.nativa.motore.timer import TimerDelMotore

RADICE = Path(__file__).resolve().parents[1]
PKG = RADICE / "custom_components" / "vmc_master" / "package"
GENERATO = RADICE / "custom_components" / "vmc_master" / "nativa" / "motore" / "generato_fase4"
VENTOLA = "sensor.vmc_master_status_ventola"
ORA_INVIO = "{{ as_timestamp(now()) }}"
GIRO = {3: 4.05, 4: 5.05}
SERVIZI = ["vmc_master_velocita_0", "vmc_master_velocita_1", "vmc_master_velocita_2", "vmc_master_velocita_3",
           "vmc_master_velocita_4", "vmc_master_iperventilazione", "vmc_master_notturna", "vmc_master_freecooling"]


def _attesa_nuova(secondi: int) -> str:
    return (f"{{{{ [{secondi}, [0, {GIRO[secondi]} - (as_timestamp(now()) - ora_invio_comando)] | max] | min "
            "| round(2) }}")


# la forma nuova del giro, per i test che controllano i cicli passo per passo
ORA_INVIO_COMANDO = {"ora_invio_comando": ORA_INVIO}
ATTESA_3 = {"delay": {"hours": 0, "minutes": 0, "seconds": _attesa_nuova(3), "milliseconds": 0}}
ATTESA_4 = {"delay": {"hours": 0, "minutes": 0, "seconds": _attesa_nuova(4), "milliseconds": 0}}


@lru_cache
def _file(nome: str) -> Any:
    return hay.load_yaml(str(PKG / nome))


def _e_attesa_di(passo: Any, secondi: int) -> bool:
    if not isinstance(passo, dict) or set(passo) != {"delay"} or not isinstance(passo["delay"], dict):
        return False
    attesa = passo["delay"]
    return attesa.get("seconds") == secondi and all(attesa.get(k, 0) == 0 for k in ("hours", "minutes", "milliseconds"))


def _e_rilettura(passo: Any) -> bool:
    return (isinstance(passo, dict) and passo.get("action") == "homeassistant.update_entity"
            and passo.get("target", {}).get("entity_id") == VENTOLA)


def _cicli(nodo: Any):
    """Ogni ``repeat``/``until`` che manda un comando alla VMC e finisce il giro con «1 s → rilettura della velocità →
    attesa»: i cicli di ripetizione di un comando dell'automazione (il ciclo del Rimando della Scelta, che rimanda la
    scelta dell'utente al massimo 5 volte e aspetta altro prima della rilettura, ha un'altra forma)."""
    if isinstance(nodo, dict):
        ripeti = nodo.get("repeat")
        if isinstance(ripeti, dict) and "until" in ripeti and isinstance(ripeti.get("sequence"), list):
            passi = ripeti["sequence"]
            if (len(passi) >= 4 and _e_attesa_di(passi[-3], 1) and _e_rilettura(passi[-2]) and "delay" in passi[-1]
                    and "shell_command.vmc_master_" in str(passi[:-3])):
                yield ripeti
        for valore in nodo.values():
            yield from _cicli(valore)
    elif isinstance(nodo, list):
        for valore in nodo:
            yield from _cicli(valore)


def _attesa_finale(ripeti: dict) -> int:
    """I secondi dell'attesa dopo la rilettura (3 o 4: quelli di prima o quelli scritti nel modello)."""
    secondi = ripeti["sequence"][-1]["delay"]["seconds"]
    if isinstance(secondi, int):
        return secondi
    return int(re.match(r"\{\{ \[(\d), ", secondi).group(1))


# ------------------------------------------------------------------ forma dei cicli (package e motore nativo)
@pytest.mark.parametrize(("nome", "attese"), [("vmc_master_automazione.txt", {3: 176, 4: 36}),
                                              ("vmc_master.yaml", {3: 360})])
def test_forma_di_tutti_i_cicli_del_package(nome: str, attese: dict[int, int]) -> None:
    """Ogni ciclo memorizza l'ora dell'invio del comando come primo passo e, dopo la rilettura, aspetta solo il tempo
    che manca a 4,05 s (5,05 s) dall'invio; nient'altro cambia (comando, 1 s, rilettura, until)."""
    cicli = list(_cicli(_file(nome)))
    conta: dict[int, int] = {}
    for ripeti in cicli:
        secondi = _attesa_finale(ripeti)
        conta[secondi] = conta.get(secondi, 0) + 1
        primo = ripeti["sequence"][0]
        assert set(primo) == {"variables", "alias"}, primo
        assert primo["variables"] == {"ora_invio_comando": ORA_INVIO}
        assert str(primo["alias"]).startswith("Memorizza l'ora dell'invio del comando")
        assert f"{str(GIRO[secondi]).replace('.', ',')} Secondi" in primo["alias"]
        assert ripeti["sequence"][-1] == {"delay": {"hours": 0, "minutes": 0, "seconds": _attesa_nuova(secondi),
                                                     "milliseconds": 0}} or ripeti["sequence"][-1] == {
            "delay": {"seconds": _attesa_nuova(secondi)}}
        # il nome nuovo non entra in conflitto con le altre variabili del ciclo
        assert str(ripeti).count("ora_invio_comando") == 2
    assert conta == attese


def _corpi_nativi() -> tuple[dict[str, str], list[str]]:
    corpi: dict[str, str] = {}
    chiamati: list[str] = []
    for file in sorted(GENERATO.glob("motore*.py")):
        testo = file.read_text(encoding="utf-8")
        for parte in re.split(r"\n(?=async def |def )", testo):
            if trovato := re.match(r"(?:async )?def (\w+)", parte):
                corpi[trovato.group(1)] = parte
        chiamati += re.findall(r"ripeti_finche\((\w+)", testo)
    return corpi, chiamati


def _modello(testo: str):
    (funzione,) = [f for f in vars(modelli_nativi).values()
                   if (getattr(f, "sorgente", None) or "").strip() == testo.strip()]
    return funzione


def test_forma_dei_corpi_del_motore_nativo() -> None:
    """I 562 corpi del motore nativo ripetuti da ``ripeti_finche`` con un comando e la rilettura: stessa forma del
    package (l'ora dell'invio per prima, l'attesa calcolata per ultima, con i modelli tradotti dei due testi)."""
    corpi, chiamati = _corpi_nativi()
    nomi = {_modello(_attesa_nuova(s)).__name__: s for s in GIRO}
    variabile = f"r.variabili({{'ora_invio_comando': Modello(M.{_modello(ORA_INVIO).__name__})}}, alias="
    conta: dict[int, int] = {}
    for nome in chiamati:
        corpo = corpi[nome]
        if "shell_command" not in corpo or "update_entity" not in corpo:
            continue
        righe = [r.strip() for r in corpo.strip().split("\n") if r.strip() and not r.strip().startswith("#")]
        assert righe[1] == "c, V = r.c, r.V" and righe[2].startswith(variabile), nome
        fine = re.fullmatch(r"await r\.pausa\(\{(?:'hours': 0, 'minutes': 0, )?'seconds': Modello\(M\.(m\d+)\)"
                            r"(?:, 'milliseconds': 0)?\}\)", righe[-1])
        assert fine is not None and fine.group(1) in nomi, (nome, righe[-1])
        assert "update_entity" in righe[-2], nome
        conta[nomi[fine.group(1)]] = conta.get(nomi[fine.group(1)], 0) + 1
    assert conta == {3: 528, 4: 34}


# ------------------------------------------------------------------ l'attesa calcolata, nel package e nel nativo
@pytest.mark.parametrize(("secondi", "trascorsi", "attesa"), [
    (3, 1.05, 3.0),     # VMC che risponde subito: comando 0,05 s + 1 s, l'attesa resta 3 s (giro 4,05 s)
    (3, 1.0, 3.0),      # mai più dei 3 s di prima
    (3, 1.3, 2.75),     # comando e rilettura più lenti: il giro resta 4,05 s
    (3, 4.0, 0.05),     # comando senza risposta (3 s) + 1 s: giro 4,05 s invece di 7 s
    (3, 7.0, 0.0),      # comando e rilettura senza risposta (3 s + 3 s): nessuna attesa
    (4, 1.05, 4.0),     # cicli dell'Umidità: l'attesa resta 4 s (giro 5,05 s)
    (4, 4.0, 1.05),     # comando senza risposta: giro 5,05 s invece di 8 s
    (4, 6.0, 0.0),
])
async def test_attesa_dopo_la_rilettura(hass: HomeAssistant, freezer, secondi: int, trascorsi: float,
                                        attesa: float) -> None:
    """Home Assistant (package) e il motore nativo (il modello tradotto) danno la stessa attesa."""
    freezer.move_to("2026-12-15 10:00:00+00:00")
    adesso = dt_util.utcnow().timestamp()
    variabili = {"ora_invio_comando": adesso - trascorsi}
    testo = _attesa_nuova(secondi)
    reso = Template(testo, hass).async_render(variabili)
    contesto = Contesto(hass)
    contesto.timer = TimerDelMotore(contesto, {})
    try:
        nativo = _modello(testo)(contesto, variabili)
        ora_nativa = _modello(ORA_INVIO)(contesto, {})
    finally:
        contesto.timer.ferma()
    assert float(reso) == pytest.approx(attesa, abs=1e-9)
    assert float(nativo) == pytest.approx(attesa, abs=1e-9)
    assert float(ora_nativa) == pytest.approx(Template(ORA_INVIO, hass).async_render({}), abs=1e-6)


# ------------------------------------------------------------------ il giro in Home Assistant, con i cicli veri
def _ciclo(nome: str, secondi: int) -> dict:
    """Il primo ciclo del file con l'attesa data e un comando di velocità come azione semplice."""
    for ripeti in _cicli(_file(nome)):
        if _attesa_finale(ripeti) == secondi and any(
                isinstance(p, dict) and str(p.get("action", "")).startswith("shell_command.vmc_master_")
                and "{{" not in str(p.get("action")) for p in ripeti["sequence"]):
            return ripeti
    raise AssertionError((nome, secondi))


async def _intervalli(hass: HomeAssistant, freezer, ciclo: dict, durata_comando: float) -> list[float]:
    """Il ciclo vero dentro uno script di Home Assistant con l'orologio finto: ogni comando di velocità dura
    ``durata_comando`` (3 s: la VMC non risponde e il comando aspetta la risposta, come ``nc -w 3``; 0,05 s: la VMC
    risponde), la rilettura e le spie sono subito finite e la velocità non cambia (il ciclo continua); 30 s di giri."""
    ore: list[float] = []
    annulla: list[Any] = []

    async def comando(chiamata: ServiceCall) -> None:
        ore.append(dt_util.utcnow().timestamp())
        fatto = hass.loop.create_future()

        @callback
        def _risposta(_ora: Any) -> None:
            if not fatto.done():
                fatto.set_result(None)

        annulla.append(async_call_later(hass, durata_comando, _risposta))
        await fatto

    async def lettura(chiamata: ServiceCall) -> None:
        return

    for servizio in SERVIZI:
        hass.services.async_register("shell_command", servizio, comando)
    hass.services.async_register("homeassistant", "update_entity", lettura)
    for servizio in ("turn_on", "turn_off"):   # le spie accese o spente nel giro di alcuni cicli
        hass.services.async_register("input_boolean", servizio, lettura)
    freezer.move_to("2026-12-15 10:00:00+00:00")
    sequenza = [{"variables": {"vel_prima_del_comando": "Velocità 2", "ora_prima_del_comando": 0}},
                {"repeat": ciclo}]
    assert await async_setup_component(hass, "script", {"script": {"ciclo": {"sequence": sequenza}}})
    await hass.services.async_call("script", "turn_on", {"entity_id": "script.ciclo"})
    for _ in range(600):
        freezer.tick(timedelta(seconds=0.05))
        async_fire_time_changed_exact(hass)
        for _ in range(20):
            await asyncio.sleep(0)
    await hass.services.async_call("script", "turn_off", {"entity_id": "script.ciclo"}, blocking=True)
    for togli in annulla:
        togli()
    return [round(b - a, 2) for a, b in zip(ore, ore[1:])]


@pytest.mark.parametrize(("nome", "secondi"), [("vmc_master.yaml", 3), ("vmc_master_automazione.txt", 3),
                                               ("vmc_master_automazione.txt", 4)])
async def test_giro_con_la_vmc_che_non_risponde(hass: HomeAssistant, freezer, nome: str, secondi: int) -> None:
    """Con la VMC che non risponde il comando si ripete ogni 4,05 s (5,05 s nei cicli dell'Umidità), non ogni 7 s
    (8 s): nei 30 s partono 8 comandi (6 nei cicli con 4 s) invece di 5 (4)."""
    intervalli = await _intervalli(hass, freezer, _ciclo(nome, secondi), 3.0)
    assert intervalli and set(intervalli) == {GIRO[secondi]}, intervalli
    assert len(intervalli) + 1 == {3: 8, 4: 6}[secondi]


@pytest.mark.parametrize(("nome", "secondi"), [("vmc_master.yaml", 3), ("vmc_master_automazione.txt", 4)])
async def test_giro_con_la_vmc_che_risponde_come_prima(hass: HomeAssistant, freezer, nome: str,
                                                        secondi: int) -> None:
    """Controllo: con la VMC che risponde subito (comando 0,05 s) il giro resta 0,05 + 1 + 3 s = 4,05 s (5,05 s),
    come prima della correzione."""
    intervalli = await _intervalli(hass, freezer, _ciclo(nome, secondi), 0.05)
    assert intervalli and set(intervalli) == {GIRO[secondi]}, intervalli
