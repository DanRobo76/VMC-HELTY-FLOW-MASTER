"""Automazioni e script del package, tradotti in Python (parte 7 di 11).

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
    k0084, k0202, k0203, k0209, k0210, k0212, k0213, k0215, k0216, k0218,
    k0219, k0223, k0224, k0229, k0230, k0235, k0236, k0237, k0243, k0247,
    k0250, k0253, k0256, k0267, k0280, k0355, k0357, k0359, k0361, k0363,
    k0365, k0624, k0625, k0626, k0630, k0632, k0634, k0636, k0638, k0640,
    k0642, k0758, k0759, k0764, k0766, k0767, k0769, k0777, k0779, k0780,
    k0781, k0782, k0783, k0786, k0787, k0788, k0789, k0790, k0791, k0794,
    k0795, k0796, k0799, k0800, k0801, k0804, k0805, k0806, k0809, k0810,
    k0811, k0814, k0815, k0816, k0819, k0820, k0821, k0824, k0827, k0828,
    k0829, k0830, k0831, k0832, k0833, k0834, k0835, k0836, k0837, k0838,
    k0839, k0840, k0841, k0842, k0843, k0844, k0845, k0846, k0847, k0848,
    k0849, k0850, k0851, k0852, k0853, k0854, k0855, k0856, k0857, k0858,
    k0859, k0860, k0861, k0862, k0863, k0864, k0865, k0866, k0867, k0868,
    k0869, k0870, k0871, k0872, k0873, k0874, k0875, k0876, k0877, k0878,
    k0879, k0880, k0881, k0882, k0883, k0884, k0885, k0886, k0887, k0888,
    k0889, k0892, k0894, k0896, k0897, k0900, k0902, k0905, k0908, k0911,
    k0914, k0917, k0931, k0932,
)
from .motore_08 import (
    s1744, s1745, s1748, s1751, s1754, s1767, s1780, s1833, s1886, s1939,
    s1992, s2045, s2098,
)
from .motore_09 import (
    s2326,
)


async def s1489(r):
    # automazione Automazione VMC Master > 10 choose 190 > 4 then
    c, V = r.c, r.V
    r.variabili({'memoria_umidita_gia_uguale': Modello(M.m1037)}, alias="Memoria dell'Umidità prima dell'evento (già Velocità 2, nessuna memoria cambiata)")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_2')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_velocita_1'), c.N('input_boolean.vmc_master_spia_umidita_velocita_3'), c.N('input_boolean.vmc_master_spia_umidita_velocita_4'), c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna'), c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')]})
    r.verifica()
    if r.prova((k0764, )):
        await r.sotto(s1490)


async def s1490(r):
    # automazione Automazione VMC Master > 10 choose 190 > 4 then > 3 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1491, (k0355, ))


async def s1491(r):
    # automazione Automazione VMC Master > 10 choose 190 > 4 then > 3 then > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1492)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0690), 'milliseconds': 0})


async def s1492(r):
    # automazione Automazione VMC Master > 10 choose 190 > 4 then > 3 then > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1493(r):
    # automazione Automazione VMC Master > 10 choose 190 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': Modello(M.m1034)})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m1035)})


async def s1494(r):
    # automazione Automazione VMC Master > 10 choose 191
    c, V = r.c, r.V
    if not r.passo_condizione(k0758, "Velocità letta portata da un comando dell'automazione ancora in viaggio quando l'utente ha scelto un'altra velocità (l'ultima scelta del Registro Comandi e Scelte, letta prima che la VMC tornasse alla velocità del comando) -> non è una velocità cambiata: la memoria dell'Umidità resta e non parte nessun comando; la scelta la rimanda il Rimando della Scelta quando il comando è arrivato. Con una VMC lenta questa memoria scatta nello stesso istante del Rimando e il suo comando, eseguito dopo quello del Rimando, riportava la VMC alla velocità del comando per circa 4 secondi [Foglio Logiche A21, A27 N.B.]"):
        return
    if not r.passo_condizione(k0759, "Evento in coda (l'automazione esegue un evento alla volta): vale solo se la velocità letta è ancora quella letta da almeno il TIMING della memoria quando arriva il suo turno; se nel frattempo la VMC è cambiata ed è tornata a questa velocità (per esempio la Velocità 0 scelta dall'utente dopo l'arrivo del comando di avvio dell'Umidità partita da Velocità 0) decide l'evento della lettura nuova, dopo il suo TIMING (prima l'evento della lettura vecchia riavviava subito la VMC alla velocità di avvio, senza i 4 secondi dalla scelta) [Foglio Logiche A21]"):
        return
    if not r.passo_condizione(k0766, "Umidità partita da Velocità 0, nell'attesa della fine (umidità già rientrata), con una velocità scelta durante l'Umidità già memorizzata -> la velocità di avvio scelta non cambia nulla: resta la memoria e il ripristino di fine Umidità rimanda la velocità scelta prima [Foglio Logiche A21]; non con un'altra velocità scelta dopo l'ultima memoria e non ancora memorizzata (variabile «qc2_velocita_scelta_prima»): quella viene memorizzata qui sotto [Foglio Logiche A21 «LA STESSA VELOCITA' DI AVVIO NON CAMBIA NULLA, ANCHE SUBITO DOPO UN'ALTRA SCELTA: QUELLA VIENE MEMORIZZATA LO STESSO», punto QC2 = A]"):
        return
    if not r.passo_condizione(k0767, "Velocità di avvio dell'Umidità partita da Velocità 0 scelta con un'altra velocità già memorizzata (punto QC3, scelta A, variabile «qc3» in cima alle azioni) -> non cambia nulla: resta la memoria e a fine Umidità torna la velocità memorizzata [Foglio Logiche A21 «LA STESSA VELOCITA' DI AVVIO NON CAMBIA NULLA»]; con un'altra velocità scelta dopo l'ultima memoria e non ancora memorizzata (variabile «qc2_velocita_scelta_prima», punto QC2 = A) l'evento prosegue e memorizza quella, la Velocità 0 come Velocità 0 mantenuta [Foglio Logiche A21 «ANCHE SUBITO DOPO UN'ALTRA SCELTA: QUELLA VIENE MEMORIZZATA LO STESSO», «LA VELOCITA' 0 SCELTA DOPO VIENE MEMORIZZATA E LA VMC RESTA FERMA ANCHE A FINE UMIDITA'»]"):
        return
    r.verifica()
    if r.prova((k0769, )):
        await r.sotto(s1495)
    else:
        await r.sotto(s1499)


async def s1495(r):
    # automazione Automazione VMC Master > 10 choose 191 > 4 then
    c, V = r.c, r.V
    r.variabili({'memoria_umidita_gia_uguale': Modello(M.m1038)}, alias="Memoria dell'Umidità prima dell'evento (già Velocità 3, nessuna memoria cambiata)")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_3')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_velocita_1'), c.N('input_boolean.vmc_master_spia_umidita_velocita_2'), c.N('input_boolean.vmc_master_spia_umidita_velocita_4'), c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna'), c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')]})
    r.verifica()
    if r.prova((k0764, )):
        await r.sotto(s1496)


async def s1496(r):
    # automazione Automazione VMC Master > 10 choose 191 > 4 then > 3 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1497, (k0357, ))


async def s1497(r):
    # automazione Automazione VMC Master > 10 choose 191 > 4 then > 3 then > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1498)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0690), 'milliseconds': 0})


async def s1498(r):
    # automazione Automazione VMC Master > 10 choose 191 > 4 then > 3 then > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1499(r):
    # automazione Automazione VMC Master > 10 choose 191 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': Modello(M.m1034)})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m1035)})


async def s1500(r):
    # automazione Automazione VMC Master > 10 choose 192
    c, V = r.c, r.V
    if not r.passo_condizione(k0758, "Velocità letta portata da un comando dell'automazione ancora in viaggio quando l'utente ha scelto un'altra velocità (l'ultima scelta del Registro Comandi e Scelte, letta prima che la VMC tornasse alla velocità del comando) -> non è una velocità cambiata: la memoria dell'Umidità resta e non parte nessun comando; la scelta la rimanda il Rimando della Scelta quando il comando è arrivato. Con una VMC lenta questa memoria scatta nello stesso istante del Rimando e il suo comando, eseguito dopo quello del Rimando, riportava la VMC alla velocità del comando per circa 4 secondi [Foglio Logiche A21, A27 N.B.]"):
        return
    if not r.passo_condizione(k0759, "Evento in coda (l'automazione esegue un evento alla volta): vale solo se la velocità letta è ancora quella letta da almeno il TIMING della memoria quando arriva il suo turno; se nel frattempo la VMC è cambiata ed è tornata a questa velocità (per esempio la Velocità 0 scelta dall'utente dopo l'arrivo del comando di avvio dell'Umidità partita da Velocità 0) decide l'evento della lettura nuova, dopo il suo TIMING (prima l'evento della lettura vecchia riavviava subito la VMC alla velocità di avvio, senza i 4 secondi dalla scelta) [Foglio Logiche A21]"):
        return
    if not r.passo_condizione(k0766, "Umidità partita da Velocità 0, nell'attesa della fine (umidità già rientrata), con una velocità scelta durante l'Umidità già memorizzata -> la velocità di avvio scelta non cambia nulla: resta la memoria e il ripristino di fine Umidità rimanda la velocità scelta prima [Foglio Logiche A21]; non con un'altra velocità scelta dopo l'ultima memoria e non ancora memorizzata (variabile «qc2_velocita_scelta_prima»): quella viene memorizzata qui sotto [Foglio Logiche A21 «LA STESSA VELOCITA' DI AVVIO NON CAMBIA NULLA, ANCHE SUBITO DOPO UN'ALTRA SCELTA: QUELLA VIENE MEMORIZZATA LO STESSO», punto QC2 = A]"):
        return
    if not r.passo_condizione(k0767, "Velocità di avvio dell'Umidità partita da Velocità 0 scelta con un'altra velocità già memorizzata (punto QC3, scelta A, variabile «qc3» in cima alle azioni) -> non cambia nulla: resta la memoria e a fine Umidità torna la velocità memorizzata [Foglio Logiche A21 «LA STESSA VELOCITA' DI AVVIO NON CAMBIA NULLA»]; con un'altra velocità scelta dopo l'ultima memoria e non ancora memorizzata (variabile «qc2_velocita_scelta_prima», punto QC2 = A) l'evento prosegue e memorizza quella, la Velocità 0 come Velocità 0 mantenuta [Foglio Logiche A21 «ANCHE SUBITO DOPO UN'ALTRA SCELTA: QUELLA VIENE MEMORIZZATA LO STESSO», «LA VELOCITA' 0 SCELTA DOPO VIENE MEMORIZZATA E LA VMC RESTA FERMA ANCHE A FINE UMIDITA'»]"):
        return
    r.verifica()
    if r.prova((k0769, )):
        await r.sotto(s1501)
    else:
        await r.sotto(s1505)


async def s1501(r):
    # automazione Automazione VMC Master > 10 choose 192 > 4 then
    c, V = r.c, r.V
    r.variabili({'memoria_umidita_gia_uguale': Modello(M.m1039)}, alias="Memoria dell'Umidità prima dell'evento (già Velocità 4, nessuna memoria cambiata)")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_4')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_velocita_1'), c.N('input_boolean.vmc_master_spia_umidita_velocita_2'), c.N('input_boolean.vmc_master_spia_umidita_velocita_3'), c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna'), c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')]})
    r.verifica()
    if r.prova((k0764, )):
        await r.sotto(s1502)


async def s1502(r):
    # automazione Automazione VMC Master > 10 choose 192 > 4 then > 3 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1503, (k0359, ))


async def s1503(r):
    # automazione Automazione VMC Master > 10 choose 192 > 4 then > 3 then > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1504)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0690), 'milliseconds': 0})


async def s1504(r):
    # automazione Automazione VMC Master > 10 choose 192 > 4 then > 3 then > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1505(r):
    # automazione Automazione VMC Master > 10 choose 192 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': Modello(M.m1034)})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m1035)})


async def s1506(r):
    # automazione Automazione VMC Master > 10 choose 193
    c, V = r.c, r.V
    if not r.passo_condizione(k0758, "Velocità letta portata da un comando dell'automazione ancora in viaggio quando l'utente ha scelto un'altra velocità (l'ultima scelta del Registro Comandi e Scelte, letta prima che la VMC tornasse alla velocità del comando) -> non è una velocità cambiata: la memoria dell'Umidità resta e non parte nessun comando; la scelta la rimanda il Rimando della Scelta quando il comando è arrivato. Con una VMC lenta questa memoria scatta nello stesso istante del Rimando e il suo comando, eseguito dopo quello del Rimando, riportava la VMC alla velocità del comando per circa 4 secondi [Foglio Logiche A21, A27 N.B.]"):
        return
    if not r.passo_condizione(k0759, "Evento in coda (l'automazione esegue un evento alla volta): vale solo se la velocità letta è ancora quella letta da almeno il TIMING della memoria quando arriva il suo turno; se nel frattempo la VMC è cambiata ed è tornata a questa velocità (per esempio la Velocità 0 scelta dall'utente dopo l'arrivo del comando di avvio dell'Umidità partita da Velocità 0) decide l'evento della lettura nuova, dopo il suo TIMING (prima l'evento della lettura vecchia riavviava subito la VMC alla velocità di avvio, senza i 4 secondi dalla scelta) [Foglio Logiche A21]"):
        return
    if not r.passo_condizione(k0766, "Umidità partita da Velocità 0, nell'attesa della fine (umidità già rientrata), con una velocità scelta durante l'Umidità già memorizzata -> la velocità di avvio scelta non cambia nulla: resta la memoria e il ripristino di fine Umidità rimanda la velocità scelta prima [Foglio Logiche A21]; non con un'altra velocità scelta dopo l'ultima memoria e non ancora memorizzata (variabile «qc2_velocita_scelta_prima»): quella viene memorizzata qui sotto [Foglio Logiche A21 «LA STESSA VELOCITA' DI AVVIO NON CAMBIA NULLA, ANCHE SUBITO DOPO UN'ALTRA SCELTA: QUELLA VIENE MEMORIZZATA LO STESSO», punto QC2 = A]"):
        return
    if not r.passo_condizione(k0767, "Velocità di avvio dell'Umidità partita da Velocità 0 scelta con un'altra velocità già memorizzata (punto QC3, scelta A, variabile «qc3» in cima alle azioni) -> non cambia nulla: resta la memoria e a fine Umidità torna la velocità memorizzata [Foglio Logiche A21 «LA STESSA VELOCITA' DI AVVIO NON CAMBIA NULLA»]; con un'altra velocità scelta dopo l'ultima memoria e non ancora memorizzata (variabile «qc2_velocita_scelta_prima», punto QC2 = A) l'evento prosegue e memorizza quella, la Velocità 0 come Velocità 0 mantenuta [Foglio Logiche A21 «ANCHE SUBITO DOPO UN'ALTRA SCELTA: QUELLA VIENE MEMORIZZATA LO STESSO», «LA VELOCITA' 0 SCELTA DOPO VIENE MEMORIZZATA E LA VMC RESTA FERMA ANCHE A FINE UMIDITA'»]"):
        return
    r.verifica()
    if r.prova((k0769, )):
        await r.sotto(s1507)
    else:
        await r.sotto(s1511)


async def s1507(r):
    # automazione Automazione VMC Master > 10 choose 193 > 4 then
    c, V = r.c, r.V
    r.variabili({'memoria_umidita_gia_uguale': Modello(M.m1040)}, alias="Memoria dell'Umidità prima dell'evento (già Notturna, nessuna memoria cambiata)")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_velocita_1'), c.N('input_boolean.vmc_master_spia_umidita_velocita_2'), c.N('input_boolean.vmc_master_spia_umidita_velocita_3'), c.N('input_boolean.vmc_master_spia_umidita_velocita_4'), c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')]})
    r.verifica()
    if r.prova((k0764, )):
        await r.sotto(s1508)


async def s1508(r):
    # automazione Automazione VMC Master > 10 choose 193 > 4 then > 3 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1509, (k0361, ))


async def s1509(r):
    # automazione Automazione VMC Master > 10 choose 193 > 4 then > 3 then > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1510)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0690), 'milliseconds': 0})


async def s1510(r):
    # automazione Automazione VMC Master > 10 choose 193 > 4 then > 3 then > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1511(r):
    # automazione Automazione VMC Master > 10 choose 193 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': Modello(M.m1034)})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m1035)})


async def s1512(r):
    # automazione Automazione VMC Master > 10 choose 194
    c, V = r.c, r.V
    if not r.passo_condizione(k0758, "Velocità letta portata da un comando dell'automazione ancora in viaggio quando l'utente ha scelto un'altra velocità (l'ultima scelta del Registro Comandi e Scelte, letta prima che la VMC tornasse alla velocità del comando) -> non è una velocità cambiata: la memoria dell'Umidità resta e non parte nessun comando; la scelta la rimanda il Rimando della Scelta quando il comando è arrivato. Con una VMC lenta questa memoria scatta nello stesso istante del Rimando e il suo comando, eseguito dopo quello del Rimando, riportava la VMC alla velocità del comando per circa 4 secondi [Foglio Logiche A21, A27 N.B.]"):
        return
    if not r.passo_condizione(k0759, "Evento in coda (l'automazione esegue un evento alla volta): vale solo se la velocità letta è ancora quella letta da almeno il TIMING della memoria quando arriva il suo turno; se nel frattempo la VMC è cambiata ed è tornata a questa velocità (per esempio la Velocità 0 scelta dall'utente dopo l'arrivo del comando di avvio dell'Umidità partita da Velocità 0) decide l'evento della lettura nuova, dopo il suo TIMING (prima l'evento della lettura vecchia riavviava subito la VMC alla velocità di avvio, senza i 4 secondi dalla scelta) [Foglio Logiche A21]"):
        return
    if not r.passo_condizione(k0766, "Umidità partita da Velocità 0, nell'attesa della fine (umidità già rientrata), con una velocità scelta durante l'Umidità già memorizzata -> la velocità di avvio scelta non cambia nulla: resta la memoria e il ripristino di fine Umidità rimanda la velocità scelta prima [Foglio Logiche A21]; non con un'altra velocità scelta dopo l'ultima memoria e non ancora memorizzata (variabile «qc2_velocita_scelta_prima»): quella viene memorizzata qui sotto [Foglio Logiche A21 «LA STESSA VELOCITA' DI AVVIO NON CAMBIA NULLA, ANCHE SUBITO DOPO UN'ALTRA SCELTA: QUELLA VIENE MEMORIZZATA LO STESSO», punto QC2 = A]"):
        return
    if not r.passo_condizione(k0767, "Velocità di avvio dell'Umidità partita da Velocità 0 scelta con un'altra velocità già memorizzata (punto QC3, scelta A, variabile «qc3» in cima alle azioni) -> non cambia nulla: resta la memoria e a fine Umidità torna la velocità memorizzata [Foglio Logiche A21 «LA STESSA VELOCITA' DI AVVIO NON CAMBIA NULLA»]; con un'altra velocità scelta dopo l'ultima memoria e non ancora memorizzata (variabile «qc2_velocita_scelta_prima», punto QC2 = A) l'evento prosegue e memorizza quella, la Velocità 0 come Velocità 0 mantenuta [Foglio Logiche A21 «ANCHE SUBITO DOPO UN'ALTRA SCELTA: QUELLA VIENE MEMORIZZATA LO STESSO», «LA VELOCITA' 0 SCELTA DOPO VIENE MEMORIZZATA E LA VMC RESTA FERMA ANCHE A FINE UMIDITA'»]"):
        return
    r.verifica()
    if r.prova((k0769, )):
        await r.sotto(s1513)
    else:
        await r.sotto(s1517)


async def s1513(r):
    # automazione Automazione VMC Master > 10 choose 194 > 4 then
    c, V = r.c, r.V
    r.variabili({'memoria_umidita_gia_uguale': Modello(M.m1041)}, alias="Memoria dell'Umidità prima dell'evento (già Iperventilazione, nessuna memoria cambiata)")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_velocita_1'), c.N('input_boolean.vmc_master_spia_umidita_velocita_2'), c.N('input_boolean.vmc_master_spia_umidita_velocita_3'), c.N('input_boolean.vmc_master_spia_umidita_velocita_4'), c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna'), c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')]})
    r.verifica()
    if r.prova((k0764, )):
        await r.sotto(s1514)


async def s1514(r):
    # automazione Automazione VMC Master > 10 choose 194 > 4 then > 3 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1515, (k0365, ))


async def s1515(r):
    # automazione Automazione VMC Master > 10 choose 194 > 4 then > 3 then > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1516)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0690), 'milliseconds': 0})


async def s1516(r):
    # automazione Automazione VMC Master > 10 choose 194 > 4 then > 3 then > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1517(r):
    # automazione Automazione VMC Master > 10 choose 194 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': Modello(M.m1034)})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m1035)})


async def s1518(r):
    # automazione Automazione VMC Master > 10 choose 195
    c, V = r.c, r.V
    if not r.passo_condizione(k0758, "Velocità letta portata da un comando dell'automazione ancora in viaggio quando l'utente ha scelto un'altra velocità (l'ultima scelta del Registro Comandi e Scelte, letta prima che la VMC tornasse alla velocità del comando) -> non è una velocità cambiata: la memoria dell'Umidità resta e non parte nessun comando; la scelta la rimanda il Rimando della Scelta quando il comando è arrivato. Con una VMC lenta questa memoria scatta nello stesso istante del Rimando e il suo comando, eseguito dopo quello del Rimando, riportava la VMC alla velocità del comando per circa 4 secondi [Foglio Logiche A21, A27 N.B.]"):
        return
    if not r.passo_condizione(k0759, "Evento in coda (l'automazione esegue un evento alla volta): vale solo se la velocità letta è ancora quella letta da almeno il TIMING della memoria quando arriva il suo turno; se nel frattempo la VMC è cambiata ed è tornata a questa velocità (per esempio la Velocità 0 scelta dall'utente dopo l'arrivo del comando di avvio dell'Umidità partita da Velocità 0) decide l'evento della lettura nuova, dopo il suo TIMING (prima l'evento della lettura vecchia riavviava subito la VMC alla velocità di avvio, senza i 4 secondi dalla scelta) [Foglio Logiche A21]"):
        return
    if not r.passo_condizione(k0767, "Velocità di avvio dell'Umidità partita da Velocità 0 scelta con un'altra velocità già memorizzata (punto QC3, scelta A, variabile «qc3» in cima alle azioni) -> non cambia nulla: resta la memoria e a fine Umidità torna la velocità memorizzata [Foglio Logiche A21 «LA STESSA VELOCITA' DI AVVIO NON CAMBIA NULLA»]; con un'altra velocità scelta dopo l'ultima memoria e non ancora memorizzata (variabile «qc2_velocita_scelta_prima», punto QC2 = A) l'evento prosegue e memorizza quella, la Velocità 0 come Velocità 0 mantenuta [Foglio Logiche A21 «ANCHE SUBITO DOPO UN'ALTRA SCELTA: QUELLA VIENE MEMORIZZATA LO STESSO», «LA VELOCITA' 0 SCELTA DOPO VIENE MEMORIZZATA E LA VMC RESTA FERMA ANCHE A FINE UMIDITA'»]"):
        return
    r.verifica()
    if r.prova((k0777, )):
        await r.sotto(s1519)
    else:
        await r.sotto(s1520)


async def s1519(r):
    # automazione Automazione VMC Master > 10 choose 195 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': Modello(M.m1034)})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m1035)})


async def s1520(r):
    # automazione Automazione VMC Master > 10 choose 195 > 3 else
    c, V = r.c, r.V
    r.variabili({'memoria_umidita_gia_uguale': Modello(M.m1043)}, alias="Memoria dell'Umidità prima dell'evento (già Free Cooling, nessuna memoria cambiata)")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_velocita_1'), c.N('input_boolean.vmc_master_spia_umidita_velocita_2'), c.N('input_boolean.vmc_master_spia_umidita_velocita_3'), c.N('input_boolean.vmc_master_spia_umidita_velocita_4'), c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna'), c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione')]})
    r.verifica()
    if r.prova((k0764, )):
        await r.sotto(s1521)


async def s1521(r):
    # automazione Automazione VMC Master > 10 choose 195 > 3 else > 3 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1522, (k0363, ))


async def s1522(r):
    # automazione Automazione VMC Master > 10 choose 195 > 3 else > 3 then > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 5,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1523)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0690), 'milliseconds': 0})


async def s1523(r):
    # automazione Automazione VMC Master > 10 choose 195 > 3 else > 3 then > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1524(r):
    # automazione Automazione VMC Master > 10 choose 196
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0779, )):
        await r.sotto(s1525)
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia')]}, alias='Attivazione Spia Δ Temp. > 23 [°C]')
    r.verifica()
    if r.prova((k0786, )):
        await r.sotto(s1526)
    elif r.prova((k0794, )):
        await r.sotto(s1533)
    elif r.prova((k0799, )):
        await r.sotto(s1541)
    elif r.prova((k0804, )):
        await r.sotto(s1546)
    elif r.prova((k0809, )):
        await r.sotto(s1551)
    elif r.prova((k0814, )):
        await r.sotto(s1556)
    elif r.prova((k0819, )):
        await r.sotto(s1561)
    elif r.prova((k0824, )):
        await r.sotto(s1566)


async def s1525(r):
    # automazione Automazione VMC Master > 10 choose 196 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})


async def s1526(r):
    # automazione Automazione VMC Master > 10 choose 196 > 2 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0780, )):
        await r.sotto(s1527)
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 1, e salvo la scelta della Velocità 1, la velocità dell'allerta, che non cambia la memoria, e la VMC deve arrivarci anche se una scelta dall'App Air Guard o dal telecomando della VMC fatta subito dopo la riporta, prima di una lettura, alla velocità letta prima; con la Free Cool./Heat. sospesa anche la Velocità 0 scelta dall'utente dopo il comando o nello stesso decimo di secondo ferma il ciclo e la VMC resta a Velocità 0, che annulla la ripresa in Free Cool./Heat. quando l'allerta la memorizza, anche scelta nei primi secondi dell'allerta con la Velocità 1 ancora in viaggio o appena eseguita) [Foglio Logiche D6, A27, A29]")
    r.verifica()
    await r.ripeti_finche(s1528, (k0781, ))
    r.verifica()
    if r.prova((k0782, )):
        await r.sotto(s1530)
    else:
        await r.sotto(s1531)
    r.verifica()
    if r.prova((k0783, )):
        await r.sotto(s1532)


async def s1527(r):
    # automazione Automazione VMC Master > 10 choose 196 > 2 choose 0 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s1528(r):
    # automazione Automazione VMC Master > 10 choose 196 > 2 choose 0 > 4 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1529)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s1529(r):
    # automazione Automazione VMC Master > 10 choose 196 > 2 choose 0 > 4 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1530(r):
    # automazione Automazione VMC Master > 10 choose 196 > 2 choose 0 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0573)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1531(r):
    # automazione Automazione VMC Master > 10 choose 196 > 2 choose 0 > 5 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1532(r):
    # automazione Automazione VMC Master > 10 choose 196 > 2 choose 0 > 6 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s1533(r):
    # automazione Automazione VMC Master > 10 choose 196 > 2 choose 1
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0788, )):
        await r.sotto(s1534)
    r.verifica()
    if r.prova((k0789, )):
        await r.sotto(s1536)
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 1, e salvo la scelta della Velocità 1, la velocità dell'allerta, che non cambia la memoria, e la VMC deve arrivarci anche se una scelta dall'App Air Guard o dal telecomando della VMC fatta subito dopo la riporta, prima di una lettura, alla velocità letta prima) [Foglio Logiche D6, A27]")
    r.verifica()
    await r.ripeti_finche(s1537, (k0790, ))
    r.verifica()
    if r.prova((k0791, )):
        await r.sotto(s1539)
    else:
        await r.sotto(s1540)


async def s1534(r):
    # automazione Automazione VMC Master > 10 choose 196 > 2 choose 1 > 0 then
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0787, )):
        await r.sotto(s1535)
    await r.servizio('input_boolean.turn_on', None, {'entity_id': Modello(M.m1051)})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': Modello(M.m1052)})


async def s1535(r):
    # automazione Automazione VMC Master > 10 choose 196 > 2 choose 1 > 0 then > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s1536(r):
    # automazione Automazione VMC Master > 10 choose 196 > 2 choose 1 > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})


async def s1537(r):
    # automazione Automazione VMC Master > 10 choose 196 > 2 choose 1 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1538)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s1538(r):
    # automazione Automazione VMC Master > 10 choose 196 > 2 choose 1 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1539(r):
    # automazione Automazione VMC Master > 10 choose 196 > 2 choose 1 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0573)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1540(r):
    # automazione Automazione VMC Master > 10 choose 196 > 2 choose 1 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1541(r):
    # automazione Automazione VMC Master > 10 choose 196 > 2 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 1, e salvo la scelta della Velocità 1, la velocità dell'allerta, che non cambia la memoria, e la VMC deve arrivarci anche se una scelta dall'App Air Guard o dal telecomando della VMC fatta subito dopo la riporta, prima di una lettura, alla velocità letta prima) [Foglio Logiche D6, A27]")
    r.verifica()
    await r.ripeti_finche(s1542, (k0795, ))
    r.verifica()
    if r.prova((k0796, )):
        await r.sotto(s1544)
    else:
        await r.sotto(s1545)


async def s1542(r):
    # automazione Automazione VMC Master > 10 choose 196 > 2 choose 2 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1543)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s1543(r):
    # automazione Automazione VMC Master > 10 choose 196 > 2 choose 2 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1544(r):
    # automazione Automazione VMC Master > 10 choose 196 > 2 choose 2 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0573)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1545(r):
    # automazione Automazione VMC Master > 10 choose 196 > 2 choose 2 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1546(r):
    # automazione Automazione VMC Master > 10 choose 196 > 2 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 1, e salvo la scelta della Velocità 1, la velocità dell'allerta, che non cambia la memoria, e la VMC deve arrivarci anche se una scelta dall'App Air Guard o dal telecomando della VMC fatta subito dopo la riporta, prima di una lettura, alla velocità letta prima) [Foglio Logiche D6, A27]")
    r.verifica()
    await r.ripeti_finche(s1547, (k0800, ))
    r.verifica()
    if r.prova((k0801, )):
        await r.sotto(s1549)
    else:
        await r.sotto(s1550)


async def s1547(r):
    # automazione Automazione VMC Master > 10 choose 196 > 2 choose 3 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1548)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s1548(r):
    # automazione Automazione VMC Master > 10 choose 196 > 2 choose 3 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1549(r):
    # automazione Automazione VMC Master > 10 choose 196 > 2 choose 3 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0573)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1550(r):
    # automazione Automazione VMC Master > 10 choose 196 > 2 choose 3 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1551(r):
    # automazione Automazione VMC Master > 10 choose 196 > 2 choose 4
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 1, e salvo la scelta della Velocità 1, la velocità dell'allerta, che non cambia la memoria, e la VMC deve arrivarci anche se una scelta dall'App Air Guard o dal telecomando della VMC fatta subito dopo la riporta, prima di una lettura, alla velocità letta prima) [Foglio Logiche D6, A27]")
    r.verifica()
    await r.ripeti_finche(s1552, (k0805, ))
    r.verifica()
    if r.prova((k0806, )):
        await r.sotto(s1554)
    else:
        await r.sotto(s1555)


async def s1552(r):
    # automazione Automazione VMC Master > 10 choose 196 > 2 choose 4 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1553)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s1553(r):
    # automazione Automazione VMC Master > 10 choose 196 > 2 choose 4 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1554(r):
    # automazione Automazione VMC Master > 10 choose 196 > 2 choose 4 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0573)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1555(r):
    # automazione Automazione VMC Master > 10 choose 196 > 2 choose 4 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1556(r):
    # automazione Automazione VMC Master > 10 choose 196 > 2 choose 5
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 1, e salvo la scelta della Velocità 1, la velocità dell'allerta, che non cambia la memoria, e la VMC deve arrivarci anche se una scelta dall'App Air Guard o dal telecomando della VMC fatta subito dopo la riporta, prima di una lettura, alla velocità letta prima) [Foglio Logiche D6, A27]")
    r.verifica()
    await r.ripeti_finche(s1557, (k0810, ))
    r.verifica()
    if r.prova((k0811, )):
        await r.sotto(s1559)
    else:
        await r.sotto(s1560)


async def s1557(r):
    # automazione Automazione VMC Master > 10 choose 196 > 2 choose 5 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1558)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s1558(r):
    # automazione Automazione VMC Master > 10 choose 196 > 2 choose 5 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1559(r):
    # automazione Automazione VMC Master > 10 choose 196 > 2 choose 5 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0573)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1560(r):
    # automazione Automazione VMC Master > 10 choose 196 > 2 choose 5 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1561(r):
    # automazione Automazione VMC Master > 10 choose 196 > 2 choose 6
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 1, e salvo la scelta della Velocità 1, la velocità dell'allerta, che non cambia la memoria, e la VMC deve arrivarci anche se una scelta dall'App Air Guard o dal telecomando della VMC fatta subito dopo la riporta, prima di una lettura, alla velocità letta prima) [Foglio Logiche D6, A27]")
    r.verifica()
    await r.ripeti_finche(s1562, (k0815, ))
    r.verifica()
    if r.prova((k0816, )):
        await r.sotto(s1564)
    else:
        await r.sotto(s1565)


async def s1562(r):
    # automazione Automazione VMC Master > 10 choose 196 > 2 choose 6 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1563)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s1563(r):
    # automazione Automazione VMC Master > 10 choose 196 > 2 choose 6 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1564(r):
    # automazione Automazione VMC Master > 10 choose 196 > 2 choose 6 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0573)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1565(r):
    # automazione Automazione VMC Master > 10 choose 196 > 2 choose 6 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1566(r):
    # automazione Automazione VMC Master > 10 choose 196 > 2 choose 7
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 1, e salvo la scelta della Velocità 1, la velocità dell'allerta, che non cambia la memoria, e la VMC deve arrivarci anche se una scelta dall'App Air Guard o dal telecomando della VMC fatta subito dopo la riporta, prima di una lettura, alla velocità letta prima) [Foglio Logiche D6, A27]")
    r.verifica()
    await r.ripeti_finche(s1567, (k0820, ))
    r.verifica()
    if r.prova((k0821, )):
        await r.sotto(s1569)
    else:
        await r.sotto(s1570)


async def s1567(r):
    # automazione Automazione VMC Master > 10 choose 196 > 2 choose 7 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1568)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s1568(r):
    # automazione Automazione VMC Master > 10 choose 196 > 2 choose 7 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1569(r):
    # automazione Automazione VMC Master > 10 choose 196 > 2 choose 7 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0573)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1570(r):
    # automazione Automazione VMC Master > 10 choose 196 > 2 choose 7 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1571(r):
    # automazione Automazione VMC Master > 10 choose 197
    c, V = r.c, r.V
    r.variabili({'fasce_dentro_l_allerta': Modello(M.m1076)}, alias="Fasce del Calendario iniziate e finite durante il Δ Temp. (la Fascia non parte durante l'allerta, quindi la sua Spia è rimasta spenta): di oggi e, con l'allerta iniziata prima della mezzanotte, anche dei giorni prima (fino a 7 giorni, con gli orari validi del giorno: le Fasce non attraversano la mezzanotte), salvo con una Fascia di oggi in corso (decide la Fascia in corso)")
    r.verifica()
    if r.prova((k0624, )):
        await r.sotto(s1572)
    r.verifica()
    if r.prova((k0625, )):
        await r.sotto(s1573)
    else:
        await r.sotto(s1574)
    r.variabili({'vel_fine_delta': Modello(M.m0001), 'memoria_inquinanti_fine_delta': Modello(M.m1077)}, alias='Velocità letta a fine allerta Δ Temp. e memoria Inquinanti della stessa velocità')
    r.verifica()
    if r.prova((k0829, )):
        await r.sotto(s1576)
    r.verifica()
    if r.prova((k0830, )):
        await r.sotto(s1579)
    elif r.prova((k0831, )):
        await r.sotto(s1585)
    elif r.prova((k0832, )):
        await r.sotto(s1592)
    elif r.prova((k0833, )):
        await r.sotto(s1599)
    elif r.prova((k0834, )):
        await r.sotto(s1606)
    elif r.prova((k0835, )):
        await r.sotto(s1613)
    elif r.prova((k0836, )):
        await r.sotto(s1620)
    elif r.prova((k0837, )):
        await r.sotto(s1627)


async def s1572(r):
    # automazione Automazione VMC Master > 10 choose 197 > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': Modello(M.m0916)})


async def s1573(r):
    # automazione Automazione VMC Master > 10 choose 197 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_comando_non_eseguito')]}, alias='Spia Comando non eseguito del Calendario OFF: il comando lo rifà il Calendario (la fascia finita o iniziata comanda da sé la VMC)')
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.verifica()
    raise Ferma('Ripresa lasciata al Calendario')


async def s1574(r):
    # automazione Automazione VMC Master > 10 choose 197 > 2 else
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0626, )):
        await r.sotto(s1575)


async def s1575(r):
    # automazione Automazione VMC Master > 10 choose 197 > 2 else > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_comando_non_eseguito')]})
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_comando_non_eseguito')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.verifica()
    raise Ferma('Ripresa lasciata al Calendario (comando del Calendario in sospeso)')


async def s1576(r):
    # automazione Automazione VMC Master > 10 choose 197 > 4 then
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0827, )):
        await r.sotto(s1577)
    r.verifica()
    if r.prova((k0828, )):
        await r.sotto(s1578)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta Δ Temp. mantenuta")


async def s1577(r):
    # automazione Automazione VMC Master > 10 choose 197 > 4 then > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': Modello(M.m1078)})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': Modello(M.m1079)})


async def s1578(r):
    # automazione Automazione VMC Master > 10 choose 197 > 4 then > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s1579(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1580, (k0235, ))
    r.verifica()
    if r.prova((k0236, )):
        await r.sotto(s1582)
    else:
        await r.sotto(s1583)
    r.verifica()
    if r.prova((k0237, )):
        await r.sotto(s1584)


async def s1580(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 0 > 2 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1581)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s1581(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 0 > 2 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1582(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 0 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0545)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1583(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 0 > 3 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1584(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 0 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s1585(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 1
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0630, )):
        await r.sotto(s1586)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1587, (k0202, ))
    r.verifica()
    if r.prova((k0203, )):
        await r.sotto(s1589)
    else:
        await r.sotto(s1590)
    r.verifica()
    if r.prova((k0243, )):
        await r.sotto(s1591)


async def s1586(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 1 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})


async def s1587(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 1 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1588)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s1588(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 1 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1589(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 1 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0573)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1590(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 1 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1591(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 1 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s1592(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 2
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0632, )):
        await r.sotto(s1593)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1594, (k0209, ))
    r.verifica()
    if r.prova((k0210, )):
        await r.sotto(s1596)
    else:
        await r.sotto(s1597)
    r.verifica()
    if r.prova((k0247, )):
        await r.sotto(s1598)


async def s1593(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 2 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})


async def s1594(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 2 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1595)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s1595(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 2 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1596(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 2 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0580)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1597(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 2 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1598(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 2 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_2')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s1599(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 3
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0634, )):
        await r.sotto(s1600)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1601, (k0212, ))
    r.verifica()
    if r.prova((k0213, )):
        await r.sotto(s1603)
    else:
        await r.sotto(s1604)
    r.verifica()
    if r.prova((k0250, )):
        await r.sotto(s1605)


async def s1600(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 3 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})


async def s1601(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 3 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1602)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s1602(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 3 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1603(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 3 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0583)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1604(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 3 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1605(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 3 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_3')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s1606(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 4
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0636, )):
        await r.sotto(s1607)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1608, (k0215, ))
    r.verifica()
    if r.prova((k0216, )):
        await r.sotto(s1610)
    else:
        await r.sotto(s1611)
    r.verifica()
    if r.prova((k0253, )):
        await r.sotto(s1612)


async def s1607(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 4 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})


async def s1608(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 4 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1609)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s1609(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 4 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1610(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 4 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0586)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1611(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 4 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1612(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 4 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s1613(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 5
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0638, )):
        await r.sotto(s1614)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1615, (k0229, ))
    r.verifica()
    if r.prova((k0230, )):
        await r.sotto(s1617)
    else:
        await r.sotto(s1618)
    r.verifica()
    if r.prova((k0267, )):
        await r.sotto(s1619)


async def s1614(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 5 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})


async def s1615(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 5 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1616)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s1616(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 5 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1617(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 5 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0600)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1618(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 5 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1619(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 5 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s1620(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 6
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0640, )):
        await r.sotto(s1621)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1622, (k0218, ))
    r.verifica()
    if r.prova((k0219, )):
        await r.sotto(s1624)
    else:
        await r.sotto(s1625)
    r.verifica()
    if r.prova((k0256, )):
        await r.sotto(s1626)


async def s1621(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 6 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})


async def s1622(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 6 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1623)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s1623(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 6 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1624(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 6 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0589)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1625(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 6 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1626(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 6 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_notturna')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s1627(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 7
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0642, )):
        await r.sotto(s1628)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s1629, (k0223, ))
    r.verifica()
    if r.prova((k0224, )):
        await r.sotto(s1631)
    else:
        await r.sotto(s1632)
    r.verifica()
    if r.prova((k0280, )):
        await r.sotto(s1633)


async def s1628(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 7 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})


async def s1629(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 7 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1630)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s1630(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 7 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1631(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 7 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0594)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s1632(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 7 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s1633(r):
    # automazione Automazione VMC Master > 10 choose 197 > 5 choose 7 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')]})


async def s1634(r):
    # script vmc_master_aggiorna_elenco_entita_temperatura_esterna
    c, V = r.c, r.V
    await r.servizio('input_select.set_options', {'options': Modello(M.m1191)}, {'entity_id': [c.N('input_select.vmc_master_selected_temp_external_entity')]})
    await r.pausa(timedelta(days=0, seconds=2, microseconds=0))
    r.verifica()
    if r.prova((k0842, )):
        await r.sotto(s1635)
    elif r.prova((k0841, )):
        await r.sotto(s1640)
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('input_select.vmc_master_selected_temp_external_entity'), c.N('input_text.vmc_master_last_temp_external_entity')]})


async def s1635(r):
    # script vmc_master_aggiorna_elenco_entita_temperatura_esterna > 2 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0838, )):
        await r.sotto(s1636)
    r.verifica()
    if r.prova((k0840, )):
        await r.sotto(s1637)
    r.verifica()
    if r.prova((k0841, )):
        await r.sotto(s1639)


async def s1636(r):
    # script vmc_master_aggiorna_elenco_entita_temperatura_esterna > 2 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_select.select_option', {'option': Modello(M.m1192)}, {'entity_id': [c.N('input_select.vmc_master_selected_temp_external_entity')]})
    await r.servizio('persistent_notification.dismiss', {'notification_id': c.N('vmc_master_aggiorna_entita_temperatura_esterna')})


async def s1637(r):
    # script vmc_master_aggiorna_elenco_entita_temperatura_esterna > 2 choose 0 > 1 choose 0
    c, V = r.c, r.V
    await r.servizio('input_select.select_option', {'option': 'Aggiorna Elenco Entità Temperatura Esterna'}, {'entity_id': [c.N('input_select.vmc_master_selected_temp_external_entity')]})
    r.verifica()
    if r.prova((k0839, )):
        await r.sotto(s1638)


async def s1638(r):
    # script vmc_master_aggiorna_elenco_entita_temperatura_esterna > 2 choose 0 > 1 choose 0 > 1 then
    c, V = r.c, r.V
    await r.servizio('persistent_notification.create', {'notification_id': c.N('vmc_master_aggiorna_entita_temperatura_esterna'), 'title': Modello(M.m0953), 'message': "Aggiornare Manualmente l'Entità Temperatura Esterna"})


async def s1639(r):
    # script vmc_master_aggiorna_elenco_entita_temperatura_esterna > 2 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m1196)}, {'entity_id': [c.N('input_text.vmc_master_last_temp_external_entity')]})


async def s1640(r):
    # script vmc_master_aggiorna_elenco_entita_temperatura_esterna > 2 choose 1
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m1196)}, {'entity_id': [c.N('input_text.vmc_master_last_temp_external_entity')]})
    await r.servizio('persistent_notification.dismiss', {'notification_id': c.N('vmc_master_aggiorna_entita_temperatura_esterna')})


async def s1641(r):
    # script vmc_master_aggiorna_elenco_entita_temperatura_interna
    c, V = r.c, r.V
    await r.servizio('input_select.set_options', {'options': Modello(M.m1199)}, {'entity_id': [c.N('input_select.vmc_master_selected_temp_internal_entity')]})
    await r.pausa(timedelta(days=0, seconds=2, microseconds=0))
    r.verifica()
    if r.prova((k0847, )):
        await r.sotto(s1642)
    elif r.prova((k0846, )):
        await r.sotto(s1647)
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('input_select.vmc_master_selected_temp_internal_entity'), c.N('input_text.vmc_master_last_temp_internal_entity')]})


async def s1642(r):
    # script vmc_master_aggiorna_elenco_entita_temperatura_interna > 2 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0843, )):
        await r.sotto(s1643)
    r.verifica()
    if r.prova((k0845, )):
        await r.sotto(s1644)
    r.verifica()
    if r.prova((k0846, )):
        await r.sotto(s1646)


async def s1643(r):
    # script vmc_master_aggiorna_elenco_entita_temperatura_interna > 2 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_select.select_option', {'option': Modello(M.m1200)}, {'entity_id': [c.N('input_select.vmc_master_selected_temp_internal_entity')]})
    await r.servizio('persistent_notification.dismiss', {'notification_id': c.N('vmc_master_aggiorna_entita_temperatura_interna')})


async def s1644(r):
    # script vmc_master_aggiorna_elenco_entita_temperatura_interna > 2 choose 0 > 1 choose 0
    c, V = r.c, r.V
    await r.servizio('input_select.select_option', {'option': 'Aggiorna Elenco Entità Temperatura Interna'}, {'entity_id': [c.N('input_select.vmc_master_selected_temp_internal_entity')]})
    r.verifica()
    if r.prova((k0844, )):
        await r.sotto(s1645)


async def s1645(r):
    # script vmc_master_aggiorna_elenco_entita_temperatura_interna > 2 choose 0 > 1 choose 0 > 1 then
    c, V = r.c, r.V
    await r.servizio('persistent_notification.create', {'notification_id': c.N('vmc_master_aggiorna_entita_temperatura_interna'), 'title': Modello(M.m0953), 'message': "Aggiornare Manualmente l'Entità Temperatura Interna"})


async def s1646(r):
    # script vmc_master_aggiorna_elenco_entita_temperatura_interna > 2 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m1204)}, {'entity_id': [c.N('input_text.vmc_master_last_temp_internal_entity')]})


async def s1647(r):
    # script vmc_master_aggiorna_elenco_entita_temperatura_interna > 2 choose 1
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m1204)}, {'entity_id': [c.N('input_text.vmc_master_last_temp_internal_entity')]})
    await r.servizio('persistent_notification.dismiss', {'notification_id': c.N('vmc_master_aggiorna_entita_temperatura_interna')})


async def s1648(r):
    # script vmc_master_aggiorna_elenco_entita_umidita_esterna
    c, V = r.c, r.V
    await r.servizio('input_select.set_options', {'options': Modello(M.m1207)}, {'entity_id': [c.N('input_select.vmc_master_selected_humidity_external_entity')]})
    await r.pausa(timedelta(days=0, seconds=2, microseconds=0))
    r.verifica()
    if r.prova((k0852, )):
        await r.sotto(s1649)
    elif r.prova((k0851, )):
        await r.sotto(s1654)
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('input_select.vmc_master_selected_humidity_external_entity'), c.N('input_text.vmc_master_last_humidity_external_entity')]})


async def s1649(r):
    # script vmc_master_aggiorna_elenco_entita_umidita_esterna > 2 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0848, )):
        await r.sotto(s1650)
    r.verifica()
    if r.prova((k0850, )):
        await r.sotto(s1651)
    r.verifica()
    if r.prova((k0851, )):
        await r.sotto(s1653)


async def s1650(r):
    # script vmc_master_aggiorna_elenco_entita_umidita_esterna > 2 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_select.select_option', {'option': Modello(M.m1208)}, {'entity_id': [c.N('input_select.vmc_master_selected_humidity_external_entity')]})
    await r.servizio('persistent_notification.dismiss', {'notification_id': c.N('vmc_master_aggiorna_entita_umidita_esterna')})


async def s1651(r):
    # script vmc_master_aggiorna_elenco_entita_umidita_esterna > 2 choose 0 > 1 choose 0
    c, V = r.c, r.V
    await r.servizio('input_select.select_option', {'option': 'Aggiorna Elenco Entità Umidità Esterna'}, {'entity_id': [c.N('input_select.vmc_master_selected_humidity_external_entity')]})
    r.verifica()
    if r.prova((k0849, )):
        await r.sotto(s1652)


async def s1652(r):
    # script vmc_master_aggiorna_elenco_entita_umidita_esterna > 2 choose 0 > 1 choose 0 > 1 then
    c, V = r.c, r.V
    await r.servizio('persistent_notification.create', {'notification_id': c.N('vmc_master_aggiorna_entita_umidita_esterna'), 'title': Modello(M.m0953), 'message': "Aggiornare Manualmente l'Entità Umidità Esterna"})


async def s1653(r):
    # script vmc_master_aggiorna_elenco_entita_umidita_esterna > 2 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m1212)}, {'entity_id': [c.N('input_text.vmc_master_last_humidity_external_entity')]})


async def s1654(r):
    # script vmc_master_aggiorna_elenco_entita_umidita_esterna > 2 choose 1
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m1212)}, {'entity_id': [c.N('input_text.vmc_master_last_humidity_external_entity')]})
    await r.servizio('persistent_notification.dismiss', {'notification_id': c.N('vmc_master_aggiorna_entita_umidita_esterna')})


async def s1655(r):
    # script vmc_master_aggiorna_elenco_entita_umidita_interna
    c, V = r.c, r.V
    await r.servizio('input_select.set_options', {'options': Modello(M.m1215)}, {'entity_id': [c.N('input_select.vmc_master_selected_humidity_internal_entity')]})
    await r.pausa(timedelta(days=0, seconds=2, microseconds=0))
    r.verifica()
    if r.prova((k0857, )):
        await r.sotto(s1656)
    elif r.prova((k0856, )):
        await r.sotto(s1661)
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('input_select.vmc_master_selected_humidity_internal_entity'), c.N('input_text.vmc_master_last_humidity_internal_entity')]})


async def s1656(r):
    # script vmc_master_aggiorna_elenco_entita_umidita_interna > 2 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0853, )):
        await r.sotto(s1657)
    r.verifica()
    if r.prova((k0855, )):
        await r.sotto(s1658)
    r.verifica()
    if r.prova((k0856, )):
        await r.sotto(s1660)


async def s1657(r):
    # script vmc_master_aggiorna_elenco_entita_umidita_interna > 2 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_select.select_option', {'option': Modello(M.m1216)}, {'entity_id': [c.N('input_select.vmc_master_selected_humidity_internal_entity')]})
    await r.servizio('persistent_notification.dismiss', {'notification_id': c.N('vmc_master_aggiorna_entita_umidita_interna')})


async def s1658(r):
    # script vmc_master_aggiorna_elenco_entita_umidita_interna > 2 choose 0 > 1 choose 0
    c, V = r.c, r.V
    await r.servizio('input_select.select_option', {'option': 'Aggiorna Elenco Entità Umidità Interna'}, {'entity_id': [c.N('input_select.vmc_master_selected_humidity_internal_entity')]})
    r.verifica()
    if r.prova((k0854, )):
        await r.sotto(s1659)


async def s1659(r):
    # script vmc_master_aggiorna_elenco_entita_umidita_interna > 2 choose 0 > 1 choose 0 > 1 then
    c, V = r.c, r.V
    await r.servizio('persistent_notification.create', {'notification_id': c.N('vmc_master_aggiorna_entita_umidita_interna'), 'title': Modello(M.m0953), 'message': "Aggiornare Manualmente l'Entità Umidità Interna"})


async def s1660(r):
    # script vmc_master_aggiorna_elenco_entita_umidita_interna > 2 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m1220)}, {'entity_id': [c.N('input_text.vmc_master_last_humidity_internal_entity')]})


async def s1661(r):
    # script vmc_master_aggiorna_elenco_entita_umidita_interna > 2 choose 1
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m1220)}, {'entity_id': [c.N('input_text.vmc_master_last_humidity_internal_entity')]})
    await r.servizio('persistent_notification.dismiss', {'notification_id': c.N('vmc_master_aggiorna_entita_umidita_interna')})


async def s1662(r):
    # script vmc_master_aggiorna_elenco_entita_co2_interna
    c, V = r.c, r.V
    await r.servizio('input_select.set_options', {'options': Modello(M.m1223)}, {'entity_id': [c.N('input_select.vmc_master_selected_co2_internal_entity')]})
    await r.pausa(timedelta(days=0, seconds=2, microseconds=0))
    r.verifica()
    if r.prova((k0862, )):
        await r.sotto(s1663)
    elif r.prova((k0861, )):
        await r.sotto(s1668)
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('input_select.vmc_master_selected_co2_internal_entity'), c.N('input_text.vmc_master_last_co2_internal_entity')]})


async def s1663(r):
    # script vmc_master_aggiorna_elenco_entita_co2_interna > 2 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0858, )):
        await r.sotto(s1664)
    r.verifica()
    if r.prova((k0860, )):
        await r.sotto(s1665)
    r.verifica()
    if r.prova((k0861, )):
        await r.sotto(s1667)


async def s1664(r):
    # script vmc_master_aggiorna_elenco_entita_co2_interna > 2 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_select.select_option', {'option': Modello(M.m1224)}, {'entity_id': [c.N('input_select.vmc_master_selected_co2_internal_entity')]})
    await r.servizio('persistent_notification.dismiss', {'notification_id': c.N('vmc_master_aggiorna_entita_co2_interna')})


async def s1665(r):
    # script vmc_master_aggiorna_elenco_entita_co2_interna > 2 choose 0 > 1 choose 0
    c, V = r.c, r.V
    await r.servizio('input_select.select_option', {'option': 'Aggiorna Elenco Entità CO₂ Interna'}, {'entity_id': [c.N('input_select.vmc_master_selected_co2_internal_entity')]})
    r.verifica()
    if r.prova((k0859, )):
        await r.sotto(s1666)


async def s1666(r):
    # script vmc_master_aggiorna_elenco_entita_co2_interna > 2 choose 0 > 1 choose 0 > 1 then
    c, V = r.c, r.V
    await r.servizio('persistent_notification.create', {'notification_id': c.N('vmc_master_aggiorna_entita_co2_interna'), 'title': Modello(M.m0953), 'message': "Aggiornare Manualmente l'Entità CO2 Interna"})


async def s1667(r):
    # script vmc_master_aggiorna_elenco_entita_co2_interna > 2 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m1228)}, {'entity_id': [c.N('input_text.vmc_master_last_co2_internal_entity')]})


async def s1668(r):
    # script vmc_master_aggiorna_elenco_entita_co2_interna > 2 choose 1
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m1228)}, {'entity_id': [c.N('input_text.vmc_master_last_co2_internal_entity')]})
    await r.servizio('persistent_notification.dismiss', {'notification_id': c.N('vmc_master_aggiorna_entita_co2_interna')})


async def s1669(r):
    # script vmc_master_aggiorna_elenco_entita_notifica_dispositivo
    c, V = r.c, r.V
    await r.servizio('input_select.set_options', {'options': Modello(M.m1231)}, {'entity_id': [c.N('input_select.vmc_master_selected_notification_device')]})
    await r.pausa(timedelta(days=0, seconds=2, microseconds=0))
    r.verifica()
    if r.prova((k0868, )):
        await r.sotto(s1670)
    elif r.prova((k0867, )):
        await r.sotto(s1677)
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('input_select.vmc_master_selected_notification_device'), c.N('input_text.vmc_master_last_notification_device')]})


async def s1670(r):
    # script vmc_master_aggiorna_elenco_entita_notifica_dispositivo > 2 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0863, )):
        await r.sotto(s1671)
    r.verifica()
    if r.prova((k0866, )):
        await r.sotto(s1672)
    r.verifica()
    if r.prova((k0867, )):
        await r.sotto(s1676)


async def s1671(r):
    # script vmc_master_aggiorna_elenco_entita_notifica_dispositivo > 2 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_select.select_option', {'option': Modello(M.m1232)}, {'entity_id': [c.N('input_select.vmc_master_selected_notification_device')]})
    await r.servizio('persistent_notification.dismiss', {'notification_id': c.N('vmc_master_aggiorna_entita_dispositivo_notifica')})


async def s1672(r):
    # script vmc_master_aggiorna_elenco_entita_notifica_dispositivo > 2 choose 0 > 1 choose 0
    c, V = r.c, r.V
    await r.servizio('input_select.select_option', {'option': 'Aggiorna Elenco Dispositivi per Invio Notifica'}, {'entity_id': [c.N('input_select.vmc_master_selected_notification_device')]})
    r.verifica()
    if r.prova((k0865, )):
        await r.sotto(s1673)


async def s1673(r):
    # script vmc_master_aggiorna_elenco_entita_notifica_dispositivo > 2 choose 0 > 1 choose 0 > 1 then
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0864, )):
        await r.sotto(s1674)
    else:
        await r.sotto(s1675)


async def s1674(r):
    # script vmc_master_aggiorna_elenco_entita_notifica_dispositivo > 2 choose 0 > 1 choose 0 > 1 then > 0 then
    c, V = r.c, r.V
    await r.servizio('persistent_notification.create', {'notification_id': c.N('vmc_master_aggiorna_entita_dispositivo_notifica'), 'title': Modello(M.m0953), 'message': "Aggiornare Manualmente l'Entità Dispositivo di Notifica"})


async def s1675(r):
    # script vmc_master_aggiorna_elenco_entita_notifica_dispositivo > 2 choose 0 > 1 choose 0 > 1 then > 0 else
    c, V = r.c, r.V
    await r.servizio('persistent_notification.create', {'notification_id': c.N('vmc_master_aggiorna_entita_dispositivo_notifica'), 'title': Modello(M.m0953), 'message': "Nessun cellulare con l'app Home Assistant: installare l'app sul cellulare, accedere a Home Assistant e poi scegliere il cellulare nella finestra «Opzioni - Sensori da Selezionare», «Seleziona Dispositivo per Invio Notifica»"})


async def s1676(r):
    # script vmc_master_aggiorna_elenco_entita_notifica_dispositivo > 2 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m1237)}, {'entity_id': [c.N('input_text.vmc_master_last_notification_device')]})


async def s1677(r):
    # script vmc_master_aggiorna_elenco_entita_notifica_dispositivo > 2 choose 1
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m1237)}, {'entity_id': [c.N('input_text.vmc_master_last_notification_device')]})
    await r.servizio('persistent_notification.dismiss', {'notification_id': c.N('vmc_master_aggiorna_entita_dispositivo_notifica')})


async def s1678(r):
    # script vmc_master_aggiorna_elenco_entita_media_player
    c, V = r.c, r.V
    await r.servizio('input_select.set_options', {'options': Modello(M.m1240)}, {'entity_id': [c.N('input_select.vmc_master_selected_media_player_entity')]})
    await r.pausa(timedelta(days=0, seconds=2, microseconds=0))
    r.verifica()
    if r.prova((k0873, )):
        await r.sotto(s1679)
    elif r.prova((k0872, )):
        await r.sotto(s1686)
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('input_select.vmc_master_selected_media_player_entity'), c.N('input_text.vmc_master_last_media_player_entity')]})


async def s1679(r):
    # script vmc_master_aggiorna_elenco_entita_media_player > 2 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0869, )):
        await r.sotto(s1680)
    r.verifica()
    if r.prova((k0871, )):
        await r.sotto(s1681)
    r.verifica()
    if r.prova((k0872, )):
        await r.sotto(s1685)


async def s1680(r):
    # script vmc_master_aggiorna_elenco_entita_media_player > 2 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_select.select_option', {'option': Modello(M.m1241)}, {'entity_id': [c.N('input_select.vmc_master_selected_media_player_entity')]})
    await r.servizio('persistent_notification.dismiss', {'notification_id': c.N('vmc_master_aggiorna_entita_media_player')})


async def s1681(r):
    # script vmc_master_aggiorna_elenco_entita_media_player > 2 choose 0 > 1 choose 0
    c, V = r.c, r.V
    await r.servizio('input_select.select_option', {'option': 'Aggiorna Elenco Media Player'}, {'entity_id': [c.N('input_select.vmc_master_selected_media_player_entity')]})
    r.verifica()
    if r.prova((k0865, )):
        await r.sotto(s1682)


async def s1682(r):
    # script vmc_master_aggiorna_elenco_entita_media_player > 2 choose 0 > 1 choose 0 > 1 then
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0870, )):
        await r.sotto(s1683)
    else:
        await r.sotto(s1684)


async def s1683(r):
    # script vmc_master_aggiorna_elenco_entita_media_player > 2 choose 0 > 1 choose 0 > 1 then > 0 then
    c, V = r.c, r.V
    await r.servizio('persistent_notification.create', {'notification_id': c.N('vmc_master_aggiorna_entita_media_player'), 'title': Modello(M.m0953), 'message': "Aggiornare Manualmente l'Entità Media Player"})


async def s1684(r):
    # script vmc_master_aggiorna_elenco_entita_media_player > 2 choose 0 > 1 choose 0 > 1 then > 0 else
    c, V = r.c, r.V
    await r.servizio('persistent_notification.create', {'notification_id': c.N('vmc_master_aggiorna_entita_media_player'), 'title': Modello(M.m0953), 'message': 'Nessun media player in Home Assistant: aggiungere il media player (per esempio un altoparlante smart) a Home Assistant e poi sceglierlo nella finestra «Opzioni - Audio», «Seleziona Media Player»'})


async def s1685(r):
    # script vmc_master_aggiorna_elenco_entita_media_player > 2 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m1245)}, {'entity_id': [c.N('input_text.vmc_master_last_media_player_entity')]})


async def s1686(r):
    # script vmc_master_aggiorna_elenco_entita_media_player > 2 choose 1
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m1245)}, {'entity_id': [c.N('input_text.vmc_master_last_media_player_entity')]})
    await r.servizio('persistent_notification.dismiss', {'notification_id': c.N('vmc_master_aggiorna_entita_media_player')})


async def s1687(r):
    # script vmc_master_notifica_errore_temp_esterna
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0874, )):
        await r.sotto(s1688)


async def s1688(r):
    # script vmc_master_notifica_errore_temp_esterna > 0 choose 0
    c, V = r.c, r.V
    await r.servizio(Modello(M.m1248), {'title': Modello(M.m1249), 'message': Modello(M.m1250)})


async def s1689(r):
    # script vmc_master_notifica_errore_temp_interna
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0874, )):
        await r.sotto(s1690)


async def s1690(r):
    # script vmc_master_notifica_errore_temp_interna > 0 choose 0
    c, V = r.c, r.V
    await r.servizio(Modello(M.m1248), {'title': Modello(M.m1249), 'message': Modello(M.m1252)})


async def s1691(r):
    # script vmc_master_notifica_errore_umidita_esterna
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0874, )):
        await r.sotto(s1692)


async def s1692(r):
    # script vmc_master_notifica_errore_umidita_esterna > 0 choose 0
    c, V = r.c, r.V
    await r.servizio(Modello(M.m1248), {'title': Modello(M.m1249), 'message': Modello(M.m1253)})


async def s1693(r):
    # script vmc_master_notifica_errore_umidita_interna
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0874, )):
        await r.sotto(s1694)


async def s1694(r):
    # script vmc_master_notifica_errore_umidita_interna > 0 choose 0
    c, V = r.c, r.V
    await r.servizio(Modello(M.m1248), {'title': Modello(M.m1249), 'message': Modello(M.m1254)})


async def s1695(r):
    # script vmc_master_notifica_errore_co2_interna
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0874, )):
        await r.sotto(s1696)


async def s1696(r):
    # script vmc_master_notifica_errore_co2_interna > 0 choose 0
    c, V = r.c, r.V
    await r.servizio(Modello(M.m1248), {'title': Modello(M.m1249), 'message': Modello(M.m1255)})


async def s1697(r):
    # script vmc_master_notifica_cambio_filtro
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0874, )):
        await r.sotto(s1698)


async def s1698(r):
    # script vmc_master_notifica_cambio_filtro > 0 choose 0
    c, V = r.c, r.V
    await r.servizio(Modello(M.m1248), {'title': Modello(M.m1249), 'message': Modello(M.m1256)})


async def s1699(r):
    # script vmc_master_notifica_velocita_0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0875, )):
        await r.sotto(s1700)


async def s1700(r):
    # script vmc_master_notifica_velocita_0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio(Modello(M.m1248), {'title': Modello(M.m1249), 'message': Modello(M.m1257)})


async def s1701(r):
    # script vmc_master_notifica_velocita_diversa_da_0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0876, )):
        await r.sotto(s1702)


async def s1702(r):
    # script vmc_master_notifica_velocita_diversa_da_0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio(Modello(M.m1248), {'title': Modello(M.m1249), 'message': Modello(M.m1257)})


async def s1703(r):
    # script vmc_master_notifica_errore_media_player
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0877, )):
        await r.sotto(s1704)


async def s1704(r):
    # script vmc_master_notifica_errore_media_player > 0 choose 0
    c, V = r.c, r.V
    await r.servizio(Modello(M.m1248), {'title': Modello(M.m1249), 'message': Modello(M.m1260)})


async def s1705(r):
    # script vmc_master_reset_filtro_vmc
    c, V = r.c, r.V
    await r.servizio('timer.start', None, {'entity_id': [c.N('timer.vmc_master_countdown_script_reset_filtro')]})
    await r.servizio(c.N('shell_command.vmc_master_reset_filtro'))
    await r.pausa(timedelta(days=0, seconds=5, microseconds=0))
    await r.servizio('timer.cancel', None, {'entity_id': [c.N('timer.vmc_master_countdown_script_reset_filtro')]})


async def s1706(r):
    # script vmc_master_pulisci_cronologia_audio
    c, V = r.c, r.V
    await r.servizio('tts.clear_cache')
    await r.pausa(timedelta(days=0, seconds=2, microseconds=0))


async def s1707(r):
    # script vmc_master_pulisci_cronologia_entita
    c, V = r.c, r.V
    await r.servizio('recorder.purge_entities', {'keep_days': 0, 'entity_id': [c.N('automation.vmc_master_aggiorna_aria_scambiata_e_gestisci_countdown'), c.N('automation.automazione_vmc_master'), c.N('automation.vmc_master_riepilogo_audio_avvio'), c.N('automation.vmc_master_audio_allerte_e_stato'), c.N('automation.vmc_master_riallineamento_allerte_al_riavvio'), c.N('automation.vmc_master_cambio_ip_vmc_riavvio_di_h_a'), c.N('automation.vmc_master_countdown_attese_automazione'), c.N('automation.vmc_master_inizializza_tempi_di_attesa'), c.N('automation.vmc_master_countdown_letture_vmc'), c.N('automation.vmc_master_esclusivita_finestre_opzioni'), c.N('automation.vmc_master_registro_comandi_e_scelte'), c.N('automation.vmc_master_rimando_della_scelta'), c.N('automation.vmc_master_letture_ravvicinate'), c.N('automation.vmc_master_ripartenza_della_vmc'), c.N('input_boolean.vmc_master_opzione_finestra_prossime_letture'), c.N('timer.vmc_master_lettura_ping'), c.N('timer.vmc_master_lettura_ventilazione'), c.N('timer.vmc_master_lettura_ambientali'), c.N('timer.vmc_master_lettura_lan'), c.N('timer.vmc_master_lettura_nome'), c.N('timer.vmc_master_countdown_script_agg_sensori'), c.N('timer.vmc_master_countdown_script_panic_button'), c.N('timer.vmc_master_countdown_script_inizializzazione'), c.N('timer.vmc_master_countdown_script_reset_filtro'), c.N('timer.vmc_master_countdown_avvio_home_assistant'), c.N('timer.vmc_master_countdown_riattivazione_allerte'), c.N('timer.vmc_master_countdown_fase_allerte'), c.N('script.vmc_master_ripristina_tempi_attesa'), c.N('sensor.vmc_master_velocita_registrata'), c.N('binary_sensor.vmc_master_tasto_velocita_0'), c.N('binary_sensor.vmc_master_tasto_velocita_1'), c.N('binary_sensor.vmc_master_tasto_velocita_2'), c.N('binary_sensor.vmc_master_tasto_velocita_3'), c.N('binary_sensor.vmc_master_tasto_velocita_4'), c.N('binary_sensor.vmc_master_tasto_notturna'), c.N('binary_sensor.vmc_master_tasto_iperventilazione'), c.N('binary_sensor.vmc_master_tasto_free_heating'), c.N('binary_sensor.vmc_master_tasto_free_cooling'), c.N('binary_sensor.vmc_master_tasto_free_cool_heat'), c.N('binary_sensor.vmc_master_tasto_sensori_on'), c.N('binary_sensor.vmc_master_tasto_sensori_off'), c.N('binary_sensor.vmc_master_tasto_led_pannello_on'), c.N('binary_sensor.vmc_master_tasto_led_pannello_off'), c.N('binary_sensor.vmc_master_black_out_rilevato'), c.N('input_boolean.vmc_master_attese_inizializzate'), c.N('input_boolean.vmc_master_opzione_finestra_tempi_attesa'), c.N('timer.vmc_master_countdown_pdr_cambio'), c.N('timer.vmc_master_countdown_pdr_ripristino'), c.N('timer.vmc_master_countdown_free_heating_annullamento'), c.N('timer.vmc_master_countdown_free_heating_sospensione'), c.N('timer.vmc_master_countdown_free_heating_ripristino'), c.N('timer.vmc_master_countdown_free_cooling_annullamento'), c.N('timer.vmc_master_countdown_free_cooling_sospensione'), c.N('timer.vmc_master_countdown_free_cooling_ripristino'), c.N('timer.vmc_master_countdown_inquinanti_avvio'), c.N('timer.vmc_master_countdown_inquinanti_fine'), c.N('timer.vmc_master_countdown_inquinanti_memoria'), c.N('timer.vmc_master_countdown_umidita_avvio'), c.N('timer.vmc_master_countdown_umidita_fine'), c.N('timer.vmc_master_countdown_umidita_memoria'), c.N('timer.vmc_master_countdown_delta_avvio'), c.N('timer.vmc_master_countdown_delta_fine'), c.N('timer.vmc_master_countdown_delta_memoria'), c.N('timer.vmc_master_countdown_blackout_rilevazione'), c.N('timer.vmc_master_countdown_blackout_ripristino'), c.N('timer.vmc_master_countdown_calendario_inizio'), c.N('timer.vmc_master_countdown_calendario_fine'), c.N('timer.vmc_master_countdown_avvisi'), c.N('input_text.vmc_master_countdown_pdr_cambio'), c.N('input_text.vmc_master_countdown_pdr_ripristino'), c.N('input_text.vmc_master_countdown_free_heating_annullamento'), c.N('input_text.vmc_master_countdown_free_heating_sospensione'), c.N('input_text.vmc_master_countdown_free_heating_ripristino'), c.N('input_text.vmc_master_countdown_free_cooling_annullamento'), c.N('input_text.vmc_master_countdown_free_cooling_sospensione'), c.N('input_text.vmc_master_countdown_free_cooling_ripristino'), c.N('input_text.vmc_master_countdown_inquinanti_avvio'), c.N('input_text.vmc_master_countdown_inquinanti_fine'), c.N('input_text.vmc_master_countdown_inquinanti_memoria'), c.N('input_text.vmc_master_countdown_umidita_avvio'), c.N('input_text.vmc_master_countdown_umidita_fine'), c.N('input_text.vmc_master_countdown_umidita_memoria'), c.N('input_text.vmc_master_countdown_delta_avvio'), c.N('input_text.vmc_master_countdown_delta_fine'), c.N('input_text.vmc_master_countdown_delta_memoria'), c.N('input_text.vmc_master_countdown_blackout_rilevazione'), c.N('input_text.vmc_master_countdown_blackout_ripristino'), c.N('input_text.vmc_master_countdown_calendario_inizio'), c.N('input_text.vmc_master_countdown_calendario_fine'), c.N('input_text.vmc_master_countdown_avvisi'), c.N('input_text.vmc_master_ultima_scelta_utente'), c.N('input_text.vmc_master_ultimi_comandi_automazione'), c.N('input_text.vmc_master_ultime_letture_velocita'), c.N('input_text.vmc_master_comandi_in_viaggio'), c.N('input_text.vmc_master_scelta_di_prima'), c.N('input_text.vmc_master_comando_non_eseguito'), c.N('input_text.vmc_master_ultime_aperture_finestra_opzioni'), c.N('input_number.vmc_master_attesa_pdr_cambio'), c.N('input_number.vmc_master_attesa_pdr_cambio_inquinanti'), c.N('input_number.vmc_master_attesa_pdr_ripristino'), c.N('input_number.vmc_master_attesa_pdr_ripristino_inquinanti'), c.N('input_number.vmc_master_attesa_free_sospensione'), c.N('input_number.vmc_master_attesa_free_sospensione_inquinanti'), c.N('input_number.vmc_master_attesa_free_ripristino'), c.N('input_number.vmc_master_attesa_free_ripristino_inquinanti'), c.N('input_number.vmc_master_attesa_blackout_rilevazione'), c.N('input_number.vmc_master_attesa_blackout_ripristino'), c.N('input_number.vmc_master_attesa_calendario_inizio'), c.N('input_number.vmc_master_attesa_calendario_fine'), c.N('input_number.vmc_master_attesa_avvisi'), c.N('input_number.vmc_master_attesa_inquinanti_avvio'), c.N('input_number.vmc_master_attesa_inquinanti_avvio_spia_pdr'), c.N('input_number.vmc_master_attesa_inquinanti_fine'), c.N('input_number.vmc_master_attesa_inquinanti_memoria'), c.N('input_number.vmc_master_attesa_free_annullamento'), c.N('input_number.vmc_master_attesa_umidita_avvio'), c.N('input_number.vmc_master_attesa_umidita_fine'), c.N('input_number.vmc_master_attesa_umidita_memoria'), c.N('input_number.vmc_master_attesa_delta_avvio'), c.N('input_number.vmc_master_attesa_delta_fine'), c.N('input_number.vmc_master_attesa_delta_memoria'), c.N('sensor.vmc_master_temperatura_esterna_selezionata'), c.N('sensor.vmc_master_temperatura_interna_selezionata'), c.N('sensor.vmc_master_umidita_esterna_selezionata'), c.N('sensor.vmc_master_umidita_interna_selezionata'), c.N('sensor.vmc_master_co2_interna_selezionata'), c.N('sensor.vmc_master_status_ip'), c.N('sensor.vmc_master_status_ventola'), c.N('sensor.vmc_master_sensori'), c.N('sensor.vmc_master_nome'), c.N('sensor.vmc_master_lan'), c.N('sensor.vmc_master_status_ventola_memorizzata'), c.N('sensor.vmc_master_sensori_memorizzata'), c.N('sensor.vmc_master_nome_memorizzata'), c.N('sensor.vmc_master_versione_repository'), c.N('sensor.vmc_master_versione_corrente'), c.N('sensor.vmc_master_verifica_ip_inserito'), c.N('sensor.vmc_master_ip'), c.N('sensor.vmc_master_status_ip_interfaccia'), c.N('sensor.vmc_master_nome_status'), c.N('sensor.vmc_master_status_ventola_lettura_codice'), c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'), c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia'), c.N('sensor.vmc_master_status_sensori_lettura_codice_interpretato'), c.N('sensor.vmc_master_status_led_pannello_lettura_codice_interpretato'), c.N('sensor.vmc_master_temp_esterna_positivo_negativo'), c.N('sensor.vmc_master_temp_interna_positivo_negativo'), c.N('sensor.vmc_master_temp_esterna_status'), c.N('sensor.vmc_master_temp_esterna_status_senza_offset'), c.N('sensor.vmc_master_temp_interna_status'), c.N('sensor.vmc_master_temp_interna_status_senza_offset'), c.N('sensor.vmc_master_umidita_esterna_status'), c.N('sensor.vmc_master_umidita_interna_status'), c.N('sensor.vmc_master_umidita_interna_status_senza_offset'), c.N('sensor.vmc_master_co2_status'), c.N('sensor.vmc_master_co2_status_senza_offset'), c.N('sensor.vmc_master_voc_status'), c.N('sensor.vmc_master_voc_status_senza_offset'), c.N('sensor.vmc_master_umidita_interna_status_verifica_soglia_valore'), c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto_valore'), c.N('sensor.vmc_master_punto_di_rugiada_valore'), c.N('sensor.vmc_master_umidita_interna_status_verifica_soglia'), c.N('sensor.vmc_master_co2_status_verifica_soglia'), c.N('sensor.vmc_master_voc_status_verifica_soglia'), c.N('sensor.vmc_master_congelamento_verifica_soglia'), c.N('sensor.vmc_master_delta_temp_verifica_soglia'), c.N('sensor.vmc_master_punto_di_rugiada_interno'), c.N('sensor.vmc_master_punto_di_rugiada_esterno'), c.N('sensor.vmc_master_punto_di_rugiada_interno_esterno_non_calcolabile'), c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto'), c.N('sensor.vmc_master_umidita_assoluta_interna'), c.N('sensor.vmc_master_umidita_assoluta_esterna'), c.N('sensor.vmc_master_temp_esterna_status_grafico'), c.N('sensor.vmc_master_temp_interna_status_grafico'), c.N('sensor.vmc_master_umidita_esterna_status_grafico'), c.N('sensor.vmc_master_umidita_interna_status_grafico'), c.N('sensor.vmc_master_co2_status_grafico'), c.N('sensor.vmc_master_voc_status_grafico'), c.N('sensor.vmc_master_punto_di_rugiada_esterno_grafico'), c.N('sensor.vmc_master_punto_di_rugiada_interno_grafico'), c.N('sensor.vmc_master_punto_di_rugiada_valore_grafico'), c.N('sensor.vmc_master_umidita_assoluta_esterna_grafico'), c.N('sensor.vmc_master_umidita_assoluta_interna_grafico'), c.N('sensor.vmc_master_temp_esterna_status_senza_offset_grafico'), c.N('sensor.vmc_master_temp_interna_status_senza_offset_grafico'), c.N('sensor.vmc_master_umidita_interna_status_senza_offset_grafico'), c.N('sensor.vmc_master_co2_status_senza_offset_grafico'), c.N('sensor.vmc_master_voc_status_senza_offset_grafico'), c.N('sensor.vmc_master_calcolo_confort_interno'), c.N('sensor.vmc_master_status_portata_ventola_lettura_codice_interpretato'), c.N('sensor.vmc_master_status_calcolo_portata_ventola'), c.N('sensor.vmc_master_alert_monitoraggio_umidita'), c.N('sensor.vmc_master_alert_monitoraggio_co2'), c.N('sensor.vmc_master_alert_monitoraggio_voc'), c.N('sensor.vmc_master_alert_monitoraggio_pdr'), c.N('sensor.vmc_master_alert_monitoraggio_congelamento'), c.N('sensor.vmc_master_alert_monitoraggio_delta'), c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling'), c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi'), c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_disabilitato'), c.N('sensor.vmc_master_alert_monitoraggio_offset_tutti_min'), c.N('sensor.vmc_master_alert_monitoraggio_black_out'), c.N('sensor.vmc_master_alert_monitoraggio_totale'), c.N('sensor.vmc_master_spia_pannello_alert_monitoraggio_totale'), c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_interfaccia'), c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2_interfaccia'), c.N('sensor.vmc_master_status_spegnimento_vmc_tramite_calendario_interfaccia'), c.N('sensor.vmc_master_status_spegnimento_vmc_tramite_calendario_2_interfaccia'), c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario'), c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2'), c.N('sensor.vmc_master_status_spegnimento_vmc_tramite_calendario'), c.N('sensor.vmc_master_status_spegnimento_vmc_tramite_calendario_2'), c.N('sensor.vmc_master_status_check_freeheating_freecooling'), c.N('sensor.vmc_master_status_freeheating'), c.N('sensor.vmc_master_status_freecooling'), c.N('sensor.vmc_master_status_mese_corrente_freeheating_o_freecooling'), c.N('sensor.vmc_master_speed_1_fascia_calendario'), c.N('sensor.vmc_master_speed_2_fascia_calendario'), c.N('sensor.vmc_master_mese_1_fascia_freeheating'), c.N('sensor.vmc_master_mese_2_fascia_freeheating'), c.N('sensor.vmc_master_mese_1_fascia_freecooling'), c.N('sensor.vmc_master_mese_2_fascia_freecooling'), c.N('sensor.vmc_master_status_calcolo_aria_scambiata_totale'), c.N('sensor.vmc_master_cicli_ricambio_aria'), c.N('sensor.vmc_master_tempo_mancante_ricambio'), c.N('sensor.vmc_master_temp_interna_numeric'), c.N('sensor.vmc_master_hum_interna_numeric'), c.N('sensor.vmc_master_calcolo_rischio_muffa_4w'), c.N('sensor.vmc_master_calcolo_rischio_muffa_8w'), c.N('sensor.vmc_master_calcolo_rischio_muffa_12w'), c.N('sensor.vmc_master_temp_interna_media_4w'), c.N('sensor.vmc_master_temp_interna_media_8w'), c.N('sensor.vmc_master_temp_interna_media_12w'), c.N('sensor.vmc_master_hum_interna_media_4w'), c.N('sensor.vmc_master_hum_interna_media_8w'), c.N('sensor.vmc_master_hum_interna_media_12w'), c.N('sensor.vmc_master_rischio_muffa_giorni_dati'), c.N('sensor.vmc_master_stato_led_interfaccia'), c.N('sensor.vmc_master_alert_avvio_interfaccia'), c.N('sensor.vmc_master_trend_muffa'), c.N('sensor.vmc_master_trend_muffa_level'), c.N('sensor.vmc_master_trend_muffa_level_numeric'), c.N('input_text.vmc_master_nome_da_inserire'), c.N('input_text.vmc_master_ip_insert'), c.N('input_text.vmc_master_ip_insert_esito'), c.N('input_text.vmc_master_last_temp_external_entity'), c.N('input_text.vmc_master_last_temp_internal_entity'), c.N('input_text.vmc_master_last_humidity_external_entity'), c.N('input_text.vmc_master_last_humidity_internal_entity'), c.N('input_text.vmc_master_last_co2_internal_entity'), c.N('input_text.vmc_master_last_notification_device'), c.N('input_text.vmc_master_tempo_mancante_reset'), c.N('input_text.vmc_master_velocita_precedente'), c.N('input_text.vmc_master_data_totali_aria_scambiata'), c.N('input_text.vmc_master_last_media_player_entity'), c.N('input_select.vmc_master_speed_1_fascia_calendario'), c.N('input_select.vmc_master_speed_2_fascia_calendario'), c.N('input_select.vmc_master_mese_1_fascia_freeheating'), c.N('input_select.vmc_master_mese_2_fascia_freeheating'), c.N('input_select.vmc_master_mese_1_fascia_freecooling'), c.N('input_select.vmc_master_mese_2_fascia_freecooling'), c.N('input_select.vmc_master_selected_temp_external_entity'), c.N('input_select.vmc_master_selected_temp_internal_entity'), c.N('input_select.vmc_master_selected_humidity_external_entity'), c.N('input_select.vmc_master_selected_humidity_internal_entity'), c.N('input_select.vmc_master_selected_co2_internal_entity'), c.N('input_select.vmc_master_selected_notification_device'), c.N('input_select.vmc_master_speed_umidita'), c.N('input_select.vmc_master_selected_media_player_entity'), c.N('input_number.vmc_master_offset_temp_interna'), c.N('input_number.vmc_master_offset_temp_esterna'), c.N('input_number.vmc_master_offset_umidita_interna'), c.N('input_number.vmc_master_offset_umidita_esterna'), c.N('input_number.vmc_master_offset_co2'), c.N('input_number.vmc_master_offset_voc'), c.N('input_number.vmc_master_offset_verifica_impiego_vmc'), c.N('input_number.vmc_master_volume_da_inserire'), c.N('input_number.vmc_master_umidita_avvio'), c.N('input_number.vmc_master_fase_riallineamento_al_riavvio'), c.N('input_number.vmc_master_aria_scambiata_v1'), c.N('input_number.vmc_master_aria_scambiata_v2'), c.N('input_number.vmc_master_aria_scambiata_v3'), c.N('input_number.vmc_master_aria_scambiata_v4'), c.N('input_number.vmc_master_aria_scambiata_iperventilazione'), c.N('input_number.vmc_master_aria_scambiata_notte'), c.N('input_number.vmc_master_aria_scambiata_freecooling'), c.N('input_number.vmc_master_aria_scambiata_ricomincio'), c.N('input_number.vmc_master_audio_volume'), c.N('input_datetime.vmc_master_accensione_lunedi'), c.N('input_datetime.vmc_master_spegnimento_lunedi'), c.N('input_datetime.vmc_master_accensione_lunedi_2'), c.N('input_datetime.vmc_master_spegnimento_lunedi_2'), c.N('input_datetime.vmc_master_accensione_martedi'), c.N('input_datetime.vmc_master_spegnimento_martedi'), c.N('input_datetime.vmc_master_accensione_martedi_2'), c.N('input_datetime.vmc_master_spegnimento_martedi_2'), c.N('input_datetime.vmc_master_accensione_mercoledi'), c.N('input_datetime.vmc_master_spegnimento_mercoledi'), c.N('input_datetime.vmc_master_accensione_mercoledi_2'), c.N('input_datetime.vmc_master_spegnimento_mercoledi_2'), c.N('input_datetime.vmc_master_accensione_giovedi'), c.N('input_datetime.vmc_master_spegnimento_giovedi'), c.N('input_datetime.vmc_master_accensione_giovedi_2'), c.N('input_datetime.vmc_master_spegnimento_giovedi_2'), c.N('input_datetime.vmc_master_accensione_venerdi'), c.N('input_datetime.vmc_master_spegnimento_venerdi'), c.N('input_datetime.vmc_master_accensione_venerdi_2'), c.N('input_datetime.vmc_master_spegnimento_venerdi_2'), c.N('input_datetime.vmc_master_accensione_sabato'), c.N('input_datetime.vmc_master_spegnimento_sabato'), c.N('input_datetime.vmc_master_accensione_sabato_2'), c.N('input_datetime.vmc_master_spegnimento_sabato_2'), c.N('input_datetime.vmc_master_accensione_domenica'), c.N('input_datetime.vmc_master_spegnimento_domenica'), c.N('input_datetime.vmc_master_accensione_domenica_2'), c.N('input_datetime.vmc_master_spegnimento_domenica_2'), c.N('input_datetime.vmc_master_audio_start_time'), c.N('input_datetime.vmc_master_audio_end_time'), c.N('input_boolean.vmc_master_opzioni_avvisi'), c.N('input_boolean.vmc_master_opzioni_avvisi_grafici'), c.N('input_boolean.vmc_master_opzioni_vmc'), c.N('input_boolean.vmc_master_opzioni_offset_sensori'), c.N('input_boolean.vmc_master_opzioni_interruttore_offset_sensori'), c.N('input_boolean.vmc_master_opzioni_monitoraggio_sensori'), c.N('input_boolean.vmc_master_opzioni_interruttore_monitoraggio_sensori_extra'), c.N('input_boolean.vmc_master_opzioni_interruttore_sensori_vmc_interni'), c.N('input_boolean.vmc_master_opzioni_calendario_main'), c.N('input_boolean.vmc_master_opzioni_calendario'), c.N('input_boolean.vmc_master_opzioni_punto_di_rugiada'), c.N('input_boolean.vmc_master_opzioni_free_heating_o_free_cooling'), c.N('input_boolean.vmc_master_opzioni_interruttore_calendario'), c.N('input_boolean.vmc_master_opzioni_lettura_sensori'), c.N('input_boolean.vmc_master_opzioni_scelta_sensori'), c.N('input_boolean.vmc_master_opzioni_elementi_chimici'), c.N('input_boolean.vmc_master_opzione_finestra_audio'), c.N('input_boolean.vmc_master_conferma_pulizia_cronologia'), c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr'), c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_freeheating'), c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_freecooling'), c.N('input_boolean.vmc_master_opzioni_accendi_spegni_avvisi'), c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_co2_e_voc'), c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita'), c.N('input_boolean.vmc_master_opzioni_accendi_spegni_avvisi_spia'), c.N('input_boolean.vmc_master_popup_versione_corrente_vs_repository'), c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_freecooling'), c.N('input_boolean.vmc_master_spia_calendario_lunedi_1'), c.N('input_boolean.vmc_master_spia_calendario_lunedi_2'), c.N('input_boolean.vmc_master_spia_calendario_martedi_1'), c.N('input_boolean.vmc_master_spia_calendario_martedi_2'), c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1'), c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2'), c.N('input_boolean.vmc_master_spia_calendario_giovedi_1'), c.N('input_boolean.vmc_master_spia_calendario_giovedi_2'), c.N('input_boolean.vmc_master_spia_calendario_venerdi_1'), c.N('input_boolean.vmc_master_spia_calendario_venerdi_2'), c.N('input_boolean.vmc_master_spia_calendario_sabato_1'), c.N('input_boolean.vmc_master_spia_calendario_sabato_2'), c.N('input_boolean.vmc_master_spia_calendario_domenica_1'), c.N('input_boolean.vmc_master_spia_calendario_domenica_2'), c.N('input_boolean.vmc_master_spia_calendario_black_out'), c.N('input_boolean.vmc_master_spia_calendario_comando_non_eseguito'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating'), c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), c.N('input_boolean.vmc_master_spia_velocita_0_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_1_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_2_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_3_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_4_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento'), c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_notifica_status_vmc'), c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia'), c.N('input_boolean.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_velocita_1'), c.N('input_boolean.vmc_master_spia_umidita_velocita_2'), c.N('input_boolean.vmc_master_spia_umidita_velocita_3'), c.N('input_boolean.vmc_master_spia_umidita_velocita_4'), c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna'), c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling'), c.N('input_boolean.vmc_master_avvio_home_assistant_in_corso_per_audio'), c.N('input_boolean.vmc_master_notifica_audio'), c.N('input_boolean.vmc_master_notifica_allerta_congelamento'), c.N('input_boolean.vmc_master_notifica_allerta_differenza_temp_int_est'), c.N('input_boolean.vmc_master_notifica_allerta_inquinanti'), c.N('input_boolean.vmc_master_notifica_allerta_pdr'), c.N('input_boolean.vmc_master_notifica_allerta_freecooling_heating'), c.N('input_boolean.vmc_master_notifica_allerta_umidita'), c.N('input_boolean.vmc_master_notifica_allerta_black_out'), c.N('input_boolean.vmc_master_notifica_allerta_status_velocita'), c.N('input_boolean.vmc_master_notifica_allerta_riepilogo'), c.N('script.vmc_master_aggiorna_elenco_entita_temperatura_esterna'), c.N('script.vmc_master_aggiorna_elenco_entita_temperatura_interna'), c.N('script.vmc_master_aggiorna_elenco_entita_umidita_esterna'), c.N('script.vmc_master_aggiorna_elenco_entita_umidita_interna'), c.N('script.vmc_master_aggiorna_elenco_entita_co2_interna'), c.N('script.vmc_master_aggiorna_elenco_entita_notifica_dispositivo'), c.N('script.vmc_master_aggiorna_elenco_entita_media_player'), c.N('script.vmc_master_notifica_errore_temp_esterna'), c.N('script.vmc_master_notifica_errore_temp_interna'), c.N('script.vmc_master_notifica_errore_umidita_esterna'), c.N('script.vmc_master_notifica_errore_umidita_interna'), c.N('script.vmc_master_notifica_errore_co2_interna'), c.N('script.vmc_master_notifica_cambio_filtro'), c.N('script.vmc_master_notifica_velocita_0'), c.N('script.vmc_master_notifica_velocita_diversa_da_0'), c.N('script.vmc_master_notifica_errore_media_player'), c.N('script.vmc_master_azzera_booleans'), c.N('script.vmc_master_azzera_offset_sensors'), c.N('script.vmc_master_upgrade_sensors'), c.N('script.vmc_master_profilo_calendario'), c.N('script.vmc_master_profilo_free_heating_cooling'), c.N('script.vmc_master_profilo_pdr'), c.N('script.vmc_master_profilo_umidita'), c.N('script.vmc_master_reset_filtro_vmc'), c.N('script.vmc_master_profilo_inizializzazione'), c.N('script.vmc_master_audio_profilo'), c.N('script.vmc_master_bottone_panico'), c.N('script.vmc_master_calendario_fascia_1_o_2_off'), c.N('script.vmc_master_calendario_fascia_1_on'), c.N('script.vmc_master_calendario_fascia_2_on'), c.N('script.vmc_master_azzera_aria_scambiata'), c.N('script.vmc_master_pulisci_cronologia_audio'), c.N('script.vmc_master_audio_status_velocita'), c.N('script.vmc_master_audio_allerta_umidita_interna'), c.N('script.vmc_master_audio_nessuna_allerta_umidita_interna'), c.N('script.vmc_master_audio_allerta_co2'), c.N('script.vmc_master_audio_nessuna_allerta_co2'), c.N('script.vmc_master_audio_allerta_voc'), c.N('script.vmc_master_audio_nessuna_allerta_voc'), c.N('script.vmc_master_audio_allerta_pdr'), c.N('script.vmc_master_audio_nessuna_allerta_pdr'), c.N('script.vmc_master_audio_allerta_black_out'), c.N('script.vmc_master_audio_nessuna_allerta_black_out'), c.N('script.vmc_master_audio_free_heating_o_free_cooling'), c.N('script.vmc_master_audio_allerta_congelamento'), c.N('script.vmc_master_audio_nessuna_allerta_congelamento'), c.N('script.vmc_master_audio_allerta_diff_temp'), c.N('script.vmc_master_audio_nessuna_allerta_diff_temp'), c.N('script.vmc_master_azzera_aria_scambiata_puntuale')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_conferma_pulizia_cronologia')]})


async def s1708(r):
    # script vmc_master_azzera_booleans
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0878, )):
        await r.sotto(s1709)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_accendi_spegni_avvisi_spia'), c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_freecooling'), c.N('input_boolean.vmc_master_spia_calendario_lunedi_1'), c.N('input_boolean.vmc_master_spia_calendario_lunedi_2'), c.N('input_boolean.vmc_master_spia_calendario_martedi_1'), c.N('input_boolean.vmc_master_spia_calendario_martedi_2'), c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1'), c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2'), c.N('input_boolean.vmc_master_spia_calendario_giovedi_1'), c.N('input_boolean.vmc_master_spia_calendario_giovedi_2'), c.N('input_boolean.vmc_master_spia_calendario_venerdi_1'), c.N('input_boolean.vmc_master_spia_calendario_venerdi_2'), c.N('input_boolean.vmc_master_spia_calendario_sabato_1'), c.N('input_boolean.vmc_master_spia_calendario_sabato_2'), c.N('input_boolean.vmc_master_spia_calendario_domenica_1'), c.N('input_boolean.vmc_master_spia_calendario_domenica_2'), c.N('input_boolean.vmc_master_spia_calendario_black_out'), c.N('input_boolean.vmc_master_spia_calendario_comando_non_eseguito'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), c.N('input_boolean.vmc_master_spia_velocita_0_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_1_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_2_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_3_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_4_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento'), c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia'), c.N('input_boolean.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_velocita_1'), c.N('input_boolean.vmc_master_spia_umidita_velocita_2'), c.N('input_boolean.vmc_master_spia_umidita_velocita_3'), c.N('input_boolean.vmc_master_spia_umidita_velocita_4'), c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna'), c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling'), c.N('input_boolean.vmc_master_avvio_home_assistant_in_corso_per_audio')]})


async def s1709(r):
    # script vmc_master_azzera_booleans > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_avvisi'), c.N('input_boolean.vmc_master_opzioni_avvisi_grafici'), c.N('input_boolean.vmc_master_opzioni_vmc'), c.N('input_boolean.vmc_master_opzioni_offset_sensori'), c.N('input_boolean.vmc_master_opzioni_interruttore_offset_sensori'), c.N('input_boolean.vmc_master_opzioni_monitoraggio_sensori'), c.N('input_boolean.vmc_master_opzioni_interruttore_monitoraggio_sensori_extra'), c.N('input_boolean.vmc_master_opzioni_interruttore_sensori_vmc_interni'), c.N('input_boolean.vmc_master_opzione_finestra_prossime_letture'), c.N('input_boolean.vmc_master_opzioni_calendario_main'), c.N('input_boolean.vmc_master_opzioni_calendario'), c.N('input_boolean.vmc_master_opzioni_punto_di_rugiada'), c.N('input_boolean.vmc_master_opzioni_free_heating_o_free_cooling'), c.N('input_boolean.vmc_master_opzioni_interruttore_calendario'), c.N('input_boolean.vmc_master_opzioni_lettura_sensori'), c.N('input_boolean.vmc_master_opzioni_scelta_sensori'), c.N('input_boolean.vmc_master_opzioni_elementi_chimici'), c.N('input_boolean.vmc_master_opzione_finestra_audio')]})


async def s1710(r):
    # script vmc_master_azzera_offset_sensors
    c, V = r.c, r.V
    await r.servizio('input_number.set_value', {'entity_id': [c.N('input_number.vmc_master_offset_temp_esterna'), c.N('input_number.vmc_master_offset_temp_interna'), c.N('input_number.vmc_master_offset_umidita_esterna'), c.N('input_number.vmc_master_offset_umidita_interna'), c.N('input_number.vmc_master_offset_co2'), c.N('input_number.vmc_master_offset_voc')], 'value': 0})


async def s1711(r):
    # script vmc_master_audio_profilo
    c, V = r.c, r.V
    await r.servizio('input_datetime.set_datetime', {'time': '08:00'}, {'entity_id': [c.N('input_datetime.vmc_master_audio_start_time')]})
    await r.servizio('input_datetime.set_datetime', {'time': '21:00'}, {'entity_id': [c.N('input_datetime.vmc_master_audio_end_time')]})
    await r.servizio('input_number.set_value', {'entity_id': [c.N('input_number.vmc_master_audio_volume')], 'value': 0.3})
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_notifica_audio'), c.N('input_boolean.vmc_master_notifica_allerta_congelamento'), c.N('input_boolean.vmc_master_notifica_allerta_differenza_temp_int_est'), c.N('input_boolean.vmc_master_notifica_allerta_inquinanti'), c.N('input_boolean.vmc_master_notifica_allerta_pdr'), c.N('input_boolean.vmc_master_notifica_allerta_freecooling_heating'), c.N('input_boolean.vmc_master_notifica_allerta_umidita'), c.N('input_boolean.vmc_master_notifica_allerta_black_out'), c.N('input_boolean.vmc_master_notifica_allerta_status_velocita'), c.N('input_boolean.vmc_master_notifica_allerta_riepilogo')]})


async def s1712(r):
    # script vmc_master_azzera_aria_scambiata_puntuale
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'entity_id': c.N('input_text.vmc_master_tempo_mancante_reset'), 'value': ''})


async def s1713(r):
    # script vmc_master_azzera_aria_scambiata
    c, V = r.c, r.V
    await r.servizio('recorder.purge_entities', {'keep_days': 0, 'entity_id': [c.N('sensor.vmc_master_tempo_mancante_ricambio'), c.N('input_number.vmc_master_aria_scambiata_v1'), c.N('input_number.vmc_master_aria_scambiata_v2'), c.N('input_number.vmc_master_aria_scambiata_v3'), c.N('input_number.vmc_master_aria_scambiata_v4'), c.N('input_number.vmc_master_aria_scambiata_iperventilazione'), c.N('input_number.vmc_master_aria_scambiata_notte'), c.N('input_number.vmc_master_aria_scambiata_freecooling'), c.N('input_number.vmc_master_aria_scambiata_ricomincio')]})
    await r.servizio('input_number.set_value', {'entity_id': [c.N('input_number.vmc_master_aria_scambiata_v1'), c.N('input_number.vmc_master_aria_scambiata_v2'), c.N('input_number.vmc_master_aria_scambiata_v3'), c.N('input_number.vmc_master_aria_scambiata_v4'), c.N('input_number.vmc_master_aria_scambiata_iperventilazione'), c.N('input_number.vmc_master_aria_scambiata_notte'), c.N('input_number.vmc_master_aria_scambiata_freecooling'), c.N('input_number.vmc_master_aria_scambiata_ricomincio')], 'value': 0})
    await r.servizio('input_text.set_value', {'entity_id': c.N('input_text.vmc_master_tempo_mancante_reset'), 'value': 'reset'})
    await r.pausa(timedelta(days=0, seconds=30, microseconds=0))
    await r.servizio('recorder.purge_entities', {'keep_days': 0, 'entity_id': [c.N('sensor.vmc_master_status_calcolo_aria_scambiata_totale'), c.N('sensor.vmc_master_cicli_ricambio_aria')]})


async def s1714(r):
    # script vmc_master_upgrade_sensors
    c, V = r.c, r.V
    await r.servizio('timer.start', None, {'entity_id': [c.N('timer.vmc_master_countdown_script_agg_sensori')]})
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
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_spia_pannello_alert_monitoraggio_totale'), c.N('sensor.vmc_master_temperatura_esterna_selezionata'), c.N('sensor.vmc_master_temperatura_interna_selezionata'), c.N('sensor.vmc_master_umidita_esterna_selezionata'), c.N('sensor.vmc_master_umidita_interna_selezionata'), c.N('sensor.vmc_master_co2_interna_selezionata'), c.N('input_select.vmc_master_selected_temp_external_entity'), c.N('input_select.vmc_master_selected_temp_internal_entity'), c.N('input_select.vmc_master_selected_humidity_external_entity'), c.N('input_select.vmc_master_selected_humidity_internal_entity'), c.N('input_select.vmc_master_selected_co2_internal_entity'), c.N('input_select.vmc_master_selected_notification_device'), c.N('input_select.vmc_master_selected_media_player_entity'), c.N('input_text.vmc_master_last_temp_external_entity'), c.N('input_text.vmc_master_last_temp_internal_entity'), c.N('input_text.vmc_master_last_humidity_external_entity'), c.N('input_text.vmc_master_last_humidity_internal_entity'), c.N('input_text.vmc_master_last_co2_internal_entity'), c.N('input_text.vmc_master_last_notification_device'), c.N('input_text.vmc_master_last_media_player_entity')]})
    await r.servizio('timer.cancel', None, {'entity_id': [c.N('timer.vmc_master_countdown_script_agg_sensori')]})


async def s1715(r):
    # script vmc_master_profilo_calendario
    c, V = r.c, r.V
    await r.servizio('input_datetime.set_datetime', {'time': '00:30'}, {'entity_id': [c.N('input_datetime.vmc_master_accensione_lunedi'), c.N('input_datetime.vmc_master_accensione_martedi'), c.N('input_datetime.vmc_master_accensione_mercoledi'), c.N('input_datetime.vmc_master_accensione_giovedi'), c.N('input_datetime.vmc_master_accensione_venerdi'), c.N('input_datetime.vmc_master_accensione_sabato'), c.N('input_datetime.vmc_master_accensione_domenica')]})
    await r.servizio('input_datetime.set_datetime', {'time': '06:00'}, {'entity_id': [c.N('input_datetime.vmc_master_spegnimento_lunedi'), c.N('input_datetime.vmc_master_spegnimento_martedi'), c.N('input_datetime.vmc_master_spegnimento_mercoledi'), c.N('input_datetime.vmc_master_spegnimento_giovedi'), c.N('input_datetime.vmc_master_spegnimento_venerdi'), c.N('input_datetime.vmc_master_spegnimento_sabato'), c.N('input_datetime.vmc_master_spegnimento_domenica')]})
    await r.servizio('input_datetime.set_datetime', {'time': '20:00'}, {'entity_id': [c.N('input_datetime.vmc_master_accensione_lunedi_2'), c.N('input_datetime.vmc_master_accensione_martedi_2'), c.N('input_datetime.vmc_master_accensione_mercoledi_2'), c.N('input_datetime.vmc_master_accensione_giovedi_2'), c.N('input_datetime.vmc_master_accensione_venerdi_2'), c.N('input_datetime.vmc_master_accensione_sabato_2'), c.N('input_datetime.vmc_master_accensione_domenica_2')]})
    await r.servizio('input_datetime.set_datetime', {'time': '23:30'}, {'entity_id': [c.N('input_datetime.vmc_master_spegnimento_lunedi_2'), c.N('input_datetime.vmc_master_spegnimento_martedi_2'), c.N('input_datetime.vmc_master_spegnimento_mercoledi_2'), c.N('input_datetime.vmc_master_spegnimento_giovedi_2'), c.N('input_datetime.vmc_master_spegnimento_venerdi_2'), c.N('input_datetime.vmc_master_spegnimento_sabato_2'), c.N('input_datetime.vmc_master_spegnimento_domenica_2')]})
    await r.servizio('input_select.select_option', {'option': 'Velocità 1'}, {'entity_id': [c.N('input_select.vmc_master_speed_1_fascia_calendario')]})
    await r.servizio('input_select.select_option', {'option': 'Velocità 1'}, {'entity_id': [c.N('input_select.vmc_master_speed_2_fascia_calendario')]})
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario')]})


async def s1716(r):
    # script vmc_master_profilo_free_heating_cooling
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_freeheating'), c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_freecooling')]})
    await r.servizio('input_select.select_option', {'entity_id': c.N('input_select.vmc_master_mese_1_fascia_freeheating'), 'option': 'Ottobre'})
    await r.servizio('input_select.select_option', {'entity_id': c.N('input_select.vmc_master_mese_2_fascia_freeheating'), 'option': 'Giugno'})
    await r.servizio('input_select.select_option', {'entity_id': c.N('input_select.vmc_master_mese_1_fascia_freecooling'), 'option': 'Luglio'})
    await r.servizio('input_select.select_option', {'entity_id': c.N('input_select.vmc_master_mese_2_fascia_freecooling'), 'option': 'Settembre'})
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('input_select.vmc_master_mese_1_fascia_freeheating'), c.N('input_select.vmc_master_mese_2_fascia_freeheating'), c.N('input_select.vmc_master_mese_1_fascia_freecooling'), c.N('input_select.vmc_master_mese_2_fascia_freecooling')]})


async def s1717(r):
    # script vmc_master_profilo_pdr
    c, V = r.c, r.V
    await r.servizio('input_number.set_value', {'entity_id': [c.N('input_number.vmc_master_offset_verifica_impiego_vmc')], 'value': 0})
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr')]})


async def s1718(r):
    # script vmc_master_profilo_umidita
    c, V = r.c, r.V
    await r.servizio('input_number.set_value', {'entity_id': [c.N('input_number.vmc_master_umidita_avvio')], 'value': 75})
    await r.servizio('input_select.select_option', {'option': 'Iperventilazione'}, {'entity_id': [c.N('input_select.vmc_master_speed_umidita')]})
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita')]})


async def s1719(r):
    # script vmc_master_profilo_inizializzazione
    c, V = r.c, r.V
    await r.servizio('timer.start', None, {'entity_id': [c.N('timer.vmc_master_countdown_script_inizializzazione')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr'), c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita'), c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_freeheating'), c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_freecooling'), c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_co2_e_voc')]})
    await r.servizio(c.N('script.vmc_master_azzera_booleans'), {})
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_offset_sensori')]})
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
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_accendi_spegni_avvisi'), c.N('input_boolean.vmc_master_notifica_status_vmc'), c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr'), c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita'), c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_freeheating'), c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_freecooling'), c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_co2_e_voc')]})
    await r.servizio('timer.cancel', None, {'entity_id': [c.N('timer.vmc_master_countdown_script_inizializzazione')]})


async def s1720(r):
    # script vmc_master_bottone_panico
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'))
    await r.servizio('timer.start', None, {'entity_id': [c.N('timer.vmc_master_countdown_script_panic_button')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_accendi_spegni_avvisi'), c.N('input_boolean.vmc_master_notifica_status_vmc'), c.N('input_boolean.vmc_master_notifica_audio'), c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr'), c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita'), c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_freeheating'), c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_freecooling'), c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_co2_e_voc'), c.N('input_boolean.vmc_master_avvio_home_assistant_in_corso_per_audio')]})
    await r.attendi(M.m1263, timeout=timedelta(days=0, seconds=60, microseconds=0))
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'))
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]})
    r.variabili({'delta_in_corso': Modello(M.m1264), 'congelamento_in_corso': Modello(M.m1265)})
    await r.servizio(c.N('script.vmc_master_azzera_booleans'), {})
    r.verifica()
    if r.prova((k0879, )):
        await r.sotto(s1721)
    r.verifica()
    if r.prova((k0880, )):
        await r.sotto(s1722)
    await r.attendi(M.m1268, timeout=timedelta(days=0, seconds=10, microseconds=0))
    r.verifica()
    if r.prova((k0881, )):
        await r.sotto(s1723)
    await r.servizio('timer.cancel', None, {'entity_id': [c.N('timer.vmc_master_countdown_script_panic_button')]})


async def s1721(r):
    # script vmc_master_bottone_panico > 9 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')]})


async def s1722(r):
    # script vmc_master_bottone_panico > 10 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), c.N('input_boolean.vmc_master_spia_velocita_0_congelamento')]})


async def s1723(r):
    # script vmc_master_bottone_panico > 12 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0')]})


async def s1724(r):
    # script vmc_master_calendario_fascia_1_o_2_off
    c, V = r.c, r.V
    await r.servizio(c.N('script.vmc_master_azzera_booleans'), {'mantieni_pannelli': True})


async def s1725(r):
    # script vmc_master_calendario_fascia_1_on
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]}, alias='La Fascia prevale sul ripristino di un Black-Out rilevato prima della Fascia (memoria del Black-Out spenta) [Foglio Logiche A23 e A25]')
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_comando_non_eseguito')]}, alias='Ogni avvio della Fascia decide di nuovo se il comando viene eseguito (Spia Comando non eseguito del Calendario OFF)')
    await r.pausa(timedelta(days=0, seconds=5, microseconds=0))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0376)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    if not r.passo_condizione(k0882, 'Ritorno della VMC dopo un comando non eseguito: la Fascia riparte solo se la velocità della VMC non è cambiata nel frattempo (una velocità scelta, per esempio con il telecomando della VMC, si rispetta); controllo fatto dopo i 5 s, con le letture già aggiornate'):
        return
    r.variabili({'pdr_avviata': Modello(M.m1271), 'inquinanti_avviati': Modello(M.m1272), 'congelamento_o_delta_partiti_nell_attesa': Modello(M.m1273)}, alias="Allerte avviate (un'allerta conta per le altre logiche dal suo avvio, allo scadere del suo TIMING, non da quando il sensore supera la soglia): Lim. Δ PdR avviato (memoria del PdR accesa, oppure Punto di Rugiada sfavorevole con l'interruttore acceso da almeno 16 s, 12 s con gli Inquinanti in corso), Inquinanti avviati (CO₂ o VOC oltre soglia con l'allerta in corso, oppure da almeno 8 s con l'interruttore acceso), Congelamento (TIMING 0 s) o Δ Temp. (TIMING 4 s) partiti durante l'attesa di 5 s e non ancora gestiti dall'Automazione, che aspetta la fine dello script [Foglio Logiche C7, D7, E7, F6, F7]")
    r.verifica()
    if r.prova((k0883, )):
        await r.sotto(s1726)
    r.verifica()
    if r.prova((k0900, )):
        await r.sotto(s1727)
    elif r.prova((k0902, )):
        await r.sotto(s1780)
    elif r.prova((k0905, )):
        await r.sotto(s1833)
    elif r.prova((k0908, )):
        await r.sotto(s1886)
    elif r.prova((k0911, )):
        await r.sotto(s1939)
    elif r.prova((k0914, )):
        await r.sotto(s1992)
    elif r.prova((k0917, )):
        await r.sotto(s2045)
    elif r.prova((k0931, )):
        await r.sotto(s2098)
    r.verifica()
    if r.prova((k0932, )):
        await r.sotto(s2326)


async def s1726(r):
    # script vmc_master_calendario_fascia_1_on > 6 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_comando_non_eseguito')]})
    r.verifica()
    raise Ferma("Fascia rimandata alla fine dell'allerta Congelamento o Δ Temp. partita durante l'attesa di 5 s")


async def s1727(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    if r.prova((k0892, )):
        await r.sotto(s1728)
    elif r.prova((k0894, )):
        await r.sotto(s1741)
    elif r.prova((k0896, )):
        await r.sotto(s1754)
    elif r.prova((k0897, )):
        await r.sotto(s1767)


async def s1728(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 0 > 1 choose 0
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0885, )):
        await r.sotto(s1729)
    elif r.prova((k0887, )):
        await r.sotto(s1732)
    elif r.prova((k0888, )):
        await r.sotto(s1735)
    elif r.prova((k0889, )):
        await r.sotto(s1738)


async def s1729(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 0 > 1 choose 0 > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s1730, (k0884, ))


async def s1730(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 0 > 1 choose 0 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1731)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s1731(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 0 > 1 choose 0 > 0 choose 0 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1732(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 0 > 1 choose 0 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s1733, (k0886, ))


async def s1733(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 0 > 1 choose 0 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1734)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s1734(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 0 > 1 choose 0 > 0 choose 1 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1735(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 0 > 1 choose 0 > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    r.verifica()
    await r.ripeti_finche(s1736, (k0884, ))


async def s1736(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 0 > 1 choose 0 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1737)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s1737(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 0 > 1 choose 0 > 0 choose 2 > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1738(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 0 > 1 choose 0 > 0 choose 3
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s1739, (k0886, ))


async def s1739(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 0 > 1 choose 0 > 0 choose 3 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1740)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})


async def s1740(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 0 > 1 choose 0 > 0 choose 3 > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s1741(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 0 > 1 choose 1
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0885, )):
        await r.sotto(s1742)
    elif r.prova((k0887, )):
        await r.sotto(s1745)
    elif r.prova((k0888, )):
        await r.sotto(s1748)
    elif r.prova((k0889, )):
        await r.sotto(s1751)


async def s1742(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 0 > 1 choose 1 > 0 choose 0
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s1743, (k0886, ))


async def s1743(r):
    # script vmc_master_calendario_fascia_1_on > 7 choose 0 > 1 choose 1 > 0 choose 0 > 0 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0456), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s1744)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0463), 'milliseconds': 0})
