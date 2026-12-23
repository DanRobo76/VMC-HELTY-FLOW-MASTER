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
    k0081, k0199, k0200, k0206, k0207, k0209, k0210, k0212, k0213, k0215,
    k0216, k0220, k0221, k0226, k0227, k0232, k0233, k0234, k0240, k0244,
    k0247, k0250, k0253, k0258, k0264, k0277, k0347, k0350, k0352, k0354,
    k0356, k0358, k0362, k0589, k0591, k0593, k0594, k0620, k0621, k0622,
    k0623, k0624, k0625, k0626, k0627, k0628, k0629, k0630, k0631, k0632,
    k0633, k0634, k0635, k0636, k0637, k0638, k0639, k0641, k0642, k0644,
    k0645, k0648, k0649, k0651, k0652, k0697, k0698, k0699, k0700, k0701,
    k0702, k0703, k0704, k0705, k0706, k0707, k0708, k0709, k0710, k0711,
    k0712, k0713, k0714, k0715, k0716, k0717, k0718, k0719, k0720, k0721,
    k0722, k0724, k0727, k0728, k0729, k0730, k0731, k0732, k0733, k0734,
    k0735, k0736, k0737, k0738, k0739, k0740, k0741, k0742, k0743, k0744,
    k0745, k0746, k0747, k0748, k0749, k0750, k0751, k0754, k0755, k0756,
    k0757, k0758, k0759, k0760, k0762, k0763, k0764, k0765, k0766,
)
from .motore_07 import (
    s1497, s1499,
)


async def s1212(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 7 > 2 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')]})


async def s1213(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 7 > 2 choose 0 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})


async def s1214(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 7 > 2 choose 0 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})


async def s1215(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 7 > 2 choose 0 > 0 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')


async def s1216(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 7 > 2 choose 1
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0589, )):
        await r.sotto(s1217)
    elif r.prova((k0591, )):
        await r.sotto(s1218)
    elif r.prova((k0593, )):
        await r.sotto(s1219)
    elif r.prova((k0594, )):
        await r.sotto(s1220)


async def s1217(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 7 > 2 choose 1 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio')]})


async def s1218(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 7 > 2 choose 1 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})


async def s1219(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 7 > 2 choose 1 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')


async def s1220(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 7 > 2 choose 1 > 0 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Spie Inquinanti OFF')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias='Spie PdR OFF')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio')]})


async def s1221(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 7 > 4 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0448), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s1222)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0455), 'milliseconds': 0})


async def s1222(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 7 > 4 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1223(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 7 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0536)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s1224(r):
    # automazione Automazione VMC Master > 10 choose 145 > 4 choose 7 > 5 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1225(r):
    # automazione Automazione VMC Master > 10 choose 146
    c, V = r.c, r.V
    r.variabili({'fasce_dentro_l_allerta': Modello(M.m0903)}, alias="Fasce del Calendario iniziate e finite durante il Congelamento (la Fascia non parte durante l'allerta, quindi la sua Spia è rimasta spenta): di oggi e, con l'allerta iniziata prima della mezzanotte, anche dei giorni prima (fino a 7 giorni, con gli orari validi del giorno: le Fasce non attraversano la mezzanotte), salvo con una Fascia di oggi in corso (decide la Fascia in corso)")
    r.verifica()
    if r.prova((k0620, )):
        await r.sotto(s1226)
    r.verifica()
    if r.prova((k0621, )):
        await r.sotto(s1227)
    else:
        await r.sotto(s1228)
    r.variabili({'scelta_fine_congelamento': Modello(M.m0907)}, alias="Ultima Scelta di Velocità dell'Utente registrata dopo l'inizio del Congelamento e diversa dalla velocità memorizzata; oppure il tasto della finestra Telecomando premuto nei 12 secondi prima dell'inizio del Congelamento, diverso dalla velocità memorizzata all'inizio, senza nessuna lettura della velocità fra il tasto e l'inizio (la VMC lo ha eseguito poco prima del comando del Congelamento, o durante, senza che Home Assistant lo leggesse prima del comando: è la velocità in uso, che Home Assistant vede subito; una lettura nello stesso istante dell'inizio non conta, l'inizio non l'ha vista), anche la Velocità 0 (a fine allerta la VMC resta ferma) se non premuta nello stesso decimo di secondo dell'inizio (nello stesso istante vale come scelta durante l'allerta, che con la Velocità 0 non cambia nulla) [Foglio Logiche C6 «A FINE ALLERTA: RIPRISTINO DELLA VELOCITA' IN USO», A27 N.B. «UNA VELOCITA' SCELTA NEGLI ULTIMI SECONDI DI UN'ATTESA VALE ANCHE SE NON E' ANCORA STATA LETTA»; punto 7 del giro 2, proposta A: il tasto premuto prima del Congelamento è la velocità in uso anche se è la Velocità 0 e la VMC lo esegue durante l'allerta]")
    r.verifica()
    if r.prova((k0623, )):
        await r.sotto(s1230)
    r.verifica()
    if r.prova((k0625, )):
        await r.sotto(s1231)
    elif r.prova((k0627, )):
        await r.sotto(s1238)
    elif r.prova((k0629, )):
        await r.sotto(s1246)
    elif r.prova((k0631, )):
        await r.sotto(s1254)
    elif r.prova((k0633, )):
        await r.sotto(s1262)
    elif r.prova((k0635, )):
        await r.sotto(s1270)
    elif r.prova((k0637, )):
        await r.sotto(s1278)
    elif r.prova((k0639, )):
        await r.sotto(s1286)


async def s1226(r):
    # automazione Automazione VMC Master > 10 choose 146 > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': Modello(M.m0904)})


async def s1227(r):
    # automazione Automazione VMC Master > 10 choose 146 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_comando_non_eseguito')]}, alias='Spia Comando non eseguito del Calendario OFF: il comando lo rifà il Calendario (la fascia finita o iniziata comanda da sé la VMC)')
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_congelamento_verifica_soglia_valore_spia'), c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')]})
    r.verifica()
    raise Ferma('Ripresa lasciata al Calendario')


async def s1228(r):
    # automazione Automazione VMC Master > 10 choose 146 > 2 else
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0622, )):
        await r.sotto(s1229)


async def s1229(r):
    # automazione Automazione VMC Master > 10 choose 146 > 2 else > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_comando_non_eseguito')]})
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_comando_non_eseguito')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_congelamento_verifica_soglia_valore_spia'), c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')]})
    r.verifica()
    raise Ferma('Ripresa lasciata al Calendario (comando del Calendario in sospeso)')


async def s1230(r):
    # automazione Automazione VMC Master > 10 choose 146 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': Modello(M.m0908)})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': Modello(M.m0909)})


async def s1231(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 0
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s1232, (k0624, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1233, (k0232, ))
    r.verifica()
    if r.prova((k0233, )):
        await r.sotto(s1235)
    else:
        await r.sotto(s1236)
    r.verifica()
    if r.prova((k0234, )):
        await r.sotto(s1237)


async def s1232(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 0 > 0 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_congelamento_verifica_soglia_valore_spia'), c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')]})


async def s1233(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 0 > 2 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0448), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s1234)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0455), 'milliseconds': 0})


async def s1234(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 0 > 2 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1235(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 0 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0536)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s1236(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 0 > 3 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1237(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 0 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s1238(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 1
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0626, )):
        await r.sotto(s1239)
    r.verifica()
    await r.ripeti_finche(s1240, (k0624, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1241, (k0199, ))
    r.verifica()
    if r.prova((k0200, )):
        await r.sotto(s1243)
    else:
        await r.sotto(s1244)
    r.verifica()
    if r.prova((k0240, )):
        await r.sotto(s1245)


async def s1239(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 1 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})


async def s1240(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 1 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_congelamento_verifica_soglia_valore_spia'), c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')]})


async def s1241(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 1 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0448), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s1242)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0455), 'milliseconds': 0})


async def s1242(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 1 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1243(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 1 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0564)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s1244(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 1 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1245(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 1 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s1246(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 2
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0628, )):
        await r.sotto(s1247)
    r.verifica()
    await r.ripeti_finche(s1248, (k0624, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1249, (k0206, ))
    r.verifica()
    if r.prova((k0207, )):
        await r.sotto(s1251)
    else:
        await r.sotto(s1252)
    r.verifica()
    if r.prova((k0244, )):
        await r.sotto(s1253)


async def s1247(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 2 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})


async def s1248(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 2 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_congelamento_verifica_soglia_valore_spia'), c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')]})


async def s1249(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 2 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0448), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s1250)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0455), 'milliseconds': 0})


async def s1250(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 2 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1251(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 2 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0571)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s1252(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 2 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1253(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 2 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_2')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s1254(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 3
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0630, )):
        await r.sotto(s1255)
    r.verifica()
    await r.ripeti_finche(s1256, (k0624, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1257, (k0209, ))
    r.verifica()
    if r.prova((k0210, )):
        await r.sotto(s1259)
    else:
        await r.sotto(s1260)
    r.verifica()
    if r.prova((k0247, )):
        await r.sotto(s1261)


async def s1255(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 3 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})


async def s1256(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 3 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_congelamento_verifica_soglia_valore_spia'), c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')]})


async def s1257(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 3 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0448), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s1258)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0455), 'milliseconds': 0})


