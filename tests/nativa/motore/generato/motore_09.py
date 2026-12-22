"""Automazioni e script del package, tradotti in Python (parte 9 di 10).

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
    k0081, k0874, k0875, k0876, k0877, k0878, k0879, k0880, k0881, k0884,
    k0886, k0888, k0889, k0895, k0898, k0901, k0904, k0911, k0914, k0915,
    k0916, k0917, k0918, k0919, k0924, k0926, k0928, k0930, k0932, k0934,
    k0936, k0938, k0940,
)
from .motore_10 import (
    s2576, s2578, s2581, s2584, s2587, s2600, s2613, s2626, s2679, s2907,
)


async def s2181(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 3 > 0 choose 2 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2182(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 3 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2183, (k0911, ))


async def s2183(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 3 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2184)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2184(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 3 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2185(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0918, )):
        await r.sotto(s2186)
    elif r.prova((k0919, )):
        await r.sotto(s2199)


async def s2186(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0914, )):
        await r.sotto(s2187)
    elif r.prova((k0915, )):
        await r.sotto(s2190)
    elif r.prova((k0916, )):
        await r.sotto(s2193)
    elif r.prova((k0917, )):
        await r.sotto(s2196)


async def s2187(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')]})
    r.verifica()
    await r.ripeti_finche(s2188, (k0876, ))


async def s2188(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 0 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2189)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2189(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 0 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2190(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 0 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2191, (k0878, ))


async def s2191(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 0 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2192)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2192(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 0 > 0 choose 1 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2193(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 0 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2194, (k0876, ))


async def s2194(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 0 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2195)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2195(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 0 > 0 choose 2 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2196(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 0 > 0 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')]})
    r.verifica()
    await r.ripeti_finche(s2197, (k0878, ))


async def s2197(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 0 > 0 choose 3 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2198)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2198(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 0 > 0 choose 3 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2199(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0884, )):
        await r.sotto(s2200)
    elif r.prova((k0886, )):
        await r.sotto(s2213)
    elif r.prova((k0888, )):
        await r.sotto(s2226)
    elif r.prova((k0889, )):
        await r.sotto(s2239)


async def s2200(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0877, )):
        await r.sotto(s2201)
    elif r.prova((k0879, )):
        await r.sotto(s2204)
    elif r.prova((k0880, )):
        await r.sotto(s2207)
    elif r.prova((k0881, )):
        await r.sotto(s2210)


async def s2201(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2202, (k0911, ))


async def s2202(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 0 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2203)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2203(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 0 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2204(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 0 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2205, (k0878, ))


async def s2205(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 0 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2206)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2206(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 0 > 0 choose 1 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2207(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 0 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2208, (k0911, ))


async def s2208(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 0 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2209)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2209(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 0 > 0 choose 2 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2210(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 0 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2211, (k0911, ))


async def s2211(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 0 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2212)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2212(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 0 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2213(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0877, )):
        await r.sotto(s2214)
    elif r.prova((k0879, )):
        await r.sotto(s2217)
    elif r.prova((k0880, )):
        await r.sotto(s2220)
    elif r.prova((k0881, )):
        await r.sotto(s2223)


async def s2214(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 1 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2215, (k0878, ))


async def s2215(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 1 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2216)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2216(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 1 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2217(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 1 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2218, (k0878, ))


async def s2218(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 1 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2219)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2219(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 1 > 0 choose 1 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2220(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 1 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2221, (k0911, ))


async def s2221(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 1 > 0 choose 2 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2222)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2222(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 1 > 0 choose 2 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2223(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 1 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2224, (k0911, ))


async def s2224(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 1 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2225)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2225(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 1 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2226(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0877, )):
        await r.sotto(s2227)
    elif r.prova((k0879, )):
        await r.sotto(s2230)
    elif r.prova((k0880, )):
        await r.sotto(s2233)
    elif r.prova((k0881, )):
        await r.sotto(s2236)


async def s2227(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 2 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2228, (k0911, ))


async def s2228(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 2 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2229)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2229(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 2 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2230(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 2 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2231, (k0911, ))


async def s2231(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 2 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2232)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2232(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 2 > 0 choose 1 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2233(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 2 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2234, (k0911, ))


async def s2234(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 2 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2235)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2235(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 2 > 0 choose 2 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2236(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 2 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2237, (k0911, ))


async def s2237(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 2 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2238)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2238(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 2 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2239(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0877, )):
        await r.sotto(s2240)
    elif r.prova((k0879, )):
        await r.sotto(s2243)
    elif r.prova((k0880, )):
        await r.sotto(s2246)
    elif r.prova((k0881, )):
        await r.sotto(s2249)


async def s2240(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 3 > 0 choose 0
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2241, (k0911, ))


async def s2241(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 3 > 0 choose 0 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2242)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2242(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 3 > 0 choose 0 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2243(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 3 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2244, (k0911, ))


async def s2244(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 3 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2245)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2245(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 3 > 0 choose 1 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2246(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 3 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2247, (k0911, ))


async def s2247(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 3 > 0 choose 2 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2248)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2248(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 3 > 0 choose 2 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2249(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 3 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2250, (k0911, ))


async def s2250(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 3 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2251)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2251(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 3 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2252(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 2
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0884, )):
        await r.sotto(s2253)
    elif r.prova((k0886, )):
        await r.sotto(s2266)
    elif r.prova((k0888, )):
        await r.sotto(s2279)
    elif r.prova((k0889, )):
        await r.sotto(s2292)


async def s2253(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 2 > 0 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0877, )):
        await r.sotto(s2254)
    elif r.prova((k0879, )):
        await r.sotto(s2257)
    elif r.prova((k0880, )):
        await r.sotto(s2260)
    elif r.prova((k0881, )):
        await r.sotto(s2263)


async def s2254(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 2 > 0 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2255, (k0911, ))


async def s2255(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 2 > 0 choose 0 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2256)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2256(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 2 > 0 choose 0 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2257(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 2 > 0 choose 0 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2258, (k0878, ))


async def s2258(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 2 > 0 choose 0 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2259)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2259(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 2 > 0 choose 0 > 0 choose 1 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2260(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 2 > 0 choose 0 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2261, (k0911, ))


async def s2261(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 2 > 0 choose 0 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2262)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2262(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 2 > 0 choose 0 > 0 choose 2 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2263(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 2 > 0 choose 0 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2264, (k0911, ))


async def s2264(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 2 > 0 choose 0 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2265)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2265(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 2 > 0 choose 0 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2266(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 2 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0877, )):
        await r.sotto(s2267)
    elif r.prova((k0879, )):
        await r.sotto(s2270)
    elif r.prova((k0880, )):
        await r.sotto(s2273)
    elif r.prova((k0881, )):
        await r.sotto(s2276)


async def s2267(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 2 > 0 choose 1 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2268, (k0878, ))


async def s2268(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 2 > 0 choose 1 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2269)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2269(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 2 > 0 choose 1 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2270(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 2 > 0 choose 1 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2271, (k0878, ))


async def s2271(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 2 > 0 choose 1 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2272)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2272(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 2 > 0 choose 1 > 0 choose 1 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2273(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 2 > 0 choose 1 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2274, (k0911, ))


async def s2274(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 2 > 0 choose 1 > 0 choose 2 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2275)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2275(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 2 > 0 choose 1 > 0 choose 2 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2276(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 2 > 0 choose 1 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2277, (k0911, ))


async def s2277(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 2 > 0 choose 1 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2278)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2278(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 2 > 0 choose 1 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2279(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 2 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0877, )):
        await r.sotto(s2280)
    elif r.prova((k0879, )):
        await r.sotto(s2283)
    elif r.prova((k0880, )):
        await r.sotto(s2286)
    elif r.prova((k0881, )):
        await r.sotto(s2289)


async def s2280(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 2 > 0 choose 2 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2281, (k0911, ))


async def s2281(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 2 > 0 choose 2 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2282)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2282(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 2 > 0 choose 2 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2283(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 2 > 0 choose 2 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2284, (k0911, ))


async def s2284(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 2 > 0 choose 2 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2285)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2285(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 2 > 0 choose 2 > 0 choose 1 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2286(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 2 > 0 choose 2 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2287, (k0911, ))


async def s2287(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 2 > 0 choose 2 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2288)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2288(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 2 > 0 choose 2 > 0 choose 2 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2289(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 2 > 0 choose 2 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2290, (k0911, ))


async def s2290(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 2 > 0 choose 2 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2291)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2291(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 2 > 0 choose 2 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2292(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 2 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0877, )):
        await r.sotto(s2293)
    elif r.prova((k0879, )):
        await r.sotto(s2296)
    elif r.prova((k0880, )):
        await r.sotto(s2299)
    elif r.prova((k0881, )):
        await r.sotto(s2302)


async def s2293(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 2 > 0 choose 3 > 0 choose 0
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2294, (k0911, ))


async def s2294(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 2 > 0 choose 3 > 0 choose 0 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2295)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2295(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 2 > 0 choose 3 > 0 choose 0 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2296(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 2 > 0 choose 3 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2297, (k0911, ))


async def s2297(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 2 > 0 choose 3 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2298)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2298(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 2 > 0 choose 3 > 0 choose 1 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2299(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 2 > 0 choose 3 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2300, (k0911, ))


async def s2300(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 2 > 0 choose 3 > 0 choose 2 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2301)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2301(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 2 > 0 choose 3 > 0 choose 2 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2302(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 2 > 0 choose 3 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2303, (k0911, ))


async def s2303(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 2 > 0 choose 3 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2304)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2304(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 7 > 1 choose 2 > 0 choose 3 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2305(r):
    # script vmc_master_calendario_fascia_1_on > 8 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_comando_non_eseguito')]})


async def s2306(r):
    # script vmc_master_calendario_fascia_2_on
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]}, alias='La Fascia prevale sul ripristino di un Black-Out rilevato prima della Fascia (memoria del Black-Out spenta) [Foglio Logiche A23 e A25]')
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_comando_non_eseguito')]}, alias='Ogni avvio della Fascia decide di nuovo se il comando viene eseguito (Spia Comando non eseguito del Calendario OFF)')
    await r.pausa(timedelta(days=0, seconds=5, microseconds=0))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    if not r.passo_condizione(k0874, 'Ritorno della VMC dopo un comando non eseguito: la Fascia riparte solo se la velocità della VMC non è cambiata nel frattempo (una velocità scelta, per esempio con il telecomando della VMC, si rispetta); controllo fatto dopo i 5 s, con le letture già aggiornate'):
        return
    r.variabili({'pdr_avviata': Modello(M.m1251), 'inquinanti_avviati': Modello(M.m1252), 'congelamento_o_delta_partiti_nell_attesa': Modello(M.m1253)}, alias="Allerte avviate (un'allerta conta per le altre logiche dal suo avvio, allo scadere del suo TIMING, non da quando il sensore supera la soglia): Lim. Δ PdR avviato (memoria del PdR accesa, oppure Punto di Rugiada sfavorevole con l'interruttore acceso da almeno 16 s, 12 s con gli Inquinanti in corso), Inquinanti avviati (CO₂ o VOC oltre soglia con l'allerta in corso, oppure da almeno 8 s con l'interruttore acceso), Congelamento (TIMING 0 s) o Δ Temp. (TIMING 4 s) partiti durante l'attesa di 5 s e non ancora gestiti dall'Automazione, che aspetta la fine dello script [Foglio Logiche C7, D7, E7, F6, F7]")
    r.verifica()
    if r.prova((k0875, )):
        await r.sotto(s2307)
    r.verifica()
    if r.prova((k0926, )):
        await r.sotto(s2308)
    elif r.prova((k0928, )):
        await r.sotto(s2361)
    elif r.prova((k0930, )):
        await r.sotto(s2414)
    elif r.prova((k0932, )):
        await r.sotto(s2467)
    elif r.prova((k0934, )):
        await r.sotto(s2520)
    elif r.prova((k0936, )):
        await r.sotto(s2573)
    elif r.prova((k0938, )):
        await r.sotto(s2626)
    elif r.prova((k0940, )):
        await r.sotto(s2679)
    r.verifica()
    if r.prova((k0924, )):
        await r.sotto(s2907)


async def s2307(r):
    # script vmc_master_calendario_fascia_2_on > 6 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_comando_non_eseguito')]})
    r.verifica()
    raise Ferma("Fascia rimandata alla fine dell'allerta Congelamento o Δ Temp. partita durante l'attesa di 5 s")


async def s2308(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    if r.prova((k0884, )):
        await r.sotto(s2309)
    elif r.prova((k0886, )):
        await r.sotto(s2322)
    elif r.prova((k0888, )):
        await r.sotto(s2335)
    elif r.prova((k0889, )):
        await r.sotto(s2348)


async def s2309(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 0 > 1 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0877, )):
        await r.sotto(s2310)
    elif r.prova((k0879, )):
        await r.sotto(s2313)
    elif r.prova((k0880, )):
        await r.sotto(s2316)
    elif r.prova((k0881, )):
        await r.sotto(s2319)


async def s2310(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 0 > 1 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2311, (k0876, ))


async def s2311(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 0 > 1 choose 0 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2312)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2312(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 0 > 1 choose 0 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2313(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 0 > 1 choose 0 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2314, (k0878, ))


async def s2314(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 0 > 1 choose 0 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2315)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2315(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 0 > 1 choose 0 > 0 choose 1 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2316(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 0 > 1 choose 0 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2317, (k0876, ))


async def s2317(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 0 > 1 choose 0 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2318)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2318(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 0 > 1 choose 0 > 0 choose 2 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2319(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 0 > 1 choose 0 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2320, (k0878, ))


async def s2320(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 0 > 1 choose 0 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2321)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2321(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 0 > 1 choose 0 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2322(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 0 > 1 choose 1
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0877, )):
        await r.sotto(s2323)
    elif r.prova((k0879, )):
        await r.sotto(s2326)
    elif r.prova((k0880, )):
        await r.sotto(s2329)
    elif r.prova((k0881, )):
        await r.sotto(s2332)


async def s2323(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 0 > 1 choose 1 > 0 choose 0
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2324, (k0878, ))


async def s2324(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 0 > 1 choose 1 > 0 choose 0 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2325)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2325(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 0 > 1 choose 1 > 0 choose 0 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2326(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 0 > 1 choose 1 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2327, (k0878, ))


async def s2327(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 0 > 1 choose 1 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2328)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2328(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 0 > 1 choose 1 > 0 choose 1 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2329(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 0 > 1 choose 1 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2330, (k0878, ))


async def s2330(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 0 > 1 choose 1 > 0 choose 2 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2331)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2331(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 0 > 1 choose 1 > 0 choose 2 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2332(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 0 > 1 choose 1 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2333, (k0878, ))


async def s2333(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 0 > 1 choose 1 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2334)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2334(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 0 > 1 choose 1 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2335(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 0 > 1 choose 2
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0877, )):
        await r.sotto(s2336)
    elif r.prova((k0879, )):
        await r.sotto(s2339)
    elif r.prova((k0880, )):
        await r.sotto(s2342)
    elif r.prova((k0881, )):
        await r.sotto(s2345)


async def s2336(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 0 > 1 choose 2 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2337, (k0876, ))


async def s2337(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 0 > 1 choose 2 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2338)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2338(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 0 > 1 choose 2 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2339(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 0 > 1 choose 2 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2340, (k0878, ))


async def s2340(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 0 > 1 choose 2 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2341)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2341(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 0 > 1 choose 2 > 0 choose 1 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2342(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 0 > 1 choose 2 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2343, (k0876, ))


async def s2343(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 0 > 1 choose 2 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2344)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2344(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 0 > 1 choose 2 > 0 choose 2 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2345(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 0 > 1 choose 2 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2346, (k0878, ))


async def s2346(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 0 > 1 choose 2 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2347)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2347(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 0 > 1 choose 2 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2348(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 0 > 1 choose 3
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0877, )):
        await r.sotto(s2349)
    elif r.prova((k0879, )):
        await r.sotto(s2352)
    elif r.prova((k0880, )):
        await r.sotto(s2355)
    elif r.prova((k0881, )):
        await r.sotto(s2358)


async def s2349(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 0 > 1 choose 3 > 0 choose 0
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2350, (k0878, ))


async def s2350(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 0 > 1 choose 3 > 0 choose 0 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2351)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2351(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 0 > 1 choose 3 > 0 choose 0 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2352(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 0 > 1 choose 3 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2353, (k0878, ))


async def s2353(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 0 > 1 choose 3 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2354)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2354(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 0 > 1 choose 3 > 0 choose 1 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2355(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 0 > 1 choose 3 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2356, (k0878, ))


async def s2356(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 0 > 1 choose 3 > 0 choose 2 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2357)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2357(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 0 > 1 choose 3 > 0 choose 2 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2358(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 0 > 1 choose 3 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2359, (k0878, ))


async def s2359(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 0 > 1 choose 3 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2360)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2360(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 0 > 1 choose 3 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2361(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    if r.prova((k0884, )):
        await r.sotto(s2362)
    elif r.prova((k0886, )):
        await r.sotto(s2375)
    elif r.prova((k0888, )):
        await r.sotto(s2388)
    elif r.prova((k0889, )):
        await r.sotto(s2401)


async def s2362(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 1 > 1 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0877, )):
        await r.sotto(s2363)
    elif r.prova((k0879, )):
        await r.sotto(s2366)
    elif r.prova((k0880, )):
        await r.sotto(s2369)
    elif r.prova((k0881, )):
        await r.sotto(s2372)


async def s2363(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 1 > 1 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2364, (k0876, ))


async def s2364(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 1 > 1 choose 0 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2365)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2365(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 1 > 1 choose 0 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2366(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 1 > 1 choose 0 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2367, (k0878, ))


async def s2367(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 1 > 1 choose 0 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2368)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2368(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 1 > 1 choose 0 > 0 choose 1 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2369(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 1 > 1 choose 0 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2370, (k0876, ))


async def s2370(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 1 > 1 choose 0 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2371)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2371(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 1 > 1 choose 0 > 0 choose 2 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2372(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 1 > 1 choose 0 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2373, (k0876, ))


async def s2373(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 1 > 1 choose 0 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2374)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2374(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 1 > 1 choose 0 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2375(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 1 > 1 choose 1
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0877, )):
        await r.sotto(s2376)
    elif r.prova((k0879, )):
        await r.sotto(s2379)
    elif r.prova((k0880, )):
        await r.sotto(s2382)
    elif r.prova((k0881, )):
        await r.sotto(s2385)


async def s2376(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 1 > 1 choose 1 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2377, (k0878, ))


async def s2377(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 1 > 1 choose 1 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2378)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2378(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 1 > 1 choose 1 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2379(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 1 > 1 choose 1 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2380, (k0878, ))


async def s2380(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 1 > 1 choose 1 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2381)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2381(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 1 > 1 choose 1 > 0 choose 1 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2382(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 1 > 1 choose 1 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2383, (k0876, ))


async def s2383(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 1 > 1 choose 1 > 0 choose 2 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2384)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2384(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 1 > 1 choose 1 > 0 choose 2 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2385(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 1 > 1 choose 1 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2386, (k0876, ))


async def s2386(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 1 > 1 choose 1 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2387)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2387(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 1 > 1 choose 1 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2388(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 1 > 1 choose 2
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0877, )):
        await r.sotto(s2389)
    elif r.prova((k0879, )):
        await r.sotto(s2392)
    elif r.prova((k0880, )):
        await r.sotto(s2395)
    elif r.prova((k0881, )):
        await r.sotto(s2398)


async def s2389(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 1 > 1 choose 2 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2390, (k0876, ))


async def s2390(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 1 > 1 choose 2 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2391)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2391(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 1 > 1 choose 2 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2392(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 1 > 1 choose 2 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2393, (k0876, ))


async def s2393(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 1 > 1 choose 2 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2394)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2394(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 1 > 1 choose 2 > 0 choose 1 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2395(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 1 > 1 choose 2 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2396, (k0876, ))


async def s2396(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 1 > 1 choose 2 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2397)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2397(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 1 > 1 choose 2 > 0 choose 2 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2398(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 1 > 1 choose 2 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2399, (k0876, ))


async def s2399(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 1 > 1 choose 2 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2400)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2400(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 1 > 1 choose 2 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2401(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 1 > 1 choose 3
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0877, )):
        await r.sotto(s2402)
    elif r.prova((k0879, )):
        await r.sotto(s2405)
    elif r.prova((k0880, )):
        await r.sotto(s2408)
    elif r.prova((k0881, )):
        await r.sotto(s2411)


async def s2402(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 1 > 1 choose 3 > 0 choose 0
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2403, (k0876, ))


async def s2403(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 1 > 1 choose 3 > 0 choose 0 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2404)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2404(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 1 > 1 choose 3 > 0 choose 0 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2405(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 1 > 1 choose 3 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2406, (k0876, ))


async def s2406(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 1 > 1 choose 3 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2407)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2407(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 1 > 1 choose 3 > 0 choose 1 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2408(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 1 > 1 choose 3 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2409, (k0876, ))


async def s2409(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 1 > 1 choose 3 > 0 choose 2 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2410)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2410(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 1 > 1 choose 3 > 0 choose 2 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2411(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 1 > 1 choose 3 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2412, (k0876, ))


async def s2412(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 1 > 1 choose 3 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2413)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2413(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 1 > 1 choose 3 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2414(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    if r.prova((k0884, )):
        await r.sotto(s2415)
    elif r.prova((k0886, )):
        await r.sotto(s2428)
    elif r.prova((k0888, )):
        await r.sotto(s2441)
    elif r.prova((k0889, )):
        await r.sotto(s2454)


async def s2415(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 2 > 1 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0877, )):
        await r.sotto(s2416)
    elif r.prova((k0879, )):
        await r.sotto(s2419)
    elif r.prova((k0880, )):
        await r.sotto(s2422)
    elif r.prova((k0881, )):
        await r.sotto(s2425)


async def s2416(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 2 > 1 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2417, (k0895, ))


async def s2417(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 2 > 1 choose 0 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2418)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2418(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 2 > 1 choose 0 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2419(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 2 > 1 choose 0 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2420, (k0878, ))


async def s2420(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 2 > 1 choose 0 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2421)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2421(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 2 > 1 choose 0 > 0 choose 1 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2422(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 2 > 1 choose 0 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2423, (k0895, ))


async def s2423(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 2 > 1 choose 0 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2424)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2424(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 2 > 1 choose 0 > 0 choose 2 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2425(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 2 > 1 choose 0 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2426, (k0895, ))


async def s2426(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 2 > 1 choose 0 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2427)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2427(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 2 > 1 choose 0 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2428(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 2 > 1 choose 1
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0877, )):
        await r.sotto(s2429)
    elif r.prova((k0879, )):
        await r.sotto(s2432)
    elif r.prova((k0880, )):
        await r.sotto(s2435)
    elif r.prova((k0881, )):
        await r.sotto(s2438)


async def s2429(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 2 > 1 choose 1 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2430, (k0878, ))


async def s2430(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 2 > 1 choose 1 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2431)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2431(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 2 > 1 choose 1 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2432(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 2 > 1 choose 1 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2433, (k0878, ))


async def s2433(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 2 > 1 choose 1 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2434)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2434(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 2 > 1 choose 1 > 0 choose 1 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2435(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 2 > 1 choose 1 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2436, (k0895, ))


async def s2436(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 2 > 1 choose 1 > 0 choose 2 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2437)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2437(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 2 > 1 choose 1 > 0 choose 2 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2438(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 2 > 1 choose 1 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2439, (k0895, ))


async def s2439(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 2 > 1 choose 1 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2440)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2440(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 2 > 1 choose 1 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2441(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 2 > 1 choose 2
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0877, )):
        await r.sotto(s2442)
    elif r.prova((k0879, )):
        await r.sotto(s2445)
    elif r.prova((k0880, )):
        await r.sotto(s2448)
    elif r.prova((k0881, )):
        await r.sotto(s2451)


async def s2442(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 2 > 1 choose 2 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2443, (k0895, ))


async def s2443(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 2 > 1 choose 2 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2444)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2444(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 2 > 1 choose 2 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2445(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 2 > 1 choose 2 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2446, (k0895, ))


async def s2446(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 2 > 1 choose 2 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2447)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2447(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 2 > 1 choose 2 > 0 choose 1 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2448(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 2 > 1 choose 2 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2449, (k0895, ))


async def s2449(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 2 > 1 choose 2 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2450)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2450(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 2 > 1 choose 2 > 0 choose 2 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2451(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 2 > 1 choose 2 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2452, (k0895, ))


async def s2452(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 2 > 1 choose 2 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2453)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2453(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 2 > 1 choose 2 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2454(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 2 > 1 choose 3
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0877, )):
        await r.sotto(s2455)
    elif r.prova((k0879, )):
        await r.sotto(s2458)
    elif r.prova((k0880, )):
        await r.sotto(s2461)
    elif r.prova((k0881, )):
        await r.sotto(s2464)


async def s2455(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 2 > 1 choose 3 > 0 choose 0
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2456, (k0895, ))


async def s2456(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 2 > 1 choose 3 > 0 choose 0 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2457)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2457(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 2 > 1 choose 3 > 0 choose 0 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2458(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 2 > 1 choose 3 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2459, (k0895, ))


async def s2459(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 2 > 1 choose 3 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2460)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2460(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 2 > 1 choose 3 > 0 choose 1 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2461(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 2 > 1 choose 3 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2462, (k0895, ))


async def s2462(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 2 > 1 choose 3 > 0 choose 2 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2463)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2463(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 2 > 1 choose 3 > 0 choose 2 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2464(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 2 > 1 choose 3 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2465, (k0895, ))


async def s2465(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 2 > 1 choose 3 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2466)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2466(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 2 > 1 choose 3 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2467(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    if r.prova((k0884, )):
        await r.sotto(s2468)
    elif r.prova((k0886, )):
        await r.sotto(s2481)
    elif r.prova((k0888, )):
        await r.sotto(s2494)
    elif r.prova((k0889, )):
        await r.sotto(s2507)


async def s2468(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0877, )):
        await r.sotto(s2469)
    elif r.prova((k0879, )):
        await r.sotto(s2472)
    elif r.prova((k0880, )):
        await r.sotto(s2475)
    elif r.prova((k0881, )):
        await r.sotto(s2478)


async def s2469(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2470, (k0898, ))


async def s2470(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 0 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2471)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2471(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 0 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2472(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 0 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2473, (k0878, ))


async def s2473(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 0 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2474)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2474(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 0 > 0 choose 1 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2475(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 0 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2476, (k0898, ))


async def s2476(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 0 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2477)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2477(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 0 > 0 choose 2 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2478(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 0 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2479, (k0898, ))


async def s2479(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 0 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2480)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2480(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 0 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2481(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 1
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0877, )):
        await r.sotto(s2482)
    elif r.prova((k0879, )):
        await r.sotto(s2485)
    elif r.prova((k0880, )):
        await r.sotto(s2488)
    elif r.prova((k0881, )):
        await r.sotto(s2491)


async def s2482(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 1 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2483, (k0878, ))


async def s2483(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 1 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2484)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2484(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 1 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2485(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 1 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2486, (k0878, ))


async def s2486(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 1 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2487)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2487(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 1 > 0 choose 1 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2488(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 1 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2489, (k0898, ))


async def s2489(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 1 > 0 choose 2 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2490)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2490(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 1 > 0 choose 2 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2491(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 1 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2492, (k0898, ))


async def s2492(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 1 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2493)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2493(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 1 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2494(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 2
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0877, )):
        await r.sotto(s2495)
    elif r.prova((k0879, )):
        await r.sotto(s2498)
    elif r.prova((k0880, )):
        await r.sotto(s2501)
    elif r.prova((k0881, )):
        await r.sotto(s2504)


async def s2495(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 2 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2496, (k0898, ))


async def s2496(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 2 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2497)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2497(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 2 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2498(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 2 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2499, (k0898, ))


async def s2499(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 2 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2500)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2500(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 2 > 0 choose 1 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2501(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 2 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2502, (k0898, ))


async def s2502(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 2 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2503)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2503(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 2 > 0 choose 2 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2504(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 2 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2505, (k0898, ))


async def s2505(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 2 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2506)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2506(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 2 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2507(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 3
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0877, )):
        await r.sotto(s2508)
    elif r.prova((k0879, )):
        await r.sotto(s2511)
    elif r.prova((k0880, )):
        await r.sotto(s2514)
    elif r.prova((k0881, )):
        await r.sotto(s2517)


async def s2508(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 3 > 0 choose 0
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2509, (k0898, ))


async def s2509(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 3 > 0 choose 0 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2510)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2510(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 3 > 0 choose 0 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2511(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 3 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2512, (k0898, ))


async def s2512(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 3 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2513)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2513(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 3 > 0 choose 1 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2514(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 3 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2515, (k0898, ))


async def s2515(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 3 > 0 choose 2 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2516)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2516(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 3 > 0 choose 2 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2517(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 3 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2518, (k0898, ))


async def s2518(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 3 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2519)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2519(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 3 > 1 choose 3 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2520(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    if r.prova((k0884, )):
        await r.sotto(s2521)
    elif r.prova((k0886, )):
        await r.sotto(s2534)
    elif r.prova((k0888, )):
        await r.sotto(s2547)
    elif r.prova((k0889, )):
        await r.sotto(s2560)


async def s2521(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0877, )):
        await r.sotto(s2522)
    elif r.prova((k0879, )):
        await r.sotto(s2525)
    elif r.prova((k0880, )):
        await r.sotto(s2528)
    elif r.prova((k0881, )):
        await r.sotto(s2531)


async def s2522(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2523, (k0901, ))


async def s2523(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 0 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2524)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2524(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 0 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2525(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 0 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2526, (k0878, ))


async def s2526(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 0 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2527)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2527(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 0 > 0 choose 1 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2528(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 0 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2529, (k0901, ))


async def s2529(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 0 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2530)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2530(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 0 > 0 choose 2 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2531(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 0 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2532, (k0901, ))


async def s2532(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 0 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2533)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2533(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 0 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2534(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 1
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0877, )):
        await r.sotto(s2535)
    elif r.prova((k0879, )):
        await r.sotto(s2538)
    elif r.prova((k0880, )):
        await r.sotto(s2541)
    elif r.prova((k0881, )):
        await r.sotto(s2544)


async def s2535(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 1 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2536, (k0878, ))


async def s2536(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 1 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2537)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2537(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 1 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2538(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 1 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2539, (k0878, ))


async def s2539(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 1 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2540)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2540(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 1 > 0 choose 1 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2541(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 1 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2542, (k0901, ))


async def s2542(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 1 > 0 choose 2 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2543)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2543(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 1 > 0 choose 2 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2544(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 1 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2545, (k0901, ))


async def s2545(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 1 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2546)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2546(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 1 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2547(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 2
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0877, )):
        await r.sotto(s2548)
    elif r.prova((k0879, )):
        await r.sotto(s2551)
    elif r.prova((k0880, )):
        await r.sotto(s2554)
    elif r.prova((k0881, )):
        await r.sotto(s2557)


async def s2548(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 2 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2549, (k0901, ))


async def s2549(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 2 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2550)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2550(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 2 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2551(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 2 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2552, (k0901, ))


async def s2552(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 2 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2553)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2553(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 2 > 0 choose 1 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2554(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 2 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2555, (k0901, ))


async def s2555(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 2 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2556)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2556(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 2 > 0 choose 2 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2557(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 2 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2558, (k0901, ))


async def s2558(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 2 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2559)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2559(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 2 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2560(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 3
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0877, )):
        await r.sotto(s2561)
    elif r.prova((k0879, )):
        await r.sotto(s2564)
    elif r.prova((k0880, )):
        await r.sotto(s2567)
    elif r.prova((k0881, )):
        await r.sotto(s2570)


async def s2561(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 3 > 0 choose 0
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2562, (k0901, ))


async def s2562(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 3 > 0 choose 0 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2563)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2563(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 3 > 0 choose 0 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2564(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 3 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2565, (k0901, ))


async def s2565(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 3 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2566)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2566(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 3 > 0 choose 1 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2567(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 3 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2568, (k0901, ))


async def s2568(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 3 > 0 choose 2 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2569)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2569(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 3 > 0 choose 2 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2570(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 3 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2571, (k0901, ))


async def s2571(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 3 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s2572)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s2572(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 4 > 1 choose 3 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s2573(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    if r.prova((k0884, )):
        await r.sotto(s2574)
    elif r.prova((k0886, )):
        await r.sotto(s2587)
    elif r.prova((k0888, )):
        await r.sotto(s2600)
    elif r.prova((k0889, )):
        await r.sotto(s2613)


async def s2574(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0877, )):
        await r.sotto(s2575)
    elif r.prova((k0879, )):
        await r.sotto(s2578)
    elif r.prova((k0880, )):
        await r.sotto(s2581)
    elif r.prova((k0881, )):
        await r.sotto(s2584)


async def s2575(r):
    # script vmc_master_calendario_fascia_2_on > 7 choose 5 > 1 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2576, (k0904, ))
