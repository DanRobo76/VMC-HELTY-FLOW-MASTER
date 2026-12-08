"""10.3.11: le note dell'audit della 10.3.9 sui testi per l'utente (a5). Ogni test FALLISCE sulla
10.3.10 (36c3ba9) e passa dopo la correzione.

- N5: il LED dell'Umidità ha un nome solo, «Azzurro» / «light blue» (voce 22, immagine della
  voce 22, .github/README.md), come la voce 23, i README, il sensore «Segnale Luminoso in Corso»
  e il video; i VALORI del sensore Stato LED Interfaccia restano quelli di sempre («blu»).
- A5-2: il riquadro «Rischio Muffa: Status Medie» della scheda nativa scrive «N / N» solo con
  «(completa)» (prima, per l'arrotondamento, «28 / 28 giorni» da 27,5 a 27,9 giorni e così per
  56 e 84). La scheda del package (beta) resta com'è.
- A5-3: l'esempio delle medie mobili della voce 19 è esatto: la media è mobile ora per ora.
- A5-4: NOMI_NATIVI.md (aperta dalla riparazione del passaggio dalla beta) non nomina il valore
  interno delle ultime aperture della finestra Opzioni, che nessuna beta ha avuto.
- A5-5: nel paragrafo del Segnale Luminoso dei README la regola delle lampadine scelte in
  un'altra VMC c'è una volta sola.
- A5-6: i README dicono il limite della VMC eliminata con la lampadina senza corrente: se prima
  Home Assistant si riavvia la lampadina resta com'è (prova dinamica con il riavvio vero).
"""

from __future__ import annotations

import hashlib
import math
import re
import subprocess
from datetime import UTC, datetime, timedelta
from pathlib import Path

import numpy as np
import pytest
from homeassistant.core import HomeAssistant
from homeassistant.helpers.template import Template
from PIL import Image, ImageDraw, ImageFont

import custom_components.vmc_master  # noqa: F401  # prima delle fixture (vedi conftest)
from custom_components.vmc_master.nativa import memoria
from custom_components.vmc_master.nativa.modelli import stato_vmc
from custom_components.vmc_master.nativa.segnale import DATI_SEGNALI, SITUAZIONI
from custom_components.vmc_master.nativa.tabelle import DOMANI
from tests.nativa.passaggio.banco import aggiungi_e_avvia, riavvio
from tests.test_v103_segnale_luminoso import (
    SALOTTO,
    _avanza,
    _dati,
    _lampadina,
    _servizi_luce,
)
from tests.test_v1037_segnale_lampadina import (
    COM_ERA,
    _master_con_salotto,
)
from tests.test_v1037_status_medie import GIORNI, SCHEDE, _carta

RADICE = Path(__file__).resolve().parents[1]
SCHEDA = RADICE / "custom_components/vmc_master/nativa/scheda_nativa.txt"
README = RADICE / "README.md"
GITHUB = RADICE / ".github/README.md"
IMMAGINE_23 = RADICE / "immagini/Informazioni/23_intestazione.png"
NOMI_NATIVI = RADICE / "NOMI_NATIVI.md"


def _piatto(percorso: Path) -> str:
    return " ".join(percorso.read_text(encoding="utf-8").split())


