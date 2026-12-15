"""Automazioni e script del package, tradotti in Python (parte 6 di 8).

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
    k0182, k0183, k0189, k0190, k0192, k0193, k0195, k0196, k0198, k0199,
    k0203, k0204, k0209, k0210, k0214, k0215, k0216, k0223, k0227, k0230,
    k0233, k0236, k0247, k0260, k0577, k0578, k0579, k0583, k0585, k0587,
    k0589, k0591, k0593, k0595, k0731, k0732, k0736, k0737, k0741, k0742,
    k0746, k0747, k0751, k0752, k0758, k0759, k0760, k0761, k0762, k0763,
    k0764, k0765, k0766, k0767, k0768, k0769, k0770, k0771, k0772, k0773,
    k0774, k0775, k0776, k0777, k0778, k0779, k0780, k0781, k0782, k0783,
    k0784, k0785, k0786, k0787, k0788, k0789, k0790, k0791, k0792, k0793,
    k0794, k0795, k0796, k0797, k0798, k0799, k0800, k0801, k0802, k0803,
    k0804, k0805, k0806, k0807, k0808, k0809, k0810, k0811, k0812, k0813,
    k0814, k0815, k0816, k0817, k0818, k0819, k0822, k0824, k0826, k0827,
    k0830, k0832, k0833, k0835, k0836, k0838, k0839, k0841, k0844, k0847,
    k0861, k0862,
)
from .motore_07 import (
    s1592, s1593, s1595, s1597, s1599, s1608, s1617, s1626, s1663, s1700,
    s1860,
)


async def s1274(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 1) [Foglio Logiche D6, A27]")
    r.verifica()
    await r.ripeti_finche(s1275, (k0731, ))
    r.verifica()
    if r.prova((k0732, )):
        await r.sotto(s1276)
    else:
        await r.sotto(s1277)


async def s1275(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 3 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1276(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 3 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0498)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s1277(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 3 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1278(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 4
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 1) [Foglio Logiche D6, A27]")
    r.verifica()
    await r.ripeti_finche(s1279, (k0736, ))
    r.verifica()
    if r.prova((k0737, )):
        await r.sotto(s1280)
    else:
        await r.sotto(s1281)


async def s1279(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 4 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1280(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 4 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0498)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s1281(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 4 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1282(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 5
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 1) [Foglio Logiche D6, A27]")
    r.verifica()
    await r.ripeti_finche(s1283, (k0741, ))
    r.verifica()
    if r.prova((k0742, )):
        await r.sotto(s1284)
    else:
        await r.sotto(s1285)


async def s1283(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 5 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1284(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 5 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0498)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s1285(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 5 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1286(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 6
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 1) [Foglio Logiche D6, A27]")
    r.verifica()
    await r.ripeti_finche(s1287, (k0746, ))
    r.verifica()
    if r.prova((k0747, )):
        await r.sotto(s1288)
    else:
        await r.sotto(s1289)


async def s1287(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 6 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1288(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 6 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0498)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s1289(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 6 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1290(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 7
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 1) [Foglio Logiche D6, A27]")
    r.verifica()
    await r.ripeti_finche(s1291, (k0751, ))
    r.verifica()
    if r.prova((k0752, )):
        await r.sotto(s1292)
    else:
        await r.sotto(s1293)


async def s1291(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 7 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1292(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 7 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0498)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s1293(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 7 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1294(r):
    # automazione Automazione VMC Master > 4 choose 197
    c, V = r.c, r.V
    r.variabili({'fasce_dentro_l_allerta': Modello(M.m0908)}, alias="Fasce del Calendario di oggi iniziate e finite durante il Δ Temp. (la Fascia non parte durante l'allerta, quindi la sua Spia è rimasta spenta)")
    r.verifica()
    if r.prova((k0577, )):
        await r.sotto(s1295)
    r.verifica()
    if r.prova((k0578, )):
        await r.sotto(s1296)
    else:
        await r.sotto(s1297)
    r.variabili({'vel_fine_delta': Modello(M.m0001), 'memoria_inquinanti_fine_delta': Modello(M.m0909)}, alias='Velocità letta a fine allerta Δ Temp. e memoria Inquinanti della stessa velocità')
    r.verifica()
    if r.prova((k0760, )):
        await r.sotto(s1299)
    r.verifica()
    if r.prova((k0761, )):
        await r.sotto(s1302)
    elif r.prova((k0762, )):
        await r.sotto(s1307)
    elif r.prova((k0763, )):
        await r.sotto(s1313)
    elif r.prova((k0764, )):
        await r.sotto(s1319)
    elif r.prova((k0765, )):
        await r.sotto(s1325)
    elif r.prova((k0766, )):
        await r.sotto(s1331)
    elif r.prova((k0767, )):
        await r.sotto(s1337)
    elif r.prova((k0768, )):
        await r.sotto(s1343)


async def s1295(r):
    # automazione Automazione VMC Master > 4 choose 197 > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': Modello(M.m0785)})


async def s1296(r):
    # automazione Automazione VMC Master > 4 choose 197 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_comando_non_eseguito')]}, alias='Spia Comando non eseguito del Calendario OFF: il comando lo rifà il Calendario (la fascia finita o iniziata comanda da sé la VMC)')
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia'), c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.verifica()
    raise Ferma('Ripresa lasciata al Calendario')


async def s1297(r):
    # automazione Automazione VMC Master > 4 choose 197 > 2 else
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0579, )):
        await r.sotto(s1298)


async def s1298(r):
    # automazione Automazione VMC Master > 4 choose 197 > 2 else > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_comando_non_eseguito')]})
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_comando_non_eseguito')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia'), c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.verifica()
    raise Ferma('Ripresa lasciata al Calendario (comando del Calendario in sospeso)')


async def s1299(r):
    # automazione Automazione VMC Master > 4 choose 197 > 4 then
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0758, )):
        await r.sotto(s1300)
    r.verifica()
    if r.prova((k0759, )):
        await r.sotto(s1301)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia'), c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta Δ Temp. mantenuta")


async def s1300(r):
    # automazione Automazione VMC Master > 4 choose 197 > 4 then > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': Modello(M.m0910)})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': Modello(M.m0911)})


async def s1301(r):
    # automazione Automazione VMC Master > 4 choose 197 > 4 then > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s1302(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia'), c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1303, (k0214, ))
    r.verifica()
    if r.prova((k0215, )):
        await r.sotto(s1304)
    else:
        await r.sotto(s1305)
    r.verifica()
    if r.prova((k0216, )):
        await r.sotto(s1306)


async def s1303(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 0 > 2 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1304(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 0 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0477)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s1305(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 0 > 3 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1306(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 0 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s1307(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 1
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0583, )):
        await r.sotto(s1308)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia'), c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1309, (k0182, ))
    r.verifica()
    if r.prova((k0183, )):
        await r.sotto(s1310)
    else:
        await r.sotto(s1311)
    r.verifica()
    if r.prova((k0223, )):
        await r.sotto(s1312)


async def s1308(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 1 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})


async def s1309(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 1 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1310(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 1 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0498)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s1311(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 1 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1312(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 1 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s1313(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 2
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0585, )):
        await r.sotto(s1314)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia'), c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1315, (k0189, ))
    r.verifica()
    if r.prova((k0190, )):
        await r.sotto(s1316)
    else:
        await r.sotto(s1317)
    r.verifica()
    if r.prova((k0227, )):
        await r.sotto(s1318)


async def s1314(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 2 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})


async def s1315(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 2 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1316(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 2 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0505)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s1317(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 2 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1318(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 2 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_2')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s1319(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 3
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0587, )):
        await r.sotto(s1320)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia'), c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1321, (k0192, ))
    r.verifica()
    if r.prova((k0193, )):
        await r.sotto(s1322)
    else:
        await r.sotto(s1323)
    r.verifica()
    if r.prova((k0230, )):
        await r.sotto(s1324)


async def s1320(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 3 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})


async def s1321(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 3 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1322(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 3 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0508)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s1323(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 3 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1324(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 3 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_3')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s1325(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 4
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0589, )):
        await r.sotto(s1326)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia'), c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1327, (k0195, ))
    r.verifica()
    if r.prova((k0196, )):
        await r.sotto(s1328)
    else:
        await r.sotto(s1329)
    r.verifica()
    if r.prova((k0233, )):
        await r.sotto(s1330)


async def s1326(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 4 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})


async def s1327(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 4 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1328(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 4 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0511)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s1329(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 4 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1330(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 4 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_4')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s1331(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 5
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0591, )):
        await r.sotto(s1332)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia'), c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1333, (k0209, ))
    r.verifica()
    if r.prova((k0210, )):
        await r.sotto(s1334)
    else:
        await r.sotto(s1335)
    r.verifica()
    if r.prova((k0247, )):
        await r.sotto(s1336)


async def s1332(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 5 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})


async def s1333(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 5 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1334(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 5 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0525)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s1335(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 5 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1336(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 5 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s1337(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 6
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0593, )):
        await r.sotto(s1338)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia'), c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1339, (k0198, ))
    r.verifica()
    if r.prova((k0199, )):
        await r.sotto(s1340)
    else:
        await r.sotto(s1341)
    r.verifica()
    if r.prova((k0236, )):
        await r.sotto(s1342)


async def s1338(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 6 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})


async def s1339(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 6 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1340(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 6 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0514)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s1341(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 6 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1342(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 6 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_notturna')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s1343(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 7
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0595, )):
        await r.sotto(s1344)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia'), c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1345, (k0203, ))
    r.verifica()
    if r.prova((k0204, )):
        await r.sotto(s1346)
    else:
        await r.sotto(s1347)
    r.verifica()
    if r.prova((k0260, )):
        await r.sotto(s1348)


async def s1344(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 7 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})


async def s1345(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 7 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1346(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 7 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0519)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s1347(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 7 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1348(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 7 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')]})


async def s1349(r):
    # script vmc_master_aggiorna_elenco_entita_temperatura_esterna
    c, V = r.c, r.V
    await r.servizio('input_select.set_options', {'options': Modello(M.m1012)}, {'entity_id': [c.N('select.vmc_master_selected_temp_external_entity')]})
    await r.pausa(timedelta(days=0, seconds=2, microseconds=0))
    r.verifica()
    if r.prova((k0773, )):
        await r.sotto(s1350)
    elif r.prova((k0772, )):
        await r.sotto(s1355)
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('select.vmc_master_selected_temp_external_entity'), c.N('input_text.vmc_master_last_temp_external_entity')]})


async def s1350(r):
    # script vmc_master_aggiorna_elenco_entita_temperatura_esterna > 2 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0769, )):
        await r.sotto(s1351)
    r.verifica()
    if r.prova((k0771, )):
        await r.sotto(s1352)
    r.verifica()
    if r.prova((k0772, )):
        await r.sotto(s1354)


async def s1351(r):
    # script vmc_master_aggiorna_elenco_entita_temperatura_esterna > 2 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_select.select_option', {'option': Modello(M.m1013)}, {'entity_id': [c.N('select.vmc_master_selected_temp_external_entity')]})
    await r.servizio('persistent_notification.dismiss', {'notification_id': c.N('vmc_master_aggiorna_entita_temperatura_esterna')})


async def s1352(r):
    # script vmc_master_aggiorna_elenco_entita_temperatura_esterna > 2 choose 0 > 1 choose 0
    c, V = r.c, r.V
    await r.servizio('input_select.select_option', {'option': 'Aggiorna Elenco Entità Temperatura Esterna'}, {'entity_id': [c.N('select.vmc_master_selected_temp_external_entity')]})
    r.verifica()
    if r.prova((k0770, )):
        await r.sotto(s1353)


async def s1353(r):
    # script vmc_master_aggiorna_elenco_entita_temperatura_esterna > 2 choose 0 > 1 choose 0 > 1 then
    c, V = r.c, r.V
    await r.servizio('persistent_notification.create', {'notification_id': c.N('vmc_master_aggiorna_entita_temperatura_esterna'), 'title': Modello(M.m0820), 'message': "Aggiornare Manualmente l'Entità Temperatura Esterna"})


async def s1354(r):
    # script vmc_master_aggiorna_elenco_entita_temperatura_esterna > 2 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m1017)}, {'entity_id': [c.N('input_text.vmc_master_last_temp_external_entity')]})


async def s1355(r):
    # script vmc_master_aggiorna_elenco_entita_temperatura_esterna > 2 choose 1
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m1017)}, {'entity_id': [c.N('input_text.vmc_master_last_temp_external_entity')]})
    await r.servizio('persistent_notification.dismiss', {'notification_id': c.N('vmc_master_aggiorna_entita_temperatura_esterna')})


async def s1356(r):
    # script vmc_master_aggiorna_elenco_entita_temperatura_interna
    c, V = r.c, r.V
    await r.servizio('input_select.set_options', {'options': Modello(M.m1020)}, {'entity_id': [c.N('select.vmc_master_selected_temp_internal_entity')]})
    await r.pausa(timedelta(days=0, seconds=2, microseconds=0))
    r.verifica()
    if r.prova((k0778, )):
        await r.sotto(s1357)
    elif r.prova((k0777, )):
        await r.sotto(s1362)
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('select.vmc_master_selected_temp_internal_entity'), c.N('input_text.vmc_master_last_temp_internal_entity')]})


async def s1357(r):
    # script vmc_master_aggiorna_elenco_entita_temperatura_interna > 2 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0774, )):
        await r.sotto(s1358)
    r.verifica()
    if r.prova((k0776, )):
        await r.sotto(s1359)
    r.verifica()
    if r.prova((k0777, )):
        await r.sotto(s1361)


async def s1358(r):
    # script vmc_master_aggiorna_elenco_entita_temperatura_interna > 2 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_select.select_option', {'option': Modello(M.m1021)}, {'entity_id': [c.N('select.vmc_master_selected_temp_internal_entity')]})
    await r.servizio('persistent_notification.dismiss', {'notification_id': c.N('vmc_master_aggiorna_entita_temperatura_interna')})


async def s1359(r):
    # script vmc_master_aggiorna_elenco_entita_temperatura_interna > 2 choose 0 > 1 choose 0
    c, V = r.c, r.V
    await r.servizio('input_select.select_option', {'option': 'Aggiorna Elenco Entità Temperatura Interna'}, {'entity_id': [c.N('select.vmc_master_selected_temp_internal_entity')]})
    r.verifica()
    if r.prova((k0775, )):
        await r.sotto(s1360)


async def s1360(r):
    # script vmc_master_aggiorna_elenco_entita_temperatura_interna > 2 choose 0 > 1 choose 0 > 1 then
    c, V = r.c, r.V
    await r.servizio('persistent_notification.create', {'notification_id': c.N('vmc_master_aggiorna_entita_temperatura_interna'), 'title': Modello(M.m0820), 'message': "Aggiornare Manualmente l'Entità Temperatura Interna"})


async def s1361(r):
    # script vmc_master_aggiorna_elenco_entita_temperatura_interna > 2 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m1025)}, {'entity_id': [c.N('input_text.vmc_master_last_temp_internal_entity')]})


async def s1362(r):
    # script vmc_master_aggiorna_elenco_entita_temperatura_interna > 2 choose 1
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m1025)}, {'entity_id': [c.N('input_text.vmc_master_last_temp_internal_entity')]})
    await r.servizio('persistent_notification.dismiss', {'notification_id': c.N('vmc_master_aggiorna_entita_temperatura_interna')})


async def s1363(r):
    # script vmc_master_aggiorna_elenco_entita_umidita_esterna
    c, V = r.c, r.V
    await r.servizio('input_select.set_options', {'options': Modello(M.m1028)}, {'entity_id': [c.N('select.vmc_master_selected_humidity_external_entity')]})
    await r.pausa(timedelta(days=0, seconds=2, microseconds=0))
    r.verifica()
    if r.prova((k0783, )):
        await r.sotto(s1364)
    elif r.prova((k0782, )):
        await r.sotto(s1369)
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('select.vmc_master_selected_humidity_external_entity'), c.N('input_text.vmc_master_last_humidity_external_entity')]})


async def s1364(r):
    # script vmc_master_aggiorna_elenco_entita_umidita_esterna > 2 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0779, )):
        await r.sotto(s1365)
    r.verifica()
    if r.prova((k0781, )):
        await r.sotto(s1366)
    r.verifica()
    if r.prova((k0782, )):
        await r.sotto(s1368)


async def s1365(r):
    # script vmc_master_aggiorna_elenco_entita_umidita_esterna > 2 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_select.select_option', {'option': Modello(M.m1029)}, {'entity_id': [c.N('select.vmc_master_selected_humidity_external_entity')]})
    await r.servizio('persistent_notification.dismiss', {'notification_id': c.N('vmc_master_aggiorna_entita_umidita_esterna')})


async def s1366(r):
    # script vmc_master_aggiorna_elenco_entita_umidita_esterna > 2 choose 0 > 1 choose 0
    c, V = r.c, r.V
    await r.servizio('input_select.select_option', {'option': 'Aggiorna Elenco Entità Umidità Esterna'}, {'entity_id': [c.N('select.vmc_master_selected_humidity_external_entity')]})
    r.verifica()
    if r.prova((k0780, )):
        await r.sotto(s1367)


async def s1367(r):
    # script vmc_master_aggiorna_elenco_entita_umidita_esterna > 2 choose 0 > 1 choose 0 > 1 then
    c, V = r.c, r.V
    await r.servizio('persistent_notification.create', {'notification_id': c.N('vmc_master_aggiorna_entita_umidita_esterna'), 'title': Modello(M.m0820), 'message': "Aggiornare Manualmente l'Entità Umidità Esterna"})


async def s1368(r):
    # script vmc_master_aggiorna_elenco_entita_umidita_esterna > 2 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m1033)}, {'entity_id': [c.N('input_text.vmc_master_last_humidity_external_entity')]})


async def s1369(r):
    # script vmc_master_aggiorna_elenco_entita_umidita_esterna > 2 choose 1
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m1033)}, {'entity_id': [c.N('input_text.vmc_master_last_humidity_external_entity')]})
    await r.servizio('persistent_notification.dismiss', {'notification_id': c.N('vmc_master_aggiorna_entita_umidita_esterna')})


async def s1370(r):
    # script vmc_master_aggiorna_elenco_entita_umidita_interna
    c, V = r.c, r.V
    await r.servizio('input_select.set_options', {'options': Modello(M.m1036)}, {'entity_id': [c.N('select.vmc_master_selected_humidity_internal_entity')]})
    await r.pausa(timedelta(days=0, seconds=2, microseconds=0))
    r.verifica()
    if r.prova((k0788, )):
        await r.sotto(s1371)
    elif r.prova((k0787, )):
        await r.sotto(s1376)
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('select.vmc_master_selected_humidity_internal_entity'), c.N('input_text.vmc_master_last_humidity_internal_entity')]})


async def s1371(r):
    # script vmc_master_aggiorna_elenco_entita_umidita_interna > 2 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0784, )):
        await r.sotto(s1372)
    r.verifica()
    if r.prova((k0786, )):
        await r.sotto(s1373)
    r.verifica()
    if r.prova((k0787, )):
        await r.sotto(s1375)


async def s1372(r):
    # script vmc_master_aggiorna_elenco_entita_umidita_interna > 2 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_select.select_option', {'option': Modello(M.m1037)}, {'entity_id': [c.N('select.vmc_master_selected_humidity_internal_entity')]})
    await r.servizio('persistent_notification.dismiss', {'notification_id': c.N('vmc_master_aggiorna_entita_umidita_interna')})


async def s1373(r):
    # script vmc_master_aggiorna_elenco_entita_umidita_interna > 2 choose 0 > 1 choose 0
    c, V = r.c, r.V
    await r.servizio('input_select.select_option', {'option': 'Aggiorna Elenco Entità Umidità Interna'}, {'entity_id': [c.N('select.vmc_master_selected_humidity_internal_entity')]})
    r.verifica()
    if r.prova((k0785, )):
        await r.sotto(s1374)


async def s1374(r):
    # script vmc_master_aggiorna_elenco_entita_umidita_interna > 2 choose 0 > 1 choose 0 > 1 then
    c, V = r.c, r.V
    await r.servizio('persistent_notification.create', {'notification_id': c.N('vmc_master_aggiorna_entita_umidita_interna'), 'title': Modello(M.m0820), 'message': "Aggiornare Manualmente l'Entità Umidità Interna"})


async def s1375(r):
    # script vmc_master_aggiorna_elenco_entita_umidita_interna > 2 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m1041)}, {'entity_id': [c.N('input_text.vmc_master_last_humidity_internal_entity')]})


async def s1376(r):
    # script vmc_master_aggiorna_elenco_entita_umidita_interna > 2 choose 1
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m1041)}, {'entity_id': [c.N('input_text.vmc_master_last_humidity_internal_entity')]})
    await r.servizio('persistent_notification.dismiss', {'notification_id': c.N('vmc_master_aggiorna_entita_umidita_interna')})


async def s1377(r):
    # script vmc_master_aggiorna_elenco_entita_co2_interna
    c, V = r.c, r.V
    await r.servizio('input_select.set_options', {'options': Modello(M.m1044)}, {'entity_id': [c.N('select.vmc_master_selected_co2_internal_entity')]})
    await r.pausa(timedelta(days=0, seconds=2, microseconds=0))
    r.verifica()
    if r.prova((k0793, )):
        await r.sotto(s1378)
    elif r.prova((k0792, )):
        await r.sotto(s1383)
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('select.vmc_master_selected_co2_internal_entity'), c.N('input_text.vmc_master_last_co2_internal_entity')]})


async def s1378(r):
    # script vmc_master_aggiorna_elenco_entita_co2_interna > 2 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0789, )):
        await r.sotto(s1379)
    r.verifica()
    if r.prova((k0791, )):
        await r.sotto(s1380)
    r.verifica()
    if r.prova((k0792, )):
        await r.sotto(s1382)


async def s1379(r):
    # script vmc_master_aggiorna_elenco_entita_co2_interna > 2 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_select.select_option', {'option': Modello(M.m1045)}, {'entity_id': [c.N('select.vmc_master_selected_co2_internal_entity')]})
    await r.servizio('persistent_notification.dismiss', {'notification_id': c.N('vmc_master_aggiorna_entita_co2_interna')})


async def s1380(r):
    # script vmc_master_aggiorna_elenco_entita_co2_interna > 2 choose 0 > 1 choose 0
    c, V = r.c, r.V
    await r.servizio('input_select.select_option', {'option': 'Aggiorna Elenco Entità CO₂ Interna'}, {'entity_id': [c.N('select.vmc_master_selected_co2_internal_entity')]})
    r.verifica()
    if r.prova((k0790, )):
        await r.sotto(s1381)


async def s1381(r):
    # script vmc_master_aggiorna_elenco_entita_co2_interna > 2 choose 0 > 1 choose 0 > 1 then
    c, V = r.c, r.V
    await r.servizio('persistent_notification.create', {'notification_id': c.N('vmc_master_aggiorna_entita_co2_interna'), 'title': Modello(M.m0820), 'message': "Aggiornare Manualmente l'Entità CO2 Interna"})


async def s1382(r):
    # script vmc_master_aggiorna_elenco_entita_co2_interna > 2 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m1049)}, {'entity_id': [c.N('input_text.vmc_master_last_co2_internal_entity')]})


async def s1383(r):
    # script vmc_master_aggiorna_elenco_entita_co2_interna > 2 choose 1
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m1049)}, {'entity_id': [c.N('input_text.vmc_master_last_co2_internal_entity')]})
    await r.servizio('persistent_notification.dismiss', {'notification_id': c.N('vmc_master_aggiorna_entita_co2_interna')})


async def s1384(r):
    # script vmc_master_aggiorna_elenco_entita_notifica_dispositivo
    c, V = r.c, r.V
    await r.servizio('input_select.set_options', {'options': Modello(M.m1052)}, {'entity_id': [c.N('select.vmc_master_selected_notification_device')]})
    await r.pausa(timedelta(days=0, seconds=2, microseconds=0))
    r.verifica()
    if r.prova((k0799, )):
        await r.sotto(s1385)
    elif r.prova((k0798, )):
        await r.sotto(s1392)
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('select.vmc_master_selected_notification_device'), c.N('input_text.vmc_master_last_notification_device')]})


async def s1385(r):
    # script vmc_master_aggiorna_elenco_entita_notifica_dispositivo > 2 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0794, )):
        await r.sotto(s1386)
    r.verifica()
    if r.prova((k0797, )):
        await r.sotto(s1387)
    r.verifica()
    if r.prova((k0798, )):
        await r.sotto(s1391)


async def s1386(r):
    # script vmc_master_aggiorna_elenco_entita_notifica_dispositivo > 2 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_select.select_option', {'option': Modello(M.m1053)}, {'entity_id': [c.N('select.vmc_master_selected_notification_device')]})
    await r.servizio('persistent_notification.dismiss', {'notification_id': c.N('vmc_master_aggiorna_entita_dispositivo_notifica')})


async def s1387(r):
    # script vmc_master_aggiorna_elenco_entita_notifica_dispositivo > 2 choose 0 > 1 choose 0
    c, V = r.c, r.V
    await r.servizio('input_select.select_option', {'option': 'Aggiorna Elenco Dispositivi per Invio Notifica'}, {'entity_id': [c.N('select.vmc_master_selected_notification_device')]})
    r.verifica()
    if r.prova((k0796, )):
        await r.sotto(s1388)


async def s1388(r):
    # script vmc_master_aggiorna_elenco_entita_notifica_dispositivo > 2 choose 0 > 1 choose 0 > 1 then
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0795, )):
        await r.sotto(s1389)
    else:
        await r.sotto(s1390)


async def s1389(r):
    # script vmc_master_aggiorna_elenco_entita_notifica_dispositivo > 2 choose 0 > 1 choose 0 > 1 then > 0 then
    c, V = r.c, r.V
    await r.servizio('persistent_notification.create', {'notification_id': c.N('vmc_master_aggiorna_entita_dispositivo_notifica'), 'title': Modello(M.m0820), 'message': "Aggiornare Manualmente l'Entità Dispositivo di Notifica"})


async def s1390(r):
    # script vmc_master_aggiorna_elenco_entita_notifica_dispositivo > 2 choose 0 > 1 choose 0 > 1 then > 0 else
    c, V = r.c, r.V
    await r.servizio('persistent_notification.create', {'notification_id': c.N('vmc_master_aggiorna_entita_dispositivo_notifica'), 'title': Modello(M.m0820), 'message': "Nessun cellulare con l'app Home Assistant: installare l'app sul cellulare, accedere a Home Assistant e poi scegliere il cellulare nella finestra «Opzioni - Sensori da Selezionare», «Seleziona Dispositivo per Invio Notifica»"})


async def s1391(r):
    # script vmc_master_aggiorna_elenco_entita_notifica_dispositivo > 2 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m1058)}, {'entity_id': [c.N('input_text.vmc_master_last_notification_device')]})


async def s1392(r):
    # script vmc_master_aggiorna_elenco_entita_notifica_dispositivo > 2 choose 1
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m1058)}, {'entity_id': [c.N('input_text.vmc_master_last_notification_device')]})
    await r.servizio('persistent_notification.dismiss', {'notification_id': c.N('vmc_master_aggiorna_entita_dispositivo_notifica')})


async def s1393(r):
    # script vmc_master_aggiorna_elenco_entita_media_player
    c, V = r.c, r.V
    await r.servizio('input_select.set_options', {'options': Modello(M.m1061)}, {'entity_id': [c.N('select.vmc_master_selected_media_player_entity')]})
    await r.pausa(timedelta(days=0, seconds=2, microseconds=0))
    r.verifica()
    if r.prova((k0804, )):
        await r.sotto(s1394)
    elif r.prova((k0803, )):
        await r.sotto(s1401)
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('select.vmc_master_selected_media_player_entity'), c.N('input_text.vmc_master_last_media_player_entity')]})


async def s1394(r):
    # script vmc_master_aggiorna_elenco_entita_media_player > 2 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0800, )):
        await r.sotto(s1395)
    r.verifica()
    if r.prova((k0802, )):
        await r.sotto(s1396)
    r.verifica()
    if r.prova((k0803, )):
        await r.sotto(s1400)


async def s1395(r):
    # script vmc_master_aggiorna_elenco_entita_media_player > 2 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_select.select_option', {'option': Modello(M.m1062)}, {'entity_id': [c.N('select.vmc_master_selected_media_player_entity')]})
    await r.servizio('persistent_notification.dismiss', {'notification_id': c.N('vmc_master_aggiorna_entita_media_player')})


async def s1396(r):
    # script vmc_master_aggiorna_elenco_entita_media_player > 2 choose 0 > 1 choose 0
    c, V = r.c, r.V
    await r.servizio('input_select.select_option', {'option': 'Aggiorna Elenco Media Player'}, {'entity_id': [c.N('select.vmc_master_selected_media_player_entity')]})
    r.verifica()
    if r.prova((k0796, )):
        await r.sotto(s1397)


async def s1397(r):
    # script vmc_master_aggiorna_elenco_entita_media_player > 2 choose 0 > 1 choose 0 > 1 then
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0801, )):
        await r.sotto(s1398)
    else:
        await r.sotto(s1399)


async def s1398(r):
    # script vmc_master_aggiorna_elenco_entita_media_player > 2 choose 0 > 1 choose 0 > 1 then > 0 then
    c, V = r.c, r.V
    await r.servizio('persistent_notification.create', {'notification_id': c.N('vmc_master_aggiorna_entita_media_player'), 'title': Modello(M.m0820), 'message': "Aggiornare Manualmente l'Entità Media Player"})


async def s1399(r):
    # script vmc_master_aggiorna_elenco_entita_media_player > 2 choose 0 > 1 choose 0 > 1 then > 0 else
    c, V = r.c, r.V
    await r.servizio('persistent_notification.create', {'notification_id': c.N('vmc_master_aggiorna_entita_media_player'), 'title': Modello(M.m0820), 'message': 'Nessun media player in Home Assistant: aggiungere il media player (per esempio un altoparlante smart) a Home Assistant e poi sceglierlo nella finestra «Opzioni - Audio», «Seleziona Media Player»'})


async def s1400(r):
    # script vmc_master_aggiorna_elenco_entita_media_player > 2 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m1066)}, {'entity_id': [c.N('input_text.vmc_master_last_media_player_entity')]})


async def s1401(r):
    # script vmc_master_aggiorna_elenco_entita_media_player > 2 choose 1
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m1066)}, {'entity_id': [c.N('input_text.vmc_master_last_media_player_entity')]})
    await r.servizio('persistent_notification.dismiss', {'notification_id': c.N('vmc_master_aggiorna_entita_media_player')})


async def s1402(r):
    # script vmc_master_notifica_errore_temp_esterna
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0805, )):
        await r.sotto(s1403)


async def s1403(r):
    # script vmc_master_notifica_errore_temp_esterna > 0 choose 0
    c, V = r.c, r.V
    await r.servizio(Modello(M.m1069), {'title': Modello(M.m1070), 'message': Modello(M.m1071)})


async def s1404(r):
    # script vmc_master_notifica_errore_temp_interna
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0805, )):
        await r.sotto(s1405)


async def s1405(r):
    # script vmc_master_notifica_errore_temp_interna > 0 choose 0
    c, V = r.c, r.V
    await r.servizio(Modello(M.m1069), {'title': Modello(M.m1070), 'message': Modello(M.m1073)})


async def s1406(r):
    # script vmc_master_notifica_errore_umidita_esterna
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0805, )):
        await r.sotto(s1407)


async def s1407(r):
    # script vmc_master_notifica_errore_umidita_esterna > 0 choose 0
    c, V = r.c, r.V
    await r.servizio(Modello(M.m1069), {'title': Modello(M.m1070), 'message': Modello(M.m1074)})


async def s1408(r):
    # script vmc_master_notifica_errore_umidita_interna
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0805, )):
        await r.sotto(s1409)


async def s1409(r):
    # script vmc_master_notifica_errore_umidita_interna > 0 choose 0
    c, V = r.c, r.V
    await r.servizio(Modello(M.m1069), {'title': Modello(M.m1070), 'message': Modello(M.m1075)})


async def s1410(r):
    # script vmc_master_notifica_errore_co2_interna
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0805, )):
        await r.sotto(s1411)


async def s1411(r):
    # script vmc_master_notifica_errore_co2_interna > 0 choose 0
    c, V = r.c, r.V
    await r.servizio(Modello(M.m1069), {'title': Modello(M.m1070), 'message': Modello(M.m1076)})


async def s1412(r):
    # script vmc_master_notifica_cambio_filtro
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0805, )):
        await r.sotto(s1413)


async def s1413(r):
    # script vmc_master_notifica_cambio_filtro > 0 choose 0
    c, V = r.c, r.V
    await r.servizio(Modello(M.m1069), {'title': Modello(M.m1070), 'message': Modello(M.m1077)})


async def s1414(r):
    # script vmc_master_notifica_velocita_0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0806, )):
        await r.sotto(s1415)


async def s1415(r):
    # script vmc_master_notifica_velocita_0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio(Modello(M.m1069), {'title': Modello(M.m1070), 'message': Modello(M.m1078)})


async def s1416(r):
    # script vmc_master_notifica_velocita_diversa_da_0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0807, )):
        await r.sotto(s1417)


async def s1417(r):
    # script vmc_master_notifica_velocita_diversa_da_0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio(Modello(M.m1069), {'title': Modello(M.m1070), 'message': Modello(M.m1078)})


async def s1418(r):
    # script vmc_master_notifica_errore_media_player
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0808, )):
        await r.sotto(s1419)


async def s1419(r):
    # script vmc_master_notifica_errore_media_player > 0 choose 0
    c, V = r.c, r.V
    await r.servizio(Modello(M.m1069), {'title': Modello(M.m1070), 'message': Modello(M.m1081)})


async def s1420(r):
    # script vmc_master_reset_filtro_vmc
    c, V = r.c, r.V
    await r.servizio('motore_timer.start', None, {'entity_id': [c.N('timer.vmc_master_countdown_script_reset_filtro')]})
    await r.servizio(c.N('shell_command.vmc_master_reset_filtro'))
    await r.pausa(timedelta(days=0, seconds=5, microseconds=0))
    await r.servizio('motore_timer.cancel', None, {'entity_id': [c.N('timer.vmc_master_countdown_script_reset_filtro')]})


async def s1421(r):
    # script vmc_master_pulisci_cronologia_audio
    c, V = r.c, r.V
    await r.servizio('tts.clear_cache')
    await r.pausa(timedelta(days=0, seconds=2, microseconds=0))


async def s1422(r):
    # script vmc_master_pulisci_cronologia_entita
    c, V = r.c, r.V
    await r.servizio('recorder.purge_entities', {'keep_days': 0, 'entity_id': [c.N('automation.vmc_master_aggiorna_aria_scambiata_e_gestisci_countdown'), c.N('automation.automazione_vmc_master'), c.N('automation.vmc_master_riepilogo_audio_avvio'), c.N('automation.vmc_master_audio_allerte_e_stato'), c.N('automation.vmc_master_riallineamento_allerte_al_riavvio'), c.N('automation.vmc_master_countdown_attese_automazione'), c.N('automation.vmc_master_inizializza_tempi_di_attesa'), c.N('automation.vmc_master_countdown_letture_vmc'), c.N('automation.vmc_master_esclusivita_finestre_opzioni'), c.N('automation.vmc_master_registro_comandi_e_scelte'), c.N('automation.vmc_master_rimando_della_scelta'), c.N('automation.vmc_master_letture_ravvicinate'), c.N('automation.vmc_master_ripartenza_della_vmc'), c.N('switch.vmc_master_opzione_finestra_prossime_letture'), c.N('timer.vmc_master_lettura_ping'), c.N('timer.vmc_master_lettura_ventilazione'), c.N('timer.vmc_master_lettura_ambientali'), c.N('timer.vmc_master_lettura_lan'), c.N('timer.vmc_master_lettura_nome'), c.N('timer.vmc_master_countdown_script_agg_sensori'), c.N('timer.vmc_master_countdown_script_panic_button'), c.N('timer.vmc_master_countdown_script_inizializzazione'), c.N('timer.vmc_master_countdown_script_reset_filtro'), c.N('timer.vmc_master_countdown_avvio_home_assistant'), c.N('timer.vmc_master_countdown_riattivazione_allerte'), c.N('timer.vmc_master_countdown_fase_allerte'), c.N('script.vmc_master_ripristina_tempi_attesa'), c.N('sensor.vmc_master_velocita_registrata'), c.N('binary_sensor.vmc_master_tasto_velocita_0'), c.N('binary_sensor.vmc_master_tasto_velocita_1'), c.N('binary_sensor.vmc_master_tasto_velocita_2'), c.N('binary_sensor.vmc_master_tasto_velocita_3'), c.N('binary_sensor.vmc_master_tasto_velocita_4'), c.N('binary_sensor.vmc_master_tasto_notturna'), c.N('binary_sensor.vmc_master_tasto_iperventilazione'), c.N('binary_sensor.vmc_master_tasto_free_heating'), c.N('binary_sensor.vmc_master_tasto_free_cooling'), c.N('binary_sensor.vmc_master_tasto_free_cool_heat'), c.N('binary_sensor.vmc_master_tasto_sensori_on'), c.N('binary_sensor.vmc_master_tasto_sensori_off'), c.N('binary_sensor.vmc_master_tasto_led_pannello_on'), c.N('binary_sensor.vmc_master_tasto_led_pannello_off'), c.N('binary_sensor.vmc_master_black_out_rilevato'), c.N('binary_sensor.vmc_master_attese_inizializzate'), c.N('binary_sensor.vmc_master_opzione_finestra_tempi_attesa'), c.N('timer.vmc_master_countdown_pdr_cambio'), c.N('timer.vmc_master_countdown_pdr_ripristino'), c.N('timer.vmc_master_countdown_free_heating_annullamento'), c.N('timer.vmc_master_countdown_free_heating_sospensione'), c.N('timer.vmc_master_countdown_free_heating_ripristino'), c.N('timer.vmc_master_countdown_free_cooling_annullamento'), c.N('timer.vmc_master_countdown_free_cooling_sospensione'), c.N('timer.vmc_master_countdown_free_cooling_ripristino'), c.N('timer.vmc_master_countdown_inquinanti_avvio'), c.N('timer.vmc_master_countdown_inquinanti_fine'), c.N('timer.vmc_master_countdown_inquinanti_memoria'), c.N('timer.vmc_master_countdown_umidita_avvio'), c.N('timer.vmc_master_countdown_umidita_fine'), c.N('timer.vmc_master_countdown_umidita_memoria'), c.N('timer.vmc_master_countdown_delta_avvio'), c.N('timer.vmc_master_countdown_delta_fine'), c.N('timer.vmc_master_countdown_delta_memoria'), c.N('timer.vmc_master_countdown_blackout_rilevazione'), c.N('timer.vmc_master_countdown_blackout_ripristino'), c.N('timer.vmc_master_countdown_calendario_inizio'), c.N('timer.vmc_master_countdown_calendario_fine'), c.N('timer.vmc_master_countdown_avvisi'), c.N('input_text.vmc_master_countdown_pdr_cambio'), c.N('input_text.vmc_master_countdown_pdr_ripristino'), c.N('input_text.vmc_master_countdown_free_heating_annullamento'), c.N('input_text.vmc_master_countdown_free_heating_sospensione'), c.N('input_text.vmc_master_countdown_free_heating_ripristino'), c.N('input_text.vmc_master_countdown_free_cooling_annullamento'), c.N('input_text.vmc_master_countdown_free_cooling_sospensione'), c.N('input_text.vmc_master_countdown_free_cooling_ripristino'), c.N('input_text.vmc_master_countdown_inquinanti_avvio'), c.N('input_text.vmc_master_countdown_inquinanti_fine'), c.N('input_text.vmc_master_countdown_inquinanti_memoria'), c.N('input_text.vmc_master_countdown_umidita_avvio'), c.N('input_text.vmc_master_countdown_umidita_fine'), c.N('input_text.vmc_master_countdown_umidita_memoria'), c.N('input_text.vmc_master_countdown_delta_avvio'), c.N('input_text.vmc_master_countdown_delta_fine'), c.N('input_text.vmc_master_countdown_delta_memoria'), c.N('input_text.vmc_master_countdown_blackout_rilevazione'), c.N('input_text.vmc_master_countdown_blackout_ripristino'), c.N('input_text.vmc_master_countdown_calendario_inizio'), c.N('input_text.vmc_master_countdown_calendario_fine'), c.N('input_text.vmc_master_countdown_avvisi'), c.N('input_text.vmc_master_ultima_scelta_utente'), c.N('input_text.vmc_master_ultimi_comandi_automazione'), c.N('input_text.vmc_master_ultime_letture_velocita'), c.N('input_text.vmc_master_comandi_in_viaggio'), c.N('sensor.vmc_master_comando_non_eseguito'), c.N('input_text.vmc_master_ultime_aperture_finestra_opzioni'), c.N('input_number.vmc_master_attesa_pdr_cambio'), c.N('input_number.vmc_master_attesa_pdr_cambio_inquinanti'), c.N('input_number.vmc_master_attesa_pdr_ripristino'), c.N('input_number.vmc_master_attesa_pdr_ripristino_inquinanti'), c.N('input_number.vmc_master_attesa_free_sospensione'), c.N('input_number.vmc_master_attesa_free_sospensione_inquinanti'), c.N('input_number.vmc_master_attesa_free_ripristino'), c.N('input_number.vmc_master_attesa_free_ripristino_inquinanti'), c.N('input_number.vmc_master_attesa_blackout_rilevazione'), c.N('input_number.vmc_master_attesa_blackout_ripristino'), c.N('input_number.vmc_master_attesa_calendario_inizio'), c.N('input_number.vmc_master_attesa_calendario_fine'), c.N('input_number.vmc_master_attesa_avvisi'), c.N('input_number.vmc_master_attesa_inquinanti_avvio'), c.N('input_number.vmc_master_attesa_inquinanti_avvio_spia_pdr'), c.N('input_number.vmc_master_attesa_inquinanti_fine'), c.N('input_number.vmc_master_attesa_inquinanti_memoria'), c.N('input_number.vmc_master_attesa_free_annullamento'), c.N('input_number.vmc_master_attesa_umidita_avvio'), c.N('input_number.vmc_master_attesa_umidita_fine'), c.N('input_number.vmc_master_attesa_umidita_memoria'), c.N('input_number.vmc_master_attesa_delta_avvio'), c.N('input_number.vmc_master_attesa_delta_fine'), c.N('input_number.vmc_master_attesa_delta_memoria'), c.N('sensor.vmc_master_temperatura_esterna_selezionata'), c.N('sensor.vmc_master_temperatura_interna_selezionata'), c.N('sensor.vmc_master_umidita_esterna_selezionata'), c.N('sensor.vmc_master_umidita_interna_selezionata'), c.N('sensor.vmc_master_co2_interna_selezionata'), c.N('sensor.vmc_master_status_ip'), c.N('sensor.vmc_master_status_ventola'), c.N('sensor.vmc_master_sensori'), c.N('sensor.vmc_master_nome'), c.N('sensor.vmc_master_lan'), c.N('sensor.vmc_master_status_ventola_memorizzata'), c.N('sensor.vmc_master_sensori_memorizzata'), c.N('sensor.vmc_master_nome_memorizzata'), c.N('sensor.vmc_master_versione_repository'), c.N('sensor.vmc_master_versione_corrente'), c.N('sensor.vmc_master_ip'), c.N('sensor.vmc_master_status_ip_interfaccia'), c.N('sensor.vmc_master_nome_status'), c.N('sensor.vmc_master_status_ventola_lettura_codice'), c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'), c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia'), c.N('sensor.vmc_master_status_sensori_lettura_codice_interpretato'), c.N('sensor.vmc_master_status_led_pannello_lettura_codice_interpretato'), c.N('sensor.vmc_master_temp_esterna_positivo_negativo'), c.N('sensor.vmc_master_temp_interna_positivo_negativo'), c.N('sensor.vmc_master_temp_esterna_status'), c.N('sensor.vmc_master_temp_esterna_status_senza_offset'), c.N('sensor.vmc_master_temp_interna_status'), c.N('sensor.vmc_master_temp_interna_status_senza_offset'), c.N('sensor.vmc_master_umidita_esterna_status'), c.N('sensor.vmc_master_umidita_interna_status'), c.N('sensor.vmc_master_umidita_interna_status_senza_offset'), c.N('sensor.vmc_master_co2_status'), c.N('sensor.vmc_master_co2_status_senza_offset'), c.N('sensor.vmc_master_voc_status'), c.N('sensor.vmc_master_voc_status_senza_offset'), c.N('sensor.vmc_master_umidita_interna_status_verifica_soglia_valore'), c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto_valore'), c.N('sensor.vmc_master_punto_di_rugiada_valore'), c.N('sensor.vmc_master_umidita_interna_status_verifica_soglia'), c.N('sensor.vmc_master_co2_status_verifica_soglia'), c.N('sensor.vmc_master_voc_status_verifica_soglia'), c.N('sensor.vmc_master_congelamento_verifica_soglia'), c.N('sensor.vmc_master_delta_temp_verifica_soglia'), c.N('sensor.vmc_master_punto_di_rugiada_interno'), c.N('sensor.vmc_master_punto_di_rugiada_esterno'), c.N('sensor.vmc_master_punto_di_rugiada_interno_esterno_non_calcolabile'), c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto'), c.N('sensor.vmc_master_umidita_assoluta_interna'), c.N('sensor.vmc_master_umidita_assoluta_esterna'), c.N('sensor.vmc_master_temp_esterna_status_grafico'), c.N('sensor.vmc_master_temp_interna_status_grafico'), c.N('sensor.vmc_master_umidita_esterna_status_grafico'), c.N('sensor.vmc_master_umidita_interna_status_grafico'), c.N('sensor.vmc_master_co2_status_grafico'), c.N('sensor.vmc_master_voc_status_grafico'), c.N('sensor.vmc_master_punto_di_rugiada_esterno_grafico'), c.N('sensor.vmc_master_punto_di_rugiada_interno_grafico'), c.N('sensor.vmc_master_punto_di_rugiada_valore_grafico'), c.N('sensor.vmc_master_umidita_assoluta_esterna_grafico'), c.N('sensor.vmc_master_umidita_assoluta_interna_grafico'), c.N('sensor.vmc_master_temp_esterna_status_senza_offset_grafico'), c.N('sensor.vmc_master_temp_interna_status_senza_offset_grafico'), c.N('sensor.vmc_master_umidita_interna_status_senza_offset_grafico'), c.N('sensor.vmc_master_co2_status_senza_offset_grafico'), c.N('sensor.vmc_master_voc_status_senza_offset_grafico'), c.N('sensor.vmc_master_calcolo_confort_interno'), c.N('sensor.vmc_master_status_portata_ventola_lettura_codice_interpretato'), c.N('sensor.vmc_master_status_calcolo_portata_ventola'), c.N('sensor.vmc_master_alert_monitoraggio_umidita'), c.N('sensor.vmc_master_alert_monitoraggio_co2'), c.N('sensor.vmc_master_alert_monitoraggio_voc'), c.N('sensor.vmc_master_alert_monitoraggio_pdr'), c.N('sensor.vmc_master_alert_monitoraggio_congelamento'), c.N('sensor.vmc_master_alert_monitoraggio_delta'), c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling'), c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi'), c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_disabilitato'), c.N('sensor.vmc_master_alert_monitoraggio_offset_tutti_min'), c.N('sensor.vmc_master_alert_monitoraggio_black_out'), c.N('sensor.vmc_master_alert_monitoraggio_totale'), c.N('sensor.vmc_master_spia_pannello_alert_monitoraggio_totale'), c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_interfaccia'), c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2_interfaccia'), c.N('sensor.vmc_master_status_spegnimento_vmc_tramite_calendario_interfaccia'), c.N('sensor.vmc_master_status_spegnimento_vmc_tramite_calendario_2_interfaccia'), c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario'), c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2'), c.N('sensor.vmc_master_status_spegnimento_vmc_tramite_calendario'), c.N('sensor.vmc_master_status_spegnimento_vmc_tramite_calendario_2'), c.N('sensor.vmc_master_status_check_freeheating_freecooling'), c.N('sensor.vmc_master_status_freeheating'), c.N('sensor.vmc_master_status_freecooling'), c.N('sensor.vmc_master_status_mese_corrente_freeheating_o_freecooling'), c.N('sensor.vmc_master_speed_1_fascia_calendario'), c.N('sensor.vmc_master_speed_2_fascia_calendario'), c.N('sensor.vmc_master_mese_1_fascia_freeheating'), c.N('sensor.vmc_master_mese_2_fascia_freeheating'), c.N('sensor.vmc_master_mese_1_fascia_freecooling'), c.N('sensor.vmc_master_mese_2_fascia_freecooling'), c.N('sensor.vmc_master_status_calcolo_aria_scambiata_totale'), c.N('sensor.vmc_master_cicli_ricambio_aria'), c.N('sensor.vmc_master_tempo_mancante_ricambio'), c.N('sensor.vmc_master_temp_interna_numeric'), c.N('sensor.vmc_master_hum_interna_numeric'), c.N('sensor.vmc_master_calcolo_rischio_muffa_4w'), c.N('sensor.vmc_master_calcolo_rischio_muffa_8w'), c.N('sensor.vmc_master_calcolo_rischio_muffa_12w'), c.N('sensor.vmc_master_temp_interna_media_4w'), c.N('sensor.vmc_master_temp_interna_media_8w'), c.N('sensor.vmc_master_temp_interna_media_12w'), c.N('sensor.vmc_master_hum_interna_media_4w'), c.N('sensor.vmc_master_hum_interna_media_8w'), c.N('sensor.vmc_master_hum_interna_media_12w'), c.N('sensor.vmc_master_rischio_muffa_giorni_dati'), c.N('sensor.vmc_master_stato_led_interfaccia'), c.N('sensor.vmc_master_alert_avvio_interfaccia'), c.N('sensor.vmc_master_trend_muffa'), c.N('sensor.vmc_master_trend_muffa_level'), c.N('sensor.vmc_master_trend_muffa_level_numeric'), c.N('text.vmc_master_nome_da_inserire'), c.N('input_text.vmc_master_last_temp_external_entity'), c.N('input_text.vmc_master_last_temp_internal_entity'), c.N('input_text.vmc_master_last_humidity_external_entity'), c.N('input_text.vmc_master_last_humidity_internal_entity'), c.N('input_text.vmc_master_last_co2_internal_entity'), c.N('input_text.vmc_master_last_notification_device'), c.N('input_text.vmc_master_tempo_mancante_reset'), c.N('input_text.vmc_master_velocita_precedente'), c.N('input_text.vmc_master_data_totali_aria_scambiata'), c.N('input_text.vmc_master_last_media_player_entity'), c.N('select.vmc_master_speed_1_fascia_calendario'), c.N('select.vmc_master_speed_2_fascia_calendario'), c.N('select.vmc_master_mese_1_fascia_freeheating'), c.N('select.vmc_master_mese_2_fascia_freeheating'), c.N('select.vmc_master_mese_1_fascia_freecooling'), c.N('select.vmc_master_mese_2_fascia_freecooling'), c.N('select.vmc_master_selected_temp_external_entity'), c.N('select.vmc_master_selected_temp_internal_entity'), c.N('select.vmc_master_selected_humidity_external_entity'), c.N('select.vmc_master_selected_humidity_internal_entity'), c.N('select.vmc_master_selected_co2_internal_entity'), c.N('select.vmc_master_selected_notification_device'), c.N('select.vmc_master_speed_umidita'), c.N('select.vmc_master_selected_media_player_entity'), c.N('number.vmc_master_offset_temp_interna'), c.N('number.vmc_master_offset_temp_esterna'), c.N('number.vmc_master_offset_umidita_interna'), c.N('number.vmc_master_offset_umidita_esterna'), c.N('number.vmc_master_offset_co2'), c.N('number.vmc_master_offset_voc'), c.N('number.vmc_master_offset_verifica_impiego_vmc'), c.N('number.vmc_master_volume_da_inserire'), c.N('number.vmc_master_umidita_avvio'), c.N('sensor.vmc_master_fase_riallineamento_al_riavvio'), c.N('input_number.vmc_master_aria_scambiata_v1'), c.N('input_number.vmc_master_aria_scambiata_v2'), c.N('input_number.vmc_master_aria_scambiata_v3'), c.N('input_number.vmc_master_aria_scambiata_v4'), c.N('input_number.vmc_master_aria_scambiata_iperventilazione'), c.N('input_number.vmc_master_aria_scambiata_notte'), c.N('input_number.vmc_master_aria_scambiata_freecooling'), c.N('input_number.vmc_master_aria_scambiata_ricomincio'), c.N('number.vmc_master_audio_volume'), c.N('time.vmc_master_accensione_lunedi'), c.N('time.vmc_master_spegnimento_lunedi'), c.N('time.vmc_master_accensione_lunedi_2'), c.N('time.vmc_master_spegnimento_lunedi_2'), c.N('time.vmc_master_accensione_martedi'), c.N('time.vmc_master_spegnimento_martedi'), c.N('time.vmc_master_accensione_martedi_2'), c.N('time.vmc_master_spegnimento_martedi_2'), c.N('time.vmc_master_accensione_mercoledi'), c.N('time.vmc_master_spegnimento_mercoledi'), c.N('time.vmc_master_accensione_mercoledi_2'), c.N('time.vmc_master_spegnimento_mercoledi_2'), c.N('time.vmc_master_accensione_giovedi'), c.N('time.vmc_master_spegnimento_giovedi'), c.N('time.vmc_master_accensione_giovedi_2'), c.N('time.vmc_master_spegnimento_giovedi_2'), c.N('time.vmc_master_accensione_venerdi'), c.N('time.vmc_master_spegnimento_venerdi'), c.N('time.vmc_master_accensione_venerdi_2'), c.N('time.vmc_master_spegnimento_venerdi_2'), c.N('time.vmc_master_accensione_sabato'), c.N('time.vmc_master_spegnimento_sabato'), c.N('time.vmc_master_accensione_sabato_2'), c.N('time.vmc_master_spegnimento_sabato_2'), c.N('time.vmc_master_accensione_domenica'), c.N('time.vmc_master_spegnimento_domenica'), c.N('time.vmc_master_accensione_domenica_2'), c.N('time.vmc_master_spegnimento_domenica_2'), c.N('time.vmc_master_audio_start_time'), c.N('time.vmc_master_audio_end_time'), c.N('switch.vmc_master_opzioni_avvisi'), c.N('switch.vmc_master_opzioni_avvisi_grafici'), c.N('switch.vmc_master_opzioni_vmc'), c.N('switch.vmc_master_opzioni_offset_sensori'), c.N('switch.vmc_master_opzioni_interruttore_offset_sensori'), c.N('switch.vmc_master_opzioni_monitoraggio_sensori'), c.N('switch.vmc_master_opzioni_interruttore_monitoraggio_sensori_extra'), c.N('switch.vmc_master_opzioni_interruttore_sensori_vmc_interni'), c.N('switch.vmc_master_opzioni_calendario_main'), c.N('switch.vmc_master_opzioni_calendario'), c.N('switch.vmc_master_opzioni_punto_di_rugiada'), c.N('switch.vmc_master_opzioni_free_heating_o_free_cooling'), c.N('switch.vmc_master_opzioni_interruttore_calendario'), c.N('switch.vmc_master_opzioni_lettura_sensori'), c.N('switch.vmc_master_opzioni_scelta_sensori'), c.N('switch.vmc_master_opzioni_elementi_chimici'), c.N('switch.vmc_master_opzione_finestra_audio'), c.N('switch.vmc_master_conferma_pulizia_cronologia'), c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr'), c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_freeheating'), c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_freecooling'), c.N('switch.vmc_master_opzioni_accendi_spegni_avvisi'), c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_co2_e_voc'), c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita'), c.N('binary_sensor.vmc_master_opzioni_accendi_spegni_avvisi_spia'), c.N('binary_sensor.vmc_master_popup_versione_corrente_vs_repository'), c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling'), c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1'), c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2'), c.N('binary_sensor.vmc_master_spia_calendario_martedi_1'), c.N('binary_sensor.vmc_master_spia_calendario_martedi_2'), c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1'), c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2'), c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1'), c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2'), c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1'), c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2'), c.N('binary_sensor.vmc_master_spia_calendario_sabato_1'), c.N('binary_sensor.vmc_master_spia_calendario_sabato_2'), c.N('binary_sensor.vmc_master_spia_calendario_domenica_1'), c.N('binary_sensor.vmc_master_spia_calendario_domenica_2'), c.N('binary_sensor.vmc_master_spia_calendario_black_out'), c.N('binary_sensor.vmc_master_spia_calendario_comando_non_eseguito'), c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating'), c.N('binary_sensor.vmc_master_spia_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_congelamento_verifica_soglia_valore_spia'), c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento'), c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia'), c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore'), c.N('switch.vmc_master_notifica_status_vmc'), c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling'), c.N('binary_sensor.vmc_master_avvio_home_assistant_in_corso_per_audio'), c.N('switch.vmc_master_notifica_audio'), c.N('switch.vmc_master_notifica_allerta_congelamento'), c.N('switch.vmc_master_notifica_allerta_differenza_temp_int_est'), c.N('switch.vmc_master_notifica_allerta_inquinanti'), c.N('switch.vmc_master_notifica_allerta_pdr'), c.N('switch.vmc_master_notifica_allerta_freecooling_heating'), c.N('switch.vmc_master_notifica_allerta_umidita'), c.N('switch.vmc_master_notifica_allerta_black_out'), c.N('switch.vmc_master_notifica_allerta_status_velocita'), c.N('switch.vmc_master_notifica_allerta_riepilogo'), c.N('script.vmc_master_aggiorna_elenco_entita_temperatura_esterna'), c.N('script.vmc_master_aggiorna_elenco_entita_temperatura_interna'), c.N('script.vmc_master_aggiorna_elenco_entita_umidita_esterna'), c.N('script.vmc_master_aggiorna_elenco_entita_umidita_interna'), c.N('script.vmc_master_aggiorna_elenco_entita_co2_interna'), c.N('script.vmc_master_aggiorna_elenco_entita_notifica_dispositivo'), c.N('script.vmc_master_aggiorna_elenco_entita_media_player'), c.N('script.vmc_master_notifica_errore_temp_esterna'), c.N('script.vmc_master_notifica_errore_temp_interna'), c.N('script.vmc_master_notifica_errore_umidita_esterna'), c.N('script.vmc_master_notifica_errore_umidita_interna'), c.N('script.vmc_master_notifica_errore_co2_interna'), c.N('script.vmc_master_notifica_cambio_filtro'), c.N('script.vmc_master_notifica_velocita_0'), c.N('script.vmc_master_notifica_velocita_diversa_da_0'), c.N('script.vmc_master_notifica_errore_media_player'), c.N('script.vmc_master_azzera_booleans'), c.N('script.vmc_master_azzera_offset_sensors'), c.N('script.vmc_master_upgrade_sensors'), c.N('script.vmc_master_profilo_calendario'), c.N('script.vmc_master_profilo_free_heating_cooling'), c.N('script.vmc_master_profilo_pdr'), c.N('script.vmc_master_profilo_umidita'), c.N('script.vmc_master_reset_filtro_vmc'), c.N('script.vmc_master_profilo_inizializzazione'), c.N('script.vmc_master_audio_profilo'), c.N('script.vmc_master_bottone_panico'), c.N('script.vmc_master_calendario_fascia_1_o_2_off'), c.N('script.vmc_master_calendario_fascia_1_on'), c.N('script.vmc_master_calendario_fascia_2_on'), c.N('script.vmc_master_azzera_aria_scambiata'), c.N('script.vmc_master_pulisci_cronologia_audio'), c.N('script.vmc_master_audio_status_velocita'), c.N('script.vmc_master_audio_allerta_umidita_interna'), c.N('script.vmc_master_audio_nessuna_allerta_umidita_interna'), c.N('script.vmc_master_audio_allerta_co2'), c.N('script.vmc_master_audio_nessuna_allerta_co2'), c.N('script.vmc_master_audio_allerta_voc'), c.N('script.vmc_master_audio_nessuna_allerta_voc'), c.N('script.vmc_master_audio_allerta_pdr'), c.N('script.vmc_master_audio_nessuna_allerta_pdr'), c.N('script.vmc_master_audio_allerta_black_out'), c.N('script.vmc_master_audio_nessuna_allerta_black_out'), c.N('script.vmc_master_audio_free_heating_o_free_cooling'), c.N('script.vmc_master_audio_allerta_congelamento'), c.N('script.vmc_master_audio_nessuna_allerta_congelamento'), c.N('script.vmc_master_audio_allerta_diff_temp'), c.N('script.vmc_master_audio_nessuna_allerta_diff_temp'), c.N('script.vmc_master_azzera_aria_scambiata_puntuale')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('switch.vmc_master_conferma_pulizia_cronologia')]})


async def s1423(r):
    # script vmc_master_azzera_booleans
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0809, )):
        await r.sotto(s1424)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_opzioni_accendi_spegni_avvisi_spia'), c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling'), c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1'), c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2'), c.N('binary_sensor.vmc_master_spia_calendario_martedi_1'), c.N('binary_sensor.vmc_master_spia_calendario_martedi_2'), c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1'), c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2'), c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1'), c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2'), c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1'), c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2'), c.N('binary_sensor.vmc_master_spia_calendario_sabato_1'), c.N('binary_sensor.vmc_master_spia_calendario_sabato_2'), c.N('binary_sensor.vmc_master_spia_calendario_domenica_1'), c.N('binary_sensor.vmc_master_spia_calendario_domenica_2'), c.N('binary_sensor.vmc_master_spia_calendario_black_out'), c.N('binary_sensor.vmc_master_spia_calendario_comando_non_eseguito'), c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_congelamento_verifica_soglia_valore_spia'), c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento'), c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia'), c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling'), c.N('binary_sensor.vmc_master_avvio_home_assistant_in_corso_per_audio')]})


async def s1424(r):
    # script vmc_master_azzera_booleans > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('switch.vmc_master_opzioni_avvisi'), c.N('switch.vmc_master_opzioni_avvisi_grafici'), c.N('switch.vmc_master_opzioni_vmc'), c.N('switch.vmc_master_opzioni_offset_sensori'), c.N('switch.vmc_master_opzioni_interruttore_offset_sensori'), c.N('switch.vmc_master_opzioni_monitoraggio_sensori'), c.N('switch.vmc_master_opzioni_interruttore_monitoraggio_sensori_extra'), c.N('switch.vmc_master_opzioni_interruttore_sensori_vmc_interni'), c.N('switch.vmc_master_opzione_finestra_prossime_letture'), c.N('switch.vmc_master_opzioni_calendario_main'), c.N('switch.vmc_master_opzioni_calendario'), c.N('switch.vmc_master_opzioni_punto_di_rugiada'), c.N('switch.vmc_master_opzioni_free_heating_o_free_cooling'), c.N('switch.vmc_master_opzioni_interruttore_calendario'), c.N('switch.vmc_master_opzioni_lettura_sensori'), c.N('switch.vmc_master_opzioni_scelta_sensori'), c.N('switch.vmc_master_opzioni_elementi_chimici'), c.N('switch.vmc_master_opzione_finestra_audio')]})


async def s1425(r):
    # script vmc_master_azzera_offset_sensors
    c, V = r.c, r.V
    await r.servizio('input_number.set_value', {'entity_id': [c.N('number.vmc_master_offset_temp_esterna'), c.N('number.vmc_master_offset_temp_interna'), c.N('number.vmc_master_offset_umidita_esterna'), c.N('number.vmc_master_offset_umidita_interna'), c.N('number.vmc_master_offset_co2'), c.N('number.vmc_master_offset_voc')], 'value': 0})


async def s1426(r):
    # script vmc_master_audio_profilo
    c, V = r.c, r.V
    await r.servizio('input_datetime.set_datetime', {'time': '08:00'}, {'entity_id': [c.N('time.vmc_master_audio_start_time')]})
    await r.servizio('input_datetime.set_datetime', {'time': '21:00'}, {'entity_id': [c.N('time.vmc_master_audio_end_time')]})
    await r.servizio('input_number.set_value', {'entity_id': [c.N('number.vmc_master_audio_volume')], 'value': 0.3})
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('switch.vmc_master_notifica_audio'), c.N('switch.vmc_master_notifica_allerta_congelamento'), c.N('switch.vmc_master_notifica_allerta_differenza_temp_int_est'), c.N('switch.vmc_master_notifica_allerta_inquinanti'), c.N('switch.vmc_master_notifica_allerta_pdr'), c.N('switch.vmc_master_notifica_allerta_freecooling_heating'), c.N('switch.vmc_master_notifica_allerta_umidita'), c.N('switch.vmc_master_notifica_allerta_black_out'), c.N('switch.vmc_master_notifica_allerta_status_velocita'), c.N('switch.vmc_master_notifica_allerta_riepilogo')]})


async def s1427(r):
    # script vmc_master_azzera_aria_scambiata_puntuale
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'entity_id': c.N('input_text.vmc_master_tempo_mancante_reset'), 'value': ''})


async def s1428(r):
    # script vmc_master_azzera_aria_scambiata
    c, V = r.c, r.V
    await r.servizio('recorder.purge_entities', {'keep_days': 0, 'entity_id': [c.N('sensor.vmc_master_tempo_mancante_ricambio'), c.N('input_number.vmc_master_aria_scambiata_v1'), c.N('input_number.vmc_master_aria_scambiata_v2'), c.N('input_number.vmc_master_aria_scambiata_v3'), c.N('input_number.vmc_master_aria_scambiata_v4'), c.N('input_number.vmc_master_aria_scambiata_iperventilazione'), c.N('input_number.vmc_master_aria_scambiata_notte'), c.N('input_number.vmc_master_aria_scambiata_freecooling'), c.N('input_number.vmc_master_aria_scambiata_ricomincio')]})
    await r.servizio('input_number.set_value', {'entity_id': [c.N('input_number.vmc_master_aria_scambiata_v1'), c.N('input_number.vmc_master_aria_scambiata_v2'), c.N('input_number.vmc_master_aria_scambiata_v3'), c.N('input_number.vmc_master_aria_scambiata_v4'), c.N('input_number.vmc_master_aria_scambiata_iperventilazione'), c.N('input_number.vmc_master_aria_scambiata_notte'), c.N('input_number.vmc_master_aria_scambiata_freecooling'), c.N('input_number.vmc_master_aria_scambiata_ricomincio')], 'value': 0})
    await r.servizio('input_text.set_value', {'entity_id': c.N('input_text.vmc_master_tempo_mancante_reset'), 'value': 'reset'})
    await r.pausa(timedelta(days=0, seconds=30, microseconds=0))
    await r.servizio('recorder.purge_entities', {'keep_days': 0, 'entity_id': [c.N('sensor.vmc_master_status_calcolo_aria_scambiata_totale'), c.N('sensor.vmc_master_cicli_ricambio_aria')]})


async def s1429(r):
    # script vmc_master_upgrade_sensors
    c, V = r.c, r.V
    await r.servizio('motore_timer.start', None, {'entity_id': [c.N('timer.vmc_master_countdown_script_agg_sensori')]})
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ip')]})
    await r.pausa(timedelta(days=0, seconds=2, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola'), c.N('sensor.vmc_master_status_sensori_lettura_codice_interpretato'), c.N('sensor.vmc_master_status_led_pannello_lettura_codice_interpretato'), c.N('sensor.vmc_master_status_calcolo_portata_ventola'), c.N('sensor.vmc_master_status_portata_ventola_lettura_codice_interpretato'), c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')]})
    await r.pausa(timedelta(days=0, seconds=2, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_sensori')]})
    await r.pausa(timedelta(days=0, seconds=2, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_nome'), c.N('sensor.vmc_master_nome_status')]})
    await r.pausa(timedelta(days=0, seconds=2, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_lan')]})
    await r.pausa(timedelta(days=0, seconds=2, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_versione_repository')]})
    await r.pausa(timedelta(days=0, seconds=2, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_co2_status')]})
    await r.pausa(timedelta(days=0, seconds=2, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_voc_status')]})
    await r.pausa(timedelta(days=0, seconds=2, microseconds=0))
    await r.servizio(c.N('script.vmc_master_aggiorna_elenco_entita_temperatura_esterna'), {})
    await r.pausa(timedelta(days=0, seconds=2, microseconds=0))
    await r.servizio(c.N('script.vmc_master_aggiorna_elenco_entita_temperatura_interna'), {})
    await r.pausa(timedelta(days=0, seconds=2, microseconds=0))
    await r.servizio(c.N('script.vmc_master_aggiorna_elenco_entita_umidita_esterna'), {})
    await r.pausa(timedelta(days=0, seconds=2, microseconds=0))
    await r.servizio(c.N('script.vmc_master_aggiorna_elenco_entita_umidita_interna'), {})
    await r.pausa(timedelta(days=0, seconds=2, microseconds=0))
    await r.servizio(c.N('script.vmc_master_aggiorna_elenco_entita_co2_interna'), {})
    await r.pausa(timedelta(days=0, seconds=2, microseconds=0))
    await r.servizio(c.N('script.vmc_master_aggiorna_elenco_entita_notifica_dispositivo'), {})
    await r.pausa(timedelta(days=0, seconds=2, microseconds=0))
    await r.servizio(c.N('script.vmc_master_aggiorna_elenco_entita_media_player'), {})
    await r.pausa(timedelta(days=0, seconds=2, microseconds=0))
    await r.servizio('script.turn_on', None, {'entity_id': [c.N('script.vmc_master_aggiorna_elenco_entita_temperatura_esterna')]})
    await r.pausa(timedelta(days=0, seconds=2, microseconds=0))
    await r.servizio('script.turn_on', None, {'entity_id': [c.N('script.vmc_master_aggiorna_elenco_entita_temperatura_interna')]})
    await r.pausa(timedelta(days=0, seconds=2, microseconds=0))
    await r.servizio('script.turn_on', None, {'entity_id': [c.N('script.vmc_master_aggiorna_elenco_entita_umidita_esterna')]})
    await r.pausa(timedelta(days=0, seconds=2, microseconds=0))
    await r.servizio('script.turn_on', None, {'entity_id': [c.N('script.vmc_master_aggiorna_elenco_entita_umidita_interna')]})
    await r.pausa(timedelta(days=0, seconds=2, microseconds=0))
    await r.servizio('script.turn_on', None, {'entity_id': [c.N('script.vmc_master_aggiorna_elenco_entita_co2_interna')]})
    await r.pausa(timedelta(days=0, seconds=2, microseconds=0))
    await r.servizio('script.turn_on', None, {'entity_id': [c.N('script.vmc_master_aggiorna_elenco_entita_notifica_dispositivo')]})
    await r.pausa(timedelta(days=0, seconds=2, microseconds=0))
    await r.servizio('script.turn_on', None, {'entity_id': [c.N('script.vmc_master_aggiorna_elenco_entita_media_player')]})
    await r.pausa(timedelta(days=0, seconds=2, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_spia_pannello_alert_monitoraggio_totale'), c.N('sensor.vmc_master_temperatura_esterna_selezionata'), c.N('sensor.vmc_master_temperatura_interna_selezionata'), c.N('sensor.vmc_master_umidita_esterna_selezionata'), c.N('sensor.vmc_master_umidita_interna_selezionata'), c.N('sensor.vmc_master_co2_interna_selezionata'), c.N('select.vmc_master_selected_temp_external_entity'), c.N('select.vmc_master_selected_temp_internal_entity'), c.N('select.vmc_master_selected_humidity_external_entity'), c.N('select.vmc_master_selected_humidity_internal_entity'), c.N('select.vmc_master_selected_co2_internal_entity'), c.N('select.vmc_master_selected_notification_device'), c.N('select.vmc_master_selected_media_player_entity'), c.N('input_text.vmc_master_last_temp_external_entity'), c.N('input_text.vmc_master_last_temp_internal_entity'), c.N('input_text.vmc_master_last_humidity_external_entity'), c.N('input_text.vmc_master_last_humidity_internal_entity'), c.N('input_text.vmc_master_last_co2_internal_entity'), c.N('input_text.vmc_master_last_notification_device'), c.N('input_text.vmc_master_last_media_player_entity')]})
    await r.servizio('motore_timer.cancel', None, {'entity_id': [c.N('timer.vmc_master_countdown_script_agg_sensori')]})


async def s1430(r):
    # script vmc_master_profilo_calendario
    c, V = r.c, r.V
    await r.servizio('input_datetime.set_datetime', {'time': '00:30'}, {'entity_id': [c.N('time.vmc_master_accensione_lunedi'), c.N('time.vmc_master_accensione_martedi'), c.N('time.vmc_master_accensione_mercoledi'), c.N('time.vmc_master_accensione_giovedi'), c.N('time.vmc_master_accensione_venerdi'), c.N('time.vmc_master_accensione_sabato'), c.N('time.vmc_master_accensione_domenica')]})
    await r.servizio('input_datetime.set_datetime', {'time': '06:00'}, {'entity_id': [c.N('time.vmc_master_spegnimento_lunedi'), c.N('time.vmc_master_spegnimento_martedi'), c.N('time.vmc_master_spegnimento_mercoledi'), c.N('time.vmc_master_spegnimento_giovedi'), c.N('time.vmc_master_spegnimento_venerdi'), c.N('time.vmc_master_spegnimento_sabato'), c.N('time.vmc_master_spegnimento_domenica')]})
    await r.servizio('input_datetime.set_datetime', {'time': '20:00'}, {'entity_id': [c.N('time.vmc_master_accensione_lunedi_2'), c.N('time.vmc_master_accensione_martedi_2'), c.N('time.vmc_master_accensione_mercoledi_2'), c.N('time.vmc_master_accensione_giovedi_2'), c.N('time.vmc_master_accensione_venerdi_2'), c.N('time.vmc_master_accensione_sabato_2'), c.N('time.vmc_master_accensione_domenica_2')]})
    await r.servizio('input_datetime.set_datetime', {'time': '23:30'}, {'entity_id': [c.N('time.vmc_master_spegnimento_lunedi_2'), c.N('time.vmc_master_spegnimento_martedi_2'), c.N('time.vmc_master_spegnimento_mercoledi_2'), c.N('time.vmc_master_spegnimento_giovedi_2'), c.N('time.vmc_master_spegnimento_venerdi_2'), c.N('time.vmc_master_spegnimento_sabato_2'), c.N('time.vmc_master_spegnimento_domenica_2')]})
    await r.servizio('input_select.select_option', {'option': 'Velocità 1'}, {'entity_id': [c.N('select.vmc_master_speed_1_fascia_calendario')]})
    await r.servizio('input_select.select_option', {'option': 'Velocità 1'}, {'entity_id': [c.N('select.vmc_master_speed_2_fascia_calendario')]})
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario')]})


async def s1431(r):
    # script vmc_master_profilo_free_heating_cooling
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_freeheating'), c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_freecooling')]})
    await r.servizio('input_select.select_option', {'entity_id': c.N('select.vmc_master_mese_1_fascia_freeheating'), 'option': 'Ottobre'})
    await r.servizio('input_select.select_option', {'entity_id': c.N('select.vmc_master_mese_2_fascia_freeheating'), 'option': 'Giugno'})
    await r.servizio('input_select.select_option', {'entity_id': c.N('select.vmc_master_mese_1_fascia_freecooling'), 'option': 'Luglio'})
    await r.servizio('input_select.select_option', {'entity_id': c.N('select.vmc_master_mese_2_fascia_freecooling'), 'option': 'Settembre'})
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('select.vmc_master_mese_1_fascia_freeheating'), c.N('select.vmc_master_mese_2_fascia_freeheating'), c.N('select.vmc_master_mese_1_fascia_freecooling'), c.N('select.vmc_master_mese_2_fascia_freecooling')]})


async def s1432(r):
    # script vmc_master_profilo_pdr
    c, V = r.c, r.V
    await r.servizio('input_number.set_value', {'entity_id': [c.N('number.vmc_master_offset_verifica_impiego_vmc')], 'value': 0})
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr')]})


async def s1433(r):
    # script vmc_master_profilo_umidita
    c, V = r.c, r.V
    await r.servizio('input_number.set_value', {'entity_id': [c.N('number.vmc_master_umidita_avvio')], 'value': 75})
    await r.servizio('input_select.select_option', {'option': 'Iperventilazione'}, {'entity_id': [c.N('select.vmc_master_speed_umidita')]})
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita')]})


async def s1434(r):
    # script vmc_master_profilo_inizializzazione
    c, V = r.c, r.V
    await r.servizio('motore_timer.start', None, {'entity_id': [c.N('timer.vmc_master_countdown_script_inizializzazione')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr'), c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita'), c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_freeheating'), c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_freecooling'), c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_co2_e_voc')]})
    await r.servizio(c.N('script.vmc_master_azzera_booleans'), {})
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('switch.vmc_master_opzioni_offset_sensori')]})
    await r.servizio(c.N('script.vmc_master_azzera_offset_sensors'), {})
    await r.servizio(c.N('script.vmc_master_profilo_calendario'), {})
    await r.servizio(c.N('script.vmc_master_profilo_free_heating_cooling'), {})
    await r.servizio(c.N('script.vmc_master_profilo_pdr'), {})
    await r.servizio(c.N('script.vmc_master_profilo_umidita'), {})
    await r.servizio(c.N('script.vmc_master_audio_profilo'), {})
    await r.servizio(c.N('script.vmc_master_ripristina_tempi_attesa'), {})
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'))
    await r.pausa(timedelta(days=0, seconds=5, microseconds=0))
    await r.servizio(c.N('shell_command.vmc_master_sensori_off'))
    await r.pausa(timedelta(days=0, seconds=5, microseconds=0))
    await r.servizio(c.N('shell_command.vmc_master_pannello_led_on'))
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('switch.vmc_master_opzioni_accendi_spegni_avvisi'), c.N('switch.vmc_master_notifica_status_vmc'), c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr'), c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita'), c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_freeheating'), c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_freecooling'), c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_co2_e_voc')]})
    await r.servizio('motore_timer.cancel', None, {'entity_id': [c.N('timer.vmc_master_countdown_script_inizializzazione')]})


async def s1435(r):
    # script vmc_master_bottone_panico
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'))
    await r.servizio('motore_timer.start', None, {'entity_id': [c.N('timer.vmc_master_countdown_script_panic_button')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('switch.vmc_master_opzioni_accendi_spegni_avvisi'), c.N('switch.vmc_master_notifica_status_vmc'), c.N('switch.vmc_master_notifica_audio'), c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr'), c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita'), c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_freeheating'), c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_freecooling'), c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_co2_e_voc'), c.N('binary_sensor.vmc_master_avvio_home_assistant_in_corso_per_audio')]})
    await r.attendi(M.m1084, timeout=timedelta(days=0, seconds=60, microseconds=0))
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'))
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]})
    r.variabili({'delta_in_corso': Modello(M.m1085), 'congelamento_in_corso': Modello(M.m1086)})
    await r.servizio(c.N('script.vmc_master_azzera_booleans'), {})
    r.verifica()
    if r.prova((k0810, )):
        await r.sotto(s1436)
    r.verifica()
    if r.prova((k0811, )):
        await r.sotto(s1437)
    await r.attendi(M.m1089, timeout=timedelta(days=0, seconds=10, microseconds=0))
    r.verifica()
    if r.prova((k0812, )):
        await r.sotto(s1438)
    await r.servizio('motore_timer.cancel', None, {'entity_id': [c.N('timer.vmc_master_countdown_script_panic_button')]})


async def s1436(r):
    # script vmc_master_bottone_panico > 9 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia'), c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')]})


async def s1437(r):
    # script vmc_master_bottone_panico > 10 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_congelamento_verifica_soglia_valore_spia'), c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')]})


async def s1438(r):
    # script vmc_master_bottone_panico > 12 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0')]})


async def s1439(r):
    # script vmc_master_calendario_fascia_1_o_2_off
    c, V = r.c, r.V
    await r.servizio(c.N('script.vmc_master_azzera_booleans'), {'mantieni_pannelli': True})


async def s1440(r):
    # script vmc_master_calendario_fascia_1_on
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]}, alias='La Fascia prevale sul ripristino di un Black-Out rilevato prima della Fascia (memoria del Black-Out spenta) [Foglio Logiche A23 e A25]')
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_comando_non_eseguito')]}, alias='Ogni avvio della Fascia decide di nuovo se il comando viene eseguito (Spia Comando non eseguito del Calendario OFF)')
    await r.pausa(timedelta(days=0, seconds=5, microseconds=0))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    if not r.passo_condizione(k0813, 'Ritorno della VMC dopo un comando non eseguito: la Fascia riparte solo se la velocità della VMC non è cambiata nel frattempo (una velocità scelta, per esempio con il telecomando della VMC, si rispetta); controllo fatto dopo i 5 s, con le letture già aggiornate'):
        return
    r.verifica()
    if r.prova((k0830, )):
        await r.sotto(s1441)
    elif r.prova((k0832, )):
        await r.sotto(s1478)
    elif r.prova((k0835, )):
        await r.sotto(s1515)
    elif r.prova((k0838, )):
        await r.sotto(s1552)
    elif r.prova((k0841, )):
        await r.sotto(s1589)
    elif r.prova((k0844, )):
        await r.sotto(s1626)
    elif r.prova((k0847, )):
        await r.sotto(s1663)
    elif r.prova((k0861, )):
        await r.sotto(s1700)
    r.verifica()
    if r.prova((k0862, )):
        await r.sotto(s1860)


async def s1441(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    if r.prova((k0822, )):
        await r.sotto(s1442)
    elif r.prova((k0824, )):
        await r.sotto(s1451)
    elif r.prova((k0826, )):
        await r.sotto(s1460)
    elif r.prova((k0827, )):
        await r.sotto(s1469)


async def s1442(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 0 > 1 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0815, )):
        await r.sotto(s1443)
    elif r.prova((k0817, )):
        await r.sotto(s1445)
    elif r.prova((k0818, )):
        await r.sotto(s1447)
    elif r.prova((k0819, )):
        await r.sotto(s1449)


async def s1443(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 0 > 1 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s1444, (k0814, ))


async def s1444(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 0 > 1 choose 0 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1445(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 0 > 1 choose 0 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s1446, (k0816, ))


async def s1446(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 0 > 1 choose 0 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1447(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 0 > 1 choose 0 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s1448, (k0814, ))


async def s1448(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 0 > 1 choose 0 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1449(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 0 > 1 choose 0 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s1450, (k0816, ))


async def s1450(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 0 > 1 choose 0 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1451(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 0 > 1 choose 1
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0815, )):
        await r.sotto(s1452)
    elif r.prova((k0817, )):
        await r.sotto(s1454)
    elif r.prova((k0818, )):
        await r.sotto(s1456)
    elif r.prova((k0819, )):
        await r.sotto(s1458)


async def s1452(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 0 > 1 choose 1 > 0 choose 0
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s1453, (k0816, ))


async def s1453(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 0 > 1 choose 1 > 0 choose 0 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1454(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 0 > 1 choose 1 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s1455, (k0816, ))


async def s1455(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 0 > 1 choose 1 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1456(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 0 > 1 choose 1 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s1457, (k0816, ))


async def s1457(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 0 > 1 choose 1 > 0 choose 2 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1458(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 0 > 1 choose 1 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s1459, (k0816, ))


async def s1459(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 0 > 1 choose 1 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1460(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 0 > 1 choose 2
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0815, )):
        await r.sotto(s1461)
    elif r.prova((k0817, )):
        await r.sotto(s1463)
    elif r.prova((k0818, )):
        await r.sotto(s1465)
    elif r.prova((k0819, )):
        await r.sotto(s1467)


async def s1461(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 0 > 1 choose 2 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s1462, (k0814, ))


async def s1462(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 0 > 1 choose 2 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1463(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 0 > 1 choose 2 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s1464, (k0816, ))


async def s1464(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 0 > 1 choose 2 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1465(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 0 > 1 choose 2 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s1466, (k0814, ))


async def s1466(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 0 > 1 choose 2 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1467(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 0 > 1 choose 2 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s1468, (k0816, ))


async def s1468(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 0 > 1 choose 2 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1469(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 0 > 1 choose 3
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0815, )):
        await r.sotto(s1470)
    elif r.prova((k0817, )):
        await r.sotto(s1472)
    elif r.prova((k0818, )):
        await r.sotto(s1474)
    elif r.prova((k0819, )):
        await r.sotto(s1476)


async def s1470(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 0 > 1 choose 3 > 0 choose 0
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s1471, (k0816, ))


async def s1471(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 0 > 1 choose 3 > 0 choose 0 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1472(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 0 > 1 choose 3 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s1473, (k0816, ))


async def s1473(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 0 > 1 choose 3 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1474(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 0 > 1 choose 3 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s1475, (k0816, ))


async def s1475(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 0 > 1 choose 3 > 0 choose 2 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1476(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 0 > 1 choose 3 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s1477, (k0816, ))


async def s1477(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 0 > 1 choose 3 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1478(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    if r.prova((k0822, )):
        await r.sotto(s1479)
    elif r.prova((k0824, )):
        await r.sotto(s1488)
    elif r.prova((k0826, )):
        await r.sotto(s1497)
    elif r.prova((k0827, )):
        await r.sotto(s1506)


async def s1479(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 1 > 1 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0815, )):
        await r.sotto(s1480)
    elif r.prova((k0817, )):
        await r.sotto(s1482)
    elif r.prova((k0818, )):
        await r.sotto(s1484)
    elif r.prova((k0819, )):
        await r.sotto(s1486)


async def s1480(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 1 > 1 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s1481, (k0814, ))


async def s1481(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 1 > 1 choose 0 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1482(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 1 > 1 choose 0 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s1483, (k0816, ))


async def s1483(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 1 > 1 choose 0 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1484(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 1 > 1 choose 0 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s1485, (k0814, ))


async def s1485(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 1 > 1 choose 0 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1486(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 1 > 1 choose 0 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s1487, (k0814, ))


async def s1487(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 1 > 1 choose 0 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1488(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 1 > 1 choose 1
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0815, )):
        await r.sotto(s1489)
    elif r.prova((k0817, )):
        await r.sotto(s1491)
    elif r.prova((k0818, )):
        await r.sotto(s1493)
    elif r.prova((k0819, )):
        await r.sotto(s1495)


async def s1489(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 1 > 1 choose 1 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s1490, (k0816, ))


async def s1490(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 1 > 1 choose 1 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1491(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 1 > 1 choose 1 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s1492, (k0816, ))


async def s1492(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 1 > 1 choose 1 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1493(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 1 > 1 choose 1 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s1494, (k0814, ))


async def s1494(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 1 > 1 choose 1 > 0 choose 2 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1495(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 1 > 1 choose 1 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s1496, (k0814, ))


async def s1496(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 1 > 1 choose 1 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1497(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 1 > 1 choose 2
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0815, )):
        await r.sotto(s1498)
    elif r.prova((k0817, )):
        await r.sotto(s1500)
    elif r.prova((k0818, )):
        await r.sotto(s1502)
    elif r.prova((k0819, )):
        await r.sotto(s1504)


async def s1498(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 1 > 1 choose 2 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s1499, (k0814, ))


async def s1499(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 1 > 1 choose 2 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1500(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 1 > 1 choose 2 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s1501, (k0814, ))


async def s1501(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 1 > 1 choose 2 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1502(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 1 > 1 choose 2 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s1503, (k0814, ))


async def s1503(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 1 > 1 choose 2 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1504(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 1 > 1 choose 2 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s1505, (k0814, ))


async def s1505(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 1 > 1 choose 2 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1506(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 1 > 1 choose 3
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0815, )):
        await r.sotto(s1507)
    elif r.prova((k0817, )):
        await r.sotto(s1509)
    elif r.prova((k0818, )):
        await r.sotto(s1511)
    elif r.prova((k0819, )):
        await r.sotto(s1513)


async def s1507(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 1 > 1 choose 3 > 0 choose 0
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s1508, (k0814, ))


async def s1508(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 1 > 1 choose 3 > 0 choose 0 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1509(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 1 > 1 choose 3 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s1510, (k0814, ))


async def s1510(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 1 > 1 choose 3 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1511(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 1 > 1 choose 3 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s1512, (k0814, ))


async def s1512(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 1 > 1 choose 3 > 0 choose 2 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1513(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 1 > 1 choose 3 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s1514, (k0814, ))


async def s1514(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 1 > 1 choose 3 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1515(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    if r.prova((k0822, )):
        await r.sotto(s1516)
    elif r.prova((k0824, )):
        await r.sotto(s1525)
    elif r.prova((k0826, )):
        await r.sotto(s1534)
    elif r.prova((k0827, )):
        await r.sotto(s1543)


async def s1516(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 2 > 1 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0815, )):
        await r.sotto(s1517)
    elif r.prova((k0817, )):
        await r.sotto(s1519)
    elif r.prova((k0818, )):
        await r.sotto(s1521)
    elif r.prova((k0819, )):
        await r.sotto(s1523)


async def s1517(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 2 > 1 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s1518, (k0833, ))


async def s1518(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 2 > 1 choose 0 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1519(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 2 > 1 choose 0 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s1520, (k0816, ))


async def s1520(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 2 > 1 choose 0 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1521(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 2 > 1 choose 0 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s1522, (k0833, ))


async def s1522(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 2 > 1 choose 0 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1523(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 2 > 1 choose 0 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s1524, (k0833, ))


async def s1524(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 2 > 1 choose 0 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1525(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 2 > 1 choose 1
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0815, )):
        await r.sotto(s1526)
    elif r.prova((k0817, )):
        await r.sotto(s1528)
    elif r.prova((k0818, )):
        await r.sotto(s1530)
    elif r.prova((k0819, )):
        await r.sotto(s1532)


async def s1526(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 2 > 1 choose 1 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s1527, (k0816, ))


async def s1527(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 2 > 1 choose 1 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1528(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 2 > 1 choose 1 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s1529, (k0816, ))


async def s1529(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 2 > 1 choose 1 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1530(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 2 > 1 choose 1 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s1531, (k0833, ))


async def s1531(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 2 > 1 choose 1 > 0 choose 2 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1532(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 2 > 1 choose 1 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s1533, (k0833, ))


async def s1533(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 2 > 1 choose 1 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1534(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 2 > 1 choose 2
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0815, )):
        await r.sotto(s1535)
    elif r.prova((k0817, )):
        await r.sotto(s1537)
    elif r.prova((k0818, )):
        await r.sotto(s1539)
    elif r.prova((k0819, )):
        await r.sotto(s1541)


async def s1535(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 2 > 1 choose 2 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s1536, (k0833, ))


async def s1536(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 2 > 1 choose 2 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1537(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 2 > 1 choose 2 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s1538, (k0833, ))


async def s1538(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 2 > 1 choose 2 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1539(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 2 > 1 choose 2 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s1540, (k0833, ))


async def s1540(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 2 > 1 choose 2 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1541(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 2 > 1 choose 2 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s1542, (k0833, ))


async def s1542(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 2 > 1 choose 2 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1543(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 2 > 1 choose 3
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0815, )):
        await r.sotto(s1544)
    elif r.prova((k0817, )):
        await r.sotto(s1546)
    elif r.prova((k0818, )):
        await r.sotto(s1548)
    elif r.prova((k0819, )):
        await r.sotto(s1550)


async def s1544(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 2 > 1 choose 3 > 0 choose 0
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s1545, (k0833, ))


async def s1545(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 2 > 1 choose 3 > 0 choose 0 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1546(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 2 > 1 choose 3 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s1547, (k0833, ))


async def s1547(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 2 > 1 choose 3 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1548(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 2 > 1 choose 3 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s1549, (k0833, ))


async def s1549(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 2 > 1 choose 3 > 0 choose 2 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1550(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 2 > 1 choose 3 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s1551, (k0833, ))


async def s1551(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 2 > 1 choose 3 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1552(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    if r.prova((k0822, )):
        await r.sotto(s1553)
    elif r.prova((k0824, )):
        await r.sotto(s1562)
    elif r.prova((k0826, )):
        await r.sotto(s1571)
    elif r.prova((k0827, )):
        await r.sotto(s1580)


async def s1553(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 3 > 1 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0815, )):
        await r.sotto(s1554)
    elif r.prova((k0817, )):
        await r.sotto(s1556)
    elif r.prova((k0818, )):
        await r.sotto(s1558)
    elif r.prova((k0819, )):
        await r.sotto(s1560)


async def s1554(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 3 > 1 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s1555, (k0836, ))


async def s1555(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 3 > 1 choose 0 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1556(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 3 > 1 choose 0 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s1557, (k0816, ))


async def s1557(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 3 > 1 choose 0 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1558(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 3 > 1 choose 0 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s1559, (k0836, ))


async def s1559(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 3 > 1 choose 0 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1560(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 3 > 1 choose 0 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s1561, (k0836, ))


async def s1561(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 3 > 1 choose 0 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1562(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 3 > 1 choose 1
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0815, )):
        await r.sotto(s1563)
    elif r.prova((k0817, )):
        await r.sotto(s1565)
    elif r.prova((k0818, )):
        await r.sotto(s1567)
    elif r.prova((k0819, )):
        await r.sotto(s1569)


async def s1563(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 3 > 1 choose 1 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s1564, (k0816, ))


async def s1564(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 3 > 1 choose 1 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1565(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 3 > 1 choose 1 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s1566, (k0816, ))


async def s1566(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 3 > 1 choose 1 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1567(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 3 > 1 choose 1 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s1568, (k0836, ))


async def s1568(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 3 > 1 choose 1 > 0 choose 2 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1569(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 3 > 1 choose 1 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s1570, (k0836, ))


async def s1570(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 3 > 1 choose 1 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1571(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 3 > 1 choose 2
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0815, )):
        await r.sotto(s1572)
    elif r.prova((k0817, )):
        await r.sotto(s1574)
    elif r.prova((k0818, )):
        await r.sotto(s1576)
    elif r.prova((k0819, )):
        await r.sotto(s1578)


async def s1572(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 3 > 1 choose 2 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s1573, (k0836, ))


async def s1573(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 3 > 1 choose 2 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1574(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 3 > 1 choose 2 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s1575, (k0836, ))


async def s1575(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 3 > 1 choose 2 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1576(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 3 > 1 choose 2 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s1577, (k0836, ))


async def s1577(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 3 > 1 choose 2 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1578(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 3 > 1 choose 2 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s1579, (k0836, ))


async def s1579(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 3 > 1 choose 2 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1580(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 3 > 1 choose 3
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0815, )):
        await r.sotto(s1581)
    elif r.prova((k0817, )):
        await r.sotto(s1583)
    elif r.prova((k0818, )):
        await r.sotto(s1585)
    elif r.prova((k0819, )):
        await r.sotto(s1587)


async def s1581(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 3 > 1 choose 3 > 0 choose 0
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s1582, (k0836, ))


async def s1582(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 3 > 1 choose 3 > 0 choose 0 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1583(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 3 > 1 choose 3 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s1584, (k0836, ))


async def s1584(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 3 > 1 choose 3 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1585(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 3 > 1 choose 3 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s1586, (k0836, ))


async def s1586(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 3 > 1 choose 3 > 0 choose 2 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1587(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 3 > 1 choose 3 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s1588, (k0836, ))


async def s1588(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 3 > 1 choose 3 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s1589(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 4
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    if r.prova((k0822, )):
        await r.sotto(s1590)
    elif r.prova((k0824, )):
        await r.sotto(s1599)
    elif r.prova((k0826, )):
        await r.sotto(s1608)
    elif r.prova((k0827, )):
        await r.sotto(s1617)


async def s1590(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 4 > 1 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0815, )):
        await r.sotto(s1591)
    elif r.prova((k0817, )):
        await r.sotto(s1593)
    elif r.prova((k0818, )):
        await r.sotto(s1595)
    elif r.prova((k0819, )):
        await r.sotto(s1597)


async def s1591(r):
    # script vmc_master_calendario_fascia_1_on > 5 choose 4 > 1 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s1592, (k0839, ))
