"""Impostazioni comuni dei test."""

# Home Assistant 2026.11 va importato prima del plugin dei test: al primo import fa
# di «httpx» un alias di «httpx2» e si ferma se httpx è già stato importato (dal
# plugin, tramite respx). Per questo pytest.ini disattiva il caricamento automatico
# del plugin (-p no:homeassistant) e il plugin viene caricato qui, dopo HA.
import homeassistant  # noqa: F401  # isort:skip

# 10.3.2: «custom_components» (namespace) si importa qui, dalla radice del repository, prima
# che Home Assistant ne trovi un altro (quello della configurazione delle prove): la fixture
# nessun_apparecchio_agli_ip qui sotto importa poi l'integrazione da qui. Solo il namespace,
# non l'integrazione: importata prima del plugin cambierebbe le prove del motore
# (tests/nativa/motore, 111 non passano).
import custom_components  # noqa: F401  # isort:skip
from homeassistant.components import logger as _logger  # isort:skip

# Il plugin 0.13.375 (l'ultimo, per HA 2026.10) importa _clear_logger_overwrites dal
# modulo logger, da dove HA 2026.11 l'ha spostato in logger.helpers.
if not hasattr(_logger, "_clear_logger_overwrites"):
    from homeassistant.components.logger import helpers as _logger_helpers

    _logger._clear_logger_overwrites = _logger_helpers._clear_logger_overwrites

import math  # noqa: E402
import time  # noqa: E402
from datetime import datetime, timezone  # noqa: E402
from types import CodeType  # noqa: E402

import pytest  # noqa: E402
from homeassistant.helpers.template import TemplateEnvironment  # noqa: E402

pytest_plugins = ["pytest_homeassistant_custom_component.plugins"]


@pytest.fixture(autouse=True)
def auto_enable_custom_integrations(enable_custom_integrations):
    """Abilita le integrazioni personalizzate in tutti i test."""
    yield


# Unione Q9U: il codice dei modelli Jinja compilato una volta per processo. Home Assistant tiene il codice compilato
# di un modello solo nell'ambiente dei modelli del suo hass (template_cache): ogni prova ha un hass nuovo e
# cv.SCRIPT_SCHEMA ricompilava ogni volta tutti i modelli della sequenza. Per la sequenza dell'automazione dopo la
# guardia sono 601 modelli: qui circa 1-4 s, su GitHub con la copertura circa 8 s, fra gli stati messi da _esegui
# (test_b35_allerte, test_b36_allerte) con l'ora di adesso e la corsa (run 52668924387 della b3489b7: la prova della
# NOTE di test_v10315_umidita_inquinanti trovava gli Inquinanti già finiti da 8 s, Attesa Fine Inquinanti). Lo stesso
# testo dà lo stesso codice in ogni ambiente (Jinja lo lega all'ambiente solo quando lo carica, come con la sua
# cache del bytecode): il codice si tiene qui per testo (e ambiente limitato o no) e la compilazione dei modelli del
# pacchetto si fa una volta prima delle prove (modelli_gia_compilati), così la compilazione non conta più nel tempo
# delle prove. Le compilazioni con argomenti non soliti passano com'erano (Home Assistant non le tiene).
_CODICE: dict[tuple[bool, str], CodeType] = {}
_COMPILA = TemplateEnvironment.compile


def _compila_una_volta(self, source, name=None, filename=None, raw=False, defer_init=False):
    if name is not None or filename is not None or raw is not False or defer_init is not False \
            or not isinstance(source, str):
        return _COMPILA(self, source, name, filename, raw, defer_init)
    chiave = (bool(self.limited), source)
    if (codice := _CODICE.get(chiave)) is None:
        codice = _CODICE[chiave] = _COMPILA(self, source)
    self.template_cache[source] = codice
    self.compiled_code_pin[source] = codice
    return codice


TemplateEnvironment.compile = _compila_una_volta


def _modelli(valore):
    """I testi con un modello Jinja dentro un valore letto da un file YAML."""
    if isinstance(valore, str):
        if "{{" in valore or "{%" in valore:
            yield str(valore)
    elif isinstance(valore, dict):
        for v in valore.values():
            yield from _modelli(v)
    elif isinstance(valore, list):
        for v in valore:
            yield from _modelli(v)


