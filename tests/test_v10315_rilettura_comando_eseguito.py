"""10.3.15, giro 17 (agente g17-r): la rilettura allo scadere di un'attesa non aspetta un comando che la VMC ha già
eseguito senza cambiare la velocità letta.

Casi del controllo completo (Classe F, sottoclasse C, giusti sul codice a7df234 del giro 10, sbagliati dal giro 13):
``F|C|DELTA|s6|L0.5|D60|V1|press|0|163.4`` (e 163.7 con s3, 164.0), ``F|C|CO2|s0|L0.5|D60|V1|press|0|165.5``. Black-Out
da 60 a 120 s, al ritorno la VMC è già alla velocità dell'allerta, ripristino a 161,05 s (comando della velocità
che la VMC ha già: la lettura non cambia e il Registro non annota una lettura dopo l'invio), conferma letta a 162,05 s,
memoria del Black-Out spenta a 162,1 s (giro 13, g13-f1: il ripristino finisce alla conferma), Velocità 0 dall'App a
163,4 s, letta a 163,95 s (il Registro toglie dal viaggio il comando del ripristino: eseguito senza cambiare la
velocità). A 167,1 s scade l'attesa di 5 s della Spia Avvisi (5 s dallo spegnimento della memoria del Black-Out): la
rilettura allo scadere vedeva il comando del ripristino «mai letto» (lettura della sua velocità più vecchia dell'invio)
con la VMC letta a un'altra velocità e lo aspettava fino a 12 s dall'invio (173,05 s), con l'automazione in coda
(modalità queued): la memoria della Velocità 0 del Δ Temp. (167,95 s) riportava la VMC alla Velocità 1 solo a 173,1 s
invece che subito (Foglio D6 «LA NUOVA VELOCITA' VIENE MEMORIZZATA - TIMING 4 SECONDI ... INTANTO LA VMC TORNA A
VELOCITA' 1»), e la ripresa degli Inquinanti partiva a 173,1 s invece che 8 s dopo la scelta (A27 «GLI INQUINANTI
ANCORA PRESENTI, CHE RIAVVIANO A VELOCITA' 1 (TIMING 8 SECONDI) LA VMC FERMATA A VELOCITA' 0»). A27 N.B.: «SE L'ULTIMO
COMANDO MANDATO ALLA VMC NON E' ANCORA STATO ESEGUITO, SI ASPETTA CHE LA VMC LO ESEGUA (MAX 12 SECONDI)»: il comando era
già eseguito. Prima del giro 13 la memoria del Black-Out restava accesa fino alla fine del giro di 4,05 s e gli eventi
arrivavano dopo i 12 s.

Correzione (package, passo «Rilettura della velocità allo scadere di un'attesa»): il ciclo della rilettura e la
velocità allo scadere (QC5) non contano come «non ancora letto» un comando o un tasto che il Registro ha già tolto dal
viaggio (Comandi in Viaggio aggiornati dopo l'invio, senza quel comando) se la velocità letta ora è stata letta dopo
l'invio (per la velocità allo scadere: prima dello scadere, altrimenti la scelta fatta dopo lo scadere conta dopo,
QC5 = A). Gemella con il tempo di risposta della VMC non ancora noto (nessun comando ha mai cambiato la velocità
letta, per esempio ``F|C|DELTA|s1|L0.5|D60|V1|press|5|163.4`` e ``F|C|CO2|s1|L0.5|D60|V1|press|0|165.8``: il Registro
tiene in viaggio il ripristino perché non può sapere se la VMC lo ha già eseguito): non si aspetta nemmeno il comando
del ripristino del Black-Out che la VMC ha confermato (A23 «IL COMANDO DI RIPRISTINO VIENE RIPETUTO FINCHE' LA VMC NON
LO CONFERMA»: memoria del Black-Out spenta entro il giro di 4,05 s dall'ultimo invio, con la VMC a quella velocità
prima dell'invio, nessuna altra velocità letta fino alla conferma e la scelta letta dopo). Con il comando ancora in
viaggio (VMC lenta) o il ripristino non confermato si aspetta come prima.

Le prove con «rilievo» nel nome falliscono sulla base fba9f41 e passano dopo; le «regola» passano su tutte e due. I
modelli sono resi da Home Assistant e dal codice tradotto della modalità nativa (``_rendi``: stesso risultato).
"""

