"""Quattro scelte Q7 (W1): Registro Comandi e Scelte, variabile «spiegata». Un comando o tasto mandato con la sua
velocità già letta (l'ultima lettura prima dell'invio è la sua: il suo arrivo non cambia la lettura) non spiega la
lettura della sua velocità se dopo di lui è in viaggio uno con la stessa velocità mandato con un'altra velocità letta:
la lettura è l'arrivo di quello (la VMC li esegue in ordine; come il modello, ``_latenza_ha``, che misura il tempo della
VMC su quello).

Caso (gemelli larghi del giro Q7a): ``X|CONG|s0|a2|L0.5|card_u|3|12.0|card_u|0|12.5|card_u|6|13.7|press|3|17.7``. Il
comando 0 dell'inizio del Congelamento (10,0, VMC già a 0) restava in dubbio dopo la lettura della Notturna (15,0) e
spiegava la lettura dello 0 (16,0) del comando mandato a 15,0 per la Notturna letta: il tempo della VMC diventava 6
secondi, il tasto 3 delle 12,0 restava in viaggio e la Velocità 3 dall'App letta a 18,0 era presa per il suo arrivo; a
fine allerta tornava la Notturna dell'Ultima Scelta (atteso 3).

Le prove «rilievo» falliscono su c8edf66 e passano dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

from homeassistant.core import HomeAssistant

from .test_v10313_registro import IN_VIAGGIO, INIZIO, SCELTA, _sequenza

I = INIZIO
W1 = [("lettura", 0.0, 0), ("comando", 10.0, 0), ("tasto", 12.0, 3), ("tasto", 12.5, 0), ("tasto", 13.7, 6),
      ("lettura", 15.0, 6), ("comando", 15.0, 0), ("lettura", 16.0, 0)]


async def test_rilievo_lettura_del_comando_mandato_dopo(hass: HomeAssistant, freezer) -> None:
    """La lettura dello 0 a 16,0 è l'arrivo del comando 0 delle 15,0: niente più in viaggio, tempo della VMC 1 secondo
    (c8edf66: 6 secondi, misurato sul comando 0 delle 10,0, e i tasti 3 e 0 ancora in viaggio)."""
    dopo = _sequenza(hass, freezer, W1)
    assert dopo[-1][IN_VIAGGIO] == "1.0"


async def test_rilievo_velocita_dall_app_dopo(hass: HomeAssistant, freezer) -> None:
    """La Velocità 3 letta a 18,0 è una scelta nuova (c8edf66: l'arrivo del tasto 3 delle 12,0, l'Ultima Scelta restava
    la Notturna del tasto delle 13,7)."""
    dopo = _sequenza(hass, freezer, [*W1, ("lettura", 18.0, 3)])
    assert dopo[-1][SCELTA] == f"00003|{I + 18.0}|lettura"


async def test_controllo_senza_il_comando_mandato_dopo(hass: HomeAssistant, freezer) -> None:
    """Senza il comando 0 delle 15,0 la lettura dello 0 resta l'arrivo del primo in viaggio con la Velocità 0 (come
    prima): il tempo della VMC è misurato sul comando delle 10,0."""
    dopo = _sequenza(hass, freezer, [e for e in W1 if e != ("comando", 15.0, 0)])
    assert dopo[-1][IN_VIAGGIO].split("|")[0] == "6.0"


async def test_controllo_mandato_con_un_altra_velocita_letta(hass: HomeAssistant, freezer) -> None:
    """Il comando 0 delle 10,0 mandato con la Velocità 2 letta (non con la sua): spiega lui la lettura dello 0, come
    prima (il comando delle 15,0 resta in viaggio)."""
    eventi = [("lettura", 0.0, 2) if e == ("lettura", 0.0, 0) else e for e in W1]
    dopo = _sequenza(hass, freezer, eventi)
    assert dopo[-1][IN_VIAGGIO].endswith(f"|0@{I + 15.0}")
