"""Automazioni e script del package, tradotti in Python (parte 6 di 10).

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
    k0097, k0183, k0184, k0190, k0191, k0193, k0194, k0196, k0197, k0199,
    k0200, k0204, k0205, k0210, k0211, k0215, k0216, k0217, k0224, k0228,
    k0231, k0234, k0237, k0242, k0248, k0261, k0327, k0330, k0332, k0334,
    k0336, k0338, k0340, k0342, k0477, k0478, k0578, k0579, k0580, k0584,
    k0586, k0588, k0590, k0592, k0594, k0596, k0653, k0654, k0655, k0656,
    k0657, k0658, k0659, k0660, k0661, k0662, k0663, k0664, k0665, k0666,
    k0667, k0668, k0669, k0670, k0672, k0674, k0675, k0676, k0677, k0678,
    k0679, k0680, k0681, k0682, k0683, k0684, k0685, k0686, k0687, k0688,
    k0689, k0690, k0691, k0692, k0693, k0694, k0695, k0696, k0697, k0698,
    k0700, k0701, k0702, k0704, k0705, k0706, k0707, k0714, k0716, k0717,
    k0720, k0721, k0722, k0723, k0726, k0727, k0728, k0731, k0732, k0733,
    k0736, k0737, k0738, k0741, k0742, k0743, k0746, k0747, k0748, k0751,
    k0752, k0753, k0756, k0759, k0760, k0761, k0762, k0763, k0764, k0765,
    k0766, k0767, k0768, k0769, k0770, k0771, k0772, k0773, k0774, k0775,
    k0776, k0777, k0778, k0779, k0780, k0781, k0782, k0783, k0784, k0785,
    k0786, k0787, k0788, k0789, k0790, k0791, k0792, k0793, k0794, k0795,
    k0796, k0797, k0798, k0799, k0800, k0801, k0802, k0803, k0804, k0805,
)
from .motore_07 import (
    s1610, s1611, s1612, s1613,
)


async def s1296(r):
    # automazione Automazione VMC Master > 4 choose 174
    c, V = r.c, r.V
    await r.servizio('persistent_notification.create', {'notification_id': c.N('vmc_master_entita_non_disponibile_dispositivo_notifica'), 'title': Modello(M.m0824), 'message': Modello(M.m0830)})


async def s1297(r):
    # automazione Automazione VMC Master > 4 choose 175
    c, V = r.c, r.V
    await r.servizio('persistent_notification.create', {'notification_id': c.N('vmc_master_verifica_filtro'), 'title': Modello(M.m0824), 'message': Modello(M.m0831)})


async def s1298(r):
    # automazione Automazione VMC Master > 4 choose 176
    c, V = r.c, r.V
    await r.servizio('script.turn_on', {}, {'entity_id': [c.N('script.vmc_master_notifica_cambio_filtro')]})


async def s1299(r):
    # automazione Automazione VMC Master > 4 choose 177
    c, V = r.c, r.V
    await r.servizio('script.turn_on', {}, {'entity_id': [c.N('script.vmc_master_notifica_velocita_0')]})


async def s1300(r):
    # automazione Automazione VMC Master > 4 choose 178
    c, V = r.c, r.V
    await r.servizio('script.turn_on', {}, {'entity_id': [c.N('script.vmc_master_notifica_velocita_diversa_da_0')]})


async def s1301(r):
    # automazione Automazione VMC Master > 4 choose 179
    c, V = r.c, r.V
    await r.servizio('script.turn_on', {}, {'entity_id': [c.N('script.vmc_master_notifica_errore_temp_esterna')]})


async def s1302(r):
    # automazione Automazione VMC Master > 4 choose 180
    c, V = r.c, r.V
    await r.servizio('script.turn_on', {}, {'entity_id': [c.N('script.vmc_master_notifica_errore_temp_interna')]})


async def s1303(r):
    # automazione Automazione VMC Master > 4 choose 181
    c, V = r.c, r.V
    await r.servizio('script.turn_on', {}, {'entity_id': [c.N('script.vmc_master_notifica_errore_umidita_esterna')]})


async def s1304(r):
    # automazione Automazione VMC Master > 4 choose 182
    c, V = r.c, r.V
    await r.servizio('script.turn_on', {}, {'entity_id': [c.N('script.vmc_master_notifica_errore_umidita_interna')]})


async def s1305(r):
    # automazione Automazione VMC Master > 4 choose 183
    c, V = r.c, r.V
    await r.servizio('script.turn_on', {}, {'entity_id': [c.N('script.vmc_master_notifica_errore_co2_interna')]})


async def s1306(r):
    # automazione Automazione VMC Master > 4 choose 184
    c, V = r.c, r.V
    await r.servizio('script.turn_on', {}, {'entity_id': [c.N('script.vmc_master_upgrade_sensors')]}, alias='Avvia Agg. Sensori senza attenderne la fine (79 s), così le allerte e il Black-Out non restano in coda')


async def s1307(r):
    # automazione Automazione VMC Master > 4 choose 185
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia')]})
    r.verifica()
    if r.prova((k0663, )):
        await r.sotto(s1308)
    else:
        await r.sotto(s1339)


async def s1308(r):
    # automazione Automazione VMC Master > 4 choose 185 > 1 then
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0653, )):
        await r.sotto(s1309)
    elif r.prova((k0654, )):
        await r.sotto(s1312)
    elif r.prova((k0655, )):
        await r.sotto(s1315)
    elif r.prova((k0656, )):
        await r.sotto(s1318)
    elif r.prova((k0657, )):
        await r.sotto(s1321)
    elif r.prova((k0658, )):
        await r.sotto(s1324)
    elif r.prova((k0659, )):
        await r.sotto(s1327)
    elif r.prova((k0660, )):
        await r.sotto(s1330)
    elif r.prova((k0661, )):
        await r.sotto(s1333)
    elif r.prova((k0662, )):
        await r.sotto(s1336)


async def s1309(r):
    # automazione Automazione VMC Master > 4 choose 185 > 1 then > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1310, (k0330, ))


async def s1310(r):
    # automazione Automazione VMC Master > 4 choose 185 > 1 then > 0 choose 0 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0452), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), None, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0097, )):
        await r.sotto(s1311)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0612), 'milliseconds': 0})


async def s1311(r):
    # automazione Automazione VMC Master > 4 choose 185 > 1 then > 0 choose 0 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (lo 0 non ancora aggiornato non va preso per una scelta dell'utente)")


async def s1312(r):
    # automazione Automazione VMC Master > 4 choose 185 > 1 then > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1313, (k0327, ))


async def s1313(r):
    # automazione Automazione VMC Master > 4 choose 185 > 1 then > 0 choose 1 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0452), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0097, )):
        await r.sotto(s1314)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0612), 'milliseconds': 0})


async def s1314(r):
    # automazione Automazione VMC Master > 4 choose 185 > 1 then > 0 choose 1 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (lo 0 non ancora aggiornato non va preso per una scelta dell'utente)")


async def s1315(r):
    # automazione Automazione VMC Master > 4 choose 185 > 1 then > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1316, (k0330, ))


async def s1316(r):
    # automazione Automazione VMC Master > 4 choose 185 > 1 then > 0 choose 2 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0452), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0097, )):
        await r.sotto(s1317)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0612), 'milliseconds': 0})


async def s1317(r):
    # automazione Automazione VMC Master > 4 choose 185 > 1 then > 0 choose 2 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (lo 0 non ancora aggiornato non va preso per una scelta dell'utente)")


async def s1318(r):
    # automazione Automazione VMC Master > 4 choose 185 > 1 then > 0 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1319, (k0332, ))


async def s1319(r):
    # automazione Automazione VMC Master > 4 choose 185 > 1 then > 0 choose 3 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0452), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0097, )):
        await r.sotto(s1320)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0612), 'milliseconds': 0})


async def s1320(r):
    # automazione Automazione VMC Master > 4 choose 185 > 1 then > 0 choose 3 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (lo 0 non ancora aggiornato non va preso per una scelta dell'utente)")


async def s1321(r):
    # automazione Automazione VMC Master > 4 choose 185 > 1 then > 0 choose 4
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1322, (k0334, ))


async def s1322(r):
    # automazione Automazione VMC Master > 4 choose 185 > 1 then > 0 choose 4 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0452), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0097, )):
        await r.sotto(s1323)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0612), 'milliseconds': 0})


async def s1323(r):
    # automazione Automazione VMC Master > 4 choose 185 > 1 then > 0 choose 4 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (lo 0 non ancora aggiornato non va preso per una scelta dell'utente)")


async def s1324(r):
    # automazione Automazione VMC Master > 4 choose 185 > 1 then > 0 choose 5
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1325, (k0336, ))


async def s1325(r):
    # automazione Automazione VMC Master > 4 choose 185 > 1 then > 0 choose 5 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0452), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0097, )):
        await r.sotto(s1326)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0612), 'milliseconds': 0})


async def s1326(r):
    # automazione Automazione VMC Master > 4 choose 185 > 1 then > 0 choose 5 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (lo 0 non ancora aggiornato non va preso per una scelta dell'utente)")


async def s1327(r):
    # automazione Automazione VMC Master > 4 choose 185 > 1 then > 0 choose 6
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1328, (k0338, ))


async def s1328(r):
    # automazione Automazione VMC Master > 4 choose 185 > 1 then > 0 choose 6 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0452), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0097, )):
        await r.sotto(s1329)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0612), 'milliseconds': 0})


async def s1329(r):
    # automazione Automazione VMC Master > 4 choose 185 > 1 then > 0 choose 6 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (lo 0 non ancora aggiornato non va preso per una scelta dell'utente)")


async def s1330(r):
    # automazione Automazione VMC Master > 4 choose 185 > 1 then > 0 choose 7
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1331, (k0340, ))


async def s1331(r):
    # automazione Automazione VMC Master > 4 choose 185 > 1 then > 0 choose 7 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0452), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0097, )):
        await r.sotto(s1332)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0612), 'milliseconds': 0})


async def s1332(r):
    # automazione Automazione VMC Master > 4 choose 185 > 1 then > 0 choose 7 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (lo 0 non ancora aggiornato non va preso per una scelta dell'utente)")


async def s1333(r):
    # automazione Automazione VMC Master > 4 choose 185 > 1 then > 0 choose 8
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1334, (k0330, ))


async def s1334(r):
    # automazione Automazione VMC Master > 4 choose 185 > 1 then > 0 choose 8 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0452), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0097, )):
        await r.sotto(s1335)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0612), 'milliseconds': 0})


async def s1335(r):
    # automazione Automazione VMC Master > 4 choose 185 > 1 then > 0 choose 8 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (lo 0 non ancora aggiornato non va preso per una scelta dell'utente)")


async def s1336(r):
    # automazione Automazione VMC Master > 4 choose 185 > 1 then > 0 choose 9
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1337, (k0342, ))


async def s1337(r):
    # automazione Automazione VMC Master > 4 choose 185 > 1 then > 0 choose 9 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0452), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0097, )):
        await r.sotto(s1338)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0612), 'milliseconds': 0})


async def s1338(r):
    # automazione Automazione VMC Master > 4 choose 185 > 1 then > 0 choose 9 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (lo 0 non ancora aggiornato non va preso per una scelta dell'utente)")


async def s1339(r):
    # automazione Automazione VMC Master > 4 choose 185 > 1 else
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0664, )):
        await r.sotto(s1340)
    elif r.prova((k0665, )):
        await r.sotto(s1343)
    elif r.prova((k0666, )):
        await r.sotto(s1346)
    elif r.prova((k0667, )):
        await r.sotto(s1349)
    elif r.prova((k0668, )):
        await r.sotto(s1352)
    elif r.prova((k0669, )):
        await r.sotto(s1355)
    elif r.prova((k0670, )):
        await r.sotto(s1358)


async def s1340(r):
    # automazione Automazione VMC Master > 4 choose 185 > 1 else > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_1')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1341, (k0330, ))


async def s1341(r):
    # automazione Automazione VMC Master > 4 choose 185 > 1 else > 0 choose 0 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0452), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0097, )):
        await r.sotto(s1342)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0612), 'milliseconds': 0})


async def s1342(r):
    # automazione Automazione VMC Master > 4 choose 185 > 1 else > 0 choose 0 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1343(r):
    # automazione Automazione VMC Master > 4 choose 185 > 1 else > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_2')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1344, (k0332, ))


async def s1344(r):
    # automazione Automazione VMC Master > 4 choose 185 > 1 else > 0 choose 1 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0452), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0097, )):
        await r.sotto(s1345)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0612), 'milliseconds': 0})


async def s1345(r):
    # automazione Automazione VMC Master > 4 choose 185 > 1 else > 0 choose 1 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1346(r):
    # automazione Automazione VMC Master > 4 choose 185 > 1 else > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_3')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1347, (k0334, ))


async def s1347(r):
    # automazione Automazione VMC Master > 4 choose 185 > 1 else > 0 choose 2 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0452), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0097, )):
        await r.sotto(s1348)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0612), 'milliseconds': 0})


async def s1348(r):
    # automazione Automazione VMC Master > 4 choose 185 > 1 else > 0 choose 2 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1349(r):
    # automazione Automazione VMC Master > 4 choose 185 > 1 else > 0 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_4')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1350, (k0336, ))


async def s1350(r):
    # automazione Automazione VMC Master > 4 choose 185 > 1 else > 0 choose 3 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0452), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0097, )):
        await r.sotto(s1351)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0612), 'milliseconds': 0})


async def s1351(r):
    # automazione Automazione VMC Master > 4 choose 185 > 1 else > 0 choose 3 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1352(r):
    # automazione Automazione VMC Master > 4 choose 185 > 1 else > 0 choose 4
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1353, (k0338, ))


async def s1353(r):
    # automazione Automazione VMC Master > 4 choose 185 > 1 else > 0 choose 4 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0452), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0097, )):
        await r.sotto(s1354)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0612), 'milliseconds': 0})


async def s1354(r):
    # automazione Automazione VMC Master > 4 choose 185 > 1 else > 0 choose 4 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1355(r):
    # automazione Automazione VMC Master > 4 choose 185 > 1 else > 0 choose 5
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1356, (k0340, ))


async def s1356(r):
    # automazione Automazione VMC Master > 4 choose 185 > 1 else > 0 choose 5 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0452), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0097, )):
        await r.sotto(s1357)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0612), 'milliseconds': 0})


async def s1357(r):
    # automazione Automazione VMC Master > 4 choose 185 > 1 else > 0 choose 5 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1358(r):
    # automazione Automazione VMC Master > 4 choose 185 > 1 else > 0 choose 6
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1359, (k0342, ))


async def s1359(r):
    # automazione Automazione VMC Master > 4 choose 185 > 1 else > 0 choose 6 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0452), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0097, )):
        await r.sotto(s1360)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0612), 'milliseconds': 0})


async def s1360(r):
    # automazione Automazione VMC Master > 4 choose 185 > 1 else > 0 choose 6 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1361(r):
    # automazione Automazione VMC Master > 4 choose 186
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]}, alias="Fine Umidità -> spegne la Spia Umidità e le memorie di velocità dell'Umidità")
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1362, (k0330, ))
    r.verifica()
    if r.prova((k0672, )):
        await r.sotto(s1364)


async def s1362(r):
    # automazione Automazione VMC Master > 4 choose 186 > 2 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0452), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')]}, alias='Inquinanti come partiti da Velocità 0 -> memoria Partenza e Ritorno a Velocità 0')
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias="Spegne le memorie Inquinanti della velocità alzata dall'Umidità")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0097, )):
        await r.sotto(s1363)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0455), 'milliseconds': 0})


async def s1363(r):
    # automazione Automazione VMC Master > 4 choose 186 > 2 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1364(r):
    # automazione Automazione VMC Master > 4 choose 186 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s1365(r):
    # automazione Automazione VMC Master > 4 choose 187
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia')]})
    r.verifica()
    if r.prova((k0677, )):
        await r.sotto(s1366)
    elif r.prova((k0679, )):
        await r.sotto(s1372)
    elif r.prova((k0682, )):
        await r.sotto(s1377)
    elif r.prova((k0685, )):
        await r.sotto(s1382)
    elif r.prova((k0688, )):
        await r.sotto(s1387)
    elif r.prova((k0691, )):
        await r.sotto(s1392)
    elif r.prova((k0695, )):
        await r.sotto(s1397)
    elif r.prova((k0698, )):
        await r.sotto(s1404)


async def s1366(r):
    # automazione Automazione VMC Master > 4 choose 187 > 1 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0674, )):
        await r.sotto(s1367)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0675, )):
        await r.sotto(s1368)
    r.verifica()
    await r.ripeti_finche(s1369, (k0327, ))
    r.verifica()
    if r.prova((k0676, )):
        await r.sotto(s1371)


async def s1367(r):
    # automazione Automazione VMC Master > 4 choose 187 > 1 choose 0 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s1368(r):
    # automazione Automazione VMC Master > 4 choose 187 > 1 choose 0 > 3 then
    c, V = r.c, r.V
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta Umidità mantenuta")


async def s1369(r):
    # automazione Automazione VMC Master > 4 choose 187 > 1 choose 0 > 4 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0452), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0097, )):
        await r.sotto(s1370)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0612), 'milliseconds': 0})


async def s1370(r):
    # automazione Automazione VMC Master > 4 choose 187 > 1 choose 0 > 4 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1371(r):
    # automazione Automazione VMC Master > 4 choose 187 > 1 choose 0 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s1372(r):
    # automazione Automazione VMC Master > 4 choose 187 > 1 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0678, )):
        await r.sotto(s1373)
    r.verifica()
    await r.ripeti_finche(s1374, (k0330, ))
    r.verifica()
    if r.prova((k0672, )):
        await r.sotto(s1376)


async def s1373(r):
    # automazione Automazione VMC Master > 4 choose 187 > 1 choose 1 > 2 then
    c, V = r.c, r.V
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta Umidità mantenuta")


async def s1374(r):
    # automazione Automazione VMC Master > 4 choose 187 > 1 choose 1 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0452), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0097, )):
        await r.sotto(s1375)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0612), 'milliseconds': 0})


async def s1375(r):
    # automazione Automazione VMC Master > 4 choose 187 > 1 choose 1 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1376(r):
    # automazione Automazione VMC Master > 4 choose 187 > 1 choose 1 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s1377(r):
    # automazione Automazione VMC Master > 4 choose 187 > 1 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0680, )):
        await r.sotto(s1378)
    r.verifica()
    await r.ripeti_finche(s1379, (k0332, ))
    r.verifica()
    if r.prova((k0681, )):
        await r.sotto(s1381)


async def s1378(r):
    # automazione Automazione VMC Master > 4 choose 187 > 1 choose 2 > 2 then
    c, V = r.c, r.V
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta Umidità mantenuta")


async def s1379(r):
    # automazione Automazione VMC Master > 4 choose 187 > 1 choose 2 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0452), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0097, )):
        await r.sotto(s1380)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0612), 'milliseconds': 0})


async def s1380(r):
    # automazione Automazione VMC Master > 4 choose 187 > 1 choose 2 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1381(r):
    # automazione Automazione VMC Master > 4 choose 187 > 1 choose 2 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_2')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s1382(r):
    # automazione Automazione VMC Master > 4 choose 187 > 1 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0683, )):
        await r.sotto(s1383)
    r.verifica()
    await r.ripeti_finche(s1384, (k0334, ))
    r.verifica()
    if r.prova((k0684, )):
        await r.sotto(s1386)


async def s1383(r):
    # automazione Automazione VMC Master > 4 choose 187 > 1 choose 3 > 2 then
    c, V = r.c, r.V
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta Umidità mantenuta")


async def s1384(r):
    # automazione Automazione VMC Master > 4 choose 187 > 1 choose 3 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0452), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0097, )):
        await r.sotto(s1385)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0612), 'milliseconds': 0})


async def s1385(r):
    # automazione Automazione VMC Master > 4 choose 187 > 1 choose 3 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1386(r):
    # automazione Automazione VMC Master > 4 choose 187 > 1 choose 3 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_3')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s1387(r):
    # automazione Automazione VMC Master > 4 choose 187 > 1 choose 4
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0686, )):
        await r.sotto(s1388)
    r.verifica()
    await r.ripeti_finche(s1389, (k0336, ))
    r.verifica()
    if r.prova((k0687, )):
        await r.sotto(s1391)


async def s1388(r):
    # automazione Automazione VMC Master > 4 choose 187 > 1 choose 4 > 2 then
    c, V = r.c, r.V
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta Umidità mantenuta")


async def s1389(r):
    # automazione Automazione VMC Master > 4 choose 187 > 1 choose 4 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0452), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0097, )):
        await r.sotto(s1390)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0612), 'milliseconds': 0})


async def s1390(r):
    # automazione Automazione VMC Master > 4 choose 187 > 1 choose 4 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1391(r):
    # automazione Automazione VMC Master > 4 choose 187 > 1 choose 4 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_4')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s1392(r):
    # automazione Automazione VMC Master > 4 choose 187 > 1 choose 5
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0689, )):
        await r.sotto(s1393)
    r.verifica()
    await r.ripeti_finche(s1394, (k0338, ))
    r.verifica()
    if r.prova((k0690, )):
        await r.sotto(s1396)


async def s1393(r):
    # automazione Automazione VMC Master > 4 choose 187 > 1 choose 5 > 2 then
    c, V = r.c, r.V
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta Umidità mantenuta")


async def s1394(r):
    # automazione Automazione VMC Master > 4 choose 187 > 1 choose 5 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0452), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0097, )):
        await r.sotto(s1395)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0612), 'milliseconds': 0})


async def s1395(r):
    # automazione Automazione VMC Master > 4 choose 187 > 1 choose 5 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1396(r):
    # automazione Automazione VMC Master > 4 choose 187 > 1 choose 5 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_notturna')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s1397(r):
    # automazione Automazione VMC Master > 4 choose 187 > 1 choose 6
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0692, )):
        await r.sotto(s1398)
    r.verifica()
    await r.ripeti_finche(s1399, (k0693, ))
    r.variabili({'velocita_fine_allerta': Modello(M.m0554)}, alias='Velocità di fine allerta (per il ripristino dopo un Black-Out)')
    r.verifica()
    if r.prova((k0694, )):
        await r.sotto(s1403)


async def s1398(r):
    # automazione Automazione VMC Master > 4 choose 187 > 1 choose 6 > 2 then
    c, V = r.c, r.V
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta Umidità mantenuta")


async def s1399(r):
    # automazione Automazione VMC Master > 4 choose 187 > 1 choose 6 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0452), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    r.verifica()
    if r.prova((k0242, )):
        await r.sotto(s1400)
    else:
        await r.sotto(s1401)
    r.verifica()
    if r.prova((k0097, )):
        await r.sotto(s1402)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0612), 'milliseconds': 0})


async def s1400(r):
    # automazione Automazione VMC Master > 4 choose 187 > 1 choose 6 > 3 repeat > 1 then
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')


async def s1401(r):
    # automazione Automazione VMC Master > 4 choose 187 > 1 choose 6 > 3 repeat > 1 else
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')


async def s1402(r):
    # automazione Automazione VMC Master > 4 choose 187 > 1 choose 6 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1403(r):
    # automazione Automazione VMC Master > 4 choose 187 > 1 choose 6 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': Modello(M.m0555)})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0556)})


async def s1404(r):
    # automazione Automazione VMC Master > 4 choose 187 > 1 choose 7
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0696, )):
        await r.sotto(s1405)
    r.verifica()
    await r.ripeti_finche(s1406, (k0342, ))
    r.verifica()
    if r.prova((k0697, )):
        await r.sotto(s1408)


async def s1405(r):
    # automazione Automazione VMC Master > 4 choose 187 > 1 choose 7 > 2 then
    c, V = r.c, r.V
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta Umidità mantenuta")


async def s1406(r):
    # automazione Automazione VMC Master > 4 choose 187 > 1 choose 7 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0452), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0097, )):
        await r.sotto(s1407)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0612), 'milliseconds': 0})


async def s1407(r):
    # automazione Automazione VMC Master > 4 choose 187 > 1 choose 7 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1408(r):
    # automazione Automazione VMC Master > 4 choose 187 > 1 choose 7 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s1409(r):
    # automazione Automazione VMC Master > 4 choose 188
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0701, )):
        await r.sotto(s1410)
    else:
        await r.sotto(s1413)


async def s1410(r):
    # automazione Automazione VMC Master > 4 choose 188 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0')]}, alias="La Velocità 0 non è più mantenuta (la VMC riparte con la velocità dell'Umidità)")
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372), 'free_con_allerte': Modello(M.m0589), 'vel_avvio': Modello(M.m0590), 'comando_avvio': Modello(M.m0877)}, alias="Velocità di avvio come nell'opzione 175 (programmata; Velocità 1 se è programmata Free Cool./Heat. con allerte Free); una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, con cui l'Umidità riporta comunque la VMC alla velocità di avvio [Foglio Logiche A21, A27]")
    r.verifica()
    await r.ripeti_finche(s1411, (k0700, ))


async def s1411(r):
    # automazione Automazione VMC Master > 4 choose 188 > 0 then > 2 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0452), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(Modello(M.m0878), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0097, )):
        await r.sotto(s1412)
    await r.pausa({'seconds': Modello(M.m0612)})


async def s1412(r):
    # automazione Automazione VMC Master > 4 choose 188 > 0 then > 2 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1413(r):
    # automazione Automazione VMC Master > 4 choose 188 > 0 else
    c, V = r.c, r.V
    if not r.passo_condizione(k0702, "Solo con uno stato precedente valido, cioè Velocità 0 scelta dall'utente - con la lettura appena tornata disponibile (stato precedente OFF-Line o Non disponibile) nessuna memoria cambiata (B4-4); vale anche a Umidità finita con la Spia Umidità ancora accesa, per esempio la Velocità 0 scelta dall'utente durante gli Inquinanti o il Δ Temp. e ripristinata alla loro fine (la Velocità 0 resta)"):
        return
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1414, (k0327, ))


async def s1414(r):
    # automazione Automazione VMC Master > 4 choose 188 > 0 else > 4 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0452), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0097, )):
        await r.sotto(s1415)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0612), 'milliseconds': 0})


async def s1415(r):
    # automazione Automazione VMC Master > 4 choose 188 > 0 else > 4 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1416(r):
    # automazione Automazione VMC Master > 4 choose 189
    c, V = r.c, r.V
    if not r.passo_condizione(k0704, "Umidità partita da Velocità 0, nell'attesa della fine (umidità già rientrata), con una velocità scelta durante l'Umidità già memorizzata -> la velocità di avvio scelta non cambia nulla: resta la memoria e il ripristino di fine Umidità rimanda la velocità scelta prima [Foglio Logiche A21]"):
        return
    r.verifica()
    if r.prova((k0705, )):
        await r.sotto(s1417)
    elif r.prova((k0706, )):
        await r.sotto(s1420)
    elif r.prova((k0707, )):
        await r.sotto(s1423)


async def s1417(r):
    # automazione Automazione VMC Master > 4 choose 189 > 1 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1418, (k0330, ))


async def s1418(r):
    # automazione Automazione VMC Master > 4 choose 189 > 1 choose 0 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0452), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0097, )):
        await r.sotto(s1419)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0612), 'milliseconds': 0})


async def s1419(r):
    # automazione Automazione VMC Master > 4 choose 189 > 1 choose 0 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1420(r):
    # automazione Automazione VMC Master > 4 choose 189 > 1 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_1')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1421, (k0330, ))


async def s1421(r):
    # automazione Automazione VMC Master > 4 choose 189 > 1 choose 1 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0452), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0097, )):
        await r.sotto(s1422)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0612), 'milliseconds': 0})


async def s1422(r):
    # automazione Automazione VMC Master > 4 choose 189 > 1 choose 1 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1423(r):
    # automazione Automazione VMC Master > 4 choose 189 > 1 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})


async def s1424(r):
    # automazione Automazione VMC Master > 4 choose 190
    c, V = r.c, r.V
    if not r.passo_condizione(k0704, "Umidità partita da Velocità 0, nell'attesa della fine (umidità già rientrata), con una velocità scelta durante l'Umidità già memorizzata -> la velocità di avvio scelta non cambia nulla: resta la memoria e il ripristino di fine Umidità rimanda la velocità scelta prima [Foglio Logiche A21]"):
        return
    r.verifica()
    if r.prova((k0706, )):
        await r.sotto(s1425)
    else:
        await r.sotto(s1428)


async def s1425(r):
    # automazione Automazione VMC Master > 4 choose 190 > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_2')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1426, (k0332, ))


async def s1426(r):
    # automazione Automazione VMC Master > 4 choose 190 > 1 then > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0452), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0097, )):
        await r.sotto(s1427)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0612), 'milliseconds': 0})


async def s1427(r):
    # automazione Automazione VMC Master > 4 choose 190 > 1 then > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1428(r):
    # automazione Automazione VMC Master > 4 choose 190 > 1 else
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})


async def s1429(r):
    # automazione Automazione VMC Master > 4 choose 191
    c, V = r.c, r.V
    if not r.passo_condizione(k0704, "Umidità partita da Velocità 0, nell'attesa della fine (umidità già rientrata), con una velocità scelta durante l'Umidità già memorizzata -> la velocità di avvio scelta non cambia nulla: resta la memoria e il ripristino di fine Umidità rimanda la velocità scelta prima [Foglio Logiche A21]"):
        return
    r.verifica()
    if r.prova((k0706, )):
        await r.sotto(s1430)
    else:
        await r.sotto(s1433)


async def s1430(r):
    # automazione Automazione VMC Master > 4 choose 191 > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_3')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1431, (k0334, ))


async def s1431(r):
    # automazione Automazione VMC Master > 4 choose 191 > 1 then > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0452), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0097, )):
        await r.sotto(s1432)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0612), 'milliseconds': 0})


async def s1432(r):
    # automazione Automazione VMC Master > 4 choose 191 > 1 then > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1433(r):
    # automazione Automazione VMC Master > 4 choose 191 > 1 else
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})


async def s1434(r):
    # automazione Automazione VMC Master > 4 choose 192
    c, V = r.c, r.V
    if not r.passo_condizione(k0704, "Umidità partita da Velocità 0, nell'attesa della fine (umidità già rientrata), con una velocità scelta durante l'Umidità già memorizzata -> la velocità di avvio scelta non cambia nulla: resta la memoria e il ripristino di fine Umidità rimanda la velocità scelta prima [Foglio Logiche A21]"):
        return
    r.verifica()
    if r.prova((k0706, )):
        await r.sotto(s1435)
    else:
        await r.sotto(s1438)


async def s1435(r):
    # automazione Automazione VMC Master > 4 choose 192 > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_4')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1436, (k0336, ))


async def s1436(r):
    # automazione Automazione VMC Master > 4 choose 192 > 1 then > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0452), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0097, )):
        await r.sotto(s1437)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0612), 'milliseconds': 0})


async def s1437(r):
    # automazione Automazione VMC Master > 4 choose 192 > 1 then > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1438(r):
    # automazione Automazione VMC Master > 4 choose 192 > 1 else
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})


async def s1439(r):
    # automazione Automazione VMC Master > 4 choose 193
    c, V = r.c, r.V
    if not r.passo_condizione(k0704, "Umidità partita da Velocità 0, nell'attesa della fine (umidità già rientrata), con una velocità scelta durante l'Umidità già memorizzata -> la velocità di avvio scelta non cambia nulla: resta la memoria e il ripristino di fine Umidità rimanda la velocità scelta prima [Foglio Logiche A21]"):
        return
    r.verifica()
    if r.prova((k0706, )):
        await r.sotto(s1440)
    else:
        await r.sotto(s1443)


async def s1440(r):
    # automazione Automazione VMC Master > 4 choose 193 > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1441, (k0338, ))


async def s1441(r):
    # automazione Automazione VMC Master > 4 choose 193 > 1 then > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0452), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0097, )):
        await r.sotto(s1442)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0612), 'milliseconds': 0})


async def s1442(r):
    # automazione Automazione VMC Master > 4 choose 193 > 1 then > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1443(r):
    # automazione Automazione VMC Master > 4 choose 193 > 1 else
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})


async def s1444(r):
    # automazione Automazione VMC Master > 4 choose 194
    c, V = r.c, r.V
    if not r.passo_condizione(k0704, "Umidità partita da Velocità 0, nell'attesa della fine (umidità già rientrata), con una velocità scelta durante l'Umidità già memorizzata -> la velocità di avvio scelta non cambia nulla: resta la memoria e il ripristino di fine Umidità rimanda la velocità scelta prima [Foglio Logiche A21]"):
        return
    r.verifica()
    if r.prova((k0706, )):
        await r.sotto(s1445)
    else:
        await r.sotto(s1448)


async def s1445(r):
    # automazione Automazione VMC Master > 4 choose 194 > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1446, (k0342, ))


async def s1446(r):
    # automazione Automazione VMC Master > 4 choose 194 > 1 then > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0452), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0097, )):
        await r.sotto(s1447)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0612), 'milliseconds': 0})


async def s1447(r):
    # automazione Automazione VMC Master > 4 choose 194 > 1 then > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1448(r):
    # automazione Automazione VMC Master > 4 choose 194 > 1 else
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})


async def s1449(r):
    # automazione Automazione VMC Master > 4 choose 195
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0714, )):
        await r.sotto(s1450)
    else:
        await r.sotto(s1451)


async def s1450(r):
    # automazione Automazione VMC Master > 4 choose 195 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})


async def s1451(r):
    # automazione Automazione VMC Master > 4 choose 195 > 0 else
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1452, (k0340, ))


async def s1452(r):
    # automazione Automazione VMC Master > 4 choose 195 > 0 else > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0452), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0097, )):
        await r.sotto(s1453)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0612), 'milliseconds': 0})


async def s1453(r):
    # automazione Automazione VMC Master > 4 choose 195 > 0 else > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1454(r):
    # automazione Automazione VMC Master > 4 choose 196
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0716, )):
        await r.sotto(s1455)
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia')]}, alias='Attivazione Spia Δ Temp. > 23 [°C]')
    r.verifica()
    if r.prova((k0720, )):
        await r.sotto(s1456)
    elif r.prova((k0726, )):
        await r.sotto(s1462)
    elif r.prova((k0731, )):
        await r.sotto(s1468)
    elif r.prova((k0736, )):
        await r.sotto(s1473)
    elif r.prova((k0741, )):
        await r.sotto(s1478)
    elif r.prova((k0746, )):
        await r.sotto(s1483)
    elif r.prova((k0751, )):
        await r.sotto(s1488)
    elif r.prova((k0756, )):
        await r.sotto(s1493)


async def s1455(r):
    # automazione Automazione VMC Master > 4 choose 196 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})


async def s1456(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0717, )):
        await r.sotto(s1457)
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 1) [Foglio Logiche D6, A27]")
    r.verifica()
    await r.ripeti_finche(s1458, (k0477, ))
    r.verifica()
    if r.prova((k0478, )):
        await r.sotto(s1460)
    else:
        await r.sotto(s1461)


async def s1457(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 0 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s1458(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 0 > 4 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0452), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0097, )):
        await r.sotto(s1459)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0455), 'milliseconds': 0})


async def s1459(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 0 > 4 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1460(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 0 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0501)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s1461(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 0 > 5 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1462(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 1
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0721, )):
        await r.sotto(s1463)
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 1) [Foglio Logiche D6, A27]")
    r.verifica()
    await r.ripeti_finche(s1464, (k0722, ))
    r.verifica()
    if r.prova((k0723, )):
        await r.sotto(s1466)
    else:
        await r.sotto(s1467)


async def s1463(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 1 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})


async def s1464(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 1 > 2 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0452), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0097, )):
        await r.sotto(s1465)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0455), 'milliseconds': 0})


async def s1465(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 1 > 2 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1466(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 1 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0501)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s1467(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 1 > 3 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1468(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 1) [Foglio Logiche D6, A27]")
    r.verifica()
    await r.ripeti_finche(s1469, (k0727, ))
    r.verifica()
    if r.prova((k0728, )):
        await r.sotto(s1471)
    else:
        await r.sotto(s1472)


async def s1469(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 2 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0452), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0097, )):
        await r.sotto(s1470)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0455), 'milliseconds': 0})


async def s1470(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 2 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1471(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 2 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0501)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s1472(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 2 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1473(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 1) [Foglio Logiche D6, A27]")
    r.verifica()
    await r.ripeti_finche(s1474, (k0732, ))
    r.verifica()
    if r.prova((k0733, )):
        await r.sotto(s1476)
    else:
        await r.sotto(s1477)


async def s1474(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 3 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0452), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0097, )):
        await r.sotto(s1475)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0455), 'milliseconds': 0})


async def s1475(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 3 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1476(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 3 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0501)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s1477(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 3 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1478(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 4
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 1) [Foglio Logiche D6, A27]")
    r.verifica()
    await r.ripeti_finche(s1479, (k0737, ))
    r.verifica()
    if r.prova((k0738, )):
        await r.sotto(s1481)
    else:
        await r.sotto(s1482)


async def s1479(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 4 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0452), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0097, )):
        await r.sotto(s1480)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0455), 'milliseconds': 0})


async def s1480(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 4 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1481(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 4 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0501)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s1482(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 4 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1483(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 5
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 1) [Foglio Logiche D6, A27]")
    r.verifica()
    await r.ripeti_finche(s1484, (k0742, ))
    r.verifica()
    if r.prova((k0743, )):
        await r.sotto(s1486)
    else:
        await r.sotto(s1487)


async def s1484(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 5 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0452), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0097, )):
        await r.sotto(s1485)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0455), 'milliseconds': 0})


async def s1485(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 5 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1486(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 5 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0501)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s1487(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 5 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1488(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 6
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 1) [Foglio Logiche D6, A27]")
    r.verifica()
    await r.ripeti_finche(s1489, (k0747, ))
    r.verifica()
    if r.prova((k0748, )):
        await r.sotto(s1491)
    else:
        await r.sotto(s1492)


async def s1489(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 6 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0452), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0097, )):
        await r.sotto(s1490)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0455), 'milliseconds': 0})


async def s1490(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 6 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1491(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 6 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0501)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s1492(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 6 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1493(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 7
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 1) [Foglio Logiche D6, A27]")
    r.verifica()
    await r.ripeti_finche(s1494, (k0752, ))
    r.verifica()
    if r.prova((k0753, )):
        await r.sotto(s1496)
    else:
        await r.sotto(s1497)


async def s1494(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 7 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0452), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0097, )):
        await r.sotto(s1495)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0455), 'milliseconds': 0})


async def s1495(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 7 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1496(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 7 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0501)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s1497(r):
    # automazione Automazione VMC Master > 4 choose 196 > 2 choose 7 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1498(r):
    # automazione Automazione VMC Master > 4 choose 197
    c, V = r.c, r.V
    r.variabili({'fasce_dentro_l_allerta': Modello(M.m0912)}, alias="Fasce del Calendario di oggi iniziate e finite durante il Δ Temp. (la Fascia non parte durante l'allerta, quindi la sua Spia è rimasta spenta)")
    r.verifica()
    if r.prova((k0578, )):
        await r.sotto(s1499)
    r.verifica()
    if r.prova((k0579, )):
        await r.sotto(s1500)
    else:
        await r.sotto(s1501)
    r.variabili({'vel_fine_delta': Modello(M.m0001), 'memoria_inquinanti_fine_delta': Modello(M.m0913)}, alias='Velocità letta a fine allerta Δ Temp. e memoria Inquinanti della stessa velocità')
    r.verifica()
    if r.prova((k0761, )):
        await r.sotto(s1503)
    r.verifica()
    if r.prova((k0762, )):
        await r.sotto(s1506)
    elif r.prova((k0763, )):
        await r.sotto(s1512)
    elif r.prova((k0764, )):
        await r.sotto(s1519)
    elif r.prova((k0765, )):
        await r.sotto(s1526)
    elif r.prova((k0766, )):
        await r.sotto(s1533)
    elif r.prova((k0767, )):
        await r.sotto(s1540)
    elif r.prova((k0768, )):
        await r.sotto(s1547)
    elif r.prova((k0769, )):
        await r.sotto(s1554)


async def s1499(r):
    # automazione Automazione VMC Master > 4 choose 197 > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': Modello(M.m0789)})


async def s1500(r):
    # automazione Automazione VMC Master > 4 choose 197 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_comando_non_eseguito')]}, alias='Spia Comando non eseguito del Calendario OFF: il comando lo rifà il Calendario (la fascia finita o iniziata comanda da sé la VMC)')
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia'), c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.verifica()
    raise Ferma('Ripresa lasciata al Calendario')


async def s1501(r):
    # automazione Automazione VMC Master > 4 choose 197 > 2 else
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0580, )):
        await r.sotto(s1502)


async def s1502(r):
    # automazione Automazione VMC Master > 4 choose 197 > 2 else > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_comando_non_eseguito')]})
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_comando_non_eseguito')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia'), c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.verifica()
    raise Ferma('Ripresa lasciata al Calendario (comando del Calendario in sospeso)')


async def s1503(r):
    # automazione Automazione VMC Master > 4 choose 197 > 4 then
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0759, )):
        await r.sotto(s1504)
    r.verifica()
    if r.prova((k0760, )):
        await r.sotto(s1505)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia'), c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta Δ Temp. mantenuta")


async def s1504(r):
    # automazione Automazione VMC Master > 4 choose 197 > 4 then > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': Modello(M.m0914)})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': Modello(M.m0915)})


async def s1505(r):
    # automazione Automazione VMC Master > 4 choose 197 > 4 then > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s1506(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia'), c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1507, (k0215, ))
    r.verifica()
    if r.prova((k0216, )):
        await r.sotto(s1509)
    else:
        await r.sotto(s1510)
    r.verifica()
    if r.prova((k0217, )):
        await r.sotto(s1511)


async def s1507(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 0 > 2 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0452), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0097, )):
        await r.sotto(s1508)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0455), 'milliseconds': 0})


async def s1508(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 0 > 2 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1509(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 0 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0480)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s1510(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 0 > 3 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1511(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 0 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s1512(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 1
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0584, )):
        await r.sotto(s1513)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia'), c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1514, (k0183, ))
    r.verifica()
    if r.prova((k0184, )):
        await r.sotto(s1516)
    else:
        await r.sotto(s1517)
    r.verifica()
    if r.prova((k0224, )):
        await r.sotto(s1518)


async def s1513(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 1 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})


async def s1514(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 1 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0452), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0097, )):
        await r.sotto(s1515)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0455), 'milliseconds': 0})


async def s1515(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 1 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1516(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 1 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0501)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s1517(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 1 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1518(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 1 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s1519(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 2
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0586, )):
        await r.sotto(s1520)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia'), c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1521, (k0190, ))
    r.verifica()
    if r.prova((k0191, )):
        await r.sotto(s1523)
    else:
        await r.sotto(s1524)
    r.verifica()
    if r.prova((k0228, )):
        await r.sotto(s1525)


async def s1520(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 2 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})


async def s1521(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 2 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0452), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0097, )):
        await r.sotto(s1522)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0455), 'milliseconds': 0})


async def s1522(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 2 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1523(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 2 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0508)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s1524(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 2 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1525(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 2 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_2')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s1526(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 3
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0588, )):
        await r.sotto(s1527)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia'), c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1528, (k0193, ))
    r.verifica()
    if r.prova((k0194, )):
        await r.sotto(s1530)
    else:
        await r.sotto(s1531)
    r.verifica()
    if r.prova((k0231, )):
        await r.sotto(s1532)


async def s1527(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 3 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})


async def s1528(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 3 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0452), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0097, )):
        await r.sotto(s1529)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0455), 'milliseconds': 0})


async def s1529(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 3 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1530(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 3 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0511)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s1531(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 3 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1532(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 3 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_3')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s1533(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 4
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0590, )):
        await r.sotto(s1534)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia'), c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1535, (k0196, ))
    r.verifica()
    if r.prova((k0197, )):
        await r.sotto(s1537)
    else:
        await r.sotto(s1538)
    r.verifica()
    if r.prova((k0234, )):
        await r.sotto(s1539)


async def s1534(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 4 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})


async def s1535(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 4 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0452), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0097, )):
        await r.sotto(s1536)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0455), 'milliseconds': 0})


async def s1536(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 4 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1537(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 4 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0514)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s1538(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 4 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1539(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 4 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_4')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s1540(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 5
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0592, )):
        await r.sotto(s1541)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia'), c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1542, (k0210, ))
    r.verifica()
    if r.prova((k0211, )):
        await r.sotto(s1544)
    else:
        await r.sotto(s1545)
    r.verifica()
    if r.prova((k0248, )):
        await r.sotto(s1546)


async def s1541(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 5 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})


async def s1542(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 5 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0452), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0097, )):
        await r.sotto(s1543)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0455), 'milliseconds': 0})


async def s1543(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 5 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1544(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 5 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0528)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s1545(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 5 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1546(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 5 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s1547(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 6
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0594, )):
        await r.sotto(s1548)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia'), c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1549, (k0199, ))
    r.verifica()
    if r.prova((k0200, )):
        await r.sotto(s1551)
    else:
        await r.sotto(s1552)
    r.verifica()
    if r.prova((k0237, )):
        await r.sotto(s1553)


async def s1548(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 6 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})


async def s1549(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 6 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0452), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0097, )):
        await r.sotto(s1550)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0455), 'milliseconds': 0})


async def s1550(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 6 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1551(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 6 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0517)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s1552(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 6 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1553(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 6 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_notturna')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s1554(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 7
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0596, )):
        await r.sotto(s1555)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia'), c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1556, (k0204, ))
    r.verifica()
    if r.prova((k0205, )):
        await r.sotto(s1558)
    else:
        await r.sotto(s1559)
    r.verifica()
    if r.prova((k0261, )):
        await r.sotto(s1560)


async def s1555(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 7 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})


async def s1556(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 7 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0452), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0097, )):
        await r.sotto(s1557)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0455), 'milliseconds': 0})


async def s1557(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 7 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1558(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 7 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0522)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s1559(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 7 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1560(r):
    # automazione Automazione VMC Master > 4 choose 197 > 5 choose 7 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')]})


async def s1561(r):
    # script vmc_master_aggiorna_elenco_entita_temperatura_esterna
    c, V = r.c, r.V
    await r.servizio('input_select.set_options', {'options': Modello(M.m1016)}, {'entity_id': [c.N('select.vmc_master_selected_temp_external_entity')]})
    await r.pausa(timedelta(days=0, seconds=2, microseconds=0))
    r.verifica()
    if r.prova((k0774, )):
        await r.sotto(s1562)
    elif r.prova((k0773, )):
        await r.sotto(s1567)
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('select.vmc_master_selected_temp_external_entity'), c.N('input_text.vmc_master_last_temp_external_entity')]})


async def s1562(r):
    # script vmc_master_aggiorna_elenco_entita_temperatura_esterna > 2 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0770, )):
        await r.sotto(s1563)
    r.verifica()
    if r.prova((k0772, )):
        await r.sotto(s1564)
    r.verifica()
    if r.prova((k0773, )):
        await r.sotto(s1566)


async def s1563(r):
    # script vmc_master_aggiorna_elenco_entita_temperatura_esterna > 2 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_select.select_option', {'option': Modello(M.m1017)}, {'entity_id': [c.N('select.vmc_master_selected_temp_external_entity')]})
    await r.servizio('persistent_notification.dismiss', {'notification_id': c.N('vmc_master_aggiorna_entita_temperatura_esterna')})


async def s1564(r):
    # script vmc_master_aggiorna_elenco_entita_temperatura_esterna > 2 choose 0 > 1 choose 0
    c, V = r.c, r.V
    await r.servizio('input_select.select_option', {'option': 'Aggiorna Elenco Entità Temperatura Esterna'}, {'entity_id': [c.N('select.vmc_master_selected_temp_external_entity')]})
    r.verifica()
    if r.prova((k0771, )):
        await r.sotto(s1565)


async def s1565(r):
    # script vmc_master_aggiorna_elenco_entita_temperatura_esterna > 2 choose 0 > 1 choose 0 > 1 then
    c, V = r.c, r.V
    await r.servizio('persistent_notification.create', {'notification_id': c.N('vmc_master_aggiorna_entita_temperatura_esterna'), 'title': Modello(M.m0824), 'message': "Aggiornare Manualmente l'Entità Temperatura Esterna"})


async def s1566(r):
    # script vmc_master_aggiorna_elenco_entita_temperatura_esterna > 2 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m1021)}, {'entity_id': [c.N('input_text.vmc_master_last_temp_external_entity')]})


async def s1567(r):
    # script vmc_master_aggiorna_elenco_entita_temperatura_esterna > 2 choose 1
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m1021)}, {'entity_id': [c.N('input_text.vmc_master_last_temp_external_entity')]})
    await r.servizio('persistent_notification.dismiss', {'notification_id': c.N('vmc_master_aggiorna_entita_temperatura_esterna')})


async def s1568(r):
    # script vmc_master_aggiorna_elenco_entita_temperatura_interna
    c, V = r.c, r.V
    await r.servizio('input_select.set_options', {'options': Modello(M.m1024)}, {'entity_id': [c.N('select.vmc_master_selected_temp_internal_entity')]})
    await r.pausa(timedelta(days=0, seconds=2, microseconds=0))
    r.verifica()
    if r.prova((k0779, )):
        await r.sotto(s1569)
    elif r.prova((k0778, )):
        await r.sotto(s1574)
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('select.vmc_master_selected_temp_internal_entity'), c.N('input_text.vmc_master_last_temp_internal_entity')]})


async def s1569(r):
    # script vmc_master_aggiorna_elenco_entita_temperatura_interna > 2 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0775, )):
        await r.sotto(s1570)
    r.verifica()
    if r.prova((k0777, )):
        await r.sotto(s1571)
    r.verifica()
    if r.prova((k0778, )):
        await r.sotto(s1573)


async def s1570(r):
    # script vmc_master_aggiorna_elenco_entita_temperatura_interna > 2 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_select.select_option', {'option': Modello(M.m1025)}, {'entity_id': [c.N('select.vmc_master_selected_temp_internal_entity')]})
    await r.servizio('persistent_notification.dismiss', {'notification_id': c.N('vmc_master_aggiorna_entita_temperatura_interna')})


async def s1571(r):
    # script vmc_master_aggiorna_elenco_entita_temperatura_interna > 2 choose 0 > 1 choose 0
    c, V = r.c, r.V
    await r.servizio('input_select.select_option', {'option': 'Aggiorna Elenco Entità Temperatura Interna'}, {'entity_id': [c.N('select.vmc_master_selected_temp_internal_entity')]})
    r.verifica()
    if r.prova((k0776, )):
        await r.sotto(s1572)


async def s1572(r):
    # script vmc_master_aggiorna_elenco_entita_temperatura_interna > 2 choose 0 > 1 choose 0 > 1 then
    c, V = r.c, r.V
    await r.servizio('persistent_notification.create', {'notification_id': c.N('vmc_master_aggiorna_entita_temperatura_interna'), 'title': Modello(M.m0824), 'message': "Aggiornare Manualmente l'Entità Temperatura Interna"})


async def s1573(r):
    # script vmc_master_aggiorna_elenco_entita_temperatura_interna > 2 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m1029)}, {'entity_id': [c.N('input_text.vmc_master_last_temp_internal_entity')]})


async def s1574(r):
    # script vmc_master_aggiorna_elenco_entita_temperatura_interna > 2 choose 1
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m1029)}, {'entity_id': [c.N('input_text.vmc_master_last_temp_internal_entity')]})
    await r.servizio('persistent_notification.dismiss', {'notification_id': c.N('vmc_master_aggiorna_entita_temperatura_interna')})


async def s1575(r):
    # script vmc_master_aggiorna_elenco_entita_umidita_esterna
    c, V = r.c, r.V
    await r.servizio('input_select.set_options', {'options': Modello(M.m1032)}, {'entity_id': [c.N('select.vmc_master_selected_humidity_external_entity')]})
    await r.pausa(timedelta(days=0, seconds=2, microseconds=0))
    r.verifica()
    if r.prova((k0784, )):
        await r.sotto(s1576)
    elif r.prova((k0783, )):
        await r.sotto(s1581)
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('select.vmc_master_selected_humidity_external_entity'), c.N('input_text.vmc_master_last_humidity_external_entity')]})


async def s1576(r):
    # script vmc_master_aggiorna_elenco_entita_umidita_esterna > 2 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0780, )):
        await r.sotto(s1577)
    r.verifica()
    if r.prova((k0782, )):
        await r.sotto(s1578)
    r.verifica()
    if r.prova((k0783, )):
        await r.sotto(s1580)


async def s1577(r):
    # script vmc_master_aggiorna_elenco_entita_umidita_esterna > 2 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_select.select_option', {'option': Modello(M.m1033)}, {'entity_id': [c.N('select.vmc_master_selected_humidity_external_entity')]})
    await r.servizio('persistent_notification.dismiss', {'notification_id': c.N('vmc_master_aggiorna_entita_umidita_esterna')})


async def s1578(r):
    # script vmc_master_aggiorna_elenco_entita_umidita_esterna > 2 choose 0 > 1 choose 0
    c, V = r.c, r.V
    await r.servizio('input_select.select_option', {'option': 'Aggiorna Elenco Entità Umidità Esterna'}, {'entity_id': [c.N('select.vmc_master_selected_humidity_external_entity')]})
    r.verifica()
    if r.prova((k0781, )):
        await r.sotto(s1579)


async def s1579(r):
    # script vmc_master_aggiorna_elenco_entita_umidita_esterna > 2 choose 0 > 1 choose 0 > 1 then
    c, V = r.c, r.V
    await r.servizio('persistent_notification.create', {'notification_id': c.N('vmc_master_aggiorna_entita_umidita_esterna'), 'title': Modello(M.m0824), 'message': "Aggiornare Manualmente l'Entità Umidità Esterna"})


async def s1580(r):
    # script vmc_master_aggiorna_elenco_entita_umidita_esterna > 2 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m1037)}, {'entity_id': [c.N('input_text.vmc_master_last_humidity_external_entity')]})


async def s1581(r):
    # script vmc_master_aggiorna_elenco_entita_umidita_esterna > 2 choose 1
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m1037)}, {'entity_id': [c.N('input_text.vmc_master_last_humidity_external_entity')]})
    await r.servizio('persistent_notification.dismiss', {'notification_id': c.N('vmc_master_aggiorna_entita_umidita_esterna')})


async def s1582(r):
    # script vmc_master_aggiorna_elenco_entita_umidita_interna
    c, V = r.c, r.V
    await r.servizio('input_select.set_options', {'options': Modello(M.m1040)}, {'entity_id': [c.N('select.vmc_master_selected_humidity_internal_entity')]})
    await r.pausa(timedelta(days=0, seconds=2, microseconds=0))
    r.verifica()
    if r.prova((k0789, )):
        await r.sotto(s1583)
    elif r.prova((k0788, )):
        await r.sotto(s1588)
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('select.vmc_master_selected_humidity_internal_entity'), c.N('input_text.vmc_master_last_humidity_internal_entity')]})


async def s1583(r):
    # script vmc_master_aggiorna_elenco_entita_umidita_interna > 2 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0785, )):
        await r.sotto(s1584)
    r.verifica()
    if r.prova((k0787, )):
        await r.sotto(s1585)
    r.verifica()
    if r.prova((k0788, )):
        await r.sotto(s1587)


async def s1584(r):
    # script vmc_master_aggiorna_elenco_entita_umidita_interna > 2 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_select.select_option', {'option': Modello(M.m1041)}, {'entity_id': [c.N('select.vmc_master_selected_humidity_internal_entity')]})
    await r.servizio('persistent_notification.dismiss', {'notification_id': c.N('vmc_master_aggiorna_entita_umidita_interna')})


async def s1585(r):
    # script vmc_master_aggiorna_elenco_entita_umidita_interna > 2 choose 0 > 1 choose 0
    c, V = r.c, r.V
    await r.servizio('input_select.select_option', {'option': 'Aggiorna Elenco Entità Umidità Interna'}, {'entity_id': [c.N('select.vmc_master_selected_humidity_internal_entity')]})
    r.verifica()
    if r.prova((k0786, )):
        await r.sotto(s1586)


async def s1586(r):
    # script vmc_master_aggiorna_elenco_entita_umidita_interna > 2 choose 0 > 1 choose 0 > 1 then
    c, V = r.c, r.V
    await r.servizio('persistent_notification.create', {'notification_id': c.N('vmc_master_aggiorna_entita_umidita_interna'), 'title': Modello(M.m0824), 'message': "Aggiornare Manualmente l'Entità Umidità Interna"})


async def s1587(r):
    # script vmc_master_aggiorna_elenco_entita_umidita_interna > 2 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m1045)}, {'entity_id': [c.N('input_text.vmc_master_last_humidity_internal_entity')]})


async def s1588(r):
    # script vmc_master_aggiorna_elenco_entita_umidita_interna > 2 choose 1
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m1045)}, {'entity_id': [c.N('input_text.vmc_master_last_humidity_internal_entity')]})
    await r.servizio('persistent_notification.dismiss', {'notification_id': c.N('vmc_master_aggiorna_entita_umidita_interna')})


async def s1589(r):
    # script vmc_master_aggiorna_elenco_entita_co2_interna
    c, V = r.c, r.V
    await r.servizio('input_select.set_options', {'options': Modello(M.m1048)}, {'entity_id': [c.N('select.vmc_master_selected_co2_internal_entity')]})
    await r.pausa(timedelta(days=0, seconds=2, microseconds=0))
    r.verifica()
    if r.prova((k0794, )):
        await r.sotto(s1590)
    elif r.prova((k0793, )):
        await r.sotto(s1595)
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('select.vmc_master_selected_co2_internal_entity'), c.N('input_text.vmc_master_last_co2_internal_entity')]})


async def s1590(r):
    # script vmc_master_aggiorna_elenco_entita_co2_interna > 2 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0790, )):
        await r.sotto(s1591)
    r.verifica()
    if r.prova((k0792, )):
        await r.sotto(s1592)
    r.verifica()
    if r.prova((k0793, )):
        await r.sotto(s1594)


async def s1591(r):
    # script vmc_master_aggiorna_elenco_entita_co2_interna > 2 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_select.select_option', {'option': Modello(M.m1049)}, {'entity_id': [c.N('select.vmc_master_selected_co2_internal_entity')]})
    await r.servizio('persistent_notification.dismiss', {'notification_id': c.N('vmc_master_aggiorna_entita_co2_interna')})


async def s1592(r):
    # script vmc_master_aggiorna_elenco_entita_co2_interna > 2 choose 0 > 1 choose 0
    c, V = r.c, r.V
    await r.servizio('input_select.select_option', {'option': 'Aggiorna Elenco Entità CO₂ Interna'}, {'entity_id': [c.N('select.vmc_master_selected_co2_internal_entity')]})
    r.verifica()
    if r.prova((k0791, )):
        await r.sotto(s1593)


async def s1593(r):
    # script vmc_master_aggiorna_elenco_entita_co2_interna > 2 choose 0 > 1 choose 0 > 1 then
    c, V = r.c, r.V
    await r.servizio('persistent_notification.create', {'notification_id': c.N('vmc_master_aggiorna_entita_co2_interna'), 'title': Modello(M.m0824), 'message': "Aggiornare Manualmente l'Entità CO2 Interna"})


async def s1594(r):
    # script vmc_master_aggiorna_elenco_entita_co2_interna > 2 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m1053)}, {'entity_id': [c.N('input_text.vmc_master_last_co2_internal_entity')]})


async def s1595(r):
    # script vmc_master_aggiorna_elenco_entita_co2_interna > 2 choose 1
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m1053)}, {'entity_id': [c.N('input_text.vmc_master_last_co2_internal_entity')]})
    await r.servizio('persistent_notification.dismiss', {'notification_id': c.N('vmc_master_aggiorna_entita_co2_interna')})


async def s1596(r):
    # script vmc_master_aggiorna_elenco_entita_notifica_dispositivo
    c, V = r.c, r.V
    await r.servizio('input_select.set_options', {'options': Modello(M.m1056)}, {'entity_id': [c.N('select.vmc_master_selected_notification_device')]})
    await r.pausa(timedelta(days=0, seconds=2, microseconds=0))
    r.verifica()
    if r.prova((k0800, )):
        await r.sotto(s1597)
    elif r.prova((k0799, )):
        await r.sotto(s1604)
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('select.vmc_master_selected_notification_device'), c.N('input_text.vmc_master_last_notification_device')]})


async def s1597(r):
    # script vmc_master_aggiorna_elenco_entita_notifica_dispositivo > 2 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0795, )):
        await r.sotto(s1598)
    r.verifica()
    if r.prova((k0798, )):
        await r.sotto(s1599)
    r.verifica()
    if r.prova((k0799, )):
        await r.sotto(s1603)


async def s1598(r):
    # script vmc_master_aggiorna_elenco_entita_notifica_dispositivo > 2 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_select.select_option', {'option': Modello(M.m1057)}, {'entity_id': [c.N('select.vmc_master_selected_notification_device')]})
    await r.servizio('persistent_notification.dismiss', {'notification_id': c.N('vmc_master_aggiorna_entita_dispositivo_notifica')})


async def s1599(r):
    # script vmc_master_aggiorna_elenco_entita_notifica_dispositivo > 2 choose 0 > 1 choose 0
    c, V = r.c, r.V
    await r.servizio('input_select.select_option', {'option': 'Aggiorna Elenco Dispositivi per Invio Notifica'}, {'entity_id': [c.N('select.vmc_master_selected_notification_device')]})
    r.verifica()
    if r.prova((k0797, )):
        await r.sotto(s1600)


async def s1600(r):
    # script vmc_master_aggiorna_elenco_entita_notifica_dispositivo > 2 choose 0 > 1 choose 0 > 1 then
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0796, )):
        await r.sotto(s1601)
    else:
        await r.sotto(s1602)


async def s1601(r):
    # script vmc_master_aggiorna_elenco_entita_notifica_dispositivo > 2 choose 0 > 1 choose 0 > 1 then > 0 then
    c, V = r.c, r.V
    await r.servizio('persistent_notification.create', {'notification_id': c.N('vmc_master_aggiorna_entita_dispositivo_notifica'), 'title': Modello(M.m0824), 'message': "Aggiornare Manualmente l'Entità Dispositivo di Notifica"})


async def s1602(r):
    # script vmc_master_aggiorna_elenco_entita_notifica_dispositivo > 2 choose 0 > 1 choose 0 > 1 then > 0 else
    c, V = r.c, r.V
    await r.servizio('persistent_notification.create', {'notification_id': c.N('vmc_master_aggiorna_entita_dispositivo_notifica'), 'title': Modello(M.m0824), 'message': "Nessun cellulare con l'app Home Assistant: installare l'app sul cellulare, accedere a Home Assistant e poi scegliere il cellulare nella finestra «Opzioni - Sensori da Selezionare», «Seleziona Dispositivo per Invio Notifica»"})


async def s1603(r):
    # script vmc_master_aggiorna_elenco_entita_notifica_dispositivo > 2 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m1062)}, {'entity_id': [c.N('input_text.vmc_master_last_notification_device')]})


async def s1604(r):
    # script vmc_master_aggiorna_elenco_entita_notifica_dispositivo > 2 choose 1
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m1062)}, {'entity_id': [c.N('input_text.vmc_master_last_notification_device')]})
    await r.servizio('persistent_notification.dismiss', {'notification_id': c.N('vmc_master_aggiorna_entita_dispositivo_notifica')})


async def s1605(r):
    # script vmc_master_aggiorna_elenco_entita_media_player
    c, V = r.c, r.V
    await r.servizio('input_select.set_options', {'options': Modello(M.m1065)}, {'entity_id': [c.N('select.vmc_master_selected_media_player_entity')]})
    await r.pausa(timedelta(days=0, seconds=2, microseconds=0))
    r.verifica()
    if r.prova((k0805, )):
        await r.sotto(s1606)
    elif r.prova((k0804, )):
        await r.sotto(s1613)
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('select.vmc_master_selected_media_player_entity'), c.N('input_text.vmc_master_last_media_player_entity')]})


async def s1606(r):
    # script vmc_master_aggiorna_elenco_entita_media_player > 2 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0801, )):
        await r.sotto(s1607)
    r.verifica()
    if r.prova((k0803, )):
        await r.sotto(s1608)
    r.verifica()
    if r.prova((k0804, )):
        await r.sotto(s1612)


async def s1607(r):
    # script vmc_master_aggiorna_elenco_entita_media_player > 2 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_select.select_option', {'option': Modello(M.m1066)}, {'entity_id': [c.N('select.vmc_master_selected_media_player_entity')]})
    await r.servizio('persistent_notification.dismiss', {'notification_id': c.N('vmc_master_aggiorna_entita_media_player')})


async def s1608(r):
    # script vmc_master_aggiorna_elenco_entita_media_player > 2 choose 0 > 1 choose 0
    c, V = r.c, r.V
    await r.servizio('input_select.select_option', {'option': 'Aggiorna Elenco Media Player'}, {'entity_id': [c.N('select.vmc_master_selected_media_player_entity')]})
    r.verifica()
    if r.prova((k0797, )):
        await r.sotto(s1609)


async def s1609(r):
    # script vmc_master_aggiorna_elenco_entita_media_player > 2 choose 0 > 1 choose 0 > 1 then
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0802, )):
        await r.sotto(s1610)
    else:
        await r.sotto(s1611)
