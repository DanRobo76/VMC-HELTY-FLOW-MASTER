"""10.3.14: ogni comando dell'automazione si ripete ogni 4-5 secondi anche con la VMC che non risponde o con la sua
velocità non leggibile (audit della 10.3.13 pubblicata, nota C2-N5).

Foglio Logiche A27: «OGNI COMANDO DELL'AUTOMAZIONE VIENE RIPETUTO OGNI 4-5 SECONDI FINCHE' LA VMC NON LO ESEGUE» e
N.B. «... LA RIPETIZIONE ... SI FERMA SE LA VMC RESTA OFF-LINE O LA SUA VELOCITA' NON SI LEGGE PER 32 SECONDI»: la
ripetizione ogni 4-5 secondi vale anche mentre la velocità non si legge. Ogni ciclo «comando → 1 s → rilettura della
velocità → 3 s (4 s nei cicli dell'Umidità) → controllo» durava 1 s + 3 s (4 s) più il tempo del comando e della
rilettura: con la VMC che non risponde il comando aspetta fino a 3 s e il giro durava 7 s (8 s), fino a 10 s con
anche la rilettura che aspetta 3 s.

Ora (nessun timeout cambia):
- il primo passo di ogni ciclo memorizza l'ora d'inizio del giro (``ora_invio_comando``, prima dell'invio del
  comando) e azzera l'esito del comando (``esito_invio_comando``);
- ogni comando del giro mette la sua risposta in ``esito_invio_comando`` (``returncode`` 0: comando arrivato alla
  VMC; diverso da 0: collegamento o invio non riusciti; nella versione nativa 1 quando il client non si collega o
  non invia);
- l'attesa di 1 s e la rilettura si fanno solo con il comando arrivato (o senza comando nel giro); con il comando
  non arrivato la rilettura (inutile: la VMC non risponde) si salta;
- l'attesa finale è solo il tempo che manca a 4,05 s (5,05 s) dall'inizio del giro.
Con la VMC che risponde subito (comando 0,05 s) l'attesa resta 3 s (4 s) e i comandi partono negli stessi istanti di
prima; con il comando non arrivato o lento il giro resta 4,05 s (5,05 s). Il cambio è fatto su tutti i 572 cicli del
package (212 dell'automazione, 360 degli script) e tradotto nei 572 corpi del motore nativo che li ripetono.

Sulla 1db8d7d falliscono le prove della forma, dei modelli e del giro con la VMC che non risponde (7 s, 8 s, 10 s);
passano i controlli con la VMC che risponde (4,05 s e 5,05 s, uguale prima e dopo).
"""

from __future__ import annotations

import asyncio
import re
from datetime import timedelta
from functools import lru_cache
from pathlib import Path
from typing import Any

import pytest
from homeassistant.core import Context, HomeAssistant, ServiceCall, SupportsResponse, callback
from homeassistant.helpers.event import async_call_later
from homeassistant.helpers.template import Template
from homeassistant.setup import async_setup_component
from homeassistant.util import dt as dt_util
from homeassistant.util import yaml as hay
from pytest_homeassistant_custom_component.common import async_fire_time_changed_exact

from custom_components.vmc_master.nativa.client import ErroreVMC
from custom_components.vmc_master.nativa.motore.contesto import Contesto
from custom_components.vmc_master.nativa.motore.generato_fase4 import modelli as modelli_nativi
from custom_components.vmc_master.nativa.motore.ha import Motore
from custom_components.vmc_master.nativa.motore.timer import TimerDelMotore
from tests.nativa.motore import generato
from tests.nativa.motore.test_script_interni import moduli  # noqa: F401 (fixture)
from tests.nativa.motore.test_semantica import _carica, _gira
from tests.nativa.motore.test_semantica_tempi import ordine_dei_timer  # noqa: F401 (fixture)
from tests.nativa.motore.traduci import leggi_comandi, traduci_configurazione

RADICE = Path(__file__).resolve().parents[1]
PKG = RADICE / "custom_components" / "vmc_master" / "package"
GENERATO = RADICE / "custom_components" / "vmc_master" / "nativa" / "motore" / "generato_fase4"
VENTOLA = "sensor.vmc_master_status_ventola"
ORA_INVIO = "{{ as_timestamp(now()) }}"
ESITO = "esito_invio_comando"
CONDIZIONE = "{{ esito_invio_comando.returncode | default(0) == 0 }}"
GIRO = {3: 4.05, 4: 5.05}
SERVIZI = ["vmc_master_velocita_0", "vmc_master_velocita_1", "vmc_master_velocita_2", "vmc_master_velocita_3",
           "vmc_master_velocita_4", "vmc_master_iperventilazione", "vmc_master_notturna", "vmc_master_freecooling"]


def _attesa_nuova(secondi: int) -> str:
    return f"{{{{ [0, {GIRO[secondi]} - (as_timestamp(now()) - ora_invio_comando)] | max | round(2) }}}}"


