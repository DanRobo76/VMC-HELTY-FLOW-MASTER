"""Tre scelte T3 (s2-2): Rimando della Scelta con un tasto della finestra Telecomando, il comando dell'automazione
mandato prima del tasto e già arrivato non è in viaggio.

Foglio Logiche A27 N.B.: «UNA VELOCITA' SCELTA MENTRE UN COMANDO DELL'AUTOMAZIONE E' ANCORA IN VIAGGIO VERSO LA VMC
NON VIENE CANCELLATA: QUANDO IL COMANDO E' ARRIVATO LA SCELTA VIENE RIMANDATA»; A21 (note): «UN TASTO DELLA FINESTRA
TELECOMANDO PREMUTO DURANTE L'UMIDITA' (PARTITA DA QUALSIASI VELOCITA') VALE COME SCELTA ANCHE SE HOME ASSISTANT NON
L'HA LETTO».

Caso della Classe T del controllo completo (simulatore, base 91fcca6):
``T|UMID|s0|a6|L3.7|card_u|0|44.0|card_u|3|44.5|press|3|47.4``: VMC lenta (3,7 s), l'Umidità parte a 38,0 s e manda
la Notturna (6), eseguita a 41,7 s e letta a 42,0 s; tasti 0 (44,0 s) e 3 (44,5 s) della finestra Telecomando,
eseguiti a 47,7 s e 48,2 s; Velocità 3 dall'App a 47,4 s. Il Rimando della Scelta partito con il tasto 3 contava in
viaggio il comando 6 dell'Umidità solo per l'ora (6,5 s prima del tasto, finestra di 8 s), anche se la VMC l'aveva già
eseguito e Home Assistant l'aveva letto (42,0 s) e il Registro non lo teneva più in viaggio; alla rilettura (46,0 s)
la VMC era ancora a 6 (tasti non ancora eseguiti) e il Rimando rimandava il tasto 3 (46,5 s). Il Registro spiegava
poi la Velocità 3 dell'App con l'arrivo di quel comando, la Velocità 0 del tasto diventava una scelta dall'App e a
55,0 s il Rimando riportava la VMC a 0 fino alla fine invece che a 3.

Correzione (``vmc_master.yaml``, Rimando della Scelta, variabile ``in_viaggio`` all'avvio e calcolata di nuovo dopo
1 secondo): con un tasto della finestra Telecomando non è in viaggio un comando dell'automazione la cui velocità è
stata letta almeno un decimo di secondo dopo il suo ultimo invio e non dopo il tasto, senza copie ancora in viaggio nel
Registro: la VMC esegue i comandi in ordine e quel comando non può più cancellare il tasto. Con una scelta dall'App o
dal telecomando della VMC (finestra di 13 s), con il comando ancora in viaggio nel Registro, letto prima del suo invio
o nello stesso decimo, il comando resta in viaggio come prima.

Prove con i modelli resi da Home Assistant e dal codice tradotto della modalità nativa (``_rendi``). Le prove
«rilievo» falliscono sulla base 91fcca6 e passano dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

import time

import pytest
from homeassistant.core import HomeAssistant

from tests.test_v10312_rimando import COMANDI, IN_VIAGGIO, LETTURE, _rendi, _rimando, _Stato


def _ricalcolato() -> str:
    """La variabile ``in_viaggio`` calcolata di nuovo dopo l'attesa di 1 secondo (passo «Comandi in viaggio al
    momento della scelta»)."""
    (passo,) = [p for p in _rimando()["actions"] if "variables" in p and "in_viaggio" in p["variables"]
                and "zero_in_uso_all_avvio" in p["variables"]]
    return passo["variables"]["in_viaggio"]


def _in_viaggio(hass: HomeAssistant, *, scelta: int = 3, fonte: str = "scheda", comando: int = 6,
                inviato: float = 6.5, letto: float | None = 2.5, viaggio: str = "0@-0.5|3@0",
                ricalcolato: bool = False) -> str:
    """``in_viaggio`` del Rimando partito con la scelta ``scelta`` (``fonte``) di ora. Ultimo comando
    dell'automazione ``comando`` mandato ``inviato`` s prima della scelta e letto ``letto`` s prima della scelta
    (None: mai letto); ``viaggio``: comandi e tasti nel Registro (velocità@secondi rispetto alla scelta, «@» in fondo = in dubbio)."""
    ts = round(time.time(), 1)
    hass.states.async_set(COMANDI, "|".join(str(round(ts - inviato, 1)) if i == comando else "0.0" for i in range(8))
                          + "|" + "|".join("0.0" for _ in range(8)))
    letture = ["0.0"] * 8
    letture[0] = str(round(ts - 12.0, 1))
    if letto is not None:
        letture[comando] = str(round(ts - letto, 1))
    hass.states.async_set(LETTURE, "|".join(letture))
    parti = []
    for e in viaggio.split("|") if viaggio else []:
        v, t, *dubbio = e.split("@")
        parti.append(f"{v}@{round(ts + float(t), 1)}" + ("@" if dubbio else ""))
    hass.states.async_set(IN_VIAGGIO, "|".join(["4.0", *parti]))
    valori = {"trigger": {"from_state": _Stato(f"00000|{round(ts - 0.5, 1)}|scheda"),
                          "to_state": _Stato(f"0000{scelta}|{ts}|{fonte}")},
              "codice": f"0000{scelta}", "indice": scelta, "ts_scelta": ts}
    if not ricalcolato:
        return _rendi(hass, _rimando()["variables"]["in_viaggio"], valori).strip()
    valori.update({"in_viaggio": [], "zero_in_uso_all_avvio": False, "zero_vista_dalla_ripresa_free": False})
    return _rendi(hass, _ricalcolato(), valori).strip()


# ------------------------------------------------------------------------------------------------------- rilievo
@pytest.mark.parametrize("ricalcolato", [False, True])
async def test_rilievo_comando_arrivato_prima_del_tasto(hass: HomeAssistant, ricalcolato: bool) -> None:
    """Il caso in piccolo: comando 6 dell'Umidità mandato 6,5 s prima del tasto 3 e letto 2,5 s prima, nel Registro
    solo i tasti 0 e 3: non è in viaggio (sulla base 91fcca6: [6], il tasto 3 si rimandava)."""
    assert _in_viaggio(hass, ricalcolato=ricalcolato) == "[]"


@pytest.mark.parametrize(("nome", "argomenti"), [
    ("VMC veloce: comando 1 s prima, letto 0,5 s prima", dict(comando=1, inviato=1.0, letto=0.5)),
    ("comando letto nello stesso decimo del tasto", dict(comando=1, inviato=4.0, letto=0.0)),
    ("tasto 0 dopo il comando 3 già letto", dict(scelta=0, comando=3, inviato=7.9, letto=4.2, viaggio="0@0")),
    ("Registro vuoto", dict(viaggio="")),
])
async def test_rilievo_altri_comandi_arrivati(hass: HomeAssistant, nome: str, argomenti: dict) -> None:
    assert _in_viaggio(hass, **argomenti) == "[]", nome


# ------------------------------------------------------------------------------------------------------ controllo
@pytest.mark.parametrize(("nome", "argomenti", "atteso"), [
    # scelta dall'App o dal telecomando della VMC: come prima (finestra di 13 s, la lettura può essere il comando)
    ("scelta dall'App", dict(fonte="lettura"), "[6]"),
    # il Registro tiene ancora in viaggio una copia del comando (ciclo di conferma): come prima
    ("comando ancora in viaggio nel Registro", dict(viaggio="6@-6.5|0@-0.5|3@0"), "[6]"),
    ("copia in dubbio", dict(viaggio="6@-1.0@|3@0"), "[6]"),
    # velocità del comando mai letta dopo l'invio (letta prima o nello stesso decimo): come prima
    ("mai letto", dict(letto=None), "[6]"),
    ("letto prima dell'invio", dict(letto=8.0), "[6]"),
    ("letto nello stesso decimo dell'invio", dict(letto=6.5), "[6]"),
    # comando più vecchio della finestra di 8 s: non in viaggio come prima
    ("comando di 9 s prima", dict(inviato=9.0, letto=None), "[]"),
    # comando con la velocità del tasto: non conta come prima
    ("comando con la velocità del tasto", dict(comando=3, letto=None), "[]"),
])
async def test_controllo_come_prima(hass: HomeAssistant, nome: str, argomenti: dict, atteso: str) -> None:
    assert _in_viaggio(hass, **argomenti) == atteso, nome


async def test_controllo_ricalcolato_lettura_dopo_il_tasto(hass: HomeAssistant) -> None:
    """Dopo 1 secondo: la velocità del comando letta dopo il tasto (la VMC lenta l'ha eseguito dopo il tasto) non lo
    toglie dal viaggio."""
    assert _in_viaggio(hass, inviato=2.0, letto=-0.8, ricalcolato=True) == "[6]"
