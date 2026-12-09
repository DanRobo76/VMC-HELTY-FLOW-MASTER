"""10.3.5: il LED della gif di intestazione è verde senza allerte (prima bianco) e viola con la
VMC OFF-Line (prima grigio), come la lampadina del Segnale Luminoso (una lampadina non sa fare
il grigio). I nomi nel sensore Stato LED Interfaccia restano «bianco» e «grigio».

Controlli: la tinta del LED in tutte le 24 gif (le 7 nuove e le 17 di prima), le gif nuove con
gli stessi fotogrammi della gif gialla da cui nascono, l'immagine della voce 22, i «?v=» nuovi
nella scheda nativa, il colore della lampadina e la versione."""

from __future__ import annotations

import colorsys
import hashlib
import json
import re
from pathlib import Path

import numpy as np
from PIL import Image

from custom_components.vmc_master.nativa.segnale import SITUAZIONI, VERDE, VIOLA
from tests.versioni import almeno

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


# SHA-256 delle 24 gif e dell'immagine della voce 22 della 10.3.5: una gif ricompressa o
# cambiata per sbaglio (anche una delle 17 che restano come prima) non passa. 10.3.11:
# l'immagine della voce 22 con la scritta «Azzurro» al posto di «Blu» (stesso LED,
# strumenti/intestazione/ricolora_immagine_23.py --scritte; test_v10311_testi.py)
IMPRONTE = {
    "allerta_iperventilazione.webp": "3d232969cae60cf8208a8841514dd0cfff62023b396247513a29d01c8ba25d51",
    "allerta_velocita_1_notturna.webp": "49f57b542e591dd4b44e0377488a7af5a9df6a67be30052c2ef2a5f271deff55",
    "allerta_velocita_2.webp": "8531a48bb724adeafa8d97961841320e8b054c2488c99dddce7b501d736fd4b1",
    "allerta_velocita_3_free.webp": "a2a04289ff1c440776899b4496c7eb062098ff930ba277db1cde000121356427",
    "allerta_velocita_4.webp": "0ba93d99e6a8b6da62bb4c468691474afda556cd8f2dde30d48ec18b68243bf2",
    "ferma_allerta.webp": "5c979ae3938ddaae9bca04b2d64e632fd29f54f78597f257e6d66be75d389253",
    "ferma_allerta_lenta.webp": "2153c16bc4d1c04ab452331464da67f06a3064bdc23c6823d172e39b7bbd072a",
    "ferma_normale.webp": "93b58cf7d3f28e74e1d80f045607a428ba53b06fbae6314edf95f96cd175d9e4",
    "ferma_off_line.webp": "13feb5dce7d5a33e5f86bf5d4e25b623dad64c50877e080e8d5c20370fbc0f4d",
    "inquinanti_iperventilazione.webp": "a19e869415dbe85dc393b954253229c8d596904e87ec3ca3c56b768a444796e8",
    "inquinanti_velocita_1_notturna.webp": "39c7f7bc26b0aae8f2d4a7f366ea21547f636635a12494b416bc1a7d1acf3c67",
    "inquinanti_velocita_2.webp": "cedbd9115981b332d034fa18aff5f502914cde1f0c07ea5ae42be06b8358acd3",
    "inquinanti_velocita_3_free.webp": "df0d8b82127b03f873f05fb4d7a8282cb5601359520d851b65cd398ea34cea51",
    "inquinanti_velocita_4.webp": "a9b49eda39819c1a9c3828acdfba7c050d9e941fe87349b67a1024649080964a",
    "normale_iperventilazione.webp": "a884b762be6329a981955cb1de7f35bac13a877a0698307ce1c246238f7e8bfc",
    "normale_velocita_1_notturna.webp": "5295f7fcb30316556e622951374dbb9458cc7d397a60a0acc32b9f1f4b02b499",
    "normale_velocita_2.webp": "ff02c1b79637605b25533e5bf435277b6246351ceef4b003011a741293f02da8",
    "normale_velocita_3_free.webp": "a940ba8fdaa4cddcc22b4b411fec5ac001301621ae5a8d403e56f6c10fc54e01",
    "normale_velocita_4.webp": "3615c33c032d4702e55830f1879e78e413905582ae259c5d1ac4595c7ff1d41e",
    "umidita_iperventilazione.webp": "aa88be8a9b4b438e99e44ee2b7955fec2a3003c612dcd14343fabfff12224a30",
    "umidita_velocita_1_notturna.webp": "f65fdf8dd5de6e715564cc6b4b7533993d15c8221d44266a41fd9fab7d9556ae",
    "umidita_velocita_2.webp": "a4c0ed64aa5a74a09c9a3ea4dee85256b7f9eb1413e6d0eb273cd6e9a5d4babf",
    "umidita_velocita_3_free.webp": "3208774b183e9200e6afc0030455eeec8eb34ef37580907bdf559f07286eba7c",
    "umidita_velocita_4.webp": "387408922d5c0e2ff6d557f87943a4ce45d22870edfcfcff8661abbca33bf9e5",
    "23_intestazione.png": "d93278b01ef3eaeb621f3fb4578c57a8727f096bf8ed29e6e361f332e505ff81",
}


