"""Automazioni e script del package, tradotti in Python (parte 4 di 11).

Generato da tests/nativa/motore/traduci.py dal package della b42: non modificare a mano.
"""

# ruff: noqa
# fmt: off

from datetime import time, timedelta

from custom_components.vmc_master.nativa.motore import condizioni as C
from custom_components.vmc_master.nativa.motore.definizioni import Automazione, Script
from custom_components.vmc_master.nativa.motore.esecuzione import Annulla, Ferma, Modello
from . import modelli as M
from .motore_01 import (
    k0089, k0296, k0297, k0332, k0333, k0334, k0336, k0337, k0338, k0349,
    k0352, k0353, k0354, k0355, k0356, k0360, k0362, k0364, k0366, k0368,
    k0370, k0372, k0394, k0395, k0396, k0397, k0398, k0401, k0402, k0403,
    k0404, k0406, k0409, k0410, k0411, k0412, k0413, k0414, k0415, k0417,
    k0418, k0419, k0422, k0423, k0424, k0429, k0434, k0439, k0444, k0449,
    k0454, k0464, k0465, k0466, k0467, k0468, k0469, k0470, k0471, k0472,
    k0473, k0474, k0475, k0476, k0477, k0478, k0479, k0480, k0481, k0482,
    k0483, k0484, k0485, k0486, k0487, k0488, k0489, k0490, k0491, k0492,
    k0493, k0494, k0495, k0496, k0497, k0498, k0499, k0500, k0501, k0502,
    k0503, k0504, k0505, k0506, k0508, k0509, k0510, k0511, k0514, k0515,
    k0516, k0517, k0518, k0519, k0520, k0525,
)
from .motore_05 import (
    s0940, s0946, s0949, s0957, s0965, s0973, s0981, s0989, s0997,
)


async def s0615(r):
    # automazione Automazione VMC Master > 11 choose 83 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0616(r):
    # automazione Automazione VMC Master > 11 choose 84
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0353, )):
        await r.sotto(s0617)
    r.variabili({'comando_fine_allerta': Modello(M.m0727), 'nome_fine_allerta': Modello(M.m0728)}, alias="Allerta finita durante il Black-Out (sensore rientrato e attesa della fine scaduta prima del ripristino, punto QF4 = A) o che stava già finendo quando è arrivata l'interruzione della corrente (D-F6): la velocità di fine allerta, cioè la velocità memorizzata dall'allerta (Umidità, Inquinanti, Lim. Δ PdR, Congelamento o Δ Temp., una sola allerta in corso, senza Free Cool./Heat. programmato; vuota: nessuna allerta finita, ripristino come sempre). Avvio a cavallo del taglio, comando d'avvio mai eseguito o memoria non ancora fatta: per l'Umidità senza memoria vale la velocità memorizzata dal Black-Out (letta prima del taglio) se non è la [Set Velocità Umidità di Avvio] [Foglio Logiche A23 «SE IL BLACK-OUT ARRIVA MENTRE UN'ALLERTA STA FINENDO, TORNA ALLA VELOCITA' DI FINE ALLERTA», «LA VELOCITA' MEMORIZZATA TORNA A FINE ALLERTA»]")
    r.verifica()
    if r.prova((k0356, )):
        await r.sotto(s0620)
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0624, (k0360, ))
    if not r.passo_condizione(k0355, 'Fascia del Calendario iniziata con la velocità della VMC non leggibile (ripristino non confermato): la memoria del Black-Out resta e la spegne lo script della Fascia quando la Fascia parte (subito, se Home Assistant vede ancora la VMC ON-Line, altrimenti al suo ritorno); se la Fascia finisce prima di partire, al ritorno della VMC avviene il ripristino [Foglio Logiche A23 e A25]'):
        return
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')]})


async def s0617(r):
    # automazione Automazione VMC Master > 11 choose 84 > 0 then
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0349, )):
        await r.sotto(s0618)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')]})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente dopo il ritorno della corrente mantenuta (nessun ripristino)")


async def s0618(r):
    # automazione Automazione VMC Master > 11 choose 84 > 0 then > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    if r.prova((k0352, )):
        await r.sotto(s0619)


async def s0619(r):
    # automazione Automazione VMC Master > 11 choose 84 > 0 then > 0 then > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})


async def s0620(r):
    # automazione Automazione VMC Master > 11 choose 84 > 2 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0621, (k0354, ))
    r.verifica()
    if r.prova((k0355, )):
        await r.sotto(s0623)
    r.verifica()
    raise Ferma('Ripristino alla velocità di fine allerta (allerta finita durante il Black-Out o che stava finendo al taglio)')


async def s0621(r):
    # automazione Automazione VMC Master > 11 choose 84 > 2 then > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(Modello(M.m0729), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0622)
    await r.attendi(M.m0730, timeout={'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0}, alias="Attesa del resto del giro (fino a 4,05 Secondi dall'invio), che finisce appena la VMC conferma il ripristino o l'utente sceglie un'altra velocità (la memoria del Black-Out non resta accesa dopo la conferma) [Foglio Logiche A23 e A27]")


async def s0622(r):
    # automazione Automazione VMC Master > 11 choose 84 > 2 then > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0623(r):
    # automazione Automazione VMC Master > 11 choose 84 > 2 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')]})


async def s0624(r):
    # automazione Automazione VMC Master > 11 choose 84 > 4 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0625)
    await r.attendi(M.m0736, timeout={'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0}, alias="Attesa del resto del giro (fino a 4,05 Secondi dall'invio), che finisce appena la VMC conferma il ripristino o l'utente sceglie un'altra velocità (la memoria del Black-Out non resta accesa dopo la conferma) [Foglio Logiche A23 e A27]")


async def s0625(r):
    # automazione Automazione VMC Master > 11 choose 84 > 4 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0626(r):
    # automazione Automazione VMC Master > 11 choose 85
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_2')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0627(r):
    # automazione Automazione VMC Master > 11 choose 86
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0353, )):
        await r.sotto(s0628)
    r.variabili({'comando_fine_allerta': Modello(M.m0727), 'nome_fine_allerta': Modello(M.m0728)}, alias="Allerta finita durante il Black-Out (sensore rientrato e attesa della fine scaduta prima del ripristino, punto QF4 = A) o che stava già finendo quando è arrivata l'interruzione della corrente (D-F6): la velocità di fine allerta, cioè la velocità memorizzata dall'allerta (Umidità, Inquinanti, Lim. Δ PdR, Congelamento o Δ Temp., una sola allerta in corso, senza Free Cool./Heat. programmato; vuota: nessuna allerta finita, ripristino come sempre). Avvio a cavallo del taglio, comando d'avvio mai eseguito o memoria non ancora fatta: per l'Umidità senza memoria vale la velocità memorizzata dal Black-Out (letta prima del taglio) se non è la [Set Velocità Umidità di Avvio] [Foglio Logiche A23 «SE IL BLACK-OUT ARRIVA MENTRE UN'ALLERTA STA FINENDO, TORNA ALLA VELOCITA' DI FINE ALLERTA», «LA VELOCITA' MEMORIZZATA TORNA A FINE ALLERTA»]")
    r.verifica()
    if r.prova((k0356, )):
        await r.sotto(s0631)
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0635, (k0362, ))
    if not r.passo_condizione(k0355, 'Fascia del Calendario iniziata con la velocità della VMC non leggibile (ripristino non confermato): la memoria del Black-Out resta e la spegne lo script della Fascia quando la Fascia parte (subito, se Home Assistant vede ancora la VMC ON-Line, altrimenti al suo ritorno); se la Fascia finisce prima di partire, al ritorno della VMC avviene il ripristino [Foglio Logiche A23 e A25]'):
        return
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0628(r):
    # automazione Automazione VMC Master > 11 choose 86 > 0 then
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0349, )):
        await r.sotto(s0629)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')]})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente dopo il ritorno della corrente mantenuta (nessun ripristino)")


async def s0629(r):
    # automazione Automazione VMC Master > 11 choose 86 > 0 then > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    if r.prova((k0352, )):
        await r.sotto(s0630)


async def s0630(r):
    # automazione Automazione VMC Master > 11 choose 86 > 0 then > 0 then > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})


async def s0631(r):
    # automazione Automazione VMC Master > 11 choose 86 > 2 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0632, (k0354, ))
    r.verifica()
    if r.prova((k0355, )):
        await r.sotto(s0634)
    r.verifica()
    raise Ferma('Ripristino alla velocità di fine allerta (allerta finita durante il Black-Out o che stava finendo al taglio)')


async def s0632(r):
    # automazione Automazione VMC Master > 11 choose 86 > 2 then > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(Modello(M.m0729), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0633)
    await r.attendi(M.m0730, timeout={'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0}, alias="Attesa del resto del giro (fino a 4,05 Secondi dall'invio), che finisce appena la VMC conferma il ripristino o l'utente sceglie un'altra velocità (la memoria del Black-Out non resta accesa dopo la conferma) [Foglio Logiche A23 e A27]")


async def s0633(r):
    # automazione Automazione VMC Master > 11 choose 86 > 2 then > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0634(r):
    # automazione Automazione VMC Master > 11 choose 86 > 2 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')]})


async def s0635(r):
    # automazione Automazione VMC Master > 11 choose 86 > 4 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0636)
    await r.attendi(M.m0738, timeout={'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0}, alias="Attesa del resto del giro (fino a 4,05 Secondi dall'invio), che finisce appena la VMC conferma il ripristino o l'utente sceglie un'altra velocità (la memoria del Black-Out non resta accesa dopo la conferma) [Foglio Logiche A23 e A27]")


async def s0636(r):
    # automazione Automazione VMC Master > 11 choose 86 > 4 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0637(r):
    # automazione Automazione VMC Master > 11 choose 87
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_3')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0638(r):
    # automazione Automazione VMC Master > 11 choose 88
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0353, )):
        await r.sotto(s0639)
    r.variabili({'comando_fine_allerta': Modello(M.m0727), 'nome_fine_allerta': Modello(M.m0728)}, alias="Allerta finita durante il Black-Out (sensore rientrato e attesa della fine scaduta prima del ripristino, punto QF4 = A) o che stava già finendo quando è arrivata l'interruzione della corrente (D-F6): la velocità di fine allerta, cioè la velocità memorizzata dall'allerta (Umidità, Inquinanti, Lim. Δ PdR, Congelamento o Δ Temp., una sola allerta in corso, senza Free Cool./Heat. programmato; vuota: nessuna allerta finita, ripristino come sempre). Avvio a cavallo del taglio, comando d'avvio mai eseguito o memoria non ancora fatta: per l'Umidità senza memoria vale la velocità memorizzata dal Black-Out (letta prima del taglio) se non è la [Set Velocità Umidità di Avvio] [Foglio Logiche A23 «SE IL BLACK-OUT ARRIVA MENTRE UN'ALLERTA STA FINENDO, TORNA ALLA VELOCITA' DI FINE ALLERTA», «LA VELOCITA' MEMORIZZATA TORNA A FINE ALLERTA»]")
    r.verifica()
    if r.prova((k0356, )):
        await r.sotto(s0642)
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0646, (k0364, ))
    if not r.passo_condizione(k0355, 'Fascia del Calendario iniziata con la velocità della VMC non leggibile (ripristino non confermato): la memoria del Black-Out resta e la spegne lo script della Fascia quando la Fascia parte (subito, se Home Assistant vede ancora la VMC ON-Line, altrimenti al suo ritorno); se la Fascia finisce prima di partire, al ritorno della VMC avviene il ripristino [Foglio Logiche A23 e A25]'):
        return
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')]})


