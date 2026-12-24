"""Automazioni e script del package, tradotti in Python (parte 3 di 11).

Generato da tests/nativa/motore/traduci.py dal package della b42: non modificare a mano.
"""

# ruff: noqa
# fmt: off

from datetime import time, timedelta

from .. import condizioni as C
from ..definizioni import Automazione, Comando, Script
from ..esecuzione import Annulla, Ferma, Modello
from . import modelli as M
from .motore_01 import (
    k0083, k0201, k0202, k0208, k0209, k0211, k0212, k0214, k0215, k0217,
    k0218, k0222, k0223, k0228, k0229, k0234, k0235, k0236, k0242, k0244,
    k0246, k0249, k0252, k0255, k0257, k0258, k0259, k0260, k0261, k0262,
    k0263, k0265, k0266, k0268, k0270, k0272, k0274, k0276, k0278, k0279,
    k0280, k0281, k0282, k0283, k0284, k0286, k0288, k0289, k0296, k0297,
    k0298, k0299, k0303, k0304, k0306, k0309, k0311, k0313, k0314, k0315,
    k0316, k0317, k0320, k0324, k0325, k0326, k0328, k0329, k0330, k0332,
    k0336, k0337, k0340, k0341, k0342, k0344, k0345, k0346, k0347, k0348,
    k0349, k0350, k0351, k0352, k0353, k0354, k0355, k0356, k0357, k0358,
    k0359, k0360, k0361, k0362, k0363, k0364, k0365, k0366, k0367, k0368,
    k0372,
)
from .motore_04 import (
    s0627,
)


async def s0319(r):
    # automazione Automazione VMC Master > 10 choose 48 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0453), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0083, )):
        await r.sotto(s0320)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0460), 'milliseconds': 0})


async def s0320(r):
    # automazione Automazione VMC Master > 10 choose 48 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0321(r):
    # automazione Automazione VMC Master > 10 choose 48 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0586)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0322(r):
    # automazione Automazione VMC Master > 10 choose 48 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0323(r):
    # automazione Automazione VMC Master > 10 choose 48 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_notturna')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s0324(r):
    # automazione Automazione VMC Master > 10 choose 49
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s0325, (k0257, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0373)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0258, )):
        await r.sotto(s0326)
    r.verifica()
    if r.prova((k0259, )):
        await r.sotto(s0327)
    r.verifica()
    await r.ripeti_finche(s0328, (k0261, ))
    r.verifica()
    if r.prova((k0262, )):
        await r.sotto(s0332)
    else:
        await r.sotto(s0333)
    r.variabili({'velocita_fine_allerta': Modello(M.m0623)}, alias='Velocità di fine allerta (per il ripristino dopo un Black-Out)')
    r.verifica()
    if r.prova((k0263, )):
        await r.sotto(s0334)


async def s0325(r):
    # automazione Automazione VMC Master > 10 choose 49 > 0 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})


async def s0326(r):
    # automazione Automazione VMC Master > 10 choose 49 > 2 then
    c, V = r.c, r.V
    r.verifica()
    raise Ferma("Velocità 1 dell'allerta Umidità con la Free sospesa mantenuta [Nota 3]: la ripresa Free resta in attesa")


async def s0327(r):
    # automazione Automazione VMC Master > 10 choose 49 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta PdR mantenuta")


async def s0328(r):
    # automazione Automazione VMC Master > 10 choose 49 > 4 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0453), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    r.verifica()
    if r.prova((k0260, )):
        await r.sotto(s0329)
    else:
        await r.sotto(s0330)
    r.verifica()
    if r.prova((k0083, )):
        await r.sotto(s0331)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0460), 'milliseconds': 0})


async def s0329(r):
    # automazione Automazione VMC Master > 10 choose 49 > 4 repeat > 1 then
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')


async def s0330(r):
    # automazione Automazione VMC Master > 10 choose 49 > 4 repeat > 1 else
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')


async def s0331(r):
    # automazione Automazione VMC Master > 10 choose 49 > 4 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0332(r):
    # automazione Automazione VMC Master > 10 choose 49 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0621)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0333(r):
    # automazione Automazione VMC Master > 10 choose 49 > 5 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0334(r):
    # automazione Automazione VMC Master > 10 choose 49 > 7 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': Modello(M.m0624)})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0625)})


async def s0335(r):
    # automazione Automazione VMC Master > 10 choose 50
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s0336, (k0244, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0373)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0265, )):
        await r.sotto(s0337)
    r.verifica()
    await r.ripeti_finche(s0338, (k0228, ))
    r.verifica()
    if r.prova((k0229, )):
        await r.sotto(s0340)
    else:
        await r.sotto(s0341)
    r.verifica()
    if r.prova((k0266, )):
        await r.sotto(s0342)


async def s0336(r):
    # automazione Automazione VMC Master > 10 choose 50 > 0 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0337(r):
    # automazione Automazione VMC Master > 10 choose 50 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta PdR mantenuta")


async def s0338(r):
    # automazione Automazione VMC Master > 10 choose 50 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0453), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0083, )):
        await r.sotto(s0339)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0460), 'milliseconds': 0})


async def s0339(r):
    # automazione Automazione VMC Master > 10 choose 50 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0340(r):
    # automazione Automazione VMC Master > 10 choose 50 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0597)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0341(r):
    # automazione Automazione VMC Master > 10 choose 50 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0342(r):
    # automazione Automazione VMC Master > 10 choose 50 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s0343(r):
    # automazione Automazione VMC Master > 10 choose 51
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s0344, (k0268, ))


async def s0344(r):
    # automazione Automazione VMC Master > 10 choose 51 > 0 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')]})


async def s0345(r):
    # automazione Automazione VMC Master > 10 choose 52
    c, V = r.c, r.V
    r.variabili({'qp_zero_per_gli_inquinanti': Modello(M.m0630)}, alias='Velocità 0 scelta con gli Inquinanti in corso durante il Lim. Δ PdR o nella sua attesa della fine, vista prima di spegnere le memorie del Lim. Δ PdR: vale per gli Inquinanti [Foglio Logiche F6, A27, E6]')
    r.verifica()
    await r.ripeti_finche(s0346, (k0244, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0373)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0270, )):
        await r.sotto(s0347)
    r.verifica()
    await r.ripeti_finche(s0348, (k0208, ))
    r.verifica()
    if r.prova((k0209, )):
        await r.sotto(s0350)
    else:
        await r.sotto(s0351)
    r.verifica()
    if r.prova((k0246, )):
        await r.sotto(s0352)


async def s0346(r):
    # automazione Automazione VMC Master > 10 choose 52 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0347(r):
    # automazione Automazione VMC Master > 10 choose 52 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta PdR mantenuta")


async def s0348(r):
    # automazione Automazione VMC Master > 10 choose 52 > 4 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0453), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0083, )):
        await r.sotto(s0349)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0460), 'milliseconds': 0})


async def s0349(r):
    # automazione Automazione VMC Master > 10 choose 52 > 4 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0350(r):
    # automazione Automazione VMC Master > 10 choose 52 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0577)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0351(r):
    # automazione Automazione VMC Master > 10 choose 52 > 5 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0352(r):
    # automazione Automazione VMC Master > 10 choose 52 > 6 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_2')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s0353(r):
    # automazione Automazione VMC Master > 10 choose 53
    c, V = r.c, r.V
    r.variabili({'qp_zero_per_gli_inquinanti': Modello(M.m0632)}, alias='Velocità 0 scelta con gli Inquinanti in corso durante il Lim. Δ PdR o nella sua attesa della fine, vista prima di spegnere le memorie del Lim. Δ PdR: vale per gli Inquinanti [Foglio Logiche F6, A27, E6]')
    r.verifica()
    await r.ripeti_finche(s0354, (k0244, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0373)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0272, )):
        await r.sotto(s0355)
    r.verifica()
    await r.ripeti_finche(s0356, (k0211, ))
    r.verifica()
    if r.prova((k0212, )):
        await r.sotto(s0358)
    else:
        await r.sotto(s0359)
    r.verifica()
    if r.prova((k0249, )):
        await r.sotto(s0360)


async def s0354(r):
    # automazione Automazione VMC Master > 10 choose 53 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0355(r):
    # automazione Automazione VMC Master > 10 choose 53 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta PdR mantenuta")


async def s0356(r):
    # automazione Automazione VMC Master > 10 choose 53 > 4 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0453), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0083, )):
        await r.sotto(s0357)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0460), 'milliseconds': 0})