# il LED verde e il LED viola hanno saturazione 0,42, il giallo 0,51 (ricolora_led.py): nel
# confronto fotogramma per fotogramma «acceso» vuol dire saturazione oltre 0,25 per il giallo
# e oltre 0,25 x 0,42 / 0,51 per i LED nuovi (a metà respiro il verde è appena sotto 0,25)
SATURAZIONE_ACCESO = 0.25
SATURAZIONE_ACCESO_NUOVE = SATURAZIONE_ACCESO * 0.42 / 0.51


def _tinta(pixel: np.ndarray, soglia: float = SATURAZIONE_ACCESO) -> float | None:
    """Tinta media (gradi) dei pixel accesi e colorati del LED (RGBA 0-1)."""
    rgb, alfa = pixel[..., :3], pixel[..., 3]
    massimo, minimo = rgb.max(2), rgb.min(2)
    saturazione = np.where(massimo > 0, (massimo - minimo) / np.maximum(massimo, 1e-9), 0)
    accesi = (saturazione > soglia) & (massimo > 0.75) & (alfa > 0.9)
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


def _fotogrammi(nome: str) -> list[np.ndarray]:
    """Il riquadro del LED di tutti i fotogrammi."""
    gif = Image.open(GIF / f"{nome}.webp")
    riquadri = []
    for i in range(gif.n_frames):
        gif.seek(i)
        riquadri.append(np.asarray(gif.convert("RGBA").crop(RIQUADRO)).astype(float) / 255)
    return riquadri


def _durate(nome: str) -> list[int]:
    """Durata (ms) di ogni fotogramma, dai blocchi ANMF (Pillow senza load() dà 0)."""
    dati = (GIF / f"{nome}.webp").read_bytes()
    durate, i = [], 12
    while i < len(dati):
        tipo, lunghezza = dati[i : i + 4], int.from_bytes(dati[i + 4 : i + 8], "little")
        if tipo == b"ANMF":
            durate.append(int.from_bytes(dati[i + 20 : i + 23], "little"))
        i += 8 + lunghezza + (lunghezza & 1)
    return durate


