"""10.0.0: prima versione stabile, senza «b». L'avviso «nuova versione» della scheda e del
motore deve vederla come successiva a tutte le beta 9.0.0bN (chi ha la 9.0.0b48 riceve
l'avviso) e le prove delle versioni precedenti non devono piu' pretendere la «b»."""

from __future__ import annotations

import json
import re
from pathlib import Path

import jinja2

from tests.versioni import almeno, chiave_versione

RADICE = Path(__file__).resolve().parents[1] / "custom_components" / "vmc_master"


def test_manifest_10_0_0_senza_b() -> None:
    manifest = json.loads((RADICE / "manifest.json").read_text(encoding="utf-8"))
    assert almeno(manifest["version"], "10.0.0")
    assert "b" not in manifest["version"]


def test_ordine_delle_versioni() -> None:
    ordine = ["9.0.0b9", "9.0.0b10", "9.0.0b48", "9.0.0", "9.0.1", "10.0.0b1", "10.0.0", "10.0.1"]
    assert sorted(ordine, key=chiave_versione) == ordine
    assert chiave_versione("10") == chiave_versione("10.0.0")
    assert almeno("10.0.0", "9.0.0b48") and not almeno("9.0.0b48", "10.0.0")


def _nuova_del_package() -> str:
    """L'espressione «_nuova» dell'avviso di aggiornamento (package della beta, tradotta
    uguale nel motore nativo)."""
    testo = (RADICE / "package" / "vmc_master.yaml").read_text(encoding="utf-8")
    righe = {r.strip() for r in testo.splitlines() if r.strip().startswith("{%- set _nuova = ")}
    assert len(righe) == 1, righe
    return righe.pop()


def _nuova(installata: str, repository: str) -> bool:
    ambiente = jinja2.Environment()
    ambiente.tests["match"] = lambda valore, schema: re.match(schema, str(valore)) is not None
    modello = ambiente.from_string(_nuova_del_package() + "{{ _nuova }}")
    return modello.render(_i=installata, _r=repository) == "True"


def test_avviso_nuova_versione_dalle_beta_alla_10() -> None:
    assert _nuova("9.0.0b48", "10.0.0")
    assert _nuova("9.0.0b9", "10.0.0")
    assert not _nuova("10.0.0", "10.0.0")
    assert not _nuova("10.0.0", "9.0.0b48")
    assert _nuova("10.0.0", "10.0.1")
