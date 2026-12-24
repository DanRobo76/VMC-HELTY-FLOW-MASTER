"""10.3.15 giro 8 (g8-d2, D2-E6): Velocita' 0 scelta all'avvio degli Inquinanti con la Free Cool./Heat. sospesa.

Foglio Logiche E6 e A29 («CON UN'ALLERTA Δ TEMP. O INQUINANTI IN CORSO ... LA VELOCITA' 0 SCELTA ... ANNULLA LA RIPRESA
E A FINE ALLERTA RESTA LA VELOCITA' 0»), A27 N.B. e decisione 2 (lo 0 nello stesso istante dell'avvio vale come scelta
subito dopo l'avvio). Prima (codice 8f13875) la Velocita' 0 scelta nel decimo del comando della Velocita' 1 [Nota 3] o
mentre il comando era in viaggio non era letta come scelta (la VMC esegue prima la Velocita' 1 e poi lo 0: la lettura
vede ancora lo 0), gli Inquinanti la riavviavano a Velocita' 1 e a fine allerta tornava la Free (ripresa): casi del
controllo completo D|HP|SF|CO2|a2|L0.5|card_u|0|18.1 ... 18.4 e L3.7 18.1 ... 18.3 (14 casi, H e C). Gemella del
passo D-G2 del Δ Temp. (giro 7). Il passo e' nel ramo «Velocita' 0 ... (FreeHeating Programmato su On o FreeCooling
Programmato su On)» dell'avvio degli Inquinanti, dopo il ciclo di conferma.
"""
from __future__ import annotations

from pathlib import Path

PKG = Path(__file__).resolve().parents[1] / "custom_components" / "vmc_master" / "package"
TITOLO = "Velocità 0 scelta dall'utente all'avvio dell'allerta Inquinanti con la Free Cool./Heat. sospesa"
RAMO = "Programmato su On o FreeCooling Programmato su On) e Spia"


def _testo() -> str:
    return (PKG / "vmc_master_automazione.txt").read_text(encoding="utf-8")


def test_passo_presente_una_volta_nel_ramo_della_free_sospesa() -> None:
    testo = _testo()
    assert testo.count(TITOLO) == 1
    i = testo.index(TITOLO)
    # il passo chiude il ramo della Free sospesa dell'avvio degli Inquinanti (alias del ramo subito dopo il passo)
    dopo = testo[i : i + 4000]
    assert RAMO in dopo
    assert "Attivazione Automatica VMC per Inquinanti CO2 e/o VOC Rilevati" in testo[i : i + 4500]


def test_condizione_e_azione_del_passo() -> None:
    testo = _testo()
    i = testo.index(TITOLO)
    passo = testo[i : testo.index("alias: >-", i + len(TITOLO) + 10)]
    assert "trigger.id == 'inquinanti_co2_voc_on' and s[0] == '00000'" in passo
    # scelta dopo il comando o nello stesso decimo (decisione 2)
    assert "s[1] | float(0) > ora_prima_del_comando | float(0)" in passo
    assert "(s[1] | float(0) - ora_prima_del_comando | float(0)) | round(1) == 0" in passo
    # solo con la Free sospesa (spie «per programmazione» accese), che si spengono: la ripresa si annulla
    assert passo.count("_un_solo_avvio_per_programmazione_freecooling") == 2
    assert passo.count("_un_solo_avvio_per_programmazione_freeheating") == 2
    assert "action: input_boolean.turn_off" in passo
    # nessun comando alla VMC nel passo
    assert "shell_command" not in passo


def test_descrizione_senza_entita_e_senza_master_minuscolo() -> None:
    testo = _testo()
    i = testo.index(TITOLO)
    descr = testo[i - 40 : testo.index("if:", i)]
    assert "vmc_master_" not in descr and "master" not in descr


# ---------------------------------------------------------------------------------------------------------------------
# D2-A29 (giro 8): Velocita' 0 scelta con la Free sospesa (Umidita' in corso a Velocita' 1 [Nota 3]) dall'App o dal
# telecomando della VMC e letta solo allo scadere dell'attesa della ripresa: la ripresa la vede (A29 «SE SI SCEGLIE
# VELOCITA' 0 NON CAMBIA NULLA ... QUANDO LE CONDIZIONI TORNANO FAVOREVOLI LA VMC RIPRENDE IN FREE COOL./HEAT.»; «CON
# UN'ALLERTA UMIDITA' IN CORSO ... RESTA A VELOCITA' 0 FINO ALLA RIPRESA»). Prima il Rimando della Scelta prendeva il
# comando della ripresa dello stesso decimo per un comando in viaggio e rimandava la Velocita' 0 dopo la fine
# dell'Umidita' (156 casi del controllo completo, D|HP|SF|UMID|a2|L0.5|press|0|94.0 ... 97.8 e L3.7, H e C).


def _rimando() -> str:
    testo = (PKG / "vmc_master.yaml").read_text(encoding="utf-8").replace("\r\n", "\n")
    i = testo.index('alias: "VMC Master - Rimando della Scelta"')
    return testo[i : testo.index('alias: "VMC Master - Letture Ravvicinate"', i)]


def test_rimando_velocita_0_vista_dalla_ripresa_free() -> None:
    r = _rimando()
    assert r.count("zero_vista_dalla_ripresa_free: >-") == 1
    i = r.index("zero_vista_dalla_ripresa_free: >-")
    var = r[i : r.index("in_viaggio: >-", i)]
    assert "codice == '00000' and trigger.to_state.state.split('|')[2] == 'lettura'" in var
    assert "fh.state == 'off' and fc.state == 'off'" in var
    assert "_un_solo_avvio_per_programmazione_freeheating" in var and "_un_solo_avvio_per_programmazione_freecooling" in var
    # il comando della Free (indice 7) dello stesso decimo della lettura non e' in viaggio
    assert ("and not (zero_vista_dalla_ripresa_free and i | int == 7 and c | length >= 8 and 0 <= ((c[i | int] | "
            "float(0)) - ts_scelta) | round(1) <= 0.1)") in r
    assert "letta allo scadere dell'attesa della ripresa" in r and "[Foglio Logiche A29]" in r
