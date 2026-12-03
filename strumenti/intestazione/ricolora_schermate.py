"""LED verde (10.3.5) anche nei collage «Schermate» del README e nell'icona dell'integrazione.

Con la 10.3.5 il LED «bianco» della gif di intestazione è diventato verde (``ricolora_led.py``).
Queste immagini mostrano ancora il LED bianco di prima:

- ``immagini/README/schermate_it.png`` e ``schermate_en.png``: le 5 intestazioni in alto (la
  gif ``normale_velocita_2`` ridotta) e la miniatura del pannello Informazioni (la prima scena
  dell'anteprima del video, ``Video/anteprima_scene_IT.webp``);
- ``custom_components/vmc_master/brand/icon.png`` e ``icon@2x.png``: l'icona animata (APNG,
  82 fotogrammi con una tavolozza di colori comune); il LED è fermo in tutti i fotogrammi.

Per ogni LED si cerca dove e quanto grande è la sorgente di prima nell'immagine (scala e
posizione, al sedicesimo di pixel, che rendono minimo lo scarto fra l'immagine e la sorgente
ridotta con LANCZOS, con guadagno e scostamento per canale); poi si aggiunge all'immagine la
differenza fra la sorgente nuova e quella di prima nel riquadro del LED, ridotta nello stesso
modo (fuori dal riquadro del LED non cambia niente). Nell'icona i pixel nuovi del LED usano i
colori della tavolozza e, dove non bastano, colori nuovi negli spazi liberi della tavolozza
(senza retinatura, come l'icona di prima); gli altri pixel e tutti gli altri blocchi dell'APNG
restano come prima.

Uso (dalla radice del repository; le sorgenti di prima, per esempio da ``git show``, in una
cartella: ``normale_velocita_2.webp`` della 10.3.4 e ``anteprima_scene_IT.webp`` della 10.3.4):

    python -I strumenti/intestazione/ricolora_schermate.py <cartella delle sorgenti di prima>

Un'immagine con il LED già verde non si aggiorna una seconda volta.
"""

from __future__ import annotations

import argparse
import struct
import zlib
from pathlib import Path

import numpy as np
from PIL import Image

GIF = Path("immagini/Intestazione/normale_velocita_2.webp")
ANTEPRIMA = Path("Video/anteprima_scene_IT.webp")
COLLAGE = (
    Path("immagini/README/schermate_it.png"),
    Path("immagini/README/schermate_en.png"),
)
ICONE = (
    Path("custom_components/vmc_master/brand/icon@2x.png"),
    Path("custom_components/vmc_master/brand/icon.png"),
)


class Sorgente:
    """Una sorgente (gif o anteprima): il fotogramma, la zona del confronto e il LED."""

    def __init__(self, nome, fotogramma, regione, centro, riquadro, margine):
        self.nome = nome
        self.fotogramma = fotogramma
        self.regione = regione  # zona ferma e senza trasparenza attorno al LED
        self.centro = centro  # centro del LED
        self.riquadro = riquadro  # dove il LED nuovo è diverso da quello di prima
        self.margine = (
            margine  # pixel della sorgente attorno al riquadro da ricampionare
        )


GIF_LED = Sorgente(
    "gif", 0, (600, 270, 920, 430), (760.0, 348.0), (640, 292, 880, 404), 20
)
ANTEPRIMA_LED = Sorgente(
    "anteprima", 16, (300, 100, 730, 300), (513.0, 230.0), (480, 210, 548, 252), 6
)

# (sorgente, centro del LED nell'immagine, scala, ampiezza della ricerca della scala e della
# posizione): i punti di partenza della ricerca
LED_COLLAGE = [
    *((GIF_LED, (330.0 + 550 * k, 424.5), 0.331, 0.01, 3.0) for k in range(5)),
    (ANTEPRIMA_LED, (2402.0, 911.0), 0.189, 0.02, 3.0),
]
LED_ICONA = {
    "icon@2x.png": (GIF_LED, (256.0, 312.0), 0.4447, 0.01, 3.0),
    "icon.png": (GIF_LED, (128.0, 156.0), 0.2223, 0.01, 3.0),
}