async def s0639(r):
    # automazione Automazione VMC Master > 11 choose 88 > 0 then
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0349, )):
        await r.sotto(s0640)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')]})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente dopo il ritorno della corrente mantenuta (nessun ripristino)")


async def s0640(r):
    # automazione Automazione VMC Master > 11 choose 88 > 0 then > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    if r.prova((k0352, )):
        await r.sotto(s0641)


async def s0641(r):
    # automazione Automazione VMC Master > 11 choose 88 > 0 then > 0 then > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})


async def s0642(r):
    # automazione Automazione VMC Master > 11 choose 88 > 2 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0643, (k0354, ))
    r.verifica()
    if r.prova((k0355, )):
        await r.sotto(s0645)
    r.verifica()
    raise Ferma('Ripristino alla velocità di fine allerta (allerta finita durante il Black-Out o che stava finendo al taglio)')


async def s0643(r):
    # automazione Automazione VMC Master > 11 choose 88 > 2 then > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(Modello(M.m0729), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0644)
    await r.attendi(M.m0730, timeout={'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0}, alias="Attesa del resto del giro (fino a 4,05 Secondi dall'invio), che finisce appena la VMC conferma il ripristino o l'utente sceglie un'altra velocità (la memoria del Black-Out non resta accesa dopo la conferma) [Foglio Logiche A23 e A27]")


async def s0644(r):
    # automazione Automazione VMC Master > 11 choose 88 > 2 then > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0645(r):
    # automazione Automazione VMC Master > 11 choose 88 > 2 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')]})


async def s0646(r):
    # automazione Automazione VMC Master > 11 choose 88 > 4 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0647)
    await r.attendi(M.m0740, timeout={'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0}, alias="Attesa del resto del giro (fino a 4,05 Secondi dall'invio), che finisce appena la VMC conferma il ripristino o l'utente sceglie un'altra velocità (la memoria del Black-Out non resta accesa dopo la conferma) [Foglio Logiche A23 e A27]")


async def s0647(r):
    # automazione Automazione VMC Master > 11 choose 88 > 4 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0648(r):
    # automazione Automazione VMC Master > 11 choose 89
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0649(r):
    # automazione Automazione VMC Master > 11 choose 90
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0353, )):
        await r.sotto(s0650)
    r.variabili({'comando_fine_allerta': Modello(M.m0727), 'nome_fine_allerta': Modello(M.m0728)}, alias="Allerta finita durante il Black-Out (sensore rientrato e attesa della fine scaduta prima del ripristino, punto QF4 = A) o che stava già finendo quando è arrivata l'interruzione della corrente (D-F6): la velocità di fine allerta, cioè la velocità memorizzata dall'allerta (Umidità, Inquinanti, Lim. Δ PdR, Congelamento o Δ Temp., una sola allerta in corso, senza Free Cool./Heat. programmato; vuota: nessuna allerta finita, ripristino come sempre). Avvio a cavallo del taglio, comando d'avvio mai eseguito o memoria non ancora fatta: per l'Umidità senza memoria vale la velocità memorizzata dal Black-Out (letta prima del taglio) se non è la [Set Velocità Umidità di Avvio] [Foglio Logiche A23 «SE IL BLACK-OUT ARRIVA MENTRE UN'ALLERTA STA FINENDO, TORNA ALLA VELOCITA' DI FINE ALLERTA», «LA VELOCITA' MEMORIZZATA TORNA A FINE ALLERTA»]")
    r.verifica()
    if r.prova((k0356, )):
        await r.sotto(s0653)
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0657, (k0366, ))
    if not r.passo_condizione(k0355, 'Fascia del Calendario iniziata con la velocità della VMC non leggibile (ripristino non confermato): la memoria del Black-Out resta e la spegne lo script della Fascia quando la Fascia parte (subito, se Home Assistant vede ancora la VMC ON-Line, altrimenti al suo ritorno); se la Fascia finisce prima di partire, al ritorno della VMC avviene il ripristino [Foglio Logiche A23 e A25]'):
        return
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')]})


async def s0650(r):
    # automazione Automazione VMC Master > 11 choose 90 > 0 then
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0349, )):
        await r.sotto(s0651)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')]})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente dopo il ritorno della corrente mantenuta (nessun ripristino)")


async def s0651(r):
    # automazione Automazione VMC Master > 11 choose 90 > 0 then > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    if r.prova((k0352, )):
        await r.sotto(s0652)


async def s0652(r):
    # automazione Automazione VMC Master > 11 choose 90 > 0 then > 0 then > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})


async def s0653(r):
    # automazione Automazione VMC Master > 11 choose 90 > 2 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0654, (k0354, ))
    r.verifica()
    if r.prova((k0355, )):
        await r.sotto(s0656)
    r.verifica()
    raise Ferma('Ripristino alla velocità di fine allerta (allerta finita durante il Black-Out o che stava finendo al taglio)')


async def s0654(r):
    # automazione Automazione VMC Master > 11 choose 90 > 2 then > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(Modello(M.m0729), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0655)
    await r.attendi(M.m0730, timeout={'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0}, alias="Attesa del resto del giro (fino a 4,05 Secondi dall'invio), che finisce appena la VMC conferma il ripristino o l'utente sceglie un'altra velocità (la memoria del Black-Out non resta accesa dopo la conferma) [Foglio Logiche A23 e A27]")


async def s0655(r):
    # automazione Automazione VMC Master > 11 choose 90 > 2 then > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0656(r):
    # automazione Automazione VMC Master > 11 choose 90 > 2 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')]})


async def s0657(r):
    # automazione Automazione VMC Master > 11 choose 90 > 4 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0658)
    await r.attendi(M.m0742, timeout={'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0}, alias="Attesa del resto del giro (fino a 4,05 Secondi dall'invio), che finisce appena la VMC conferma il ripristino o l'utente sceglie un'altra velocità (la memoria del Black-Out non resta accesa dopo la conferma) [Foglio Logiche A23 e A27]")


async def s0658(r):
    # automazione Automazione VMC Master > 11 choose 90 > 4 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0659(r):
    # automazione Automazione VMC Master > 11 choose 91
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_notturna')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0660(r):
    # automazione Automazione VMC Master > 11 choose 92
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0353, )):
        await r.sotto(s0661)
    r.variabili({'comando_fine_allerta': Modello(M.m0727), 'nome_fine_allerta': Modello(M.m0728)}, alias="Allerta finita durante il Black-Out (sensore rientrato e attesa della fine scaduta prima del ripristino, punto QF4 = A) o che stava già finendo quando è arrivata l'interruzione della corrente (D-F6): la velocità di fine allerta, cioè la velocità memorizzata dall'allerta (Umidità, Inquinanti, Lim. Δ PdR, Congelamento o Δ Temp., una sola allerta in corso, senza Free Cool./Heat. programmato; vuota: nessuna allerta finita, ripristino come sempre). Avvio a cavallo del taglio, comando d'avvio mai eseguito o memoria non ancora fatta: per l'Umidità senza memoria vale la velocità memorizzata dal Black-Out (letta prima del taglio) se non è la [Set Velocità Umidità di Avvio] [Foglio Logiche A23 «SE IL BLACK-OUT ARRIVA MENTRE UN'ALLERTA STA FINENDO, TORNA ALLA VELOCITA' DI FINE ALLERTA», «LA VELOCITA' MEMORIZZATA TORNA A FINE ALLERTA»]")
    r.verifica()
    if r.prova((k0356, )):
        await r.sotto(s0664)
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0668, (k0368, ))
    if not r.passo_condizione(k0355, 'Fascia del Calendario iniziata con la velocità della VMC non leggibile (ripristino non confermato): la memoria del Black-Out resta e la spegne lo script della Fascia quando la Fascia parte (subito, se Home Assistant vede ancora la VMC ON-Line, altrimenti al suo ritorno); se la Fascia finisce prima di partire, al ritorno della VMC avviene il ripristino [Foglio Logiche A23 e A25]'):
        return
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')]})


async def s0661(r):
    # automazione Automazione VMC Master > 11 choose 92 > 0 then
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0349, )):
        await r.sotto(s0662)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')]})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente dopo il ritorno della corrente mantenuta (nessun ripristino)")


async def s0662(r):
    # automazione Automazione VMC Master > 11 choose 92 > 0 then > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    if r.prova((k0352, )):
        await r.sotto(s0663)


async def s0663(r):
    # automazione Automazione VMC Master > 11 choose 92 > 0 then > 0 then > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})


async def s0664(r):
    # automazione Automazione VMC Master > 11 choose 92 > 2 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0665, (k0354, ))
    r.verifica()
    if r.prova((k0355, )):
        await r.sotto(s0667)
    r.verifica()
    raise Ferma('Ripristino alla velocità di fine allerta (allerta finita durante il Black-Out o che stava finendo al taglio)')