async def s1258(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 3 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1259(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 3 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0574)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s1260(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 3 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1261(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 3 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_3')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s1262(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 4
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0632, )):
        await r.sotto(s1263)
    r.verifica()
    await r.ripeti_finche(s1264, (k0624, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1265, (k0212, ))
    r.verifica()
    if r.prova((k0213, )):
        await r.sotto(s1267)
    else:
        await r.sotto(s1268)
    r.verifica()
    if r.prova((k0250, )):
        await r.sotto(s1269)


async def s1263(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 4 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})


async def s1264(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 4 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_congelamento_verifica_soglia_valore_spia'), c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')]})


async def s1265(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 4 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0448), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s1266)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0455), 'milliseconds': 0})


async def s1266(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 4 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1267(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 4 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0577)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s1268(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 4 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1269(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 4 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_4')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s1270(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 5
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0634, )):
        await r.sotto(s1271)
    r.verifica()
    await r.ripeti_finche(s1272, (k0624, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1273, (k0226, ))
    r.verifica()
    if r.prova((k0227, )):
        await r.sotto(s1275)
    else:
        await r.sotto(s1276)
    r.verifica()
    if r.prova((k0264, )):
        await r.sotto(s1277)


async def s1271(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 5 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})


async def s1272(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 5 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_congelamento_verifica_soglia_valore_spia'), c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')]})


async def s1273(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 5 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0448), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s1274)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0455), 'milliseconds': 0})


async def s1274(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 5 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1275(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 5 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0591)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s1276(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 5 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1277(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 5 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s1278(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 6
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0636, )):
        await r.sotto(s1279)
    r.verifica()
    await r.ripeti_finche(s1280, (k0624, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1281, (k0215, ))
    r.verifica()
    if r.prova((k0216, )):
        await r.sotto(s1283)
    else:
        await r.sotto(s1284)
    r.verifica()
    if r.prova((k0253, )):
        await r.sotto(s1285)


async def s1279(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 6 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})


async def s1280(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 6 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_congelamento_verifica_soglia_valore_spia'), c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')]})


async def s1281(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 6 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0448), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s1282)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0455), 'milliseconds': 0})


async def s1282(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 6 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1283(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 6 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0580)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s1284(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 6 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1285(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 6 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_notturna')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s1286(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 7
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0638, )):
        await r.sotto(s1287)
    r.verifica()
    await r.ripeti_finche(s1288, (k0624, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1289, (k0220, ))
    r.verifica()
    if r.prova((k0221, )):
        await r.sotto(s1291)
    else:
        await r.sotto(s1292)
    r.verifica()
    if r.prova((k0277, )):
        await r.sotto(s1293)


async def s1287(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 7 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})


async def s1288(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 7 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_congelamento_verifica_soglia_valore_spia'), c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')]})


async def s1289(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 7 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0448), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s1290)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0455), 'milliseconds': 0})


async def s1290(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 7 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1291(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 7 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0585)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s1292(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 7 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1293(r):
    # automazione Automazione VMC Master > 10 choose 146 > 5 choose 7 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')]})


async def s1294(r):
    # automazione Automazione VMC Master > 10 choose 147
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0641, )):
        await r.sotto(s1295)
    elif r.prova((k0642, )):
        await r.sotto(s1296)


async def s1295(r):
    # automazione Automazione VMC Master > 10 choose 147 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s1296(r):
    # automazione Automazione VMC Master > 10 choose 147 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s1297(r):
    # automazione Automazione VMC Master > 10 choose 148
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, la velocità dell'allerta, che non cambia nulla, e la VMC deve arrivarci anche se una scelta dall'App Air Guard o dal telecomando della VMC fatta subito dopo la riporta, prima di una lettura, alla velocità letta prima) [Foglio Logiche F6, A27]")
    r.verifica()
    await r.ripeti_finche(s1298, (k0644, ))
    r.verifica()
    if r.prova((k0645, )):
        await r.sotto(s1300)
    else:
        await r.sotto(s1301)


async def s1298(r):
    # automazione Automazione VMC Master > 10 choose 148 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0448), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s1299)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0455), 'milliseconds': 0})


async def s1299(r):
    # automazione Automazione VMC Master > 10 choose 148 > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1300(r):
    # automazione Automazione VMC Master > 10 choose 148 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0536)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s1301(r):
    # automazione Automazione VMC Master > 10 choose 148 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1302(r):
    # automazione Automazione VMC Master > 10 choose 149
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, la velocità dell'allerta, che non cambia nulla, e la VMC deve arrivarci anche se una scelta dall'App Air Guard o dal telecomando della VMC fatta subito dopo la riporta, prima di una lettura, alla velocità letta prima) [Foglio Logiche F6, A27]")
    r.verifica()
    await r.ripeti_finche(s1303, (k0644, ))
    r.verifica()
    if r.prova((k0645, )):
        await r.sotto(s1305)
    else:
        await r.sotto(s1306)


async def s1303(r):
    # automazione Automazione VMC Master > 10 choose 149 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0448), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s1304)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0455), 'milliseconds': 0})


async def s1304(r):
    # automazione Automazione VMC Master > 10 choose 149 > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1305(r):
    # automazione Automazione VMC Master > 10 choose 149 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0536)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s1306(r):
    # automazione Automazione VMC Master > 10 choose 149 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1307(r):
    # automazione Automazione VMC Master > 10 choose 150
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0648, )):
        await r.sotto(s1308)
    elif r.prova((k0649, )):
        await r.sotto(s1313)


async def s1308(r):
    # automazione Automazione VMC Master > 10 choose 150 > 0 choose 0
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1309, (k0199, ))
    r.verifica()
    if r.prova((k0200, )):
        await r.sotto(s1311)
    else:
        await r.sotto(s1312)


async def s1309(r):
    # automazione Automazione VMC Master > 10 choose 150 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0448), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]}, alias="PdR con memoria Free, Free sfavorevole e attesa Free spenta -> riaccende l'attesa Free (come le opzioni 139/140) e memoria Inquinanti 1 senza «partiti da 0», come il ramo gemello c1 (correzione O6)")
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s1310)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0455), 'milliseconds': 0})


async def s1310(r):
    # automazione Automazione VMC Master > 10 choose 150 > 0 choose 0 > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1311(r):
    # automazione Automazione VMC Master > 10 choose 150 > 0 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0564)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s1312(r):
    # automazione Automazione VMC Master > 10 choose 150 > 0 choose 0 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1313(r):
    # automazione Automazione VMC Master > 10 choose 150 > 0 choose 1
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1314, (k0199, ))
    r.verifica()
    if r.prova((k0200, )):
        await r.sotto(s1316)
    else:
        await r.sotto(s1317)


async def s1314(r):
    # automazione Automazione VMC Master > 10 choose 150 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0448), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s1315)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0455), 'milliseconds': 0})


async def s1315(r):
    # automazione Automazione VMC Master > 10 choose 150 > 0 choose 1 > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1316(r):
    # automazione Automazione VMC Master > 10 choose 150 > 0 choose 1 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0564)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s1317(r):
    # automazione Automazione VMC Master > 10 choose 150 > 0 choose 1 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1318(r):
    # automazione Automazione VMC Master > 10 choose 151
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0651, )):
        await r.sotto(s1319)
    elif r.prova((k0652, )):
        await r.sotto(s1324)


async def s1319(r):
    # automazione Automazione VMC Master > 10 choose 151 > 0 choose 0
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1320, (k0199, ))
    r.verifica()
    if r.prova((k0200, )):
        await r.sotto(s1322)
    else:
        await r.sotto(s1323)


async def s1320(r):
    # automazione Automazione VMC Master > 10 choose 151 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0448), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s1321)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0455), 'milliseconds': 0})


async def s1321(r):
    # automazione Automazione VMC Master > 10 choose 151 > 0 choose 0 > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1322(r):
    # automazione Automazione VMC Master > 10 choose 151 > 0 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0564)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s1323(r):
    # automazione Automazione VMC Master > 10 choose 151 > 0 choose 0 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1324(r):
    # automazione Automazione VMC Master > 10 choose 151 > 0 choose 1
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1325, (k0199, ))
    r.verifica()
    if r.prova((k0200, )):
        await r.sotto(s1327)
    else:
        await r.sotto(s1328)


async def s1325(r):
    # automazione Automazione VMC Master > 10 choose 151 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0448), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')]}, alias="PdR con memoria Free, Free sfavorevole e attesa Free spenta -> riaccende l'attesa Free (come le opzioni 139/140) e memoria Inquinanti 1 senza «partiti da 0», come il ramo gemello c0 (correzione O6)")
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s1326)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0455), 'milliseconds': 0})


async def s1326(r):
    # automazione Automazione VMC Master > 10 choose 151 > 0 choose 1 > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1327(r):
    # automazione Automazione VMC Master > 10 choose 151 > 0 choose 1 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0564)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s1328(r):
    # automazione Automazione VMC Master > 10 choose 151 > 0 choose 1 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1329(r):
    # automazione Automazione VMC Master > 10 choose 152
    c, V = r.c, r.V
    await r.servizio('script.turn_on', {}, {'entity_id': [c.N('script.vmc_master_aggiorna_elenco_entita_temperatura_esterna'), c.N('script.vmc_master_aggiorna_elenco_entita_temperatura_interna'), c.N('script.vmc_master_aggiorna_elenco_entita_umidita_esterna'), c.N('script.vmc_master_aggiorna_elenco_entita_umidita_interna'), c.N('script.vmc_master_aggiorna_elenco_entita_co2_interna'), c.N('script.vmc_master_aggiorna_elenco_entita_notifica_dispositivo'), c.N('script.vmc_master_aggiorna_elenco_entita_media_player')]})


