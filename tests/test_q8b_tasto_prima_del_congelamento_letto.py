"""Quattro scelte Q8 (giro Q8b, Q8B-4): tasto della finestra Telecomando premuto prima dell'inizio del Congelamento e
«mai letto» prima dell'inizio, con una lettura che non è il suo arrivo [Foglio C6 «UN TASTO DELLA FINESTRA TELECOMANDO
PREMUTO PRIMA DEL CONGELAMENTO E' LA VELOCITA' IN USO ANCHE SE LA VMC LO ESEGUE DOPO L'INIZIO DELL'ALLERTA»].

Casi (15, trovati nei gemelli larghi della regola W1, sbagliati anche sulla base 8ab3937):

- ``X|CONG|s0|a2|L0.5|press|1|8.5|card_u|0|9.0`` (e s0/s3, L0.5/L3.7, App 1/3/6): la Velocità 1 dall'App è letta a
  8,95 s, annotata alle 9,0 (ore al decimo), nello stesso decimo del tasto 0 delle 9,0;
- ``X|CONG|s0|a2|L0.5|card_u|1|7.0|card_u|0|8.5`` (e s0/s3, tasto 1/3/6): l'arrivo del tasto 1 delle 7,0 è letto a
  8,95 s, dopo il tasto 0 delle 8,5 (la VMC li esegue in ordine: il tasto 0 è ancora in viaggio).

Il Congelamento (10,0 s) memorizzava la Velocità 1 letta e la variabile ``scelta_fine_congelamento`` del ramo
«Congelamento OFF» prendeva quelle letture per letture «fra il tasto e l'inizio»: il tasto non era «mai letto» e il
ripristino rimetteva la Velocità 1 (atteso 0, o 3 con s3). Dalla Q8 non conta la lettura nello stesso decimo del tasto
(può essere di prima, come nel Registro) né la lettura della velocità della scelta di prima se è un tasto della
finestra Telecomando premuto prima di lui (è il suo arrivo), né una lettura arrivata meno del tempo della VMC (latenza
dei Comandi in Viaggio, anche con la «t») dopo il tasto: la VMC non può ancora averlo eseguito. Lo stesso decimo e il
tempo della VMC anche nelle due copie della regola nel Rimando della Scelta (Velocità 0 durante il Congelamento dopo il
tasto: 36 gemelli X|CONG|s0/s3|a2|L0.5|card_u|1/3/6|7.0/8.0|card_u|0/3|8.5|card_u|0|10.0/12.0, sbagliati anche sulla
base, finivano alla velocità c1 invece che a quella del tasto).

Le prove con «rilievo» nel nome falliscono sulla 8ab3937 (codice prima della Q8, con questo file copiato nella sua
cartella tests) e passano dopo; quelle con «regola» passano prima e dopo.
"""

from __future__ import annotations

import pytest
from homeassistant.core import HomeAssistant

from .test_v10312_rimando import PKG, Contesto, TimerDelMotore, _rendi, modelli_nativi
from .test_v10313_osservazioni import LETTURE, _esegui_trigger, _letture, _passo
from .test_v10313_registro import IN_VIAGGIO, SCELTA
from .test_v10315_congelamento_tasto_prima import COMANDO, SOGLIA_GELO, _fine_congelamento

PRIMA = "input_text.vmc_master_scelta_di_prima"
PASSO = "Ultima Scelta di Velocità dell'Utente registrata dopo l'inizio del Congelamento"


def _tasto_prima(hass: HomeAssistant, memoria: int, codice: int, anticipo: float, letta: float,
                 prima: str = "", tempo: str = "") -> dict[str, str]:
    """Fine del Congelamento (aiuto di ``test_v10315_congelamento_tasto_prima``) con la memoria ``memoria``, il tasto
    ``codice`` ``anticipo`` secondi prima dell'inizio (ora al decimo) e la lettura di ``memoria`` ``letta`` secondi dopo
    il tasto (al decimo), Velocità 0 letta 1 s dopo l'inizio; la scelta di prima ``prima`` (codice|secondi prima del
    tasto|fonte) e il tempo della VMC ``tempo`` (primo campo dei Comandi in Viaggio)."""
    stati = _fine_congelamento(hass, memoria, codice, anticipo)
    ora = float(stati[SCELTA].split("|")[1])
    inizio = ora + anticipo
    stati[LETTURE] = _letture(**{f"v{memoria}": round(ora + letta, 1), "v0": round(inizio + 1, 1)})
    if prima:
        c, dt, fonte = prima.split("|")
        stati[PRIMA] = f"0000{c}|{round(ora - float(dt), 1)}|{fonte}"
    if tempo:
        stati[IN_VIAGGIO] = tempo
    return stati