from __future__ import annotations

import time
from datetime import timedelta

import pytest
from homeassistant.core import HomeAssistant

from tests.test_b35_allerte import PKG
from tests.test_v10312_rimando import _rendi
from tests.test_v10313_osservazioni import _passo
from tests.test_v10315_delta_ritorno_memoria import _rilettura
from tests.test_v10315_qc2_qc5 import COMANDI, IN_VIAGGIO, IP, LETTURE, SCELTA, VENTOLA, _metti

# eventi con un'attesa che possono scadere subito dopo il ripristino: la Spia Avvisi (5 s dallo spegnimento della
# memoria del Black-Out), la ripresa degli Inquinanti (8 s), le memorie degli Inquinanti, la fine del Δ Temp.
EVENTI = ["Spia Avvisi On", "inquinanti_co2_voc_on", "spia_velocita_0_inquinanti_co2_voc", "delta_temp_OFF",
          "spia_umidita_off", "Rip. Vel. 1 No PdR"]


def _stato(hass: HomeAssistant, *, comando: int, letta: int, inviato: float, letta_dopo: float, viaggio: str,
           viaggio_cambiato: float) -> tuple[float, float]:
    """Ultimo comando dell'automazione ``comando`` mandato ``inviato`` s fa con la VMC già a quella velocità (lettura
    della sua velocità 40 s prima dell'invio, mai più cambiata), poi la velocità ``letta`` scelta dall'App e letta
    ``letta_dopo`` s dopo l'invio (Ultima Scelta dalla lettura); Comandi in Viaggio ``viaggio`` scritti
    ``viaggio_cambiato`` s dopo l'invio. Restituisce (ora, ora dell'invio)."""
    ora = round(time.time(), 1)
    invio = round(ora - inviato, 1)
    _metti(hass, IP, "ON-Line")
    _metti(hass, VENTOLA, f"VMGO,0000{letta},00000,00000")
    _metti(hass, COMANDI, "|".join(str(invio if i == comando else 0.0) for i in range(8)))
    letture = [0.0] * 8
    letture[comando] = round(invio - 40, 1)
    letture[letta] = round(invio + letta_dopo, 1)
    _metti(hass, LETTURE, "|".join(str(x) for x in letture))
    _metti(hass, SCELTA, f"0000{letta}|{round(invio + letta_dopo, 1)}|lettura", invio + letta_dopo)
    _metti(hass, IN_VIAGGIO, viaggio.format(invio=invio), invio + viaggio_cambiato)
    return ora, invio


SPIE = ["0", "1", "2", "3", "4", "notturna", "freecooling", "iperventilazione"]


def _spie(hass: HomeAssistant, spente: float | None, accesa: str | None = None) -> None:
    """Memorie del Black-Out (Spie Velocità X): tutte spente all'ora ``spente`` (la Velocità 1 era accesa: l'ultima
    a cambiare), salvo ``accesa``. None: nessuna spia (le prove sopra)."""
    if spente is None:
        return
    for k in SPIE:
        _metti(hass, f"input_boolean.vmc_master_spia_velocita_{k}", "on" if k == accesa else "off",
               spente if k == "1" else spente - 300)


