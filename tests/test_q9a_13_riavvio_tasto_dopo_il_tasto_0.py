"""Quattro scelte Q9 (giro Q9a, Q9A-13): riavvio degli Inquinanti contato dalla Velocità 0 nuova anche con il tasto di
un'altra velocità mai letto mandato più del tempo della VMC meno 1 secondo prima della lettura della Velocità 0, se è
mandato dopo il tasto della Velocità 0 della scelta di prima, con il tempo della VMC noto oltre 1 secondo e con il suo
arrivo, con quel tempo intero, dopo la lettura o nel suo stesso decimo (evento ``spia_velocita_0_inquinanti_co2_voc``,
variabile ``attesa_nuova_velocita_0``, ramo dell'ultima scelta).

La VMC esegue i tasti in ordine: la lettura della Velocità 0 può essere l'arrivo del tasto 0 e il tasto mandato dopo di
lui è eseguito dopo la lettura (la Velocità 0 di adesso è nuova). Foglio Logiche E6 «UNA VELOCITA' 0 SCELTA DI NUOVO CON
LA VMC GIA' FERMA, PRIMA DEL RIAVVIO, NON CAMBIA NULLA» (qui la VMC non era già ferma), «CON LA VMC A UN'ALTRA VELOCITA'
O FERMA LA VELOCITA' 1 E' UNA VELOCITA' CAMBIATA, MEMORIZZATA E MANTENUTA ANCHE A FINE ALLERTA» (QC6 A).

Caso del controllo finale del giro Q9a (20.000 CO2 di nr_q7u), finale 0 atteso 1:
``X|CO2|s0|a2|L3.7|card_u|0|24.0|card_u|6|26.0|press|0|32.5|card_u|1|38.8``: tasto 0 a 24,0 s letto a 28,95 s, tasto
6 a 26,0 s (eseguito a 29,7 s, mai letto), Velocità 0 dall'App a 32,5 s; con il tempo 4,0 (Q9A-3) il tasto 6 mandato
3,0 s prima della lettura (orari di Home Assistant al decimo) sembrava eseguito prima, il riavvio partiva alle 36,95 e il
tasto 1 a 38,8 s, con la VMC ancora ferma, trovava il riavvio in viaggio (su 5d70857 il tempo era 5,0 e il caso giusto).
Al pari, al decimo (``X|CO2|s0|a2|L3.0|card_u|0|24.0|card_u|6|26.0|press|0|32.5|card_u|1|37.0``: tasto 6 a 26,0 s con il
tempo 3,0 e lettura a 28,95 s, i gemelli uguali con la Velocità 0 dall'App prima della lettura ammettono anche 1) il tasto
conta eseguito dopo. Non con il tempo di 1 secondo: ``X|CO2|s0|a2|L0.5|card_u|1|24.0|card_u|0|24.6|card_u|3|25.5|press|0|
26.3`` (controllo1, giusto su 5d70857 e rotto dalla prima Q9A-13, senza riavvio prima del rientro): tasto 3 mandato 1,0 s
prima della lettura, i gemelli uguali hanno tutti il tasto arrivato prima e il riavvio si conta dalla lettura.

Le prove «rilievo» falliscono su 5d70857 e passano dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

import pytest
from homeassistant.core import HomeAssistant

from .test_q2_d3_velocita_0_alla_rilettura import attesa_al_riavvio


def _attesa(hass: HomeAssistant, freezer, prima: str = "00000|24.0|scheda", tempo: str = "4.0") -> float:
    """All'evento della Velocità 0 (36,95 s, 8 s dopo la lettura a 29,0 s), rilettura allo scadere adesso."""
    return attesa_al_riavvio(hass, freezer, scelta="00006|26.0|scheda", prima=prima, letture={0: 29.0, 1: 22.0},
                             tempo=tempo, adesso=36.95, scadere=36.95)


async def test_rilievo_tasto_mandato_dopo_il_tasto_0(hass: HomeAssistant, freezer) -> None:
    """Tasto 6 mandato dopo il tasto 0 della scelta di prima: eseguito dopo la lettura, riavvio 8 s dalla rilettura allo
    scadere (5d70857: 0, riavvio subito)."""
    assert _attesa(hass, freezer) == pytest.approx(8.05, abs=0.01)


@pytest.mark.parametrize(("nome", "prima"), [
    ("Velocità 0 dall'App, non un tasto", "00000|24.0|lettura"),
    ("tasto di un'altra velocità", "00003|24.0|scheda"),
])
async def test_controllo_senza_il_tasto_0_prima(hass: HomeAssistant, freezer, nome: str, prima: str) -> None:
    """Senza il tasto 0 mandato prima del tasto 6 il tasto, mandato 3,0 s prima della lettura con il tempo 4,0, conta
    come eseguito prima: riavvio subito, come prima."""
    assert _attesa(hass, freezer, prima=prima) == 0, nome


async def test_rilievo_al_pari_con_il_tempo_3(hass: HomeAssistant, freezer) -> None:
    """Tasto 6 a 26,0 s con il tempo 3,0 e la lettura dello 0 a 29,0 s: arrivo nello stesso decimo della lettura, conta
    eseguito dopo (5d70857: 0, riavvio subito)."""
    assert attesa_al_riavvio(hass, freezer, scelta="00006|26.0|scheda", prima="00000|24.0|scheda",
                             letture={0: 29.0, 1: 21.0}, tempo="3.0", adesso=36.95,
                             scadere=36.95) == pytest.approx(8.05, abs=0.01)


@pytest.mark.parametrize(("nome", "scelta", "prima", "lettura", "tempo"), [
    ("tempo 1,0, arrivo al pari della lettura", "00003|25.5|scheda", "00000|24.6|scheda", 26.5, "1.0"),
    ("tempo 1,0, arrivo un decimo dopo la lettura", "00006|26.2|scheda", "00000|25.3|scheda", 27.1, "1.0"),
    ("tempo 4,0, arrivo 0,2 s prima della lettura", "00006|24.8|scheda", "00000|24.0|scheda", 29.0, "4.0"),
])
async def test_controllo_tasto_gia_arrivato_alla_lettura(hass: HomeAssistant, freezer, nome: str, scelta: str,
                                                         prima: str, lettura: float, tempo: str) -> None:
    """Con il tempo di 1 secondo, o con il tasto arrivato prima della lettura con il tempo intero, il tasto conta come
    eseguito prima: riavvio subito, come prima di Q9A-13 (la prima Q9A-13 dava 8,05 ai due con il tempo 1,0)."""
    assert attesa_al_riavvio(hass, freezer, scelta=scelta, prima=prima, letture={0: lettura, 1: 19.0}, tempo=tempo,
                             adesso=lettura + 8.0, scadere=lettura + 8.0) == 0, nome
