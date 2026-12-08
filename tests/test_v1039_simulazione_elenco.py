"""10.3.9: simulazione indipendente dell'elenco delle lampadine del Segnale Luminoso con tre VMC.

La regola della 10.3.9 (richiesta del proprietario): l'elenco «Seleziona Lampadina Segnale
Luminoso» di una VMC (attributo ``options`` di ``select.vmc_‹nome›_selected_light_entity``,
prima opzione «Aggiorna Elenco Lampadine» = nessuna lampadina) mostra solo le luci a colori
(``light.*`` con un modo a colori fra i ``supported_color_modes``) che non hanno NIENTE in
comune con la luce scelta in una qualunque altra VMC, anche con l'Invio Segnale Luminoso
(``switch.vmc_‹nome›_segnale_luminoso``) spento. «In comune»: le coperture delle due luci si
toccano, dove la copertura di una luce è la luce più tutte le luci dentro di lei se è un
gruppo (anche dentro i gruppi che contiene). I membri di un gruppo sono nell'attributo
``entity_id`` (gruppi di Home Assistant: lista; Hue: può essere un insieme) o
``group_entities`` (ZHA/MQTT/WLED). La scelta della VMC stessa resta sempre nel suo elenco; le
luci senza colori non ci sono mai. Gli elenchi di tutte le VMC si riscrivono da soli quando
un'altra VMC cambia scelta (anche tornando ad «Aggiorna Elenco Lampadine»), quando una VMC
parte dopo con la scelta ripristinata, quando una VMC viene tolta (``lascia``) e quando cambia
un gruppo. La scelta con ``select.select_option`` di una luce che l'elenco non mostra è
rifiutata (``ServiceValidationError``): dall'interfaccia due VMC non arrivano mai a scelte che
si toccano.

Che cosa si simula, in un Home Assistant vero (fixture del plugin delle prove):

- una casa con 6 lampadine a colori vere (``LampadinaVera``), 2 luci senza colori vere (solo
  luminosità, solo bianco regolabile), 7 gruppi veri di Home Assistant (piattaforma
  ``group``: due gruppi con una lampadina in comune, gruppi dentro gruppi su tre livelli, un
  gruppo a colori con dentro una luce senza colori, un gruppo senza colori dentro un gruppo a
  colori), un gruppo «Hue» (stato scritto con ``entity_id`` come insieme Python) e un gruppo
  «ZHA» (``group_entities``); in una prova anche un gruppo creato da Impostazioni → Aiutanti
  (voce di configurazione ricaricata con lampadine nuove);
- tre VMC («nord», «centro», «sud»), ognuna con il suo motore ``SegnaleLuminoso`` e le sue
  10 entità (fixture ``banco``);
- un ORACOLO scritto qui dalla descrizione della casa (``Casa``: copertura ricorsiva,
  luci a colori dichiarate), senza nessuna funzione di ``segnale.py``: per ogni stato (le tre
  scelte) dice l'elenco atteso di ogni VMC;
- l'esplorazione completa (``test_esplorazione_completa``, in 17 parti secondo la scelta
  della «nord», così ``-n 8`` la fa in parallelo): una visita in ampiezza di tutti gli stati
  raggiungibili dall'interfaccia; da ogni stato ogni VMC prova OGNI luce della casa (e
  «Aggiorna Elenco Lampadine») con il servizio ``select.select_option``: il servizio deve
  accettare esattamente le luci che l'oracolo mette nell'elenco e rifiutare le altre; dopo
  ogni chiamata (accettata o rifiutata) i tre elenchi si confrontano con l'oracolo e una
  scelta nuova non tocca mai quella di un'altra VMC. Gli stati visitati devono essere tutti e
  soli gli stati validi dell'oracolo: 1021 stati, 55134 prove (23829 accettate, 31305
  rifiutate), 20766 ritorni allo stato di partenza (``test_numeri_della_simulazione``); con
  i 2249 passi per andare da uno stato all'altro sono 78149 chiamate al servizio e 234498
  confronti di un elenco con l'oracolo (i conti di ogni prova: ``-rP`` senza ``-n``, righe
  «CONTI»);
- scenari a parte: VMC tolta (``lascia``), VMC che parte dopo con la scelta ripristinata,
  tre VMC che ripartono con le scelte ripristinate (anche doppie, di prima della 10.3.9),
  Invio acceso o spento (tutte le 8 combinazioni, e una passeggiata a caso con il segnale che
  si vede davvero e il tempo che passa), gruppi che cambiano mentre le VMC sono avviate
  (Hue, ZHA, aiutante ricaricato).

Nessuna prova chiama ``coperte``, ``membri_diretti``, ``foglie``, ``opzioni_lampadina`` o altri
aiuti di ``segnale.py`` per il risultato atteso: il motore si guarda solo da fuori (stati e
servizi di Home Assistant); ``lascia`` (VMC tolta) e ``imposta`` (per rimettere una scelta
doppia che l'interfaccia non permette più) sono le sole chiamate dirette al motore.

Una lampadina tolta dal gruppo scelto mentre il segnale è in corso sul gruppo (Invio acceso,
le lampadine del colore del segnale): con la 10.3.9 restava del segnale di quella VMC (nella
sua fotografia, del colore del segnale) fino alla fine del segnale, e fino ad allora fuori
dagli elenchi delle altre VMC; dalla 10.3.10 torna subito com'era e subito negli elenchi delle
altre VMC, come per l'oracolo (``test_lampadina_tolta_dal_gruppo_durante_il_segnale``). La
prova dei cambi dei gruppi ferma comunque il segnale prima del cambio e lo riaccende dopo
(com'era nella 10.3.9).
Con la 10.3.8 (nessun filtro) non passano le prove che confrontano gli elenchi con più VMC.
"""

from __future__ import annotations

