"""10.3.15, giro 2, punto 4 (Q6 del controllo completo, proposta A): Δ Temp. e Lim. Δ PdR, la VMC torna alla velocità
dell'allerta dopo una scelta subito o al più tardi quando la nuova velocità è memorizzata.

Foglio Logiche D6: «LA NUOVA VELOCITA' VIENE MEMORIZZATA - TIMING 4 SECONDI E IMPOSTATA A FINE ALLERTA ... INTANTO LA VMC
TORNA A VELOCITA' 1»; F6: «LA VMC VIENE RIPORTATA A VELOCITA' 0; LA VELOCITA' SCELTA VIENE MEMORIZZATA (16 SECONDI) E
RIPRISTINATA A FINE ALLERTA». Proposta A del punto 4 (raccomandata): «SUBITO O AL PIU' TARDI QUANDO LA NUOVA VELOCITA' E'
MEMORIZZATA».

Esempi della Classe A del controllo completo (codice unito 1481996, simulatore):
- ``A|DELTA|s4|a2|L0.5|press|2|20.0``: VMC a 4, Δ Temp. a 14,0 s (VMC a 1); a 19,0 s il trigger di memoria della
  Velocità 1 ripete il comando 1 (la VMC è già a 1); a 20,0 s Velocità 2 dall'App, letta a 20,0 s; il trigger di memoria
  della Velocità 2 scatta a 24,0 s, ma la VMC torna a 1 solo a 32,0 s (8 s dopo la memorizzazione);
- ``A|DELTA|s4|a2|L3.7|press|2|25.7``: VMC lenta; comando 1 ripetuto a 22,0 s ed eseguito a 25,7 s, nello stesso istante
  la Velocità 2 dall'App (letta a 26,0 s); memoria a 30,0 s, ma la VMC resta a 2 fino alla fine (rientro a 34,0 s).

Causa: il primo passo dell'automazione principale, «Rilettura della velocità allo scadere di un'attesa» (b38), aspetta
l'ultimo comando dell'automazione non ancora letto dopo l'invio (rilettura ogni 2 s, al massimo 12 s dall'invio). Il
comando 1 del Δ (avvio o ripetizione della memoria della Velocità 1) la VMC l'aveva già eseguito, ma Home Assistant non
ha mai letto la Velocità 1 dopo l'invio: la lettura successiva era già la scelta dell'App. Allo scadere della memoria
della scelta la rilettura aspettava fino a 12 s dall'invio del comando 1 (31-32 s; 27 s per il comando d'avvio): il
ritardo dipende dall'istante dell'ultimo comando del Δ e dai passi di 2 s. Se intanto il sensore rientra (34,0 s) la
guardia dell'evento lo scarta: la scelta non si memorizza e la VMC non torna a 1 (1.224 casi, VMC lenta).

Con la VMC già a 1 prima del Δ (s1) il comando d'avvio non cambia la lettura: allo scadere della memoria della Velocità 1
(4 s dall'avvio) la rilettura aspettava il comando 1 fino a 12 s dall'invio con la scelta già letta, e la memoria della
scelta, in coda dietro (modalità queued), partiva solo dopo (84 casi).

Correzione: allo scadere dell'attesa di una memoria del Δ Temp. (trigger ``spia_velocita_X_delta_temp``, anche la
Velocità 1, che ripete il comando 1: con la scelta letta la guardia la scarta subito) o del Lim. Δ PdR senza Inquinanti
(trigger «PdR Vel. X-> Imposta Velocità 0», attesa di 16 s: con l'attesa di base
non arriva mai entro i 12 s della rilettura, ma l'attesa si può accorciare dalla scheda) la rilettura non aspetta il comando dell'allerta con la sua velocità (1 del Δ Temp., 0 del Lim. Δ PdR) se la velocità letta
è la scelta dell'utente (Ultima Scelta dalla lettura, stessa velocità) letta dopo l'invio del comando: la VMC l'aveva già
eseguito o lo eseguirà comunque, e l'evento manda lo stesso comando. Con la velocità letta prima dell'invio (la VMC non ha
ancora eseguito il comando d'avvio), con un altro comando, con un tasto della finestra Telecomando, con gli altri eventi
(avvio del Δ Temp., avvio del Lim. Δ PdR, fine allerta, Inquinanti, Umidità, Lim. Δ PdR con gli Inquinanti in corso)
si aspetta come prima. Unione con il punto 1 (giro 2, g2-pdr): l'avvio del Lim. Δ PdR è un solo trigger («PdR Avvio ->
Imposta Velocità 0», memoria della velocità in uso, prima «PdR Vel. 0 -> Spia PdR Velocità 0» e i «PdR Vel. X» anche
all'avvio) e i «PdR Vel. X» scattano solo con l'allerta in corso: l'avvio aspetta come l'avvio del Δ Temp.

Le prove «rilievo» falliscono sul codice unito 1481996 e passano dopo; le prove «regola» passano su tutti e due. La
condizione è resa da Home Assistant e dal motore nativo (``_rendi``: stesso risultato).
"""