async def s1330(r):
    # automazione Automazione VMC Master > 10 choose 153
    c, V = r.c, r.V
    await r.servizio('script.turn_on', {'variables': {'senza_avvisi': Modello(M.m0935)}}, {'entity_id': [c.N('script.vmc_master_aggiorna_elenco_entita_temperatura_esterna')]}, alias="Riesegue lo script; senza avvisi se l'elenco l'ha cambiato la corsa dello script partita aprendo la finestra Opzioni (opzioni cambiate, con il contesto di una delle ultime 9 corse della finestra, memorizzato prima di lanciare gli script): così anche il rilancio resta senza avvisi, e avvisa quando l'elenco l'ha cambiato un'altra corsa (per esempio Invio Notifica acceso dal Profilo Inizializzazione) [10.3.7]")


async def s1331(r):
    # automazione Automazione VMC Master > 10 choose 154
    c, V = r.c, r.V
    await r.servizio('script.turn_on', {'variables': {'senza_avvisi': Modello(M.m0935)}}, {'entity_id': [c.N('script.vmc_master_aggiorna_elenco_entita_temperatura_interna')]}, alias="Riesegue lo script; senza avvisi se l'elenco l'ha cambiato la corsa dello script partita aprendo la finestra Opzioni (opzioni cambiate, con il contesto di una delle ultime 9 corse della finestra, memorizzato prima di lanciare gli script): così anche il rilancio resta senza avvisi, e avvisa quando l'elenco l'ha cambiato un'altra corsa (per esempio Invio Notifica acceso dal Profilo Inizializzazione) [10.3.7]")


async def s1332(r):
    # automazione Automazione VMC Master > 10 choose 155
    c, V = r.c, r.V
    await r.servizio('script.turn_on', {'variables': {'senza_avvisi': Modello(M.m0935)}}, {'entity_id': [c.N('script.vmc_master_aggiorna_elenco_entita_umidita_esterna')]}, alias="Riesegue lo script; senza avvisi se l'elenco l'ha cambiato la corsa dello script partita aprendo la finestra Opzioni (opzioni cambiate, con il contesto di una delle ultime 9 corse della finestra, memorizzato prima di lanciare gli script): così anche il rilancio resta senza avvisi, e avvisa quando l'elenco l'ha cambiato un'altra corsa (per esempio Invio Notifica acceso dal Profilo Inizializzazione) [10.3.7]")


async def s1333(r):
    # automazione Automazione VMC Master > 10 choose 156
    c, V = r.c, r.V
    await r.servizio('script.turn_on', {'variables': {'senza_avvisi': Modello(M.m0935)}}, {'entity_id': [c.N('script.vmc_master_aggiorna_elenco_entita_umidita_interna')]}, alias="Riesegue lo script; senza avvisi se l'elenco l'ha cambiato la corsa dello script partita aprendo la finestra Opzioni (opzioni cambiate, con il contesto di una delle ultime 9 corse della finestra, memorizzato prima di lanciare gli script): così anche il rilancio resta senza avvisi, e avvisa quando l'elenco l'ha cambiato un'altra corsa (per esempio Invio Notifica acceso dal Profilo Inizializzazione) [10.3.7]")


async def s1334(r):
    # automazione Automazione VMC Master > 10 choose 157
    c, V = r.c, r.V
    await r.servizio('script.turn_on', {'variables': {'senza_avvisi': Modello(M.m0935)}}, {'entity_id': [c.N('script.vmc_master_aggiorna_elenco_entita_co2_interna')]}, alias="Riesegue lo script; senza avvisi se l'elenco l'ha cambiato la corsa dello script partita aprendo la finestra Opzioni (opzioni cambiate, con il contesto di una delle ultime 9 corse della finestra, memorizzato prima di lanciare gli script): così anche il rilancio resta senza avvisi, e avvisa quando l'elenco l'ha cambiato un'altra corsa (per esempio Invio Notifica acceso dal Profilo Inizializzazione) [10.3.7]")


async def s1335(r):
    # automazione Automazione VMC Master > 10 choose 158
    c, V = r.c, r.V
    await r.servizio('script.turn_on', {'variables': {'senza_avvisi': Modello(M.m0935)}}, {'entity_id': [c.N('script.vmc_master_aggiorna_elenco_entita_notifica_dispositivo')]}, alias="Riesegue lo script; senza avvisi se l'elenco l'ha cambiato la corsa dello script partita aprendo la finestra Opzioni (opzioni cambiate, con il contesto di una delle ultime 9 corse della finestra, memorizzato prima di lanciare gli script): così anche il rilancio resta senza avvisi, e avvisa quando l'elenco l'ha cambiato un'altra corsa (per esempio Invio Notifica acceso dal Profilo Inizializzazione) [10.3.7]")


async def s1336(r):
    # automazione Automazione VMC Master > 10 choose 159
    c, V = r.c, r.V
    await r.servizio('script.turn_on', {'variables': {'senza_avvisi': Modello(M.m0935)}}, {'entity_id': [c.N('script.vmc_master_aggiorna_elenco_entita_media_player')]}, alias="Riesegue lo script; senza avvisi se l'elenco l'ha cambiato la corsa dello script partita aprendo la finestra Opzioni (opzioni cambiate, con il contesto di una delle ultime 9 corse della finestra, memorizzato prima di lanciare gli script): così anche il rilancio resta senza avvisi, e avvisa quando l'elenco l'ha cambiato un'altra corsa (per esempio Invio Notifica acceso dal Profilo Inizializzazione) [10.3.7]")


async def s1337(r):
    # automazione Automazione VMC Master > 10 choose 160
    c, V = r.c, r.V
    await r.servizio('persistent_notification.dismiss', {'notification_id': c.N('vmc_master_aggiorna_entita_media_player')})


async def s1338(r):
    # automazione Automazione VMC Master > 10 choose 161
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_per_ogni(s1339, [c.N('vmc_master_aggiorna_entita_temperatura_esterna'), c.N('vmc_master_aggiorna_entita_temperatura_interna'), c.N('vmc_master_aggiorna_entita_umidita_esterna'), c.N('vmc_master_aggiorna_entita_umidita_interna'), c.N('vmc_master_aggiorna_entita_co2_interna'), c.N('vmc_master_aggiorna_entita_dispositivo_notifica'), c.N('vmc_master_entita_non_disponibile_temperatura_esterna'), c.N('vmc_master_entita_non_disponibile_temperatura_interna'), c.N('vmc_master_entita_non_disponibile_umidita_esterna'), c.N('vmc_master_entita_non_disponibile_umidita_interna'), c.N('vmc_master_entita_non_disponibile_co2_interna'), c.N('vmc_master_entita_non_disponibile_dispositivo_notifica')])


async def s1339(r):
    # automazione Automazione VMC Master > 10 choose 161 > 0 repeat
    c, V = r.c, r.V
    await r.servizio('persistent_notification.dismiss', {'notification_id': Modello(M.m0936)})


async def s1340(r):
    # automazione Automazione VMC Master > 10 choose 162
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('switch.vmc_master_opzioni_scelta_sensori')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0937)}, alias="Chiude le altre finestre solo se sono state aperte prima di questa [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s1341(r):
    # automazione Automazione VMC Master > 10 choose 163
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('switch.vmc_master_opzioni_scelta_sensori')]})


async def s1342(r):
    # automazione Automazione VMC Master > 10 choose 164
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('switch.vmc_master_opzioni_elementi_chimici')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0938)}, alias="Chiude le altre finestre solo se sono state aperte prima di questa [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s1343(r):
    # automazione Automazione VMC Master > 10 choose 165
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('switch.vmc_master_opzioni_elementi_chimici')]})


async def s1344(r):
    # automazione Automazione VMC Master > 10 choose 166
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('switch.vmc_master_opzione_finestra_audio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0939)}, alias="Chiude le altre finestre solo se sono state aperte prima di questa [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s1345(r):
    # automazione Automazione VMC Master > 10 choose 167
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('switch.vmc_master_opzione_finestra_audio')]})


async def s1346(r):
    # automazione Automazione VMC Master > 10 choose 168
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0940)}, alias="Chiude le altre finestre solo se sono state aperte prima di questa [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s1347(r):
    # automazione Automazione VMC Master > 10 choose 169
    c, V = r.c, r.V
    await r.servizio('persistent_notification.create', {'notification_id': c.N('vmc_master_entita_non_disponibile_temperatura_esterna'), 'title': Modello(M.m0941), 'message': Modello(M.m0942)})


async def s1348(r):
    # automazione Automazione VMC Master > 10 choose 170
    c, V = r.c, r.V
    await r.servizio('persistent_notification.create', {'notification_id': c.N('vmc_master_entita_non_disponibile_temperatura_interna'), 'title': Modello(M.m0941), 'message': Modello(M.m0943)})


async def s1349(r):
    # automazione Automazione VMC Master > 10 choose 171
    c, V = r.c, r.V
    await r.servizio('persistent_notification.create', {'notification_id': c.N('vmc_master_entita_non_disponibile_umidita_esterna'), 'title': Modello(M.m0941), 'message': Modello(M.m0944)})


