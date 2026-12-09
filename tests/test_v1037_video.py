"""10.3.7: video di presentazione v12 (Video/: i 2 mp4 e le 2 anteprime webp, stessi nomi).

Correzioni scelte dal proprietario dopo l'audit della 10.3.5:
- le schermate della scheda nella slide 3 (14-21 s) e nella slide 15 (98-105 s) avevano ancora il
  LED bianco della gif di intestazione: ora è verde come nelle gif della 10.3.5 (tinta 82°);
- legenda del giallo della slide 11: «Giallo · Congelamento, Δ Temp., P. di Rugiada o Free» /
  «Yellow · freezing, Δ Temp., dew point or Free» (prima senza il Free);
- testo sulle linee del flusso dell'aria: in inglese, slide 6, la «s» di «keeps» e in italiano,
  slide 10, «black-out.» cadevano sulle linee dell'intestazione: ora vanno a capo prima.
Aggiunte del proprietario del 04-12:
- nelle 7 slide delle Allerte la riga della lampadina è «Associa una lampadina o un gruppo · …» /
  «Link a bulb or a group · …» (prima «Lampadina · …» / «Bulb · …»), su una riga, dentro il fotogramma;
- slide 11 (02 · Segnale Luminoso): sottotitolo nuovo su 3 righe e viola «… o comando non eseguito» /
  «… or command not executed», senza toccare la scheda Opzioni.

Controlli: sulle anteprime webp (lette con Pillow) il LED, la legenda, il sottotitolo, la riga della
lampadina e il testo; durata 121 s e meno di 5 MB; negli mp4 (blocchi MP4, senza decodificare)
121,000 s, 3630 fotogrammi 1920x1080 a 30 fps e la stessa musica della v11 (traccia copiata); le
impronte dei 4 file; il «?v=» dell'anteprima nella scheda nativa e nei due README."""

from __future__ import annotations

import colorsys
import hashlib
import json
import re
import struct
from pathlib import Path

import numpy as np
from PIL import Image

from tests.versioni import almeno

RADICE = Path(__file__).resolve().parents[1]
VIDEO = RADICE / "Video"

# 10.3.11: i 4 file sono quelli del video v13 (correzioni dell'audit della 10.3.9: slide 9, 12 e
# 15, vedi tests/test_v10311_video.py); fuori da quelle slide il v13 è il v12 (stessi byte negli
# mp4 e nelle anteprime), quindi le altre prove di questo file valgono anche per il v13
IMPRONTE = {
    "VMC_MASTER_promo_IT.mp4": "38eb99fcb65d84035e083a062d4068ea71a09655af1e8c59ef49703979540b87",
    "VMC_MASTER_promo_EN.mp4": "793be026b5fc60db8030865632ec7925b025694cf9ab6bec62c9b5880eeccaca",
    "anteprima_scene_IT.webp": "4d8d7bfae98eebb35dd99dc2abfc43eb62d1ad01920eaadd30fe02b245fcecd5",
    "anteprima_scene_EN.webp": "d47506fd1bddd513089489936511f46295c8cfbf61740f9070254c1afa926e8f",
}
# SHA-256 dei campioni della traccia audio: la musica della v10/v11, copiata senza ricodifica
MUSICA = "f4431c17a67862307591c74caf80664edf7f5ab41f5009fbacd6cef03c9196fa"
ANTEPRIMA_V = "20261208"  # 10.3.11: video v13 (10.3.7, v12: «20261204»)

