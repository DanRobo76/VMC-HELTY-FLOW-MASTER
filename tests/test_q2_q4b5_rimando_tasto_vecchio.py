"""Quattro scelte Q2 (Q4B-5): il Rimando della Scelta aspetta il tasto della finestra Telecomando più vecchio della
scelta di prima ancora in viaggio anche con il tempo della VMC misurato su un tasto (la «t»; variabile
``tasto_vecchio_in_viaggio``); prima lo aspettava solo con il tempo noto senza la «t».

Foglio Logiche A27 N.B. «UNA VELOCITA' SCELTA MENTRE UN COMANDO DELL'AUTOMAZIONE E' ANCORA IN VIAGGIO VERSO LA VMC NON
VIENE CANCELLATA: QUANDO IL COMANDO E' ARRIVATO LA SCELTA VIENE RIMANDATA» e «UNA VELOCITA' SCELTA DALL'APP AIR GUARD O
DAL TELECOMANDO DELLA VMC CONTA DAL MOMENTO IN CUI E' SCELTA, ANCHE SE HOME ASSISTANT LA LEGGE DOPO»: il tasto premuto
prima arriva dopo la scelta dall'App e la cancellerebbe. Con la «t» la lettura può essere l'arrivo in ritardo di un
tasto premuto prima: con la decisione D1 (QC13 B esteso: l'arrivo vero del tasto, dopo la scelta dall'App presa per il
suo arrivo, può contare come una scelta nuova) il Rimando è ammesso anche allora.

Caso del secondo campione a quattro scelte (codice d7242df):
``X|UMID|s3|a6|L3.7|card_u|6|44.0|card_u|3|49.7|press|1|51.9|press|0|52.0``: il tasto 3 (mai letto) arrivava dopo le
scelte dall'App e il Rimando non lo aspettava (tempo misurato su un tasto): la Velocità 0 si perdeva.

Modelli resi da Home Assistant e dal codice tradotto della modalità nativa. Le prove «rilievo» falliscono sul codice
d7242df e passano dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

import pytest
from homeassistant.core import HomeAssistant

from .test_q1_rimando_tasto_in_viaggio import _rimando_scelta


@pytest.mark.parametrize("tempo", ["1.0t", "3.7t"])
async def test_rilievo_tasto_piu_vecchio_con_il_tempo_su_un_tasto(hass: HomeAssistant, tempo: str) -> None:
    """Tasto 6 di 2,5 s fa mai letto, scelta di prima l'App 0 letta 1 s fa: il Rimando aspetta il tasto 6 anche con la
    «t» (su d7242df «-1»)."""
    assert _rimando_scelta(hass, "00000|-1.0|lettura", "6@-2.5@", {0: -1.0, 6: -3.0}, tempo=tempo) == (6, -2.5)


@pytest.mark.parametrize(("nome", "viaggio", "letture", "tempo"), [
    # letto dopo il decimo dell'invio con la «t»: è il suo arrivo, come prima
    ("letto dopo l'invio", "6@-2.5@", {0: -1.0, 6: -1.5}, "4.0t"),
    # tasto già letto dopo l'invio (almeno il tempo meno 1 secondo: è il suo arrivo)
    ("tasto già letto", "6@-4.5@", {0: -1.0, 6: -1.3}, "1.0t"),
    # più di 8 secondi dall'invio
    ("più di 8 secondi", "6@-8.5@", {0: -1.0, 6: -9.0}, "1.0t"),
])
async def test_controllo_nessun_tasto(hass: HomeAssistant, nome: str, viaggio: str, letture: dict, tempo: str) -> None:
    assert _rimando_scelta(hass, "00000|-1.0|lettura", viaggio, letture, tempo=tempo)[0] == -1, nome
