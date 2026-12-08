"""10.3.1: le correzioni del Segnale Luminoso dopo le prove del proprietario (01-12-2026).

1. «Al riavvio dal Black-Out la luce si perde»: una lampadina che torna (da non disponibile o
   sconosciuta, per esempio quando torna la corrente) non è «spenta a mano» anche se torna
   spenta; una lampadina che non mostra più il colore fisso del segnale (riaccesa con il suo
   colore di partenza, un'altra automazione) lo riprende, al massimo ``CORREZIONI_MAX`` volte
   per colore; una chiamata non riuscita (lampadina che non risponde ancora) si ripete dopo
   ``RIPROVA_SECONDI``, anche quella che rimette la lampadina.
2. «Se chiudo l'interruttore Invio Segnale Luminoso deve spegnere la lampadina»: Invio su OFF
   (anche dal Panic Button) spegne la lampadina del segnale invece di rimetterla com'era; a
   fine fascia, con «Solo Allerte» e dopo la Prova la lampadina torna com'era come prima.
3. La luminosità del lampeggio della VMC OFF-Line (viola dalla 10.3.5) è la «Luminosità Lampadina» (60 % con il
   Profilo, prima il 40 % cioè 24 %): vedi ``test_v103_segnale_luminoso.test_luminosita``.

Ogni prova qui sotto non passa con il codice della 10.3.0 (128ea13) e passa con la 10.3.1.
"""

from __future__ import annotations

from datetime import timedelta
from typing import Any

import pytest
from homeassistant.components import persistent_notification
from homeassistant.components.persistent_notification.helpers import (
    _async_get_or_create_notifications,
)
from homeassistant.const import STATE_OFF, STATE_ON
from homeassistant.core import Context, CoreState, HomeAssistant, ServiceCall, State
from homeassistant.exceptions import HomeAssistantError
from homeassistant.util import color as color_util

from custom_components.vmc_master.nativa.segnale import (
    CORREZIONI_MAX,
    IN_PAUSA,
    OGGETTO_IN_CORSO,
    OGGETTO_INVIO,
    OGGETTO_LAMPADINA,
    OGGETTO_PROVA,
    RILASCIO_SECONDI,
    RIPROVA_SECONDI,
    SPENTO,
    USATA,
    VERDE,
    SegnaleLuminoso,
    come_mandata,
    entity_id,
    fotografia,
    pausa_valida,
    ripristino,
)
from tests.test_v103_segnale_luminoso import (  # noqa: F401  (banco: fixture)
    INVIO,
    LAMPADINA,
    LUMINOSITA as LUMINOSITA_SEGNALE,
    NOTIFICA,
    PROVA as PROVA_DELLA_PROVA,
    RIMETTI_SALOTTO,
    SALOTTO,
    SALOTTO_ACCESO,
    STATI as STATI_SEGNALE,
    _avanza,
    _colore,
    _dati,
    _lampadina,
    _ora,
    _scegli,
    _scegli_doppione,
    _segnale_acceso,
    _servizi_luce,
    _servizio,
    _testo,
    _vmc,
    banco,
)

ROSSO = (255, 0, 0)
GIALLO = (255, 220, 0)
# la lampadina riaccesa dopo un Black-Out con il suo colore di partenza: bianco caldo, piena
BIANCO_CALDO = {"color_mode": "color_temp", "color_temp_kelvin": 2700, "brightness": 255}


def _servizi_che_non_rispondono(hass: HomeAssistant, quante: int) -> list[ServiceCall]:
    """``light.turn_on``/``turn_off`` finti, come una lampadina vera: per le prime ``quante``
    chiamate non rispondono (HomeAssistantError, come una lampadina non ancora collegata),
    poi accendono (con il colore e la luminosità chiesti) o spengono la lampadina, con il
    contesto della chiamata."""
    chiamate: list[ServiceCall] = []

    async def luce(chiamata: ServiceCall) -> None:
        chiamate.append(chiamata)
        if len(chiamate) <= quante:
            raise HomeAssistantError("la lampadina non risponde")
        lampadina = chiamata.data["entity_id"]
        attuale = hass.states.get(lampadina)
        attributi = dict(attuale.attributes) if attuale is not None else {}
        if chiamata.service == "turn_off":
            for chiave in ("color_mode", "hs_color", "brightness", "color_temp_kelvin"):
                attributi.pop(chiave, None)
        else:
            if (rgb := chiamata.data.get("rgb_color")) is not None:
                attributi.pop("color_temp_kelvin", None)
                attributi.update(color_mode="hs", hs_color=color_util.color_RGB_to_hs(*rgb))
            if (percento := chiamata.data.get("brightness_pct")) is not None:
                attributi["brightness"] = round(percento * 255 / 100)
            for chiave in ("hs_color", "brightness", "color_mode"):
                if chiave in chiamata.data:
                    attributi[chiave] = chiamata.data[chiave]
        hass.states.async_set(
            lampadina,
            STATE_ON if chiamata.service == "turn_on" else STATE_OFF,
            attributi,
            context=chiamata.context,
        )

    for servizio in ("turn_on", "turn_off"):
        hass.services.async_register("light", servizio, luce)
    return chiamate