def fotogramma_rgb(percorso: Path, indice: int) -> np.ndarray:
    im = Image.open(percorso)
    im.seek(indice)
    return np.asarray(im.convert("RGB")).astype(np.float32)


def ridimensiona(canali: np.ndarray, box, lato) -> np.ndarray:
    """Ricampiona con LANCZOS il riquadro ``box`` (coordinate con la virgola) in ``lato`` pixel."""
    out = []
    for c in range(canali.shape[2]):
        im = Image.fromarray(np.ascontiguousarray(canali[..., c]), "F")
        out.append(np.asarray(im.resize(lato, Image.LANCZOS, box=box)))
    return np.stack(out, -1)


def finestra(s, ox, oy, regione):
    """I pixel interi dell'immagine dentro la regione della sorgente (x -> ox + s x)."""
    x0, y0, x1, y1 = regione
    return (
        int(np.ceil(ox + s * x0)) + 1,
        int(np.ceil(oy + s * y0)) + 1,
        int(np.floor(ox + s * x1)) - 1,
        int(np.floor(oy + s * y1)) - 1,
    )


def ricampiona(sorgente_rgb, s, ox, oy, fin):
    u0, v0, u1, v1 = fin
    box = ((u0 - ox) / s, (v0 - oy) / s, (u1 - ox) / s, (v1 - oy) / s)
    return ridimensiona(sorgente_rgb, box, (u1 - u0, v1 - v0))


def scarto(immagine, sorgente_rgb, s, ox, oy, fin):
    """Scarto quadratico medio dopo guadagno e scostamento per canale (minimi quadrati)."""
    u0, v0, u1, v1 = fin
    t = ricampiona(sorgente_rgb, s, ox, oy, fin)
    b = immagine[v0:v1, u0:u1]
    totale, coefficienti = 0.0, []
    for c in range(3):
        x, y = t[..., c].ravel(), b[..., c].ravel()
        a = np.stack([x, np.ones_like(x)], 1)
        coef = np.linalg.lstsq(a, y, rcond=None)[0]
        totale += float(((a @ coef - y) ** 2).sum())
        coefficienti.append(coef)
    return totale / b.size, coefficienti


def stima(
    immagine,
    sorgente_rgb,
    sorg: Sorgente,
    centro,
    s0,
    ampiezza_s,
    ampiezza_o,
    passi=None,
):
    """Scala e posizione della sorgente nell'immagine: passi sempre più fini (di partenza tre;
    ogni passo: passo della scala, passo della posizione, ampiezza della scala e della posizione)."""
    migliore = None
    s_c, (cx_c, cy_c) = s0, centro
    regione, (sx, sy) = sorg.regione, sorg.centro
    distanza = max(
        abs(regione[0] - sx),
        abs(regione[2] - sx),
        abs(regione[1] - sy),
        abs(regione[3] - sy),
    )
    if passi is None:
        passi = (
            (ampiezza_s / 10, 1.0, ampiezza_s, ampiezza_o),
            (ampiezza_s / 60, 0.25, ampiezza_s / 10, 1.0),
            (ampiezza_s / 300, 0.0625, ampiezza_s / 60, 0.25),
        )
    for passo_s, passo_o, as_, ao in passi:
        # la stessa finestra per tutte le prove del passo
        m = int(np.ceil(ao + as_ * distanza)) + 1
        u0, v0, u1, v1 = finestra(s_c, cx_c - s_c * sx, cy_c - s_c * sy, regione)
        fin = (u0 + m, v0 + m, u1 - m, v1 - m)
        for s in np.arange(s_c - as_, s_c + as_ + 1e-9, passo_s):
            for dx in np.arange(-ao, ao + 1e-9, passo_o):
                for dy in np.arange(-ao, ao + 1e-9, passo_o):
                    cx, cy = cx_c + dx, cy_c + dy
                    ox, oy = cx - s * sx, cy - s * sy
                    e, coef = scarto(immagine, sorgente_rgb, s, ox, oy, fin)
                    if migliore is None or e < migliore[0]:
                        migliore = (e, s, ox, oy, coef, cx, cy)
        _, s_c, _, _, _, cx_c, cy_c = migliore
    return migliore[:5]