import itertools
import random
from collections import Counter, deque
from collections.abc import Iterable, Mapping, Sequence
from datetime import timedelta
from typing import Any

import pytest
from homeassistant.components.light import ColorMode, LightEntity
from homeassistant.const import STATE_ON
from homeassistant.core import HomeAssistant, State
from homeassistant.exceptions import ServiceValidationError
from homeassistant.setup import async_setup_component

import custom_components.vmc_master  # noqa: F401  # prima delle fixture (vedi conftest)
from custom_components.vmc_master.nativa.assemblaggio import aggiungi_con_piattaforme
from custom_components.vmc_master.nativa.segnale import OGGETTO_LAMPADINA
from tests.test_v101_voce_notifiche import _ricorda
from tests.test_v103_segnale_luminoso import (  # noqa: F401  (banco: fixture)
    _avanza,
    _ora,
    _scegli,
    _servizio,
    banco,
)
from tests.test_v1032_segnale import LampadinaVera, _segnale
from tests.test_v1037_segnale_gruppi import _gruppo_aiutante, _vmc_di

AGG = "Aggiorna Elenco Lampadine"
"""La prima opzione di ogni elenco: nessuna lampadina."""
NOMI = ("nord", "centro", "sud")
"""Le tre VMC della simulazione (lo stato è la tupla delle loro scelte, in quest'ordine)."""
MODI_COLORE = frozenset({"hs", "xy", "rgb", "rgbw", "rgbww"})
"""I modi a colori (``color_temp`` da solo è un bianco regolabile, non un colore)."""


def _scelta(nome: str) -> str:
    return f"select.vmc_{nome}_selected_light_entity"


def _invio(nome: str) -> str:
    return f"switch.vmc_{nome}_segnale_luminoso"


def _in_corso(nome: str) -> str:
    return f"sensor.vmc_{nome}_segnale_luminoso_in_corso"


# ============================================================================ la casa
ALFA, BETA, GAMMA = "light.alfa", "light.beta", "light.gamma"
DELTA, EPSILON, ZETA = "light.delta", "light.epsilon", "light.zeta"
LAMPADINE = (ALFA, BETA, GAMMA, DELTA, EPSILON, ZETA)
"""Le lampadine a colori vere (``LampadinaVera``: hs e color_temp)."""
FIOCA, CALDA = "light.fioca", "light.calda"
"""Le luci vere senza colori: «fioca» solo luminosità, «calda» solo bianco regolabile."""
COPPIA, COPPIA_DUE, ESTERNO = "light.coppia", "light.coppia_due", "light.esterno"
TUTTO, MISTO, BIANCHE, SERALE = "light.tutto", "light.misto", "light.bianche", "light.serale"
HUE, ZHA = "light.hue", "light.zha"
GRUPPO = "light.gruppo"
"""Il gruppo creato da Impostazioni → Aiutanti (solo in ``test_gruppo_aiutante_ricaricato``)."""

GRUPPI_HA: dict[str, tuple[str, ...]] = {
    COPPIA: (ALFA, BETA),
    COPPIA_DUE: (ALFA, GAMMA),  # alfa in comune con «coppia»
    ESTERNO: (COPPIA, DELTA),  # un gruppo dentro un gruppo
    TUTTO: (ESTERNO, COPPIA_DUE, EPSILON),  # tre livelli: tutto → esterno → coppia → alfa
    MISTO: (EPSILON, FIOCA),  # a colori, con dentro una luce senza colori
    BIANCHE: (FIOCA, CALDA),  # senza colori
    SERALE: (ZETA, BIANCHE),  # a colori, con dentro il gruppo senza colori
}
"""I gruppi veri di Home Assistant (piattaforma ``group``) e le luci direttamente dentro."""
MEMBRI_HUE = frozenset({BETA, DELTA})
"""Il gruppo «Hue»: attributo ``entity_id`` scritto come insieme Python."""
MEMBRI_ZHA = (GAMMA, ZETA)
"""Il gruppo «ZHA»: attributo ``group_entities``."""


class LuceSenzaColori(LightEntity):
    """Una luce vera senza colori: solo luminosità o solo bianco regolabile."""

    _attr_should_poll = False
    _attr_min_color_temp_kelvin = 2000
    _attr_max_color_temp_kelvin = 6500

    def __init__(self, oggetto: str, modo: ColorMode) -> None:
        self._attr_unique_id = f"simulazione_{oggetto}"
        self.entity_id = f"light.{oggetto}"
        self._attr_name = oggetto
        self._attr_is_on = True
        self._attr_supported_color_modes = {modo}
        self._attr_color_mode = modo
        self._attr_brightness = 100
        if modo == ColorMode.COLOR_TEMP:
            self._attr_color_temp_kelvin = 2700

    async def async_turn_on(self, **kwargs: Any) -> None:
        self._attr_is_on = True
        self.async_write_ha_state()

    async def async_turn_off(self, **kwargs: Any) -> None:
        self._attr_is_on = False
        self.async_write_ha_state()


async def _casa(hass: HomeAssistant) -> None:
    """La casa della simulazione in Home Assistant: gruppi veri, lampadine vere, luci senza
    colori vere, gruppo «Hue» e gruppo «ZHA» (solo stati, come li scrivono le integrazioni)."""
    assert await async_setup_component(
        hass,
        "light",
        {
            "light": [
                {
                    "platform": "group",
                    "name": gruppo.removeprefix("light."),
                    "unique_id": f"simulazione_{gruppo.removeprefix('light.')}",
                    "entities": list(membri),
                }
                for gruppo, membri in GRUPPI_HA.items()
            ]
        },
    )
    vere: list[LightEntity] = [
        LampadinaVera(lampadina.removeprefix("light."), n % 2 == 0)
        for n, lampadina in enumerate(LAMPADINE)
    ]
    vere += [
        LuceSenzaColori("fioca", ColorMode.BRIGHTNESS),
        LuceSenzaColori("calda", ColorMode.COLOR_TEMP),
    ]
    await (await aggiungi_con_piattaforme(hass))("light", vere)
    hass.states.async_set(
        HUE,
        STATE_ON,
        {
            "supported_color_modes": ["hs", "color_temp"],
            "is_hue_group": True,
            "entity_id": set(MEMBRI_HUE),
        },
    )
    hass.states.async_set(
        ZHA, STATE_ON, {"supported_color_modes": ["xy"], "group_entities": list(MEMBRI_ZHA)}
    )
    await hass.async_block_till_done()