async def s0357(r):
    # automazione Automazione VMC Master > 10 choose 53 > 4 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0358(r):
    # automazione Automazione VMC Master > 10 choose 53 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0580)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0359(r):
    # automazione Automazione VMC Master > 10 choose 53 > 5 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0360(r):
    # automazione Automazione VMC Master > 10 choose 53 > 6 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_3')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s0361(r):
    # automazione Automazione VMC Master > 10 choose 54
    c, V = r.c, r.V
    r.variabili({'qp_zero_per_gli_inquinanti': Modello(M.m0634)}, alias='Velocità 0 scelta con gli Inquinanti in corso durante il Lim. Δ PdR o nella sua attesa della fine, vista prima di spegnere le memorie del Lim. Δ PdR: vale per gli Inquinanti [Foglio Logiche F6, A27, E6]')
    r.verifica()
    await r.ripeti_finche(s0362, (k0244, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0373)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0274, )):
        await r.sotto(s0363)
    r.verifica()
    await r.ripeti_finche(s0364, (k0214, ))
    r.verifica()
    if r.prova((k0215, )):
        await r.sotto(s0366)
    else:
        await r.sotto(s0367)
    r.verifica()
    if r.prova((k0252, )):
        await r.sotto(s0368)


async def s0362(r):
    # automazione Automazione VMC Master > 10 choose 54 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0363(r):
    # automazione Automazione VMC Master > 10 choose 54 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta PdR mantenuta")


async def s0364(r):
    # automazione Automazione VMC Master > 10 choose 54 > 4 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0453), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0083, )):
        await r.sotto(s0365)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0460), 'milliseconds': 0})


async def s0365(r):
    # automazione Automazione VMC Master > 10 choose 54 > 4 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0366(r):
    # automazione Automazione VMC Master > 10 choose 54 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0583)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0367(r):
    # automazione Automazione VMC Master > 10 choose 54 > 5 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0368(r):
    # automazione Automazione VMC Master > 10 choose 54 > 6 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_4')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s0369(r):
    # automazione Automazione VMC Master > 10 choose 55
    c, V = r.c, r.V
    r.variabili({'qp_zero_per_gli_inquinanti': Modello(M.m0636)}, alias='Velocità 0 scelta con gli Inquinanti in corso durante il Lim. Δ PdR o nella sua attesa della fine, vista prima di spegnere le memorie del Lim. Δ PdR: vale per gli Inquinanti [Foglio Logiche F6, A27, E6]')
    r.verifica()
    await r.ripeti_finche(s0370, (k0244, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0373)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0276, )):
        await r.sotto(s0371)
    r.verifica()
    await r.ripeti_finche(s0372, (k0217, ))
    r.verifica()
    if r.prova((k0218, )):
        await r.sotto(s0374)
    else:
        await r.sotto(s0375)
    r.verifica()
    if r.prova((k0255, )):
        await r.sotto(s0376)


async def s0370(r):
    # automazione Automazione VMC Master > 10 choose 55 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0371(r):
    # automazione Automazione VMC Master > 10 choose 55 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta PdR mantenuta")


async def s0372(r):
    # automazione Automazione VMC Master > 10 choose 55 > 4 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0453), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0083, )):
        await r.sotto(s0373)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0460), 'milliseconds': 0})


async def s0373(r):
    # automazione Automazione VMC Master > 10 choose 55 > 4 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0374(r):
    # automazione Automazione VMC Master > 10 choose 55 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0586)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0375(r):
    # automazione Automazione VMC Master > 10 choose 55 > 5 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0376(r):
    # automazione Automazione VMC Master > 10 choose 55 > 6 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_notturna')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s0377(r):
    # automazione Automazione VMC Master > 10 choose 56
    c, V = r.c, r.V
    r.variabili({'qp_zero_per_gli_inquinanti': Modello(M.m0638)}, alias='Velocità 0 scelta con gli Inquinanti in corso durante il Lim. Δ PdR o nella sua attesa della fine, vista prima di spegnere le memorie del Lim. Δ PdR: vale per gli Inquinanti [Foglio Logiche F6, A27, E6]')
    r.verifica()
    if r.prova((k0280, )):
        await r.sotto(s0378)
    elif r.prova((k0281, )):
        await r.sotto(s0386)
    elif r.prova((k0282, )):
        await r.sotto(s0394)
    elif r.prova((k0283, )):
        await r.sotto(s0402)
    elif r.prova((k0284, )):
        await r.sotto(s0404)


async def s0378(r):
    # automazione Automazione VMC Master > 10 choose 56 > 1 choose 0
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s0379, (k0257, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0373)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0278, )):
        await r.sotto(s0380)
    r.verifica()
    await r.ripeti_finche(s0381, (k0222, ))
    r.verifica()
    if r.prova((k0223, )):
        await r.sotto(s0383)
    else:
        await r.sotto(s0384)
    r.verifica()
    if r.prova((k0279, )):
        await r.sotto(s0385)


async def s0379(r):
    # automazione Automazione VMC Master > 10 choose 56 > 1 choose 0 > 0 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})


async def s0380(r):
    # automazione Automazione VMC Master > 10 choose 56 > 1 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta PdR mantenuta")


async def s0381(r):
    # automazione Automazione VMC Master > 10 choose 56 > 1 choose 0 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0453), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0083, )):
        await r.sotto(s0382)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0460), 'milliseconds': 0})


async def s0382(r):
    # automazione Automazione VMC Master > 10 choose 56 > 1 choose 0 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0383(r):
    # automazione Automazione VMC Master > 10 choose 56 > 1 choose 0 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0591)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0384(r):
    # automazione Automazione VMC Master > 10 choose 56 > 1 choose 0 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0385(r):
    # automazione Automazione VMC Master > 10 choose 56 > 1 choose 0 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')]})


async def s0386(r):
    # automazione Automazione VMC Master > 10 choose 56 > 1 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s0387, (k0257, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0373)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0278, )):
        await r.sotto(s0388)
    r.verifica()
    await r.ripeti_finche(s0389, (k0222, ))
    r.verifica()
    if r.prova((k0223, )):
        await r.sotto(s0391)
    else:
        await r.sotto(s0392)
    r.verifica()
    if r.prova((k0279, )):
        await r.sotto(s0393)


async def s0387(r):
    # automazione Automazione VMC Master > 10 choose 56 > 1 choose 1 > 0 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})


async def s0388(r):
    # automazione Automazione VMC Master > 10 choose 56 > 1 choose 1 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta PdR mantenuta")


async def s0389(r):
    # automazione Automazione VMC Master > 10 choose 56 > 1 choose 1 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0453), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0083, )):
        await r.sotto(s0390)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0460), 'milliseconds': 0})


async def s0390(r):
    # automazione Automazione VMC Master > 10 choose 56 > 1 choose 1 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0391(r):
    # automazione Automazione VMC Master > 10 choose 56 > 1 choose 1 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0591)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0392(r):
    # automazione Automazione VMC Master > 10 choose 56 > 1 choose 1 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0393(r):
    # automazione Automazione VMC Master > 10 choose 56 > 1 choose 1 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')]})


async def s0394(r):
    # automazione Automazione VMC Master > 10 choose 56 > 1 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s0395, (k0257, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0373)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0278, )):
        await r.sotto(s0396)
    r.verifica()
    await r.ripeti_finche(s0397, (k0222, ))
    r.verifica()
    if r.prova((k0223, )):
        await r.sotto(s0399)
    else:
        await r.sotto(s0400)
    r.verifica()
    if r.prova((k0279, )):
        await r.sotto(s0401)


async def s0395(r):
    # automazione Automazione VMC Master > 10 choose 56 > 1 choose 2 > 0 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})


async def s0396(r):
    # automazione Automazione VMC Master > 10 choose 56 > 1 choose 2 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta PdR mantenuta")


async def s0397(r):
    # automazione Automazione VMC Master > 10 choose 56 > 1 choose 2 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0453), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0083, )):
        await r.sotto(s0398)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0460), 'milliseconds': 0})


async def s0398(r):
    # automazione Automazione VMC Master > 10 choose 56 > 1 choose 2 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0399(r):
    # automazione Automazione VMC Master > 10 choose 56 > 1 choose 2 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0591)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0400(r):
    # automazione Automazione VMC Master > 10 choose 56 > 1 choose 2 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0401(r):
    # automazione Automazione VMC Master > 10 choose 56 > 1 choose 2 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')]})