async def s1350(r):
    # automazione Automazione VMC Master > 10 choose 172
    c, V = r.c, r.V
    await r.servizio('persistent_notification.create', {'notification_id': c.N('vmc_master_entita_non_disponibile_umidita_interna'), 'title': Modello(M.m0941), 'message': Modello(M.m0945)})


async def s1351(r):
    # automazione Automazione VMC Master > 10 choose 173
    c, V = r.c, r.V
    await r.servizio('persistent_notification.create', {'notification_id': c.N('vmc_master_entita_non_disponibile_co2_interna'), 'title': Modello(M.m0941), 'message': Modello(M.m0946)})


async def s1352(r):
    # automazione Automazione VMC Master > 10 choose 174
    c, V = r.c, r.V
    await r.servizio('persistent_notification.create', {'notification_id': c.N('vmc_master_entita_non_disponibile_dispositivo_notifica'), 'title': Modello(M.m0941), 'message': Modello(M.m0947)})


async def s1353(r):
    # automazione Automazione VMC Master > 10 choose 175
    c, V = r.c, r.V
    await r.servizio('persistent_notification.create', {'notification_id': c.N('vmc_master_verifica_filtro'), 'title': Modello(M.m0941), 'message': Modello(M.m0948)})


async def s1354(r):
    # automazione Automazione VMC Master > 10 choose 176
    c, V = r.c, r.V
    await r.servizio('script.turn_on', {}, {'entity_id': [c.N('script.vmc_master_notifica_cambio_filtro')]})


async def s1355(r):
    # automazione Automazione VMC Master > 10 choose 177
    c, V = r.c, r.V
    await r.servizio('script.turn_on', {}, {'entity_id': [c.N('script.vmc_master_notifica_velocita_0')]})


async def s1356(r):
    # automazione Automazione VMC Master > 10 choose 178
    c, V = r.c, r.V
    await r.servizio('script.turn_on', {}, {'entity_id': [c.N('script.vmc_master_notifica_velocita_diversa_da_0')]})


async def s1357(r):
    # automazione Automazione VMC Master > 10 choose 179
    c, V = r.c, r.V
    await r.servizio('script.turn_on', {}, {'entity_id': [c.N('script.vmc_master_notifica_errore_temp_esterna')]})


async def s1358(r):
    # automazione Automazione VMC Master > 10 choose 180
    c, V = r.c, r.V
    await r.servizio('script.turn_on', {}, {'entity_id': [c.N('script.vmc_master_notifica_errore_temp_interna')]})


async def s1359(r):
    # automazione Automazione VMC Master > 10 choose 181
    c, V = r.c, r.V
    await r.servizio('script.turn_on', {}, {'entity_id': [c.N('script.vmc_master_notifica_errore_umidita_esterna')]})


async def s1360(r):
    # automazione Automazione VMC Master > 10 choose 182
    c, V = r.c, r.V
    await r.servizio('script.turn_on', {}, {'entity_id': [c.N('script.vmc_master_notifica_errore_umidita_interna')]})


async def s1361(r):
    # automazione Automazione VMC Master > 10 choose 183
    c, V = r.c, r.V
    await r.servizio('script.turn_on', {}, {'entity_id': [c.N('script.vmc_master_notifica_errore_co2_interna')]})


async def s1362(r):
    # automazione Automazione VMC Master > 10 choose 184
    c, V = r.c, r.V
    await r.servizio('script.turn_on', {}, {'entity_id': [c.N('script.vmc_master_upgrade_sensors')]}, alias='Avvia Agg. Sensori senza attenderne la fine (79 s), così le allerte e il Black-Out non restano in coda')


async def s1363(r):
    # automazione Automazione VMC Master > 10 choose 185
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia')]})
    r.verifica()
    if r.prova((k0715, )):
        await r.sotto(s1364)
    else:
        await r.sotto(s1395)


async def s1364(r):
    # automazione Automazione VMC Master > 10 choose 185 > 1 then
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0698, )):
        await r.sotto(s1365)
    elif r.prova((k0700, )):
        await r.sotto(s1368)
    elif r.prova((k0701, )):
        await r.sotto(s1371)
    elif r.prova((k0703, )):
        await r.sotto(s1374)
    elif r.prova((k0705, )):
        await r.sotto(s1377)
    elif r.prova((k0707, )):
        await r.sotto(s1380)
    elif r.prova((k0709, )):
        await r.sotto(s1383)
    elif r.prova((k0711, )):
        await r.sotto(s1386)
    elif r.prova((k0712, )):
        await r.sotto(s1389)
    elif r.prova((k0714, )):
        await r.sotto(s1392)


async def s1365(r):
    # automazione Automazione VMC Master > 10 choose 185 > 1 then > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma; la Velocità 0 anche se scelta nello stesso decimo di secondo del comando, poi la VMC resta a Velocità 0 e valgono le regole della Velocità 0 scelta durante l'allerta) [Foglio Logiche A21, A27]")
    r.verifica()
    await r.ripeti_finche(s1366, (k0697, ))


async def s1366(r):
    # automazione Automazione VMC Master > 10 choose 185 > 1 then > 0 choose 0 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0448), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), None, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s1367)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0681), 'milliseconds': 0})


async def s1367(r):
    # automazione Automazione VMC Master > 10 choose 185 > 1 then > 0 choose 0 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (lo 0 non ancora aggiornato non va preso per una scelta dell'utente)")


async def s1368(r):
    # automazione Automazione VMC Master > 10 choose 185 > 1 then > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma; la Velocità 0 anche se scelta nello stesso decimo di secondo del comando, poi la VMC resta a Velocità 0 e valgono le regole della Velocità 0 scelta durante l'allerta) [Foglio Logiche A21, A27]")
    r.verifica()
    await r.ripeti_finche(s1369, (k0699, ))


async def s1369(r):
    # automazione Automazione VMC Master > 10 choose 185 > 1 then > 0 choose 1 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0448), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s1370)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0681), 'milliseconds': 0})


async def s1370(r):
    # automazione Automazione VMC Master > 10 choose 185 > 1 then > 0 choose 1 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (lo 0 non ancora aggiornato non va preso per una scelta dell'utente)")


async def s1371(r):
    # automazione Automazione VMC Master > 10 choose 185 > 1 then > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma; la Velocità 0 anche se scelta nello stesso decimo di secondo del comando, poi la VMC resta a Velocità 0 e valgono le regole della Velocità 0 scelta durante l'allerta) [Foglio Logiche A21, A27]")
    r.verifica()
    await r.ripeti_finche(s1372, (k0697, ))


async def s1372(r):
    # automazione Automazione VMC Master > 10 choose 185 > 1 then > 0 choose 2 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0448), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s1373)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0681), 'milliseconds': 0})


async def s1373(r):
    # automazione Automazione VMC Master > 10 choose 185 > 1 then > 0 choose 2 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (lo 0 non ancora aggiornato non va preso per una scelta dell'utente)")


async def s1374(r):
    # automazione Automazione VMC Master > 10 choose 185 > 1 then > 0 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma; la Velocità 0 anche se scelta nello stesso decimo di secondo del comando, poi la VMC resta a Velocità 0 e valgono le regole della Velocità 0 scelta durante l'allerta) [Foglio Logiche A21, A27]")
    r.verifica()
    await r.ripeti_finche(s1375, (k0702, ))


async def s1375(r):
    # automazione Automazione VMC Master > 10 choose 185 > 1 then > 0 choose 3 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0448), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s1376)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0681), 'milliseconds': 0})


async def s1376(r):
    # automazione Automazione VMC Master > 10 choose 185 > 1 then > 0 choose 3 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (lo 0 non ancora aggiornato non va preso per una scelta dell'utente)")


async def s1377(r):
    # automazione Automazione VMC Master > 10 choose 185 > 1 then > 0 choose 4
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma; la Velocità 0 anche se scelta nello stesso decimo di secondo del comando, poi la VMC resta a Velocità 0 e valgono le regole della Velocità 0 scelta durante l'allerta) [Foglio Logiche A21, A27]")
    r.verifica()
    await r.ripeti_finche(s1378, (k0704, ))


async def s1378(r):
    # automazione Automazione VMC Master > 10 choose 185 > 1 then > 0 choose 4 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0448), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s1379)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0681), 'milliseconds': 0})


async def s1379(r):
    # automazione Automazione VMC Master > 10 choose 185 > 1 then > 0 choose 4 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (lo 0 non ancora aggiornato non va preso per una scelta dell'utente)")


async def s1380(r):
    # automazione Automazione VMC Master > 10 choose 185 > 1 then > 0 choose 5
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma; la Velocità 0 anche se scelta nello stesso decimo di secondo del comando, poi la VMC resta a Velocità 0 e valgono le regole della Velocità 0 scelta durante l'allerta) [Foglio Logiche A21, A27]")
    r.verifica()
    await r.ripeti_finche(s1381, (k0706, ))


async def s1381(r):
    # automazione Automazione VMC Master > 10 choose 185 > 1 then > 0 choose 5 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0448), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s1382)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0681), 'milliseconds': 0})


async def s1382(r):
    # automazione Automazione VMC Master > 10 choose 185 > 1 then > 0 choose 5 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (lo 0 non ancora aggiornato non va preso per una scelta dell'utente)")


