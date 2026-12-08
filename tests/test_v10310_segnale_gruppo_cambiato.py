"""10.3.10: il Segnale Luminoso con un gruppo di lampadine che CAMBIA durante il segnale.

Richiesta del proprietario (08-12-2026, «poi correggi il difetto»): una lampadina tolta dal
gruppo mentre il gruppo mostra il segnale restava del colore del segnale fino alla fine del
segnale (dalla 10.3.3: la sua fotografia restava in quella del gruppo, ``MEMBRI``, e la
lampadina tornava com'era solo con le altre). Con la 10.3.10 torna subito com'era ed esce
dalla fotografia: non riceve più nulla, alla fine non si tocca, un'altra VMC che l'ha scelta
la prende appena è rimessa (``RILASCIO_SECONDI`` dopo) e torna subito negli elenchi delle altre
VMC. Vale per i gruppi aiutante (la voce si ricarica), per i gruppi di un'integrazione (i
membri cambiano senza ricaricare l'entità), per una lampadina tolta da un gruppo dentro il
gruppo, senza corrente (torna com'era appena torna), spenta a mano, durante la Prova e dopo un
riavvio di Home Assistant con il gruppo cambiato a Home Assistant spento.

Gemella della 10.3.7 (lampadina aggiunta al gruppo durante il segnale, ``_completa``): con il
colore fisso e un gruppo di un'integrazione la lampadina aggiunta restava com'era fino al
prossimo cambio di situazione (il colore fisso si manda una volta sola; la 10.3.7 lo provava
solo con il lampeggio e con il gruppo aiutante, che ricaricandosi rimanda il colore).

Ogni prova ``test_*`` qui sotto non passa sulla 10.3.9 (main a1de8d4) e passa con la 10.3.10,
tranne quelle con «controllo» nel nome, che passano su tutte e due.
"""

from __future__ import annotations

from datetime import timedelta
from pathlib import Path

import pytest
from homeassistant.const import STATE_OFF, STATE_ON
from homeassistant.core import HomeAssistant

import custom_components.vmc_master  # noqa: F401  # prima delle fixture (vedi conftest)
from custom_components.vmc_master.nativa.assemblaggio import aggiungi_con_piattaforme
from custom_components.vmc_master.nativa.segnale import (
    AGGIORNA_ELENCO,
    DATI_SEGNALI,
    MEMBRI,
    OGGETTO_LAMPADINA,
    USATA,
)
from tests.nativa.passaggio.banco import aggiungi_e_avvia, riavvio, voce
from tests.test_v103_segnale_luminoso import (  # noqa: F401  (banco: fixture)
    _avanza,
    _ora,
    _scegli,
    _servizio,
    _vmc,
    banco,
)
from tests.test_v1032_segnale import LampadinaVera
from tests.test_v1037_segnale_gruppi import (
    ALFA,
    ARANCIO,
    BETA,
    GAMMA,
    GIALLO_LAMPEGGIO,
    GRUPPO,
    SPENTE,
    VERDE_HS,
    GruppoIntegrazione,
    LampadinaLenta,
    _accendi,
    _com_e,
    _della,
    _gira,
    _gruppo_aiutante,
    _gruppo_yaml,
    _lampadine,
    _libera,
    _ora_fine,
    _testo_di,
    _vmc_di,
)

ZGRUPPO = "light.zgruppo"
ARANCIO_ACCESA = (STATE_ON, "hs", ARANCIO, 128)


def _membri(segnale) -> list[str]:
    return [m["entity_id"] for m in segnale.fotografia[MEMBRI]]


async def _zgruppo(
    hass: HomeAssistant, membri: list[LampadinaVera], nome: str = "zgruppo"
) -> GruppoIntegrazione:
    gruppo = GruppoIntegrazione(membri)
    gruppo.entity_id, gruppo._attr_unique_id, gruppo._attr_name = (  # noqa: SLF001
        f"light.{nome}", nome, nome
    )
    await (await aggiungi_con_piattaforme(hass))("light", [gruppo])
    await hass.async_block_till_done()
    return gruppo