async def s0402(r):
    # automazione Automazione VMC Master > 10 choose 56 > 1 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s0403, (k0257, ))


async def s0403(r):
    # automazione Automazione VMC Master > 10 choose 56 > 1 choose 3 > 0 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})


async def s0404(r):
    # automazione Automazione VMC Master > 10 choose 56 > 1 choose 4
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s0405, (k0257, ))


async def s0405(r):
    # automazione Automazione VMC Master > 10 choose 56 > 1 choose 4 > 0 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})


async def s0406(r):
    # automazione Automazione VMC Master > 10 choose 57
    c, V = r.c, r.V
    r.variabili({'qp_zero_per_gli_inquinanti': Modello(M.m0646)}, alias='Velocità 0 scelta con gli Inquinanti in corso durante il Lim. Δ PdR o nella sua attesa della fine, vista prima di spegnere le memorie del Lim. Δ PdR: vale per gli Inquinanti [Foglio Logiche F6, A27, E6]')
    r.verifica()
    await r.ripeti_finche(s0407, (k0244, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0373)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0286, )):
        await r.sotto(s0408)
    r.verifica()
    await r.ripeti_finche(s0409, (k0228, ))
    r.verifica()
    if r.prova((k0229, )):
        await r.sotto(s0411)
    else:
        await r.sotto(s0412)
    r.verifica()
    if r.prova((k0266, )):
        await r.sotto(s0413)


async def s0407(r):
    # automazione Automazione VMC Master > 10 choose 57 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0408(r):
    # automazione Automazione VMC Master > 10 choose 57 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta PdR mantenuta")


async def s0409(r):
    # automazione Automazione VMC Master > 10 choose 57 > 4 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0453), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0083, )):
        await r.sotto(s0410)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0460), 'milliseconds': 0})


async def s0410(r):
    # automazione Automazione VMC Master > 10 choose 57 > 4 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0411(r):
    # automazione Automazione VMC Master > 10 choose 57 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0597)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0412(r):
    # automazione Automazione VMC Master > 10 choose 57 > 5 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0413(r):
    # automazione Automazione VMC Master > 10 choose 57 > 6 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s0414(r):
    # automazione Automazione VMC Master > 10 choose 58
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0288, )):
        await r.sotto(s0415)
    elif r.prova((k0289, )):
        await r.sotto(s0421)


async def s0415(r):
    # automazione Automazione VMC Master > 10 choose 58 > 0 choose 0
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0373)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0416, (k0234, ))
    r.verifica()
    if r.prova((k0235, )):
        await r.sotto(s0418)
    else:
        await r.sotto(s0419)
    r.verifica()
    if r.prova((k0236, )):
        await r.sotto(s0420)


async def s0416(r):
    # automazione Automazione VMC Master > 10 choose 58 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0453), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('binary_sensor.vmc_master_congelamento_verifica_soglia_valore_spia'), c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0083, )):
        await r.sotto(s0417)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0460), 'milliseconds': 0})


async def s0417(r):
    # automazione Automazione VMC Master > 10 choose 58 > 0 choose 0 > 1 repeat > 3 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0418(r):
    # automazione Automazione VMC Master > 10 choose 58 > 0 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0542)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0419(r):
    # automazione Automazione VMC Master > 10 choose 58 > 0 choose 0 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0420(r):
    # automazione Automazione VMC Master > 10 choose 58 > 0 choose 0 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s0421(r):
    # automazione Automazione VMC Master > 10 choose 58 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr')]})


async def s0422(r):
    # automazione Automazione VMC Master > 10 choose 59
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0288, )):
        await r.sotto(s0423)
    elif r.prova((k0289, )):
        await r.sotto(s0429)


async def s0423(r):
    # automazione Automazione VMC Master > 10 choose 59 > 0 choose 0
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0373)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0424, (k0201, ))
    r.verifica()
    if r.prova((k0202, )):
        await r.sotto(s0426)
    else:
        await r.sotto(s0427)
    r.verifica()
    if r.prova((k0242, )):
        await r.sotto(s0428)


async def s0424(r):
    # automazione Automazione VMC Master > 10 choose 59 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0453), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_congelamento_verifica_soglia_valore_spia'), c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')]}, alias='Tutte le Spie PdR su OFF ')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando', alias="Imposta Velocità 1 a Causa dell'Inquinamento presente")
    r.verifica()
    if r.prova((k0083, )):
        await r.sotto(s0425)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0460), 'milliseconds': 0})


async def s0425(r):
    # automazione Automazione VMC Master > 10 choose 59 > 0 choose 0 > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0426(r):
    # automazione Automazione VMC Master > 10 choose 59 > 0 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0570)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0427(r):
    # automazione Automazione VMC Master > 10 choose 59 > 0 choose 0 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0428(r):
    # automazione Automazione VMC Master > 10 choose 59 > 0 choose 0 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s0429(r):
    # automazione Automazione VMC Master > 10 choose 59 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr')]})


async def s0430(r):
    # automazione Automazione VMC Master > 10 choose 60
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')]}, alias="Azzera le memorie PdR, come allo spegnimento dell'interruttore con la VMC ON-Line")


async def s0431(r):
    # automazione Automazione VMC Master > 10 choose 61
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0296, )):
        await r.sotto(s0432)
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0373)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0433, (k0298, ))
    r.verifica()
    if r.prova((k0299, )):
        await r.sotto(s0437)
    else:
        await r.sotto(s0438)


async def s0432(r):
    # automazione Automazione VMC Master > 10 choose 61 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})


async def s0433(r):
    # automazione Automazione VMC Master > 10 choose 61 > 2 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0453), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')]})
    r.verifica()
    if r.prova((k0297, )):
        await r.sotto(s0434)
    else:
        await r.sotto(s0435)
    r.verifica()
    if r.prova((k0083, )):
        await r.sotto(s0436)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0460), 'milliseconds': 0})


async def s0434(r):
    # automazione Automazione VMC Master > 10 choose 61 > 2 repeat > 3 then
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')


async def s0435(r):
    # automazione Automazione VMC Master > 10 choose 61 > 2 repeat > 3 else
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')


async def s0436(r):
    # automazione Automazione VMC Master > 10 choose 61 > 2 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0437(r):
    # automazione Automazione VMC Master > 10 choose 61 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0656)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0438(r):
    # automazione Automazione VMC Master > 10 choose 61 > 3 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0439(r):
    # automazione Automazione VMC Master > 10 choose 62
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0373)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0440, (k0201, ))
    r.verifica()
    if r.prova((k0202, )):
        await r.sotto(s0442)
    else:
        await r.sotto(s0443)


async def s0440(r):
    # automazione Automazione VMC Master > 10 choose 62 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0453), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0083, )):
        await r.sotto(s0441)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0460), 'milliseconds': 0})


async def s0441(r):
    # automazione Automazione VMC Master > 10 choose 62 > 1 repeat > 6 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0442(r):
    # automazione Automazione VMC Master > 10 choose 62 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0570)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0443(r):
    # automazione Automazione VMC Master > 10 choose 62 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0444(r):
    # automazione Automazione VMC Master > 10 choose 63
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0296, )):
        await r.sotto(s0445)
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0373)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0446, (k0298, ))
    r.verifica()
    if r.prova((k0299, )):
        await r.sotto(s0450)
    else:
        await r.sotto(s0451)


async def s0445(r):
    # automazione Automazione VMC Master > 10 choose 63 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})


async def s0446(r):
    # automazione Automazione VMC Master > 10 choose 63 > 2 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0453), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    if r.prova((k0297, )):
        await r.sotto(s0447)
    else:
        await r.sotto(s0448)
    r.verifica()
    if r.prova((k0083, )):
        await r.sotto(s0449)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0460), 'milliseconds': 0})


async def s0447(r):
    # automazione Automazione VMC Master > 10 choose 63 > 2 repeat > 3 then
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')


async def s0448(r):
    # automazione Automazione VMC Master > 10 choose 63 > 2 repeat > 3 else
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')


async def s0449(r):
    # automazione Automazione VMC Master > 10 choose 63 > 2 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0450(r):
    # automazione Automazione VMC Master > 10 choose 63 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0656)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0451(r):
    # automazione Automazione VMC Master > 10 choose 63 > 3 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0452(r):
    # automazione Automazione VMC Master > 10 choose 64
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0373)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0453, (k0303, ))
    r.verifica()
    if r.prova((k0304, )):
        await r.sotto(s0455)
    else:
        await r.sotto(s0456)