# ============================================================================ l'oracolo
class Casa:
    """L'oracolo: la casa come descritta qui sopra (membri diretti di ogni gruppo, luci a
    colori) e la regola della 10.3.9, senza nulla di ``segnale.py``."""

    def __init__(self, membri: Mapping[str, Iterable[str]], colori: Iterable[str]) -> None:
        self.membri = {gruppo: tuple(dentro) for gruppo, dentro in membri.items()}
        self.colori = frozenset(colori)
        self._coperture: dict[str, frozenset[str]] = {}

    def con(self, gruppo: str, membri: Iterable[str], *, a_colori: bool = True) -> Casa:
        """La stessa casa con il gruppo ``gruppo`` che ha adesso ``membri``."""
        colori = self.colori | {gruppo} if a_colori else self.colori - {gruppo}
        return Casa({**self.membri, gruppo: tuple(membri)}, colori)

    def copertura(self, luce: str) -> frozenset[str]:
        """La luce e, se è un gruppo, ogni luce dentro di lei, anche dentro i gruppi che
        contiene (visita ricorsiva in profondità)."""
        if luce not in self._coperture:
            viste: set[str] = set()

            def apri(una: str) -> None:
                viste.add(una)
                for membro in self.membri.get(una, ()):
                    if membro.startswith("light.") and membro not in viste:
                        apri(membro)

            apri(luce)
            self._coperture[luce] = frozenset(viste)
        return self._coperture[luce]

    def si_toccano(self, una: str, altra: str) -> bool:
        """Due scelte hanno qualcosa in comune («Aggiorna Elenco Lampadine» con nulla)."""
        return AGG not in (una, altra) and not self.copertura(una).isdisjoint(
            self.copertura(altra)
        )

    def opzioni(self, scelte: Sequence[str], i: int, attive: Iterable[int] = range(3)) -> list[str]:
        """L'elenco atteso della VMC ``i`` con le ``scelte`` (solo le VMC ``attive`` contano):
        «Aggiorna Elenco Lampadine», poi in ordine le luci a colori che non toccano la scelta
        di nessun'altra VMC, più la scelta della VMC stessa."""
        altrove = [scelte[j] for j in attive if j != i and scelte[j] != AGG]
        libere = {
            luce
            for luce in self.colori
            if not any(self.si_toccano(luce, altra) for altra in altrove)
        }
        if scelte[i] != AGG:
            libere.add(scelte[i])
        return [AGG, *sorted(libere)]

    def valido(self, scelte: Sequence[str]) -> bool:
        return not any(self.si_toccano(a, b) for a, b in itertools.combinations(scelte, 2))

    def stati_validi(self) -> set[tuple[str, str, str]]:
        """Tutte le scelte delle tre VMC che non si toccano a due a due."""
        possibili = (AGG, *sorted(self.colori))
        return {s for s in itertools.product(possibili, repeat=3) if self.valido(s)}


NON_A_COLORI = frozenset({FIOCA, CALDA, BIANCHE})
CASA = Casa(
    {**GRUPPI_HA, HUE: tuple(sorted(MEMBRI_HUE)), ZHA: MEMBRI_ZHA},
    {*LAMPADINE, COPPIA, COPPIA_DUE, ESTERNO, TUTTO, MISTO, SERALE, HUE, ZHA},
)
TUTTE_LE_LUCI = tuple(sorted(CASA.colori | NON_A_COLORI))
"""Le 17 luci della casa (14 a colori, 3 senza)."""


def _da_provare(casa: Casa) -> tuple[str, ...]:
    """Le scelte che ogni VMC prova da ogni stato: «Aggiorna Elenco Lampadine» e ogni luce
    della casa, anche quelle senza colori."""
    return (AGG, *sorted(casa.colori | NON_A_COLORI))


# ============================================================ la simulazione in Home Assistant
_SIMULAZIONI: list[Simulazione] = []
"""Le simulazioni della prova in corso (per i conti stampati alla fine)."""


@pytest.fixture(autouse=True)
def _conti_della_prova(request):
    """Alla fine di ogni prova i conti delle sue simulazioni (stati, chiamate, confronti):
    si vedono con ``-rP`` senza ``-n`` (righe «CONTI»)."""
    _SIMULAZIONI.clear()
    yield
    for simulazione in _SIMULAZIONI:
        print(f"\nCONTI {request.node.name}: {dict(sorted(simulazione.conti.items()))}")
    _SIMULAZIONI.clear()