# la forma nuova del giro, per i test che controllano i cicli passo per passo
ORA_INVIO_COMANDO = {"ora_invio_comando": ORA_INVIO, ESITO: {}}
ATTESA_3 = {"delay": {"hours": 0, "minutes": 0, "seconds": _attesa_nuova(3), "milliseconds": 0}}
ATTESA_4 = {"delay": {"hours": 0, "minutes": 0, "seconds": _attesa_nuova(4), "milliseconds": 0}}

# 10.3.15 giro 13 (Foglio A23: il ripristino finisce quando la VMC lo conferma): nei 30 cicli «Ripristino dopo il
# Black-Out: ripete il comando...» degli 8 rami l'ultimo passo del giro non è più la «delay» del tempo che manca a
# 4,05 s ma un «wait_template» con la stessa condizione dell'until e come timeout lo stesso tempo che manca a 4,05 s
# (continue_on_timeout): con la conferma letta (o la scelta dell'utente) il giro finisce subito e la memoria del
# Black-Out si spegne; senza conferma il giro resta di 4,05 s, come prima. Forma nuova dell'ultimo passo accettata
# qui sotto (_attesa_della_conferma) e contata (30 cicli nell'automazione, nessuno negli script).
ALIAS_CONFERMA = "Attesa del resto del giro (fino a 4,05 Secondi dall'invio), che finisce appena la VMC conferma"


def _e_attesa_della_conferma(passo: Any) -> bool:
    """L'ultimo passo dei 30 cicli del ripristino dopo il Black-Out (10.3.15 giro 13): ``wait_template`` con il
    timeout del tempo che manca a 4,05 s dall'invio, che finisce appena vale la condizione dell'until."""
    return (isinstance(passo, dict) and set(passo) == {"alias", "wait_template", "timeout", "continue_on_timeout"}
            and str(passo["alias"]).startswith(ALIAS_CONFERMA) and passo["continue_on_timeout"] is True
            and isinstance(passo["timeout"], dict))


ALIAS_ATTESA_DELLA_CONFERMA = (ALIAS_CONFERMA + " il ripristino o l'utente sceglie un'altra velocità (la memoria del "
                                              "Black-Out non resta accesa dopo la conferma) [Foglio Logiche A23 e A27]")


def attesa_della_conferma(ripeti: dict) -> dict:
    """L'ultimo passo di un ciclo del ripristino dopo il Black-Out (10.3.15 giro 13), per i test che controllano i
    cicli passo per passo: la condizione dell'until e il tempo che manca a 4,05 s."""
    (fine,) = ripeti["until"]
    return {"alias": ALIAS_ATTESA_DELLA_CONFERMA, "wait_template": fine["value_template"],
            "timeout": dict(ATTESA_3["delay"]), "continue_on_timeout": True}


def _attesa_del_giro(passo: Any) -> dict | None:
    """I tempi dell'attesa finale del giro: la «delay» o il timeout dell'attesa della conferma (giro 13)."""
    if isinstance(passo, dict) and "delay" in passo:
        return passo["delay"]
    if _e_attesa_della_conferma(passo):
        return passo["timeout"]
    return None


def rilettura_se_arrivato(passo: Any) -> list[Any]:
    """Il passo della forma nuova con l'attesa di 1 s e la rilettura solo con il comando arrivato alla VMC: controlla
    la forma e restituisce i due passi di prima (1 s, rilettura)."""
    assert isinstance(passo, dict) and set(passo) == {"alias", "if", "then"}, passo
    assert passo["if"] == [{"condition": "template", "value_template": CONDIZIONE}], passo["if"]
    assert str(passo["alias"]).startswith("Rilettura della velocità solo se il comando è arrivato alla VMC")
    assert len(passo["then"]) == 2, passo["then"]
    return passo["then"]


def registra_comando(hass: HomeAssistant, servizio: str, funzione: Any) -> None:
    """Un comando finto (``shell_command.<servizio>``) per le prove con i cicli veri del package: i comandi dei cicli
    chiedono la risposta (``response_variable``), così il servizio finto risponde come lo shell_command con il comando
    arrivato alla VMC (``returncode`` 0), dopo aver fatto quello che fa ``funzione``."""

    async def comando(chiamata: ServiceCall) -> dict:
        await funzione(chiamata)
        return {"stdout": "", "stderr": "", "returncode": 0}

    hass.services.async_register("shell_command", servizio, comando, supports_response=SupportsResponse.OPTIONAL)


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


def _e_passo_aggiunto(passo: Any) -> bool:
    """Un passo aggiunto dopo l'attesa finale del giro (per esempio l'attesa del riavvio degli Inquinanti con la
    Velocità 0 scelta di nuovo): solo ``alias`` e ``delay`` con un modello, senza comandi e senza riletture. Lo script
    di trasformazione (``f5-scratch/trasforma_cicli.py``) lo lascia com'è, dopo l'attesa finale."""
    return (isinstance(passo, dict) and set(passo) == {"alias", "delay"} and "{{" in str(passo["delay"])
            and "shell_command." not in str(passo) and "update_entity" not in str(passo))