async def s0453(r):
    # automazione Automazione VMC Master > 10 choose 64 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0453), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')]})
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0083, )):
        await r.sotto(s0454)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0460), 'milliseconds': 0})


async def s0454(r):
    # automazione Automazione VMC Master > 10 choose 64 > 1 repeat > 6 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0455(r):
    # automazione Automazione VMC Master > 10 choose 64 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0570)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0456(r):
    # automazione Automazione VMC Master > 10 choose 64 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0457(r):
    # automazione Automazione VMC Master > 10 choose 65
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s0458, (k0306, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0373)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0459, (k0222, ))
    r.verifica()
    if r.prova((k0223, )):
        await r.sotto(s0461)
    else:
        await r.sotto(s0462)
    r.verifica()
    if r.prova((k0279, )):
        await r.sotto(s0463)


async def s0458(r):
    # automazione Automazione VMC Master > 10 choose 65 > 0 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')]})


async def s0459(r):
    # automazione Automazione VMC Master > 10 choose 65 > 2 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0453), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0083, )):
        await r.sotto(s0460)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0460), 'milliseconds': 0})


async def s0460(r):
    # automazione Automazione VMC Master > 10 choose 65 > 2 repeat > 3 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0461(r):
    # automazione Automazione VMC Master > 10 choose 65 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0591)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0462(r):
    # automazione Automazione VMC Master > 10 choose 65 > 3 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0463(r):
    # automazione Automazione VMC Master > 10 choose 65 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')]})


async def s0464(r):
    # automazione Automazione VMC Master > 10 choose 66
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s0465, (k0306, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0373)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0466, (k0222, ))
    r.verifica()
    if r.prova((k0223, )):
        await r.sotto(s0468)
    else:
        await r.sotto(s0469)
    r.verifica()
    if r.prova((k0279, )):
        await r.sotto(s0470)


async def s0465(r):
    # automazione Automazione VMC Master > 10 choose 66 > 0 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')]})


async def s0466(r):
    # automazione Automazione VMC Master > 10 choose 66 > 2 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0453), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')]})
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0083, )):
        await r.sotto(s0467)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0460), 'milliseconds': 0})


async def s0467(r):
    # automazione Automazione VMC Master > 10 choose 66 > 2 repeat > 3 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0468(r):
    # automazione Automazione VMC Master > 10 choose 66 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0591)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0469(r):
    # automazione Automazione VMC Master > 10 choose 66 > 3 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0470(r):
    # automazione Automazione VMC Master > 10 choose 66 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')]})


async def s0471(r):
    # automazione Automazione VMC Master > 10 choose 67
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s0472, (k0309, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0373)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0473, (k0222, ))
    r.verifica()
    if r.prova((k0223, )):
        await r.sotto(s0475)
    else:
        await r.sotto(s0476)
    r.verifica()
    if r.prova((k0279, )):
        await r.sotto(s0477)


async def s0472(r):
    # automazione Automazione VMC Master > 10 choose 67 > 0 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')]})


async def s0473(r):
    # automazione Automazione VMC Master > 10 choose 67 > 2 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0453), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0083, )):
        await r.sotto(s0474)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0460), 'milliseconds': 0})


async def s0474(r):
    # automazione Automazione VMC Master > 10 choose 67 > 2 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0475(r):
    # automazione Automazione VMC Master > 10 choose 67 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0591)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0476(r):
    # automazione Automazione VMC Master > 10 choose 67 > 3 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0477(r):
    # automazione Automazione VMC Master > 10 choose 67 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')]})


async def s0478(r):
    # automazione Automazione VMC Master > 10 choose 68
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s0479, (k0311, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0373)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0480, (k0222, ))
    r.verifica()
    if r.prova((k0223, )):
        await r.sotto(s0482)
    else:
        await r.sotto(s0483)
    r.verifica()
    if r.prova((k0279, )):
        await r.sotto(s0484)


async def s0479(r):
    # automazione Automazione VMC Master > 10 choose 68 > 0 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0480(r):
    # automazione Automazione VMC Master > 10 choose 68 > 2 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0453), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0083, )):
        await r.sotto(s0481)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0460), 'milliseconds': 0})


async def s0481(r):
    # automazione Automazione VMC Master > 10 choose 68 > 2 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0482(r):
    # automazione Automazione VMC Master > 10 choose 68 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0591)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0483(r):
    # automazione Automazione VMC Master > 10 choose 68 > 3 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0484(r):
    # automazione Automazione VMC Master > 10 choose 68 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')]})


async def s0485(r):
    # automazione Automazione VMC Master > 10 choose 69
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0288, )):
        await r.sotto(s0486)
    elif r.prova((k0289, )):
        await r.sotto(s0493)


async def s0486(r):
    # automazione Automazione VMC Master > 10 choose 69 > 0 choose 0
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0373)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.variabili({'umidita_al_cambio_mese': Modello(M.m0663), 'free_con_allerte': Modello(M.m0664), 'vel_avvio': Modello(M.m0665), 'velocita_finale': Modello(M.m0666), 'comando_vmc': Modello(M.m0667)}, alias="Velocità finale: Velocità 0; con l'allerta Umidità in corso e il mese programmato cambiato (interruttore ancora acceso) la velocità di avvio dell'Umidità come nell'opzione 175 (A3-7); spegnendo l'interruttore resta la Velocità 0 (Foglio A27)")
    r.verifica()
    if r.prova((k0313, )):
        await r.sotto(s0487)
    r.verifica()
    await r.ripeti_finche(s0488, (k0314, ))
    r.verifica()
    if r.prova((k0315, )):
        await r.sotto(s0490)
    else:
        await r.sotto(s0491)
    r.verifica()
    if r.prova((k0316, )):
        await r.sotto(s0492)


async def s0487(r):
    # automazione Automazione VMC Master > 10 choose 69 > 0 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})


async def s0488(r):
    # automazione Automazione VMC Master > 10 choose 69 > 0 choose 0 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0453), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    await r.servizio(Modello(M.m0669), {}, None, risposta='esito_invio_comando', alias="Imposta Velocità 0 (la velocità di avvio dell'Umidità se il mese programmato è cambiato con l'allerta Umidità in corso)")
    r.verifica()
    if r.prova((k0083, )):
        await r.sotto(s0489)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0460), 'milliseconds': 0})


async def s0489(r):
    # automazione Automazione VMC Master > 10 choose 69 > 0 choose 0 > 3 repeat > 3 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0490(r):
    # automazione Automazione VMC Master > 10 choose 69 > 0 choose 0 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0671)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0491(r):
    # automazione Automazione VMC Master > 10 choose 69 > 0 choose 0 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0492(r):
    # automazione Automazione VMC Master > 10 choose 69 > 0 choose 0 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': Modello(M.m0673)})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0674)})


async def s0493(r):
    # automazione Automazione VMC Master > 10 choose 69 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_freeheating')]})
    r.verifica()
    if r.prova((k0317, )):
        await r.sotto(s0494)


async def s0494(r):
    # automazione Automazione VMC Master > 10 choose 69 > 0 choose 1 > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0495(r):
    # automazione Automazione VMC Master > 10 choose 70
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0288, )):
        await r.sotto(s0496)
    elif r.prova((k0289, )):
        await r.sotto(s0503)


async def s0496(r):
    # automazione Automazione VMC Master > 10 choose 70 > 0 choose 0
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0373)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.variabili({'umidita_al_cambio_mese': Modello(M.m0663)}, alias="Con gli Inquinanti resta la Velocità 1 fino al loro rientro; con l'allerta Umidità in corso e il mese programmato cambiato la memoria Umidità diventa «avviata da Velocità 0» (A3-7)")
    r.verifica()
    if r.prova((k0313, )):
        await r.sotto(s0497)
    r.verifica()
    await r.ripeti_finche(s0498, (k0201, ))
    r.verifica()
    if r.prova((k0202, )):
        await r.sotto(s0500)
    else:
        await r.sotto(s0501)
    r.verifica()
    if r.prova((k0242, )):
        await r.sotto(s0502)


async def s0497(r):
    # automazione Automazione VMC Master > 10 choose 70 > 0 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})


async def s0498(r):
    # automazione Automazione VMC Master > 10 choose 70 > 0 choose 0 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0453), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando', alias="Imposta Velocità 1 a Causa dell'Inquinamento presente")
    r.verifica()
    if r.prova((k0083, )):
        await r.sotto(s0499)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0460), 'milliseconds': 0})


