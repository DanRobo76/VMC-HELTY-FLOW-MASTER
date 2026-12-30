"""Tre scelte T3 (s2-3, s2-4): la velocità dell'allerta (velocità di avvio dell'Umidità partita da Velocità 0, Velocità 1
del Δ Temp.) scelta subito dopo un'altra scelta non cambia nulla e l'altra scelta viene memorizzata lo stesso, anche
quando i due tasti cadono nello stesso decimo di secondo del Registro e anche a fine Umidità con la Velocità 0.

Foglio Logiche A21: «LA STESSA VELOCITA' DI AVVIO NON CAMBIA NULLA, ANCHE SUBITO DOPO UN'ALTRA SCELTA: QUELLA VIENE
MEMORIZZATA LO STESSO» e «UN TASTO DELLA FINESTRA TELECOMANDO PREMUTO DURANTE L'UMIDITA' (PARTITA DA QUALSIASI
VELOCITA') VALE COME SCELTA ANCHE SE HOME ASSISTANT NON L'HA LETTO»; D6: «SCEGLIERE VELOCITA' 1 NON CAMBIA LA MEMORIA,
NEMMENO PER UN'ALLERTA UMIDITA' IN CORSO, ANCHE SUBITO DOPO UN'ALTRA SCELTA: QUELLA VIENE MEMORIZZATA LO STESSO»; punto
QC2 = A (deciso).

s2-3, caso di T_K977_O333 (simulatore, base 91fcca6): ``T|UMID|s0|a6|L3.7|press|3|44.0|card_u|1|45.7|card_u|6|45.8``:
Velocità 3 dall'App a 44,0 s (letta), tasto 1 a 45,7 s e tasto 6 (velocità di avvio) a 45,8 s. Il Registro annota i due
tasti con la stessa ora (45,8 s, al decimo) e copia il tasto 1 nella scelta di prima. La variabile
``qc2_velocita_scelta_prima`` (memoria della velocità di avvio a 54,0 s) prendeva la scelta di prima solo con l'ora
strettamente prima della scelta: il tasto 1 si perdeva, si memorizzava la Velocità 3 letta e a fine Umidità la VMC
andava a 3 (atteso 1). Lo stesso nelle variabili ``scelta_prima_della_velocita_1`` (fine del Δ Temp.,
X|DELTA|s0|a2|L0.5|press|3|31.0|card_u|0|34.7|card_u|1|34.8 finiva a 3, atteso 0) e ``velocita_tenuta`` (fine
dell'Umidità, X|UMID|s0|a6|L0.5|press|2|52.0|card_u|1|84.4|card_u|6|84.5 finiva a 2, atteso 1). Correzione: la scelta
di prima vale anche con la stessa ora della scelta se tutte e due sono tasti della finestra Telecomando.

s2-4 (gemello a fine Umidità): ``X|UMID|s0|a6|L0.5|press|2|52.0|card_u|0|83.0|card_u|6|83.5``: Velocità 2 memorizzata,
nell'attesa della fine tasto 0 e poi tasto 6 (velocità di avvio) meno di 4 s prima della fine: ``velocita_tenuta``
escludeva sempre la Velocità 0 e il ripristino rimandava la Velocità 2 (atteso 0). Correzione: a fine Umidità partita da
Velocità 0 con un'altra velocità memorizzata, la Velocità 0 scelta dopo la memoria è la velocità tenuta.

Modelli resi da Home Assistant (come le prove di tests/test_t2_r2_scelta_di_prima.py). Le prove «rilievo» falliscono
sulla base 91fcca6 e passano dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

from homeassistant.core import HomeAssistant
from homeassistant.helpers.template import Template

from .test_t2_r2_scelta_di_prima import I, _delta, _qc2, _stati, _umidita, _variabile


# ------------------------------------------------------------------------------------- s2-3: memoria (qc2) dell'Umidità
def _caso_3(scelta_fonte: str = "scheda", prima_fonte: str = "scheda", prima_ora: float = 45.8) -> dict:
    """Il caso in piccolo: App 3 letta a 44,0 s, tasti 1 e 6 annotati a 45,8 s, Velocità 6 letta a 50,0 s, Registro
    dei comandi in viaggio vuoto (i due tasti tolti dalla lettura del tasto 6)."""
    return _umidita(f"00006|{I + 45.8}|{scelta_fonte}", f"00001|{I + prima_ora}|{prima_fonte}",
                    f"{I - 6.0}|0.0|0.0|{I + 44.0}|0.0|0.0|{I + 50.0}|0.0", "4.2")


async def test_rilievo_qc2_tasto_nello_stesso_decimo(hass: HomeAssistant) -> None:
    """Il tasto 1 con la stessa ora del tasto 6 è la velocità scelta prima (sulla base 91fcca6: 3, la Velocità 3 letta)."""
    assert _qc2(hass, _caso_3()) == 1


async def test_controllo_qc2_come_prima(hass: HomeAssistant) -> None:
    # tasto 1 annotato prima del tasto 6 (un decimo prima): già prima era la scelta di prima
    assert _qc2(hass, _caso_3(prima_ora=45.7)) == 1
    # scelta di prima letta (App) nello stesso decimo: Quattro scelte Q10 (Q10A-2), anche lei è la velocità scelta prima
    # (A21 «LA STESSA VELOCITA' DI AVVIO NON CAMBIA NULLA, ANCHE SUBITO DOPO UN'ALTRA SCELTA: QUELLA VIENE MEMORIZZATA LO
    # STESSO»: il Registro l'ha annotata prima del tasto; con l'altro ordine l'ultima scelta è lei, QC2 A); prima 3, la
    # Velocità 3 letta (T4|UMID|s0|a6|L3.7|press|0|44.0|card_u|0|50.2|card_u|6|53.9|press|1|54.0 finiva a 0, atteso 1)
    assert _qc2(hass, _caso_3(prima_fonte="lettura")) == 1
    # la Velocità 6 dall'App (lettura) con un tasto nello stesso decimo: come prima
    assert _qc2(hass, _caso_3(scelta_fonte="lettura")) == 3


# ---------------------------------------------------------------------------------- s2-3: fine del Δ Temp. (gemello)
async def test_rilievo_delta_tasto_nello_stesso_decimo(hass: HomeAssistant) -> None:
    """Gemello del Δ Temp.: il tasto 0 con la stessa ora del tasto 1 (21,2 s) è la velocità scelta prima della Velocità 1
    (sulla base 91fcca6: 3, a fine Δ Temp. la VMC tornava a 3)."""
    assert _delta(hass, f"00000|{I + 21.2}|scheda") == 0


async def test_controllo_delta_lettura_nello_stesso_decimo(hass: HomeAssistant) -> None:
    """Una scelta di prima letta (App) con l'ora del tasto 1: come prima (la Velocità 3 letta)."""
    assert _delta(hass, f"00000|{I + 21.2}|lettura") == 3