def _come_un_altro(hass: HomeAssistant, stato: str, **attributi: Any) -> None:
    """La lampadina cambiata da altri (contesto nuovo): la corrente che torna, un'altra
    automazione, l'app della lampadina."""
    _lampadina(hass, stato=stato, **attributi)


# ------------------------------------------------------------- 1. dopo il Black-Out
@pytest.mark.parametrize("intermedio", ["unavailable", "unknown"])
async def test_lampadina_tornata_spenta_non_e_spenta_a_mano(
    hass: HomeAssistant, banco, freezer, intermedio: str
) -> None:
    """Black-Out di tutta la casa con la VMC già tornata ON-Line: la lampadina passa da non
    disponibile (o sconosciuta) a spenta, quando torna la corrente. Non è spenta a mano: il
    segnale la riaccende subito con il colore della VMC (10.3.0: «In pausa» per sempre,
    perché lo stato della VMC non cambiava più)."""
    segnale, chiamate = await _segnale_acceso(hass, banco, freezer)
    assert _dati(chiamate) == [_colore(VERDE, 60)]
    _come_un_altro(hass, intermedio)
    await hass.async_block_till_done()
    _come_un_altro(hass, STATE_OFF)
    await hass.async_block_till_done()
    assert _testo(hass) == "Verde fisso"
    assert _dati(chiamate)[-1] == _colore(VERDE, 60)
    assert hass.states.get(SALOTTO).state == STATE_ON
    assert segnale.fotografia["brightness"] == 128  # la fotografia di prima del segnale


async def test_spenta_a_mano_resta_in_pausa(hass: HomeAssistant, banco, freezer) -> None:
    """Spenta da altri mentre era accesa: è ancora la pausa di prima (la 10.3.1 non la
    tocca)."""
    segnale, chiamate = await _segnale_acceso(hass, banco, freezer)
    hass.states.async_set(
        SALOTTO, STATE_OFF, {"supported_color_modes": ["hs"]}, context=Context()
    )
    await hass.async_block_till_done()
    assert _testo(hass) == IN_PAUSA and segnale.fotografia is None
    await _avanza(hass, freezer, 60)
    assert len(chiamate) == 1


async def test_lampadina_riaccesa_con_il_suo_colore(hass: HomeAssistant, banco, freezer) -> None:
    """La lampadina riaccesa dalla corrente con il suo colore di partenza, senza che Home
    Assistant l'abbia vista non disponibile: il colore fisso del segnale torna; un colore
    quasi uguale (arrotondato dalla lampadina) non conta; oltre ``CORREZIONI_MAX`` volte la
    lampadina resta com'è fino al prossimo cambio, che fa ripartire il conto."""
    freezer.move_to(_ora(10))
    chiamate = _servizi_che_non_rispondono(hass, 0)
    _lampadina(hass, **SALOTTO_ACCESO)
    _vmc(hass, "bianco")
    await banco()
    await _scegli(hass, LAMPADINA, SALOTTO)
    await _servizio(hass, "switch", "turn_on", INVIO)
    _come_un_altro(hass, STATE_ON, **BIANCO_CALDO)
    await hass.async_block_till_done()
    assert _dati(chiamate) == [_colore(VERDE, 60), _colore(VERDE, 60)]
    assert _testo(hass) == "Verde fisso"
    # il colore riletto dalla lampadina, un po' diverso: nessuna chiamata
    _come_un_altro(hass, STATE_ON, color_mode="hs", hs_color=(106.0, 98.0), brightness=150)
    await hass.async_block_till_done()
    assert len(chiamate) == 2
    for _ in range(CORREZIONI_MAX - 1):
        _come_un_altro(hass, STATE_ON, **BIANCO_CALDO)
        await hass.async_block_till_done()
        _come_un_altro(hass, STATE_ON, color_mode="hs", hs_color=(30.0, 50.0), brightness=128)
        await hass.async_block_till_done()
    assert len(chiamate) == 1 + CORREZIONI_MAX
    fatte = len(chiamate)
    _come_un_altro(hass, STATE_ON, **BIANCO_CALDO)
    await hass.async_block_till_done()
    assert len(chiamate) == fatte  # oltre il massimo: resta com'è
    _vmc(hass, "rosso")
    await hass.async_block_till_done()
    assert _dati(chiamate)[-1] == _colore(ROSSO, 60)
    _come_un_altro(hass, STATE_ON, **BIANCO_CALDO)
    await hass.async_block_till_done()
    assert _dati(chiamate)[-1] == _colore(ROSSO, 60) and len(chiamate) == fatte + 2