async def s0499(r):
    # automazione Automazione VMC Master > 10 choose 70 > 0 choose 0 > 3 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0500(r):
    # automazione Automazione VMC Master > 10 choose 70 > 0 choose 0 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0570)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0501(r):
    # automazione Automazione VMC Master > 10 choose 70 > 0 choose 0 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0502(r):
    # automazione Automazione VMC Master > 10 choose 70 > 0 choose 0 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s0503(r):
    # automazione Automazione VMC Master > 10 choose 70 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_freeheating')]})
    r.verifica()
    if r.prova((k0317, )):
        await r.sotto(s0504)


async def s0504(r):
    # automazione Automazione VMC Master > 10 choose 70 > 0 choose 1 > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0505(r):
    # automazione Automazione VMC Master > 10 choose 71
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0288, )):
        await r.sotto(s0506)
    elif r.prova((k0289, )):
        await r.sotto(s0513)


async def s0506(r):
    # automazione Automazione VMC Master > 10 choose 71 > 0 choose 0
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0373)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.variabili({'umidita_al_cambio_mese': Modello(M.m0677), 'free_con_allerte': Modello(M.m0664), 'vel_avvio': Modello(M.m0665), 'velocita_finale': Modello(M.m0666), 'comando_vmc': Modello(M.m0667)}, alias="Velocità finale: Velocità 0; con l'allerta Umidità in corso e il mese programmato cambiato (interruttore ancora acceso) la velocità di avvio dell'Umidità come nell'opzione 175 (A3-7); spegnendo l'interruttore resta la Velocità 0 (Foglio A27)")
    r.verifica()
    if r.prova((k0313, )):
        await r.sotto(s0507)
    r.verifica()
    await r.ripeti_finche(s0508, (k0314, ))
    r.verifica()
    if r.prova((k0315, )):
        await r.sotto(s0510)
    else:
        await r.sotto(s0511)
    r.verifica()
    if r.prova((k0316, )):
        await r.sotto(s0512)


async def s0507(r):
    # automazione Automazione VMC Master > 10 choose 71 > 0 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})


async def s0508(r):
    # automazione Automazione VMC Master > 10 choose 71 > 0 choose 0 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0453), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    await r.servizio(Modello(M.m0669), {}, None, risposta='esito_invio_comando', alias="Imposta Velocità 0 (la velocità di avvio dell'Umidità se il mese programmato è cambiato con l'allerta Umidità in corso)")
    r.verifica()
    if r.prova((k0083, )):
        await r.sotto(s0509)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0460), 'milliseconds': 0})


async def s0509(r):
    # automazione Automazione VMC Master > 10 choose 71 > 0 choose 0 > 3 repeat > 3 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0510(r):
    # automazione Automazione VMC Master > 10 choose 71 > 0 choose 0 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0671)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0511(r):
    # automazione Automazione VMC Master > 10 choose 71 > 0 choose 0 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0512(r):
    # automazione Automazione VMC Master > 10 choose 71 > 0 choose 0 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': Modello(M.m0673)})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0674)})


async def s0513(r):
    # automazione Automazione VMC Master > 10 choose 71 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_freecooling')]})
    r.verifica()
    if r.prova((k0320, )):
        await r.sotto(s0514)


async def s0514(r):
    # automazione Automazione VMC Master > 10 choose 71 > 0 choose 1 > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')]})


async def s0515(r):
    # automazione Automazione VMC Master > 10 choose 72
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0288, )):
        await r.sotto(s0516)
    elif r.prova((k0289, )):
        await r.sotto(s0523)


async def s0516(r):
    # automazione Automazione VMC Master > 10 choose 72 > 0 choose 0
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0373)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.variabili({'umidita_al_cambio_mese': Modello(M.m0677)}, alias="Con gli Inquinanti resta la Velocità 1 fino al loro rientro; con l'allerta Umidità in corso e il mese programmato cambiato la memoria Umidità diventa «avviata da Velocità 0» (A3-7)")
    r.verifica()
    if r.prova((k0313, )):
        await r.sotto(s0517)
    r.verifica()
    await r.ripeti_finche(s0518, (k0201, ))
    r.verifica()
    if r.prova((k0202, )):
        await r.sotto(s0520)
    else:
        await r.sotto(s0521)
    r.verifica()
    if r.prova((k0242, )):
        await r.sotto(s0522)


async def s0517(r):
    # automazione Automazione VMC Master > 10 choose 72 > 0 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})


async def s0518(r):
    # automazione Automazione VMC Master > 10 choose 72 > 0 choose 0 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0453), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando', alias="Imposta Velocità 1 a Causa dell'Inquinamento presente")
    r.verifica()
    if r.prova((k0083, )):
        await r.sotto(s0519)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0460), 'milliseconds': 0})


async def s0519(r):
    # automazione Automazione VMC Master > 10 choose 72 > 0 choose 0 > 3 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0520(r):
    # automazione Automazione VMC Master > 10 choose 72 > 0 choose 0 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0570)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0521(r):
    # automazione Automazione VMC Master > 10 choose 72 > 0 choose 0 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0522(r):
    # automazione Automazione VMC Master > 10 choose 72 > 0 choose 0 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s0523(r):
    # automazione Automazione VMC Master > 10 choose 72 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_freecooling')]})
    r.verifica()
    if r.prova((k0320, )):
        await r.sotto(s0524)


async def s0524(r):
    # automazione Automazione VMC Master > 10 choose 72 > 0 choose 1 > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')]})


async def s0525(r):
    # automazione Automazione VMC Master > 10 choose 73
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0288, )):
        await r.sotto(s0526)
    elif r.prova((k0289, )):
        await r.sotto(s0532)


async def s0526(r):
    # automazione Automazione VMC Master > 10 choose 73 > 0 choose 0
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0373)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0527, (k0234, ))
    r.verifica()
    if r.prova((k0235, )):
        await r.sotto(s0529)
    else:
        await r.sotto(s0530)
    r.verifica()
    if r.prova((k0236, )):
        await r.sotto(s0531)


async def s0527(r):
    # automazione Automazione VMC Master > 10 choose 73 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0453), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0083, )):
        await r.sotto(s0528)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0460), 'milliseconds': 0})


async def s0528(r):
    # automazione Automazione VMC Master > 10 choose 73 > 0 choose 0 > 1 repeat > 3 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0529(r):
    # automazione Automazione VMC Master > 10 choose 73 > 0 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0542)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0530(r):
    # automazione Automazione VMC Master > 10 choose 73 > 0 choose 0 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0531(r):
    # automazione Automazione VMC Master > 10 choose 73 > 0 choose 0 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s0532(r):
    # automazione Automazione VMC Master > 10 choose 73 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_co2_e_voc')]})


async def s0533(r):
    # automazione Automazione VMC Master > 10 choose 74
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0288, )):
        await r.sotto(s0534)
    elif r.prova((k0289, )):
        await r.sotto(s0539)


async def s0534(r):
    # automazione Automazione VMC Master > 10 choose 74 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1'), c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2'), c.N('binary_sensor.vmc_master_spia_calendario_martedi_1'), c.N('binary_sensor.vmc_master_spia_calendario_martedi_2'), c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1'), c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2'), c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1'), c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2'), c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1'), c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2'), c.N('binary_sensor.vmc_master_spia_calendario_sabato_1'), c.N('binary_sensor.vmc_master_spia_calendario_sabato_2'), c.N('binary_sensor.vmc_master_spia_calendario_domenica_1'), c.N('binary_sensor.vmc_master_spia_calendario_domenica_2'), c.N('binary_sensor.vmc_master_spia_calendario_black_out'), c.N('binary_sensor.vmc_master_spia_calendario_comando_non_eseguito'), c.N('binary_sensor.vmc_master_spia_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')]}, alias='Tutte le Spie dei Giorni del Calendario su OFF ')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0373)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0535, (k0324, ))
    r.verifica()
    if r.prova((k0325, )):
        await r.sotto(s0537)
    r.verifica()
    if r.prova((k0326, )):
        await r.sotto(s0538)


async def s0535(r):
    # automazione Automazione VMC Master > 10 choose 74 > 0 choose 0 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0453), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0083, )):
        await r.sotto(s0536)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0460), 'milliseconds': 0})