def _aspetta(hass: HomeAssistant, evento: str, *, comando: int = 1, letta: int = 0, inviato: float = 6.0,
             letta_dopo: float = 2.9, viaggio: str = "1.0", viaggio_cambiato: float | None = None,
             spente: float | None = None, accesa: str | None = None, altra: tuple[int, float] | None = None) -> bool:
    """Vero = la rilettura allo scadere dell'attesa di ``evento`` (ora) aspetta il comando (rilettura fra 2 s).
    Di base: ripristino della Velocità 1 6 s fa (VMC già a 1), Velocità 0 dall'App letta 2,9 s dopo l'invio, Registro
    che ha tolto il comando dal viaggio a quella lettura (latenza nota 1,0 s)."""
    ora, invio = _stato(hass, comando=comando, letta=letta, inviato=inviato, letta_dopo=letta_dopo, viaggio=viaggio,
                        viaggio_cambiato=letta_dopo if viaggio_cambiato is None else viaggio_cambiato)
    _spie(hass, None if spente is None else invio + spente, accesa)
    if altra is not None:
        letture = [float(x) for x in hass.states.get(LETTURE).state.split("|")]
        letture[altra[0]] = round(invio + altra[1], 1)
        _metti(hass, LETTURE, "|".join(str(x) for x in letture))
    trigger = {"platform": "template", "id": evento, "for": timedelta(seconds=5)}
    reso = _rendi(hass, _rilettura(), {"trigger": trigger, "repeat": {"index": 1}, "qc5_ora_dello_scadere": ora})
    return reso.strip().lower() == "true"


def _variabile(nome: str) -> str:
    passo = _passo("Rilettura della velocità allo scadere di un'attesa")
    trovati = [p["variables"][nome] for p in passo["then"] if nome in p.get("variables", {})]
    assert len(trovati) == 1
    return trovati[0]


def _allo_scadere(hass: HomeAssistant, evento: str, *, scadere_dopo: float, viaggio: str = "1.0",
                  viaggio_cambiato: float | None = None, letta_dopo: float = 4.9, spente: float | None = None) -> str:
    """``qc5_velocita_allo_scadere`` all'avvio ``evento`` (rilettura ora): ripristino della Velocità 1 9 s fa con la VMC
    già a 1, Velocità 0 dall'App letta ``letta_dopo`` s dopo l'invio; lo scadere ``scadere_dopo`` s dopo l'invio."""
    ora, invio = _stato(hass, comando=1, letta=0, inviato=9.0, letta_dopo=letta_dopo, viaggio=viaggio,
                        viaggio_cambiato=letta_dopo if viaggio_cambiato is None else viaggio_cambiato)
    _spie(hass, None if spente is None else invio + spente)
    return _rendi(hass, _variabile("qc5_velocita_allo_scadere"),
                  {"trigger": {"id": evento}, "qc5_ora_dello_scadere": round(invio + scadere_dopo, 1)}).strip()


# 1. Il comando eseguito senza cambiare la velocità letta non si aspetta ----------------------------------------------

@pytest.mark.parametrize("evento", EVENTI)
async def test_rilievo_comando_eseguito_senza_cambio_non_si_aspetta(hass: HomeAssistant, evento: str) -> None:
    """F|C|DELTA|s6|L0.5|D60|V1|press|0|163.4 in piccolo: ripristino della Velocità 1 a 161,05 s con la VMC già a 1,
    Velocità 0 dall'App letta a 163,95 s (il Registro toglie il ripristino dal viaggio), Spia Avvisi a 167,1 s: la
    rilettura non aspetta il ripristino (sulla base fba9f41 aspettava fino a 173,05 s e bloccava la coda)."""
    assert _aspetta(hass, evento) is False


@pytest.mark.parametrize("letta", [0, 2, 3, 4, 5, 6])
@pytest.mark.parametrize("letta_dopo", [1.0, 2.9, 4.9])
async def test_rilievo_ogni_velocita_scelta_e_ogni_istante(hass: HomeAssistant, letta: int, letta_dopo: float) -> None:
    """Ogni velocità scelta dall'App dopo il ripristino della Velocità 1 (letta 1, 2,9 o 4,9 s dopo l'invio)."""
    assert _aspetta(hass, "Spia Avvisi On", letta=letta, letta_dopo=letta_dopo) is False


