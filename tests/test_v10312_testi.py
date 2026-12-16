"""10.3.12: correzioni dell'audit della 10.3.11 sui testi per l'utente e sulle immagini della scheda.

- O1 (medio): le 75 immagini della scheda nativa (gif dell'intestazione, immagini del Pannello Informazioni, Foglio,
  anteprima del video) nel file della scheda venivano da ``raw.githubusercontent.com/DanRobo76/VMC-HELTY-FLOW``, il
  repository della beta, archiviato. Ora vengono da VMC-HELTY-FLOW-MASTER e ogni file citato è nel repository.
  (La scheda SERVITA già cambiava il repository con ``trasforma.adatta_link_repository``: controllo a parte.)
- A5-R2 + A2-N3 (medio): nessun testo per l'utente dice che la VMC «riparte da sola a velocità 1» / «restarts by itself
  at speed 1» dopo un taglio della corrente (regola 4 del proprietario: il Black-Out memorizza e ripristina la velocità
  in uso). 10.3.12 (audit della 10.3.12, T1 = A2-N3b + A5-N4): nemmeno «la velocità della VMC torna leggibile a
  Velocità 1» (ora «la velocità della VMC torna leggibile senza un comando», uguale ovunque), «non la distingue dalla
  ripartenza della VMC dopo un Black-Out», «la VMC è ripartita da sola, come dopo un taglio della corrente»,
  «riaccendersi da sola» e «non si distingue dalla/da una ripartenza»: sulla 544baef questi due test falliscono.
- A5-R5 (basso): .github/README.md «Installazione» (IT ed EN) con la finestra del nome (dalla seconda VMC) e la
  «Password del Wi-Fi attuale del server» nella finestra che compare dopo Invia.
- A5-R7 (nota): «eliminare una VMC» (IT ed EN) dice che una VMC aggiunta entro 7 giorni con lo stesso nome riprende i
  valori di quella eliminata, senza il Profilo Inizializzazione automatico (comportamento invariato, provato qui).
- A5-R9 (nota, seconda parte): il video dei README ha la stessa larghezza in italiano e in inglese.
- A5 §4: «finestra Telecomando» per i tasti della scheda (il telecomando fisico è il «telecomando della VMC») e niente
  nomi delle VMC del proprietario («sala», «camera») negli esempi, in tutti i testi della versione nativa.

I testi per l'utente della versione nativa: README.md e .github/README.md (IT ed EN), NOMI_NATIVI.md, strings.json e
translations, la scheda nativa, le descrizioni delle automazioni e degli script del package e le stesse descrizioni nel
motore tradotto. La scheda della beta (package) resta com'è per decisione del proprietario.

Sulla 10.3.11 falliscono tutti i test tranne i tre controlli indicati nel loro testo.
"""

from __future__ import annotations

import ast
import html
import json
import re
import subprocess
from datetime import timedelta
from functools import lru_cache
from pathlib import Path
from unittest.mock import AsyncMock, patch
from urllib.parse import unquote

import pytest
from freezegun.api import FrozenDateTimeFactory
from homeassistant import config_entries
from homeassistant.core import HomeAssistant
from homeassistant.helpers.restore_state import STATE_EXPIRATION
from homeassistant.util import yaml as hay
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.vmc_master import _configurazione_scheda
from custom_components.vmc_master import config_flow as cf
from custom_components.vmc_master import passaggio
from custom_components.vmc_master import prima_installazione as pi
from custom_components.vmc_master.const import DOMAIN

RADICE = Path(__file__).resolve().parent.parent
CC = RADICE / "custom_components" / "vmc_master"
PKG = CC / "package"
SCHEDA_NATIVA = CC / "nativa" / "scheda_nativa.txt"
MOTORE = CC / "nativa" / "motore" / "generato_fase4"
README = ("README.md", ".github/README.md")
MASTER = "https://raw.githubusercontent.com/DanRobo76/VMC-HELTY-FLOW-MASTER/main/"
BETA = "DanRobo76/VMC-HELTY-FLOW/"
RAW = re.compile(r"https://raw\.githubusercontent\.com/[^\s\"'<>\\]+")


def _leggi(percorso: Path) -> str:
    return percorso.read_text(encoding="utf-8")