async def s1383(r):
    # automazione Automazione VMC Master > 10 choose 185 > 1 then > 0 choose 6
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma; la Velocità 0 anche se scelta nello stesso decimo di secondo del comando, poi la VMC resta a Velocità 0 e valgono le regole della Velocità 0 scelta durante l'allerta) [Foglio Logiche A21, A27]")
    r.verifica()
    await r.ripeti_finche(s1384, (k0708, ))


async def s1384(r):
    # automazione Automazione VMC Master > 10 choose 185 > 1 then > 0 choose 6 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0448), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s1385)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0681), 'milliseconds': 0})


async def s1385(r):
    # automazione Automazione VMC Master > 10 choose 185 > 1 then > 0 choose 6 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (lo 0 non ancora aggiornato non va preso per una scelta dell'utente)")


async def s1386(r):
    # automazione Automazione VMC Master > 10 choose 185 > 1 then > 0 choose 7
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma; la Velocità 0 anche se scelta nello stesso decimo di secondo del comando, poi la VMC resta a Velocità 0 e valgono le regole della Velocità 0 scelta durante l'allerta) [Foglio Logiche A21, A27]")
    r.verifica()
    await r.ripeti_finche(s1387, (k0710, ))


async def s1387(r):
    # automazione Automazione VMC Master > 10 choose 185 > 1 then > 0 choose 7 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0448), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s1388)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0681), 'milliseconds': 0})


async def s1388(r):
    # automazione Automazione VMC Master > 10 choose 185 > 1 then > 0 choose 7 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (lo 0 non ancora aggiornato non va preso per una scelta dell'utente)")


async def s1389(r):
    # automazione Automazione VMC Master > 10 choose 185 > 1 then > 0 choose 8
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma; la Velocità 0 anche se scelta nello stesso decimo di secondo del comando, poi la VMC resta a Velocità 0 e valgono le regole della Velocità 0 scelta durante l'allerta) [Foglio Logiche A21, A27]")
    r.verifica()
    await r.ripeti_finche(s1390, (k0697, ))


async def s1390(r):
    # automazione Automazione VMC Master > 10 choose 185 > 1 then > 0 choose 8 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0448), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s1391)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0681), 'milliseconds': 0})


async def s1391(r):
    # automazione Automazione VMC Master > 10 choose 185 > 1 then > 0 choose 8 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (lo 0 non ancora aggiornato non va preso per una scelta dell'utente)")


async def s1392(r):
    # automazione Automazione VMC Master > 10 choose 185 > 1 then > 0 choose 9
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma; la Velocità 0 anche se scelta nello stesso decimo di secondo del comando, poi la VMC resta a Velocità 0 e valgono le regole della Velocità 0 scelta durante l'allerta) [Foglio Logiche A21, A27]")
    r.verifica()
    await r.ripeti_finche(s1393, (k0713, ))


async def s1393(r):
    # automazione Automazione VMC Master > 10 choose 185 > 1 then > 0 choose 9 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0448), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s1394)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0681), 'milliseconds': 0})


async def s1394(r):
    # automazione Automazione VMC Master > 10 choose 185 > 1 then > 0 choose 9 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (lo 0 non ancora aggiornato non va preso per una scelta dell'utente)")


async def s1395(r):
    # automazione Automazione VMC Master > 10 choose 185 > 1 else
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0716, )):
        await r.sotto(s1396)
    elif r.prova((k0717, )):
        await r.sotto(s1399)
    elif r.prova((k0718, )):
        await r.sotto(s1402)
    elif r.prova((k0719, )):
        await r.sotto(s1405)
    elif r.prova((k0720, )):
        await r.sotto(s1408)
    elif r.prova((k0721, )):
        await r.sotto(s1411)
    elif r.prova((k0722, )):
        await r.sotto(s1414)


async def s1396(r):
    # automazione Automazione VMC Master > 10 choose 185 > 1 else > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_1')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma; la Velocità 0 anche se scelta nello stesso decimo di secondo del comando, poi la VMC resta a Velocità 0 e valgono le regole della Velocità 0 scelta durante l'allerta) [Foglio Logiche A21, A27]")
    r.verifica()
    await r.ripeti_finche(s1397, (k0697, ))


async def s1397(r):
    # automazione Automazione VMC Master > 10 choose 185 > 1 else > 0 choose 0 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0448), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s1398)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0681), 'milliseconds': 0})


async def s1398(r):
    # automazione Automazione VMC Master > 10 choose 185 > 1 else > 0 choose 0 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1399(r):
    # automazione Automazione VMC Master > 10 choose 185 > 1 else > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_2')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma; la Velocità 0 anche se scelta nello stesso decimo di secondo del comando, poi la VMC resta a Velocità 0 e valgono le regole della Velocità 0 scelta durante l'allerta) [Foglio Logiche A21, A27]")
    r.verifica()
    await r.ripeti_finche(s1400, (k0702, ))


async def s1400(r):
    # automazione Automazione VMC Master > 10 choose 185 > 1 else > 0 choose 1 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0448), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s1401)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0681), 'milliseconds': 0})


async def s1401(r):
    # automazione Automazione VMC Master > 10 choose 185 > 1 else > 0 choose 1 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1402(r):
    # automazione Automazione VMC Master > 10 choose 185 > 1 else > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_3')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma; la Velocità 0 anche se scelta nello stesso decimo di secondo del comando, poi la VMC resta a Velocità 0 e valgono le regole della Velocità 0 scelta durante l'allerta) [Foglio Logiche A21, A27]")
    r.verifica()
    await r.ripeti_finche(s1403, (k0704, ))


async def s1403(r):
    # automazione Automazione VMC Master > 10 choose 185 > 1 else > 0 choose 2 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0448), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s1404)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0681), 'milliseconds': 0})


async def s1404(r):
    # automazione Automazione VMC Master > 10 choose 185 > 1 else > 0 choose 2 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1405(r):
    # automazione Automazione VMC Master > 10 choose 185 > 1 else > 0 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_4')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma; la Velocità 0 anche se scelta nello stesso decimo di secondo del comando, poi la VMC resta a Velocità 0 e valgono le regole della Velocità 0 scelta durante l'allerta) [Foglio Logiche A21, A27]")
    r.verifica()
    await r.ripeti_finche(s1406, (k0706, ))


async def s1406(r):
    # automazione Automazione VMC Master > 10 choose 185 > 1 else > 0 choose 3 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0448), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s1407)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0681), 'milliseconds': 0})


async def s1407(r):
    # automazione Automazione VMC Master > 10 choose 185 > 1 else > 0 choose 3 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1408(r):
    # automazione Automazione VMC Master > 10 choose 185 > 1 else > 0 choose 4
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma; la Velocità 0 anche se scelta nello stesso decimo di secondo del comando, poi la VMC resta a Velocità 0 e valgono le regole della Velocità 0 scelta durante l'allerta) [Foglio Logiche A21, A27]")
    r.verifica()
    await r.ripeti_finche(s1409, (k0708, ))


async def s1409(r):
    # automazione Automazione VMC Master > 10 choose 185 > 1 else > 0 choose 4 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0448), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s1410)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0681), 'milliseconds': 0})


async def s1410(r):
    # automazione Automazione VMC Master > 10 choose 185 > 1 else > 0 choose 4 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1411(r):
    # automazione Automazione VMC Master > 10 choose 185 > 1 else > 0 choose 5
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma; la Velocità 0 anche se scelta nello stesso decimo di secondo del comando, poi la VMC resta a Velocità 0 e valgono le regole della Velocità 0 scelta durante l'allerta) [Foglio Logiche A21, A27]")
    r.verifica()
    await r.ripeti_finche(s1412, (k0710, ))


async def s1412(r):
    # automazione Automazione VMC Master > 10 choose 185 > 1 else > 0 choose 5 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0448), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s1413)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0681), 'milliseconds': 0})


async def s1413(r):
    # automazione Automazione VMC Master > 10 choose 185 > 1 else > 0 choose 5 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1414(r):
    # automazione Automazione VMC Master > 10 choose 185 > 1 else > 0 choose 6
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma; la Velocità 0 anche se scelta nello stesso decimo di secondo del comando, poi la VMC resta a Velocità 0 e valgono le regole della Velocità 0 scelta durante l'allerta) [Foglio Logiche A21, A27]")
    r.verifica()
    await r.ripeti_finche(s1415, (k0713, ))


async def s1415(r):
    # automazione Automazione VMC Master > 10 choose 185 > 1 else > 0 choose 6 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0448), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s1416)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0681), 'milliseconds': 0})


async def s1416(r):
    # automazione Automazione VMC Master > 10 choose 185 > 1 else > 0 choose 6 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1417(r):
    # automazione Automazione VMC Master > 10 choose 186
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]}, alias="Fine Umidità -> spegne la Spia Umidità e le memorie di velocità dell'Umidità")
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1418, (k0350, ))
    r.verifica()
    if r.prova((k0724, )):
        await r.sotto(s1420)


async def s1418(r):
    # automazione Automazione VMC Master > 10 choose 186 > 2 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0448), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')]}, alias='Inquinanti come partiti da Velocità 0 -> memoria Partenza e Ritorno a Velocità 0')
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')]}, alias="Spegne le memorie Inquinanti della velocità alzata dall'Umidità")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s1419)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0455), 'milliseconds': 0})


