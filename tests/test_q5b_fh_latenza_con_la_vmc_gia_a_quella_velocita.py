"""Quattro scelte Q5b (FH e FJ, 18 casi del primo giro a quattro scelte di GitHub ancora sbagliati sul codice
80543a3): il tempo della VMC non si misura su un comando dell'automazione (o un tasto) mandato con la VMC già letta alla
sua velocità (Registro Comandi e Scelte, valore di ``input_text.vmc_master_comandi_in_viaggio`` scritto alla lettura).

Caso ``T4|UMID|s3|a6|L3.7|press|6|44.0|press|3|44.5|press|0|51.6|press|6|52.1`` (15 casi FH; FJ:
``T4|UMID|s3|a6|L0.5|press|1|44.0|press|3|45.0|card_u|Y|48.1|press|1|49.1``, 3 casi): Umidità partita in moto a
Velocità 3, conferma 3 dell'avvio a 38,0 con la VMC già a 3 (arrivo che non si vede), App 6 letta a 44,0, App 3 letta a
45,0 presa per l'arrivo della conferma (QC11 C) con 7,0 s di tempo; il Rimando della Velocità 6 (comando a 46,0) letto
a 50,0 sembrava troppo presto (meno del tempo meno 1 s), la Velocità 6 dall'App letta a 53,0 diventava il suo arrivo e
si perdeva (finale 0, atteso 6).

Foglio Logiche A27 N.B. «UNA VELOCITA' SCELTA DALL'APP AIR GUARD O DAL TELECOMANDO DELLA VMC UGUALE A QUELLA DI UN
COMANDO DELL'AUTOMAZIONE MANDATO PRIMA DI UN'ALTRA SCELTA DALL'APP PUO' ESSERE PRESA PER L'ARRIVO DI QUEL COMANDO»: la
lettura presa per l'arrivo può essere la scelta dall'App, non il comando; il tempo di risposta del modello
(``_latenza_ha``) salta i comandi mandati con la VMC già alla loro velocità. Correzione: niente tempo misurato se
l'ultima velocità letta prima dell'invio (``ultime_letture_velocita``) è quella del comando; resta il tempo di prima.

Restrizione trovata dalla non regressione: la misura si salta solo se c'è anche una scelta dall'App letta dopo l'invio
(ultima scelta o scelta di prima del Registro con la fonte ``lettura``). Senza, la velocità letta in mezzo è l'arrivo di
un comando o tasto mandato prima, che la VMC esegue prima, e la misura si fa come prima
(``X|CO2|s0|a2|L3.7|card_u|0|24.0|card_u|1|27.1|card_u|3|28.9|press|1|33.9``: tempo 6,8; senza la restrizione restava
5,0 e a fine allerta il tasto 3 risultava portato dalla memoria, finiva a 0, atteso 3).

Le sequenze passano per il Registro nei due modi (``_sequenza``). La prova «rilievo» fallisce sul codice 80543a3 e
passa dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

from homeassistant.core import HomeAssistant

from .test_v10313_registro import IN_VIAGGIO, _sequenza


async def test_rilievo_conferma_con_la_vmc_gia_a_quella_velocita(hass: HomeAssistant, freezer) -> None:
    """VMC letta a 3, comando 3 a 1,0, App 6 letta a 7,0, App 3 letta a 8,0 (presa per l'arrivo del comando): nessun
    tempo misurato (80543a3: «7.0»)."""
    eventi = [("lettura", 0.0, 3), ("comando", 1.0, 3), ("lettura", 7.0, 6), ("lettura", 8.0, 3)]
    assert _sequenza(hass, freezer, eventi)[-1][IN_VIAGGIO] == ""


async def test_controllo_comando_che_cambia_la_velocita(hass: HomeAssistant, freezer) -> None:
    """VMC letta a 0, comando 3 a 1,0 letto a 5,0: il tempo è 4,0 s, come prima."""
    eventi = [("lettura", 0.0, 0), ("comando", 1.0, 3), ("lettura", 5.0, 3)]
    assert _sequenza(hass, freezer, eventi)[-1][IN_VIAGGIO] == "4.0"


async def test_controllo_tasto_dopo_un_tasto_ancora_in_viaggio(hass: HomeAssistant, freezer) -> None:
    """VMC letta a 1, tasto 0 a 24,0, tasto 1 a 27,2 (VMC ancora letta a 1), tasto 3 a 29,0, Velocità 0 letta a 29,0
    (arrivo del tasto 0), Velocità 1 letta a 34,0 (presa per l'arrivo del tasto 1): niente scelta dall'App letta dopo
    l'invio del tasto 1, il tempo si misura come prima (6,8; 41cef00: restava 5,0). Quattro scelte Q9 (Q9A-3): con
    il tempo già noto (4,0) le letture dell'arrivo dei tasti 0 e 1 non lo allungano: resta 4,0; prima 5,0 e 6,8."""
    eventi = [("lettura", 0.0, 0), ("comando", 18.0, 1), ("lettura", 22.0, 1), ("tasto", 24.0, 0), ("tasto", 27.2, 1),
              ("tasto", 29.0, 3), ("lettura", 29.0, 0), ("lettura", 34.0, 1)]
    dopo = _sequenza(hass, freezer, eventi)
    assert dopo[-2][IN_VIAGGIO].split("|")[0] == "4.0"
    assert dopo[-1][IN_VIAGGIO].split("|")[0] == "4.0"