@pytest.mark.parametrize("comando", [0, 2, 3, 6])
async def test_rilievo_altre_velocita_del_comando(hass: HomeAssistant, comando: int) -> None:
    """Gemella: lo stesso con il comando di un'altra velocità che la VMC aveva già (ripristino di fine allerta o della
    velocità in uso, la VMC ripartita alla velocità di prima) e la Velocità 1 scelta dall'App."""
    assert _aspetta(hass, "Spia Avvisi On", comando=comando, letta=1) is False


# 2. Regole che restano: il comando ancora in viaggio si aspetta ------------------------------------------------------

@pytest.mark.parametrize("evento", EVENTI)
async def test_regola_comando_ancora_in_viaggio_latenza_non_nota(hass: HomeAssistant, evento: str) -> None:
    """Latenza della VMC non ancora nota: il Registro non può sapere se la VMC ha già eseguito il comando e lo tiene
    in viaggio; la rilettura lo aspetta come prima (al massimo 12 s dall'invio)."""
    assert _aspetta(hass, evento, viaggio="|1@{invio}", viaggio_cambiato=0.0) is True


async def test_regola_vmc_lenta_comando_in_viaggio(hass: HomeAssistant) -> None:
    """VMC lenta (3,7 s): la scelta letta 1 s dopo l'invio, il comando della stessa velocità di prima ancora in
    viaggio (arriverà e riporterà la VMC alla sua velocità): si aspetta."""
    assert _aspetta(hass, "Spia Avvisi On", letta_dopo=1.0, viaggio="3.7|1@{invio}", viaggio_cambiato=0.0) is True


async def test_regola_copia_in_dubbio(hass: HomeAssistant) -> None:
    """Il comando ancora in viaggio come copia in dubbio («@» in fondo): si aspetta."""
    assert _aspetta(hass, "Spia Avvisi On", viaggio="1.0|1@{invio}@") is True


async def test_regola_registro_non_ancora_aggiornato(hass: HomeAssistant) -> None:
    """Comandi in Viaggio scritti prima dell'invio (il Registro non ha ancora annotato il comando): si aspetta."""
    assert _aspetta(hass, "Spia Avvisi On", viaggio="1.0", viaggio_cambiato=-10.0) is True


async def test_regola_velocita_letta_prima_dell_invio(hass: HomeAssistant) -> None:
    """La velocità letta ora era già letta prima dell'invio (la VMC non ha ancora eseguito il comando): si aspetta."""
    assert _aspetta(hass, "Spia Avvisi On", letta_dopo=-1.0, viaggio_cambiato=0.5) is True


async def test_regola_dopo_12_secondi_non_si_aspetta(hass: HomeAssistant) -> None:
    """Oltre 12 s dall'invio non si aspetta, come prima."""
    assert _aspetta(hass, "Spia Avvisi On", inviato=12.5, viaggio="|1@{invio}", viaggio_cambiato=0.0) is False


# 3. Velocità allo scadere (QC5 = A) -----------------------------------------------------------------------------------

@pytest.mark.parametrize("evento", ["inquinanti_co2_voc_on", "delta_temp_ON", "spia_umidita_on",
                                    "PdR Avvio -> Imposta Velocità 0"])
async def test_rilievo_velocita_allo_scadere_con_la_scelta_letta_prima(hass: HomeAssistant, evento: str) -> None:
    """F|C|CO2|s0|L0.5|D60|V1|press|0|165.5 in piccolo: ripresa degli Inquinanti 8 s dopo lo spegnimento della memoria
    del Black-Out con la Velocità 0 dall'App letta prima dello scadere e il ripristino già tolto dal viaggio: la velocità
    allo scadere è la Velocità 0 letta (sulla base fba9f41 era il ripristino, Velocità 1)."""
    assert _allo_scadere(hass, evento, scadere_dopo=9.0) == "00000"