from __future__ import annotations

import time
from datetime import datetime, timedelta, timezone

import pytest
from homeassistant.core import HomeAssistant

from tests.test_v10312_rimando import COMANDI, GREZZA, SCELTA, _automazione, _rendi
from tests.test_v10314_rimando_registro import _cerca

LETTURE = "input_text.vmc_master_ultime_letture_velocita"
IP_INTERFACCIA = "sensor.vmc_master_status_ip_interfaccia"

DELTA = ["spia_velocita_0_delta_temp", "spia_velocita_2_delta_temp", "spia_velocita_3_delta_temp",
         "spia_velocita_4_delta_temp", "spia_velocita_notturna_delta_temp", "spia_velocita_iperventilazione_delta_temp",
         "spia_velocita_Free Cooling_delta_temp"]
PDR = ["PdR Vel. 1-> Imposta Velocità 0", "PdR Vel. 2-> Imposta Velocità 0", "PdR Vel. 3-> Imposta Velocità 0",
       "PdR Vel. 4-> Imposta Velocità 0", "PdR Notturna -> Imposta Velocità 0", "PdR Free-Cooling -> Imposta Velocità 0",
       "PdR Iperventilazione -> Imposta Velocità 0"]
# velocità letta (la scelta) per ogni trigger di memoria: codice della VMC
LETTA = {"spia_velocita_0_delta_temp": 0, "spia_velocita_2_delta_temp": 2, "spia_velocita_3_delta_temp": 3,
         "spia_velocita_4_delta_temp": 4, "spia_velocita_notturna_delta_temp": 6,
         "spia_velocita_iperventilazione_delta_temp": 5, "spia_velocita_Free Cooling_delta_temp": 7,
         "PdR Vel. 1-> Imposta Velocità 0": 1, "PdR Vel. 2-> Imposta Velocità 0": 2, "PdR Vel. 3-> Imposta Velocità 0": 3,
         "PdR Vel. 4-> Imposta Velocità 0": 4, "PdR Notturna -> Imposta Velocità 0": 6,
         "PdR Free-Cooling -> Imposta Velocità 0": 7, "PdR Iperventilazione -> Imposta Velocità 0": 5}


def _rilettura() -> str:
    """La condizione del ciclo «Ultimo comando mandato alla VMC ... rilettura ogni 2 s» allo scadere di un'attesa."""
    trovato = _cerca(_automazione()["actions"], lambda d: "repeat" in d
                     and "Ultimo comando mandato alla VMC" in str(d.get("alias", "")))
    assert trovato is not None
    return str(trovato["repeat"]["while"][0]["value_template"])


def _aspetta(hass: HomeAssistant, freezer, evento: str, *, comando: int, letta: int, scelta: str | None = None,
             scelta_dopo: float = 1.0, fonte: str = "lettura", inviato: float = 5.0, indice: int = 1,
             attesa: float = 4.0) -> bool:
    """Passaggio di ``evento`` (trigger con un'attesa di ``attesa`` s) alla prima rilettura, ora. Ultimo comando
    dell'automazione: ``comando``, mandato ``inviato`` s fa e mai letto dopo l'invio (la Velocità ``comando`` è stata
    letta l'ultima volta 4 s prima dell'invio); VMC letta alla Velocità ``letta``; Ultima Scelta ``scelta`` (di base la
    velocità letta) dalla ``fonte``, registrata ``scelta_dopo`` s dopo l'invio del comando (negativo: prima).
    Vero = la rilettura aspetta il comando (2 s)."""
    adesso = int(time.time()) + 0.33
    freezer.move_to(datetime.fromtimestamp(adesso, tz=timezone.utc))
    hass.states.async_set(IP_INTERFACCIA, "ON-Line")
    invio = round(adesso - inviato, 1)
    hass.states.async_set(GREZZA, f"VMGH,0000{letta},0")
    hass.states.async_set(COMANDI, "|".join(str(invio if i == comando else 0.0) for i in range(8)))
    letture = [0.0] * 8
    letture[comando] = round(invio - 4, 1)
    letture[letta] = round(invio + scelta_dopo, 1)
    hass.states.async_set(LETTURE, "|".join(str(x) for x in letture))
    codice = scelta if scelta is not None else f"0000{letta}"
    hass.states.async_set(SCELTA, f"{codice}|{round(invio + scelta_dopo, 1)}|{fonte}")
    trigger = {"platform": "template", "id": evento, "for": timedelta(seconds=attesa)}
    return _rendi(hass, _rilettura(), {"trigger": trigger, "repeat": {"index": indice}, "qc5_ora_dello_scadere": 0}).strip().lower() == "true"