async def s0665(r):
    # automazione Automazione VMC Master > 11 choose 92 > 2 then > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(Modello(M.m0729), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0666)
    await r.attendi(M.m0730, timeout={'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0}, alias="Attesa del resto del giro (fino a 4,05 Secondi dall'invio), che finisce appena la VMC conferma il ripristino o l'utente sceglie un'altra velocità (la memoria del Black-Out non resta accesa dopo la conferma) [Foglio Logiche A23 e A27]")


async def s0666(r):
    # automazione Automazione VMC Master > 11 choose 92 > 2 then > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0667(r):
    # automazione Automazione VMC Master > 11 choose 92 > 2 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')]})


async def s0668(r):
    # automazione Automazione VMC Master > 11 choose 92 > 4 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0669)
    await r.attendi(M.m0744, timeout={'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0}, alias="Attesa del resto del giro (fino a 4,05 Secondi dall'invio), che finisce appena la VMC conferma il ripristino o l'utente sceglie un'altra velocità (la memoria del Black-Out non resta accesa dopo la conferma) [Foglio Logiche A23 e A27]")


async def s0669(r):
    # automazione Automazione VMC Master > 11 choose 92 > 4 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0670(r):
    # automazione Automazione VMC Master > 11 choose 93
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0671(r):
    # automazione Automazione VMC Master > 11 choose 94
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0353, )):
        await r.sotto(s0672)
    r.variabili({'comando_fine_allerta': Modello(M.m0727), 'nome_fine_allerta': Modello(M.m0728)}, alias="Allerta finita durante il Black-Out (sensore rientrato e attesa della fine scaduta prima del ripristino, punto QF4 = A) o che stava già finendo quando è arrivata l'interruzione della corrente (D-F6): la velocità di fine allerta, cioè la velocità memorizzata dall'allerta (Umidità, Inquinanti, Lim. Δ PdR, Congelamento o Δ Temp., una sola allerta in corso, senza Free Cool./Heat. programmato; vuota: nessuna allerta finita, ripristino come sempre). Avvio a cavallo del taglio, comando d'avvio mai eseguito o memoria non ancora fatta: per l'Umidità senza memoria vale la velocità memorizzata dal Black-Out (letta prima del taglio) se non è la [Set Velocità Umidità di Avvio] [Foglio Logiche A23 «SE IL BLACK-OUT ARRIVA MENTRE UN'ALLERTA STA FINENDO, TORNA ALLA VELOCITA' DI FINE ALLERTA», «LA VELOCITA' MEMORIZZATA TORNA A FINE ALLERTA»]")
    r.verifica()
    if r.prova((k0356, )):
        await r.sotto(s0675)
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0679, (k0372, ))
    if not r.passo_condizione(k0355, 'Fascia del Calendario iniziata con la velocità della VMC non leggibile (ripristino non confermato): la memoria del Black-Out resta e la spegne lo script della Fascia quando la Fascia parte (subito, se Home Assistant vede ancora la VMC ON-Line, altrimenti al suo ritorno); se la Fascia finisce prima di partire, al ritorno della VMC avviene il ripristino [Foglio Logiche A23 e A25]'):
        return
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')]})


async def s0672(r):
    # automazione Automazione VMC Master > 11 choose 94 > 0 then
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0349, )):
        await r.sotto(s0673)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')]})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente dopo il ritorno della corrente mantenuta (nessun ripristino)")


async def s0673(r):
    # automazione Automazione VMC Master > 11 choose 94 > 0 then > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    if r.prova((k0352, )):
        await r.sotto(s0674)


async def s0674(r):
    # automazione Automazione VMC Master > 11 choose 94 > 0 then > 0 then > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})


async def s0675(r):
    # automazione Automazione VMC Master > 11 choose 94 > 2 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0676, (k0354, ))
    r.verifica()
    if r.prova((k0355, )):
        await r.sotto(s0678)
    r.verifica()
    raise Ferma('Ripristino alla velocità di fine allerta (allerta finita durante il Black-Out o che stava finendo al taglio)')


async def s0676(r):
    # automazione Automazione VMC Master > 11 choose 94 > 2 then > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(Modello(M.m0729), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0677)
    await r.attendi(M.m0730, timeout={'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0}, alias="Attesa del resto del giro (fino a 4,05 Secondi dall'invio), che finisce appena la VMC conferma il ripristino o l'utente sceglie un'altra velocità (la memoria del Black-Out non resta accesa dopo la conferma) [Foglio Logiche A23 e A27]")


async def s0677(r):
    # automazione Automazione VMC Master > 11 choose 94 > 2 then > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0678(r):
    # automazione Automazione VMC Master > 11 choose 94 > 2 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')]})


async def s0679(r):
    # automazione Automazione VMC Master > 11 choose 94 > 4 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0680)
    await r.attendi(M.m0748, timeout={'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0}, alias="Attesa del resto del giro (fino a 4,05 Secondi dall'invio), che finisce appena la VMC conferma il ripristino o l'utente sceglie un'altra velocità (la memoria del Black-Out non resta accesa dopo la conferma) [Foglio Logiche A23 e A27]")


async def s0680(r):
    # automazione Automazione VMC Master > 11 choose 94 > 4 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0681(r):
    # automazione Automazione VMC Master > 11 choose 95
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')]})


async def s0682(r):
    # automazione Automazione VMC Master > 11 choose 96
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0353, )):
        await r.sotto(s0683)
    r.variabili({'comando_fine_allerta': Modello(M.m0727), 'nome_fine_allerta': Modello(M.m0728)}, alias="Allerta finita durante il Black-Out (sensore rientrato e attesa della fine scaduta prima del ripristino, punto QF4 = A) o che stava già finendo quando è arrivata l'interruzione della corrente (D-F6): la velocità di fine allerta, cioè la velocità memorizzata dall'allerta (Umidità, Inquinanti, Lim. Δ PdR, Congelamento o Δ Temp., una sola allerta in corso, senza Free Cool./Heat. programmato; vuota: nessuna allerta finita, ripristino come sempre). Avvio a cavallo del taglio, comando d'avvio mai eseguito o memoria non ancora fatta: per l'Umidità senza memoria vale la velocità memorizzata dal Black-Out (letta prima del taglio) se non è la [Set Velocità Umidità di Avvio] [Foglio Logiche A23 «SE IL BLACK-OUT ARRIVA MENTRE UN'ALLERTA STA FINENDO, TORNA ALLA VELOCITA' DI FINE ALLERTA», «LA VELOCITA' MEMORIZZATA TORNA A FINE ALLERTA»]")
    r.verifica()
    if r.prova((k0356, )):
        await r.sotto(s0686)
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias='Memorizza la velocità letta alla riaccensione della VMC')
    r.verifica()
    if r.prova((k0394, )):
        await r.sotto(s0690)
    elif r.prova((k0395, )):
        await r.sotto(s0693)
    elif r.prova((k0396, )):
        await r.sotto(s0696)
    elif r.prova((k0397, )):
        await r.sotto(s0699)
    else:
        await r.sotto(s0702)
    await r.attendi(M.m0753, timeout=timedelta(days=0, seconds=12, microseconds=0), alias='Ripristino dopo il Black-Out: attende che la VMC esegua il comando (al massimo 12 s) prima di spegnere le spie, così le allerte in attesa della fine del Black-Out memorizzano la velocità ripristinata (non attende se è iniziata una Fascia del Calendario con la velocità della VMC non leggibile)')
    if not r.passo_condizione(k0355, 'Fascia del Calendario iniziata con la velocità della VMC non leggibile (ripristino non confermato): la memoria del Black-Out resta e la spegne lo script della Fascia quando la Fascia parte (subito, se Home Assistant vede ancora la VMC ON-Line, altrimenti al suo ritorno); se la Fascia finisce prima di partire, al ritorno della VMC avviene il ripristino [Foglio Logiche A23 e A25]'):
        return
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')]})


async def s0683(r):
    # automazione Automazione VMC Master > 11 choose 96 > 0 then
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0349, )):
        await r.sotto(s0684)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')]})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente dopo il ritorno della corrente mantenuta (nessun ripristino)")


async def s0684(r):
    # automazione Automazione VMC Master > 11 choose 96 > 0 then > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    if r.prova((k0352, )):
        await r.sotto(s0685)


async def s0685(r):
    # automazione Automazione VMC Master > 11 choose 96 > 0 then > 0 then > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})


async def s0686(r):
    # automazione Automazione VMC Master > 11 choose 96 > 2 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0687, (k0354, ))
    r.verifica()
    if r.prova((k0355, )):
        await r.sotto(s0689)
    r.verifica()
    raise Ferma('Ripristino alla velocità di fine allerta (allerta finita durante il Black-Out o che stava finendo al taglio)')


async def s0687(r):
    # automazione Automazione VMC Master > 11 choose 96 > 2 then > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(Modello(M.m0729), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0688)
    await r.attendi(M.m0730, timeout={'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0}, alias="Attesa del resto del giro (fino a 4,05 Secondi dall'invio), che finisce appena la VMC conferma il ripristino o l'utente sceglie un'altra velocità (la memoria del Black-Out non resta accesa dopo la conferma) [Foglio Logiche A23 e A27]")


async def s0688(r):
    # automazione Automazione VMC Master > 11 choose 96 > 2 then > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0689(r):
    # automazione Automazione VMC Master > 11 choose 96 > 2 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')]})


async def s0690(r):
    # automazione Automazione VMC Master > 11 choose 96 > 4 choose 0
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0691, (k0370, ))


async def s0691(r):
    # automazione Automazione VMC Master > 11 choose 96 > 4 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0692)
    await r.attendi(M.m0746, timeout={'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0}, alias="Attesa del resto del giro (fino a 4,05 Secondi dall'invio), che finisce appena la VMC conferma il ripristino o l'utente sceglie un'altra velocità (la memoria del Black-Out non resta accesa dopo la conferma) [Foglio Logiche A23 e A27]")


async def s0692(r):
    # automazione Automazione VMC Master > 11 choose 96 > 4 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0693(r):
    # automazione Automazione VMC Master > 11 choose 96 > 4 choose 1
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0694, (k0370, ))


async def s0694(r):
    # automazione Automazione VMC Master > 11 choose 96 > 4 choose 1 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0695)
    await r.attendi(M.m0746, timeout={'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0}, alias="Attesa del resto del giro (fino a 4,05 Secondi dall'invio), che finisce appena la VMC conferma il ripristino o l'utente sceglie un'altra velocità (la memoria del Black-Out non resta accesa dopo la conferma) [Foglio Logiche A23 e A27]")


async def s0695(r):
    # automazione Automazione VMC Master > 11 choose 96 > 4 choose 1 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0696(r):
    # automazione Automazione VMC Master > 11 choose 96 > 4 choose 2
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0697, (k0370, ))


async def s0697(r):
    # automazione Automazione VMC Master > 11 choose 96 > 4 choose 2 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0698)
    await r.attendi(M.m0746, timeout={'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0}, alias="Attesa del resto del giro (fino a 4,05 Secondi dall'invio), che finisce appena la VMC conferma il ripristino o l'utente sceglie un'altra velocità (la memoria del Black-Out non resta accesa dopo la conferma) [Foglio Logiche A23 e A27]")


async def s0698(r):
    # automazione Automazione VMC Master > 11 choose 96 > 4 choose 2 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0699(r):
    # automazione Automazione VMC Master > 11 choose 96 > 4 choose 3
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0700, (k0360, ))


async def s0700(r):
    # automazione Automazione VMC Master > 11 choose 96 > 4 choose 3 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0701)
    await r.attendi(M.m0736, timeout={'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0}, alias="Attesa del resto del giro (fino a 4,05 Secondi dall'invio), che finisce appena la VMC conferma il ripristino o l'utente sceglie un'altra velocità (la memoria del Black-Out non resta accesa dopo la conferma) [Foglio Logiche A23 e A27]")


async def s0701(r):
    # automazione Automazione VMC Master > 11 choose 96 > 4 choose 3 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0702(r):
    # automazione Automazione VMC Master > 11 choose 96 > 4 default
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0398, )):
        await r.sotto(s0703)
    else:
        await r.sotto(s0706)


async def s0703(r):
    # automazione Automazione VMC Master > 11 choose 96 > 4 default > 0 choose 0
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0704, (k0360, ))