async def s1419(r):
    # automazione Automazione VMC Master > 10 choose 186 > 2 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1420(r):
    # automazione Automazione VMC Master > 10 choose 186 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s1421(r):
    # automazione Automazione VMC Master > 10 choose 187
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia')]})
    r.verifica()
    if r.prova((k0730, )):
        await r.sotto(s1422)
    elif r.prova((k0732, )):
        await r.sotto(s1428)
    elif r.prova((k0735, )):
        await r.sotto(s1433)
    elif r.prova((k0738, )):
        await r.sotto(s1438)
    elif r.prova((k0741, )):
        await r.sotto(s1443)
    elif r.prova((k0744, )):
        await r.sotto(s1448)
    elif r.prova((k0748, )):
        await r.sotto(s1453)
    elif r.prova((k0751, )):
        await r.sotto(s1460)


async def s1422(r):
    # automazione Automazione VMC Master > 10 choose 187 > 1 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0727, )):
        await r.sotto(s1423)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372), 'scelta_negli_ultimi_secondi': Modello(M.m0979)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma) e la velocità scelta dall'utente negli ultimi secondi dell'allerta")
    r.verifica()
    if r.prova((k0728, )):
        await r.sotto(s1424)
    r.verifica()
    await r.ripeti_finche(s1425, (k0347, ))
    r.verifica()
    if r.prova((k0729, )):
        await r.sotto(s1427)


async def s1423(r):
    # automazione Automazione VMC Master > 10 choose 187 > 1 choose 0 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s1424(r):
    # automazione Automazione VMC Master > 10 choose 187 > 1 choose 0 > 3 then
    c, V = r.c, r.V
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta Umidità mantenuta")


async def s1425(r):
    # automazione Automazione VMC Master > 10 choose 187 > 1 choose 0 > 4 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0448), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s1426)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0681), 'milliseconds': 0})


async def s1426(r):
    # automazione Automazione VMC Master > 10 choose 187 > 1 choose 0 > 4 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1427(r):
    # automazione Automazione VMC Master > 10 choose 187 > 1 choose 0 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s1428(r):
    # automazione Automazione VMC Master > 10 choose 187 > 1 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0731, )):
        await r.sotto(s1429)
    r.verifica()
    await r.ripeti_finche(s1430, (k0350, ))
    r.verifica()
    if r.prova((k0724, )):
        await r.sotto(s1432)


async def s1429(r):
    # automazione Automazione VMC Master > 10 choose 187 > 1 choose 1 > 2 then
    c, V = r.c, r.V
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta Umidità mantenuta")


async def s1430(r):
    # automazione Automazione VMC Master > 10 choose 187 > 1 choose 1 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0448), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s1431)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0681), 'milliseconds': 0})


async def s1431(r):
    # automazione Automazione VMC Master > 10 choose 187 > 1 choose 1 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1432(r):
    # automazione Automazione VMC Master > 10 choose 187 > 1 choose 1 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s1433(r):
    # automazione Automazione VMC Master > 10 choose 187 > 1 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0733, )):
        await r.sotto(s1434)
    r.verifica()
    await r.ripeti_finche(s1435, (k0352, ))
    r.verifica()
    if r.prova((k0734, )):
        await r.sotto(s1437)


async def s1434(r):
    # automazione Automazione VMC Master > 10 choose 187 > 1 choose 2 > 2 then
    c, V = r.c, r.V
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta Umidità mantenuta")


async def s1435(r):
    # automazione Automazione VMC Master > 10 choose 187 > 1 choose 2 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0448), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s1436)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0681), 'milliseconds': 0})


async def s1436(r):
    # automazione Automazione VMC Master > 10 choose 187 > 1 choose 2 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1437(r):
    # automazione Automazione VMC Master > 10 choose 187 > 1 choose 2 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_2')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s1438(r):
    # automazione Automazione VMC Master > 10 choose 187 > 1 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0736, )):
        await r.sotto(s1439)
    r.verifica()
    await r.ripeti_finche(s1440, (k0354, ))
    r.verifica()
    if r.prova((k0737, )):
        await r.sotto(s1442)


async def s1439(r):
    # automazione Automazione VMC Master > 10 choose 187 > 1 choose 3 > 2 then
    c, V = r.c, r.V
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta Umidità mantenuta")


async def s1440(r):
    # automazione Automazione VMC Master > 10 choose 187 > 1 choose 3 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0448), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s1441)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0681), 'milliseconds': 0})


async def s1441(r):
    # automazione Automazione VMC Master > 10 choose 187 > 1 choose 3 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1442(r):
    # automazione Automazione VMC Master > 10 choose 187 > 1 choose 3 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_3')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s1443(r):
    # automazione Automazione VMC Master > 10 choose 187 > 1 choose 4
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0739, )):
        await r.sotto(s1444)
    r.verifica()
    await r.ripeti_finche(s1445, (k0356, ))
    r.verifica()
    if r.prova((k0740, )):
        await r.sotto(s1447)


async def s1444(r):
    # automazione Automazione VMC Master > 10 choose 187 > 1 choose 4 > 2 then
    c, V = r.c, r.V
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta Umidità mantenuta")


async def s1445(r):
    # automazione Automazione VMC Master > 10 choose 187 > 1 choose 4 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0448), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s1446)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0681), 'milliseconds': 0})


async def s1446(r):
    # automazione Automazione VMC Master > 10 choose 187 > 1 choose 4 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1447(r):
    # automazione Automazione VMC Master > 10 choose 187 > 1 choose 4 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_4')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s1448(r):
    # automazione Automazione VMC Master > 10 choose 187 > 1 choose 5
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0742, )):
        await r.sotto(s1449)
    r.verifica()
    await r.ripeti_finche(s1450, (k0358, ))
    r.verifica()
    if r.prova((k0743, )):
        await r.sotto(s1452)


async def s1449(r):
    # automazione Automazione VMC Master > 10 choose 187 > 1 choose 5 > 2 then
    c, V = r.c, r.V
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta Umidità mantenuta")


async def s1450(r):
    # automazione Automazione VMC Master > 10 choose 187 > 1 choose 5 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0448), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s1451)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0681), 'milliseconds': 0})


async def s1451(r):
    # automazione Automazione VMC Master > 10 choose 187 > 1 choose 5 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1452(r):
    # automazione Automazione VMC Master > 10 choose 187 > 1 choose 5 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_notturna')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s1453(r):
    # automazione Automazione VMC Master > 10 choose 187 > 1 choose 6
    c, V = r.c, r.V
    r.variabili({'velocita_1_della_free_sospesa': Modello(M.m0997)}, alias="Velocità 1 data dall'Umidità con la Free Cool./Heat. sospesa [Nota 3]: solo se la Free è sospesa, o lo è stata dopo l'avvio dell'Umidità (memoria Free Cooling dell'Umidità; ripresa avvenuta nell'attesa della fine) e la Velocità 1 non è stata scelta dopo la ripresa (con la VMC già in Free la Velocità 1 è un'altra velocità: per esempio il tasto della finestra Telecomando premuto nello stesso istante in cui parte il ripristino di fine Umidità, che vale [decisione 7 del proprietario, Foglio Logiche A27 N.B.]); con la VMC in Free Cool./Heat. per tutta l'Umidità (l'Umidità mantiene la Free) la Velocità 1 non è la velocità dell'allerta ed è una scelta dell'utente [Foglio Logiche A21, A27 N.B., G14-G18]")
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0745, )):
        await r.sotto(s1454)
    r.verifica()
    await r.ripeti_finche(s1455, (k0746, ))
    r.variabili({'velocita_fine_allerta': Modello(M.m0617)}, alias='Velocità di fine allerta (per il ripristino dopo un Black-Out)')
    r.verifica()
    if r.prova((k0747, )):
        await r.sotto(s1459)


async def s1454(r):
    # automazione Automazione VMC Master > 10 choose 187 > 1 choose 6 > 3 then
    c, V = r.c, r.V
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta Umidità mantenuta")


async def s1455(r):
    # automazione Automazione VMC Master > 10 choose 187 > 1 choose 6 > 4 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0448), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    r.verifica()
    if r.prova((k0258, )):
        await r.sotto(s1456)
    else:
        await r.sotto(s1457)
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s1458)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0681), 'milliseconds': 0})


async def s1456(r):
    # automazione Automazione VMC Master > 10 choose 187 > 1 choose 6 > 4 repeat > 1 then
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')


async def s1457(r):
    # automazione Automazione VMC Master > 10 choose 187 > 1 choose 6 > 4 repeat > 1 else
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')


async def s1458(r):
    # automazione Automazione VMC Master > 10 choose 187 > 1 choose 6 > 4 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1459(r):
    # automazione Automazione VMC Master > 10 choose 187 > 1 choose 6 > 6 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': Modello(M.m0618)})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0619)})


async def s1460(r):
    # automazione Automazione VMC Master > 10 choose 187 > 1 choose 7
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0749, )):
        await r.sotto(s1461)
    r.verifica()
    await r.ripeti_finche(s1462, (k0362, ))
    r.verifica()
    if r.prova((k0750, )):
        await r.sotto(s1464)


async def s1461(r):
    # automazione Automazione VMC Master > 10 choose 187 > 1 choose 7 > 2 then
    c, V = r.c, r.V
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta Umidità mantenuta")