def _piatto(testo: str) -> str:
    """Testo senza tag HTML e con gli spazi e gli a capo uniti."""
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", testo))).strip()


def _metà(nome: str) -> tuple[str, str]:
    """README: (parte italiana, parte inglese)."""
    testo = _leggi(RADICE / nome)
    meta = testo.index("ENGLISH (Click to expand)")
    return testo[:meta], testo[meta:]


def _stringhe(valore: object) -> list[str]:
    if isinstance(valore, str):
        return [valore]
    if isinstance(valore, dict):
        return [s for v in valore.values() for s in _stringhe(v)]
    if isinstance(valore, list):
        return [s for v in valore for s in _stringhe(v)]
    return []


def _descrizioni_yaml(valore: object) -> list[str]:
    if isinstance(valore, dict):
        trovate = [v for k, v in valore.items() if k == "description" and isinstance(v, str)]
        return trovate + [d for v in valore.values() for d in _descrizioni_yaml(v)]
    if isinstance(valore, list):
        return [d for v in valore for d in _descrizioni_yaml(v)]
    return []


_DESCRIZIONE_MOTORE = re.compile(r"descrizione=c\.N\((\"(?:[^\"\\]|\\.)*\"|'(?:[^'\\]|\\.)*')\)")


@lru_cache
def _testi_it() -> tuple[tuple[str, str], ...]:
    """(dove, testo) dei testi italiani per l'utente della versione nativa."""
    testi = [(f"{nome} (IT)", _metà(nome)[0]) for nome in README]
    testi.append(("NOMI_NATIVI.md", _leggi(RADICE / "NOMI_NATIVI.md")))
    testi.append(("translations/it.json", "\n".join(_stringhe(json.loads(_leggi(CC / "translations" / "it.json"))))))
    testi.append(("scheda nativa", _leggi(SCHEDA_NATIVA)))
    testi.append(("descrizione dell'Automazione VMC Master",
                  hay.load_yaml(str(PKG / "vmc_master_automazione.txt"))["description"]))
    testi += [("descrizione di vmc_master.yaml", d) for d in _descrizioni_yaml(hay.load_yaml(str(PKG / "vmc_master.yaml")))]
    for modulo in sorted(MOTORE.glob("*.py")):
        for trovata in _DESCRIZIONE_MOTORE.finditer(_leggi(modulo)):
            testi.append((f"descrizione nel motore ({modulo.name})", ast.literal_eval(trovata.group(1))))
    return tuple((dove, _piatto(testo)) for dove, testo in testi)


@lru_cache
def _testi_en() -> tuple[tuple[str, str], ...]:
    testi = [(f"{nome} (EN)", _metà(nome)[1]) for nome in README]
    for nome in ("strings.json", "translations/en.json"):
        testi.append((nome, "\n".join(_stringhe(json.loads(_leggi(CC / nome))))))
    return tuple((dove, _piatto(testo)) for dove, testo in testi)


@lru_cache
def _file_del_repository() -> frozenset[str]:
    """I file tracciati da git (senza git: quelli che ci sono nella cartella)."""
    try:
        uscita = subprocess.run(
            ["git", "ls-files", "-z"], cwd=RADICE, capture_output=True, check=True, timeout=60
        ).stdout
    except (OSError, subprocess.SubprocessError):  # pragma: no cover - CI e prove hanno git
        return frozenset(str(p.relative_to(RADICE)) for p in RADICE.rglob("*") if p.is_file())
    return frozenset(uscita.decode("utf-8").split("\0")) - {""}


def _immagini_mancanti(indirizzi: list[str]) -> list[str]:
    """Gli indirizzi che non sono di VMC-HELTY-FLOW-MASTER o il cui file non è nel repository."""
    file = _file_del_repository()
    return [u for u in indirizzi if not u.startswith(MASTER) or unquote(u[len(MASTER):].split("?")[0]) not in file]


# ------------------------------------------------------------------------------------------------- O1: immagini
def test_immagini_della_scheda_nativa_da_vmc_helty_flow_master() -> None:
    """Le 75 immagini del file della scheda nativa vengono da VMC-HELTY-FLOW-MASTER (50 file diversi, tutti nel
    repository); nessun indirizzo al repository della beta, archiviato."""
    testo = _leggi(SCHEDA_NATIVA)
    indirizzi = RAW.findall(testo)
    assert len(indirizzi) == 75
    assert len({u.split("?")[0] for u in indirizzi}) == 50
    assert BETA not in testo
    assert _immagini_mancanti(indirizzi) == []


