"""10.3.15 giro 9 (g9-d, Classe D): Free Cool./Heat. scelta con il comando dell'avviso in viaggio (D_SCELTA_FREE) e
velocità scelta dopo la ripresa in Free alla fine dell'Umidità (decisione 7, decisione 11).

1. D_SCELTA_FREE (Foglio Logiche A29 «SCEGLIENDO FREE COOL./HEAT. CON CONDIZIONI ANCORA SFAVOREVOLI LA VMC TORNA A
   VELOCITA' 0 - TIMING 24 SECONDI»). Prima (codice f89cd5b) la Free scelta dalla finestra Telecomando subito dopo il
   comando dell'avviso (Velocità 0, o Velocità 1 con gli Inquinanti) arrivava alla VMC dopo quel comando: Home
   Assistant leggeva sempre la Free, il sensore dell'avviso non usciva mai dallo stato «Allerta ... in atto», il
   trigger dell'avviso non tornava falso e il suo «for» non ripartiva: la VMC restava in Free per sempre (casi del
   controllo completo D|HP|FS|NESSUNA|a2|L0.5|card_u|7|34.1 ... 34.5, Congelamento 51.1 ... 51.5, Umidità avviata su 0
   64.1 ... 64.5, L3.7, H e C: 42 casi). Ora ognuno dei 4 trigger dell'avviso ha un gemello con lo stesso id che
   scatta dopo la stessa attesa se la Free è stata scelta dalla finestra Telecomando dopo l'ultimo cambio del sensore
   dell'avviso.
2. Umidità partita con la Free sospesa e Free ripresa nell'attesa della fine: la velocità scelta dopo la ripresa
   (finestra Telecomando, anche nello stesso istante del ripristino, decisione 7) non è più la velocità dell'allerta
   (A21 «SE L'UMIDITA' FINISCE PRIMA CHE SIA MEMORIZZATA, RESTA LA VELOCITA' SCELTA», decisione 11 guardata all'istante
   della scelta): prima tornava la Free (D|HP|SF|UMID|a2|L0.5|card_u|1|101.6 ... 102.0, card_u|2|101.6 ... 102.0,
   a0 card_u|0|101.5 ... 102.0, H e C).
"""
from __future__ import annotations

import re
from pathlib import Path

PKG = Path(__file__).resolve().parents[1] / "custom_components" / "vmc_master" / "package"
AVVISI = (
    "TeVsTi Free-Heating -> Imposta Velocità 0",
    "TeVsTi Free-Cooling -> Imposta Velocità 0",
    "TeVsTi Free-Heating e Spia Inquinanti ON",
    "TeVsTi Free-Cooling e Spia Inquinanti ON",
)
US = "(states('input_text.vmc_master_ultima_scelta_utente').split('|') + ['', '0', ''])"
SENS = "states.sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi.last_changed"


def _testo() -> str:
    return (PKG / "vmc_master_automazione.txt").read_text(encoding="utf-8")


def _trigger() -> list[str]:
    testo = _testo()
    blocco = testo[testo.index("\ntriggers:\n") : testo.index("\nconditions:")]
    return re.split(r"\n  - (?=alias: )", blocco)


def test_ogni_avviso_ha_il_gemello_della_free_scelta_in_viaggio() -> None:
    trigger = _trigger()
    for avviso in AVVISI:
        con_id = [t for t in trigger if re.search(rf"\n    id: {re.escape(avviso)}\n", t)]
        assert len(con_id) == 2, avviso
        originale, gemello = con_id
        assert "scelta dalla finestra Telecomando mentre il comando dell'avviso" in gemello
        assert "[Foglio Logiche A29]" in gemello
        # stessa condizione dell'avviso, più la Free della finestra Telecomando scelta dopo l'ultimo cambio dell'avviso
        corpo = originale[originale.index("value_template: |") : originale.index(f"    id: {avviso}")]
        nuove = (f"      and {US}[0] == '00007'\n"
                 f"      and {US}[2] == 'scheda'\n"
                 f"      and {US}[1] | float(0) > as_timestamp({SENS}, 0) | round(1)\n")
        assert nuove in gemello
        # tolte le 3 righe nuove (prima della guardia del riallineamento, in fondo) resta la condizione dell'avviso
        assert gemello[gemello.index("value_template: |") : gemello.index(f"    id: {avviso}")].replace(nuove, "") == corpo
        # stessa attesa dell'avviso
        attesa = re.search(r"\n    for:\n      seconds: (.+)\n", originale).group(1)
        assert re.search(r"\n    for:\n      seconds: (.+)\n", gemello).group(1) == attesa
        assert "entity_id" not in gemello.split("value_template")[0]


def test_ricontrollo_in_coda_dell_avviso_invariato() -> None:
    """Il ricontrollo dell'evento in coda resta quello dell'avviso (stesso id): allo scadere la VMC deve essere ancora
    in Free con le condizioni sfavorevoli."""
    testo = _testo()
    for avviso in AVVISI:
        assert testo.count(f"trigger.id == '{avviso}'") == 1


def test_velocita_1_dopo_la_ripresa_e_una_scelta() -> None:
    testo = _testo()
    i = testo.index("velocita_1_della_free_sospesa: >-")
    var = testo[i : testo.index("alias: >-", i)]
    assert "and not (scelta[0] == '00001' and scelta[1] | float(0) > ripresa)" in var
    assert "{%- set ripresa = [as_timestamp(" in var


def test_velocita_dell_allerta_dopo_la_ripresa_non_torna_alla_free() -> None:
    testo = _testo()
    i = testo.index("          velocita_tenuta: >-")
    var = testo[i : testo.index("comando_tenuto:", i)]
    assert "{%- set ripresa_free = [" in var
    # TRE SCELTE T2 (R1-CS): il Registro delle letture vuoto vale come 8 ore a 0 (prima «r | length == 8 and ...»)
    assert "and r[7] | float(0) >= ripresa_free\n                  and ts > ripresa_free -%}\n              {%- set allerta = [] -%}" in var
    # la regola vale solo per la fine dell'Umidità
    assert "{%- if evento == 'spia_umidita_off'\n                  and is_state(" in var


def test_memoria_free_accesa_all_avvio_e_umidita_partita_in_moto() -> None:
    testo = _testo()
    # 10.3.15 giro 16 (g16-u): la regola «Umidità partita in moto» è passata nella variabile «umidita_partita_in_moto»
    # (una scelta in un posto), che la velocità di avvio usa
    i = testo.index("      umidita_partita_in_moto: >-")
    var = testo[i : testo.index("    alias: >-", i)]
    assert "or (loop.index0 == 6 and (as_timestamp(m.last_changed, 0) - t0) | abs <= 1))) -%}" in var
    j = testo.index("      umidita_velocita_di_avvio: >-")
    assert "umidita_partita_in_moto" in testo[j : testo.index("    alias: >-", j)]