VERDE = 82  # tinta del LED verde della gif (e del flusso dell'aria pulita)
# riquadri nell'anteprima 1024x576 (il video 1920x1080 ridotto): LED della schermata della scheda
# nella slide 3 (17,5 s) e nella slide 15 (101,0 s; fotogrammi tenuti: scheda ferma) e LED disegnato
# della slide 1 (3,5 s). Nelle due schermate il LED è alto 2 pixel: il fotogramma tenuto ha sopra
# un rettangolo senza perdita (il VP8, con il colore a metà risoluzione, lo scolorirebbe)
LED = {3.5: (480, 216, 539, 235), 17.5: (768, 110, 805, 132), 101.0: (36, 184, 60, 197)}
# slide 11 a 75,0 s (riga del giallo accesa): il pallino viola della legenda (l'unico viola della
# slide) dà la riga del viola e, 34 pixel più su, quella del giallo. Lunghezza minima del testo dal
# bordo sinistro del pallino (v11: giallo 379 / 320, viola 296 / 254 pixel) e bordo sinistro della
# scheda Opzioni (x 696 all'altezza del giallo; il viola è all'altezza del suo angolo in basso): il
# testo deve finire almeno 20 pixel prima. v12: giallo 423 / 364, viola 491 / 460 pixel; il giallo
# finisce a x 571 / 512, il viola a x 639 / 608
VIOLA = (150, 40, 240)
LUNGHEZZE = {"IT": {"giallo": 405, "viola": 450}, "EN": {"giallo": 345, "viola": 420}}
SCHEDA_X = 696
# riga della lampadina a metà delle 7 slide delle Allerte: fascia del testo nell'anteprima (y) e
# larghezza minima del testo (v12: la più corta 397 / 276 pixel; le righe «Lampadina · …» /
# «Bulb · …» della v11 erano larghe al massimo 306 / 189 pixel, e più in alto)
LAMPADINA_T = (24.5, 31.5, 38.5, 45.5, 52.5, 59.5, 66.5)
LAMPADINA_Y = (406, 429)
LAMPADINA_LARGA = {"IT": 360, "EN": 250}
# dove cadevano la «s» di «keeps» (EN, 38,5 s) e «black-out.» (IT, 68,5 s) sulle linee del flusso
SULLE_LINEE = {"EN": (38.5, (480, 275, 520, 299)), "IT": (68.5, (464, 275, 507, 299))}


def _durate(percorso: Path) -> list[int]:
    """Durate (ms) dei fotogrammi dell'animazione, dai blocchi ANMF."""
    dati = percorso.read_bytes()
    i, out = 12, []
    while i < len(dati):
        tipo, n = dati[i : i + 4], int.from_bytes(dati[i + 4 : i + 8], "little")
        if tipo == b"ANMF":
            out.append(int.from_bytes(dati[i + 20 : i + 23], "little"))
        i += 8 + n + (n & 1)
    return out


def _fotogrammi(percorso: Path, tempi) -> dict[float, np.ndarray]:
    """Il fotogramma mostrato a ogni tempo (secondi), composto da Pillow (letti in ordine)."""
    durate = _durate(percorso)
    im = Image.open(percorso)
    out, inizio, i = {}, 0, 0
    for t in sorted(tempi):
        while inizio + durate[i] <= t * 1000:
            inizio += durate[i]
            i += 1
        im.seek(i)
        out[t] = np.asarray(im.convert("RGB")).copy()
    return out


def _led(rgb: np.ndarray, riquadro) -> tuple[float, float]:
    """Tinta media e saturazione media dei 15 pixel accesi (valore oltre 0,75) più saturi."""
    x0, y0, x1, y1 = riquadro
    p = rgb[y0:y1, x0:x1].reshape(-1, 3).astype(float) / 255
    hsv = np.array([colorsys.rgb_to_hsv(*q) for q in p.tolist()])
    accesi = hsv[hsv[:, 2] > 0.75]
    primi = accesi[np.argsort(-accesi[:, 1])[:15]]
    angoli = np.radians(primi[:, 0] * 360)
    tinta = float(np.degrees(np.arctan2(np.sin(angoli).mean(), np.cos(angoli).mean())) % 360)
    return tinta, float(primi[:, 1].mean())


def _distanza(a: float, b: float) -> float:
    return abs((a - b + 180) % 360 - 180)


def _scuri(rgb: np.ndarray, riquadro, soglia: int) -> tuple[int, int | None]:
    """Pixel di testo scuro (max(R, G, B) sotto la soglia) e x dell'ultimo."""
    x0, y0, x1, y1 = riquadro
    m = rgb[y0:y1, x0:x1].astype(int).max(2) < soglia
    colonne = np.nonzero(m.any(0))[0]
    return int(m.sum()), (int(colonne.max()) + x0 if len(colonne) else None)


def _pallino(rgb: np.ndarray, colore) -> tuple[int, int, int, int] | None:
    """Riquadro dei pixel del colore dato nella colonna della legenda della slide 11."""
    x0, y0 = 106, 320
    m = np.abs(rgb[y0:544, x0:256].astype(int) - np.array(colore)).max(2) < 45
    if m.sum() < 9:
        return None
    ys, xs = np.nonzero(m)
    return int(xs.min()) + x0, int(ys.min()) + y0, int(xs.max()) + x0, int(ys.max()) + y0