async def s0704(r):
    # automazione Automazione VMC Master > 11 choose 96 > 4 default > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0705)
    await r.attendi(M.m0736, timeout={'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0}, alias="Attesa del resto del giro (fino a 4,05 Secondi dall'invio), che finisce appena la VMC conferma il ripristino o l'utente sceglie un'altra velocità (la memoria del Black-Out non resta accesa dopo la conferma) [Foglio Logiche A23 e A27]")


async def s0705(r):
    # automazione Automazione VMC Master > 11 choose 96 > 4 default > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0706(r):
    # automazione Automazione VMC Master > 11 choose 96 > 4 default > 0 default
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0707, (k0370, ))


async def s0707(r):
    # automazione Automazione VMC Master > 11 choose 96 > 4 default > 0 default > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0708)
    await r.attendi(M.m0746, timeout={'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0}, alias="Attesa del resto del giro (fino a 4,05 Secondi dall'invio), che finisce appena la VMC conferma il ripristino o l'utente sceglie un'altra velocità (la memoria del Black-Out non resta accesa dopo la conferma) [Foglio Logiche A23 e A27]")


async def s0708(r):
    # automazione Automazione VMC Master > 11 choose 96 > 4 default > 0 default > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0709(r):
    # automazione Automazione VMC Master > 11 choose 97
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_black_out')]})


async def s0710(r):
    # automazione Automazione VMC Master > 11 choose 98
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_black_out')]}, alias='Spia Black-Out del Calendario OFF (il ritorno della corrente si gestisce una sola volta)')
    if not r.passo_condizione(k0401, 'Interruttore del Calendario acceso, VMC ON-Line e velocità della VMC disponibile'):
        return
    r.verifica()
    if r.prova((k0353, )):
        await r.sotto(s0711)
    r.verifica()
    if r.prova((k0402, )):
        await r.sotto(s0712)
    r.verifica()
    if r.prova((k0403, )):
        await r.sotto(s0713)
    elif r.prova((k0404, )):
        await r.sotto(s0714)


async def s0711(r):
    # automazione Automazione VMC Master > 11 choose 98 > 2 then
    c, V = r.c, r.V
    r.verifica()
    raise Ferma("Velocità scelta dall'utente dopo il ritorno della corrente mantenuta (la Fascia non riparte)")


async def s0712(r):
    # automazione Automazione VMC Master > 11 choose 98 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_comando_non_eseguito')]})
    r.verifica()
    raise Ferma("Fascia rimandata alla fine dell'allerta Congelamento o Δ Temp.")


async def s0713(r):
    # automazione Automazione VMC Master > 11 choose 98 > 4 choose 0
    c, V = r.c, r.V
    await r.servizio(c.N('script.vmc_master_calendario_fascia_1_on'), {})


async def s0714(r):
    # automazione Automazione VMC Master > 11 choose 98 > 4 choose 1
    c, V = r.c, r.V
    await r.servizio(c.N('script.vmc_master_calendario_fascia_2_on'), {})


async def s0715(r):
    # automazione Automazione VMC Master > 11 choose 99
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_black_out')]}, alias='Spia Black-Out del Calendario OFF (il ritorno della corrente si gestisce una sola volta)')
    r.verifica()
    if r.prova((k0406, )):
        await r.sotto(s0716)
    if not r.passo_condizione(k0401, 'Interruttore del Calendario acceso, VMC ON-Line e velocità della VMC disponibile'):
        return
    r.verifica()
    if r.prova((k0402, )):
        await r.sotto(s0717)
    r.verifica()
    if r.prova((k0403, )):
        await r.sotto(s0718)
    elif r.prova((k0404, )):
        await r.sotto(s0719)


async def s0716(r):
    # automazione Automazione VMC Master > 11 choose 99 > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_black_out')]})
    r.verifica()
    raise Ferma('Ritorno della Fascia lasciato alla Spia Black-Out del Calendario (velocità non ancora leggibile)')


async def s0717(r):
    # automazione Automazione VMC Master > 11 choose 99 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_comando_non_eseguito')]})
    r.verifica()
    raise Ferma("Fascia rimandata alla fine dell'allerta Congelamento o Δ Temp.")


async def s0718(r):
    # automazione Automazione VMC Master > 11 choose 99 > 4 choose 0
    c, V = r.c, r.V
    await r.servizio(c.N('script.vmc_master_calendario_fascia_1_on'), {})


async def s0719(r):
    # automazione Automazione VMC Master > 11 choose 99 > 4 choose 1
    c, V = r.c, r.V
    await r.servizio(c.N('script.vmc_master_calendario_fascia_2_on'), {})


async def s0720(r):
    # automazione Automazione VMC Master > 11 choose 100
    c, V = r.c, r.V
    r.variabili({'comando_non_eseguito_dalle': Modello(M.m0765)}, alias='Memorizza quando il Calendario non ha potuto comandare la VMC (accensione della Spia Comando non eseguito del Calendario)')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_comando_non_eseguito')]}, alias='Spia Comando non eseguito del Calendario OFF (il ritorno della VMC si gestisce una sola volta)')
    if not r.passo_condizione(k0409, "VMC ON-Line senza Black-Out del Calendario e velocità della VMC disponibile (l'interruttore del Calendario serve solo per far ripartire la Fascia: la Velocità 0, o 1, dello spegnimento del Calendario si ripete anche spento)"):
        return
    r.verifica()
    if r.prova((k0403, k0410, )):
        await r.sotto(s0721)
    elif r.prova((k0404, k0410, )):
        await r.sotto(s0722)
    elif r.prova((k0411, k0412, k0413, k0414, )):
        await r.sotto(s0723)
    elif r.prova((k0411, k0412, k0413, k0415, )):
        await r.sotto(s0728)


async def s0721(r):
    # automazione Automazione VMC Master > 11 choose 100 > 3 choose 0
    c, V = r.c, r.V
    await r.servizio(c.N('script.vmc_master_calendario_fascia_1_on'), {'comando_non_eseguito_dalle': Modello(M.m0767)}, alias='Lo script della Fascia riparte solo se la velocità della VMC non è cambiata da quando la Fascia non ha potuto comandarla (controllo dopo i 5 s dello script, con le letture già aggiornate)')


async def s0722(r):
    # automazione Automazione VMC Master > 11 choose 100 > 3 choose 1
    c, V = r.c, r.V
    await r.servizio(c.N('script.vmc_master_calendario_fascia_2_on'), {'comando_non_eseguito_dalle': Modello(M.m0767)}, alias='Lo script della Fascia riparte solo se la velocità della VMC non è cambiata da quando la Fascia non ha potuto comandarla (controllo dopo i 5 s dello script, con le letture già aggiornate)')


async def s0723(r):
    # automazione Automazione VMC Master > 11 choose 100 > 3 choose 2
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0724, (k0336, ))
    r.verifica()
    if r.prova((k0337, )):
        await r.sotto(s0726)
    r.verifica()
    if r.prova((k0338, )):
        await r.sotto(s0727)


async def s0724(r):
    # automazione Automazione VMC Master > 11 choose 100 > 3 choose 2 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0725)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0725(r):
    # automazione Automazione VMC Master > 11 choose 100 > 3 choose 2 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0726(r):
    # automazione Automazione VMC Master > 11 choose 100 > 3 choose 2 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0727(r):
    # automazione Automazione VMC Master > 11 choose 100 > 3 choose 2 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_comando_non_eseguito')]})


async def s0728(r):
    # automazione Automazione VMC Master > 11 choose 100 > 3 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Memorie di velocità degli Inquinanti OFF (una velocità memorizzata sulla lettura vecchia, mentre la velocità non si leggeva, non vale) come nello spegnimento del Calendario')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]}, alias='Spia Inquinanti, memoria della partenza da Velocità 0 e memorie Velocità 1 Inquinanti e PdR ON come nello spegnimento del Calendario: a fine Inquinanti la VMC torna a Velocità 0')
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0729, (k0332, ))
    r.verifica()
    if r.prova((k0333, )):
        await r.sotto(s0731)
    r.verifica()
    if r.prova((k0334, )):
        await r.sotto(s0732)


async def s0729(r):
    # automazione Automazione VMC Master > 11 choose 100 > 3 choose 3 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0730)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0730(r):
    # automazione Automazione VMC Master > 11 choose 100 > 3 choose 3 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0731(r):
    # automazione Automazione VMC Master > 11 choose 100 > 3 choose 3 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0732(r):
    # automazione Automazione VMC Master > 11 choose 100 > 3 choose 3 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_comando_non_eseguito')]})


async def s0733(r):
    # automazione Automazione VMC Master > 11 choose 101
    c, V = r.c, r.V
    r.variabili({'comando_non_eseguito': Modello(M.m0773), 'velocita_del_comando': Modello(M.m0774), 'comando_non_eseguito_dalle': Modello(M.m0775), 'comando_vmc': Modello(M.m0776)}, alias='Velocità del comando non eseguito e ora in cui il ciclo di conferma si è fermato')
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias='Comando non eseguito cancellato (il ritorno della velocità si gestisce una sola volta)')
    if not r.passo_condizione(k0417, "VMC ON-Line senza Black-Out del Calendario (con il Black-Out la Fascia riparte dal ritorno della corrente e le allerte dopo di lei), velocità disponibile, diversa da quella del comando e non cambiata da quando il comando non è stato eseguito (scelta dell'utente, altro comando o Fascia ripartita prima: il trigger aspetta il comando del Calendario in sospeso, salvo con Congelamento o Δ Temp. in corso, che hanno la precedenza)"):
        return
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0734, (k0418, ))
    r.verifica()
    if r.prova((k0419, )):
        await r.sotto(s0736)
    else:
        await r.sotto(s0737)


async def s0734(r):
    # automazione Automazione VMC Master > 11 choose 101 > 4 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(Modello(M.m0700), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0735)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0735(r):
    # automazione Automazione VMC Master > 11 choose 101 > 4 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0736(r):
    # automazione Automazione VMC Master > 11 choose 101 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0779)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0737(r):
    # automazione Automazione VMC Master > 11 choose 101 > 5 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0738(r):
    # automazione Automazione VMC Master > 11 choose 102
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_lunedi_1')]})
    await r.servizio(c.N('script.vmc_master_calendario_fascia_1_on'), {})


async def s0739(r):
    # automazione Automazione VMC Master > 11 choose 103
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_lunedi_1')]})
    r.variabili({'black_out_durante_la_fascia': Modello(M.m0781)}, alias='Memorizza se la Spia Black-Out del Calendario è accesa (Black-Out durante la Fascia, finita prima del ritorno della corrente): la spengono le spie azzerate a fine Fascia')
    if not r.passo_condizione(k0422, 'Allerta a cavallo delle due fasce: se la 2° Fascia di Lunedì è già in corso non si ferma la VMC (la comanda la 2° Fascia) e non si azzerano le spie: si evita il comando Velocità 0 subito seguito dalla velocità della 2° Fascia'):
        return
    r.verifica()
    if r.prova((k0423, )):
        await r.sotto(s0740)
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0741, (k0336, ))
    await r.servizio(c.N('script.vmc_master_calendario_fascia_1_o_2_off'), {})
    r.verifica()
    if r.prova((k0337, )):
        await r.sotto(s0743)
    r.verifica()
    if r.prova((k0338, )):
        await r.sotto(s0744)
    r.verifica()
    if r.prova((k0424, )):
        await r.sotto(s0745)