@pytest.mark.parametrize(("nome", "ip", "nativa"), [("master", "192.0.2.10", True), ("zona", "192.0.2.11", True),
                                                    ("master", "192.0.2.10", False)])
def test_immagini_della_scheda_servita_da_vmc_helty_flow_master(nome: str, ip: str, nativa: bool) -> None:
    """Controllo (passa anche sulla 10.3.11): la scheda servita da /api/vmc_master/scheda (nativa, e quella della beta
    finché la VMC aspetta il passaggio) carica tutte le immagini da VMC-HELTY-FLOW-MASTER e ogni file c'è."""
    testo = json.dumps(_configurazione_scheda(nome, ip, nativa), ensure_ascii=False)
    indirizzi = RAW.findall(testo)
    assert len(indirizzi) == 75
    assert BETA not in testo
    assert _immagini_mancanti(indirizzi) == []


@pytest.mark.parametrize("nome", README)
def test_immagini_e_video_dei_readme_nel_repository(nome: str) -> None:
    """Controllo (passa anche sulla 10.3.11): le immagini e i video dei README sono di VMC-HELTY-FLOW-MASTER e ci
    sono nel repository."""
    testo = _leggi(RADICE / nome).replace(
        "https://github.com/DanRobo76/VMC-HELTY-FLOW-MASTER/raw/main/", MASTER
    )
    indirizzi = [u for u in RAW.findall(testo) if "/DanRobo76/" in u]
    assert len(indirizzi) >= 8
    assert _immagini_mancanti(indirizzi) == []


# ------------------------------------------------------------------------------- A5-R2, A2-N3: Black-Out
# La VMC (o la sua ripartenza) a Velocità 1 dopo un taglio della corrente
_RIPARTE_A_VELOCITA_1 = (
    re.compile(r"(?i)\bda sola\b[^.;:]{0,40}?\bvelocit[àa] 1\b"),
    re.compile(r"(?i)\bvelocit[àa] 1 di ripartenza\b"),
    # 10.3.12 (audit della 10.3.12, T1): le altre forme che fanno pensare alla VMC a Velocità 1 dopo un taglio
    re.compile(r"(?i)\btorna leggibile a velocit[àa] 1\b"),
    re.compile(r"(?i)\bnon (?:la|lo|si) distingue (?:dalla|da una) ripartenza\b"),
    re.compile(r"(?i)\b(?:ripartit[ao]|riaccesa|riaccendersi|ripartire|riparte) da sola\b[^.;]{0,80}?\b(?:corrente|black-?out)\b"),
)
_RESTARTS_AT_SPEED_1 = (
    re.compile(r"(?i)\bby itself\b[^.;:]{0,40}?\bspeed 1\b"),
    # 10.3.12 (audit della 10.3.12, T1)
    re.compile(r"(?i)\breadable again at speed 1\b"),
    re.compile(r"(?i)\b(?:restarted|restarts|turns? on again) by itself\b[^.;]{0,80}?\b(?:power|black-?out)\b"),
)
# la regola della prova A5-R2 sui README: in una frase sul Black-Out nessun verbo di movimento con Velocità 1
_README_IT = re.compile(r"(?i)\b(riparte|ripartire|va|torna)\b[^.;]{0,40}\bvelocit[àa] 1\b")
_README_EN = re.compile(r"(?i)\b(restarts?|goes|returns?|starts?)\b[^.;]{0,40}\bspeed 1\b")
_CORRENTE = re.compile(r"(?i)black-?out|corrente|power")