async def test_regola_velocita_allo_scadere_con_la_scelta_letta_dopo(hass: HomeAssistant) -> None:
    """QC5 = A: la Velocità 0 dall'App letta dopo lo scadere conta dopo l'avvio; la velocità allo scadere resta il
    comando di prima (Velocità 1), anche se il Registro lo ha già tolto dal viaggio."""
    assert _allo_scadere(hass, "inquinanti_co2_voc_on", scadere_dopo=4.0) == "00001"


async def test_regola_velocita_allo_scadere_comando_in_viaggio(hass: HomeAssistant) -> None:
    """Comando ancora in viaggio (latenza non nota): la velocità allo scadere è il comando, come prima."""
    assert _allo_scadere(hass, "inquinanti_co2_voc_on", scadere_dopo=9.0, viaggio="|1@{invio}",
                         viaggio_cambiato=0.0) == "00001"


# 3b. Il ripristino del Black-Out confermato dalla VMC, con il tempo di risposta della VMC non ancora noto -------------

LATENZA_NON_NOTA = {"viaggio": "|1@{invio}", "viaggio_cambiato": 0.0}


@pytest.mark.parametrize("evento", EVENTI)
@pytest.mark.parametrize("letta", [0, 2, 5])
async def test_rilievo_ripristino_confermato_latenza_non_nota(hass: HomeAssistant, evento: str, letta: int) -> None:
    """F|C|DELTA|s1|L0.5|D60|V1|press|5|163.4 e F|C|CO2|s1|L0.5|D60|V1|press|0|165.8 in piccolo: la VMC era già a
    Velocità 1 prima del Black-Out e nessun comando ha mai cambiato la velocità letta (tempo di risposta della VMC non
    noto: il Registro tiene in viaggio il ripristino); ripristino 6 s fa, conferma e memoria del Black-Out spenta 1,05 s
    dopo l'invio, scelta dall'App letta 2,9 s dopo l'invio: la VMC ha confermato il ripristino (A23), non si aspetta
    (sulla base fba9f41 si aspettava fino a 12 s dall'invio)."""
    assert _aspetta(hass, evento, letta=letta, spente=1.05, **LATENZA_NON_NOTA) is False


@pytest.mark.parametrize(("nome", "parametri"), [
    ("memoria del Black-Out ancora accesa", {"spente": 1.05, "accesa": "1"}),
    ("spie spente prima del comando (non è il ripristino)", {"spente": -5.0}),
    ("spie spente oltre il giro di 4,05 s dall'invio", {"spente": 4.5}),
    ("scelta letta prima della fine del ripristino (il ciclo finisce con la scelta)", {"spente": 1.05, "letta_dopo": 0.9}),
    ("un'altra velocità letta durante il ripristino", {"spente": 1.05, "altra": (3, 0.5)}),
    ("nessuna spia (Black-Out mai rilevato)", {}),
])
async def test_regola_ripristino_non_confermato_si_aspetta(hass: HomeAssistant, nome: str, parametri: dict) -> None:
    """Senza la conferma del ripristino (o con la scelta che lo ha fermato) il comando in viaggio con il tempo di
    risposta non noto si aspetta come prima."""
    assert _aspetta(hass, "Spia Avvisi On", **LATENZA_NON_NOTA, **parametri) is True, nome


async def test_rilievo_velocita_allo_scadere_ripristino_confermato(hass: HomeAssistant) -> None:
    """Ripresa degli Inquinanti con il ripristino confermato (tempo di risposta non noto) e la Velocità 0 dall'App letta
    prima dello scadere: la velocità allo scadere è la Velocità 0 letta (sulla base fba9f41 il ripristino)."""
    assert _allo_scadere(hass, "inquinanti_co2_voc_on", scadere_dopo=9.0, spente=1.05, **LATENZA_NON_NOTA) == "00000"