def test_impronte_delle_immagini() -> None:
    """Le 24 gif e l'immagine della voce 22 sono esattamente quelle della 10.3.5 (l'immagine
    con la scritta «Azzurro» della 10.3.11)."""
    percorsi = [*sorted(GIF.glob("*.webp")), RADICE / "immagini/Informazioni/23_intestazione.png"]
    impronte = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in percorsi}
    assert impronte == IMPRONTE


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
    stessa animazione (il respiro, il lampeggio, il flusso), e in ogni fotogramma in cui il
    LED giallo è acceso il LED nuovo è acceso con la sua tinta (entro 6°, a metà respiro);
    dove il giallo è spento, è spento anche lui: cambia solo il colore del LED."""
    durate = {n: _durate(n) for n in (*NUOVE, *NUOVE.values())}
    assert all(len(d) > 1 and min(d) > 0 for d in durate.values()), durate
    assert {n: g for n, g in NUOVE.items() if durate[n] != durate[g]} == {}
    sbagliati = {}
    for nuova, gialla in NUOVE.items():
        tinte_nuove = [_tinta(f, SATURAZIONE_ACCESO_NUOVE) for f in _fotogrammi(nuova)]
        tinte_gialle = [_tinta(f) for f in _fotogrammi(gialla)]
        assert len(tinte_nuove) == len(tinte_gialle) == len(durate[nuova])
        assert sum(t is not None for t in tinte_gialle) > 0, gialla
        sbagliati[nuova] = [
            (i, t)
            for i, (t, g) in enumerate(zip(tinte_nuove, tinte_gialle, strict=True))
            if (g is None) != (t is None) or (t is not None and _distanza(t, TINTE[nuova]) > 6)
        ]
    assert {n: s for n, s in sbagliati.items() if s} == {}


def test_immagine_della_voce_22() -> None:
    """Nell'immagine della voce 22 gli esempi Viola, Verde fermo e Verde hanno il LED nuovo;
    gli altri 4 (giallo, giallo, azzurro, rosso) restano com'erano."""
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
    """Nella scheda nativa le 7 gif nuove hanno «?v=20261203» (il browser non mostra quelle di
    prima dalla sua cache); le altre gif il «?v=» di prima. L'immagine della voce 22 ha
    «?v=20261208» dalla 10.3.11 (scritta «Azzurro»; prima «?v=20261203»)."""
    testo = SCHEDA.read_text(encoding="utf-8")
    trovati = re.findall(r"Intestazione/(\w+)\.webp\?v=(\w+)", testo)
    assert {n for n, v in trovati if v == "20261203"} == set(NUOVE)
    assert {n for n, v in trovati if v != "20261203"} == set(TINTE) - set(NUOVE)
    assert {v for n, v in trovati if n not in NUOVE} <= {"20261107", "20261107b"}
    assert re.findall(r"23_intestazione\.png\?v=(\w+)", testo) == ["20261208"] * 2


def test_colore_della_lampadina() -> None:
    """La lampadina: viola lampeggiante con la VMC OFF-Line, con la tinta del LED viola della
    gif (entro 1°); il verde resta quello di prima (110°, scelto dal proprietario: un verde a 82° a
    piena saturazione sembra giallo-verde). I nomi dello Stato LED restano quelli di prima."""
    viola = colorsys.rgb_to_hsv(*(c / 255 for c in VIOLA))[0] * 360
    assert _distanza(viola, TINTE["ferma_off_line"]) <= 1
    assert VIOLA == (150, 0, 255) and VERDE == (40, 255, 0)
    assert SITUAZIONI["grigio"].nome == "Viola, lampeggio veloce"
    assert SITUAZIONI["grigio"].colore == VIOLA
    assert SITUAZIONI["bianco"].colore == SITUAZIONI["bianco_ferma"].colore == VERDE


def test_versione_10_3_5() -> None:
    """Manifest e intestazione della scheda nativa (riga 3) dicono 10.3.5 o una versione dopo
    (la stessa)."""
    manifest = json.loads(
        (RADICE / "custom_components/vmc_master/manifest.json").read_text(encoding="utf-8")
    )
    assert almeno(manifest["version"], "10.3.5")
    terza = SCHEDA.read_text(encoding="utf-8").splitlines()[2]
    versione = manifest["version"]
    assert f"SCHEDA MANUALE INTERFACCIA VMC HELTY FLOW PLUS RELEASE [VER. {versione}]" in terza