def test_black_out_mai_riparte_da_sola_a_velocita_1() -> None:
    """Regola 4 del proprietario in tutti i testi per l'utente della versione nativa (IT ed EN)."""
    cattivi = []
    for testi, regole in ((_testi_it(), _RIPARTE_A_VELOCITA_1), (_testi_en(), _RESTARTS_AT_SPEED_1)):
        for dove, testo in testi:
            for regola in regole:
                cattivi += [f"{dove}: …{testo[max(0, m.start() - 60):m.end() + 30]}…" for m in regola.finditer(testo)]
    for nome in README:
        for parte, regola in zip(_metà(nome), (_README_IT, _README_EN), strict=True):
            for frase in re.split(r"(?<=[.;])\s+", _piatto(parte)):
                if _CORRENTE.search(frase) and (m := regola.search(frase)):
                    cattivi.append(f"{nome}: …{m.group(0)}…")
    assert cattivi == []


def test_black_out_frase_nuova_ovunque() -> None:
    """La frase che prende il posto di «la VMC riparte da sola a velocità 1 dopo un taglio della corrente…»."""
    for nome in README:
        it, en = (_piatto(p) for p in _metà(nome))
        assert it.count("anche dopo un taglio della corrente troppo breve per essere rilevato come Black-Out o "
                        "avvenuto con Home Assistant spento;") == 1
        assert en.count("also after a power cut too short to be detected as a power failure or that happened while "
                        "Home Assistant was off;") == 1
        # 10.3.12 (audit della 10.3.12, T1): l'eccezione del ripristino dopo un Black-Out vale per ogni Velocità
        # uguale a quella che la VMC ha già, non solo per la Velocità 1
        # 10.3.14: anche dal telecomando della VMC (Home Assistant non vede né l'App né il telecomando della VMC)
        assert it.count("(tranne una Velocità scelta dall'App o dal telecomando della VMC uguale a quella che la VMC "
                        "ha già)") == 1
        assert en.count("(except a speed picked from the App or the unit's own remote equal to the one the unit "
                        "already has)") == 1
        assert "già a Velocità 1" not in it and "already at Speed 1" not in en
    testi = dict(_testi_it())
    scheda, descrizione = testi["scheda nativa"], testi["descrizione dell'Automazione VMC Master"]
    # 10.3.12 (audit della 10.3.12, T1): «la velocità della VMC torna leggibile senza un comando», uguale ovunque;
    # 10.3.14 (audit C2-N2 della 10.3.13): dei tasti della finestra Telecomando conta solo l'ultimo premuto
    assert scheda.count("Lo stesso compare anche dopo un taglio della corrente troppo breve per la rilevazione del "
                        "Black-Out o avvenuto a Home Assistant spento (la velocità della VMC torna leggibile senza un "
                        "comando; dei tasti della finestra Telecomando conta solo l'ultimo premuto)") == 1
    voce_17 = ("un taglio della corrente troppo breve per il Rilevamento o avvenuto a Home Assistant spento (la "
               "velocità della VMC torna leggibile senza un comando di un'altra Velocità mandato dopo "
               "l'ultima lettura; dei tasti della finestra Telecomando conta solo l'ultimo premuto) vale come un "
               "Black-Out: 32 Secondi dopo")
    for testo in (scheda, descrizione):
        assert testo.count(voce_17) == 1
        assert testo.count("il ripristino non avviene (tranne una Velocità scelta dal telecomando della VMC o dall'App "
                           "uguale a quella che la VMC ha già: la lettura non cambia e Home Assistant non la vede); le "
                           "allerte") == 1
        assert testo.count("mentre la velocità non si leggeva non viene riconosciuta come una scelta); durante una "
                           "Fascia") == 1
    # descrizioni del Registro Comandi e Scelte e della Ripartenza della VMC (package e motore tradotto)
    # 10.3.13 (audit B2-N1, B2-N2): la frase resta solo nella voce 17 (Automazione VMC Master), dove è vera; la
    # Ripartenza rimanda solo con la Velocità 1 letta senza un comando (B2-N1) e né la Ripartenza né il Registro
    # mettono la Velocità 1 nella stessa frase del taglio della corrente o del Black-Out (B2-N2)
    frase = "la velocità della VMC torna leggibile senza un comando"
    nuove = {"Registro Comandi e Scelte": "salvo la Velocità 1 letta senza un comando dopo le letture fallite (la "
                                          "gestisce la Ripartenza della VMC: non è una scelta)",
             "Ripartenza della VMC": "la velocità si legge a Velocità 1 senza che nessun comando l'abbia chiesta"}
    for nome, nuova in nuove.items():
        automazione = next(a for a in hay.load_yaml(str(PKG / "vmc_master.yaml"))["automation"]
                           if a["alias"] == f"VMC Master - {nome}")
        assert frase not in _piatto(automazione["description"]), nome
        assert _piatto(automazione["description"]).count(nuova) == 1, nome
        assert sum(testo.count(nuova) for dove, testo in _testi_it() if dove.startswith("descrizione nel motore")) == 1
    # nel motore tradotto: solo l'Automazione VMC Master
    assert sum(testo.count(frase) for dove, testo in _testi_it() if dove.startswith("descrizione nel motore")) == 1
    assert scheda.count(frase) == 2   # Nota VMC di nuovo ON-Line della voce 1 e voce 17
    assert descrizione.count("anche dopo un taglio della corrente troppo breve per essere rilevato o avvenuto a Home "
                             "Assistant spento; durante una Fascia del Calendario") == 1


