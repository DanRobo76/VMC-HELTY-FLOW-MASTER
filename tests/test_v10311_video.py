"""10.3.11: video di presentazione v13 (Video/: i 2 mp4 e le 2 anteprime webp, stessi nomi), correzioni
dell'audit della 10.3.9 (a5):
- A5-1, slide 12 «03 · Sensori e calcoli» (77-84 s): il riquadro «RISCHIO MUFFA: STATUS MEDIE» era quello
  di prima della 10.3.7 (tre medie «N / N giorni (completa)» e la frase su due righe), che la scheda non
  mostra più: dalla 10.3.7 il riquadro sparisce a 84 giorni e la riga delle 12 Settimane non scrive mai
  «(completa)». Ora è il riquadro della scheda nativa di oggi a 30 giorni: «28 / 28 giorni (completa)»,
  «30 / 56 giorni», «30 / 84 giorni» e la frase di oggi su tre righe («… Quando sono complete tutte e tre
  questo riquadro sparisce. Vedere Pannello Informazioni, voce 19.»).
- slide 15 «Tutto in un'unica scheda» (98-105 s): il Pannello Informazioni era quello della beta
  («v.9.0.0b45», indice di 22 voci); ora è quello della scheda nativa di oggi («v.10.3.11», 23 voci,
  l'ultima «23 Segnale Luminoso»).
- N5, slide 9 (Umidità, 56-63 s): «LED azzurro · in funzione per Umidità» / «Light blue LED · running for
  humidity» (prima «LED blu» / «Blue LED»), come la lampadina, la legenda della slide 11 e il sensore.
- Il resto non cambia: negli mp4 i GOP (la v12 ha un fotogramma chiave ogni 300, cioè ogni 10 s) fuori da
  50-90 s e da 100-110 s sono gli stessi byte del v12; nelle anteprime i blocchi ANMF fuori da 56-70 s,
  76,9-84,3 s e 98-105,2 s sono gli stessi byte del v12. Durata, 3630 fotogrammi, musica, durate e peso
  delle anteprime, LED verde, legenda e riga della lampadina: tests/test_v1037_video.py.

Le misure sulle anteprime usano Pillow; quelle sui fotogrammi degli mp4 hanno bisogno di ffmpeg (senza, la
prova si salta). Sul video v12 (10.3.10) falliscono tutte e cinque."""

from __future__ import annotations

import hashlib
import io
import shutil
import struct
import subprocess
from pathlib import Path

import numpy as np
import pytest
from PIL import Image

from tests.test_v1037_video import _blocchi, _figlio, _fotogrammi, _tabella

RADICE = Path(__file__).resolve().parents[1]
VIDEO = RADICE / "Video"
LINGUE = ("IT", "EN")