async def s1462(r):
    # automazione Automazione VMC Master > 10 choose 187 > 1 choose 7 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0448), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s1463)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0681), 'milliseconds': 0})


async def s1463(r):
    # automazione Automazione VMC Master > 10 choose 187 > 1 choose 7 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1464(r):
    # automazione Automazione VMC Master > 10 choose 187 > 1 choose 7 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s1465(r):
    # automazione Automazione VMC Master > 10 choose 188
    c, V = r.c, r.V
    if not r.passo_condizione(k0754, "Velocità letta portata da un comando dell'automazione ancora in viaggio quando l'utente ha scelto un'altra velocità (l'ultima scelta del Registro Comandi e Scelte, letta prima che la VMC tornasse alla velocità del comando) -> non è una velocità cambiata: la memoria dell'Umidità resta e non parte nessun comando; la scelta la rimanda il Rimando della Scelta quando il comando è arrivato. Con una VMC lenta questa memoria scatta nello stesso istante del Rimando e il suo comando, eseguito dopo quello del Rimando, riportava la VMC alla velocità del comando per circa 4 secondi [Foglio Logiche A21, A27 N.B.]"):
        return
    if not r.passo_condizione(k0755, "Evento in coda (l'automazione esegue un evento alla volta): vale solo se la velocità letta è ancora quella letta da almeno il TIMING della memoria quando arriva il suo turno; se nel frattempo la VMC è cambiata ed è tornata a questa velocità (per esempio la Velocità 0 scelta dall'utente dopo l'arrivo del comando di avvio dell'Umidità partita da Velocità 0) decide l'evento della lettura nuova, dopo il suo TIMING (prima l'evento della lettura vecchia riavviava subito la VMC alla velocità di avvio, senza i 4 secondi dalla scelta) [Foglio Logiche A21]"):
        return
    r.verifica()
    if r.prova((k0757, k0758, )):
        await r.sotto(s1466)
    else:
        await r.sotto(s1469)


async def s1466(r):
    # automazione Automazione VMC Master > 10 choose 188 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0')]}, alias="La Velocità 0 non è più mantenuta (la VMC riparte con la velocità dell'Umidità)")
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372), 'free_con_allerte': Modello(M.m0658), 'vel_avvio': Modello(M.m0659), 'comando_avvio': Modello(M.m1008)}, alias="Velocità di avvio come nell'opzione 175 (programmata; Velocità 1 se è programmata Free Cool./Heat. con allerte Free); una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, con cui l'Umidità riporta comunque la VMC alla velocità di avvio [Foglio Logiche A21, A27]")
    r.verifica()
    await r.ripeti_finche(s1467, (k0756, ))


async def s1467(r):
    # automazione Automazione VMC Master > 10 choose 188 > 2 then > 2 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0448), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(Modello(M.m1009), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s1468)
    await r.pausa({'seconds': Modello(M.m0681)})
    await r.pausa({'seconds': Modello(M.m1010)}, alias="Velocità 0 scelta di nuovo dopo l'invio del comando che riporta la VMC alla velocità di avvio dell'Umidità -> il comando si ripete solo 4 secondi dopo la scelta (TIMING 4 Secondi; l'ora della scelta è al decimo di secondo, si conta da 0,05 Secondi dopo, anche per la Velocità 0 scelta nello stesso decimo di secondo del comando; solo se alla fine del giro la VMC non è ancora letta alla velocità del comando: con la velocità già letta il ciclo finisce come prima e la memoria riavvia la VMC dopo il TIMING dalla lettura dello 0; e solo con il tasto della finestra Telecomando o senza comandi del ciclo ancora in viaggio: la Velocità 0 dall'App o dal telecomando della VMC con un comando del ciclo in viaggio la VMC la esegue prima del comando, che fa lui il riavvio, e il comando si ripete a fine giro come prima) [Foglio Logiche A21, A27]")


async def s1468(r):
    # automazione Automazione VMC Master > 10 choose 188 > 2 then > 2 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1469(r):
    # automazione Automazione VMC Master > 10 choose 188 > 2 else
    c, V = r.c, r.V
    if not r.passo_condizione(k0759, "Solo con uno stato precedente valido, cioè Velocità 0 scelta dall'utente - con la lettura appena tornata disponibile (stato precedente OFF-Line o Non disponibile) nessuna memoria cambiata (B4-4); vale anche a Umidità finita con la Spia Umidità ancora accesa, per esempio la Velocità 0 scelta dall'utente durante gli Inquinanti o il Δ Temp. e ripristinata alla loro fine (la Velocità 0 resta)"):
        return
    r.variabili({'memoria_umidita_gia_uguale': Modello(M.m1015)}, alias="Memoria dell'Umidità prima dell'evento (già Velocità 0, nessuna memoria cambiata; anche con l'Umidità partita con la [Set Velocità Umidità di Avvio] su Velocità 0, dove la VMC resta ferma e la Velocità 0 è la stessa velocità di avvio, che non cambia nulla [Foglio Logiche A21])")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.verifica()
    if r.prova((k0760, )):
        await r.sotto(s1470)


async def s1470(r):
    # automazione Automazione VMC Master > 10 choose 188 > 2 else > 4 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1471, (k0347, ))


async def s1471(r):
    # automazione Automazione VMC Master > 10 choose 188 > 2 else > 4 then > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0448), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s1472)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0681), 'milliseconds': 0})


async def s1472(r):
    # automazione Automazione VMC Master > 10 choose 188 > 2 else > 4 then > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1473(r):
    # automazione Automazione VMC Master > 10 choose 189
    c, V = r.c, r.V
    if not r.passo_condizione(k0754, "Velocità letta portata da un comando dell'automazione ancora in viaggio quando l'utente ha scelto un'altra velocità (l'ultima scelta del Registro Comandi e Scelte, letta prima che la VMC tornasse alla velocità del comando) -> non è una velocità cambiata: la memoria dell'Umidità resta e non parte nessun comando; la scelta la rimanda il Rimando della Scelta quando il comando è arrivato. Con una VMC lenta questa memoria scatta nello stesso istante del Rimando e il suo comando, eseguito dopo quello del Rimando, riportava la VMC alla velocità del comando per circa 4 secondi [Foglio Logiche A21, A27 N.B.]"):
        return
    if not r.passo_condizione(k0755, "Evento in coda (l'automazione esegue un evento alla volta): vale solo se la velocità letta è ancora quella letta da almeno il TIMING della memoria quando arriva il suo turno; se nel frattempo la VMC è cambiata ed è tornata a questa velocità (per esempio la Velocità 0 scelta dall'utente dopo l'arrivo del comando di avvio dell'Umidità partita da Velocità 0) decide l'evento della lettura nuova, dopo il suo TIMING (prima l'evento della lettura vecchia riavviava subito la VMC alla velocità di avvio, senza i 4 secondi dalla scelta) [Foglio Logiche A21]"):
        return
    if not r.passo_condizione(k0762, "Umidità partita da Velocità 0, nell'attesa della fine (umidità già rientrata), con una velocità scelta durante l'Umidità già memorizzata -> la velocità di avvio scelta non cambia nulla: resta la memoria e il ripristino di fine Umidità rimanda la velocità scelta prima [Foglio Logiche A21]"):
        return
    if not r.passo_condizione(k0763, "Velocità di avvio dell'Umidità partita da Velocità 0 scelta con un'altra velocità già memorizzata (punto QC3, scelta A, variabile «qc3» in cima alle azioni) -> non cambia nulla: resta la memoria e a fine Umidità torna la velocità memorizzata [Foglio Logiche A21 «LA STESSA VELOCITA' DI AVVIO NON CAMBIA NULLA»]"):
        return
    r.verifica()
    if r.prova((k0764, )):
        await r.sotto(s1474)
    elif r.prova((k0765, )):
        await r.sotto(s1477)
    elif r.prova((k0766, )):
        await r.sotto(s1481)


async def s1474(r):
    # automazione Automazione VMC Master > 10 choose 189 > 4 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1475, (k0350, ))


async def s1475(r):
    # automazione Automazione VMC Master > 10 choose 189 > 4 choose 0 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0448), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s1476)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0681), 'milliseconds': 0})


async def s1476(r):
    # automazione Automazione VMC Master > 10 choose 189 > 4 choose 0 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1477(r):
    # automazione Automazione VMC Master > 10 choose 189 > 4 choose 1
    c, V = r.c, r.V
    r.variabili({'memoria_umidita_gia_uguale': Modello(M.m1020)}, alias="Memoria dell'Umidità prima dell'evento (già Velocità 1, nessuna memoria cambiata)")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_1')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.verifica()
    if r.prova((k0760, )):
        await r.sotto(s1478)


async def s1478(r):
    # automazione Automazione VMC Master > 10 choose 189 > 4 choose 1 > 3 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1479, (k0350, ))


async def s1479(r):
    # automazione Automazione VMC Master > 10 choose 189 > 4 choose 1 > 3 then > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0448), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s1480)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0681), 'milliseconds': 0})


async def s1480(r):
    # automazione Automazione VMC Master > 10 choose 189 > 4 choose 1 > 3 then > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1481(r):
    # automazione Automazione VMC Master > 10 choose 189 > 4 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': Modello(M.m1022)})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m1023)})