def test_black_out_nemmeno_nei_nomi_dei_passi_del_package() -> None:
    """10.3.12 (unione delle correzioni dell'audit della 10.3.12): la regola vale anche per i nomi dei passi, le
    descrizioni e i commenti del package (vmc_master.yaml e vmc_master_automazione.txt), letti per intero. Sulla
    f4a4bc8 fallisce: 10 nomi di passi dei rami del Black-Out dicevano «con cui la VMC può ripartire da sola dopo un
    Black-Out» (la Velocità 1) o «la ripartenza con cui la VMC può riaccendersi da sola dopo un Black-Out»."""
    cattivi = []
    for nome in ("vmc_master.yaml", "vmc_master_automazione.txt"):
        testo = _piatto((PKG / nome).read_text(encoding="utf-8"))
        for regola in _RIPARTE_A_VELOCITA_1:
            cattivi += [f"{nome}: …{testo[max(0, m.start() - 80):m.end() + 30]}…" for m in regola.finditer(testo)]
    assert cattivi == []


# ------------------------------------------------------------------- A5 §4: finestra Telecomando, nomi delle VMC
# «telecomando» va bene solo come «finestra Telecomando», «telecomando della VMC», tasto della scheda
# «[Cliccare su Telecomando]», «Non è un semplice telecomando», nome del Pannello nell'elenco dei Pannelli e nome
# dell'interruttore del Pannello nella tabella di NOMI_NATIVI.md
_TELECOMANDO_GIUSTO = re.compile(
    r"(?i)finestra telecomando|telecomando della vmc|su telecomando\]|semplice telecomando"
    r"|pannelli \(telecomando, monitoraggio|_opzioni_vmc` \| telecomando \|"
)


def test_telecomando_solo_finestra_o_della_vmc() -> None:
    cattivi = []
    for dove, testo in _testi_it():
        for m in re.finditer(r"(?i)(?<![\w.])telecomand\w*(?!\w)", testo):
            if not _TELECOMANDO_GIUSTO.search(testo[max(0, m.start() - 22):m.end() + 16]):
                cattivi.append(f"{dove}: …{testo[max(0, m.start() - 60):m.end() + 40]}…")
    for dove, testo in _testi_en():
        for m in re.finditer(r"Telecomando", testo):
            if not re.match(r"Telecomando (window|panel)|Telecomando\]", testo[m.start():m.end() + 7]):
                cattivi.append(f"{dove}: …{testo[max(0, m.start() - 60):m.end() + 40]}…")
    assert cattivi == []


def test_finestra_telecomando_nella_scheda_nativa() -> None:
    scheda = dict(_testi_it())["scheda nativa"]
    assert scheda.count("(finestra Telecomando, telecomando della VMC o App)") == 2   # 10.3.14: mai «scheda»
    assert scheda.count("(per esempio con la finestra Telecomando)") == 1
    assert scheda.count("Finestra Telecomando. Si illumina il tasto") == 2


def test_niente_nomi_delle_vmc_del_proprietario() -> None:
    cattivi = [f"{dove}: …{testo[max(0, m.start() - 40):m.end() + 20]}…"
               for dove, testo in _testi_it() + _testi_en()
               for m in re.finditer(r"(?i)\b(sala|camera)\b", testo)]
    assert cattivi == []
    assert "- Zona Notte: -5°C" in dict(_testi_it())["scheda nativa"]


