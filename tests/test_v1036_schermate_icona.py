"""10.3.6: il LED verde della 10.3.5 anche nei collage «Schermate» del README e nell'icona animata
dell'integrazione (strumenti/intestazione/ricolora_schermate.py). Prima avevano il LED bianco.

Controlli: le impronte delle 4 immagini, il LED verde nelle 5 intestazioni e nella miniatura del
pannello Informazioni di ogni collage, il LED verde in tutti gli 82 fotogrammi dell'icona (nelle
2 misure), l'APNG ancora animato come prima, i «?v=» nuovi nei README e la versione."""

from __future__ import annotations

import colorsys
import hashlib
import json
from pathlib import Path

import numpy as np
from PIL import Image

from tests.versioni import almeno

RADICE = Path(__file__).resolve().parents[1]
COLLAGE = ("immagini/README/schermate_it.png", "immagini/README/schermate_en.png")
ICONE = {
    # icona -> (lato, riquadro del corpo della VMC dove il LED sale e scende, pixel verdi minimi)
    "custom_components/vmc_master/brand/icon@2x.png": (512, (215, 280, 297, 335), 60),
    "custom_components/vmc_master/brand/icon.png": (256, (107, 140, 149, 168), 15),
}

IMPRONTE = {
    "immagini/README/schermate_it.png": "39f4fa45d0ee223b9716531a613fbbb4256e904b12e3d580e58b0f5a73e05b1c",
    "immagini/README/schermate_en.png": "61df49844f9b9e141c5d071364dfe40293b176fe5a05577fce86170df7949486",
    "custom_components/vmc_master/brand/icon.png": "b93b8e2624634e09de06dae921cbdcd25cdf519bceb1edf4aa66eefbc45c6701",
    "custom_components/vmc_master/brand/icon@2x.png": "e6ac80b579882ae05c559a6983964c1e933e0e8132c5e49bf6572ed6907fa9cf",
}

# centro del LED delle 5 intestazioni del collage (la gif ridotta a circa 0,331) e riquadro della
# miniatura del pannello Informazioni (la prima scena dell'anteprima del video ridotta a 0,189)
LED_INTESTAZIONI = ((330, 424), (880, 424), (1430, 424), (1980, 424), (2530, 424))
LED_INFORMAZIONI = (2394, 905, 2412, 918)
VERDE = 82  # la tinta del LED verde (e del flusso dell'aria pulita)


def _led(rgb: np.ndarray, soglia: float = 0.25) -> tuple[int, float | None]:
    """Pixel accesi e colorati (saturazione oltre la soglia, valore oltre 0,75) e loro tinta media."""
    p = rgb.reshape(-1, 3).astype(float) / 255
    massimo, minimo = p.max(1), p.min(1)
    saturazione = np.where(
        massimo > 0, (massimo - minimo) / np.maximum(massimo, 1e-9), 0
    )
    accesi = (saturazione > soglia) & (massimo > 0.75)
    if not accesi.any():
        return 0, None
    angoli = np.radians([colorsys.rgb_to_hsv(*q)[0] * 360 for q in p[accesi].tolist()])
    tinta = float(
        np.degrees(np.arctan2(np.sin(angoli).mean(), np.cos(angoli).mean())) % 360
    )
    return int(accesi.sum()), tinta


def _distanza(a: float, b: float) -> float:
    return abs((a - b + 180) % 360 - 180)


def _fotogrammi(percorso: Path) -> list[np.ndarray]:
    """Tutti i fotogrammi (RGBA), letti in ordine (Pillow non rilegge tornando indietro)."""
    im = Image.open(percorso)
    out = []
    for i in range(im.n_frames):
        im.seek(i)
        out.append(np.asarray(im.convert("RGBA")))
    return out


def test_impronte_delle_immagini() -> None:
    """Le 4 immagini sono esattamente quelle della 10.3.6."""
    impronte = {
        p: hashlib.sha256((RADICE / p).read_bytes()).hexdigest() for p in IMPRONTE
    }
    assert impronte == IMPRONTE


def test_led_verde_nei_collage() -> None:
    """Nei due collage le 5 intestazioni e la miniatura del pannello Informazioni hanno il LED
    verde (con il LED bianco di prima nessun pixel supera la soglia)."""
    sbagliati = {}
    for nome in COLLAGE:
        tavola = np.asarray(Image.open(RADICE / nome).convert("RGB"))
        for cx, cy in LED_INTESTAZIONI:
            n, tinta = _led(tavola[cy - 8 : cy + 8, cx - 30 : cx + 30])
            if n < 40 or _distanza(tinta, VERDE) > 6:
                sbagliati[(nome, cx)] = (n, tinta)
        x0, y0, x1, y1 = LED_INFORMAZIONI
        n, tinta = _led(tavola[y0:y1, x0:x1], 0.15)
        if n < 5 or _distanza(tinta, VERDE) > 8:
            sbagliati[(nome, "informazioni")] = (n, tinta)
    assert sbagliati == {}


def test_led_verde_in_ogni_fotogramma_dell_icona() -> None:
    """In tutti gli 82 fotogrammi dell'icona, nelle 2 misure, il LED (che sale e scende con la
    VMC) è verde: abbastanza pixel verdi nel corpo della VMC, con la tinta del LED entro 10°."""
    sbagliati = {}
    for nome, (_, (x0, y0, x1, y1), minimi) in ICONE.items():
        for i, fotogramma in enumerate(_fotogrammi(RADICE / nome)):
            n, tinta = _led(fotogramma[y0:y1, x0:x1, :3])
            if n < minimi or _distanza(tinta, VERDE) > 10:
                sbagliati[(nome, i)] = (n, tinta)
    assert sbagliati == {}


def test_icona_animata_come_prima() -> None:
    """L'icona resta un APNG animato: 82 fotogrammi da 66 ms ripetuti all'infinito, quadrata, con
    gli angoli arrotondati trasparenti e il centro coperto."""
    for nome, (lato, _, _) in ICONE.items():
        im = Image.open(RADICE / nome)
        assert im.format == "PNG" and im.size == (lato, lato)
        assert im.n_frames == 82 and im.info["loop"] == 0 and im.info["duration"] == 66
        for fotogramma in _fotogrammi(RADICE / nome):
            alfa = fotogramma[..., 3]
            assert alfa[0, 0] == alfa[0, -1] == alfa[-1, 0] == alfa[-1, -1] == 0
            assert (alfa[lato // 8 : -lato // 8, lato // 8 : -lato // 8] == 255).all()


def test_v_nuovi_nei_readme() -> None:
    """Nei due README (Marketplace e GitHub) i collage hanno «?v=20261203»: il browser non mostra
    quelli di prima dalla sua cache."""
    for readme in ("README.md", ".github/README.md"):
        testo = (RADICE / readme).read_text(encoding="utf-8")
        for lingua in ("it", "en"):
            assert f"immagini/README/schermate_{lingua}.png?v=20261203" in testo
            assert f"schermate_{lingua}.png?v=20261127" not in testo


def test_versione_10_3_6() -> None:
    """L'icona arriva con l'aggiornamento: manifest dalla 10.3.6 in poi."""
    manifest = json.loads(
        (RADICE / "custom_components/vmc_master/manifest.json").read_text(
            encoding="utf-8"
        )
    )
    assert almeno(manifest["version"], "10.3.6")