async def s0536(r):
    # automazione Automazione VMC Master > 10 choose 74 > 0 choose 0 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0537(r):
    # automazione Automazione VMC Master > 10 choose 74 > 0 choose 0 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s0538(r):
    # automazione Automazione VMC Master > 10 choose 74 > 0 choose 0 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_comando_non_eseguito')]})


async def s0539(r):
    # automazione Automazione VMC Master > 10 choose 74 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario')]})


async def s0540(r):
    # automazione Automazione VMC Master > 10 choose 75
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0288, )):
        await r.sotto(s0541)
    elif r.prova((k0289, )):
        await r.sotto(s0546)


async def s0541(r):
    # automazione Automazione VMC Master > 10 choose 75 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1'), c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2'), c.N('binary_sensor.vmc_master_spia_calendario_martedi_1'), c.N('binary_sensor.vmc_master_spia_calendario_martedi_2'), c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1'), c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2'), c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1'), c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2'), c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1'), c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2'), c.N('binary_sensor.vmc_master_spia_calendario_sabato_1'), c.N('binary_sensor.vmc_master_spia_calendario_sabato_2'), c.N('binary_sensor.vmc_master_spia_calendario_domenica_1'), c.N('binary_sensor.vmc_master_spia_calendario_domenica_2'), c.N('binary_sensor.vmc_master_spia_calendario_black_out'), c.N('binary_sensor.vmc_master_spia_calendario_comando_non_eseguito'), c.N('binary_sensor.vmc_master_spia_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0373)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0542, (k0328, ))
    r.verifica()
    if r.prova((k0329, )):
        await r.sotto(s0544)
    r.verifica()
    if r.prova((k0330, )):
        await r.sotto(s0545)


async def s0542(r):
    # automazione Automazione VMC Master > 10 choose 75 > 0 choose 0 > 2 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0453), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0083, )):
        await r.sotto(s0543)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0460), 'milliseconds': 0})


async def s0543(r):
    # automazione Automazione VMC Master > 10 choose 75 > 0 choose 0 > 2 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0544(r):
    # automazione Automazione VMC Master > 10 choose 75 > 0 choose 0 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s0545(r):
    # automazione Automazione VMC Master > 10 choose 75 > 0 choose 0 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_comando_non_eseguito')]})


async def s0546(r):
    # automazione Automazione VMC Master > 10 choose 75 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario')]})


async def s0547(r):
    # automazione Automazione VMC Master > 10 choose 76
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0332, )):
        await r.sotto(s0548)
    else:
        await r.sotto(s0549)


async def s0548(r):
    # automazione Automazione VMC Master > 10 choose 76 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})


async def s0549(r):
    # automazione Automazione VMC Master > 10 choose 76 > 0 else
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita')]})


async def s0550(r):
    # automazione Automazione VMC Master > 10 choose 77
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0337, )):
        await r.sotto(s0551)


async def s0551(r):
    # automazione Automazione VMC Master > 10 choose 77 > 0 then
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0336, )):
        await r.sotto(s0552)
    else:
        await r.sotto(s0558)


async def s0552(r):
    # automazione Automazione VMC Master > 10 choose 77 > 0 then > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0373)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0553, (k0234, ))
    r.verifica()
    if r.prova((k0235, )):
        await r.sotto(s0555)
    else:
        await r.sotto(s0556)
    r.verifica()
    if r.prova((k0236, )):
        await r.sotto(s0557)


async def s0553(r):
    # automazione Automazione VMC Master > 10 choose 77 > 0 then > 0 then > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0453), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0083, )):
        await r.sotto(s0554)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0687), 'milliseconds': 0})


async def s0554(r):
    # automazione Automazione VMC Master > 10 choose 77 > 0 then > 0 then > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0555(r):
    # automazione Automazione VMC Master > 10 choose 77 > 0 then > 0 then > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0542)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0556(r):
    # automazione Automazione VMC Master > 10 choose 77 > 0 then > 0 then > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0557(r):
    # automazione Automazione VMC Master > 10 choose 77 > 0 then > 0 then > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s0558(r):
    # automazione Automazione VMC Master > 10 choose 77 > 0 then > 0 else
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita')]})


async def s0559(r):
    # automazione Automazione VMC Master > 10 choose 78
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s0560(r):
    # automazione Automazione VMC Master > 10 choose 79
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0342, )):
        await r.sotto(s0561)


async def s0561(r):
    # automazione Automazione VMC Master > 10 choose 79 > 0 then
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0341, )):
        await r.sotto(s0562)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_calendario_black_out')]})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente prima del ripristino mantenuta (nessun ripristino, QF2 = A)")


async def s0562(r):
    # automazione Automazione VMC Master > 10 choose 79 > 0 then > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    if r.prova((k0340, )):
        await r.sotto(s0563)


async def s0563(r):
    # automazione Automazione VMC Master > 10 choose 79 > 0 then > 0 then > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')]})


async def s0564(r):
    # automazione Automazione VMC Master > 10 choose 80
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0345, )):
        await r.sotto(s0565)
    r.variabili({'comando_fine_allerta': Modello(M.m0696), 'nome_fine_allerta': Modello(M.m0697)}, alias="Allerta finita durante il Black-Out (sensore rientrato e attesa della fine scaduta prima del ripristino, punto QF4 = A) o che stava già finendo quando è arrivata l'interruzione della corrente (D-F6): la velocità di fine allerta, cioè la velocità memorizzata dall'allerta (Umidità, Inquinanti, Lim. Δ PdR, Congelamento o Δ Temp., una sola allerta in corso, senza Free Cool./Heat. programmato; vuota: nessuna allerta finita, ripristino come sempre). Avvio a cavallo del taglio, comando d'avvio mai eseguito o memoria non ancora fatta: per l'Umidità senza memoria vale la velocità memorizzata dal Black-Out (letta prima del taglio) se non è la [Set Velocità Umidità di Avvio] [Foglio Logiche A23 «SE IL BLACK-OUT ARRIVA MENTRE UN'ALLERTA STA FINENDO, TORNA ALLA VELOCITA' DI FINE ALLERTA», «LA VELOCITA' MEMORIZZATA TORNA A FINE ALLERTA»]")
    r.verifica()
    if r.prova((k0348, )):
        await r.sotto(s0568)
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0373)}, alias='Memorizza la velocità letta alla riaccensione della VMC')
    r.verifica()
    if r.prova((k0350, k0351, )):
        await r.sotto(s0572)
    elif r.prova((k0353, k0351, )):
        await r.sotto(s0575)
    elif r.prova((k0355, k0351, )):
        await r.sotto(s0578)
    elif r.prova((k0357, k0351, )):
        await r.sotto(s0581)
    elif r.prova((k0359, k0351, )):
        await r.sotto(s0584)
    elif r.prova((k0361, k0351, )):
        await r.sotto(s0587)
    elif r.prova((k0363, k0351, )):
        await r.sotto(s0590)
    elif r.prova((k0365, k0351, )):
        await r.sotto(s0593)
    elif r.prova((k0366, k0367, )):
        await r.sotto(s0596)
    else:
        await r.sotto(s0599)
    await r.attendi(M.m0722, timeout=timedelta(days=0, seconds=12, microseconds=0), alias='Ripristino dopo il Black-Out: attende che la VMC esegua il comando (al massimo 12 s) prima di spegnere le spie, così le allerte in attesa della fine del Black-Out memorizzano la velocità ripristinata (non attende se è iniziata una Fascia del Calendario con la velocità della VMC non leggibile)')
    if not r.passo_condizione(k0347, 'Fascia del Calendario iniziata con la velocità della VMC non leggibile (ripristino non confermato): la memoria del Black-Out resta e la spegne lo script della Fascia quando la Fascia parte (subito, se Home Assistant vede ancora la VMC ON-Line, altrimenti al suo ritorno); se la Fascia finisce prima di partire, al ritorno della VMC avviene il ripristino [Foglio Logiche A23 e A25]'):
        return
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')]})


async def s0565(r):
    # automazione Automazione VMC Master > 10 choose 80 > 0 then
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0341, )):
        await r.sotto(s0566)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')]})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente dopo il ritorno della corrente mantenuta (nessun ripristino)")


async def s0566(r):
    # automazione Automazione VMC Master > 10 choose 80 > 0 then > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    if r.prova((k0344, )):
        await r.sotto(s0567)


async def s0567(r):
    # automazione Automazione VMC Master > 10 choose 80 > 0 then > 0 then > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')]})