# ============================================================ 1. lampadina tolta dal gruppo
async def test_lampadina_tolta_dal_gruppo_aiutante_torna_subito_com_era(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Gruppo aiutante [alfa, beta, gamma], verde fisso; l'utente toglie gamma (accesa arancio
    prima del segnale) dall'interfaccia (la voce si ricarica): gamma torna subito arancio ed
    esce dalla fotografia, alfa e beta restano verdi; a fine fascia alfa e beta tornano
    com'erano e gamma resta arancio (prima gamma restava verde fino alla fine)."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    await _lampadine(hass, alfa=True, beta=False, gamma=True)
    voce_gruppo = await _gruppo_aiutante(hass, [ALFA, BETA, GAMMA])
    _vmc(hass, "bianco", "Velocità 1")
    segnale = await banco()
    await _accendi(hass, GRUPPO)
    assert _com_e(hass, GAMMA)[2] == VERDE_HS
    hass.config_entries.async_update_entry(
        voce_gruppo, options={**voce_gruppo.options, "entities": [ALFA, BETA]}
    )
    await hass.config_entries.async_reload(voce_gruppo.entry_id)
    await hass.async_block_till_done()
    await _avanza(hass, freezer, 0.5)
    assert _com_e(hass, GAMMA) == ARANCIO_ACCESA
    assert _membri(segnale) == [ALFA, BETA]
    assert _com_e(hass, ALFA)[2] == _com_e(hass, BETA)[2] == VERDE_HS
    assert _testo_di(hass) == "Verde fisso"
    await _ora_fine(hass)
    await _avanza(hass, freezer, 2)
    assert _com_e(hass, ALFA) == ARANCIO_ACCESA
    assert _com_e(hass, BETA) == (STATE_OFF,)
    assert _com_e(hass, GAMMA) == ARANCIO_ACCESA


