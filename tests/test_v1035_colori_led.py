"""10.3.5: il LED della gif di intestazione è verde senza allerte (prima bianco) e viola con la
VMC OFF-Line (prima grigio), come la lampadina del Segnale Luminoso (una lampadina non sa fare
il grigio). I nomi nel sensore Stato LED Interfaccia restano «bianco» e «grigio».

Controlli: la tinta del LED in tutte le 24 gif (le 7 nuove e le 17 di prima), le gif nuove con
gli stessi fotogrammi della gif gialla da cui nascono, l'immagine della voce 22, i «?v=» nuovi
nella scheda nativa, il colore della lampadina e la versione."""

from __future__ import annotations

import colorsys
import json
import re
from pathlib import Path

import numpy as np
from PIL import Image

from custom_components.vmc_master.nativa.segnale import SITUAZIONI, VERDE, VIOLA

RADICE = Path(__file__).resolve().parents[1]
GIF = RADICE / "immagini/Intestazione"
SCHEDA = RADICE / "custom_components/vmc_master/nativa/scheda_nativa.txt"
RIQUADRO = (640, 292, 880, 404)
"""Il LED e il suo alone nel fotogramma 1520x540 (strumenti/intestazione/ricolora_led.py)."""

# la tinta del LED (gradi) per gif: verde 82 (la tinta del flusso dell'aria pulita), viola
# 275, giallo 53, azzurro 185, rosso 0
TINTE = {
    "ferma_normale": 82,
    "ferma_off_line": 275,
    "ferma_allerta": 53,
    "ferma_allerta_lenta": 53,
    **{
        f"{tipo}_{velocita}": tinta
        for tipo, tinta in (("normale", 82), ("allerta", 53), ("umidita", 185), ("inquinanti", 0))
        for velocita in (
            "iperventilazione",
            "velocita_1_notturna",
            "velocita_2",
            "velocita_3_free",
            "velocita_4",
        )
    },
}
# le 7 gif nuove e la gif gialla con la stessa animazione da cui nascono
NUOVE = {
    "ferma_normale": "ferma_allerta_lenta",
    "ferma_off_line": "ferma_allerta",
    **{
        f"normale_{v}": f"allerta_{v}"
        for v in (
            "iperventilazione",
            "velocita_1_notturna",
            "velocita_2",
            "velocita_3_free",
            "velocita_4",
        )
    },
}


def _tinta(pixel: np.ndarray) -> float | None:
    """Tinta media (gradi) dei pixel accesi e colorati del LED (RGBA 0-1)."""
    rgb, alfa = pixel[..., :3], pixel[..., 3]
    massimo, minimo = rgb.max(2), rgb.min(2)
    saturazione = np.where(massimo > 0, (massimo - minimo) / np.maximum(massimo, 1e-9), 0)
    accesi = (saturazione > 0.25) & (massimo > 0.75) & (alfa > 0.9)
    if accesi.sum() < 20:
        return None
    angoli = np.radians(
        [colorsys.rgb_to_hsv(*p)[0] * 360 for p in rgb[accesi].tolist()]
    )
    return float(np.degrees(np.arctan2(np.sin(angoli).mean(), np.cos(angoli).mean())) % 360)


def _distanza(a: float, b: float) -> float:
    return abs((a - b + 180) % 360 - 180)


def _fotogramma(nome: str) -> np.ndarray:
    gif = Image.open(GIF / f"{nome}.webp")
    return np.asarray(gif.convert("RGBA").crop(RIQUADRO)).astype(float) / 255


def test_tinta_del_led_in_tutte_le_gif() -> None:
    """Il primo fotogramma di ogni gif (LED acceso) ha il LED della sua tinta, entro 3°: le 7
    gif nuove verdi e viola, le altre 17 come prima."""
    assert sorted(p.stem for p in GIF.glob("*.webp")) == sorted(TINTE)
    tinte = {nome: _tinta(_fotogramma(nome)) for nome in TINTE}
    assert all(t is not None for t in tinte.values()), tinte
    lontane = {n: round(t, 1) for n, t in tinte.items() if _distanza(t, TINTE[n]) > 3}
    assert lontane == {}


