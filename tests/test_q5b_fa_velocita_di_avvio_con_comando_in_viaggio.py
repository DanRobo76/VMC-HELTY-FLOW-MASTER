"""Quattro scelte Q5b (FA, 81 casi del primo giro a quattro scelte di GitHub ancora sbagliati sul codice 80543a3): la
velocità di avvio dell'Umidità partita da Velocità 0, scelta nell'attesa della fine con un comando dell'automazione con
un'altra velocità ancora in viaggio, si rimanda (Rimando della Scelta, passo «Velocità dell'allerta ... scelta
nell'attesa della fine allerta -> niente da rimandare»).

Caso tipo ``T4|UMID|s0|a6|L3.7|card_u|0|44.0|press|1|49.3|press|0|56.4|press|6|58.1`` (81 casi, App o tasto):
la Notturna (velocità di avvio) scelta a 58,1 nell'attesa della fine con un comando dell'automazione con un'altra
velocità ancora in viaggio (la copia della memoria o il rimando della scelta di prima): il comando arriva dopo la
scelta e la cancella, e il passo diceva «niente da rimandare» (decisione 11: la velocità dell'allerta nell'attesa della
fine non cambia nulla), con il finale alla velocità del comando invece della Notturna.

Foglio Logiche A27 N.B. «UNA VELOCITA' SCELTA MENTRE UN COMANDO DELL'AUTOMAZIONE E' ANCORA IN VIAGGIO VERSO LA VMC NON
VIENE CANCELLATA: QUANDO IL COMANDO E' ARRIVATO LA SCELTA VIENE RIMANDATA». Correzione: la condizione del passo esclude
anche ``avvio_umidita and in_viaggio | length > 0``. La prova è sul testo del package (il comportamento è provato dal
simulatore: 81 casi su 81 giusti); fallisce sul codice 80543a3 e passa dopo.
"""

from __future__ import annotations

from pathlib import Path

PKG = Path(__file__).parent.parent / "custom_components" / "vmc_master" / "package"


def test_rilievo_velocita_di_avvio_con_comando_in_viaggio() -> None:
    testo = (PKG / "vmc_master.yaml").read_text(encoding="utf-8")
    # quattro scelte Q6 (Q6C-10): solo se il rimando parte prima della fine dell'Umidità (l'attesa dell'arrivo, 8 s
    # dall'ultimo invio, finisce almeno 1 s prima: tests/test_q6c_r2u_rimando_e_fine_umidita.py); prima con ogni comando
    # in viaggio; quattro scelte Q7 (Q7B-3): e il rimando non parte prima del passo («as_timestamp(now())»: con l'attesa
    # dell'arrivo già finita alla scelta parte adesso); prima «((invio_in_viaggio | float(0)) + 8 - fine_umidita)»
    assert testo.count("or copia_dopo_lo_scadere or avvio_umidita and in_viaggio | length > 0 and ([(invio_in_viaggio"
                       " | float(0)) + 8, as_timestamp(now())] | max - fine_umidita) | round(1) < -1 or not ((allerta_scelta") == 1
    assert testo.count("or copia_dopo_lo_scadere or not ((allerta_scelta") == 0