ALIAS_RILETTURA_AGGIUNTA = "Rilettura della velocità allo scadere dell'attesa della Velocità 0 scelta di nuovo"


def _e_rilettura_aggiunta(passo: Any) -> bool:
    """Quattro scelte Q6 (Q6C-3): il passo aggiunto da quattro scelte Q4 (G2) dopo l'attesa della Velocità 0 scelta di
    nuovo, nel ciclo della velocità di avvio dell'Umidità (ramo ``umidita_velocita_0``): ``if`` (giro oltre 5,1 s
    dall'invio) con la rilettura della velocità e l'attesa della lettura nuova, senza comandi [Foglio Logiche A27 N.B.
    «ALLO SCADERE DELL'ATTESA LA VELOCITA' VIENE RILETTA»]. Come i passi aggiunti, non fa parte del giro (prima del
    G2 il ciclo finiva con l'attesa aggiunta e non c'era)."""
    if not isinstance(passo, dict) or set(passo) != {"alias", "if", "then"}:
        return False
    return (str(passo["alias"]).startswith(ALIAS_RILETTURA_AGGIUNTA) and "shell_command." not in str(passo)
            and [p.get("action") for p in passo["then"]][:1] == ["homeassistant.update_entity"]
            and "wait_template" in passo["then"][-1])


def _senza_aggiunti(passi: list[Any]) -> list[Any]:
    """I passi del giro fino all'attesa finale (senza al massimo 3 passi aggiunti dopo; quattro scelte Q6, Q6C-3: anche
    la rilettura aggiunta del G2 dei quattro scelte Q4)."""
    fine = len(passi)
    while fine > len(passi) - 3 and fine > 0 and (_e_passo_aggiunto(passi[fine - 1])
                                                    or _e_rilettura_aggiunta(passi[fine - 1])):
        fine -= 1
    return passi[:fine]


def _coda_vecchia(passi: list[Any]) -> bool:
    """«1 s → rilettura → attesa» (forma di prima, sulla 1db8d7d)."""
    return len(passi) >= 4 and _e_attesa_di(passi[-3], 1) and _e_rilettura(passi[-2]) and "delay" in passi[-1]


def _coda_nuova(passi: list[Any]) -> bool:
    """«se il comando è arrivato: 1 s → rilettura» → attesa (forma nuova)."""
    if len(passi) < 3 or not isinstance(passi[-2], dict) or "if" not in passi[-2] or _attesa_del_giro(passi[-1]) is None:
        return False
    dentro = passi[-2].get("then") or []
    return len(dentro) == 2 and _e_attesa_di(dentro[0], 1) and _e_rilettura(dentro[1])


def _cicli(nodo: Any):
    """Ogni ``repeat``/``until`` che manda un comando alla VMC e finisce il giro con la rilettura della velocità e
    un'attesa: i cicli di ripetizione di un comando dell'automazione (il ciclo del Rimando della Scelta, che rimanda la
    scelta dell'utente al massimo 5 volte e aspetta altro prima della rilettura, ha un'altra forma)."""
    if isinstance(nodo, dict):
        ripeti = nodo.get("repeat")
        if isinstance(ripeti, dict) and "until" in ripeti and isinstance(ripeti.get("sequence"), list):
            passi = _senza_aggiunti(ripeti["sequence"])
            if ((_coda_vecchia(passi) and "shell_command.vmc_master_" in str(passi[:-3]))
                    or (_coda_nuova(passi) and "shell_command.vmc_master_" in str(passi[:-2]))):
                yield ripeti
        for valore in nodo.values():
            yield from _cicli(valore)
    elif isinstance(nodo, list):
        for valore in nodo:
            yield from _cicli(valore)


def _attesa_finale(ripeti: dict) -> int:
    """I secondi dell'attesa dopo la rilettura (3 o 4: quelli di prima o quelli del giro scritto nel modello)."""
    secondi = _attesa_del_giro(_senza_aggiunti(ripeti["sequence"])[-1])["seconds"]
    if isinstance(secondi, int):
        return secondi
    return {"4.05": 3, "5.05": 4}[re.match(r"\{\{ \[0, (\d\.\d\d) - ", secondi).group(1)]


def _comandi(nodo: Any):
    """Le azioni dei comandi alla VMC (``shell_command.vmc_master_…``, anche dentro un ``if``)."""
    if isinstance(nodo, dict):
        if str(nodo.get("action", "")).startswith("shell_command.vmc_master_"):
            yield nodo
        for valore in nodo.values():
            yield from _comandi(valore)
    elif isinstance(nodo, list):
        for valore in nodo:
            yield from _comandi(valore)