class Simulazione:
    """Le tre VMC in Home Assistant viste da fuori, con lo stato atteso (``scelte``) e i conti
    di stati, chiamate e confronti."""

    def __init__(
        self, hass: HomeAssistant, casa: Casa = CASA, attive: Iterable[int] = range(3)
    ) -> None:
        _SIMULAZIONI.append(self)
        self.hass = hass
        self.casa = casa
        self.da_provare = _da_provare(casa)
        self.attive = list(attive)
        self.scelte: tuple[str, str, str] = (AGG, AGG, AGG)
        self.invio = [False, False, False]
        self.conti: Counter[str] = Counter()

    def _dove(self) -> str:
        return ", ".join(f"{NOMI[j]}={self.scelte[j]}" for j in self.attive)

    def controlla(self) -> None:
        """Gli elenchi (e le scelte) di tutte le VMC attive come dice l'oracolo."""
        for i in self.attive:
            stato = self.hass.states.get(_scelta(NOMI[i]))
            assert stato is not None
            assert stato.state == self.scelte[i], (NOMI[i], stato.state, self._dove())
            attese = self.casa.opzioni(self.scelte, i, self.attive)
            vere = list(stato.attributes["options"])
            if vere != attese:
                raise AssertionError(
                    f"elenco di {NOMI[i]} con [{self._dove()}]"
                    f" (Invio {dict(zip(NOMI, self.invio))}): in più"
                    f" {sorted(set(vere) - set(attese))}, mancano"
                    f" {sorted(set(attese) - set(vere))}; atteso {attese}, visto {vere}"
                )
            self.conti["confronti"] += 1

    async def prova(self, i: int, luce: str, tipo: str) -> bool:
        """La VMC ``i`` sceglie ``luce`` con ``select.select_option``: accettata se e solo se
        l'oracolo la mette nel suo elenco; dopo la chiamata tutti gli elenchi come dice
        l'oracolo e (accettata) la scelta nuova non tocca le scelte delle altre VMC."""
        ammessa = luce in self.casa.opzioni(self.scelte, i, self.attive)
        self.conti["chiamate"] += 1
        self.conti[tipo] += 1
        try:
            await _scegli(self.hass, _scelta(NOMI[i]), luce)
        except ServiceValidationError:
            assert not ammessa, f"{NOMI[i]}: {luce} rifiutata ma è nell'elenco, [{self._dove()}]"
            self.conti["rifiutate"] += 1
            self.conti[f"{tipo}_rifiutate"] += 1
            self.controlla()
            return False
        assert ammessa, f"{NOMI[i]}: {luce} accettata ma non è nell'elenco, [{self._dove()}]"
        self.conti["accettate"] += 1
        self.conti[f"{tipo}_accettate"] += 1
        cambiata = luce != self.scelte[i]
        self.scelte = (*self.scelte[:i], luce, *self.scelte[i + 1 :])
        # l'invariante: dall'interfaccia nessuna scelta nuova tocca quella di un'altra VMC
        # (la scelta di prima, di nuovo, resta anche se è doppia: ripristinata o gruppo cambiato)
        for j in self.attive:
            assert not cambiata or j == i or not self.casa.si_toccano(luce, self.scelte[j]), (
                self._dove()
            )
        self.controlla()
        return True

    async def dal_motore(self, i: int, luce: str) -> None:
        """La scelta ``luce`` rimessa nella VMC ``i`` dal motore (come una scelta doppia
        ripristinata all'avvio): solo dopo aver visto che l'interfaccia la rifiuta."""
        _segnale(self.hass, NOMI[i]).imposta({OGGETTO_LAMPADINA: luce})
        await self.hass.async_block_till_done()
        self.conti["dal_motore"] += 1
        self.scelte = (*self.scelte[:i], luce, *self.scelte[i + 1 :])
        self.controlla()

    async def vai(self, meta: Sequence[str]) -> None:
        """Dall'interfaccia allo stato valido ``meta``: prima «Aggiorna Elenco Lampadine» nelle
        VMC che cambiano, poi le scelte nuove (ogni passo controllato)."""
        for i in self.attive:
            if self.scelte[i] not in (meta[i], AGG):
                assert await self.prova(i, AGG, "viaggi")
        for i in self.attive:
            if self.scelte[i] != meta[i]:
                assert await self.prova(i, meta[i], "viaggi"), (NOMI[i], meta[i])
        assert self.scelte == tuple(meta)

    async def prova_tutte(self) -> set[tuple[str, str, str]]:
        """Da questo stato ogni VMC attiva prova ogni luce della casa (e «Aggiorna Elenco
        Lampadine»); dopo ogni scelta accettata si torna allo stato di partenza (con
        l'interfaccia, o dal motore se la scelta di prima tocca quella di un'altra VMC: una
        scelta doppia che l'interfaccia deve rifiutare). Ritorna gli stati raggiunti."""
        partenza = self.scelte
        raggiunti: set[tuple[str, str, str]] = set()
        self.conti["stati"] += 1
        for i in self.attive:
            for luce in self.da_provare:
                if not await self.prova(i, luce, "prove"):
                    continue
                raggiunti.add(self.scelte)
                if self.scelte == partenza:
                    continue
                if not await self.prova(i, partenza[i], "ritorni"):
                    await self.dal_motore(i, partenza[i])
                assert self.scelte == partenza
        return raggiunti

    async def esplora(self, parte: Parte) -> set[tuple[str, str, str]]:
        """Visita in ampiezza degli stati della ``parte``, raggiunti dall'interfaccia: da
        ognuno ``prova_tutte`` (le scelte che portano fuori dalla parte si provano e si
        controllano, ma i loro stati si visitano nella loro parte)."""
        prima, seconde = parte
        radici = [(prima, AGG, AGG)] if seconde is None else [(prima, s, AGG) for s in seconde]
        visti = set(radici)
        coda = deque(radici)
        while coda:
            await self.vai(coda.popleft())
            for raggiunto in sorted(await self.prova_tutte()):
                if _nella_parte(raggiunto, parte) and raggiunto not in visti:
                    visti.add(raggiunto)
                    coda.append(raggiunto)
        return visti

    async def interruttore(self, i: int, acceso: bool) -> None:
        """Invio Segnale Luminoso della VMC ``i``: gli elenchi non cambiano."""
        await _servizio(self.hass, "switch", "turn_on" if acceso else "turn_off", _invio(NOMI[i]))
        assert self.hass.states.get(_invio(NOMI[i])).state == ("on" if acceso else "off")
        self.invio[i] = acceso
        self.conti["interruttori"] += 1
        self.controlla()