@pytest.mark.parametrize(
    ("attributi", "uguale"),
    [
        ({"color_mode": "hs", "hs_color": (110.6, 100.0), "brightness": 153}, True),
        ({"color_mode": "xy", "hs_color": (90.0, 80.0), "brightness": 130}, True),
        ({"color_mode": "hs", "hs_color": (75.0, 100.0), "brightness": 153}, False),
        ({"color_mode": "hs", "hs_color": (110.0, 100.0), "brightness": 255}, False),
        ({"color_mode": "color_temp", "hs_color": (110.0, 100.0), "brightness": 153}, False),
        ({"color_mode": "hs"}, True),  # senza tinta e luminosità: non si può dire
    ],
)
def test_come_mandata(attributi: dict[str, Any], uguale: bool) -> None:
    """Il verde (40, 255, 0) al 60 %: tinta entro 30°, luminosità entro 26 su 255."""
    from homeassistant.core import State

    assert come_mandata(State(SALOTTO, STATE_ON, attributi), VERDE, 60) is uguale
    assert come_mandata(State(SALOTTO, STATE_OFF, attributi), VERDE, 60) is False


async def test_durante_il_ritmo_nessuna_correzione(hass: HomeAssistant, banco, freezer) -> None:
    """Nel lampeggio e nel respiro le chiamate si ripetono da sole: un cambio fatto da altri
    non aggiunge chiamate."""
    _segnale, chiamate = await _segnale_acceso(hass, banco, freezer, "giallo", "Velocità 0")
    fatte = len(chiamate)
    _come_un_altro(hass, STATE_ON, **BIANCO_CALDO)
    await hass.async_block_till_done()
    assert len(chiamate) == fatte
    await _avanza(hass, freezer, 0.5)
    assert _dati(chiamate)[-1] == _colore(GIALLO, 6)


async def test_chiamata_non_riuscita_si_ripete(hass: HomeAssistant, banco, freezer) -> None:
    """La lampadina che non risponde ancora (appena tornata la corrente): il colore fisso si
    rimanda ogni ``RIPROVA_SECONDI`` finché riesce, poi più nulla (10.3.0: mai più). Alle
    10:00:20, lontano dal ricontrollo di ogni minuto (che rimanderebbe anche lui)."""
    freezer.move_to(_ora(10) + timedelta(seconds=20))
    chiamate = _servizi_che_non_rispondono(hass, 2)
    _lampadina(hass, **SALOTTO_ACCESO)
    _vmc(hass, "bianco")
    await banco()
    await _scegli(hass, LAMPADINA, SALOTTO)
    await _servizio(hass, "switch", "turn_on", INVIO)
    assert len(chiamate) == 1
    await _avanza(hass, freezer, RIPROVA_SECONDI - 1)
    assert len(chiamate) == 1
    await _avanza(hass, freezer, 1)
    assert len(chiamate) == 2  # non riuscita di nuovo
    await _avanza(hass, freezer, RIPROVA_SECONDI)
    assert _dati(chiamate) == [_colore(VERDE, 60)] * 3
    assert hass.states.get(SALOTTO).state == STATE_ON
    await _avanza(hass, freezer, 3 * RIPROVA_SECONDI)
    assert len(chiamate) == 3 and _testo(hass) == "Verde fisso"


