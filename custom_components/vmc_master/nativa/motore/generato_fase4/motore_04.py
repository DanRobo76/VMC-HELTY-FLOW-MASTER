"""Automazioni e script del package, tradotti in Python (parte 4 di 10).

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
    k0078, k0186, k0187, k0193, k0194, k0196, k0197, k0199, k0200, k0202,
    k0203, k0213, k0214, k0218, k0219, k0220, k0227, k0231, k0234, k0237,
    k0240, k0245, k0248, k0251, k0273, k0274, k0309, k0310, k0311, k0313,
    k0314, k0315, k0329, k0375, k0376, k0377, k0378, k0380, k0383, k0384,
    k0385, k0386, k0387, k0388, k0389, k0391, k0392, k0393, k0396, k0397,
    k0402, k0407, k0412, k0417, k0422, k0427, k0437, k0438, k0439, k0440,
    k0441, k0442, k0443, k0444, k0445, k0446, k0447, k0448, k0449, k0450,
    k0451, k0452, k0453, k0454, k0455, k0456, k0457, k0458, k0459, k0460,
    k0461, k0462, k0463, k0464, k0465, k0466, k0467, k0468, k0469, k0470,
    k0471, k0472, k0473, k0474, k0476, k0477, k0478, k0479, k0480, k0481,
    k0482, k0483, k0484, k0485, k0486, k0487, k0488, k0489, k0490, k0491,
    k0492, k0493, k0495, k0496, k0499, k0502, k0503, k0504, k0505, k0506,
    k0507, k0508, k0509, k0510, k0511, k0512, k0513, k0514, k0515, k0516,
    k0519, k0520, k0523, k0524, k0527, k0528, k0531,
)
from .motore_05 import (
    s1007, s1008, s1009, s1010, s1015, s1020, s1025, s1030, s1035, s1040,
    s1045,
)


async def s0667(r):
    # automazione Automazione VMC Master > 4 choose 96 > 2 default > 0 default > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0668(r):
    # automazione Automazione VMC Master > 4 choose 97
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_black_out')]})


async def s0669(r):
    # automazione Automazione VMC Master > 4 choose 98
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_black_out')]}, alias='Spia Black-Out del Calendario OFF (il ritorno della corrente si gestisce una sola volta)')
    if not r.passo_condizione(k0375, 'Interruttore del Calendario acceso, VMC ON-Line e velocità della VMC disponibile'):
        return
    r.verifica()
    if r.prova((k0329, )):
        await r.sotto(s0670)
    r.verifica()
    if r.prova((k0376, )):
        await r.sotto(s0671)
    r.verifica()
    if r.prova((k0377, )):
        await r.sotto(s0672)
    elif r.prova((k0378, )):
        await r.sotto(s0673)


async def s0670(r):
    # automazione Automazione VMC Master > 4 choose 98 > 2 then
    c, V = r.c, r.V
    r.verifica()
    raise Ferma("Velocità scelta dall'utente dopo il ritorno della corrente mantenuta (la Fascia non riparte)")


async def s0671(r):
    # automazione Automazione VMC Master > 4 choose 98 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_comando_non_eseguito')]})
    r.verifica()
    raise Ferma("Fascia rimandata alla fine dell'allerta Congelamento o Δ Temp.")


async def s0672(r):
    # automazione Automazione VMC Master > 4 choose 98 > 4 choose 0
    c, V = r.c, r.V
    await r.servizio(c.N('script.vmc_master_calendario_fascia_1_on'), {})


async def s0673(r):
    # automazione Automazione VMC Master > 4 choose 98 > 4 choose 1
    c, V = r.c, r.V
    await r.servizio(c.N('script.vmc_master_calendario_fascia_2_on'), {})


async def s0674(r):
    # automazione Automazione VMC Master > 4 choose 99
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_black_out')]}, alias='Spia Black-Out del Calendario OFF (il ritorno della corrente si gestisce una sola volta)')
    r.verifica()
    if r.prova((k0380, )):
        await r.sotto(s0675)
    if not r.passo_condizione(k0375, 'Interruttore del Calendario acceso, VMC ON-Line e velocità della VMC disponibile'):
        return
    r.verifica()
    if r.prova((k0376, )):
        await r.sotto(s0676)
    r.verifica()
    if r.prova((k0377, )):
        await r.sotto(s0677)
    elif r.prova((k0378, )):
        await r.sotto(s0678)


async def s0675(r):
    # automazione Automazione VMC Master > 4 choose 99 > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_black_out')]})
    r.verifica()
    raise Ferma('Ritorno della Fascia lasciato alla Spia Black-Out del Calendario (velocità non ancora leggibile)')


async def s0676(r):
    # automazione Automazione VMC Master > 4 choose 99 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_comando_non_eseguito')]})
    r.verifica()
    raise Ferma("Fascia rimandata alla fine dell'allerta Congelamento o Δ Temp.")


async def s0677(r):
    # automazione Automazione VMC Master > 4 choose 99 > 4 choose 0
    c, V = r.c, r.V
    await r.servizio(c.N('script.vmc_master_calendario_fascia_1_on'), {})


async def s0678(r):
    # automazione Automazione VMC Master > 4 choose 99 > 4 choose 1
    c, V = r.c, r.V
    await r.servizio(c.N('script.vmc_master_calendario_fascia_2_on'), {})


async def s0679(r):
    # automazione Automazione VMC Master > 4 choose 100
    c, V = r.c, r.V
    r.variabili({'comando_non_eseguito_dalle': Modello(M.m0670)}, alias='Memorizza quando il Calendario non ha potuto comandare la VMC (accensione della Spia Comando non eseguito del Calendario)')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_comando_non_eseguito')]}, alias='Spia Comando non eseguito del Calendario OFF (il ritorno della VMC si gestisce una sola volta)')
    if not r.passo_condizione(k0383, "VMC ON-Line senza Black-Out del Calendario e velocità della VMC disponibile (l'interruttore del Calendario serve solo per far ripartire la Fascia: la Velocità 0, o 1, dello spegnimento del Calendario si ripete anche spento)"):
        return
    r.verifica()
    if r.prova((k0377, k0384, )):
        await r.sotto(s0680)
    elif r.prova((k0378, k0384, )):
        await r.sotto(s0681)
    elif r.prova((k0385, k0386, k0387, k0388, )):
        await r.sotto(s0682)
    elif r.prova((k0385, k0386, k0387, k0389, )):
        await r.sotto(s0687)


async def s0680(r):
    # automazione Automazione VMC Master > 4 choose 100 > 3 choose 0
    c, V = r.c, r.V
    await r.servizio(c.N('script.vmc_master_calendario_fascia_1_on'), {'comando_non_eseguito_dalle': Modello(M.m0672)}, alias='Lo script della Fascia riparte solo se la velocità della VMC non è cambiata da quando la Fascia non ha potuto comandarla (controllo dopo i 5 s dello script, con le letture già aggiornate)')


async def s0681(r):
    # automazione Automazione VMC Master > 4 choose 100 > 3 choose 1
    c, V = r.c, r.V
    await r.servizio(c.N('script.vmc_master_calendario_fascia_2_on'), {'comando_non_eseguito_dalle': Modello(M.m0672)}, alias='Lo script della Fascia riparte solo se la velocità della VMC non è cambiata da quando la Fascia non ha potuto comandarla (controllo dopo i 5 s dello script, con le letture già aggiornate)')


async def s0682(r):
    # automazione Automazione VMC Master > 4 choose 100 > 3 choose 2
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0683, (k0313, ))
    r.verifica()
    if r.prova((k0314, )):
        await r.sotto(s0685)
    r.verifica()
    if r.prova((k0315, )):
        await r.sotto(s0686)


async def s0683(r):
    # automazione Automazione VMC Master > 4 choose 100 > 3 choose 2 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0425), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s0684)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0432), 'milliseconds': 0})


async def s0684(r):
    # automazione Automazione VMC Master > 4 choose 100 > 3 choose 2 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0685(r):
    # automazione Automazione VMC Master > 4 choose 100 > 3 choose 2 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s0686(r):
    # automazione Automazione VMC Master > 4 choose 100 > 3 choose 2 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_comando_non_eseguito')]})


async def s0687(r):
    # automazione Automazione VMC Master > 4 choose 100 > 3 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')]}, alias='Memorie di velocità degli Inquinanti OFF (una velocità memorizzata sulla lettura vecchia, mentre la velocità non si leggeva, non vale) come nello spegnimento del Calendario')
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')]}, alias='Spia Inquinanti, memoria della partenza da Velocità 0 e memorie Velocità 1 Inquinanti e PdR ON come nello spegnimento del Calendario: a fine Inquinanti la VMC torna a Velocità 0')
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0688, (k0309, ))
    r.verifica()
    if r.prova((k0310, )):
        await r.sotto(s0690)
    r.verifica()
    if r.prova((k0311, )):
        await r.sotto(s0691)


async def s0688(r):
    # automazione Automazione VMC Master > 4 choose 100 > 3 choose 3 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0425), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s0689)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0432), 'milliseconds': 0})


async def s0689(r):
    # automazione Automazione VMC Master > 4 choose 100 > 3 choose 3 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0690(r):
    # automazione Automazione VMC Master > 4 choose 100 > 3 choose 3 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s0691(r):
    # automazione Automazione VMC Master > 4 choose 100 > 3 choose 3 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_comando_non_eseguito')]})


async def s0692(r):
    # automazione Automazione VMC Master > 4 choose 101
    c, V = r.c, r.V
    r.variabili({'comando_non_eseguito': Modello(M.m0678), 'velocita_del_comando': Modello(M.m0679), 'comando_non_eseguito_dalle': Modello(M.m0680), 'comando_vmc': Modello(M.m0681)}, alias='Velocità del comando non eseguito e ora in cui il ciclo di conferma si è fermato')
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias='Comando non eseguito cancellato (il ritorno della velocità si gestisce una sola volta)')
    if not r.passo_condizione(k0391, "VMC ON-Line senza Black-Out del Calendario (con il Black-Out la Fascia riparte dal ritorno della corrente e le allerte dopo di lei), velocità disponibile, diversa da quella del comando e non cambiata da quando il comando non è stato eseguito (scelta dell'utente, altro comando o Fascia ripartita prima: il trigger aspetta il comando del Calendario in sospeso, salvo con Congelamento o Δ Temp. in corso, che hanno la precedenza)"):
        return
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0693, (k0392, ))
    r.verifica()
    if r.prova((k0393, )):
        await r.sotto(s0695)
    else:
        await r.sotto(s0696)


async def s0693(r):
    # automazione Automazione VMC Master > 4 choose 101 > 4 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0425), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(Modello(M.m0611), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s0694)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0432), 'milliseconds': 0})


async def s0694(r):
    # automazione Automazione VMC Master > 4 choose 101 > 4 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0695(r):
    # automazione Automazione VMC Master > 4 choose 101 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0684)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0696(r):
    # automazione Automazione VMC Master > 4 choose 101 > 5 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0697(r):
    # automazione Automazione VMC Master > 4 choose 102
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1')]})
    await r.servizio(c.N('script.vmc_master_calendario_fascia_1_on'), {})


async def s0698(r):
    # automazione Automazione VMC Master > 4 choose 103
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1')]})
    r.variabili({'black_out_durante_la_fascia': Modello(M.m0686)}, alias='Memorizza se la Spia Black-Out del Calendario è accesa (Black-Out durante la Fascia, finita prima del ritorno della corrente): la spengono le spie azzerate a fine Fascia')
    if not r.passo_condizione(k0396, 'Allerta a cavallo delle due fasce: se la 2° Fascia di Lunedì è già in corso non si ferma la VMC (la comanda la 2° Fascia) e non si azzerano le spie: si evita il comando Velocità 0 subito seguito dalla velocità della 2° Fascia'):
        return
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0699, (k0313, ))
    await r.servizio(c.N('script.vmc_master_calendario_fascia_1_o_2_off'), {})
    r.verifica()
    if r.prova((k0314, )):
        await r.sotto(s0701)
    r.verifica()
    if r.prova((k0315, )):
        await r.sotto(s0702)
    r.verifica()
    if r.prova((k0397, )):
        await r.sotto(s0703)


async def s0699(r):
    # automazione Automazione VMC Master > 4 choose 103 > 4 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0425), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s0700)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0432), 'milliseconds': 0})


async def s0700(r):
    # automazione Automazione VMC Master > 4 choose 103 > 4 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0701(r):
    # automazione Automazione VMC Master > 4 choose 103 > 6 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s0702(r):
    # automazione Automazione VMC Master > 4 choose 103 > 7 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_comando_non_eseguito')]})


async def s0703(r):
    # automazione Automazione VMC Master > 4 choose 103 > 8 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc')]})


async def s0704(r):
    # automazione Automazione VMC Master > 4 choose 104
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2')]})
    await r.servizio(c.N('script.vmc_master_calendario_fascia_2_on'), {})


async def s0705(r):
    # automazione Automazione VMC Master > 4 choose 105
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2')]})
    r.variabili({'black_out_durante_la_fascia': Modello(M.m0686)}, alias='Memorizza se la Spia Black-Out del Calendario è accesa (Black-Out durante la Fascia, finita prima del ritorno della corrente): la spengono le spie azzerate a fine Fascia')
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0706, (k0313, ))
    await r.servizio(c.N('script.vmc_master_calendario_fascia_1_o_2_off'), {})
    r.verifica()
    if r.prova((k0314, )):
        await r.sotto(s0708)
    r.verifica()
    if r.prova((k0315, )):
        await r.sotto(s0709)
    r.verifica()
    if r.prova((k0397, )):
        await r.sotto(s0710)


async def s0706(r):
    # automazione Automazione VMC Master > 4 choose 105 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0425), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s0707)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0432), 'milliseconds': 0})


async def s0707(r):
    # automazione Automazione VMC Master > 4 choose 105 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0708(r):
    # automazione Automazione VMC Master > 4 choose 105 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s0709(r):
    # automazione Automazione VMC Master > 4 choose 105 > 6 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_comando_non_eseguito')]})


async def s0710(r):
    # automazione Automazione VMC Master > 4 choose 105 > 7 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc')]})


async def s0711(r):
    # automazione Automazione VMC Master > 4 choose 106
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_martedi_1')]})
    await r.servizio(c.N('script.vmc_master_calendario_fascia_1_on'), {})


async def s0712(r):
    # automazione Automazione VMC Master > 4 choose 107
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_martedi_1')]})
    r.variabili({'black_out_durante_la_fascia': Modello(M.m0686)}, alias='Memorizza se la Spia Black-Out del Calendario è accesa (Black-Out durante la Fascia, finita prima del ritorno della corrente): la spengono le spie azzerate a fine Fascia')
    if not r.passo_condizione(k0402, 'Allerta a cavallo delle due fasce: se la 2° Fascia di Martedì è già in corso non si ferma la VMC (la comanda la 2° Fascia) e non si azzerano le spie: si evita il comando Velocità 0 subito seguito dalla velocità della 2° Fascia'):
        return
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0713, (k0313, ))
    await r.servizio(c.N('script.vmc_master_calendario_fascia_1_o_2_off'), {})
    r.verifica()
    if r.prova((k0314, )):
        await r.sotto(s0715)
    r.verifica()
    if r.prova((k0315, )):
        await r.sotto(s0716)
    r.verifica()
    if r.prova((k0397, )):
        await r.sotto(s0717)


async def s0713(r):
    # automazione Automazione VMC Master > 4 choose 107 > 4 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0425), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s0714)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0432), 'milliseconds': 0})


async def s0714(r):
    # automazione Automazione VMC Master > 4 choose 107 > 4 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0715(r):
    # automazione Automazione VMC Master > 4 choose 107 > 6 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s0716(r):
    # automazione Automazione VMC Master > 4 choose 107 > 7 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_comando_non_eseguito')]})


async def s0717(r):
    # automazione Automazione VMC Master > 4 choose 107 > 8 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc')]})


async def s0718(r):
    # automazione Automazione VMC Master > 4 choose 108
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_martedi_2')]})
    await r.servizio(c.N('script.vmc_master_calendario_fascia_2_on'), {})


async def s0719(r):
    # automazione Automazione VMC Master > 4 choose 109
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_martedi_2')]})
    r.variabili({'black_out_durante_la_fascia': Modello(M.m0686)}, alias='Memorizza se la Spia Black-Out del Calendario è accesa (Black-Out durante la Fascia, finita prima del ritorno della corrente): la spengono le spie azzerate a fine Fascia')
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0720, (k0313, ))
    await r.servizio(c.N('script.vmc_master_calendario_fascia_1_o_2_off'), {})
    r.verifica()
    if r.prova((k0314, )):
        await r.sotto(s0722)
    r.verifica()
    if r.prova((k0315, )):
        await r.sotto(s0723)
    r.verifica()
    if r.prova((k0397, )):
        await r.sotto(s0724)


async def s0720(r):
    # automazione Automazione VMC Master > 4 choose 109 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0425), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s0721)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0432), 'milliseconds': 0})


async def s0721(r):
    # automazione Automazione VMC Master > 4 choose 109 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0722(r):
    # automazione Automazione VMC Master > 4 choose 109 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s0723(r):
    # automazione Automazione VMC Master > 4 choose 109 > 6 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_comando_non_eseguito')]})


async def s0724(r):
    # automazione Automazione VMC Master > 4 choose 109 > 7 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc')]})


async def s0725(r):
    # automazione Automazione VMC Master > 4 choose 110
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1')]})
    await r.servizio(c.N('script.vmc_master_calendario_fascia_1_on'), {})


async def s0726(r):
    # automazione Automazione VMC Master > 4 choose 111
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1')]})
    r.variabili({'black_out_durante_la_fascia': Modello(M.m0686)}, alias='Memorizza se la Spia Black-Out del Calendario è accesa (Black-Out durante la Fascia, finita prima del ritorno della corrente): la spengono le spie azzerate a fine Fascia')
    if not r.passo_condizione(k0407, 'Allerta a cavallo delle due fasce: se la 2° Fascia di Mercoledì è già in corso non si ferma la VMC (la comanda la 2° Fascia) e non si azzerano le spie: si evita il comando Velocità 0 subito seguito dalla velocità della 2° Fascia'):
        return
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0727, (k0313, ))
    await r.servizio(c.N('script.vmc_master_calendario_fascia_1_o_2_off'), {})
    r.verifica()
    if r.prova((k0314, )):
        await r.sotto(s0729)
    r.verifica()
    if r.prova((k0315, )):
        await r.sotto(s0730)
    r.verifica()
    if r.prova((k0397, )):
        await r.sotto(s0731)


async def s0727(r):
    # automazione Automazione VMC Master > 4 choose 111 > 4 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0425), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s0728)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0432), 'milliseconds': 0})


async def s0728(r):
    # automazione Automazione VMC Master > 4 choose 111 > 4 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0729(r):
    # automazione Automazione VMC Master > 4 choose 111 > 6 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s0730(r):
    # automazione Automazione VMC Master > 4 choose 111 > 7 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_comando_non_eseguito')]})


async def s0731(r):
    # automazione Automazione VMC Master > 4 choose 111 > 8 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc')]})


async def s0732(r):
    # automazione Automazione VMC Master > 4 choose 112
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2')]})
    await r.servizio(c.N('script.vmc_master_calendario_fascia_2_on'), {})


async def s0733(r):
    # automazione Automazione VMC Master > 4 choose 113
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2')]})
    r.variabili({'black_out_durante_la_fascia': Modello(M.m0686)}, alias='Memorizza se la Spia Black-Out del Calendario è accesa (Black-Out durante la Fascia, finita prima del ritorno della corrente): la spengono le spie azzerate a fine Fascia')
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0734, (k0313, ))
    await r.servizio(c.N('script.vmc_master_calendario_fascia_1_o_2_off'), {})
    r.verifica()
    if r.prova((k0314, )):
        await r.sotto(s0736)
    r.verifica()
    if r.prova((k0315, )):
        await r.sotto(s0737)
    r.verifica()
    if r.prova((k0397, )):
        await r.sotto(s0738)


async def s0734(r):
    # automazione Automazione VMC Master > 4 choose 113 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0425), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s0735)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0432), 'milliseconds': 0})


async def s0735(r):
    # automazione Automazione VMC Master > 4 choose 113 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0736(r):
    # automazione Automazione VMC Master > 4 choose 113 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s0737(r):
    # automazione Automazione VMC Master > 4 choose 113 > 6 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_comando_non_eseguito')]})


async def s0738(r):
    # automazione Automazione VMC Master > 4 choose 113 > 7 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc')]})


async def s0739(r):
    # automazione Automazione VMC Master > 4 choose 114
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1')]})
    await r.servizio(c.N('script.vmc_master_calendario_fascia_1_on'), {})


async def s0740(r):
    # automazione Automazione VMC Master > 4 choose 115
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1')]})
    r.variabili({'black_out_durante_la_fascia': Modello(M.m0686)}, alias='Memorizza se la Spia Black-Out del Calendario è accesa (Black-Out durante la Fascia, finita prima del ritorno della corrente): la spengono le spie azzerate a fine Fascia')
    if not r.passo_condizione(k0412, 'Allerta a cavallo delle due fasce: se la 2° Fascia di Giovedì è già in corso non si ferma la VMC (la comanda la 2° Fascia) e non si azzerano le spie: si evita il comando Velocità 0 subito seguito dalla velocità della 2° Fascia'):
        return
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0741, (k0313, ))
    await r.servizio(c.N('script.vmc_master_calendario_fascia_1_o_2_off'), {})
    r.verifica()
    if r.prova((k0314, )):
        await r.sotto(s0743)
    r.verifica()
    if r.prova((k0315, )):
        await r.sotto(s0744)
    r.verifica()
    if r.prova((k0397, )):
        await r.sotto(s0745)


async def s0741(r):
    # automazione Automazione VMC Master > 4 choose 115 > 4 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0425), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s0742)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0432), 'milliseconds': 0})


async def s0742(r):
    # automazione Automazione VMC Master > 4 choose 115 > 4 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0743(r):
    # automazione Automazione VMC Master > 4 choose 115 > 6 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s0744(r):
    # automazione Automazione VMC Master > 4 choose 115 > 7 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_comando_non_eseguito')]})


async def s0745(r):
    # automazione Automazione VMC Master > 4 choose 115 > 8 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc')]})


async def s0746(r):
    # automazione Automazione VMC Master > 4 choose 116
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2')]})
    await r.servizio(c.N('script.vmc_master_calendario_fascia_2_on'), {})


async def s0747(r):
    # automazione Automazione VMC Master > 4 choose 117
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2')]})
    r.variabili({'black_out_durante_la_fascia': Modello(M.m0686)}, alias='Memorizza se la Spia Black-Out del Calendario è accesa (Black-Out durante la Fascia, finita prima del ritorno della corrente): la spengono le spie azzerate a fine Fascia')
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0748, (k0313, ))
    await r.servizio(c.N('script.vmc_master_calendario_fascia_1_o_2_off'), {})
    r.verifica()
    if r.prova((k0314, )):
        await r.sotto(s0750)
    r.verifica()
    if r.prova((k0315, )):
        await r.sotto(s0751)
    r.verifica()
    if r.prova((k0397, )):
        await r.sotto(s0752)


async def s0748(r):
    # automazione Automazione VMC Master > 4 choose 117 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0425), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s0749)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0432), 'milliseconds': 0})


async def s0749(r):
    # automazione Automazione VMC Master > 4 choose 117 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0750(r):
    # automazione Automazione VMC Master > 4 choose 117 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s0751(r):
    # automazione Automazione VMC Master > 4 choose 117 > 6 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_comando_non_eseguito')]})


async def s0752(r):
    # automazione Automazione VMC Master > 4 choose 117 > 7 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc')]})


async def s0753(r):
    # automazione Automazione VMC Master > 4 choose 118
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1')]})
    await r.servizio(c.N('script.vmc_master_calendario_fascia_1_on'), {})


async def s0754(r):
    # automazione Automazione VMC Master > 4 choose 119
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1')]})
    r.variabili({'black_out_durante_la_fascia': Modello(M.m0686)}, alias='Memorizza se la Spia Black-Out del Calendario è accesa (Black-Out durante la Fascia, finita prima del ritorno della corrente): la spengono le spie azzerate a fine Fascia')
    if not r.passo_condizione(k0417, 'Allerta a cavallo delle due fasce: se la 2° Fascia di Venerdì è già in corso non si ferma la VMC (la comanda la 2° Fascia) e non si azzerano le spie: si evita il comando Velocità 0 subito seguito dalla velocità della 2° Fascia'):
        return
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0755, (k0313, ))
    await r.servizio(c.N('script.vmc_master_calendario_fascia_1_o_2_off'), {})
    r.verifica()
    if r.prova((k0314, )):
        await r.sotto(s0757)
    r.verifica()
    if r.prova((k0315, )):
        await r.sotto(s0758)
    r.verifica()
    if r.prova((k0397, )):
        await r.sotto(s0759)


async def s0755(r):
    # automazione Automazione VMC Master > 4 choose 119 > 4 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0425), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s0756)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0432), 'milliseconds': 0})


async def s0756(r):
    # automazione Automazione VMC Master > 4 choose 119 > 4 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0757(r):
    # automazione Automazione VMC Master > 4 choose 119 > 6 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s0758(r):
    # automazione Automazione VMC Master > 4 choose 119 > 7 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_comando_non_eseguito')]})


async def s0759(r):
    # automazione Automazione VMC Master > 4 choose 119 > 8 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc')]})


async def s0760(r):
    # automazione Automazione VMC Master > 4 choose 120
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2')]})
    await r.servizio(c.N('script.vmc_master_calendario_fascia_2_on'), {})


async def s0761(r):
    # automazione Automazione VMC Master > 4 choose 121
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2')]})
    r.variabili({'black_out_durante_la_fascia': Modello(M.m0686)}, alias='Memorizza se la Spia Black-Out del Calendario è accesa (Black-Out durante la Fascia, finita prima del ritorno della corrente): la spengono le spie azzerate a fine Fascia')
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0762, (k0313, ))
    await r.servizio(c.N('script.vmc_master_calendario_fascia_1_o_2_off'), {})
    r.verifica()
    if r.prova((k0314, )):
        await r.sotto(s0764)
    r.verifica()
    if r.prova((k0315, )):
        await r.sotto(s0765)
    r.verifica()
    if r.prova((k0397, )):
        await r.sotto(s0766)


async def s0762(r):
    # automazione Automazione VMC Master > 4 choose 121 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0425), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s0763)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0432), 'milliseconds': 0})


async def s0763(r):
    # automazione Automazione VMC Master > 4 choose 121 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0764(r):
    # automazione Automazione VMC Master > 4 choose 121 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s0765(r):
    # automazione Automazione VMC Master > 4 choose 121 > 6 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_comando_non_eseguito')]})


async def s0766(r):
    # automazione Automazione VMC Master > 4 choose 121 > 7 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc')]})


async def s0767(r):
    # automazione Automazione VMC Master > 4 choose 122
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_sabato_1')]})
    await r.servizio(c.N('script.vmc_master_calendario_fascia_1_on'), {})


async def s0768(r):
    # automazione Automazione VMC Master > 4 choose 123
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_sabato_1')]})
    r.variabili({'black_out_durante_la_fascia': Modello(M.m0686)}, alias='Memorizza se la Spia Black-Out del Calendario è accesa (Black-Out durante la Fascia, finita prima del ritorno della corrente): la spengono le spie azzerate a fine Fascia')
    if not r.passo_condizione(k0422, 'Allerta a cavallo delle due fasce: se la 2° Fascia di Sabato è già in corso non si ferma la VMC (la comanda la 2° Fascia) e non si azzerano le spie: si evita il comando Velocità 0 subito seguito dalla velocità della 2° Fascia'):
        return
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0769, (k0313, ))
    await r.servizio(c.N('script.vmc_master_calendario_fascia_1_o_2_off'), {})
    r.verifica()
    if r.prova((k0314, )):
        await r.sotto(s0771)
    r.verifica()
    if r.prova((k0315, )):
        await r.sotto(s0772)
    r.verifica()
    if r.prova((k0397, )):
        await r.sotto(s0773)


async def s0769(r):
    # automazione Automazione VMC Master > 4 choose 123 > 4 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0425), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s0770)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0432), 'milliseconds': 0})


async def s0770(r):
    # automazione Automazione VMC Master > 4 choose 123 > 4 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0771(r):
    # automazione Automazione VMC Master > 4 choose 123 > 6 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s0772(r):
    # automazione Automazione VMC Master > 4 choose 123 > 7 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_comando_non_eseguito')]})


async def s0773(r):
    # automazione Automazione VMC Master > 4 choose 123 > 8 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc')]})


async def s0774(r):
    # automazione Automazione VMC Master > 4 choose 124
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_sabato_2')]})
    await r.servizio(c.N('script.vmc_master_calendario_fascia_2_on'), {})


async def s0775(r):
    # automazione Automazione VMC Master > 4 choose 125
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_sabato_2')]})
    r.variabili({'black_out_durante_la_fascia': Modello(M.m0686)}, alias='Memorizza se la Spia Black-Out del Calendario è accesa (Black-Out durante la Fascia, finita prima del ritorno della corrente): la spengono le spie azzerate a fine Fascia')
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0776, (k0313, ))
    await r.servizio(c.N('script.vmc_master_calendario_fascia_1_o_2_off'), {})
    r.verifica()
    if r.prova((k0314, )):
        await r.sotto(s0778)
    r.verifica()
    if r.prova((k0315, )):
        await r.sotto(s0779)
    r.verifica()
    if r.prova((k0397, )):
        await r.sotto(s0780)


async def s0776(r):
    # automazione Automazione VMC Master > 4 choose 125 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0425), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s0777)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0432), 'milliseconds': 0})


async def s0777(r):
    # automazione Automazione VMC Master > 4 choose 125 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0778(r):
    # automazione Automazione VMC Master > 4 choose 125 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s0779(r):
    # automazione Automazione VMC Master > 4 choose 125 > 6 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_comando_non_eseguito')]})


async def s0780(r):
    # automazione Automazione VMC Master > 4 choose 125 > 7 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc')]})


async def s0781(r):
    # automazione Automazione VMC Master > 4 choose 126
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_domenica_1')]})
    await r.servizio(c.N('script.vmc_master_calendario_fascia_1_on'), {})


async def s0782(r):
    # automazione Automazione VMC Master > 4 choose 127
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_domenica_1')]})
    r.variabili({'black_out_durante_la_fascia': Modello(M.m0686)}, alias='Memorizza se la Spia Black-Out del Calendario è accesa (Black-Out durante la Fascia, finita prima del ritorno della corrente): la spengono le spie azzerate a fine Fascia')
    if not r.passo_condizione(k0427, 'Allerta a cavallo delle due fasce: se la 2° Fascia di Domenica è già in corso non si ferma la VMC (la comanda la 2° Fascia) e non si azzerano le spie: si evita il comando Velocità 0 subito seguito dalla velocità della 2° Fascia'):
        return
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0783, (k0313, ))
    await r.servizio(c.N('script.vmc_master_calendario_fascia_1_o_2_off'), {})
    r.verifica()
    if r.prova((k0314, )):
        await r.sotto(s0785)
    r.verifica()
    if r.prova((k0315, )):
        await r.sotto(s0786)
    r.verifica()
    if r.prova((k0397, )):
        await r.sotto(s0787)


async def s0783(r):
    # automazione Automazione VMC Master > 4 choose 127 > 4 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0425), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s0784)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0432), 'milliseconds': 0})


async def s0784(r):
    # automazione Automazione VMC Master > 4 choose 127 > 4 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0785(r):
    # automazione Automazione VMC Master > 4 choose 127 > 6 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s0786(r):
    # automazione Automazione VMC Master > 4 choose 127 > 7 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_comando_non_eseguito')]})


async def s0787(r):
    # automazione Automazione VMC Master > 4 choose 127 > 8 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc')]})


async def s0788(r):
    # automazione Automazione VMC Master > 4 choose 128
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_domenica_2')]})
    await r.servizio(c.N('script.vmc_master_calendario_fascia_2_on'), {})


async def s0789(r):
    # automazione Automazione VMC Master > 4 choose 129
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_domenica_2')]})
    r.variabili({'black_out_durante_la_fascia': Modello(M.m0686)}, alias='Memorizza se la Spia Black-Out del Calendario è accesa (Black-Out durante la Fascia, finita prima del ritorno della corrente): la spengono le spie azzerate a fine Fascia')
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0790, (k0313, ))
    await r.servizio(c.N('script.vmc_master_calendario_fascia_1_o_2_off'), {})
    r.verifica()
    if r.prova((k0314, )):
        await r.sotto(s0792)
    r.verifica()
    if r.prova((k0315, )):
        await r.sotto(s0793)
    r.verifica()
    if r.prova((k0397, )):
        await r.sotto(s0794)


async def s0790(r):
    # automazione Automazione VMC Master > 4 choose 129 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0425), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s0791)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0432), 'milliseconds': 0})


async def s0791(r):
    # automazione Automazione VMC Master > 4 choose 129 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0792(r):
    # automazione Automazione VMC Master > 4 choose 129 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s0793(r):
    # automazione Automazione VMC Master > 4 choose 129 > 6 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_calendario_comando_non_eseguito')]})


async def s0794(r):
    # automazione Automazione VMC Master > 4 choose 129 > 7 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc')]})


async def s0795(r):
    # automazione Automazione VMC Master > 4 choose 130
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_rimuovi_caratteri_di_ritorno'), {})
    await r.servizio(c.N('shell_command.vmc_master_cambia_nome'), {}, alias='Chiama il Servizio per Cambiare nome alla VMC')
    await r.pausa(timedelta(days=0, seconds=4, microseconds=0))
    await r.servizio('homeassistant.update_entity', {}, {'entity_id': [c.N('sensor.vmc_master_nome')]})
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('text.vmc_master_nome_da_inserire')]})


async def s0796(r):
    # automazione Automazione VMC Master > 4 choose 131
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_opzioni_accendi_spegni_avvisi_spia')]})


async def s0797(r):
    # automazione Automazione VMC Master > 4 choose 132
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_opzioni_accendi_spegni_avvisi_spia')]})


async def s0798(r):
    # automazione Automazione VMC Master > 4 choose 133
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_popup_versione_corrente_vs_repository')]})


async def s0799(r):
    # automazione Automazione VMC Master > 4 choose 134
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_popup_versione_corrente_vs_repository')]})


async def s0800(r):
    # automazione Automazione VMC Master > 4 choose 135
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0437, )):
        await r.sotto(s0801)
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc')]})
    r.verifica()
    if r.prova((k0440, )):
        await r.sotto(s0802)
    elif r.prova((k0446, )):
        await r.sotto(s0807)
    elif r.prova((k0450, )):
        await r.sotto(s0815)
    elif r.prova((k0454, )):
        await r.sotto(s0823)
    elif r.prova((k0458, )):
        await r.sotto(s0831)
    elif r.prova((k0462, )):
        await r.sotto(s0839)
    elif r.prova((k0465, )):
        await r.sotto(s0847)
    elif r.prova((k0466, )):
        await r.sotto(s0852)
    elif r.prova((k0467, )):
        await r.sotto(s0857)
    elif r.prova((k0468, )):
        await r.sotto(s0858)
    elif r.prova((k0469, )):
        await r.sotto(s0859)
    elif r.prova((k0471, )):
        await r.sotto(s0860)
    elif r.prova((k0472, k0473, )):
        await r.sotto(s0862)
    elif r.prova((k0474, k0473, )):
        await r.sotto(s0867)


async def s0801(r):
    # automazione Automazione VMC Master > 4 choose 135 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')]})


async def s0802(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 0
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma; la Velocità 0 anche se scelta nello stesso decimo di secondo del comando, poi la VMC resta a Velocità 0 e valgono le regole della Velocità 0 scelta durante l'allerta) [Foglio Logiche A21, A27]")
    r.verifica()
    await r.ripeti_finche(s0803, (k0438, ))
    r.verifica()
    if r.prova((k0439, )):
        await r.sotto(s0805)
    else:
        await r.sotto(s0806)


async def s0803(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0425), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s0804)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0432), 'milliseconds': 0})


async def s0804(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0805(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0518)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0806(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 0 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0807(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s0808, (k0443, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma; la Velocità 0 anche se scelta nello stesso decimo di secondo del comando, poi la VMC resta a Velocità 0 e valgono le regole della Velocità 0 scelta durante l'allerta) [Foglio Logiche A21, A27]")
    r.verifica()
    await r.ripeti_finche(s0811, (k0444, ))
    r.verifica()
    if r.prova((k0445, )):
        await r.sotto(s0813)
    else:
        await r.sotto(s0814)


async def s0808(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 1 > 0 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')]})
    r.verifica()
    if r.prova((k0441, k0442, )):
        await r.sotto(s0809)
    else:
        await r.sotto(s0810)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0809(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 1 > 0 repeat > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio')]})


async def s0810(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 1 > 0 repeat > 1 else
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio')]})


async def s0811(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 1 > 2 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0425), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s0812)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0432), 'milliseconds': 0})


async def s0812(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 1 > 2 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0813(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 1 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0525)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0814(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 1 > 3 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0815(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s0816, (k0447, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma; la Velocità 0 anche se scelta nello stesso decimo di secondo del comando, poi la VMC resta a Velocità 0 e valgono le regole della Velocità 0 scelta durante l'allerta) [Foglio Logiche A21, A27]")
    r.verifica()
    await r.ripeti_finche(s0819, (k0448, ))
    r.verifica()
    if r.prova((k0449, )):
        await r.sotto(s0821)
    else:
        await r.sotto(s0822)


async def s0816(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 2 > 0 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')]})
    r.verifica()
    if r.prova((k0441, k0442, )):
        await r.sotto(s0817)
    else:
        await r.sotto(s0818)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0817(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 2 > 0 repeat > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio')]})


async def s0818(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 2 > 0 repeat > 1 else
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio')]})


async def s0819(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 2 > 2 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0425), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s0820)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0432), 'milliseconds': 0})


async def s0820(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 2 > 2 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0821(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 2 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0528)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0822(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 2 > 3 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0823(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s0824, (k0451, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma; la Velocità 0 anche se scelta nello stesso decimo di secondo del comando, poi la VMC resta a Velocità 0 e valgono le regole della Velocità 0 scelta durante l'allerta) [Foglio Logiche A21, A27]")
    r.verifica()
    await r.ripeti_finche(s0827, (k0452, ))
    r.verifica()
    if r.prova((k0453, )):
        await r.sotto(s0829)
    else:
        await r.sotto(s0830)


async def s0824(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 3 > 0 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc')]})
    r.verifica()
    if r.prova((k0441, k0442, )):
        await r.sotto(s0825)
    else:
        await r.sotto(s0826)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0825(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 3 > 0 repeat > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio')]})


async def s0826(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 3 > 0 repeat > 1 else
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio')]})


async def s0827(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 3 > 2 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0425), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s0828)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0432), 'milliseconds': 0})


async def s0828(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 3 > 2 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0829(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 3 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0531)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0830(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 3 > 3 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0831(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 4
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s0832, (k0455, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma; la Velocità 0 anche se scelta nello stesso decimo di secondo del comando, poi la VMC resta a Velocità 0 e valgono le regole della Velocità 0 scelta durante l'allerta) [Foglio Logiche A21, A27]")
    r.verifica()
    await r.ripeti_finche(s0835, (k0456, ))
    r.verifica()
    if r.prova((k0457, )):
        await r.sotto(s0837)
    else:
        await r.sotto(s0838)


async def s0832(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 4 > 0 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc')]})
    r.verifica()
    if r.prova((k0441, k0442, )):
        await r.sotto(s0833)
    else:
        await r.sotto(s0834)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0833(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 4 > 0 repeat > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')]})


async def s0834(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 4 > 0 repeat > 1 else
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')]})


async def s0835(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 4 > 2 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0425), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s0836)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0432), 'milliseconds': 0})


async def s0836(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 4 > 2 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0837(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 4 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0534)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0838(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 4 > 3 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0839(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 5
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s0840, (k0459, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma; la Velocità 0 anche se scelta nello stesso decimo di secondo del comando, poi la VMC resta a Velocità 0 e valgono le regole della Velocità 0 scelta durante l'allerta) [Foglio Logiche A21, A27]")
    r.verifica()
    await r.ripeti_finche(s0843, (k0460, ))
    r.verifica()
    if r.prova((k0461, )):
        await r.sotto(s0845)
    else:
        await r.sotto(s0846)


async def s0840(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 5 > 0 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc')]})
    r.verifica()
    if r.prova((k0441, k0442, )):
        await r.sotto(s0841)
    else:
        await r.sotto(s0842)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0841(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 5 > 0 repeat > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')]})


async def s0842(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 5 > 0 repeat > 1 else
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')]})


async def s0843(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 5 > 2 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0425), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s0844)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0432), 'milliseconds': 0})


async def s0844(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 5 > 2 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0845(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 5 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0545)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0846(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 5 > 3 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0847(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 6
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma; la Velocità 0 anche se scelta nello stesso decimo di secondo del comando, poi la VMC resta a Velocità 0 e valgono le regole della Velocità 0 scelta durante l'allerta) [Foglio Logiche A21, A27]")
    r.verifica()
    await r.ripeti_finche(s0848, (k0463, ))
    r.verifica()
    if r.prova((k0464, )):
        await r.sotto(s0850)
    else:
        await r.sotto(s0851)


async def s0848(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 6 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0425), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s0849)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0432), 'milliseconds': 0})


async def s0849(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 6 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0850(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 6 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0539)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0851(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 6 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0852(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 7
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma; la Velocità 0 anche se scelta nello stesso decimo di secondo del comando, poi la VMC resta a Velocità 0 e valgono le regole della Velocità 0 scelta durante l'allerta) [Foglio Logiche A21, A27]")
    r.verifica()
    await r.ripeti_finche(s0853, (k0438, ))
    r.verifica()
    if r.prova((k0439, )):
        await r.sotto(s0855)
    else:
        await r.sotto(s0856)


async def s0853(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 7 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0425), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s0854)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0432), 'milliseconds': 0})


async def s0854(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 7 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0855(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 7 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0518)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0856(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 7 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0857(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 8
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')]})


async def s0858(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 9
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')]})


async def s0859(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 10
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')]})


async def s0860(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 11
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')]})
    r.verifica()
    if r.prova((k0470, )):
        await r.sotto(s0861)


async def s0861(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 11 > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0862(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 12
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma; la Velocità 0 anche se scelta nello stesso decimo di secondo del comando, poi la VMC resta a Velocità 0 e valgono le regole della Velocità 0 scelta durante l'allerta) [Foglio Logiche A21, A27]")
    r.verifica()
    await r.ripeti_finche(s0863, (k0438, ))
    r.verifica()
    if r.prova((k0439, )):
        await r.sotto(s0865)
    else:
        await r.sotto(s0866)


async def s0863(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 12 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0425), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s0864)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0432), 'milliseconds': 0})


async def s0864(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 12 > 1 repeat > 3 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0865(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 12 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0518)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0866(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 12 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0867(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 13
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma; la Velocità 0 anche se scelta nello stesso decimo di secondo del comando, poi la VMC resta a Velocità 0 e valgono le regole della Velocità 0 scelta durante l'allerta) [Foglio Logiche A21, A27]")
    r.verifica()
    await r.ripeti_finche(s0868, (k0438, ))
    r.verifica()
    if r.prova((k0439, )):
        await r.sotto(s0870)
    else:
        await r.sotto(s0871)


async def s0868(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 13 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0425), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s0869)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0432), 'milliseconds': 0})


async def s0869(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 13 > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0870(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 13 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0518)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0871(r):
    # automazione Automazione VMC Master > 4 choose 135 > 2 choose 13 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0872(r):
    # automazione Automazione VMC Master > 4 choose 136
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc')]})
    r.variabili({'tasto_mai_letto_inquinanti': Modello(M.m0733)}, alias="Tasto della finestra Telecomando premuto durante l'allerta Inquinanti, dopo la memoria dell'allerta, o nell'attesa della fine, e mai letto dopo l'invio (anche senza letture registrate dopo un avvio di Home Assistant), con la VMC letta alla velocità che l'allerta tiene (riportata lì dal telecomando della VMC prima della lettura: Home Assistant non lo vede): con l'allerta partita da VMC ferma (memoria della ripresa a Velocità 0) la Velocità 1, e il tasto di una velocità diversa da 0 e 1; altrimenti la velocità memorizzata (quella in uso all'avvio o una velocità scelta e memorizzata; non la Velocità 1 o la Free Cool./Heat. con la Free Cool./Heat. sospesa o la Velocità 1 imposta da un altro ramo), e il tasto di ogni altra velocità, anche la Velocità 0 (decisione del proprietario del 16-12-2026, punto 13: la stessa regola per tutte le allerte) (vuota: nessun tasto da tenere)")
    r.verifica()
    if r.prova((k0476, )):
        await r.sotto(s0873)
    r.variabili({'vel_fine_inquinanti': Modello(M.m0001), 'velocita_1_scelta_nell_attesa': Modello(M.m0737), 'vel_ripristino_inquinanti': Modello(M.m0738), 'scelta_nell_attesa': Modello(M.m0739)}, alias="Velocità letta a fine allerta Inquinanti e velocità che il ripristino qui sotto rimanderebbe (stesso ordine delle opzioni; Free Cooling per la Free Cool./Heat. memorizzata con le spie «per programmazione» spente; vuota per la Free Cool./Heat. sospesa da un'allerta, che ha la sua ripresa, e quando nessuna opzione vale)")
    r.verifica()
    if r.prova((k0479, )):
        await r.sotto(s0874)
    r.verifica()
    if r.prova((k0482, )):
        await r.sotto(s0877)
    elif r.prova((k0483, )):
        await r.sotto(s0887)
    elif r.prova((k0484, )):
        await r.sotto(s0895)
    elif r.prova((k0485, )):
        await r.sotto(s0903)
    elif r.prova((k0486, )):
        await r.sotto(s0911)
    elif r.prova((k0487, )):
        await r.sotto(s0919)
    elif r.prova((k0488, )):
        await r.sotto(s0927)
    elif r.prova((k0493, )):
        await r.sotto(s0935)


async def s0873(r):
    # automazione Automazione VMC Master > 4 choose 136 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': Modello(M.m0734)})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': Modello(M.m0735)})


async def s0874(r):
    # automazione Automazione VMC Master > 4 choose 136 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    if r.prova((k0477, )):
        await r.sotto(s0875)
    r.verifica()
    if r.prova((k0478, )):
        await r.sotto(s0876)
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'attesa della fine dell'allerta Inquinanti mantenuta")


async def s0875(r):
    # automazione Automazione VMC Master > 4 choose 136 > 4 then > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})


async def s0876(r):
    # automazione Automazione VMC Master > 4 choose 136 > 4 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0877(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0273, )):
        await r.sotto(s0878)
    elif r.prova((k0274, )):
        await r.sotto(s0884)


async def s0878(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 0 > 0 choose 0
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0879, (k0218, ))
    r.verifica()
    if r.prova((k0219, )):
        await r.sotto(s0881)
    else:
        await r.sotto(s0882)
    r.verifica()
    if r.prova((k0220, )):
        await r.sotto(s0883)


async def s0879(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 0 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0425), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando', alias='Fine Inquinanti -> prima il comando Velocità 0, poi spegne le memorie di velocità scelta e le memorie Inquinanti (correzione O5)')
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s0880)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0432), 'milliseconds': 0})


async def s0880(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 0 > 0 choose 0 > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0881(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 0 > 0 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0497)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0882(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 0 > 0 choose 0 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0883(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 0 > 0 choose 0 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s0884(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 0 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    r.verifica()
    if r.prova((k0480, )):
        await r.sotto(s0885)
    r.verifica()
    if r.prova((k0481, )):
        await r.sotto(s0886)


async def s0885(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 0 > 0 choose 1 > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')]})


async def s0886(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 0 > 0 choose 1 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')]})


async def s0887(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 1
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0273, )):
        await r.sotto(s0888)
    elif r.prova((k0274, )):
        await r.sotto(s0894)


async def s0888(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 1 > 0 choose 0
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0889, (k0186, ))
    r.verifica()
    if r.prova((k0187, )):
        await r.sotto(s0891)
    else:
        await r.sotto(s0892)
    r.verifica()
    if r.prova((k0227, )):
        await r.sotto(s0893)


async def s0889(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 1 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0425), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s0890)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0432), 'milliseconds': 0})


async def s0890(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 1 > 0 choose 0 > 1 repeat > 3 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0891(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 1 > 0 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0518)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0892(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 1 > 0 choose 0 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0893(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 1 > 0 choose 0 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s0894(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 1 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')]})


async def s0895(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 2
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0273, )):
        await r.sotto(s0896)
    elif r.prova((k0274, )):
        await r.sotto(s0902)


async def s0896(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 2 > 0 choose 0
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0897, (k0193, ))
    r.verifica()
    if r.prova((k0194, )):
        await r.sotto(s0899)
    else:
        await r.sotto(s0900)
    r.verifica()
    if r.prova((k0231, )):
        await r.sotto(s0901)


async def s0897(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 2 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0425), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s0898)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0432), 'milliseconds': 0})


async def s0898(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 2 > 0 choose 0 > 1 repeat > 3 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0899(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 2 > 0 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0525)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0900(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 2 > 0 choose 0 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0901(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 2 > 0 choose 0 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_2')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s0902(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 2 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')]})


async def s0903(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 3
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0273, )):
        await r.sotto(s0904)
    elif r.prova((k0274, )):
        await r.sotto(s0910)


async def s0904(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 3 > 0 choose 0
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0905, (k0196, ))
    r.verifica()
    if r.prova((k0197, )):
        await r.sotto(s0907)
    else:
        await r.sotto(s0908)
    r.verifica()
    if r.prova((k0234, )):
        await r.sotto(s0909)


async def s0905(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 3 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0425), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s0906)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0432), 'milliseconds': 0})


async def s0906(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 3 > 0 choose 0 > 1 repeat > 3 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0907(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 3 > 0 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0528)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0908(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 3 > 0 choose 0 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0909(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 3 > 0 choose 0 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_3')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s0910(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 3 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')]})


async def s0911(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 4
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0273, )):
        await r.sotto(s0912)
    elif r.prova((k0274, )):
        await r.sotto(s0918)


async def s0912(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 4 > 0 choose 0
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0913, (k0199, ))
    r.verifica()
    if r.prova((k0200, )):
        await r.sotto(s0915)
    else:
        await r.sotto(s0916)
    r.verifica()
    if r.prova((k0237, )):
        await r.sotto(s0917)


async def s0913(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 4 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0425), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s0914)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0432), 'milliseconds': 0})


async def s0914(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 4 > 0 choose 0 > 1 repeat > 3 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0915(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 4 > 0 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0531)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0916(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 4 > 0 choose 0 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0917(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 4 > 0 choose 0 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_4')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s0918(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 4 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc')]})


async def s0919(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 5
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0273, )):
        await r.sotto(s0920)
    elif r.prova((k0274, )):
        await r.sotto(s0926)


async def s0920(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 5 > 0 choose 0
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0921, (k0202, ))
    r.verifica()
    if r.prova((k0203, )):
        await r.sotto(s0923)
    else:
        await r.sotto(s0924)
    r.verifica()
    if r.prova((k0240, )):
        await r.sotto(s0925)


async def s0921(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 5 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0425), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s0922)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0432), 'milliseconds': 0})


async def s0922(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 5 > 0 choose 0 > 1 repeat > 3 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0923(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 5 > 0 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0534)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0924(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 5 > 0 choose 0 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0925(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 5 > 0 choose 0 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_notturna')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s0926(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 5 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc')]})


async def s0927(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 6
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0273, )):
        await r.sotto(s0928)
    elif r.prova((k0274, )):
        await r.sotto(s0934)


async def s0928(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 6 > 0 choose 0
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0929, (k0213, ))
    r.verifica()
    if r.prova((k0214, )):
        await r.sotto(s0931)
    else:
        await r.sotto(s0932)
    r.verifica()
    if r.prova((k0251, )):
        await r.sotto(s0933)


async def s0929(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 6 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0425), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s0930)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0432), 'milliseconds': 0})


async def s0930(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 6 > 0 choose 0 > 1 repeat > 3 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0931(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 6 > 0 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0545)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0932(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 6 > 0 choose 0 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0933(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 6 > 0 choose 0 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')]})


async def s0934(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 6 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc')]})


async def s0935(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 7
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0273, )):
        await r.sotto(s0936)
    elif r.prova((k0274, )):
        await r.sotto(s0947)


async def s0936(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 7 > 0 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0489, )):
        await r.sotto(s0937)
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0938, (k0491, ))
    r.verifica()
    if r.prova((k0492, )):
        await r.sotto(s0944)
    else:
        await r.sotto(s0945)
    r.variabili({'velocita_fine_allerta': Modello(M.m0755)}, alias='Velocità di fine allerta (per il ripristino dopo un Black-Out)')
    r.verifica()
    if r.prova((k0248, )):
        await r.sotto(s0946)


async def s0937(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 7 > 0 choose 0 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('binary_sensor.vmc_master_spia_umidita_velocita_0')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_1'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_2'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_3'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_4'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling')]})


async def s0938(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 7 > 0 choose 0 > 2 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0425), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')]})
    r.verifica()
    if r.prova((k0245, )):
        await r.sotto(s0939)
    else:
        await r.sotto(s0942)
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s0943)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0432), 'milliseconds': 0})


async def s0939(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 7 > 0 choose 0 > 2 repeat > 2 then
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0490, )):
        await r.sotto(s0940)
    else:
        await r.sotto(s0941)


async def s0940(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 7 > 0 choose 0 > 2 repeat > 2 then > 0 then
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')


async def s0941(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 7 > 0 choose 0 > 2 repeat > 2 then > 0 else
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')


async def s0942(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 7 > 0 choose 0 > 2 repeat > 2 else
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')


async def s0943(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 7 > 0 choose 0 > 2 repeat > 3 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0944(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 7 > 0 choose 0 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0753)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0945(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 7 > 0 choose 0 > 3 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0946(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 7 > 0 choose 0 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': Modello(M.m0572)})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0573)})


async def s0947(r):
    # automazione Automazione VMC Master > 4 choose 136 > 5 choose 7 > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')]})


async def s0948(r):
    # automazione Automazione VMC Master > 4 choose 137
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0499, )):
        await r.sotto(s0949)
    elif r.prova((k0502, )):
        await r.sotto(s0954)
    elif r.prova((k0504, )):
        await r.sotto(s0959)
    elif r.prova((k0505, )):
        await r.sotto(s0970)
    elif r.prova((k0506, )):
        await r.sotto(s0975)
    elif r.prova((k0507, )):
        await r.sotto(s0980)
    elif r.prova((k0508, )):
        await r.sotto(s0985)
    elif r.prova((k0511, )):
        await r.sotto(s0990)
    elif r.prova((k0512, )):
        await r.sotto(s0995)
    elif r.prova((k0515, )):
        await r.sotto(s1000)
    elif r.prova((k0516, )):
        await r.sotto(s1005)
    elif r.prova((k0519, )):
        await r.sotto(s1010)
    elif r.prova((k0520, )):
        await r.sotto(s1015)
    elif r.prova((k0523, )):
        await r.sotto(s1020)
    elif r.prova((k0524, )):
        await r.sotto(s1025)
    elif r.prova((k0527, )):
        await r.sotto(s1030)
    elif r.prova((k0528, )):
        await r.sotto(s1035)
    elif r.prova((k0531, )):
        await r.sotto(s1040)
    else:
        await r.sotto(s1045)


async def s0949(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 0
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, con cui gli Inquinanti ancora presenti riavviano comunque la VMC) [Foglio Logiche A27]")
    r.verifica()
    await r.ripeti_finche(s0950, (k0495, ))
    r.verifica()
    if r.prova((k0496, )):
        await r.sotto(s0952)
    else:
        await r.sotto(s0953)


async def s0950(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0425), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s0951)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0432), 'milliseconds': 0})
    await r.pausa({'seconds': Modello(M.m0757)}, alias="Velocità 0 scelta di nuovo dopo l'invio del comando di riavvio degli Inquinanti -> il comando si ripete solo 8 secondi dopo la scelta (TIMING 8 Secondi; l'ora della scelta è al decimo di secondo, si conta da 0,05 Secondi dopo, anche per la Velocità 0 scelta nello stesso decimo di secondo del comando; solo se alla fine del giro la VMC non è ancora letta alla velocità del comando: con la velocità già letta il ciclo finisce come prima e la memoria riavvia la VMC dopo il TIMING dalla lettura dello 0) [Foglio Logiche A27]")


async def s0951(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 0 > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0952(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0518)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0953(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 0 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0954(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 1
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, con cui gli Inquinanti ancora presenti riavviano comunque la VMC) [Foglio Logiche A27]")
    r.verifica()
    await r.ripeti_finche(s0955, (k0495, ))
    r.verifica()
    if r.prova((k0496, )):
        await r.sotto(s0957)
    else:
        await r.sotto(s0958)


async def s0955(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0425), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s0956)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0432), 'milliseconds': 0})
    await r.pausa({'seconds': Modello(M.m0757)}, alias="Velocità 0 scelta di nuovo dopo l'invio del comando di riavvio degli Inquinanti -> il comando si ripete solo 8 secondi dopo la scelta (TIMING 8 Secondi; l'ora della scelta è al decimo di secondo, si conta da 0,05 Secondi dopo, anche per la Velocità 0 scelta nello stesso decimo di secondo del comando; solo se alla fine del giro la VMC non è ancora letta alla velocità del comando: con la velocità già letta il ciclo finisce come prima e la memoria riavvia la VMC dopo il TIMING dalla lettura dello 0) [Foglio Logiche A27]")


async def s0956(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 1 > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0957(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 1 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0518)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0958(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 1 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0959(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0503, )):
        await r.sotto(s0960)
    else:
        await r.sotto(s0965)


async def s0960(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 2 > 0 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, con cui gli Inquinanti ancora presenti riavviano comunque la VMC) [Foglio Logiche A27]")
    r.verifica()
    await r.ripeti_finche(s0961, (k0495, ))
    r.verifica()
    if r.prova((k0496, )):
        await r.sotto(s0963)
    else:
        await r.sotto(s0964)


async def s0961(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 2 > 0 then > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0425), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s0962)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0432), 'milliseconds': 0})
    await r.pausa({'seconds': Modello(M.m0757)}, alias="Velocità 0 scelta di nuovo dopo l'invio del comando di riavvio degli Inquinanti -> il comando si ripete solo 8 secondi dopo la scelta (TIMING 8 Secondi; l'ora della scelta è al decimo di secondo, si conta da 0,05 Secondi dopo, anche per la Velocità 0 scelta nello stesso decimo di secondo del comando; solo se alla fine del giro la VMC non è ancora letta alla velocità del comando: con la velocità già letta il ciclo finisce come prima e la memoria riavvia la VMC dopo il TIMING dalla lettura dello 0) [Foglio Logiche A27]")


async def s0962(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 2 > 0 then > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0963(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 2 > 0 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0518)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0964(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 2 > 0 then > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0965(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 2 > 0 else
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, con cui gli Inquinanti ancora presenti riavviano comunque la VMC) [Foglio Logiche A27]")
    r.verifica()
    await r.ripeti_finche(s0966, (k0495, ))
    r.verifica()
    if r.prova((k0496, )):
        await r.sotto(s0968)
    else:
        await r.sotto(s0969)


async def s0966(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 2 > 0 else > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0425), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s0967)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0432), 'milliseconds': 0})
    await r.pausa({'seconds': Modello(M.m0757)}, alias="Velocità 0 scelta di nuovo dopo l'invio del comando di riavvio degli Inquinanti -> il comando si ripete solo 8 secondi dopo la scelta (TIMING 8 Secondi; l'ora della scelta è al decimo di secondo, si conta da 0,05 Secondi dopo, anche per la Velocità 0 scelta nello stesso decimo di secondo del comando; solo se alla fine del giro la VMC non è ancora letta alla velocità del comando: con la velocità già letta il ciclo finisce come prima e la memoria riavvia la VMC dopo il TIMING dalla lettura dello 0) [Foglio Logiche A27]")


async def s0967(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 2 > 0 else > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0968(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 2 > 0 else > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0518)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0969(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 2 > 0 else > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0970(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 3
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, con cui gli Inquinanti ancora presenti riavviano comunque la VMC) [Foglio Logiche A27]")
    r.verifica()
    await r.ripeti_finche(s0971, (k0495, ))
    r.verifica()
    if r.prova((k0496, )):
        await r.sotto(s0973)
    else:
        await r.sotto(s0974)


async def s0971(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 3 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0425), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')]}, alias="Inquinanti con la VMC in attesa del Free e memorie Inquinanti spente -> memoria Inquinanti 1, l'attesa Free resta come nel ramo c2 (correzione O4)")
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s0972)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0432), 'milliseconds': 0})
    await r.pausa({'seconds': Modello(M.m0757)}, alias="Velocità 0 scelta di nuovo dopo l'invio del comando di riavvio degli Inquinanti -> il comando si ripete solo 8 secondi dopo la scelta (TIMING 8 Secondi; l'ora della scelta è al decimo di secondo, si conta da 0,05 Secondi dopo, anche per la Velocità 0 scelta nello stesso decimo di secondo del comando; solo se alla fine del giro la VMC non è ancora letta alla velocità del comando: con la velocità già letta il ciclo finisce come prima e la memoria riavvia la VMC dopo il TIMING dalla lettura dello 0) [Foglio Logiche A27]")


async def s0972(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 3 > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0973(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 3 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0518)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0974(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 3 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0975(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 4
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, con cui gli Inquinanti ancora presenti riavviano comunque la VMC) [Foglio Logiche A27]")
    r.verifica()
    await r.ripeti_finche(s0976, (k0495, ))
    r.verifica()
    if r.prova((k0496, )):
        await r.sotto(s0978)
    else:
        await r.sotto(s0979)


async def s0976(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 4 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0425), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s0977)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0432), 'milliseconds': 0})
    await r.pausa({'seconds': Modello(M.m0757)}, alias="Velocità 0 scelta di nuovo dopo l'invio del comando di riavvio degli Inquinanti -> il comando si ripete solo 8 secondi dopo la scelta (TIMING 8 Secondi; l'ora della scelta è al decimo di secondo, si conta da 0,05 Secondi dopo, anche per la Velocità 0 scelta nello stesso decimo di secondo del comando; solo se alla fine del giro la VMC non è ancora letta alla velocità del comando: con la velocità già letta il ciclo finisce come prima e la memoria riavvia la VMC dopo il TIMING dalla lettura dello 0) [Foglio Logiche A27]")


async def s0977(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 4 > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0978(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 4 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0518)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0979(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 4 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0980(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 5
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, con cui gli Inquinanti ancora presenti riavviano comunque la VMC) [Foglio Logiche A27]")
    r.verifica()
    await r.ripeti_finche(s0981, (k0495, ))
    r.verifica()
    if r.prova((k0496, )):
        await r.sotto(s0983)
    else:
        await r.sotto(s0984)


async def s0981(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 5 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0425), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s0982)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0432), 'milliseconds': 0})
    await r.pausa({'seconds': Modello(M.m0757)}, alias="Velocità 0 scelta di nuovo dopo l'invio del comando di riavvio degli Inquinanti -> il comando si ripete solo 8 secondi dopo la scelta (TIMING 8 Secondi; l'ora della scelta è al decimo di secondo, si conta da 0,05 Secondi dopo, anche per la Velocità 0 scelta nello stesso decimo di secondo del comando; solo se alla fine del giro la VMC non è ancora letta alla velocità del comando: con la velocità già letta il ciclo finisce come prima e la memoria riavvia la VMC dopo il TIMING dalla lettura dello 0) [Foglio Logiche A27]")


async def s0982(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 5 > 1 repeat > 3 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0983(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 5 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0518)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0984(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 5 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0985(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 6
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, con cui gli Inquinanti ancora presenti riavviano comunque la VMC) [Foglio Logiche A27]")
    r.verifica()
    await r.ripeti_finche(s0986, (k0495, ))
    r.verifica()
    if r.prova((k0496, )):
        await r.sotto(s0988)
    else:
        await r.sotto(s0989)


async def s0986(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 6 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0425), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s0987)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0432), 'milliseconds': 0})
    await r.pausa({'seconds': Modello(M.m0757)}, alias="Velocità 0 scelta di nuovo dopo l'invio del comando di riavvio degli Inquinanti -> il comando si ripete solo 8 secondi dopo la scelta (TIMING 8 Secondi; l'ora della scelta è al decimo di secondo, si conta da 0,05 Secondi dopo, anche per la Velocità 0 scelta nello stesso decimo di secondo del comando; solo se alla fine del giro la VMC non è ancora letta alla velocità del comando: con la velocità già letta il ciclo finisce come prima e la memoria riavvia la VMC dopo il TIMING dalla lettura dello 0) [Foglio Logiche A27]")


async def s0987(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 6 > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0988(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 6 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0518)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0989(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 6 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0990(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 7
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, con cui gli Inquinanti ancora presenti riavviano comunque la VMC) [Foglio Logiche A27]")
    r.verifica()
    await r.ripeti_finche(s0991, (k0509, ))
    r.verifica()
    if r.prova((k0510, )):
        await r.sotto(s0993)
    else:
        await r.sotto(s0994)


async def s0991(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 7 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0425), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s0992)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0432), 'milliseconds': 0})
    await r.pausa({'seconds': Modello(M.m0770)}, alias="Velocità 0 scelta di nuovo dopo l'invio del comando di riavvio degli Inquinanti -> il comando si ripete solo 8 secondi dopo la scelta (TIMING 8 Secondi; l'ora della scelta è al decimo di secondo, si conta da 0,05 Secondi dopo, anche per la Velocità 0 scelta nello stesso decimo di secondo del comando; solo se alla fine del giro la VMC non è ancora letta alla velocità del comando: con la velocità già letta il ciclo finisce come prima e la memoria riavvia la VMC dopo il TIMING dalla lettura dello 0) [Foglio Logiche A27]")


async def s0992(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 7 > 1 repeat > 3 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0993(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 7 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0525)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0994(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 7 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0995(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 8
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, con cui gli Inquinanti ancora presenti riavviano comunque la VMC) [Foglio Logiche A27]")
    r.verifica()
    await r.ripeti_finche(s0996, (k0495, ))
    r.verifica()
    if r.prova((k0496, )):
        await r.sotto(s0998)
    else:
        await r.sotto(s0999)


async def s0996(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 8 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0425), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s0997)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0432), 'milliseconds': 0})
    await r.pausa({'seconds': Modello(M.m0757)}, alias="Velocità 0 scelta di nuovo dopo l'invio del comando di riavvio degli Inquinanti -> il comando si ripete solo 8 secondi dopo la scelta (TIMING 8 Secondi; l'ora della scelta è al decimo di secondo, si conta da 0,05 Secondi dopo, anche per la Velocità 0 scelta nello stesso decimo di secondo del comando; solo se alla fine del giro la VMC non è ancora letta alla velocità del comando: con la velocità già letta il ciclo finisce come prima e la memoria riavvia la VMC dopo il TIMING dalla lettura dello 0) [Foglio Logiche A27]")


async def s0997(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 8 > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0998(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 8 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0518)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s0999(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 8 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1000(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 9
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, con cui gli Inquinanti ancora presenti riavviano comunque la VMC) [Foglio Logiche A27]")
    r.verifica()
    await r.ripeti_finche(s1001, (k0513, ))
    r.verifica()
    if r.prova((k0514, )):
        await r.sotto(s1003)
    else:
        await r.sotto(s1004)


async def s1001(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 9 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0425), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s1002)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0432), 'milliseconds': 0})
    await r.pausa({'seconds': Modello(M.m0775)}, alias="Velocità 0 scelta di nuovo dopo l'invio del comando di riavvio degli Inquinanti -> il comando si ripete solo 8 secondi dopo la scelta (TIMING 8 Secondi; l'ora della scelta è al decimo di secondo, si conta da 0,05 Secondi dopo, anche per la Velocità 0 scelta nello stesso decimo di secondo del comando; solo se alla fine del giro la VMC non è ancora letta alla velocità del comando: con la velocità già letta il ciclo finisce come prima e la memoria riavvia la VMC dopo il TIMING dalla lettura dello 0) [Foglio Logiche A27]")


async def s1002(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 9 > 1 repeat > 3 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1003(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 9 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0528)}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]})


async def s1004(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 9 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('sensor.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1005(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 10
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della Velocità 0, con cui gli Inquinanti ancora presenti riavviano comunque la VMC) [Foglio Logiche A27]")
    r.verifica()
    await r.ripeti_finche(s1006, (k0495, ))
    r.verifica()
    if r.prova((k0496, )):
        await r.sotto(s1008)
    else:
        await r.sotto(s1009)


async def s1006(r):
    # automazione Automazione VMC Master > 4 choose 137 > 0 choose 10 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0425), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s1007)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0432), 'milliseconds': 0})
    await r.pausa({'seconds': Modello(M.m0757)}, alias="Velocità 0 scelta di nuovo dopo l'invio del comando di riavvio degli Inquinanti -> il comando si ripete solo 8 secondi dopo la scelta (TIMING 8 Secondi; l'ora della scelta è al decimo di secondo, si conta da 0,05 Secondi dopo, anche per la Velocità 0 scelta nello stesso decimo di secondo del comando; solo se alla fine del giro la VMC non è ancora letta alla velocità del comando: con la velocità già letta il ciclo finisce come prima e la memoria riavvia la VMC dopo il TIMING dalla lettura dello 0) [Foglio Logiche A27]")