async def test_regola_velocita_allo_scadere_ripristino_confermato_scelta_dopo(hass: HomeAssistant) -> None:
    """QC5 = A: la scelta letta dopo lo scadere conta dopo; la velocità allo scadere resta il ripristino."""
    assert _allo_scadere(hass, "inquinanti_co2_voc_on", scadere_dopo=4.0, spente=1.05, **LATENZA_NON_NOTA) == "00001"


# 4. Forma e testi ---------------------------------------------------------------------------------------------------

def test_rilievo_forma_nel_package() -> None:
    """La regola nuova sta nei due modelli della rilettura che guardano il comando «non ancora letto» (il ciclo e la
    velocità allo scadere), con la stessa forma, e nella copia gemella del ciclo che dà i secondi del giro
    («qc5_secondi_al_giro», quattro scelte Q10, Q10U-6); nessun'altra copia."""
    testo = (PKG / "vmc_master_automazione.txt").read_text(encoding="utf-8")
    # quattro scelte Q10 (Q10U-6): 3, anche la copia gemella della condizione del ciclo nella variabile
    # «qc5_secondi_al_giro» (stesso comando o tasto aspettato, stesso ns.ts); PRIMA 2
    assert testo.count("{%- set eseguito_senza_cambio = ns.i >= 0 and not nv.in_viaggio") == 3
    # 10.3.15 giro 21 (g21-r2): «non ancora letto» anche con il comando ancora in viaggio (non in dubbio) e la sua
    # velocità letta dopo l'invio per l'arrivo di un comando uguale di prima, nei due modelli
    assert testo.count("and (r[ns.i] < ns.ts or nv.non_in_dubbio and r[ns.i] - ns.ts >= 0.05) and not eseguito_senza_cambio") == 2
    # quattro scelte Q10 (Q10U-6): 3, anche nella copia gemella «qc5_secondi_al_giro»; PRIMA 2
    assert testo.count("as_timestamp(states.input_text.vmc_master_comandi_in_viaggio.last_changed, 0) > ns.ts + 0.05") == 3
    assert "and ns.ts < r[letta | int] < qc5_ora_dello_scadere | float(0) -%}" in _variabile("qc5_velocita_allo_scadere")
    assert "and ns.ts < r[letta | int] -%}" in _rilettura()
    assert "not eseguito_senza_cambio and not ripristino_confermato" in _rilettura()
    # quattro scelte Q10 (Q10U-6): 3, anche nella copia gemella «qc5_secondi_al_giro»; PRIMA 2
    assert testo.count("{%- set ripristino_confermato = ns.i >= 0") == 3
    assert testo.count("and -0.05 <= spente - ns.ts <= 4.15 and nr.prima > 0 and r[ns.i] == nr.prima and not nr.altra") == 3


def test_rilievo_testo_dei_passi() -> None:
    """Nomi dei passi: il Registro, il ripristino del Black-Out senza velocità numerate, il Foglio."""
    passo = _passo("Rilettura della velocità allo scadere di un'attesa")
    assert "eseguito senza cambiare la velocità" in passo["alias"]
    assert "ripristino del\nBlack-Out" in passo["alias"] or "ripristino del Black-Out" in passo["alias"].replace("\n", " ")
    ciclo = _passo("Ultimo comando mandato alla VMC")
    alias = ciclo["alias"].replace("\n", " ")
    assert "il Registro ha già tolto dal viaggio" in alias and "[Foglio Logiche A23, A27 N.B.]" in alias
    assert "ripristino del Black-Out che la VMC ha confermato" in alias
    for testo in (passo["alias"], alias):
        assert "Velocità 1" not in testo.split("Black-Out")[1][:120]
        assert "vmc_master_" not in testo and "master" not in testo