# ------------------------------------------------------------------ forma dei cicli (package e motore nativo)
# 10.3.15 giro 10 (QF4 = A, D-F6): +8, cicli e comandi: il ciclo della velocità di fine allerta (226 comandi in 220 cicli) negli 8 rami del ripristino dopo il Black-Out
# 10.3.15 giro 13 (A23): 30 cicli del ripristino con l'attesa della conferma come ultimo passo (stessi cicli e comandi)
@pytest.mark.parametrize(("nome", "attese", "comandi", "conferme"),
                         [("vmc_master_automazione.txt", {3: 184, 4: 36}, 226, 30),
                          ("vmc_master.yaml", {3: 360}, 360, 0)])
def test_forma_di_tutti_i_cicli_del_package(nome: str, attese: dict[int, int], comandi: int, conferme: int) -> None:
    """Ogni ciclo memorizza l'ora d'inizio del giro e azzera l'esito del comando come primo passo, ogni comando del
    giro ne mette la risposta nell'esito, l'attesa di 1 s e la rilettura si fanno solo con il comando arrivato e
    l'attesa finale è solo il tempo che manca a 4,05 s (5,05 s); nient'altro cambia (comando, 1 s, rilettura,
    until). 218 comandi nei 212 cicli dell'automazione: in 5 cicli i comandi sono nei rami di un ``if``."""
    cicli = list(_cicli(_file(nome)))
    conta: dict[int, int] = {}
    contati = attese_della_conferma = 0
    for ripeti in cicli:
        passi = _senza_aggiunti(ripeti["sequence"])
        assert _coda_nuova(passi), passi[-3:]
        secondi = _attesa_finale(ripeti)
        conta[secondi] = conta.get(secondi, 0) + 1
        primo = passi[0]
        assert set(primo) == {"variables", "alias"}, primo
        assert primo["variables"] == ORA_INVIO_COMANDO
        assert str(primo["alias"]).startswith("Memorizza l'ora dell'invio del comando")
        giro = f"{str(GIRO[secondi]).replace('.', ',')} Secondi"
        assert giro in primo["alias"]
        se = passi[-2]
        rilettura_se_arrivato(se)
        assert giro in se["alias"]
        if _e_attesa_della_conferma(passi[-1]):
            # 10.3.15 giro 13: attesa della conferma (stessa condizione dell'until, stesso tempo che manca a 4,05 s)
            assert secondi == 3 and [{"condition": "template", "value_template": passi[-1]["wait_template"]}] == \
                ripeti["until"], passi[-1]
            assert passi[-1]["timeout"] == {"hours": 0, "minutes": 0, "seconds": _attesa_nuova(secondi),
                                            "milliseconds": 0}
            attese_della_conferma += 1
        else:
            assert passi[-1] == {"delay": {"hours": 0, "minutes": 0, "seconds": _attesa_nuova(secondi),
                                           "milliseconds": 0}} or passi[-1] == {"delay": {"seconds": _attesa_nuova(secondi)}}
        trovati = list(_comandi(passi[1:-2]))
        assert trovati and all(azione.get("response_variable") == ESITO for azione in trovati), trovati
        contati += len(trovati)
        # i nomi nuovi non entrano in conflitto con le altre variabili del ciclo (quattro scelte Q6, Q6C-3: + 1 nella
        # condizione della rilettura aggiunta del G2, che guarda il tempo dall'invio)
        aggiunte = sum(1 for passo in ripeti["sequence"] if _e_rilettura_aggiunta(passo))
        assert str(ripeti).count("ora_invio_comando") == 2 + aggiunte
        assert str(ripeti).count(ESITO) == 2 + len(trovati)
    assert conta == attese
    assert contati == comandi
    assert attese_della_conferma == conferme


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


def _righe(corpo: str) -> list[str]:
    return [r.strip() for r in corpo.strip().split("\n") if r.strip() and not r.strip().startswith("#")]


def _e_rilettura_aggiunta_nativa(righe: list[str], corpi: dict[str, str]) -> bool:
    """Quattro scelte Q6 (Q6C-3): il corpo finisce con la rilettura aggiunta del G2 dei quattro scelte Q4 (come
    ``_e_rilettura_aggiunta`` nel package): ``if r.prova(...)`` con un corpo che rilegge la velocità e aspetta la lettura
    nuova all'Ultima Lettura Valida, senza comandi."""
    sotto = re.fullmatch(r"await r\.sotto\((s\d+)\)", righe[-1])
    if sotto is None or not re.fullmatch(r"if r\.prova\(\((k\d+), \)\):", righe[-2]):
        return False
    dentro = _righe(corpi[sotto.group(1)])
    return (len(dentro) == 4 and dentro[2].startswith(
        "await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}")
            and dentro[3].startswith("await r.attendi(") and "alias=\"Lettura nuova arrivata all'Ultima Lettura Valida" in
            dentro[3] and "shell_command" not in corpi[sotto.group(1)])