# --------------------------------------------------------------------------------------------- 1. Δ Temp.: rilievo
@pytest.mark.parametrize("evento", DELTA)
@pytest.mark.parametrize("scelta_dopo", [0.1, 1.0, 4.0])
async def test_rilievo_memoria_della_scelta_del_delta_non_aspetta_il_comando_1(hass: HomeAssistant, freezer,
                                                                                 evento: str, scelta_dopo: float) -> None:
    """A|DELTA|s4|a2|L0.5|press|2|20.0 in piccolo: comando 1 del Δ mandato 5 s fa e mai letto, la scelta dell'App letta
    dopo l'invio; allo scadere della memoria (4 s) la rilettura non aspetta il comando 1: l'evento memorizza la scelta e
    riporta subito la VMC a 1 (su 1481996 aspettava fino a 12 s dall'invio)."""
    assert _aspetta(hass, freezer, evento, comando=1, letta=LETTA[evento], scelta_dopo=scelta_dopo) is False


async def test_rilievo_scelta_segnata_per_il_delta(hass: HomeAssistant, freezer) -> None:
    """La stessa scelta con il segno del Rimando («CODICE|ORA|FONTE|delta») o già memorizzata («…|memorizzata»): conta la
    velocità e l'ora della scelta, come senza segno."""
    for segno in ("|delta", "|memorizzata"):
        assert _aspetta(hass, freezer, "spia_velocita_2_delta_temp", comando=1, letta=2,
                        fonte="lettura" + segno) is False


async def test_rilievo_vmc_lenta_ripetizione_eseguita_con_la_scelta(hass: HomeAssistant, freezer) -> None:
    """A|DELTA|s4|a2|L3.7|press|2|25.7 in piccolo: ripetizione del comando 1 mandata 8 s fa (22,0 s), eseguita insieme
    alla scelta (25,7 s), scelta letta a 26,0 s (4 s dopo l'invio), memoria a 30,0 s: non si aspetta (su 1481996 si
    aspettava fino a 34,0 s, il rientro del sensore: la scelta non si memorizzava e la VMC restava a 2)."""
    assert _aspetta(hass, freezer, "spia_velocita_2_delta_temp", comando=1, letta=2, inviato=8.0,
                    scelta_dopo=4.0) is False


@pytest.mark.parametrize("letta", [0, 2, 4])
async def test_rilievo_memoria_della_velocita_1_non_blocca_la_coda(hass: HomeAssistant, freezer, letta: int) -> None:
    """A|DELTA|s1|a2|L0.5|press|0|17.1 in piccolo: VMC già a 1, comando d'avvio del Δ (1) a 14,0 s con la VMC già a 1
    (la lettura non cambia: la Velocità 1 non risulta letta dopo l'invio), scelta dell'App letta a 18,0 s; nello stesso
    istante scade la memoria della Velocità 1 (4 s dall'avvio): la rilettura non aspetta il comando 1 e la guardia scarta
    l'evento (la VMC non è più a 1). Su 1481996 aspettava fino a 26,0 s (12 s dall'invio) e la memoria della scelta,
    in coda dietro, riportava la VMC a 1 solo a 26,05 s invece che a 22,0 s (84 casi s1 del gruppo)."""
    assert _aspetta(hass, freezer, "spia_velocita_1_delta_temp", comando=1, letta=letta, inviato=4.0,
                    scelta_dopo=4.0) is False