def differenza(
    vecchia: Path, nuova: Path, sorg: Sorgente
) -> tuple[np.ndarray, np.ndarray]:
    """La sorgente di prima e la differenza nuova - prima, solo nel riquadro del LED."""
    prima = fotogramma_rgb(vecchia, sorg.fotogramma)
    dopo = fotogramma_rgb(nuova, sorg.fotogramma)
    diff = np.zeros_like(prima)
    x0, y0, x1, y1 = sorg.riquadro
    diff[y0:y1, x0:x1] = dopo[y0:y1, x0:x1] - prima[y0:y1, x0:x1]
    return prima, diff


def trapianta(immagine, diff, sorg: Sorgente, s, ox, oy, coef):
    """Aggiunge la differenza ridotta (col guadagno di ogni canale) attorno al LED."""
    x0, y0, x1, y1 = sorg.riquadro
    m = sorg.margine
    fin = finestra(s, ox, oy, (x0 - m, y0 - m, x1 + m, y1 + m))
    u0, v0, u1, v1 = fin
    d = ricampiona(diff, s, ox, oy, fin)
    out = immagine.copy()
    for c in range(3):
        out[v0:v1, u0:u1, c] += coef[c][0] * d[..., c]
    return np.clip(out, 0, 255), fin


def pixel_verdi(immagine, s, ox, oy, sorg: Sorgente) -> int:
    """Pixel accesi e colorati (saturazione oltre 0,25, valore oltre 190) nel riquadro del LED:
    nessuno con il LED bianco di prima, decine con il LED verde."""
    x0, y0, x1, y1 = sorg.riquadro
    u0, v0, u1, v1 = finestra(s, ox, oy, (x0 + 30, y0 + 20, x1 - 30, y1 - 20))
    p = immagine[v0:v1, u0:u1].reshape(-1, 3)
    massimo = p.max(1)
    saturazione = (massimo - p.min(1)) / np.maximum(massimo, 1)
    return int(((saturazione > 0.25) & (massimo > 190)).sum())


def leds(immagine, punti, vecchie: Path):
    """Stima di tutti i LED dell'immagine e immagine nuova (float)."""
    out = immagine.copy()
    rapporto = []
    for sorg, centro, s0, a_s, a_o in punti:
        nuova = GIF if sorg is GIF_LED else ANTEPRIMA
        prima, diff = differenza(vecchie / nuova.name, nuova, sorg)
        e, s, ox, oy, coef = stima(immagine, prima, sorg, centro, s0, a_s, a_o)
        verdi = pixel_verdi(immagine, s, ox, oy, sorg) if sorg is GIF_LED else 0
        if verdi >= 10:
            raise SystemExit(
                f"LED in {centro}: già verde ({verdi} pixel verdi), immagine già aggiornata"
            )
        out, fin = trapianta(out, diff, sorg, s, ox, oy, coef)
        rapporto.append(
            (sorg.nome, round(e, 3), round(s, 5), round(ox, 3), round(oy, 3), fin)
        )
    return out, rapporto


def collage(percorso: Path, vecchie: Path) -> list:
    immagine = np.asarray(Image.open(percorso).convert("RGB")).astype(np.float32)
    out, rapporto = leds(immagine, LED_COLLAGE, vecchie)
    Image.fromarray(np.uint8(np.round(out))).save(percorso, optimize=True)
    return rapporto


# ------------------------------------------------------------------ icona (APNG con tavolozza


def blocchi_png(dati: bytes) -> list[tuple[bytes, bytes]]:
    assert dati[:8] == b"\x89PNG\r\n\x1a\n"
    out, i = [], 8
    while i < len(dati):
        n = struct.unpack(">I", dati[i : i + 4])[0]
        out.append((dati[i + 4 : i + 8], dati[i + 8 : i + 8 + n]))
        i += 12 + n
    return out


def blocco_png(tipo: bytes, dati: bytes) -> bytes:
    return (
        struct.pack(">I", len(dati))
        + tipo
        + dati
        + struct.pack(">I", zlib.crc32(tipo + dati) & 0xFFFFFFFF)
    )