async def s0740(r):
    # automazione Automazione VMC Master > 11 choose 103 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0783)}, {'entity_id': [c.N('input_text.vmc_master_ultima_scelta_utente')]})


async def s0741(r):
    # automazione Automazione VMC Master > 11 choose 103 > 5 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0742)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0742(r):
    # automazione Automazione VMC Master > 11 choose 103 > 5 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0743(r):
    # automazione Automazione VMC Master > 11 choose 103 > 7 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0744(r):
    # automazione Automazione VMC Master > 11 choose 103 > 8 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_comando_non_eseguito')]})


async def s0745(r):
    # automazione Automazione VMC Master > 11 choose 103 > 9 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc')]})


async def s0746(r):
    # automazione Automazione VMC Master > 11 choose 104
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_lunedi_2')]})
    await r.servizio(c.N('script.vmc_master_calendario_fascia_2_on'), {})


async def s0747(r):
    # automazione Automazione VMC Master > 11 choose 105
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_lunedi_2')]})
    r.variabili({'black_out_durante_la_fascia': Modello(M.m0781)}, alias='Memorizza se la Spia Black-Out del Calendario è accesa (Black-Out durante la Fascia, finita prima del ritorno della corrente): la spengono le spie azzerate a fine Fascia')
    r.verifica()
    if r.prova((k0423, )):
        await r.sotto(s0748)
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0749, (k0336, ))
    await r.servizio(c.N('script.vmc_master_calendario_fascia_1_o_2_off'), {})
    r.verifica()
    if r.prova((k0337, )):
        await r.sotto(s0751)
    r.verifica()
    if r.prova((k0338, )):
        await r.sotto(s0752)
    r.verifica()
    if r.prova((k0424, )):
        await r.sotto(s0753)


async def s0748(r):
    # automazione Automazione VMC Master > 11 choose 105 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0783)}, {'entity_id': [c.N('input_text.vmc_master_ultima_scelta_utente')]})


async def s0749(r):
    # automazione Automazione VMC Master > 11 choose 105 > 4 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0750)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0750(r):
    # automazione Automazione VMC Master > 11 choose 105 > 4 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0751(r):
    # automazione Automazione VMC Master > 11 choose 105 > 6 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0752(r):
    # automazione Automazione VMC Master > 11 choose 105 > 7 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_comando_non_eseguito')]})


async def s0753(r):
    # automazione Automazione VMC Master > 11 choose 105 > 8 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc')]})


async def s0754(r):
    # automazione Automazione VMC Master > 11 choose 106
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_martedi_1')]})
    await r.servizio(c.N('script.vmc_master_calendario_fascia_1_on'), {})


async def s0755(r):
    # automazione Automazione VMC Master > 11 choose 107
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_martedi_1')]})
    r.variabili({'black_out_durante_la_fascia': Modello(M.m0781)}, alias='Memorizza se la Spia Black-Out del Calendario è accesa (Black-Out durante la Fascia, finita prima del ritorno della corrente): la spengono le spie azzerate a fine Fascia')
    if not r.passo_condizione(k0429, 'Allerta a cavallo delle due fasce: se la 2° Fascia di Martedì è già in corso non si ferma la VMC (la comanda la 2° Fascia) e non si azzerano le spie: si evita il comando Velocità 0 subito seguito dalla velocità della 2° Fascia'):
        return
    r.verifica()
    if r.prova((k0423, )):
        await r.sotto(s0756)
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0757, (k0336, ))
    await r.servizio(c.N('script.vmc_master_calendario_fascia_1_o_2_off'), {})
    r.verifica()
    if r.prova((k0337, )):
        await r.sotto(s0759)
    r.verifica()
    if r.prova((k0338, )):
        await r.sotto(s0760)
    r.verifica()
    if r.prova((k0424, )):
        await r.sotto(s0761)


async def s0756(r):
    # automazione Automazione VMC Master > 11 choose 107 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0783)}, {'entity_id': [c.N('input_text.vmc_master_ultima_scelta_utente')]})


async def s0757(r):
    # automazione Automazione VMC Master > 11 choose 107 > 5 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0758)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0758(r):
    # automazione Automazione VMC Master > 11 choose 107 > 5 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0759(r):
    # automazione Automazione VMC Master > 11 choose 107 > 7 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0760(r):
    # automazione Automazione VMC Master > 11 choose 107 > 8 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_comando_non_eseguito')]})


async def s0761(r):
    # automazione Automazione VMC Master > 11 choose 107 > 9 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc')]})


async def s0762(r):
    # automazione Automazione VMC Master > 11 choose 108
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_martedi_2')]})
    await r.servizio(c.N('script.vmc_master_calendario_fascia_2_on'), {})


async def s0763(r):
    # automazione Automazione VMC Master > 11 choose 109
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_martedi_2')]})
    r.variabili({'black_out_durante_la_fascia': Modello(M.m0781)}, alias='Memorizza se la Spia Black-Out del Calendario è accesa (Black-Out durante la Fascia, finita prima del ritorno della corrente): la spengono le spie azzerate a fine Fascia')
    r.verifica()
    if r.prova((k0423, )):
        await r.sotto(s0764)
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0765, (k0336, ))
    await r.servizio(c.N('script.vmc_master_calendario_fascia_1_o_2_off'), {})
    r.verifica()
    if r.prova((k0337, )):
        await r.sotto(s0767)
    r.verifica()
    if r.prova((k0338, )):
        await r.sotto(s0768)
    r.verifica()
    if r.prova((k0424, )):
        await r.sotto(s0769)


async def s0764(r):
    # automazione Automazione VMC Master > 11 choose 109 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0783)}, {'entity_id': [c.N('input_text.vmc_master_ultima_scelta_utente')]})


async def s0765(r):
    # automazione Automazione VMC Master > 11 choose 109 > 4 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0766)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0766(r):
    # automazione Automazione VMC Master > 11 choose 109 > 4 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0767(r):
    # automazione Automazione VMC Master > 11 choose 109 > 6 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0768(r):
    # automazione Automazione VMC Master > 11 choose 109 > 7 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_comando_non_eseguito')]})


async def s0769(r):
    # automazione Automazione VMC Master > 11 choose 109 > 8 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc')]})


async def s0770(r):
    # automazione Automazione VMC Master > 11 choose 110
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1')]})
    await r.servizio(c.N('script.vmc_master_calendario_fascia_1_on'), {})


async def s0771(r):
    # automazione Automazione VMC Master > 11 choose 111
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1')]})
    r.variabili({'black_out_durante_la_fascia': Modello(M.m0781)}, alias='Memorizza se la Spia Black-Out del Calendario è accesa (Black-Out durante la Fascia, finita prima del ritorno della corrente): la spengono le spie azzerate a fine Fascia')
    if not r.passo_condizione(k0434, 'Allerta a cavallo delle due fasce: se la 2° Fascia di Mercoledì è già in corso non si ferma la VMC (la comanda la 2° Fascia) e non si azzerano le spie: si evita il comando Velocità 0 subito seguito dalla velocità della 2° Fascia'):
        return
    r.verifica()
    if r.prova((k0423, )):
        await r.sotto(s0772)
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0773, (k0336, ))
    await r.servizio(c.N('script.vmc_master_calendario_fascia_1_o_2_off'), {})
    r.verifica()
    if r.prova((k0337, )):
        await r.sotto(s0775)
    r.verifica()
    if r.prova((k0338, )):
        await r.sotto(s0776)
    r.verifica()
    if r.prova((k0424, )):
        await r.sotto(s0777)


async def s0772(r):
    # automazione Automazione VMC Master > 11 choose 111 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0783)}, {'entity_id': [c.N('input_text.vmc_master_ultima_scelta_utente')]})


async def s0773(r):
    # automazione Automazione VMC Master > 11 choose 111 > 5 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0774)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0774(r):
    # automazione Automazione VMC Master > 11 choose 111 > 5 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0775(r):
    # automazione Automazione VMC Master > 11 choose 111 > 7 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0776(r):
    # automazione Automazione VMC Master > 11 choose 111 > 8 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_comando_non_eseguito')]})


async def s0777(r):
    # automazione Automazione VMC Master > 11 choose 111 > 9 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc')]})


async def s0778(r):
    # automazione Automazione VMC Master > 11 choose 112
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2')]})
    await r.servizio(c.N('script.vmc_master_calendario_fascia_2_on'), {})


async def s0779(r):
    # automazione Automazione VMC Master > 11 choose 113
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2')]})
    r.variabili({'black_out_durante_la_fascia': Modello(M.m0781)}, alias='Memorizza se la Spia Black-Out del Calendario è accesa (Black-Out durante la Fascia, finita prima del ritorno della corrente): la spengono le spie azzerate a fine Fascia')
    r.verifica()
    if r.prova((k0423, )):
        await r.sotto(s0780)
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0781, (k0336, ))
    await r.servizio(c.N('script.vmc_master_calendario_fascia_1_o_2_off'), {})
    r.verifica()
    if r.prova((k0337, )):
        await r.sotto(s0783)
    r.verifica()
    if r.prova((k0338, )):
        await r.sotto(s0784)
    r.verifica()
    if r.prova((k0424, )):
        await r.sotto(s0785)


async def s0780(r):
    # automazione Automazione VMC Master > 11 choose 113 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0783)}, {'entity_id': [c.N('input_text.vmc_master_ultima_scelta_utente')]})


async def s0781(r):
    # automazione Automazione VMC Master > 11 choose 113 > 4 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0782)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0782(r):
    # automazione Automazione VMC Master > 11 choose 113 > 4 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0783(r):
    # automazione Automazione VMC Master > 11 choose 113 > 6 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0784(r):
    # automazione Automazione VMC Master > 11 choose 113 > 7 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_comando_non_eseguito')]})


async def s0785(r):
    # automazione Automazione VMC Master > 11 choose 113 > 8 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc')]})


async def s0786(r):
    # automazione Automazione VMC Master > 11 choose 114
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_giovedi_1')]})
    await r.servizio(c.N('script.vmc_master_calendario_fascia_1_on'), {})


