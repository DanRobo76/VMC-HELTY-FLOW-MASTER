"""L'elenco dei nomi cambiati (NOMI_NATIVI.md) è quello generato; i README non hanno più il riepilogo."""

from __future__ import annotations

from collections import Counter

import pytest

from custom_components.vmc_master.nativa import segnale

from .genera_elenco_nomi import (
    DOPO_LA_BETA,
    INTERNA,
    PAGINA,
    README,
    SEGNAPOSTO,
    TOLTA,
    gruppi,
    pagina,
    riepiloghi_nel_testo,
    voci,
    voci_nuove,
    voci_segnale_luminoso,
    voci_tolte,
)

RIGENERA = (
    "rigenerare con: /home/user/hat/bin/python -m tests.nativa.genera_elenco_nomi"
)


def test_pagina_aggiornata() -> None:
    """NOMI_NATIVI.md è esattamente quello che scrive il generatore."""
    assert PAGINA.read_text(encoding="utf-8") == pagina(), RIGENERA


@pytest.mark.parametrize("percorso", README, ids=("README.md", ".github/README.md"))
def test_readme_senza_passaggio_dalla_beta(percorso) -> None:
    """9.0.0b45: le guide non hanno più la sezione «Passaggio dalla beta» né il riepilogo
    dei nomi (l'elenco resta in NOMI_NATIVI.md, aperto dalla riparazione)."""
    testo = percorso.read_text(encoding="utf-8")
    assert riepiloghi_nel_testo(testo) == []
    assert "Passaggio dalla beta" not in testo
    assert "Switching from the beta" not in testo
    assert "NOMI_NATIVI" not in testo


def test_conteggi() -> None:
    """348 voci: 172 impostazioni che cambiano dominio, 34 timer che diventano sensori,
    25 pulsanti (13 script e 12 comandi), 114 interne (73 valori e 38 script, cioè le 108
    del solo elenco «Pulisci cronologia», più 3 comandi di shell; 10.3.7: +1 valore, i
    contesti delle ultime corse della finestra Opzioni, 10.3.12: +1 valore, la data dei
    totali dell'aria scambiata, 10.3.13: +1 valore, i comandi in viaggio verso la VMC, e tre
    scelte T2 (r2): +1 valore, la scelta di velocità dell'utente di prima, quattro scelte Q2
    (D2): +1 valore, l'evento allo scadere di un'attesa dell'automazione, e quattro scelte Q4 (U1):
    +1 valore, l'ora dell'avvio dell'Umidità partita in moto, che nessuna beta ha
    avuto: nella pagina 108 e 67 valori, ``DOPO_LA_BETA``), 3 tolte; con le tolte
    anche un sensore e un'automazione, che non sono fra le 348 (b46: il campo «Cambia IP
    VMC» e chi lo serve); 12 nuove, che prima non c'erano (10.1: «Seleziona Voce Notifiche
    Audio»; 10.2: «Seleziona Nome Voce»; 10.3: le 10 entità del Segnale Luminoso)."""
    tutte = voci()
    assert len(tutte) == 348  # quattro scelte Q4 (U1): + l'avvio dell'Umidità partita in moto; quattro scelte Q2 (D2): + l'evento allo scadere di un'attesa dell'automazione
    impostazioni, timer, pulsanti, interne, tolte, nuove = (g.voci for g in gruppi(tutte))
    assert Counter((v.dominio, v.domani) for v in impostazioni) == {
        ("input_boolean", "switch"): 37,
        ("input_boolean", "binary_sensor"): 77,
        ("input_number", "number"): 10,
        ("input_number", "sensor"): 1,
        ("input_select", "select"): 14,
        ("input_select", "sensor"): 1,
        ("input_text", "text"): 1,
        ("input_text", "sensor"): 1,
        ("input_datetime", "time"): 30,
    }
    assert len(impostazioni) == 172
    assert Counter((v.dominio, v.domani) for v in timer) == {("timer", "sensor"): 34}
    assert Counter(v.dominio for v in pulsanti) == {"script": 13, "shell_command": 12}
    assert Counter(v.dominio for v in interne) == {
        "input_number": 32,
        "input_text": 34,
        "input_boolean": 1,
        "script": 38,
        "shell_command": 3,
    }
    valori = [v for v in interne if v.dominio not in ("script", "shell_command")]
    script = [v for v in interne if v.dominio == "script"]
    assert (len(valori), len(script), len(valori) + len(script), len(interne)) == (
        67,
        38,
        105,
        108,
    )
    # con le voci che nessuna beta ha avuto (10.3.7, 10.3.12, 10.3.13, tre scelte T2 e quattro scelte Q2 e Q4, solo
    # interne): le 114 della fase 1
    dopo = [v for v in tutte if v.chiave in DOPO_LA_BETA]
    assert sorted(v.oggi_per_vmc("zeta") for v in dopo) == [
        "input_text.vmc_zeta_avvio_umidita_in_moto",
        "input_text.vmc_zeta_comandi_in_viaggio",
        "input_text.vmc_zeta_data_totali_aria_scambiata",
        "input_text.vmc_zeta_evento_allo_scadere",
        "input_text.vmc_zeta_scelta_di_prima",
        "input_text.vmc_zeta_ultime_aperture_finestra_opzioni",
    ]
    assert all(v.interna for v in dopo) and sum(v.interna for v in tutte) == 114  # quattro scelte Q4 (U1): + l'avvio dell'Umidità partita in moto; quattro scelte Q2 (D2): + l'evento allo scadere di un'attesa dell'automazione
    assert sum(v.tolta for v in tutte) == 3
    assert sorted(v.oggi_per_vmc("zeta") for v in tolte) == [
        "automation.vmc_zeta_cambio_ip_vmc_riavvio_di_h_a",
        "input_text.vmc_zeta_ip_insert",
        "input_text.vmc_zeta_ip_insert_esito",
        "sensor.vmc_zeta_verifica_ip_inserito",
        "shell_command.vmc_zeta_aggiorna_indirizzo_ip",
    ]
    assert all(v.domani == TOLTA and v.domani_per_vmc("zeta") is None for v in tolte)
    assert [(v.domani_per_vmc("zeta"), v.nome, v.nuova) for v in nuove] == [
        ("select.vmc_zeta_selected_tts_engine", "Seleziona Voce Notifiche Audio", True),
        ("select.vmc_zeta_selected_tts_voice", "Seleziona Nome Voce", True),
        *((v.domani_per_vmc("zeta"), v.nome, True) for v in voci_segnale_luminoso()),
    ]
    assert not any(v.nuova for v in tutte) and not set(nuove) & set(tutte)
    # nessuna voce nuova ha l'entity_id nativo di una voce di oggi
    native = {v.domani_per_vmc("zeta") for v in tutte} - {None}
    assert not native & {v.domani_per_vmc("zeta") for v in nuove}


