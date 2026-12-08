"""Aggiorna l'immagine della voce 22 del Pannello Informazioni (10.3.5): LED verde e viola.

``immagini/Informazioni/23_intestazione.png`` mostra 7 esempi della gif di intestazione, ognuno
con la sua scritta. Con la 10.3.5 cambiano 3 esempi (vedi ``ricolora_led.py``):

- «Grigio» (ferma_off_line, fotogramma 0) -> «Viola»;
- «Bianco, fermo» (ferma_normale, fotogramma 0) -> «Verde, fermo»;
- «Bianco» (normale_velocita_3_free, fotogramma 10) -> «Verde».

Ogni esempio è il fotogramma della gif sul fondo beige, ridotto a 560x199 (LANCZOS). Nell'esempio
cambia solo il riquadro del LED: al riquadro si aggiunge la differenza fra il fotogramma nuovo e
quello di prima, ridotti nello stesso modo (fuori dal riquadro del LED resta tutto com'era). La
scritta in grassetto è ridisegnata come le altre (DejaVu Sans Bold 46 px su una tela doppia,
ridotta a metà con LANCZOS, colore #111111); la descrizione che la segue resta quella di prima,
spostata della differenza di larghezza fra la scritta nuova e quella di prima.

Uso (dalla radice del repository; le gif di prima, per esempio da ``git show``, in una cartella):

    python -I strumenti/intestazione/ricolora_immagine_23.py <cartella gif di prima>

Un'immagine già aggiornata (LED dei 3 esempi già verde e viola) non si aggiorna una seconda
volta.

10.3.11: nell'esempio dell'Umidità la scritta «Blu» diventa «Azzurro», il nome che lo stesso LED
ha nella voce 23, nei README, nel sensore «Segnale Luminoso in Corso» e nel video (``SCRITTE``).
Cambia solo la parola, ridisegnata come sopra; il resto dell'immagine resta com'era:

    python -I strumenti/intestazione/ricolora_immagine_23.py --scritte

Se la scritta di prima non c'è più (immagine già aggiornata) l'immagine non si tocca.
"""

from __future__ import annotations

import argparse
import colorsys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

IMMAGINE = Path("immagini/Informazioni/23_intestazione.png")
GIF = Path("immagini/Intestazione")
GRASSETTO = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONDO = (252, 252, 251)
BEIGE = (248, 243, 237)
NERO = (17, 17, 17)
LATO = (560, 199)
RIQUADRO = (640, 292, 880, 404)
"""Il riquadro del LED nel fotogramma 1520x540 (come in ``ricolora_led.py``)."""

# (gif, fotogramma, angolo dell'esempio, scritta di prima, scritta nuova, penna della scritta
# sulla tela doppia, tinta del LED nuovo)
ESEMPI = (
    ("ferma_off_line.webp", 0, (11, 96), "Grigio", "Viola", (34, 608), 275),
    ("ferma_normale.webp", 0, (588, 96), "Bianco, fermo", "Verde, fermo", (1188, 608), 82),
    ("normale_velocita_3_free.webp", 10, (588, 363), "Bianco", "Verde", (1188, 1142), 82),
)
# 10.3.11: (angolo dell'esempio, scritta di prima, scritta nuova, penna della scritta sulla tela
# doppia) delle scritte che cambiano senza cambiare il LED
SCRITTE = (((11, 630), "Blu", "Azzurro", (34, 1676)),)


def fotogramma(percorso: Path, indice: int) -> Image.Image:
    """Il fotogramma sul fondo beige, come negli esempi."""
    gif = Image.open(percorso)
    gif.seek(indice)
    tela = Image.new("RGBA", gif.size, (*BEIGE, 255))
    tela.alpha_composite(gif.convert("RGBA"))
    return tela.convert("RGB")


def ridotto(immagine: Image.Image) -> np.ndarray:
    return np.asarray(immagine.resize(LATO, Image.LANCZOS)).astype(float)


def nuovo_esempio(vecchia: Path, nuova: Path, indice: int, esempio: np.ndarray) -> np.ndarray:
    """L'esempio con il LED nuovo: + (nuovo - vecchio), solo dal riquadro del LED."""
    prima = fotogramma(vecchia, indice)
    dopo = prima.copy()
    dopo.paste(fotogramma(nuova, indice).crop(RIQUADRO), RIQUADRO[:2])
    return np.clip(esempio + ridotto(dopo) - ridotto(prima), 0, 255)


def inchiostro(riga: np.ndarray) -> np.ndarray:
    """Le colonne con la scritta (diverse dal fondo)."""
    return np.where((np.abs(riga - np.array(FONDO)).sum(2) > 30).any(0))[0]