async def test_lampadina_tolta_dal_gruppo_di_un_integrazione_smette_di_lampeggiare(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Gruppo di un'integrazione [alfa, beta, gamma], giallo lampeggio; gamma esce dal gruppo
    (i membri cambiano senza ricaricare l'entità): gamma torna subito com'era e non riceve più
    battiti, alfa e beta continuano (prima gamma lampeggiava ancora: il ritmo smetteva di
    mandarle i battiti ma restava dell'ultimo colore fino alla fine)."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    vere = await _lampadine(hass, alfa=True, beta=True, gamma=False)
    gruppo = await _zgruppo(hass, [vere[ALFA], vere[BETA], vere[GAMMA]])
    _vmc(hass, "giallo", "Velocità 0")
    segnale = await banco()
    await _accendi(hass, ZGRUPPO)
    for _ in range(3):
        await _avanza(hass, freezer, 0.5)
    assert hass.states.get(GAMMA).state == STATE_ON
    gruppo.cambia_membri([vere[ALFA], vere[BETA]])
    await hass.async_block_till_done()
    await _avanza(hass, freezer, 0.1)
    assert _com_e(hass, GAMMA) == (STATE_OFF,)
    assert _membri(segnale) == [ALFA, BETA]
    fatte, di_alfa = len(vere[GAMMA].chiamate), len(vere[ALFA].chiamate)
    for _ in range(4):
        await _avanza(hass, freezer, 0.5)
    assert len(vere[GAMMA].chiamate) == fatte
    assert len(vere[ALFA].chiamate) >= di_alfa + 3
    assert _testo_di(hass) == GIALLO_LAMPEGGIO
    await _ora_fine(hass)
    await _avanza(hass, freezer, 2)
    assert len(vere[GAMMA].chiamate) == fatte
    assert _com_e(hass, ALFA) == _com_e(hass, BETA) == ARANCIO_ACCESA


async def test_lampadina_tolta_dal_gruppo_dentro_il_gruppo(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Gruppo aiutante [alfa, zgruppo], zgruppo di un'integrazione [beta, gamma], verde fisso;
    gamma esce da zgruppo: gamma torna subito arancio, alfa e beta restano verdi (prima gamma
    restava verde fino alla fine)."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    vere = await _lampadine(hass, alfa=True, beta=True, gamma=True)
    gruppo = await _zgruppo(hass, [vere[BETA], vere[GAMMA]])
    await _gruppo_aiutante(hass, [ALFA, ZGRUPPO])
    _vmc(hass, "bianco", "Velocità 1")
    segnale = await banco()
    await _accendi(hass, GRUPPO)
    assert _com_e(hass, GAMMA)[2] == VERDE_HS
    gruppo.cambia_membri([vere[BETA]])
    await hass.async_block_till_done()
    await _avanza(hass, freezer, 0.5)
    assert _com_e(hass, GAMMA) == ARANCIO_ACCESA
    assert _membri(segnale) == [ALFA, BETA]
    assert _com_e(hass, ALFA)[2] == _com_e(hass, BETA)[2] == VERDE_HS


async def test_controllo_lampadina_tolta_ma_ancora_in_un_gruppo_dentro(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Controllo: gruppo aiutante [alfa, gamma, zgruppo], zgruppo [beta, gamma], verde fisso;
    l'utente toglie gamma dal gruppo aiutante: gamma è ancora nel gruppo (dentro zgruppo) e
    resta verde, nella fotografia; a fine fascia torna com'era."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    vere = await _lampadine(hass, alfa=True, beta=True, gamma=True)
    await _zgruppo(hass, [vere[BETA], vere[GAMMA]])
    voce_gruppo = await _gruppo_aiutante(hass, [ALFA, GAMMA, ZGRUPPO])
    _vmc(hass, "bianco", "Velocità 1")
    segnale = await banco()
    await _accendi(hass, GRUPPO)
    hass.config_entries.async_update_entry(
        voce_gruppo, options={**voce_gruppo.options, "entities": [ALFA, ZGRUPPO]}
    )
    await hass.config_entries.async_reload(voce_gruppo.entry_id)
    await hass.async_block_till_done()
    await _avanza(hass, freezer, 1)
    assert _com_e(hass, GAMMA)[2] == VERDE_HS
    assert sorted(_membri(segnale)) == [ALFA, BETA, GAMMA]
    await _ora_fine(hass)
    await _avanza(hass, freezer, 2)
    assert _com_e(hass, GAMMA) == ARANCIO_ACCESA


# ================================================ 2. un'altra VMC e gli elenchi delle lampadine
async def test_lampadina_tolta_passa_subito_all_altra_vmc(
    hass: HomeAssistant, banco, freezer
) -> None:
    """La «prova» mostra verde fisso sul gruppo di un'integrazione [alfa, gamma]; la «seconda»
    aveva già gamma (scelta doppia di prima della 10.3.9) ed è «usata». Gamma esce dal gruppo:
    torna com'era e 1 s dopo la «seconda» la prende e lampeggia gialla (prima restava «usata»
    fino alla fine del segnale della «prova»)."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    vere = await _lampadine(hass, alfa=True, gamma=True)
    gruppo = await _zgruppo(hass, [vere[ALFA], vere[GAMMA]])
    _vmc(hass, "bianco", "Velocità 1")
    _vmc_di(hass, "seconda", "giallo", "Velocità 0")
    await banco()
    await banco("seconda")
    await _accendi(hass, ZGRUPPO)
    await _accendi(hass, GAMMA, "seconda")
    assert _testo_di(hass, "seconda") == USATA
    gruppo.cambia_membri([vere[ALFA]])
    await hass.async_block_till_done()
    for _ in range(4):
        await _avanza(hass, freezer, 0.5)
    assert _testo_di(hass, "seconda") == GIALLO_LAMPEGGIO
    assert _testo_di(hass) == "Verde fisso"
    await _ora_fine(hass, "seconda")
    await _avanza(hass, freezer, 2)
    assert _com_e(hass, GAMMA) == ARANCIO_ACCESA


async def test_lampadina_tolta_torna_subito_negli_altri_elenchi(
    hass: HomeAssistant, banco, freezer
) -> None:
    """La «prova» ha il gruppo di un'integrazione [alfa, gamma] con il segnale in corso; nella
    «seconda» gamma non c'è nell'elenco (10.3.9). Gamma esce dal gruppo: torna subito
    nell'elenco della «seconda» e si può scegliere (prima restava nascosta fino alla fine del
    segnale della «prova», perché era ancora nella sua fotografia)."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    vere = await _lampadine(hass, alfa=True, gamma=True)
    gruppo = await _zgruppo(hass, [vere[ALFA], vere[GAMMA]])
    _vmc(hass, "bianco", "Velocità 1")
    _vmc_di(hass, "seconda", "giallo", "Velocità 0")
    await banco()
    await banco("seconda")
    await _accendi(hass, ZGRUPPO)
    scelta_seconda = _della("select", OGGETTO_LAMPADINA, "seconda")
    assert GAMMA not in hass.states.get(scelta_seconda).attributes["options"]
    gruppo.cambia_membri([vere[ALFA]])
    await hass.async_block_till_done()
    opzioni = hass.states.get(scelta_seconda).attributes["options"]
    assert opzioni == [AGGIORNA_ELENCO, GAMMA]
    await _scegli(hass, scelta_seconda, GAMMA)
    assert hass.states.get(scelta_seconda).state == GAMMA


async def test_lampadina_spostata_subito_nel_gruppo_di_un_altra_vmc(
    hass: HomeAssistant, banco, freezer
) -> None:
    """La «prova» mostra verde fisso sul gruppo di un'integrazione [alfa, gamma], la «seconda»
    verde fisso sul suo [beta]. Gamma (che adesso non risponde) passa subito dal primo gruppo
    al secondo: la «prova» la rimette com'era, la «seconda» è «usata» finché la «prova» la
    lascia e poi riparte con una fotografia nuova; a fine fascia della «seconda» gamma torna
    arancio, com'era prima di tutto. Senza aspettare la «seconda» fotograferebbe gamma ancora
    del verde della «prova» e alla fine la lascerebbe verde."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    vere = await _lampadine(hass, alfa=True, beta=True)
    gamma = LampadinaLenta("gamma", True)
    await (await aggiungi_con_piattaforme(hass))("light", [gamma])
    await hass.async_block_till_done()
    primo = await _zgruppo(hass, [vere[ALFA], gamma])
    secondo = await _zgruppo(hass, [vere[BETA]], "zgruppo_due")
    _vmc(hass, "bianco", "Velocità 1")
    _vmc_di(hass, "seconda", "bianco", "Velocità 1")
    await banco()
    seconda = await banco("seconda")
    await _accendi(hass, ZGRUPPO)
    await _accendi(hass, "light.zgruppo_due", "seconda")
    assert _com_e(hass, GAMMA)[2] == VERDE_HS
    assert _testo_di(hass, "seconda") == "Verde fisso"
    gamma.blocca = True
    primo.cambia_membri([vere[ALFA]])
    await _gira(hass, freezer, 0.1)
    secondo.cambia_membri([vere[BETA], gamma])
    await _gira(hass, freezer, 0.2)
    assert _testo_di(hass, "seconda") == USATA
    await _libera(hass, gamma)
    await _avanza(hass, freezer, 2)
    assert _testo_di(hass, "seconda") == "Verde fisso"
    assert _testo_di(hass) == "Verde fisso"
    assert _com_e(hass, GAMMA)[2] == VERDE_HS
    assert _membri(seconda) == [BETA, GAMMA]
    await _ora_fine(hass, "seconda")
    await _avanza(hass, freezer, 2)
    assert _com_e(hass, GAMMA) == ARANCIO_ACCESA
    assert _com_e(hass, BETA) == ARANCIO_ACCESA
    assert _com_e(hass, ALFA)[2] == VERDE_HS


# ============================================ 3. senza corrente, spenta a mano, Prova, riavvio
async def test_lampadina_tolta_senza_corrente_torna_com_era_quando_torna(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Gruppo di un'integrazione [alfa, gamma], verde fisso; gamma resta senza corrente ed esce
    dal gruppo; quando torna (spenta, come dopo la corrente) si rimette subito com'era prima del
    segnale, accesa arancio (prima restava spenta fino alla fine del segnale della VMC)."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    vere = await _lampadine(hass, alfa=True, gamma=True)
    gruppo = await _zgruppo(hass, [vere[ALFA], vere[GAMMA]])
    _vmc(hass, "bianco", "Velocità 1")
    segnale = await banco()
    await _accendi(hass, ZGRUPPO)
    vere[GAMMA].disponibile(False)
    await hass.async_block_till_done()
    gruppo.cambia_membri([vere[ALFA]])
    await hass.async_block_till_done()
    assert _membri(segnale) == [ALFA]
    assert GAMMA in segnale.in_attesa
    vere[GAMMA]._attr_is_on = False  # noqa: SLF001  (torna spenta)
    vere[GAMMA].disponibile(True)
    await hass.async_block_till_done()
    await _avanza(hass, freezer, 2)
    assert _com_e(hass, GAMMA) == ARANCIO_ACCESA
    assert GAMMA not in segnale.in_attesa
    assert _com_e(hass, ALFA)[2] == VERDE_HS


async def test_lampadina_spenta_a_mano_tolta_e_rimessa_nel_gruppo(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Gruppo di un'integrazione [alfa, beta, gamma], verde fisso; l'utente spegne gamma (resta
    spenta, 10.3.7), poi la toglie dal gruppo: gamma resta spenta ed esce anche dalle spente a
    mano. Rimessa nel gruppo è una lampadina aggiunta: si fotografa com'è (spenta) e diventa
    verde; a fine fascia torna spenta (prima restava spenta fra le spente a mano anche dopo
    essere stata rimessa nel gruppo)."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    vere = await _lampadine(hass, alfa=True, beta=True, gamma=True)
    gruppo = await _zgruppo(hass, [vere[ALFA], vere[BETA], vere[GAMMA]])
    _vmc(hass, "bianco", "Velocità 1")
    segnale = await banco()
    await _accendi(hass, ZGRUPPO)
    await _servizio(hass, "light", "turn_off", GAMMA)
    await _avanza(hass, freezer, 0.5)
    assert segnale.fotografia[SPENTE] == [GAMMA]
    gruppo.cambia_membri([vere[ALFA], vere[BETA]])
    await hass.async_block_till_done()
    await _avanza(hass, freezer, 0.5)
    assert _com_e(hass, GAMMA) == (STATE_OFF,)
    assert segnale.fotografia[SPENTE] == []
    gruppo.cambia_membri([vere[ALFA], vere[BETA], vere[GAMMA]])
    await hass.async_block_till_done()
    await _avanza(hass, freezer, 0.5)
    assert _com_e(hass, GAMMA)[2] == VERDE_HS
    await _ora_fine(hass)
    await _avanza(hass, freezer, 2)
    assert _com_e(hass, GAMMA) == (STATE_OFF,)
    assert _com_e(hass, ALFA) == _com_e(hass, BETA) == ARANCIO_ACCESA


async def test_lampadina_tolta_durante_la_prova(hass: HomeAssistant, banco, freezer) -> None:
    """La Prova sul gruppo di un'integrazione [alfa, gamma]; gamma esce dal gruppo al secondo
    passo: torna subito com'era e non riceve più nulla; alla fine della Prova alfa torna
    com'era (prima gamma restava del colore del passo fino alla fine della Prova)."""
    freezer.move_to(_ora(10) + timedelta(seconds=20))
    vere = await _lampadine(hass, alfa=True, gamma=False)
    gruppo = await _zgruppo(hass, [vere[ALFA], vere[GAMMA]])
    _vmc(hass, "bianco", "Velocità 1")
    await banco()
    await _scegli(hass, _della("select", OGGETTO_LAMPADINA), ZGRUPPO)
    await _servizio(hass, "button", "press", "button.vmc_prova_segnale_luminoso_prova")
    for _ in range(4):
        await _avanza(hass, freezer, 1)
    assert hass.states.get(GAMMA).state == STATE_ON
    gruppo.cambia_membri([vere[ALFA]])
    await hass.async_block_till_done()
    await _avanza(hass, freezer, 0.1)
    assert _com_e(hass, GAMMA) == (STATE_OFF,)
    fatte = len(vere[GAMMA].chiamate)
    for _ in range(22):
        await _avanza(hass, freezer, 1)
    assert len(vere[GAMMA].chiamate) == fatte
    assert _com_e(hass, ALFA) == ARANCIO_ACCESA


@pytest.mark.parametrize("expected_lingering_timers", [True])
async def test_lampadina_tolta_dal_gruppo_a_home_assistant_spento(
    hass: HomeAssistant, freezer, tmp_path: Path, socket_enabled
) -> None:
    """VMC «master» nativa (fuori linea: viola, lampeggio veloce) sul gruppo [alfa, beta];
    a Home Assistant spento l'utente toglie beta dal gruppo (nel file del gruppo). Dopo il
    riavvio beta, ancora viola come l'ha lasciata il segnale, torna subito com'era prima del
    segnale (accesa arancio); alfa continua (prima beta restava viola fino alla fine del
    segnale)."""
    freezer.move_to(_ora(10))
    master = voce("master")
    await _gruppo_yaml(hass, [ALFA, BETA])
    await _lampadine(hass, alfa=True, beta=True)
    await aggiungi_e_avvia(hass, [master])
    await _scegli(hass, "select.vmc_master_selected_light_entity", GRUPPO)
    await _servizio(hass, "switch", "turn_on", "switch.vmc_master_segnale_luminoso")
    await _avanza(hass, freezer, 1)
    async with riavvio(hass, [master], str(tmp_path)) as nuovo:
        await _gruppo_yaml(nuovo, [ALFA])
        alfa, beta = LampadinaVera("alfa", True), LampadinaVera("beta", True)
        for vera in (alfa, beta):  # viola, come le ha lasciate il segnale
            vera._attr_hs_color, vera._attr_brightness = (275.294, 100.0), 153  # noqa: SLF001
        await (await aggiungi_con_piattaforme(nuovo))("light", [alfa, beta])
        await nuovo.async_block_till_done()
        await aggiungi_e_avvia(nuovo, [])
        await nuovo.async_block_till_done()
        segnale = next(s for s in nuovo.data[DATI_SEGNALI] if s.nome == "master")
        for _ in range(4):
            await _avanza(nuovo, freezer, 0.5)
        assert _com_e(nuovo, BETA) == ARANCIO_ACCESA
        assert _membri(segnale) == [ALFA]
        assert nuovo.states.get("sensor.vmc_master_segnale_luminoso_in_corso").state == (
            "Viola, lampeggio veloce"
        )
        fatte = len(beta.chiamate)
        for _ in range(4):
            await _avanza(nuovo, freezer, 0.5)
        assert len(beta.chiamate) == fatte and len(alfa.chiamate) >= 3
        await _servizio(nuovo, "time", "set_value", "time.vmc_master_segnale_luminoso_end_time",
                        time="10:00:00")
        await _avanza(nuovo, freezer, 1)
        assert _com_e(nuovo, ALFA) == ARANCIO_ACCESA
        assert _com_e(nuovo, BETA) == ARANCIO_ACCESA


# ======================================= 4. gemella della 10.3.7: lampadina aggiunta, colore fisso
async def test_lampadina_aggiunta_al_gruppo_di_un_integrazione_con_il_colore_fisso(
    hass: HomeAssistant, banco, freezer
) -> None:
    """Gruppo di un'integrazione [alfa, beta], verde fisso; gamma (accesa arancio) entra nel
    gruppo: diventa subito verde ed entra nella fotografia; a fine fascia torna arancio (prima
    restava arancio: il colore fisso si manda una volta sola e la 10.3.7 lo rimandava solo
    rifacendo il segnale)."""
    freezer.move_to(_ora(10) + timedelta(seconds=5))
    vere = await _lampadine(hass, alfa=True, beta=False, gamma=True)
    gruppo = await _zgruppo(hass, [vere[ALFA], vere[BETA]])
    _vmc(hass, "bianco", "Velocità 1")
    segnale = await banco()
    await _accendi(hass, ZGRUPPO)
    gruppo.cambia_membri([vere[ALFA], vere[BETA], vere[GAMMA]])
    await hass.async_block_till_done()
    await _avanza(hass, freezer, 0.5)
    assert _com_e(hass, GAMMA)[2] == VERDE_HS
    assert _membri(segnale) == [ALFA, BETA, GAMMA]
    assert _testo_di(hass) == "Verde fisso"
    await _ora_fine(hass)
    await _avanza(hass, freezer, 2)
    assert _com_e(hass, GAMMA) == ARANCIO_ACCESA
    assert _com_e(hass, BETA) == (STATE_OFF,)