async def s0787(r):
    # automazione Automazione VMC Master > 11 choose 115
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_giovedi_1')]})
    r.variabili({'black_out_durante_la_fascia': Modello(M.m0781)}, alias='Memorizza se la Spia Black-Out del Calendario è accesa (Black-Out durante la Fascia, finita prima del ritorno della corrente): la spengono le spie azzerate a fine Fascia')
    if not r.passo_condizione(k0439, 'Allerta a cavallo delle due fasce: se la 2° Fascia di Giovedì è già in corso non si ferma la VMC (la comanda la 2° Fascia) e non si azzerano le spie: si evita il comando Velocità 0 subito seguito dalla velocità della 2° Fascia'):
        return
    r.verifica()
    if r.prova((k0423, )):
        await r.sotto(s0788)
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0789, (k0336, ))
    await r.servizio(c.N('script.vmc_master_calendario_fascia_1_o_2_off'), {})
    r.verifica()
    if r.prova((k0337, )):
        await r.sotto(s0791)
    r.verifica()
    if r.prova((k0338, )):
        await r.sotto(s0792)
    r.verifica()
    if r.prova((k0424, )):
        await r.sotto(s0793)


async def s0788(r):
    # automazione Automazione VMC Master > 11 choose 115 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0783)}, {'entity_id': [c.N('input_text.vmc_master_ultima_scelta_utente')]})


async def s0789(r):
    # automazione Automazione VMC Master > 11 choose 115 > 5 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0790)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0790(r):
    # automazione Automazione VMC Master > 11 choose 115 > 5 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0791(r):
    # automazione Automazione VMC Master > 11 choose 115 > 7 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0792(r):
    # automazione Automazione VMC Master > 11 choose 115 > 8 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_comando_non_eseguito')]})


async def s0793(r):
    # automazione Automazione VMC Master > 11 choose 115 > 9 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc')]})


async def s0794(r):
    # automazione Automazione VMC Master > 11 choose 116
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_giovedi_2')]})
    await r.servizio(c.N('script.vmc_master_calendario_fascia_2_on'), {})


async def s0795(r):
    # automazione Automazione VMC Master > 11 choose 117
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_giovedi_2')]})
    r.variabili({'black_out_durante_la_fascia': Modello(M.m0781)}, alias='Memorizza se la Spia Black-Out del Calendario è accesa (Black-Out durante la Fascia, finita prima del ritorno della corrente): la spengono le spie azzerate a fine Fascia')
    r.verifica()
    if r.prova((k0423, )):
        await r.sotto(s0796)
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0797, (k0336, ))
    await r.servizio(c.N('script.vmc_master_calendario_fascia_1_o_2_off'), {})
    r.verifica()
    if r.prova((k0337, )):
        await r.sotto(s0799)
    r.verifica()
    if r.prova((k0338, )):
        await r.sotto(s0800)
    r.verifica()
    if r.prova((k0424, )):
        await r.sotto(s0801)


async def s0796(r):
    # automazione Automazione VMC Master > 11 choose 117 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0783)}, {'entity_id': [c.N('input_text.vmc_master_ultima_scelta_utente')]})


async def s0797(r):
    # automazione Automazione VMC Master > 11 choose 117 > 4 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0798)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0798(r):
    # automazione Automazione VMC Master > 11 choose 117 > 4 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0799(r):
    # automazione Automazione VMC Master > 11 choose 117 > 6 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0800(r):
    # automazione Automazione VMC Master > 11 choose 117 > 7 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_comando_non_eseguito')]})


async def s0801(r):
    # automazione Automazione VMC Master > 11 choose 117 > 8 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc')]})


async def s0802(r):
    # automazione Automazione VMC Master > 11 choose 118
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_venerdi_1')]})
    await r.servizio(c.N('script.vmc_master_calendario_fascia_1_on'), {})


async def s0803(r):
    # automazione Automazione VMC Master > 11 choose 119
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_venerdi_1')]})
    r.variabili({'black_out_durante_la_fascia': Modello(M.m0781)}, alias='Memorizza se la Spia Black-Out del Calendario è accesa (Black-Out durante la Fascia, finita prima del ritorno della corrente): la spengono le spie azzerate a fine Fascia')
    if not r.passo_condizione(k0444, 'Allerta a cavallo delle due fasce: se la 2° Fascia di Venerdì è già in corso non si ferma la VMC (la comanda la 2° Fascia) e non si azzerano le spie: si evita il comando Velocità 0 subito seguito dalla velocità della 2° Fascia'):
        return
    r.verifica()
    if r.prova((k0423, )):
        await r.sotto(s0804)
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0805, (k0336, ))
    await r.servizio(c.N('script.vmc_master_calendario_fascia_1_o_2_off'), {})
    r.verifica()
    if r.prova((k0337, )):
        await r.sotto(s0807)
    r.verifica()
    if r.prova((k0338, )):
        await r.sotto(s0808)
    r.verifica()
    if r.prova((k0424, )):
        await r.sotto(s0809)


async def s0804(r):
    # automazione Automazione VMC Master > 11 choose 119 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0783)}, {'entity_id': [c.N('input_text.vmc_master_ultima_scelta_utente')]})


async def s0805(r):
    # automazione Automazione VMC Master > 11 choose 119 > 5 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0806)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0806(r):
    # automazione Automazione VMC Master > 11 choose 119 > 5 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0807(r):
    # automazione Automazione VMC Master > 11 choose 119 > 7 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0808(r):
    # automazione Automazione VMC Master > 11 choose 119 > 8 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_comando_non_eseguito')]})


async def s0809(r):
    # automazione Automazione VMC Master > 11 choose 119 > 9 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc')]})


async def s0810(r):
    # automazione Automazione VMC Master > 11 choose 120
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_venerdi_2')]})
    await r.servizio(c.N('script.vmc_master_calendario_fascia_2_on'), {})


async def s0811(r):
    # automazione Automazione VMC Master > 11 choose 121
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_venerdi_2')]})
    r.variabili({'black_out_durante_la_fascia': Modello(M.m0781)}, alias='Memorizza se la Spia Black-Out del Calendario è accesa (Black-Out durante la Fascia, finita prima del ritorno della corrente): la spengono le spie azzerate a fine Fascia')
    r.verifica()
    if r.prova((k0423, )):
        await r.sotto(s0812)
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0813, (k0336, ))
    await r.servizio(c.N('script.vmc_master_calendario_fascia_1_o_2_off'), {})
    r.verifica()
    if r.prova((k0337, )):
        await r.sotto(s0815)
    r.verifica()
    if r.prova((k0338, )):
        await r.sotto(s0816)
    r.verifica()
    if r.prova((k0424, )):
        await r.sotto(s0817)


async def s0812(r):
    # automazione Automazione VMC Master > 11 choose 121 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0783)}, {'entity_id': [c.N('input_text.vmc_master_ultima_scelta_utente')]})


async def s0813(r):
    # automazione Automazione VMC Master > 11 choose 121 > 4 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0814)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0814(r):
    # automazione Automazione VMC Master > 11 choose 121 > 4 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0815(r):
    # automazione Automazione VMC Master > 11 choose 121 > 6 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0816(r):
    # automazione Automazione VMC Master > 11 choose 121 > 7 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_comando_non_eseguito')]})


async def s0817(r):
    # automazione Automazione VMC Master > 11 choose 121 > 8 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc')]})


async def s0818(r):
    # automazione Automazione VMC Master > 11 choose 122
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_sabato_1')]})
    await r.servizio(c.N('script.vmc_master_calendario_fascia_1_on'), {})


async def s0819(r):
    # automazione Automazione VMC Master > 11 choose 123
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_sabato_1')]})
    r.variabili({'black_out_durante_la_fascia': Modello(M.m0781)}, alias='Memorizza se la Spia Black-Out del Calendario è accesa (Black-Out durante la Fascia, finita prima del ritorno della corrente): la spengono le spie azzerate a fine Fascia')
    if not r.passo_condizione(k0449, 'Allerta a cavallo delle due fasce: se la 2° Fascia di Sabato è già in corso non si ferma la VMC (la comanda la 2° Fascia) e non si azzerano le spie: si evita il comando Velocità 0 subito seguito dalla velocità della 2° Fascia'):
        return
    r.verifica()
    if r.prova((k0423, )):
        await r.sotto(s0820)
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0821, (k0336, ))
    await r.servizio(c.N('script.vmc_master_calendario_fascia_1_o_2_off'), {})
    r.verifica()
    if r.prova((k0337, )):
        await r.sotto(s0823)
    r.verifica()
    if r.prova((k0338, )):
        await r.sotto(s0824)
    r.verifica()
    if r.prova((k0424, )):
        await r.sotto(s0825)


async def s0820(r):
    # automazione Automazione VMC Master > 11 choose 123 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0783)}, {'entity_id': [c.N('input_text.vmc_master_ultima_scelta_utente')]})


async def s0821(r):
    # automazione Automazione VMC Master > 11 choose 123 > 5 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0822)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0822(r):
    # automazione Automazione VMC Master > 11 choose 123 > 5 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0823(r):
    # automazione Automazione VMC Master > 11 choose 123 > 7 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0824(r):
    # automazione Automazione VMC Master > 11 choose 123 > 8 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_comando_non_eseguito')]})


async def s0825(r):
    # automazione Automazione VMC Master > 11 choose 123 > 9 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc')]})


async def s0826(r):
    # automazione Automazione VMC Master > 11 choose 124
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_sabato_2')]})
    await r.servizio(c.N('script.vmc_master_calendario_fascia_2_on'), {})


async def s0827(r):
    # automazione Automazione VMC Master > 11 choose 125
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_sabato_2')]})
    r.variabili({'black_out_durante_la_fascia': Modello(M.m0781)}, alias='Memorizza se la Spia Black-Out del Calendario è accesa (Black-Out durante la Fascia, finita prima del ritorno della corrente): la spengono le spie azzerate a fine Fascia')
    r.verifica()
    if r.prova((k0423, )):
        await r.sotto(s0828)
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0829, (k0336, ))
    await r.servizio(c.N('script.vmc_master_calendario_fascia_1_o_2_off'), {})
    r.verifica()
    if r.prova((k0337, )):
        await r.sotto(s0831)
    r.verifica()
    if r.prova((k0338, )):
        await r.sotto(s0832)
    r.verifica()
    if r.prova((k0424, )):
        await r.sotto(s0833)


async def s0828(r):
    # automazione Automazione VMC Master > 11 choose 125 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0783)}, {'entity_id': [c.N('input_text.vmc_master_ultima_scelta_utente')]})


async def s0829(r):
    # automazione Automazione VMC Master > 11 choose 125 > 4 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0830)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0830(r):
    # automazione Automazione VMC Master > 11 choose 125 > 4 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0831(r):
    # automazione Automazione VMC Master > 11 choose 125 > 6 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0832(r):
    # automazione Automazione VMC Master > 11 choose 125 > 7 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_comando_non_eseguito')]})


async def s0833(r):
    # automazione Automazione VMC Master > 11 choose 125 > 8 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc')]})


async def s0834(r):
    # automazione Automazione VMC Master > 11 choose 126
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_domenica_1')]})
    await r.servizio(c.N('script.vmc_master_calendario_fascia_1_on'), {})


