"""Automazioni e script del package, tradotti in Python (parte 2 di 10).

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
    k0001, k0002, k0003, k0004, k0005, k0006, k0007, k0008, k0009, k0010,
    k0011, k0012, k0013, k0014, k0015, k0016, k0017, k0018, k0019, k0020,
    k0021, k0022, k0023, k0024, k0025, k0031, k0032, k0033, k0034, k0035,
    k0036, k0037, k0038, k0039, k0040, k0041, k0042, k0043, k0044, k0045,
    k0046, k0047, k0048, k0050, k0051, k0052, k0053, k0055, k0056, k0057,
    k0058, k0059, k0060, k0061, k0062, k0063, k0064, k0065, k0066, k0067,
    k0068, k0069, k0070, k0071, k0072, k0073, k0074, k0075, k0076, k0077,
    k0078, k0079, k0080, k0081, k0082, k0084, k0086, k0087, k0092, k0093,
    k0094, k0095, k0096, k0098, k0099, k0100, k0101, k0102, k0103, k0104,
    k0105, k0106, k0107, k0108, k0109, k0110, k0111, k0112, k0113, k0114,
    k0115, k0116, k0117, k0118, k0119, k0120, k0121, k0122, k0123, k0124,
    k0125, k0126, k0127, k0128, k0129, k0130, k0131, k0132, k0133, k0134,
    k0135, k0136, k0137, k0138, k0139, k0140, k0141, k0142, k0143, k0144,
    k0145, k0146, k0147, k0148, k0149, k0150, k0151, k0152, k0153, k0154,
    k0155, k0156, k0157, k0158, k0159, k0160, k0161, k0162, k0163, k0164,
    k0165, k0166, k0167, k0168, k0169, k0170, k0171, k0172, k0173, k0174,
    k0175, k0176, k0177, k0178, k0179, k0180, k0181, k0182, k0183, k0184,
    k0185, k0186, k0187, k0188, k0189, k0190, k0191, k0192, k0193, k0194,
    k0195, k0196, k0197, k0198, k0199, k0200, k0201, k0202, k0203, k0204,
    k0205, k0206, k0207, k0208, k0209, k0210, k0211, k0212, k0213, k0214,
    k0215, k0216, k0217, k0218, k0219, k0220, k0221, k0222, k0223, k0224,
    k0225, k0226, k0227, k0228, k0229, k0230, k0231, k0232, k0233, k0234,
    k0235, k0236, k0237, k0238, k0239, k0240, k0241, k0242, k0243, k0244,
    k0245, k0246, k0247, k0248, k0249, k0250, k0251, k0252, k0253, k0254,
    k0255, k0256, k0257, k0258, k0259, k0260, k0261, k0262, k0265, k0267,
    k0269, k0271, k0273, k0275, k0283, k0285, k0288, k0289, k0290, k0291,
    k0292, k0293, k0298, k0299, k0300, k0303, k0305, k0306, k0308, k0310,
    k0316, k0317, k0319, k0320, k0321, k0325, k0329, k0331, k0332, k0333,
    k0336, k0337, k0341, k0367, k0368, k0369, k0371, k0372, k0373, k0374,
    k0375, k0376, k0377, k0378, k0379, k0380, k0381, k0382, k0383, k0389,
    k0390, k0395, k0397, k0398, k0400, k0406, k0410, k0411, k0415, k0416,
    k0417, k0418, k0420, k0421, k0422, k0423, k0425, k0426, k0427, k0428,
    k0430, k0431, k0432, k0433, k0435, k0436, k0437, k0438, k0440, k0441,
    k0442, k0443, k0445, k0446, k0447, k0448, k0449, k0450, k0451, k0452,
    k0453, k0496, k0515, k0553, k0562, k0564, k0566, k0568, k0570, k0572,
    k0575, k0619, k0640, k0643, k0646, k0647, k0650, k0653, k0654, k0655,
    k0656, k0657, k0658, k0659, k0660, k0661, k0662, k0663, k0664, k0665,
    k0666, k0667, k0668, k0669, k0670, k0671, k0672, k0673, k0674, k0675,
    k0676, k0677, k0678, k0679, k0680, k0681, k0682, k0683, k0684, k0685,
    k0688, k0689, k0690, k0691, k0692, k0693, k0694, k0695, k0696, k0723,
    k0725, k0726, k0752, k0753, k0761, k0767, k0768, k0769, k0770, k0771,
    k0772, k0774, k0822,
)
from .motore_03 import (
    s0331, s0332, s0333, s0334, s0342, s0344, s0352, s0360, s0368, s0376,
    s0405, s0413, s0421, s0429, s0430, s0438, s0443, s0451, s0456, s0463,
    s0470, s0477, s0484, s0494, s0504, s0514, s0524, s0532, s0539, s0546,
    s0549, s0558, s0559, s0563, s0602, s0603, s0604, s0607, s0617, s0618,
    s0628, s0629,
)
from .motore_04 import (
    s0639, s0640, s0650, s0651, s0661, s0662, s0672, s0673, s0700, s0701,
    s0706, s0711, s0724, s0729, s0730, s0737, s0738, s0745, s0746, s0753,
    s0754, s0761, s0762, s0769, s0770, s0777, s0778, s0785, s0786, s0793,
    s0794, s0801, s0802, s0809, s0810, s0817, s0818, s0825, s0826, s0833,
    s0834, s0841, s0842, s0843, s0844, s0845, s0846, s0921,
)
from .motore_05 import (
    s0997, s1099, s1110, s1112, s1114, s1116, s1118, s1120, s1139,
)
from .motore_06 import (
    s1225, s1294, s1297, s1302, s1307, s1318, s1329, s1330, s1331, s1332,
    s1333, s1334, s1335, s1336, s1337, s1338, s1340, s1341, s1342, s1343,
    s1344, s1345, s1346, s1347, s1348, s1349, s1350, s1351, s1352, s1353,
    s1354, s1355, s1356, s1357, s1358, s1359, s1360, s1361, s1362, s1363,
    s1417, s1421, s1465, s1473, s1482, s1488, s1494, s1500,
)
from .motore_07 import (
    s1506, s1512, s1518, s1565,
)


async def s0001(r):
    # automazione VMC Master - Aggiorna Aria Scambiata e Gestisci Countdown
    c, V = r.c, r.V
    r.variabili({'velocita_corrente': Modello(M.m0001), 'velocita_precedente': Modello(M.m0002), 'giorno_trigger': Modello(M.m0003), 'giorno_totali': Modello(M.m0004)})
    r.verifica()
    if r.prova((k0001, )):
        await r.sotto(s0002)
    r.verifica()
    if r.prova((k0002, )):
        await r.sotto(s0003)
    r.verifica()
    if r.prova((k0005, )):
        await r.sotto(s0004)
    r.verifica()
    if r.prova((k0006, )):
        await r.sotto(s0008)
    elif r.prova((k0007, )):
        await r.sotto(s0009)


async def s0002(r):
    # automazione VMC Master - Aggiorna Aria Scambiata e Gestisci Countdown > 1 choose 0
    c, V = r.c, r.V
    await r.servizio('input_number.set_value', {'entity_id': c.N('input_number.vmc_master_aria_scambiata_ricomincio'), 'value': 0})
    await r.servizio('input_text.set_value', {'entity_id': c.N('input_text.vmc_master_velocita_precedente'), 'value': Modello(M.m0005)})
    await r.servizio('input_text.set_value', {'entity_id': c.N('input_text.vmc_master_tempo_mancante_reset'), 'value': 'reset'})


async def s0003(r):
    # automazione VMC Master - Aggiorna Aria Scambiata e Gestisci Countdown > 2 choose 0
    c, V = r.c, r.V
    await r.servizio(c.N('script.vmc_master_azzera_aria_scambiata_puntuale'), {})


async def s0004(r):
    # automazione VMC Master - Aggiorna Aria Scambiata e Gestisci Countdown > 3 choose 0
    c, V = r.c, r.V
    r.variabili({'portate': {'Velocità 1': 10, 'Velocità 2': 17, 'Velocità 3': 26, 'Velocità 4': 37, 'Iperventilazione': 42, 'Notturna': 10, 'Free Cooling': 26}, 'incremento': Modello(M.m0007), 'totale_entity': Modello(M.m0008), 'ricomincio_entity': c.N('input_number.vmc_master_aria_scambiata_ricomincio'), 'tempo_mancante': Modello(M.m0009), 'volume': Modello(M.m0010), 'ricomincio_val': Modello(M.m0011), 'nuovo_valore': Modello(M.m0012)})
    r.verifica()
    if r.prova((k0003, )):
        await r.sotto(s0005)
    elif r.prova((k0004, )):
        await r.sotto(s0006)
    elif r.prova(()):
        await r.sotto(s0007)


async def s0005(r):
    # automazione VMC Master - Aggiorna Aria Scambiata e Gestisci Countdown > 3 choose 0 > 1 choose 0
    c, V = r.c, r.V
    await r.servizio('input_number.set_value', {'entity_id': Modello(M.m0013), 'value': Modello(M.m0014)})
    await r.servizio('input_number.set_value', {'entity_id': Modello(M.m0015), 'value': 0})


async def s0006(r):
    # automazione VMC Master - Aggiorna Aria Scambiata e Gestisci Countdown > 3 choose 0 > 1 choose 1
    c, V = r.c, r.V
    await r.servizio('input_number.set_value', {'entity_id': Modello(M.m0013), 'value': Modello(M.m0014)})
    await r.servizio('input_number.set_value', {'entity_id': Modello(M.m0015), 'value': 0})


async def s0007(r):
    # automazione VMC Master - Aggiorna Aria Scambiata e Gestisci Countdown > 3 choose 0 > 1 choose 2
    c, V = r.c, r.V
    await r.servizio('input_number.set_value', {'entity_id': Modello(M.m0013), 'value': Modello(M.m0014)})
    await r.servizio('input_number.set_value', {'entity_id': Modello(M.m0015), 'value': Modello(M.m0018)})


async def s0008(r):
    # automazione VMC Master - Aggiorna Aria Scambiata e Gestisci Countdown > 4 choose 0
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'entity_id': c.N('input_text.vmc_master_data_totali_aria_scambiata'), 'value': Modello(M.m0020)})
    await r.servizio('script.turn_on', None, {'entity_id': [c.N('script.vmc_master_azzera_aria_scambiata')]})


async def s0009(r):
    # automazione VMC Master - Aggiorna Aria Scambiata e Gestisci Countdown > 4 choose 1
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'entity_id': c.N('input_text.vmc_master_data_totali_aria_scambiata'), 'value': Modello(M.m0020)})


async def s0010(r):
    # automazione VMC Master - Riepilogo Audio Avvio
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0008, )):
        await r.sotto(s0011)
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_avvio_home_assistant_in_corso_per_audio')]})
    await r.pausa(timedelta(days=0, seconds=10, microseconds=0))
    r.verifica()
    if r.prova((k0009, )):
        await r.sotto(s0012)
    elif r.prova((k0010, )):
        await r.sotto(s0013)
    await r.servizio(c.N('script.vmc_master_audio_status_velocita'))
    r.verifica()
    if r.prova((k0011, )):
        await r.sotto(s0014)
    elif r.prova((k0012, )):
        await r.sotto(s0015)
    elif r.prova((k0013, )):
        await r.sotto(s0016)
    r.verifica()
    if r.prova((k0014, )):
        await r.sotto(s0017)
    elif r.prova((k0015, )):
        await r.sotto(s0018)
    elif r.prova((k0016, )):
        await r.sotto(s0019)
    r.verifica()
    if r.prova((k0017, )):
        await r.sotto(s0020)
    elif r.prova((k0018, )):
        await r.sotto(s0021)
    r.verifica()
    if r.prova((k0019, )):
        await r.sotto(s0022)
    elif r.prova((k0020, )):
        await r.sotto(s0023)
    r.verifica()
    if r.prova((k0021, )):
        await r.sotto(s0024)
    elif r.prova((k0022, )):
        await r.sotto(s0025)
    r.verifica()
    if r.prova((k0023, )):
        await r.sotto(s0026)
    r.verifica()
    if r.prova((k0024, )):
        await r.sotto(s0027)
    elif r.prova((k0025, )):
        await r.sotto(s0028)
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_avvio_home_assistant_in_corso_per_audio')]})


async def s0011(r):
    # automazione VMC Master - Riepilogo Audio Avvio > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_avvio_home_assistant_in_corso_per_audio')]})
    r.verifica()
    raise Ferma("Spia dell'audio all'avvio spenta")


async def s0012(r):
    # automazione VMC Master - Riepilogo Audio Avvio > 3 choose 0
    c, V = r.c, r.V
    await r.servizio(c.N('script.vmc_master_audio_allerta_black_out'))


async def s0013(r):
    # automazione VMC Master - Riepilogo Audio Avvio > 3 choose 1
    c, V = r.c, r.V
    await r.servizio(c.N('script.vmc_master_audio_nessuna_allerta_black_out'))


async def s0014(r):
    # automazione VMC Master - Riepilogo Audio Avvio > 5 choose 0
    c, V = r.c, r.V
    await r.servizio(c.N('script.vmc_master_audio_allerta_congelamento'))


async def s0015(r):
    # automazione VMC Master - Riepilogo Audio Avvio > 5 choose 1
    c, V = r.c, r.V
    await r.servizio(c.N('script.vmc_master_audio_allerta_congelamento'))


async def s0016(r):
    # automazione VMC Master - Riepilogo Audio Avvio > 5 choose 2
    c, V = r.c, r.V
    await r.servizio(c.N('script.vmc_master_audio_nessuna_allerta_congelamento'))


async def s0017(r):
    # automazione VMC Master - Riepilogo Audio Avvio > 6 choose 0
    c, V = r.c, r.V
    await r.servizio(c.N('script.vmc_master_audio_allerta_diff_temp'))


async def s0018(r):
    # automazione VMC Master - Riepilogo Audio Avvio > 6 choose 1
    c, V = r.c, r.V
    await r.servizio(c.N('script.vmc_master_audio_allerta_diff_temp'))


async def s0019(r):
    # automazione VMC Master - Riepilogo Audio Avvio > 6 choose 2
    c, V = r.c, r.V
    await r.servizio(c.N('script.vmc_master_audio_nessuna_allerta_diff_temp'))


async def s0020(r):
    # automazione VMC Master - Riepilogo Audio Avvio > 7 choose 0
    c, V = r.c, r.V
    await r.servizio(c.N('script.vmc_master_audio_allerta_co2'))


async def s0021(r):
    # automazione VMC Master - Riepilogo Audio Avvio > 7 choose 1
    c, V = r.c, r.V
    await r.servizio(c.N('script.vmc_master_audio_nessuna_allerta_co2'))


async def s0022(r):
    # automazione VMC Master - Riepilogo Audio Avvio > 8 choose 0
    c, V = r.c, r.V
    await r.servizio(c.N('script.vmc_master_audio_allerta_voc'))


async def s0023(r):
    # automazione VMC Master - Riepilogo Audio Avvio > 8 choose 1
    c, V = r.c, r.V
    await r.servizio(c.N('script.vmc_master_audio_nessuna_allerta_voc'))


async def s0024(r):
    # automazione VMC Master - Riepilogo Audio Avvio > 9 choose 0
    c, V = r.c, r.V
    await r.servizio(c.N('script.vmc_master_audio_allerta_pdr'))


async def s0025(r):
    # automazione VMC Master - Riepilogo Audio Avvio > 9 choose 1
    c, V = r.c, r.V
    await r.servizio(c.N('script.vmc_master_audio_nessuna_allerta_pdr'))


async def s0026(r):
    # automazione VMC Master - Riepilogo Audio Avvio > 10 choose 0
    c, V = r.c, r.V
    await r.servizio(c.N('script.vmc_master_audio_free_heating_o_free_cooling'))


async def s0027(r):
    # automazione VMC Master - Riepilogo Audio Avvio > 11 choose 0
    c, V = r.c, r.V
    await r.servizio(c.N('script.vmc_master_audio_allerta_umidita_interna'))


async def s0028(r):
    # automazione VMC Master - Riepilogo Audio Avvio > 11 choose 1
    c, V = r.c, r.V
    await r.servizio(c.N('script.vmc_master_audio_nessuna_allerta_umidita_interna'))


async def s0029(r):
    # automazione VMC Master - Audio Allerte e Stato
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0031, )):
        await r.sotto(s0030)
    elif r.prova((k0032, )):
        await r.sotto(s0031)
    elif r.prova((k0033, )):
        await r.sotto(s0032)
    elif r.prova((k0034, )):
        await r.sotto(s0033)
    elif r.prova((k0035, )):
        await r.sotto(s0034)
    elif r.prova((k0036, )):
        await r.sotto(s0035)
    elif r.prova((k0037, )):
        await r.sotto(s0036)
    elif r.prova((k0038, )):
        await r.sotto(s0037)
    elif r.prova((k0039, )):
        await r.sotto(s0038)
    elif r.prova((k0040, )):
        await r.sotto(s0039)
    elif r.prova((k0041, )):
        await r.sotto(s0040)
    elif r.prova((k0042, )):
        await r.sotto(s0041)
    elif r.prova((k0043, )):
        await r.sotto(s0042)
    elif r.prova((k0044, )):
        await r.sotto(s0043)
    elif r.prova((k0045, )):
        await r.sotto(s0044)
    elif r.prova((k0046, )):
        await r.sotto(s0045)
    elif r.prova((k0047, )):
        await r.sotto(s0046)
    elif r.prova((k0048, )):
        await r.sotto(s0047)


async def s0030(r):
    # automazione VMC Master - Audio Allerte e Stato > 0 choose 0
    c, V = r.c, r.V
    await r.servizio(c.N('script.vmc_master_audio_status_velocita'))


async def s0031(r):
    # automazione VMC Master - Audio Allerte e Stato > 0 choose 1
    c, V = r.c, r.V
    await r.servizio(c.N('script.vmc_master_audio_allerta_umidita_interna'))


async def s0032(r):
    # automazione VMC Master - Audio Allerte e Stato > 0 choose 2
    c, V = r.c, r.V
    await r.servizio(c.N('script.vmc_master_audio_nessuna_allerta_umidita_interna'))


async def s0033(r):
    # automazione VMC Master - Audio Allerte e Stato > 0 choose 3
    c, V = r.c, r.V
    await r.servizio(c.N('script.vmc_master_audio_allerta_co2'))


async def s0034(r):
    # automazione VMC Master - Audio Allerte e Stato > 0 choose 4
    c, V = r.c, r.V
    await r.servizio(c.N('script.vmc_master_audio_nessuna_allerta_co2'))


async def s0035(r):
    # automazione VMC Master - Audio Allerte e Stato > 0 choose 5
    c, V = r.c, r.V
    await r.servizio(c.N('script.vmc_master_audio_allerta_voc'))


async def s0036(r):
    # automazione VMC Master - Audio Allerte e Stato > 0 choose 6
    c, V = r.c, r.V
    await r.servizio(c.N('script.vmc_master_audio_nessuna_allerta_voc'))


async def s0037(r):
    # automazione VMC Master - Audio Allerte e Stato > 0 choose 7
    c, V = r.c, r.V
    await r.servizio(c.N('script.vmc_master_audio_allerta_pdr'))


async def s0038(r):
    # automazione VMC Master - Audio Allerte e Stato > 0 choose 8
    c, V = r.c, r.V
    await r.servizio(c.N('script.vmc_master_audio_nessuna_allerta_pdr'))


async def s0039(r):
    # automazione VMC Master - Audio Allerte e Stato > 0 choose 9
    c, V = r.c, r.V
    await r.servizio(c.N('script.vmc_master_audio_allerta_black_out'))


async def s0040(r):
    # automazione VMC Master - Audio Allerte e Stato > 0 choose 10
    c, V = r.c, r.V
    await r.servizio(c.N('script.vmc_master_audio_nessuna_allerta_black_out'))


async def s0041(r):
    # automazione VMC Master - Audio Allerte e Stato > 0 choose 11
    c, V = r.c, r.V
    await r.servizio(c.N('script.vmc_master_audio_free_heating_o_free_cooling'))


async def s0042(r):
    # automazione VMC Master - Audio Allerte e Stato > 0 choose 12
    c, V = r.c, r.V
    await r.servizio(c.N('script.vmc_master_audio_allerta_congelamento'))


async def s0043(r):
    # automazione VMC Master - Audio Allerte e Stato > 0 choose 13
    c, V = r.c, r.V
    await r.servizio(c.N('script.vmc_master_audio_allerta_congelamento'))


async def s0044(r):
    # automazione VMC Master - Audio Allerte e Stato > 0 choose 14
    c, V = r.c, r.V
    await r.servizio(c.N('script.vmc_master_audio_nessuna_allerta_congelamento'))


async def s0045(r):
    # automazione VMC Master - Audio Allerte e Stato > 0 choose 15
    c, V = r.c, r.V
    await r.servizio(c.N('script.vmc_master_audio_allerta_diff_temp'))


async def s0046(r):
    # automazione VMC Master - Audio Allerte e Stato > 0 choose 16
    c, V = r.c, r.V
    await r.servizio(c.N('script.vmc_master_audio_allerta_diff_temp'))


async def s0047(r):
    # automazione VMC Master - Audio Allerte e Stato > 0 choose 17
    c, V = r.c, r.V
    await r.servizio(c.N('script.vmc_master_audio_nessuna_allerta_diff_temp'))


async def s0048(r):
    # automazione VMC Master - Riallineamento Allerte al Riavvio
    c, V = r.c, r.V
    await r.servizio('input_number.set_value', {'value': 1}, {'entity_id': [c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')]})
    await r.servizio('timer.start', None, {'entity_id': [c.N('timer.vmc_master_countdown_avvio_home_assistant')]})
    await r.servizio('timer.start', None, {'entity_id': [c.N('timer.vmc_master_countdown_riattivazione_allerte')]})
    await r.servizio('timer.cancel', None, {'entity_id': [c.N('timer.vmc_master_countdown_fase_allerte')]})
    await r.pausa(timedelta(days=0, seconds=60, microseconds=0))
    await r.servizio('timer.start', {'duration': '00:00:40'}, {'entity_id': [c.N('timer.vmc_master_countdown_fase_allerte')]})
    await r.servizio('input_number.set_value', {'value': 2}, {'entity_id': [c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')]})
    await r.pausa(timedelta(days=0, seconds=40, microseconds=0))
    await r.servizio('timer.start', {'duration': '00:00:40'}, {'entity_id': [c.N('timer.vmc_master_countdown_fase_allerte')]})
    await r.servizio('input_number.set_value', {'value': 3}, {'entity_id': [c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')]})
    await r.pausa(timedelta(days=0, seconds=40, microseconds=0))
    await r.servizio('input_number.set_value', {'value': 4}, {'entity_id': [c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')]})
    await r.pausa(timedelta(days=0, seconds=60, microseconds=0))
    await r.servizio('input_number.set_value', {'value': 0}, {'entity_id': [c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')]})


async def s0049(r):
    # automazione VMC Master - Cambio IP VMC (Riavvio di H.A.)
    c, V = r.c, r.V
    r.variabili({'ip': Modello(M.m0059), 'ip_valido': Modello(M.m0060), 'ip_libero': Modello(M.m0061)})
    r.verifica()
    if r.prova((k0051, )):
        await r.sotto(s0050)


async def s0050(r):
    # automazione VMC Master - Cambio IP VMC (Riavvio di H.A.) > 1 choose 0
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0062)}, {'entity_id': [c.N('input_text.vmc_master_ip_insert_esito')]})
    await r.servizio(c.N('vmc_master.verifica_ip'), {'ip': Modello(M.m0063), 'nome': Modello(M.m0064)}, None, risposta='verifica')
    await r.servizio('input_text.set_value', {'value': Modello(M.m0065)}, {'entity_id': [c.N('input_text.vmc_master_ip_insert_esito')]})
    if not r.passo_condizione(k0050, 'template'):
        return
    await r.servizio(c.N('shell_command.vmc_master_rimuovi_caratteri_di_ritorno'))
    await r.servizio(c.N('shell_command.vmc_master_aggiorna_indirizzo_ip'), {'ip': Modello(M.m0063)})
    await r.pausa(timedelta(days=0, seconds=2, microseconds=0))
    await r.servizio('homeassistant.restart')


async def s0051(r):
    # automazione VMC Master - Countdown Attese Automazione
    c, V = r.c, r.V
    r.variabili({'parti': Modello(M.m0068), 'secondi': Modello(M.m0069), 'testo': Modello(M.m0070), 'famiglia': Modello(M.m0071), 'famiglie_off': Modello(M.m0072)})
    r.verifica()
    if r.prova((k0052, )):
        await r.sotto(s0052)
    else:
        await r.sotto(s0053)


async def s0052(r):
    # automazione VMC Master - Countdown Attese Automazione > 1 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0073)}, {'entity_id': Modello(M.m0074)})
    await r.servizio('timer.start', {'duration': Modello(M.m0075)}, {'entity_id': Modello(M.m0076)})


async def s0053(r):
    # automazione VMC Master - Countdown Attese Automazione > 1 else
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_per_ogni(s0054, Modello(M.m0081))


async def s0054(r):
    # automazione VMC Master - Countdown Attese Automazione > 1 else > 0 repeat
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0053, )):
        await r.sotto(s0055)


async def s0055(r):
    # automazione VMC Master - Countdown Attese Automazione > 1 else > 0 repeat > 0 then
    c, V = r.c, r.V
    await r.servizio('timer.cancel', None, {'entity_id': Modello(M.m0078)})
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': Modello(M.m0079)})


async def s0056(r):
    # automazione VMC Master - Countdown Letture VMC
    c, V = r.c, r.V
    r.variabili({'chiavi': Modello(M.m0347)})
    r.verifica()
    await r.ripeti_per_ogni(s0057, Modello(M.m0357))


async def s0057(r):
    # automazione VMC Master - Countdown Letture VMC > 1 repeat
    c, V = r.c, r.V
    r.variabili({'intervallo': Modello(M.m0348), 'timer_lettura': Modello(M.m0349), 'ultima': Modello(M.m0350), 'trascorsi': Modello(M.m0351), 'mancano': Modello(M.m0352), 'scarto': Modello(M.m0353), 'secondi': Modello(M.m0354)})
    r.verifica()
    if r.prova((k0055, )):
        await r.sotto(s0058)


async def s0058(r):
    # automazione VMC Master - Countdown Letture VMC > 1 repeat > 1 then
    c, V = r.c, r.V
    await r.servizio('timer.start', {'duration': Modello(M.m0075)}, {'entity_id': Modello(M.m0355)})


async def s0059(r):
    # automazione VMC Master - Registro Comandi e Scelte
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0056, )):
        await r.sotto(s0060)
    r.verifica()
    if r.prova((k0057, )):
        await r.sotto(s0061)
    elif r.prova((k0058, )):
        await r.sotto(s0062)
    elif r.prova((k0059, )):
        await r.sotto(s0063)
    r.verifica()
    if r.prova((k0060, )):
        await r.sotto(s0064)
    r.verifica()
    if r.prova((k0058, )):
        await r.sotto(s0065)


async def s0060(r):
    # automazione VMC Master - Registro Comandi e Scelte > 0 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0359)}, {'entity_id': [c.N('input_text.vmc_master_ultime_letture_velocita')]})
    await r.servizio('input_text.set_value', {'value': Modello(M.m0360)}, {'entity_id': [c.N('input_text.vmc_master_comandi_in_viaggio')]})


async def s0061(r):
    # automazione VMC Master - Registro Comandi e Scelte > 1 choose 0
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0362)}, {'entity_id': [c.N('input_text.vmc_master_ultima_scelta_utente')]})


async def s0062(r):
    # automazione VMC Master - Registro Comandi e Scelte > 1 choose 1
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0364)}, {'entity_id': [c.N('input_text.vmc_master_ultimi_comandi_automazione')]})


async def s0063(r):
    # automazione VMC Master - Registro Comandi e Scelte > 1 choose 2
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0366)}, {'entity_id': [c.N('input_text.vmc_master_ultima_scelta_utente')]})


async def s0064(r):
    # automazione VMC Master - Registro Comandi e Scelte > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0368)}, {'entity_id': [c.N('input_text.vmc_master_ultime_letture_velocita')]})


async def s0065(r):
    # automazione VMC Master - Registro Comandi e Scelte > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0370)}, {'entity_id': [c.N('input_text.vmc_master_comandi_in_viaggio')]})


async def s0066(r):
    # automazione VMC Master - Rimando della Scelta
    c, V = r.c, r.V
    r.variabili({'qc1_scelta_prima_dello_zero': Modello(M.m0382)}, alias="Velocità 0 scelta durante il Congelamento dopo un'altra scelta che l'allerta non ha memorizzato: il tasto della finestra Telecomando premuto nei 12 secondi prima dell'inizio e mai letto prima dell'inizio (è la velocità in uso, anche la Velocità 0), o una velocità scelta durante l'allerta e non ancora letta (stesse regole del ripristino di fine Congelamento); la Velocità 0 si confronta con la memoria del Congelamento. Velocità 0 scelta durante il Lim. Δ Punto di Rugiada (o nell'attesa della sua fine) dopo un'altra scelta che l'allerta non ha ancora memorizzato: scelta dopo l'ultima memorizzazione dell'allerta (non ancora passati i 16 secondi) o segnata per il Lim. Δ Punto di Rugiada; non con gli Inquinanti in corso (la Velocità 0 vale per gli Inquinanti) né con la memoria degli Inquinanti finiti durante l'allerta, e non dopo il ripristino di fine allerta (passati i 16 secondi dal rientro della condizione)")
    r.verifica()
    if r.prova((k0061, )):
        await r.sotto(s0067)
    r.verifica()
    if r.prova((k0062, )):
        await r.sotto(s0068)
    r.verifica()
    if r.prova((k0063, )):
        await r.sotto(s0069)
    r.variabili({'qc1_zero_all_inizio': Modello(M.m0390)}, alias="Velocità 0 scelta con il tasto della finestra Telecomando nello stesso decimo di secondo in cui inizia il Congelamento (vale come scelta durante l'allerta), con il Rimando partito subito prima dell'inizio: la regola della Velocità 0 scelta durante il Congelamento vista 1 secondo dopo, per il tasto premuto prima (nei 12 secondi prima dell'inizio e mai letto prima dell'inizio: è la velocità in uso, anche la Velocità 0)")
    r.verifica()
    if r.prova((k0064, )):
        await r.sotto(s0070)
    r.variabili({'zero_in_uso_all_avvio': Modello(M.m0394), 'zero_vista_dalla_ripresa_free': Modello(M.m0395), 'in_viaggio': Modello(M.m0396), 'zero_vista': Modello(M.m0397), 'pari_alla_scelta': Modello(M.m0398), 'invio_in_viaggio': Modello(M.m0399)}, alias="Comandi in viaggio al momento della scelta (calcolati di nuovo dopo l'attesa se all'avvio non ce n'erano); la Velocità 0 che è la velocità in uso all'avvio degli Inquinanti o dell'Umidità partiti da Velocità 0 (letta dall'App Air Guard o dal telecomando della VMC allo scadere dell'attesa d'avvio, o tasto della finestra Telecomando premuto prima dell'avvio, con la VMC già a Velocità 0) non è cancellata dal loro comando d'avvio dello stesso decimo di secondo: l'avvio l'ha vista e la VMC resta alla velocità dell'allerta fino alla fine (niente rimando né riavvio) [Foglio Logiche A27 N.B., E7, G7]; lo stesso per la Velocità 0 scelta con la Free Cool./Heat. sospesa e letta allo scadere dell'attesa della ripresa: il comando della ripresa in Free Cool./Heat. dello stesso decimo di secondo l'ha vista e non è in viaggio, la Velocità 0 non si rimanda e la VMC resta in Free Cool./Heat. [Foglio Logiche A29]")
    if not r.passo_condizione(k0065, "Nessun comando dell'automazione con un'altra velocità in viaggio al momento della scelta, né il tasto della finestra Telecomando di prima ancora in viaggio, né un evento deciso allo scadere di un'attesa prima della scelta e non ancora partito (QC5) -> niente da rimandare"):
        return
    if not r.passo_condizione(k0066, "Velocità dell'allerta (Velocità 1 del Δ Temp., Velocità 0 del Lim. Δ Punto di Rugiada senza Inquinanti in corso: con gli Inquinanti vale per loro [Foglio Logiche F6, A27], velocità di avvio dell'Umidità partita da Velocità 0) scelta nell'attesa della fine allerta -> niente da rimandare: la scelta non cambia nulla e decide il ripristino di fine allerta, che tiene la velocità scelta durante l'allerta (per l'Umidità anche già memorizzata) [Foglio Logiche A21, D6, E6, F6]; non se il ripristino di fine allerta parte nello stesso decimo di secondo del tasto della finestra Telecomando (memoria del Δ Temp. o del Lim. Δ Punto di Rugiada spenta nello stesso decimo): il tasto vale come premuto subito dopo il ripristino, che lo cancella, e si rimanda (vale l'ultimo tasto premuto, come con il Congelamento, gli Inquinanti e l'Umidità) [Foglio Logiche A27 N.B.]; la velocità scelta con l'App o con il telecomando della VMC e letta nello stesso decimo è quella letta allo scadere dell'attesa, prima del comando di ripristino: è scelta nell'attesa e non cambia nulla; non con il tasto della finestra Telecomando premuto dopo lo scadere dell'attesa della fine, prima che parta il ripristino (QC5, proposta A): conta dopo il ripristino e si rimanda [Foglio Logiche A27 N.B.]"):
        return
    r.verifica()
    await r.ripeti_finche(s0071, (k0067, ))
    r.variabili({'nuovi_in_viaggio': Modello(M.m0413)}, alias="Comandi in viaggio mandati di nuovo dopo la scelta che alla fine dell'attesa sono una decisione nuova dell'automazione: lo restano anche se poi il loro ciclo di conferma li ripete con la VMC già alla loro velocità")
    r.verifica()
    await r.ripeti_mentre(s0072, (k0068, ))
    r.variabili({'nuovi': Modello(M.m0415), 'comandi_alla_decisione': Modello(M.m0416), 'attesi': Modello(M.m0417), 'ultimo': Modello(M.m0418), 'chiave': Modello(M.m0419), 'allerta_ora': Modello(M.m0420), 'memoria_ora': Modello(M.m0421), 'segna_subito': Modello(M.m0422), 'interruttore_spento_dopo_la_scelta': Modello(M.m0423), 'fine_con_la_scelta': Modello(M.m0424)})
    if not r.passo_condizione(k0069, "Comando in viaggio arrivato e nessuna velocità nuova mandata dall'automazione dopo la scelta; o velocità nuova di un'allerta che impone la velocità, in corso, che non ha memorizzato la scelta (la scelta si segna per l'allerta, senza rileggere la VMC); o velocità nuova arrivata, senza allerte in corso, dopo un'allerta con una velocità memorizzata da ripristinare al momento della scelta (il ripristino di fine allerta: la scelta, non memorizzata, si rimanda) [Foglio Logiche A27 N.B., C6, D6, F6], ma non se il Δ Temp. o il Lim. Δ Punto di Rugiada sono nell'attesa della fine (sensore rientrato, allerta non ancora finita) con la velocità scelta già memorizzata: la velocità nuova era il ritorno alla velocità dell'allerta, e la scelta la manda il ripristino di fine allerta, dopo la sua attesa, se non ci sono Inquinanti in corso [Foglio Logiche D6, F6]"):
        return
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, continua_se_errore=True, alias='Rilettura della velocità')
    await r.attendi(M.m0426, timeout=timedelta(days=0, seconds=2, microseconds=0))
    if not r.passo_condizione(k0070, "La VMC è tornata alla velocità del comando in viaggio o nuovo (la scelta è stata cancellata), o la scelta si segna per l'allerta iniziata dopo la scelta; la VMC è ON-Line e senza Black-Out; nessun interruttore di una funzione che comandava la VMC al momento della scelta (Lim. Δ Punto di Rugiada, Umidità, Inquinanti, Free Cool./Heat., Calendario) spento più di 0,1 secondi dopo la scelta, anche se poi riacceso: la disattivazione porta la VMC a Velocità 0 e azzera le memorie della funzione, compresa la scelta, anche con il tasto della finestra Telecomando ancora in viaggio verso la VMC (un tasto premuto nello stesso decimo di secondo dello spegnimento vale come premuto dopo e si rimanda) [Foglio Logiche A27]"):
        return
    r.variabili({'allerta': Modello(M.m0428), 'memoria': Modello(M.m0429)})
    r.verifica()
    if r.prova((k0077, )):
        await r.sotto(s0073)
    r.variabili({'interruttore_spento_dopo_la_scelta': Modello(M.m0444)}, alias="Interruttore di una funzione che comandava la VMC al momento della scelta, o del Lim. Δ Punto di Rugiada per cui la scelta era segnata, spento più di 0,1 secondi dopo la scelta (anche durante l'attesa della memoria dell'allerta) [Foglio Logiche A27]")
    if not r.passo_condizione(k0078, "Nessuna di queste allerte in corso con la VMC alla sua velocità, o allerta finita prima di memorizzare la scelta -> la scelta si rimanda; scelta memorizzata dall'allerta, allerta ancora in corso o Congelamento in corso (Δ Temp. in corso, con il Lim. Δ PdR segnato) -> niente da rimandare; allerta finita perché è stato spento il suo interruttore (o quello della funzione che comandava la VMC alla scelta) -> niente da rimandare: la disattivazione azzera le memorie, compresa la scelta [Foglio Logiche A27]; scelta annullata dalla fine della Fascia del Calendario («|calendario», QE4 = A, QE6 = A) -> niente da rimandare [Foglio Logiche A25, C6, D6, F6]"):
        return
    r.variabili({'inizio': Modello(M.m0372), 'contemporanei': Modello(M.m0446)})
    r.verifica()
    await r.ripeti_finche(s0080, (k0082, ))


async def s0067(r):
    # automazione VMC Master - Rimando della Scelta > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': Modello(M.m0383)})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': Modello(M.m0384)})


async def s0068(r):
    # automazione VMC Master - Rimando della Scelta > 2 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': Modello(M.m0386)})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': Modello(M.m0387)})


async def s0069(r):
    # automazione VMC Master - Rimando della Scelta > 3 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))


async def s0070(r):
    # automazione VMC Master - Rimando della Scelta > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': Modello(M.m0391)})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': Modello(M.m0392)})


async def s0071(r):
    # automazione VMC Master - Rimando della Scelta > 9 repeat
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    r.variabili({'nello_stesso_istante': Modello(M.m0402), 'zero_vista': Modello(M.m0403), 'in_viaggio': Modello(M.m0404), 'pari_alla_scelta': Modello(M.m0405), 'invio_in_viaggio': Modello(M.m0406)}, alias="Primo giro (1 secondo dopo la scelta): un comando dell'automazione mandato nello stesso decimo di secondo della scelta e annotato dopo l'avvio, con un altro comando già in viaggio (per esempio il ripristino di fine Congelamento nello stesso istante di un tasto della finestra Telecomando), è in viaggio come quelli mandati prima e mandato nello stesso istante della scelta: il Rimando aspetta anche il suo arrivo e le sue ripetizioni restano il comando in viaggio (non con la Velocità 0 scelta con gli Inquinanti o con l'Umidità partita da Velocità 0 in corso: il loro comando dello stesso decimo è una decisione presa vedendo la scelta e non è in viaggio; sì se nello stesso decimo inizia o finisce il Congelamento o il Δ Temp.) [Foglio Logiche A27, C6]")
    r.variabili({'qc5_ora_dell_evento': Modello(M.m0407), 'qc5_comandi_dell_evento': Modello(M.m0408), 'in_viaggio': Modello(M.m0409), 'pari_alla_scelta': Modello(M.m0410), 'invio_in_viaggio': Modello(M.m0411)}, alias="QC5 (proposta A): tasto della finestra Telecomando premuto dopo lo scadere di un'attesa (fine del Δ Temp., del Lim. Δ Punto di Rugiada o dell'Umidità partita da Velocità 0 con la velocità dell'allerta; avvio dell'Umidità con la Velocità 0) prima che parta l'evento: i comandi che l'evento manda dopo la scelta, fino al suo avvio (allerta finita, Umidità iniziata), sono decisi allo scadere, prima del tasto: sono in viaggio come quelli mandati prima e le loro ripetizioni restano il comando in viaggio; finché l'evento non parte (al massimo 15 secondi) l'attesa continua [Foglio Logiche A27 N.B.]")


async def s0072(r):
    # automazione VMC Master - Rimando della Scelta > 11 repeat
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))


async def s0073(r):
    # automazione VMC Master - Rimando della Scelta > 18 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0430)}, {'entity_id': [c.N('input_text.vmc_master_ultima_scelta_utente')]})
    r.verifica()
    await r.ripeti_finche(s0074, (k0071, ))
    r.variabili({'superiore': Modello(M.m0432), 'memoria_superiore': Modello(M.m0433)})
    r.verifica()
    if r.prova((k0073, )):
        await r.sotto(s0075)
    r.verifica()
    if r.prova((k0076, )):
        await r.sotto(s0077)


async def s0074(r):
    # automazione VMC Master - Rimando della Scelta > 18 then > 1 repeat
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))


async def s0075(r):
    # automazione VMC Master - Rimando della Scelta > 18 then > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0434)}, {'entity_id': [c.N('input_text.vmc_master_ultima_scelta_utente')]})
    r.verifica()
    await r.ripeti_finche(s0076, (k0072, ))


async def s0076(r):
    # automazione VMC Master - Rimando della Scelta > 18 then > 3 then > 1 repeat
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))


async def s0077(r):
    # automazione VMC Master - Rimando della Scelta > 18 then > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0437)}, {'entity_id': [c.N('input_text.vmc_master_ultima_scelta_utente')]})
    r.verifica()
    if r.prova((k0075, )):
        await r.sotto(s0078)


async def s0078(r):
    # automazione VMC Master - Rimando della Scelta > 18 then > 4 then > 1 then
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0074, )):
        await r.sotto(s0079)
    await r.servizio('input_boolean.turn_on', None, {'entity_id': Modello(M.m0439)})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': Modello(M.m0440)})


async def s0079(r):
    # automazione VMC Master - Rimando della Scelta > 18 then > 4 then > 1 then > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0080(r):
    # automazione VMC Master - Rimando della Scelta > 22 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(Modello(M.m0448), None, None, risposta='esito_invio_comando')
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    r.variabili({'contemporanei': Modello(M.m0449)}, alias="Comandi dell'automazione con un'altra velocità annotati dopo la decisione del Rimando e fino a 1 secondo dopo il primo rimando, con un'allerta che impone la velocità memorizzata alla scelta: mandati nello stesso istante del primo rimando senza vederlo (il Registro annota un comando dopo il suo invio), come il ripristino di fine allerta")
    r.verifica()
    if r.prova((k0080, )):
        await r.sotto(s0081)
    r.variabili({'ora_invio_comando': Modello(M.m0452)}, alias="Dopo l'attesa del ripristino mandato nello stesso istante del primo rimando il giro riparte 1,05 secondi prima della rilettura (come dopo l'invio del comando e l'attesa di 1 secondo: la rilettura e l'attesa dopo non cambiano)")
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s0083)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s0081(r):
    # automazione VMC Master - Rimando della Scelta > 22 repeat > 4 then
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s0082, (k0079, ))


async def s0082(r):
    # automazione VMC Master - Rimando della Scelta > 22 repeat > 4 then > 0 repeat
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))


async def s0083(r):
    # automazione VMC Master - Rimando della Scelta > 22 repeat > 6 then
    c, V = r.c, r.V
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, continua_se_errore=True)


async def s0084(r):
    # automazione VMC Master - Letture Ravvicinate
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_mentre(s0085, (k0084, ))


async def s0085(r):
    # automazione VMC Master - Letture Ravvicinate > 0 repeat
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, continua_se_errore=True)


async def s0086(r):
    # automazione VMC Master - Ripartenza della VMC
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0086, )):
        await r.sotto(s0087)
    elif r.prova((k0087, )):
        await r.sotto(s0088)


async def s0087(r):
    # automazione VMC Master - Ripartenza della VMC > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_black_out')]})


async def s0088(r):
    # automazione VMC Master - Ripartenza della VMC > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': Modello(M.m0472)})


async def s0089(r):
    # automazione VMC Master - Esclusività Finestre Opzioni
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0092, k0093, )):
        await r.sotto(s0090)
    elif r.prova((k0094, k0093, )):
        await r.sotto(s0091)
    elif r.prova((k0095, k0093, )):
        await r.sotto(s0092)
    elif r.prova((k0096, k0093, )):
        await r.sotto(s0093)


async def s0090(r):
    # automazione VMC Master - Esclusività Finestre Opzioni > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': Modello(M.m0483)}, alias="Chiude solo le finestre aperte prima di questo evento [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s0091(r):
    # automazione VMC Master - Esclusività Finestre Opzioni > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': Modello(M.m0485)}, alias="Chiude solo le finestre aperte prima di questo evento [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s0092(r):
    # automazione VMC Master - Esclusività Finestre Opzioni > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': Modello(M.m0486)}, alias="Chiude solo le finestre aperte prima di questo evento [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s0093(r):
    # automazione VMC Master - Esclusività Finestre Opzioni > 0 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': Modello(M.m0487)}, alias="Chiude solo le finestre aperte prima di questo evento [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s0094(r):
    # automazione VMC Master - Inizializza Tempi di Attesa
    c, V = r.c, r.V
    await r.servizio(c.N('script.vmc_master_ripristina_tempi_attesa'))


async def s0095(r):
    # automazione Automazione VMC Master
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0099, )):
        await r.sotto(s0096)
    else:
        await r.sotto(s0098)
    if not r.passo_condizione(k0100, "Evento ancora valido [MODALITA' QUEUED: GLI EVENTI SI ESEGUONO UNO ALLA VOLTA, IN ORDINE; UN TRIGGER TEMPLATE SI ESEGUE SOLO SE LA SUA CONDIZIONE E' ANCORA VERA QUANDO ARRIVA IL SUO TURNO, COME SE FOSSE APPENA SCATTATO] [OGNI CONDIZIONE E' LA COPIA 1:1 DEL value_template DEL TRIGGER CON LO STESSO id: SE SI MODIFICA UN TRIGGER VA MODIFICATA ANCHE LA SUA COPIA QUI]"):
        return
    r.verifica()
    if r.prova((k0101, k0102, )):
        await r.sotto(s0099)
    r.variabili({'qc2': 'A'}, alias="Punto QC2 (si sceglie QUI, variabile «qc2»): velocità dell'allerta (Velocità 1 del Δ Temp., velocità di avvio dell'Umidità partita da Velocità 0) scelta dall'utente durante l'allerta subito dopo un'altra velocità, prima che questa sia memorizzata (TIMING della memoria). 'A' (proposta): la velocità dell'allerta non cambia nulla e la velocità scelta prima viene memorizzata lo stesso (a fine allerta torna quella) [Foglio Logiche D6 «SCEGLIERE VELOCITA' 1 NON CAMBIA LA MEMORIA», A21 «LA STESSA VELOCITA' DI AVVIO NON CAMBIA NULLA»]; 'B': la memorizzazione della prima scelta si annulla (a fine allerta la velocità di prima dell'allerta, come prima). La usano la fine del Δ Temp. e la fine dell'Umidità qui sotto e la variabile «qc2_velocita_scelta_prima» (eventi della memoria della velocità dell'allerta)")
    r.variabili({'lettura_ripartenza_black_out': Modello(M.m0497)}, alias="Lettura della ripartenza dopo il Black-Out (rilevato o no): l'ora annotata nel Registro per la velocità della ripartenza, se la lettura è arrivata dopo l'ultima lettura riuscita prima delle letture fallite, con la memoria del Black-Out accesa o spenta dopo quella lettura (dal ripristino o da una scelta riconosciuta più tardi) -> è la VMC che riparte da sola (una scelta dall'App fatta mentre la velocità non si leggeva non si distingue dalla ripartenza), non una velocità scelta dall'utente: l'Umidità non la prende per la velocità in uso prima della Velocità 0 o della velocità di avvio scelte dall'utente (Velocità 0 non mantenuta: l'Umidità partita da Velocità 0 riporta la VMC alla velocità di avvio; la velocità di avvio scelta non cambia nulla e a fine Umidità torna la Velocità 0); 0 = nessuna [Foglio Logiche A21, A23 «UNA VELOCITA' SCELTA PRIMA DEL RIPRISTINO RESTA E IL RIPRISTINO NON AVVIENE; CON UN'ALLERTA IN CORSO LA SCELTA E' GESTITA SUBITO DALL'ALLERTA, CON IL SUO TIMING DALLA SCELTA», punto QF2 = A]")
    r.verifica()
    if r.prova((k0105, )):
        await r.sotto(s0100)
    r.verifica()
    if r.prova((k0110, )):
        await r.sotto(s0103)
    r.variabili({'umidita_velocita_di_avvio': Modello(M.m0514)}, alias="Punti G4 e QC3 (si sceglie QUI, variabile «qc3»): velocità di avvio dell'Umidità letta dopo il TIMING della memoria (velocità scelta dall'utente o comando di avvio). Umidità partita in moto (all'avvio la memoria dell'Umidità è la velocità in uso, accesa all'avvio senza che la VMC ci passi dopo, o con il comando dell'avvio a quella velocità, che può arrivare dopo una scelta con una VMC lenta, o la memoria Free Cooling accesa all'avvio anche se la Free è stata riletta dopo, con la ripresa in Free Cool./Heat. dopo l'avvio con la Free sospesa [Nota 3]; per la velocità di avvio basta la memoria cambiata dopo l'avvio, perché con l'Umidità partita da 0 la sua memoria non si accende mai) -> «cambiata»: è una velocità cambiata, memorizzata e mantenuta anche dopo la Velocità 0 memorizzata [Foglio Logiche A21 «SE DURANTE L'ALLERTA SI CAMBIA VELOCITA', LA NUOVA VELOCITA' VIENE MEMORIZZATA ... E MANTENUTA»]. Umidità partita da 0 con la memoria a 0 -> «avvio_da_0»: non cambia nulla, a fine Umidità Velocità 0 (come prima). Umidità partita da 0 con un'altra velocità memorizzata -> con «qc3» = 'A' (proposta) «nulla»: la velocità di avvio non cambia nulla e a fine Umidità torna la velocità memorizzata [Foglio Logiche A21 «LA STESSA VELOCITA' DI AVVIO NON CAMBIA NULLA»]; con 'B' è una velocità cambiata e memorizzata (come prima). Anche alla fine dell'Umidità (evento «Spia Umidità OFF»): con «nulla» la VMC alla velocità di avvio non è una velocità scelta negli ultimi secondi e il ripristino rimanda la velocità memorizzata. Altre velocità o altri eventi -> «diversa» (niente cambia)")
    r.variabili({'qc2_velocita_scelta_prima': Modello(M.m0515)}, alias="Punto QC2 (variabile «qc2» prima della fine del Δ Temp.): velocità dell'allerta (Velocità 1 del Δ Temp., velocità di avvio dell'Umidità partita da Velocità 0) scelta dall'utente e tenuta il TIMING della memoria, con un'altra velocità scelta prima durante l'allerta e letta per meno del TIMING (non ancora memorizzata, non portata da un comando dell'automazione) -> con «qc2» = 'A' (proposta) la velocità dell'allerta non cambia nulla e la velocità scelta prima viene memorizzata lo stesso: a fine allerta torna quella [Foglio Logiche D6 «SCEGLIERE VELOCITA' 1 NON CAMBIA LA MEMORIA», A21 «LA STESSA VELOCITA' DI AVVIO NON CAMBIA NULLA»]; con 'B' la memorizzazione della prima scelta si annulla (come prima). Valore: la velocità da memorizzare (0 = Velocità 0, 1-4, 5 = Iperventilazione, 6 = Notturna, 7 = Free Cool./Heat.), -1 = nessuna")
    r.verifica()
    if r.prova((k0111, k0112, )):
        await r.sotto(s0110)
    elif r.prova((k0113, k0114, )):
        await r.sotto(s0111)
    elif r.prova((k0115, k0116, )):
        await r.sotto(s0112)
    elif r.prova((k0117, k0118, )):
        await r.sotto(s0113)
    elif r.prova((k0119, k0120, )):
        await r.sotto(s0114)
    elif r.prova((k0121, k0122, )):
        await r.sotto(s0115)
    elif r.prova((k0123, k0124, )):
        await r.sotto(s0116)
    elif r.prova((k0125, k0126, )):
        await r.sotto(s0117)
    elif r.prova((k0127, k0128, )):
        await r.sotto(s0118)
    elif r.prova((k0129, k0130, )):
        await r.sotto(s0119)
    elif r.prova((k0131, k0132, )):
        await r.sotto(s0120)
    elif r.prova((k0133, k0134, )):
        await r.sotto(s0121)
    elif r.prova((k0135, k0136, )):
        await r.sotto(s0122)
    elif r.prova((k0137, k0138, )):
        await r.sotto(s0123)
    elif r.prova((k0139, k0140, )):
        await r.sotto(s0124)
    elif r.prova((k0141, k0142, )):
        await r.sotto(s0125)
    elif r.prova((k0143, k0144, )):
        await r.sotto(s0126)
    elif r.prova((k0145, k0146, )):
        await r.sotto(s0127)
    elif r.prova((k0147, k0148, )):
        await r.sotto(s0128)
    elif r.prova((k0149, k0150, )):
        await r.sotto(s0129)
    elif r.prova((k0151, k0152, )):
        await r.sotto(s0130)
    elif r.prova((k0153, k0154, )):
        await r.sotto(s0131)
    elif r.prova((k0155, k0156, )):
        await r.sotto(s0132)
    elif r.prova((k0157, k0158, )):
        await r.sotto(s0133)
    elif r.prova((k0159, k0160, )):
        await r.sotto(s0134)
    elif r.prova((k0161, k0162, )):
        await r.sotto(s0135)
    elif r.prova((k0168, k0169, )):
        await r.sotto(s0136)
    elif r.prova((k0173, k0174, )):
        await r.sotto(s0149)
    elif r.prova((k0178, k0179, )):
        await r.sotto(s0156)
    elif r.prova((k0183, k0184, )):
        await r.sotto(s0163)
    elif r.prova((k0188, k0189, )):
        await r.sotto(s0170)
    elif r.prova((k0192, k0193, )):
        await r.sotto(s0177)
    elif r.prova((k0197, k0198, )):
        await r.sotto(s0183)
    elif r.prova((k0205, )):
        await r.sotto(s0190)
    elif r.prova((k0208, )):
        await r.sotto(s0207)
    elif r.prova((k0211, )):
        await r.sotto(s0213)
    elif r.prova((k0214, )):
        await r.sotto(s0219)
    elif r.prova((k0217, )):
        await r.sotto(s0225)
    elif r.prova((k0225, )):
        await r.sotto(s0231)
    elif r.prova((k0228, )):
        await r.sotto(s0257)
    elif r.prova((k0229, k0230, )):
        await r.sotto(s0263)
    elif r.prova((k0235, )):
        await r.sotto(s0264)
    elif r.prova((k0237, )):
        await r.sotto(s0271)
    elif r.prova((k0239, )):
        await r.sotto(s0277)
    elif r.prova((k0241, )):
        await r.sotto(s0284)
    elif r.prova((k0245, )):
        await r.sotto(s0291)
    elif r.prova((k0248, )):
        await r.sotto(s0299)
    elif r.prova((k0251, )):
        await r.sotto(s0307)
    elif r.prova((k0254, )):
        await r.sotto(s0315)
    elif r.prova((k0262, )):
        await r.sotto(s0323)
    elif r.prova((k0265, )):
        await r.sotto(s0334)
    elif r.prova((k0267, )):
        await r.sotto(s0342)
    elif r.prova((k0269, )):
        await r.sotto(s0344)
    elif r.prova((k0271, )):
        await r.sotto(s0352)
    elif r.prova((k0273, )):
        await r.sotto(s0360)
    elif r.prova((k0275, )):
        await r.sotto(s0368)
    elif r.prova((k0283, )):
        await r.sotto(s0376)
    elif r.prova((k0285, )):
        await r.sotto(s0405)
    elif r.prova((k0288, k0289, )):
        await r.sotto(s0413)
    elif r.prova((k0288, k0290, k0291, )):
        await r.sotto(s0421)
    elif r.prova((k0292, k0293, )):
        await r.sotto(s0429)
    elif r.prova((k0298, )):
        await r.sotto(s0430)
    elif r.prova((k0299, )):
        await r.sotto(s0438)
    elif r.prova((k0300, )):
        await r.sotto(s0443)
    elif r.prova((k0303, )):
        await r.sotto(s0451)
    elif r.prova((k0305, )):
        await r.sotto(s0456)
    elif r.prova((k0306, )):
        await r.sotto(s0463)
    elif r.prova((k0308, )):
        await r.sotto(s0470)
    elif r.prova((k0310, )):
        await r.sotto(s0477)
    elif r.prova((k0316, )):
        await r.sotto(s0484)
    elif r.prova((k0317, )):
        await r.sotto(s0494)
    elif r.prova((k0319, )):
        await r.sotto(s0504)
    elif r.prova((k0320, )):
        await r.sotto(s0514)
    elif r.prova((k0321, )):
        await r.sotto(s0524)
    elif r.prova((k0325, )):
        await r.sotto(s0532)
    elif r.prova((k0329, )):
        await r.sotto(s0539)
    elif r.prova((k0331, k0332, k0333, )):
        await r.sotto(s0546)
    elif r.prova((k0331, k0332, k0336, )):
        await r.sotto(s0549)
    elif r.prova((k0337, )):
        await r.sotto(s0558)
    elif r.prova((k0341, )):
        await r.sotto(s0559)
    elif r.prova((k0367, )):
        await r.sotto(s0563)
    elif r.prova((k0368, )):
        await r.sotto(s0602)
    elif r.prova((k0369, )):
        await r.sotto(s0603)
    elif r.prova((k0371, )):
        await r.sotto(s0604)
    elif r.prova((k0372, )):
        await r.sotto(s0607)
    elif r.prova((k0373, )):
        await r.sotto(s0617)
    elif r.prova((k0374, )):
        await r.sotto(s0618)
    elif r.prova((k0375, )):
        await r.sotto(s0628)
    elif r.prova((k0376, )):
        await r.sotto(s0629)
    elif r.prova((k0377, )):
        await r.sotto(s0639)
    elif r.prova((k0378, )):
        await r.sotto(s0640)
    elif r.prova((k0379, )):
        await r.sotto(s0650)
    elif r.prova((k0380, )):
        await r.sotto(s0651)
    elif r.prova((k0381, )):
        await r.sotto(s0661)
    elif r.prova((k0382, )):
        await r.sotto(s0662)
    elif r.prova((k0383, )):
        await r.sotto(s0672)
    elif r.prova((k0389, )):
        await r.sotto(s0673)
    elif r.prova((k0390, )):
        await r.sotto(s0700)
    elif r.prova((k0395, )):
        await r.sotto(s0701)
    elif r.prova((k0397, k0398, )):
        await r.sotto(s0706)
    elif r.prova((k0406, )):
        await r.sotto(s0711)
    elif r.prova((k0410, )):
        await r.sotto(s0724)
    elif r.prova((k0411, k0400, )):
        await r.sotto(s0729)
    elif r.prova((k0415, k0400, )):
        await r.sotto(s0730)
    elif r.prova((k0416, k0400, )):
        await r.sotto(s0737)
    elif r.prova((k0417, k0400, )):
        await r.sotto(s0738)
    elif r.prova((k0418, k0400, )):
        await r.sotto(s0745)
    elif r.prova((k0420, k0400, )):
        await r.sotto(s0746)
    elif r.prova((k0421, k0400, )):
        await r.sotto(s0753)
    elif r.prova((k0422, k0400, )):
        await r.sotto(s0754)
    elif r.prova((k0423, k0400, )):
        await r.sotto(s0761)
    elif r.prova((k0425, k0400, )):
        await r.sotto(s0762)
    elif r.prova((k0426, k0400, )):
        await r.sotto(s0769)
    elif r.prova((k0427, k0400, )):
        await r.sotto(s0770)
    elif r.prova((k0428, k0400, )):
        await r.sotto(s0777)
    elif r.prova((k0430, k0400, )):
        await r.sotto(s0778)
    elif r.prova((k0431, k0400, )):
        await r.sotto(s0785)
    elif r.prova((k0432, k0400, )):
        await r.sotto(s0786)
    elif r.prova((k0433, k0400, )):
        await r.sotto(s0793)
    elif r.prova((k0435, k0400, )):
        await r.sotto(s0794)
    elif r.prova((k0436, k0400, )):
        await r.sotto(s0801)
    elif r.prova((k0437, k0400, )):
        await r.sotto(s0802)
    elif r.prova((k0438, k0400, )):
        await r.sotto(s0809)
    elif r.prova((k0440, k0400, )):
        await r.sotto(s0810)
    elif r.prova((k0441, k0400, )):
        await r.sotto(s0817)
    elif r.prova((k0442, k0400, )):
        await r.sotto(s0818)
    elif r.prova((k0443, k0400, )):
        await r.sotto(s0825)
    elif r.prova((k0445, k0400, )):
        await r.sotto(s0826)
    elif r.prova((k0446, k0400, )):
        await r.sotto(s0833)
    elif r.prova((k0447, k0400, )):
        await r.sotto(s0834)
    elif r.prova((k0448, k0449, )):
        await r.sotto(s0841)
    elif r.prova((k0450, )):
        await r.sotto(s0842)
    elif r.prova((k0451, )):
        await r.sotto(s0843)
    elif r.prova((k0452, )):
        await r.sotto(s0844)
    elif r.prova((k0453, )):
        await r.sotto(s0845)
    elif r.prova((k0496, )):
        await r.sotto(s0846)
    elif r.prova((k0515, )):
        await r.sotto(s0921)
    elif r.prova((k0553, )):
        await r.sotto(s0997)
    elif r.prova((k0562, )):
        await r.sotto(s1099)
    elif r.prova((k0564, )):
        await r.sotto(s1110)
    elif r.prova((k0566, )):
        await r.sotto(s1112)
    elif r.prova((k0568, )):
        await r.sotto(s1114)
    elif r.prova((k0570, )):
        await r.sotto(s1116)
    elif r.prova((k0572, )):
        await r.sotto(s1118)
    elif r.prova((k0575, )):
        await r.sotto(s1120)
    elif r.prova((k0619, )):
        await r.sotto(s1139)
    elif r.prova((k0640, )):
        await r.sotto(s1225)
    elif r.prova((k0643, )):
        await r.sotto(s1294)
    elif r.prova((k0646, )):
        await r.sotto(s1297)
    elif r.prova((k0647, )):
        await r.sotto(s1302)
    elif r.prova((k0650, )):
        await r.sotto(s1307)
    elif r.prova((k0653, )):
        await r.sotto(s1318)
    elif r.prova((k0654, )):
        await r.sotto(s1329)
    elif r.prova((k0655, )):
        await r.sotto(s1330)
    elif r.prova((k0656, )):
        await r.sotto(s1331)
    elif r.prova((k0657, )):
        await r.sotto(s1332)
    elif r.prova((k0658, )):
        await r.sotto(s1333)
    elif r.prova((k0659, )):
        await r.sotto(s1334)
    elif r.prova((k0660, )):
        await r.sotto(s1335)
    elif r.prova((k0661, )):
        await r.sotto(s1336)
    elif r.prova((k0662, )):
        await r.sotto(s1337)
    elif r.prova((k0663, )):
        await r.sotto(s1338)
    elif r.prova((k0664, k0665, )):
        await r.sotto(s1340)
    elif r.prova((k0666, k0667, )):
        await r.sotto(s1341)
    elif r.prova((k0668, k0669, )):
        await r.sotto(s1342)
    elif r.prova((k0670, k0671, )):
        await r.sotto(s1343)
    elif r.prova((k0672, k0673, )):
        await r.sotto(s1344)
    elif r.prova((k0674, k0675, )):
        await r.sotto(s1345)
    elif r.prova((k0676, k0677, )):
        await r.sotto(s1346)
    elif r.prova((k0678, )):
        await r.sotto(s1347)
    elif r.prova((k0679, )):
        await r.sotto(s1348)
    elif r.prova((k0680, )):
        await r.sotto(s1349)
    elif r.prova((k0681, )):
        await r.sotto(s1350)
    elif r.prova((k0682, )):
        await r.sotto(s1351)
    elif r.prova((k0683, )):
        await r.sotto(s1352)
    elif r.prova((k0684, k0685, )):
        await r.sotto(s1353)
    elif r.prova((k0688, )):
        await r.sotto(s1354)
    elif r.prova((k0689, )):
        await r.sotto(s1355)
    elif r.prova((k0690, )):
        await r.sotto(s1356)
    elif r.prova((k0691, )):
        await r.sotto(s1357)
    elif r.prova((k0692, )):
        await r.sotto(s1358)
    elif r.prova((k0693, )):
        await r.sotto(s1359)
    elif r.prova((k0694, )):
        await r.sotto(s1360)
    elif r.prova((k0695, )):
        await r.sotto(s1361)
    elif r.prova((k0696, )):
        await r.sotto(s1362)
    elif r.prova((k0723, )):
        await r.sotto(s1363)
    elif r.prova((k0725, k0726, )):
        await r.sotto(s1417)
    elif r.prova((k0752, k0753, )):
        await r.sotto(s1421)
    elif r.prova((k0761, )):
        await r.sotto(s1465)
    elif r.prova((k0767, )):
        await r.sotto(s1473)
    elif r.prova((k0768, )):
        await r.sotto(s1482)
    elif r.prova((k0769, )):
        await r.sotto(s1488)
    elif r.prova((k0770, )):
        await r.sotto(s1494)
    elif r.prova((k0771, )):
        await r.sotto(s1500)
    elif r.prova((k0772, )):
        await r.sotto(s1506)
    elif r.prova((k0774, )):
        await r.sotto(s1512)
    elif r.prova((k0822, )):
        await r.sotto(s1518)
    elif r.prova((k0105, )):
        await r.sotto(s1565)


async def s0096(r):
    # automazione Automazione VMC Master > 0 then
    c, V = r.c, r.V
    r.variabili({'qc5_ora_dello_scadere': Modello(M.m0489)}, alias="Punto QC5 (si sceglie QUI, variabile «qc5»): ora dello scadere dell'attesa (inizio della rilettura). Con «qc5» = 'A' (proposta) un tasto della finestra Telecomando premuto dopo lo scadere dell'attesa dell'avvio del Δ Temp., del Lim. Δ Punto di Rugiada, dell'Umidità o degli Inquinanti partiti da Velocità 0, o di una memoria del Δ Temp. o del Lim. Δ Punto di Rugiada, mentre la rilettura aspetta che la VMC esegua il comando o il tasto mandato prima, conta nella fase in cui è premuto (dopo l'avvio o dopo la memoria): se ha la velocità che l'allerta impone non cambia nulla, la rilettura aspetta solo l'ultimo comando o tasto mandato fino allo scadere e l'evento decide con quella velocità; un tasto di un'altra velocità si aspetta come prima (l'allerta manderebbe il suo comando dopo il tasto e il tasto si perderebbe): l'evento decide con la velocità del tasto, che a fine allerta torna come una velocità scelta durante l'allerta [Foglio Logiche A27 N.B.: le attese hanno durata fissa, «CONTA L'ULTIMO TASTO PREMUTO»]. Con 'B' (0, come prima) la rilettura aspetta anche il tasto premuto dopo lo scadere, che conta ancora nell'attesa. Allo scadere dell'attesa della fine allerta il tasto con la velocità dell'allerta premuto dopo lo scadere non si aspetta: il ripristino parte con la velocità letta senza il tasto e il Rimando della Scelta rimanda il tasto quando il ripristino è arrivato (conta dopo il ripristino); lo stesso per la Velocità 0 premuta dopo lo scadere dell'attesa dell'avvio dell'Umidità (conta dopo l'avvio)")
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, continua_se_errore=True, alias='Rilettura immediata della velocità')
    r.variabili({'qc5_velocita_allo_scadere': Modello(M.m0490), 'qc5_letta_allo_scadere': Modello(M.m0491)}, alias="Punto QC5, scelta A (variabile «qc5» qui sopra): velocità allo scadere dell'attesa dell'avvio del Δ Temp., del Lim. Δ Punto di Rugiada, degli Inquinanti o dell'Umidità: l'ultimo comando o tasto della finestra Telecomando mandato fino allo scadere e non ancora letto (eseguito dalla VMC o ancora in viaggio, al massimo 12 s dall'invio), altrimenti la velocità letta allo scadere. È la velocità in uso all'avvio: una velocità scelta dopo lo scadere (dall'App o dal telecomando della VMC, o un tasto della finestra Telecomando) conta dopo l'avvio [Foglio Logiche A27 N.B.]")
    r.verifica()
    await r.ripeti_mentre(s0097, (k0098, ))
    await r.attendi(M.m0426, timeout=timedelta(days=0, seconds=2, microseconds=0), alias="Lettura nuova arrivata all'Ultima Lettura Valida (da cui dipende lo Status Ventilazione)")
    r.variabili({'qc5_lettura_dell_evento': Modello(M.m0493)}, alias="Punto QC5, scelta A: velocità con cui decide l'avvio del Δ Temp., del Lim. Δ Punto di Rugiada, degli Inquinanti o dell'Umidità quando l'ultima scelta è fatta dopo lo scadere dell'attesa (dall'App o dal telecomando della VMC, letta dopo la rilettura allo scadere, o un tasto della finestra Telecomando) con la velocità che l'allerta impone (Velocità 1 del Δ Temp., Velocità 0 del Lim. Δ Punto di Rugiada, Velocità 1 degli Inquinanti e velocità di avvio dell'Umidità con la VMC ferma allo scadere) o con la Velocità 0 all'avvio dell'Umidità con la VMC in moto: la velocità allo scadere (qui sopra), non la lettura con la scelta; la scelta conta dopo l'avvio (la velocità dell'allerta non cambia nulla, la Velocità 0 dell'Umidità si rimanda e si memorizza). Lo stesso se il tasto mandato prima dello scadere non è mai stato letto in 12 secondi e la VMC è ancora alla velocità letta allo scadere, che è quella dell'allerta: la VMC lo ha eseguito e una scelta fatta dopo con la velocità dell'allerta (che Home Assistant non vede: la velocità letta non cambia) l'ha riportata indietro [Foglio Logiche A27 N.B.]")


async def s0097(r):
    # automazione Automazione VMC Master > 0 then > 3 repeat
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=2, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, continua_se_errore=True)


async def s0098(r):
    # automazione Automazione VMC Master > 0 else
    c, V = r.c, r.V
    r.variabili({'qc5_lettura_dell_evento': ''}, alias="Punto QC5, scelta A, senza rilettura allo scadere -> l'evento decide con la velocità letta")


async def s0099(r):
    # automazione Automazione VMC Master > 2 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0100(r):
    # automazione Automazione VMC Master > 5 then
    c, V = r.c, r.V
    r.variabili({'scelta_prima_della_velocita_1': Modello(M.m0498)}, alias="Velocità 1 scelta dall'utente nell'attesa della fine allerta Δ Temp. (dopo la fine della condizione): l'ultima velocità diversa dalla Velocità 1 letta dopo la memoria del Δ Temp. (prima della scelta, o dopo ma prima che la VMC esegua la Velocità 1), mandata dal Rimando dopo la fine o ancora in viaggio verso la VMC al momento della scelta; se non ce n'è, il tasto della finestra Telecomando premuto dopo la memoria (durante l'allerta o nell'attesa) e mai letto (anche senza letture registrate dopo un avvio di Home Assistant; non il tasto della velocità già in uso quando è stato premuto, per esempio quella del Congelamento o del Δ Temp. in corso, che non cambia nulla [Foglio Logiche C6, D6]), con la VMC letta alla Velocità 1 (-1 = nessuna velocità scelta durante l'allerta da tenere)")
    r.verifica()
    if r.prova((k0104, )):
        await r.sotto(s0101)


async def s0101(r):
    # automazione Automazione VMC Master > 5 then > 1 then
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0103, )):
        await r.sotto(s0102)
    await r.servizio('input_boolean.turn_on', None, {'entity_id': Modello(M.m0500)})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': Modello(M.m0501)})


async def s0102(r):
    # automazione Automazione VMC Master > 5 then > 1 then > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0103(r):
    # automazione Automazione VMC Master > 6 then
    c, V = r.c, r.V
    r.variabili({'velocita_tenuta': Modello(M.m0503), 'comando_tenuto': Modello(M.m0504)}, alias="Velocità in uso, o in viaggio verso la VMC, al momento della velocità dell'allerta scelta nell'attesa della fine: l'ultima velocità diversa da quella dell'allerta letta dopo la memoria dell'allerta (prima della scelta, o dopo ma prima che la VMC esegua la velocità dell'allerta), mandata dal Rimando dopo la fine o ancora in viaggio verso la VMC; per l'Umidità, se non ce n'è, la velocità memorizzata (non se la VMC è alla velocità di avvio dell'Umidità partita da Velocità 0 scelta con un tasto della finestra Telecomando già letto, senza comandi in viaggio, la memoria non è dell'Umidità partita in moto e il ripristino qui sotto la rimanda comunque: prima partiva due volte, la seconda con la VMC già a quella velocità; con la scelta dall'App resta come prima, perché il Rimando della Scelta rimanderebbe la velocità dell'App dopo il comando del ripristino); se non c'è nemmeno quella, il tasto della finestra Telecomando premuto dopo l'ultima memoria (durante l'allerta o nell'attesa) e mai letto (anche senza letture registrate dopo un avvio di Home Assistant; non il tasto della velocità già in uso quando è stato premuto, per esempio quella del Congelamento o del Δ Temp. in corso, che non cambia nulla [Foglio Logiche C6, D6]), con la VMC letta alla velocità dell'allerta (per l'Umidità alla velocità che tiene: quella di avvio se è partita da Velocità 0, altrimenti la velocità memorizzata, anche la Velocità 0 memorizzata; il tasto della Velocità 0 solo con l'Umidità che non è partita da Velocità 0) (vuota: nessuna velocità scelta durante l'allerta da tenere, o la velocità del ripristino). Con la Free Cool./Heat. ripresa durante l'Umidità (sospesa all'avvio, VMC in Free prima della scelta) la velocità scelta dopo la ripresa non è la velocità dell'allerta: non si torna alla Free e la velocità scelta resta, anche quella scelta nello stesso istante in cui parte il ripristino [Foglio Logiche A21 «SE L'UMIDITA' FINISCE PRIMA CHE SIA MEMORIZZATA, RESTA LA VELOCITA' SCELTA», A25, decisioni 7 e 11 del proprietario]")
    r.verifica()
    if r.prova((k0109, )):
        await r.sotto(s0104)


async def s0104(r):
    # automazione Automazione VMC Master > 6 then > 1 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0105, (k0106, ))
    r.verifica()
    if r.prova((k0107, )):
        await r.sotto(s0107)
    else:
        await r.sotto(s0108)
    r.verifica()
    if r.prova((k0108, )):
        await r.sotto(s0109)


async def s0105(r):
    # automazione Automazione VMC Master > 6 then > 1 then > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(Modello(M.m0505), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s0106)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s0106(r):
    # automazione Automazione VMC Master > 6 then > 1 then > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0107(r):
    # automazione Automazione VMC Master > 6 then > 1 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0507)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0108(r):
    # automazione Automazione VMC Master > 6 then > 1 then > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0109(r):
    # automazione Automazione VMC Master > 6 then > 1 then > 3 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': Modello(M.m0509)})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': Modello(M.m0510)})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta mantenuta (Black-Out)")


async def s0110(r):
    # automazione Automazione VMC Master > 9 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_vmc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0516)}, alias="Chiude le altre finestre solo se sono state aperte prima di questa [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s0111(r):
    # automazione Automazione VMC Master > 9 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_vmc')]})


async def s0112(r):
    # automazione Automazione VMC Master > 9 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_monitoraggio_sensori')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0517)}, alias="Chiude le altre finestre solo se sono state aperte prima di questa [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s0113(r):
    # automazione Automazione VMC Master > 9 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_interruttore_monitoraggio_sensori_extra'), c.N('input_boolean.vmc_master_opzioni_interruttore_sensori_vmc_interni'), c.N('input_boolean.vmc_master_opzioni_interruttore_offset_sensori')]}, alias='Chiude le sue sotto-finestre, non la propria, già chiusa [b42: richiusa insieme alle altre arriverebbe un giro dopo la condizione e chiuderebbe la finestra se riaperta subito]')


async def s0114(r):
    # automazione Automazione VMC Master > 9 choose 4
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_interruttore_offset_sensori')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0518)}, alias="Chiude le altre finestre solo se sono state aperte prima di questa [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s0115(r):
    # automazione Automazione VMC Master > 9 choose 5
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_interruttore_offset_sensori')]})


async def s0116(r):
    # automazione Automazione VMC Master > 9 choose 6
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_interruttore_monitoraggio_sensori_extra')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0519)}, alias="Chiude le altre finestre solo se sono state aperte prima di questa [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s0117(r):
    # automazione Automazione VMC Master > 9 choose 7
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_interruttore_monitoraggio_sensori_extra')]})


async def s0118(r):
    # automazione Automazione VMC Master > 9 choose 8
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_interruttore_sensori_vmc_interni')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0520)}, alias="Chiude le altre finestre solo se sono state aperte prima di questa [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s0119(r):
    # automazione Automazione VMC Master > 9 choose 9
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_interruttore_sensori_vmc_interni')]})


async def s0120(r):
    # automazione Automazione VMC Master > 9 choose 10
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_interruttore_calendario')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0521)}, alias="Chiude le altre finestre solo se sono state aperte prima di questa [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s0121(r):
    # automazione Automazione VMC Master > 9 choose 11
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_interruttore_calendario')]})


async def s0122(r):
    # automazione Automazione VMC Master > 9 choose 12
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_offset_sensori')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0522)}, alias="Chiude le altre finestre solo se sono state aperte prima di questa [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")
    await r.servizio('input_text.set_value', {'value': Modello(M.m0523)}, {'entity_id': [c.N('input_text.vmc_master_ultime_aperture_finestra_opzioni')]}, alias="Memorizza il contesto di questa corsa prima di aggiornare gli elenchi (restano i contesti delle ultime 9 corse partite aprendo la finestra Opzioni): il rilancio «Save Selected … Entity» resta senza avvisi solo quando l'elenco l'ha cambiato una di queste corse, anche se Invio Notifica si accende nello stesso contesto dell'apertura della finestra (Profilo Inizializzazione) o se la finestra si chiude o si riapre prima del rilancio (automazione occupata) [10.3.7]")
    await r.servizio('script.turn_on', {'variables': {'senza_avvisi': True}}, {'entity_id': [c.N('script.vmc_master_aggiorna_elenco_entita_temperatura_esterna'), c.N('script.vmc_master_aggiorna_elenco_entita_temperatura_interna'), c.N('script.vmc_master_aggiorna_elenco_entita_umidita_esterna'), c.N('script.vmc_master_aggiorna_elenco_entita_umidita_interna'), c.N('script.vmc_master_aggiorna_elenco_entita_co2_interna'), c.N('script.vmc_master_aggiorna_elenco_entita_notifica_dispositivo'), c.N('script.vmc_master_aggiorna_elenco_entita_media_player')]}, alias="Aggiorna gli elenchi delle Entità selezionabili (Temperatura, Umidità, Anidride Carbonica, Dispositivo Mobile, Media Player) senza avvisi: gli avvisi «Aggiornare Manualmente l'Entità…», «Nessun cellulare…» e «Nessun media player…» compaiono solo con la VMC ON-Line e Invio Notifica acceso (quelli del Media Player con Invio Notifica Audio acceso), all'avvio di Home Assistant, con la VMC di nuovo ON-Line, accendendo Invio Notifica (per il Media Player anche Invio Notifica Audio), con Agg. Sensori e scegliendo la voce «Aggiorna Elenco…»; mai aprendo la finestra Opzioni, anche quando un elenco cambia")


async def s0123(r):
    # automazione Automazione VMC Master > 9 choose 13
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_punto_di_rugiada'), c.N('input_boolean.vmc_master_opzioni_calendario_main'), c.N('input_boolean.vmc_master_opzioni_calendario'), c.N('input_boolean.vmc_master_opzioni_free_heating_o_free_cooling'), c.N('input_boolean.vmc_master_opzioni_scelta_sensori'), c.N('input_boolean.vmc_master_opzioni_elementi_chimici'), c.N('input_boolean.vmc_master_opzione_finestra_audio'), c.N('input_boolean.vmc_master_conferma_pulizia_cronologia')]}, alias='Chiude le sue sotto-finestre, non la propria, già chiusa [b42: richiusa insieme alle altre arriverebbe un giro dopo la condizione e chiuderebbe la finestra se riaperta subito]')


async def s0124(r):
    # automazione Automazione VMC Master > 9 choose 14
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_punto_di_rugiada')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0524)}, alias="Chiude le altre finestre solo se sono state aperte prima di questa [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s0125(r):
    # automazione Automazione VMC Master > 9 choose 15
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_punto_di_rugiada')]})


async def s0126(r):
    # automazione Automazione VMC Master > 9 choose 16
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_calendario_main')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0525)}, alias="Chiude le altre finestre solo se sono state aperte prima di questa [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s0127(r):
    # automazione Automazione VMC Master > 9 choose 17
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_calendario_main')]})


async def s0128(r):
    # automazione Automazione VMC Master > 9 choose 18
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_calendario')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0526)}, alias="Chiude le altre finestre solo se sono state aperte prima di questa [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s0129(r):
    # automazione Automazione VMC Master > 9 choose 19
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_calendario')]})


async def s0130(r):
    # automazione Automazione VMC Master > 9 choose 20
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_free_heating_o_free_cooling')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0527)}, alias="Chiude le altre finestre solo se sono state aperte prima di questa [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s0131(r):
    # automazione Automazione VMC Master > 9 choose 21
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_free_heating_o_free_cooling')]})


async def s0132(r):
    # automazione Automazione VMC Master > 9 choose 22
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_avvisi')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0528)}, alias="Chiude le altre finestre solo se sono state aperte prima di questa [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s0133(r):
    # automazione Automazione VMC Master > 9 choose 23
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_avvisi_grafici')]}, alias='Chiude le sue sotto-finestre, non la propria, già chiusa [b42: richiusa insieme alle altre arriverebbe un giro dopo la condizione e chiuderebbe la finestra se riaperta subito]')


async def s0134(r):
    # automazione Automazione VMC Master > 9 choose 24
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_lettura_sensori')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0529)}, alias="Chiude le altre finestre solo se sono state aperte prima di questa [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s0135(r):
    # automazione Automazione VMC Master > 9 choose 25
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_lettura_sensori')]})


async def s0136(r):
    # automazione Automazione VMC Master > 9 choose 26
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0163, )):
        await r.sotto(s0137)
    r.verifica()
    if r.prova((k0167, )):
        await r.sotto(s0138)
    else:
        await r.sotto(s0144)


async def s0137(r):
    # automazione Automazione VMC Master > 9 choose 26 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0138(r):
    # automazione Automazione VMC Master > 9 choose 26 > 1 then
    c, V = r.c, r.V
    r.variabili({'ripartenza_vmc': Modello(M.m0531)}, alias="Velocità 1 letta durante l'allerta subito dopo una lettura fallita, con un'altra velocità letta prima, senza una Velocità 1 scelta dall'utente e con la velocità di prima già memorizzata dall'allerta: non è una velocità scelta durante l'allerta. Vale come un Black-Out: la VMC torna a Velocità 0 e la memoria del PdR resta (a fine allerta torna la velocità memorizzata) [Foglio Logiche A23 ultimo capoverso, F6]")
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 0, e salvo la scelta della Velocità 0, la velocità dell'allerta, che non cambia nulla, e la VMC deve arrivarci anche se una scelta dall'App Air Guard o dal telecomando della VMC fatta subito dopo la riporta, prima di una lettura, alla velocità letta prima) [Foglio Logiche F6, A27]")
    r.verifica()
    await r.ripeti_finche(s0139, (k0165, ))
    r.verifica()
    if r.prova((k0166, )):
        await r.sotto(s0142)
    else:
        await r.sotto(s0143)


async def s0139(r):
    # automazione Automazione VMC Master > 9 choose 26 > 1 then > 2 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    r.verifica()
    if r.prova((k0164, )):
        await r.sotto(s0140)
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s0141)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s0140(r):
    # automazione Automazione VMC Master > 9 choose 26 > 1 then > 2 repeat > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})


async def s0141(r):
    # automazione Automazione VMC Master > 9 choose 26 > 1 then > 2 repeat > 3 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0142(r):
    # automazione Automazione VMC Master > 9 choose 26 > 1 then > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0534)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0143(r):
    # automazione Automazione VMC Master > 9 choose 26 > 1 then > 3 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0144(r):
    # automazione Automazione VMC Master > 9 choose 26 > 1 else
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias='Memoria Inquinanti/PdR senza Inquinanti in corso -> spenta la memoria, si arresta la VMC come nel ramo principale (correzione O3)')
    r.verifica()
    await r.ripeti_finche(s0145, (k0165, ))
    r.verifica()
    if r.prova((k0166, )):
        await r.sotto(s0147)
    else:
        await r.sotto(s0148)


async def s0145(r):
    # automazione Automazione VMC Master > 9 choose 26 > 1 else > 2 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s0146)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s0146(r):
    # automazione Automazione VMC Master > 9 choose 26 > 1 else > 2 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0147(r):
    # automazione Automazione VMC Master > 9 choose 26 > 1 else > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0534)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0148(r):
    # automazione Automazione VMC Master > 9 choose 26 > 1 else > 3 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0149(r):
    # automazione Automazione VMC Master > 9 choose 27
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0170, )):
        await r.sotto(s0150)
    r.verifica()
    if r.prova(()):
        await r.sotto(s0151)


async def s0150(r):
    # automazione Automazione VMC Master > 9 choose 27 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0151(r):
    # automazione Automazione VMC Master > 9 choose 27 > 1 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 0, e salvo la scelta della Velocità 0, la velocità dell'allerta, che non cambia nulla, e la VMC deve arrivarci anche se una scelta dall'App Air Guard o dal telecomando della VMC fatta subito dopo la riporta, prima di una lettura, alla velocità letta prima) [Foglio Logiche F6, A27]")
    r.verifica()
    await r.ripeti_finche(s0152, (k0171, ))
    r.verifica()
    if r.prova((k0172, )):
        await r.sotto(s0154)
    else:
        await r.sotto(s0155)


async def s0152(r):
    # automazione Automazione VMC Master > 9 choose 27 > 1 then > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s0153)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s0153(r):
    # automazione Automazione VMC Master > 9 choose 27 > 1 then > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0154(r):
    # automazione Automazione VMC Master > 9 choose 27 > 1 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0534)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0155(r):
    # automazione Automazione VMC Master > 9 choose 27 > 1 then > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0156(r):
    # automazione Automazione VMC Master > 9 choose 28
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0175, )):
        await r.sotto(s0157)
    r.verifica()
    if r.prova(()):
        await r.sotto(s0158)


async def s0157(r):
    # automazione Automazione VMC Master > 9 choose 28 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0158(r):
    # automazione Automazione VMC Master > 9 choose 28 > 1 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 0, e salvo la scelta della Velocità 0, la velocità dell'allerta, che non cambia nulla, e la VMC deve arrivarci anche se una scelta dall'App Air Guard o dal telecomando della VMC fatta subito dopo la riporta, prima di una lettura, alla velocità letta prima) [Foglio Logiche F6, A27]")
    r.verifica()
    await r.ripeti_finche(s0159, (k0176, ))
    r.verifica()
    if r.prova((k0177, )):
        await r.sotto(s0161)
    else:
        await r.sotto(s0162)


async def s0159(r):
    # automazione Automazione VMC Master > 9 choose 28 > 1 then > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s0160)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s0160(r):
    # automazione Automazione VMC Master > 9 choose 28 > 1 then > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0161(r):
    # automazione Automazione VMC Master > 9 choose 28 > 1 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0534)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0162(r):
    # automazione Automazione VMC Master > 9 choose 28 > 1 then > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0163(r):
    # automazione Automazione VMC Master > 9 choose 29
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0180, )):
        await r.sotto(s0164)
    r.verifica()
    if r.prova(()):
        await r.sotto(s0165)


async def s0164(r):
    # automazione Automazione VMC Master > 9 choose 29 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0165(r):
    # automazione Automazione VMC Master > 9 choose 29 > 1 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 0, e salvo la scelta della Velocità 0, la velocità dell'allerta, che non cambia nulla, e la VMC deve arrivarci anche se una scelta dall'App Air Guard o dal telecomando della VMC fatta subito dopo la riporta, prima di una lettura, alla velocità letta prima) [Foglio Logiche F6, A27]")
    r.verifica()
    await r.ripeti_finche(s0166, (k0181, ))
    r.verifica()
    if r.prova((k0182, )):
        await r.sotto(s0168)
    else:
        await r.sotto(s0169)


async def s0166(r):
    # automazione Automazione VMC Master > 9 choose 29 > 1 then > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s0167)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s0167(r):
    # automazione Automazione VMC Master > 9 choose 29 > 1 then > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0168(r):
    # automazione Automazione VMC Master > 9 choose 29 > 1 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0534)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0169(r):
    # automazione Automazione VMC Master > 9 choose 29 > 1 then > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0170(r):
    # automazione Automazione VMC Master > 9 choose 30
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0185, )):
        await r.sotto(s0171)
    r.verifica()
    if r.prova(()):
        await r.sotto(s0172)


async def s0171(r):
    # automazione Automazione VMC Master > 9 choose 30 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0172(r):
    # automazione Automazione VMC Master > 9 choose 30 > 1 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 0, e salvo la scelta della Velocità 0, la velocità dell'allerta, che non cambia nulla, e la VMC deve arrivarci anche se una scelta dall'App Air Guard o dal telecomando della VMC fatta subito dopo la riporta, prima di una lettura, alla velocità letta prima) [Foglio Logiche F6, A27]")
    r.verifica()
    await r.ripeti_finche(s0173, (k0186, ))
    r.verifica()
    if r.prova((k0187, )):
        await r.sotto(s0175)
    else:
        await r.sotto(s0176)


async def s0173(r):
    # automazione Automazione VMC Master > 9 choose 30 > 1 then > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s0174)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s0174(r):
    # automazione Automazione VMC Master > 9 choose 30 > 1 then > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0175(r):
    # automazione Automazione VMC Master > 9 choose 30 > 1 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0534)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0176(r):
    # automazione Automazione VMC Master > 9 choose 30 > 1 then > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0177(r):
    # automazione Automazione VMC Master > 9 choose 31
    c, V = r.c, r.V
    r.verifica()
    if r.prova(()):
        await r.sotto(s0178)


async def s0178(r):
    # automazione Automazione VMC Master > 9 choose 31 > 0 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 0, e salvo la scelta della Velocità 0, la velocità dell'allerta, che non cambia nulla, e la VMC deve arrivarci anche se una scelta dall'App Air Guard o dal telecomando della VMC fatta subito dopo la riporta, prima di una lettura, alla velocità letta prima) [Foglio Logiche F6, A27]")
    r.verifica()
    await r.ripeti_finche(s0179, (k0190, ))
    r.verifica()
    if r.prova((k0191, )):
        await r.sotto(s0181)
    else:
        await r.sotto(s0182)


async def s0179(r):
    # automazione Automazione VMC Master > 9 choose 31 > 0 then > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s0180)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s0180(r):
    # automazione Automazione VMC Master > 9 choose 31 > 0 then > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0181(r):
    # automazione Automazione VMC Master > 9 choose 31 > 0 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0534)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0182(r):
    # automazione Automazione VMC Master > 9 choose 31 > 0 then > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0183(r):
    # automazione Automazione VMC Master > 9 choose 32
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0194, )):
        await r.sotto(s0184)
    r.verifica()
    if r.prova(()):
        await r.sotto(s0185)


async def s0184(r):
    # automazione Automazione VMC Master > 9 choose 32 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0185(r):
    # automazione Automazione VMC Master > 9 choose 32 > 1 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 0, e salvo la scelta della Velocità 0, la velocità dell'allerta, che non cambia nulla, e la VMC deve arrivarci anche se una scelta dall'App Air Guard o dal telecomando della VMC fatta subito dopo la riporta, prima di una lettura, alla velocità letta prima) [Foglio Logiche F6, A27]")
    r.verifica()
    await r.ripeti_finche(s0186, (k0195, ))
    r.verifica()
    if r.prova((k0196, )):
        await r.sotto(s0188)
    else:
        await r.sotto(s0189)


async def s0186(r):
    # automazione Automazione VMC Master > 9 choose 32 > 1 then > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s0187)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s0187(r):
    # automazione Automazione VMC Master > 9 choose 32 > 1 then > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0188(r):
    # automazione Automazione VMC Master > 9 choose 32 > 1 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0534)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0189(r):
    # automazione Automazione VMC Master > 9 choose 32 > 1 then > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0190(r):
    # automazione Automazione VMC Master > 9 choose 33
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0204, )):
        await r.sotto(s0191)


async def s0191(r):
    # automazione Automazione VMC Master > 9 choose 33 > 0 then
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0201, )):
        await r.sotto(s0192)
    elif r.prova((k0202, )):
        await r.sotto(s0197)
    elif r.prova((k0203, )):
        await r.sotto(s0202)


async def s0192(r):
    # automazione Automazione VMC Master > 9 choose 33 > 0 then > 0 choose 0
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0193, (k0199, ))
    r.verifica()
    if r.prova((k0200, )):
        await r.sotto(s0195)
    else:
        await r.sotto(s0196)


async def s0193(r):
    # automazione Automazione VMC Master > 9 choose 33 > 0 then > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s0194)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s0194(r):
    # automazione Automazione VMC Master > 9 choose 33 > 0 then > 0 choose 0 > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0195(r):
    # automazione Automazione VMC Master > 9 choose 33 > 0 then > 0 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0562)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0196(r):
    # automazione Automazione VMC Master > 9 choose 33 > 0 then > 0 choose 0 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0197(r):
    # automazione Automazione VMC Master > 9 choose 33 > 0 then > 0 choose 1
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0198, (k0199, ))
    r.verifica()
    if r.prova((k0200, )):
        await r.sotto(s0200)
    else:
        await r.sotto(s0201)


async def s0198(r):
    # automazione Automazione VMC Master > 9 choose 33 > 0 then > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s0199)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s0199(r):
    # automazione Automazione VMC Master > 9 choose 33 > 0 then > 0 choose 1 > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0200(r):
    # automazione Automazione VMC Master > 9 choose 33 > 0 then > 0 choose 1 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0562)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0201(r):
    # automazione Automazione VMC Master > 9 choose 33 > 0 then > 0 choose 1 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0202(r):
    # automazione Automazione VMC Master > 9 choose 33 > 0 then > 0 choose 2
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0203, (k0199, ))
    r.verifica()
    if r.prova((k0200, )):
        await r.sotto(s0205)
    else:
        await r.sotto(s0206)


async def s0203(r):
    # automazione Automazione VMC Master > 9 choose 33 > 0 then > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s0204)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s0204(r):
    # automazione Automazione VMC Master > 9 choose 33 > 0 then > 0 choose 2 > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0205(r):
    # automazione Automazione VMC Master > 9 choose 33 > 0 then > 0 choose 2 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0562)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0206(r):
    # automazione Automazione VMC Master > 9 choose 33 > 0 then > 0 choose 2 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0207(r):
    # automazione Automazione VMC Master > 9 choose 34
    c, V = r.c, r.V
    r.verifica()
    if r.prova(()):
        await r.sotto(s0208)


async def s0208(r):
    # automazione Automazione VMC Master > 9 choose 34 > 0 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0209, (k0206, ))
    r.verifica()
    if r.prova((k0207, )):
        await r.sotto(s0211)
    else:
        await r.sotto(s0212)


async def s0209(r):
    # automazione Automazione VMC Master > 9 choose 34 > 0 then > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s0210)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s0210(r):
    # automazione Automazione VMC Master > 9 choose 34 > 0 then > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0211(r):
    # automazione Automazione VMC Master > 9 choose 34 > 0 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0569)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0212(r):
    # automazione Automazione VMC Master > 9 choose 34 > 0 then > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0213(r):
    # automazione Automazione VMC Master > 9 choose 35
    c, V = r.c, r.V
    r.verifica()
    if r.prova(()):
        await r.sotto(s0214)


async def s0214(r):
    # automazione Automazione VMC Master > 9 choose 35 > 0 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0215, (k0209, ))
    r.verifica()
    if r.prova((k0210, )):
        await r.sotto(s0217)
    else:
        await r.sotto(s0218)


async def s0215(r):
    # automazione Automazione VMC Master > 9 choose 35 > 0 then > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s0216)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s0216(r):
    # automazione Automazione VMC Master > 9 choose 35 > 0 then > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0217(r):
    # automazione Automazione VMC Master > 9 choose 35 > 0 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0572)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0218(r):
    # automazione Automazione VMC Master > 9 choose 35 > 0 then > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0219(r):
    # automazione Automazione VMC Master > 9 choose 36
    c, V = r.c, r.V
    r.verifica()
    if r.prova(()):
        await r.sotto(s0220)


async def s0220(r):
    # automazione Automazione VMC Master > 9 choose 36 > 0 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0221, (k0212, ))
    r.verifica()
    if r.prova((k0213, )):
        await r.sotto(s0223)
    else:
        await r.sotto(s0224)


async def s0221(r):
    # automazione Automazione VMC Master > 9 choose 36 > 0 then > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s0222)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s0222(r):
    # automazione Automazione VMC Master > 9 choose 36 > 0 then > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0223(r):
    # automazione Automazione VMC Master > 9 choose 36 > 0 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0575)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0224(r):
    # automazione Automazione VMC Master > 9 choose 36 > 0 then > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0225(r):
    # automazione Automazione VMC Master > 9 choose 37
    c, V = r.c, r.V
    r.verifica()
    if r.prova(()):
        await r.sotto(s0226)


async def s0226(r):
    # automazione Automazione VMC Master > 9 choose 37 > 0 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0227, (k0215, ))
    r.verifica()
    if r.prova((k0216, )):
        await r.sotto(s0229)
    else:
        await r.sotto(s0230)


async def s0227(r):
    # automazione Automazione VMC Master > 9 choose 37 > 0 then > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s0228)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s0228(r):
    # automazione Automazione VMC Master > 9 choose 37 > 0 then > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0229(r):
    # automazione Automazione VMC Master > 9 choose 37 > 0 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0578)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0230(r):
    # automazione Automazione VMC Master > 9 choose 37 > 0 then > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0231(r):
    # automazione Automazione VMC Master > 9 choose 38
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0218, )):
        await r.sotto(s0232)
    elif r.prova((k0219, )):
        await r.sotto(s0237)
    elif r.prova((k0222, )):
        await r.sotto(s0242)
    elif r.prova((k0223, )):
        await r.sotto(s0247)
    elif r.prova((k0224, )):
        await r.sotto(s0252)


async def s0232(r):
    # automazione Automazione VMC Master > 9 choose 38 > 0 choose 0
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0233, (k0199, ))
    r.verifica()
    if r.prova((k0200, )):
        await r.sotto(s0235)
    else:
        await r.sotto(s0236)


async def s0233(r):
    # automazione Automazione VMC Master > 9 choose 38 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')]})
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s0234)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s0234(r):
    # automazione Automazione VMC Master > 9 choose 38 > 0 choose 0 > 1 repeat > 6 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0235(r):
    # automazione Automazione VMC Master > 9 choose 38 > 0 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0562)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0236(r):
    # automazione Automazione VMC Master > 9 choose 38 > 0 choose 0 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0237(r):
    # automazione Automazione VMC Master > 9 choose 38 > 0 choose 1
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0238, (k0199, ))
    r.verifica()
    if r.prova((k0200, )):
        await r.sotto(s0240)
    else:
        await r.sotto(s0241)


async def s0238(r):
    # automazione Automazione VMC Master > 9 choose 38 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s0239)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s0239(r):
    # automazione Automazione VMC Master > 9 choose 38 > 0 choose 1 > 1 repeat > 6 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0240(r):
    # automazione Automazione VMC Master > 9 choose 38 > 0 choose 1 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0562)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0241(r):
    # automazione Automazione VMC Master > 9 choose 38 > 0 choose 1 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0242(r):
    # automazione Automazione VMC Master > 9 choose 38 > 0 choose 2
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0243, (k0220, ))
    r.verifica()
    if r.prova((k0221, )):
        await r.sotto(s0245)
    else:
        await r.sotto(s0246)


async def s0243(r):
    # automazione Automazione VMC Master > 9 choose 38 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s0244)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s0244(r):
    # automazione Automazione VMC Master > 9 choose 38 > 0 choose 2 > 1 repeat > 6 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0245(r):
    # automazione Automazione VMC Master > 9 choose 38 > 0 choose 2 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0583)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0246(r):
    # automazione Automazione VMC Master > 9 choose 38 > 0 choose 2 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0247(r):
    # automazione Automazione VMC Master > 9 choose 38 > 0 choose 3
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0248, (k0220, ))
    r.verifica()
    if r.prova((k0221, )):
        await r.sotto(s0250)
    else:
        await r.sotto(s0251)


async def s0248(r):
    # automazione Automazione VMC Master > 9 choose 38 > 0 choose 3 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s0249)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s0249(r):
    # automazione Automazione VMC Master > 9 choose 38 > 0 choose 3 > 1 repeat > 6 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0250(r):
    # automazione Automazione VMC Master > 9 choose 38 > 0 choose 3 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0583)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0251(r):
    # automazione Automazione VMC Master > 9 choose 38 > 0 choose 3 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0252(r):
    # automazione Automazione VMC Master > 9 choose 38 > 0 choose 4
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0253, (k0220, ))
    r.verifica()
    if r.prova((k0221, )):
        await r.sotto(s0255)
    else:
        await r.sotto(s0256)


async def s0253(r):
    # automazione Automazione VMC Master > 9 choose 38 > 0 choose 4 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s0254)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s0254(r):
    # automazione Automazione VMC Master > 9 choose 38 > 0 choose 4 > 1 repeat > 6 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0255(r):
    # automazione Automazione VMC Master > 9 choose 38 > 0 choose 4 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0583)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0256(r):
    # automazione Automazione VMC Master > 9 choose 38 > 0 choose 4 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0257(r):
    # automazione Automazione VMC Master > 9 choose 39
    c, V = r.c, r.V
    r.verifica()
    if r.prova(()):
        await r.sotto(s0258)


async def s0258(r):
    # automazione Automazione VMC Master > 9 choose 39 > 0 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0259, (k0226, ))
    r.verifica()
    if r.prova((k0227, )):
        await r.sotto(s0261)
    else:
        await r.sotto(s0262)


async def s0259(r):
    # automazione Automazione VMC Master > 9 choose 39 > 0 then > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s0260)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s0260(r):
    # automazione Automazione VMC Master > 9 choose 39 > 0 then > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0261(r):
    # automazione Automazione VMC Master > 9 choose 39 > 0 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0589)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0262(r):
    # automazione Automazione VMC Master > 9 choose 39 > 0 then > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0263(r):
    # automazione Automazione VMC Master > 9 choose 40
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')]})


async def s0264(r):
    # automazione Automazione VMC Master > 9 choose 41
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0231, )):
        await r.sotto(s0265)
    r.verifica()
    await r.ripeti_finche(s0266, (k0232, ))
    r.verifica()
    if r.prova((k0233, )):
        await r.sotto(s0268)
    else:
        await r.sotto(s0269)
    r.verifica()
    if r.prova((k0234, )):
        await r.sotto(s0270)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')]})


async def s0265(r):
    # automazione Automazione VMC Master > 9 choose 41 > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta PdR mantenuta")


async def s0266(r):
    # automazione Automazione VMC Master > 9 choose 41 > 2 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s0267)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s0267(r):
    # automazione Automazione VMC Master > 9 choose 41 > 2 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0268(r):
    # automazione Automazione VMC Master > 9 choose 41 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0534)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0269(r):
    # automazione Automazione VMC Master > 9 choose 41 > 3 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0270(r):
    # automazione Automazione VMC Master > 9 choose 41 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0271(r):
    # automazione Automazione VMC Master > 9 choose 42
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')]})
    r.verifica()
    if r.prova((k0236, )):
        await r.sotto(s0272)


async def s0272(r):
    # automazione Automazione VMC Master > 9 choose 42 > 1 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0273, (k0199, ))
    r.verifica()
    if r.prova((k0200, )):
        await r.sotto(s0275)
    else:
        await r.sotto(s0276)


async def s0273(r):
    # automazione Automazione VMC Master > 9 choose 42 > 1 then > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s0274)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s0274(r):
    # automazione Automazione VMC Master > 9 choose 42 > 1 then > 1 repeat > 3 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0275(r):
    # automazione Automazione VMC Master > 9 choose 42 > 1 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0562)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0276(r):
    # automazione Automazione VMC Master > 9 choose 42 > 1 then > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0277(r):
    # automazione Automazione VMC Master > 9 choose 43
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0238, )):
        await r.sotto(s0278)
    r.verifica()
    await r.ripeti_finche(s0279, (k0232, ))
    r.verifica()
    if r.prova((k0233, )):
        await r.sotto(s0281)
    else:
        await r.sotto(s0282)
    r.verifica()
    if r.prova((k0234, )):
        await r.sotto(s0283)


async def s0278(r):
    # automazione Automazione VMC Master > 9 choose 43 > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta PdR mantenuta")


async def s0279(r):
    # automazione Automazione VMC Master > 9 choose 43 > 2 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s0280)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s0280(r):
    # automazione Automazione VMC Master > 9 choose 43 > 2 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0281(r):
    # automazione Automazione VMC Master > 9 choose 43 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0534)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0282(r):
    # automazione Automazione VMC Master > 9 choose 43 > 3 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0283(r):
    # automazione Automazione VMC Master > 9 choose 43 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0284(r):
    # automazione Automazione VMC Master > 9 choose 44
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0238, )):
        await r.sotto(s0285)
    r.verifica()
    await r.ripeti_finche(s0286, (k0199, ))
    r.verifica()
    if r.prova((k0200, )):
        await r.sotto(s0288)
    else:
        await r.sotto(s0289)
    r.verifica()
    if r.prova((k0240, )):
        await r.sotto(s0290)


async def s0285(r):
    # automazione Automazione VMC Master > 9 choose 44 > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta PdR mantenuta")


async def s0286(r):
    # automazione Automazione VMC Master > 9 choose 44 > 2 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s0287)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s0287(r):
    # automazione Automazione VMC Master > 9 choose 44 > 2 repeat > 3 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0288(r):
    # automazione Automazione VMC Master > 9 choose 44 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0562)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0289(r):
    # automazione Automazione VMC Master > 9 choose 44 > 3 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0290(r):
    # automazione Automazione VMC Master > 9 choose 44 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0291(r):
    # automazione Automazione VMC Master > 9 choose 45
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s0292, (k0242, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0243, )):
        await r.sotto(s0293)
    r.verifica()
    await r.ripeti_finche(s0294, (k0206, ))
    r.verifica()
    if r.prova((k0207, )):
        await r.sotto(s0296)
    else:
        await r.sotto(s0297)
    r.verifica()
    if r.prova((k0244, )):
        await r.sotto(s0298)


async def s0292(r):
    # automazione Automazione VMC Master > 9 choose 45 > 0 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0293(r):
    # automazione Automazione VMC Master > 9 choose 45 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta PdR mantenuta")


async def s0294(r):
    # automazione Automazione VMC Master > 9 choose 45 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s0295)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s0295(r):
    # automazione Automazione VMC Master > 9 choose 45 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0296(r):
    # automazione Automazione VMC Master > 9 choose 45 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0569)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0297(r):
    # automazione Automazione VMC Master > 9 choose 45 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0298(r):
    # automazione Automazione VMC Master > 9 choose 45 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_2')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0299(r):
    # automazione Automazione VMC Master > 9 choose 46
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s0300, (k0242, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0246, )):
        await r.sotto(s0301)
    r.verifica()
    await r.ripeti_finche(s0302, (k0209, ))
    r.verifica()
    if r.prova((k0210, )):
        await r.sotto(s0304)
    else:
        await r.sotto(s0305)
    r.verifica()
    if r.prova((k0247, )):
        await r.sotto(s0306)


async def s0300(r):
    # automazione Automazione VMC Master > 9 choose 46 > 0 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0301(r):
    # automazione Automazione VMC Master > 9 choose 46 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta PdR mantenuta")


async def s0302(r):
    # automazione Automazione VMC Master > 9 choose 46 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s0303)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s0303(r):
    # automazione Automazione VMC Master > 9 choose 46 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0304(r):
    # automazione Automazione VMC Master > 9 choose 46 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0572)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0305(r):
    # automazione Automazione VMC Master > 9 choose 46 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0306(r):
    # automazione Automazione VMC Master > 9 choose 46 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_3')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0307(r):
    # automazione Automazione VMC Master > 9 choose 47
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s0308, (k0242, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0249, )):
        await r.sotto(s0309)
    r.verifica()
    await r.ripeti_finche(s0310, (k0212, ))
    r.verifica()
    if r.prova((k0213, )):
        await r.sotto(s0312)
    else:
        await r.sotto(s0313)
    r.verifica()
    if r.prova((k0250, )):
        await r.sotto(s0314)


async def s0308(r):
    # automazione Automazione VMC Master > 9 choose 47 > 0 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0309(r):
    # automazione Automazione VMC Master > 9 choose 47 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta PdR mantenuta")


async def s0310(r):
    # automazione Automazione VMC Master > 9 choose 47 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s0311)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s0311(r):
    # automazione Automazione VMC Master > 9 choose 47 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0312(r):
    # automazione Automazione VMC Master > 9 choose 47 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0575)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0313(r):
    # automazione Automazione VMC Master > 9 choose 47 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0314(r):
    # automazione Automazione VMC Master > 9 choose 47 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0315(r):
    # automazione Automazione VMC Master > 9 choose 48
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s0316, (k0242, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0252, )):
        await r.sotto(s0317)
    r.verifica()
    await r.ripeti_finche(s0318, (k0215, ))
    r.verifica()
    if r.prova((k0216, )):
        await r.sotto(s0320)
    else:
        await r.sotto(s0321)
    r.verifica()
    if r.prova((k0253, )):
        await r.sotto(s0322)


async def s0316(r):
    # automazione Automazione VMC Master > 9 choose 48 > 0 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0317(r):
    # automazione Automazione VMC Master > 9 choose 48 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta PdR mantenuta")


async def s0318(r):
    # automazione Automazione VMC Master > 9 choose 48 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s0319)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s0319(r):
    # automazione Automazione VMC Master > 9 choose 48 > 3 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0320(r):
    # automazione Automazione VMC Master > 9 choose 48 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0578)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0321(r):
    # automazione Automazione VMC Master > 9 choose 48 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0322(r):
    # automazione Automazione VMC Master > 9 choose 48 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_notturna')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0323(r):
    # automazione Automazione VMC Master > 9 choose 49
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s0324, (k0255, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0256, )):
        await r.sotto(s0325)
    r.verifica()
    if r.prova((k0257, )):
        await r.sotto(s0326)
    r.verifica()
    await r.ripeti_finche(s0327, (k0259, ))
    r.verifica()
    if r.prova((k0260, )):
        await r.sotto(s0331)
    else:
        await r.sotto(s0332)
    r.variabili({'velocita_fine_allerta': Modello(M.m0615)}, alias='Velocità di fine allerta (per il ripristino dopo un Black-Out)')
    r.verifica()
    if r.prova((k0261, )):
        await r.sotto(s0333)


async def s0324(r):
    # automazione Automazione VMC Master > 9 choose 49 > 0 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})


async def s0325(r):
    # automazione Automazione VMC Master > 9 choose 49 > 2 then
    c, V = r.c, r.V
    r.verifica()
    raise Ferma("Velocità 1 dell'allerta Umidità con la Free sospesa mantenuta [Nota 3]: la ripresa Free resta in attesa")


async def s0326(r):
    # automazione Automazione VMC Master > 9 choose 49 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta PdR mantenuta")


async def s0327(r):
    # automazione Automazione VMC Master > 9 choose 49 > 4 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0447), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    r.verifica()
    if r.prova((k0258, )):
        await r.sotto(s0328)
    else:
        await r.sotto(s0329)
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s0330)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0454), 'milliseconds': 0})


async def s0328(r):
    # automazione Automazione VMC Master > 9 choose 49 > 4 repeat > 1 then
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')


async def s0329(r):
    # automazione Automazione VMC Master > 9 choose 49 > 4 repeat > 1 else
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')


async def s0330(r):
    # automazione Automazione VMC Master > 9 choose 49 > 4 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
