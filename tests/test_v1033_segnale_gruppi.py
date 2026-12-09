"""10.3.3: il Segnale Luminoso con i gruppi di lampadine.

1. Una lampadina, una VMC anche dentro i gruppi: un gruppo e una sua lampadina, due gruppi
   con una lampadina in comune o un gruppo dentro un altro gruppo, scelti in due VMC, valgono
   come la stessa lampadina: la seconda VMC mostra «Lampadina usata da un'altra VMC», non
   manda nulla e la prende ``RILASCIO_SECONDI`` dopo che la prima l'ha rimessa com'era.
   10.3.2: il blocco guardava solo il nome esatto, le due VMC si sovrascrivevano il colore e
   la fotografia di una prendeva il colore d'allerta dell'altra.
2. Ogni lampadina del gruppo torna com'era lei: accesa con il suo colore o spenta (anche una
   lampadina di un gruppo dentro il gruppo); una lampadina del gruppo non disponibile alla
   fine resta in attesa e torna com'era quando torna. 10.3.2: tutto il gruppo tornava acceso
   con il colore medio (si accendevano anche le lampadine spente).
3. Scelto un gruppo al posto di una sua lampadina (o il contrario) mentre il segnale è in
   corso: la fotografia nuova è quella che si sta rimettendo, non il colore del segnale.
4. Le lampadine dentro un gruppo salvate nella fotografia valgono anche dopo un riavvio con
   il gruppo non disponibile; una lampadina del gruppo rinominata resta nella fotografia.

Le prove con i gruppi usano i gruppi di lampadine veri di Home Assistant (integrazione
«group», piattaforma «light») con lampadine vere (``LampadinaVera``): i comandi al gruppo
passano alle lampadine come in una casa vera. Ogni prova di comportamento qui sotto non passa
con il codice della 10.3.2 (tag v10.3.2) e passa con la 10.3.3.
"""

from __future__ import annotations

import logging
from datetime import timedelta
from typing import Any

import pytest
from homeassistant.const import STATE_OFF, STATE_ON, STATE_UNAVAILABLE, STATE_UNKNOWN
from homeassistant.core import HomeAssistant, State
from homeassistant.helpers import entity_registry as er
from homeassistant.setup import async_setup_component

import custom_components.vmc_master  # noqa: F401  # prima delle fixture (vedi conftest)
from custom_components.vmc_master.nativa.assemblaggio import aggiungi_con_piattaforme
from custom_components.vmc_master.nativa.segnale import (
    DATI_MEMBRI,
    MEMBRI,
    OGGETTO_FINE,
    OGGETTO_IN_CORSO,
    OGGETTO_INVIO,
    OGGETTO_LAMPADINA,
    RILASCIO_SECONDI,
    RIPROVA_SECONDI,
    USATA,
    coperte,
    entity_id,
    foglie,
    fotografia,
    fotografia_valida,
    membri_diretti,
    rinomina,
)
from tests.test_v101_voce_notifiche import _ricorda
from tests.test_v103_segnale_luminoso import (  # noqa: F401  (banco: fixture)
    IN_CORSO,
    _avanza,
    _lampadina,
    _ora,
    _ricorda_impostazioni,
    _scegli,
    _scegli_doppione,
    _servizi_luce,
    _servizio,
    _testo,
    _vmc,
    banco,
)
from tests.test_v1032_segnale import LampadinaVera, _avanza_esatto, _segnale

ALFA, BETA, GAMMA, DELTA = "light.alfa", "light.beta", "light.gamma", "light.delta"
GRUPPO, GRUPPO_DUE, ESTERNO = "light.gruppo", "light.gruppo_due", "light.esterno"
GRUPPI = {
    "gruppo": [ALFA, BETA],
    "gruppo_due": [ALFA, GAMMA],
    "esterno": [GRUPPO, DELTA],  # un gruppo dentro un gruppo
}
# com'erano prima del segnale: (acceso, tinta e saturazione, luminosità)
PRIMA = {
    ALFA: (True, (30.0, 50.0), 128),
    BETA: (False, (200.0, 80.0), 200),
    GAMMA: (True, (300.0, 40.0), 90),
    DELTA: (False, (120.0, 30.0), 60),
}
VERDE_HS = (110.588, 100.0)  # il verde del segnale (40, 255, 0) come lo mostra la lampadina
GIALLO_LAMPEGGIO = "Giallo, lampeggio veloce"