async def s0568(r):
    # automazione Automazione VMC Master > 10 choose 80 > 2 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0373)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0569, (k0346, ))
    r.verifica()
    if r.prova((k0347, )):
        await r.sotto(s0571)
    r.verifica()
    raise Ferma('Ripristino alla velocità di fine allerta (allerta finita durante il Black-Out o che stava finendo al taglio)')


async def s0569(r):
    # automazione Automazione VMC Master > 10 choose 80 > 2 then > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0453), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(Modello(M.m0698), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0083, )):
        await r.sotto(s0570)
    await r.attendi(M.m0699, timeout={'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0460), 'milliseconds': 0}, alias="Attesa del resto del giro (fino a 4,05 Secondi dall'invio), che finisce appena la VMC conferma il ripristino o l'utente sceglie un'altra velocità (la memoria del Black-Out non resta accesa dopo la conferma) [Foglio Logiche A23 e A27]")


async def s0570(r):
    # automazione Automazione VMC Master > 10 choose 80 > 2 then > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0571(r):
    # automazione Automazione VMC Master > 10 choose 80 > 2 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')]})


async def s0572(r):
    # automazione Automazione VMC Master > 10 choose 80 > 4 choose 0
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0373)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0573, (k0349, ))


async def s0573(r):
    # automazione Automazione VMC Master > 10 choose 80 > 4 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0453), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0083, )):
        await r.sotto(s0574)
    await r.attendi(M.m0702, timeout={'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0460), 'milliseconds': 0}, alias="Attesa del resto del giro (fino a 4,05 Secondi dall'invio), che finisce appena la VMC conferma il ripristino o l'utente sceglie un'altra velocità (la memoria del Black-Out non resta accesa dopo la conferma) [Foglio Logiche A23 e A27]")


async def s0574(r):
    # automazione Automazione VMC Master > 10 choose 80 > 4 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0575(r):
    # automazione Automazione VMC Master > 10 choose 80 > 4 choose 1
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0373)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0576, (k0352, ))


async def s0576(r):
    # automazione Automazione VMC Master > 10 choose 80 > 4 choose 1 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0453), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0083, )):
        await r.sotto(s0577)
    await r.attendi(M.m0705, timeout={'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0460), 'milliseconds': 0}, alias="Attesa del resto del giro (fino a 4,05 Secondi dall'invio), che finisce appena la VMC conferma il ripristino o l'utente sceglie un'altra velocità (la memoria del Black-Out non resta accesa dopo la conferma) [Foglio Logiche A23 e A27]")


async def s0577(r):
    # automazione Automazione VMC Master > 10 choose 80 > 4 choose 1 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0578(r):
    # automazione Automazione VMC Master > 10 choose 80 > 4 choose 2
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0373)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0579, (k0354, ))


async def s0579(r):
    # automazione Automazione VMC Master > 10 choose 80 > 4 choose 2 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0453), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0083, )):
        await r.sotto(s0580)
    await r.attendi(M.m0707, timeout={'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0460), 'milliseconds': 0}, alias="Attesa del resto del giro (fino a 4,05 Secondi dall'invio), che finisce appena la VMC conferma il ripristino o l'utente sceglie un'altra velocità (la memoria del Black-Out non resta accesa dopo la conferma) [Foglio Logiche A23 e A27]")


async def s0580(r):
    # automazione Automazione VMC Master > 10 choose 80 > 4 choose 2 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0581(r):
    # automazione Automazione VMC Master > 10 choose 80 > 4 choose 3
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0373)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0582, (k0356, ))


async def s0582(r):
    # automazione Automazione VMC Master > 10 choose 80 > 4 choose 3 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0453), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0083, )):
        await r.sotto(s0583)
    await r.attendi(M.m0709, timeout={'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0460), 'milliseconds': 0}, alias="Attesa del resto del giro (fino a 4,05 Secondi dall'invio), che finisce appena la VMC conferma il ripristino o l'utente sceglie un'altra velocità (la memoria del Black-Out non resta accesa dopo la conferma) [Foglio Logiche A23 e A27]")


async def s0583(r):
    # automazione Automazione VMC Master > 10 choose 80 > 4 choose 3 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0584(r):
    # automazione Automazione VMC Master > 10 choose 80 > 4 choose 4
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0373)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0585, (k0358, ))


async def s0585(r):
    # automazione Automazione VMC Master > 10 choose 80 > 4 choose 4 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0453), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0083, )):
        await r.sotto(s0586)
    await r.attendi(M.m0711, timeout={'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0460), 'milliseconds': 0}, alias="Attesa del resto del giro (fino a 4,05 Secondi dall'invio), che finisce appena la VMC conferma il ripristino o l'utente sceglie un'altra velocità (la memoria del Black-Out non resta accesa dopo la conferma) [Foglio Logiche A23 e A27]")


async def s0586(r):
    # automazione Automazione VMC Master > 10 choose 80 > 4 choose 4 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0587(r):
    # automazione Automazione VMC Master > 10 choose 80 > 4 choose 5
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0373)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0588, (k0360, ))


async def s0588(r):
    # automazione Automazione VMC Master > 10 choose 80 > 4 choose 5 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0453), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0083, )):
        await r.sotto(s0589)
    await r.attendi(M.m0713, timeout={'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0460), 'milliseconds': 0}, alias="Attesa del resto del giro (fino a 4,05 Secondi dall'invio), che finisce appena la VMC conferma il ripristino o l'utente sceglie un'altra velocità (la memoria del Black-Out non resta accesa dopo la conferma) [Foglio Logiche A23 e A27]")


async def s0589(r):
    # automazione Automazione VMC Master > 10 choose 80 > 4 choose 5 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0590(r):
    # automazione Automazione VMC Master > 10 choose 80 > 4 choose 6
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0373)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0591, (k0362, ))


async def s0591(r):
    # automazione Automazione VMC Master > 10 choose 80 > 4 choose 6 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0453), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0083, )):
        await r.sotto(s0592)
    await r.attendi(M.m0715, timeout={'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0460), 'milliseconds': 0}, alias="Attesa del resto del giro (fino a 4,05 Secondi dall'invio), che finisce appena la VMC conferma il ripristino o l'utente sceglie un'altra velocità (la memoria del Black-Out non resta accesa dopo la conferma) [Foglio Logiche A23 e A27]")


async def s0592(r):
    # automazione Automazione VMC Master > 10 choose 80 > 4 choose 6 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0593(r):
    # automazione Automazione VMC Master > 10 choose 80 > 4 choose 7
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0373)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0594, (k0364, ))


async def s0594(r):
    # automazione Automazione VMC Master > 10 choose 80 > 4 choose 7 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0453), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0083, )):
        await r.sotto(s0595)
    await r.attendi(M.m0717, timeout={'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0460), 'milliseconds': 0}, alias="Attesa del resto del giro (fino a 4,05 Secondi dall'invio), che finisce appena la VMC conferma il ripristino o l'utente sceglie un'altra velocità (la memoria del Black-Out non resta accesa dopo la conferma) [Foglio Logiche A23 e A27]")


async def s0595(r):
    # automazione Automazione VMC Master > 10 choose 80 > 4 choose 7 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0596(r):
    # automazione Automazione VMC Master > 10 choose 80 > 4 choose 8
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0373)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0597, (k0352, ))
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0')]})


async def s0597(r):
    # automazione Automazione VMC Master > 10 choose 80 > 4 choose 8 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0453), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0083, )):
        await r.sotto(s0598)
    await r.attendi(M.m0705, timeout={'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0460), 'milliseconds': 0}, alias="Attesa del resto del giro (fino a 4,05 Secondi dall'invio), che finisce appena la VMC conferma il ripristino o l'utente sceglie un'altra velocità (la memoria del Black-Out non resta accesa dopo la conferma) [Foglio Logiche A23 e A27]")


async def s0598(r):
    # automazione Automazione VMC Master > 10 choose 80 > 4 choose 8 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0599(r):
    # automazione Automazione VMC Master > 10 choose 80 > 4 default
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0368, )):
        await r.sotto(s0600)


async def s0600(r):
    # automazione Automazione VMC Master > 10 choose 80 > 4 default > 0 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0373)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0601, (k0349, ))