def scritta(tavola: np.ndarray, angolo: tuple[int, int], prima: str, dopo: str, penna) -> None:
    """Ridisegna la scritta in grassetto e sposta la descrizione che la segue."""
    font = ImageFont.truetype(GRASSETTO, 46)
    x0 = angolo[0]
    y0 = angolo[1] + 199 + 4  # le righe della scritta, sotto l'esempio
    y1 = y0 + 40
    fascia = tavola[y0:y1, x0 : x0 + 560]
    colonne = inchiostro(fascia)
    # la scritta di prima finisce poco dopo il suo inizio più metà della sua larghezza sulla
    # tela doppia (+2 px); le colonne con inchiostro dopo quel punto sono la descrizione
    fine_scritta = x0 + int(colonne[0]) + round(font.getlength(prima) / 2) + 2
    descrizione = [x0 + int(c) for c in colonne if x0 + c > fine_scritta]
    d0, d1 = descrizione[0], descrizione[-1]
    sposta = round((font.getlength(dopo) - font.getlength(prima)) / 2)
    pezzo = tavola[y0:y1, d0 - 2 : d1 + 3].copy()
    tavola[y0:y1, x0 + 2 : d1 + 3] = FONDO
    tavola[y0:y1, d0 - 2 + sposta : d1 + 3 + sposta] = pezzo
    # la scritta nuova, su una tela doppia ridotta a metà
    a, b = x0 + 2, d0 - 4 + sposta
    tela = Image.new("RGB", (2 * (b - a), 2 * (y1 - y0)), FONDO)
    ImageDraw.Draw(tela).text((penna[0] - 2 * a, penna[1] - 2 * y0), dopo, font=font, fill=NERO)
    tavola[y0:y1, a:b] = np.asarray(tela.resize((b - a, y1 - y0), Image.LANCZOS))


def tinta_del_led(esempio: np.ndarray) -> float | None:
    """Tinta media (gradi) dei pixel accesi e saturi nel riquadro del LED dell'esempio."""
    scala = LATO[0] / 1520
    x0, y0, x1, y1 = (round(v * scala) for v in RIQUADRO)
    pixel = esempio[y0:y1, x0:x1].reshape(-1, 3) / 255
    tinte = [
        colorsys.rgb_to_hsv(*p)[0] * 360
        for p in pixel.tolist()
        if max(p) > 0.75 and (max(p) - min(p)) / max(p) > 0.25
    ]
    if len(tinte) < 10:
        return None
    angoli = np.radians(tinte)
    return float(np.degrees(np.arctan2(np.sin(angoli).mean(), np.cos(angoli).mean())) % 360)


def main(vecchie: Path) -> None:
    tavola = np.asarray(Image.open(IMMAGINE).convert("RGB")).astype(float)
    for nome, _indice, (x, y), *_scritte, tinta in ESEMPI:
        attuale = tinta_del_led(tavola[y : y + LATO[1], x : x + LATO[0]])
        if attuale is not None and abs((attuale - tinta + 180) % 360 - 180) <= 10:
            raise SystemExit(f"{nome}: il LED dell'esempio è già {tinta}° (immagine già aggiornata)")
    for nome, indice, (x, y), prima, dopo, penna, _tinta in ESEMPI:
        esempio = tavola[y : y + LATO[1], x : x + LATO[0]]
        tavola[y : y + LATO[1], x : x + LATO[0]] = nuovo_esempio(
            vecchie / nome, GIF / nome, indice, esempio
        )
        scritta(tavola, (x, y), prima, dopo, penna)
    Image.fromarray(np.uint8(np.round(tavola))).save(IMMAGINE, optimize=True)


def disegnata(angolo: tuple[int, int], testo: str, penna) -> tuple[slice, slice, np.ndarray]:
    """La scritta ``testo`` disegnata come in ``scritta`` (da ``angolo[0] + 2``, larga quanto la
    scritta più 4 colonne), con il posto dove va nell'immagine."""
    font = ImageFont.truetype(GRASSETTO, 46)
    y0 = angolo[1] + 199 + 4
    y1 = y0 + 40
    a = angolo[0] + 2
    b = a + round(font.getlength(testo) / 2) + 4
    tela = Image.new("RGB", (2 * (b - a), 2 * (y1 - y0)), FONDO)
    ImageDraw.Draw(tela).text((penna[0] - 2 * a, penna[1] - 2 * y0), testo, font=font, fill=NERO)
    return slice(y0, y1), slice(a, b), np.asarray(tela.resize((b - a, y1 - y0), Image.LANCZOS))


def scritte() -> None:
    """10.3.11: cambia solo le scritte di ``SCRITTE``. Ferma senza toccare l'immagine se una
    scritta di prima non c'è (immagine già aggiornata)."""
    tavola = np.asarray(Image.open(IMMAGINE).convert("RGB")).astype(float)
    for angolo, prima, _dopo, penna in SCRITTE:
        righe, colonne, attesa = disegnata(angolo, prima, penna)
        if np.abs(tavola[righe, colonne] - attesa).mean() > 2:
            raise SystemExit(f"«{prima}»: la scritta non c'è (immagine già aggiornata)")
    for angolo, prima, dopo, penna in SCRITTE:
        scritta(tavola, angolo, prima, dopo, penna)
    Image.fromarray(np.uint8(np.round(tavola))).save(IMMAGINE, optimize=True)


if __name__ == "__main__":
    argomenti = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    argomenti.add_argument("vecchie", type=Path, nargs="?", help="cartella con le gif di prima")
    argomenti.add_argument("--scritte", action="store_true", help="10.3.11: solo le scritte")
    scelte = argomenti.parse_args()
    if scelte.scritte:
        scritte()
    elif scelte.vecchie is None:
        argomenti.error("serve la cartella con le gif di prima, o --scritte")
    else:
        main(scelte.vecchie)