# ------------------------------------------------------------------------------- fine dell'Umidità (velocita_tenuta)
def _tenuta(hass: HomeAssistant, *, prima: str, scelta: str, letture: str, memoria: int | None) -> str:
    """Fine dell'Umidità partita da Velocità 0 (avvio Notturna, rientro a 58,0 s, fine a 86,0 s), VMC letta a Notturna.
    ``memoria``: velocità memorizzata durante l'Umidità (a 56,0 s; None: nessuna, spia «partita da 0» ancora accesa)."""
    stati = _umidita(scelta, prima, letture, "0.5")
    stati.update({"sensor.vmc_master_alert_monitoraggio_umidita": ("Nessuna Allerta", I + 58.0),
                  "sensor.vmc_master_status_ventola_lettura_codice_interpretato": "Notturna"})
    if memoria is not None:
        stati["input_boolean.vmc_master_spia_umidita_velocita_0"] = ("off", I + 56.0)
        stati[f"input_boolean.vmc_master_spia_umidita_velocita_{memoria}"] = ("on", I + 56.0)
    _stati(hass, stati)
    variabili = {"trigger": {"id": "spia_umidita_off"}, "qc2": "A", "umidita_partita_in_moto": False,
                 "lettura_ripartenza_black_out": 0}
    return Template(_variabile("velocita_tenuta"), hass).async_render(variabili, parse_result=False).strip()


async def test_rilievo_tenuta_tasto_nello_stesso_decimo(hass: HomeAssistant) -> None:
    """s2-3 a fine Umidità: Velocità 2 memorizzata, tasti 1 e 6 annotati a 84,5 s (Velocità 1 mai letta): la Velocità 1
    è la velocità tenuta (sulla base 91fcca6: nessuna, il ripristino rimandava la Velocità 2)."""
    assert _tenuta(hass, prima=f"00001|{I + 84.5}|scheda", scelta=f"00006|{I + 84.5}|scheda",
                   letture=f"{I - 6.0}|0.0|{I + 54.0}|0.0|0.0|0.0|{I + 86.0}|0.0", memoria=2) == "Velocità 1"


async def test_rilievo_tenuta_velocita_0_dopo_la_memoria(hass: HomeAssistant) -> None:
    """s2-4: Velocità 2 memorizzata, tasto 0 a 83,0 s (letto a 83,95 s), tasto 6 a 83,5 s (letto alla fine): la Velocità
    0 è la velocità tenuta (sulla base 91fcca6: nessuna, il ripristino rimandava la Velocità 2)."""
    assert _tenuta(hass, prima=f"00000|{I + 83.1}|scheda", scelta=f"00006|{I + 83.5}|scheda",
                   letture=f"{I + 83.9}|0.0|{I + 54.0}|0.0|0.0|0.0|{I + 86.0}|0.0", memoria=2) == "Velocità 0"


async def test_controllo_tenuta_velocita_0_senza_memoria(hass: HomeAssistant) -> None:
    """Senza un'altra velocità memorizzata (la VMC torna comunque a Velocità 0) la Velocità 0 non è tenuta, come prima."""
    assert _tenuta(hass, prima=f"00000|{I + 83.1}|scheda", scelta=f"00006|{I + 83.5}|scheda",
                   letture=f"{I + 83.9}|0.0|0.0|0.0|0.0|0.0|{I + 86.0}|0.0", memoria=None) == ""


async def test_controllo_tenuta_altra_velocita(hass: HomeAssistant) -> None:
    """Con il tasto 3 al posto della Velocità 0 la velocità tenuta è la 3, come prima."""
    assert _tenuta(hass, prima=f"00003|{I + 83.1}|scheda", scelta=f"00006|{I + 83.5}|scheda",
                   letture=f"{I - 6.0}|0.0|{I + 54.0}|{I + 83.9}|0.0|0.0|{I + 86.0}|0.0", memoria=2) == "Velocità 3"