# ================================================== N5 · un nome solo per il LED dell'Umidità
def test_n5_azzurro_nella_scheda_e_nei_readme() -> None:
    """Nei testi per l'utente il LED dell'Umidità è «Azzurro» / «light blue»: nella scheda nativa
    la parola «blu» c'è solo nelle condizioni sul VALORE del sensore Stato LED Interfaccia
    (``state: blu``, 5 come prima); nei due README «blu» / «blue» (non «light blue») non c'è."""
    righe = SCHEDA.read_text(encoding="utf-8").splitlines()
    con_blu = [r.strip() for r in righe if re.search(r"\bblu\b", r, re.IGNORECASE)]
    assert con_blu == ["state: blu"] * 5
    scheda = _piatto(SCHEDA)
    assert scheda.count('<font color="#6dbccb">■</font> Azzurro</td>') == 1  # voce 22
    assert scheda.count(">Azzurro fisso</td>") == 1  # voce 23
    for percorso in (README, GITHUB):
        testo = percorso.read_text(encoding="utf-8")
        assert re.findall(r"\bblu\b", testo, re.IGNORECASE) == [], percorso
        assert re.findall(r"(?<!light )\bblue\b", testo, re.IGNORECASE) == [], percorso
        assert testo.count("azzurro: Umidità") == testo.count("light blue: humidity") == 1
    github = GITHUB.read_text(encoding="utf-8")
    assert github.count("azzurro umidità") == github.count("light blue humidity") == 1


def test_n5_valori_del_sensore_invariati() -> None:
    """I valori del sensore (usati dalle automazioni degli utenti) non cambiano: lo Stato LED
    Interfaccia vale «blu» con l'Umidità e il Segnale Luminoso scrive «Azzurro fisso»."""
    assert '"blu"' in Path(stato_vmc.__file__).read_text(encoding="utf-8")
    assert SITUAZIONI["blu"].nome == "Azzurro fisso"