# ------------------------------------------------------------------------- la casa di prova
async def _casa(hass: HomeAssistant) -> dict[str, LampadinaVera]:
    """I gruppi veri di ``GRUPPI`` e le 4 lampadine vere com'erano in ``PRIMA``."""
    assert await async_setup_component(
        hass,
        "light",
        {
            "light": [
                {"platform": "group", "name": nome, "unique_id": f"gruppo_{nome}", "entities": membri}
                for nome, membri in GRUPPI.items()
            ]
        },
    )
    lampadine: dict[str, LampadinaVera] = {}
    for lampadina, (acceso, tinta, luce) in PRIMA.items():
        vera = LampadinaVera(lampadina.removeprefix("light."), acceso)
        vera._attr_hs_color = tinta  # noqa: SLF001
        vera._attr_brightness = luce  # noqa: SLF001
        lampadine[lampadina] = vera
    aggiungi = await aggiungi_con_piattaforme(hass)
    await aggiungi("light", list(lampadine.values()))
    await hass.async_block_till_done()
    return lampadine


def _com_e(hass: HomeAssistant, lampadina: str) -> tuple[Any, ...]:
    """(accesa, tinta e saturazione, luminosità); spenta: (False, None, None)."""
    stato = hass.states.get(lampadina)
    if stato.state != STATE_ON:
        return False, None, None
    attributi = stato.attributes
    return True, tuple(attributi["hs_color"]), attributi["brightness"]


def _come_prima(hass: HomeAssistant, *lampadine: str) -> None:
    for lampadina in lampadine:
        acceso, tinta, luce = PRIMA[lampadina]
        vista = _com_e(hass, lampadina)
        assert vista[0] is acceso, (lampadina, vista)
        if acceso:
            assert vista[1:] == (tinta, luce), (lampadina, vista)


def _vmc_seconda(hass: HomeAssistant, led: str = "giallo", velocita: str = "Velocità 0") -> None:
    hass.states.async_set(
        "sensor.vmc_seconda_status_ventola_lettura_codice_interpretato_interfaccia", velocita
    )
    hass.states.async_set("sensor.vmc_seconda_stato_led_interfaccia", led)


def _della(dominio: str, oggetto: str, nome: str) -> str:
    return entity_id(dominio, oggetto, nome)


async def _accendi(hass: HomeAssistant, nome: str, lampadina: str) -> None:
    await _scegli_doppione(hass, _della("select", OGGETTO_LAMPADINA, nome), lampadina)
    await _servizio(hass, "switch", "turn_on", _della("switch", OGGETTO_INVIO, nome))


def _testo_di(hass: HomeAssistant, nome: str) -> str:
    return hass.states.get(_della("sensor", OGGETTO_IN_CORSO, nome)).state


async def _fine_fascia(hass: HomeAssistant, nome: str) -> None:
    await _servizio(hass, "time", "set_value", _della("time", OGGETTO_FINE, nome), time="10:00:00")


async def _due_vmc(hass: HomeAssistant, banco, freezer) -> dict[str, LampadinaVera]:
    """Alle 10:00:20 la «prova» (verde fisso) e la «seconda» (ferma con un'allerta: giallo,
    lampeggio veloce), nella casa di prova."""
    freezer.move_to(_ora(10) + timedelta(seconds=20))
    lampadine = await _casa(hass)
    _vmc(hass, "bianco", "Velocità 1")
    _vmc_seconda(hass)
    await banco()
    await banco("seconda")
    return lampadine


# ------------------------------------------------------- 1. una lampadina, una VMC nei gruppi
@pytest.mark.parametrize(
    ("della_prova", "della_seconda"),
    [
        (GRUPPO, ALFA),  # un gruppo e una sua lampadina
        (ALFA, GRUPPO),  # una lampadina e il gruppo che la contiene
        (GRUPPO, GRUPPO_DUE),  # due gruppi con una lampadina in comune (alfa)
        (ESTERNO, ALFA),  # un gruppo dentro un gruppo: alfa è dentro «esterno»
        (BETA, ESTERNO),
    ],
)
async def test_una_lampadina_una_vmc_anche_nei_gruppi(
    hass: HomeAssistant, banco, freezer, della_prova: str, della_seconda: str
) -> None:
    """La «prova» mostra il verde sulla sua scelta; la «seconda» sceglie una lampadina che si
    accavalla: «Lampadina usata da un'altra VMC», nessuna chiamata alle lampadine della
    «prova». A fine fascia la «prova» rimette tutto com'era e ``RILASCIO_SECONDI`` dopo la
    «seconda» prende la sua scelta, con la fotografia di com'era (non del verde): a fine
    fascia anche le sue lampadine tornano come erano prima di tutto. 10.3.2: la «seconda»
    mandava subito il suo giallo sulle stesse lampadine."""
    lampadine = await _due_vmc(hass, banco, freezer)
    await _accendi(hass, "prova", della_prova)
    assert _testo_di(hass, "prova") == "Verde fisso"
    fatte = {lampadina: len(vera.chiamate) for lampadina, vera in lampadine.items()}
    await _accendi(hass, "seconda", della_seconda)
    await _avanza(hass, freezer, 3)
    assert _testo_di(hass, "seconda") == USATA
    assert {l: len(v.chiamate) for l, v in lampadine.items()} == fatte
    await _fine_fascia(hass, "prova")
    _come_prima(hass, *PRIMA)
    await _avanza_esatto(hass, freezer, RILASCIO_SECONDI - 0.1)
    assert _testo_di(hass, "seconda") == USATA
    await _avanza_esatto(hass, freezer, 0.1)
    assert _testo_di(hass, "seconda") == GIALLO_LAMPEGGIO
    await _fine_fascia(hass, "seconda")
    await hass.async_block_till_done()
    _come_prima(hass, *PRIMA)