def test_voce_nuova_nella_pagina() -> None:
    """Le voci nuove non hanno un nome di oggi: «–» al suo posto; il nome della voce
    (10.2) subito dopo la voce (10.1)."""
    righe = pagina().split("\n")
    assert "| Voci nuove (prima non c'erano) / New items (not there before) | 12 |" in righe
    assert "### – → `select` (4)" in righe
    voce = righe.index(
        "| – | `select.vmc_‹nome›_selected_tts_engine` | Seleziona Voce Notifiche Audio |"
    )
    assert righe[voce + 1] == (
        "| – | `select.vmc_‹nome›_selected_tts_voice` | Seleziona Nome Voce |"
    )


def test_segnale_luminoso() -> None:
    """10.3: le 10 entità del Segnale Luminoso vengono da ``nativa/segnale.py`` (ENTITA,
    NOME_*, entity_id), nell'ordine di ENTITA, con i nomi della specifica."""
    nuove = voci_segnale_luminoso()
    assert [v.domani_per_vmc("zeta") for v in nuove] == segnale.entita_della_vmc("zeta")
    assert [(v.domani_per_vmc("zeta"), v.nome) for v in nuove] == [
        ("switch.vmc_zeta_opzione_finestra_segnale_luminoso", "Finestra Segnale Luminoso"),
        ("switch.vmc_zeta_segnale_luminoso", "Invio Segnale Luminoso"),
        ("select.vmc_zeta_selected_light_entity", "Seleziona Lampadina Segnale Luminoso"),
        ("select.vmc_zeta_segnale_luminoso_stati", "Segnale Luminoso - Stati Segnalati"),
        ("number.vmc_zeta_segnale_luminoso_luminosita", "Luminosità Lampadina"),
        ("time.vmc_zeta_segnale_luminoso_start_time", "Segnale Luminoso - Ora Inizio"),
        ("time.vmc_zeta_segnale_luminoso_end_time", "Segnale Luminoso - Ora Fine"),
        ("sensor.vmc_zeta_segnale_luminoso_in_corso", "Segnale Luminoso in Corso"),
        ("button.vmc_zeta_segnale_luminoso_prova", "VMC {Nome} - Prova Segnale Luminoso"),
        ("button.vmc_zeta_segnale_luminoso_profilo", "VMC {Nome} - Profilo Segnale Luminoso"),
    ]
    assert all(v.nuova and v.dominio == v.domani for v in nuove)


