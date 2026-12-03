"""Ricolora il LED delle gif dell'intestazione (10.3.5): bianco -> verde, grigio -> viola.

Il LED nuovo nasce dal LED giallo della gif con la stessa animazione (stessi fotogrammi, stessi
tempi): la sua tinta ruota da quella del giallo (53°) a quella nuova e la saturazione scende da
quella del giallo (0,51) a 0,42, dentro la fascia degli altri LED (giallo 0,51, rosso 0,40,
azzurro 0,32). Cambia solo il riquadro del LED (``RIQUADRO``, corpo della VMC, senza flussi) e,
dentro il riquadro, solo dove la gif gialla è diversa da quella di partenza (LED e alone): il
resto del fotogramma resta quello di prima.

- ferma_normale (bianco, respiro) <- ferma_allerta_lenta, verde 82° (il verde del flusso);
- normale_* (bianco, in funzione) <- allerta_*, verde 82°;
- ferma_off_line (grigio, lampeggio) <- ferma_allerta, viola 275°.

Le gif senza perdita (ferma_*) restano senza perdita: fotogrammi decodificati identici. Le gif
con perdita (normale_*) tengono riquadri, tempi e modi dei fotogrammi di prima (montaggio
RIFF/ANMF a mano); ogni fotogramma è ricompresso a qualità 90 con l'alfa senza perdita.

Uso (dalla radice del repository):

    python -I strumenti/intestazione/ricolora_led.py immagini/Intestazione [--prova]

Con ``--prova`` scrive le gif nuove accanto (``*.nuova.webp``) invece di sovrascriverle. Una
gif già ricolorata (LED già della tinta nuova) non si ricolora una seconda volta.
"""

from __future__ import annotations

import argparse
import io
from pathlib import Path

import numpy as np
from PIL import Image

RIQUADRO = (640, 292, 880, 404)
"""x0, y0, x1, y1 del LED e del suo alone nel fotogramma 1520x540 (dentro il corpo liscio della
VMC: la riga orizzontale è a y 228, il bordo in basso a y 420)."""
RACCORDO = 16
"""Pixel dal bordo del riquadro in cui il ricolorato sfuma fino a zero: sul bordo resta il
fotogramma di prima, senza scalini."""
TINTA_GIALLO = 53.0
SATURAZIONE_GIALLO = 0.51
SATURAZIONE = 0.42
VERDE = 82.0
VIOLA = 275.0
SOGLIA = 4.0
"""Differenza (0-255) fra gif gialla e gif di partenza sotto cui il pixel resta quello di prima."""
PIENO = 12.0
"""Differenza da cui il pixel è tutto quello ricolorato (in mezzo una miscela)."""
QUALITA = 90
ANELLO = 8
"""Pixel subito fuori dal riquadro in cui la gif gialla deve essere uguale a quella di partenza."""

LAVORI = (
    ("ferma_normale.webp", "ferma_allerta_lenta.webp", VERDE),
    ("normale_iperventilazione.webp", "allerta_iperventilazione.webp", VERDE),
    ("normale_velocita_1_notturna.webp", "allerta_velocita_1_notturna.webp", VERDE),
    ("normale_velocita_2.webp", "allerta_velocita_2.webp", VERDE),
    ("normale_velocita_3_free.webp", "allerta_velocita_3_free.webp", VERDE),
    ("normale_velocita_4.webp", "allerta_velocita_4.webp", VERDE),
    ("ferma_off_line.webp", "ferma_allerta.webp", VIOLA),
)


# --- colori ----------------------------------------------------------------------------------