@pytest.mark.parametrize(("memoria", "codice"), [(1, 0), (3, 0), (6, 0), (1, 3), (6, 3)])
async def test_rilievo_q8b4_lettura_nello_stesso_decimo_del_tasto(hass: HomeAssistant, memoria: int,
                                                                  codice: int) -> None:
    """Velocità ``memoria`` dall'App letta nello stesso decimo del tasto 1 s prima dell'inizio: a fine Congelamento la
    velocità del tasto (sulla base: la memoria)."""
    stati = _tasto_prima(hass, memoria, codice, 1.0, 0.0, prima=f"{memoria}|0.0|lettura")
    assert (await _esegui_trigger(hass, "Congelamento OFF", stati))[:1] == [COMANDO[codice]]


@pytest.mark.parametrize(("memoria", "codice"), [(1, 0), (3, 0), (6, 0), (1, 3), (6, 3)])
async def test_rilievo_q8b4_arrivo_del_tasto_di_prima(hass: HomeAssistant, memoria: int, codice: int) -> None:
    """Arrivo del tasto ``memoria`` (1,5 s prima del tasto) letto 0,5 s dopo il tasto 1,5 s prima dell'inizio: a fine
    Congelamento la velocità del tasto (sulla base: la memoria)."""
    stati = _tasto_prima(hass, memoria, codice, 1.5, 0.5, prima=f"{memoria}|1.5|scheda")
    assert (await _esegui_trigger(hass, "Congelamento OFF", stati))[:1] == [COMANDO[codice]]


@pytest.mark.parametrize(("memoria", "codice", "tempo"), [(1, 0, "2.0t"), (3, 0, "1.0"), (1, 3, "3.7")])
async def test_rilievo_q8b4_lettura_prima_del_tempo_della_vmc(hass: HomeAssistant, memoria: int, codice: int,
                                                              tempo: str) -> None:
    """Lettura della memoria 0,5 s dopo il tasto (1,5 s prima dell'inizio), senza la scelta di prima, con il tempo della
    VMC ``tempo``: la VMC non può ancora aver eseguito il tasto, a fine Congelamento la velocità del tasto (sulla base:
    la memoria)."""
    stati = _tasto_prima(hass, memoria, codice, 1.5, 0.5, tempo=tempo)
    assert (await _esegui_trigger(hass, "Congelamento OFF", stati))[:1] == [COMANDO[codice]]


@pytest.mark.parametrize(("nome", "letta", "prima", "atteso"), [
    # lettura della memoria nel decimo dopo il tasto, scelta di prima dall'App: letto, resta la memoria
    ("lettura_dopo_il_tasto", 0.1, "1|0.0|lettura", 1),
    # arrivo letto dopo il tasto, scelta di prima un tasto di un'altra velocità: letto, resta la memoria
    ("tasto_di_prima_di_un_altra_velocita", 0.5, "6|1.5|scheda", 1),
    # nessuna lettura fra il tasto e l'inizio: la velocità del tasto (come prima)
    ("mai_letto", -2.0, "1|3.0|lettura", 0),
])
async def test_regola_q8b4_letture_fra_il_tasto_e_l_inizio(hass: HomeAssistant, nome: str, letta: float, prima: str,
                                                          atteso: int) -> None:
    stati = _tasto_prima(hass, 1, 0, 1.5, letta, prima=prima)
    assert (await _esegui_trigger(hass, "Congelamento OFF", stati))[:1] == [COMANDO[atteso]], nome


@pytest.mark.parametrize(("nome", "tempo"), [("tempo_della_vmc_piu_corto", "0.4"), ("tempo_non_noto", ""),
                                             ("tempo_uguale", "0.5t")])