def righe_png(indici: np.ndarray) -> bytes:
    """Le righe di un fotogramma a tavolozza (8 bit), senza filtro, compresse."""
    h, w = indici.shape
    grezzo = np.zeros((h, w + 1), np.uint8)
    grezzo[:, 1:] = indici
    return zlib.compress(grezzo.tobytes(), 9)


def kmeans(punti: np.ndarray, pesi: np.ndarray, k: int, giri: int = 40) -> np.ndarray:
    """k-medie pesate, deterministiche (partenza: i punti più lontani uno dall'altro)."""
    centri = [punti[np.argmax(pesi)]]
    for _ in range(1, k):
        d = np.min([((punti - c) ** 2).sum(1) for c in centri], 0)
        centri.append(punti[np.argmax(d * pesi)])
    centri = np.array(centri)
    for _ in range(giri):
        etichette = np.argmin(((punti[:, None] - centri[None]) ** 2).sum(2), 1)
        for j in range(k):
            m = etichette == j
            if m.any():
                centri[j] = (punti[m] * pesi[m, None]).sum(0) / pesi[m].sum()
    return centri


def segui(immagine, sorgente_rgb, sorg: Sorgente, centro, s0, giri: int = 200):
    """Scala e posizione vicino a quelle del fotogramma precedente (simplesso di Nelder-Mead
    su scala e centro del LED, finestra fissa), fino a 1/100 di pixel."""
    sx, sy = sorg.centro
    u0, v0, u1, v1 = finestra(
        s0, centro[0] - s0 * sx, centro[1] - s0 * sy, sorg.regione
    )
    m = 4
    fin = (u0 + m, v0 + m, u1 - m, v1 - m)

    def f(p):
        s, cx, cy = p
        return scarto(immagine, sorgente_rgb, s, cx - s * sx, cy - s * sy, fin)[0]

    punti = np.array(
        [
            [s0, *centro],
            [s0 + 0.003, *centro],
            [s0, centro[0] + 1, centro[1]],
            [s0, centro[0], centro[1] + 1],
        ]
    )
    valori = np.array([f(p) for p in punti])
    for _ in range(giri):
        ordine = np.argsort(valori)
        punti, valori = punti[ordine], valori[ordine]
        if (
            np.abs(punti[1:] - punti[0]).max(0)[1:].max() < 0.01
            and np.abs(punti[1:, 0] - punti[0, 0]).max() < 2e-5
        ):
            break
        medio = punti[:-1].mean(0)
        riflesso = medio + (medio - punti[-1])
        vr = f(riflesso)
        if vr < valori[0]:
            esteso = medio + 2 * (medio - punti[-1])
            ve = f(esteso)
            punti[-1], valori[-1] = (esteso, ve) if ve < vr else (riflesso, vr)
        elif vr < valori[-2]:
            punti[-1], valori[-1] = riflesso, vr
        else:
            contratto = medio + 0.5 * (punti[-1] - medio)
            vc = f(contratto)
            if vc < valori[-1]:
                punti[-1], valori[-1] = contratto, vc
            else:
                punti[1:] = punti[0] + 0.5 * (punti[1:] - punti[0])
                valori[1:] = [f(p) for p in punti[1:]]
    s, cx, cy = punti[np.argmin(valori)]
    e, coef = scarto(immagine, sorgente_rgb, s, cx - s * sx, cy - s * sy, fin)
    return e, s, cx - s * sx, cy - s * sy, coef