async def _tre_vmc(hass: HomeAssistant, banco, freezer, casa: Casa = CASA) -> Simulazione:
    """Alle 10:00:20 (nella fascia oraria) la casa e le tre VMC, verde fisso per tutte
    (con Invio acceso il segnale si vede), Invio spento, nessuna lampadina scelta."""
    freezer.move_to(_ora(10) + timedelta(seconds=20))
    await _casa(hass)
    for nome in NOMI:
        _vmc_di(hass, nome, "bianco", "Velocità 1")
        await banco(nome)
    simulazione = Simulazione(hass, casa)
    simulazione.controlla()
    return simulazione


Parte = tuple[str, tuple[str, ...] | None]
"""Una parte dell'esplorazione completa: la scelta della «nord» e, per la parte più grande
(«nord» senza lampadina), le scelte della «centro» (None: tutte)."""
_CENTRO = (AGG, *sorted(CASA.colori))
PARTI: tuple[Parte, ...] = (
    *((AGG, _CENTRO[n : n + 5]) for n in range(0, len(_CENTRO), 5)),
    *((prima, None) for prima in sorted(CASA.colori)),
)
"""Le 17 parti dell'esplorazione completa (``-n 8`` le fa in parallelo): «nord» senza
lampadina in tre parti (le scelte della «centro» a cinque a cinque), poi una parte per ogni
luce a colori della «nord»."""


def _nella_parte(stato: Sequence[str], parte: Parte) -> bool:
    prima, seconde = parte
    return stato[0] == prima and (seconde is None or stato[1] in seconde)


def _id_parte(parte: Parte) -> str:
    prima, seconde = parte
    if seconde is None:
        return prima.removeprefix("light.")
    centro = (s.removeprefix("light.") if s != AGG else "nessuna" for s in seconde)
    return "nessuna-" + "+".join(centro)


def _attese_della_parte(parte: Parte) -> tuple[set[tuple[str, str, str]], int, int]:
    """Per la ``parte``: gli stati, le prove accettate e le prove accettate che cambiano lo
    stato (i ritorni), secondo l'oracolo."""
    stati = {s for s in CASA.stati_validi() if _nella_parte(s, parte)}
    accettate = cambiano = 0
    for stato in stati:
        for i in range(3):
            opzioni = CASA.opzioni(stato, i)
            for luce in _da_provare(CASA):
                if luce in opzioni:
                    accettate += 1
                    cambiano += luce != stato[i]
    return stati, accettate, cambiano


# ============================================================ l'oracolo da solo (senza HA)
NASCOSTE_A_MANO = {
    # la stessa lampadina; i gruppi che la contengono e quelli che contengono un gruppo che
    # la contiene (esterno → coppia, tutto → esterno → coppia)
    ALFA: {ALFA, COPPIA, COPPIA_DUE, ESTERNO, TUTTO},
    EPSILON: {EPSILON, TUTTO, MISTO},
    ZETA: {ZETA, SERALE, ZHA},
    # le lampadine del gruppo; i gruppi che lo contengono; i gruppi con un membro in comune
    COPPIA: {COPPIA, ALFA, BETA, COPPIA_DUE, ESTERNO, TUTTO, HUE},
    ESTERNO: {ESTERNO, COPPIA, ALFA, BETA, DELTA, COPPIA_DUE, TUTTO, HUE},
    # misto e serale hanno in comune solo la luce senza colori «fioca» (serale → bianche)
    MISTO: {MISTO, EPSILON, TUTTO, SERALE},
    SERALE: {SERALE, ZETA, ZHA, MISTO},
    HUE: {HUE, BETA, DELTA, COPPIA, ESTERNO, TUTTO},
    ZHA: {ZHA, GAMMA, ZETA, COPPIA_DUE, TUTTO, SERALE},
    # tutto: restano solo zeta e serale
    TUTTO: CASA.colori - {ZETA, SERALE},
}
"""Le luci che spariscono dall'elenco di un'altra VMC, contate a mano dalla casa."""


@pytest.mark.parametrize("scelta", sorted(NASCOSTE_A_MANO))
def test_oracolo_come_contato_a_mano(scelta: str) -> None:
    """L'oracolo nasconde nelle altre VMC esattamente quello che si conta a mano; la VMC che
    ha scelto vede tutto; le luci senza colori non ci sono mai."""
    scelte = (scelta, AGG, AGG)
    for i in (1, 2):
        assert CASA.opzioni(scelte, i) == [AGG, *sorted(CASA.colori - NASCOSTE_A_MANO[scelta])]
    assert CASA.opzioni(scelte, 0) == [AGG, *sorted(CASA.colori)]
    assert NON_A_COLORI.isdisjoint(CASA.opzioni(scelte, 1))


def test_numeri_della_simulazione() -> None:
    """I numeri esatti dell'esplorazione completa (somma delle 17 parti di
    ``test_esplorazione_completa``): stati validi raggiungibili, prove (ogni VMC ogni luce
    da ogni stato), prove accettate e rifiutate, ritorni allo stato di partenza."""
    stati = accettate = cambiano = 0
    for parte in PARTI:
        della_parte, a, c = _attese_della_parte(parte)
        stati += len(della_parte)
        accettate += a
        cambiano += c
    assert len(_da_provare(CASA)) == 18 and len(TUTTE_LE_LUCI) == 17
    assert stati == len(CASA.stati_validi()) == 1021
    assert stati * 3 * 18 == 55134
    assert (accettate, 55134 - accettate, cambiano) == (23829, 31305, 20766)
    assert accettate - cambiano == stati * 3  # la scelta di prima, di nuovo: accettata