def rgb_hsv(a: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    a = a.astype(np.float64) / 255.0
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    mx, mn = a.max(-1), a.min(-1)
    d = mx - mn
    m = d > 1e-9
    dd = np.where(m, d, 1.0)
    h = np.where(
        r == mx, (g - b) / dd, np.where(g == mx, 2.0 + (b - r) / dd, 4.0 + (r - g) / dd)
    )
    h = np.where(m, (h / 6.0) % 1.0, 0.0)
    s = np.where(mx > 0, d / np.where(mx > 0, mx, 1.0), 0.0)
    return h, s, mx


def hsv_rgb(h: np.ndarray, s: np.ndarray, v: np.ndarray) -> np.ndarray:
    i = np.floor(h * 6).astype(int) % 6
    f = h * 6 - np.floor(h * 6)
    p, q, t = v * (1 - s), v * (1 - s * f), v * (1 - s * (1 - f))
    r = np.choose(i, [v, q, p, p, t, v])
    g = np.choose(i, [t, v, v, q, p, p])
    b = np.choose(i, [p, p, t, v, v, q])
    return np.stack([r, g, b], -1) * 255.0


def ricolora(base: np.ndarray, gialla: np.ndarray, tinta: float) -> np.ndarray:
    """Il fotogramma ``base`` (RGBA) col LED della ``gialla`` (stesso fotogramma) nella tinta nuova."""
    x0, y0, x1, y1 = RIQUADRO
    out = base.copy()
    b = base[y0:y1, x0:x1, :3].astype(np.float64)
    g = gialla[y0:y1, x0:x1, :3]
    h, s, v = rgb_hsv(g)
    nuovo = hsv_rgb(
        (h + (tinta - TINTA_GIALLO) / 360.0) % 1.0,
        np.clip(s * (SATURAZIONE / SATURAZIONE_GIALLO), 0.0, 1.0),
        v,
    )
    diff = np.abs(g.astype(np.float64) - b).max(-1)
    alto, largo = diff.shape
    yy, xx = np.mgrid[0:alto, 0:largo]
    dal_bordo = np.minimum.reduce([yy, xx, alto - 1 - yy, largo - 1 - xx]).astype(np.float64)
    raccordo = np.clip(dal_bordo / RACCORDO, 0.0, 1.0)
    peso = (np.clip((diff - SOGLIA) / (PIENO - SOGLIA), 0.0, 1.0) * raccordo)[..., None]
    out[y0:y1, x0:x1, :3] = np.rint(b * (1 - peso) + nuovo * peso).clip(0, 255).astype(np.uint8)
    return out


# --- WebP -------------------------------------------------------------------------------------


def blocchi(d: bytes, inizio: int = 12, fine: int | None = None):
    i, fine = inizio, len(d) if fine is None else fine
    while i < fine:
        tag, n = d[i : i + 4], int.from_bytes(d[i + 4 : i + 8], "little")
        yield tag, i + 8, n
        i += 8 + n + (n & 1)


def blocco(tag: bytes, dati: bytes) -> bytes:
    return tag + len(dati).to_bytes(4, "little") + dati + (b"\0" if len(dati) & 1 else b"")


def fotogrammi_anmf(d: bytes) -> list[tuple[int, int, int, int, int, int]]:
    """x, y, larghezza, altezza, durata (ms), modi dei fotogrammi ANMF."""
    out = []
    for tag, o, n in blocchi(d):
        if tag == b"ANMF":
            campo = d[o : o + 16]

            def le(a: int, b: int, campo: bytes = campo) -> int:
                return int.from_bytes(campo[a:b], "little")

            out.append(
                (le(0, 3) * 2, le(3, 6) * 2, le(6, 9) + 1, le(9, 12) + 1, le(12, 15), campo[15])
            )
    return out


def dentro_anmf(d: bytes) -> set[bytes]:
    """I tipi dei blocchi dentro i fotogrammi (VP8L senza perdita, VP8 e ALPH con perdita)."""
    tipi: set[bytes] = set()
    for tag, o, n in blocchi(d):
        if tag == b"ANMF":
            tipi |= {t for t, *_ in blocchi(d, o + 16, o + n)}
    return tipi


def sequenza(fotogrammi: list[np.ndarray], durate: list[int]) -> list[tuple[bytes, int]]:
    """Fotogrammi uguali di seguito uniti (somma dei tempi): così si confrontano due gif
    anche se il codificatore ha unito due fotogrammi identici."""
    out: list[tuple[bytes, int]] = []
    for f, t in zip(fotogrammi, durate, strict=True):
        g = f.copy()
        g[g[..., 3] == 0] = 0
        firma = g.tobytes()
        if out and out[-1][0] == firma:
            out[-1] = (firma, out[-1][1] + t)
        else:
            out.append((firma, t))
    return out


def tela_e_ciclo(d: bytes) -> tuple[bytes, bytes]:
    vp8x = anim = b""
    for tag, o, n in blocchi(d):
        if tag == b"VP8X":
            vp8x = d[o : o + n]
        elif tag == b"ANIM":
            anim = d[o : o + n]
    return vp8x, anim


def decodifica(percorso: Path) -> list[np.ndarray]:
    im = Image.open(percorso)
    out = []
    for i in range(im.n_frames):
        im.seek(i)
        out.append(np.array(im.convert("RGBA")))
    return out


def scrivi_senza_perdita(fotogrammi: list[np.ndarray], durate: list[int]) -> bytes:
    buf = io.BytesIO()
    imm = [Image.fromarray(f, "RGBA") for f in fotogrammi]
    imm[0].save(
        buf, "WEBP", save_all=True, append_images=imm[1:], duration=durate, loop=0,
        lossless=True, quality=100, method=6, background=(0, 0, 0, 0),
    )
    return buf.getvalue()


def scrivi_con_perdita(fotogrammi: list[np.ndarray], originale: bytes) -> bytes:
    """Stessi riquadri, tempi e modi dei fotogrammi originali; ogni riquadro a qualità QUALITA."""
    vp8x, anim = tela_e_ciclo(originale)
    corpo = blocco(b"VP8X", vp8x) + blocco(b"ANIM", anim)
    for (x, y, w, h, durata, modi), f in zip(fotogrammi_anmf(originale), fotogrammi, strict=True):
        buf = io.BytesIO()
        Image.fromarray(f[y : y + h, x : x + w], "RGBA").save(
            buf, "WEBP", quality=QUALITA, method=6, alpha_quality=100
        )
        fermo = buf.getvalue()
        dentro = b"".join(
            blocco(tag, fermo[o : o + n]) for tag, o, n in blocchi(fermo) if tag in (b"ALPH", b"VP8 ")
        )
        testa = (
            (x // 2).to_bytes(3, "little") + (y // 2).to_bytes(3, "little")
            + (w - 1).to_bytes(3, "little") + (h - 1).to_bytes(3, "little")
            + durata.to_bytes(3, "little") + bytes([modi])
        )
        corpo += blocco(b"ANMF", testa + dentro)
    return b"RIFF" + (len(corpo) + 4).to_bytes(4, "little") + b"WEBP" + corpo


def psnr(a: np.ndarray, b: np.ndarray, maschera: np.ndarray | None = None) -> float:
    d = (a[..., :3].astype(np.float64) - b[..., :3].astype(np.float64)) ** 2
    d = d[maschera] if maschera is not None else d
    mse = float(d.mean()) if d.size else 0.0
    return float("inf") if mse == 0 else 10 * np.log10(255.0**2 / mse)


def lavora(cartella: Path, nome: str, gialla: str, tinta: float, prova: bool) -> str:
    originale = (cartella / nome).read_bytes()
    base, gial = decodifica(cartella / nome), decodifica(cartella / gialla)
    tempi_b = [f[4] for f in fotogrammi_anmf(originale)]
    tempi_g = [f[4] for f in fotogrammi_anmf((cartella / gialla).read_bytes())]
    if len(base) != len(gial) or tempi_b != tempi_g:
        raise SystemExit(f"{nome}: fotogrammi o tempi diversi da {gialla}")
    if gia_ricolorata(base, tinta):
        raise SystemExit(f"{nome}: il LED ha già la tinta {tinta:.0f}° (gif già ricolorata)")
    x0, y0, x1, y1 = RIQUADRO
    # l'alone del LED giallo deve restare dentro il riquadro: subito fuori (ANELLO px) la gif
    # gialla e quella di partenza sono uguali, a parte il rumore della compressione (< PIENO)
    anello = np.zeros(base[0].shape[:2], bool)
    anello[y0 - ANELLO : y1 + ANELLO, x0 - ANELLO : x1 + ANELLO] = True
    anello[y0:y1, x0:x1] = False
    for b, g in zip(base, gial, strict=True):
        if np.abs(b[..., :3].astype(int) - g[..., :3].astype(int)).max(-1)[anello].max() >= PIENO:
            raise SystemExit(f"{nome}: l'alone del LED giallo esce dal riquadro")
    nuovi = [ricolora(b, g, tinta) for b, g in zip(base, gial, strict=True)]
    senza_perdita = b"VP8L" in dentro_anmf(originale)
    dati = scrivi_senza_perdita(nuovi, tempi_b) if senza_perdita else scrivi_con_perdita(nuovi, originale)
    uscita = cartella / (nome.replace(".webp", ".nuova.webp") if prova else nome)
    uscita.write_bytes(dati)
    # verifica: si rilegge il file scritto
    letti = decodifica(uscita)
    tempi_l = [f[4] for f in fotogrammi_anmf(dati)]
    fuori = np.ones(base[0].shape[:2], bool)
    fuori[y0:y1, x0:x1] = False
    if senza_perdita:
        if sequenza(letti, tempi_l) != sequenza(nuovi, tempi_b):
            raise SystemExit(f"{nome}: la gif senza perdita non torna identica")
        peggiore = fuori_p = float("inf")
        if sum(tempi_l) != sum(tempi_b):
            raise SystemExit(f"{nome}: durata diversa")
    else:
        if len(letti) != len(nuovi) or tempi_l != tempi_b:
            raise SystemExit(f"{nome}: fotogrammi o tempi cambiati")
        peggiore = min(psnr(l, n, n[..., 3] > 0) for l, n in zip(letti, nuovi, strict=True))
        fuori_p = min(psnr(l, b, fuori & (b[..., 3] > 0)) for l, b in zip(letti, base, strict=True))
        alfa = all(np.array_equal(l[..., 3], n[..., 3]) for l, n in zip(letti, nuovi, strict=True))
        if not (alfa and peggiore >= 40 and fuori_p >= 40):
            raise SystemExit(f"{nome}: qualità sotto 40 dB ({peggiore:.1f} / {fuori_p:.1f}) o alfa diversa")
    return (
        f"{nome}: {len(nuovi)} fotogrammi, {'senza perdita' if senza_perdita else f'qualità {QUALITA}'}, "
        f"{len(originale)} -> {len(dati)} byte, PSNR min {peggiore:.1f} dB, fuori dal LED {fuori_p:.1f} dB"
    )


def gia_ricolorata(base: list[np.ndarray], tinta: float) -> bool:
    """True se nel riquadro del LED c'è già un LED acceso (saturazione oltre 0,25) della tinta
    nuova, entro 10° (il LED bianco e quello grigio di prima non sono saturi)."""
    x0, y0, x1, y1 = RIQUADRO
    for fotogramma in base:
        h, s, v = rgb_hsv(fotogramma[y0:y1, x0:x1, :3])
        accesi = (s > 0.25) & (v > 0.75)
        if accesi.sum() >= 20:
            angoli = np.radians(h[accesi] * 360)
            media = np.degrees(np.arctan2(np.sin(angoli).mean(), np.cos(angoli).mean())) % 360
            if abs((media - tinta + 180) % 360 - 180) <= 10:
                return True
    return False


def main() -> None:
    argomenti = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    argomenti.add_argument("cartella", nargs="?", default="immagini/Intestazione", type=Path)
    argomenti.add_argument("--prova", action="store_true", help="scrive *.nuova.webp accanto")
    scelte = argomenti.parse_args()
    for nome, gialla, tinta in LAVORI:
        print(lavora(scelte.cartella, nome, gialla, tinta, scelte.prova), flush=True)


if __name__ == "__main__":
    main()