def _fine_testo(rgb: np.ndarray, x0: int, yc: int, soglia: int) -> int | None:
    """Ultimo pixel di testo (max(R, G, B) sotto la soglia) nella fascia yc±8 da x0, fermandosi a
    21 colonne vuote (oltre c'è la scheda)."""
    colonne = (rgb[yc - 8 : yc + 8, x0:].astype(int).max(2) < soglia).any(0)
    ultimo = None
    for i, c in enumerate(colonne):
        if c:
            ultimo = i
        elif ultimo is not None and i - ultimo > 21:
            break
    return None if ultimo is None else ultimo + x0


def _righe_di_testo(rgb: np.ndarray, y0: int, y1: int) -> int:
    """Righe di testo grigio (fasce alte almeno 5 pixel) fra y0 e y1, x 53-613."""
    righe = (rgb[y0:y1, 53:613].astype(int).max(2) < 150).sum(1) >= 2
    n, i = 0, 0
    while i < len(righe):
        if righe[i]:
            j = i
            while j + 1 < len(righe) and righe[j + 1]:
                j += 1
            n += j - i + 1 >= 5
            i = j + 1
        else:
            i += 1
    return n


# ------------------------------------------------------------------ mp4: blocchi ISO BMFF
def _blocchi(dati: bytes, inizio: int, fine: int):
    i = inizio
    while i + 8 <= fine:
        n, tipo = struct.unpack(">I4s", dati[i : i + 8])
        testa = 8
        if n == 1:
            n, testa = struct.unpack(">Q", dati[i + 8 : i + 16])[0], 16
        elif n == 0:
            n = fine - i
        yield tipo, i + testa, i + n
        i += n


def _figlio(dati: bytes, inizio: int, fine: int, tipo: bytes) -> tuple[int, int]:
    return next((a, b) for t, a, b in _blocchi(dati, inizio, fine) if t == tipo)


def _scala_durata(dati: bytes, a: int) -> tuple[int, int]:
    """Scala dei tempi e durata di un mvhd o mdhd che comincia in ``a``."""
    if dati[a] == 1:
        return struct.unpack(">IQ", dati[a + 20 : a + 32])
    return struct.unpack(">II", dati[a + 12 : a + 20])


def _tabella(dati: bytes, blocco: tuple[int, int], formato: str) -> list[tuple]:
    n = struct.unpack(">I", dati[blocco[0] + 4 : blocco[0] + 8])[0]
    passo = struct.calcsize(">" + formato)
    return [
        struct.unpack(">" + formato, dati[blocco[0] + 8 + passo * k : blocco[0] + 8 + passo * (k + 1)])
        for k in range(n)
    ]


def _mp4(percorso: Path) -> dict:
    """Durata del filmato e, per traccia (vide, soun): lato, durata, passi dei tempi, numero dei
    campioni e SHA-256 dei loro byte (in ordine, da stco, stsc e stsz)."""
    dati = percorso.read_bytes()
    moov = _figlio(dati, 0, len(dati), b"moov")
    scala, durata = _scala_durata(dati, _figlio(dati, *moov, b"mvhd")[0])
    out = {"durata": durata / scala}
    for tipo, a, b in _blocchi(dati, *moov):
        if tipo != b"trak":
            continue
        tkhd = _figlio(dati, a, b, b"tkhd")
        larghezza, altezza = struct.unpack(">II", dati[tkhd[1] - 8 : tkhd[1]])
        mdia = _figlio(dati, a, b, b"mdia")
        scala, durata = _scala_durata(dati, _figlio(dati, *mdia, b"mdhd")[0])
        hdlr = _figlio(dati, *mdia, b"hdlr")[0]
        gestore = dati[hdlr + 8 : hdlr + 12]
        stbl = _figlio(dati, *_figlio(dati, *mdia, b"minf"), b"stbl")
        stsz = _figlio(dati, *stbl, b"stsz")
        unica, n = struct.unpack(">II", dati[stsz[0] + 4 : stsz[0] + 12])
        misure = [unica] * n if unica else struct.unpack(f">{n}I", dati[stsz[0] + 12 : stsz[0] + 12 + 4 * n])
        regole = _tabella(dati, _figlio(dati, *stbl, b"stsc"), "III")
        posizioni = [p for (p,) in _tabella(dati, _figlio(dati, *stbl, b"stco"), "I")]
        impronta, k = hashlib.sha256(), 0
        for c, pos in enumerate(posizioni, start=1):
            for _ in range(next(r[1] for r in reversed(regole) if r[0] <= c)):
                impronta.update(dati[pos : pos + misure[k]])
                pos += misure[k]
                k += 1
        out[gestore.decode()] = {
            "lato": (larghezza >> 16, altezza >> 16),
            "durata": durata / scala,
            "passi": {d / scala for _, d in _tabella(dati, _figlio(dati, *stbl, b"stts"), "II")},
            "campioni": n,
            "letti": k,
            "impronta": impronta.hexdigest(),
        }
    return out