async def test_spegnimento_non_riuscito_si_ripete(hass: HomeAssistant, banco, freezer) -> None:
    """Invio su OFF con la lampadina che non risponde: la lampadina si spegne al nuovo
    tentativo, la fotografia («spenta») resta finché non riesce (10.3.0: la lampadina
    restava con il colore del segnale)."""
    freezer.move_to(_ora(10))
    chiamate = _servizi_che_non_rispondono(hass, 0)
    _lampadina(hass, **SALOTTO_ACCESO)
    _vmc(hass, "bianco")
    segnale = await banco()
    await _scegli(hass, LAMPADINA, SALOTTO)
    await _servizio(hass, "switch", "turn_on", INVIO)
    assert len(chiamate) == 1

    async def non_risponde(chiamata: ServiceCall) -> None:
        chiamate.append(chiamata)
        raise HomeAssistantError("la lampadina non risponde")

    hass.services.async_register("light", "turn_off", non_risponde)
    await _servizio(hass, "switch", "turn_off", INVIO)
    assert _dati(chiamate)[-1] == ("turn_off", {"entity_id": SALOTTO})
    assert segnale.fotografia == {"entity_id": SALOTTO, "acceso": False}
    _servizi_che_non_rispondono(hass, 0)  # di nuovo raggiungibile
    await _avanza(hass, freezer, RIPROVA_SECONDI)
    assert hass.states.get(SALOTTO).state == STATE_OFF
    assert segnale.fotografia is None and _testo(hass) == SPENTO


# ----------------------------------------------- 2. Invio su OFF spegne la lampadina
async def test_invio_spento_spegne_la_lampadina(hass: HomeAssistant, banco, freezer) -> None:
    """Invio su OFF spegne la lampadina anche se prima del segnale era accesa; fuori fascia
    la lampadina torna invece com'era, e Invio su OFF non la tocca più (non è del segnale)."""
    segnale, chiamate = await _segnale_acceso(hass, banco, freezer)
    await _servizio(hass, "switch", "turn_off", INVIO)
    assert _dati(chiamate)[-1] == ("turn_off", {"entity_id": SALOTTO})
    assert hass.states.get(SALOTTO).state == STATE_OFF
    assert segnale.fotografia is None and _testo(hass) == SPENTO
    # di nuovo acceso, poi fuori fascia (dalle 21:00): la lampadina torna com'era
    _lampadina(hass, **SALOTTO_ACCESO)
    await hass.async_block_till_done()
    await _servizio(hass, "switch", "turn_on", INVIO)
    freezer.move_to(_ora(21))
    await _avanza(hass, freezer, 0)
    assert _dati(chiamate)[-1] == RIMETTI_SALOTTO
    fatte = len(chiamate)
    await _servizio(hass, "switch", "turn_off", INVIO)
    assert len(chiamate) == fatte and hass.states.get(SALOTTO).state == STATE_ON


async def test_invio_spento_durante_la_pausa(hass: HomeAssistant, banco, freezer) -> None:
    """In pausa (spenta a mano) la lampadina non è del segnale: Invio su OFF non la
    chiama."""
    segnale, chiamate = await _segnale_acceso(hass, banco, freezer)
    hass.states.async_set(SALOTTO, STATE_OFF, {"supported_color_modes": ["hs"]}, context=Context())
    await hass.async_block_till_done()
    assert _testo(hass) == IN_PAUSA
    await _servizio(hass, "switch", "turn_off", INVIO)
    assert len(chiamate) == 1 and segnale.fotografia is None


# --- 4. la stessa lampadina scelta in più VMC (prove del 01-12-2026) -----------------------


def _della(dominio: str, oggetto: str, nome: str = "seconda") -> str:
    return entity_id(dominio, oggetto, nome)