# ============================================================ la casa in Home Assistant
async def test_la_casa_e_come_descritta(hass: HomeAssistant, freezer) -> None:
    """Controllo della casa (solo Home Assistant, nessun motore): le luci sono quelle della
    descrizione, a colori o no come dichiarato, e i gruppi hanno i membri descritti."""
    freezer.move_to(_ora(10))
    await _casa(hass)
    assert set(hass.states.async_entity_ids("light")) == set(TUTTE_LE_LUCI)
    for luce in TUTTE_LE_LUCI:
        modi = set(hass.states.get(luce).attributes.get("supported_color_modes") or ())
        assert bool(modi & MODI_COLORE) is (luce in CASA.colori), (luce, modi)
    for gruppo, membri in GRUPPI_HA.items():
        assert tuple(hass.states.get(gruppo).attributes["entity_id"]) == membri
    assert hass.states.get(HUE).attributes["entity_id"] == set(MEMBRI_HUE)
    assert tuple(hass.states.get(ZHA).attributes["group_entities"]) == MEMBRI_ZHA


# ============================================================ l'esplorazione completa
@pytest.mark.parametrize("parte", PARTI, ids=_id_parte)
async def test_esplorazione_completa(hass: HomeAssistant, banco, freezer, parte: Parte) -> None:
    """Tutti gli stati della ``parte`` raggiungibili dall'interfaccia (Invio spento in tutte
    le VMC): da ognuno ogni VMC prova ogni luce; il servizio accetta solo le luci
    dell'elenco atteso, gli elenchi sono quelli dell'oracolo dopo ogni chiamata, due scelte
    non si toccano mai. Gli stati visitati sono tutti e soli quelli validi della parte."""
    simulazione = await _tre_vmc(hass, banco, freezer)
    visti = await simulazione.esplora(parte)
    stati, accettate, cambiano = _attese_della_parte(parte)
    conti = simulazione.conti
    assert visti == stati
    assert conti["stati"] == len(stati)
    assert conti["prove"] == len(stati) * 3 * len(simulazione.da_provare)
    assert conti["prove_accettate"] == accettate
    assert conti["ritorni"] == conti["ritorni_accettate"] == cambiano
    assert conti["dal_motore"] == 0


# ============================================================ la VMC tolta
STATI_DA_TOGLIERE = (
    (TUTTO, SERALE, AGG),
    (COPPIA, ZHA, MISTO),
    (HUE, COPPIA_DUE, SERALE),
    (ALFA, ZHA, HUE),
)


@pytest.mark.parametrize("invio", [False, True], ids=["invio_spento", "invio_acceso"])
@pytest.mark.parametrize("tolta", range(3), ids=NOMI)
@pytest.mark.parametrize("scelte", STATI_DA_TOGLIERE, ids=lambda s: "-".join(x[6:] for x in s))
async def test_vmc_tolta(
    hass: HomeAssistant, banco, freezer, scelte: tuple[str, ...], tolta: int, invio: bool
) -> None:
    """La VMC ``tolta`` (eliminata, disattivata o ricaricata: ``lascia``) non conta più: la
    sua luce torna subito negli elenchi delle altre due, che ora la possono scegliere (ogni
    luce provata da ognuna), anche dopo che il tempo passa."""
    assert CASA.valido(scelte)
    simulazione = await _tre_vmc(hass, banco, freezer)
    for i in range(3):
        await simulazione.interruttore(i, invio)
    await simulazione.vai(scelte)
    _segnale(hass, NOMI[tolta]).lascia()
    await hass.async_block_till_done()
    simulazione.attive.remove(tolta)
    simulazione.controlla()
    await simulazione.prova_tutte()
    await _avanza(hass, freezer, 2)
    simulazione.controlla()


# ============================================================ le VMC che partono dopo
@pytest.mark.parametrize("ripristinata", [AGG, *TUTTE_LE_LUCI, "light.tolta_da_ha"])
async def test_vmc_che_parte_dopo(hass: HomeAssistant, banco, freezer, ripristinata: str) -> None:
    """«nord» su «coppia» e «centro» su «zha» dall'interfaccia; la «sud» parte dopo con la
    scelta ripristinata (anche una che tocca quelle delle altre, come una scelta doppia di
    prima della 10.3.9, una luce senza colori o una luce che non c'è più): subito dopo la
    partenza gli elenchi di tutte e tre sono quelli dell'oracolo; poi ogni VMC prova ogni
    luce."""
    freezer.move_to(_ora(10) + timedelta(seconds=20))
    await _casa(hass)
    for nome in NOMI[:2]:
        await banco(nome)
    simulazione = Simulazione(hass, attive=[0, 1])
    await simulazione.vai((COPPIA, ZHA, AGG))
    _ricorda(hass, State(_scelta("sud"), ripristinata), None)
    await banco("sud")
    simulazione.attive.append(2)
    simulazione.scelte = (COPPIA, ZHA, ripristinata)
    simulazione.controlla()
    await simulazione.prova_tutte()


@pytest.mark.parametrize(
    "ripristinate",
    [
        (COPPIA, ZHA, MISTO),  # valide
        (ALFA, COPPIA, AGG),  # doppie (di prima della 10.3.9)
        (TUTTO, HUE, ZETA),  # tutto tocca hue, zeta è libera
        (FIOCA, MISTO, SERALE),  # una luce senza colori; misto e serale toccano fioca
    ],
    ids=lambda s: "-".join(x[6:] if x != AGG else "nessuna" for x in s),
)
async def test_tre_vmc_ripartono(hass: HomeAssistant, banco, freezer, ripristinate) -> None:
    """Riavvio: le tre VMC partono una dopo l'altra con le scelte ripristinate; dopo ogni
    partenza gli elenchi delle VMC già partite sono quelli dell'oracolo; poi ogni VMC prova
    ogni luce."""
    freezer.move_to(_ora(10) + timedelta(seconds=20))
    await _casa(hass)
    simulazione = Simulazione(hass, attive=[])
    for i, nome in enumerate(NOMI):
        _ricorda(hass, State(_scelta(nome), ripristinate[i]), None)
        await banco(nome)
        simulazione.attive.append(i)
        simulazione.scelte = (*ripristinate[: i + 1], *(AGG,) * (2 - i))
        simulazione.controlla()
    await simulazione.prova_tutte()