def _modello(testo: str):
    (funzione,) = [f for f in vars(modelli_nativi).values()
                   if (getattr(f, "sorgente", None) or "").strip() == testo.strip()]
    return funzione


def test_forma_dei_corpi_del_motore_nativo() -> None:
    """I 572 corpi del motore nativo ripetuti da ``ripeti_finche`` con un comando e la rilettura: stessa forma del
    package (l'ora d'inizio e l'esito azzerato per primi, ogni comando con la risposta nell'esito, 1 s e rilettura in
    un corpo che parte solo con il comando arrivato, l'attesa calcolata per ultima, con i modelli tradotti). In più il
    giro del Rimando della Scelta (unione 10.3.14), con la sola rilettura nel corpo condizionato."""
    corpi, chiamati = _corpi_nativi()
    nomi = {_modello(_attesa_nuova(s)).__name__: s for s in GIRO}
    condizione = _modello(CONDIZIONE).__name__
    variabile = (f"r.variabili({{'ora_invio_comando': Modello(M.{_modello(ORA_INVIO).__name__}), "
                 f"'{ESITO}': {{}}}}, alias=")
    conta: dict[int, int] = {}
    risposte = rimando = conferme = 0
    for nome in chiamati:
        corpo = corpi[nome]
        if "'ora_invio_comando'" not in corpo:
            assert f"risposta='{ESITO}'" not in corpo, nome
            continue
        righe = _righe(corpo)
        assert righe[1] == "c, V = r.c, r.V" and righe[2].startswith(variabile), nome
        # quattro scelte Q6 (Q6C-3): senza la rilettura aggiunta del G2 dei quattro scelte Q4 in fondo al corpo (come nel
        # package: «if» con un corpo a parte che rilegge la velocità e aspetta la lettura nuova, senza comandi)
        if _e_rilettura_aggiunta_nativa(righe, corpi):
            righe = righe[:-3] if righe[-3] == "r.verifica()" else righe[:-2]
        # senza le attese aggiunte dopo l'attesa finale (con un altro modello e il loro alias), come nel package
        for _ in range(3):
            aggiunta = re.fullmatch(r"await r\.pausa\(\{'seconds': Modello\(M\.(m\d+)\)\}, alias=.*\)", righe[-1])
            if aggiunta is None or aggiunta.group(1) in nomi:
                break
            righe = righe[:-1]
        fine = re.fullmatch(r"await r\.pausa\(\{(?:'hours': 0, 'minutes': 0, )?'seconds': Modello\(M\.(m\d+)\)"
                            r"(?:, 'milliseconds': 0)?\}\)", righe[-1])
        # 10.3.15 giro 13 (A23): nei 30 corpi del ripristino dopo il Black-Out l'attesa finale è l'attesa della conferma
        # (``r.attendi`` con il modello dell'until e il timeout del tempo che manca a 4,05 s)
        conferma = re.fullmatch(r"await r\.attendi\(M\.(m\d+), timeout=\{'hours': 0, 'minutes': 0, 'seconds': "
                                r"Modello\(M\.(m\d+)\), 'milliseconds': 0\}, alias=\"(.*)\"\)", righe[-1])
        if conferma is not None:
            assert conferma.group(3).startswith(ALIAS_CONFERMA), (nome, righe[-1])
            sorgente = getattr(getattr(modelli_nativi, conferma.group(1)), "sorgente", "")
            assert "is_state('binary_sensor.vmc_master_black_out_rilevato', 'on')" in sorgente, (nome, sorgente)
            fine, conferme = re.fullmatch(r".*'seconds': Modello\(M\.(m\d+)\).*", righe[-1]), conferme + 1
        assert fine is not None and fine.group(1) in nomi, (nome, righe[-1])
        prova, sotto = righe[-3], re.fullmatch(r"await r\.sotto\((s\d+)\)", righe[-2])
        assert sotto is not None and re.fullmatch(r"if r\.prova\(\((k\d+), \)\):", prova), (nome, righe[-3:])
        dentro = _righe(corpi[sotto.group(1)])
        if "'contemporanei'" in corpo:
            # Unione 10.3.14 (F2 con C2-N5): il giro del Rimando della Scelta nella forma 2. L'attesa di 1 s resta fuori
            # dalla condizione (apre anche la finestra di 1 s dei comandi «contemporanei» del primo rimando): nella
            # condizione c'è solo la rilettura; l'attesa finale è quella dei cicli con 3 s
            assert "await r.pausa(timedelta(days=0, seconds=1, microseconds=0))" in righe, righe
            assert len(dentro) == 3 and dentro[2].startswith(
                "await r.servizio('homeassistant.update_entity', None, "
                "{'entity_id': [c.N('sensor.vmc_master_status_ventola')]}"), dentro
            assert nomi[fine.group(1)] == 3
            rimando += 1
        else:
            assert dentro[2] == "await r.pausa(timedelta(days=0, seconds=1, microseconds=0))", dentro
            assert dentro[3].startswith("await r.servizio('homeassistant.update_entity', None, "
                                        "{'entity_id': [c.N('sensor.vmc_master_status_ventola')]}"), dentro
            assert len(dentro) == 4, dentro
            conta[nomi[fine.group(1)]] = conta.get(nomi[fine.group(1)], 0) + 1
        chiave = re.fullmatch(r"if r\.prova\(\((k\d+), \)\):", prova).group(1)
        assert re.search(rf"\ndef {chiave}\(c, V\):\n    return C\.modello\(c, M\.{condizione}, V\)\n",
                         "\n".join(_tutti_i_moduli())), chiave
        risposte += corpo.count(f"risposta='{ESITO}'")
    # 10.3.15 giro 10 (QF4 = A, D-F6): +8, i corpi del ciclo della velocità di fine allerta (attesa finale fino a 4,05 s) negli 8 rami del ripristino dopo il Black-Out
    assert conta == {3: 544, 4: 36}
    assert rimando == 1
    # 10.3.15 giro 13 (A23): i 30 corpi del ripristino con l'attesa della conferma
    assert conferme == 30
    # ogni comando dei giri (anche nei rami di un if, in corpi a parte) dà la risposta all'esito
    tutti = "\n".join(_tutti_i_moduli())
    assert tutti.count(f"risposta='{ESITO}'") >= risposte > 0
    assert "shell_command" not in re.sub(rf"[^\n]*risposta='{ESITO}'[^\n]*", "", "\n".join(
        corpi[n] for n in chiamati if f"risposta='{ESITO}'" in corpi[n]))