# ------------------------------------------------------------------ prove
def test_impronte_del_video() -> None:
    """I 4 file sono esattamente quelli della v13 (10.3.11; prima quelli della v12)."""
    impronte = {n: hashlib.sha256((VIDEO / n).read_bytes()).hexdigest() for n in IMPRONTE}
    assert impronte == IMPRONTE


def test_led_verde_nelle_schermate_dell_anteprima() -> None:
    """Nelle due anteprime il LED delle schermate della scheda (slide 3 e slide 15) è verde come il
    LED disegnato della slide 1 (con il LED bianco di prima la saturazione era sotto 0,1)."""
    misure = {}
    for lingua in ("IT", "EN"):
        fotogrammi = _fotogrammi(VIDEO / f"anteprima_scene_{lingua}.webp", LED)
        for t, riquadro in LED.items():
            misure[(lingua, t)] = _led(fotogrammi[t], riquadro)
    sbagliati = {
        k: (round(tinta, 1), round(saturazione, 3))
        for k, (tinta, saturazione) in misure.items()
        if _distanza(tinta, VERDE) > 6 or saturazione < 0.25
    }
    assert sbagliati == {}


def test_legenda_del_giallo_col_free_e_del_viola() -> None:
    """Slide 11, riga del giallo accesa (75,0 s): il testo del giallo continua dopo «P. di Rugiada» /
    «dew point» di prima (con «o Free» / «or Free»), quello del viola dopo «VMC OFF-Line» / «unit
    OFF-Line» (con «o comando non eseguito» / «or command not executed»); tutti e due finiscono
    prima della scheda Opzioni."""
    misure = {}
    for lingua in ("IT", "EN"):
        rgb = _fotogrammi(VIDEO / f"anteprima_scene_{lingua}.webp", [75.0])[75.0]
        p = _pallino(rgb, VIOLA)
        assert p is not None, lingua
        yv = (p[1] + p[3]) // 2
        for nome, yc, soglia in (("giallo", yv - 34, 110), ("viola", yv, 140)):
            fine = _fine_testo(rgb, p[2] + 2, yc, soglia)
            misure[(lingua, nome)] = (None if fine is None else fine - p[0], fine)
    sbagliate = {
        k: v
        for k, v in misure.items()
        if v[0] is None or v[0] < LUNGHEZZE[k[0]][k[1]] or v[1] > SCHEDA_X - 20
    }
    assert sbagliate == {}


def test_sottotitolo_del_segnale_luminoso_su_tre_righe() -> None:
    """Slide 11 (75,0 s): il sottotitolo nuovo («Lo stato della VMC, a colpo d'occhio: …» / «The
    unit's state at a glance: …») è su 3 righe fra il titolo e la legenda (prima 2)."""
    for lingua in ("IT", "EN"):
        rgb = _fotogrammi(VIDEO / f"anteprima_scene_{lingua}.webp", [75.0])[75.0]
        p = _pallino(rgb, VIOLA)
        assert p is not None, lingua
        sopra_la_legenda = (p[1] + p[3]) // 2 - 4 * 34 - 16
        assert _righe_di_testo(rgb, 213, sopra_la_legenda) == 3, lingua