# ------------------------------------------------------------------------------------- 2. Lim. Δ PdR: gemella
@pytest.mark.parametrize("evento", PDR)
async def test_rilievo_gemella_pdr_memoria_della_scelta_non_aspetta_il_comando_0(hass: HomeAssistant, freezer,
                                                                                  evento: str) -> None:
    """Lim. Δ PdR con l'attesa del cambio accorciata dalla scheda (8 s; di base 16 s, oltre i 12 s della rilettura):
    comando 0 del Lim. Δ PdR mandato 6 s fa e mai letto, scelta dell'App letta 1 s dopo l'invio; allo scadere della
    memoria la rilettura non aspetta il comando 0 (F6: la VMC torna a 0 al più tardi alla memorizzazione)."""
    assert _aspetta(hass, freezer, evento, comando=0, letta=LETTA[evento], inviato=6.0, attesa=8.0) is False


# ------------------------------------------------------------------------------------------- 3. regole: come prima
@pytest.mark.parametrize("evento", ["spia_velocita_2_delta_temp", "PdR Vel. 2-> Imposta Velocità 0"])
async def test_regola_velocita_letta_prima_del_comando_si_aspetta(hass: HomeAssistant, freezer, evento: str) -> None:
    """Velocità letta prima dell'invio del comando dell'allerta (per esempio la velocità di prima, con il comando d'avvio
    ancora in viaggio verso una VMC lenta): si aspetta il comando, come prima."""
    comando = 1 if "delta" in evento else 0
    assert _aspetta(hass, freezer, evento, comando=comando, letta=2, scelta_dopo=-1.0) is True
    assert _aspetta(hass, freezer, evento, comando=comando, letta=2, scelta_dopo=0.0) is True


@pytest.mark.parametrize(("evento", "comando", "letta", "scelta", "fonte"), [
    ("spia_velocita_2_delta_temp", 3, 2, None, "lettura"),      # un altro comando (non la velocità del Δ Temp.)
    ("spia_velocita_2_delta_temp", 0, 2, None, "lettura"),      # la velocità del Lim. Δ PdR con il Δ Temp.
    ("PdR Vel. 2-> Imposta Velocità 0", 1, 2, None, "lettura"),  # la velocità del Δ Temp. con il Lim. Δ PdR
    ("spia_velocita_2_delta_temp", 1, 2, "00003", "lettura"),   # l'ultima scelta non è la velocità letta
    ("spia_velocita_2_delta_temp", 1, 2, "00004", "scheda"),    # tasto della finestra Telecomando non ancora letto
    ("delta_temp_ON", 1, 2, None, "lettura"),                   # avvio del Δ Temp.: memoria della velocità in uso
    ("delta_temp_OFF", 1, 2, None, "lettura"),                  # fine allerta
    ("spia_velocita_1_delta_temp", 0, 2, None, "lettura"),
    ("PdR Vel. 2 se Spia Inquinanti ON", 1, 2, None, "lettura"),  # Lim. Δ PdR con gli Inquinanti: tiene la velocità
    ("PdR Vel. 2 se Spia Inquinanti ON", 0, 2, None, "lettura"),
    ("PdR Avvio -> Imposta Velocità 0", 0, 2, None, "lettura"),  # avvio del Lim. Δ PdR: memoria della velocità in uso
    ("Rip. Vel. 2 No PdR", 0, 2, None, "lettura"),
    ("spia_umidita_off", 1, 2, None, "lettura"),
    ("1° Giovedì On", 1, 2, None, "lettura"),
])
async def test_regola_altri_casi_si_aspetta_come_prima(hass: HomeAssistant, freezer, evento: str, comando: int,
                                                       letta: int, scelta: str | None, fonte: str) -> None:
    """Un altro comando, un'altra scelta, un tasto della finestra Telecomando o un altro evento: si aspetta come prima."""
    assert _aspetta(hass, freezer, evento, comando=comando, letta=letta, scelta=scelta, fonte=fonte) is True


async def test_regola_limiti_della_rilettura_come_prima(hass: HomeAssistant, freezer) -> None:
    """Comando già letto dopo l'invio, mandato da 12 s o più, o settima rilettura: non si aspetta, come prima."""
    evento = "spia_umidita_off"
    assert _aspetta(hass, freezer, evento, comando=1, letta=2, inviato=12.0) is False
    assert _aspetta(hass, freezer, evento, comando=1, letta=2, indice=7) is False
    assert _aspetta(hass, freezer, evento, comando=1, letta=2) is True
    assert _aspetta(hass, freezer, evento, comando=1, letta=1) is False