class GruppoHue(LampadinaVera):
    """Un gruppo come quelli di Hue (``grouped_light``): le sue lampadine nell'attributo
    «entity_id», che è un set (homeassistant/components/hue/v2/group.py). 10.3.11: come il
    bridge Hue, un comando al gruppo arriva a ogni sua lampadina (prima il segnale non
    mandava mai nulla al gruppo e qui il comando non andava oltre)."""

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        return {"is_hue_group": True, "entity_id": {BETA, ALFA}}

    async def async_turn_on(self, **kwargs: Any) -> None:
        await super().async_turn_on(**kwargs)
        await self.hass.services.async_call(
            "light", "turn_on", {"entity_id": [ALFA, BETA], **kwargs}, blocking=True, context=self._context
        )


async def test_gruppo_hue_e_una_sua_lampadina(hass: HomeAssistant, banco, freezer) -> None:
    """La «prova» sul gruppo Hue, la «seconda» su alfa (dentro il gruppo Hue): «Lampadina
    usata da un'altra VMC», nessuna chiamata ad alfa dalla «seconda»; a fine fascia della
    «prova» alfa e beta tornano come erano, una per una, e la «seconda» prende alfa. 10.3.7:
    il verde va ad alfa e beta, una per una (prima al gruppo Hue). 10.3.11 (audit della
    10.3.9, chiamate per battito e F3): di nuovo un solo comando al gruppo Hue, che lo porta
    ad alfa e beta (e anche alle lampadine disattivate in Home Assistant)."""
    lampadine = await _due_vmc(hass, banco, freezer)
    hue = GruppoHue("hue", True)
    await (await aggiungi_con_piattaforme(hass))("light", [hue])
    await hass.async_block_till_done()
    await _accendi(hass, "prova", "light.hue")
    assert _testo_di(hass, "prova") == "Verde fisso"
    assert [servizio for servizio, _dati in hue.chiamate] == ["turn_on"]
    assert lampadine[ALFA].chiamate and lampadine[BETA].chiamate
    fatte = len(lampadine[ALFA].chiamate)
    await _accendi(hass, "seconda", ALFA)
    await _avanza(hass, freezer, 3)
    assert _testo_di(hass, "seconda") == USATA
    assert len(lampadine[ALFA].chiamate) == fatte
    await _fine_fascia(hass, "prova")
    _come_prima(hass, ALFA, BETA)
    assert [servizio for servizio, _dati in lampadine[BETA].chiamate] == ["turn_on", "turn_off"]
    await _avanza_esatto(hass, freezer, RILASCIO_SECONDI)
    assert _testo_di(hass, "seconda") == GIALLO_LAMPEGGIO


async def test_lampadine_senza_nulla_in_comune(hass: HomeAssistant, banco, freezer) -> None:
    """Controllo: un gruppo e una lampadina che non c'è dentro (gamma non è in «gruppo»):
    ognuna la sua, le due VMC mostrano il loro segnale insieme."""
    await _due_vmc(hass, banco, freezer)
    await _accendi(hass, "prova", GRUPPO)
    await _accendi(hass, "seconda", GAMMA)
    assert _testo_di(hass, "prova") == "Verde fisso"
    assert _testo_di(hass, "seconda") == GIALLO_LAMPEGGIO