# --------------------------------------------------------------------------- A5-R9: video dei README
@pytest.mark.parametrize("nome", README)
def test_video_stessa_larghezza_in_italiano_e_in_inglese(nome: str) -> None:
    testo = _leggi(RADICE / nome)
    larghezze = {
        lingua: re.findall(rf'<img src="[^"]*anteprima_scene_{lingua}\.webp[^"]*"[^>]*\swidth="([^"]+)"', testo)
        for lingua in ("IT", "EN")
    }
    assert larghezze == {"IT": ["100%"], "EN": ["100%"]}


# ------------------------------------------------------------------- A5-R5: passi dell'Installazione
def _titolo(lingua: str, passo: str) -> str:
    return json.loads(_leggi(CC / "translations" / f"{lingua}.json"))["config"]["step"][passo]["title"]


_GUIDA = {
    # (inizio dei passi «VMC già collegata», fine, Invia, Finito)
    "it": ("VMC già collegata al Wi-Fi di casa", "Suggerimento: usare lo stesso nome", "premere **Invia**",
           "premere **Finito**"),
    "en": ("Unit already on the home Wi-Fi", "Tip: use the same VMC name", "press **Submit**", "press **Finish**"),
}


def _passi(lingua: str, inizio: str, fine: str) -> str:
    it, en = _metà(".github/README.md")
    parte = it if lingua == "it" else en
    return parte[parte.index(inizio):parte.index(fine, parte.index(inizio))]


async def _aggiungi_altra_vmc(hass: HomeAssistant, nome_letto: str | None):
    MockConfigEntry(domain=DOMAIN, title="VMC master", unique_id="master",
                    data={"nome": "master", "host": "192.0.2.200", "titolo": "VMC master"}).add_to_hass(hass)
    r = await hass.config_entries.flow.async_init(DOMAIN, context={"source": config_entries.SOURCE_USER})
    fid = r["flow_id"]
    r = await hass.config_entries.flow.async_configure(fid, {"next_step_id": "in_rete"})
    r = await hass.config_entries.flow.async_configure(fid, {"host": "192.0.2.50"})
    if nome_letto is None:
        assert r["step_id"] == "non_raggiungibile"
        r = await hass.config_entries.flow.async_configure(fid, {"next_step_id": "aggiungi_comunque"})
    return fid, r


@pytest.mark.parametrize(("nome_letto", "passo"), [("VMC Studio", "nome"), (None, "nome_manuale")])
async def test_readme_finestra_del_nome_dalla_seconda_vmc(hass: HomeAssistant, nome_letto: str | None,
                                                          passo: str) -> None:
    """Dalla seconda VMC, dopo Invia (VMC accesa) o Aggiungi comunque (VMC spenta) compare la finestra del nome e
    serve un altro Invia: i passi del README (IT ed EN) la dicono, con il suo titolo, prima di Finito."""
    with patch("custom_components.vmc_master.async_setup_entry", AsyncMock(return_value=True)), \
            patch("custom_components.vmc_master.async_unload_entry", AsyncMock(return_value=True)), \
            patch.object(cf, "async_nome_vmc", AsyncMock(return_value=nome_letto)):
        fid, r = await _aggiungi_altra_vmc(hass, nome_letto)
        assert r["step_id"] == passo
        r = await hass.config_entries.flow.async_configure(fid, {"nome": "studio"})
        assert r["type"].value == "create_entry"
        for voce in hass.config_entries.async_entries(DOMAIN):
            await hass.config_entries.async_remove(voce.entry_id)
    for lingua, (inizio, fine, invia, finito) in _GUIDA.items():
        passi = _passi(lingua, inizio, fine)
        titolo = f"«{_titolo(lingua, passo)}»"
        assert titolo in passi, (lingua, titolo)
        dopo = passi[passi.index(titolo):]
        assert invia in dopo and dopo.index(invia) < dopo.index(finito), lingua