# ============================================================ Invio acceso o spento
STATI_CAMPIONE = (
    (AGG, AGG, AGG),
    (TUTTO, SERALE, AGG),
    (COPPIA, ZHA, MISTO),
    (HUE, COPPIA_DUE, SERALE),
    (ALFA, ZHA, HUE),
    (ESTERNO, ZETA, AGG),
    (EPSILON, COPPIA, ZHA),
)


@pytest.mark.parametrize(
    "invio",
    list(itertools.product((False, True), repeat=3)),
    ids=lambda t: "".join("1" if x else "0" for x in t),
)
async def test_invio_non_cambia_gli_elenchi(hass: HomeAssistant, banco, freezer, invio) -> None:
    """Con ogni combinazione di Invio (spento o acceso, il segnale che si vede davvero sulle
    lampadine): da ogni stato campione ogni VMC prova ogni luce; accendere o spegnere
    l'Invio di una VMC e il tempo che passa non cambiano nessun elenco."""
    simulazione = await _tre_vmc(hass, banco, freezer)
    for i, acceso in enumerate(invio):
        if acceso:
            await simulazione.interruttore(i, True)
    for stato in STATI_CAMPIONE:
        assert CASA.valido(stato)
        await simulazione.vai(stato)
        await _avanza(hass, freezer, 2)
        simulazione.controlla()
        for i in range(3):
            # il segnale si vede davvero dove l'Invio è acceso e c'è una lampadina
            atteso = "Verde fisso" if invio[i] and stato[i] != AGG else None
            if atteso is not None:
                assert hass.states.get(_in_corso(NOMI[i])).state == atteso, (NOMI[i], stato)
        await simulazione.prova_tutte()
        for i in range(3):
            await simulazione.interruttore(i, not invio[i])
            await simulazione.interruttore(i, invio[i])


@pytest.mark.parametrize("seme", [1, 2])
async def test_passeggiata_con_invio_e_tempo(
    hass: HomeAssistant, banco, freezer, seme: int
) -> None:
    """300 passi a caso dall'interfaccia (scelte nell'elenco e fuori), con l'Invio che si
    accende e si spegne e il tempo che passa (le lampadine rimesse com'erano si liberano):
    gli elenchi sono sempre quelli dell'oracolo."""
    simulazione = await _tre_vmc(hass, banco, freezer)
    for i in range(3):
        await simulazione.interruttore(i, True)
    caso = random.Random(seme)
    for passo in range(300):
        i = caso.randrange(3)
        if caso.random() < 0.6:
            luce = caso.choice(simulazione.casa.opzioni(simulazione.scelte, i))
        else:
            luce = caso.choice(simulazione.da_provare)
        await simulazione.prova(i, luce, "passi")
        if passo % 7 == 6:
            j = caso.randrange(3)
            await simulazione.interruttore(j, not simulazione.invio[j])
        if passo % 10 == 9:
            await _avanza(hass, freezer, caso.choice((0.5, 1.5, 3.0)))
            simulazione.controlla()


# ============================================================ i gruppi che cambiano
CAMBI_DEI_MEMBRI = {
    HUE: [{BETA, DELTA, EPSILON}, {ALFA}, set(), {ZETA, FIOCA}, {BETA, DELTA}],
    ZHA: [[GAMMA, ZETA, EPSILON], [ALFA], [], [CALDA], [GAMMA, ZETA]],
}
"""I membri nuovi dei gruppi Hue e ZHA, uno dopo l'altro (anche nessuno: non è più un gruppo)."""
SCELTE_CON_IL_GRUPPO = {HUE: (HUE, EPSILON, COPPIA_DUE), ZHA: (ZHA, EPSILON, COPPIA)}

@pytest.mark.parametrize(
    ("gruppo", "scelto", "invio"),
    [
        pytest.param(
            gruppo,
            scelto,
            invio,
            id=f"{gruppo[6:]}-{'gruppo_scelto' if scelto else 'gruppo_in_elenco'}"
            f"-{'invio_acceso' if invio else 'invio_spento'}",
        )
        for gruppo, scelto, invio in itertools.product((HUE, ZHA), (True, False), (False, True))
    ],
)
async def test_gruppo_hue_o_zha_che_cambia(
    hass: HomeAssistant, banco, freezer, gruppo: str, scelto: bool, invio: bool
) -> None:
    """Il gruppo Hue (``entity_id`` insieme) o ZHA (``group_entities``) cambia membri con le VMC
    avviate, scelto nella «nord» o solo negli elenchi: dopo ogni cambio gli elenchi di tutte
    sono quelli dell'oracolo con i membri nuovi, anche quando il cambio fa toccare due scelte
    (la scelta di ognuna resta nel suo elenco); poi ogni VMC prova ogni luce. Con il gruppo
    scelto e Invio acceso il segnale della «nord» si ferma prima di ogni cambio e riparte
    dopo: le lampadine tolte durante il segnale restano del segnale fino alla sua fine
    (``test_lampadina_tolta_dal_gruppo_durante_il_segnale``)."""
    simulazione = await _tre_vmc(hass, banco, freezer)
    for i in range(3):
        await simulazione.interruttore(i, invio)
    scelte = SCELTE_CON_IL_GRUPPO[gruppo]
    await simulazione.vai(scelte if scelto else (AGG, *scelte[1:]))
    attributo = "entity_id" if gruppo == HUE else "group_entities"
    for membri in CAMBI_DEI_MEMBRI[gruppo]:
        if scelto and invio:
            await simulazione.interruttore(0, False)
            await _avanza(hass, freezer, 2)
        attributi = dict(hass.states.get(gruppo).attributes)
        attributi[attributo] = set(membri) if gruppo == HUE else list(membri)
        hass.states.async_set(gruppo, STATE_ON, attributi)
        await hass.async_block_till_done()
        simulazione.casa = simulazione.casa.con(gruppo, sorted(membri))
        if scelto and invio:
            await simulazione.interruttore(0, True)
        simulazione.controlla()
        await simulazione.prova_tutte()
        await _avanza(hass, freezer, 2)
        simulazione.controlla()