# SHA-256 dei 13 GOP (12 da 300 fotogrammi e l'ultimo da 30) della traccia video del v12, unità NAL
# senza SPS/PPS (il v13 li ripete anche dentro il flusso, uguali a quelli dell'intestazione avcC)
GOP_V12 = {
    "IT": (
        "b6823a201790e9ba8fac22a357d1993f236232d2c7f876de14b55eb00a3a0cd9",
        "e6b84bccbae5f65fea6918ea711e7e26ed937c4894f5b66f952b28100574f34a",
        "f093ec2e224de377f454bc8bbbcbd31e42faa2bae474df249df884210dd81c90",
        "3ad8ebd2e699b48bf91d3b481c4c9ba0118c14556e4ddcbe9436b72358c18dee",
        "e381e90bffdfe006af34956285b192b0ae4f99eacb0d1baf6c8c49c6c2ed1835",
        "6d491cccf82e30f584da6ef6b784c91280b0ceedaeb0097a7eb90e2aae93db8f",
        "7cc93dd726acba04c279e917b656109f2e52ccdc2e8da9b3bc3cfccffe166e0e",
        "16b9102f11ac3cd1a03f0a43fe4c76cf3d4b156956185a4ff1b231002557fd9e",
        "07434c1878fb8bda2b46f03f1206af02f03623f415127b8954deee5076948454",
        "cd4492646bc2a67aeca0a049aa016c6a1bf6fc9c406e1cffc389f33165d46c00",
        "b7e0ef069bd183b19279a6b61a9d7cfb522bec2d71624d6b394601ba502015a9",
        "c15133974d2e00d72483903c095410f4e3d0a176a13d0359eb1b2b9dd8dce861",
        "9e78aeeb284f819eb44aa2d41dd5d4b05b4a5bbcbbac92683315bfd12ea87937",
    ),
    "EN": (
        "2fef337ed5511691b2f15fdd5d7b6edb25b638bd3750364762764e27f9e4f203",
        "44a6e07ccd8465a917e8c54e937fe114702af38f140cdeeeb0eccf4a67dbfbd9",
        "51257afdba5b4f66f16ca70c757160dc20c4a6c145a1cb9597f7b3b5ae3da3cc",
        "105627829a7dc8ad223790053cd497b01d175434f3f8b12f9038f8eddef03e3e",
        "40fb2376f34cbb8268afb9ca6239a30732434b0e35bd1b12ad66c9ae1c7fdcf3",
        "6752c189a25ae675d25ccb11139135cc2c30544c22691b3b124f6aea66ddf14d",
        "3738e58d5513767a7705c5711a8abdf5a57b633fd872fb9e5a0bade23912f85f",
        "35671f87ce16bef3ab5234f825061e8ac350a1a8c7234b1b185dd6c936387c15",
        "3cce6f3e0cc368d30f02c096b0fb7d9b9baede632c727ab51612bb3b00f85102",
        "adecfdafe6c12effa08aa2f81218d5f98efc6f42196b7791bc7d06ab303425c6",
        "4784d98acb8f843f7c3cdcf47a127723117d028f4f4bfce2e48a6718e8f25ccd",
        "c4cf0f5fca702b1f183daaa210d2a522d22d9428c73950b6031dc6917a3332c9",
        "30ea47b17789f129d1a9719cd197b35382817d9adff0991c574c7b2160bcbf47",
    ),
}
# GOP rifatti: 5-6 (50-70 s, slide 9), 7-8 (70-90 s, slide 12), 10 (100-110 s, slide 15)
GOP_RIFATTI = {5, 6, 7, 8, 10}
# anteprime: tratti rifatti (ms) e SHA-256 dei blocchi ANMF della v12 fuori e dentro i tratti
TRATTI_WEBP = ((56000, 70000), (76900, 84300), (98000, 105200))
WEBP_V12 = {
    "IT": (594, "2df9d86b7ba010df", "079f5a0a037fbc03"),
    "EN": (590, "05077202ab6edc7b", "d58f8b480df78406"),
}
# fotogramma 1024x576 (anteprima, o mp4 ridotto) della slide 12 a 80,5 s: zona del riquadro
SLIDE12_T, SLIDE12_X = 80.5, (95, 420)
# slide 15 a 104,6 s (mp4 ridotto): indice del Pannello Informazioni (le anteprime, a slide ferma,
# lo tagliano sul bordo destro)
SLIDE15_T, SLIDE15_RIQ = 104.6, (540, 775, 180, 475)
# slide 9 a 59,5 s: riga del LED (sopra quella della lampadina) e larghezza minima del testo
# (v12 «LED blu …» 264 px, «Blue LED …» 252 px; v13 301 e 297 px)
SLIDE9_T, SLIDE9_Y, SLIDE9_LARGA = 59.5, (370, 403), {"IT": 285, "EN": 280}