async def s0835(r):
    # automazione Automazione VMC Master > 11 choose 127
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_domenica_1')]})
    r.variabili({'black_out_durante_la_fascia': Modello(M.m0781)}, alias='Memorizza se la Spia Black-Out del Calendario è accesa (Black-Out durante la Fascia, finita prima del ritorno della corrente): la spengono le spie azzerate a fine Fascia')
    if not r.passo_condizione(k0454, 'Allerta a cavallo delle due fasce: se la 2° Fascia di Domenica è già in corso non si ferma la VMC (la comanda la 2° Fascia) e non si azzerano le spie: si evita il comando Velocità 0 subito seguito dalla velocità della 2° Fascia'):
        return
    r.verifica()
    if r.prova((k0423, )):
        await r.sotto(s0836)
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0837, (k0336, ))
    await r.servizio(c.N('script.vmc_master_calendario_fascia_1_o_2_off'), {})
    r.verifica()
    if r.prova((k0337, )):
        await r.sotto(s0839)
    r.verifica()
    if r.prova((k0338, )):
        await r.sotto(s0840)
    r.verifica()
    if r.prova((k0424, )):
        await r.sotto(s0841)


async def s0836(r):
    # automazione Automazione VMC Master > 11 choose 127 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0783)}, {'entity_id': [c.N('input_text.vmc_master_ultima_scelta_utente')]})


async def s0837(r):
    # automazione Automazione VMC Master > 11 choose 127 > 5 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0838)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0838(r):
    # automazione Automazione VMC Master > 11 choose 127 > 5 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0839(r):
    # automazione Automazione VMC Master > 11 choose 127 > 7 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0840(r):
    # automazione Automazione VMC Master > 11 choose 127 > 8 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_comando_non_eseguito')]})


async def s0841(r):
    # automazione Automazione VMC Master > 11 choose 127 > 9 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc')]})


async def s0842(r):
    # automazione Automazione VMC Master > 11 choose 128
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_domenica_2')]})
    await r.servizio(c.N('script.vmc_master_calendario_fascia_2_on'), {})


async def s0843(r):
    # automazione Automazione VMC Master > 11 choose 129
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_domenica_2')]})
    r.variabili({'black_out_durante_la_fascia': Modello(M.m0781)}, alias='Memorizza se la Spia Black-Out del Calendario è accesa (Black-Out durante la Fascia, finita prima del ritorno della corrente): la spengono le spie azzerate a fine Fascia')
    r.verifica()
    if r.prova((k0423, )):
        await r.sotto(s0844)
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0845, (k0336, ))
    await r.servizio(c.N('script.vmc_master_calendario_fascia_1_o_2_off'), {})
    r.verifica()
    if r.prova((k0337, )):
        await r.sotto(s0847)
    r.verifica()
    if r.prova((k0338, )):
        await r.sotto(s0848)
    r.verifica()
    if r.prova((k0424, )):
        await r.sotto(s0849)


async def s0844(r):
    # automazione Automazione VMC Master > 11 choose 129 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0783)}, {'entity_id': [c.N('input_text.vmc_master_ultima_scelta_utente')]})


async def s0845(r):
    # automazione Automazione VMC Master > 11 choose 129 > 4 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0846)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0846(r):
    # automazione Automazione VMC Master > 11 choose 129 > 4 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0847(r):
    # automazione Automazione VMC Master > 11 choose 129 > 6 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0848(r):
    # automazione Automazione VMC Master > 11 choose 129 > 7 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_comando_non_eseguito')]})


async def s0849(r):
    # automazione Automazione VMC Master > 11 choose 129 > 8 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc')]})


async def s0850(r):
    # automazione Automazione VMC Master > 11 choose 130
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_rimuovi_caratteri_di_ritorno'), {})
    await r.servizio(c.N('shell_command.vmc_master_cambia_nome'), {}, alias='Chiama il Servizio per Cambiare nome alla VMC')
    await r.pausa(timedelta(days=0, seconds=4, microseconds=0))
    await r.servizio('homeassistant.update_entity', {}, {'entity_id': [c.N('sensor.vmc_master_nome')]})
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_nome_da_inserire')]})


async def s0851(r):
    # automazione Automazione VMC Master > 11 choose 131
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_accendi_spegni_avvisi_spia')]})


async def s0852(r):
    # automazione Automazione VMC Master > 11 choose 132
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_accendi_spegni_avvisi_spia')]})


async def s0853(r):
    # automazione Automazione VMC Master > 11 choose 133
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_popup_versione_corrente_vs_repository')]})


async def s0854(r):
    # automazione Automazione VMC Master > 11 choose 134
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_popup_versione_corrente_vs_repository')]})


async def s0855(r):
    # automazione Automazione VMC Master > 11 choose 135
    c, V = r.c, r.V
    r.variabili({'attesa_dalla_scelta': Modello(M.m0793), 'ritorno_a_0_da_tenere': Modello(M.m0794)}, alias="Velocità 0 scelta dall'utente dopo il ritorno della VMC ON-Line o lo spegnimento delle spie del Black-Out (l'evento da cui la logica Inquinanti in corso riparte dopo 8 Secondi) e meno di 8 Secondi fa: secondi che mancano agli 8 Secondi contati dalla scelta (0: nessuna attesa) [Foglio Logiche A23 «CON UN'ALLERTA IN CORSO LA SCELTA E' GESTITA SUBITO DALL'ALLERTA, CON IL SUO TIMING DALLA SCELTA», E6]; Inquinanti già in corso con «Partenza e Ritorno a Velocità 0» accesa e la VMC a Velocità 1 (la velocità degli Inquinanti, ripristinata dall'allerta finita o letta al ritorno della VMC ON-Line): la ripresa non è una partenza con la VMC in moto e il ritorno a Velocità 0 resta [Foglio Logiche A27 «GLI INQUINANTI ANCORA PRESENTI, CHE RIAVVIANO A VELOCITA' 1 (TIMING 8 SECONDI) LA VMC FERMATA A VELOCITA' 0», C6/D6 «A FINE ALLERTA: RIPRISTINO DELLA VELOCITA' IN USO», E7 NOTA 1; decisione del proprietario 1]")
    r.verifica()
    if r.prova((k0465, )):
        await r.sotto(s0856)
    r.verifica()
    if r.prova((k0466, )):
        await r.sotto(s0857)
    r.verifica()
    if r.prova((k0467, )):
        await r.sotto(s0858)
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc')]})
    r.verifica()
    if r.prova((k0470, )):
        await r.sotto(s0859)
    elif r.prova((k0476, )):
        await r.sotto(s0864)
    elif r.prova((k0480, )):
        await r.sotto(s0872)
    elif r.prova((k0484, )):
        await r.sotto(s0880)
    elif r.prova((k0488, )):
        await r.sotto(s0888)
    elif r.prova((k0492, )):
        await r.sotto(s0896)
    elif r.prova((k0495, )):
        await r.sotto(s0904)
    elif r.prova((k0496, )):
        await r.sotto(s0909)
    elif r.prova((k0498, )):
        await r.sotto(s0914)
    elif r.prova((k0499, )):
        await r.sotto(s0916)
    elif r.prova((k0500, )):
        await r.sotto(s0918)
    elif r.prova((k0502, )):
        await r.sotto(s0920)
    elif r.prova((k0503, k0504, )):
        await r.sotto(s0923)
    elif r.prova((k0506, k0504, )):
        await r.sotto(s0928)


async def s0856(r):
    # automazione Automazione VMC Master > 11 choose 135 > 1 then
    c, V = r.c, r.V
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0795), 'milliseconds': 0})
    if not r.passo_condizione(k0464, 'template'):
        return


async def s0857(r):
    # automazione Automazione VMC Master > 11 choose 135 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})


async def s0858(r):
    # automazione Automazione VMC Master > 11 choose 135 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')]})