async def _due_vmc_sul_salotto(hass: HomeAssistant, banco, freezer) -> list[ServiceCall]:
    """Alle 10:00:20 la VMC «prova» in funzione senza allerte (verde fisso) e la VMC
    «seconda» ferma con un'allerta (giallo, lampeggio veloce), tutte e due con il segnale
    acceso sul salotto: prima la «prova»."""
    freezer.move_to(_ora(10) + timedelta(seconds=20))
    chiamate = _servizi_luce(hass)
    _lampadina(hass, **SALOTTO_ACCESO)
    _vmc(hass, "bianco", "Velocità 1")
    hass.states.async_set(
        "sensor.vmc_seconda_status_ventola_lettura_codice_interpretato_interfaccia",
        "Velocità 0",
    )
    hass.states.async_set("sensor.vmc_seconda_stato_led_interfaccia", "giallo")
    await banco()
    await banco("seconda")
    for nome in ("prova", "seconda"):
        await _scegli_doppione(hass, _della("select", OGGETTO_LAMPADINA, nome), SALOTTO)
        await _servizio(hass, "switch", "turn_on", _della("switch", OGGETTO_INVIO, nome))
    return chiamate


def _colori(chiamate: list[ServiceCall]) -> list[list[int] | None]:
    return [c.data.get("rgb_color") for c in chiamate]


async def test_stessa_lampadina_in_due_vmc(hass: HomeAssistant, banco, freezer) -> None:
    """Prima la 10.3.1 le due VMC mandavano tutte e due i loro colori alla stessa lampadina
    (verde e giallo accavallati) e la seconda fotografava il colore della prima. Ora la
    lampadina è della VMC che l'ha presa per prima: l'altra scrive «Lampadina usata da
    un'altra VMC»; quando la prima la lascia (qui Invio su OFF: si spegne) la prende l'altra,
    con la fotografia della lampadina com'è (spenta)."""
    chiamate = await _due_vmc_sul_salotto(hass, banco, freezer)
    await _avanza(hass, freezer, 3)
    assert _testo(hass) == "Verde fisso"
    assert hass.states.get(_della("sensor", OGGETTO_IN_CORSO)).state == USATA
    assert _colori(chiamate) == [list(VERDE)]
    # la «prova» la lascia: spenta, poi (dopo 1 s) la prende la «seconda»
    await _servizio(hass, "switch", "turn_off", INVIO)
    assert _dati(chiamate)[-1] == ("turn_off", {"entity_id": SALOTTO})
    assert hass.states.get(_della("sensor", OGGETTO_IN_CORSO)).state == USATA
    await _avanza(hass, freezer, RILASCIO_SECONDI)
    await hass.async_block_till_done()
    assert hass.states.get(_della("sensor", OGGETTO_IN_CORSO)).state == (
        "Giallo, lampeggio veloce"
    )
    await _avanza(hass, freezer, 0.5)
    assert _colori(chiamate)[2:] == [list(GIALLO), list(GIALLO)]
    # la «seconda» la lascia: torna spenta (com'era quando l'ha presa)
    await _servizio(hass, "switch", "turn_off", _della("switch", OGGETTO_INVIO, "seconda"))
    assert _dati(chiamate)[-1] == ("turn_off", {"entity_id": SALOTTO})
    assert hass.states.get(SALOTTO).state == STATE_OFF


async def test_prova_sulla_lampadina_di_un_altra_vmc(
    hass: HomeAssistant, banco, freezer
) -> None:
    """La Prova della VMC che non ha la lampadina non parte (non si accavalla al segnale
    dell'altra); la pausa della prima (lampadina spenta a mano) resta sua."""
    chiamate = await _due_vmc_sul_salotto(hass, banco, freezer)
    await _servizio(hass, "button", "press", _della("button", OGGETTO_PROVA, "seconda"))
    await _avanza(hass, freezer, 4)
    assert hass.states.get(_della("sensor", OGGETTO_IN_CORSO)).state == USATA
    assert _colori(chiamate) == [list(VERDE)]
    _come_un_altro(hass, STATE_OFF)
    await hass.async_block_till_done()
    await _avanza(hass, freezer, 2)
    assert _testo(hass) == IN_PAUSA
    assert hass.states.get(_della("sensor", OGGETTO_IN_CORSO)).state == USATA
    assert len(chiamate) == 1


# --- 5. dal controllo indipendente del 01-12-2026 ------------------------------------------