def icona(percorso: Path, vecchie: Path) -> list:
    im = Image.open(percorso)
    fotogrammi = []
    for i in range(im.n_frames):
        im.seek(i)
        fotogrammi.append(np.asarray(im).copy())
    tavolozza = np.array(im.getpalette()[: 256 * 3], np.float32).reshape(-1, 3)
    trasparente = im.info["transparency"]
    sorg, centro, s, a_s, a_o = LED_ICONA[percorso.name]
    prima, diff = differenza(vecchie / GIF.name, GIF, sorg)
    sx, sy = sorg.centro
    nuovi, rapporto = [], []
    for i, f in enumerate(fotogrammi):
        # i colori del fotogramma dagli indici (Pillow, tornando indietro con seek, non rilegge)
        rgb = tavolozza[f]
        # la VMC dell'icona sale, scende e cambia un poco di grandezza: il primo fotogramma si
        # cerca su una griglia, gli altri vicino al precedente
        if i == 0:
            e, s, ox, oy, coef = stima(rgb, prima, sorg, centro, s, a_s, a_o)
        else:
            e, s, ox, oy, coef = segui(rgb, prima, sorg, centro, s)
        if i == 0 and pixel_verdi(rgb, s, ox, oy, sorg) >= 10:
            raise SystemExit(f"{percorso}: LED già verde, icona già aggiornata")
        out, _ = trapianta(rgb, diff, sorg, s, ox, oy, coef)
        cambiati = np.abs(out - rgb).max(2) >= 0.5
        nuovi.append((cambiati, np.round(out[cambiati])))
        centro = (ox + s * sx, oy + s * sy)
        rapporto.append(
            (i, round(e, 2), round(s, 5), round(centro[0], 2), round(centro[1], 2))
        )
        print(percorso.name, rapporto[-1], flush=True)
    # colori nuovi negli spazi liberi della tavolozza, per i pixel nuovi lontani da quelli che ci sono
    usati = sorted(
        set(np.unique(np.concatenate([f.ravel() for f in fotogrammi])).tolist())
    )
    liberi = [i for i in range(256) if i not in usati and i != trasparente]
    esistenti = [i for i in usati if i != trasparente]
    tutti = np.concatenate([p for _, p in nuovi])
    colori, conteggi = np.unique(tutti, axis=0, return_counts=True)
    distanze = np.sqrt(
        ((colori[:, None] - tavolozza[esistenti][None]) ** 2).sum(2)
    ).min(1)
    lontani, pesi = colori[distanze > 3], conteggi[distanze > 3].astype(np.float32)
    k = min(len(liberi), len(lontani), 48)
    centri = np.round(kmeans(lontani, pesi, k)) if k else np.zeros((0, 3))
    for i, c in zip(liberi, centri, strict=False):
        tavolozza[i] = c
    candidati = np.array(esistenti + liberi[:k])
    for f, (cambiati, pixel) in zip(fotogrammi, nuovi, strict=True):
        f[cambiati] = candidati[
            np.argmin(((pixel[:, None] - tavolozza[candidati][None]) ** 2).sum(2), 1)
        ]
    # riscrittura dell'APNG: stessi blocchi, tavolozza nuova, dati dei fotogrammi nuovi
    blocchi = blocchi_png(percorso.read_bytes())
    risultato = [b"\x89PNG\r\n\x1a\n"]
    numero = 0
    for tipo, dati in blocchi:
        if tipo == b"PLTE":
            voci = max(len(dati) // 3, max(liberi[:k], default=0) + 1)
            dati = np.uint8(tavolozza[:voci]).tobytes()
        elif tipo == b"tRNS":
            alfa = bytearray(dati)
            for i in liberi[:k]:
                if i < len(alfa):
                    alfa[i] = 255
            dati = bytes(alfa)
        elif tipo == b"IDAT":
            dati = righe_png(fotogrammi[numero])
            numero += 1
        elif tipo == b"fdAT":
            dati = dati[:4] + righe_png(fotogrammi[numero])
            numero += 1
        risultato.append(blocco_png(tipo, dati))
    assert numero == len(fotogrammi)
    percorso.write_bytes(b"".join(risultato))
    return [
        ("fotogrammi", len(fotogrammi)),
        ("colori nuovi", k, "spazi liberi", len(liberi)),
    ]


def main(vecchie: Path) -> None:
    for percorso in COLLAGE:
        print(percorso, collage(percorso, vecchie))
    for percorso in ICONE:
        print(percorso, icona(percorso, vecchie))


if __name__ == "__main__":
    argomenti = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    argomenti.add_argument(
        "vecchie", type=Path, help="cartella con le sorgenti di prima"
    )
    main(argomenti.parse_args().vecchie)