async def test_prova_sulla_lampadina_dentro_il_gruppo_di_un_altra_vmc(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Il pulsante Prova della «seconda» su alfa, dentro il gruppo della «prova»: non parte
    (come con la stessa lampadina, 10.3.1)."""
    lampadine = await _due_vmc(hass, banco, freezer)
    await _accendi(hass, "prova", GRUPPO)
    await _scegli_doppione(hass, _della("select", OGGETTO_LAMPADINA, "seconda"), ALFA)
    fatte = len(lampadine[ALFA].chiamate)
    await _servizio(hass, "button", "press", "button.vmc_seconda_segnale_luminoso_prova")
    await _avanza(hass, freezer, 1)
    assert len(lampadine[ALFA].chiamate) == fatte
    assert _testo_di(hass, "seconda") == "Spento"


# ------------------------------------------------- 2. ogni lampadina del gruppo come era lei
@pytest.mark.parametrize("scelta", [GRUPPO, ESTERNO])
async def test_ogni_lampadina_del_gruppo_torna_com_era(
    hass: HomeAssistant, banco, freezer, scelta: str
) -> None:
    """Il verde sul gruppo (anche sul gruppo con dentro un altro gruppo): tutte le lampadine
    verdi; a fine fascia ognuna torna com'era lei: alfa accesa arancio tenue, beta e delta
    spente; nessun comando al gruppo per rimetterlo. 10.3.2: il gruppo tornava acceso con il
    colore medio, anche beta e delta (spente prima del segnale) restavano accese."""
    lampadine = await _due_vmc(hass, banco, freezer)
    await _accendi(hass, "prova", scelta)
    dentro = foglie(hass, scelta)
    assert dentro == ([ALFA, BETA] if scelta == GRUPPO else [DELTA, ALFA, BETA])
    for lampadina in dentro:
        assert _com_e(hass, lampadina)[:2] == (True, VERDE_HS)
    foto = _segnale(hass, "prova").fotografia
    assert [m["entity_id"] for m in foto[MEMBRI]] == dentro
    await _fine_fascia(hass, "prova")
    _come_prima(hass, *dentro)
    assert _testo_di(hass, "prova") == "Fuori fascia oraria"
    assert all(lampadine[l].chiamate[-1][0] == ("turn_on" if PRIMA[l][0] else "turn_off") for l in dentro)


async def test_lampadina_del_gruppo_non_disponibile_alla_fine(
    hass: HomeAssistant, banco, freezer
) -> None:
    """A fine fascia beta (dentro il gruppo) non è disponibile: alfa torna com'era, la
    fotografia di beta resta in attesa (anche nei dati di ripristino) e, quando beta torna con
    il verde che ricordava, torna spenta come era. La «seconda», che ha scelto beta, aspetta."""
    lampadine = await _due_vmc(hass, banco, freezer)
    await _accendi(hass, "prova", GRUPPO)
    await _accendi(hass, "seconda", BETA)
    lampadine[BETA].disponibile(False)
    await hass.async_block_till_done()
    await _fine_fascia(hass, "prova")
    prova = _segnale(hass, "prova")
    _come_prima(hass, ALFA)
    assert list(prova.in_attesa) == [BETA]
    salvati = prova._entita[7].extra_restore_state_data.as_dict()  # noqa: SLF001
    assert [foto["entity_id"] for foto in salvati["in_attesa"]] == [BETA]
    lampadine[BETA].disponibile(True)
    await hass.async_block_till_done()
    assert _com_e(hass, BETA)[0] is False
    assert prova.in_attesa == {}
    await _avanza_esatto(hass, freezer, RILASCIO_SECONDI)
    assert _testo_di(hass, "seconda") == GIALLO_LAMPEGGIO


async def _segnale_con_beta_senza_corrente(
    hass: HomeAssistant, banco, freezer
) -> dict[str, LampadinaVera]:
    """Beta (dentro il gruppo, prima spenta) senza corrente quando il segnale parte sul
    gruppo: la fotografia del gruppo ha solo alfa (di beta non si sa com'era)."""
    lampadine = await _due_vmc(hass, banco, freezer)
    lampadine[BETA].disponibile(False)
    await hass.async_block_till_done()
    await _accendi(hass, "prova", GRUPPO)
    assert _testo_di(hass, "prova") == "Verde fisso"
    foto = _segnale(hass, "prova").fotografia
    assert [membro["entity_id"] for membro in foto["membri"]] == [ALFA]
    return lampadine


def _riaccesa_dall_interruttore(lampadina: LampadinaVera) -> None:
    """Tornata la corrente la lampadina si riaccende da sola, bianco caldo al massimo."""
    lampadina._attr_is_on = True  # noqa: SLF001
    lampadina._attr_hs_color = (30.0, 50.0)  # noqa: SLF001
    lampadina._attr_brightness = 255  # noqa: SLF001
    lampadina.disponibile(True)


async def test_lampadina_del_gruppo_senza_corrente_per_tutto_il_segnale(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Beta senza corrente dall'inizio alla fine del segnale; dopo la fine torna la corrente
    e beta si riaccende da sola: resta accesa (nessuna fotografia «spenta» presa mentre non
    c'era). Prima della correzione si spegneva appena tornava."""
    lampadine = await _segnale_con_beta_senza_corrente(hass, banco, freezer)
    await _fine_fascia(hass, "prova")
    await hass.async_block_till_done()
    _come_prima(hass, ALFA)
    assert _segnale(hass, "prova").in_attesa == {}
    _riaccesa_dall_interruttore(lampadine[BETA])
    await hass.async_block_till_done()
    await _avanza(hass, freezer, RIPROVA_SECONDI)
    assert _com_e(hass, BETA) == (True, (30.0, 50.0), 255)
    assert lampadine[BETA].chiamate == []


async def test_lampadina_del_gruppo_torna_durante_il_segnale(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Beta torna durante il segnale (si riaccende da sola): si fotografa com'è tornata,
    poi mostra il segnale con il gruppo; a fine fascia torna com'era tornata (accesa,
    bianco caldo), alfa com'era prima."""
    lampadine = await _segnale_con_beta_senza_corrente(hass, banco, freezer)
    _riaccesa_dall_interruttore(lampadine[BETA])
    await hass.async_block_till_done()
    await _avanza(hass, freezer, 1)
    foto = _segnale(hass, "prova").fotografia
    assert [membro["entity_id"] for membro in foto["membri"]] == [ALFA, BETA]
    assert _com_e(hass, BETA)[1] == VERDE_HS
    await _fine_fascia(hass, "prova")
    await hass.async_block_till_done()
    _come_prima(hass, ALFA)
    assert _com_e(hass, BETA) == (True, (30.0, 50.0), 255)


async def test_rimessa_del_gruppo_non_riuscita(hass: HomeAssistant, banco, freezer) -> None:
    """A fine fascia lo spegnimento di beta non riesce: la fotografia di beta resta in attesa
    e dopo ``RIPROVA_SECONDI`` beta si rimette di nuovo; con un solo avviso. 10.3.7: lampadina
    per lampadina (prima tornava la fotografia intera del gruppo e si rimettevano di nuovo
    tutte le lampadine)."""
    lampadine = await _due_vmc(hass, banco, freezer)
    await _accendi(hass, "prova", GRUPPO)
    beta = lampadine[BETA]
    spegni = beta.async_turn_off

    async def non_risponde(**kwargs: Any) -> None:
        beta.async_turn_off = spegni  # la volta dopo risponde
        raise TimeoutError("beta non risponde")

    beta.async_turn_off = non_risponde
    await _fine_fascia(hass, "prova")
    prova = _segnale(hass, "prova")
    assert prova.fotografia is None and list(prova.in_attesa) == [BETA]
    _come_prima(hass, ALFA)
    assert _com_e(hass, BETA)[0] is True
    await _avanza_esatto(hass, freezer, RIPROVA_SECONDI)
    _come_prima(hass, ALFA, BETA)
    assert prova.fotografia is None


# ---------------------------------------------- 3. dal gruppo a una sua lampadina e il contrario
async def test_dal_gruppo_a_una_sua_lampadina(hass: HomeAssistant, banco, freezer) -> None:
    """Il verde sul gruppo, poi si sceglie alfa: beta torna spenta, alfa resta nel segnale con
    la fotografia di prima del gruppo (arancio tenue, non il verde); a fine fascia alfa torna
    arancio tenue. 10.3.2: la fotografia di alfa prendeva il verde e alfa restava verde (e il
    gruppo rimesso intero riaccendeva beta)."""
    await _due_vmc(hass, banco, freezer)
    await _accendi(hass, "prova", GRUPPO)
    await _scegli(hass, _della("select", OGGETTO_LAMPADINA, "prova"), ALFA)
    prova = _segnale(hass, "prova")
    assert prova.fotografia["entity_id"] == ALFA
    assert prova.fotografia["hs_color"] == [30.0, 50.0]
    assert _com_e(hass, ALFA)[:2] == (True, VERDE_HS)
    _come_prima(hass, BETA)
    await _fine_fascia(hass, "prova")
    _come_prima(hass, ALFA, BETA)


async def test_da_una_lampadina_al_suo_gruppo(hass: HomeAssistant, banco, freezer) -> None:
    """Il verde su alfa, poi si sceglie il gruppo: la fotografia del gruppo ha alfa com'era
    prima (arancio tenue, dalla chiamata che la sta rimettendo) e beta spenta; a fine fascia
    alfa arancio tenue e beta spenta. 10.3.2: il gruppo fotografato con il verde di alfa e a
    fine fascia alfa e beta restavano verdi."""
    await _due_vmc(hass, banco, freezer)
    await _accendi(hass, "prova", ALFA)
    await _scegli(hass, _della("select", OGGETTO_LAMPADINA, "prova"), GRUPPO)
    membri = {m["entity_id"]: m for m in _segnale(hass, "prova").fotografia[MEMBRI]}
    assert membri[ALFA]["hs_color"] == [30.0, 50.0] and membri[BETA]["acceso"] is False
    await _fine_fascia(hass, "prova")
    _come_prima(hass, ALFA, BETA)


async def test_lampadina_del_gruppo_in_attesa_durante_il_segnale(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Con il verde sul gruppo, una fotografia in attesa di alfa (dentro il gruppo) e una del
    gruppo due (alfa e gamma) non si rimettono mentre il segnale è in corso: gamma sì, alfa
    no (prima il verde su alfa veniva coperto) e la sua fotografia in attesa entra in quella
    del segnale (com'era prima di tutto); a fine segnale alfa torna così."""
    await _due_vmc(hass, banco, freezer)
    await _accendi(hass, "prova", GRUPPO)
    prova = _segnale(hass, "prova")
    beta_prima = next(m for m in prova.fotografia[MEMBRI] if m["entity_id"] == BETA)
    alfa = fotografia(ALFA, State(ALFA, STATE_ON, {"color_mode": "hs", "hs_color": (10.0, 20.0), "brightness": 30}))
    gamma = fotografia(GAMMA, State(GAMMA, STATE_OFF))
    due = fotografia(GRUPPO_DUE, State(GRUPPO_DUE, STATE_ON), [alfa, gamma])
    prova.in_attesa = {GRUPPO_DUE: due}
    prova._valuta()  # noqa: SLF001
    await hass.async_block_till_done()
    assert prova.in_attesa == {}
    assert prova.fotografia[MEMBRI] == [beta_prima, alfa]
    assert _com_e(hass, GAMMA)[0] is False
    assert _com_e(hass, ALFA)[:2] == (True, VERDE_HS)
    # il gruppo intero (lampadina per lampadina) e beta entrano anche loro; un gruppo
    # salvato da una versione di prima (senza le sue lampadine) che si accavalla resta in
    # attesa fino alla fine del segnale
    vecchio = {"entity_id": GRUPPO_DUE, "acceso": True, "brightness": 10}
    spenta = fotografia(BETA, State(BETA, STATE_OFF))
    prova.in_attesa[GRUPPO] = fotografia(GRUPPO, State(GRUPPO, STATE_OFF), [alfa])
    prova.in_attesa[GRUPPO_DUE] = vecchio
    prova.in_attesa[BETA] = spenta
    prova._valuta()  # noqa: SLF001
    await hass.async_block_till_done()
    assert prova.in_attesa == {GRUPPO_DUE: vecchio}
    assert prova.fotografia[MEMBRI] == [alfa, spenta]
    await _fine_fascia(hass, "prova")
    await hass.async_block_till_done()
    # a fine segnale si rimettono, nell'ordine: il gruppo, alfa (la sua fotografia in
    # attesa), il gruppo due di prima (solo la luminosità 10, anche su alfa) e beta
    assert _com_e(hass, ALFA) == (True, (10.0, 20.0), 10)
    assert _com_e(hass, GAMMA)[0] is True and _com_e(hass, BETA)[0] is False
    assert prova.in_attesa == {}


async def test_fotografia_in_attesa_della_lampadina_del_segnale(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Con il verde su alfa, una fotografia in attesa di alfa stessa (com'era prima di
    tutto) prende il posto di quella del segnale: a fine fascia alfa torna così."""
    await _due_vmc(hass, banco, freezer)
    await _accendi(hass, "prova", ALFA)
    prova = _segnale(hass, "prova")
    prima = fotografia(ALFA, State(ALFA, STATE_ON, {"color_mode": "hs", "hs_color": (10.0, 20.0), "brightness": 30}))
    prova.in_attesa = {ALFA: prima}
    prova._valuta()  # noqa: SLF001
    await hass.async_block_till_done()
    assert prova.in_attesa == {}
    assert prova.fotografia == prima
    assert _com_e(hass, ALFA)[:2] == (True, VERDE_HS)
    await _fine_fascia(hass, "prova")
    await hass.async_block_till_done()
    assert _com_e(hass, ALFA) == (True, (10.0, 20.0), 30)


async def test_gruppo_dentro_salvato_prima_della_10_3_3_resta_in_attesa(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Con il verde su «esterno» (con dentro il gruppo), una fotografia in attesa del gruppo
    salvata da una versione di prima (senza le sue lampadine) non può entrare lampadina per
    lampadina: resta in attesa fino alla fine del segnale, poi si rimette."""
    await _due_vmc(hass, banco, freezer)
    await _accendi(hass, "prova", ESTERNO)
    prova = _segnale(hass, "prova")
    vecchio = {"entity_id": GRUPPO, "acceso": True, "brightness": 10}
    prova.in_attesa = {GRUPPO: vecchio}
    prova._valuta()  # noqa: SLF001
    await hass.async_block_till_done()
    assert prova.in_attesa == {GRUPPO: vecchio}
    assert _com_e(hass, ALFA)[:2] == (True, VERDE_HS)
    await _fine_fascia(hass, "prova")
    await hass.async_block_till_done()
    assert prova.in_attesa == {}
    assert _com_e(hass, ALFA)[2] == _com_e(hass, BETA)[2] == 10


# ------------------------------------------------------- 4. dopo un riavvio e con un nuovo nome
async def test_lampadine_del_gruppo_salvate_valgono_dopo_il_riavvio(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Dopo un riavvio la «prova» ha la fotografia del gruppo con alfa e beta e il gruppo non
    è ancora disponibile (senza l'elenco delle sue lampadine): la «seconda», che ha scelto
    alfa, aspetta. 10.3.2: prendeva alfa (non sapeva che era dentro il gruppo)."""
    freezer.move_to(_ora(10))
    chiamate = _servizi_luce(hass)
    _ricorda_impostazioni(hass)
    foto = fotografia(
        GRUPPO,
        State(GRUPPO, STATE_OFF),
        [fotografia(ALFA, State(ALFA, STATE_OFF)), fotografia(BETA, State(BETA, STATE_OFF))],
    )
    _ricorda(hass, State(IN_CORSO, "Rosso fisso"), {"fotografia": foto})
    _ricorda(hass, State(_della("select", OGGETTO_LAMPADINA, "prova"), GRUPPO), None)
    hass.states.async_set(GRUPPO, STATE_UNAVAILABLE)
    _lampadina(hass, ALFA, stato=STATE_OFF)
    _vmc(hass, "rosso")
    _vmc_seconda(hass)
    prova = await banco()
    await banco("seconda")
    assert prova.fotografia == foto
    await _accendi(hass, "seconda", ALFA)
    assert _testo_di(hass, "seconda") == USATA
    assert [c for c in chiamate if c.data["entity_id"] == ALFA] == []


async def test_lampadina_del_gruppo_rinominata(hass: HomeAssistant, banco, freezer) -> None:
    """Alfa, dentro il gruppo che mostra il verde, rinominata nel registro delle entità: la
    fotografia del gruppo ha il nome nuovo e a fine fascia si rimette la lampadina con il
    nome nuovo."""
    lampadine = await _due_vmc(hass, banco, freezer)
    await _accendi(hass, "prova", GRUPPO)
    registro = er.async_get(hass)
    registro.async_update_entity(ALFA, new_entity_id="light.alfa_2")
    await hass.async_block_till_done()
    prova = _segnale(hass, "prova")
    assert [m["entity_id"] for m in prova.fotografia[MEMBRI]] == ["light.alfa_2", BETA]
    fatte = len(lampadine[ALFA].chiamate)
    await _fine_fascia(hass, "prova")
    assert lampadine[ALFA].chiamate[fatte:] == [
        ("turn_on", {"brightness": 128, "hs_color": (30.0, 50.0), "effect": "off"})
    ]


# ------------------------------------------------------------------------- le regole
def test_membri_dei_gruppi(hass: HomeAssistant) -> None:
    """Le lampadine dentro: «entity_id» (gruppi di Home Assistant, Hue) e «group_entities»
    (gruppi di un'integrazione), solo lampadine, senza sé stesso e senza doppioni; con il
    gruppo non disponibile o sconosciuto senza elenco quelle viste l'ultima volta; un gruppo
    disponibile senza elenco non è più un gruppo. 10.3.11 (B3): senza stato quelle viste
    l'ultima volta solo con la voce nel registro delle entità (si ricarica o si rinomina);
    senza voce il gruppo è eliminato e non ha lampadine (prima le aveva fino al riavvio)."""
    registro = er.async_get(hass)
    registro.async_get_or_create("light", "prova", "gruppo", suggested_object_id="gruppo")
    hass.states.async_set(
        GRUPPO,
        STATE_ON,
        {"entity_id": [ALFA, "switch.presa", GRUPPO, ALFA, 3], "group_entities": [BETA, ALFA]},
    )
    assert membri_diretti(hass, GRUPPO) == (ALFA, BETA)
    assert hass.data[DATI_MEMBRI][GRUPPO] == (ALFA, BETA)
    hass.states.async_set(GRUPPO, STATE_UNAVAILABLE, {"entity_id": "light.non_un_elenco"})
    assert membri_diretti(hass, GRUPPO) == (ALFA, BETA)
    hass.states.async_set(GRUPPO, STATE_UNKNOWN)
    assert membri_diretti(hass, GRUPPO) == (ALFA, BETA)
    hass.states.async_remove(GRUPPO)
    assert membri_diretti(hass, GRUPPO) == (ALFA, BETA)
    registro.async_remove(GRUPPO)
    assert membri_diretti(hass, GRUPPO) == ()
    hass.states.async_set(GRUPPO, STATE_ON)
    assert membri_diretti(hass, GRUPPO) == ()
    assert GRUPPO not in hass.data[DATI_MEMBRI]
    assert membri_diretti(hass, "Aggiorna Elenco Lampadine") == ()
    # gruppo Hue: «entity_id» è un set (homeassistant/components/hue/v2/group.py), in ordine
    hass.states.async_set(GRUPPO, STATE_ON, {"is_hue_group": True, "entity_id": {BETA, ALFA, 3}})
    assert membri_diretti(hass, GRUPPO) == (ALFA, BETA)
    hass.states.async_set(GRUPPO, STATE_ON, {"group_entities": frozenset({GAMMA})})
    assert membri_diretti(hass, GRUPPO) == (GAMMA,)


def test_dentro_i_gruppi_anche_annidati(hass: HomeAssistant) -> None:
    """``coperte``: la lampadina e tutto quello che c'è dentro (anche i gruppi annidati e le
    lampadine della fotografia); ``foglie``: solo le lampadine vere, in ordine, senza
    ripetizioni; un gruppo che contiene sé stesso (attraverso un altro) non blocca nulla."""
    hass.states.async_set(ESTERNO, STATE_ON, {"entity_id": [GRUPPO, DELTA, ALFA]})
    hass.states.async_set(GRUPPO, STATE_ON, {"entity_id": [ALFA, BETA, ESTERNO]})
    assert coperte(hass, ESTERNO) == {ESTERNO, GRUPPO, DELTA, ALFA, BETA}
    assert coperte(hass, ALFA) == {ALFA}
    assert coperte(hass, GAMMA, [ALFA]) == {GAMMA, ALFA}
    assert foglie(hass, ESTERNO) == [DELTA, ALFA, BETA]
    assert foglie(hass, ALFA) == []


def test_fotografia_del_gruppo() -> None:
    """La fotografia di un gruppo con quelle delle sue lampadine; dopo un riavvio valgono
    solo quelle valide (senza gruppi dentro); rinominata una lampadina, anche dentro."""
    alfa = fotografia(ALFA, State(ALFA, STATE_ON, {"brightness": 10}))
    foto = fotografia(GRUPPO, State(GRUPPO, STATE_OFF), [alfa])
    assert foto == {"entity_id": GRUPPO, "acceso": False, MEMBRI: [alfa]}
    salvata = {**foto, MEMBRI: [{**alfa, MEMBRI: [alfa]}, {"entity_id": "switch.x", "acceso": True}]}
    assert fotografia_valida(salvata) == foto
    # un gruppo resta un gruppo anche senza fotografie valide delle sue lampadine
    assert fotografia_valida({**foto, MEMBRI: [{"entity_id": 3}]}) == {"entity_id": GRUPPO, "acceso": False, MEMBRI: []}
    assert fotografia_valida({**foto, MEMBRI: "no"}) == {"entity_id": GRUPPO, "acceso": False}
    assert fotografia_valida(None) is None
    rinominata = rinomina(foto, ALFA, "light.alfa_2")
    assert rinominata[MEMBRI][0]["entity_id"] == "light.alfa_2"
    assert rinomina(foto, GRUPPO, "light.g2")["entity_id"] == "light.g2"
    assert foto[MEMBRI][0]["entity_id"] == ALFA  # la fotografia di partenza non cambia


async def test_gruppo_con_tutte_le_lampadine_non_disponibili(
    hass: HomeAssistant, banco, freezer, caplog: pytest.LogCaptureFixture
) -> None:
    """A fine fascia il gruppo c'è ma nessuna delle sue lampadine è disponibile: nessuna
    chiamata, le due fotografie in attesa; quando tornano, ognuna com'era."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    chiamate = _servizi_luce(hass)
    hass.states.async_set(GRUPPO, STATE_ON, {"supported_color_modes": ["hs"], "entity_id": [ALFA, BETA]})
    _lampadina(hass, ALFA, stato=STATE_OFF)
    _lampadina(hass, BETA, stato=STATE_OFF)
    _vmc(hass, "bianco", "Velocità 1")
    segnale = await banco()
    await _accendi(hass, "prova", GRUPPO)
    assert _testo(hass) == "Verde fisso"
    _lampadina(hass, ALFA, stato=STATE_UNAVAILABLE)
    _lampadina(hass, BETA, stato=STATE_UNAVAILABLE)
    await hass.async_block_till_done()
    fatte = len(chiamate)
    await _fine_fascia(hass, "prova")
    assert len(chiamate) == fatte
    assert set(segnale.in_attesa) == {ALFA, BETA}
    _lampadina(hass, ALFA, stato=STATE_ON)
    _lampadina(hass, BETA, stato=STATE_ON)
    await hass.async_block_till_done()
    assert sorted((c.service, c.data["entity_id"]) for c in chiamate[fatte:]) == [
        ("turn_off", ALFA),
        ("turn_off", BETA),
    ]
    assert segnale.in_attesa == {}
    assert not [r for r in caplog.records if r.levelno >= logging.WARNING and "Segnale" in r.getMessage()]


# ------------------------------------------------------------------- versione 10.3.3
def test_versione_10_3_3() -> None:
    """Manifest e intestazione della scheda nativa (riga 3) dicono 10.3.3 o una versione
    dopo (la stessa: tests/nativa/test_v1034_letture_fermo.py)."""
    import json
    from pathlib import Path

    from tests.versioni import almeno

    radice = Path(__file__).resolve().parents[1]
    manifest = json.loads(
        (radice / "custom_components/vmc_master/manifest.json").read_text(encoding="utf-8")
    )
    assert almeno(manifest["version"], "10.3.3")
    scheda = radice / "custom_components/vmc_master/nativa/scheda_nativa.txt"
    terza = scheda.read_text(encoding="utf-8").splitlines()[2]
    assert (
        f"SCHEDA MANUALE INTERFACCIA VMC HELTY FLOW PLUS RELEASE [VER. {manifest['version']}]"
        in terza
    )