async def s1482(r):
    # automazione Automazione VMC Master > 10 choose 190
    c, V = r.c, r.V
    if not r.passo_condizione(k0754, "Velocità letta portata da un comando dell'automazione ancora in viaggio quando l'utente ha scelto un'altra velocità (l'ultima scelta del Registro Comandi e Scelte, letta prima che la VMC tornasse alla velocità del comando) -> non è una velocità cambiata: la memoria dell'Umidità resta e non parte nessun comando; la scelta la rimanda il Rimando della Scelta quando il comando è arrivato. Con una VMC lenta questa memoria scatta nello stesso istante del Rimando e il suo comando, eseguito dopo quello del Rimando, riportava la VMC alla velocità del comando per circa 4 secondi [Foglio Logiche A21, A27 N.B.]"):
        return
    if not r.passo_condizione(k0755, "Evento in coda (l'automazione esegue un evento alla volta): vale solo se la velocità letta è ancora quella letta da almeno il TIMING della memoria quando arriva il suo turno; se nel frattempo la VMC è cambiata ed è tornata a questa velocità (per esempio la Velocità 0 scelta dall'utente dopo l'arrivo del comando di avvio dell'Umidità partita da Velocità 0) decide l'evento della lettura nuova, dopo il suo TIMING (prima l'evento della lettura vecchia riavviava subito la VMC alla velocità di avvio, senza i 4 secondi dalla scelta) [Foglio Logiche A21]"):
        return
    if not r.passo_condizione(k0762, "Umidità partita da Velocità 0, nell'attesa della fine (umidità già rientrata), con una velocità scelta durante l'Umidità già memorizzata -> la velocità di avvio scelta non cambia nulla: resta la memoria e il ripristino di fine Umidità rimanda la velocità scelta prima [Foglio Logiche A21]"):
        return
    if not r.passo_condizione(k0763, "Velocità di avvio dell'Umidità partita da Velocità 0 scelta con un'altra velocità già memorizzata (punto QC3, scelta A, variabile «qc3» in cima alle azioni) -> non cambia nulla: resta la memoria e a fine Umidità torna la velocità memorizzata [Foglio Logiche A21 «LA STESSA VELOCITA' DI AVVIO NON CAMBIA NULLA»]"):
        return
    r.verifica()
    if r.prova((k0765, )):
        await r.sotto(s1483)
    else:
        await r.sotto(s1487)


async def s1483(r):
    # automazione Automazione VMC Master > 10 choose 190 > 4 then
    c, V = r.c, r.V
    r.variabili({'memoria_umidita_gia_uguale': Modello(M.m1025)}, alias="Memoria dell'Umidità prima dell'evento (già Velocità 2, nessuna memoria cambiata)")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_2')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.verifica()
    if r.prova((k0760, )):
        await r.sotto(s1484)


async def s1484(r):
    # automazione Automazione VMC Master > 10 choose 190 > 4 then > 3 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1485, (k0352, ))


async def s1485(r):
    # automazione Automazione VMC Master > 10 choose 190 > 4 then > 3 then > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0448), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s1486)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0681), 'milliseconds': 0})


async def s1486(r):
    # automazione Automazione VMC Master > 10 choose 190 > 4 then > 3 then > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1487(r):
    # automazione Automazione VMC Master > 10 choose 190 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': Modello(M.m1022)})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m1023)})


async def s1488(r):
    # automazione Automazione VMC Master > 10 choose 191
    c, V = r.c, r.V
    if not r.passo_condizione(k0754, "Velocità letta portata da un comando dell'automazione ancora in viaggio quando l'utente ha scelto un'altra velocità (l'ultima scelta del Registro Comandi e Scelte, letta prima che la VMC tornasse alla velocità del comando) -> non è una velocità cambiata: la memoria dell'Umidità resta e non parte nessun comando; la scelta la rimanda il Rimando della Scelta quando il comando è arrivato. Con una VMC lenta questa memoria scatta nello stesso istante del Rimando e il suo comando, eseguito dopo quello del Rimando, riportava la VMC alla velocità del comando per circa 4 secondi [Foglio Logiche A21, A27 N.B.]"):
        return
    if not r.passo_condizione(k0755, "Evento in coda (l'automazione esegue un evento alla volta): vale solo se la velocità letta è ancora quella letta da almeno il TIMING della memoria quando arriva il suo turno; se nel frattempo la VMC è cambiata ed è tornata a questa velocità (per esempio la Velocità 0 scelta dall'utente dopo l'arrivo del comando di avvio dell'Umidità partita da Velocità 0) decide l'evento della lettura nuova, dopo il suo TIMING (prima l'evento della lettura vecchia riavviava subito la VMC alla velocità di avvio, senza i 4 secondi dalla scelta) [Foglio Logiche A21]"):
        return
    if not r.passo_condizione(k0762, "Umidità partita da Velocità 0, nell'attesa della fine (umidità già rientrata), con una velocità scelta durante l'Umidità già memorizzata -> la velocità di avvio scelta non cambia nulla: resta la memoria e il ripristino di fine Umidità rimanda la velocità scelta prima [Foglio Logiche A21]"):
        return
    if not r.passo_condizione(k0763, "Velocità di avvio dell'Umidità partita da Velocità 0 scelta con un'altra velocità già memorizzata (punto QC3, scelta A, variabile «qc3» in cima alle azioni) -> non cambia nulla: resta la memoria e a fine Umidità torna la velocità memorizzata [Foglio Logiche A21 «LA STESSA VELOCITA' DI AVVIO NON CAMBIA NULLA»]"):
        return
    r.verifica()
    if r.prova((k0765, )):
        await r.sotto(s1489)
    else:
        await r.sotto(s1493)


async def s1489(r):
    # automazione Automazione VMC Master > 10 choose 191 > 4 then
    c, V = r.c, r.V
    r.variabili({'memoria_umidita_gia_uguale': Modello(M.m1026)}, alias="Memoria dell'Umidità prima dell'evento (già Velocità 3, nessuna memoria cambiata)")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_3')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.verifica()
    if r.prova((k0760, )):
        await r.sotto(s1490)


async def s1490(r):
    # automazione Automazione VMC Master > 10 choose 191 > 4 then > 3 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1491, (k0354, ))


async def s1491(r):
    # automazione Automazione VMC Master > 10 choose 191 > 4 then > 3 then > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0448), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s1492)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0681), 'milliseconds': 0})


async def s1492(r):
    # automazione Automazione VMC Master > 10 choose 191 > 4 then > 3 then > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1493(r):
    # automazione Automazione VMC Master > 10 choose 191 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': Modello(M.m1022)})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m1023)})


async def s1494(r):
    # automazione Automazione VMC Master > 10 choose 192
    c, V = r.c, r.V
    if not r.passo_condizione(k0754, "Velocità letta portata da un comando dell'automazione ancora in viaggio quando l'utente ha scelto un'altra velocità (l'ultima scelta del Registro Comandi e Scelte, letta prima che la VMC tornasse alla velocità del comando) -> non è una velocità cambiata: la memoria dell'Umidità resta e non parte nessun comando; la scelta la rimanda il Rimando della Scelta quando il comando è arrivato. Con una VMC lenta questa memoria scatta nello stesso istante del Rimando e il suo comando, eseguito dopo quello del Rimando, riportava la VMC alla velocità del comando per circa 4 secondi [Foglio Logiche A21, A27 N.B.]"):
        return
    if not r.passo_condizione(k0755, "Evento in coda (l'automazione esegue un evento alla volta): vale solo se la velocità letta è ancora quella letta da almeno il TIMING della memoria quando arriva il suo turno; se nel frattempo la VMC è cambiata ed è tornata a questa velocità (per esempio la Velocità 0 scelta dall'utente dopo l'arrivo del comando di avvio dell'Umidità partita da Velocità 0) decide l'evento della lettura nuova, dopo il suo TIMING (prima l'evento della lettura vecchia riavviava subito la VMC alla velocità di avvio, senza i 4 secondi dalla scelta) [Foglio Logiche A21]"):
        return
    if not r.passo_condizione(k0762, "Umidità partita da Velocità 0, nell'attesa della fine (umidità già rientrata), con una velocità scelta durante l'Umidità già memorizzata -> la velocità di avvio scelta non cambia nulla: resta la memoria e il ripristino di fine Umidità rimanda la velocità scelta prima [Foglio Logiche A21]"):
        return
    if not r.passo_condizione(k0763, "Velocità di avvio dell'Umidità partita da Velocità 0 scelta con un'altra velocità già memorizzata (punto QC3, scelta A, variabile «qc3» in cima alle azioni) -> non cambia nulla: resta la memoria e a fine Umidità torna la velocità memorizzata [Foglio Logiche A21 «LA STESSA VELOCITA' DI AVVIO NON CAMBIA NULLA»]"):
        return
    r.verifica()
    if r.prova((k0765, )):
        await r.sotto(s1495)
    else:
        await r.sotto(s1499)


async def s1495(r):
    # automazione Automazione VMC Master > 10 choose 192 > 4 then
    c, V = r.c, r.V
    r.variabili({'memoria_umidita_gia_uguale': Modello(M.m1027)}, alias="Memoria dell'Umidità prima dell'evento (già Velocità 4, nessuna memoria cambiata)")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_4')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})
    r.verifica()
    if r.prova((k0760, )):
        await r.sotto(s1496)


async def s1496(r):
    # automazione Automazione VMC Master > 10 choose 192 > 4 then > 3 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1497, (k0356, ))