async def test_regola_q8b4_lettura_dopo_il_tempo_della_vmc(hass: HomeAssistant, nome: str, tempo: str) -> None:
    """Lettura della memoria 0,5 s dopo il tasto con il tempo della VMC di 0,4 o 0,5 secondi, o non noto, senza la
    scelta di prima: letto, resta la memoria (come prima)."""
    stati = _tasto_prima(hass, 1, 0, 1.5, 0.5, tempo=tempo)
    assert (await _esegui_trigger(hass, "Congelamento OFF", stati))[:1] == [COMANDO[1]], nome


@pytest.mark.parametrize(("caso", "anticipo", "letta", "prima", "tempo", "atteso"), [
    ("rilievo_stesso_decimo", 1.0, 0.0, "1|0.0|lettura", "", "0"),
    ("rilievo_tasto_di_prima", 1.5, 0.5, "1|1.5|scheda", "", "0"),
    ("rilievo_tempo_della_vmc", 1.5, 0.5, "", "2.0t", "0"),
    ("regola_lettura_dopo", 1.5, 0.1, "1|0.0|lettura", "", ""),
    ("regola_dopo_il_tempo_della_vmc", 1.5, 0.5, "", "0.4", ""),
])
async def test_q8b4_variabile_uguale_nel_motore_nativo(hass: HomeAssistant, caso: str, anticipo: float, letta: float,
                                                       prima: str, tempo: str, atteso: str) -> None:
    """La variabile ``scelta_fine_congelamento`` resa da Home Assistant e dal codice tradotto della modalità nativa
    (sulla base i «rilievo» danno «»)."""
    stati = _tasto_prima(hass, 1, 0, anticipo, letta, prima=prima, tempo=tempo)
    for entita, stato in stati.items():
        if entita != SOGLIA_GELO:
            hass.states.async_set(entita, stato)
        if entita.startswith("input_boolean."):
            hass.states.async_set(entita.replace("input_boolean.", "binary_sensor."), stato)
    testo = _passo(PASSO)["variables"]["scelta_fine_congelamento"]
    assert _rendi(hass, testo, {}).strip() == atteso, caso
    (funzione,) = [f for f in vars(modelli_nativi).values() if (getattr(f, "sorgente", None) or "").strip() == testo.strip()]
    contesto = Contesto(hass)
    contesto.timer = TimerDelMotore(contesto, {})
    try:
        assert funzione(contesto, {}).strip() == atteso, caso
    finally:
        contesto.timer.ferma()


def test_rilievo_q8b4_testi() -> None:
    """La regola nel codice e nella descrizione della variabile; nessun entity_id nella descrizione."""
    passo = _passo(PASSO)
    assert "(x | float(0) - ora) | round(2) >= 0.05" in passo["variables"]["scelta_fine_congelamento"]
    assert "p[2] == 'scheda' and p[0] == '0000' ~ loop.index0" in passo["variables"]["scelta_fine_congelamento"]
    assert "(x | float(0) - ora) | round(1) < tempo_vmc | round(1)" in passo["variables"]["scelta_fine_congelamento"]
    alias = " ".join(passo["alias"].split())
    assert "nemmeno una lettura nello stesso decimo di secondo del tasto, che può essere di prima" in alias
    assert "o una lettura arrivata meno del tempo impiegato dalla VMC dopo il tasto" in alias
    assert "input_boolean." not in alias and "vmc_master_" not in alias


def test_rilievo_q8b4_copie_nel_rimando() -> None:
    """Le due copie della regola nel Rimando della Scelta (qc1_scelta_prima_dello_zero, qc1_zero_all_inizio): anche lì
    la lettura nello stesso decimo del tasto e quella arrivata meno del tempo della VMC dopo il tasto non contano
    (nessuna copia con la lettura contata dall'ora del tasto)."""
    testo = (PKG / "vmc_master.yaml").read_text(encoding="utf-8")
    assert "ora <= x | float(0) < t_inizio" not in testo
    assert testo.count("{%- if (x | float(0) - ora) | round(2) >= 0.05 and x | float(0) < t_inizio and t_inizio - x | "
                       "float(0) >= 0.05 and not (tempo_vmc > 0 and (x | float(0) - ora) | round(1) < tempo_vmc | "
                       "round(1)) -%}") == 2
    assert testo.count("{%- set tempo_vmc = states('input_text.vmc_master_comandi_in_viaggio').split('|')[0]"
                       ".rstrip('t') | float(-1) -%}") == 2
