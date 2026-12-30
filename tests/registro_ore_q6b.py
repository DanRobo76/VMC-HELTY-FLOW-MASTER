"""Quattro scelte Q6b: il Registro Comandi e Scelte del package fatto girare passo per passo nei due modi (Home
Assistant e motore nativo), come ``test_v10313_registro._sequenza``, ma con gli aiutanti scritti dal Registro negli
stati di Home Assistant all'ora della loro scrittura (``last_changed``; anche quando sono riscritti uguali:
``last_reported``), come nell'automazione vera. Serve alle prove dell'ora vera del tasto (FB, FT) e della scelta di
prima riscritta uguale (FG-b), che leggono ``last_changed`` dell'Ultima Scelta di Velocità dell'Utente e
``last_reported`` della Scelta di Prima.
"""

from __future__ import annotations

from datetime import datetime, timezone

from homeassistant.core import Context, Event, HomeAssistant
from homeassistant.helpers.template import Template

from custom_components.vmc_master.nativa.motore.esecuzione import Modello, rendi_variabili
from custom_components.vmc_master.nativa.motore.timer import TimerDelMotore

from .test_v10312_rimando import FASE, FASE_NATIVA, GREZZA, SERVIZI, _registro, _ventola
from .test_v10313_registro import INIZIO, _Modo, _nativa

PRIMA = "input_text.vmc_master_scelta_di_prima"


class _ModoOre(_Modo):
    """Il Registro in un modo, con le scritture degli aiutanti messe negli stati all'ora in cui sono fatte."""

    def __init__(self, hass: HomeAssistant, nativo: bool) -> None:
        super().__init__(hass, nativo)
        self.testi[PRIMA] = ""
        self.scritture: list[tuple[str, str, float]] = []
        self.storia: list[tuple[str, str, float]] = []
        self.variabili: dict = {}
        self.adesso = 0.0

    def _esegui(self, azioni: list[dict], variabili: dict) -> None:
        for azione in azioni:
            if "if" in azione:
                if all(self._vera(c["value_template"], variabili) for c in azione["if"]):
                    self._esegui(azione["then"], variabili)
            elif "choose" in azione:
                for ramo in azione["choose"]:
                    if all(self._vera(c["value_template"], variabili) for c in ramo["conditions"]):
                        self._esegui(ramo["sequence"], variabili)
                        break
            elif "variables" in azione or azione["action"] in ("input_boolean.turn_on", "input_boolean.turn_off"):
                # quattro scelte Q10 (Q10B-2): il passo «variables» del Registro (la memoria dell'allerta per l'ultima
                # scelta) e le memorie accese e spente, come in ``test_v10313_registro._Modo._esegui``
                super()._esegui([azione], variabili)
            else:
                assert azione["action"] == "input_text.set_value"
                entita = azione["target"]["entity_id"]
                self.testi[entita] = str(self._valore(azione["data"]["value"], variabili))
                self.scritture.append((entita, self.testi[entita], self.adesso))
                self.storia.append((entita, self.testi[entita], round(self.adesso - INIZIO, 2)))

    def giro(self, trigger: dict, adesso: float) -> None:
        for entita, valore, ora in self.scritture:
            self.hass.states.async_set(entita, valore, timestamp=ora)
        self.scritture = []
        for entita, valore in self.testi.items():
            if self.hass.states.get(entita) is None:
                self.hass.states.async_set(entita, valore, timestamp=INIZIO - 1000)
        self.adesso = adesso
        registro = _registro()
        if self.nativo:
            self.contesto.timer = TimerDelMotore(self.contesto, {})
            try:
                variabili = rendi_variabili(self.contesto,
                                            {k: Modello(_nativa(v)) for k, v in registro["variables"].items()},
                                            {"trigger": trigger})
                self._esegui(registro["actions"], variabili)
            finally:
                self.contesto.timer.ferma()
            return
        variabili = {"trigger": trigger}
        for nome, testo in registro["variables"].items():
            variabili[nome] = Template(str(testo), self.hass).async_render(variabili)
        self.variabili = variabili
        self._esegui(registro["actions"], variabili)


def sequenza_ore(hass: HomeAssistant, freezer, eventi: list[tuple]) -> tuple[list[dict[str, str]], _ModoOre]:
    """Come ``_sequenza``: eventi ``("comando"|"tasto", secondi, velocità)`` o ``("lettura", secondi, velocità)`` (la
    stessa velocità letta di nuovo è una rilettura: ``last_reported``). Dopo ogni evento gli aiutanti dei due modi sono
    uguali. Restituisce gli aiutanti dopo ogni evento e il modo del package (in ``storia`` tutte le sue scritture, anche
    quelle uguali, con i secondi della sequenza)."""
    for fase in (FASE, FASE_NATIVA):
        hass.states.async_set(fase, "0.0", timestamp=INIZIO - 1000)
    hass.states.async_remove(GREZZA)
    package, nativo = _ModoOre(hass, False), _ModoOre(hass, True)
    dopo = []
    for tipo, secondi, velocita in eventi:
        freezer.move_to(datetime.fromtimestamp(INIZIO + secondi, timezone.utc))
        trigger = None
        if tipo in ("comando", "tasto"):
            evento = Event("call_service",
                           {"domain": "shell_command", "service": SERVIZI[velocita], "service_data": {}},
                           context=Context(user_id="utente" if tipo == "tasto" else None))
            trigger = {"id": "comando", "event": evento}
        else:
            vecchio = hass.states.get(GREZZA)
            hass.states.async_set(GREZZA, _ventola(velocita), timestamp=INIZIO + secondi)
            nuovo = hass.states.get(GREZZA)
            if vecchio is None or vecchio.state != nuovo.state:
                trigger = {"id": "lettura", "from_state": vecchio, "to_state": nuovo}
        if trigger is not None:
            package.giro(trigger, INIZIO + secondi)
            nativo.giro(trigger, INIZIO + secondi)
        assert package.testi == nativo.testi, (tipo, secondi, velocita)
        dopo.append(dict(package.testi))
    return dopo, package