# l'esempio dell'Umidità nell'immagine (560x199) e la sua scritta in grassetto: DejaVu Sans
# Bold 46 px su una tela doppia ridotta a metà, #111111 su #fcfcfb, come le altre scritte
# (strumenti/intestazione/ricolora_immagine_23.py)
GRASSETTO = Path("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
ANGOLO, PENNA = (11, 630), (34, 1676)
FONDO, NERO = (252, 252, 251), (17, 17, 17)
# SHA-256 dei pixel dell'immagine della 10.3.5 fuori dalla riga della scritta dell'Umidità
# (righe 833-872, colonne 0-575, messe a 0)
FUORI_DALLA_SCRITTA = "7b0f3ab213b1defb875e8bc2c4e5de7d6fee806da2231d847dd49ca9feab718b"


def _differenza(tavola: np.ndarray, testo: str) -> float:
    """Differenza media fra la riga della scritta dell'immagine e ``testo`` disegnato come
    le scritte dell'immagine."""
    font = ImageFont.truetype(str(GRASSETTO), 46)
    y0 = ANGOLO[1] + 199 + 4
    a = ANGOLO[0] + 2
    b = a + round(font.getlength(testo) / 2) + 4
    tela = Image.new("RGB", (2 * (b - a), 80), FONDO)
    ImageDraw.Draw(tela).text((PENNA[0] - 2 * a, PENNA[1] - 2 * y0), testo, font=font, fill=NERO)
    disegnata = np.asarray(tela.resize((b - a, 40), Image.LANCZOS)).astype(float)
    return float(np.abs(tavola[y0 : y0 + 40, a:b] - disegnata).mean())


def test_n5_immagine_della_voce_22() -> None:
    """Nell'immagine della voce 22 (stesso nome e percorso: le schede installate la leggono da
    lì) l'esempio dell'Umidità dice «Azzurro», disegnato come le altre scritte; fuori dalla
    riga della scritta l'immagine è quella della 10.3.5, pixel per pixel; nella scheda nativa
    il «?v=» è nuovo (il browser non mostra quella di prima dalla sua cache)."""
    tavola = np.asarray(Image.open(IMMAGINE_23).convert("RGB"))
    fuori = tavola.copy()
    fuori[833:873, 0:576] = 0
    assert hashlib.sha256(fuori.tobytes()).hexdigest() == FUORI_DALLA_SCRITTA
    assert re.findall(r"23_intestazione\.png\?v=(\w+)", SCHEDA.read_text(encoding="utf-8")) == [
        "20261208"
    ] * 2
    if not GRASSETTO.exists():
        pytest.skip("manca il carattere DejaVu Sans Bold per disegnare la scritta")
    tavola = tavola.astype(float)
    assert _differenza(tavola, "Azzurro") <= 2
    assert _differenza(tavola, "Blu") > 2


# ==================================== A5-2 · Status Medie: «N / N» solo con «(completa)»
def _griglia() -> list[float]:
    """I valori del sensore «Rischio Muffa Giorni di Dati»: da 0 a 84, un decimale
    (memoria.giorni_di_dati)."""
    return [round(d / 10, 1) for d in range(841)]


async def test_a5_2_status_medie_per_difetto(hass: HomeAssistant) -> None:
    """Scheda nativa, per tutti gli 841 valori del sensore: ogni riga scrive i giorni interi già
    passati (al massimo i giorni della media) e «(completa)» quando la media li ha tutti; così
    «N / N» c'è solo con «(completa)» e la riga delle 12 Settimane arriva al massimo a
    «83 / 84» (a 84 il riquadro è nascosto). Prima (``round(0)``) 15 righe «N / N» senza
    «(completa)»: 27,5-27,9, 55,5-55,9 e 83,5-83,9."""
    contenuto = _carta(SCHEDE[0])["content"]
    senza_completa, sbagliate, n_su_n = [], [], 0
    for g in _griglia():
        hass.states.async_set(GIORNI, str(g))
        testo = Template(contenuto, hass).async_render(parse_result=False)
        righe = [r.split(": ", 1)[1] for r in testo.splitlines() if r.startswith("- Media")]
        if g >= 84:
            assert testo == ""
            continue
        assert len(righe) == 3
        for riga, totale in zip(righe, (28, 56, 84), strict=True):
            n, scritto = map(int, re.match(r"(\d+) / (\d+) giorni", riga).groups())
            completa = riga.endswith(" (completa)")
            n_su_n += n == scritto
            if n == scritto and not completa:
                senza_completa.append((g, riga))
            if (
                scritto != totale
                or n != min(math.floor(g), totale)
                or completa != (g >= totale and totale < 84)
            ):
                sbagliate.append((g, riga))
    assert senza_completa == [], f"{len(senza_completa)} «N / N» senza «(completa)»: {senza_completa}"
    assert sbagliate == [], f"{len(sbagliate)} righe sbagliate, le prime: {sbagliate[:6]}"
    # 28 / 28 da 28 a 83,9 (560 valori), 56 / 56 da 56 a 83,9 (280): sempre con «(completa)»
    assert n_su_n == 560 + 280


# ==================================== A5-3 · voce 19: l'esempio esatto delle medie mobili
ESEMPIO_VECCHIO = "all'85° giorno la media di 12 Settimane va dal 2° all'85° giorno"
ESEMPIO = (
    "(per esempio dopo 85 giorni la media di 12 Settimane non contiene più il 1° giorno)."
)


def test_a5_3_esempio_delle_medie_mobili() -> None:
    """La media di 12 Settimane è mobile ora per ora (``memoria.media``, finestra adesso - 84
    giorni). Medie orarie 100 nel 1° giorno e 0 dopo: alla prima ora dell'85° giorno la media
    contiene ancora 23 ore del 1° giorno (non è vero che «all'85° giorno va dal 2° all'85°»),
    un'ora prima della fine dell'85° giorno ne contiene ancora una, dopo 85 giorni nessuna:
    l'esempio della voce 19 è esatto. Nei README l'esempio non c'è."""
    t0 = datetime(2026, 1, 1, tzinfo=UTC)
    righe = [
        {"start": (t0 + timedelta(hours=k)).isoformat(), "mean": 100.0 if k < 24 else 0.0}
        for k in range(85 * 24)
    ]

    def fino_a(adesso: datetime) -> list[dict]:
        return [r for r in righe if r["start"] < adesso.isoformat()]

    prima_ora_85 = t0 + timedelta(days=84, hours=1)
    assert memoria.media(fino_a(prima_ora_85), prima_ora_85, 84) == round(23 * 100 / (84 * 24), 2)
    quasi = t0 + timedelta(days=85) - timedelta(hours=1)
    assert memoria.media(fino_a(quasi), quasi, 84) > 0
    dopo = t0 + timedelta(days=85)
    assert memoria.media(fino_a(dopo), dopo, 84) == 0
    scheda = _piatto(SCHEDA)
    assert ESEMPIO_VECCHIO not in scheda
    assert scheda.count(ESEMPIO) == 1
    for percorso in (README, GITHUB):
        testo = percorso.read_text(encoding="utf-8")
        assert "85°" not in testo and "day 85" not in testo


# =========================== A5-4 · NOMI_NATIVI.md senza il valore interno mai avuto dalla beta
def test_a5_4_nomi_nativi_senza_il_valore_interno() -> None:
    """Il valore interno delle ultime aperture della finestra Opzioni (aggiunto al package nella
    10.3.7, quando il package non si installava più: nessuna beta lo ha avuto) è interno anche
    nella versione nativa, ma non si nomina mai all'utente: non è nella pagina (né l'entity_id
    né il nome). La sezione 4 ha 108 voci."""
    assert DOMANI["input_text.ultime_aperture_finestra_opzioni"] == "interna"
    pagina = NOMI_NATIVI.read_text(encoding="utf-8")
    assert "ultime_aperture" not in pagina
    assert "ultime aperture" not in pagina.lower()
    sezione = pagina.split("## 4. ", 1)[1].split("## 5. ", 1)[0]
    assert len(re.findall(r"^\| `[a-z_]+\.vmc_‹nome›_[a-z0-9_]+` \|", sezione, re.MULTILINE)) == 108


BETA = ("v9.0.0b44", "v9.0.0b45", "v9.0.0b46", "v9.0.0b47", "v9.0.0b48")


def test_a5_4_nomi_di_oggi_tutti_della_beta() -> None:
    """Ogni nome della colonna «Oggi» di NOMI_NATIVI.md c'è nel package di almeno una beta
    (9.0.0b44-b48). Serve la storia del repository con le etichette (in CI, con la copia senza
    storia, il test si salta)."""
    pacchetti = []
    for etichetta in BETA:
        risposta = subprocess.run(
            ["git", "-C", str(RADICE), "show",
             f"{etichetta}:custom_components/vmc_master/package/vmc_master.yaml"],
            capture_output=True, text=True, timeout=60, check=False,
        )
        if risposta.returncode:
            pytest.skip(f"etichetta {etichetta} non disponibile")
        pacchetti.append(risposta.stdout)
    pagina = NOMI_NATIVI.read_text(encoding="utf-8")
    oggi = re.findall(r"^\| `([a-z_]+)\.vmc_‹nome›_([a-z0-9_]+)` \|", pagina, re.MULTILINE)
    mancanti = [
        f"{dominio}.{oggetto}"
        for dominio, oggetto in oggi
        if not any(re.search(rf"vmc_master_{oggetto}(?![a-z0-9_])", p) for p in pacchetti)
    ]
    assert mancanti == []
    assert len(oggi) == 172 + 34 + 25 + 108 + 5


# ============================ A5-5 · README: la regola delle altre VMC una volta sola
REGOLA = {
    "it": ("non scelte in un'altra VMC", "sparisce dagli elenchi delle altre VMC"),
    "en": ("not chosen in another unit", "disappears from the lists of the other units"),
}
# la frase dei gruppi della 10.3.10 (36c3ba9), che resta com'è
GRUPPI = {
    "it": (
        "Con un gruppo il colore e il ritmo vanno a ogni sua lampadina (una lampadina lenta o che"
        " non risponde non ferma le altre) e alla fine ogni lampadina del gruppo torna come era;"
        " una lampadina aggiunta al gruppo durante il segnale prende subito il segnale, una"
        " lampadina tolta dal gruppo torna subito come era (se è senza corrente, appena torna) e"
        " subito negli elenchi delle altre VMC;"
    ),
    "en": (
        "With a group, the colour and rhythm go to each of its bulbs (a slow or unresponsive bulb"
        " does not stop the others) and at the end each bulb of the group goes back to how it"
        " was; a bulb added to the group during the signal takes the signal at once, a bulb"
        " removed from the group goes back at once to how it was (if it has no power, as soon as"
        " it is back) and at once into the lists of the other units;"
    ),
}


def _paragrafo(percorso: Path, lingua: str) -> str:
    """Il paragrafo del Segnale Luminoso del README nella lingua (una riga)."""
    inizio = "Ogni VMC ha la sua lampadina:" if lingua == "it" else "Each unit has its own bulb:"
    (riga,) = [r for r in percorso.read_text(encoding="utf-8").splitlines() if inizio in r]
    return riga


@pytest.mark.parametrize("lingua", ["it", "en"])
@pytest.mark.parametrize("percorso", [README, GITHUB], ids=["README", ".github"])
def test_a5_5_regola_una_volta_sola(percorso: Path, lingua: str) -> None:
    """Nel paragrafo la regola (una lampadina o un gruppo scelto in una VMC sparisce dagli
    elenchi delle altre, anche con Invio spento) c'è una volta sola: la prima frase non la
    ripete più. La frase dei gruppi della 10.3.10 resta com'è."""
    paragrafo = _paragrafo(percorso, lingua)
    prima, regola = REGOLA[lingua]
    assert prima not in paragrafo
    assert paragrafo.count(regola) == 1
    assert paragrafo.count(GRUPPI[lingua]) == 1


# ===================== A5-6 · README: VMC eliminata, lampadina senza corrente, poi riavvio
LIMITE = {
    "it": (
        "Eliminando la VMC mentre la lampadina è senza corrente o non risponde, la lampadina"
        " torna come era appena torna (se prima Home Assistant si riavvia, resta com'è)."
    ),
    "en": (
        "If the unit is removed while the bulb has no power or does not respond, the bulb goes"
        " back to how it was as soon as it comes back (if Home Assistant restarts before then,"
        " it stays as it is)."
    ),
}


@pytest.mark.parametrize("expected_lingering_timers", [True])
async def test_a5_6_vmc_eliminata_poi_riavvio(
    hass: HomeAssistant, freezer, tmp_path: Path, socket_enabled
) -> None:
    """VMC eliminata mentre il salotto (viola) è senza corrente, poi Home Assistant si riavvia
    prima che il salotto torni: dopo il riavvio nessuno lo rimette com'era e resta viola. È il
    limite che dicono la voce 23 e ``segnale.lascia``; ora lo dicono anche i due README, in
    italiano e in inglese."""
    master, salotto = await _master_con_salotto(hass, freezer)
    viola = (salotto.hs_color, salotto.brightness)
    assert viola[0] != COM_ERA[2]
    salotto.disponibile(False)
    await hass.async_block_till_done()
    assert await hass.config_entries.async_remove(master.entry_id)
    await hass.async_block_till_done()
    assert hass.data[DATI_SEGNALI]  # la fotografia in attesa è solo in memoria
    async with riavvio(hass, [], str(tmp_path)) as nuovo:
        chiamate = _servizi_luce(nuovo)
        await aggiungi_e_avvia(nuovo, [])
        _lampadina(nuovo, stato="unavailable")
        await nuovo.async_block_till_done()
        _lampadina(nuovo, color_mode="hs", hs_color=viola[0], brightness=viola[1])
        await nuovo.async_block_till_done()
        await _avanza(nuovo, freezer, 15)
        assert _dati(chiamate) == []
        assert tuple(nuovo.states.get(SALOTTO).attributes["hs_color"]) == tuple(viola[0])
    assert "(eliminando la VMC, se prima Home Assistant si riavvia resta com'è)" in _piatto(SCHEDA)
    for percorso in (README, GITHUB):
        for lingua, frase in LIMITE.items():
            assert _paragrafo(percorso, lingua).count(frase) == 1, (percorso.name, lingua)