async def s0601(r):
    # automazione Automazione VMC Master > 10 choose 80 > 4 default > 0 then > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0453), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0083, )):
        await r.sotto(s0602)
    await r.attendi(M.m0702, timeout={'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0460), 'milliseconds': 0}, alias="Attesa del resto del giro (fino a 4,05 Secondi dall'invio), che finisce appena la VMC conferma il ripristino o l'utente sceglie un'altra velocità (la memoria del Black-Out non resta accesa dopo la conferma) [Foglio Logiche A23 e A27]")


async def s0602(r):
    # automazione Automazione VMC Master > 10 choose 80 > 4 default > 0 then > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0603(r):
    # automazione Automazione VMC Master > 10 choose 81
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s0604(r):
    # automazione Automazione VMC Master > 10 choose 82
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')]})


async def s0605(r):
    # automazione Automazione VMC Master > 10 choose 83
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0366, )):
        await r.sotto(s0606)
    elif r.prova((k0372, )):
        await r.sotto(s0607)


async def s0606(r):
    # automazione Automazione VMC Master > 10 choose 83 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s0607(r):
    # automazione Automazione VMC Master > 10 choose 83 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s0608(r):
    # automazione Automazione VMC Master > 10 choose 84
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0345, )):
        await r.sotto(s0609)
    r.variabili({'comando_fine_allerta': Modello(M.m0696), 'nome_fine_allerta': Modello(M.m0697)}, alias="Allerta finita durante il Black-Out (sensore rientrato e attesa della fine scaduta prima del ripristino, punto QF4 = A) o che stava già finendo quando è arrivata l'interruzione della corrente (D-F6): la velocità di fine allerta, cioè la velocità memorizzata dall'allerta (Umidità, Inquinanti, Lim. Δ PdR, Congelamento o Δ Temp., una sola allerta in corso, senza Free Cool./Heat. programmato; vuota: nessuna allerta finita, ripristino come sempre). Avvio a cavallo del taglio, comando d'avvio mai eseguito o memoria non ancora fatta: per l'Umidità senza memoria vale la velocità memorizzata dal Black-Out (letta prima del taglio) se non è la [Set Velocità Umidità di Avvio] [Foglio Logiche A23 «SE IL BLACK-OUT ARRIVA MENTRE UN'ALLERTA STA FINENDO, TORNA ALLA VELOCITA' DI FINE ALLERTA», «LA VELOCITA' MEMORIZZATA TORNA A FINE ALLERTA»]")
    r.verifica()
    if r.prova((k0348, )):
        await r.sotto(s0612)
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0373)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0616, (k0352, ))
    if not r.passo_condizione(k0347, 'Fascia del Calendario iniziata con la velocità della VMC non leggibile (ripristino non confermato): la memoria del Black-Out resta e la spegne lo script della Fascia quando la Fascia parte (subito, se Home Assistant vede ancora la VMC ON-Line, altrimenti al suo ritorno); se la Fascia finisce prima di partire, al ritorno della VMC avviene il ripristino [Foglio Logiche A23 e A25]'):
        return
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')]})


async def s0609(r):
    # automazione Automazione VMC Master > 10 choose 84 > 0 then
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0341, )):
        await r.sotto(s0610)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')]})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente dopo il ritorno della corrente mantenuta (nessun ripristino)")


async def s0610(r):
    # automazione Automazione VMC Master > 10 choose 84 > 0 then > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    if r.prova((k0344, )):
        await r.sotto(s0611)


async def s0611(r):
    # automazione Automazione VMC Master > 10 choose 84 > 0 then > 0 then > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')]})


async def s0612(r):
    # automazione Automazione VMC Master > 10 choose 84 > 2 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0373)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0613, (k0346, ))
    r.verifica()
    if r.prova((k0347, )):
        await r.sotto(s0615)
    r.verifica()
    raise Ferma('Ripristino alla velocità di fine allerta (allerta finita durante il Black-Out o che stava finendo al taglio)')


async def s0613(r):
    # automazione Automazione VMC Master > 10 choose 84 > 2 then > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0453), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(Modello(M.m0698), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0083, )):
        await r.sotto(s0614)
    await r.attendi(M.m0699, timeout={'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0460), 'milliseconds': 0}, alias="Attesa del resto del giro (fino a 4,05 Secondi dall'invio), che finisce appena la VMC conferma il ripristino o l'utente sceglie un'altra velocità (la memoria del Black-Out non resta accesa dopo la conferma) [Foglio Logiche A23 e A27]")


async def s0614(r):
    # automazione Automazione VMC Master > 10 choose 84 > 2 then > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0615(r):
    # automazione Automazione VMC Master > 10 choose 84 > 2 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')]})


async def s0616(r):
    # automazione Automazione VMC Master > 10 choose 84 > 4 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0453), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0083, )):
        await r.sotto(s0617)
    await r.attendi(M.m0705, timeout={'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0460), 'milliseconds': 0}, alias="Attesa del resto del giro (fino a 4,05 Secondi dall'invio), che finisce appena la VMC conferma il ripristino o l'utente sceglie un'altra velocità (la memoria del Black-Out non resta accesa dopo la conferma) [Foglio Logiche A23 e A27]")


async def s0617(r):
    # automazione Automazione VMC Master > 10 choose 84 > 4 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0618(r):
    # automazione Automazione VMC Master > 10 choose 85
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_2')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s0619(r):
    # automazione Automazione VMC Master > 10 choose 86
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0345, )):
        await r.sotto(s0620)
    r.variabili({'comando_fine_allerta': Modello(M.m0696), 'nome_fine_allerta': Modello(M.m0697)}, alias="Allerta finita durante il Black-Out (sensore rientrato e attesa della fine scaduta prima del ripristino, punto QF4 = A) o che stava già finendo quando è arrivata l'interruzione della corrente (D-F6): la velocità di fine allerta, cioè la velocità memorizzata dall'allerta (Umidità, Inquinanti, Lim. Δ PdR, Congelamento o Δ Temp., una sola allerta in corso, senza Free Cool./Heat. programmato; vuota: nessuna allerta finita, ripristino come sempre). Avvio a cavallo del taglio, comando d'avvio mai eseguito o memoria non ancora fatta: per l'Umidità senza memoria vale la velocità memorizzata dal Black-Out (letta prima del taglio) se non è la [Set Velocità Umidità di Avvio] [Foglio Logiche A23 «SE IL BLACK-OUT ARRIVA MENTRE UN'ALLERTA STA FINENDO, TORNA ALLA VELOCITA' DI FINE ALLERTA», «LA VELOCITA' MEMORIZZATA TORNA A FINE ALLERTA»]")
    r.verifica()
    if r.prova((k0348, )):
        await r.sotto(s0623)
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0373)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0627, (k0354, ))
    if not r.passo_condizione(k0347, 'Fascia del Calendario iniziata con la velocità della VMC non leggibile (ripristino non confermato): la memoria del Black-Out resta e la spegne lo script della Fascia quando la Fascia parte (subito, se Home Assistant vede ancora la VMC ON-Line, altrimenti al suo ritorno); se la Fascia finisce prima di partire, al ritorno della VMC avviene il ripristino [Foglio Logiche A23 e A25]'):
        return
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s0620(r):
    # automazione Automazione VMC Master > 10 choose 86 > 0 then
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0341, )):
        await r.sotto(s0621)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')]})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente dopo il ritorno della corrente mantenuta (nessun ripristino)")


async def s0621(r):
    # automazione Automazione VMC Master > 10 choose 86 > 0 then > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    if r.prova((k0344, )):
        await r.sotto(s0622)


async def s0622(r):
    # automazione Automazione VMC Master > 10 choose 86 > 0 then > 0 then > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')]})


async def s0623(r):
    # automazione Automazione VMC Master > 10 choose 86 > 2 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0373)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0624, (k0346, ))
    r.verifica()
    if r.prova((k0347, )):
        await r.sotto(s0626)
    r.verifica()
    raise Ferma('Ripristino alla velocità di fine allerta (allerta finita durante il Black-Out o che stava finendo al taglio)')


async def s0624(r):
    # automazione Automazione VMC Master > 10 choose 86 > 2 then > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0453), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(Modello(M.m0698), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0083, )):
        await r.sotto(s0625)
    await r.attendi(M.m0699, timeout={'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0460), 'milliseconds': 0}, alias="Attesa del resto del giro (fino a 4,05 Secondi dall'invio), che finisce appena la VMC conferma il ripristino o l'utente sceglie un'altra velocità (la memoria del Black-Out non resta accesa dopo la conferma) [Foglio Logiche A23 e A27]")


async def s0625(r):
    # automazione Automazione VMC Master > 10 choose 86 > 2 then > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0626(r):
    # automazione Automazione VMC Master > 10 choose 86 > 2 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')]})