class _MotoreFinto:
    """Il motore della Prima Installazione con il server su un'altra rete Wi-Fi."""

    def esegui(self, config_dir, azione, dati=None, avanzamento=None):
        return {}

    def stato(self, config_dir):
        return {"vmc_networks": [{"ssid": "VMC_00AA11BB", "signal": 70, "band": "2.4 GHz"}],
                "wifi_networks": [{"ssid": "CasaWiFi", "signal": 50}]}

    def rete_del_server(self, config_dir):
        return "UfficioWiFi"

    def rete_da_ripristinare(self, config_dir):
        return "UfficioWiFi"

    def ultima_vmc(self, config_dir):
        return {}


async def test_readme_password_del_server_dopo_invia(hass: HomeAssistant) -> None:
    """VMC nuova: la «Password del Wi-Fi attuale del server» non è nella finestra dei quattro campi ma in quella che
    compare dopo Invia (solo con il server su un'altra rete Wi-Fi), con un altro Invia: così i passi del README."""
    motore = _MotoreFinto()
    with patch.object(cf, "is_hassio", lambda _h: True), \
            patch.object(pi, "esegui", motore.esegui), patch.object(pi, "stato", motore.stato), \
            patch.object(pi, "rete_del_server", motore.rete_del_server), \
            patch.object(pi, "rete_da_ripristinare", motore.rete_da_ripristinare), \
            patch.object(pi, "ultima_vmc", motore.ultima_vmc):
        r = await hass.config_entries.flow.async_init(DOMAIN, context={"source": config_entries.SOURCE_USER})
        fid = r["flow_id"]
        r = await hass.config_entries.flow.async_configure(fid, {"next_step_id": "da_installare"})
        for _ in range(5):
            if r["type"].value != "progress":
                break
            await hass.async_block_till_done()
            r = await hass.config_entries.flow.async_configure(fid)
        assert r["step_id"] == "rete_vmc"
        assert "password_server" not in [str(k) for k in r["data_schema"].schema]
        r = await hass.config_entries.flow.async_configure(fid, {
            "rete_vmc": "VMC_00AA11BB", "password_vmc": "12345678", "rete_casa": "CasaWiFi",
            "password_casa": "password123"})
        assert r["step_id"] == "password_server"
        hass.config_entries.flow.async_abort(fid)
    for lingua, inizio, fine in (("it", "**VMC nuova** (senza", "Al punto 12 qui sopra"),
                                 ("en", "**New unit** (without", "At step 12 above")):
        passi = _passi(lingua, inizio, fine)
        invia, campo = _GUIDA[lingua][2], f"«{_titolo(lingua, 'password_server')}»"
        assert passi.count(campo) == 1, lingua
        prima, dopo = passi.split(campo)
        assert invia in prima.split("\n")[-2], (lingua, "Invia subito prima della finestra della password del server")
        assert invia in dopo.split("\n")[2], (lingua, "Invia della finestra della password del server")


# --------------------------------------------------------------- A5-R7: VMC riaggiunta con lo stesso nome
async def test_riaggiunta_entro_7_giorni_riprende_i_valori(hass: HomeAssistant, freezer: FrozenDateTimeFactory) -> None:
    """La memoria interna di una VMC eliminata vale per la VMC aggiunta con lo stesso nome entro 7 giorni (niente
    Profilo Inizializzazione automatico), poi no: come dice «eliminare una VMC» nei README (IT ed EN)."""
    assert timedelta(days=7) == STATE_EXPIRATION
    for nome, attesa, riprende in (("studio", timedelta(days=7), True), ("ovest", timedelta(days=7, seconds=1), False)):
        await passaggio._memoria_interna(hass, nome).async_save({"impostazioni": {"x": 1}})
        await passaggio.async_togli_archivi(hass, nome)
        freezer.tick(attesa)
        assert await passaggio.async_memoria_di_una_vmc_eliminata(hass, nome) is riprende
    for parte, titolo, frase in zip(_metà(".github/README.md"), ("**eliminare una VMC**", "**delete a unit**"), (
            "una VMC aggiunta entro 7 giorni con lo stesso nome (la prima VMC si chiama sempre «master») riprende i "
            "valori di quella eliminata, senza il Profilo Inizializzazione automatico;",
            "a unit added within 7 days with the same name (the first unit is always «master») takes back the values "
            "of the deleted one, without the automatic Profilo Inizializzazione;"), strict=True):
        sezione = parte[parte.index(titolo):]
        assert frase in sezione[:sezione.index("</details>")]