def test_bianco_della_lampadina_rimesso() -> None:
    """Una lampadina a colori nel suo bianco (modo «white», senza colore) torna nel bianco
    alla sua luminosità; prima tornava solo alla luminosità e restava verde."""
    stato = State(
        SALOTTO,
        STATE_ON,
        {"supported_color_modes": ["hs", "white"], "color_mode": "white", "brightness": 200},
    )
    assert ripristino(fotografia(SALOTTO, stato)) == (
        "turn_on",
        {"entity_id": SALOTTO, "brightness": 200, "white": 200},
    )


async def test_effetto_in_corso_spento(hass: HomeAssistant, banco, freezer) -> None:
    """Un effetto in corso coprirebbe il colore del segnale: con «off» fra gli effetti la
    prima chiamata lo spegne; la fotografia lo rimette alla fine."""
    freezer.move_to(_ora(10))
    chiamate = _servizi_luce(hass)
    _lampadina(hass, effect="arcobaleno", effect_list=["off", "arcobaleno"], brightness=90)
    _vmc(hass, "bianco")
    await banco()
    await _scegli(hass, LAMPADINA, SALOTTO)
    await _servizio(hass, "switch", "turn_on", INVIO)
    assert _dati(chiamate) == [
        ("turn_on", {**_colore(VERDE, 60)[1], "effect": "off"}),
    ]


async def test_panic_button_ferma_la_prova(hass: HomeAssistant, banco, freezer) -> None:
    """Il Panic Button durante la Prova la ferma: la lampadina si spegne subito (Invio era
    acceso) invece di continuare la Prova per altri 20 s."""
    segnale, chiamate = await _segnale_acceso(hass, banco, freezer)
    await _servizio(hass, "button", "press", PROVA_DELLA_PROVA)
    await _avanza(hass, freezer, 1)
    segnale.agganci()["bottone_panico"]({})
    await hass.async_block_till_done()
    assert _testo(hass) == SPENTO
    assert _dati(chiamate)[-1] == ("turn_off", {"entity_id": SALOTTO})
    fatte = len(chiamate)
    await _avanza(hass, freezer, 25)
    assert len(chiamate) == fatte


async def test_pausa_dopo_il_riavvio(hass: HomeAssistant, banco, freezer) -> None:
    """La pausa (lampadina spenta a mano) resta dopo un riavvio con la VMC nella stessa
    situazione: prima la lampadina si riaccendeva (per esempio dopo un aggiornamento di
    notte)."""
    segnale, chiamate = await _segnale_acceso(hass, banco, freezer)
    _come_un_altro(hass, STATE_OFF)
    await hass.async_block_till_done()
    assert _testo(hass) == IN_PAUSA
    salvati = segnale._entita[7].extra_restore_state_data.as_dict()  # noqa: SLF001
    assert salvati == {"fotografia": None, "pausa": [SALOTTO, "bianco"], "in_attesa": []}
    segnale.ferma()
    # dopo il riavvio: la stessa situazione, la pausa ripresa dai dati salvati
    nuovo = SegnaleLuminoso(hass, "prova", segnale.scrittura)
    nuovo.valori.update(segnale.valori)
    nuovo.pausa = pausa_valida(salvati["pausa"])
    nuovo.avvia()
    nuovo._partito(hass)  # noqa: SLF001
    await hass.async_block_till_done()
    assert nuovo.testo == IN_PAUSA
    assert len(chiamate) == 1
    nuovo.ferma()


@pytest.mark.parametrize(
    ("dati", "valida"),
    [
        ([SALOTTO, "bianco"], (SALOTTO, "bianco")),
        ((SALOTTO, "giallo lento"), (SALOTTO, "giallo lento")),
        (["switch.x", "bianco"], None),
        ([SALOTTO, "viola"], None),
        ([SALOTTO], None),
        (None, None),
    ],
)
def test_pausa_valida(dati: Any, valida: Any) -> None:
    assert pausa_valida(dati) == valida


async def test_vmc_tolta_lampadina_rimessa(hass: HomeAssistant, banco, freezer) -> None:
    """VMC eliminata, disattivata o ricaricata: la lampadina torna com'era e la notifica
    si toglie (prima restava con il colore del segnale, o al punto basso del lampeggio)."""
    segnale, chiamate = await _segnale_acceso(hass, banco, freezer, None)
    persistent_notification.async_create(hass, "x", "y", NOTIFICA)
    segnale.lascia()
    await hass.async_block_till_done()
    assert _dati(chiamate)[-1] == RIMETTI_SALOTTO
    assert NOTIFICA not in _async_get_or_create_notifications(hass)
    fatte = len(chiamate)
    await _avanza(hass, freezer, 3)
    assert len(chiamate) == fatte