@pytest.fixture(autouse=True, scope="session")
def modelli_gia_compilati():
    """Unione Q9U: i modelli del pacchetto (vmc_master.yaml, vmc_master_automazione.txt) compilati una volta prima delle
    prove (vedi _compila_una_volta): le prove a tempo non contano la loro compilazione (circa 7 s qui per gli 874
    modelli, una volta per processo)."""
    from homeassistant.util import yaml as hay

    from tests.test_b35_allerte import PKG

    ambiente = TemplateEnvironment(None)
    for nome in ("vmc_master.yaml", "vmc_master_automazione.txt"):
        for testo in set(_modelli(hay.load_yaml(str(PKG / nome)))):
            try:
                ambiente.compile(testo)
            except Exception:  # noqa: BLE001 - un modello che non compila lo dice la sua prova, non questa
                pass
    yield


@pytest.fixture(autouse=True, scope="session")
def pacchetto_gia_letto():
    """Il pacchetto (vmc_master.yaml) letto una volta prima delle prove: le prove che mettono gli stati con l'ora di
    adesso (time.time()) e confrontano a 0,1 s con now() nelle condizioni (per esempio «il rimando parte almeno 1
    secondo prima della fine») non devono contare la prima lettura del file e delle variabili dell'automazione (circa 0,2-0,3 s), che arriva
    nella prima prova di ogni processo e la faceva fallire al bordo (Q7B-3 «bordo: 1,1 s prima della fine» su GitHub)."""
    from tests.test_b35_allerte import variabili_automazione
    from tests.test_v10312_rimando import _package

    _package()
    variabili_automazione()
    yield


@pytest.fixture
def ora_ferma(hass, freezer):
    """Unione Q9U: il tempo fermo (freezegun, fixture «freezer») per le prove che mettono gli stati con l'ora di
    adesso (time.time() o async_set senza ora) e li confrontano con now() in una condizione resa subito dopo, con
    margini piccoli (per esempio Q7B-3 «bordo: 1,1 s prima della fine», 0,1 s): la prova guarda la regola nell'istante
    in cui mette gli stati e non dipende più dalla velocità della macchina. La lettura del pacchetto una volta sola
    (pacchetto_gia_letto) non bastava: su GitHub, con la copertura, rendere i modelli dopo gli stati costava ancora più
    di 0,1 s e la Q7B-3 falliva al bordo (run 52668924387 della b3489b7). Solo per le prove che non aspettano il tempo
    (asyncio.sleep, il timeout di una corsa: con il tempo fermo non passa); si usa con
    ``pytestmark = pytest.mark.usefixtures("ora_ferma")`` o come argomento della prova. Il tempo si ferma al secondo
    intero successivo (non prima di adesso: gli stati già messi non vengono dal futuro), così anche gli arrotondamenti
    al decimo (round(time.time(), 1)) sono gli stessi a ogni giro."""
    freezer.move_to(datetime.fromtimestamp(math.ceil(time.time()), timezone.utc))
    yield freezer


@pytest.fixture(autouse=True)
def cartella_config_temporanea(hass, tmp_path):
    """Ogni test scrive packages e backup in una cartella sua."""
    hass.config.config_dir = str(tmp_path)
    yield


@pytest.fixture(autouse=True)
def vmc_nativa_senza_rete(request):
    """Fuori da tests/nativa nessuna prova parla con una VMC: una voce aggiunta avvia la
    VMC nativa con la VMC finta del banco del passaggio (non risponde), il ping fuori
    linea e la versione fissa. Il nome letto dalla VMC resta quello di ogni prova."""
    if "nativa" in request.node.path.parts:
        yield
        return
    from tests.nativa.passaggio.banco import senza_rete

    with senza_rete(anche_il_nome=False):
        yield


@pytest.fixture(autouse=True)
def nessun_apparecchio_agli_ip():
    """Nessuna prova apre la porta 5001 o fa il ping per vedere se a un IP c'è un
    apparecchio che non è una VMC: per tutte a quell'IP non risponde niente. Le prove di
    quel controllo usano la funzione vera (tests/test_b44_apparecchio.py)."""
    from unittest.mock import AsyncMock, patch

    # 10.3.2: il modulo si importa qui, prima del patch: un file di prova che non importa
    # l'integrazione da sé, lanciato da solo, falliva nella preparazione («module
    # 'custom_components' has no attribute 'vmc_master'»)
    import custom_components.vmc_master.config_flow  # noqa: F401

    with patch(
        "custom_components.vmc_master.config_flow.async_apparecchio_presente",
        AsyncMock(return_value=False),
    ):
        yield
