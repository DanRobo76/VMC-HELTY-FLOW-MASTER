"""Automazioni e script del package, tradotti in Python (parte 11 di 11).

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
    k0951, k0952, k0953, k0954, k0955, k0956, k0957, k0958, k0959, k0960,
)


async def s2933(r):
    # script vmc_master_audio_nessuna_allerta_congelamento
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0951, )):
        await r.sotto(s2934)


async def s2934(r):
    # script vmc_master_audio_nessuna_allerta_congelamento > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('media_player.volume_set', {'volume_level': Modello(M.m1304)}, {'entity_id': Modello(M.m1245)})
    await r.servizio('tts.google_translate_say', {'message': Modello(M.m1309), 'language': 'it'}, {'entity_id': Modello(M.m1245)})
    await r.pausa(timedelta(days=0, seconds=10, microseconds=0))


async def s2935(r):
    # script vmc_master_audio_allerta_diff_temp
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0952, )):
        await r.sotto(s2936)


async def s2936(r):
    # script vmc_master_audio_allerta_diff_temp > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('media_player.volume_set', {'volume_level': Modello(M.m1304)}, {'entity_id': Modello(M.m1245)})
    await r.servizio('tts.google_translate_say', {'message': Modello(M.m1311), 'language': 'it'}, {'entity_id': Modello(M.m1245)})
    await r.pausa(timedelta(days=0, seconds=10, microseconds=0))


async def s2937(r):
    # script vmc_master_audio_nessuna_allerta_diff_temp
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0953, )):
        await r.sotto(s2938)


async def s2938(r):
    # script vmc_master_audio_nessuna_allerta_diff_temp > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('media_player.volume_set', {'volume_level': Modello(M.m1304)}, {'entity_id': Modello(M.m1245)})
    await r.servizio('tts.google_translate_say', {'message': Modello(M.m1313), 'language': 'it'}, {'entity_id': Modello(M.m1245)})
    await r.pausa(timedelta(days=0, seconds=10, microseconds=0))


async def s2939(r):
    # script vmc_master_audio_allerta_co2
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0954, )):
        await r.sotto(s2940)


async def s2940(r):
    # script vmc_master_audio_allerta_co2 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('media_player.volume_set', {'volume_level': Modello(M.m1304)}, {'entity_id': Modello(M.m1245)})
    await r.servizio('tts.google_translate_say', {'message': Modello(M.m1315), 'language': 'it'}, {'entity_id': Modello(M.m1245)})
    await r.pausa(timedelta(days=0, seconds=10, microseconds=0))


async def s2941(r):
    # script vmc_master_audio_nessuna_allerta_co2
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0954, )):
        await r.sotto(s2942)


async def s2942(r):
    # script vmc_master_audio_nessuna_allerta_co2 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('media_player.volume_set', {'volume_level': Modello(M.m1304)}, {'entity_id': Modello(M.m1245)})
    await r.servizio('tts.google_translate_say', {'message': Modello(M.m1317), 'language': 'it'}, {'entity_id': Modello(M.m1245)})
    await r.pausa(timedelta(days=0, seconds=10, microseconds=0))


async def s2943(r):
    # script vmc_master_audio_allerta_voc
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0955, )):
        await r.sotto(s2944)


async def s2944(r):
    # script vmc_master_audio_allerta_voc > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('media_player.volume_set', {'volume_level': Modello(M.m1304)}, {'entity_id': Modello(M.m1245)})
    await r.servizio('tts.google_translate_say', {'message': Modello(M.m1318), 'language': 'it'}, {'entity_id': Modello(M.m1245)})
    await r.pausa(timedelta(days=0, seconds=10, microseconds=0))


async def s2945(r):
    # script vmc_master_audio_nessuna_allerta_voc
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0955, )):
        await r.sotto(s2946)


async def s2946(r):
    # script vmc_master_audio_nessuna_allerta_voc > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('media_player.volume_set', {'volume_level': Modello(M.m1304)}, {'entity_id': Modello(M.m1245)})
    await r.servizio('tts.google_translate_say', {'message': Modello(M.m1320), 'language': 'it'}, {'entity_id': Modello(M.m1245)})
    await r.pausa(timedelta(days=0, seconds=10, microseconds=0))


async def s2947(r):
    # script vmc_master_audio_allerta_pdr
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0956, )):
        await r.sotto(s2948)


async def s2948(r):
    # script vmc_master_audio_allerta_pdr > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('media_player.volume_set', {'volume_level': Modello(M.m1304)}, {'entity_id': Modello(M.m1245)})
    await r.servizio('tts.google_translate_say', {'message': Modello(M.m1321), 'language': 'it'}, {'entity_id': Modello(M.m1245)})
    await r.pausa(timedelta(days=0, seconds=10, microseconds=0))


async def s2949(r):
    # script vmc_master_audio_nessuna_allerta_pdr
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0956, )):
        await r.sotto(s2950)


async def s2950(r):
    # script vmc_master_audio_nessuna_allerta_pdr > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('media_player.volume_set', {'volume_level': Modello(M.m1304)}, {'entity_id': Modello(M.m1245)})
    await r.servizio('tts.google_translate_say', {'message': Modello(M.m1323), 'language': 'it'}, {'entity_id': Modello(M.m1245)})
    await r.pausa(timedelta(days=0, seconds=10, microseconds=0))


async def s2951(r):
    # script vmc_master_audio_free_heating_o_free_cooling
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0957, )):
        await r.sotto(s2952)


async def s2952(r):
    # script vmc_master_audio_free_heating_o_free_cooling > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('media_player.volume_set', {'volume_level': Modello(M.m1304)}, {'entity_id': Modello(M.m1245)})
    await r.servizio('tts.google_translate_say', {'message': Modello(M.m1324), 'language': 'it'}, {'entity_id': Modello(M.m1245)})
    await r.pausa(timedelta(days=0, seconds=10, microseconds=0))


async def s2953(r):
    # script vmc_master_audio_allerta_umidita_interna
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0958, )):
        await r.sotto(s2954)


async def s2954(r):
    # script vmc_master_audio_allerta_umidita_interna > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('media_player.volume_set', {'volume_level': Modello(M.m1304)}, {'entity_id': Modello(M.m1245)})
    await r.servizio('tts.google_translate_say', {'message': Modello(M.m1326), 'language': 'it'}, {'entity_id': Modello(M.m1245)})
    await r.pausa(timedelta(days=0, seconds=20, microseconds=0))


async def s2955(r):
    # script vmc_master_audio_nessuna_allerta_umidita_interna
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0958, )):
        await r.sotto(s2956)


async def s2956(r):
    # script vmc_master_audio_nessuna_allerta_umidita_interna > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('media_player.volume_set', {'volume_level': Modello(M.m1304)}, {'entity_id': Modello(M.m1245)})
    await r.servizio('tts.google_translate_say', {'message': Modello(M.m1328), 'language': 'it'}, {'entity_id': Modello(M.m1245)})
    await r.pausa(timedelta(days=0, seconds=10, microseconds=0))


async def s2957(r):
    # script vmc_master_audio_allerta_black_out
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0959, )):
        await r.sotto(s2958)


async def s2958(r):
    # script vmc_master_audio_allerta_black_out > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('media_player.volume_set', {'volume_level': Modello(M.m1304)}, {'entity_id': Modello(M.m1245)})
    await r.servizio('tts.google_translate_say', {'message': Modello(M.m1329), 'language': 'it'}, {'entity_id': Modello(M.m1245)})
    await r.pausa(timedelta(days=0, seconds=10, microseconds=0))


async def s2959(r):
    # script vmc_master_audio_nessuna_allerta_black_out
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0960, )):
        await r.sotto(s2960)


async def s2960(r):
    # script vmc_master_audio_nessuna_allerta_black_out > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('media_player.volume_set', {'volume_level': Modello(M.m1304)}, {'entity_id': Modello(M.m1245)})
    await r.servizio('tts.google_translate_say', {'message': Modello(M.m1331), 'language': 'it'}, {'entity_id': Modello(M.m1245)})
    await r.pausa(timedelta(days=0, seconds=10, microseconds=0))


async def s2961(r):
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