def test_segnale_luminoso_nella_pagina() -> None:
    """Nella pagina le entità del Segnale Luminoso sono divise per dominio, con «–» al posto
    del nome di oggi e ‹nome› al posto del nome della VMC; i due select dopo quelli della
    voce delle Notifiche Audio."""
    righe = pagina().split("\n")
    for titolo in ("### – → `switch` (2)", "### – → `number` (1)", "### – → `time` (2)",
                   "### – → `sensor` (1)", "### – → `button` (2)"):
        assert righe.count(titolo) == 1, titolo
    voce = righe.index(
        "| – | `select.vmc_‹nome›_selected_tts_voice` | Seleziona Nome Voce |"
    )
    assert righe[voce + 1 : voce + 3] == [
        "| – | `select.vmc_‹nome›_selected_light_entity` | Seleziona Lampadina Segnale Luminoso |",
        "| – | `select.vmc_‹nome›_segnale_luminoso_stati` | Segnale Luminoso - Stati Segnalati |",
    ]
    for riga in (
        "| – | `switch.vmc_‹nome›_segnale_luminoso` | Invio Segnale Luminoso |",
        "| – | `sensor.vmc_‹nome›_segnale_luminoso_in_corso` | Segnale Luminoso in Corso |",
        "| – | `button.vmc_‹nome›_segnale_luminoso_prova` | VMC ‹nome› - Prova Segnale Luminoso |",
    ):
        assert righe.count(riga) == 1, riga


def test_segnale_luminoso_cambiato_ferma_il_generatore(monkeypatch) -> None:
    """Un'entità di ENTITA senza la sua costante OGGETTO_* (o il contrario), o un entity_id
    di un'altra forma, ferma il generatore."""
    monkeypatch.setattr(segnale, "ENTITA", segnale.ENTITA[:-1])
    with pytest.raises(ValueError, match="non coincidono"):
        voci_segnale_luminoso()
    monkeypatch.undo()
    monkeypatch.setattr(segnale, "entity_id", lambda d, o, n: f"{d}.{n}_{o}")
    with pytest.raises(ValueError, match="cambiato forma"):
        voci_segnale_luminoso()


def test_voci_tolte_tutte_in_tabelle() -> None:
    """Una voce tolta della fase 1 che non è in tabelle.TOLTE ferma il generatore."""
    tutte = voci()
    voce = next(v for v in tutte if v.interna)
    finta = type(voce)(voce.chiave, TOLTA, voce.nome)
    with pytest.raises(ValueError, match="TOLTE"):
        voci_tolte([*tutte, finta])


def test_ogni_voce_in_un_solo_gruppo() -> None:
    """I gruppi coprono tutte le voci, ognuna una volta sola (con le tolte che non sono
    nella fase 1; 10.3.11: senza quelle che nessuna beta ha avuto)."""
    chiavi = [v.chiave for g in gruppi() for v in g.voci]
    tutte = (
        {v.chiave for v in voci()} - DOPO_LA_BETA
        | {v.chiave for v in voci_tolte()}
        | {v.chiave for v in voci_nuove()}
    )
    assert sorted(chiavi) == sorted(tutte)


def test_stesso_oggetto_dopo_il_punto() -> None:
    """Domani cambia solo il dominio: l'oggetto dopo il punto resta (decisione approvata)."""
    for voce in voci():
        oggi, domani = voce.per_vmc("zeta")
        assert oggi == f"{voce.dominio}.vmc_zeta_{voce.oggetto}"
        if voce.domani in (INTERNA, TOLTA):
            assert domani is None
        else:
            assert domani == f"{voce.domani}.vmc_zeta_{voce.oggetto}"


def test_nessun_nome_di_vmc_nella_pagina() -> None:
    """Nella pagina il nome della VMC è sempre ‹nome› (mai «master» dentro un entity_id o un
    nome), salvo la frase che spiega che la prima VMC si chiama `master`."""
    righe = pagina().split("\n")
    with_master = [r for r in righe if "master" in r.lower() and "VMC Master" not in r]
    assert all("`master`" in r for r in with_master), with_master
    assert sum(SEGNAPOSTO in r for r in righe) >= 343
