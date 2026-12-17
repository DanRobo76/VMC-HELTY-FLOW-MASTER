"""Automazioni e script del package, tradotti in Python (parte 10 di 10).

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
    k0078, k0855, k0856, k0857, k0858, k0859, k0860, k0863, k0865, k0867,
    k0868, k0890, k0893, k0894, k0895, k0896, k0897, k0898, k0920, k0921,
    k0922, k0923, k0924, k0925, k0926, k0927, k0928, k0929, k0930, k0931,
)


async def s2644(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 0 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2645)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2645(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 0 > 0 choose 2 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2646(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 0 > 0 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    await r.ripeti_finche(s2647, (k0857, ))


async def s2647(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 0 > 0 choose 3 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2648)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2648(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 0 > 0 choose 3 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2649(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0856, )):
        await r.sotto(s2650)
    elif r.prova((k0858, )):
        await r.sotto(s2653)
    elif r.prova((k0859, )):
        await r.sotto(s2656)
    elif r.prova((k0860, )):
        await r.sotto(s2659)


async def s2650(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 1 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    await r.ripeti_finche(s2651, (k0857, ))


async def s2651(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 1 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2652)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2652(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 1 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2653(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 1 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    await r.ripeti_finche(s2654, (k0857, ))


async def s2654(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 1 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2655)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2655(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 1 > 0 choose 1 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2656(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 1 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    await r.ripeti_finche(s2657, (k0857, ))


async def s2657(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 1 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2658)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2658(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 1 > 0 choose 2 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2659(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 1 > 0 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    await r.ripeti_finche(s2660, (k0857, ))


async def s2660(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 1 > 0 choose 3 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2661)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2661(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 1 > 0 choose 3 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2662(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0856, )):
        await r.sotto(s2663)
    elif r.prova((k0858, )):
        await r.sotto(s2666)
    elif r.prova((k0859, )):
        await r.sotto(s2669)
    elif r.prova((k0860, )):
        await r.sotto(s2672)


async def s2663(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 2 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    await r.ripeti_finche(s2664, (k0855, ))


async def s2664(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 2 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2665)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2665(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 2 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2666(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 2 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    await r.ripeti_finche(s2667, (k0857, ))


async def s2667(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 2 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2668)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2668(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 2 > 0 choose 1 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2669(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 2 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2670, (k0855, ))


async def s2670(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 2 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2671)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2671(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 2 > 0 choose 2 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2672(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 2 > 0 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    await r.ripeti_finche(s2673, (k0857, ))


async def s2673(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 2 > 0 choose 3 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2674)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2674(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 2 > 0 choose 3 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2675(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0856, )):
        await r.sotto(s2676)
    elif r.prova((k0858, )):
        await r.sotto(s2679)
    elif r.prova((k0859, )):
        await r.sotto(s2682)
    elif r.prova((k0860, )):
        await r.sotto(s2685)


async def s2676(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 3 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    await r.ripeti_finche(s2677, (k0857, ))


async def s2677(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 3 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2678)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2678(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 3 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2679(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 3 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    await r.ripeti_finche(s2680, (k0857, ))


async def s2680(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 3 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2681)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2681(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 3 > 0 choose 1 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2682(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 3 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    await r.ripeti_finche(s2683, (k0857, ))


async def s2683(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 3 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2684)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2684(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 3 > 0 choose 2 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2685(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 3 > 0 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    await r.ripeti_finche(s2686, (k0857, ))


async def s2686(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 3 > 0 choose 3 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2687)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2687(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 3 > 0 choose 3 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2688(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0863, )):
        await r.sotto(s2689)
    elif r.prova((k0865, )):
        await r.sotto(s2702)
    elif r.prova((k0867, )):
        await r.sotto(s2715)
    elif r.prova((k0868, )):
        await r.sotto(s2728)


async def s2689(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0856, )):
        await r.sotto(s2690)
    elif r.prova((k0858, )):
        await r.sotto(s2693)
    elif r.prova((k0859, )):
        await r.sotto(s2696)
    elif r.prova((k0860, )):
        await r.sotto(s2699)


async def s2690(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2691, (k0890, ))


async def s2691(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 0 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2692)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2692(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 0 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2693(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 0 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2694, (k0857, ))


async def s2694(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 0 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2695)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2695(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 0 > 0 choose 1 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2696(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 0 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2697, (k0890, ))


async def s2697(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 0 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2698)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2698(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 0 > 0 choose 2 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2699(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 0 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2700, (k0890, ))


async def s2700(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 0 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2701)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2701(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 0 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2702(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0856, )):
        await r.sotto(s2703)
    elif r.prova((k0858, )):
        await r.sotto(s2706)
    elif r.prova((k0859, )):
        await r.sotto(s2709)
    elif r.prova((k0860, )):
        await r.sotto(s2712)


async def s2703(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 1 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2704, (k0857, ))


async def s2704(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 1 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2705)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2705(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 1 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2706(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 1 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2707, (k0857, ))


async def s2707(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 1 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2708)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2708(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 1 > 0 choose 1 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2709(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 1 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2710, (k0890, ))


async def s2710(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 1 > 0 choose 2 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2711)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2711(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 1 > 0 choose 2 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2712(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 1 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2713, (k0890, ))


async def s2713(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 1 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2714)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2714(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 1 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2715(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0856, )):
        await r.sotto(s2716)
    elif r.prova((k0858, )):
        await r.sotto(s2719)
    elif r.prova((k0859, )):
        await r.sotto(s2722)
    elif r.prova((k0860, )):
        await r.sotto(s2725)


async def s2716(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 2 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2717, (k0890, ))


async def s2717(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 2 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2718)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2718(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 2 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2719(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 2 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2720, (k0890, ))


async def s2720(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 2 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2721)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2721(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 2 > 0 choose 1 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2722(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 2 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2723, (k0890, ))


async def s2723(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 2 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2724)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2724(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 2 > 0 choose 2 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2725(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 2 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2726, (k0890, ))


async def s2726(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 2 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2727)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2727(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 2 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2728(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0856, )):
        await r.sotto(s2729)
    elif r.prova((k0858, )):
        await r.sotto(s2732)
    elif r.prova((k0859, )):
        await r.sotto(s2735)
    elif r.prova((k0860, )):
        await r.sotto(s2738)


async def s2729(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 3 > 0 choose 0
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2730, (k0890, ))


async def s2730(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 3 > 0 choose 0 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2731)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2731(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 3 > 0 choose 0 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2732(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 3 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2733, (k0890, ))


async def s2733(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 3 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2734)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2734(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 3 > 0 choose 1 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2735(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 3 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2736, (k0890, ))


async def s2736(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 3 > 0 choose 2 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2737)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2737(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 3 > 0 choose 2 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2738(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 3 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2739, (k0890, ))


async def s2739(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 3 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2740)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2740(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 3 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2741(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0897, )):
        await r.sotto(s2742)
    elif r.prova((k0898, )):
        await r.sotto(s2755)


async def s2742(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0893, )):
        await r.sotto(s2743)
    elif r.prova((k0894, )):
        await r.sotto(s2746)
    elif r.prova((k0895, )):
        await r.sotto(s2749)
    elif r.prova((k0896, )):
        await r.sotto(s2752)


async def s2743(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')]})
    r.verifica()
    await r.ripeti_finche(s2744, (k0855, ))


async def s2744(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 0 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2745)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2745(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 0 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2746(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 0 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2747, (k0857, ))


async def s2747(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 0 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2748)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2748(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 0 > 0 choose 1 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2749(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 0 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2750, (k0855, ))


async def s2750(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 0 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2751)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2751(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 0 > 0 choose 2 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2752(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 0 > 0 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')]})
    r.verifica()
    await r.ripeti_finche(s2753, (k0857, ))


async def s2753(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 0 > 0 choose 3 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2754)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2754(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 0 > 0 choose 3 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2755(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0863, )):
        await r.sotto(s2756)
    elif r.prova((k0865, )):
        await r.sotto(s2769)
    elif r.prova((k0867, )):
        await r.sotto(s2782)
    elif r.prova((k0868, )):
        await r.sotto(s2795)


async def s2756(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0856, )):
        await r.sotto(s2757)
    elif r.prova((k0858, )):
        await r.sotto(s2760)
    elif r.prova((k0859, )):
        await r.sotto(s2763)
    elif r.prova((k0860, )):
        await r.sotto(s2766)


async def s2757(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2758, (k0890, ))


async def s2758(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 0 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2759)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2759(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 0 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2760(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 0 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2761, (k0857, ))


async def s2761(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 0 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2762)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2762(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 0 > 0 choose 1 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2763(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 0 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2764, (k0890, ))


async def s2764(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 0 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2765)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2765(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 0 > 0 choose 2 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2766(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 0 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2767, (k0890, ))


async def s2767(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 0 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2768)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2768(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 0 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2769(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0856, )):
        await r.sotto(s2770)
    elif r.prova((k0858, )):
        await r.sotto(s2773)
    elif r.prova((k0859, )):
        await r.sotto(s2776)
    elif r.prova((k0860, )):
        await r.sotto(s2779)


async def s2770(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 1 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2771, (k0857, ))


async def s2771(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 1 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2772)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2772(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 1 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2773(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 1 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2774, (k0857, ))


async def s2774(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 1 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2775)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2775(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 1 > 0 choose 1 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2776(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 1 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2777, (k0890, ))


async def s2777(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 1 > 0 choose 2 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2778)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2778(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 1 > 0 choose 2 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2779(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 1 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2780, (k0890, ))


async def s2780(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 1 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2781)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2781(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 1 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2782(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0856, )):
        await r.sotto(s2783)
    elif r.prova((k0858, )):
        await r.sotto(s2786)
    elif r.prova((k0859, )):
        await r.sotto(s2789)
    elif r.prova((k0860, )):
        await r.sotto(s2792)


async def s2783(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 2 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2784, (k0890, ))


async def s2784(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 2 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2785)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2785(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 2 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2786(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 2 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2787, (k0890, ))


async def s2787(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 2 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2788)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2788(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 2 > 0 choose 1 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2789(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 2 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2790, (k0890, ))


async def s2790(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 2 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2791)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2791(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 2 > 0 choose 2 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2792(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 2 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2793, (k0890, ))


async def s2793(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 2 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2794)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2794(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 2 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2795(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0856, )):
        await r.sotto(s2796)
    elif r.prova((k0858, )):
        await r.sotto(s2799)
    elif r.prova((k0859, )):
        await r.sotto(s2802)
    elif r.prova((k0860, )):
        await r.sotto(s2805)


async def s2796(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 3 > 0 choose 0
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2797, (k0890, ))


async def s2797(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 3 > 0 choose 0 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2798)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2798(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 3 > 0 choose 0 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2799(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 3 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2800, (k0890, ))


async def s2800(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 3 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2801)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2801(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 3 > 0 choose 1 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2802(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 3 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2803, (k0890, ))


async def s2803(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 3 > 0 choose 2 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2804)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2804(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 3 > 0 choose 2 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2805(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 3 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2806, (k0890, ))


async def s2806(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 3 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2807)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2807(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 3 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2808(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0863, )):
        await r.sotto(s2809)
    elif r.prova((k0865, )):
        await r.sotto(s2822)
    elif r.prova((k0867, )):
        await r.sotto(s2835)
    elif r.prova((k0868, )):
        await r.sotto(s2848)


async def s2809(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0856, )):
        await r.sotto(s2810)
    elif r.prova((k0858, )):
        await r.sotto(s2813)
    elif r.prova((k0859, )):
        await r.sotto(s2816)
    elif r.prova((k0860, )):
        await r.sotto(s2819)


async def s2810(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2811, (k0890, ))


async def s2811(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 0 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2812)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2812(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 0 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2813(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 0 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2814, (k0857, ))


async def s2814(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 0 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2815)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2815(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 0 > 0 choose 1 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2816(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 0 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2817, (k0890, ))


async def s2817(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 0 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2818)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2818(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 0 > 0 choose 2 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2819(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 0 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2820, (k0890, ))


async def s2820(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 0 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2821)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2821(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 0 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2822(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0856, )):
        await r.sotto(s2823)
    elif r.prova((k0858, )):
        await r.sotto(s2826)
    elif r.prova((k0859, )):
        await r.sotto(s2829)
    elif r.prova((k0860, )):
        await r.sotto(s2832)


async def s2823(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 1 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2824, (k0857, ))


async def s2824(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 1 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2825)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2825(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 1 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2826(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 1 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2827, (k0857, ))


async def s2827(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 1 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2828)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2828(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 1 > 0 choose 1 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2829(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 1 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2830, (k0890, ))


async def s2830(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 1 > 0 choose 2 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2831)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2831(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 1 > 0 choose 2 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2832(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 1 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2833, (k0890, ))


async def s2833(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 1 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2834)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2834(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 1 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2835(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0856, )):
        await r.sotto(s2836)
    elif r.prova((k0858, )):
        await r.sotto(s2839)
    elif r.prova((k0859, )):
        await r.sotto(s2842)
    elif r.prova((k0860, )):
        await r.sotto(s2845)


async def s2836(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 2 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2837, (k0890, ))


async def s2837(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 2 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2838)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2838(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 2 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2839(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 2 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2840, (k0890, ))


async def s2840(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 2 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2841)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2841(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 2 > 0 choose 1 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2842(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 2 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2843, (k0890, ))


async def s2843(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 2 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2844)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2844(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 2 > 0 choose 2 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2845(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 2 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2846, (k0890, ))


async def s2846(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 2 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2847)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2847(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 2 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2848(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0856, )):
        await r.sotto(s2849)
    elif r.prova((k0858, )):
        await r.sotto(s2852)
    elif r.prova((k0859, )):
        await r.sotto(s2855)
    elif r.prova((k0860, )):
        await r.sotto(s2858)


async def s2849(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 3 > 0 choose 0
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2850, (k0890, ))


async def s2850(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 3 > 0 choose 0 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2851)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2851(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 3 > 0 choose 0 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2852(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 3 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2853, (k0890, ))


async def s2853(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 3 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2854)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2854(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 3 > 0 choose 1 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2855(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 3 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2856, (k0890, ))


async def s2856(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 3 > 0 choose 2 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2857)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2857(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 3 > 0 choose 2 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2858(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 3 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2859, (k0890, ))


async def s2859(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 3 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0426), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s2860)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0433), 'milliseconds': 0})


async def s2860(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 7 > 1 choose 2 > 0 choose 3 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2861(r):
    # script vmc_master_calendario_fascia_2_on > 8 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_comando_non_eseguito')]})


async def s2862(r):
    # script vmc_master_audio_status_velocita
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0920, )):
        await r.sotto(s2863)


async def s2863(r):
    # script vmc_master_audio_status_velocita > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('media_player.volume_set', {'volume_level': Modello(M.m1218)}, {'entity_id': Modello(M.m1160)})
    await r.servizio('tts.google_translate_say', {'message': Modello(M.m1219), 'language': 'it'}, {'entity_id': Modello(M.m1160)})
    await r.pausa(timedelta(days=0, seconds=10, microseconds=0))


async def s2864(r):
    # script vmc_master_audio_allerta_congelamento
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0921, )):
        await r.sotto(s2865)


async def s2865(r):
    # script vmc_master_audio_allerta_congelamento > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('media_player.volume_set', {'volume_level': Modello(M.m1218)}, {'entity_id': Modello(M.m1160)})
    await r.servizio('tts.google_translate_say', {'message': Modello(M.m1221), 'language': 'it'}, {'entity_id': Modello(M.m1160)})
    await r.pausa(timedelta(days=0, seconds=10, microseconds=0))


async def s2866(r):
    # script vmc_master_audio_nessuna_allerta_congelamento
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0922, )):
        await r.sotto(s2867)


async def s2867(r):
    # script vmc_master_audio_nessuna_allerta_congelamento > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('media_player.volume_set', {'volume_level': Modello(M.m1218)}, {'entity_id': Modello(M.m1160)})
    await r.servizio('tts.google_translate_say', {'message': Modello(M.m1223), 'language': 'it'}, {'entity_id': Modello(M.m1160)})
    await r.pausa(timedelta(days=0, seconds=10, microseconds=0))


async def s2868(r):
    # script vmc_master_audio_allerta_diff_temp
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0923, )):
        await r.sotto(s2869)


async def s2869(r):
    # script vmc_master_audio_allerta_diff_temp > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('media_player.volume_set', {'volume_level': Modello(M.m1218)}, {'entity_id': Modello(M.m1160)})
    await r.servizio('tts.google_translate_say', {'message': Modello(M.m1225), 'language': 'it'}, {'entity_id': Modello(M.m1160)})
    await r.pausa(timedelta(days=0, seconds=10, microseconds=0))


async def s2870(r):
    # script vmc_master_audio_nessuna_allerta_diff_temp
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0924, )):
        await r.sotto(s2871)


async def s2871(r):
    # script vmc_master_audio_nessuna_allerta_diff_temp > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('media_player.volume_set', {'volume_level': Modello(M.m1218)}, {'entity_id': Modello(M.m1160)})
    await r.servizio('tts.google_translate_say', {'message': Modello(M.m1227), 'language': 'it'}, {'entity_id': Modello(M.m1160)})
    await r.pausa(timedelta(days=0, seconds=10, microseconds=0))


async def s2872(r):
    # script vmc_master_audio_allerta_co2
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0925, )):
        await r.sotto(s2873)


async def s2873(r):
    # script vmc_master_audio_allerta_co2 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('media_player.volume_set', {'volume_level': Modello(M.m1218)}, {'entity_id': Modello(M.m1160)})
    await r.servizio('tts.google_translate_say', {'message': Modello(M.m1229), 'language': 'it'}, {'entity_id': Modello(M.m1160)})
    await r.pausa(timedelta(days=0, seconds=10, microseconds=0))


async def s2874(r):
    # script vmc_master_audio_nessuna_allerta_co2
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0925, )):
        await r.sotto(s2875)


async def s2875(r):
    # script vmc_master_audio_nessuna_allerta_co2 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('media_player.volume_set', {'volume_level': Modello(M.m1218)}, {'entity_id': Modello(M.m1160)})
    await r.servizio('tts.google_translate_say', {'message': Modello(M.m1231), 'language': 'it'}, {'entity_id': Modello(M.m1160)})
    await r.pausa(timedelta(days=0, seconds=10, microseconds=0))


async def s2876(r):
    # script vmc_master_audio_allerta_voc
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0926, )):
        await r.sotto(s2877)


async def s2877(r):
    # script vmc_master_audio_allerta_voc > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('media_player.volume_set', {'volume_level': Modello(M.m1218)}, {'entity_id': Modello(M.m1160)})
    await r.servizio('tts.google_translate_say', {'message': Modello(M.m1232), 'language': 'it'}, {'entity_id': Modello(M.m1160)})
    await r.pausa(timedelta(days=0, seconds=10, microseconds=0))


async def s2878(r):
    # script vmc_master_audio_nessuna_allerta_voc
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0926, )):
        await r.sotto(s2879)


async def s2879(r):
    # script vmc_master_audio_nessuna_allerta_voc > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('media_player.volume_set', {'volume_level': Modello(M.m1218)}, {'entity_id': Modello(M.m1160)})
    await r.servizio('tts.google_translate_say', {'message': Modello(M.m1234), 'language': 'it'}, {'entity_id': Modello(M.m1160)})
    await r.pausa(timedelta(days=0, seconds=10, microseconds=0))


async def s2880(r):
    # script vmc_master_audio_allerta_pdr
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0927, )):
        await r.sotto(s2881)


async def s2881(r):
    # script vmc_master_audio_allerta_pdr > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('media_player.volume_set', {'volume_level': Modello(M.m1218)}, {'entity_id': Modello(M.m1160)})
    await r.servizio('tts.google_translate_say', {'message': Modello(M.m1235), 'language': 'it'}, {'entity_id': Modello(M.m1160)})
    await r.pausa(timedelta(days=0, seconds=10, microseconds=0))


async def s2882(r):
    # script vmc_master_audio_nessuna_allerta_pdr
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0927, )):
        await r.sotto(s2883)


async def s2883(r):
    # script vmc_master_audio_nessuna_allerta_pdr > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('media_player.volume_set', {'volume_level': Modello(M.m1218)}, {'entity_id': Modello(M.m1160)})
    await r.servizio('tts.google_translate_say', {'message': Modello(M.m1237), 'language': 'it'}, {'entity_id': Modello(M.m1160)})
    await r.pausa(timedelta(days=0, seconds=10, microseconds=0))


async def s2884(r):
    # script vmc_master_audio_free_heating_o_free_cooling
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0928, )):
        await r.sotto(s2885)


async def s2885(r):
    # script vmc_master_audio_free_heating_o_free_cooling > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('media_player.volume_set', {'volume_level': Modello(M.m1218)}, {'entity_id': Modello(M.m1160)})
    await r.servizio('tts.google_translate_say', {'message': Modello(M.m1238), 'language': 'it'}, {'entity_id': Modello(M.m1160)})
    await r.pausa(timedelta(days=0, seconds=10, microseconds=0))


async def s2886(r):
    # script vmc_master_audio_allerta_umidita_interna
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0929, )):
        await r.sotto(s2887)


async def s2887(r):
    # script vmc_master_audio_allerta_umidita_interna > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('media_player.volume_set', {'volume_level': Modello(M.m1218)}, {'entity_id': Modello(M.m1160)})
    await r.servizio('tts.google_translate_say', {'message': Modello(M.m1240), 'language': 'it'}, {'entity_id': Modello(M.m1160)})
    await r.pausa(timedelta(days=0, seconds=20, microseconds=0))


async def s2888(r):
    # script vmc_master_audio_nessuna_allerta_umidita_interna
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0929, )):
        await r.sotto(s2889)


async def s2889(r):
    # script vmc_master_audio_nessuna_allerta_umidita_interna > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('media_player.volume_set', {'volume_level': Modello(M.m1218)}, {'entity_id': Modello(M.m1160)})
    await r.servizio('tts.google_translate_say', {'message': Modello(M.m1242), 'language': 'it'}, {'entity_id': Modello(M.m1160)})
    await r.pausa(timedelta(days=0, seconds=10, microseconds=0))


async def s2890(r):
    # script vmc_master_audio_allerta_black_out
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0930, )):
        await r.sotto(s2891)


async def s2891(r):
    # script vmc_master_audio_allerta_black_out > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('media_player.volume_set', {'volume_level': Modello(M.m1218)}, {'entity_id': Modello(M.m1160)})
    await r.servizio('tts.google_translate_say', {'message': Modello(M.m1243), 'language': 'it'}, {'entity_id': Modello(M.m1160)})
    await r.pausa(timedelta(days=0, seconds=10, microseconds=0))


async def s2892(r):
    # script vmc_master_audio_nessuna_allerta_black_out
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0931, )):
        await r.sotto(s2893)


async def s2893(r):
    # script vmc_master_audio_nessuna_allerta_black_out > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('media_player.volume_set', {'volume_level': Modello(M.m1218)}, {'entity_id': Modello(M.m1160)})
    await r.servizio('tts.google_translate_say', {'message': Modello(M.m1245), 'language': 'it'}, {'entity_id': Modello(M.m1160)})
    await r.pausa(timedelta(days=0, seconds=10, microseconds=0))


async def s2894(r):
    # script vmc_master_ripristina_tempi_attesa
    c, V = r.c, r.V
    await r.servizio('input_number.set_value', {'value': 16}, {'entity_id': [c.N('input_number.vmc_master_attesa_pdr_cambio')]})
    await r.servizio('input_number.set_value', {'value': 12}, {'entity_id': [c.N('input_number.vmc_master_attesa_pdr_cambio_inquinanti')]})
    await r.servizio('input_number.set_value', {'value': 16}, {'entity_id': [c.N('input_number.vmc_master_attesa_pdr_ripristino')]})
    await r.servizio('input_number.set_value', {'value': 12}, {'entity_id': [c.N('input_number.vmc_master_attesa_pdr_ripristino_inquinanti')]})
    await r.servizio('input_number.set_value', {'value': 24}, {'entity_id': [c.N('input_number.vmc_master_attesa_free_sospensione')]})
    await r.servizio('input_number.set_value', {'value': 20}, {'entity_id': [c.N('input_number.vmc_master_attesa_free_sospensione_inquinanti')]})
    await r.servizio('input_number.set_value', {'value': 24}, {'entity_id': [c.N('input_number.vmc_master_attesa_free_ripristino')]})
    await r.servizio('input_number.set_value', {'value': 20}, {'entity_id': [c.N('input_number.vmc_master_attesa_free_ripristino_inquinanti')]})
    await r.servizio('input_number.set_value', {'value': 32}, {'entity_id': [c.N('input_number.vmc_master_attesa_blackout_rilevazione')]})
    await r.servizio('input_number.set_value', {'value': 32}, {'entity_id': [c.N('input_number.vmc_master_attesa_blackout_ripristino')]})
    await r.servizio('input_number.set_value', {'value': 3}, {'entity_id': [c.N('input_number.vmc_master_attesa_calendario_inizio')]})
    await r.servizio('input_number.set_value', {'value': 3}, {'entity_id': [c.N('input_number.vmc_master_attesa_calendario_fine')]})
    await r.servizio('input_number.set_value', {'value': 5}, {'entity_id': [c.N('input_number.vmc_master_attesa_avvisi')]})
    await r.servizio('input_number.set_value', {'value': 8}, {'entity_id': [c.N('input_number.vmc_master_attesa_inquinanti_avvio')]})
    await r.servizio('input_number.set_value', {'value': 8}, {'entity_id': [c.N('input_number.vmc_master_attesa_inquinanti_avvio_spia_pdr')]})
    await r.servizio('input_number.set_value', {'value': 8}, {'entity_id': [c.N('input_number.vmc_master_attesa_inquinanti_fine')]})
    await r.servizio('input_number.set_value', {'value': 8}, {'entity_id': [c.N('input_number.vmc_master_attesa_inquinanti_memoria')]})
    await r.servizio('input_number.set_value', {'value': 20}, {'entity_id': [c.N('input_number.vmc_master_attesa_free_annullamento')]})
    await r.servizio('input_number.set_value', {'value': 28}, {'entity_id': [c.N('input_number.vmc_master_attesa_umidita_avvio')]})
    await r.servizio('input_number.set_value', {'value': 28}, {'entity_id': [c.N('input_number.vmc_master_attesa_umidita_fine')]})
    await r.servizio('input_number.set_value', {'value': 4}, {'entity_id': [c.N('input_number.vmc_master_attesa_umidita_memoria')]})
    await r.servizio('input_number.set_value', {'value': 4}, {'entity_id': [c.N('input_number.vmc_master_attesa_delta_avvio')]})
    await r.servizio('input_number.set_value', {'value': 4}, {'entity_id': [c.N('input_number.vmc_master_attesa_delta_fine')]})
    await r.servizio('input_number.set_value', {'value': 4}, {'entity_id': [c.N('input_number.vmc_master_attesa_delta_memoria')]})
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_attese_inizializzate')]})