# --- 6. casi limite dei nuovi tentativi e della fermata ---------------------------------


async def test_tentativo_gia_in_attesa_e_fermata(hass: HomeAssistant, banco, freezer) -> None:
    """Due chiamate non riuscite di fila aspettano lo stesso nuovo tentativo; la VMC
    fermata (ricarica, eliminazione) lo annulla: nessuna chiamata dopo."""
    freezer.move_to(_ora(10) + timedelta(seconds=20))
    chiamate = _servizi_che_non_rispondono(hass, 5)
    _lampadina(hass, **SALOTTO_ACCESO)
    _vmc(hass, "bianco")
    segnale = await banco()
    await _scegli(hass, LAMPADINA, SALOTTO)
    await _servizio(hass, "switch", "turn_on", INVIO)
    await _servizio(hass, "number", "set_value", LUMINOSITA_SEGNALE, value=40)
    assert _dati(chiamate) == [_colore(VERDE, 60), _colore(VERDE, 40)]
    segnale.ferma()
    await _avanza(hass, freezer, 3 * RIPROVA_SECONDI)
    assert len(chiamate) == 2


async def test_rimessa_non_riuscita_con_il_segnale_ripartito(
    hass: HomeAssistant, banco, freezer
) -> None:
    """«Solo Allerte»: l'allerta finisce, la chiamata che rimette la lampadina non riesce,
    ma intanto è già cominciata un'altra allerta: la fotografia nuova resta (quella vecchia
    non torna) e il segnale continua."""
    freezer.move_to(_ora(10) + timedelta(seconds=20))
    chiamate: list[ServiceCall] = []

    async def luce(chiamata: ServiceCall) -> None:
        chiamate.append(chiamata)
        if "hs_color" in chiamata.data:  # la chiamata che rimette il salotto
            raise HomeAssistantError("la lampadina non risponde")

    for servizio in ("turn_on", "turn_off"):
        hass.services.async_register("light", servizio, luce)
    _lampadina(hass, **SALOTTO_ACCESO)
    _vmc(hass, "rosso")
    segnale = await banco()
    await _scegli(hass, STATI_SEGNALE, "Solo Allerte")
    await _scegli(hass, LAMPADINA, SALOTTO)
    await _servizio(hass, "switch", "turn_on", INVIO)
    foto = segnale.fotografia
    _vmc(hass, "bianco")  # l'allerta finisce: si rimette il salotto (non riesce) ...
    _vmc(hass, "blu")  # ... e subito un'altra allerta
    await hass.async_block_till_done()
    assert _testo(hass) == "Azzurro fisso"
    assert segnale.fotografia == foto
    assert _dati(chiamate)[-2:] == [RIMETTI_SALOTTO, _colore((0, 230, 255), 60)]


async def test_vmc_tolta_all_arresto(hass: HomeAssistant, banco, freezer) -> None:
    """All'arresto di Home Assistant la lampadina resta com'è (la fotografia nei dati di
    ripristino la rimette dopo il riavvio) e la notifica resta."""
    segnale, chiamate = await _segnale_acceso(hass, banco, freezer)
    persistent_notification.async_create(hass, "x", "y", NOTIFICA)
    hass.set_state(CoreState.stopping)
    try:
        segnale.lascia()
        await hass.async_block_till_done()
    finally:
        hass.set_state(CoreState.running)
    assert len(chiamate) == 1 and segnale.fotografia is not None
    assert NOTIFICA in _async_get_or_create_notifications(hass)


async def test_rimessa_finita_dopo_la_fermata(hass: HomeAssistant, banco, freezer) -> None:
    """La chiamata che spegne la lampadina finisce dopo che la VMC si è fermata: la
    lampadina si lascia subito (nessun conto alla rovescia rimasto)."""
    segnale, chiamate = await _segnale_acceso(hass, banco, freezer)
    segnale.imposta({OGGETTO_INVIO: False})
    segnale.ferma()
    await hass.async_block_till_done()
    assert _dati(chiamate)[-1] == ("turn_off", {"entity_id": SALOTTO})
    assert segnale._rimettendo == {}  # noqa: SLF001