def test_riga_della_lampadina_nelle_allerte() -> None:
    """A metà di ognuna delle 7 slide delle Allerte la riga «Associa una lampadina o un gruppo · …» /
    «Link a bulb or a group · …» c'è, nella sua fascia sotto la riga del LED, è lunga almeno quanto
    la più corta, sta su una riga sola (niente testo nella fascia sotto) e finisce dentro il
    fotogramma con almeno 10 pixel di margine."""
    y0, y1 = LAMPADINA_Y
    X0 = 450  # a destra del testo della colonna di sinistra, a sinistra dell'icona della riga
    sbagliate = {}
    for lingua in ("IT", "EN"):
        fotogrammi = _fotogrammi(VIDEO / f"anteprima_scene_{lingua}.webp", LAMPADINA_T)
        for t, rgb in fotogrammi.items():
            m = rgb[y0:y1, X0:].astype(int).max(2) < 110
            colonne = np.nonzero(m.any(0))[0]
            sotto = int((rgb[y1 + 2 : y1 + 24, X0:].astype(int).max(2) < 110).sum())
            if not len(colonne):
                sbagliate[(lingua, t)] = "nessun testo"
                continue
            larga, margine = int(colonne.max() - colonne.min()), rgb.shape[1] - 1 - (int(colonne.max()) + X0)
            if larga < LAMPADINA_LARGA[lingua] or margine < 10 or sotto:
                sbagliate[(lingua, t)] = (larga, margine, sotto)
    assert sbagliate == {}


def test_testo_fuori_dalle_linee_del_flusso() -> None:
    """EN slide 6 (38,5 s) e IT slide 10 fase 2 (68,5 s): nessun pixel di testo dove la «s» di
    «keeps» e «black-out.» cadevano sulle linee dell'intestazione."""
    for lingua, (t, riquadro) in SULLE_LINEE.items():
        rgb = _fotogrammi(VIDEO / f"anteprima_scene_{lingua}.webp", [t])[t]
        assert _scuri(rgb, riquadro, 80)[0] == 0, lingua


def test_anteprima_dura_come_il_video() -> None:
    """Le anteprime durano 121 s come il video (17 slide: 16 da 7 s e l'ultima da 9 s), 1024x576,
    ripetute all'infinito, sotto i 5 MB (limite delle immagini di GitHub)."""
    for lingua in ("IT", "EN"):
        percorso = VIDEO / f"anteprima_scene_{lingua}.webp"
        im = Image.open(percorso)
        assert im.size == (1024, 576) and im.info["loop"] == 0
        assert sum(_durate(percorso)) == 121000
        assert percorso.stat().st_size < 5_000_000


def test_mp4_121_secondi_3630_fotogrammi_stessa_musica() -> None:
    """Gli mp4: 121,000 s, 3630 fotogrammi 1920x1080 a 30 fps; la musica è la traccia AAC della
    v10/v11 copiata senza ricodifica (gli stessi byte in italiano e in inglese)."""
    for lingua in ("IT", "EN"):
        m = _mp4(VIDEO / f"VMC_MASTER_promo_{lingua}.mp4")
        assert m["durata"] == 121.0
        video, musica = m["vide"], m["soun"]
        assert video["lato"] == (1920, 1080) and video["durata"] == 121.0
        assert video["campioni"] == video["letti"] == 3630 and video["passi"] == {1 / 30}
        assert musica["campioni"] == musica["letti"] == 5673
        assert musica["impronta"] == MUSICA


def test_v_dell_anteprima() -> None:
    """L'anteprima nuova ha «?v=20261208» (10.3.11, video v13; v12: «20261204») nella scheda
    nativa e nei due README (il browser non mostra quella di prima dalla sua cache); la scheda
    della beta resta com'era."""
    scheda = (RADICE / "custom_components/vmc_master/nativa/scheda_nativa.txt").read_text(encoding="utf-8")
    assert re.findall(r"anteprima_scene_(IT|EN)\.webp\?v=(\w+)", scheda) == [("IT", ANTEPRIMA_V)]
    for readme in ("README.md", ".github/README.md"):
        testo = (RADICE / readme).read_text(encoding="utf-8")
        assert re.findall(r"anteprima_scene_(IT|EN)\.webp\?v=(\w+)", testo) == [
            ("IT", ANTEPRIMA_V),
            ("EN", ANTEPRIMA_V),
        ]
    beta = (
        RADICE / "custom_components/vmc_master/package/vmc_master_scheda_manuale_interfaccia.txt"
    ).read_text(encoding="utf-8")
    assert re.findall(r"anteprima_scene_(IT|EN)\.webp\?v=(\w+)", beta) == [("IT", "20261201")]


def test_versione_10_3_7() -> None:
    """Video v12, correzioni dell'audit della 10.3.5 e richieste del proprietario arrivano con
    l'aggiornamento: manifest dalla 10.3.7 in poi."""
    manifest = json.loads(
        (RADICE / "custom_components/vmc_master/manifest.json").read_text(
            encoding="utf-8"
        )
    )
    assert almeno(manifest["version"], "10.3.7")