# ------------------------------------------------------------------ mp4: campioni video
def _campioni_video(percorso: Path) -> tuple[list[bytes], set[bytes]]:
    """Campioni della traccia video in ordine di decodifica e SPS/PPS dell'intestazione avcC."""
    dati = percorso.read_bytes()
    moov = _figlio(dati, 0, len(dati), b"moov")
    for tipo, a, b in _blocchi(dati, *moov):
        if tipo != b"trak":
            continue
        mdia = _figlio(dati, a, b, b"mdia")
        hdlr = _figlio(dati, *mdia, b"hdlr")[0]
        if dati[hdlr + 8 : hdlr + 12] != b"vide":
            continue
        stbl = _figlio(dati, *_figlio(dati, *mdia, b"minf"), b"stbl")
        stsz = _figlio(dati, *stbl, b"stsz")
        unica, n = struct.unpack(">II", dati[stsz[0] + 4 : stsz[0] + 12])
        misure = [unica] * n if unica else struct.unpack(f">{n}I", dati[stsz[0] + 12 : stsz[0] + 12 + 4 * n])
        regole = _tabella(dati, _figlio(dati, *stbl, b"stsc"), "III")
        posizioni = [p for (p,) in _tabella(dati, _figlio(dati, *stbl, b"stco"), "I")]
        campioni, k = [], 0
        for c, pos in enumerate(posizioni, start=1):
            for _ in range(next(r[1] for r in reversed(regole) if r[0] <= c)):
                campioni.append(dati[pos : pos + misure[k]])
                pos += misure[k]
                k += 1
        avcc = dati.find(b"avcC") + 4
        insiemi, p = set(), avcc + 6
        for _ in range(dati[avcc + 5] & 0x1F):
            lung = int.from_bytes(dati[p : p + 2], "big")
            insiemi.add(dati[p + 2 : p + 2 + lung])
            p += 2 + lung
        p += 1
        for _ in range(dati[p - 1]):
            lung = int.from_bytes(dati[p : p + 2], "big")
            insiemi.add(dati[p + 2 : p + 2 + lung])
            p += 2 + lung
        return campioni, insiemi
    raise AssertionError("nessuna traccia video")


def _nal(campione: bytes):
    i = 0
    while i < len(campione):
        n = int.from_bytes(campione[i : i + 4], "big")
        yield campione[i + 4 : i + 4 + n]
        i += 4 + n


