"""Automazioni e script del package, tradotti in Python (parte 4 di 8).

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
    k0144, k0145, k0149, k0150, k0153, k0154, k0157, k0158, k0168, k0169,
    k0171, k0172, k0173, k0174, k0178, k0179, k0181, k0182, k0184, k0185,
    k0187, k0188, k0192, k0193, k0198, k0199, k0203, k0204, k0205, k0212,
    k0216, k0219, k0222, k0225, k0230, k0233, k0236, k0258, k0259, k0422,
    k0423, k0424, k0425, k0426, k0427, k0428, k0429, k0430, k0431, k0432,
    k0433, k0434, k0435, k0436, k0437, k0438, k0439, k0440, k0441, k0442,
    k0443, k0444, k0446, k0447, k0448, k0449, k0450, k0451, k0452, k0453,
    k0454, k0455, k0456, k0457, k0458, k0459, k0460, k0461, k0462, k0464,
    k0465, k0468, k0471, k0472, k0473, k0474, k0475, k0476, k0477, k0478,
    k0479, k0480, k0481, k0482, k0483, k0484, k0485, k0486, k0487, k0488,
    k0489, k0490, k0491, k0492, k0493, k0494, k0495, k0496, k0497, k0498,
    k0499, k0500, k0502, k0503, k0504, k0505, k0506, k0507, k0508, k0510,
    k0512, k0514, k0516, k0518, k0520, k0521, k0523, k0524, k0525, k0526,
    k0529, k0530, k0531, k0534, k0536, k0538, k0539, k0540, k0541, k0544,
    k0547, k0550, k0553, k0556, k0559, k0562,
)
from .motore_05 import (
    s0984, s0985, s0986, s0987, s0988, s0989, s0997,
)


async def s0683(r):
    # automazione Automazione VMC Master > 2 choose 130
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_rimuovi_caratteri_di_ritorno'), {})
    await r.servizio(c.N('shell_command.vmc_master_cambia_nome'), {}, alias='Chiama il Servizio per Cambiare nome alla VMC')
    await r.pausa(timedelta(days=0, seconds=4, microseconds=0))
    await r.servizio('homeassistant.update_entity', {}, {'entity_id': [c.N('sensor.vmc_master_nome')]})
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_nome_da_inserire')]})


async def s0684(r):
    # automazione Automazione VMC Master > 2 choose 131
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_accendi_spegni_avvisi_spia')]})


async def s0685(r):
    # automazione Automazione VMC Master > 2 choose 132
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_accendi_spegni_avvisi_spia')]})


async def s0686(r):
    # automazione Automazione VMC Master > 2 choose 133
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_popup_versione_corrente_vs_repository')]})


async def s0687(r):
    # automazione Automazione VMC Master > 2 choose 134
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_popup_versione_corrente_vs_repository')]})


async def s0688(r):
    # automazione Automazione VMC Master > 2 choose 135
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc')]})
    r.verifica()
    if r.prova((k0422, )):
        await r.sotto(s0689)
    elif r.prova((k0426, )):
        await r.sotto(s0693)
    elif r.prova((k0428, )):
        await r.sotto(s0700)
    elif r.prova((k0430, )):
        await r.sotto(s0707)
    elif r.prova((k0432, )):
        await r.sotto(s0714)
    elif r.prova((k0434, )):
        await r.sotto(s0721)
    elif r.prova((k0435, )):
        await r.sotto(s0728)
    elif r.prova((k0436, )):
        await r.sotto(s0732)
    elif r.prova((k0437, )):
        await r.sotto(s0736)
    elif r.prova((k0438, )):
        await r.sotto(s0737)
    elif r.prova((k0439, )):
        await r.sotto(s0738)
    elif r.prova((k0441, )):
        await r.sotto(s0739)
    elif r.prova((k0442, k0443, )):
        await r.sotto(s0741)
    elif r.prova((k0444, k0443, )):
        await r.sotto(s0745)


async def s0689(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 0
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0690, (k0171, ))
    r.verifica()
    if r.prova((k0172, )):
        await r.sotto(s0691)
    else:
        await r.sotto(s0692)


async def s0690(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 0 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0691(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0475)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0692(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 0 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0693(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s0694, (k0425, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0697, (k0178, ))
    r.verifica()
    if r.prova((k0179, )):
        await r.sotto(s0698)
    else:
        await r.sotto(s0699)


async def s0694(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 1 > 0 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')]})
    r.verifica()
    if r.prova((k0423, k0424, )):
        await r.sotto(s0695)
    else:
        await r.sotto(s0696)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0695(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 1 > 0 repeat > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')]})


async def s0696(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 1 > 0 repeat > 1 else
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')]})


async def s0697(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 1 > 2 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0698(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 1 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0482)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0699(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 1 > 3 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0700(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s0701, (k0427, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0704, (k0181, ))
    r.verifica()
    if r.prova((k0182, )):
        await r.sotto(s0705)
    else:
        await r.sotto(s0706)


async def s0701(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 2 > 0 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')]})
    r.verifica()
    if r.prova((k0423, k0424, )):
        await r.sotto(s0702)
    else:
        await r.sotto(s0703)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0702(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 2 > 0 repeat > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')]})


async def s0703(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 2 > 0 repeat > 1 else
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')]})


async def s0704(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 2 > 2 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0705(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 2 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0485)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0706(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 2 > 3 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0707(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s0708, (k0429, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0711, (k0184, ))
    r.verifica()
    if r.prova((k0185, )):
        await r.sotto(s0712)
    else:
        await r.sotto(s0713)


async def s0708(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 3 > 0 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')]})
    r.verifica()
    if r.prova((k0423, k0424, )):
        await r.sotto(s0709)
    else:
        await r.sotto(s0710)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0709(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 3 > 0 repeat > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')]})


async def s0710(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 3 > 0 repeat > 1 else
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')]})


async def s0711(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 3 > 2 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0712(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 3 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0488)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0713(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 3 > 3 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0714(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 4
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s0715, (k0431, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0718, (k0187, ))
    r.verifica()
    if r.prova((k0188, )):
        await r.sotto(s0719)
    else:
        await r.sotto(s0720)


async def s0715(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 4 > 0 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')]})
    r.verifica()
    if r.prova((k0423, k0424, )):
        await r.sotto(s0716)
    else:
        await r.sotto(s0717)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0716(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 4 > 0 repeat > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})


async def s0717(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 4 > 0 repeat > 1 else
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})


async def s0718(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 4 > 2 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0719(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 4 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0491)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0720(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 4 > 3 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0721(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 5
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s0722, (k0433, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0725, (k0198, ))
    r.verifica()
    if r.prova((k0199, )):
        await r.sotto(s0726)
    else:
        await r.sotto(s0727)


async def s0722(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 5 > 0 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')]})
    r.verifica()
    if r.prova((k0423, k0424, )):
        await r.sotto(s0723)
    else:
        await r.sotto(s0724)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0723(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 5 > 0 repeat > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')]})


async def s0724(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 5 > 0 repeat > 1 else
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')]})


async def s0725(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 5 > 2 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0726(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 5 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0502)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0727(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 5 > 3 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0728(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 6
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0729, (k0192, ))
    r.verifica()
    if r.prova((k0193, )):
        await r.sotto(s0730)
    else:
        await r.sotto(s0731)


async def s0729(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 6 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0730(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 6 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0496)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0731(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 6 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0732(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 7
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0733, (k0171, ))
    r.verifica()
    if r.prova((k0172, )):
        await r.sotto(s0734)
    else:
        await r.sotto(s0735)


async def s0733(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 7 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0734(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 7 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0475)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0735(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 7 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0736(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 8
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')]})


async def s0737(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 9
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')]})


async def s0738(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 10
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')]})


async def s0739(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 11
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')]})
    r.verifica()
    if r.prova((k0440, )):
        await r.sotto(s0740)


async def s0740(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 11 > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0741(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 12
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0742, (k0171, ))
    r.verifica()
    if r.prova((k0172, )):
        await r.sotto(s0743)
    else:
        await r.sotto(s0744)


async def s0742(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 12 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0743(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 12 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0475)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0744(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 12 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0745(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 13
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0746, (k0171, ))
    r.verifica()
    if r.prova((k0172, )):
        await r.sotto(s0747)
    else:
        await r.sotto(s0748)


async def s0746(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 13 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0747(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 13 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0475)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0748(r):
    # automazione Automazione VMC Master > 2 choose 135 > 1 choose 13 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0749(r):
    # automazione Automazione VMC Master > 2 choose 136
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc')]})
    r.variabili({'vel_fine_inquinanti': Modello(M.m0001), 'vel_ripristino_inquinanti': Modello(M.m0674)}, alias="Velocità letta a fine allerta Inquinanti e velocità che il ripristino qui sotto rimanderebbe (stesso ordine delle opzioni; Free Cooling per la Free Cool./Heat. memorizzata con le spie «per programmazione» spente; vuota per la Free Cool./Heat. sospesa da un'allerta, che ha la sua ripresa, e quando nessuna opzione vale)")
    r.verifica()
    if r.prova((k0448, )):
        await r.sotto(s0750)
    r.verifica()
    if r.prova((k0451, )):
        await r.sotto(s0753)
    elif r.prova((k0452, )):
        await r.sotto(s0762)
    elif r.prova((k0453, )):
        await r.sotto(s0769)
    elif r.prova((k0454, )):
        await r.sotto(s0776)
    elif r.prova((k0455, )):
        await r.sotto(s0783)
    elif r.prova((k0456, )):
        await r.sotto(s0790)
    elif r.prova((k0457, )):
        await r.sotto(s0797)
    elif r.prova((k0462, )):
        await r.sotto(s0804)


async def s0750(r):
    # automazione Automazione VMC Master > 2 choose 136 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    if r.prova((k0446, )):
        await r.sotto(s0751)
    r.verifica()
    if r.prova((k0447, )):
        await r.sotto(s0752)
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'attesa della fine dell'allerta Inquinanti mantenuta")


async def s0751(r):
    # automazione Automazione VMC Master > 2 choose 136 > 2 then > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})


async def s0752(r):
    # automazione Automazione VMC Master > 2 choose 136 > 2 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0753(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0258, )):
        await r.sotto(s0754)
    elif r.prova((k0259, )):
        await r.sotto(s0759)


async def s0754(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 0 > 0 choose 0
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0755, (k0203, ))
    r.verifica()
    if r.prova((k0204, )):
        await r.sotto(s0756)
    else:
        await r.sotto(s0757)
    r.verifica()
    if r.prova((k0205, )):
        await r.sotto(s0758)


async def s0755(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 0 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, alias='Fine Inquinanti -> prima il comando Velocità 0, poi spegne le memorie di velocità scelta e le memorie Inquinanti (correzione O5)')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0756(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 0 > 0 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0454)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0757(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 0 > 0 choose 0 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0758(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 0 > 0 choose 0 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0759(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 0 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    r.verifica()
    if r.prova((k0449, )):
        await r.sotto(s0760)
    r.verifica()
    if r.prova((k0450, )):
        await r.sotto(s0761)


async def s0760(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 0 > 0 choose 1 > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')]})


async def s0761(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 0 > 0 choose 1 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_congelamento')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_congelamento')]})


async def s0762(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 1
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0258, )):
        await r.sotto(s0763)
    elif r.prova((k0259, )):
        await r.sotto(s0768)


async def s0763(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 1 > 0 choose 0
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0764, (k0171, ))
    r.verifica()
    if r.prova((k0172, )):
        await r.sotto(s0765)
    else:
        await r.sotto(s0766)
    r.verifica()
    if r.prova((k0212, )):
        await r.sotto(s0767)


async def s0764(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 1 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0765(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 1 > 0 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0475)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0766(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 1 > 0 choose 0 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0767(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 1 > 0 choose 0 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0768(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 1 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})


async def s0769(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 2
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0258, )):
        await r.sotto(s0770)
    elif r.prova((k0259, )):
        await r.sotto(s0775)


async def s0770(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 2 > 0 choose 0
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0771, (k0178, ))
    r.verifica()
    if r.prova((k0179, )):
        await r.sotto(s0772)
    else:
        await r.sotto(s0773)
    r.verifica()
    if r.prova((k0216, )):
        await r.sotto(s0774)


async def s0771(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 2 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0772(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 2 > 0 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0482)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0773(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 2 > 0 choose 0 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0774(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 2 > 0 choose 0 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_2')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0775(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 2 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')]})


async def s0776(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 3
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0258, )):
        await r.sotto(s0777)
    elif r.prova((k0259, )):
        await r.sotto(s0782)


async def s0777(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 3 > 0 choose 0
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0778, (k0181, ))
    r.verifica()
    if r.prova((k0182, )):
        await r.sotto(s0779)
    else:
        await r.sotto(s0780)
    r.verifica()
    if r.prova((k0219, )):
        await r.sotto(s0781)


async def s0778(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 3 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0779(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 3 > 0 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0485)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0780(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 3 > 0 choose 0 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0781(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 3 > 0 choose 0 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_3')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0782(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 3 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')]})


async def s0783(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 4
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0258, )):
        await r.sotto(s0784)
    elif r.prova((k0259, )):
        await r.sotto(s0789)


async def s0784(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 4 > 0 choose 0
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0785, (k0184, ))
    r.verifica()
    if r.prova((k0185, )):
        await r.sotto(s0786)
    else:
        await r.sotto(s0787)
    r.verifica()
    if r.prova((k0222, )):
        await r.sotto(s0788)


async def s0785(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 4 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0786(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 4 > 0 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0488)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0787(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 4 > 0 choose 0 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0788(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 4 > 0 choose 0 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0789(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 4 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')]})


async def s0790(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 5
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0258, )):
        await r.sotto(s0791)
    elif r.prova((k0259, )):
        await r.sotto(s0796)


async def s0791(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 5 > 0 choose 0
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0792, (k0187, ))
    r.verifica()
    if r.prova((k0188, )):
        await r.sotto(s0793)
    else:
        await r.sotto(s0794)
    r.verifica()
    if r.prova((k0225, )):
        await r.sotto(s0795)


async def s0792(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 5 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0793(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 5 > 0 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0491)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0794(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 5 > 0 choose 0 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0795(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 5 > 0 choose 0 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_notturna')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0796(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 5 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')]})


async def s0797(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 6
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0258, )):
        await r.sotto(s0798)
    elif r.prova((k0259, )):
        await r.sotto(s0803)


async def s0798(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 6 > 0 choose 0
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0799, (k0198, ))
    r.verifica()
    if r.prova((k0199, )):
        await r.sotto(s0800)
    else:
        await r.sotto(s0801)
    r.verifica()
    if r.prova((k0236, )):
        await r.sotto(s0802)


async def s0799(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 6 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0800(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 6 > 0 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0502)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0801(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 6 > 0 choose 0 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0802(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 6 > 0 choose 0 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0803(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 6 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')]})


async def s0804(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 7
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0258, )):
        await r.sotto(s0805)
    elif r.prova((k0259, )):
        await r.sotto(s0815)


async def s0805(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 7 > 0 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0458, )):
        await r.sotto(s0806)
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0807, (k0460, ))
    r.verifica()
    if r.prova((k0461, )):
        await r.sotto(s0812)
    else:
        await r.sotto(s0813)
    r.variabili({'velocita_fine_allerta': Modello(M.m0690)}, alias='Velocità di fine allerta (per il ripristino dopo un Black-Out)')
    r.verifica()
    if r.prova((k0233, )):
        await r.sotto(s0814)


async def s0806(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 7 > 0 choose 0 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_0')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_velocita_1'), c.N('input_boolean.vmc_master_spia_umidita_velocita_2'), c.N('input_boolean.vmc_master_spia_umidita_velocita_3'), c.N('input_boolean.vmc_master_spia_umidita_velocita_4'), c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna'), c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')]})


async def s0807(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 7 > 0 choose 0 > 2 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    r.verifica()
    if r.prova((k0230, )):
        await r.sotto(s0808)
    else:
        await r.sotto(s0811)
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0808(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 7 > 0 choose 0 > 2 repeat > 1 then
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0459, )):
        await r.sotto(s0809)
    else:
        await r.sotto(s0810)


async def s0809(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 7 > 0 choose 0 > 2 repeat > 1 then > 0 then
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})


async def s0810(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 7 > 0 choose 0 > 2 repeat > 1 then > 0 else
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})


async def s0811(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 7 > 0 choose 0 > 2 repeat > 1 else
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})


async def s0812(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 7 > 0 choose 0 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0688)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0813(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 7 > 0 choose 0 > 3 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0814(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 7 > 0 choose 0 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': Modello(M.m0529)})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0530)})


async def s0815(r):
    # automazione Automazione VMC Master > 2 choose 136 > 3 choose 7 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})


async def s0816(r):
    # automazione Automazione VMC Master > 2 choose 137
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0468, )):
        await r.sotto(s0817)
    elif r.prova((k0471, )):
        await r.sotto(s0821)
    elif r.prova((k0473, )):
        await r.sotto(s0825)
    elif r.prova((k0474, )):
        await r.sotto(s0834)
    elif r.prova((k0475, )):
        await r.sotto(s0838)
    elif r.prova((k0476, )):
        await r.sotto(s0842)
    elif r.prova((k0477, )):
        await r.sotto(s0846)
    elif r.prova((k0480, )):
        await r.sotto(s0850)
    elif r.prova((k0481, )):
        await r.sotto(s0854)
    elif r.prova((k0484, )):
        await r.sotto(s0858)
    elif r.prova((k0485, )):
        await r.sotto(s0862)
    elif r.prova((k0488, )):
        await r.sotto(s0866)
    elif r.prova((k0489, )):
        await r.sotto(s0870)
    elif r.prova((k0492, )):
        await r.sotto(s0874)
    elif r.prova((k0493, )):
        await r.sotto(s0878)
    elif r.prova((k0496, )):
        await r.sotto(s0882)
    elif r.prova((k0497, )):
        await r.sotto(s0886)
    elif r.prova((k0500, )):
        await r.sotto(s0890)
    else:
        await r.sotto(s0894)


async def s0817(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 0
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, con cui gli Inquinanti ancora presenti riavviano comunque la VMC) [Foglio Logiche A27]")
    r.verifica()
    await r.ripeti_finche(s0818, (k0464, ))
    r.verifica()
    if r.prova((k0465, )):
        await r.sotto(s0819)
    else:
        await r.sotto(s0820)


async def s0818(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0819(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0475)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0820(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 0 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0821(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 1
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, con cui gli Inquinanti ancora presenti riavviano comunque la VMC) [Foglio Logiche A27]")
    r.verifica()
    await r.ripeti_finche(s0822, (k0464, ))
    r.verifica()
    if r.prova((k0465, )):
        await r.sotto(s0823)
    else:
        await r.sotto(s0824)


async def s0822(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0823(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 1 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0475)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0824(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 1 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0825(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0472, )):
        await r.sotto(s0826)
    else:
        await r.sotto(s0830)


async def s0826(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 2 > 0 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, con cui gli Inquinanti ancora presenti riavviano comunque la VMC) [Foglio Logiche A27]")
    r.verifica()
    await r.ripeti_finche(s0827, (k0464, ))
    r.verifica()
    if r.prova((k0465, )):
        await r.sotto(s0828)
    else:
        await r.sotto(s0829)


async def s0827(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 2 > 0 then > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0828(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 2 > 0 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0475)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0829(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 2 > 0 then > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0830(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 2 > 0 else
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, con cui gli Inquinanti ancora presenti riavviano comunque la VMC) [Foglio Logiche A27]")
    r.verifica()
    await r.ripeti_finche(s0831, (k0464, ))
    r.verifica()
    if r.prova((k0465, )):
        await r.sotto(s0832)
    else:
        await r.sotto(s0833)


async def s0831(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 2 > 0 else > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0832(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 2 > 0 else > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0475)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0833(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 2 > 0 else > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0834(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 3
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, con cui gli Inquinanti ancora presenti riavviano comunque la VMC) [Foglio Logiche A27]")
    r.verifica()
    await r.ripeti_finche(s0835, (k0464, ))
    r.verifica()
    if r.prova((k0465, )):
        await r.sotto(s0836)
    else:
        await r.sotto(s0837)


async def s0835(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 3 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]}, alias="Inquinanti con la VMC in attesa del Free e memorie Inquinanti spente -> memoria Inquinanti 1, l'attesa Free resta come nel ramo c2 (correzione O4)")
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0836(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 3 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0475)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0837(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 3 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0838(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 4
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, con cui gli Inquinanti ancora presenti riavviano comunque la VMC) [Foglio Logiche A27]")
    r.verifica()
    await r.ripeti_finche(s0839, (k0464, ))
    r.verifica()
    if r.prova((k0465, )):
        await r.sotto(s0840)
    else:
        await r.sotto(s0841)


async def s0839(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 4 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0840(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 4 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0475)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0841(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 4 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0842(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 5
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, con cui gli Inquinanti ancora presenti riavviano comunque la VMC) [Foglio Logiche A27]")
    r.verifica()
    await r.ripeti_finche(s0843, (k0464, ))
    r.verifica()
    if r.prova((k0465, )):
        await r.sotto(s0844)
    else:
        await r.sotto(s0845)


async def s0843(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 5 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0844(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 5 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0475)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0845(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 5 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0846(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 6
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, con cui gli Inquinanti ancora presenti riavviano comunque la VMC) [Foglio Logiche A27]")
    r.verifica()
    await r.ripeti_finche(s0847, (k0464, ))
    r.verifica()
    if r.prova((k0465, )):
        await r.sotto(s0848)
    else:
        await r.sotto(s0849)


async def s0847(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 6 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0848(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 6 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0475)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0849(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 6 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0850(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 7
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, con cui gli Inquinanti ancora presenti riavviano comunque la VMC) [Foglio Logiche A27]")
    r.verifica()
    await r.ripeti_finche(s0851, (k0478, ))
    r.verifica()
    if r.prova((k0479, )):
        await r.sotto(s0852)
    else:
        await r.sotto(s0853)


async def s0851(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 7 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0852(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 7 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0482)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0853(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 7 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0854(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 8
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, con cui gli Inquinanti ancora presenti riavviano comunque la VMC) [Foglio Logiche A27]")
    r.verifica()
    await r.ripeti_finche(s0855, (k0464, ))
    r.verifica()
    if r.prova((k0465, )):
        await r.sotto(s0856)
    else:
        await r.sotto(s0857)


async def s0855(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 8 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0856(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 8 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0475)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0857(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 8 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0858(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 9
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, con cui gli Inquinanti ancora presenti riavviano comunque la VMC) [Foglio Logiche A27]")
    r.verifica()
    await r.ripeti_finche(s0859, (k0482, ))
    r.verifica()
    if r.prova((k0483, )):
        await r.sotto(s0860)
    else:
        await r.sotto(s0861)


async def s0859(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 9 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0860(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 9 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0485)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0861(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 9 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0862(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 10
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, con cui gli Inquinanti ancora presenti riavviano comunque la VMC) [Foglio Logiche A27]")
    r.verifica()
    await r.ripeti_finche(s0863, (k0464, ))
    r.verifica()
    if r.prova((k0465, )):
        await r.sotto(s0864)
    else:
        await r.sotto(s0865)


async def s0863(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 10 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0864(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 10 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0475)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0865(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 10 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0866(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 11
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, con cui gli Inquinanti ancora presenti riavviano comunque la VMC) [Foglio Logiche A27]")
    r.verifica()
    await r.ripeti_finche(s0867, (k0486, ))
    r.verifica()
    if r.prova((k0487, )):
        await r.sotto(s0868)
    else:
        await r.sotto(s0869)


async def s0867(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 11 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0868(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 11 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0488)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0869(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 11 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0870(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 12
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, con cui gli Inquinanti ancora presenti riavviano comunque la VMC) [Foglio Logiche A27]")
    r.verifica()
    await r.ripeti_finche(s0871, (k0464, ))
    r.verifica()
    if r.prova((k0465, )):
        await r.sotto(s0872)
    else:
        await r.sotto(s0873)


async def s0871(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 12 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0872(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 12 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0475)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0873(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 12 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0874(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 13
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, con cui gli Inquinanti ancora presenti riavviano comunque la VMC) [Foglio Logiche A27]")
    r.verifica()
    await r.ripeti_finche(s0875, (k0490, ))
    r.verifica()
    if r.prova((k0491, )):
        await r.sotto(s0876)
    else:
        await r.sotto(s0877)


async def s0875(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 13 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0876(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 13 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0491)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0877(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 13 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0878(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 14
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, con cui gli Inquinanti ancora presenti riavviano comunque la VMC) [Foglio Logiche A27]")
    r.verifica()
    await r.ripeti_finche(s0879, (k0464, ))
    r.verifica()
    if r.prova((k0465, )):
        await r.sotto(s0880)
    else:
        await r.sotto(s0881)


async def s0879(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 14 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0880(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 14 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0475)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0881(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 14 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0882(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 15
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, con cui gli Inquinanti ancora presenti riavviano comunque la VMC) [Foglio Logiche A27]")
    r.verifica()
    await r.ripeti_finche(s0883, (k0494, ))
    r.verifica()
    if r.prova((k0495, )):
        await r.sotto(s0884)
    else:
        await r.sotto(s0885)


async def s0883(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 15 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0884(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 15 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0502)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0885(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 15 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0886(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 16
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, con cui gli Inquinanti ancora presenti riavviano comunque la VMC) [Foglio Logiche A27]")
    r.verifica()
    await r.ripeti_finche(s0887, (k0464, ))
    r.verifica()
    if r.prova((k0465, )):
        await r.sotto(s0888)
    else:
        await r.sotto(s0889)


async def s0887(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 16 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0888(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 16 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0475)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0889(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 16 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0890(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 17
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, con cui gli Inquinanti ancora presenti riavviano comunque la VMC) [Foglio Logiche A27]")
    r.verifica()
    await r.ripeti_finche(s0891, (k0498, ))
    r.verifica()
    if r.prova((k0499, )):
        await r.sotto(s0892)
    else:
        await r.sotto(s0893)


async def s0891(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 17 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0892(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 17 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0496)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0893(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 choose 17 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0894(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 default
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias='Nessun ramo riconosciuto: la VMC è ferma con Inquinanti in corso -> Velocità 1 (R2, 03-11-2026)')
    r.verifica()
    await r.ripeti_finche(s0895, (k0464, ))
    r.verifica()
    if r.prova((k0465, )):
        await r.sotto(s0896)
    else:
        await r.sotto(s0897)


async def s0895(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 default > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0896(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 default > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0475)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0897(r):
    # automazione Automazione VMC Master > 2 choose 137 > 0 default > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0898(r):
    # automazione Automazione VMC Master > 2 choose 138
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0503, )):
        await r.sotto(s0899)
    elif r.prova((k0505, )):
        await r.sotto(s0901)
    elif r.prova((k0507, )):
        await r.sotto(s0903)
    elif r.prova((k0508, )):
        await r.sotto(s0905)


async def s0899(r):
    # automazione Automazione VMC Master > 2 choose 138 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')]})
    r.verifica()
    await r.ripeti_finche(s0900, (k0502, ))
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})


async def s0900(r):
    # automazione Automazione VMC Master > 2 choose 138 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})


async def s0901(r):
    # automazione Automazione VMC Master > 2 choose 138 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]}, alias="Velocità 1 scelta dall'utente con PdR e VMC in Free Cool./Heat. -> resta la Velocità 1 (prima la VMC tornava in Free Cool./Heat.)")
    r.verifica()
    await r.ripeti_finche(s0902, (k0504, ))
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})


async def s0902(r):
    # automazione Automazione VMC Master > 2 choose 138 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')]})


async def s0903(r):
    # automazione Automazione VMC Master > 2 choose 138 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s0904, (k0506, ))
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})


async def s0904(r):
    # automazione Automazione VMC Master > 2 choose 138 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})


async def s0905(r):
    # automazione Automazione VMC Master > 2 choose 138 > 0 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s0906, (k0502, ))
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})


async def s0906(r):
    # automazione Automazione VMC Master > 2 choose 138 > 0 choose 3 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})


async def s0907(r):
    # automazione Automazione VMC Master > 2 choose 139
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s0908, (k0510, ))


async def s0908(r):
    # automazione Automazione VMC Master > 2 choose 139 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0909(r):
    # automazione Automazione VMC Master > 2 choose 140
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s0910, (k0512, ))


async def s0910(r):
    # automazione Automazione VMC Master > 2 choose 140 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0911(r):
    # automazione Automazione VMC Master > 2 choose 141
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s0912, (k0514, ))


async def s0912(r):
    # automazione Automazione VMC Master > 2 choose 141 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0913(r):
    # automazione Automazione VMC Master > 2 choose 142
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s0914, (k0516, ))


async def s0914(r):
    # automazione Automazione VMC Master > 2 choose 142 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0915(r):
    # automazione Automazione VMC Master > 2 choose 143
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s0916, (k0518, ))


async def s0916(r):
    # automazione Automazione VMC Master > 2 choose 143 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0917(r):
    # automazione Automazione VMC Master > 2 choose 144
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0173, )):
        await r.sotto(s0918)
    elif r.prova((k0521, )):
        await r.sotto(s0923)
    elif r.prova((k0174, )):
        await r.sotto(s0928)


async def s0918(r):
    # automazione Automazione VMC Master > 2 choose 144 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s0919, (k0520, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0920, (k0192, ))
    r.verifica()
    if r.prova((k0193, )):
        await r.sotto(s0921)
    else:
        await r.sotto(s0922)


async def s0919(r):
    # automazione Automazione VMC Master > 2 choose 144 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')]})


async def s0920(r):
    # automazione Automazione VMC Master > 2 choose 144 > 0 choose 0 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0921(r):
    # automazione Automazione VMC Master > 2 choose 144 > 0 choose 0 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0496)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0922(r):
    # automazione Automazione VMC Master > 2 choose 144 > 0 choose 0 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0923(r):
    # automazione Automazione VMC Master > 2 choose 144 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s0924, (k0506, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0925, (k0171, ))
    r.verifica()
    if r.prova((k0172, )):
        await r.sotto(s0926)
    else:
        await r.sotto(s0927)


async def s0924(r):
    # automazione Automazione VMC Master > 2 choose 144 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})


async def s0925(r):
    # automazione Automazione VMC Master > 2 choose 144 > 0 choose 1 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0926(r):
    # automazione Automazione VMC Master > 2 choose 144 > 0 choose 1 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0475)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0927(r):
    # automazione Automazione VMC Master > 2 choose 144 > 0 choose 1 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0928(r):
    # automazione Automazione VMC Master > 2 choose 144 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s0929, (k0506, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0930, (k0171, ))
    r.verifica()
    if r.prova((k0172, )):
        await r.sotto(s0931)
    else:
        await r.sotto(s0932)


async def s0929(r):
    # automazione Automazione VMC Master > 2 choose 144 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})


async def s0930(r):
    # automazione Automazione VMC Master > 2 choose 144 > 0 choose 2 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0931(r):
    # automazione Automazione VMC Master > 2 choose 144 > 0 choose 2 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0475)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0932(r):
    # automazione Automazione VMC Master > 2 choose 144 > 0 choose 2 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0933(r):
    # automazione Automazione VMC Master > 2 choose 145
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0523, )):
        await r.sotto(s0934)
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia')]}, alias='Attivazione Spia Congelamento ≤ -18 [°C] Temp. Esterna')
    r.verifica()
    if r.prova((k0529, )):
        await r.sotto(s0935)
    elif r.prova((k0544, )):
        await r.sotto(s0941)
    elif r.prova((k0547, )):
        await r.sotto(s0957)
    elif r.prova((k0550, )):
        await r.sotto(s0965)
    elif r.prova((k0553, )):
        await r.sotto(s0973)
    elif r.prova((k0556, )):
        await r.sotto(s0981)
    elif r.prova((k0559, )):
        await r.sotto(s0989)
    elif r.prova((k0562, )):
        await r.sotto(s0997)


async def s0934(r):
    # automazione Automazione VMC Master > 2 choose 145 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})


async def s0935(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0524, )):
        await r.sotto(s0936)
    else:
        await r.sotto(s0937)
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 0) [Foglio Logiche C6, A27]")
    r.verifica()
    await r.ripeti_finche(s0938, (k0525, ))
    r.verifica()
    if r.prova((k0526, )):
        await r.sotto(s0939)
    else:
        await r.sotto(s0940)


async def s0936(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 0 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_congelamento')]})


async def s0937(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 0 > 0 else
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_congelamento')]})


async def s0938(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 0 > 2 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0939(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 0 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0454)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0940(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 0 > 3 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0941(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_congelamento')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_2_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_3_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_4_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')]})
    r.verifica()
    if r.prova((k0540, )):
        await r.sotto(s0942)
    elif r.prova((k0541, )):
        await r.sotto(s0949)
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 0) [Foglio Logiche C6, A27]")
    r.verifica()
    await r.ripeti_finche(s0954, (k0144, ))
    r.verifica()
    if r.prova((k0145, )):
        await r.sotto(s0955)
    else:
        await r.sotto(s0956)


async def s0942(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 1 > 2 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0534, )):
        await r.sotto(s0943)
    elif r.prova((k0536, )):
        await r.sotto(s0946)
    elif r.prova((k0538, )):
        await r.sotto(s0947)
    elif r.prova((k0539, )):
        await r.sotto(s0948)


async def s0943(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 1 > 2 choose 0 > 0 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0530, )):
        await r.sotto(s0944)
    elif r.prova((k0531, )):
        await r.sotto(s0945)


async def s0944(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 1 > 2 choose 0 > 0 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')]})


async def s0945(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 1 > 2 choose 0 > 0 choose 0 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')]})


async def s0946(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 1 > 2 choose 0 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')]})


async def s0947(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 1 > 2 choose 0 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')


async def s0948(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 1 > 2 choose 0 > 0 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')]})


async def s0949(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 1 > 2 choose 1
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0534, )):
        await r.sotto(s0950)
    elif r.prova((k0536, )):
        await r.sotto(s0951)
    elif r.prova((k0538, )):
        await r.sotto(s0952)
    elif r.prova((k0539, )):
        await r.sotto(s0953)


async def s0950(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 1 > 2 choose 1 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')]})


async def s0951(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 1 > 2 choose 1 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})


async def s0952(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 1 > 2 choose 1 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')


async def s0953(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 1 > 2 choose 1 > 0 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]}, alias="Velocità 1 scelta dall'utente durante il PdR -> annulla la Ripresa Free (correzione R6)")


async def s0954(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 1 > 4 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0955(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 1 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0454)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0956(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 1 > 5 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0957(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_2_congelamento')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_1_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_3_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_4_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    if r.prova((k0536, )):
        await r.sotto(s0958)
    elif r.prova((k0534, )):
        await r.sotto(s0959)
    elif r.prova((k0539, )):
        await r.sotto(s0960)
    elif r.prova((k0538, )):
        await r.sotto(s0961)
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 0) [Foglio Logiche C6, A27]")
    r.verifica()
    await r.ripeti_finche(s0962, (k0149, ))
    r.verifica()
    if r.prova((k0150, )):
        await r.sotto(s0963)
    else:
        await r.sotto(s0964)


async def s0958(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 2 > 3 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')]})


async def s0959(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 2 > 3 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')]})


async def s0960(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 2 > 3 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')]})


async def s0961(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 2 > 3 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')


async def s0962(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 2 > 5 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0963(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 2 > 6 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0454)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0964(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 2 > 6 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0965(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_3_congelamento')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_1_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_2_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_4_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    if r.prova((k0536, )):
        await r.sotto(s0966)
    elif r.prova((k0534, )):
        await r.sotto(s0967)
    elif r.prova((k0539, )):
        await r.sotto(s0968)
    elif r.prova((k0538, )):
        await r.sotto(s0969)
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 0) [Foglio Logiche C6, A27]")
    r.verifica()
    await r.ripeti_finche(s0970, (k0153, ))
    r.verifica()
    if r.prova((k0154, )):
        await r.sotto(s0971)
    else:
        await r.sotto(s0972)


async def s0966(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 3 > 3 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')]})


async def s0967(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 3 > 3 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')]})


async def s0968(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 3 > 3 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')]})


async def s0969(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 3 > 3 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')


async def s0970(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 3 > 5 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0971(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 3 > 6 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0454)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0972(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 3 > 6 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0973(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 4
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4_congelamento')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_1_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_2_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_3_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    if r.prova((k0536, )):
        await r.sotto(s0974)
    elif r.prova((k0534, )):
        await r.sotto(s0975)
    elif r.prova((k0539, )):
        await r.sotto(s0976)
    elif r.prova((k0538, )):
        await r.sotto(s0977)
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 0) [Foglio Logiche C6, A27]")
    r.verifica()
    await r.ripeti_finche(s0978, (k0157, ))
    r.verifica()
    if r.prova((k0158, )):
        await r.sotto(s0979)
    else:
        await r.sotto(s0980)


async def s0974(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 4 > 3 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')]})


async def s0975(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 4 > 3 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')]})


async def s0976(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 4 > 3 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')]})


async def s0977(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 4 > 3 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')


async def s0978(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 4 > 5 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0979(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 4 > 6 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0454)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0980(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 4 > 6 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0981(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 5
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_1_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_2_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_3_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_4_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    if r.prova((k0536, )):
        await r.sotto(s0982)
    elif r.prova((k0534, )):
        await r.sotto(s0983)
    elif r.prova((k0539, )):
        await r.sotto(s0984)
    elif r.prova((k0538, )):
        await r.sotto(s0985)
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 0) [Foglio Logiche C6, A27]")
    r.verifica()
    await r.ripeti_finche(s0986, (k0168, ))
    r.verifica()
    if r.prova((k0169, )):
        await r.sotto(s0987)
    else:
        await r.sotto(s0988)


async def s0982(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 5 > 3 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')]})


async def s0983(r):
    # automazione Automazione VMC Master > 2 choose 145 > 2 choose 5 > 3 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')]})