async def s0859(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 0
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma; la Velocità 0 anche se scelta nello stesso decimo di secondo del comando, poi la VMC resta a Velocità 0 e valgono le regole della Velocità 0 scelta durante l'allerta) [Foglio Logiche A21, A27]")
    r.verifica()
    await r.ripeti_finche(s0860, (k0468, ))
    r.verifica()
    if r.prova((k0469, )):
        await r.sotto(s0862)
    else:
        await r.sotto(s0863)


async def s0860(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0861)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0861(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0862(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0601)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0863(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 0 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0864(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s0865, (k0473, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma; la Velocità 0 anche se scelta nello stesso decimo di secondo del comando, poi la VMC resta a Velocità 0 e valgono le regole della Velocità 0 scelta durante l'allerta) [Foglio Logiche A21, A27]")
    r.verifica()
    await r.ripeti_finche(s0868, (k0474, ))
    r.verifica()
    if r.prova((k0475, )):
        await r.sotto(s0870)
    else:
        await r.sotto(s0871)


async def s0865(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 1 > 0 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')]})
    r.verifica()
    if r.prova((k0471, k0472, )):
        await r.sotto(s0866)
    else:
        await r.sotto(s0867)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0866(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 1 > 0 repeat > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')]})


async def s0867(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 1 > 0 repeat > 1 else
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')]})


async def s0868(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 1 > 2 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0869)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0869(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 1 > 2 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0870(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 1 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0608)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0871(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 1 > 3 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0872(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s0873, (k0477, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma; la Velocità 0 anche se scelta nello stesso decimo di secondo del comando, poi la VMC resta a Velocità 0 e valgono le regole della Velocità 0 scelta durante l'allerta) [Foglio Logiche A21, A27]")
    r.verifica()
    await r.ripeti_finche(s0876, (k0478, ))
    r.verifica()
    if r.prova((k0479, )):
        await r.sotto(s0878)
    else:
        await r.sotto(s0879)


async def s0873(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 2 > 0 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')]})
    r.verifica()
    if r.prova((k0471, k0472, )):
        await r.sotto(s0874)
    else:
        await r.sotto(s0875)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0874(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 2 > 0 repeat > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')]})


async def s0875(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 2 > 0 repeat > 1 else
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')]})


async def s0876(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 2 > 2 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0877)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0877(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 2 > 2 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0878(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 2 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0611)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0879(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 2 > 3 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0880(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s0881, (k0481, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma; la Velocità 0 anche se scelta nello stesso decimo di secondo del comando, poi la VMC resta a Velocità 0 e valgono le regole della Velocità 0 scelta durante l'allerta) [Foglio Logiche A21, A27]")
    r.verifica()
    await r.ripeti_finche(s0884, (k0482, ))
    r.verifica()
    if r.prova((k0483, )):
        await r.sotto(s0886)
    else:
        await r.sotto(s0887)


async def s0881(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 3 > 0 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')]})
    r.verifica()
    if r.prova((k0471, k0472, )):
        await r.sotto(s0882)
    else:
        await r.sotto(s0883)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0882(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 3 > 0 repeat > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')]})


async def s0883(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 3 > 0 repeat > 1 else
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')]})


async def s0884(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 3 > 2 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0885)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0885(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 3 > 2 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0886(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 3 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0614)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0887(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 3 > 3 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0888(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 4
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s0889, (k0485, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma; la Velocità 0 anche se scelta nello stesso decimo di secondo del comando, poi la VMC resta a Velocità 0 e valgono le regole della Velocità 0 scelta durante l'allerta) [Foglio Logiche A21, A27]")
    r.verifica()
    await r.ripeti_finche(s0892, (k0486, ))
    r.verifica()
    if r.prova((k0487, )):
        await r.sotto(s0894)
    else:
        await r.sotto(s0895)


async def s0889(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 4 > 0 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')]})
    r.verifica()
    if r.prova((k0471, k0472, )):
        await r.sotto(s0890)
    else:
        await r.sotto(s0891)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0890(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 4 > 0 repeat > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})


async def s0891(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 4 > 0 repeat > 1 else
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})


async def s0892(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 4 > 2 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0893)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0893(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 4 > 2 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0894(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 4 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0617)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0895(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 4 > 3 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0896(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 5
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s0897, (k0489, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma; la Velocità 0 anche se scelta nello stesso decimo di secondo del comando, poi la VMC resta a Velocità 0 e valgono le regole della Velocità 0 scelta durante l'allerta) [Foglio Logiche A21, A27]")
    r.verifica()
    await r.ripeti_finche(s0900, (k0490, ))
    r.verifica()
    if r.prova((k0491, )):
        await r.sotto(s0902)
    else:
        await r.sotto(s0903)


async def s0897(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 5 > 0 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')]})
    r.verifica()
    if r.prova((k0471, k0472, )):
        await r.sotto(s0898)
    else:
        await r.sotto(s0899)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0898(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 5 > 0 repeat > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')]})


async def s0899(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 5 > 0 repeat > 1 else
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')]})


async def s0900(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 5 > 2 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0901)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0901(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 5 > 2 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0902(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 5 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0628)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0903(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 5 > 3 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0904(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 6
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma; la Velocità 0 anche se scelta nello stesso decimo di secondo del comando, poi la VMC resta a Velocità 0 e valgono le regole della Velocità 0 scelta durante l'allerta) [Foglio Logiche A21, A27]")
    r.verifica()
    await r.ripeti_finche(s0905, (k0493, ))
    r.verifica()
    if r.prova((k0494, )):
        await r.sotto(s0907)
    else:
        await r.sotto(s0908)


async def s0905(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 6 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0906)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0906(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 6 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0907(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 6 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0622)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0908(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 6 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0909(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 7
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma; la Velocità 0 anche se scelta nello stesso decimo di secondo del comando, poi la VMC resta a Velocità 0 e valgono le regole della Velocità 0 scelta durante l'allerta) [Foglio Logiche A21, A27]")
    r.verifica()
    await r.ripeti_finche(s0910, (k0468, ))
    r.verifica()
    if r.prova((k0469, )):
        await r.sotto(s0912)
    else:
        await r.sotto(s0913)


async def s0910(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 7 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0911)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0911(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 7 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0912(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 7 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0601)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0913(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 7 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0914(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 8
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0497, )):
        await r.sotto(s0915)


async def s0915(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 8 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')]})


async def s0916(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 9
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0497, )):
        await r.sotto(s0917)


async def s0917(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 9 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')]})


async def s0918(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 10
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0497, )):
        await r.sotto(s0919)


async def s0919(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 10 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')]})


async def s0920(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 11
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0497, )):
        await r.sotto(s0921)
    r.verifica()
    if r.prova((k0501, )):
        await r.sotto(s0922)


async def s0921(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 11 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')]})


async def s0922(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 11 > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0923(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 12
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma; la Velocità 0 anche se scelta nello stesso decimo di secondo del comando, poi la VMC resta a Velocità 0 e valgono le regole della Velocità 0 scelta durante l'allerta) [Foglio Logiche A21, A27]")
    r.verifica()
    await r.ripeti_finche(s0924, (k0468, ))
    r.verifica()
    if r.prova((k0469, )):
        await r.sotto(s0926)
    else:
        await r.sotto(s0927)


async def s0924(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 12 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0925)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0925(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 12 > 1 repeat > 3 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0926(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 12 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0601)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0927(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 12 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0928(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 13
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma; la Velocità 0 anche se scelta nello stesso decimo di secondo del comando, poi la VMC resta a Velocità 0 e valgono le regole della Velocità 0 scelta durante l'allerta) [Foglio Logiche A21, A27]")
    r.verifica()
    await r.ripeti_finche(s0929, (k0468, ))
    r.verifica()
    if r.prova((k0469, )):
        await r.sotto(s0931)
    else:
        await r.sotto(s0932)
    r.verifica()
    if r.prova((k0505, )):
        await r.sotto(s0933)


async def s0929(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 13 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0930)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0930(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 13 > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0931(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 13 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0601)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0932(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 13 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0933(r):
    # automazione Automazione VMC Master > 11 choose 135 > 5 choose 13 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0934(r):
    # automazione Automazione VMC Master > 11 choose 136
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc')]})
    r.variabili({'tasto_mai_letto_inquinanti': Modello(M.m0838)}, alias="Tasto della finestra Telecomando premuto durante l'allerta Inquinanti, dopo la memoria dell'allerta, o nell'attesa della fine, e mai letto dopo l'invio (anche senza letture registrate dopo un avvio di Home Assistant; non il tasto della velocità già in uso quando è stato premuto, per esempio quella del Congelamento o del Δ Temp. in corso, che non cambia nulla [Foglio Logiche C6, D6], salvo se il Registro ha annotato come scelta di prima una velocità letta dopo il tasto e scelta prima che la VMC lo eseguisse: il tasto la cambia [Foglio Logiche A27 N.B. «HOME ASSISTANT NON PUO' SAPERE QUALE E' STATO SCELTO PER ULTIMO: PUO' RESTARE L'UNO O L'ALTRA»], o come scelta di prima un tasto di un'altra velocità premuto prima, meno di 8 secondi prima dell'ultima lettura della velocità del tasto (per Home Assistant ancora in viaggio a quella lettura, come per il Rimando della Scelta), e mai letto fra il suo invio e il tasto: la VMC non era più a quella velocità [Foglio Logiche E6 «VALE COME SCELTA ANCHE SE HOME ASSISTANT NON L'HA LETTO»]), con la VMC letta alla velocità che l'allerta tiene (riportata lì dal telecomando della VMC prima della lettura: Home Assistant non lo vede; non con la VMC portata lì da una decisione dell'automazione mandata almeno il tempo di risposta della VMC già noto più 1 secondo dopo il tasto, con la VMC letta passare lì almeno quel tempo dopo il tasto (Home Assistant l'ha vista), per esempio il riavvio a Velocità 1 degli Inquinanti partiti da Velocità 0: il tasto era già superato): con l'allerta partita da VMC ferma (memoria della ripresa a Velocità 0) la Velocità 1, e il tasto di una velocità diversa da 0 e 1; altrimenti la velocità memorizzata (quella in uso all'avvio o una velocità scelta e memorizzata; non la Velocità 1 o la Free Cool./Heat. con la Free Cool./Heat. sospesa o la Velocità 1 imposta da un altro ramo), e il tasto di ogni altra velocità, anche la Velocità 0 (decisione del proprietario del 16-12-2026, punto 13: la stessa regola per tutte le allerte); con l'allerta partita da VMC ferma anche il tasto della Velocità 1 premuto durante l'allerta subito dopo il tasto di un'altra velocità (anche la Velocità 0), mai letti tutti e due perché la VMC li esegue fra due letture, anche quando il tasto di prima è solo la scelta di prima del Registro Comandi e Scelte, e anche con un comando dell'automazione della Velocità 1 annotato nello stesso decimo del tasto di prima se la VMC non è letta a Velocità 1 fra il comando e il tasto della Velocità 1 (non nell'attesa della fine, dove la Velocità 1 scelta resta già senza un comando, passo qui sotto; lo stesso controllo dei tasti in viaggio del Punto QC6, scelta A, variabile «qc6» delle variabili dell'automazione: la Velocità 1 con la VMC a un'altra velocità è una velocità cambiata, memorizzata e mantenuta anche a fine allerta; con «qc6» = 'B' questo caso non c'è) [Foglio Logiche E6, E7 NOTA 1] (vuota: nessun tasto da tenere)")
    r.verifica()
    if r.prova((k0508, )):
        await r.sotto(s0935)
    r.variabili({'vel_fine_inquinanti': Modello(M.m0001), 'velocita_1_scelta_nell_attesa': Modello(M.m0842), 'velocita_1_cambiata_non_memorizzata': Modello(M.m0843), 'vel_ripristino_inquinanti': Modello(M.m0844), 'scelta_nell_attesa': Modello(M.m0845)}, alias="Velocità letta a fine allerta Inquinanti e velocità che il ripristino qui sotto rimanderebbe (stesso ordine delle opzioni; Free Cooling per la Free Cool./Heat. memorizzata con le spie «per programmazione» spente; vuota per la Free Cool./Heat. sospesa da un'allerta, che ha la sua ripresa, e quando nessuna opzione vale); Velocità 1 cambiata (punto QC6, scelta A, stesso controllo della memoria della Velocità 1) scelta durante l'allerta prima del rientro, letta da non più del TIMING della memoria e quindi non ancora memorizzata")
    r.verifica()
    if r.prova((k0511, )):
        await r.sotto(s0936)
    r.verifica()
    if r.prova((k0514, )):
        await r.sotto(s0939)
    elif r.prova((k0515, )):
        await r.sotto(s0949)
    elif r.prova((k0516, )):
        await r.sotto(s0957)
    elif r.prova((k0517, )):
        await r.sotto(s0965)
    elif r.prova((k0518, )):
        await r.sotto(s0973)
    elif r.prova((k0519, )):
        await r.sotto(s0981)
    elif r.prova((k0520, )):
        await r.sotto(s0989)
    elif r.prova((k0525, )):
        await r.sotto(s0997)


async def s0935(r):
    # automazione Automazione VMC Master > 11 choose 136 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': Modello(M.m0839)})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': Modello(M.m0840)})


async def s0936(r):
    # automazione Automazione VMC Master > 11 choose 136 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    if r.prova((k0509, )):
        await r.sotto(s0937)
    r.verifica()
    if r.prova((k0510, )):
        await r.sotto(s0938)
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'attesa della fine dell'allerta Inquinanti mantenuta")


async def s0937(r):
    # automazione Automazione VMC Master > 11 choose 136 > 4 then > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})


async def s0938(r):
    # automazione Automazione VMC Master > 11 choose 136 > 4 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0939(r):
    # automazione Automazione VMC Master > 11 choose 136 > 5 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0296, )):
        await r.sotto(s0940)
    elif r.prova((k0297, )):
        await r.sotto(s0946)