@pytest.mark.parametrize("invio", [False, True], ids=["invio_spento", "invio_acceso"])
@pytest.mark.parametrize("scelto", [True, False], ids=["gruppo_scelto", "gruppo_in_elenco"])
async def test_gruppo_aiutante_ricaricato(
    hass: HomeAssistant, banco, freezer, scelto: bool, invio: bool
) -> None:
    """Il gruppo di luci creato da Impostazioni → Aiutanti (voce di configurazione «group»)
    modificato dall'interfaccia (la voce si ricarica con le lampadine nuove, anche un gruppo
    come membro): dopo ogni ricarica gli elenchi di tutte sono quelli dell'oracolo; poi ogni
    VMC prova ogni luce."""
    freezer.move_to(_ora(10) + timedelta(seconds=20))
    await _casa(hass)
    voce = await _gruppo_aiutante(hass, [EPSILON])
    for nome in NOMI:
        _vmc_di(hass, nome, "bianco", "Velocità 1")
        await banco(nome)
    simulazione = Simulazione(hass, CASA.con(GRUPPO, [EPSILON]))
    simulazione.controlla()
    for i in range(3):
        await simulazione.interruttore(i, invio)
    await simulazione.vai((GRUPPO if scelto else AGG, ZETA, COPPIA_DUE))
    for membri in ([EPSILON, ALFA], [COPPIA], [ZETA], [EPSILON]):
        hass.config_entries.async_update_entry(voce, options={**voce.options, "entities": membri})
        await hass.config_entries.async_reload(voce.entry_id)
        await hass.async_block_till_done()
        assert list(hass.states.get(GRUPPO).attributes["entity_id"]) == membri
        simulazione.casa = simulazione.casa.con(GRUPPO, membri)
        simulazione.controlla()
        await simulazione.prova_tutte()
        await _avanza(hass, freezer, 2)
        simulazione.controlla()


@pytest.mark.parametrize("tipo", ["aiutante", "hue"])
async def test_lampadina_tolta_dal_gruppo_durante_il_segnale(
    hass: HomeAssistant, banco, freezer, tipo: str
) -> None:
    """La «nord» mostra il segnale (verde fisso, Invio acceso) sul gruppo aiutante {epsilon,
    beta} o sul gruppo Hue {beta, delta}; beta esce dal gruppo (voce ricaricata, o stato Hue
    nuovo). 10.3.10: beta torna subito com'era (prima restava del colore del segnale fino alla
    fine del segnale) e, con i gruppi che la contengono, torna subito negli elenchi di
    «centro» e «sud» come per l'oracolo (prima restava fuori fino alla fine del segnale); la
    «nord» continua sul gruppo. A fine segnale (Invio spento) gli elenchi restano quelli
    dell'oracolo."""
    freezer.move_to(_ora(10) + timedelta(seconds=20))
    await _casa(hass)
    if tipo == "aiutante":
        voce = await _gruppo_aiutante(hass, [EPSILON, BETA])
        gruppo, prima, dopo = GRUPPO, [EPSILON, BETA], [EPSILON]
        casa = CASA.con(GRUPPO, prima)
    else:
        gruppo, prima, dopo = HUE, sorted(MEMBRI_HUE), [DELTA]
        casa = CASA
    for nome in NOMI:
        _vmc_di(hass, nome, "bianco", "Velocità 1")
        await banco(nome)
    simulazione = Simulazione(hass, casa)
    beta_prima = hass.states.get(BETA)
    await simulazione.interruttore(0, True)
    await simulazione.vai((gruppo, AGG, AGG))
    await _avanza(hass, freezer, 2)
    assert hass.states.get(_in_corso("nord")).state == "Verde fisso"
    if tipo == "aiutante":
        hass.config_entries.async_update_entry(voce, options={**voce.options, "entities": dopo})
        await hass.config_entries.async_reload(voce.entry_id)
    else:
        attributi = dict(hass.states.get(HUE).attributes)
        hass.states.async_set(HUE, STATE_ON, {**attributi, "entity_id": set(dopo)})
    await hass.async_block_till_done()
    await _avanza(hass, freezer, 2)
    simulazione.casa = simulazione.casa.con(gruppo, dopo)
    assert hass.states.get(_in_corso("nord")).state == "Verde fisso"
    beta = hass.states.get(BETA)
    assert (beta.state, beta.attributes.get("hs_color"), beta.attributes.get("brightness")) == (
        beta_prima.state,
        beta_prima.attributes.get("hs_color"),
        beta_prima.attributes.get("brightness"),
    )
    simulazione.controlla()
    for i in (1, 2):
        assert BETA in hass.states.get(_scelta(NOMI[i])).attributes["options"]
    await simulazione.interruttore(0, False)
    await _avanza(hass, freezer, 2)
    simulazione.controlla()
    for i in (1, 2):
        assert BETA in hass.states.get(_scelta(NOMI[i])).attributes["options"]
    await simulazione.prova_tutte()