def _gop(percorso: Path) -> tuple[list[str], set[bytes], set[bytes]]:
    """SHA-256 dei GOP da 300 campioni (unità NAL senza SPS e PPS), SPS/PPS dentro il flusso e
    SPS/PPS dell'intestazione."""
    campioni, intestazione = _campioni_video(percorso)
    nel_flusso, hash_gop = set(), []
    for g in range((len(campioni) + 299) // 300):  # 12 da 300 e l'ultimo da 30 (3630 fotogrammi)
        h = hashlib.sha256()
        for c in campioni[300 * g : 300 * g + 300]:
            for u in _nal(c):
                if u[0] & 0x1F in (7, 8):
                    nel_flusso.add(u)
                else:
                    h.update(u)
        hash_gop.append(h.hexdigest())
    return hash_gop, nel_flusso, intestazione


def _anmf(percorso: Path) -> list[tuple[int, bytes]]:
    dati = percorso.read_bytes()
    i, t, out = 12, 0, []
    while i < len(dati):
        n = int.from_bytes(dati[i + 4 : i + 8], "little")
        if dati[i : i + 4] == b"ANMF":
            out.append((t, dati[i : i + 8 + n + (n & 1)]))
            t += int.from_bytes(dati[i + 20 : i + 23], "little")
        i += 8 + n + (n & 1)
    return out


# ------------------------------------------------------------------ misure sui fotogrammi 1024x576
def _corse(maschera) -> list[tuple[int, int]]:
    out, i = [], 0
    while i < len(maschera):
        if maschera[i]:
            j = i
            while j + 1 < len(maschera) and maschera[j + 1]:
                j += 1
            out.append((i, j))
            i = j + 1
        else:
            i += 1
    return out


def _righe(rgb: np.ndarray, y0: int, y1: int, x0: int, x1: int, alte: int) -> list[tuple[int, int]]:
    """Righe di testo scuro (almeno 2 pixel per riga di pixel, alte almeno <alte>) fra y0 e y1."""
    m = (rgb[y0:y1, x0:x1].astype(int).max(2) < 110).sum(1) >= 2
    return [(a + y0, b + y0) for a, b in _corse(m) if b - a + 1 >= alte]


def _fine(rgb: np.ndarray, riga: tuple[int, int], x0: int, x1: int, buco: int) -> int:
    """Ultimo pixel scuro della riga (al centro ±3) da x0, fermandosi a <buco> colonne vuote."""
    yc = (riga[0] + riga[1]) // 2
    colonne = (rgb[yc - 3 : yc + 4, x0:x1].astype(int).max(2) < 110).any(0)
    ultimo = -1
    for i, c in enumerate(colonne):
        if c:
            ultimo = i
        elif ultimo >= 0 and i - ultimo > buco:
            break
    return ultimo + x0


def _riquadro_status_medie(rgb: np.ndarray) -> dict:
    """Slide 12: titolo «RISCHIO MUFFA: STATUS MEDIE» (la riga alta che finisce a x 240-262), le 3
    righe delle medie sotto e l'altezza della frase sotto le medie."""
    x0, x1 = SLIDE12_X
    righe = _righe(rgb, 350, 510, x0, x1, 3)
    titolo = next(
        (k for k, r in enumerate(righe) if r[1] - r[0] >= 9 and 240 <= _fine(rgb, r, x0, x1, 25) <= 262),
        None,
    )
    assert titolo is not None and len(righe) >= titolo + 5, righe
    medie = [_fine(rgb, r, x0, x1, 25) for r in righe[titolo + 1 : titolo + 4]]
    frase = [r for r in righe[titolo + 4 :] if r[1] <= righe[titolo][0] + 125]
    return {"medie": medie, "frase_alta": frase[-1][1] - frase[0][0] + 1}


def _giusto_status_medie(m: dict) -> bool:
    """A 30 giorni solo la media di 4 settimane ha «(completa)»: le righe delle 8 e 12 settimane
    finiscono almeno 30 pixel prima; la frase di oggi è su 3 righe (almeno 38 pixel, 2 righe ~30)."""
    m1, m2, m3 = m["medie"]
    return m2 <= m1 - 30 and m3 <= m1 - 30 and m["frase_alta"] >= 38


def _larghezza_led(rgb: np.ndarray) -> int:
    y0, y1 = SLIDE9_Y
    colonne = np.nonzero((rgb[y0:y1, 450:].astype(int).max(2) < 110).any(0))[0]
    return int(colonne.max() - colonne.min()) if len(colonne) else 0


def _da_mp4(percorso: Path, t: float) -> np.ndarray:
    png = subprocess.run(
        ["ffmpeg", "-v", "error", "-ss", str(t), "-i", str(percorso), "-frames:v", "1",
         "-f", "image2pipe", "-vcodec", "png", "-"],
        capture_output=True, check=True, timeout=120,
    ).stdout
    return np.asarray(Image.open(io.BytesIO(png)).convert("RGB").resize((1024, 576), Image.LANCZOS))


# ------------------------------------------------------------------ prove
def test_mp4_cambiano_solo_i_gop_delle_slide_corrette() -> None:
    """Negli mp4 i GOP 5-8 (50-90 s: slide 9 e 12) e 10 (100-110 s: slide 15) sono rifatti, gli altri 8
    sono gli stessi byte del v12; gli SPS/PPS ripetuti nel flusso sono quelli dell'intestazione."""
    for lingua in LINGUE:
        hash_gop, nel_flusso, intestazione = _gop(VIDEO / f"VMC_MASTER_promo_{lingua}.mp4")
        assert len(hash_gop) == len(GOP_V12[lingua]) == 13
        uguali = {g for g, h in enumerate(hash_gop) if h == GOP_V12[lingua][g]}
        assert uguali == set(range(13)) - GOP_RIFATTI, (lingua, sorted(uguali))
        assert nel_flusso <= intestazione, lingua


def test_anteprima_cambia_solo_nelle_slide_corrette() -> None:
    """Nelle anteprime i blocchi ANMF fuori dai tratti delle slide 9, 12 e 15 sono gli stessi byte
    della v12 (stessi tempi), quelli dentro sono rifatti."""
    for lingua in LINGUE:
        blocchi = _anmf(VIDEO / f"anteprima_scene_{lingua}.webp")
        numero, fuori_v12, dentro_v12 = WEBP_V12[lingua]
        dentro = [b for t, b in blocchi if any(a <= t < e for a, e in TRATTI_WEBP)]
        fuori = [b for t, b in blocchi if not any(a <= t < e for a, e in TRATTI_WEBP)]
        assert len(blocchi) == numero, lingua
        assert hashlib.sha256(b"".join(fuori)).hexdigest()[:16] == fuori_v12, lingua
        assert hashlib.sha256(b"".join(dentro)).hexdigest()[:16] != dentro_v12, lingua


def test_slide12_riquadro_status_medie_di_oggi_nell_anteprima() -> None:
    """Anteprime, slide 12 a 80,5 s: il riquadro è quello di oggi a 30 giorni (righe delle 8 e 12
    settimane senza «(completa)», frase su 3 righe); il v12 aveva tre righe «(completa)» lunghe
    uguali e la frase su 2 righe."""
    misure = {}
    for lingua in LINGUE:
        rgb = _fotogrammi(VIDEO / f"anteprima_scene_{lingua}.webp", [SLIDE12_T])[SLIDE12_T]
        misure[lingua] = _riquadro_status_medie(rgb)
    assert {k: v for k, v in misure.items() if not _giusto_status_medie(v)} == {}


def test_slide9_led_azzurro_nell_anteprima() -> None:
    """Anteprime, slide 9 (Umidità) a 59,5 s: la riga del LED è «LED azzurro · …» / «Light blue LED ·
    …», più lunga di «LED blu · …» / «Blue LED · …» del v12."""
    larghe = {}
    for lingua in LINGUE:
        rgb = _fotogrammi(VIDEO / f"anteprima_scene_{lingua}.webp", [SLIDE9_T])[SLIDE9_T]
        larghe[lingua] = _larghezza_led(rgb)
    assert {k: v for k, v in larghe.items() if v < SLIDE9_LARGA[k]} == {}


@pytest.mark.skipif(shutil.which("ffmpeg") is None, reason="serve ffmpeg per leggere i fotogrammi degli mp4")
def test_slide9_12_e_15_negli_mp4() -> None:
    """mp4, fotogrammi ridotti a 1024x576: slide 12 (80,5 s) come nelle anteprime; slide 15 (104,6 s):
    l'indice del Pannello Informazioni ha 26 righe («Informazioni», «Pacca sulla Spalla», «Indice:» e
    23 voci; v12: 25) e l'ultima, «23 Segnale Luminoso», è più corta della 22 «Intestazione Animata e
    Scritte Alert» (nel v12 l'ultima era la 22, più lunga della 21); slide 9 (59,5 s): «LED azzurro»."""
    sbagliate = {}
    x0, x1, y0, y1 = SLIDE15_RIQ
    for lingua in LINGUE:
        percorso = VIDEO / f"VMC_MASTER_promo_{lingua}.mp4"
        m12 = _riquadro_status_medie(_da_mp4(percorso, SLIDE12_T))
        if not _giusto_status_medie(m12):
            sbagliate[(lingua, 12)] = m12
        rgb = _da_mp4(percorso, SLIDE15_T)
        righe = _righe(rgb, y0, y1, x0, x1, 2)
        penultima, ultima = (_fine(rgb, r, x0, x1, 12) for r in righe[-2:])
        if len(righe) != 26 or ultima > penultima - 30:
            sbagliate[(lingua, 15)] = (len(righe), penultima, ultima)
        larga = _larghezza_led(_da_mp4(percorso, SLIDE9_T))
        if larga < SLIDE9_LARGA[lingua]:
            sbagliate[(lingua, 9)] = larga
    assert sbagliate == {}