@lru_cache
def _tutti_i_moduli() -> tuple[str, ...]:
    return tuple(f.read_text(encoding="utf-8") for f in sorted(GENERATO.glob("motore*.py")))


# ------------------------------------------------------------------ l'attesa calcolata, nel package e nel nativo
@pytest.mark.parametrize(("secondi", "trascorsi", "attesa"), [
    (3, 1.05, 3.0),     # VMC che risponde subito: comando 0,05 s + 1 s, l'attesa resta 3 s (giro 4,05 s)
    (3, 1.3, 2.75),     # comando e rilettura più lenti: il giro resta 4,05 s
    (3, 0.01, 4.04),    # comando non arrivato subito (collegamento rifiutato), rilettura saltata: giro 4,05 s
    (3, 3.0, 1.05),     # comando non arrivato dopo 3 s, rilettura saltata: giro 4,05 s invece di 10 s
    (3, 4.0, 0.05),     # comando senza risposta (3 s) + 1 s: giro 4,05 s invece di 7 s
    (3, 7.0, 0.0),      # comando e rilettura senza risposta (3 s + 3 s): nessuna attesa
    (4, 1.05, 4.0),     # cicli dell'Umidità: l'attesa resta 4 s (giro 5,05 s)
    (4, 3.0, 2.05),     # comando non arrivato dopo 3 s: giro 5,05 s invece di 11 s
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


@pytest.mark.parametrize(("esito", "rilegge"), [({}, True), ({"returncode": 0, "stdout": ""}, True),
                                                ({"returncode": 1, "stdout": ""}, False),
                                                ({"returncode": 124, "stdout": ""}, False)])
async def test_condizione_della_rilettura(hass: HomeAssistant, esito: dict, rilegge: bool) -> None:
    """La rilettura si fa con il comando arrivato (``returncode`` 0) o senza comando nel giro (esito azzerato); si
    salta con il comando non arrivato (``nc`` in errore: 1; ``timeout 5`` scaduto: 124). Uguale nel nativo."""
    contesto = Contesto(hass)
    contesto.timer = TimerDelMotore(contesto, {})
    try:
        nativo = _modello(CONDIZIONE)(contesto, {ESITO: esito})
    finally:
        contesto.timer.ferma()
    assert Template(CONDIZIONE, hass).async_render({ESITO: esito}) is rilegge
    assert str(nativo) == str(rilegge)


# ------------------------------------------------------------------ il giro in Home Assistant, con i cicli veri
def _ciclo(nome: str, secondi: int) -> dict:
    """Il primo ciclo del file con l'attesa data e un comando di velocità come azione semplice."""
    for ripeti in _cicli(_file(nome)):
        if _attesa_finale(ripeti) == secondi and any(
                isinstance(p, dict) and str(p.get("action", "")).startswith("shell_command.vmc_master_")
                and "{{" not in str(p.get("action")) for p in ripeti["sequence"]):
            return ripeti
    raise AssertionError((nome, secondi))


def _sequenza(ciclo: dict) -> list[dict]:
    return [{"variables": {"vel_prima_del_comando": "Velocità 2", "ora_prima_del_comando": 0}}, {"repeat": ciclo}]


async def _intervalli(hass: HomeAssistant, freezer, ciclo: dict, durata_comando: float, arrivato: bool = True,
                      durata_lettura: float = 0.0) -> tuple[list[float], int]:
    """Il ciclo vero dentro uno script di Home Assistant con l'orologio finto: ogni comando di velocità dura
    ``durata_comando`` e risponde come lo shell_command (``returncode`` 0 se arrivato alla VMC, 1 se no: ``nc`` che
    non si collega); la rilettura dura ``durata_lettura`` (3 s: il sensore tcp che aspetta la VMC che non risponde);
    le spie sono subito finite e la velocità non cambia (il ciclo continua); 30 s di giri. Restituisce gli intervalli
    fra i comandi e il numero di riletture."""
    ore: list[float] = []
    riletture: list[float] = []
    annulla: list[Any] = []

    async def aspetta(secondi: float) -> None:
        if not secondi:
            return
        fatto = hass.loop.create_future()

        @callback
        def _fine(_ora: Any) -> None:
            if not fatto.done():
                fatto.set_result(None)

        annulla.append(async_call_later(hass, secondi, _fine))
        await fatto

    async def comando(chiamata: ServiceCall) -> dict:
        ore.append(dt_util.utcnow().timestamp())
        await aspetta(durata_comando)
        return {"stdout": "", "stderr": "", "returncode": 0 if arrivato else 1}

    async def lettura(chiamata: ServiceCall) -> None:
        riletture.append(dt_util.utcnow().timestamp())
        await aspetta(durata_lettura)

    async def nulla(chiamata: ServiceCall) -> None:
        return

    for servizio in SERVIZI:
        hass.services.async_register("shell_command", servizio, comando, supports_response=SupportsResponse.OPTIONAL)
    hass.services.async_register("homeassistant", "update_entity", lettura)
    for servizio in ("turn_on", "turn_off"):   # le spie accese o spente nel giro di alcuni cicli
        hass.services.async_register("input_boolean", servizio, nulla)
    freezer.move_to("2026-12-15 10:00:00+00:00")
    assert await async_setup_component(hass, "script", {"script": {"ciclo": {"sequence": _sequenza(ciclo)}}})
    await hass.services.async_call("script", "turn_on", {"entity_id": "script.ciclo"})
    for _ in range(600):
        freezer.tick(timedelta(seconds=0.05))
        async_fire_time_changed_exact(hass)
        for _ in range(20):
            await asyncio.sleep(0)
    await hass.services.async_call("script", "turn_off", {"entity_id": "script.ciclo"}, blocking=True)
    for togli in annulla:
        togli()
    return [round(b - a, 2) for a, b in zip(ore, ore[1:])], len(riletture)


@pytest.mark.parametrize(("nome", "secondi"), [("vmc_master.yaml", 3), ("vmc_master_automazione.txt", 3),
                                               ("vmc_master_automazione.txt", 4)])
async def test_giro_con_la_vmc_che_non_risponde(hass: HomeAssistant, freezer, nome: str, secondi: int) -> None:
    """Comando arrivato ma senza risposta (3 s, come nel simulatore): il comando si ripete ogni 4,05 s (5,05 s nei
    cicli dell'Umidità), non ogni 7 s (8 s): nei 30 s partono 8 comandi (6 nei cicli con 4 s) invece di 5 (4)."""
    intervalli, _ = await _intervalli(hass, freezer, _ciclo(nome, secondi), 3.0)
    assert intervalli and set(intervalli) == {GIRO[secondi]}, intervalli
    assert len(intervalli) + 1 == {3: 8, 4: 6}[secondi]


@pytest.mark.parametrize(("nome", "secondi"), [("vmc_master.yaml", 3), ("vmc_master_automazione.txt", 3),
                                               ("vmc_master_automazione.txt", 4)])
@pytest.mark.parametrize("durata", [3.0, 0.01])
async def test_giro_con_il_comando_non_arrivato(hass: HomeAssistant, freezer, nome: str, secondi: int,
                                               durata: float) -> None:
    """VMC irraggiungibile: il comando non arriva (``returncode`` 1, dopo 3 s o subito) e la rilettura, che
    aspetterebbe 3 s, si salta: il comando si ripete ogni 4,05 s (5,05 s), non ogni 10 s (11 s)."""
    intervalli, riletture = await _intervalli(hass, freezer, _ciclo(nome, secondi), durata, arrivato=False,
                                              durata_lettura=3.0)
    assert intervalli and set(intervalli) == {GIRO[secondi]}, intervalli
    assert riletture == 0
    assert len(intervalli) + 1 == {3: 8, 4: 6}[secondi]


@pytest.mark.parametrize(("nome", "secondi"), [("vmc_master.yaml", 3), ("vmc_master_automazione.txt", 4)])
async def test_giro_con_la_vmc_che_risponde_come_prima(hass: HomeAssistant, freezer, nome: str,
                                                        secondi: int) -> None:
    """Controllo: con la VMC che risponde subito (comando 0,05 s) il giro resta 0,05 + 1 + 3 s = 4,05 s (5,05 s),
    come prima della correzione, con una rilettura per ogni comando."""
    intervalli, riletture = await _intervalli(hass, freezer, _ciclo(nome, secondi), 0.05)
    assert intervalli and set(intervalli) == {GIRO[secondi]}, intervalli
    assert riletture == len(intervalli) + 1


async def test_giro_con_la_vmc_collegata_e_muta(hass: HomeAssistant, freezer) -> None:
    """Limite noto: una VMC che accetta il collegamento ma non risponde né al comando né alla rilettura. Il comando
    conta come inviato (``nc`` esce con 0 dopo 3 s senza risposta; nel nativo il client restituisce «» senza
    errore) e la rilettura aspetta 3 s: il giro è comando 3 s + 1 s + rilettura 3 s = 7 s (prima 10 s)."""
    intervalli, riletture = await _intervalli(hass, freezer, _ciclo("vmc_master.yaml", 3), 3.0, durata_lettura=3.0)
    assert intervalli and set(intervalli) == {7.0}, intervalli
    assert riletture >= len(intervalli)


# ------------------------------------------------------------------ il giro nel motore nativo, con il client finto
async def _fino_a(hass: HomeAssistant, freezer, secondi: float) -> None:
    """L'orologio avanza a passi di 1 ms per ``secondi``: un timer parte al più 1 ms dopo il suo istante (gli
    intervalli si confrontano al centesimo di secondo)."""
    for _ in range(round(secondi * 1000)):
        freezer.tick(timedelta(seconds=0.001))
        await _gira(hass)


@pytest.mark.usefixtures("ordine_dei_timer")
@pytest.mark.parametrize(("arrivato", "durata", "intervallo", "rilette"), [
    (False, 3.0, 4.05, False),   # invio che scade dopo 3 s (ErroreVMC): rilettura saltata, giro 4,05 s
    (False, 0.01, 4.05, False),  # collegamento rifiutato subito: giro 4,05 s
    (True, 0.05, 4.05, True),    # VMC che risponde: giro 4,05 s con la rilettura, come prima
])
async def test_giro_nel_motore_nativo(hass: HomeAssistant, freezer, moduli: list[str], arrivato: bool,  # noqa: F811
                                      durata: float, intervallo: float, rilette: bool) -> None:
    """Il ciclo vero del package tradotto ed eseguito dal motore nativo, con un client finto: ``invia`` dura
    ``durata`` e, con il comando non arrivato, solleva ErroreVMC come ``ClientVMC.comanda`` quando il collegamento o
    l'invio non riescono; la rilettura (``homeassistant.update_entity``) durerebbe 3 s con la VMC che non risponde
    (subito finita con la VMC che risponde)."""
    ciclo = _ciclo("vmc_master.yaml", 3)
    nome = f"cadenza_{int(arrivato)}_{round(durata * 100)}"
    testo_modelli, testo_motore = await traduci_configurazione(
        hass, [], {"vmc_master_prova_ciclo": {"sequence": _sequenza(ciclo)}}, nome_modelli=f"{nome}_modelli",
        comandi=leggi_comandi())
    moduli.append(f"{generato.__name__}.{nome}_modelli")
    moduli.append(f"{generato.__name__}.{nome}_motore")
    _carica(f"{nome}_modelli", testo_modelli)
    codice = _carica(f"{nome}_motore", testo_motore)
    ore: list[float] = []
    riletture: list[float] = []

    async def invia(testo: str) -> str:
        ore.append(dt_util.utcnow().timestamp())
        await asyncio.sleep(durata)
        if not arrivato:
            raise ErroreVMC("VMC finta: invio non riuscito")
        return ""

    async def lettura(chiamata: ServiceCall) -> None:
        riletture.append(dt_util.utcnow().timestamp())
        await asyncio.sleep(0.0 if arrivato else 3.0)

    hass.services.async_register("homeassistant", "update_entity", lettura)
    freezer.move_to("2026-12-15 10:00:00+00:00")
    m = Motore(hass)
    await m.avvia(crea=codice.crea, comandi=codice.comandi, invia=invia)
    assert m.c.interni is not None
    try:
        await m.c.interni.chiama("turn_on", {}, {"entity_id": ["script.vmc_master_prova_ciclo"]}, Context())
        await _fino_a(hass, freezer, 30)
    finally:
        await m.ferma()
    intervalli = [round(b - a, 2) for a, b in zip(ore, ore[1:])]
    assert intervalli and set(intervalli) == {intervallo}, intervalli
    assert len(ore) == 8
    assert len(riletture) == (len(ore) if rilette else 0)
