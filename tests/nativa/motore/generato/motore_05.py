"""Automazioni e script del package, tradotti in Python (parte 5 di 8).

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
    k0161, k0162, k0164, k0165, k0171, k0172, k0178, k0179, k0181, k0182,
    k0184, k0185, k0187, k0188, k0192, k0193, k0198, k0199, k0203, k0204,
    k0205, k0212, k0216, k0219, k0222, k0225, k0230, k0236, k0249, k0315,
    k0318, k0320, k0322, k0324, k0326, k0328, k0330, k0464, k0465, k0534,
    k0536, k0538, k0539, k0540, k0541, k0565, k0566, k0567, k0568, k0569,
    k0570, k0571, k0572, k0573, k0574, k0575, k0576, k0577, k0578, k0579,
    k0580, k0581, k0582, k0583, k0585, k0586, k0590, k0591, k0593, k0594,
    k0639, k0640, k0641, k0642, k0643, k0644, k0645, k0646, k0647, k0648,
    k0649, k0650, k0651, k0652, k0653, k0654, k0655, k0656, k0658, k0660,
    k0661, k0662, k0663, k0664, k0665, k0666, k0667, k0668, k0669, k0670,
    k0671, k0672, k0673, k0674, k0675, k0676, k0677, k0678, k0679, k0680,
    k0681, k0682, k0683, k0684, k0686, k0687, k0688, k0690, k0691, k0692,
    k0699, k0701, k0702, k0705, k0706, k0707, k0708, k0711, k0712, k0713,
    k0716, k0717, k0718, k0721, k0722, k0723, k0726, k0727, k0728, k0731,
    k0732, k0733, k0736, k0741,
)
from .motore_06 import (
    s1275, s1276,
)


async def s0983(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 5 > 3 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')]})


async def s0984(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 5 > 3 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')


async def s0985(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 5 > 5 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0986(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 5 > 6 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0449)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0987(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 5 > 6 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0988(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 6
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_1_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_2_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_3_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_4_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    if r.prova((k0536, )):
        await r.sotto(s0989)
    elif r.prova((k0534, )):
        await r.sotto(s0990)
    elif r.prova((k0539, )):
        await r.sotto(s0991)
    elif r.prova((k0538, )):
        await r.sotto(s0992)
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 0) [Foglio Logiche C6, A27]")
    r.verifica()
    await r.ripeti_finche(s0993, (k0161, ))
    r.verifica()
    if r.prova((k0162, )):
        await r.sotto(s0994)
    else:
        await r.sotto(s0995)


async def s0989(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 6 > 3 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')]})


async def s0990(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 6 > 3 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})


async def s0991(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 6 > 3 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})


async def s0992(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 6 > 3 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')


async def s0993(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 6 > 5 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0994(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 6 > 6 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0449)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0995(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 6 > 6 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0996(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 7
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_1_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_2_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_3_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_4_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento')]})
    r.verifica()
    if r.prova((k0540, )):
        await r.sotto(s0997)
    elif r.prova((k0541, )):
        await r.sotto(s1002)
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 0) [Foglio Logiche C6, A27]")
    r.verifica()
    await r.ripeti_finche(s1007, (k0164, ))
    r.verifica()
    if r.prova((k0165, )):
        await r.sotto(s1008)
    else:
        await r.sotto(s1009)


async def s0997(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 7 > 2 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0536, )):
        await r.sotto(s0998)
    elif r.prova((k0534, )):
        await r.sotto(s0999)
    elif r.prova((k0539, )):
        await r.sotto(s1000)
    elif r.prova((k0538, )):
        await r.sotto(s1001)


async def s0998(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 7 > 2 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})


async def s0999(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 7 > 2 choose 0 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})


async def s1000(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 7 > 2 choose 0 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})


async def s1001(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 7 > 2 choose 0 > 0 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')


async def s1002(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 7 > 2 choose 1
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0534, )):
        await r.sotto(s1003)
    elif r.prova((k0536, )):
        await r.sotto(s1004)
    elif r.prova((k0538, )):
        await r.sotto(s1005)
    elif r.prova((k0539, )):
        await r.sotto(s1006)


async def s1003(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 7 > 2 choose 1 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')]})


async def s1004(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 7 > 2 choose 1 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})


async def s1005(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 7 > 2 choose 1 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')


async def s1006(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 7 > 2 choose 1 > 0 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')]})


async def s1007(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 7 > 4 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1008(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 7 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0449)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1009(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 7 > 5 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1010(r):
    # automazione Automazione VMC Master > 2 choose 146
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0565, )):
        await r.sotto(s1011)
    else:
        await r.sotto(s1012)
    r.variabili({'scelta_fine_congelamento': Modello(M.m0755)}, alias="Ultima Scelta di Velocità dell'Utente registrata dopo l'inizio del Congelamento e diversa dalla velocità memorizzata")
    r.verifica()
    if r.prova((k0567, )):
        await r.sotto(s1014)
    r.verifica()
    if r.prova((k0569, )):
        await r.sotto(s1015)
    elif r.prova((k0571, )):
        await r.sotto(s1021)
    elif r.prova((k0573, )):
        await r.sotto(s1028)
    elif r.prova((k0575, )):
        await r.sotto(s1035)
    elif r.prova((k0577, )):
        await r.sotto(s1042)
    elif r.prova((k0579, )):
        await r.sotto(s1049)
    elif r.prova((k0581, )):
        await r.sotto(s1056)
    elif r.prova((k0583, )):
        await r.sotto(s1063)


async def s1011(r):
    # automazione Automazione VMC Master > 2 choose 146 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_comando_non_eseguito')]}, alias='Spia Comando non eseguito del Calendario OFF: il comando lo rifà il Calendario (la fascia finita o iniziata comanda da sé la VMC)')
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), c.N('input_boolean.vmc_master_spia_velocita_0_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_1_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_2_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_3_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_4_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')]})
    r.verifica()
    raise Ferma('Ripresa lasciata al Calendario')


async def s1012(r):
    # automazione Automazione VMC Master > 2 choose 146 > 0 else
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0566, )):
        await r.sotto(s1013)


async def s1013(r):
    # automazione Automazione VMC Master > 2 choose 146 > 0 else > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_comando_non_eseguito')]})
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_comando_non_eseguito')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), c.N('input_boolean.vmc_master_spia_velocita_0_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_1_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_2_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_3_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_4_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')]})
    r.verifica()
    raise Ferma('Ripresa lasciata al Calendario (comando del Calendario in sospeso)')


async def s1014(r):
    # automazione Automazione VMC Master > 2 choose 146 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': Modello(M.m0756)})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': Modello(M.m0757)})


async def s1015(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 0
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s1016, (k0568, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1017, (k0203, ))
    r.verifica()
    if r.prova((k0204, )):
        await r.sotto(s1018)
    else:
        await r.sotto(s1019)
    r.verifica()
    if r.prova((k0205, )):
        await r.sotto(s1020)


async def s1016(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 0 > 0 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), c.N('input_boolean.vmc_master_spia_velocita_0_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_1_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_2_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_3_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_4_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')]})


async def s1017(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 0 > 2 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1018(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 0 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0449)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1019(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 0 > 3 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1020(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 0 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s1021(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 1
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0570, )):
        await r.sotto(s1022)
    r.verifica()
    await r.ripeti_finche(s1023, (k0568, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1024, (k0171, ))
    r.verifica()
    if r.prova((k0172, )):
        await r.sotto(s1025)
    else:
        await r.sotto(s1026)
    r.verifica()
    if r.prova((k0212, )):
        await r.sotto(s1027)


async def s1022(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 1 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})


async def s1023(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 1 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), c.N('input_boolean.vmc_master_spia_velocita_0_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_1_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_2_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_3_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_4_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')]})


async def s1024(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 1 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1025(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 1 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0470)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1026(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 1 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1027(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 1 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s1028(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 2
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0572, )):
        await r.sotto(s1029)
    r.verifica()
    await r.ripeti_finche(s1030, (k0568, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1031, (k0178, ))
    r.verifica()
    if r.prova((k0179, )):
        await r.sotto(s1032)
    else:
        await r.sotto(s1033)
    r.verifica()
    if r.prova((k0216, )):
        await r.sotto(s1034)


async def s1029(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 2 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})


async def s1030(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 2 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), c.N('input_boolean.vmc_master_spia_velocita_0_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_1_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_2_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_3_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_4_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')]})


async def s1031(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 2 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1032(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 2 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0477)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1033(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 2 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1034(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 2 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_2')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s1035(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 3
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0574, )):
        await r.sotto(s1036)
    r.verifica()
    await r.ripeti_finche(s1037, (k0568, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1038, (k0181, ))
    r.verifica()
    if r.prova((k0182, )):
        await r.sotto(s1039)
    else:
        await r.sotto(s1040)
    r.verifica()
    if r.prova((k0219, )):
        await r.sotto(s1041)


async def s1036(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 3 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})


async def s1037(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 3 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), c.N('input_boolean.vmc_master_spia_velocita_0_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_1_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_2_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_3_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_4_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')]})


async def s1038(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 3 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1039(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 3 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0480)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1040(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 3 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1041(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 3 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_3')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s1042(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 4
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0576, )):
        await r.sotto(s1043)
    r.verifica()
    await r.ripeti_finche(s1044, (k0568, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1045, (k0184, ))
    r.verifica()
    if r.prova((k0185, )):
        await r.sotto(s1046)
    else:
        await r.sotto(s1047)
    r.verifica()
    if r.prova((k0222, )):
        await r.sotto(s1048)


async def s1043(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 4 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})


async def s1044(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 4 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), c.N('input_boolean.vmc_master_spia_velocita_0_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_1_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_2_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_3_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_4_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')]})


async def s1045(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 4 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1046(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 4 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0483)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1047(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 4 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1048(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 4 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s1049(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 5
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0578, )):
        await r.sotto(s1050)
    r.verifica()
    await r.ripeti_finche(s1051, (k0568, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1052, (k0198, ))
    r.verifica()
    if r.prova((k0199, )):
        await r.sotto(s1053)
    else:
        await r.sotto(s1054)
    r.verifica()
    if r.prova((k0236, )):
        await r.sotto(s1055)


async def s1050(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 5 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})


async def s1051(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 5 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), c.N('input_boolean.vmc_master_spia_velocita_0_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_1_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_2_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_3_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_4_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')]})


async def s1052(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 5 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1053(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 5 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0497)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1054(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 5 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1055(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 5 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s1056(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 6
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0580, )):
        await r.sotto(s1057)
    r.verifica()
    await r.ripeti_finche(s1058, (k0568, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1059, (k0187, ))
    r.verifica()
    if r.prova((k0188, )):
        await r.sotto(s1060)
    else:
        await r.sotto(s1061)
    r.verifica()
    if r.prova((k0225, )):
        await r.sotto(s1062)


async def s1057(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 6 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})


async def s1058(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 6 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), c.N('input_boolean.vmc_master_spia_velocita_0_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_1_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_2_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_3_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_4_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')]})


async def s1059(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 6 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1060(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 6 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0486)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1061(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 6 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1062(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 6 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_notturna')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s1063(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 7
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0582, )):
        await r.sotto(s1064)
    r.verifica()
    await r.ripeti_finche(s1065, (k0568, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1066, (k0192, ))
    r.verifica()
    if r.prova((k0193, )):
        await r.sotto(s1067)
    else:
        await r.sotto(s1068)
    r.verifica()
    if r.prova((k0249, )):
        await r.sotto(s1069)


async def s1064(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 7 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})


async def s1065(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 7 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), c.N('input_boolean.vmc_master_spia_velocita_0_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_1_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_2_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_3_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_4_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')]})


async def s1066(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 7 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1067(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 7 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0491)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1068(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 7 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1069(r):
    # automazione Automazione VMC Master > 2 choose 146 > 3 choose 7 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')]})


async def s1070(r):
    # automazione Automazione VMC Master > 2 choose 147
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0585, )):
        await r.sotto(s1071)
    elif r.prova((k0586, )):
        await r.sotto(s1072)


async def s1071(r):
    # automazione Automazione VMC Master > 2 choose 147 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s1072(r):
    # automazione Automazione VMC Master > 2 choose 147 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s1073(r):
    # automazione Automazione VMC Master > 2 choose 148
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1074, (k0203, ))
    r.verifica()
    if r.prova((k0204, )):
        await r.sotto(s1075)
    else:
        await r.sotto(s1076)


async def s1074(r):
    # automazione Automazione VMC Master > 2 choose 148 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1075(r):
    # automazione Automazione VMC Master > 2 choose 148 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0449)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1076(r):
    # automazione Automazione VMC Master > 2 choose 148 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1077(r):
    # automazione Automazione VMC Master > 2 choose 149
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1078, (k0203, ))
    r.verifica()
    if r.prova((k0204, )):
        await r.sotto(s1079)
    else:
        await r.sotto(s1080)


async def s1078(r):
    # automazione Automazione VMC Master > 2 choose 149 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1079(r):
    # automazione Automazione VMC Master > 2 choose 149 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0449)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1080(r):
    # automazione Automazione VMC Master > 2 choose 149 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1081(r):
    # automazione Automazione VMC Master > 2 choose 150
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0590, )):
        await r.sotto(s1082)
    elif r.prova((k0591, )):
        await r.sotto(s1086)


async def s1082(r):
    # automazione Automazione VMC Master > 2 choose 150 > 0 choose 0
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1083, (k0171, ))
    r.verifica()
    if r.prova((k0172, )):
        await r.sotto(s1084)
    else:
        await r.sotto(s1085)


async def s1083(r):
    # automazione Automazione VMC Master > 2 choose 150 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]}, alias="PdR con memoria Free, Free sfavorevole e attesa Free spenta -> riaccende l'attesa Free (come le opzioni 139/140) e memoria Inquinanti 1 senza «partiti da 0», come il ramo gemello c1 (correzione O6)")
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1084(r):
    # automazione Automazione VMC Master > 2 choose 150 > 0 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0470)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1085(r):
    # automazione Automazione VMC Master > 2 choose 150 > 0 choose 0 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1086(r):
    # automazione Automazione VMC Master > 2 choose 150 > 0 choose 1
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1087, (k0171, ))
    r.verifica()
    if r.prova((k0172, )):
        await r.sotto(s1088)
    else:
        await r.sotto(s1089)


async def s1087(r):
    # automazione Automazione VMC Master > 2 choose 150 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1088(r):
    # automazione Automazione VMC Master > 2 choose 150 > 0 choose 1 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0470)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1089(r):
    # automazione Automazione VMC Master > 2 choose 150 > 0 choose 1 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1090(r):
    # automazione Automazione VMC Master > 2 choose 151
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0593, )):
        await r.sotto(s1091)
    elif r.prova((k0594, )):
        await r.sotto(s1095)


async def s1091(r):
    # automazione Automazione VMC Master > 2 choose 151 > 0 choose 0
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1092, (k0171, ))
    r.verifica()
    if r.prova((k0172, )):
        await r.sotto(s1093)
    else:
        await r.sotto(s1094)


async def s1092(r):
    # automazione Automazione VMC Master > 2 choose 151 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1093(r):
    # automazione Automazione VMC Master > 2 choose 151 > 0 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0470)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1094(r):
    # automazione Automazione VMC Master > 2 choose 151 > 0 choose 0 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1095(r):
    # automazione Automazione VMC Master > 2 choose 151 > 0 choose 1
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1096, (k0171, ))
    r.verifica()
    if r.prova((k0172, )):
        await r.sotto(s1097)
    else:
        await r.sotto(s1098)


async def s1096(r):
    # automazione Automazione VMC Master > 2 choose 151 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')]}, alias="PdR con memoria Free, Free sfavorevole e attesa Free spenta -> riaccende l'attesa Free (come le opzioni 139/140) e memoria Inquinanti 1 senza «partiti da 0», come il ramo gemello c0 (correzione O6)")
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1097(r):
    # automazione Automazione VMC Master > 2 choose 151 > 0 choose 1 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0470)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1098(r):
    # automazione Automazione VMC Master > 2 choose 151 > 0 choose 1 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1099(r):
    # automazione Automazione VMC Master > 2 choose 152
    c, V = r.c, r.V
    await r.servizio('script.turn_on', {}, {'entity_id': [c.N('script.vmc_master_aggiorna_elenco_entita_temperatura_esterna'), c.N('script.vmc_master_aggiorna_elenco_entita_temperatura_interna'), c.N('script.vmc_master_aggiorna_elenco_entita_umidita_esterna'), c.N('script.vmc_master_aggiorna_elenco_entita_umidita_interna'), c.N('script.vmc_master_aggiorna_elenco_entita_co2_interna'), c.N('script.vmc_master_aggiorna_elenco_entita_notifica_dispositivo'), c.N('script.vmc_master_aggiorna_elenco_entita_media_player')]})


async def s1100(r):
    # automazione Automazione VMC Master > 2 choose 153
    c, V = r.c, r.V
    await r.servizio('script.turn_on', {'variables': {'senza_avvisi': Modello(M.m0781)}}, {'entity_id': [c.N('script.vmc_master_aggiorna_elenco_entita_temperatura_esterna')]}, alias="Riesegue lo script; senza avvisi se l'elenco l'ha cambiato la corsa dello script partita aprendo la finestra Opzioni (opzioni cambiate, con il contesto di una delle ultime 9 corse della finestra, memorizzato prima di lanciare gli script): così anche il rilancio resta senza avvisi, e avvisa quando l'elenco l'ha cambiato un'altra corsa (per esempio Invio Notifica acceso dal Profilo Inizializzazione) [10.3.7]")


async def s1101(r):
    # automazione Automazione VMC Master > 2 choose 154
    c, V = r.c, r.V
    await r.servizio('script.turn_on', {'variables': {'senza_avvisi': Modello(M.m0781)}}, {'entity_id': [c.N('script.vmc_master_aggiorna_elenco_entita_temperatura_interna')]}, alias="Riesegue lo script; senza avvisi se l'elenco l'ha cambiato la corsa dello script partita aprendo la finestra Opzioni (opzioni cambiate, con il contesto di una delle ultime 9 corse della finestra, memorizzato prima di lanciare gli script): così anche il rilancio resta senza avvisi, e avvisa quando l'elenco l'ha cambiato un'altra corsa (per esempio Invio Notifica acceso dal Profilo Inizializzazione) [10.3.7]")


async def s1102(r):
    # automazione Automazione VMC Master > 2 choose 155
    c, V = r.c, r.V
    await r.servizio('script.turn_on', {'variables': {'senza_avvisi': Modello(M.m0781)}}, {'entity_id': [c.N('script.vmc_master_aggiorna_elenco_entita_umidita_esterna')]}, alias="Riesegue lo script; senza avvisi se l'elenco l'ha cambiato la corsa dello script partita aprendo la finestra Opzioni (opzioni cambiate, con il contesto di una delle ultime 9 corse della finestra, memorizzato prima di lanciare gli script): così anche il rilancio resta senza avvisi, e avvisa quando l'elenco l'ha cambiato un'altra corsa (per esempio Invio Notifica acceso dal Profilo Inizializzazione) [10.3.7]")


async def s1103(r):
    # automazione Automazione VMC Master > 2 choose 156
    c, V = r.c, r.V
    await r.servizio('script.turn_on', {'variables': {'senza_avvisi': Modello(M.m0781)}}, {'entity_id': [c.N('script.vmc_master_aggiorna_elenco_entita_umidita_interna')]}, alias="Riesegue lo script; senza avvisi se l'elenco l'ha cambiato la corsa dello script partita aprendo la finestra Opzioni (opzioni cambiate, con il contesto di una delle ultime 9 corse della finestra, memorizzato prima di lanciare gli script): così anche il rilancio resta senza avvisi, e avvisa quando l'elenco l'ha cambiato un'altra corsa (per esempio Invio Notifica acceso dal Profilo Inizializzazione) [10.3.7]")


async def s1104(r):
    # automazione Automazione VMC Master > 2 choose 157
    c, V = r.c, r.V
    await r.servizio('script.turn_on', {'variables': {'senza_avvisi': Modello(M.m0781)}}, {'entity_id': [c.N('script.vmc_master_aggiorna_elenco_entita_co2_interna')]}, alias="Riesegue lo script; senza avvisi se l'elenco l'ha cambiato la corsa dello script partita aprendo la finestra Opzioni (opzioni cambiate, con il contesto di una delle ultime 9 corse della finestra, memorizzato prima di lanciare gli script): così anche il rilancio resta senza avvisi, e avvisa quando l'elenco l'ha cambiato un'altra corsa (per esempio Invio Notifica acceso dal Profilo Inizializzazione) [10.3.7]")


async def s1105(r):
    # automazione Automazione VMC Master > 2 choose 158
    c, V = r.c, r.V
    await r.servizio('script.turn_on', {'variables': {'senza_avvisi': Modello(M.m0781)}}, {'entity_id': [c.N('script.vmc_master_aggiorna_elenco_entita_notifica_dispositivo')]}, alias="Riesegue lo script; senza avvisi se l'elenco l'ha cambiato la corsa dello script partita aprendo la finestra Opzioni (opzioni cambiate, con il contesto di una delle ultime 9 corse della finestra, memorizzato prima di lanciare gli script): così anche il rilancio resta senza avvisi, e avvisa quando l'elenco l'ha cambiato un'altra corsa (per esempio Invio Notifica acceso dal Profilo Inizializzazione) [10.3.7]")


async def s1106(r):
    # automazione Automazione VMC Master > 2 choose 159
    c, V = r.c, r.V
    await r.servizio('script.turn_on', {'variables': {'senza_avvisi': Modello(M.m0781)}}, {'entity_id': [c.N('script.vmc_master_aggiorna_elenco_entita_media_player')]}, alias="Riesegue lo script; senza avvisi se l'elenco l'ha cambiato la corsa dello script partita aprendo la finestra Opzioni (opzioni cambiate, con il contesto di una delle ultime 9 corse della finestra, memorizzato prima di lanciare gli script): così anche il rilancio resta senza avvisi, e avvisa quando l'elenco l'ha cambiato un'altra corsa (per esempio Invio Notifica acceso dal Profilo Inizializzazione) [10.3.7]")


async def s1107(r):
    # automazione Automazione VMC Master > 2 choose 160
    c, V = r.c, r.V
    await r.servizio('persistent_notification.dismiss', {'notification_id': c.N('vmc_master_aggiorna_entita_media_player')})


async def s1108(r):
    # automazione Automazione VMC Master > 2 choose 161
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_per_ogni(s1109, [c.N('vmc_master_aggiorna_entita_temperatura_esterna'), c.N('vmc_master_aggiorna_entita_temperatura_interna'), c.N('vmc_master_aggiorna_entita_umidita_esterna'), c.N('vmc_master_aggiorna_entita_umidita_interna'), c.N('vmc_master_aggiorna_entita_co2_interna'), c.N('vmc_master_aggiorna_entita_dispositivo_notifica'), c.N('vmc_master_entita_non_disponibile_temperatura_esterna'), c.N('vmc_master_entita_non_disponibile_temperatura_interna'), c.N('vmc_master_entita_non_disponibile_umidita_esterna'), c.N('vmc_master_entita_non_disponibile_umidita_interna'), c.N('vmc_master_entita_non_disponibile_co2_interna'), c.N('vmc_master_entita_non_disponibile_dispositivo_notifica')])


async def s1109(r):
    # automazione Automazione VMC Master > 2 choose 161 > 0 repeat
    c, V = r.c, r.V
    await r.servizio('persistent_notification.dismiss', {'notification_id': Modello(M.m0782)})


async def s1110(r):
    # automazione Automazione VMC Master > 2 choose 162
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_scelta_sensori')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0783)}, alias="Chiude le altre finestre solo se sono state aperte prima di questa [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s1111(r):
    # automazione Automazione VMC Master > 2 choose 163
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_scelta_sensori')]})


async def s1112(r):
    # automazione Automazione VMC Master > 2 choose 164
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_elementi_chimici')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0784)}, alias="Chiude le altre finestre solo se sono state aperte prima di questa [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s1113(r):
    # automazione Automazione VMC Master > 2 choose 165
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_elementi_chimici')]})


async def s1114(r):
    # automazione Automazione VMC Master > 2 choose 166
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzione_finestra_audio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0785)}, alias="Chiude le altre finestre solo se sono state aperte prima di questa [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s1115(r):
    # automazione Automazione VMC Master > 2 choose 167
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzione_finestra_audio')]})


async def s1116(r):
    # automazione Automazione VMC Master > 2 choose 168
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0786)}, alias="Chiude le altre finestre solo se sono state aperte prima di questa [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s1117(r):
    # automazione Automazione VMC Master > 2 choose 169
    c, V = r.c, r.V
    await r.servizio('persistent_notification.create', {'notification_id': c.N('vmc_master_entita_non_disponibile_temperatura_esterna'), 'title': Modello(M.m0787), 'message': Modello(M.m0788)})


async def s1118(r):
    # automazione Automazione VMC Master > 2 choose 170
    c, V = r.c, r.V
    await r.servizio('persistent_notification.create', {'notification_id': c.N('vmc_master_entita_non_disponibile_temperatura_interna'), 'title': Modello(M.m0787), 'message': Modello(M.m0789)})


async def s1119(r):
    # automazione Automazione VMC Master > 2 choose 171
    c, V = r.c, r.V
    await r.servizio('persistent_notification.create', {'notification_id': c.N('vmc_master_entita_non_disponibile_umidita_esterna'), 'title': Modello(M.m0787), 'message': Modello(M.m0790)})


async def s1120(r):
    # automazione Automazione VMC Master > 2 choose 172
    c, V = r.c, r.V
    await r.servizio('persistent_notification.create', {'notification_id': c.N('vmc_master_entita_non_disponibile_umidita_interna'), 'title': Modello(M.m0787), 'message': Modello(M.m0791)})


async def s1121(r):
    # automazione Automazione VMC Master > 2 choose 173
    c, V = r.c, r.V
    await r.servizio('persistent_notification.create', {'notification_id': c.N('vmc_master_entita_non_disponibile_co2_interna'), 'title': Modello(M.m0787), 'message': Modello(M.m0792)})


async def s1122(r):
    # automazione Automazione VMC Master > 2 choose 174
    c, V = r.c, r.V
    await r.servizio('persistent_notification.create', {'notification_id': c.N('vmc_master_entita_non_disponibile_dispositivo_notifica'), 'title': Modello(M.m0787), 'message': Modello(M.m0793)})


async def s1123(r):
    # automazione Automazione VMC Master > 2 choose 175
    c, V = r.c, r.V
    await r.servizio('persistent_notification.create', {'notification_id': c.N('vmc_master_verifica_filtro'), 'title': Modello(M.m0787), 'message': Modello(M.m0794)})


async def s1124(r):
    # automazione Automazione VMC Master > 2 choose 176
    c, V = r.c, r.V
    await r.servizio('script.turn_on', {}, {'entity_id': [c.N('script.vmc_master_notifica_cambio_filtro')]})


async def s1125(r):
    # automazione Automazione VMC Master > 2 choose 177
    c, V = r.c, r.V
    await r.servizio('script.turn_on', {}, {'entity_id': [c.N('script.vmc_master_notifica_velocita_0')]})


async def s1126(r):
    # automazione Automazione VMC Master > 2 choose 178
    c, V = r.c, r.V
    await r.servizio('script.turn_on', {}, {'entity_id': [c.N('script.vmc_master_notifica_velocita_diversa_da_0')]})


async def s1127(r):
    # automazione Automazione VMC Master > 2 choose 179
    c, V = r.c, r.V
    await r.servizio('script.turn_on', {}, {'entity_id': [c.N('script.vmc_master_notifica_errore_temp_esterna')]})


async def s1128(r):
    # automazione Automazione VMC Master > 2 choose 180
    c, V = r.c, r.V
    await r.servizio('script.turn_on', {}, {'entity_id': [c.N('script.vmc_master_notifica_errore_temp_interna')]})


async def s1129(r):
    # automazione Automazione VMC Master > 2 choose 181
    c, V = r.c, r.V
    await r.servizio('script.turn_on', {}, {'entity_id': [c.N('script.vmc_master_notifica_errore_umidita_esterna')]})


async def s1130(r):
    # automazione Automazione VMC Master > 2 choose 182
    c, V = r.c, r.V
    await r.servizio('script.turn_on', {}, {'entity_id': [c.N('script.vmc_master_notifica_errore_umidita_interna')]})


async def s1131(r):
    # automazione Automazione VMC Master > 2 choose 183
    c, V = r.c, r.V
    await r.servizio('script.turn_on', {}, {'entity_id': [c.N('script.vmc_master_notifica_errore_co2_interna')]})


async def s1132(r):
    # automazione Automazione VMC Master > 2 choose 184
    c, V = r.c, r.V
    await r.servizio('script.turn_on', {}, {'entity_id': [c.N('script.vmc_master_upgrade_sensors')]}, alias='Avvia Agg. Sensori senza attenderne la fine (79 s), così le allerte e il Black-Out non restano in coda')


async def s1133(r):
    # automazione Automazione VMC Master > 2 choose 185
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia')]})
    r.verifica()
    if r.prova((k0649, )):
        await r.sotto(s1134)
    else:
        await r.sotto(s1155)


async def s1134(r):
    # automazione Automazione VMC Master > 2 choose 185 > 1 then
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0639, )):
        await r.sotto(s1135)
    elif r.prova((k0640, )):
        await r.sotto(s1137)
    elif r.prova((k0641, )):
        await r.sotto(s1139)
    elif r.prova((k0642, )):
        await r.sotto(s1141)
    elif r.prova((k0643, )):
        await r.sotto(s1143)
    elif r.prova((k0644, )):
        await r.sotto(s1145)
    elif r.prova((k0645, )):
        await r.sotto(s1147)
    elif r.prova((k0646, )):
        await r.sotto(s1149)
    elif r.prova((k0647, )):
        await r.sotto(s1151)
    elif r.prova((k0648, )):
        await r.sotto(s1153)


async def s1135(r):
    # automazione Automazione VMC Master > 2 choose 185 > 1 then > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_velocita_1'), c.N('input_boolean.vmc_master_spia_umidita_velocita_2'), c.N('input_boolean.vmc_master_spia_umidita_velocita_3'), c.N('input_boolean.vmc_master_spia_umidita_velocita_4'), c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna'), c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1136, (k0318, ))


async def s1136(r):
    # automazione Automazione VMC Master > 2 choose 185 > 1 then > 0 choose 0 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'))
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (lo 0 non ancora aggiornato non va preso per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=4, microseconds=0))


async def s1137(r):
    # automazione Automazione VMC Master > 2 choose 185 > 1 then > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_velocita_1'), c.N('input_boolean.vmc_master_spia_umidita_velocita_2'), c.N('input_boolean.vmc_master_spia_umidita_velocita_3'), c.N('input_boolean.vmc_master_spia_umidita_velocita_4'), c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna'), c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1138, (k0315, ))


async def s1138(r):
    # automazione Automazione VMC Master > 2 choose 185 > 1 then > 0 choose 1 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (lo 0 non ancora aggiornato non va preso per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=4, microseconds=0))


async def s1139(r):
    # automazione Automazione VMC Master > 2 choose 185 > 1 then > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_velocita_1'), c.N('input_boolean.vmc_master_spia_umidita_velocita_2'), c.N('input_boolean.vmc_master_spia_umidita_velocita_3'), c.N('input_boolean.vmc_master_spia_umidita_velocita_4'), c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna'), c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1140, (k0318, ))


async def s1140(r):
    # automazione Automazione VMC Master > 2 choose 185 > 1 then > 0 choose 2 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (lo 0 non ancora aggiornato non va preso per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=4, microseconds=0))


async def s1141(r):
    # automazione Automazione VMC Master > 2 choose 185 > 1 then > 0 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_velocita_1'), c.N('input_boolean.vmc_master_spia_umidita_velocita_2'), c.N('input_boolean.vmc_master_spia_umidita_velocita_3'), c.N('input_boolean.vmc_master_spia_umidita_velocita_4'), c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna'), c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1142, (k0320, ))


async def s1142(r):
    # automazione Automazione VMC Master > 2 choose 185 > 1 then > 0 choose 3 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (lo 0 non ancora aggiornato non va preso per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=4, microseconds=0))


async def s1143(r):
    # automazione Automazione VMC Master > 2 choose 185 > 1 then > 0 choose 4
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_velocita_1'), c.N('input_boolean.vmc_master_spia_umidita_velocita_2'), c.N('input_boolean.vmc_master_spia_umidita_velocita_3'), c.N('input_boolean.vmc_master_spia_umidita_velocita_4'), c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna'), c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1144, (k0322, ))


async def s1144(r):
    # automazione Automazione VMC Master > 2 choose 185 > 1 then > 0 choose 4 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (lo 0 non ancora aggiornato non va preso per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=4, microseconds=0))


async def s1145(r):
    # automazione Automazione VMC Master > 2 choose 185 > 1 then > 0 choose 5
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_velocita_1'), c.N('input_boolean.vmc_master_spia_umidita_velocita_2'), c.N('input_boolean.vmc_master_spia_umidita_velocita_3'), c.N('input_boolean.vmc_master_spia_umidita_velocita_4'), c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna'), c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1146, (k0324, ))


async def s1146(r):
    # automazione Automazione VMC Master > 2 choose 185 > 1 then > 0 choose 5 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (lo 0 non ancora aggiornato non va preso per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=4, microseconds=0))


async def s1147(r):
    # automazione Automazione VMC Master > 2 choose 185 > 1 then > 0 choose 6
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_velocita_1'), c.N('input_boolean.vmc_master_spia_umidita_velocita_2'), c.N('input_boolean.vmc_master_spia_umidita_velocita_3'), c.N('input_boolean.vmc_master_spia_umidita_velocita_4'), c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna'), c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1148, (k0326, ))


async def s1148(r):
    # automazione Automazione VMC Master > 2 choose 185 > 1 then > 0 choose 6 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (lo 0 non ancora aggiornato non va preso per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=4, microseconds=0))


async def s1149(r):
    # automazione Automazione VMC Master > 2 choose 185 > 1 then > 0 choose 7
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_velocita_1'), c.N('input_boolean.vmc_master_spia_umidita_velocita_2'), c.N('input_boolean.vmc_master_spia_umidita_velocita_3'), c.N('input_boolean.vmc_master_spia_umidita_velocita_4'), c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna'), c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1150, (k0328, ))


async def s1150(r):
    # automazione Automazione VMC Master > 2 choose 185 > 1 then > 0 choose 7 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (lo 0 non ancora aggiornato non va preso per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=4, microseconds=0))


async def s1151(r):
    # automazione Automazione VMC Master > 2 choose 185 > 1 then > 0 choose 8
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_velocita_1'), c.N('input_boolean.vmc_master_spia_umidita_velocita_2'), c.N('input_boolean.vmc_master_spia_umidita_velocita_3'), c.N('input_boolean.vmc_master_spia_umidita_velocita_4'), c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna'), c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1152, (k0318, ))


async def s1152(r):
    # automazione Automazione VMC Master > 2 choose 185 > 1 then > 0 choose 8 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (lo 0 non ancora aggiornato non va preso per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=4, microseconds=0))


async def s1153(r):
    # automazione Automazione VMC Master > 2 choose 185 > 1 then > 0 choose 9
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_velocita_1'), c.N('input_boolean.vmc_master_spia_umidita_velocita_2'), c.N('input_boolean.vmc_master_spia_umidita_velocita_3'), c.N('input_boolean.vmc_master_spia_umidita_velocita_4'), c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna'), c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1154, (k0330, ))


async def s1154(r):
    # automazione Automazione VMC Master > 2 choose 185 > 1 then > 0 choose 9 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (lo 0 non ancora aggiornato non va preso per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=4, microseconds=0))


async def s1155(r):
    # automazione Automazione VMC Master > 2 choose 185 > 1 else
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0650, )):
        await r.sotto(s1156)
    elif r.prova((k0651, )):
        await r.sotto(s1158)
    elif r.prova((k0652, )):
        await r.sotto(s1160)
    elif r.prova((k0653, )):
        await r.sotto(s1162)
    elif r.prova((k0654, )):
        await r.sotto(s1164)
    elif r.prova((k0655, )):
        await r.sotto(s1166)
    elif r.prova((k0656, )):
        await r.sotto(s1168)


async def s1156(r):
    # automazione Automazione VMC Master > 2 choose 185 > 1 else > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_1')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_velocita_2'), c.N('input_boolean.vmc_master_spia_umidita_velocita_3'), c.N('input_boolean.vmc_master_spia_umidita_velocita_4'), c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna'), c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1157, (k0318, ))


async def s1157(r):
    # automazione Automazione VMC Master > 2 choose 185 > 1 else > 0 choose 0 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=4, microseconds=0))


async def s1158(r):
    # automazione Automazione VMC Master > 2 choose 185 > 1 else > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_2')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_velocita_1'), c.N('input_boolean.vmc_master_spia_umidita_velocita_3'), c.N('input_boolean.vmc_master_spia_umidita_velocita_4'), c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna'), c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1159, (k0320, ))


async def s1159(r):
    # automazione Automazione VMC Master > 2 choose 185 > 1 else > 0 choose 1 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=4, microseconds=0))


async def s1160(r):
    # automazione Automazione VMC Master > 2 choose 185 > 1 else > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_3')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_velocita_1'), c.N('input_boolean.vmc_master_spia_umidita_velocita_2'), c.N('input_boolean.vmc_master_spia_umidita_velocita_4'), c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna'), c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1161, (k0322, ))


async def s1161(r):
    # automazione Automazione VMC Master > 2 choose 185 > 1 else > 0 choose 2 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=4, microseconds=0))


async def s1162(r):
    # automazione Automazione VMC Master > 2 choose 185 > 1 else > 0 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_4')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_velocita_1'), c.N('input_boolean.vmc_master_spia_umidita_velocita_2'), c.N('input_boolean.vmc_master_spia_umidita_velocita_3'), c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna'), c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1163, (k0324, ))


async def s1163(r):
    # automazione Automazione VMC Master > 2 choose 185 > 1 else > 0 choose 3 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=4, microseconds=0))


async def s1164(r):
    # automazione Automazione VMC Master > 2 choose 185 > 1 else > 0 choose 4
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_velocita_1'), c.N('input_boolean.vmc_master_spia_umidita_velocita_2'), c.N('input_boolean.vmc_master_spia_umidita_velocita_3'), c.N('input_boolean.vmc_master_spia_umidita_velocita_4'), c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1165, (k0326, ))


async def s1165(r):
    # automazione Automazione VMC Master > 2 choose 185 > 1 else > 0 choose 4 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=4, microseconds=0))


async def s1166(r):
    # automazione Automazione VMC Master > 2 choose 185 > 1 else > 0 choose 5
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_velocita_1'), c.N('input_boolean.vmc_master_spia_umidita_velocita_2'), c.N('input_boolean.vmc_master_spia_umidita_velocita_3'), c.N('input_boolean.vmc_master_spia_umidita_velocita_4'), c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna'), c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1167, (k0328, ))


async def s1167(r):
    # automazione Automazione VMC Master > 2 choose 185 > 1 else > 0 choose 5 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=4, microseconds=0))


async def s1168(r):
    # automazione Automazione VMC Master > 2 choose 185 > 1 else > 0 choose 6
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_velocita_1'), c.N('input_boolean.vmc_master_spia_umidita_velocita_2'), c.N('input_boolean.vmc_master_spia_umidita_velocita_3'), c.N('input_boolean.vmc_master_spia_umidita_velocita_4'), c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna'), c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1169, (k0330, ))


async def s1169(r):
    # automazione Automazione VMC Master > 2 choose 185 > 1 else > 0 choose 6 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=4, microseconds=0))


async def s1170(r):
    # automazione Automazione VMC Master > 2 choose 186
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia'), c.N('input_boolean.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_velocita_1'), c.N('input_boolean.vmc_master_spia_umidita_velocita_2'), c.N('input_boolean.vmc_master_spia_umidita_velocita_3'), c.N('input_boolean.vmc_master_spia_umidita_velocita_4'), c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna'), c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')]}, alias="Fine Umidità -> spegne la Spia Umidità e le memorie di velocità dell'Umidità")
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1171, (k0318, ))
    r.verifica()
    if r.prova((k0658, )):
        await r.sotto(s1172)


async def s1171(r):
    # automazione Automazione VMC Master > 2 choose 186 > 2 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')]}, alias='Inquinanti come partiti da Velocità 0 -> memoria Partenza e Ritorno a Velocità 0')
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias="Spegne le memorie Inquinanti della velocità alzata dall'Umidità")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1172(r):
    # automazione Automazione VMC Master > 2 choose 186 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s1173(r):
    # automazione Automazione VMC Master > 2 choose 187
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia')]})
    r.verifica()
    if r.prova((k0663, )):
        await r.sotto(s1174)
    elif r.prova((k0665, )):
        await r.sotto(s1179)
    elif r.prova((k0668, )):
        await r.sotto(s1183)
    elif r.prova((k0671, )):
        await r.sotto(s1187)
    elif r.prova((k0674, )):
        await r.sotto(s1191)
    elif r.prova((k0677, )):
        await r.sotto(s1195)
    elif r.prova((k0681, )):
        await r.sotto(s1199)
    elif r.prova((k0684, )):
        await r.sotto(s1205)


async def s1174(r):
    # automazione Automazione VMC Master > 2 choose 187 > 1 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0660, )):
        await r.sotto(s1175)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_velocita_1'), c.N('input_boolean.vmc_master_spia_umidita_velocita_2'), c.N('input_boolean.vmc_master_spia_umidita_velocita_3'), c.N('input_boolean.vmc_master_spia_umidita_velocita_4'), c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna'), c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0661, )):
        await r.sotto(s1176)
    r.verifica()
    await r.ripeti_finche(s1177, (k0315, ))
    r.verifica()
    if r.prova((k0662, )):
        await r.sotto(s1178)


async def s1175(r):
    # automazione Automazione VMC Master > 2 choose 187 > 1 choose 0 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s1176(r):
    # automazione Automazione VMC Master > 2 choose 187 > 1 choose 0 > 3 then
    c, V = r.c, r.V
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta Umidità mantenuta")


async def s1177(r):
    # automazione Automazione VMC Master > 2 choose 187 > 1 choose 0 > 4 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=4, microseconds=0))


async def s1178(r):
    # automazione Automazione VMC Master > 2 choose 187 > 1 choose 0 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s1179(r):
    # automazione Automazione VMC Master > 2 choose 187 > 1 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_velocita_1'), c.N('input_boolean.vmc_master_spia_umidita_velocita_2'), c.N('input_boolean.vmc_master_spia_umidita_velocita_3'), c.N('input_boolean.vmc_master_spia_umidita_velocita_4'), c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna'), c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0664, )):
        await r.sotto(s1180)
    r.verifica()
    await r.ripeti_finche(s1181, (k0318, ))
    r.verifica()
    if r.prova((k0658, )):
        await r.sotto(s1182)


async def s1180(r):
    # automazione Automazione VMC Master > 2 choose 187 > 1 choose 1 > 2 then
    c, V = r.c, r.V
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta Umidità mantenuta")


async def s1181(r):
    # automazione Automazione VMC Master > 2 choose 187 > 1 choose 1 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=4, microseconds=0))


async def s1182(r):
    # automazione Automazione VMC Master > 2 choose 187 > 1 choose 1 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s1183(r):
    # automazione Automazione VMC Master > 2 choose 187 > 1 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_velocita_1'), c.N('input_boolean.vmc_master_spia_umidita_velocita_2'), c.N('input_boolean.vmc_master_spia_umidita_velocita_3'), c.N('input_boolean.vmc_master_spia_umidita_velocita_4'), c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna'), c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0666, )):
        await r.sotto(s1184)
    r.verifica()
    await r.ripeti_finche(s1185, (k0320, ))
    r.verifica()
    if r.prova((k0667, )):
        await r.sotto(s1186)


async def s1184(r):
    # automazione Automazione VMC Master > 2 choose 187 > 1 choose 2 > 2 then
    c, V = r.c, r.V
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta Umidità mantenuta")


async def s1185(r):
    # automazione Automazione VMC Master > 2 choose 187 > 1 choose 2 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=4, microseconds=0))


async def s1186(r):
    # automazione Automazione VMC Master > 2 choose 187 > 1 choose 2 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_2')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s1187(r):
    # automazione Automazione VMC Master > 2 choose 187 > 1 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_velocita_1'), c.N('input_boolean.vmc_master_spia_umidita_velocita_2'), c.N('input_boolean.vmc_master_spia_umidita_velocita_3'), c.N('input_boolean.vmc_master_spia_umidita_velocita_4'), c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna'), c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0669, )):
        await r.sotto(s1188)
    r.verifica()
    await r.ripeti_finche(s1189, (k0322, ))
    r.verifica()
    if r.prova((k0670, )):
        await r.sotto(s1190)


async def s1188(r):
    # automazione Automazione VMC Master > 2 choose 187 > 1 choose 3 > 2 then
    c, V = r.c, r.V
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta Umidità mantenuta")


async def s1189(r):
    # automazione Automazione VMC Master > 2 choose 187 > 1 choose 3 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=4, microseconds=0))


async def s1190(r):
    # automazione Automazione VMC Master > 2 choose 187 > 1 choose 3 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_3')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s1191(r):
    # automazione Automazione VMC Master > 2 choose 187 > 1 choose 4
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_velocita_1'), c.N('input_boolean.vmc_master_spia_umidita_velocita_2'), c.N('input_boolean.vmc_master_spia_umidita_velocita_3'), c.N('input_boolean.vmc_master_spia_umidita_velocita_4'), c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna'), c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0672, )):
        await r.sotto(s1192)
    r.verifica()
    await r.ripeti_finche(s1193, (k0324, ))
    r.verifica()
    if r.prova((k0673, )):
        await r.sotto(s1194)


async def s1192(r):
    # automazione Automazione VMC Master > 2 choose 187 > 1 choose 4 > 2 then
    c, V = r.c, r.V
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta Umidità mantenuta")


async def s1193(r):
    # automazione Automazione VMC Master > 2 choose 187 > 1 choose 4 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=4, microseconds=0))


async def s1194(r):
    # automazione Automazione VMC Master > 2 choose 187 > 1 choose 4 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s1195(r):
    # automazione Automazione VMC Master > 2 choose 187 > 1 choose 5
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_velocita_1'), c.N('input_boolean.vmc_master_spia_umidita_velocita_2'), c.N('input_boolean.vmc_master_spia_umidita_velocita_3'), c.N('input_boolean.vmc_master_spia_umidita_velocita_4'), c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna'), c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0675, )):
        await r.sotto(s1196)
    r.verifica()
    await r.ripeti_finche(s1197, (k0326, ))
    r.verifica()
    if r.prova((k0676, )):
        await r.sotto(s1198)


async def s1196(r):
    # automazione Automazione VMC Master > 2 choose 187 > 1 choose 5 > 2 then
    c, V = r.c, r.V
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta Umidità mantenuta")


async def s1197(r):
    # automazione Automazione VMC Master > 2 choose 187 > 1 choose 5 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=4, microseconds=0))


async def s1198(r):
    # automazione Automazione VMC Master > 2 choose 187 > 1 choose 5 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_notturna')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s1199(r):
    # automazione Automazione VMC Master > 2 choose 187 > 1 choose 6
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_velocita_1'), c.N('input_boolean.vmc_master_spia_umidita_velocita_2'), c.N('input_boolean.vmc_master_spia_umidita_velocita_3'), c.N('input_boolean.vmc_master_spia_umidita_velocita_4'), c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling'), c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0678, )):
        await r.sotto(s1200)
    r.verifica()
    await r.ripeti_finche(s1201, (k0679, ))
    r.variabili({'velocita_fine_allerta': Modello(M.m0523)}, alias='Velocità di fine allerta (per il ripristino dopo un Black-Out)')
    r.verifica()
    if r.prova((k0680, )):
        await r.sotto(s1204)


async def s1200(r):
    # automazione Automazione VMC Master > 2 choose 187 > 1 choose 6 > 2 then
    c, V = r.c, r.V
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta Umidità mantenuta")


async def s1201(r):
    # automazione Automazione VMC Master > 2 choose 187 > 1 choose 6 > 3 repeat
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0230, )):
        await r.sotto(s1202)
    else:
        await r.sotto(s1203)
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=4, microseconds=0))


async def s1202(r):
    # automazione Automazione VMC Master > 2 choose 187 > 1 choose 6 > 3 repeat > 0 then
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})


async def s1203(r):
    # automazione Automazione VMC Master > 2 choose 187 > 1 choose 6 > 3 repeat > 0 else
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})


async def s1204(r):
    # automazione Automazione VMC Master > 2 choose 187 > 1 choose 6 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': Modello(M.m0524)})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0525)})


async def s1205(r):
    # automazione Automazione VMC Master > 2 choose 187 > 1 choose 7
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_velocita_1'), c.N('input_boolean.vmc_master_spia_umidita_velocita_2'), c.N('input_boolean.vmc_master_spia_umidita_velocita_3'), c.N('input_boolean.vmc_master_spia_umidita_velocita_4'), c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling'), c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna'), c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0682, )):
        await r.sotto(s1206)
    r.verifica()
    await r.ripeti_finche(s1207, (k0330, ))
    r.verifica()
    if r.prova((k0683, )):
        await r.sotto(s1208)


async def s1206(r):
    # automazione Automazione VMC Master > 2 choose 187 > 1 choose 7 > 2 then
    c, V = r.c, r.V
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta Umidità mantenuta")


async def s1207(r):
    # automazione Automazione VMC Master > 2 choose 187 > 1 choose 7 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=4, microseconds=0))


async def s1208(r):
    # automazione Automazione VMC Master > 2 choose 187 > 1 choose 7 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s1209(r):
    # automazione Automazione VMC Master > 2 choose 188
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0687, )):
        await r.sotto(s1210)
    else:
        await r.sotto(s1212)


async def s1210(r):
    # automazione Automazione VMC Master > 2 choose 188 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0')]}, alias="La Velocità 0 non è più mantenuta (la VMC riparte con la velocità dell'Umidità)")
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370), 'free_con_allerte': Modello(M.m0558), 'vel_avvio': Modello(M.m0559), 'comando_avvio': Modello(M.m0840)}, alias="Velocità di avvio come nell'opzione 175 (programmata; Velocità 1 se è programmata Free Cool./Heat. con allerte Free); una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, con cui l'Umidità riporta comunque la VMC alla velocità di avvio [Foglio Logiche A21, A27]")
    r.verifica()
    await r.ripeti_finche(s1211, (k0686, ))


async def s1211(r):
    # automazione Automazione VMC Master > 2 choose 188 > 0 then > 2 repeat
    c, V = r.c, r.V
    await r.servizio(Modello(M.m0841), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=4, microseconds=0))


async def s1212(r):
    # automazione Automazione VMC Master > 2 choose 188 > 0 else
    c, V = r.c, r.V
    if not r.passo_condizione(k0688, "Solo con uno stato precedente valido, cioè Velocità 0 scelta dall'utente - con la lettura appena tornata disponibile (stato precedente OFF-Line o Non disponibile) nessuna memoria cambiata (B4-4); vale anche a Umidità finita con la Spia Umidità ancora accesa, per esempio la Velocità 0 scelta dall'utente durante gli Inquinanti o il Δ Temp. e ripristinata alla loro fine (la Velocità 0 resta)"):
        return
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_1'), c.N('input_boolean.vmc_master_spia_umidita_velocita_2'), c.N('input_boolean.vmc_master_spia_umidita_velocita_3'), c.N('input_boolean.vmc_master_spia_umidita_velocita_4'), c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna'), c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1213, (k0315, ))


async def s1213(r):
    # automazione Automazione VMC Master > 2 choose 188 > 0 else > 4 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=4, microseconds=0))


async def s1214(r):
    # automazione Automazione VMC Master > 2 choose 189
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0690, )):
        await r.sotto(s1215)
    elif r.prova((k0691, )):
        await r.sotto(s1217)
    elif r.prova((k0692, )):
        await r.sotto(s1219)


async def s1215(r):
    # automazione Automazione VMC Master > 2 choose 189 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_velocita_1'), c.N('input_boolean.vmc_master_spia_umidita_velocita_2'), c.N('input_boolean.vmc_master_spia_umidita_velocita_3'), c.N('input_boolean.vmc_master_spia_umidita_velocita_4'), c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna'), c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1216, (k0318, ))


async def s1216(r):
    # automazione Automazione VMC Master > 2 choose 189 > 0 choose 0 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=4, microseconds=0))


async def s1217(r):
    # automazione Automazione VMC Master > 2 choose 189 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_1')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_velocita_2'), c.N('input_boolean.vmc_master_spia_umidita_velocita_3'), c.N('input_boolean.vmc_master_spia_umidita_velocita_4'), c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna'), c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1218, (k0318, ))


async def s1218(r):
    # automazione Automazione VMC Master > 2 choose 189 > 0 choose 1 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=4, microseconds=0))


async def s1219(r):
    # automazione Automazione VMC Master > 2 choose 189 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_velocita_1'), c.N('input_boolean.vmc_master_spia_umidita_velocita_2'), c.N('input_boolean.vmc_master_spia_umidita_velocita_3'), c.N('input_boolean.vmc_master_spia_umidita_velocita_4'), c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna'), c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')]})


async def s1220(r):
    # automazione Automazione VMC Master > 2 choose 190
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0691, )):
        await r.sotto(s1221)
    else:
        await r.sotto(s1223)


async def s1221(r):
    # automazione Automazione VMC Master > 2 choose 190 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_2')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_velocita_1'), c.N('input_boolean.vmc_master_spia_umidita_velocita_3'), c.N('input_boolean.vmc_master_spia_umidita_velocita_4'), c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna'), c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1222, (k0320, ))


async def s1222(r):
    # automazione Automazione VMC Master > 2 choose 190 > 0 then > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=4, microseconds=0))


async def s1223(r):
    # automazione Automazione VMC Master > 2 choose 190 > 0 else
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_velocita_1'), c.N('input_boolean.vmc_master_spia_umidita_velocita_2'), c.N('input_boolean.vmc_master_spia_umidita_velocita_3'), c.N('input_boolean.vmc_master_spia_umidita_velocita_4'), c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna'), c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')]})


async def s1224(r):
    # automazione Automazione VMC Master > 2 choose 191
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0691, )):
        await r.sotto(s1225)
    else:
        await r.sotto(s1227)


async def s1225(r):
    # automazione Automazione VMC Master > 2 choose 191 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_3')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_velocita_1'), c.N('input_boolean.vmc_master_spia_umidita_velocita_2'), c.N('input_boolean.vmc_master_spia_umidita_velocita_4'), c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna'), c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1226, (k0322, ))


async def s1226(r):
    # automazione Automazione VMC Master > 2 choose 191 > 0 then > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=4, microseconds=0))


async def s1227(r):
    # automazione Automazione VMC Master > 2 choose 191 > 0 else
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_velocita_1'), c.N('input_boolean.vmc_master_spia_umidita_velocita_2'), c.N('input_boolean.vmc_master_spia_umidita_velocita_3'), c.N('input_boolean.vmc_master_spia_umidita_velocita_4'), c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna'), c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')]})


async def s1228(r):
    # automazione Automazione VMC Master > 2 choose 192
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0691, )):
        await r.sotto(s1229)
    else:
        await r.sotto(s1231)


async def s1229(r):
    # automazione Automazione VMC Master > 2 choose 192 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_4')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_velocita_1'), c.N('input_boolean.vmc_master_spia_umidita_velocita_2'), c.N('input_boolean.vmc_master_spia_umidita_velocita_3'), c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna'), c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1230, (k0324, ))


async def s1230(r):
    # automazione Automazione VMC Master > 2 choose 192 > 0 then > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=4, microseconds=0))


async def s1231(r):
    # automazione Automazione VMC Master > 2 choose 192 > 0 else
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_velocita_1'), c.N('input_boolean.vmc_master_spia_umidita_velocita_2'), c.N('input_boolean.vmc_master_spia_umidita_velocita_3'), c.N('input_boolean.vmc_master_spia_umidita_velocita_4'), c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna'), c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')]})


async def s1232(r):
    # automazione Automazione VMC Master > 2 choose 193
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0691, )):
        await r.sotto(s1233)
    else:
        await r.sotto(s1235)


async def s1233(r):
    # automazione Automazione VMC Master > 2 choose 193 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_velocita_1'), c.N('input_boolean.vmc_master_spia_umidita_velocita_2'), c.N('input_boolean.vmc_master_spia_umidita_velocita_3'), c.N('input_boolean.vmc_master_spia_umidita_velocita_4'), c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1234, (k0326, ))


async def s1234(r):
    # automazione Automazione VMC Master > 2 choose 193 > 0 then > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=4, microseconds=0))


async def s1235(r):
    # automazione Automazione VMC Master > 2 choose 193 > 0 else
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_velocita_1'), c.N('input_boolean.vmc_master_spia_umidita_velocita_2'), c.N('input_boolean.vmc_master_spia_umidita_velocita_3'), c.N('input_boolean.vmc_master_spia_umidita_velocita_4'), c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna'), c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')]})


async def s1236(r):
    # automazione Automazione VMC Master > 2 choose 194
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0691, )):
        await r.sotto(s1237)
    else:
        await r.sotto(s1239)


async def s1237(r):
    # automazione Automazione VMC Master > 2 choose 194 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_velocita_1'), c.N('input_boolean.vmc_master_spia_umidita_velocita_2'), c.N('input_boolean.vmc_master_spia_umidita_velocita_3'), c.N('input_boolean.vmc_master_spia_umidita_velocita_4'), c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna'), c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1238, (k0330, ))


async def s1238(r):
    # automazione Automazione VMC Master > 2 choose 194 > 0 then > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=4, microseconds=0))


async def s1239(r):
    # automazione Automazione VMC Master > 2 choose 194 > 0 else
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_velocita_1'), c.N('input_boolean.vmc_master_spia_umidita_velocita_2'), c.N('input_boolean.vmc_master_spia_umidita_velocita_3'), c.N('input_boolean.vmc_master_spia_umidita_velocita_4'), c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna'), c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')]})


async def s1240(r):
    # automazione Automazione VMC Master > 2 choose 195
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0699, )):
        await r.sotto(s1241)
    else:
        await r.sotto(s1242)


async def s1241(r):
    # automazione Automazione VMC Master > 2 choose 195 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_velocita_1'), c.N('input_boolean.vmc_master_spia_umidita_velocita_2'), c.N('input_boolean.vmc_master_spia_umidita_velocita_3'), c.N('input_boolean.vmc_master_spia_umidita_velocita_4'), c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna'), c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')]})


async def s1242(r):
    # automazione Automazione VMC Master > 2 choose 195 > 0 else
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_velocita_1'), c.N('input_boolean.vmc_master_spia_umidita_velocita_2'), c.N('input_boolean.vmc_master_spia_umidita_velocita_3'), c.N('input_boolean.vmc_master_spia_umidita_velocita_4'), c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna'), c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1243, (k0328, ))


async def s1243(r):
    # automazione Automazione VMC Master > 2 choose 195 > 0 else > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=4, microseconds=0))


async def s1244(r):
    # automazione Automazione VMC Master > 2 choose 196
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0701, )):
        await r.sotto(s1245)
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia')]}, alias='Attivazione Spia Δ Temp. > 23 [°C]')
    r.verifica()
    if r.prova((k0705, )):
        await r.sotto(s1246)
    elif r.prova((k0711, )):
        await r.sotto(s1251)
    elif r.prova((k0716, )):
        await r.sotto(s1256)
    elif r.prova((k0721, )):
        await r.sotto(s1260)
    elif r.prova((k0726, )):
        await r.sotto(s1264)
    elif r.prova((k0731, )):
        await r.sotto(s1268)
    elif r.prova((k0736, )):
        await r.sotto(s1272)
    elif r.prova((k0741, )):
        await r.sotto(s1276)


async def s1245(r):
    # automazione Automazione VMC Master > 2 choose 196 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})


async def s1246(r):
    # automazione Automazione VMC Master > 2 choose 196 > 2 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0702, )):
        await r.sotto(s1247)
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 1) [Foglio Logiche D6, A27]")
    r.verifica()
    await r.ripeti_finche(s1248, (k0464, ))
    r.verifica()
    if r.prova((k0465, )):
        await r.sotto(s1249)
    else:
        await r.sotto(s1250)


async def s1247(r):
    # automazione Automazione VMC Master > 2 choose 196 > 2 choose 0 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s1248(r):
    # automazione Automazione VMC Master > 2 choose 196 > 2 choose 0 > 4 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1249(r):
    # automazione Automazione VMC Master > 2 choose 196 > 2 choose 0 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0470)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1250(r):
    # automazione Automazione VMC Master > 2 choose 196 > 2 choose 0 > 5 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1251(r):
    # automazione Automazione VMC Master > 2 choose 196 > 2 choose 1
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0706, )):
        await r.sotto(s1252)
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 1) [Foglio Logiche D6, A27]")
    r.verifica()
    await r.ripeti_finche(s1253, (k0707, ))
    r.verifica()
    if r.prova((k0708, )):
        await r.sotto(s1254)
    else:
        await r.sotto(s1255)


async def s1252(r):
    # automazione Automazione VMC Master > 2 choose 196 > 2 choose 1 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})


async def s1253(r):
    # automazione Automazione VMC Master > 2 choose 196 > 2 choose 1 > 2 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1254(r):
    # automazione Automazione VMC Master > 2 choose 196 > 2 choose 1 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0470)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1255(r):
    # automazione Automazione VMC Master > 2 choose 196 > 2 choose 1 > 3 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1256(r):
    # automazione Automazione VMC Master > 2 choose 196 > 2 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 1) [Foglio Logiche D6, A27]")
    r.verifica()
    await r.ripeti_finche(s1257, (k0712, ))
    r.verifica()
    if r.prova((k0713, )):
        await r.sotto(s1258)
    else:
        await r.sotto(s1259)


async def s1257(r):
    # automazione Automazione VMC Master > 2 choose 196 > 2 choose 2 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1258(r):
    # automazione Automazione VMC Master > 2 choose 196 > 2 choose 2 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0470)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1259(r):
    # automazione Automazione VMC Master > 2 choose 196 > 2 choose 2 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1260(r):
    # automazione Automazione VMC Master > 2 choose 196 > 2 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 1) [Foglio Logiche D6, A27]")
    r.verifica()
    await r.ripeti_finche(s1261, (k0717, ))
    r.verifica()
    if r.prova((k0718, )):
        await r.sotto(s1262)
    else:
        await r.sotto(s1263)


async def s1261(r):
    # automazione Automazione VMC Master > 2 choose 196 > 2 choose 3 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1262(r):
    # automazione Automazione VMC Master > 2 choose 196 > 2 choose 3 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0470)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1263(r):
    # automazione Automazione VMC Master > 2 choose 196 > 2 choose 3 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1264(r):
    # automazione Automazione VMC Master > 2 choose 196 > 2 choose 4
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 1) [Foglio Logiche D6, A27]")
    r.verifica()
    await r.ripeti_finche(s1265, (k0722, ))
    r.verifica()
    if r.prova((k0723, )):
        await r.sotto(s1266)
    else:
        await r.sotto(s1267)


async def s1265(r):
    # automazione Automazione VMC Master > 2 choose 196 > 2 choose 4 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1266(r):
    # automazione Automazione VMC Master > 2 choose 196 > 2 choose 4 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0470)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1267(r):
    # automazione Automazione VMC Master > 2 choose 196 > 2 choose 4 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1268(r):
    # automazione Automazione VMC Master > 2 choose 196 > 2 choose 5
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 1) [Foglio Logiche D6, A27]")
    r.verifica()
    await r.ripeti_finche(s1269, (k0727, ))
    r.verifica()
    if r.prova((k0728, )):
        await r.sotto(s1270)
    else:
        await r.sotto(s1271)


async def s1269(r):
    # automazione Automazione VMC Master > 2 choose 196 > 2 choose 5 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1270(r):
    # automazione Automazione VMC Master > 2 choose 196 > 2 choose 5 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0470)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1271(r):
    # automazione Automazione VMC Master > 2 choose 196 > 2 choose 5 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1272(r):
    # automazione Automazione VMC Master > 2 choose 196 > 2 choose 6
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0370)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 1) [Foglio Logiche D6, A27]")
    r.verifica()
    await r.ripeti_finche(s1273, (k0732, ))
    r.verifica()
    if r.prova((k0733, )):
        await r.sotto(s1274)
    else:
        await r.sotto(s1275)


async def s1273(r):
    # automazione Automazione VMC Master > 2 choose 196 > 2 choose 6 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1274(r):
    # automazione Automazione VMC Master > 2 choose 196 > 2 choose 6 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0470)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})
