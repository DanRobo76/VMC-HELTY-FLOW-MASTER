"""Confronto tra versioni dell'integrazione, con la stessa regola dell'avviso di
aggiornamento della scheda: «x.y.z» oppure «x.y.zbN» (beta); una beta e' piu' vecchia
della stessa versione senza «b» (9.0.0b48 < 9.0.0 < 10.0.0)."""

from __future__ import annotations

import re

RE_VERSIONE = re.compile(r"[0-9]+(\.[0-9]+)*(b[0-9]+)?")


def chiave_versione(versione: str) -> tuple[int, ...]:
    """Chiave ordinabile di una versione valida (RE_VERSIONE)."""
    assert RE_VERSIONE.fullmatch(versione), versione
    numeri, _, beta = versione.partition("b")
    parti = [int(n) for n in numeri.split(".")]
    parti += [0] * (3 - len(parti))
    return (*parti, *((0, int(beta)) if beta else (1, 0)))


def almeno(versione: str, minima: str) -> bool:
    """True se ``versione`` e' uguale o successiva a ``minima``."""
    return chiave_versione(versione) >= chiave_versione(minima)
