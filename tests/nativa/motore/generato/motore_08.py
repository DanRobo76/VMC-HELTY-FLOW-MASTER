"""Automazioni e script del package, tradotti in Python (parte 8 di 8).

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
    k0784, k0785, k0786, k0787, k0788, k0789, k0792, k0794, k0796, k0797,
    k0812, k0815, k0818, k0819, k0820, k0821, k0822, k0823, k0824, k0825,
    k0826, k0827, k0828, k0829, k0849, k0850, k0851, k0852, k0853, k0854,
    k0855, k0856, k0857, k0858, k0859, k0860,
)


async def s2044(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 5 > 1 choose 1 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2045, (k0812, ))


async def s2045(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 5 > 1 choose 1 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2046(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 5 > 1 choose 2
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0785, )):
        await r.sotto(s2047)
    elif r.prova((k0787, )):
        await r.sotto(s2049)
    elif r.prova((k0788, )):
        await r.sotto(s2051)
    elif r.prova((k0789, )):
        await r.sotto(s2053)


async def s2047(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 5 > 1 choose 2 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2048, (k0812, ))


async def s2048(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 5 > 1 choose 2 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2049(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 5 > 1 choose 2 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2050, (k0812, ))


async def s2050(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 5 > 1 choose 2 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2051(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 5 > 1 choose 2 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2052, (k0812, ))


async def s2052(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 5 > 1 choose 2 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2053(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 5 > 1 choose 2 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2054, (k0812, ))


async def s2054(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 5 > 1 choose 2 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2055(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 5 > 1 choose 3
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0785, )):
        await r.sotto(s2056)
    elif r.prova((k0787, )):
        await r.sotto(s2058)
    elif r.prova((k0788, )):
        await r.sotto(s2060)
    elif r.prova((k0789, )):
        await r.sotto(s2062)


async def s2056(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 5 > 1 choose 3 > 0 choose 0
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2057, (k0812, ))


async def s2057(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 5 > 1 choose 3 > 0 choose 0 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2058(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 5 > 1 choose 3 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2059, (k0812, ))


async def s2059(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 5 > 1 choose 3 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2060(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 5 > 1 choose 3 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2061, (k0812, ))


async def s2061(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 5 > 1 choose 3 > 0 choose 2 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2062(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 5 > 1 choose 3 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2063, (k0812, ))


async def s2063(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 5 > 1 choose 3 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2064(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 6
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    if r.prova((k0792, )):
        await r.sotto(s2065)
    elif r.prova((k0794, )):
        await r.sotto(s2074)
    elif r.prova((k0796, )):
        await r.sotto(s2083)
    elif r.prova((k0797, )):
        await r.sotto(s2092)


async def s2065(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 6 > 1 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0785, )):
        await r.sotto(s2066)
    elif r.prova((k0787, )):
        await r.sotto(s2068)
    elif r.prova((k0788, )):
        await r.sotto(s2070)
    elif r.prova((k0789, )):
        await r.sotto(s2072)


async def s2066(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 6 > 1 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2067, (k0815, ))


async def s2067(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 6 > 1 choose 0 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2068(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 6 > 1 choose 0 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2069, (k0786, ))


async def s2069(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 6 > 1 choose 0 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2070(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 6 > 1 choose 0 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2071, (k0815, ))


async def s2071(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 6 > 1 choose 0 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2072(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 6 > 1 choose 0 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2073, (k0815, ))


async def s2073(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 6 > 1 choose 0 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2074(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 6 > 1 choose 1
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0785, )):
        await r.sotto(s2075)
    elif r.prova((k0787, )):
        await r.sotto(s2077)
    elif r.prova((k0788, )):
        await r.sotto(s2079)
    elif r.prova((k0789, )):
        await r.sotto(s2081)


async def s2075(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 6 > 1 choose 1 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2076, (k0786, ))


async def s2076(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 6 > 1 choose 1 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2077(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 6 > 1 choose 1 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2078, (k0786, ))


async def s2078(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 6 > 1 choose 1 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2079(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 6 > 1 choose 1 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2080, (k0815, ))


async def s2080(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 6 > 1 choose 1 > 0 choose 2 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2081(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 6 > 1 choose 1 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2082, (k0815, ))


async def s2082(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 6 > 1 choose 1 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2083(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 6 > 1 choose 2
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0785, )):
        await r.sotto(s2084)
    elif r.prova((k0787, )):
        await r.sotto(s2086)
    elif r.prova((k0788, )):
        await r.sotto(s2088)
    elif r.prova((k0789, )):
        await r.sotto(s2090)


async def s2084(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 6 > 1 choose 2 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2085, (k0815, ))


async def s2085(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 6 > 1 choose 2 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2086(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 6 > 1 choose 2 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2087, (k0815, ))


async def s2087(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 6 > 1 choose 2 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2088(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 6 > 1 choose 2 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2089, (k0815, ))


async def s2089(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 6 > 1 choose 2 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2090(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 6 > 1 choose 2 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2091, (k0815, ))


async def s2091(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 6 > 1 choose 2 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2092(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 6 > 1 choose 3
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0785, )):
        await r.sotto(s2093)
    elif r.prova((k0787, )):
        await r.sotto(s2095)
    elif r.prova((k0788, )):
        await r.sotto(s2097)
    elif r.prova((k0789, )):
        await r.sotto(s2099)


async def s2093(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 6 > 1 choose 3 > 0 choose 0
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2094, (k0815, ))


async def s2094(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 6 > 1 choose 3 > 0 choose 0 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2095(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 6 > 1 choose 3 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2096, (k0815, ))


async def s2096(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 6 > 1 choose 3 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2097(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 6 > 1 choose 3 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2098, (k0815, ))


async def s2098(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 6 > 1 choose 3 > 0 choose 2 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2099(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 6 > 1 choose 3 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2100, (k0815, ))


async def s2100(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 6 > 1 choose 3 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2101(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    if r.prova((k0821, )):
        await r.sotto(s2102)
    elif r.prova((k0828, )):
        await r.sotto(s2177)
    elif r.prova((k0829, )):
        await r.sotto(s2224)


async def s2102(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0818, )):
        await r.sotto(s2103)
    elif r.prova((k0820, )):
        await r.sotto(s2140)


async def s2103(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0792, )):
        await r.sotto(s2104)
    elif r.prova((k0794, )):
        await r.sotto(s2113)
    elif r.prova((k0796, )):
        await r.sotto(s2122)
    elif r.prova((k0797, )):
        await r.sotto(s2131)


async def s2104(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0785, )):
        await r.sotto(s2105)
    elif r.prova((k0787, )):
        await r.sotto(s2107)
    elif r.prova((k0788, )):
        await r.sotto(s2109)
    elif r.prova((k0789, )):
        await r.sotto(s2111)


async def s2105(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    await r.ripeti_finche(s2106, (k0784, ))


async def s2106(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 0 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2107(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 0 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2108, (k0786, ))


async def s2108(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 0 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2109(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 0 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2110, (k0784, ))


async def s2110(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 0 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2111(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 0 > 0 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    await r.ripeti_finche(s2112, (k0786, ))


async def s2112(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 0 > 0 choose 3 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2113(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0785, )):
        await r.sotto(s2114)
    elif r.prova((k0787, )):
        await r.sotto(s2116)
    elif r.prova((k0788, )):
        await r.sotto(s2118)
    elif r.prova((k0789, )):
        await r.sotto(s2120)


async def s2114(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 1 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    await r.ripeti_finche(s2115, (k0786, ))


async def s2115(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 1 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2116(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 1 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    await r.ripeti_finche(s2117, (k0786, ))


async def s2117(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 1 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2118(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 1 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    await r.ripeti_finche(s2119, (k0786, ))


async def s2119(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 1 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2120(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 1 > 0 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    await r.ripeti_finche(s2121, (k0786, ))


async def s2121(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 1 > 0 choose 3 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2122(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0785, )):
        await r.sotto(s2123)
    elif r.prova((k0787, )):
        await r.sotto(s2125)
    elif r.prova((k0788, )):
        await r.sotto(s2127)
    elif r.prova((k0789, )):
        await r.sotto(s2129)


async def s2123(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 2 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    await r.ripeti_finche(s2124, (k0784, ))


async def s2124(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 2 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2125(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 2 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    await r.ripeti_finche(s2126, (k0786, ))


async def s2126(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 2 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2127(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 2 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2128, (k0784, ))


async def s2128(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 2 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2129(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 2 > 0 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    await r.ripeti_finche(s2130, (k0786, ))


async def s2130(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 2 > 0 choose 3 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2131(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0785, )):
        await r.sotto(s2132)
    elif r.prova((k0787, )):
        await r.sotto(s2134)
    elif r.prova((k0788, )):
        await r.sotto(s2136)
    elif r.prova((k0789, )):
        await r.sotto(s2138)


async def s2132(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 3 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    await r.ripeti_finche(s2133, (k0786, ))


async def s2133(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 3 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2134(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 3 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    await r.ripeti_finche(s2135, (k0786, ))


async def s2135(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 3 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2136(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 3 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    await r.ripeti_finche(s2137, (k0786, ))


async def s2137(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 3 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2138(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 3 > 0 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    await r.ripeti_finche(s2139, (k0786, ))


async def s2139(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 0 > 0 choose 3 > 0 choose 3 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2140(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0792, )):
        await r.sotto(s2141)
    elif r.prova((k0794, )):
        await r.sotto(s2150)
    elif r.prova((k0796, )):
        await r.sotto(s2159)
    elif r.prova((k0797, )):
        await r.sotto(s2168)


async def s2141(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0785, )):
        await r.sotto(s2142)
    elif r.prova((k0787, )):
        await r.sotto(s2144)
    elif r.prova((k0788, )):
        await r.sotto(s2146)
    elif r.prova((k0789, )):
        await r.sotto(s2148)


async def s2142(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2143, (k0819, ))


async def s2143(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 0 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2144(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 0 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2145, (k0786, ))


async def s2145(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 0 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2146(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 0 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2147, (k0819, ))


async def s2147(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 0 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2148(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 0 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2149, (k0819, ))


async def s2149(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 0 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2150(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0785, )):
        await r.sotto(s2151)
    elif r.prova((k0787, )):
        await r.sotto(s2153)
    elif r.prova((k0788, )):
        await r.sotto(s2155)
    elif r.prova((k0789, )):
        await r.sotto(s2157)


async def s2151(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 1 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2152, (k0786, ))


async def s2152(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 1 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2153(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 1 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2154, (k0786, ))


async def s2154(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 1 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2155(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 1 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2156, (k0819, ))


async def s2156(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 1 > 0 choose 2 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2157(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 1 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2158, (k0819, ))


async def s2158(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 1 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2159(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0785, )):
        await r.sotto(s2160)
    elif r.prova((k0787, )):
        await r.sotto(s2162)
    elif r.prova((k0788, )):
        await r.sotto(s2164)
    elif r.prova((k0789, )):
        await r.sotto(s2166)


async def s2160(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 2 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2161, (k0819, ))


async def s2161(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 2 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2162(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 2 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2163, (k0819, ))


async def s2163(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 2 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2164(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 2 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2165, (k0819, ))


async def s2165(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 2 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2166(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 2 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2167, (k0819, ))


async def s2167(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 2 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2168(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0785, )):
        await r.sotto(s2169)
    elif r.prova((k0787, )):
        await r.sotto(s2171)
    elif r.prova((k0788, )):
        await r.sotto(s2173)
    elif r.prova((k0789, )):
        await r.sotto(s2175)


async def s2169(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 3 > 0 choose 0
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2170, (k0819, ))


async def s2170(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 3 > 0 choose 0 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2171(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 3 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2172, (k0819, ))


async def s2172(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 3 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2173(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 3 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2174, (k0819, ))


async def s2174(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 3 > 0 choose 2 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2175(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 3 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2176, (k0819, ))


async def s2176(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 0 > 0 choose 1 > 0 choose 3 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2177(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 1
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0826, )):
        await r.sotto(s2178)
    elif r.prova((k0827, )):
        await r.sotto(s2187)


async def s2178(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 1 > 0 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0822, )):
        await r.sotto(s2179)
    elif r.prova((k0823, )):
        await r.sotto(s2181)
    elif r.prova((k0824, )):
        await r.sotto(s2183)
    elif r.prova((k0825, )):
        await r.sotto(s2185)


async def s2179(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 1 > 0 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')]})
    r.verifica()
    await r.ripeti_finche(s2180, (k0784, ))


async def s2180(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 1 > 0 choose 0 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2181(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 1 > 0 choose 0 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2182, (k0786, ))


async def s2182(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 1 > 0 choose 0 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2183(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 1 > 0 choose 0 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2184, (k0784, ))


async def s2184(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 1 > 0 choose 0 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2185(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 1 > 0 choose 0 > 0 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')]})
    r.verifica()
    await r.ripeti_finche(s2186, (k0786, ))


async def s2186(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 1 > 0 choose 0 > 0 choose 3 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2187(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 1 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0792, )):
        await r.sotto(s2188)
    elif r.prova((k0794, )):
        await r.sotto(s2197)
    elif r.prova((k0796, )):
        await r.sotto(s2206)
    elif r.prova((k0797, )):
        await r.sotto(s2215)


async def s2188(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0785, )):
        await r.sotto(s2189)
    elif r.prova((k0787, )):
        await r.sotto(s2191)
    elif r.prova((k0788, )):
        await r.sotto(s2193)
    elif r.prova((k0789, )):
        await r.sotto(s2195)


async def s2189(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2190, (k0819, ))


async def s2190(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 0 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2191(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 0 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2192, (k0786, ))


async def s2192(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 0 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2193(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 0 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2194, (k0819, ))


async def s2194(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 0 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2195(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 0 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2196, (k0819, ))


async def s2196(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 0 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2197(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0785, )):
        await r.sotto(s2198)
    elif r.prova((k0787, )):
        await r.sotto(s2200)
    elif r.prova((k0788, )):
        await r.sotto(s2202)
    elif r.prova((k0789, )):
        await r.sotto(s2204)


async def s2198(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 1 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2199, (k0786, ))


async def s2199(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 1 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2200(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 1 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2201, (k0786, ))


async def s2201(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 1 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2202(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 1 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2203, (k0819, ))


async def s2203(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 1 > 0 choose 2 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2204(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 1 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2205, (k0819, ))


async def s2205(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 1 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2206(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0785, )):
        await r.sotto(s2207)
    elif r.prova((k0787, )):
        await r.sotto(s2209)
    elif r.prova((k0788, )):
        await r.sotto(s2211)
    elif r.prova((k0789, )):
        await r.sotto(s2213)


async def s2207(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 2 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2208, (k0819, ))


async def s2208(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 2 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2209(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 2 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2210, (k0819, ))


async def s2210(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 2 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2211(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 2 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2212, (k0819, ))


async def s2212(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 2 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2213(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 2 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2214, (k0819, ))


async def s2214(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 2 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2215(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0785, )):
        await r.sotto(s2216)
    elif r.prova((k0787, )):
        await r.sotto(s2218)
    elif r.prova((k0788, )):
        await r.sotto(s2220)
    elif r.prova((k0789, )):
        await r.sotto(s2222)


async def s2216(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 3 > 0 choose 0
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2217, (k0819, ))


async def s2217(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 3 > 0 choose 0 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2218(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 3 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2219, (k0819, ))


async def s2219(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 3 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2220(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 3 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2221, (k0819, ))


async def s2221(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 3 > 0 choose 2 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2222(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 3 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2223, (k0819, ))


async def s2223(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 1 > 0 choose 1 > 0 choose 3 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2224(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 2
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0792, )):
        await r.sotto(s2225)
    elif r.prova((k0794, )):
        await r.sotto(s2234)
    elif r.prova((k0796, )):
        await r.sotto(s2243)
    elif r.prova((k0797, )):
        await r.sotto(s2252)


async def s2225(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 2 > 0 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0785, )):
        await r.sotto(s2226)
    elif r.prova((k0787, )):
        await r.sotto(s2228)
    elif r.prova((k0788, )):
        await r.sotto(s2230)
    elif r.prova((k0789, )):
        await r.sotto(s2232)


async def s2226(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 2 > 0 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2227, (k0819, ))


async def s2227(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 2 > 0 choose 0 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2228(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 2 > 0 choose 0 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2229, (k0786, ))


async def s2229(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 2 > 0 choose 0 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2230(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 2 > 0 choose 0 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2231, (k0819, ))


async def s2231(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 2 > 0 choose 0 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2232(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 2 > 0 choose 0 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2233, (k0819, ))


async def s2233(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 2 > 0 choose 0 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2234(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 2 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0785, )):
        await r.sotto(s2235)
    elif r.prova((k0787, )):
        await r.sotto(s2237)
    elif r.prova((k0788, )):
        await r.sotto(s2239)
    elif r.prova((k0789, )):
        await r.sotto(s2241)


async def s2235(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 2 > 0 choose 1 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2236, (k0786, ))


async def s2236(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 2 > 0 choose 1 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2237(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 2 > 0 choose 1 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    r.verifica()
    await r.ripeti_finche(s2238, (k0786, ))


async def s2238(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 2 > 0 choose 1 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2239(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 2 > 0 choose 1 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2240, (k0819, ))


async def s2240(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 2 > 0 choose 1 > 0 choose 2 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2241(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 2 > 0 choose 1 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2242, (k0819, ))


async def s2242(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 2 > 0 choose 1 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2243(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 2 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0785, )):
        await r.sotto(s2244)
    elif r.prova((k0787, )):
        await r.sotto(s2246)
    elif r.prova((k0788, )):
        await r.sotto(s2248)
    elif r.prova((k0789, )):
        await r.sotto(s2250)


async def s2244(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 2 > 0 choose 2 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2245, (k0819, ))


async def s2245(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 2 > 0 choose 2 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2246(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 2 > 0 choose 2 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2247, (k0819, ))


async def s2247(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 2 > 0 choose 2 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2248(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 2 > 0 choose 2 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s2249, (k0819, ))


async def s2249(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 2 > 0 choose 2 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2250(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 2 > 0 choose 2 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2251, (k0819, ))


async def s2251(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 2 > 0 choose 2 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2252(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 2 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0785, )):
        await r.sotto(s2253)
    elif r.prova((k0787, )):
        await r.sotto(s2255)
    elif r.prova((k0788, )):
        await r.sotto(s2257)
    elif r.prova((k0789, )):
        await r.sotto(s2259)


async def s2253(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 2 > 0 choose 3 > 0 choose 0
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2254, (k0819, ))


async def s2254(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 2 > 0 choose 3 > 0 choose 0 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2255(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 2 > 0 choose 3 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2256, (k0819, ))


async def s2256(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 2 > 0 choose 3 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2257(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 2 > 0 choose 3 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2258, (k0819, ))


async def s2258(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 2 > 0 choose 3 > 0 choose 2 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2259(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 2 > 0 choose 3 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s2260, (k0819, ))


async def s2260(r):
    # script vmc_master_calendario_fascia_2_on > 5 choose 7 > 1 choose 2 > 0 choose 3 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s2261(r):
    # script vmc_master_calendario_fascia_2_on > 6 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_comando_non_eseguito')]})


async def s2262(r):
    # script vmc_master_audio_status_velocita
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0849, )):
        await r.sotto(s2263)


async def s2263(r):
    # script vmc_master_audio_status_velocita > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('media_player.volume_set', {'volume_level': Modello(M.m1054)}, {'entity_id': Modello(M.m0999)})
    await r.servizio('tts.google_translate_say', {'message': Modello(M.m1055), 'language': 'it'}, {'entity_id': Modello(M.m0999)})
    await r.pausa(timedelta(days=0, seconds=10, microseconds=0))


async def s2264(r):
    # script vmc_master_audio_allerta_congelamento
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0850, )):
        await r.sotto(s2265)


async def s2265(r):
    # script vmc_master_audio_allerta_congelamento > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('media_player.volume_set', {'volume_level': Modello(M.m1054)}, {'entity_id': Modello(M.m0999)})
    await r.servizio('tts.google_translate_say', {'message': Modello(M.m1057), 'language': 'it'}, {'entity_id': Modello(M.m0999)})
    await r.pausa(timedelta(days=0, seconds=10, microseconds=0))


async def s2266(r):
    # script vmc_master_audio_nessuna_allerta_congelamento
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0851, )):
        await r.sotto(s2267)


async def s2267(r):
    # script vmc_master_audio_nessuna_allerta_congelamento > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('media_player.volume_set', {'volume_level': Modello(M.m1054)}, {'entity_id': Modello(M.m0999)})
    await r.servizio('tts.google_translate_say', {'message': Modello(M.m1059), 'language': 'it'}, {'entity_id': Modello(M.m0999)})
    await r.pausa(timedelta(days=0, seconds=10, microseconds=0))


async def s2268(r):
    # script vmc_master_audio_allerta_diff_temp
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0852, )):
        await r.sotto(s2269)


async def s2269(r):
    # script vmc_master_audio_allerta_diff_temp > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('media_player.volume_set', {'volume_level': Modello(M.m1054)}, {'entity_id': Modello(M.m0999)})
    await r.servizio('tts.google_translate_say', {'message': Modello(M.m1061), 'language': 'it'}, {'entity_id': Modello(M.m0999)})
    await r.pausa(timedelta(days=0, seconds=10, microseconds=0))


async def s2270(r):
    # script vmc_master_audio_nessuna_allerta_diff_temp
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0853, )):
        await r.sotto(s2271)


async def s2271(r):
    # script vmc_master_audio_nessuna_allerta_diff_temp > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('media_player.volume_set', {'volume_level': Modello(M.m1054)}, {'entity_id': Modello(M.m0999)})
    await r.servizio('tts.google_translate_say', {'message': Modello(M.m1063), 'language': 'it'}, {'entity_id': Modello(M.m0999)})
    await r.pausa(timedelta(days=0, seconds=10, microseconds=0))


async def s2272(r):
    # script vmc_master_audio_allerta_co2
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0854, )):
        await r.sotto(s2273)


async def s2273(r):
    # script vmc_master_audio_allerta_co2 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('media_player.volume_set', {'volume_level': Modello(M.m1054)}, {'entity_id': Modello(M.m0999)})
    await r.servizio('tts.google_translate_say', {'message': Modello(M.m1065), 'language': 'it'}, {'entity_id': Modello(M.m0999)})
    await r.pausa(timedelta(days=0, seconds=10, microseconds=0))


async def s2274(r):
    # script vmc_master_audio_nessuna_allerta_co2
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0854, )):
        await r.sotto(s2275)


async def s2275(r):
    # script vmc_master_audio_nessuna_allerta_co2 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('media_player.volume_set', {'volume_level': Modello(M.m1054)}, {'entity_id': Modello(M.m0999)})
    await r.servizio('tts.google_translate_say', {'message': Modello(M.m1067), 'language': 'it'}, {'entity_id': Modello(M.m0999)})
    await r.pausa(timedelta(days=0, seconds=10, microseconds=0))


async def s2276(r):
    # script vmc_master_audio_allerta_voc
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0855, )):
        await r.sotto(s2277)


async def s2277(r):
    # script vmc_master_audio_allerta_voc > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('media_player.volume_set', {'volume_level': Modello(M.m1054)}, {'entity_id': Modello(M.m0999)})
    await r.servizio('tts.google_translate_say', {'message': Modello(M.m1068), 'language': 'it'}, {'entity_id': Modello(M.m0999)})
    await r.pausa(timedelta(days=0, seconds=10, microseconds=0))


async def s2278(r):
    # script vmc_master_audio_nessuna_allerta_voc
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0855, )):
        await r.sotto(s2279)


async def s2279(r):
    # script vmc_master_audio_nessuna_allerta_voc > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('media_player.volume_set', {'volume_level': Modello(M.m1054)}, {'entity_id': Modello(M.m0999)})
    await r.servizio('tts.google_translate_say', {'message': Modello(M.m1070), 'language': 'it'}, {'entity_id': Modello(M.m0999)})
    await r.pausa(timedelta(days=0, seconds=10, microseconds=0))


async def s2280(r):
    # script vmc_master_audio_allerta_pdr
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0856, )):
        await r.sotto(s2281)


async def s2281(r):
    # script vmc_master_audio_allerta_pdr > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('media_player.volume_set', {'volume_level': Modello(M.m1054)}, {'entity_id': Modello(M.m0999)})
    await r.servizio('tts.google_translate_say', {'message': Modello(M.m1071), 'language': 'it'}, {'entity_id': Modello(M.m0999)})
    await r.pausa(timedelta(days=0, seconds=10, microseconds=0))


async def s2282(r):
    # script vmc_master_audio_nessuna_allerta_pdr
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0856, )):
        await r.sotto(s2283)


async def s2283(r):
    # script vmc_master_audio_nessuna_allerta_pdr > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('media_player.volume_set', {'volume_level': Modello(M.m1054)}, {'entity_id': Modello(M.m0999)})
    await r.servizio('tts.google_translate_say', {'message': Modello(M.m1073), 'language': 'it'}, {'entity_id': Modello(M.m0999)})
    await r.pausa(timedelta(days=0, seconds=10, microseconds=0))


async def s2284(r):
    # script vmc_master_audio_free_heating_o_free_cooling
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0857, )):
        await r.sotto(s2285)


async def s2285(r):
    # script vmc_master_audio_free_heating_o_free_cooling > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('media_player.volume_set', {'volume_level': Modello(M.m1054)}, {'entity_id': Modello(M.m0999)})
    await r.servizio('tts.google_translate_say', {'message': Modello(M.m1074), 'language': 'it'}, {'entity_id': Modello(M.m0999)})
    await r.pausa(timedelta(days=0, seconds=10, microseconds=0))


async def s2286(r):
    # script vmc_master_audio_allerta_umidita_interna
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0858, )):
        await r.sotto(s2287)


async def s2287(r):
    # script vmc_master_audio_allerta_umidita_interna > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('media_player.volume_set', {'volume_level': Modello(M.m1054)}, {'entity_id': Modello(M.m0999)})
    await r.servizio('tts.google_translate_say', {'message': Modello(M.m1076), 'language': 'it'}, {'entity_id': Modello(M.m0999)})
    await r.pausa(timedelta(days=0, seconds=20, microseconds=0))


async def s2288(r):
    # script vmc_master_audio_nessuna_allerta_umidita_interna
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0858, )):
        await r.sotto(s2289)


async def s2289(r):
    # script vmc_master_audio_nessuna_allerta_umidita_interna > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('media_player.volume_set', {'volume_level': Modello(M.m1054)}, {'entity_id': Modello(M.m0999)})
    await r.servizio('tts.google_translate_say', {'message': Modello(M.m1078), 'language': 'it'}, {'entity_id': Modello(M.m0999)})
    await r.pausa(timedelta(days=0, seconds=10, microseconds=0))


async def s2290(r):
    # script vmc_master_audio_allerta_black_out
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0859, )):
        await r.sotto(s2291)


async def s2291(r):
    # script vmc_master_audio_allerta_black_out > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('media_player.volume_set', {'volume_level': Modello(M.m1054)}, {'entity_id': Modello(M.m0999)})
    await r.servizio('tts.google_translate_say', {'message': Modello(M.m1079), 'language': 'it'}, {'entity_id': Modello(M.m0999)})
    await r.pausa(timedelta(days=0, seconds=10, microseconds=0))


async def s2292(r):
    # script vmc_master_audio_nessuna_allerta_black_out
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0860, )):
        await r.sotto(s2293)


async def s2293(r):
    # script vmc_master_audio_nessuna_allerta_black_out > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('media_player.volume_set', {'volume_level': Modello(M.m1054)}, {'entity_id': Modello(M.m0999)})
    await r.servizio('tts.google_translate_say', {'message': Modello(M.m1081), 'language': 'it'}, {'entity_id': Modello(M.m0999)})
    await r.pausa(timedelta(days=0, seconds=10, microseconds=0))


async def s2294(r):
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
