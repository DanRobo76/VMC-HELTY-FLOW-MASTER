"""Automazioni e script del package, tradotti in Python (parte 5 di 11).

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
    k0084, k0168, k0169, k0174, k0175, k0179, k0180, k0184, k0185, k0198,
    k0199, k0202, k0203, k0204, k0205, k0209, k0210, k0212, k0213, k0215,
    k0216, k0218, k0219, k0223, k0224, k0229, k0230, k0247, k0250, k0253,
    k0256, k0261, k0264, k0267, k0289, k0290, k0514, k0515, k0516, k0517,
    k0520, k0521, k0522, k0523, k0526, k0529, k0530, k0531, k0532, k0533,
    k0534, k0535, k0536, k0537, k0538, k0539, k0540, k0541, k0542, k0543,
    k0544, k0545, k0546, k0547, k0548, k0549, k0550, k0551, k0552, k0553,
    k0554, k0555, k0556, k0557, k0558, k0560, k0561, k0562, k0563, k0564,
    k0565, k0566, k0567, k0569, k0571, k0573, k0575, k0577, k0579, k0580,
    k0582, k0583, k0584, k0585, k0590, k0591, k0592, k0595, k0597, k0599,
    k0600, k0601, k0602, k0605, k0608, k0611, k0614, k0617, k0620, k0623,
)
from .motore_06 import (
    s1206, s1207, s1208, s1217,
)


async def s0948(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 1 > 0 choose 0 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0949(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 1 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})


async def s0950(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 2
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0289, )):
        await r.sotto(s0951)
    elif r.prova((k0290, )):
        await r.sotto(s0957)


async def s0951(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 2 > 0 choose 0
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0952, (k0209, ))
    r.verifica()
    if r.prova((k0210, )):
        await r.sotto(s0954)
    else:
        await r.sotto(s0955)
    r.verifica()
    if r.prova((k0247, )):
        await r.sotto(s0956)


async def s0952(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 2 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s0953)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s0953(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 2 > 0 choose 0 > 1 repeat > 3 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0954(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 2 > 0 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0581)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0955(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 2 > 0 choose 0 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0956(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 2 > 0 choose 0 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_2')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0957(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 2 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')]})


async def s0958(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 3
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0289, )):
        await r.sotto(s0959)
    elif r.prova((k0290, )):
        await r.sotto(s0965)


async def s0959(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 3 > 0 choose 0
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0960, (k0212, ))
    r.verifica()
    if r.prova((k0213, )):
        await r.sotto(s0962)
    else:
        await r.sotto(s0963)
    r.verifica()
    if r.prova((k0250, )):
        await r.sotto(s0964)


async def s0960(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 3 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s0961)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s0961(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 3 > 0 choose 0 > 1 repeat > 3 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0962(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 3 > 0 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0584)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0963(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 3 > 0 choose 0 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0964(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 3 > 0 choose 0 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_3')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0965(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 3 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')]})


async def s0966(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 4
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0289, )):
        await r.sotto(s0967)
    elif r.prova((k0290, )):
        await r.sotto(s0973)


async def s0967(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 4 > 0 choose 0
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0968, (k0215, ))
    r.verifica()
    if r.prova((k0216, )):
        await r.sotto(s0970)
    else:
        await r.sotto(s0971)
    r.verifica()
    if r.prova((k0253, )):
        await r.sotto(s0972)


async def s0968(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 4 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s0969)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s0969(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 4 > 0 choose 0 > 1 repeat > 3 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0970(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 4 > 0 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0587)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0971(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 4 > 0 choose 0 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0972(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 4 > 0 choose 0 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0973(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 4 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')]})


async def s0974(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 5
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0289, )):
        await r.sotto(s0975)
    elif r.prova((k0290, )):
        await r.sotto(s0981)


async def s0975(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 5 > 0 choose 0
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0976, (k0218, ))
    r.verifica()
    if r.prova((k0219, )):
        await r.sotto(s0978)
    else:
        await r.sotto(s0979)
    r.verifica()
    if r.prova((k0256, )):
        await r.sotto(s0980)


async def s0976(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 5 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s0977)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s0977(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 5 > 0 choose 0 > 1 repeat > 3 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0978(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 5 > 0 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0590)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0979(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 5 > 0 choose 0 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0980(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 5 > 0 choose 0 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_notturna')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0981(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 5 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')]})


async def s0982(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 6
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0289, )):
        await r.sotto(s0983)
    elif r.prova((k0290, )):
        await r.sotto(s0989)


async def s0983(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 6 > 0 choose 0
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0984, (k0229, ))
    r.verifica()
    if r.prova((k0230, )):
        await r.sotto(s0986)
    else:
        await r.sotto(s0987)
    r.verifica()
    if r.prova((k0267, )):
        await r.sotto(s0988)


async def s0984(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 6 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s0985)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s0985(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 6 > 0 choose 0 > 1 repeat > 3 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0986(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 6 > 0 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0601)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0987(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 6 > 0 choose 0 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0988(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 6 > 0 choose 0 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0989(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 6 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')]})


async def s0990(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 7
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0289, )):
        await r.sotto(s0991)
    elif r.prova((k0290, )):
        await r.sotto(s1002)


async def s0991(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 7 > 0 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0514, )):
        await r.sotto(s0992)
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0993, (k0516, ))
    r.verifica()
    if r.prova((k0517, )):
        await r.sotto(s0999)
    else:
        await r.sotto(s1000)
    r.variabili({'velocita_fine_allerta': Modello(M.m0834)}, alias='Velocità di fine allerta (per il ripristino dopo un Black-Out)')
    r.verifica()
    if r.prova((k0264, )):
        await r.sotto(s1001)


async def s0992(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 7 > 0 choose 0 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_0')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_velocita_1'), c.N('input_boolean.vmc_master_spia_umidita_velocita_2'), c.N('input_boolean.vmc_master_spia_umidita_velocita_3'), c.N('input_boolean.vmc_master_spia_umidita_velocita_4'), c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna'), c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')]})


async def s0993(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 7 > 0 choose 0 > 2 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    r.verifica()
    if r.prova((k0261, )):
        await r.sotto(s0994)
    else:
        await r.sotto(s0997)
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s0998)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s0994(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 7 > 0 choose 0 > 2 repeat > 2 then
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0515, )):
        await r.sotto(s0995)
    else:
        await r.sotto(s0996)


async def s0995(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 7 > 0 choose 0 > 2 repeat > 2 then > 0 then
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')


async def s0996(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 7 > 0 choose 0 > 2 repeat > 2 then > 0 else
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')


async def s0997(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 7 > 0 choose 0 > 2 repeat > 2 else
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')


async def s0998(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 7 > 0 choose 0 > 2 repeat > 3 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0999(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 7 > 0 choose 0 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0832)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1000(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 7 > 0 choose 0 > 3 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1001(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 7 > 0 choose 0 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': Modello(M.m0628)})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0629)})


async def s1002(r):
    # automazione Automazione VMC Master > 10 choose 136 > 5 choose 7 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})


async def s1003(r):
    # automazione Automazione VMC Master > 10 choose 137
    c, V = r.c, r.V
    r.variabili({'scelta_al_riavvio': Modello(M.m0836), 'attesa_nuova_velocita_0': Modello(M.m0837)}, alias="Velocità 0 scelta di nuovo con un tasto della finestra Telecomando dopo un tasto di un'altra velocità premuto dopo la lettura della Velocità 0 e mai letto (la VMC è passata a quella velocità senza che Home Assistant la leggesse e la Velocità 0 nuova non è scelta con la VMC già ferma) -> attesa del riavvio contata dalla Velocità 0 nuova: 8 secondi (TIMING) dal tasto più il tempo impiegato dalla VMC per eseguirlo (quello dell'ultimo comando eseguito, al massimo 5 secondi; 5 secondi se non è noto o è misurato su un tasto), in secondi da adesso (0: riavvio subito, come prima); -1 con la VMC letta passare di nuovo a Velocità 0 da meno degli 8 secondi (l'evento è di una Velocità 0 di prima, scaduto mentre la VMC era a un'altra velocità e trattato dopo, per esempio dopo l'attesa di un tasto in viaggio: il riavvio si conta dalla Velocità 0 nuova e l'evento ripartirà dopo i suoi 8 secondi) [Foglio Logiche E6 «UN TASTO DELLA FINESTRA TELECOMANDO PREMUTO DURANTE L'ALLERTA ... VALE COME SCELTA ANCHE SE HOME ASSISTANT NON L'HA LETTO», «UNA VELOCITA' 0 SCELTA DI NUOVO CON LA VMC GIA' FERMA, PRIMA DEL RIAVVIO, NON CAMBIA NULLA»; F6 «GLI INQUINANTI LA RIAVVIANO A VELOCITA' 1 DOPO 8 SECONDI»]")
    r.verifica()
    if r.prova((k0520, )):
        await r.sotto(s1004)
    if not r.passo_condizione(k0521, "Dopo l'attesa della Velocità 0 nuova, riavvio solo con la stessa ultima scelta, la VMC ancora letta a Velocità 0 e gli Inquinanti ancora in allerta (un'altra scelta nell'attesa vale per gli Inquinanti come scelta durante l'allerta; con l'allerta finita decide la fine allerta); niente riavvio per l'evento di una Velocità 0 di prima (attesa -1)"):
        return
    r.verifica()
    if r.prova((k0526, )):
        await r.sotto(s1005)
    elif r.prova((k0529, )):
        await r.sotto(s1010)
    elif r.prova((k0531, )):
        await r.sotto(s1015)
    elif r.prova((k0532, )):
        await r.sotto(s1026)
    elif r.prova((k0533, )):
        await r.sotto(s1031)
    elif r.prova((k0534, )):
        await r.sotto(s1036)
    elif r.prova((k0535, )):
        await r.sotto(s1041)
    elif r.prova((k0538, )):
        await r.sotto(s1046)
    elif r.prova((k0539, )):
        await r.sotto(s1051)
    elif r.prova((k0542, )):
        await r.sotto(s1056)
    elif r.prova((k0543, )):
        await r.sotto(s1061)
    elif r.prova((k0546, )):
        await r.sotto(s1066)
    elif r.prova((k0547, )):
        await r.sotto(s1071)
    elif r.prova((k0550, )):
        await r.sotto(s1076)
    elif r.prova((k0551, )):
        await r.sotto(s1081)
    elif r.prova((k0554, )):
        await r.sotto(s1086)
    elif r.prova((k0555, )):
        await r.sotto(s1091)
    elif r.prova((k0558, )):
        await r.sotto(s1096)
    else:
        await r.sotto(s1101)


async def s1004(r):
    # automazione Automazione VMC Master > 10 choose 137 > 1 then
    c, V = r.c, r.V
    await r.pausa({'seconds': Modello(M.m0838)})


async def s1005(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 0
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, con cui gli Inquinanti ancora presenti riavviano comunque la VMC) [Foglio Logiche A27]")
    r.verifica()
    await r.ripeti_finche(s1006, (k0522, ))
    r.verifica()
    if r.prova((k0523, )):
        await r.sotto(s1008)
    else:
        await r.sotto(s1009)


async def s1006(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1007)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})
    await r.pausa({'seconds': Modello(M.m0841)}, alias="Velocità 0 scelta di nuovo dopo l'invio del comando di riavvio degli Inquinanti -> il comando si ripete solo 8 secondi dopo la scelta (TIMING 8 Secondi; l'ora della scelta è al decimo di secondo, si conta da 0,05 Secondi dopo, anche per la Velocità 0 scelta nello stesso decimo di secondo del comando; solo se alla fine del giro la VMC non è ancora letta alla velocità del comando: con la velocità già letta il ciclo finisce come prima e la memoria riavvia la VMC dopo il TIMING dalla lettura dello 0) [Foglio Logiche A27]")


async def s1007(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 0 > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1008(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0574)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1009(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 0 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1010(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 1
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, con cui gli Inquinanti ancora presenti riavviano comunque la VMC) [Foglio Logiche A27]")
    r.verifica()
    await r.ripeti_finche(s1011, (k0522, ))
    r.verifica()
    if r.prova((k0523, )):
        await r.sotto(s1013)
    else:
        await r.sotto(s1014)


async def s1011(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 1 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1012)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})
    await r.pausa({'seconds': Modello(M.m0841)}, alias="Velocità 0 scelta di nuovo dopo l'invio del comando di riavvio degli Inquinanti -> il comando si ripete solo 8 secondi dopo la scelta (TIMING 8 Secondi; l'ora della scelta è al decimo di secondo, si conta da 0,05 Secondi dopo, anche per la Velocità 0 scelta nello stesso decimo di secondo del comando; solo se alla fine del giro la VMC non è ancora letta alla velocità del comando: con la velocità già letta il ciclo finisce come prima e la memoria riavvia la VMC dopo il TIMING dalla lettura dello 0) [Foglio Logiche A27]")


async def s1012(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 1 > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1013(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 1 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0574)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1014(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 1 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1015(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 2
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0530, )):
        await r.sotto(s1016)
    else:
        await r.sotto(s1021)


async def s1016(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 2 > 0 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, con cui gli Inquinanti ancora presenti riavviano comunque la VMC) [Foglio Logiche A27]")
    r.verifica()
    await r.ripeti_finche(s1017, (k0522, ))
    r.verifica()
    if r.prova((k0523, )):
        await r.sotto(s1019)
    else:
        await r.sotto(s1020)


async def s1017(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 2 > 0 then > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1018)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})
    await r.pausa({'seconds': Modello(M.m0841)}, alias="Velocità 0 scelta di nuovo dopo l'invio del comando di riavvio degli Inquinanti -> il comando si ripete solo 8 secondi dopo la scelta (TIMING 8 Secondi; l'ora della scelta è al decimo di secondo, si conta da 0,05 Secondi dopo, anche per la Velocità 0 scelta nello stesso decimo di secondo del comando; solo se alla fine del giro la VMC non è ancora letta alla velocità del comando: con la velocità già letta il ciclo finisce come prima e la memoria riavvia la VMC dopo il TIMING dalla lettura dello 0) [Foglio Logiche A27]")


async def s1018(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 2 > 0 then > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1019(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 2 > 0 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0574)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1020(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 2 > 0 then > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1021(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 2 > 0 else
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, con cui gli Inquinanti ancora presenti riavviano comunque la VMC) [Foglio Logiche A27]")
    r.verifica()
    await r.ripeti_finche(s1022, (k0522, ))
    r.verifica()
    if r.prova((k0523, )):
        await r.sotto(s1024)
    else:
        await r.sotto(s1025)


async def s1022(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 2 > 0 else > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1023)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})
    await r.pausa({'seconds': Modello(M.m0841)}, alias="Velocità 0 scelta di nuovo dopo l'invio del comando di riavvio degli Inquinanti -> il comando si ripete solo 8 secondi dopo la scelta (TIMING 8 Secondi; l'ora della scelta è al decimo di secondo, si conta da 0,05 Secondi dopo, anche per la Velocità 0 scelta nello stesso decimo di secondo del comando; solo se alla fine del giro la VMC non è ancora letta alla velocità del comando: con la velocità già letta il ciclo finisce come prima e la memoria riavvia la VMC dopo il TIMING dalla lettura dello 0) [Foglio Logiche A27]")


async def s1023(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 2 > 0 else > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1024(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 2 > 0 else > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0574)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1025(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 2 > 0 else > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1026(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 3
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, con cui gli Inquinanti ancora presenti riavviano comunque la VMC) [Foglio Logiche A27]")
    r.verifica()
    await r.ripeti_finche(s1027, (k0522, ))
    r.verifica()
    if r.prova((k0523, )):
        await r.sotto(s1029)
    else:
        await r.sotto(s1030)


async def s1027(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 3 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]}, alias="Inquinanti con la VMC in attesa del Free e memorie Inquinanti spente -> memoria Inquinanti 1, l'attesa Free resta come nel ramo c2 (correzione O4)")
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1028)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})
    await r.pausa({'seconds': Modello(M.m0841)}, alias="Velocità 0 scelta di nuovo dopo l'invio del comando di riavvio degli Inquinanti -> il comando si ripete solo 8 secondi dopo la scelta (TIMING 8 Secondi; l'ora della scelta è al decimo di secondo, si conta da 0,05 Secondi dopo, anche per la Velocità 0 scelta nello stesso decimo di secondo del comando; solo se alla fine del giro la VMC non è ancora letta alla velocità del comando: con la velocità già letta il ciclo finisce come prima e la memoria riavvia la VMC dopo il TIMING dalla lettura dello 0) [Foglio Logiche A27]")


async def s1028(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 3 > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1029(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 3 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0574)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1030(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 3 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1031(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 4
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, con cui gli Inquinanti ancora presenti riavviano comunque la VMC) [Foglio Logiche A27]")
    r.verifica()
    await r.ripeti_finche(s1032, (k0522, ))
    r.verifica()
    if r.prova((k0523, )):
        await r.sotto(s1034)
    else:
        await r.sotto(s1035)


async def s1032(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 4 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1033)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})
    await r.pausa({'seconds': Modello(M.m0841)}, alias="Velocità 0 scelta di nuovo dopo l'invio del comando di riavvio degli Inquinanti -> il comando si ripete solo 8 secondi dopo la scelta (TIMING 8 Secondi; l'ora della scelta è al decimo di secondo, si conta da 0,05 Secondi dopo, anche per la Velocità 0 scelta nello stesso decimo di secondo del comando; solo se alla fine del giro la VMC non è ancora letta alla velocità del comando: con la velocità già letta il ciclo finisce come prima e la memoria riavvia la VMC dopo il TIMING dalla lettura dello 0) [Foglio Logiche A27]")


async def s1033(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 4 > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1034(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 4 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0574)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1035(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 4 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1036(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 5
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, con cui gli Inquinanti ancora presenti riavviano comunque la VMC) [Foglio Logiche A27]")
    r.verifica()
    await r.ripeti_finche(s1037, (k0522, ))
    r.verifica()
    if r.prova((k0523, )):
        await r.sotto(s1039)
    else:
        await r.sotto(s1040)


async def s1037(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 5 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1038)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})
    await r.pausa({'seconds': Modello(M.m0841)}, alias="Velocità 0 scelta di nuovo dopo l'invio del comando di riavvio degli Inquinanti -> il comando si ripete solo 8 secondi dopo la scelta (TIMING 8 Secondi; l'ora della scelta è al decimo di secondo, si conta da 0,05 Secondi dopo, anche per la Velocità 0 scelta nello stesso decimo di secondo del comando; solo se alla fine del giro la VMC non è ancora letta alla velocità del comando: con la velocità già letta il ciclo finisce come prima e la memoria riavvia la VMC dopo il TIMING dalla lettura dello 0) [Foglio Logiche A27]")


async def s1038(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 5 > 1 repeat > 3 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1039(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 5 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0574)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1040(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 5 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1041(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 6
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, con cui gli Inquinanti ancora presenti riavviano comunque la VMC) [Foglio Logiche A27]")
    r.verifica()
    await r.ripeti_finche(s1042, (k0522, ))
    r.verifica()
    if r.prova((k0523, )):
        await r.sotto(s1044)
    else:
        await r.sotto(s1045)


async def s1042(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 6 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1043)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})
    await r.pausa({'seconds': Modello(M.m0841)}, alias="Velocità 0 scelta di nuovo dopo l'invio del comando di riavvio degli Inquinanti -> il comando si ripete solo 8 secondi dopo la scelta (TIMING 8 Secondi; l'ora della scelta è al decimo di secondo, si conta da 0,05 Secondi dopo, anche per la Velocità 0 scelta nello stesso decimo di secondo del comando; solo se alla fine del giro la VMC non è ancora letta alla velocità del comando: con la velocità già letta il ciclo finisce come prima e la memoria riavvia la VMC dopo il TIMING dalla lettura dello 0) [Foglio Logiche A27]")


async def s1043(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 6 > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1044(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 6 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0574)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1045(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 6 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1046(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 7
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, con cui gli Inquinanti ancora presenti riavviano comunque la VMC) [Foglio Logiche A27]")
    r.verifica()
    await r.ripeti_finche(s1047, (k0536, ))
    r.verifica()
    if r.prova((k0537, )):
        await r.sotto(s1049)
    else:
        await r.sotto(s1050)


async def s1047(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 7 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1048)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})
    await r.pausa({'seconds': Modello(M.m0854)}, alias="Velocità 0 scelta di nuovo dopo l'invio del comando di riavvio degli Inquinanti -> il comando si ripete solo 8 secondi dopo la scelta (TIMING 8 Secondi; l'ora della scelta è al decimo di secondo, si conta da 0,05 Secondi dopo, anche per la Velocità 0 scelta nello stesso decimo di secondo del comando; solo se alla fine del giro la VMC non è ancora letta alla velocità del comando: con la velocità già letta il ciclo finisce come prima e la memoria riavvia la VMC dopo il TIMING dalla lettura dello 0) [Foglio Logiche A27]")


async def s1048(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 7 > 1 repeat > 3 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1049(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 7 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0581)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1050(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 7 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1051(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 8
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, con cui gli Inquinanti ancora presenti riavviano comunque la VMC) [Foglio Logiche A27]")
    r.verifica()
    await r.ripeti_finche(s1052, (k0522, ))
    r.verifica()
    if r.prova((k0523, )):
        await r.sotto(s1054)
    else:
        await r.sotto(s1055)


async def s1052(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 8 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1053)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})
    await r.pausa({'seconds': Modello(M.m0841)}, alias="Velocità 0 scelta di nuovo dopo l'invio del comando di riavvio degli Inquinanti -> il comando si ripete solo 8 secondi dopo la scelta (TIMING 8 Secondi; l'ora della scelta è al decimo di secondo, si conta da 0,05 Secondi dopo, anche per la Velocità 0 scelta nello stesso decimo di secondo del comando; solo se alla fine del giro la VMC non è ancora letta alla velocità del comando: con la velocità già letta il ciclo finisce come prima e la memoria riavvia la VMC dopo il TIMING dalla lettura dello 0) [Foglio Logiche A27]")


async def s1053(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 8 > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1054(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 8 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0574)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1055(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 8 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1056(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 9
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, con cui gli Inquinanti ancora presenti riavviano comunque la VMC) [Foglio Logiche A27]")
    r.verifica()
    await r.ripeti_finche(s1057, (k0540, ))
    r.verifica()
    if r.prova((k0541, )):
        await r.sotto(s1059)
    else:
        await r.sotto(s1060)


async def s1057(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 9 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1058)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})
    await r.pausa({'seconds': Modello(M.m0859)}, alias="Velocità 0 scelta di nuovo dopo l'invio del comando di riavvio degli Inquinanti -> il comando si ripete solo 8 secondi dopo la scelta (TIMING 8 Secondi; l'ora della scelta è al decimo di secondo, si conta da 0,05 Secondi dopo, anche per la Velocità 0 scelta nello stesso decimo di secondo del comando; solo se alla fine del giro la VMC non è ancora letta alla velocità del comando: con la velocità già letta il ciclo finisce come prima e la memoria riavvia la VMC dopo il TIMING dalla lettura dello 0) [Foglio Logiche A27]")


async def s1058(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 9 > 1 repeat > 3 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1059(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 9 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0584)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1060(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 9 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1061(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 10
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, con cui gli Inquinanti ancora presenti riavviano comunque la VMC) [Foglio Logiche A27]")
    r.verifica()
    await r.ripeti_finche(s1062, (k0522, ))
    r.verifica()
    if r.prova((k0523, )):
        await r.sotto(s1064)
    else:
        await r.sotto(s1065)


async def s1062(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 10 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1063)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})
    await r.pausa({'seconds': Modello(M.m0841)}, alias="Velocità 0 scelta di nuovo dopo l'invio del comando di riavvio degli Inquinanti -> il comando si ripete solo 8 secondi dopo la scelta (TIMING 8 Secondi; l'ora della scelta è al decimo di secondo, si conta da 0,05 Secondi dopo, anche per la Velocità 0 scelta nello stesso decimo di secondo del comando; solo se alla fine del giro la VMC non è ancora letta alla velocità del comando: con la velocità già letta il ciclo finisce come prima e la memoria riavvia la VMC dopo il TIMING dalla lettura dello 0) [Foglio Logiche A27]")


async def s1063(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 10 > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1064(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 10 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0574)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1065(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 10 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1066(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 11
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, con cui gli Inquinanti ancora presenti riavviano comunque la VMC) [Foglio Logiche A27]")
    r.verifica()
    await r.ripeti_finche(s1067, (k0544, ))
    r.verifica()
    if r.prova((k0545, )):
        await r.sotto(s1069)
    else:
        await r.sotto(s1070)


async def s1067(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 11 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1068)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})
    await r.pausa({'seconds': Modello(M.m0864)}, alias="Velocità 0 scelta di nuovo dopo l'invio del comando di riavvio degli Inquinanti -> il comando si ripete solo 8 secondi dopo la scelta (TIMING 8 Secondi; l'ora della scelta è al decimo di secondo, si conta da 0,05 Secondi dopo, anche per la Velocità 0 scelta nello stesso decimo di secondo del comando; solo se alla fine del giro la VMC non è ancora letta alla velocità del comando: con la velocità già letta il ciclo finisce come prima e la memoria riavvia la VMC dopo il TIMING dalla lettura dello 0) [Foglio Logiche A27]")


async def s1068(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 11 > 1 repeat > 3 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1069(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 11 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0587)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1070(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 11 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1071(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 12
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, con cui gli Inquinanti ancora presenti riavviano comunque la VMC) [Foglio Logiche A27]")
    r.verifica()
    await r.ripeti_finche(s1072, (k0522, ))
    r.verifica()
    if r.prova((k0523, )):
        await r.sotto(s1074)
    else:
        await r.sotto(s1075)


async def s1072(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 12 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1073)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})
    await r.pausa({'seconds': Modello(M.m0841)}, alias="Velocità 0 scelta di nuovo dopo l'invio del comando di riavvio degli Inquinanti -> il comando si ripete solo 8 secondi dopo la scelta (TIMING 8 Secondi; l'ora della scelta è al decimo di secondo, si conta da 0,05 Secondi dopo, anche per la Velocità 0 scelta nello stesso decimo di secondo del comando; solo se alla fine del giro la VMC non è ancora letta alla velocità del comando: con la velocità già letta il ciclo finisce come prima e la memoria riavvia la VMC dopo il TIMING dalla lettura dello 0) [Foglio Logiche A27]")


async def s1073(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 12 > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1074(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 12 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0574)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1075(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 12 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1076(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 13
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, con cui gli Inquinanti ancora presenti riavviano comunque la VMC) [Foglio Logiche A27]")
    r.verifica()
    await r.ripeti_finche(s1077, (k0548, ))
    r.verifica()
    if r.prova((k0549, )):
        await r.sotto(s1079)
    else:
        await r.sotto(s1080)


async def s1077(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 13 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1078)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})
    await r.pausa({'seconds': Modello(M.m0869)}, alias="Velocità 0 scelta di nuovo dopo l'invio del comando di riavvio degli Inquinanti -> il comando si ripete solo 8 secondi dopo la scelta (TIMING 8 Secondi; l'ora della scelta è al decimo di secondo, si conta da 0,05 Secondi dopo, anche per la Velocità 0 scelta nello stesso decimo di secondo del comando; solo se alla fine del giro la VMC non è ancora letta alla velocità del comando: con la velocità già letta il ciclo finisce come prima e la memoria riavvia la VMC dopo il TIMING dalla lettura dello 0) [Foglio Logiche A27]")


async def s1078(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 13 > 1 repeat > 3 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1079(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 13 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0590)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1080(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 13 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1081(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 14
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, con cui gli Inquinanti ancora presenti riavviano comunque la VMC) [Foglio Logiche A27]")
    r.verifica()
    await r.ripeti_finche(s1082, (k0522, ))
    r.verifica()
    if r.prova((k0523, )):
        await r.sotto(s1084)
    else:
        await r.sotto(s1085)


async def s1082(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 14 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1083)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})
    await r.pausa({'seconds': Modello(M.m0841)}, alias="Velocità 0 scelta di nuovo dopo l'invio del comando di riavvio degli Inquinanti -> il comando si ripete solo 8 secondi dopo la scelta (TIMING 8 Secondi; l'ora della scelta è al decimo di secondo, si conta da 0,05 Secondi dopo, anche per la Velocità 0 scelta nello stesso decimo di secondo del comando; solo se alla fine del giro la VMC non è ancora letta alla velocità del comando: con la velocità già letta il ciclo finisce come prima e la memoria riavvia la VMC dopo il TIMING dalla lettura dello 0) [Foglio Logiche A27]")


async def s1083(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 14 > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1084(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 14 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0574)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1085(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 14 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1086(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 15
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, con cui gli Inquinanti ancora presenti riavviano comunque la VMC) [Foglio Logiche A27]")
    r.verifica()
    await r.ripeti_finche(s1087, (k0552, ))
    r.verifica()
    if r.prova((k0553, )):
        await r.sotto(s1089)
    else:
        await r.sotto(s1090)


async def s1087(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 15 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1088)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})
    await r.pausa({'seconds': Modello(M.m0874)}, alias="Velocità 0 scelta di nuovo dopo l'invio del comando di riavvio degli Inquinanti -> il comando si ripete solo 8 secondi dopo la scelta (TIMING 8 Secondi; l'ora della scelta è al decimo di secondo, si conta da 0,05 Secondi dopo, anche per la Velocità 0 scelta nello stesso decimo di secondo del comando; solo se alla fine del giro la VMC non è ancora letta alla velocità del comando: con la velocità già letta il ciclo finisce come prima e la memoria riavvia la VMC dopo il TIMING dalla lettura dello 0) [Foglio Logiche A27]")


async def s1088(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 15 > 1 repeat > 3 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1089(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 15 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0601)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1090(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 15 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1091(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 16
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, con cui gli Inquinanti ancora presenti riavviano comunque la VMC) [Foglio Logiche A27]")
    r.verifica()
    await r.ripeti_finche(s1092, (k0522, ))
    r.verifica()
    if r.prova((k0523, )):
        await r.sotto(s1094)
    else:
        await r.sotto(s1095)


async def s1092(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 16 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1093)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})
    await r.pausa({'seconds': Modello(M.m0841)}, alias="Velocità 0 scelta di nuovo dopo l'invio del comando di riavvio degli Inquinanti -> il comando si ripete solo 8 secondi dopo la scelta (TIMING 8 Secondi; l'ora della scelta è al decimo di secondo, si conta da 0,05 Secondi dopo, anche per la Velocità 0 scelta nello stesso decimo di secondo del comando; solo se alla fine del giro la VMC non è ancora letta alla velocità del comando: con la velocità già letta il ciclo finisce come prima e la memoria riavvia la VMC dopo il TIMING dalla lettura dello 0) [Foglio Logiche A27]")


async def s1093(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 16 > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1094(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 16 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0574)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1095(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 16 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1096(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 17
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, con cui gli Inquinanti ancora presenti riavviano comunque la VMC) [Foglio Logiche A27]")
    r.verifica()
    await r.ripeti_finche(s1097, (k0556, ))
    r.verifica()
    if r.prova((k0557, )):
        await r.sotto(s1099)
    else:
        await r.sotto(s1100)


async def s1097(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 17 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1098)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})
    await r.pausa({'seconds': Modello(M.m0879)}, alias="Velocità 0 scelta di nuovo dopo l'invio del comando di riavvio degli Inquinanti -> il comando si ripete solo 8 secondi dopo la scelta (TIMING 8 Secondi; l'ora della scelta è al decimo di secondo, si conta da 0,05 Secondi dopo, anche per la Velocità 0 scelta nello stesso decimo di secondo del comando; solo se alla fine del giro la VMC non è ancora letta alla velocità del comando: con la velocità già letta il ciclo finisce come prima e la memoria riavvia la VMC dopo il TIMING dalla lettura dello 0) [Foglio Logiche A27]")


async def s1098(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 17 > 1 repeat > 3 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1099(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 17 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0595)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1100(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 choose 17 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1101(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 default
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias='Nessun ramo riconosciuto: la VMC è ferma con Inquinanti in corso -> Velocità 1 (R2, 03-11-2026)')
    r.verifica()
    await r.ripeti_finche(s1102, (k0522, ))
    r.verifica()
    if r.prova((k0523, )):
        await r.sotto(s1104)
    else:
        await r.sotto(s1105)


async def s1102(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 default > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1103)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})
    await r.pausa({'seconds': Modello(M.m0841)}, alias="Velocità 0 scelta di nuovo dopo l'invio del comando di riavvio degli Inquinanti -> il comando si ripete solo 8 secondi dopo la scelta (TIMING 8 Secondi; l'ora della scelta è al decimo di secondo, si conta da 0,05 Secondi dopo, anche per la Velocità 0 scelta nello stesso decimo di secondo del comando; solo se alla fine del giro la VMC non è ancora letta alla velocità del comando: con la velocità già letta il ciclo finisce come prima e la memoria riavvia la VMC dopo il TIMING dalla lettura dello 0) [Foglio Logiche A27]")


async def s1103(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 default > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1104(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 default > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0574)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1105(r):
    # automazione Automazione VMC Master > 10 choose 137 > 3 default > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1106(r):
    # automazione Automazione VMC Master > 10 choose 138
    c, V = r.c, r.V
    r.variabili({'qc6_velocita_1_cambiata': Modello(M.m0883)}, alias="Punto QC6 (variabile «qc6» delle variabili dell'automazione, prima delle azioni: si sceglie lì, in un posto solo, anche per la fine degli Inquinanti; scelta A, proposta): Inquinanti partiti da Velocità 0, ultima scelta del Registro Comandi e Scelte = Velocità 1, fatta dopo l'avvio degli Inquinanti con la VMC a un'altra velocità o ferma (l'ultimo passaggio letto o l'ultimo comando dell'automazione prima della scelta non è la Velocità 1: per esempio un'altra velocità scelta, memorizzata o no, o la Velocità 0 prima del riavvio; o una velocità scelta dall'utente letta fra la scelta della Velocità 1 e il suo passaggio, per esempio un tasto premuto subito prima e ancora in viaggio, che la VMC esegue prima della Velocità 1; o un tasto della finestra Telecomando di un'altra velocità premuto dopo l'ultimo passaggio letto e prima della Velocità 1 e mai letto, perché la VMC esegue i due tasti fra due letture, anche quando resta solo come scelta di prima del Registro Comandi e Scelte, per esempio annotato nello stesso decimo della lettura della Velocità 1 o eseguito dopo il riavvio senza essere letto (conta l'ultimo tasto premuto, anche non ancora eseguito); o una velocità scelta dall'utente e letta mentre il comando d'avvio della Velocità 1 era in viaggio, che l'ha cancellata prima della scelta della Velocità 1) -> è una velocità cambiata: viene memorizzata e mantenuta anche a fine allerta (una velocità letta non è portata da un comando dell'automazione della stessa velocità mandato dopo la lettura se quel comando ripete l'ultima scelta dell'utente, come il Rimando della Scelta: non è una decisione dell'automazione); l'eccezione «non cambia nulla» vale solo con la VMC già a Velocità 1 (anche con il comando di avvio degli Inquinanti ancora in viaggio; la Velocità 0 letta nello stesso istante del comando d'avvio, o letta dopo con la Velocità 1 scelta nello stesso istante dell'avvio, è la velocità allo scadere dell'attesa dell'avvio, per esempio un tasto premuto prima dello scadere ed eseguito da una VMC lenta, non un'altra velocità: una velocità scelta dopo lo scadere conta dopo l'avvio, e il comando d'avvio della Velocità 1 è l'ultimo passaggio prima della scelta anche se poi il Registro segna una sua ripetizione, per esempio la Velocità 1 rimandata dal Rimando della Scelta dopo l'arrivo del tasto, o un altro comando della Velocità 1 mandato dopo la scelta (la memoria degli 8 secondi, il Δ Temp., il ripristino di fine allerta, la ripresa degli Inquinanti), se la prima velocità letta dopo l'avvio è la Velocità 1: così anche la memoria della ripresa dopo un'allerta sopra vede la scelta come la prima memoria [Foglio Logiche A27 N.B., C6/D6]). Con «qc6» = 'B' la Velocità 1 torna alla memoria dell'avvio da 0 (a fine allerta Velocità 0) [Foglio Logiche E6, E7 NOTA 1]")
    r.verifica()
    if r.prova((k0561, )):
        await r.sotto(s1107)
    elif r.prova((k0563, )):
        await r.sotto(s1109)
    elif r.prova((k0565, )):
        await r.sotto(s1111)
    elif r.prova((k0566, )):
        await r.sotto(s1113)
    elif r.prova((k0567, )):
        await r.sotto(s1115)


async def s1107(r):
    # automazione Automazione VMC Master > 10 choose 138 > 1 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s1108, (k0560, ))
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})


async def s1108(r):
    # automazione Automazione VMC Master > 10 choose 138 > 1 choose 0 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})


async def s1109(r):
    # automazione Automazione VMC Master > 10 choose 138 > 1 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')]})
    r.verifica()
    await r.ripeti_finche(s1110, (k0562, ))
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})


async def s1110(r):
    # automazione Automazione VMC Master > 10 choose 138 > 1 choose 1 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})


async def s1111(r):
    # automazione Automazione VMC Master > 10 choose 138 > 1 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]}, alias="Velocità 1 scelta dall'utente con PdR e VMC in Free Cool./Heat. -> resta la Velocità 1 (prima la VMC tornava in Free Cool./Heat.)")
    r.verifica()
    await r.ripeti_finche(s1112, (k0564, ))
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})


async def s1112(r):
    # automazione Automazione VMC Master > 10 choose 138 > 1 choose 2 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')]})


async def s1113(r):
    # automazione Automazione VMC Master > 10 choose 138 > 1 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s1114, (k0560, ))
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})


async def s1114(r):
    # automazione Automazione VMC Master > 10 choose 138 > 1 choose 3 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})


async def s1115(r):
    # automazione Automazione VMC Master > 10 choose 138 > 1 choose 4
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s1116, (k0562, ))
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})


async def s1116(r):
    # automazione Automazione VMC Master > 10 choose 138 > 1 choose 4 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})


async def s1117(r):
    # automazione Automazione VMC Master > 10 choose 139
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s1118, (k0569, ))


async def s1118(r):
    # automazione Automazione VMC Master > 10 choose 139 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s1119(r):
    # automazione Automazione VMC Master > 10 choose 140
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s1120, (k0571, ))


async def s1120(r):
    # automazione Automazione VMC Master > 10 choose 140 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s1121(r):
    # automazione Automazione VMC Master > 10 choose 141
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s1122, (k0573, ))


async def s1122(r):
    # automazione Automazione VMC Master > 10 choose 141 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s1123(r):
    # automazione Automazione VMC Master > 10 choose 142
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s1124, (k0575, ))


async def s1124(r):
    # automazione Automazione VMC Master > 10 choose 142 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s1125(r):
    # automazione Automazione VMC Master > 10 choose 143
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s1126, (k0577, ))


async def s1126(r):
    # automazione Automazione VMC Master > 10 choose 143 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s1127(r):
    # automazione Automazione VMC Master > 10 choose 144
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0204, )):
        await r.sotto(s1128)
    elif r.prova((k0580, )):
        await r.sotto(s1134)
    elif r.prova((k0205, )):
        await r.sotto(s1140)


async def s1128(r):
    # automazione Automazione VMC Master > 10 choose 144 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s1129, (k0579, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1130, (k0223, ))
    r.verifica()
    if r.prova((k0224, )):
        await r.sotto(s1132)
    else:
        await r.sotto(s1133)


async def s1129(r):
    # automazione Automazione VMC Master > 10 choose 144 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')]})


async def s1130(r):
    # automazione Automazione VMC Master > 10 choose 144 > 0 choose 0 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1131)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s1131(r):
    # automazione Automazione VMC Master > 10 choose 144 > 0 choose 0 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1132(r):
    # automazione Automazione VMC Master > 10 choose 144 > 0 choose 0 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0595)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1133(r):
    # automazione Automazione VMC Master > 10 choose 144 > 0 choose 0 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1134(r):
    # automazione Automazione VMC Master > 10 choose 144 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s1135, (k0560, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1136, (k0202, ))
    r.verifica()
    if r.prova((k0203, )):
        await r.sotto(s1138)
    else:
        await r.sotto(s1139)


async def s1135(r):
    # automazione Automazione VMC Master > 10 choose 144 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})


async def s1136(r):
    # automazione Automazione VMC Master > 10 choose 144 > 0 choose 1 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1137)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s1137(r):
    # automazione Automazione VMC Master > 10 choose 144 > 0 choose 1 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1138(r):
    # automazione Automazione VMC Master > 10 choose 144 > 0 choose 1 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0574)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1139(r):
    # automazione Automazione VMC Master > 10 choose 144 > 0 choose 1 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1140(r):
    # automazione Automazione VMC Master > 10 choose 144 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s1141, (k0560, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1142, (k0202, ))
    r.verifica()
    if r.prova((k0203, )):
        await r.sotto(s1144)
    else:
        await r.sotto(s1145)


async def s1141(r):
    # automazione Automazione VMC Master > 10 choose 144 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})


async def s1142(r):
    # automazione Automazione VMC Master > 10 choose 144 > 0 choose 2 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1143)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s1143(r):
    # automazione Automazione VMC Master > 10 choose 144 > 0 choose 2 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1144(r):
    # automazione Automazione VMC Master > 10 choose 144 > 0 choose 2 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0574)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1145(r):
    # automazione Automazione VMC Master > 10 choose 144 > 0 choose 2 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1146(r):
    # automazione Automazione VMC Master > 10 choose 145
    c, V = r.c, r.V
    r.variabili({'ripartenza_vmc': Modello(M.m0899)}, alias="Velocità 1 letta durante il Congelamento subito dopo una lettura fallita, con un'altra velocità letta prima e senza una Velocità 1 scelta dall'utente: non è una velocità scelta durante l'allerta. Vale come un Black-Out: la memoria del Congelamento resta (a fine allerta torna la velocità letta prima dell'interruzione) e la VMC torna a Velocità 0 come per la Velocità 0 letta [Foglio Logiche A23 ultimo capoverso, C6]")
    r.variabili({'arrivo_comando_inquinanti': Modello(M.m0900)}, alias="Velocità 1 letta durante il Congelamento (Spia Congelamento già accesa: all'inizio dell'allerta la velocità letta è la velocità in uso) con gli Inquinanti in corso che l'utente non ha scelto (l'ultima scelta del Registro Comandi e Scelte è un'altra velocità): è l'arrivo di un comando degli Inquinanti ancora in viaggio (avvio o riavvio a Velocità 1, o la sua ripetizione), mandato prima di una scelta fatta nel frattempo o prima dell'inizio dell'allerta, non una velocità scelta: la memoria Inquinanti e la memoria del Congelamento restano e la VMC torna a Velocità 0 come per la Velocità 0 letta; a fine Inquinanti torna la Velocità 0 scelta [Foglio Logiche C6, E7, A27 N.B., A28]")
    r.verifica()
    if r.prova((k0582, )):
        await r.sotto(s1147)
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia')]}, alias='Attivazione Spia Congelamento ≤ -18 [°C] Temp. Esterna')
    r.verifica()
    if r.prova((k0590, )):
        await r.sotto(s1148)
    elif r.prova((k0605, )):
        await r.sotto(s1155)
    elif r.prova((k0608, )):
        await r.sotto(s1172)
    elif r.prova((k0611, )):
        await r.sotto(s1181)
    elif r.prova((k0614, )):
        await r.sotto(s1190)
    elif r.prova((k0617, )):
        await r.sotto(s1199)
    elif r.prova((k0620, )):
        await r.sotto(s1208)
    elif r.prova((k0623, )):
        await r.sotto(s1217)


async def s1147(r):
    # automazione Automazione VMC Master > 10 choose 145 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})


async def s1148(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0583, )):
        await r.sotto(s1149)
    else:
        await r.sotto(s1150)
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 0, e salvo la scelta della Velocità 0, la velocità dell'allerta, che non cambia nulla, e la VMC deve arrivarci anche se una scelta dall'App Air Guard o dal telecomando della VMC fatta subito dopo la riporta, prima di una lettura, alla velocità letta prima) [Foglio Logiche C6, A27]")
    r.verifica()
    await r.ripeti_finche(s1151, (k0584, ))
    r.verifica()
    if r.prova((k0585, )):
        await r.sotto(s1153)
    else:
        await r.sotto(s1154)


async def s1149(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 0 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_congelamento')]})


async def s1150(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 0 > 0 else
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_congelamento')]})


async def s1151(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 0 > 2 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1152)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s1152(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 0 > 2 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1153(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 0 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0546)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1154(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 0 > 3 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1155(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_congelamento')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_2_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_3_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_4_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')]})
    r.verifica()
    if r.prova((k0601, )):
        await r.sotto(s1156)
    elif r.prova((k0602, )):
        await r.sotto(s1163)
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 0, e salvo la scelta della Velocità 0, la velocità dell'allerta, che non cambia nulla, e la VMC deve arrivarci anche se una scelta dall'App Air Guard o dal telecomando della VMC fatta subito dopo la riporta, prima di una lettura, alla velocità letta prima) [Foglio Logiche C6, A27]")
    r.verifica()
    await r.ripeti_finche(s1168, (k0168, ))
    r.verifica()
    if r.prova((k0169, )):
        await r.sotto(s1170)
    else:
        await r.sotto(s1171)


async def s1156(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 1 > 2 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0595, )):
        await r.sotto(s1157)
    elif r.prova((k0597, )):
        await r.sotto(s1160)
    elif r.prova((k0599, )):
        await r.sotto(s1161)
    elif r.prova((k0600, )):
        await r.sotto(s1162)


async def s1157(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 1 > 2 choose 0 > 0 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0591, )):
        await r.sotto(s1158)
    elif r.prova((k0592, )):
        await r.sotto(s1159)


async def s1158(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 1 > 2 choose 0 > 0 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')]})


async def s1159(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 1 > 2 choose 0 > 0 choose 0 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')]})


async def s1160(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 1 > 2 choose 0 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')]})


async def s1161(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 1 > 2 choose 0 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')


async def s1162(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 1 > 2 choose 0 > 0 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')]})


async def s1163(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 1 > 2 choose 1
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0595, )):
        await r.sotto(s1164)
    elif r.prova((k0597, )):
        await r.sotto(s1165)
    elif r.prova((k0599, )):
        await r.sotto(s1166)
    elif r.prova((k0600, )):
        await r.sotto(s1167)


async def s1164(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 1 > 2 choose 1 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')]})


async def s1165(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 1 > 2 choose 1 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})


async def s1166(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 1 > 2 choose 1 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')


async def s1167(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 1 > 2 choose 1 > 0 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]}, alias="Velocità 1 scelta dall'utente durante il PdR -> annulla la Ripresa Free (correzione R6)")


async def s1168(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 1 > 4 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1169)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s1169(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 1 > 4 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1170(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 1 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0546)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1171(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 1 > 5 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1172(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_2_congelamento')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_1_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_3_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_4_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    if r.prova((k0597, )):
        await r.sotto(s1173)
    elif r.prova((k0595, )):
        await r.sotto(s1174)
    elif r.prova((k0600, )):
        await r.sotto(s1175)
    elif r.prova((k0599, )):
        await r.sotto(s1176)
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 0, e salvo la scelta della Velocità 0, la velocità dell'allerta, che non cambia nulla, e la VMC deve arrivarci anche se una scelta dall'App Air Guard o dal telecomando della VMC fatta subito dopo la riporta, prima di una lettura, alla velocità letta prima) [Foglio Logiche C6, A27]")
    r.verifica()
    await r.ripeti_finche(s1177, (k0174, ))
    r.verifica()
    if r.prova((k0175, )):
        await r.sotto(s1179)
    else:
        await r.sotto(s1180)


async def s1173(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 2 > 3 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')]})


async def s1174(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 2 > 3 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')]})


async def s1175(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 2 > 3 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')]})


async def s1176(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 2 > 3 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')


async def s1177(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 2 > 5 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1178)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s1178(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 2 > 5 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1179(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 2 > 6 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0546)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1180(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 2 > 6 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1181(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_3_congelamento')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_1_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_2_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_4_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    if r.prova((k0597, )):
        await r.sotto(s1182)
    elif r.prova((k0595, )):
        await r.sotto(s1183)
    elif r.prova((k0600, )):
        await r.sotto(s1184)
    elif r.prova((k0599, )):
        await r.sotto(s1185)
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 0, e salvo la scelta della Velocità 0, la velocità dell'allerta, che non cambia nulla, e la VMC deve arrivarci anche se una scelta dall'App Air Guard o dal telecomando della VMC fatta subito dopo la riporta, prima di una lettura, alla velocità letta prima) [Foglio Logiche C6, A27]")
    r.verifica()
    await r.ripeti_finche(s1186, (k0179, ))
    r.verifica()
    if r.prova((k0180, )):
        await r.sotto(s1188)
    else:
        await r.sotto(s1189)


async def s1182(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 3 > 3 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')]})


async def s1183(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 3 > 3 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')]})


async def s1184(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 3 > 3 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')]})


async def s1185(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 3 > 3 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')


async def s1186(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 3 > 5 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1187)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s1187(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 3 > 5 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1188(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 3 > 6 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0546)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1189(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 3 > 6 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1190(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 4
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4_congelamento')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_1_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_2_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_3_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    if r.prova((k0597, )):
        await r.sotto(s1191)
    elif r.prova((k0595, )):
        await r.sotto(s1192)
    elif r.prova((k0600, )):
        await r.sotto(s1193)
    elif r.prova((k0599, )):
        await r.sotto(s1194)
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 0, e salvo la scelta della Velocità 0, la velocità dell'allerta, che non cambia nulla, e la VMC deve arrivarci anche se una scelta dall'App Air Guard o dal telecomando della VMC fatta subito dopo la riporta, prima di una lettura, alla velocità letta prima) [Foglio Logiche C6, A27]")
    r.verifica()
    await r.ripeti_finche(s1195, (k0184, ))
    r.verifica()
    if r.prova((k0185, )):
        await r.sotto(s1197)
    else:
        await r.sotto(s1198)


async def s1191(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 4 > 3 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')]})


async def s1192(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 4 > 3 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')]})


async def s1193(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 4 > 3 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')]})


async def s1194(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 4 > 3 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')


async def s1195(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 4 > 5 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1196)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s1196(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 4 > 5 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1197(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 4 > 6 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0546)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1198(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 4 > 6 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1199(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 5
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_1_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_2_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_3_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_4_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    if r.prova((k0597, )):
        await r.sotto(s1200)
    elif r.prova((k0595, )):
        await r.sotto(s1201)
    elif r.prova((k0600, )):
        await r.sotto(s1202)
    elif r.prova((k0599, )):
        await r.sotto(s1203)
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 0, e salvo la scelta della Velocità 0, la velocità dell'allerta, che non cambia nulla, e la VMC deve arrivarci anche se una scelta dall'App Air Guard o dal telecomando della VMC fatta subito dopo la riporta, prima di una lettura, alla velocità letta prima) [Foglio Logiche C6, A27]")
    r.verifica()
    await r.ripeti_finche(s1204, (k0198, ))
    r.verifica()
    if r.prova((k0199, )):
        await r.sotto(s1206)
    else:
        await r.sotto(s1207)


async def s1200(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 5 > 3 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')]})


async def s1201(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 5 > 3 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')]})


async def s1202(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 5 > 3 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')]})


async def s1203(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 5 > 3 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')


async def s1204(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 5 > 5 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1205)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s1205(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 5 > 5 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
