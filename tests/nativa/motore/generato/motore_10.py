"""Automazioni e script del package, tradotti in Python (parte 10 di 11).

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
    k0084, k0887, k0888, k0889, k0890, k0891, k0892, k0895, k0897, k0899,
    k0900, k0909, k0912, k0915, k0918, k0921, k0922, k0923, k0924, k0925,
    k0926, k0927, k0928, k0929, k0930, k0931, k0932,
)
from .motore_11 import (
    s2905, s2908, s2911, s2914, s2917,
)


async def s2509(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 1 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2510)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2510(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 1 > 0 choose 1 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2511(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 1 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2512, (k0909, ))


async def s2512(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 1 > 0 choose 2 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2513)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2513(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 1 > 0 choose 2 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2514(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 1 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2515, (k0909, ))


async def s2515(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 1 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2516)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2516(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 1 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2517(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 2
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0888, )):
        await r.sotto(s2518)
    elif r.prova((k0890, )):
        await r.sotto(s2521)
    elif r.prova((k0891, )):
        await r.sotto(s2524)
    elif r.prova((k0892, )):
        await r.sotto(s2527)


async def s2518(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 2 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2519, (k0909, ))


async def s2519(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 2 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2520)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2520(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 2 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2521(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 2 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2522, (k0909, ))


async def s2522(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 2 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2523)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2523(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 2 > 0 choose 1 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2524(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 2 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2525, (k0909, ))


async def s2525(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 2 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2526)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2526(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 2 > 0 choose 2 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2527(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 2 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2528, (k0909, ))


async def s2528(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 2 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2529)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2529(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 2 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2530(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 3
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0888, )):
        await r.sotto(s2531)
    elif r.prova((k0890, )):
        await r.sotto(s2534)
    elif r.prova((k0891, )):
        await r.sotto(s2537)
    elif r.prova((k0892, )):
        await r.sotto(s2540)


async def s2531(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 3 > 0 choose 0
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2532, (k0909, ))


async def s2532(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 3 > 0 choose 0 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2533)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2533(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 3 > 0 choose 0 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2534(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 3 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2535, (k0909, ))


async def s2535(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 3 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2536)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2536(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 3 > 0 choose 1 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2537(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 3 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2538, (k0909, ))


async def s2538(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 3 > 0 choose 2 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2539)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2539(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 3 > 0 choose 2 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2540(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 3 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2541, (k0909, ))


async def s2541(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 3 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2542)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2542(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 3 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2543(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    if r.prova((k0895, )):
        await r.sotto(s2544)
    elif r.prova((k0897, )):
        await r.sotto(s2557)
    elif r.prova((k0899, )):
        await r.sotto(s2570)
    elif r.prova((k0900, )):
        await r.sotto(s2583)


async def s2544(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0888, )):
        await r.sotto(s2545)
    elif r.prova((k0890, )):
        await r.sotto(s2548)
    elif r.prova((k0891, )):
        await r.sotto(s2551)
    elif r.prova((k0892, )):
        await r.sotto(s2554)


async def s2545(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2546, (k0912, ))


async def s2546(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 0 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2547)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2547(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 0 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2548(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 0 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2549, (k0889, ))


async def s2549(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 0 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2550)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2550(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 0 > 0 choose 1 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2551(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 0 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2552, (k0912, ))


async def s2552(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 0 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2553)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2553(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 0 > 0 choose 2 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2554(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 0 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2555, (k0912, ))


async def s2555(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 0 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2556)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2556(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 0 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2557(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 1
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0888, )):
        await r.sotto(s2558)
    elif r.prova((k0890, )):
        await r.sotto(s2561)
    elif r.prova((k0891, )):
        await r.sotto(s2564)
    elif r.prova((k0892, )):
        await r.sotto(s2567)


async def s2558(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 1 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2559, (k0889, ))


async def s2559(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 1 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2560)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2560(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 1 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2561(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 1 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2562, (k0889, ))


async def s2562(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 1 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2563)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2563(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 1 > 0 choose 1 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2564(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 1 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2565, (k0912, ))


async def s2565(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 1 > 0 choose 2 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2566)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2566(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 1 > 0 choose 2 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2567(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 1 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2568, (k0912, ))


async def s2568(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 1 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2569)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2569(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 1 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2570(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 2
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0888, )):
        await r.sotto(s2571)
    elif r.prova((k0890, )):
        await r.sotto(s2574)
    elif r.prova((k0891, )):
        await r.sotto(s2577)
    elif r.prova((k0892, )):
        await r.sotto(s2580)


async def s2571(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 2 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2572, (k0912, ))


async def s2572(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 2 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2573)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2573(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 2 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2574(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 2 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2575, (k0912, ))


async def s2575(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 2 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2576)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2576(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 2 > 0 choose 1 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2577(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 2 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2578, (k0912, ))


async def s2578(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 2 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2579)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2579(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 2 > 0 choose 2 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2580(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 2 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2581, (k0912, ))


async def s2581(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 2 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2582)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2582(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 2 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2583(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 3
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0888, )):
        await r.sotto(s2584)
    elif r.prova((k0890, )):
        await r.sotto(s2587)
    elif r.prova((k0891, )):
        await r.sotto(s2590)
    elif r.prova((k0892, )):
        await r.sotto(s2593)


async def s2584(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 3 > 0 choose 0
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2585, (k0912, ))


async def s2585(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 3 > 0 choose 0 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2586)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2586(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 3 > 0 choose 0 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2587(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 3 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2588, (k0912, ))


async def s2588(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 3 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2589)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2589(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 3 > 0 choose 1 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2590(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 3 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2591, (k0912, ))


async def s2591(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 3 > 0 choose 2 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2592)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2592(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 3 > 0 choose 2 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2593(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 3 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2594, (k0912, ))


async def s2594(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 3 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2595)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2595(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 3 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2596(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    if r.prova((k0895, )):
        await r.sotto(s2597)
    elif r.prova((k0897, )):
        await r.sotto(s2610)
    elif r.prova((k0899, )):
        await r.sotto(s2623)
    elif r.prova((k0900, )):
        await r.sotto(s2636)


async def s2597(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0888, )):
        await r.sotto(s2598)
    elif r.prova((k0890, )):
        await r.sotto(s2601)
    elif r.prova((k0891, )):
        await r.sotto(s2604)
    elif r.prova((k0892, )):
        await r.sotto(s2607)


async def s2598(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2599, (k0915, ))


async def s2599(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 0 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2600)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2600(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 0 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2601(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 0 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2602, (k0889, ))


async def s2602(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 0 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2603)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2603(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 0 > 0 choose 1 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2604(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 0 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2605, (k0915, ))


async def s2605(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 0 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2606)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2606(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 0 > 0 choose 2 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2607(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 0 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2608, (k0915, ))


async def s2608(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 0 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2609)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2609(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 0 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2610(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 1
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0888, )):
        await r.sotto(s2611)
    elif r.prova((k0890, )):
        await r.sotto(s2614)
    elif r.prova((k0891, )):
        await r.sotto(s2617)
    elif r.prova((k0892, )):
        await r.sotto(s2620)


async def s2611(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 1 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2612, (k0889, ))


async def s2612(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 1 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2613)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2613(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 1 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2614(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 1 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2615, (k0889, ))


async def s2615(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 1 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2616)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2616(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 1 > 0 choose 1 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2617(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 1 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2618, (k0915, ))


async def s2618(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 1 > 0 choose 2 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2619)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2619(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 1 > 0 choose 2 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2620(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 1 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2621, (k0915, ))


async def s2621(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 1 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2622)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2622(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 1 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2623(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 2
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0888, )):
        await r.sotto(s2624)
    elif r.prova((k0890, )):
        await r.sotto(s2627)
    elif r.prova((k0891, )):
        await r.sotto(s2630)
    elif r.prova((k0892, )):
        await r.sotto(s2633)


async def s2624(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 2 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2625, (k0915, ))


async def s2625(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 2 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2626)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2626(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 2 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2627(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 2 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2628, (k0915, ))


async def s2628(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 2 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2629)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2629(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 2 > 0 choose 1 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2630(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 2 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2631, (k0915, ))


async def s2631(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 2 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2632)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2632(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 2 > 0 choose 2 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2633(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 2 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2634, (k0915, ))


async def s2634(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 2 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2635)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2635(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 2 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2636(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 3
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0888, )):
        await r.sotto(s2637)
    elif r.prova((k0890, )):
        await r.sotto(s2640)
    elif r.prova((k0891, )):
        await r.sotto(s2643)
    elif r.prova((k0892, )):
        await r.sotto(s2646)


async def s2637(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 3 > 0 choose 0
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2638, (k0915, ))


async def s2638(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 3 > 0 choose 0 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2639)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2639(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 3 > 0 choose 0 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2640(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 3 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2641, (k0915, ))


async def s2641(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 3 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2642)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2642(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 3 > 0 choose 1 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2643(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 3 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2644, (k0915, ))


async def s2644(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 3 > 0 choose 2 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2645)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2645(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 3 > 0 choose 2 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2646(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 3 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2647, (k0915, ))


async def s2647(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 3 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2648)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2648(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 3 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2649(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 6
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    if r.prova((k0895, )):
        await r.sotto(s2650)
    elif r.prova((k0897, )):
        await r.sotto(s2663)
    elif r.prova((k0899, )):
        await r.sotto(s2676)
    elif r.prova((k0900, )):
        await r.sotto(s2689)


async def s2650(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 6 > 1 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0888, )):
        await r.sotto(s2651)
    elif r.prova((k0890, )):
        await r.sotto(s2654)
    elif r.prova((k0891, )):
        await r.sotto(s2657)
    elif r.prova((k0892, )):
        await r.sotto(s2660)


async def s2651(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 6 > 1 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2652, (k0918, ))


async def s2652(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 6 > 1 choose 0 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2653)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2653(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 6 > 1 choose 0 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2654(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 6 > 1 choose 0 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2655, (k0889, ))


async def s2655(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 6 > 1 choose 0 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2656)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2656(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 6 > 1 choose 0 > 0 choose 1 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2657(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 6 > 1 choose 0 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2658, (k0918, ))


async def s2658(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 6 > 1 choose 0 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2659)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2659(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 6 > 1 choose 0 > 0 choose 2 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2660(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 6 > 1 choose 0 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2661, (k0918, ))


async def s2661(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 6 > 1 choose 0 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2662)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2662(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 6 > 1 choose 0 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2663(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 6 > 1 choose 1
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0888, )):
        await r.sotto(s2664)
    elif r.prova((k0890, )):
        await r.sotto(s2667)
    elif r.prova((k0891, )):
        await r.sotto(s2670)
    elif r.prova((k0892, )):
        await r.sotto(s2673)


async def s2664(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 6 > 1 choose 1 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2665, (k0889, ))


async def s2665(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 6 > 1 choose 1 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2666)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2666(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 6 > 1 choose 1 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2667(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 6 > 1 choose 1 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2668, (k0889, ))


async def s2668(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 6 > 1 choose 1 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2669)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2669(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 6 > 1 choose 1 > 0 choose 1 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2670(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 6 > 1 choose 1 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2671, (k0918, ))


async def s2671(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 6 > 1 choose 1 > 0 choose 2 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2672)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2672(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 6 > 1 choose 1 > 0 choose 2 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2673(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 6 > 1 choose 1 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2674, (k0918, ))


async def s2674(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 6 > 1 choose 1 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2675)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2675(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 6 > 1 choose 1 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2676(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 6 > 1 choose 2
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0888, )):
        await r.sotto(s2677)
    elif r.prova((k0890, )):
        await r.sotto(s2680)
    elif r.prova((k0891, )):
        await r.sotto(s2683)
    elif r.prova((k0892, )):
        await r.sotto(s2686)


async def s2677(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 6 > 1 choose 2 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2678, (k0918, ))


async def s2678(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 6 > 1 choose 2 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2679)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2679(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 6 > 1 choose 2 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2680(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 6 > 1 choose 2 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2681, (k0918, ))


async def s2681(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 6 > 1 choose 2 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2682)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2682(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 6 > 1 choose 2 > 0 choose 1 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2683(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 6 > 1 choose 2 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2684, (k0918, ))


async def s2684(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 6 > 1 choose 2 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2685)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2685(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 6 > 1 choose 2 > 0 choose 2 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2686(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 6 > 1 choose 2 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2687, (k0918, ))


async def s2687(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 6 > 1 choose 2 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2688)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2688(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 6 > 1 choose 2 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2689(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 6 > 1 choose 3
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0888, )):
        await r.sotto(s2690)
    elif r.prova((k0890, )):
        await r.sotto(s2693)
    elif r.prova((k0891, )):
        await r.sotto(s2696)
    elif r.prova((k0892, )):
        await r.sotto(s2699)


async def s2690(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 6 > 1 choose 3 > 0 choose 0
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2691, (k0918, ))


async def s2691(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 6 > 1 choose 3 > 0 choose 0 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2692)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2692(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 6 > 1 choose 3 > 0 choose 0 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2693(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 6 > 1 choose 3 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2694, (k0918, ))


async def s2694(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 6 > 1 choose 3 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2695)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2695(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 6 > 1 choose 3 > 0 choose 1 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2696(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 6 > 1 choose 3 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2697, (k0918, ))


async def s2697(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 6 > 1 choose 3 > 0 choose 2 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2698)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2698(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 6 > 1 choose 3 > 0 choose 2 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2699(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 6 > 1 choose 3 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2700, (k0918, ))


async def s2700(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 6 > 1 choose 3 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2701)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2701(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 6 > 1 choose 3 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2702(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    if r.prova((k0924, )):
        await r.sotto(s2703)
    elif r.prova((k0931, )):
        await r.sotto(s2810)
    elif r.prova((k0932, )):
        await r.sotto(s2877)


async def s2703(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0921, )):
        await r.sotto(s2704)
    elif r.prova((k0923, )):
        await r.sotto(s2757)


async def s2704(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0895, )):
        await r.sotto(s2705)
    elif r.prova((k0897, )):
        await r.sotto(s2718)
    elif r.prova((k0899, )):
        await r.sotto(s2731)
    elif r.prova((k0900, )):
        await r.sotto(s2744)


async def s2705(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0888, )):
        await r.sotto(s2706)
    elif r.prova((k0890, )):
        await r.sotto(s2709)
    elif r.prova((k0891, )):
        await r.sotto(s2712)
    elif r.prova((k0892, )):
        await r.sotto(s2715)


async def s2706(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    await r.ripeti_finche(s2707, (k0887, ))


async def s2707(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 0 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2708)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2708(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 0 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2709(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 0 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2710, (k0889, ))


async def s2710(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 0 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2711)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2711(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 0 > 0 choose 1 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2712(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 0 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2713, (k0887, ))


async def s2713(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 0 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2714)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2714(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 0 > 0 choose 2 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2715(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 0 > 0 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    await r.ripeti_finche(s2716, (k0889, ))


async def s2716(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 0 > 0 choose 3 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2717)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2717(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 0 > 0 choose 3 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2718(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0888, )):
        await r.sotto(s2719)
    elif r.prova((k0890, )):
        await r.sotto(s2722)
    elif r.prova((k0891, )):
        await r.sotto(s2725)
    elif r.prova((k0892, )):
        await r.sotto(s2728)


async def s2719(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 1 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    await r.ripeti_finche(s2720, (k0889, ))


async def s2720(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 1 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2721)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2721(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 1 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2722(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 1 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    await r.ripeti_finche(s2723, (k0889, ))


async def s2723(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 1 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2724)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2724(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 1 > 0 choose 1 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2725(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 1 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    await r.ripeti_finche(s2726, (k0889, ))


async def s2726(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 1 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2727)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2727(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 1 > 0 choose 2 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2728(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 1 > 0 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    await r.ripeti_finche(s2729, (k0889, ))


async def s2729(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 1 > 0 choose 3 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2730)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2730(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 1 > 0 choose 3 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2731(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0888, )):
        await r.sotto(s2732)
    elif r.prova((k0890, )):
        await r.sotto(s2735)
    elif r.prova((k0891, )):
        await r.sotto(s2738)
    elif r.prova((k0892, )):
        await r.sotto(s2741)


async def s2732(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 2 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    await r.ripeti_finche(s2733, (k0887, ))


async def s2733(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 2 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2734)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2734(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 2 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2735(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 2 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    await r.ripeti_finche(s2736, (k0889, ))


async def s2736(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 2 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2737)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2737(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 2 > 0 choose 1 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2738(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 2 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2739, (k0887, ))


async def s2739(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 2 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2740)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2740(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 2 > 0 choose 2 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2741(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 2 > 0 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    await r.ripeti_finche(s2742, (k0889, ))


async def s2742(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 2 > 0 choose 3 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2743)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2743(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 2 > 0 choose 3 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2744(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0888, )):
        await r.sotto(s2745)
    elif r.prova((k0890, )):
        await r.sotto(s2748)
    elif r.prova((k0891, )):
        await r.sotto(s2751)
    elif r.prova((k0892, )):
        await r.sotto(s2754)


async def s2745(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 3 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    await r.ripeti_finche(s2746, (k0889, ))


async def s2746(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 3 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2747)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2747(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 3 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2748(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 3 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    await r.ripeti_finche(s2749, (k0889, ))


async def s2749(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 3 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2750)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2750(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 3 > 0 choose 1 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2751(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 3 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    await r.ripeti_finche(s2752, (k0889, ))


async def s2752(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 3 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2753)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2753(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 3 > 0 choose 2 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2754(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 3 > 0 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    await r.ripeti_finche(s2755, (k0889, ))


async def s2755(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 3 > 0 choose 3 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2756)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2756(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 3 > 0 choose 3 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2757(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0895, )):
        await r.sotto(s2758)
    elif r.prova((k0897, )):
        await r.sotto(s2771)
    elif r.prova((k0899, )):
        await r.sotto(s2784)
    elif r.prova((k0900, )):
        await r.sotto(s2797)


async def s2758(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0888, )):
        await r.sotto(s2759)
    elif r.prova((k0890, )):
        await r.sotto(s2762)
    elif r.prova((k0891, )):
        await r.sotto(s2765)
    elif r.prova((k0892, )):
        await r.sotto(s2768)


async def s2759(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2760, (k0922, ))


async def s2760(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 0 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2761)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2761(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 0 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2762(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 0 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2763, (k0889, ))


async def s2763(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 0 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2764)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2764(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 0 > 0 choose 1 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2765(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 0 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2766, (k0922, ))


async def s2766(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 0 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2767)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2767(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 0 > 0 choose 2 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2768(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 0 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2769, (k0922, ))


async def s2769(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 0 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2770)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2770(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 0 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2771(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0888, )):
        await r.sotto(s2772)
    elif r.prova((k0890, )):
        await r.sotto(s2775)
    elif r.prova((k0891, )):
        await r.sotto(s2778)
    elif r.prova((k0892, )):
        await r.sotto(s2781)


async def s2772(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 1 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2773, (k0889, ))


async def s2773(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 1 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2774)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2774(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 1 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2775(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 1 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2776, (k0889, ))


async def s2776(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 1 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2777)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2777(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 1 > 0 choose 1 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2778(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 1 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2779, (k0922, ))


async def s2779(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 1 > 0 choose 2 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2780)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2780(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 1 > 0 choose 2 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2781(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 1 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2782, (k0922, ))


async def s2782(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 1 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2783)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2783(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 1 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2784(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0888, )):
        await r.sotto(s2785)
    elif r.prova((k0890, )):
        await r.sotto(s2788)
    elif r.prova((k0891, )):
        await r.sotto(s2791)
    elif r.prova((k0892, )):
        await r.sotto(s2794)


async def s2785(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 2 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2786, (k0922, ))


async def s2786(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 2 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2787)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2787(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 2 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2788(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 2 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2789, (k0922, ))


async def s2789(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 2 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2790)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2790(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 2 > 0 choose 1 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2791(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 2 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2792, (k0922, ))


async def s2792(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 2 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2793)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2793(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 2 > 0 choose 2 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2794(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 2 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2795, (k0922, ))


async def s2795(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 2 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2796)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2796(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 2 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2797(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0888, )):
        await r.sotto(s2798)
    elif r.prova((k0890, )):
        await r.sotto(s2801)
    elif r.prova((k0891, )):
        await r.sotto(s2804)
    elif r.prova((k0892, )):
        await r.sotto(s2807)


async def s2798(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 3 > 0 choose 0
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2799, (k0922, ))


async def s2799(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 3 > 0 choose 0 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2800)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2800(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 3 > 0 choose 0 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2801(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 3 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2802, (k0922, ))


async def s2802(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 3 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2803)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2803(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 3 > 0 choose 1 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2804(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 3 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2805, (k0922, ))


async def s2805(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 3 > 0 choose 2 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2806)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2806(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 3 > 0 choose 2 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2807(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 3 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2808, (k0922, ))


async def s2808(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 3 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2809)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2809(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 3 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2810(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0929, )):
        await r.sotto(s2811)
    elif r.prova((k0930, )):
        await r.sotto(s2824)


async def s2811(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0925, )):
        await r.sotto(s2812)
    elif r.prova((k0926, )):
        await r.sotto(s2815)
    elif r.prova((k0927, )):
        await r.sotto(s2818)
    elif r.prova((k0928, )):
        await r.sotto(s2821)


async def s2812(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')]})
    r.verifica()
    await r.ripeti_finche(s2813, (k0887, ))


async def s2813(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 0 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2814)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2814(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 0 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2815(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 0 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2816, (k0889, ))


async def s2816(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 0 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2817)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2817(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 0 > 0 choose 1 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2818(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 0 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2819, (k0887, ))


async def s2819(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 0 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2820)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2820(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 0 > 0 choose 2 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2821(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 0 > 0 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')]})
    r.verifica()
    await r.ripeti_finche(s2822, (k0889, ))


async def s2822(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 0 > 0 choose 3 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2823)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2823(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 0 > 0 choose 3 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2824(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0895, )):
        await r.sotto(s2825)
    elif r.prova((k0897, )):
        await r.sotto(s2838)
    elif r.prova((k0899, )):
        await r.sotto(s2851)
    elif r.prova((k0900, )):
        await r.sotto(s2864)


async def s2825(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0888, )):
        await r.sotto(s2826)
    elif r.prova((k0890, )):
        await r.sotto(s2829)
    elif r.prova((k0891, )):
        await r.sotto(s2832)
    elif r.prova((k0892, )):
        await r.sotto(s2835)


async def s2826(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2827, (k0922, ))


async def s2827(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 0 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2828)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2828(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 0 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2829(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 0 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2830, (k0889, ))


async def s2830(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 0 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2831)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2831(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 0 > 0 choose 1 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2832(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 0 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2833, (k0922, ))


async def s2833(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 0 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2834)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2834(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 0 > 0 choose 2 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2835(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 0 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2836, (k0922, ))


async def s2836(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 0 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2837)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2837(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 0 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2838(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0888, )):
        await r.sotto(s2839)
    elif r.prova((k0890, )):
        await r.sotto(s2842)
    elif r.prova((k0891, )):
        await r.sotto(s2845)
    elif r.prova((k0892, )):
        await r.sotto(s2848)


async def s2839(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 1 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2840, (k0889, ))


async def s2840(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 1 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2841)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2841(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 1 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2842(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 1 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2843, (k0889, ))


async def s2843(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 1 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2844)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2844(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 1 > 0 choose 1 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2845(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 1 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2846, (k0922, ))


async def s2846(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 1 > 0 choose 2 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2847)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2847(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 1 > 0 choose 2 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2848(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 1 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2849, (k0922, ))


async def s2849(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 1 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2850)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2850(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 1 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2851(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0888, )):
        await r.sotto(s2852)
    elif r.prova((k0890, )):
        await r.sotto(s2855)
    elif r.prova((k0891, )):
        await r.sotto(s2858)
    elif r.prova((k0892, )):
        await r.sotto(s2861)


async def s2852(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 2 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2853, (k0922, ))


async def s2853(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 2 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2854)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2854(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 2 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2855(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 2 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2856, (k0922, ))


async def s2856(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 2 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2857)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2857(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 2 > 0 choose 1 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2858(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 2 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2859, (k0922, ))


async def s2859(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 2 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2860)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2860(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 2 > 0 choose 2 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2861(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 2 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2862, (k0922, ))


async def s2862(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 2 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2863)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2863(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 2 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2864(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0888, )):
        await r.sotto(s2865)
    elif r.prova((k0890, )):
        await r.sotto(s2868)
    elif r.prova((k0891, )):
        await r.sotto(s2871)
    elif r.prova((k0892, )):
        await r.sotto(s2874)


async def s2865(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 3 > 0 choose 0
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2866, (k0922, ))


async def s2866(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 3 > 0 choose 0 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2867)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2867(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 3 > 0 choose 0 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2868(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 3 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2869, (k0922, ))


async def s2869(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 3 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2870)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2870(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 3 > 0 choose 1 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2871(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 3 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2872, (k0922, ))


async def s2872(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 3 > 0 choose 2 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2873)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2873(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 3 > 0 choose 2 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2874(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 3 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2875, (k0922, ))


async def s2875(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 3 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2876)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2876(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 3 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2877(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0895, )):
        await r.sotto(s2878)
    elif r.prova((k0897, )):
        await r.sotto(s2891)
    elif r.prova((k0899, )):
        await r.sotto(s2904)
    elif r.prova((k0900, )):
        await r.sotto(s2917)


async def s2878(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0888, )):
        await r.sotto(s2879)
    elif r.prova((k0890, )):
        await r.sotto(s2882)
    elif r.prova((k0891, )):
        await r.sotto(s2885)
    elif r.prova((k0892, )):
        await r.sotto(s2888)


async def s2879(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2880, (k0922, ))


async def s2880(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 0 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2881)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2881(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 0 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2882(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 0 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2883, (k0889, ))


async def s2883(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 0 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2884)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2884(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 0 > 0 choose 1 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2885(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 0 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2886, (k0922, ))


async def s2886(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 0 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2887)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2887(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 0 > 0 choose 2 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2888(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 0 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2889, (k0922, ))


async def s2889(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 0 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2890)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2890(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 0 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2891(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0888, )):
        await r.sotto(s2892)
    elif r.prova((k0890, )):
        await r.sotto(s2895)
    elif r.prova((k0891, )):
        await r.sotto(s2898)
    elif r.prova((k0892, )):
        await r.sotto(s2901)


async def s2892(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 1 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2893, (k0889, ))


async def s2893(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 1 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2894)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2894(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 1 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2895(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 1 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2896, (k0889, ))


async def s2896(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 1 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2897)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2897(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 1 > 0 choose 1 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2898(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 1 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2899, (k0922, ))


async def s2899(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 1 > 0 choose 2 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2900)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2900(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 1 > 0 choose 2 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2901(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 1 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2902, (k0922, ))


async def s2902(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 1 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s2903)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s2903(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 1 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2904(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0888, )):
        await r.sotto(s2905)
    elif r.prova((k0890, )):
        await r.sotto(s2908)
    elif r.prova((k0891, )):
        await r.sotto(s2911)
    elif r.prova((k0892, )):
        await r.sotto(s2914)