def test_gif_nuove_con_i_fotogrammi_della_gif_gialla() -> None:
    """Ogni gif nuova ha gli stessi fotogrammi, con gli stessi tempi, della gif gialla con la
    stessa animazione (il respiro, il lampeggio, il flusso): cambia solo il colore del LED."""

    def tempi(nome: str) -> list[int]:
        gif = Image.open(GIF / f"{nome}.webp")
        durate = []
        for i in range(gif.n_frames):
            gif.seek(i)
            durate.append(gif.info.get("duration", 0))
        return durate

    diverse = {n: g for n, g in NUOVE.items() if tempi(n) != tempi(g)}
    assert diverse == {}


def test_immagine_della_voce_22() -> None:
    """Nell'immagine della voce 22 gli esempi Viola, Verde fermo e Verde hanno il LED nuovo;
    gli altri 4 (giallo, giallo, blu, rosso) restano com'erano."""
    tavola = Image.open(RADICE / "immagini/Informazioni/23_intestazione.png").convert("RGBA")
    # angolo dell'esempio (560x199, il fotogramma ridotto a 0,368) -> tinta del LED
    esempi = {
        (11, 96): 275,
        (588, 96): 82,
        (11, 363): 53,
        (588, 363): 82,
        (11, 630): 185,
        (588, 630): 0,
        (11, 897): 53,
    }
    scala = 560 / 1520
    tinte = {}
    for x, y in esempi:
        riquadro = tuple(
            round(v * scala) + d for v, d in zip(RIQUADRO, (x, y, x, y), strict=True)
        )
        pixel = np.asarray(tavola.crop(riquadro)).astype(float) / 255
        tinte[(x, y)] = _tinta(pixel)
    assert all(t is not None for t in tinte.values()), tinte
    lontane = {a: t for a, t in tinte.items() if _distanza(t, esempi[a]) > 6}
    assert lontane == {}


def test_v_nuovi_nella_scheda() -> None:
    """Nella scheda nativa le 7 gif nuove e l'immagine della voce 22 hanno «?v=20261203» (il
    browser non mostra quelle di prima dalla sua cache); le altre gif il «?v=» di prima."""
    testo = SCHEDA.read_text(encoding="utf-8")
    trovati = re.findall(r"Intestazione/(\w+)\.webp\?v=(\w+)", testo)
    assert {n for n, v in trovati if v == "20261203"} == set(NUOVE)
    assert {n for n, v in trovati if v != "20261203"} == set(TINTE) - set(NUOVE)
    assert {v for n, v in trovati if n not in NUOVE} <= {"20261107", "20261107b"}
    assert re.findall(r"23_intestazione\.png\?v=(\w+)", testo) == ["20261203"] * 2


def test_colore_della_lampadina() -> None:
    """La lampadina: viola lampeggiante con la VMC OFF-Line, con la tinta del LED viola della
    gif (entro 1°); il verde resta quello di prima (110°, scelto da Vuby: un verde a 82° a
    piena saturazione sembra giallo-verde). I nomi dello Stato LED restano quelli di prima."""
    viola = colorsys.rgb_to_hsv(*(c / 255 for c in VIOLA))[0] * 360
    assert _distanza(viola, TINTE["ferma_off_line"]) <= 1
    assert VIOLA == (150, 0, 255) and VERDE == (40, 255, 0)
    assert SITUAZIONI["grigio"].nome == "Viola, lampeggio veloce"
    assert SITUAZIONI["grigio"].colore == VIOLA
    assert SITUAZIONI["bianco"].colore == SITUAZIONI["bianco_ferma"].colore == VERDE


def test_versione_10_3_5() -> None:
    """Manifest e intestazione della scheda nativa (riga 3) dicono 10.3.5."""
    manifest = json.loads(
        (RADICE / "custom_components/vmc_master/manifest.json").read_text(encoding="utf-8")
    )
    assert manifest["version"] == "10.3.5"
    terza = SCHEDA.read_text(encoding="utf-8").splitlines()[2]
    assert "SCHEDA MANUALE INTERFACCIA VMC HELTY FLOW PLUS RELEASE [VER. 10.3.5]" in terza
